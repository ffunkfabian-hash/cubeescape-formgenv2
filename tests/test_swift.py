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

# Parts, Baugruppen und Anker einschließlich Bewegungen, aus den acht freigegebenen Studien.
APPROVED = {
    "SA01": ("Spindle", "standard", "b9c67eeb7f499bc0279468e916470acaa7faeb023500c02a5e3c03d2457827ac"),
    "SB01": ("Reed", "standard", "27e7fd0646558b12d6ebce55c162e99ec4f8cbae63fdd858e427d7b17bb677fb"),
    "SC01": ("Sundown", "wueste", "f829915cc700186df82b03d22a7818ccaa11bfeb07b02b982c4bd9a49394f7d4"),
    "SD01": ("Tollgate", "oliv", "06396ff6b773febf6b00459a7e00d33a300372677d78f1424ea2a8acbbe86141"),
    "SE01": ("Wayfarer", "wayfarer", "d514542e929f59809c997c900cad240cfe074a41100f586b507483a567f28dd9"),
    "SF01": ("Scrip", "scrip", "eeb8883298a7159dc9234eb6fc004880e7a513e5114a5cc11fdd197600c66215"),
    "SG01": ("Switchyard", "switchyard", "bdc8d73e909e5d54d10b82497eba2aec4c638104bddab799811cfddf96a01b81"),
    "SH01": ("Kestrel", "kestrel", "4ca4d896edc7b1ef439ffa4d0705c59ca5fa10a214e452b5c6ae7dc2cd76cfa7"),
}


class SwiftTests(unittest.TestCase):
    def test_registered_author_models_match_approved_studies(self):
        with patch.object(pipeline, "run") as run:
            self.assertEqual(pipeline.main(["--series", "Swift"]), 0)
        selected = run.call_args.args[0]
        self.assertEqual(list(selected), list(APPROVED))
        for sid, (name, skin, digest) in APPROVED.items():
            with self.subTest(sheet=sid):
                author = swift_series.SHEETS[sid]
                doc = author.author(None)
                shape = {k: doc[k] for k in ("PARTS", "ASSEMBLIES", "ANCHORS")}
                self.assertEqual(hashlib.sha256(canonical(shape)).hexdigest(), digest)
                self.assertEqual(doc["INFO"]["id"], sid)
                self.assertEqual(doc["INFO"]["nick"], "Swift-" + name)
                self.assertEqual(doc["INFO"]["num"], "01")
                self.assertEqual(selected[sid]["variant"]["skin"], skin)
                self.assertEqual(sheet.line_skin(model.normalize(doc)), skin)

    def test_full_catalog_includes_all_registered_designs(self):
        from formgen import variants
        from formgen.models.weapons.authored import AUTHORED
        with patch.object(pipeline, "run") as run:
            self.assertEqual(pipeline.main(["--all-weapons"]), 0)
        self.assertEqual(set(run.call_args.args[0]), set(variants.sheets()) | set(AUTHORED))
        for sid, number in (("ZA01", "01"), ("ZA02", "01"), ("ZA03", "02"), ("DA01", "01")):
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
