from pathlib import Path
import shutil

from setuptools import setup
from setuptools.command.build_py import build_py

RUNTIME = ("VERSION", "bin", "lib", "libexec", "jobs", "templates", "profiles")


class BuildPy(build_py):
    """Copy the bash runtime into general_slurm/_data so that a wheel is self-contained."""

    def run(self):
        super().run()
        root = Path(__file__).resolve().parent
        target = Path(self.build_lib) / "general_slurm" / "_data"
        for name in RUNTIME:
            source = root / name
            destination = target / name
            if source.is_dir():
                shutil.copytree(source, destination, dirs_exist_ok=True)
            else:
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, destination)


setup(cmdclass={"build_py": BuildPy})
