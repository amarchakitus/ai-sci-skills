---
name: python-env
description: "Choose, create, change and run Python environments: cvenv on HPC clusters, otherwise pixi, and uv where a project already uses it. Use when a task needs a Python environment, a missing package or a new dependency, a batch job that runs Python, or when a command would create a venv, conda env or pixi env."
---

# Python Environments

A conda, pixi or venv environment is 10,000 to 200,000 files. On a cluster with
a file-count quota, a few of them fill the quota, and every job that shares it
fails. [cvenv](https://github.com/amarchakitus/cvenv) keeps each environment
as an ordinary pixi workspace (`pixi.toml` and `pixi.lock`) and installs it
into one image file. Commands run from the image with the host's environment
variables, working directory and GPUs passed through.

## Pick The Manager

Work down this list and stop at the first match.

1. **The project already has a working environment** — an `environment.yml`,
   a `requirements.txt` with a venv, a `pixi.toml`, a `uv.lock`, a container
   or a module recipe in its launchers. Reuse it, and do not migrate it
   unasked. If it is filling the file quota or would be created on the shared
   filesystem, propose moving it into cvenv (below) and wait for an answer.
2. **A new environment on an HPC cluster** (Linux with Apptainer or FUSE,
   usually a shared filesystem with a file-count quota) uses cvenv.
3. **Anywhere else** — a laptop, a workstation, CI, or a machine where cvenv
   cannot run — uses pixi. A `pixi.toml` carries over to cvenv unchanged, so
   the same manifest serves the laptop and the cluster.
4. **uv** only when the project already uses it or the person asks for it.

Tell a cluster by `sbatch` on `PATH`, `SLURM_*` variables, or the project's
`docs/slurm-site.md`.

## Keep Frameworks Apart

Give PyTorch and JAX separate environments. Their CUDA library pins conflict,
and one solve that satisfies both tends to break on the next update. Name the
environment after its job (`train-torch`, `infer-jax`) rather than the project.
Prefer conda-forge for compiled geoscience libraries (`eccodes`, `cfgrib`,
`cartopy`, `esmpy`, `xesmf`, `netcdf4`), which pip builds badly or not at all.

## If cvenv Is Not Installed

Check with `command -v cvenv`, then `~/.cvenv/bin/cvenv`, the installer's
default location, because a non-interactive shell may not have it on `PATH`.

If it is missing on a cluster, **ask before installing**. The installer writes
settings and can edit the shell profile. Ask the person for the store
directory (where environments live; it should be on a filesystem with space,
not in a quota-limited home), the sbatch arguments for build jobs, and whether
to touch their shell profile. Then propose:

```bash
curl -fsSL https://raw.githubusercontent.com/amarchakitus/cvenv/main/installation.sh \
  | bash -s -- --yes --store /project/me/envs --slurm-args "-A ACCOUNT -p PARTITION" --no-modify-rc
```

Use `--modify-rc` instead only if they agreed to the profile edit.

## Using cvenv

Rules that matter most:

- **Always pass `--env NAME`.** Each agent shell command starts a fresh
  non-interactive shell, so `cvenv activate` does not carry over and the
  shell function from `~/.bashrc` is not loaded.
- **Never `pip install` into a cvenv environment, and never create a venv,
  conda or pixi env on the shared filesystem.** The image is read-only. Change
  the manifest, then rebuild once for several changes.
- **Build heavy environments as a Slurm job**, not on a login node: anything
  with PyTorch, JAX, CUDA or a large geoscience stack.
- **Declare CUDA for a GPU environment** with `--cuda`, which adds the
  `[system-requirements]` entry a GPU build of PyTorch or JAX needs.
- **Ask before** `cvenv wrap-install ... --replace`, `cvenv share`,
  `cvenv unregister --delete`, `cvenv self-update`, `cvenv config set`, or
  deleting a `*.cvenv-orig-*` backup. These change the person's files,
  permissions or settings.

```bash
cvenv envs                                        # what exists, and its status
cvenv init train-torch --cuda 12.4 python=3.12 pytorch-gpu xarray zarr
cvenv add --env train-torch "dask>=2024.1" netcdf4
cvenv add --env train-torch --pypi mlflow         # PyPI only when not on conda-forge
cvenv rebuild --env train-torch --slurm --wait    # one rebuild after all changes
cvenv run --env train-torch python train.py       # exit code propagates
<env-path>/.cvenv/bin/python train.py             # the shim; same as cvenv run
cvenv init . python=3.12                          # a project's own pixi.toml, image in the store
cvenv init NAME --import environment.yml          # adopt an existing conda spec
cvenv info --env NAME --json                      # paths, build time, staleness
```

In a batch script, activate with `eval` or call the shim:

```bash
#SBATCH --gres=gpu:1
eval "$(cvenv activate train-torch)"
srun python train.py
```

Inside the Apptainer backend, host-only tools (`sbatch`, `squeue`, `module`)
do not exist: submit jobs from the host shell, not from Python running in the
environment. A path outside `$HOME`, `/tmp`, the working directory and the
site's bind paths needs `CVENV_BINDS=/that/path`. Each command start costs
about half a second, so loop inside Python rather than starting `python`
thousands of times from the shell.

For anything else — status values, wrapped containers, squashing an existing
conda env, sharing with a group, troubleshooting — run `cvenv agent-guide`,
which prints the guide for the installed version, or read
[`docs/AGENTS.md`](https://github.com/amarchakitus/cvenv/blob/main/docs/AGENTS.md).

## Using pixi

- `pixi init`, then `pixi add pkg` (conda-forge) or `pixi add --pypi pkg`, and
  `pixi run CMD`. Commit both `pixi.toml` and `pixi.lock`.
- For a GPU environment, set `[system-requirements] cuda = "12.x"` in
  `pixi.toml`.
- Never `pip install` into `.pixi/`; add the package to the manifest.
- On a cluster, `pixi install` or `pixi run` in a project on the shared
  filesystem creates `.pixi/` there, which is the case cvenv exists for. Run
  `cvenv init .` in that project instead.

## Using uv

- `uv add pkg`, `uv sync`, `uv run CMD`. Commit `pyproject.toml` and
  `uv.lock`.
- `uv sync` and `uv run` create `.venv/` in the project. On a cluster that
  is a full environment on the shared filesystem: use cvenv with
  `cvenv init NAME --manifest pyproject.toml` instead.

## Record Which Environment Ran

`run-provenance` asks every run to record its environment. For cvenv, save the
output of `cvenv info --env NAME --json` and a copy of the environment's
`pixi.lock` in the run's directory; `<env>/.cvenv/packages.txt` lists what is
in the image. For pixi or uv, copy the lock file and record the Python version.
A rebuild between two runs changes the environment even when its name does not.

## Guard Hook

`hooks/guard_shared_env_creation.py` refuses commands that would create an
environment on the shared filesystem: `python -m venv`, `virtualenv`,
`conda`/`mamba`/`micromamba create`, `uv venv`, `uv sync`, `pixi install`
and `pip install --user`. It does nothing until the cluster's shared
filesystems are named; `README.md` says how to turn it on.
