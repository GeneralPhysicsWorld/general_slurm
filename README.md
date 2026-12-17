<div align="center">

# General Slurm

**One `gen_slurm` command for every project and every Slurm cluster.**

[![Version](https://img.shields.io/github/v/tag/GeneralPhysicsWorld/general_slurm?label=version)](https://github.com/GeneralPhysicsWorld/general_slurm/tags)
![Bash 3.2+](https://img.shields.io/badge/bash-3.2%2B-4EAA25)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-3776AB)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

[Installation](INSTALLATION.md) | [First job](#first-job) | [Jobs](docs/jobs.md) | [Settings](docs/settings.md) | [Commands](docs/commands.md)

<img src="docs/images/terminal.png" alt="gen_slurm doctor lists the settings of a cluster, and gen_slurm run --print shows the sbatch line" width="760">

</div>

A job script that names a partition, a GPU type, a module or a scratch path works on one cluster only. With General Slurm a project script names none of them. It reads variables such as `GS_PARTITION` and `GS_DATA`, and the values come from small settings files in your home folder, one set per cluster and, where needed, one per project on that cluster.

- **Any program.** `gen_slurm run` and `gen_slurm submit` start Python, C++ or a shell command with its normal arguments. The program knows nothing about this library.
- **Look before you submit.** `--print` shows the exact `sbatch` line. `gen_slurm doctor` names what is still missing.
- **Nothing to copy.** The command is installed, not kept inside each project, and has no dependencies.
- **Safe updates.** A queued job runs from a frozen copy of the runtime.

## Install

```bash
pip install "general-slurm @ git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.3.0"
gen_slurm --version
```

For a C++ project, clone it once and link `gen_slurm` instead. [INSTALLATION.md](INSTALLATION.md) has this and conda, tool-only installs, updates and the move away from a submodule.

## First job

Once per cluster, on a login node:

```bash
gen_slurm env host 'login*' clusterA             # map the login-node host name to a cluster
gen_slurm env set clusterA GS_PARTITION gpu
gen_slurm env set clusterA GS_GRES gpu:1
gen_slurm env install                            # load the cluster settings in every new shell
gen_slurm info                                   # what the cluster has and which settings are active
```

Then, in a project or for a plain program that knows nothing about this library:

```bash
gen_slurm run --time=01:00:00 --print -- ./build/sim inputs/a.cfg --steps 100
gen_slurm submit runs/a.cfg runs/b.cfg --command "./build/sim {} --steps 100" --print
gen_slurm doctor --job run --lang cpp            # what is still missing
```

`gen_slurm submit` runs one config per array task and gives the program its normal arguments. Add `--contract` or `GS_CONTRACT=1` in `slurm.env` when the program takes `--shard k/n`, checkpoints on `SIGTERM` and exits `130` with runs left so that a task can requeue itself. `gen_slurm table` packs runs across tasks and needs that contract.

Settings have three levels, and the most specific wins: the project on a cluster (`~/.config/general_slurm/<project>/<cluster>.sh`), the cluster (`~/.config/general_slurm/<cluster>.sh`), and the project defaults in `slurm.env`.

## Documentation

| Read | For |
| --- | --- |
| [docs/settings.md](docs/settings.md) | the three levels, precedence, how a cluster and a project are chosen, every variable |
| [docs/setup.md](docs/setup.md) | set up a cluster and a project, check what is missing with `gen_slurm info` and `gen_slurm doctor` |
| [docs/examples.md](docs/examples.md) | a C++ and a Python project on one cluster with different partitions (`examples/`) |
| [docs/jobs.md](docs/jobs.md) | single jobs, plain arrays, row arrays, sharded arrays that requeue, packed experiments, status and rerun |
| [docs/commands.md](docs/commands.md) | every `gen_slurm` subcommand |
| [docs/library.md](docs/library.md) | the bash and Python helpers, the log format, the auto-requeue contract |
| [docs/migrating.md](docs/migrating.md) | moving a project from a submodule to the installed command |

## Development

```bash
python -m pytest -q
shellcheck -S warning lib/*.sh bin/gen_slurm libexec/gen_slurm-* jobs/*.slurm templates/*.sh templates/*.slurm
bin/gen_slurm check bin/gen_slurm libexec/gen_slurm-* jobs/*.slurm templates/*.sh templates/*.slurm
```
