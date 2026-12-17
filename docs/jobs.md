# Run jobs

## Single job

```bash
gen_slurm run --time=04:00:00 --mem=16G --cpus-per-task=4 --print -- ./build/sim inputs/a.cfg --steps 100
gen_slurm run --cpu --time=01:00:00 -- bash scripts/step.sh inputs/a.cfg
gen_slurm run --time=04:00:00 -- '{GS_PYTHON}' scripts/run.py inputs/a.cfg
gen_slurm run --time=04:00:00 jobs/my_job.slurm inputs/a.cfg        # an existing .slurm script
```

`gen_slurm run` loads `GS_MODULES` (or builds `GS_VENV`), adds the placement, makes the log folder, freezes the runtime, prints the banner and records the line in `submissions.tsv`. A program that knows nothing about this library takes its normal arguments.

For a script with declared arguments, a `--print` preview and a `GS_DATA` folder, use a template (`gen_slurm new job|array|launcher|python PATH`). A job script sources `lib/gs.sh`, declares its arguments, prints the banner, prepares the environment and runs the program:

```bash
source "$(gen_slurm home)/lib/gs.sh"
gs_positional INPUT "the input file"
gs_option --steps STEPS 100 "number of steps"
gs_flag --print PRINT "show the plan, compute nothing"
gs_parse "$@"
gs_path GS_DATA "the root of the result folders"
OUT="${GS_DATA}/$(basename "${INPUT%.*}")"
gs_frame "$@"
gs_job
gs_data "${OUT}"
gs_setup_env
./build/sim "${INPUT}" --steps "${STEPS}" --out "${OUT}"
```

`gen_slurm check SCRIPT...` verifies the header (`# usage:`, `# example:`), `set -euo pipefail`, `bash -n` and `shellcheck`. A launcher calls `gs_placement [--cpu]`, `gs_logs TAG` and `gs_sbatch PRINT [K=V...] -- ARGS...`.

## Array with one table row per task

One run per line in `runs.txt` (`#` starts a comment). `gen_slurm new array jobs/sweep.slurm` writes the script, and `gs_row` returns the row of `GS_TASK`.

```text
# name      size   seed
case_a      32     1
case_b      64     2
```

```bash
GS_TASK=0 bash jobs/sweep.slurm runs.txt            # test one row locally
sbatch --array=0-1 --time=06:00:00 --partition="$GS_PARTITION" --gres="$GS_GRES" jobs/sweep.slurm runs.txt
```

## Array of plain commands

`gen_slurm submit CONFIG...` runs one array task per config. Task `k` gets config `k`; `{}` in the command is that config. The program takes its normal arguments and knows nothing about the library. Unknown `--option=value` words go to `sbatch`. `--cpu` selects `GS_CPU_PARTITION`, and `--command "..."` replaces `GS_COMMAND` for one call.

```bash
gen_slurm submit runs/a.cfg runs/b.cfg --command "./build/sim {} --steps 100" --time=01:00:00 --print
```

## Sharded array that requeues itself

With `--contract` or `GS_CONTRACT=1` in `slurm.env`, `gen_slurm submit` uses `jobs/shards.slurm`: every task runs `GS_COMMAND` over every config, each with its share (`--shard k/n`), and the task requeues itself while runs are left. `--tasks` defaults to `GS_TASKS_DEFAULT` or 16. The program side is in [library](library.md).

```bash
gen_slurm submit runs/a.toml runs/b.toml --contract --tasks 4 --max-running 2 --time=12:00:00 --mem=16G --print
```

## Experiment of several packed arrays

A run folder `runs/<name>/` holds the configs and a table `arrays.txt`. Each line is one array. This packs runs across tasks, so `gen_slurm table` needs the contract (`--contract` or `GS_CONTRACT=1`).

`CONFIG LABEL... RUNS HOURS [KEY=VALUE...] [request]`

```text
# CONFIG   LABEL    RUNS  HOURS  OPTIONS
base       small    24    1.5    cpus=4 mem=16G
base       large    12    6.0    cpus=8 mem=32G
ablation   large    8     6.0    mem=32G request
```

Packing rules:

1. A run takes `GS_MARGIN * HOURS`.
2. Runs share a task up to `GS_TARGET_HOURS`. A longer run gets a task of its own.
3. The time limit is the task hours rounded up plus 2 hours, capped at `GS_MAX_HOURS`.
4. `KEY=VALUE` becomes `--KEY=VALUE` for `sbatch` (`cpus=` becomes `--cpus-per-task=`).
5. A line that ends with `request` runs only when its `CONFIG` is named on the command line.

```bash
gen_slurm table runs/exp1 small --print       # preview the arrays that match "small"
gen_slurm table runs/exp1 base                # submit the non-request arrays that match "base"
gen_slurm status runs/exp1 --since now-2days  # task counts by job name and sacct state
gen_slurm rerun 123456 --time=24:00:00 --print
```

Every submission through `gs_sbatch` appends the job id, the time and the quoted `sbatch` command to `GS_LOG_ROOT/submissions.tsv`. Run `gen_slurm rerun` from the folder where the job was submitted. The recorded line names the frozen runtime copy under `GS_LOG_ROOT/.runtime/`, so keep that folder while jobs may still be rerun.
