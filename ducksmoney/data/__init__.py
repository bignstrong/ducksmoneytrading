"""
Module to handle data operations for freqtrade
"""

from ducksmoney.data import converter


# limit what's imported when using `from ducksmoney.data import *`
__all__ = ["converter"]
