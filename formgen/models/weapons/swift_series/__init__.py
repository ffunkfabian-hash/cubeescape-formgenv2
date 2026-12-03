"""Swift: freigegebene BASIC-01-Autorenmodelle mit dauerhaften Blattkennungen."""
from dataclasses import dataclass
from pathlib import Path

from ..volt01 import VoltSheet

SERIES = "Swift"


@dataclass(frozen=True)
class SwiftSheet(VoltSheet):
    directory: Path = Path(__file__).parent
    skin: str = "standard"


SHEETS = {
    "SA01": SwiftSheet("SA01"),                   # Spindle
    "SB01": SwiftSheet("SB01"),                   # Reed
    "SC01": SwiftSheet("SC01", skin="wueste"),    # Sundown
    "SD01": SwiftSheet("SD01", skin="oliv"),      # Tollgate
    "SE01": SwiftSheet("SE01", skin="wayfarer"),
    "SF01": SwiftSheet("SF01", skin="scrip"),
    "SG01": SwiftSheet("SG01", skin="switchyard"),
    "SH01": SwiftSheet("SH01", skin="kestrel"),
}
