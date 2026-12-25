"""Blattadapter für die bestehenden Modellregister ZERO und DaVinci."""
from dataclasses import dataclass
from pathlib import Path

from formgen import davinci, extended, extended_lines


@dataclass(frozen=True)
class DesignSheet:
    id: str
    key: str
    skin: str
    series: str

    @property
    def source_path(self):
        if self.series == "DaVinci":
            return davinci.FOLDER / (davinci.MODELS[self.key] + ".py")
        return Path(extended.__file__).parent / "models" / extended.package(self.key) / (extended.MODELS[self.key] + ".py")

    def make(self, snap):
        loader = davinci.load if self.series == "DaVinci" else extended.load
        return loader(self.key, snap)

    def author(self, snap):
        raw = self.make(snap)
        doc, _ = extended_lines.author(raw, self.id)
        meta = raw["META"]
        # ZERO-Modellnummer und BASIC-Waffenart haben eigenständige Nummern.
        type_num = {"auto_rifle": "01", "pulse_rifle": "02", "scout_rifle": "03", "hand_cannon": "04"}[meta["type"]]
        doc["INFO"].update(num=type_num, type=meta["type"], type_de=meta["type_de"],
                           nick=meta["name"], variant=self.id[1], source_id=meta["id"],
                           signature_skin=self.skin, name_de=f'{meta["id"]} · {meta["name"]}',
                           provenance={"kind": "Vorgabe", "source": self.source_path.relative_to(extended.ROOT).as_posix()})
        return doc


ZERO = {sid: DesignSheet(sid, key, "standard", "ZERO")
        for key, sid in extended.SHEETS.items() if sid.startswith("Z")}
DAVINCI = {sid: DesignSheet(sid, key, davinci.SKINS[key], "DaVinci") for key, sid in davinci.SHEETS.items()}
