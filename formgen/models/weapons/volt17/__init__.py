"""Die vier ausgewählten Glefen der Serie Volt-17."""
from pathlib import Path

from ..volt01 import VoltSheet

SERIES = "Volt-17"
SHEETS = {sid: VoltSheet(sid, Path(__file__).parent) for sid in ("K17", "L17", "M17", "N17")}
