"""Freigegebene Raketenwerfer der Serie Volt-14."""
from pathlib import Path

from ..volt01 import VoltSheet

SERIES = "Volt-14"
SHEETS = {sid: VoltSheet(sid, Path(__file__).parent) for sid in ("K14", "L14", "M14", "N14")}
