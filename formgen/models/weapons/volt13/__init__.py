"""Freigegebene Granatwerfer der Serie Volt-13."""
from pathlib import Path

from ..volt01 import VoltSheet

SERIES = "Volt-13"
SHEETS = {sid: VoltSheet(sid, Path(__file__).parent) for sid in ("K13", "L13", "M13", "N13")}
