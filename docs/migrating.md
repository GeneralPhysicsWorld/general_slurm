# Migrate from a submodule

The command and library keep the same names. The runtime is installed once and jobs run from a frozen copy made at submission.

1. Install the package: `pipx install git+<url>@<tag>` (or the `uv tool` or `pip install --user` form in the README). Check `gs --version` and `gs home`.
2. Remove the submodule and its path lines from the project (`deps/general_slurm`, `deps/general_slurm/python`).
3. In the shell files of the project, replace `export GS_HOME="$PWD/deps/general_slurm"` with `export GS_HOME="$(gs home)"` or change `source "${GS_HOME}/lib/gs.sh"` to `source "$(gs home)/lib/gs.sh"`. Remove lines that add the old submodule `bin/` to `PATH`; `gs` is already on `PATH`.
4. A job script that uses the sharded contract adds `GS_CONTRACT=1` to its `slurm.env`; `gs submit` and `gs submit --contract` do the same for one call.
5. A Python program that imports `general_slurm` installs the package in its project environment. An existing `GS_HOME` still wins, so unset an old export before using the installed copy.
