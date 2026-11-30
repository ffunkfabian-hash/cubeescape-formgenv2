"""EXTENDED als Blätter (0.61 „Showcase“): EA01–EA17 und die Linien EB–EN über denselben Kit-Weg wie Volt und VA01.

Ein Eintrag je Blatt-ID `E<Linie><NN>` (Register `data/extended_lines.toml`, Linie A = das EXTENDED-Modell selbst). `make` liefert das
Modell im BALLON-Vokabular (`extended_lines.vary`), `author` das v2-Autorenmodell (`extended_lines.author`), ergänzt um die Blattangaben,
die Spec und Website brauchen (Nummer, Typ, Kurzname, Linie). Geometrie und Raster sind dieselben wie in der Rasterskizze
(`python -m formgen.extended_lines sketch`); der Skin des Blatts ist der Skin der Linie (A: standard).

Hebt die Ausnahme von der Viewer-Regel vom 25.11.2026 auf (Nutzer-Ja 29.11.2026, docs/ENTSCHEIDUNGEN.md)."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from formgen import extended, extended_lines

LINES = {e["letter"]: e for e in extended_lines.load()}


@dataclass(frozen=True)
class ExtendedSheet:
    id: str

    @property
    def key(self) -> str:
        return extended_lines.parse_sheet(self.id)[1]

    @property
    def letter(self) -> str:
        return extended_lines.parse_sheet(self.id)[0]

    @property
    def source_path(self) -> Path:
        return extended.FOLDER / f"{extended.MODELS[self.key]}.py"

    @property
    def skin(self) -> str:
        return LINES[self.letter]["skin"] if self.letter in LINES else "standard"

    @property
    def line_name(self) -> str:
        return LINES[self.letter]["name"] if self.letter in LINES else "Grundform"

    def make(self, snap):
        return extended_lines.vary(self.id, snap)[0]

    def author(self, snap):
        raw = self.make(snap)
        doc, _ = extended_lines.author(raw, self.id)
        meta = raw["META"]
        nick = meta["name"] if self.letter == "A" else f"{meta['name']} {self.line_name}"
        doc["INFO"].update(num=self.key[1:], type=meta.get("type"), type_de=meta["type_de"], nick=nick, variant=self.letter,
                           source_id=meta["id"], facts=[["Reihe", "EXTENDED"], ["Modell", f"{meta['id']} „{meta['name']}“"],
                                                        ["Linie", f"{self.letter} · {self.line_name}"], ["Typ", meta["type_de"]]])
        return doc


IDS = tuple(f"{letter}{key[1:]}" for letter in ("EA", *(f"E{e}" for e in LINES)) for key in extended_lines.KEYS)
SHEETS = {sid: ExtendedSheet(sid) for sid in IDS}
