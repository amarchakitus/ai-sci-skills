# python-env

Tells an agent which Python environment manager to use and how: the project's
existing setup if it has one, [cvenv](https://github.com/amarchakitus/cvenv)
for new environments on an HPC cluster, pixi elsewhere, and uv where a project
already uses it. `SKILL.md` is what the agent reads; it carries a short cvenv
guide and points to `cvenv agent-guide` and cvenv's
[`docs/AGENTS.md`](https://github.com/amarchakitus/cvenv/blob/main/docs/AGENTS.md)
for the rest.

Install it in Claude Code with
`/plugin install python-env --marketplace amarchakitus/ai-sci-skills`, or
follow [`INSTALL.md`](../../INSTALL.md) for other agents.

## Shared-filesystem guard

`hooks/guard_shared_env_creation.py` refuses a command that would create an
environment on a shared filesystem — `python -m venv`, `virtualenv`,
`conda`/`mamba`/`micromamba create`, `uv venv`, `uv sync`, `pixi install`,
`pip install --user` — and says how to do it with cvenv instead. Targets in
node-local space such as `/tmp` pass, and so does anything run through `cvenv`.

It does nothing until one variable names the cluster's shared filesystems:

| Variable | Meaning | Without it |
| --- | --- | --- |
| `PYTHON_ENV_GUARD_SHARED_ROOTS` | the shared filesystems, separated by `:`, such as `/project:/scratch:/home` | the hook allows everything |

Set it only on the cluster, for example in the `env` block of that machine's
`~/.claude/settings.json`, or on the hook's command line as
`env PYTHON_ENV_GUARD_SHARED_ROOTS=/project:/scratch /path/to/guard_shared_env_creation.py`.
Include the home directory's filesystem if it has a file quota, since
`conda create -n` and `pip install --user` write there.

Installed as a Claude Code plugin, the skill registers the hook itself through
`hooks/hooks.json`, so setting the variable is the only step. Without the
plugin, and for Codex, register it by hand as
[`../../hooks/README.md`](../../hooks/README.md) describes.
