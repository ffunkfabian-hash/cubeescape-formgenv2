"""Freigegebene Maschinengewehre der Serie Volt-15."""
from pathlib import Path

from ..volt01 import VoltSheet

SERIES = "Volt-15"
SHEETS = {sid: VoltSheet(sid, Path(__file__).parent) for sid in ("K15", "L15", "M15", "N15")}
