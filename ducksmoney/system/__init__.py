"""system specific and performance tuning"""

from ducksmoney.system.asyncio_config import asyncio_setup
from ducksmoney.system.gc_setup import gc_set_threshold
from ducksmoney.system.set_mp_start_method import set_mp_start_method
from ducksmoney.system.version_info import print_version_info


__all__ = ["asyncio_setup", "gc_set_threshold", "print_version_info", "set_mp_start_method"]
