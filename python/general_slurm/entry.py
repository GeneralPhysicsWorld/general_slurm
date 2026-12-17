"""Console entry point of the installed ``gen_slurm`` command: it runs the bash command from the package data folder."""

from __future__ import annotations

import os
import sys
from pathlib import Path


def runtime_home() -> Path:
    """The folder that holds bin/, lib/, libexec/, jobs/, templates/, profiles/ and VERSION."""
    package = Path(__file__).resolve().parent
    checkout = package.parents[1]
    if (checkout / "bin" / "gen_slurm").is_file() and (checkout / "VERSION").is_file():
        return checkout
    bundled = package / "_data"
    if (bundled / "bin" / "gen_slurm").is_file():
        return bundled
    raise RuntimeError(f"general_slurm runtime not found beside {package}")


def main() -> int:
    """Run the bundled gen_slurm with the given arguments; GS_HOME selects another runtime when it is already set."""
    home = Path(os.environ.get("GS_HOME") or runtime_home())
    script = home / "bin" / "gen_slurm"
    if not script.is_file():
        print(f"gen_slurm: no bin/gen_slurm in GS_HOME={home}", file=sys.stderr)
        return 2
    os.execvp("bash", ["bash", str(script), *sys.argv[1:]])
    return 1
