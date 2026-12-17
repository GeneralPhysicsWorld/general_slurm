# Migrate from a submodule

The command and library keep the same names. The runtime is installed once and jobs run from a frozen copy made at submission.

- **Python project:** install the package in the conda or virtual environment with `pip install "general-slurm @ git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.2.0"`. The environment gets both the `gs` command and `import general_slurm`. Remove the submodule and its path lines from the project.
- **C++ or other project:** clone the source once into a global folder (`$HOME/.local/share/general_slurm`), link `bin/gs` into `$HOME/.local/bin` and keep that folder on `PATH`. Remove the submodule; no pip and no project file changes are needed.

Steps for the project:

1. Remove the submodule (`git submodule deinit -f deps/general_slurm`, `git rm deps/general_slurm`) and its path lines from the project (`deps/general_slurm`, `deps/general_slurm/python`).
2. In the shell files of the project, replace `export GS_HOME="$PWD/deps/general_slurm"` with `export GS_HOME="$(gs home)"` or change `source "${GS_HOME}/lib/gs.sh"` to `source "$(gs home)/lib/gs.sh"`. Remove lines that add the old submodule `bin/` to `PATH`; `gs` is already on `PATH`.
3. A job script that uses the sharded contract adds `GS_CONTRACT=1` to its `slurm.env`; `gs submit --contract` does the same for one call.
4. A Python program that imports `general_slurm` gets it from the installed package in its environment. An existing `GS_HOME` still wins, so unset an old export before using the installed copy.
