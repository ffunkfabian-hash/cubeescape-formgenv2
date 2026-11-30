"""Freigegebene Schwerter der Serie Volt-16."""
from pathlib import Path

from ..volt01 import VoltSheet

SERIES = "Volt-16"
SHEETS = {sid: VoltSheet(sid, Path(__file__).parent) for sid in ("K16", "L16", "M16", "N16")}
