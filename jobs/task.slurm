#!/usr/bin/env bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --open-mode=append
# One array task: runs GS_COMMAND once with its config of GS_CONFIGS, without the shard or requeue contract.
#
# usage: GS_CONFIGS="a.ini b.ini" GS_COMMAND="prog {}" sbatch jobs/task.slurm
# example: GS_CONFIGS=a.ini GS_COMMAND="echo {}" bash jobs/task.slurm      (one local task)
# gen_slurm submit without the contract sets the variables and submits this script: task T gets config T, and "{}" in GS_COMMAND is that config.
# With GS_VENV set, the virtualenv of the repository (GS_ROOT) is built first, with the pip extras of GS_EXTRAS, and "{GS_PYTHON}" in
# GS_COMMAND is its Python. Otherwise GS_MODULES are loaded via gs_modules.
# -----------------------------------------------
# Author            : Maks Kliczkowski
# File              : task.slurm
# -----------------------------------------------
set -euo pipefail

GS_HOME="${GS_HOME:-$(gen_slurm home)}"
source "${GS_HOME}/lib/gs.sh"
gs_frame "$@"
gs_need GS_CONFIGS "the config files, space separated"
gs_need GS_COMMAND "the command run with one config, with {} for the config"
gs_job
gs_sweep

gs_setup_env

read -ra configs <<< "${GS_CONFIGS}"
if (( GS_TASK >= ${#configs[@]} )); then
    gs_die "task ${GS_TASK} has no config among ${#configs[@]}" 2
fi
read -ra template <<< "${GS_COMMAND}"
command=()
for word in "${template[@]}"; do
    command+=("$(gs_expand "${word}" "${configs[GS_TASK]}")")
done
"${command[@]}"

# -------------------------------------------
#! EOF
# -------------------------------------------
