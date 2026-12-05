"""Swift-Modellfamilien mit dauerhaften Blattkennungen je Waffentyp."""
from dataclasses import dataclass
from pathlib import Path

from ..volt01 import VoltSheet
from .echo import EchoSheet, RegisteredEcho, Sculpture
from . import pulse_studies, relief

SERIES = "Swift"

# Gestalterische Längsposition und dort gemessene Deckhöhe des Typ-01-Meshes.
SIGHT_MOUNTS = {
    "A": (-20, 146), "B": (-29, 148), "C": (-27, 149), "D": (-38, 148),
    "E": (-36, 147), "F": (-22, 156), "G": (-33, 149), "H": (-28, 152),
    "J": (6, 153), "K": (-48, 160), "L": (36, 155), "M": (-43, 150),
}


@dataclass(frozen=True)
class FamilySheet(VoltSheet):
    directory: Path = Path(__file__).parent
    skin: str = "standard"


class SwiftSheet(FamilySheet):
    def author(self, snap):
        doc = super().author(snap)
        line = doc["INFO"]["variant"]
        relief.insert(doc["PARTS"], line, automatic=True)
        sight = Sculpture()
        sight.sight(*SIGHT_MOUNTS[line], pulse_studies.FINISH[line][-1])
        doc["PARTS"].extend(sight.parts)
        doc["PARTS"].extend(doc.pop("DETAILS", ()))
        doc["ASSEMBLIES"].append(dict(id="sight", de="Visier", en="Sight"))
        doc["ANCHORS"].update(sight.anchors)
        doc["INFO"]["hero_with_sight"] = True
        return doc


AUTO_RIFLES = {
    "SA01": SwiftSheet("SA01"),                   # Spindle
    "SB01": SwiftSheet("SB01"),                   # Reed
    "SC01": SwiftSheet("SC01", skin="wueste"),    # Sundown
    "SD01": SwiftSheet("SD01", skin="oliv"),      # Tollgate
    "SE01": SwiftSheet("SE01", skin="wayfarer"),
    "SF01": SwiftSheet("SF01", skin="scrip"),
    "SG01": SwiftSheet("SG01", skin="switchyard"),
    "SH01": SwiftSheet("SH01", skin="kestrel"),
    "SJ01": SwiftSheet("SJ01", skin="elfenbein"),
    "SK01": SwiftSheet("SK01", skin="sfumato"),
    "SL01": SwiftSheet("SL01", skin="signalrot"),
    "SM01": SwiftSheet("SM01", skin="frost"),
}

PULSE_RIFLES = {sid[:2] + "02": EchoSheet(sid[:2] + "02", parent=entry)
                for sid, entry in AUTO_RIFLES.items()}
PULSE_RIFLES.update(SA02=RegisteredEcho("SA02", parent=AUTO_RIFLES["SA01"]),
                    SB02=RegisteredEcho("SB02", parent=AUTO_RIFLES["SB01"]),
                    SC02=RegisteredEcho("SC02", parent=AUTO_RIFLES["SC01"]),
                    SD02=RegisteredEcho("SD02", parent=AUTO_RIFLES["SD01"]),
                    SE02=RegisteredEcho("SE02", parent=AUTO_RIFLES["SE01"]),
                    SF02=RegisteredEcho("SF02", parent=AUTO_RIFLES["SF01"]),
                    SG02=RegisteredEcho("SG02", parent=AUTO_RIFLES["SG01"]),
                    SH02=RegisteredEcho("SH02", parent=AUTO_RIFLES["SH01"]),
                    SJ02=RegisteredEcho("SJ02", parent=AUTO_RIFLES["SJ01"]),
                    SK02=RegisteredEcho("SK02", parent=AUTO_RIFLES["SK01"]),
                    SL02=RegisteredEcho("SL02", parent=AUTO_RIFLES["SL01"]),
                    SM02=RegisteredEcho("SM02", parent=AUTO_RIFLES["SM01"]))

def _family_type(number):
    entries = {}
    for parent_id, parent in AUTO_RIFLES.items():
        sid = parent_id[:2] + number
        entries[sid] = FamilySheet(sid, skin=parent.skin)
    return entries


STATIC_SERIES = {name: _family_type(number) for number, name in (
    ("03", "Bacon"), ("04", "Knell"), ("05", "Wisp"), ("06", "Staccato"),
    ("07", "Yew"), ("08", "Thunderclap"), ("09", "Farwatch"), ("10", "Kiln"),
    ("11", "Sunspike"), ("12", "Afterglow"), ("13", "Tumbler"), ("14", "Comet"),
    ("15", "Drumroll"), ("16", "Gloaming"), ("17", "Pennant"),
)}
SCOUT_RIFLES = STATIC_SERIES["Bacon"]
REVOLVERS = STATIC_SERIES["Knell"]
PISTOLS = STATIC_SERIES["Wisp"]
SHEETS = {**AUTO_RIFLES, **PULSE_RIFLES}
for entries in STATIC_SERIES.values():
    SHEETS.update(entries)
