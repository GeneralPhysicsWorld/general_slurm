# AGENTS.md

`general_slurm`: helpers for Slurm job scripts of any project and cluster. Bash library in `lib/`, the `gen_slurm` command in `bin/` with its
subcommands in `libexec/`, the job scripts `jobs/task.slurm` and `jobs/shards.slurm`, the Python package in `python/general_slurm/`,
script templates in `templates/`, examples of a cluster settings file and a host map in `profiles/` (cluster selection by host name:
`lib/cluster.sh`, `gen_slurm env`). The README is the first look, `INSTALLATION.md` the install. `docs/` holds one file per topic: settings, setup, examples,
jobs, commands, the library, the contract and migration. `examples/` holds two small projects (C++, Python) that docs/examples.md uses.
`VERSION` is the single version source; `setup.py` copies the runtime into the wheel as package data.

## Rules

- General only: no file names a cluster, a user, a project or a tool that uses the library. Cluster values live in the user's settings files
  outside the repository; project values in the project's `slurm.env`.
- Bash 3.2 compatible everywhere except `gs_venv` (bash 4.1, `flock`): no associative arrays, no `mapfile`, empty arrays guarded under `set -u`.
- Python 3.9, no dependencies. Bash and Python give the same log lines; `gs_pack` in `lib/table.sh` is the only packing implementation.
- Every file has the header and the `#! EOF` footer of its language; templates keep their summary as the first comment lines. One statement per
  line, comments above the line, aligned variable blocks. shellcheck exceptions only in `.shellcheckrc`.
- Tests: `python -m pytest -q` (with `python/` importable: `pip install -e .`). Lint: `shellcheck -S warning lib/*.sh bin/gen_slurm libexec/gen_slurm-* jobs/*.slurm templates/*.sh templates/*.slurm`
  and `bin/gen_slurm check bin/gen_slurm libexec/gen_slurm-* jobs/*.slurm templates/*.sh templates/*.slurm`.
