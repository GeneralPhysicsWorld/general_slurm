# Installation

Install on each computer where jobs are submitted, such as the login node of a cluster. The home folder must be visible on the compute nodes. No administrator is needed.

Every command names a tag. The tags are listed at [github.com/GeneralPhysicsWorld/general_slurm/tags](https://github.com/GeneralPhysicsWorld/general_slurm/tags).

| Need | Section |
| --- | --- |
| a Python project, in its environment | [pip](#pip) |
| a conda environment | [conda](#conda) |
| C++ and other projects, or no pip | [Clone](#clone) |
| the command only, outside any environment | [Tool only](#tool-only) |
| replace a submodule | [From a submodule](#from-a-submodule) |

## pip

The package gives the `gs` command and the import `general_slurm`. It has no dependencies.

```bash
pip install "general-slurm @ git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.2.0"
```

A program does not need the import to run through `gs`. Add the line to `pyproject.toml` only when the code imports `general_slurm`:

```toml
[project.optional-dependencies]
cluster = ["general-slurm @ git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.2.0"]
```

## conda

The package is not on a conda channel. Conda installs it through pip, from `environment.yml`:

```yaml
name: my-project
channels: [conda-forge]
dependencies:
  - python=3.12
  - pip
  - pip:
      - "general-slurm @ git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.2.0"
```

```bash
conda env create -f environment.yml
```

## Clone

Clone once into a folder of your home and link the command. This needs git and bash only.

```bash
mkdir -p "$HOME/.local/share" "$HOME/.local/bin"
git clone --depth 1 --branch v0.2.0 https://github.com/GeneralPhysicsWorld/general_slurm.git "$HOME/.local/share/general_slurm"
ln -sf "$HOME/.local/share/general_slurm/bin/gs" "$HOME/.local/bin/gs"
```

Keep `$HOME/.local/bin` on `PATH`.

## Tool only

One of these puts `gs` into an environment of its own:

```bash
pipx install git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.2.0
uv tool install git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.2.0
python -m pip install --user git+https://github.com/GeneralPhysicsWorld/general_slurm.git@v0.2.0
```

## Check

```bash
gs --version
gs home          # the folder of the runtime
gs doctor        # what this computer and its settings still miss
```

A job script loads the bash library with `source "$(gs home)/lib/gs.sh"`. An exported `GS_HOME` wins over the installed copy, so remove an old export from the shell files.

Next: [set up a cluster and a project](docs/setup.md).

## Update

With pip, conda or a tool install, run the same command with the new tag. A clone moves to a tag with:

```bash
git -C "$HOME/.local/share/general_slurm" fetch --depth 1 origin tag NEW_TAG
git -C "$HOME/.local/share/general_slurm" checkout NEW_TAG
```

Queued jobs keep running from their frozen copy of the runtime.

## From a submodule

[docs/migrating.md](docs/migrating.md) lists the steps and the lines to change in a project.
