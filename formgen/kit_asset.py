"""Asset-Stufe für eigenständige Autorenkits. Dasselbe ausgewertete Netz speist Blatt und 3D-Ansicht."""
import hashlib
import json
from pathlib import Path
import tomllib

from . import wood
from .cache import Artifact, file_hash
from .models.weapons import design_sheets, swift_series
from .robot import glb

SHEETS = {**swift_series.SHEETS, **design_sheets.ZERO, **design_sheets.DAVINCI}

PALETTE = Path(__file__).resolve().parents[1] / "skins.toml"


def plan(ids, out, code):
    artifacts = []
    palette_hash = file_hash(PALETTE)
    for sid in ids:
        path = out / "geometry" / f"{sid}.json"
        sheet = SHEETS[sid]
        artifacts.append(Artifact(sid, "asset_glb", file_hash(path),
                                  {"skin": sheet.skin, "palette": palette_hash, "code": code}, {},
                                  f"assets/{sid}.glb", "formgen.kit_asset:build_asset",
                                  {"geometry": str(path), "skin": sheet.skin, "base": "authored",
                                   "module": None}))
    return artifacts


def build_asset(artifact):
    raw = Path(artifact.inputs["geometry"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != artifact.source or file_hash(PALETTE) != artifact.params["palette"]:
        raise ValueError(f"{artifact.model_id}: Eingaben nach der Planung geändert")
    skin = artifact.params["skin"]
    style = tomllib.loads(PALETTE.read_text())["skins"][skin]
    texture = wood.texture(style["roles"]["shell"]) if style.get("wood_grain") else None
    return glb.build(json.loads(raw), skin, shell_texture=texture)
