# Commands

`gen_slurm` with no argument lists the subcommands. `gen_slurm --version` prints the version, `gen_slurm home` prints the runtime folder, and `gen_slurm SUBCOMMAND --help` shows flags and defaults. Each submission copies the runtime to `GS_LOG_ROOT/.runtime/` and runs the queued job from that copy, so later upgrades do not change it.

| Command | Does |
| --- | --- |
| `gen_slurm home` | prints the active runtime folder, for `source "$(gen_slurm home)/lib/gs.sh"` |
| `gen_slurm info` | summarizes host, cluster, settings files, partitions, active settings with their source, and projects |
| `gen_slurm doctor [--job K] [--lang L] [--cpu]` | checks Slurm, partitions, GPU request, time limit, repository settings, and what a job kind and language need |
| `gen_slurm env` | maps host patterns to clusters, edits cluster and project settings, installs the `~/.bashrc` block |
| `gen_slurm jupyter [--root DIR] [--port N] [--kernel NAME]` | starts JupyterLab with the project virtualenv and registers a kernel that inherits the job environment |
| `gen_slurm new job\|array\|launcher\|python PATH` | copies a template without overwriting |
| `gen_slurm check SCRIPT...` | checks the script layout |
| `gen_slurm run [--] CMD...` | submits one command or `.slurm` script with the placement |
| `gen_slurm submit CONFIG...` | submits an array; default one config per task, with `--contract` or `GS_CONTRACT=1` a sharded requeueing array |
| `gen_slurm table RUN_FOLDER [WORD...]` | packs `arrays.txt` and submits each selected line (needs the contract) |
| `gen_slurm status JOBID\|RUN_FOLDER\|PREFIX` | counts tasks by job name and state |
| `gen_slurm rerun JOBID` | resubmits failed, timed-out, out-of-memory or node-failed tasks |
