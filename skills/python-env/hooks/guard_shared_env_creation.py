#!/usr/bin/env python3
"""Refuse commands that would create a Python environment on a shared filesystem.

A conda, pixi or venv environment is 10,000 to 200,000 files. On a cluster with
a file-count quota a handful of them fill it, and then every job that shares the
quota fails. The `python-env` skill says to use cvenv there, which installs an
environment into one image file. This hook catches the command that would
create one the ordinary way.

It does nothing until `PYTHON_ENV_GUARD_SHARED_ROOTS` names the shared
filesystems, separated by `:`, such as `/project:/scratch:/home`. A machine
without the setting, such as a laptop, is never touched.

Refused when the environment would land under one of those roots:

- `python -m venv DIR`, `python -m virtualenv DIR`, `virtualenv DIR`;
- `conda`, `mamba` or `micromamba` `create` and `env create` (the target is
  `-p/--prefix`, otherwise the default envs directory);
- `uv venv [DIR]` and `uv sync` (the project's `.venv`, or
  `UV_PROJECT_ENVIRONMENT`);
- `pixi install` (the project's `.pixi`);
- `pip install --user` (`~/.local`).

The decision is made from the command text alone. Paths are resolved lexically
against the working directory, following any `cd` earlier in the same command;
nothing is stat'ed, because a hook that touches a struggling filesystem can hang
exactly when it is needed. Anything run through `cvenv` passes.
"""
import os
import re
import shlex
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hookio import allow, command_text, deny_tool, is_shell, payload  # noqa: E402

SHARED_ROOTS = tuple(
    r.rstrip("/") for r in os.environ.get("PYTHON_ENV_GUARD_SHARED_ROOTS", "").split(":") if r)
HOME = os.path.expanduser("~")

SEGMENT_SPLIT = re.compile(r"(?:\|\||&&|[;&|\n])")
ASSIGNMENT = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)=(.*)$")
PREFIXES = ("sudo", "exec", "time", "nohup", "env", "command", "builtin", "nice")
HEREDOC_START = re.compile(r"<<-?\s*(['\"]?)(\w+)\1")
WRITER = re.compile(r"^\s*(?:cat|tee)\b[^|]*>")
PYTHON = re.compile(r"^python(?:\d+(?:\.\d+)?)?$")


def strip_written_heredocs(command):
    """Drop the bodies of heredocs being written to a file; only executed text counts."""
    out, skip_until = [], None
    for line in command.split("\n"):
        if skip_until is not None:
            if line.strip() == skip_until:
                skip_until = None
            continue
        out.append(line)
        m = HEREDOC_START.search(line)
        if m and WRITER.search(line):
            skip_until = m.group(2)
    return "\n".join(out)


def resolve(path, cwd):
    path = os.path.expandvars(os.path.expanduser(path))
    return os.path.normpath(path if os.path.isabs(path) else os.path.join(cwd, path))


def is_shared(path):
    return any(path == r or path.startswith(r + "/") for r in SHARED_ROOTS)


def option_value(tokens, names):
    """The value of the first option in names, from `-p X`, `--prefix X` or `--prefix=X`."""
    for i, t in enumerate(tokens):
        for name in names:
            if t == name and i + 1 < len(tokens):
                return tokens[i + 1]
            if name.startswith("--") and t.startswith(name + "="):
                return t.split("=", 1)[1]
    return None


def positionals(tokens, valued=()):
    """Non-option arguments, skipping the values of options known to take one."""
    out, skip = [], False
    for t in tokens:
        if skip:
            skip = False
            continue
        if t.startswith("-"):
            if t in valued:
                skip = True
            continue
        out.append(t)
    return out


def conda_default_envs(verb, assigned):
    if verb == "micromamba":
        root = assigned.get("MAMBA_ROOT_PREFIX") or os.environ.get("MAMBA_ROOT_PREFIX")
        return os.path.join(root, "envs") if root else os.path.join(HOME, "micromamba", "envs")
    envs = assigned.get("CONDA_ENVS_PATH") or os.environ.get("CONDA_ENVS_PATH")
    if envs:
        return envs.split(":")[0]
    return os.path.join(HOME, ".conda", "envs")


def target(tokens, cwd, assigned):
    """(description, path) for a command that creates an environment, else None."""
    verb = os.path.basename(tokens[0])
    args = tokens[1:]

    if PYTHON.match(verb) and "-m" in args:
        i = args.index("-m")
        module = args[i + 1] if i + 1 < len(args) else ""
        rest = args[i + 2:]
        if module in ("venv", "virtualenv"):
            dirs = positionals(rest, valued=("--prompt", "-p", "--python"))
            return ("python -m " + module, resolve(dirs[0] if dirs else ".", cwd))
        if module == "pip" and rest[:1] == ["install"] and "--user" in rest:
            return ("pip install --user", os.path.join(HOME, ".local"))
        return None

    if verb == "virtualenv":
        dirs = positionals(args, valued=("-p", "--python", "--prompt"))
        return ("virtualenv", resolve(dirs[0] if dirs else ".", cwd))

    if verb in ("pip", "pip3") or re.match(r"^pip\d+(?:\.\d+)?$", verb):
        if args[:1] == ["install"] and "--user" in args:
            return ("pip install --user", os.path.join(HOME, ".local"))
        return None

    if verb in ("conda", "mamba", "micromamba"):
        words = positionals(args, valued=("-n", "--name", "-p", "--prefix", "-c",
                                          "--channel", "-f", "--file"))
        creating = words[:1] == ["create"] or words[:2] == ["env", "create"]
        if not creating:
            return None
        prefix = option_value(args, ("-p", "--prefix"))
        place = resolve(prefix, cwd) if prefix else conda_default_envs(verb, assigned)
        return (verb + " create", place)

    if verb == "uv":
        words = positionals(args, valued=("--directory", "--project", "-p", "--python"))
        project = option_value(args, ("--directory", "--project"))
        base = resolve(project, cwd) if project else cwd
        if words[:1] == ["venv"]:
            return ("uv venv", resolve(words[1], base) if len(words) > 1 else os.path.join(base, ".venv"))
        if words[:1] == ["sync"]:
            env = assigned.get("UV_PROJECT_ENVIRONMENT") or os.environ.get("UV_PROJECT_ENVIRONMENT")
            return ("uv sync", resolve(env, base) if env else os.path.join(base, ".venv"))
        return None

    if verb == "pixi":
        words = positionals(args, valued=("--manifest-path", "-e", "--environment"))
        if words[:1] != ["install"]:
            return None
        manifest = option_value(args, ("--manifest-path",))
        base = os.path.dirname(resolve(manifest, cwd)) if manifest else cwd
        return ("pixi install", os.path.join(base, ".pixi"))

    return None


def verdict(command, cwd):
    """(description, path) of the first environment the command would create on shared storage."""
    command = strip_written_heredocs(command)
    for segment in SEGMENT_SPLIT.split(command):
        segment = segment.strip()
        if not segment or segment.startswith("#"):
            continue
        try:
            tokens = shlex.split(segment)
        except ValueError:
            tokens = segment.split()
        assigned = {}
        while tokens and (ASSIGNMENT.match(tokens[0]) or os.path.basename(tokens[0]) in PREFIXES):
            m = ASSIGNMENT.match(tokens[0])
            if m:
                assigned[m.group(1)] = m.group(2)
            tokens.pop(0)
        if not tokens:
            continue
        verb = os.path.basename(tokens[0])
        if verb == "cd":
            cwd = resolve(tokens[1], cwd) if len(tokens) > 1 else HOME
            continue
        if verb == "cvenv":
            continue
        found = target(tokens, cwd, assigned)
        if found and is_shared(found[1]):
            return found
    return None


def main():
    if not SHARED_ROOTS:
        allow()
    event = payload()
    if not is_shell(event):
        allow()
    found = verdict(command_text(event), event.get("cwd") or os.getcwd())
    if not found:
        allow()
    what, where = found
    deny_tool(
        "Refused: `{0}` would create a Python environment at {1}, on a shared "
        "filesystem with a file-count quota.\n\n"
        "An environment is 10,000 to 200,000 files; a few of them fill the quota and "
        "every job sharing it fails. Use cvenv, which installs the environment into "
        "one image file:\n"
        "  cvenv init NAME python=3.12 PKG ...         # or `cvenv init .` for this project's pixi.toml\n"
        "  cvenv init NAME --import environment.yml    # or requirements.txt\n"
        "  cvenv rebuild --env NAME --slurm --wait     # heavy envs build as a Slurm job\n"
        "  cvenv run --env NAME python script.py\n"
        "For a dependency, `cvenv add --env NAME [--pypi] PKG` then one rebuild. "
        "A throwaway environment can go in node-local /tmp instead. If neither fits, "
        "ask the person you work with rather than working around this hook. "
        "See the python-env skill, or `cvenv agent-guide`.".format(what, where))


if __name__ == "__main__":
    main()
