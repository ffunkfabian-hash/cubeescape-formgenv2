"""Swift-Auswahl, dauerhafte IDs und Wiedergabe der abgenommenen Oberflächen."""
import io
import hashlib
import json
import struct
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np
from PIL import Image

from formgen import geom, model, pipeline, sheet, spec, wood
from formgen.cache import canonical
from formgen.models.weapons import swift_series
from formgen.robot import glb

# Parts, Baugruppen und Anker einschließlich Bewegungen der registrierten Swift-Studien.
APPROVED = {
    "SA01": ("Spindle", "standard", "654076d39ea0a878a403799d415288181b3785775dfc022d88ef77e2cc8125bd"),
    "SB01": ("Reed", "standard", "e11122cc0d8190ae57f4ceece8f7005e115950b1f6c4a8be22496fd509d6d9e7"),
    "SC01": ("Sundown", "wueste", "31bd1d8e32bff18f2f997798d9d35051714b5d5b198d9a979a6ce7d676fad5a9"),
    "SD01": ("Tollgate", "oliv", "69e847c6d9a8f9227ba0886196d9048886cdfaa123393c5b4dd9ec8e63f57508"),
    "SE01": ("Wayfarer", "wayfarer", "5c09eff2f054146a344b5265cdb4aa7baca453b2c132f677da1b9f94c81f7972"),
    "SF01": ("Scrip", "scrip", "50bf234190a67a913558f0999e2a6202d9e0b156449c22757a88aa97325d6fd7"),
    "SG01": ("Switchyard", "switchyard", "07b21b82ad2bac2b17ae76521b2f33586aa90cf06b0ea80e458fdd76a2e734fd"),
    "SH01": ("Kestrel", "kestrel", "b5c9b27642bd8287a6f8e5fe1add3411faa7aca8c1a5b7e07f70af48b3b6d8fe"),
    "SJ01": ("Halo", "elfenbein", "d3f44f08e4521c417643696bbb062a06616f7b945e70e27ca2391df58f26934d"),
    "SK01": ("Rook", "sfumato", "1f0d22debf75c40128e8bf0fccb81d20f9254c9e17f235ce507d1205687bd59b"),
    "SL01": ("Moonwake", "signalrot", "1bf9a738ee6e85126cd9af4551e6ef82f68709725c6e013948721899e24d2728"),
    "SM01": ("Parhelion", "frost", "9b70e83c105189b0f051ee4fc3cae460909c398ebd601b8edc5e841fae6c9c97"),
}


ECHO_STUDIES = {
    "SA02": ("L02", "4298d8e50707bbf57187d3331cf5c60ab3da7539aded41b086a4b8ed1e195ff6"),
    "SB02": ("EA02", "95044d6607eb78414e6edb6c45e25a2355e4e34acd0603f486681b727bd46664"),
    "SC02": ("N02", "18689f6569242732a6fda10fc2f75748bfbcb5e70698de460674eb5fc30cb294"),
    "SD02": ("L02", "1235b4b627400305df6f250b1ff1e368c228d54a06be0e808606f17c94647386"),
    "SE02": ("N02", "58c8f524cac1b5e4404e04dcac899c27122f24e55f4c566e7261c0ad36a5a6c9"),
    "SF02": ("EA02", "b0ef5cc5a9ec95eeaace77b225a587dde426c78fd59c71aca9a5e9c38761c369"),
    "SG02": ("L02", "f62abae6b23c162ef8f9180f73ff6c3ead1e6a3dc48e1f90606d2508b5e74b99"),
    "SH02": ("N02", "5f10642ccd3409d23f98494a8d5798c2e2c74973b5d6d9fe725d7e7b879b7ffa"),
    "SJ02": ("L02", "5de27dd9a1f97aacb1e1a12b659842cc3f5dbbb91f9879644ca250f38d6bff7a"),
    "SK02": ("EA02", "0c730cf8e8a13f05af351d9b6fc8963870ff053af3cb8418a69708a7e5f5efa0"),
    "SL02": ("EA02", "15bbf9a54f5bd3a0b1a5f36acb97895cea7b49712b8e87f30d21a7918ca31f40"),
    "SM02": ("L02", "a0ff2b0f1eb323dcca2720d2dcb6e81f728f458c6c46a96f30f18beb2362d7ee"),
}


class SwiftTests(unittest.TestCase):
    def test_registered_author_models_match_approved_studies(self):
        with patch.object(pipeline, "run") as run:
            self.assertEqual(pipeline.main(["--series", "Swift"]), 0)
        selected = run.call_args.args[0]
        self.assertEqual(list(selected), [f"{sid[:2]}{number:02d}"
                                          for number in range(1, 18) for sid in APPROVED])
        for sid, (name, skin, digest) in APPROVED.items():
            with self.subTest(sheet=sid):
                author = swift_series.SHEETS[sid]
                doc = author.author(None)
                shape = {k: doc[k] for k in ("PARTS", "ASSEMBLIES", "ANCHORS")}
                source = json.loads(author.source_path.read_bytes())
                approved_parts = source["PARTS"]
                details = source.get("DETAILS", [])
                self.assertEqual(doc["PARTS"][:len(approved_parts)], approved_parts)
                split = len(doc["PARTS"]) - len(details)
                self.assertEqual(doc["PARTS"][split:], details)
                additions = doc["PARTS"][len(approved_parts):split]
                self.assertTrue(any(p["id"].startswith("relief_") for p in additions))
                self.assertTrue(all(p["id"].startswith("relief_") or p["asm"] == "sight" for p in additions))
                frames = [p for p in additions if p["asm"] == "sight" and p["shape"] == "frame"]
                self.assertEqual(len(frames), 1)
                self.assertTrue(0 < frames[0]["iw"] < frames[0]["ow"])
                self.assertTrue(0 < frames[0]["ih"] < frames[0]["oh"])
                self.assertTrue(doc["INFO"]["hero_with_sight"])
                self.assertEqual(doc["ANCHORS"]["Socket_Sight"]["part"], "sight_base")
                self.assertEqual(sum(a["id"] == "sight" for a in doc["ASSEMBLIES"]), 1)
                shape["ASSEMBLIES"] = [a for a in doc["ASSEMBLIES"] if a["id"] != "sight"]
                shape["ANCHORS"] = {k:v for k,v in doc["ANCHORS"].items() if k != "Socket_Sight"}
                shape["PARTS"] = approved_parts + details
                self.assertEqual(hashlib.sha256(canonical(shape)).hexdigest(), digest)
                self.assertEqual(doc["INFO"]["id"], sid)
                self.assertEqual(doc["INFO"]["nick"], "Swift-" + name)
                self.assertEqual(doc["INFO"]["num"], "01")
                self.assertEqual(selected[sid]["variant"]["skin"], skin)
                self.assertEqual(sheet.line_skin(model.normalize(doc)), skin)

    def test_registered_scouts_match_the_twelve_approved_kits(self):
        with patch.object(pipeline, "run") as run:
            self.assertEqual(pipeline.main(["--series", "Bacon"]), 0)
        selected = run.call_args.args[0]
        self.assertEqual(list(selected), [sid[:2] + "03" for sid in APPROVED])
        shapes = []
        for sid in selected:
            doc = swift_series.SCOUT_RIFLES[sid].author(None)
            info = doc["INFO"]
            name, skin, _ = APPROVED[sid[:2] + "01"]
            self.assertEqual((info["id"], info["nick"], info["num"], info["type"]),
                             (sid, "Bacon-" + name, "03", "scout_rifle"))
            self.assertEqual(info["provenance"]["source_models"], [sid[:2] + "01", sid[:2] + "02"])
            self.assertEqual((info["signature_skin"], selected[sid]["variant"]["skin"]), (skin, skin))
            shapes.append({k: doc[k] for k in ("PARTS", "ASSEMBLIES", "ANCHORS")})
        self.assertEqual(hashlib.sha256(canonical(shapes)).hexdigest(),
                         "5b0079f010a3dc7fa53209edb73b8e30cafd3c7d41d344fdbe0e4a3319537e45")

    def test_each_pulse_rifle_pairs_with_its_own_line(self):
        outlines = {key: set() for key in ('body', 'tail', 'fore', 'palm')}
        for sid, (name, skin, _) in APPROVED.items():
            echo_id = sid[:2] + "02"
            with self.subTest(sheet=echo_id):
                parent = swift_series.SHEETS[sid].author(None)
                entry = swift_series.SHEETS[echo_id]
                pulse = model.normalize(entry.author(None))
                info = pulse["info"]
                self.assertEqual((info["id"], info["num"], info["variant"]), (echo_id, "02", sid[1]))
                self.assertEqual((info["nick"], info["type"], info["type_de"]),
                                 ("Echo-" + name, "pulse_rifle", "Impulsgewehr"))
                self.assertEqual((entry.skin, sheet.line_skin(pulse)), (skin, skin))
                authored = entry.author(None)
                parts = {part["id"]: part for part in authored["PARTS"]}
                # Typ 01 liefert Name und Palette. Sein Mesh darf den Entwurf nicht bestimmen.
                metadata = {k: parent[k] for k in ("INFO", "ASSEMBLIES")}
                with patch.object(type(entry.parent), "author", return_value=metadata):
                    self.assertEqual(entry.author(None), authored)
                mount = authored["ANCHORS"]["Socket_Sight"]
                self.assertTrue(info["hero_with_sight"])
                self.assertEqual(parts[mount["part"]]["asm"], "sight")
                self.assertEqual(authored["ANCHORS"]["Socket_Hand"]["at"], [0, 0, 0])
                self.assertEqual(entry.make(None)["META"]["name"], "Echo-" + name)
                if echo_id in ECHO_STUDIES:
                    shape = {k: authored[k] for k in ("PARTS", "ASSEMBLIES", "ANCHORS")}
                    self.assertEqual(hashlib.sha256(canonical(shape)).hexdigest(), ECHO_STUDIES[echo_id][1])
                    self.assertEqual(authored["ANCHORS"]["Socket_Reticle"]["part"], "sight_glass")
                    if echo_id == "SA02":
                        self.assertEqual(parts["Spindelhaube"]["shape"], "loft")
                        self.assertTrue(all(parts["Doppelrippe" + str(i)]["mat"] == "dark_metal"
                                            for i in range(2)))
                        continue
                    glass, = glb.materials(entry.skin, ["glass"], palette_alpha=info["palette_alpha"])
                    self.assertEqual(glass["alphaMode"], "BLEND")
                    self.assertEqual(glass["pbrMetallicRoughness"]["baseColorFactor"][3], .12)
                    continue
                self.assertEqual(set(authored["ANCHORS"]), set(parent["ANCHORS"]) | {"Socket_Sight"})
                frame = parts["sight_window"]
                self.assertEqual((frame["asm"], frame["shape"]), ("sight", "frame"))
                self.assertTrue(0 < frame["iw"] < frame["ow"] and 0 < frame["ih"] < frame["oh"])
                self.assertGreater(frame["cu"] - frame["ih"] / 2, mount["at"][1])
                for key, seen in outlines.items():
                    rings = parts[key]["rings"]
                    x0 = rings[0][0][0]
                    y0 = rings[0][0][1]
                    contour = canonical([[[x-x0,y-y0,z] for x,y,z in ring] for ring in rings])
                    self.assertNotIn(contour, seen, key)
                    seen.add(contour)
                anchor = authored["ANCHORS"]["Socket_Muzzle"]
                self.assertEqual(anchor["part"], "lens")
                self.assertEqual(anchor["at"][0], parts["lens"]["rings"][-1][0][0])
                self.assertTrue(all(parts[f"tick{i}_{side}"]["mat"] == "energy"
                                    for i in (1, 2, 3) for side in ("l", "r")))

    def test_registered_revolvers_match_the_approved_static_kits(self):
        self.check_approved_static_type("Knell", "04", "hand_cannon", "Revolver", swift_series.REVOLVERS,
                                        "f1ed76084fb52f77af337b83032b0b0e133aec6dc9a0dc697ce6eb3d3dd01476")
        for sid, source in swift_series.REVOLVERS.items():
            with self.subTest(sheet=sid):
                drum, = (p for p in source.author(None)["PARTS"] if p["id"] == "cylinder")
                self.assertEqual(drum["shape"], "loft")

    def test_registered_pistols_match_the_approved_static_kits(self):
        self.check_approved_static_type("Wisp", "05", "sidearm", "Pistole", swift_series.PISTOLS,
                                        "93181cf2d5431a5ddfcd2a4cca0169fe7d6c9c9df51f5fc7fa10cb6a77d59a72")

    def test_registered_types_06_to_17_match_the_approved_studies(self):
        # Prüfsummen der freigegebenen Studien, je Typ in Familienreihenfolge.
        studies = (
            ("06", "Staccato", "submachine_gun", "Maschinenpistole",
             "0109d999f14734cbda80e2469b9ce50fe09ded1d669ade693027560db0450784"),
            ("07", "Yew", "bow", "Bogen",
             "7b01e1adc3938650c85ab21c6b3b08db08cedc6b9c56a921697be9ee9d4f3f46"),
            ("08", "Thunderclap", "shotgun", "Schrotflinte",
             "bfbf87cae17d7ca9e18e18e535cd04c738edee7097ef507111f9d03613e84f2d"),
            ("09", "Farwatch", "sniper_rifle", "Scharfschützengewehr",
             "7d8f121c478b60a9c62a5deee65b2ad9e8e2508ba8b005eaf1c8ec2c32c2643e"),
            ("10", "Kiln", "fusion_rifle", "Fusionsgewehr",
             "29d417bff52b81ce5ed0f7b93238391202ae67995745ae34386faa30965b50c9"),
            ("11", "Sunspike", "linear_fusion_rifle", "Lineares Fusionsgewehr",
             "fc4951c502a777a4767b73bf6388b25d6857045003bb02ec9cd75066dbc67405"),
            ("12", "Afterglow", "trace_rifle", "Spurgewehr",
             "3aecc3bfaa2c9231b6b277d07010fe6299e49bcac411f46887cf8c34020e86b6"),
            ("13", "Tumbler", "grenade_launcher", "Granatwerfer",
             "9ec5c25a48309fccaf9d81039a00daf3d46fd81ea9b4a855f10c8439603102b5"),
            ("14", "Comet", "rocket_launcher", "Raketenwerfer",
             "c4be5b77da1c14622185873132b49eaa236b9187fe5892aa84d83cfe6c8e4868"),
            ("15", "Drumroll", "machine_gun", "Maschinengewehr",
             "ca2b2a4ca7af3fc3993cfa48c7d61a9c7b4fa086136c0f430af806cefad124f7"),
            ("16", "Gloaming", "sword", "Schwert",
             "bd561ba3d155630b1bfb6dd17c9c8649cd027d1989a5a5567eb8a6a21d661f12"),
            ("17", "Pennant", "glaive", "Glefe",
             "b63f849058f8ee3670bcf23e7c492663001b04a6c1a69cfde0546bf18c3afdfe"),
        )
        for number, name, type_id, type_de, digest in studies:
            with self.subTest(series=name):
                self.check_approved_static_type(name, number, type_id, type_de,
                                                swift_series.STATIC_SERIES[name], digest)

    def check_approved_static_type(self, series_name, number, type_id, type_de, sources, approved_hash):
        with patch.object(pipeline, "run") as run:
            self.assertEqual(pipeline.main(["--series", series_name]), 0)
        selected = run.call_args.args[0]
        self.assertEqual(list(selected), [sid[:2] + number for sid in APPROVED])
        shapes = []
        for sid in selected:
            doc = sources[sid].author(None)
            info = doc["INFO"]
            name, skin, _ = APPROVED[sid[:2] + "01"]
            with self.subTest(sheet=sid):
                self.assertEqual((info["id"], info["nick"], info["num"], info["type"], info["type_de"]),
                                 (sid, series_name + "-" + name, number, type_id, type_de))
                self.assertEqual((info["signature_skin"], selected[sid]["variant"]["skin"]), (skin, skin))
                self.assertTrue(info["provenance"]["static_prop"])
                self.assertTrue(all("move" not in p for p in doc["PARTS"]))
            shapes.append({k: doc[k] for k in ("PARTS", "ASSEMBLIES", "ANCHORS")})
        self.assertEqual(hashlib.sha256(canonical(shapes)).hexdigest(), approved_hash)

    def test_line_reliefs_have_an_inset_on_both_visible_flanks(self):
        rifles = {**swift_series.AUTO_RIFLES, **swift_series.PULSE_RIFLES, **swift_series.SCOUT_RIFLES}
        for sid, entry in rifles.items():
            if sid == "SM02":
                continue  # Der Facettenschliff der Referenz hat seine eigene Prüfung.
            with self.subTest(sheet=sid):
                parts = {p["id"]: p for p in entry.author(None)["PARTS"]}
                if sid == "SA02":
                    for side in ("l", "r"):
                        rim, lens = (parts[f"{key}_{side}"] for key in ("auge", "linse"))
                        self.assertEqual((rim["asm"], lens["asm"]), ("receiver", "receiver"))
                        self.assertGreater(abs(lens["x"]), abs(rim["x"]))
                        self.assertTrue(all(parts[f"takt_{side}{i}"]["mat"] == "energy" for i in range(3)))
                    continue
                prefix = "signet_relief_" if sid in swift_series.SCOUT_RIFLES else "relief_"
                for side in ("l", "r"):
                    rim, seat = (parts[f"{prefix}{key}_{side}"] for key in ("rim", "seat"))
                    self.assertEqual(rim["pts"], seat["pts"])
                    self.assertEqual(rim["cuts"][0]["x"], rim["x"])
                    self.assertGreater(rim["cuts"][0]["w"], rim["w"])
                    self.assertGreater(abs(rim["x"]) + rim["w"]/2, abs(seat["x"]) + seat["w"]/2)
                    self.assertTrue(any(p["id"].startswith(prefix) and p["id"].endswith(side)
                                        and p["shape"] == "hull" for p in parts.values()))
                self.assertEqual(parts[prefix + "rim_l"]["x"], -parts[prefix + "rim_r"]["x"])

    def test_echo_controls_keep_the_reference_profiles(self):
        from formgen.models.weapons.swift_series import controls, pulse_studies
        from formgen.models.weapons import extended_sheets, volt02
        kit = controls.profiles()
        for sid, entry in swift_series.PULSE_RIFLES.items():
            with self.subTest(sheet=sid):
                doc = entry.author(None)
                if sid in ECHO_STUDIES:
                    donor = ECHO_STUDIES[sid][0]
                    source_sheets = extended_sheets.SHEETS if donor == "EA02" else volt02.SHEETS
                    reference = json.loads(canonical(source_sheets[donor].author(None)))
                    for assembly in ("grip_controls", "ammo"):
                        self.assertEqual([p for p in doc["PARTS"] if p["asm"] == assembly],
                                         [p for p in reference["PARTS"] if p["asm"] == assembly])
                    for socket in ("Socket_Hand", "Socket_MagWell"):
                        self.assertEqual(doc["ANCHORS"][socket], reference["ANCHORS"][socket])
                    continue
                parts = {p["id"]: p for p in doc["PARTS"]}
                family = pulse_studies.FINISH[sid[1]][-1]
                source = kit[family]
                anchor = doc["ANCHORS"]["Socket_MagWell"]
                shift = np.asarray(anchor["at"][:2]) - source["origin"]
                self.assertEqual(anchor["part"], "magazine")
                self.assertEqual(anchor["at"][0] > 0, family == "BASIC")
                for offsets, templates in (([0, 0], kit["grip"]), (shift, source["magazine"])):
                    for template in templates:
                        part = parts[template["id"]]
                        self.assertEqual(part["w"], template["w"])
                        np.testing.assert_allclose(part["pts"], np.asarray(template["pts"])+offsets,
                                                   atol=.0011)

    def test_parhelion_has_a_folded_crystal_and_recessed_display(self):
        parts = {p["id"]: p for p in swift_series.SHEETS["SM02"].author(None)["PARTS"]}
        for side in ("l", "r"):
            faces = [np.asarray(parts[f"facet{i}_{side}"]["points"][:3]) for i in (1, 2)]
            self.assertEqual(len(set(map(tuple, faces[0])) & set(map(tuple, faces[1]))), 2)
            normals = [np.cross(b-a, c-a) for a,b,c in faces]
            cosine = np.dot(*normals) / (np.linalg.norm(normals[0]) * np.linalg.norm(normals[1]))
            self.assertLess(abs(cosine), np.cos(np.radians(15)))
            rim, glass = (parts[f"window_{key}_{side}"] for key in ("rim", "glass"))
            self.assertEqual(rim["cuts"][0]["pts"], glass["pts"])
            self.assertGreater(abs(rim["x"]) + rim["w"]/2, abs(glass["x"]) + glass["w"]/2)

    def test_procedural_echo_housing_has_no_open_side_gap(self):
        # Diese vier Loft-Konturen gehören zum Studiengenerator. Die freigegebenen
        # Registermodelle besitzen eigene Gehäuse und werden gegen ihre Studien geprüft.
        expected = {"tail", "body", "fore", "palm"}
        for parent_id, parent in swift_series.AUTO_RIFLES.items():
            sid = parent_id[:2] + "02"
            parts = swift_series.EchoSheet(sid, parent=parent).author(None)["PARTS"]
            housings = [part for part in parts if part["id"] in expected]
            self.assertCountEqual([part["id"] for part in housings], expected, sid)
            contours = [
                [(ring[0][0], min(p[1] for p in ring), max(p[1] for p in ring))
                 for ring in part["rings"]]
                for part in housings
            ]
            # Zwischen zwei Querschnitten sind beide Silhouettenkanten geradlinig.
            # Auch an den Übergängen der überlappenden Schalen prüfen.
            knots = sorted({x for contour in contours for x, _, _ in contour})
            probes = set(knots) | {(a + b) / 2 for a, b in zip(knots, knots[1:])}
            self.assertGreater(len(knots), 1, sid)
            for x in sorted(probes):
                with self.subTest(sheet=sid, x=x):
                    spans = []
                    for contour in contours:
                        for a, b in zip(contour, contour[1:]):
                            if a[0] <= x <= b[0]:
                                t = (x - a[0]) / (b[0] - a[0])
                                spans.append(tuple(a[i] + t * (b[i] - a[i]) for i in (1, 2)))
                                break
                    self.assertTrue(spans)
                    ordered = sorted(spans)
                    top = ordered[0][1]
                    for low, high in ordered[1:]:
                        self.assertLessEqual(low, top)
                        top = max(high, top)

    def test_new_rifles_keep_the_swift_front_and_game_socket(self):
        for sid, reference in (("SJ01", "SA01"), ("SK01", "SG01"), ("SL01", "SA01"), ("SM01", "SH01")):
            with self.subTest(sheet=sid):
                design = swift_series.SHEETS[sid].author(None)
                source = swift_series.SHEETS[reference].author(None)
                front = {p["id"]: p for p in design["PARTS"] if p["asm"] == "barrel"}
                expected = {p["id"]: p for p in source["PARTS"] if p["asm"] == "barrel"}
                self.assertEqual(front, expected)
                self.assertEqual(design["ANCHORS"]["Socket_Muzzle"], source["ANCHORS"]["Socket_Muzzle"])

    def test_full_catalog_includes_all_registered_designs(self):
        from formgen import variants
        from formgen.models.weapons.authored import AUTHORED
        with patch.object(pipeline, "run") as run:
            self.assertEqual(pipeline.main(["--all-weapons"]), 0)
        self.assertEqual(set(run.call_args.args[0]), set(variants.sheets()) | set(AUTHORED))
        for sid, number in (("ZA01", "01"), ("ZA02", "01"), ("ZA03", "02"), ("DA01", "01"), ("DA02", "02"), ("DA03", "03"),
                           ("DA04", "04")):
            author = AUTHORED[sid].author(None)
            self.assertEqual((author["INFO"]["id"], author["INFO"]["num"]), (sid, number))

    def test_pipeline_writes_and_restores_indexed_wood_asset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out = root / "out"
            args = (pipeline.select(["SF01"]), out, root / "cache")
            options = dict(stages=("geometry", "asset"), snap=root, log=lambda _: None)
            pipeline.run(*args, **options)
            target = out / "assets/SF01.glb"
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            index = json.loads((out / "assets/index.json").read_text())["assets"]["SF01"]
            self.assertEqual((index["sha256"], index["skin"]), (digest, "scrip"))
            self.assertGreater(index["triangles"], 0)
            target.unlink()
            _, timing = pipeline.run(*args, **options)
            self.assertEqual(timing["stages"]["asset"]["cached"], 1)
            self.assertEqual(hashlib.sha256(target.read_bytes()).hexdigest(), digest)

    def test_grain_repeats_like_the_glb_outside_the_texture_tile(self):
        image = np.asarray(Image.open(io.BytesIO(wood.texture("#B07A4D"))))
        height, width = image.shape[:2]
        shell = np.array([0xB0, 0x7A, 0x4D])
        for x, y, tile_u, tile_v in [(512, 348, 0, -1), (12, 4, -2, 1), (1000, 500, 3, 0)]:
            u, v = (x + 0.5) / width + tile_u, (y + 0.5) / height + tile_v
            raster_color = np.clip(shell * wood.grain(u, v), 0, 255).astype("uint8")
            np.testing.assert_array_equal(raster_color, image[y, x])

    def test_wood_is_present_in_the_export_and_palette(self):
        doc = geom.evaluate(model.normalize(swift_series.SHEETS["SE01"].author(None)))
        result = spec.build(doc)
        spec.validate(result)
        self.assertIn("Holzmaserung", result["textures"]["source"])
        self.assertEqual(next(p for p in result["palette"] if p["id"] == "standard")["swatches"][0], "#B07A4D")
        self.assertIn("background:#B07A4D", sheet.materials_html(doc))
        raw = glb.build(doc, "wayfarer", shell_texture=wood.texture("#B07A4D"))
        size = struct.unpack_from("<I", raw, 12)[0]
        export = json.loads(raw[20:20+size])
        shell = next(i for i, mat in enumerate(export["materials"]) if mat["name"] == "shell")
        self.assertIn("baseColorTexture", export["materials"][shell]["pbrMetallicRoughness"])
        self.assertEqual(export["images"][0]["mimeType"], "image/png")
        for mesh in export["meshes"]:
            for primitive in mesh["primitives"]:
                self.assertEqual(primitive["material"] == shell, "TEXCOORD_0" in primitive["attributes"])
