r"""
Python side of general_slurm: what a program run by ``jobs/shards.slurm`` needs to follow the contract.

The contract: the program accepts ``--shard k/n``, ``--deadline EPOCH`` and ``--allocation-start EPOCH`` (``cli.add_arguments``), runs only
its shard of the work (``shards.shard``), starts a run only when its budget fits before the deadline (``shards.fits``), checkpoints when it
gets SIGTERM (``signals.stop_on_signals``, ``signals.held_signals``), and exits with ``DONE`` when its runs are done, ``LEFT`` when runs are
left and ``FAILED`` after a failure. The log lines (``frame``) are those of the bash library.

-----------------------------------------------
Author          : Maks Kliczkowski
File            : __init__.py
-----------------------------------------------
"""

from .cli       import add_arguments, parse_shard
from .frame     import data, frame, info, progress
from .shards    import fits, fresh_allocation_fits, shard
from .signals   import budget_alarm, held_signals, stop_on_signals
from .status    import append_status

# Exit statuses of the contract: the job script requeues on LEFT and reports FAILED.
DONE    = 0
FAILED  = 1
LEFT    = 130

__version__ = "0.1.0"

__all__ = [
    "DONE",
    "FAILED",
    "LEFT",
    "add_arguments",
    "append_status",
    "budget_alarm",
    "data",
    "fits",
    "frame",
    "fresh_allocation_fits",
    "held_signals",
    "info",
    "parse_shard",
    "progress",
    "shard",
    "stop_on_signals",
]

# -------------------------------------------
#! EOF
# -------------------------------------------
