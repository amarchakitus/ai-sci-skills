# cvenv Commands

Recipes behind `SKILL.md`. For status values, wrapped containers, squashing an
existing conda env, sharing with a group and troubleshooting, run
`cvenv agent-guide` or read cvenv's `docs/AGENTS.md`.

## Create, Change, Run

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

## Batch Jobs

In a batch script, activate with `eval` or call the shim:

```bash
#SBATCH --gres=gpu:1
eval "$(cvenv activate train-torch)"
srun python train.py
```

## Behavior That Surprises People

Inside the Apptainer backend, host-only tools (`sbatch`, `squeue`, `module`)
do not exist: submit jobs from the host shell, not from Python running in the
environment. A path outside `$HOME`, `/tmp`, the working directory and the
site's bind paths needs `CVENV_BINDS=/that/path`. Each command start costs
about half a second, so loop inside Python rather than starting `python`
thousands of times from the shell.
