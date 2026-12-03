"""Freigegebene Spurgewehre der Serie Volt-12."""
from pathlib import Path

from ..volt01 import VoltSheet

SERIES = "Volt-12"
SHEETS = {sid: VoltSheet(sid, Path(__file__).parent) for sid in ("K12", "L12", "M12", "N12")}
