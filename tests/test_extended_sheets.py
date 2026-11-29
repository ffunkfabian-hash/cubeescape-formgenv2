"""0.61 Showcase: EXTENDED EA01–EA17 und die Linien EB–EN als Blätter über den Kit-Weg der Pipeline."""
from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import patch

from formgen import ballon, extended, extended_lines, geom, model, pipeline, spec
from formgen.models.weapons import extended_sheets
from formgen.models.weapons.authored import AUTHORED, EXTENDED, SERIES


class RegisterTests(unittest.TestCase):
    def test_every_line_times_every_model_once(self):
        letters = ["A", *(e["letter"] for e in extended_lines.load())]
        self.assertEqual(len(EXTENDED), len(letters) * 17)
        self.assertEqual(EXTENDED[:17], tuple(extended.SHEETS[k] for k in extended_lines.KEYS))   # Linie A = vergebene IDs EA01 … EA17
        self.assertEqual(set(EXTENDED), set(extended_lines.sheets()) | set(EXTENDED[:17]))
        self.assertFalse(set(EXTENDED) & {sid for ids in SERIES.values() for sid in ids})
        self.assertNotIn("EA18", EXTENDED)                                                          # e18 Trestle mit Linie T gelöscht (0.61)

    def test_sheet_skin_is_the_line_skin(self):
        lines = {e["letter"]: e["skin"] for e in extended_lines.load()}
        self.assertEqual(AUTHORED["EA05"].skin, "standard")
        self.assertEqual({sid: AUTHORED[sid].skin for sid in ("EB01", "EN17")}, {"EB01": lines["B"], "EN17": lines["N"]})
        self.assertEqual(pipeline.select(["EB04"])["EB04"]["variant"]["skin"], lines["B"])
        self.assertEqual(pipeline.select(["BA01", "VA01"])["VA01"]["variant"]["skin"], "standard")

    def test_series_choice_selects_the_reihe_or_one_line(self):
        for choice, first, count in (("EXTENDED", "EA01", 221), ("EXTENDED-C", "EC01", 17)):
            with self.subTest(choice=choice), patch.object(pipeline, "run") as run:
                self.assertEqual(pipeline.main(["--series", choice]), 0)
                ids = list(run.call_args.args[0])
                self.assertEqual((ids[0], len(ids)), (first, count))
        self.assertNotIn("EA01", pipeline.select())                                                 # Standardlauf bleibt BASIC


class SheetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            cls.snap = ballon.snapshot()
        except ballon.BallonError as error:
            raise unittest.SkipTest(str(error)) from error

    def test_spec_carries_number_type_line_and_nick(self):
        for sid, nick, number, name in (("EA01", "Spearhead", "01", "Automatikgewehr"), ("EC12", "Shuttle Bracket", "12", "Spurgewehr")):
            with self.subTest(sid=sid):
                doc = AUTHORED[sid].author(self.snap)
                result = spec.build(geom.evaluate(model.normalize(doc)))
                self.assertEqual(result["sheet"], {"id": sid, "file": f"{sid}.dc.html", "variant": sid[1], "number": number,
                                                        "nick": nick, "fid": f"EXTENDED-{number}"})
                self.assertEqual(result["weapon"]["name_de"], name)
                self.assertEqual(AUTHORED[sid].make(self.snap)["PARTS"], extended_lines.vary(sid, self.snap)[0]["PARTS"])   # dieselbe Form wie die Skizze

    def test_pipeline_builds_geometry_and_spec_and_reuses_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            out, cache = Path(tmp) / "out", Path(tmp) / "cache"
            args = dict(stages=["geometry", "specs"], snap=self.snap, log=lambda _: None)
            pipeline.run(pipeline.select(["EB04"]), out, cache, **args)
            built = json.loads((out / "specs/EB04.spec.json").read_text())
            self.assertEqual((built["sheet"]["id"], built["sheet"]["nick"]), ("EB04", "Sledge Plumb Line"))
            self.assertEqual(built["source"]["path"], "formgen/models/extended/e04_sledge.py")
            _, reuse = pipeline.run(pipeline.select(["EB04"]), out, cache, **args)
            self.assertEqual(reuse["built"], 0)


if __name__ == "__main__":
    unittest.main()
