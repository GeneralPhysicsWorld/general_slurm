# General Slurm

Helpers for Slurm job scripts. Install once per computer, then use the same `gs` command in every project and on every cluster.

A job script that names a partition, a GPU type, a module or a scratch path works on one cluster only. With `general_slurm` a project script names none of them. It reads variables such as `GS_PARTITION` and `GS_DATA`, and the values come from small settings files in your home folder, one set per cluster and, where needed, one per project on that cluster.

## Install

```bash
pipx install git+<url>@<tag>                     # or:
uv tool install git+<url>@<tag>                  # or:
python -m pip install --user git+<url>@<tag>
gs --version
gs home                                          # the folder of the runtime
source "$(gs home)/lib/gs.sh"                    # bash library, or use: source "${GS_HOME}/lib/gs.sh"
```

No Python dependency is needed for the base install. From a clone, add `<clone>/bin` to `PATH` or set `GS_HOME=<clone>` instead. For the Python helpers (`import general_slurm`) install the same package in the project environment.

## First job

Once per cluster, on a login node:

```bash
gs env host 'login*' clusterA                    # map the login-node host name to a cluster
gs env set clusterA GS_PARTITION gpu
gs env set clusterA GS_GRES gpu:1
gs env install                                   # load the cluster settings in every new shell
gs info                                          # what the cluster has and which settings are active
```

Then, in a project or for a plain program that knows nothing about this library:

```bash
gs run --time=01:00:00 --print -- ./build/sim inputs/a.cfg --steps 100
gs submit runs/a.cfg runs/b.cfg --command "./build/sim {} --steps 100" --print
gs doctor --job run --lang cpp                   # what is still missing
```

`gs submit` runs one config per array task and gives the program its normal arguments. Add `--contract` or `GS_CONTRACT=1` in `slurm.env` when the program takes `--shard k/n`, checkpoints on `SIGTERM` and exits `130` with runs left so that a task can requeue itself. `gs table` packs runs across tasks and needs that contract.

Settings have three levels, and the most specific wins: the project on a cluster (`~/.config/general_slurm/<project>/<cluster>.sh`), the cluster (`~/.config/general_slurm/<cluster>.sh`), and the project defaults in `slurm.env`.

## Documentation

| Read | For |
| --- | --- |
| [docs/settings.md](docs/settings.md) | the three levels, precedence, how a cluster and a project are chosen, every variable |
| [docs/setup.md](docs/setup.md) | set up a cluster and a project, check what is missing with `gs info` and `gs doctor` |
| [docs/examples.md](docs/examples.md) | a C++ and a Python project on one cluster with different partitions (`examples/`) |
| [docs/jobs.md](docs/jobs.md) | single jobs, plain arrays, row arrays, sharded arrays that requeue, packed experiments, status and rerun |
| [docs/commands.md](docs/commands.md) | every `gs` subcommand |
| [docs/library.md](docs/library.md) | the bash and Python helpers, the log format, the auto-requeue contract |
| [docs/migrating.md](docs/migrating.md) | moving a project from a submodule to the installed command |

## Development

```bash
python -m pytest -q
shellcheck -S warning lib/*.sh bin/gs libexec/gs-* jobs/*.slurm templates/*.sh templates/*.slurm
bin/gs check bin/gs libexec/gs-* jobs/*.slurm templates/*.sh templates/*.slurm
```
