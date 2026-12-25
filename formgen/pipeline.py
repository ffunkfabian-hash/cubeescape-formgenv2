"""Waffen-Pipeline Formgen v2: BALLON-Grundform → Variante → Geometrie → Asset (GLB) → Spec/Prompts → Ansichten → Blatt →
Vorschau → Viewer.

  python -m formgen.pipeline                       # alle registrierten Blätter (Variante × 17 Typen)
  python -m formgen.pipeline BA01 BB01             # einzelne Blätter
  python -m formgen.pipeline --variants A --types 01,02 --stages geometry,specs
  python -m formgen.pipeline --bake BA01,BD01      # zusätzlich AAA-Bake (nur unter `ce lock gpu`, ≈ 4 min je Blatt)

Stufe `asset` (0.6): GLB je Blatt über BALLONs Blender-Kit (formgen/asset.py), braucht Blender; ohne Blender `--stages` ohne asset.

Jede Stufe ist ein eigener Cacheeintrag (formgen/cache.py). Schlüssel nur aus Inhalten: BALLON-Quellhash und Spec-Hash
des Typs, Registereintrag, Quellen-Closure des Stufencodes, Komponentenversionen, Render-Einstellungen und Umgebung
(Python/numpy/Pillow) – nie Pfade oder Dateizeiten. Ohne --force wird nur Fehlendes/Veraltetes gebaut; ein zweiter Lauf
ohne Änderung ist reiner Treffer. Zeiten je Stufe stehen in out/timing.json.
"""
from __future__ import annotations

import argparse
import dataclasses
import functools
import hashlib
import json
import os
import platform
import time
from pathlib import Path

from . import ballon, build, variants, versions
from .models.weapons.authored import AUTHORED, EXTENDED, SERIES
from . import kit_asset
from .cache import Artifact, canonical, file_hash, run_artifacts

ROOT = build.ROOT

STAGES = ("geometry", "asset", "specs", "prompts", "views", "sheets", "previews", "viewer")
CODE = {"geometry": "formgen/generator.py", "specs": "formgen/wspec.py", "prompts": "formgen/prompts.py",
        "views": "formgen/raster.py", "sheets": "formgen/sheet.py", "previews": "formgen/raster.py",
        "viewer": "formgen/viewer.py"}
IMAGE_STAGES = ("views", "previews")


# Dateien mit den Builder-Funktionen selbst (build_geometry/build_spec hier, build_view/build_sheet/… in build.py).
# Nur der Dateiinhalt zählt, nicht ihre Closure: build.py importiert lazy die ganze Engine.
BUILDERS = ("formgen/pipeline.py", "formgen/build.py")


@functools.lru_cache(maxsize=None)
def code_hash(rel: str) -> str:
    """SHA256 over the stage module's static local import closure plus the builder files (relative names, content only)."""
    hashes = build.source_hashes(ROOT / rel)
    relative = {Path(k).relative_to(ROOT).as_posix(): v for k, v in hashes.items()}
    relative.update({f"builder:{b}": file_hash(ROOT / b) for b in BUILDERS})
    return hashlib.sha256(canonical(relative)).hexdigest()


@functools.lru_cache(maxsize=None)
def environment() -> dict:
    import numpy, PIL
    return {"python": ".".join(platform.python_version_tuple()[:2]), "numpy": numpy.__version__, "pillow": PIL.__version__}


def _ballon_dims(spec):
    if not spec:
        return None
    d = spec["dimensions"]
    return {k: round(d[f"{k}_m"] * 1000, 2) for k in ("length", "height", "width")}


def geometry_plan(selection, snap, commit):
    artifacts = []
    for sid, entry in selection.items():
        if sid in AUTHORED:
            module = AUTHORED[sid]
            doc = module.author(snap)
            path = module.source_path if hasattr(module, "source_path") else Path(module.__file__)
            doc["source"] = {"path": path.relative_to(ROOT).as_posix(), "sha256": file_hash(path),
                             "ballon_commit": commit}
            source = hashlib.sha256(canonical(doc)).hexdigest()
            artifacts.append(Artifact(sid, "geometry", source,
                                      {"code": code_hash("formgen/geom.py")},
                                      {"MODEL": versions.MODEL, "GEOM": versions.GEOM},
                                      f"geometry/{sid}.json", "formgen.pipeline:build_authored",
                                      {"document": doc}))
            continue
        variant, num = entry["variant"], entry["num"]
        wanted = variant.get("base", "standard")
        base = ballon.resolve_base(snap, num, wanted)   # neuester Pilot; ohne Piloten (16, 17) Formstudie
        src = ballon.source(snap, num, base)
        record = {k: variant[k] for k in ("letter", "name", "idea", "since", "skin", "params")} | {"base": wanted}
        source = hashlib.sha256(canonical({"ballon": src["source_sha256"], "ballon_spec": src["spec_sha256"],
                                           "variant": record, "num": num, "base": base})).hexdigest()
        params = {"booleans": True, "bevels": True, "code": code_hash(CODE["geometry"])}
        artifacts.append(Artifact(sid, "geometry", source, params, {"MODEL": versions.MODEL, "GEOM": versions.GEOM},
                                  f"geometry/{sid}.json", "formgen.pipeline:build_geometry",
                                  {"snapshot": str(snap), "num": num, "variant": record, "source": src, "base": base,
                                   "ballon_dims": _ballon_dims(ballon.load_spec(snap, num, base))}))
    return artifacts


def build_authored(artifact: Artifact) -> bytes:
    from . import geom, model
    doc = artifact.inputs["document"]
    if doc["INFO"]["id"] != artifact.model_id or hashlib.sha256(canonical(doc)).hexdigest() != artifact.source:
        raise ValueError("Autorenmodell widerspricht dem Geometrieplan")
    return canonical(geom.evaluate(model.normalize(doc))) + b"\n"


def build_geometry(artifact: Artifact) -> bytes:
    from . import generator
    inputs = artifact.inputs
    snap = Path(inputs["snapshot"])
    base = inputs["base"]
    if ballon.source(snap, inputs["num"], base) != inputs["source"]:
        raise RuntimeError("BALLON-Snapshot weicht vom geplanten Quellhash ab")
    document = generator.evaluate(ballon.load(snap, inputs["num"], base), inputs["variant"], inputs["num"], inputs["source"],
                                  inputs["ballon_dims"], snap=snap, base=base,
                                  **{k: artifact.params[k] for k in ("booleans", "bevels")})
    if document["info"]["id"] != artifact.model_id:
        raise ValueError("Blatt-ID widerspricht dem Plan")
    return canonical(document) + b"\n"


def spec_plan(ids, out, commit):
    artifacts = []
    for sid in ids:
        path = Path(out).resolve() / "geometry" / f"{sid}.json"
        artifacts.append(Artifact(sid, "specs", file_hash(path), {"code": code_hash(CODE["specs"]), "ballon_commit": commit},
                                  {"WSPEC": versions.WSPEC}, f"specs/{sid}.spec.json", "formgen.pipeline:build_spec",
                                  {"geometry_path": str(path)}))
    return artifacts


def build_spec(artifact: Artifact) -> bytes:
    from . import wspec
    document = build._document(artifact)
    document["generator"]["ballon"] = dict(document["generator"]["ballon"], commit=artifact.params["ballon_commit"])
    return json.dumps(wspec.build(document), indent=1, ensure_ascii=False, sort_keys=True).encode() + b"\n"


def _with(artifacts, stage, **extra):
    params = {"code": code_hash(CODE[stage]), **extra}
    if stage in IMAGE_STAGES:
        params["env"] = environment()
    return [dataclasses.replace(a, params={**a.params, **params}) for a in artifacts]


def downstream(stage, ids, out, selection):
    if stage == "views" or stage == "previews":
        artifacts = []
        for sid in ids:
            artifacts += build.downstream_plan([sid], out, stage, skin=selection[sid]["variant"]["skin"])
        return _with(artifacts, stage)
    return _with(build.downstream_plan(ids, out, stage), stage)


# --series: Volt-Serien, die ganze EXTENDED-Serie (221 Blätter) oder eine EXTENDED-Linie (EXTENDED-A = EA01–EA17), 0.61
CHOICES = {**SERIES, "EXTENDED": EXTENDED,
           **{f"EXTENDED-{letter}": tuple(s for s in EXTENDED if s[1] == letter) for letter in dict.fromkeys(s[1] for s in EXTENDED)}}


def select(ids=(), letters=None, types=None, entries=None):
    sheets = variants.sheets(entries)
    if ids:
        sheets.update({sid: {"num": sid[-2:], "variant": {"skin": getattr(AUTHORED[sid], "skin", "standard")}} for sid in AUTHORED})   # 0.61: EXTENDED-Linien mit eigenem Skin
        unknown = [i for i in ids if i not in sheets]
        if unknown:
            raise SystemExit(f"Unbekannte Blatt-ID: {', '.join(unknown)}")
        return {i: sheets[i] for i in ids}
    return {sid: e for sid, e in sheets.items()
            if (not letters or e["variant"]["letter"] in letters) and (not types or e["num"] in types)}


def run(selection, out, cache, stages=STAGES, jobs=1, force=False, log=print, snap=None, commit=None, bake=(), kit=None,
        gpu=True):
    """Build the selection stage by stage; `snap`/`commit` override the pinned BALLON snapshot (measurements, tests).
    `bake`: sheet IDs of the selection for the AAA bake (stage `bake`, needs `ce lock gpu`); `kit` overrides the kit snapshot."""
    unknown = sorted(set(bake) - set(selection))
    if unknown:
        raise SystemExit(f"--bake außerhalb der Auswahl: {', '.join(unknown)}")
    out, cache = Path(out), Path(cache)
    cfg = ballon.config()
    if commit:
        cfg["commit"] = commit
    snap = Path(snap) if snap else ballon.snapshot(cfg["commit"], cfg["repo"])
    ids = list(selection)
    series = {sid: entry for sid, entry in selection.items() if sid not in AUTHORED}
    authored = [sid for sid in ids if sid in AUTHORED]
    if set(bake).intersection(authored):
        raise ValueError("AAA-Bake ist für eigenständige Kit-Modelle nicht registriert")
    timing = {"ballon_commit": cfg["commit"], "sheets": len(ids), "jobs": jobs, "force": force,
              "env": environment(), "stages": {}}
    results = []
    t_all = time.perf_counter()

    def stage(name, artifacts, jobs=jobs):
        t = time.perf_counter()
        res = run_artifacts(artifacts, out, cache, jobs=jobs, force=force)
        dt = time.perf_counter() - t
        built = sum(r.built for r in res)
        timing["stages"][name] = {"seconds": round(dt, 3), "built": built, "cached": len(res) - built}
        log(f"{name:9} {built:4} gebaut · {len(res) - built:4} aus dem Cache · {dt:7.2f} s")
        results.extend(res)

    stage("geometry", geometry_plan(selection, snap, cfg["commit"]))
    if ("asset" in stages or bake) and series:
        from . import asset, ballon_kit
        kit = Path(kit) if kit else ballon_kit.snapshot(cfg["commit"], cfg["repo"])
        settings = asset.settings()
        glb = asset.plan(series, kit, snap, settings)
        n0 = len(results)
        with asset.reconciled(out):                        # Abbruch im Stapel: Index gegen die Dateien abgleichen
            stage("asset", glb, jobs=min(jobs, settings["jobs"]))
        asset.write_index(out, glb, results[n0:])          # sofort: ein später scheiternder Bake lässt keinen alten Index stehen
        if bake:
            baking = asset.bake_plan([a for a in glb if a.model_id in set(bake)], settings, gpu)
            n1 = len(results)
            with asset.reconciled(out):
                stage("bake", baking, jobs=1)              # eine GPU: nacheinander
            asset.write_index(out, baking, results[n1:])
    native_ids = [sid for sid in authored if sid in kit_asset.SHEETS]
    if native_ids and "asset" in stages:
        from . import asset
        models = kit_asset.plan(native_ids, out, code_hash("formgen/kit_asset.py"))
        start = len(results)
        with asset.reconciled(out):
            stage("kit_asset" if series else "asset", models)
        asset.write_index(out, models, results[start:])
    authored_raster = [sid for sid in authored if sid not in kit_asset.SHEETS]
    if authored_raster and "asset" in stages:
        log("Kit-Modelle im Rasterbau (Geometrie und Blatt): " + ", ".join(authored_raster))
    if "specs" in stages:
        basic_specs = spec_plan(series, out, cfg["commit"])
        native_specs = build.downstream_plan(authored, out, "specs")
        for i, artifact in enumerate(native_specs):
            native_specs[i] = dataclasses.replace(artifact, params={**artifact.params, "code": code_hash("formgen/spec.py"),
                                                                    "skin_sha": file_hash(ROOT / "skins.toml")})
        stage("specs", basic_specs + native_specs)
    if "prompts" in stages:
        stage("prompts", downstream("prompts", ids, out, selection))
    if "views" in stages or "sheets" in stages:
        stage("views", downstream("views", ids, out, selection))
    if "sheets" in stages:
        stage("fonts", build.font_plan())
        stage("sheets", downstream("sheets", ids, out, selection))
    if "previews" in stages:
        stage("previews", downstream("previews", ids, out, selection))
    if "viewer" in stages:
        from . import viewer
        t = time.perf_counter()
        res = viewer.build(out, cache, force=force)
        timing["stages"]["viewer"] = {"seconds": round(time.perf_counter() - t, 3), "built": sum(r.built for r in res),
                                      "cached": sum(not r.built for r in res)}
        log(f"{'viewer':9} {sum(r.built for r in res):4} gebaut · {sum(not r.built for r in res):4} aus dem Cache")
        results.extend(res)
    timing["total_seconds"] = round(time.perf_counter() - t_all, 3)
    built = sum(r.built for r in results)
    timing["built"], timing["cached"] = built, len(results) - built
    (out / "timing.json").write_text(json.dumps(timing, indent=1) + "\n")
    log(f"gesamt    {built:4} gebaut · {len(results) - built:4} aus dem Cache · {timing['total_seconds']:7.2f} s")
    return results, timing


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("ids", nargs="*", help="Blatt-IDs (BA01, VA01 …); ohne Angabe die BASIC-Serien")
    p.add_argument("--series", choices=CHOICES, help="Alle Blätter einer Autorenserie (Swift, Volt-NN, EXTENDED, EXTENDED-<Linie>)")
    p.add_argument("--all-weapons", action="store_true", help="Alle registrierten BASIC- und Autorenmodelle")
    p.add_argument("--variants", help="Kennbuchstaben, kommagetrennt")
    p.add_argument("--types", help="BASIC-Nummern 01–17, kommagetrennt")
    p.add_argument("--stages", help="Kommagetrennt aus " + ",".join(STAGES) + "; geometry läuft immer")
    p.add_argument("--out", type=Path, default=ROOT / "out")
    p.add_argument("--cache", type=Path, default=build.DEFAULT_CACHE)
    p.add_argument("--jobs", type=int, default=max(1, min(8, (os.cpu_count() or 2) - 2)))
    p.add_argument("--force", action="store_true", help="ausgewählte Artefakte neu bauen (Cache wird erneuert)")
    p.add_argument("--bake", default="", help="Blatt-IDs für den AAA-Bake, kommagetrennt (nur unter `ce lock gpu`)")
    p.add_argument("--cpu", action="store_true", help="AAA-Bake auf der CPU (eigener Cacheschlüssel, ohne GPU-Sperre)")
    a = p.parse_args(argv)
    stages = a.stages.split(",") if a.stages else list(STAGES)
    if any(s not in STAGES for s in stages):
        p.error("Unbekannte Stufe")
    if a.series and (a.ids or a.variants or a.types):
        p.error("--series wählt eine vollständige Serie und ist mit anderen Auswahlfiltern unvereinbar")
    if a.all_weapons and (a.series or a.ids or a.variants or a.types):
        p.error("--all-weapons ist mit anderen Auswahlfiltern unvereinbar")
    ids = list(variants.sheets()) + list(AUTHORED) if a.all_weapons else (CHOICES[a.series] if a.series else a.ids)
    selection = select(ids, a.variants and a.variants.split(","), a.types and a.types.split(","))
    if a.stages and not a.all_weapons and "asset" in stages and (AUTHORED.keys() - kit_asset.SHEETS.keys()) & selection.keys():
        p.error("Die GLB-Assetstufe gilt für BASIC, Swift, ZERO und DaVinci. Kit-Modelle als Geometrie, Blatt und Vorschau bauen.")
    if not selection:
        p.error("Auswahl ist leer")
    run(selection, a.out, a.cache, stages, a.jobs, a.force, bake=[b for b in a.bake.split(",") if b], gpu=not a.cpu)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
