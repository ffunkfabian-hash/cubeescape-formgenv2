"""Serie DaVinci: DaVinci-01 „Linea“ (0.52 „Atelier“, Skin „Sfumato“), DaVinci-02 „Terzina“ (0.79 „Triplet“, Skin „Sanguigna“),
DaVinci-03 „Cannocchiale“ (0.80 „Vantage“, Skin „Bronzo“) und DaVinci-04 „Anello“ (0.81 „Signet“, Skin „Porpora“), eigene Modelle im
BALLON-Kit-Vokabular mit je einem Signature-Skin.

DA02 prüft dieselben Familienregeln wie DA01, dazu die Kassette als eine Farbfläche und die drei offenen Taktfenster (eigene Geometrie-
prüfung, weil `extended.side_mask` Querzylinder als Scheiben zeichnet). Für DA01:

Prüft ohne Blender: Felder, IDs und eigenes Blattpräfix; Anker/Weltpunkte (BALLONs `variant.problems` als Orakel); Budgets; Visierlinie;
eigene Silhouette gegen BASIC-01 und alle EXTENDED; Zusammenhang; die beiden Leitmerkmale (Linea mit genau einem Schrägwinkel,
Vesica-Schlossplatte mit Kern an der Spitze statt in der Mitte); geschlossener Negativraum im Daumenlochschaft; gestaltete Querschnitte;
Magazin vor dem Bügel; Detaildichte und Klarheit im Band der Langwaffen (Kanon-Messblock 0.42.2); Rollenanteile und Kontraste des Skins;
Exportstempel ohne Blender. Jede Regel mit Gegenprobe, die aus dem erwarteten Grund anschlägt.
"""
import copy
import importlib
import json
import math
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest

import numpy as np
from scipy import ndimage

from formgen import ballon, davinci, extended, extended_lines, kanon

try:
    SNAP = ballon.snapshot()
except ballon.BallonError as error:   # z. B. Cloud ohne BALLON-Checkout
    SNAP, REASON = None, str(error)
else:
    REASON = ""

IOU_MAX = 0.85                 # Vorgabe Kanon › 2: Seiten-IoU < 0,85 gegen BASIC-NN und jedes EA gleicher Größenklasse
SIGHT_RANGE = (60.0, 80.0)     # Vorgabe Visier-Standard
FRAME = dict(lo=(-420.0, -200.0), size=(1700, 600))   # A: Rahmen für Langwaffen bis f 1280 (EA09, EA11)
SLOPE_DEG = 18.0               # A: der eine Schrägwinkel der Linea
# Kanon-Messblock 0.42.2, Klasse Langwaffe: Grenze Achsen (unteres Quartil), Minimum Richtungen, Teile, Formen, Rundkörper, Rollen, Quader max
BAND = dict(axis=0.66, dirs=0.67, parts=36, forms=41, round=0.22, mats=11, boxy=0.37)


def lights(parts):
    return sorted(p["id"] for p in parts if p["mat"] == "energy")


def accent_functions(parts):
    return sorted({p["id"].removesuffix("_r") for p in parts if p["mat"] == "accent" and p.get("move") and p["asm"] != "sight"})


def graphics(parts):
    """Grafikbänder: Aufdrucke (decal) ohne Schrift und Akzentteile ohne Bewegung außerhalb des Visiers."""
    return sorted(p["id"] for p in parts if p["shape"] != "text" and p["asm"] != "sight"
                  and (p["mat"] == "decal" or (p["mat"] == "accent" and not p.get("move"))))


def slant_angles(parts, longer=40.0):
    """Winkel aller langen Seitenkanten (≥ 40 mm, die Leitlinien; Fasen und Griffrücken BGM-1 sind kürzer), die weder waagerecht noch
    senkrecht sind (Toleranz wie kanon.clarity); gerundet auf 1°."""
    return {round(a) for a, n in kanon._edges(parts) if n >= longer and min(a % 90, 90 - a % 90) >= kanon.AXIS_DEG}


def boxy(p):
    """Wie test_extended_streuung.test_shaped_sections: Querprofil mit < 1,5 mm Breitenänderung oder Seitenprofil ohne Fasen-/Einzugs-
    schnitt (xprof/plan) bzw. mit Radius < R_MID gilt als Quader."""
    shaped = [q for q in p.get("cuts") or () if q.get("shape") in ("xprof", "plan")]
    return not shaped or p.get("bevel", 0) < 3.0


@unittest.skipIf(SNAP is None, REASON)
class TestDaVinci01(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = davinci.load("d01", SNAP)
        cls.parts = cls.data["PARTS"]
        cls.ids = {p["id"]: p for p in cls.parts}
        cls.basic = extended.load_basic("01", SNAP)
        sys.path.insert(0, str(SNAP))
        try:
            cls.mod = importlib.import_module(davinci.module_name("d01"))
            cls.c = {k: getattr(cls.mod, k) for k in ("TOP", "SPLIT", "SLOPE", "VES", "CORE_C", "CORE_R", "HALF", "HOLE", "F_REAR")}
        finally:
            sys.path.remove(str(SNAP))
            extended._purge((davinci.module_name("d01"),))

    # ---------------------------------------------------------------- Felder, IDs, Serie
    def test_fields_and_ids(self):
        for k in ("META", "PARTS", "ASSEMBLIES", "ANCHORS", "POINTS", "ACTIONS"):
            self.assertIn(k, self.data)
        meta = self.data["META"]
        self.assertEqual((meta["id"], meta["series"], meta["type"]), ("DAVINCI-01", "DaVinci", "auto_rifle"))
        self.assertEqual(len(self.ids), len(self.parts), "Teil-IDs doppelt")
        asms = {a["id"] for a in self.data["ASSEMBLIES"]}
        self.assertEqual(asms, {a["id"] for a in self.basic["ASSEMBLIES"]}, "Baugruppen wie die Familie")
        self.assertEqual({p["asm"] for p in self.parts} - asms, set())
        for p in self.parts:
            if p.get("parent_part"):
                self.assertIn(p["parent_part"], self.ids, p["id"])

    def test_own_series_and_sheet_id(self):
        """Nutzerentscheid 27.11.2026: eigene Serie. Präfix D, kein Zusammenstoß mit BASIC (B…), EXTENDED (E…) und Robotern (R…)."""
        import re
        from formgen import variants
        self.assertEqual(davinci.sheet_id("d01"), "DA01")
        self.assertEqual(self.data["META"]["sheet_id"], "DA01")
        self.assertEqual(set(davinci.SHEETS), set(davinci.MODELS))
        self.assertEqual(set(davinci.SKINS), set(davinci.MODELS))
        self.assertTrue(all(re.fullmatch(davinci.SHEET_PATTERN, s) for s in davinci.SHEETS.values()))
        self.assertFalse(set(davinci.MODELS) & set(extended.MODELS), "nicht im EXTENDED-Register")
        others = set(extended.SHEETS.values()) | set(variants.sheets())
        self.assertFalse(set(davinci.SHEETS.values()) & others)
        self.assertFalse(re.fullmatch(davinci.SHEET_PATTERN, "EA01"))   # Gegenprobe: EXTENDED-Blatt passt nicht ins Muster
        self.assertEqual(kanon.klasse("DA01"), "Langwaffe")

    def test_anchors_points_actions(self):
        A = self.data["ANCHORS"]
        for name in ("Socket_Hand", "Socket_SupportHand", "Socket_Muzzle", "Socket_MagWell", "Socket_Charge", "Socket_Eye"):
            self.assertIn(name, A)
            self.assertIn(A[name]["part"], self.ids, name)
        self.assertEqual(tuple(A["Socket_Hand"]["at"]), (0, 0, 0))
        for k, v in self.data["ACTIONS"].items():
            for pid in v["keys"]:
                self.assertIn("move", self.ids[pid], f"{k}: {pid} ohne Bewegung")
        sys.path.insert(0, str(SNAP))
        try:
            variant = importlib.import_module("basic.variant")
            self.assertEqual(variant.problems(variant.as_module(copy.deepcopy(self.data))), [])
        finally:
            sys.path.remove(str(SNAP))
            extended._purge()

    def test_family_interfaces(self):
        self.assertEqual((self.ids["grip"]["mat"], self.ids["grip"]["iface"]), ("rubber", "BGM-1"))
        self.assertEqual(self.ids["mag_well"]["iface"], "BMW-R")
        self.assertEqual(self.ids["muzzle"]["iface"], "BMZ-15")
        self.assertEqual(self.ids["rail"]["iface"], "BRI-22")
        self.assertEqual(self.ids["handguard"]["mat"], "graphite")
        self.assertEqual(self.ids["upper"]["mat"], "shell")

    # ---------------------------------------------------------------- Budgets, Visier, Silhouette, Zusammenhang
    def test_budgets(self):
        self.assertLessEqual(len(lights(self.parts)), 3, lights(self.parts))
        self.assertLessEqual(len(accent_functions(self.parts)), 3, accent_functions(self.parts))
        self.assertEqual([p["id"] for p in self.parts if p["shape"] == "text"], ["text_r"])
        self.assertEqual(graphics(self.parts), ["linea_band"])
        extra = self.parts + [dict(self.ids["linea_band"], id="chevron", mat="accent")]   # Gegenprobe: zweites Grafikelement
        self.assertEqual(graphics(extra), ["chevron", "linea_band"])

    def test_sight_line(self):
        bore = self.ids["barrel"]["c"][0]
        eye = self.data["ANCHORS"]["Socket_Eye"]["at"][1]
        self.assertTrue(SIGHT_RANGE[0] <= eye - bore <= SIGHT_RANGE[1], eye - bore)
        self.assertEqual(bore, 106)

    def test_own_silhouette(self):
        """Eigene Form gegen BASIC-01 und alle EXTENDED (Kanon › 2); Gegenprobe: BA01 gegen sich selbst."""
        own = {"BA01": extended.side_iou(self.basic["PARTS"], self.parts)}
        for key in extended.MODELS:   # gleiche Größenklasse (Kanon › 2); Nahkampfwaffen sprengen den Messrahmen
            if kanon.klasse(extended.sheet_id(key)) == "Langwaffe":
                own[extended.sheet_id(key)] = extended.side_iou(extended.load(key, SNAP)["PARTS"], self.parts, **FRAME)
        self.assertLess(max(own.values()), IOU_MAX, max(own.items(), key=lambda kv: kv[1]))
        self.assertGreaterEqual(extended.side_iou(self.basic["PARTS"], self.basic["PARTS"]), 0.99)

    def test_no_floating_parts(self):
        self.assertEqual(len(extended.components(self.parts)), 1, extended.components(self.parts)[1:])
        moved = copy.deepcopy(self.parts)   # Gegenprobe: Kernrahmen 40 mm nach außen → eigene Gruppe
        next(p for p in moved if p["id"] == "core_frame").update(a0=60, a1=63)
        self.assertGreater(len(extended.components(moved)), 1)

    def test_proportions(self):
        f = [b for p in self.parts if (b := extended.bounds(p))]
        length = max(b[1][0] for b in f) - min(b[0][0] for b in f)
        self.assertAlmostEqual(length / 1000, self.data["META"]["reference_length_m"], delta=0.005)

    # ---------------------------------------------------------------- Leitmerkmale
    def test_linea(self):
        """Eine gerade Oberlinie: Schale, Schaft und Nasenkappe enden oben auf TOP; genau ein Schrägwinkel (18°) in allen Seitenkanten
        der tragenden Körper, gespiegelt um den Griff. Gegenprobe: ein zweiter Winkel (Schaftrücken fällt um 10 mm) wird gemeldet."""
        top = self.c["TOP"]
        for pid in ("upper", "stock", "nose_cap"):
            self.assertEqual(max(u for _, u in self.ids[pid]["pts"]), top, pid)
        main = [self.ids[pid] for pid in ("upper", "lower", "handguard", "nose_cap", "stock")]
        angles = slant_angles(main)
        self.assertEqual(angles, {round(SLOPE_DEG), round(180 - SLOPE_DEG)})   # Nase steigt nach vorn, Strebe nach hinten, gespiegelt
        self.assertAlmostEqual(math.degrees(math.atan(self.c["SLOPE"])), SLOPE_DEG)
        bent = copy.deepcopy(main)
        stock = bent[-1]
        stock["pts"] = [(f, u - 10 if f == min(q[0] for q in stock["pts"]) and u == top else u) for f, u in stock["pts"]]
        self.assertNotEqual(slant_angles(bent) - slant_angles(main), set())

    def test_vesica_and_core(self):
        """Schlossplatte ist ein Spitzoval (spitze Enden, symmetrisch); der Kern sitzt an der vorderen Spitze, nicht in der Mitte (Runde 1:
        mittig las es sich als Auge). Gegenprobe: Kern in die Mitte gesetzt."""
        v, core = self.c["VES"], self.c["CORE_C"]
        pts = self.ids["plate_l"]["pts"]
        fs = [f for f, _ in pts]
        self.assertAlmostEqual(min(fs), v["fc"] - v["length"] / 2, delta=0.01)
        self.assertAlmostEqual(max(fs), v["fc"] + v["length"] / 2, delta=0.01)
        self.assertAlmostEqual(max(u for _, u in pts) - v["uc"], v["uc"] - min(u for _, u in pts), delta=0.01)

        def eye_like(c):
            return abs(c[0] - v["fc"]) < 0.3 * v["length"]
        self.assertFalse(eye_like(core))
        self.assertTrue(eye_like((v["fc"], v["uc"])))
        self.assertLess(abs(core[0] - (v["fc"] + v["length"] / 2)), self.c["CORE_R"] + 3, "Plattenspitze unter dem Rahmen")
        self.assertEqual(lights([self.ids["core_glow"]]), ["core_glow"])
        self.assertGreater(self.ids["core_glow"]["a1"], 0, "Kern links (Blickfang zur Hero-Kamera)")

    def test_thumbhole_closed(self):
        """Negativraum: der Durchbruch im Schaft ist ringsum geschlossen (Schleife), mindestens 8 000 mm². Gegenprobe: Strebe weg."""
        def enclosed(parts):
            mask = extended.side_mask(parts)
            labels, n = ndimage.label(~mask)
            border = set(labels[0]) | set(labels[-1]) | set(labels[:, 0]) | set(labels[:, -1])
            return max([int((labels == i).sum()) for i in range(1, n + 1) if i not in border] or [0])
        self.assertGreater(enclosed(self.parts), 8000)
        open_stock = copy.deepcopy(self.parts)
        s = next(p for p in open_stock if p["id"] == "stock")
        s["pts"] = [(f, max(u, 40)) for f, u in s["pts"]]   # Strebe gekappt: Schleife unten offen
        self.assertLess(enclosed(open_stock), 8000)

    def test_shaped_sections(self):
        ids = ("upper", "lower", "handguard", "nose_cap", "stock")
        self.assertEqual([pid for pid in ids if boxy(self.ids[pid])], [])
        self.assertTrue(boxy(dict(self.ids["upper"], cuts=[])))   # Gegenprobe: Schale ohne Fasen/Verjüngung

    def test_magazine_ahead_of_guard(self):
        guard = max(f for f, _ in self.ids["trigger_guard"]["pts"])
        mag = min(f for f, _ in self.ids["magazine"]["pts"])
        self.assertGreater(mag, guard)

    def test_detail_and_clarity_in_band(self):
        row = {**kanon.detail(self.parts), **kanon.clarity(self.parts)}
        problems = [k for k in ("axis", "dirs", "parts", "forms", "round", "mats") if row[k] < BAND[k]]
        problems += ["boxy"] if row["boxy"] > BAND["boxy"] else []
        self.assertEqual(problems, [], row)
        slabs = [dict(self.ids["upper"], id=f"slab{i}", shape="box", f0=0, f1=10, u0=0, u1=10, w=10) for i in range(80)]
        self.assertGreater(kanon.detail(self.parts + slabs)["boxy"], BAND["boxy"])   # Gegenprobe: Plattenhaufen

    def test_source_hash(self):
        a = davinci.source("d01", SNAP)
        self.assertEqual(a, davinci.source("d01", SNAP))
        self.assertIn("formgen/models/davinci/d01_davinci.py", a["files"])
        self.assertIn("basic/common.py", a["files"])
        self.assertNotIn("basic/pilot/w01_auto_rifle_v21.py", a["files"], "kein Umbau von BASIC-01")
        self.assertFalse(any("models/extended" in f for f in a["files"]), "kein Umbau von EXTENDED-01")

    def test_snapshot_released(self):
        self.assertFalse(any(n == "basic" or n.startswith("basic.") for n in sys.modules))
        self.assertNotIn(str(SNAP), sys.path)


@unittest.skipIf(SNAP is None, REASON)
class TestSfumato(unittest.TestCase):
    """Signature-Skin: Hauptfarbe dominiert, Sekundärfarbe deutlich, Akzent sparsam, Leuchte hebt sich ab (Kanon › 5: zwei größte Rollen
    ≥ ΔE 10, Leuchtrolle ≥ ΔE 25 zur Schale)."""

    @classmethod
    def setUpClass(cls):
        cls.parts = davinci.load("d01", SNAP)["PARTS"]
        with (davinci.ROOT / "skins.toml").open("rb") as stream:
            cls.skins = tomllib.load(stream)["skins"]
        cls.style = cls.skins["sfumato"]

    def test_declared(self):
        self.assertEqual(davinci.SKINS["d01"], "sfumato")
        self.assertTrue(self.style["formgen"])
        self.assertIn("sfumato", extended_lines.skins(), "auch als Finish frei wählbar")

    def test_shares_and_contrast(self):
        shares = extended_lines.role_shares(self.parts)
        ranked = sorted(shares, key=shares.get, reverse=True)
        self.assertEqual(ranked[0], "shell")
        self.assertGreaterEqual(shares["shell"], 0.5, "Hauptfarbe dominiert")
        self.assertGreaterEqual(shares["graphite"] + shares.get("anodized", 0), 0.15, "Sekundärfarbe Elfenbein deutlich")
        self.assertLessEqual(shares.get("accent", 0) + shares.get("trim", 0), 0.05, "Akzent sparsam")
        r = self.style["roles"]
        self.assertGreaterEqual(extended_lines.delta_e(r["shell"], r["graphite"]), 10)
        self.assertGreaterEqual(extended_lines.delta_e(r["energy"], r["shell"]), 25)
        ivory = [dict(p, mat="graphite") if p["id"] == "stock" else p for p in self.parts]   # Gegenprobe: Elfenbein-Schaft (Runde 2)
        self.assertLess(extended_lines.role_shares(ivory)["shell"], 0.5)

    def test_finish(self):
        s = davinci.skin("sfumato")
        self.assertEqual(s["anodized"], {"color": "#E4D9C3", "rough": 0.38, "metal": 0.0})
        self.assertEqual(s["shell"]["color"], self.style["roles"]["shell"])
        self.assertGreater(s["trim"]["metal"], 0.9)
        self.assertLess(s["trim"]["rough"], s["shell"]["rough"], "gebürsteter Champagner glänzt mehr als die Beschichtung")
        std = davinci.skin("standard")
        self.assertEqual(std["anodized"]["metal"], 0.6, "ohne finish gilt die Rolle")


def _inside(poly, pt) -> bool:
    """Punkt im Polygon (Strahlverfahren), Seitenprojektion (f, u)."""
    f, u = pt
    hit = False
    for (f0, u0), (f1, u1) in zip(poly, poly[1:] + poly[:1]):
        if (u0 > u) != (u1 > u) and f < f0 + (u - u0) * (f1 - f0) / (u1 - u0):
            hit = not hit
    return hit


def port_open(parts, c, clear, rim=12) -> bool:
    """Ein Fenster ist offen, wenn ein Querzylinder-Schnitt das Gehäuse ganz durchdringt und kein Teil den Kreis mit Radius `clear` um
    die Mitte deckt: geprüft an der Mitte und an `rim` Punkten auf dem Kreisrand; ein Querzylinder deckt einen Punkt nur zwischen r_in
    und r (Ring), alle übrigen Formen über ihre Seitenpolygone. Eigener Weg, weil `extended.side_mask` Querzylinder als volle Scheiben
    zeichnet und Zylinderschnitte nicht als Durchbruch zählt (Befund 0.79)."""
    upper = next(p for p in parts if p["id"] == "upper")
    if not any(q.get("shape") == "cyl" and q.get("axis") == "x" and tuple(q["c"]) == tuple(c) and q["r"] >= clear
               and q["a0"] <= -upper["w"] / 2 and q["a1"] >= upper["w"] / 2 for q in upper.get("cuts") or ()):
        return False
    probes = [tuple(c)] + [(c[0] + clear * math.cos(2 * math.pi * k / rim), c[1] + clear * math.sin(2 * math.pi * k / rim))
                           for k in range(rim)]
    for p in parts:
        if p["id"] == "upper":
            continue
        for q in (p["items"] if p.get("shape") == "multi" else [p]):
            if q.get("shape") == "cyl" and q.get("axis") == "x":
                if any(q.get("r_in", 0) <= math.dist(q["c"], pt) < q["r"] for pt in probes):
                    return False
            elif any(_inside(poly, pt) for poly in extended._side_polys(q) for pt in probes):
                return False
    return True


@unittest.skipIf(SNAP is None, REASON)
class TestDaVinci02(unittest.TestCase):
    """DaVinci-02 „Terzina“ (0.79 „Triplet“): Impulsgewehr, Kassette mit drei Taktfenstern unter der geraden Oberkante."""

    @classmethod
    def setUpClass(cls):
        cls.data = davinci.load("d02", SNAP)
        cls.parts = cls.data["PARTS"]
        cls.ids = {p["id"]: p for p in cls.parts}
        cls.basic = extended.load_basic("02", SNAP)
        sys.path.insert(0, str(SNAP))
        try:
            cls.mod = importlib.import_module(davinci.module_name("d02"))
            cls.c = {k: getattr(cls.mod, k) for k in ("TOP", "SPLIT", "SLOPE", "PORTS", "PORT_U", "PORT_R", "CAS_LOW", "HALF", "BORE")}
        finally:
            sys.path.remove(str(SNAP))
            extended._purge((davinci.module_name("d02"),))

    def test_fields_ids_and_sheet(self):
        for k in ("META", "PARTS", "ASSEMBLIES", "ANCHORS", "POINTS", "ACTIONS"):
            self.assertIn(k, self.data)
        meta = self.data["META"]
        self.assertEqual((meta["id"], meta["series"], meta["type"], meta["sheet_id"], meta["burst"]),
                         ("DAVINCI-02", "DaVinci", "pulse_rifle", "DA02", 3))
        self.assertEqual((davinci.sheet_id("d02"), davinci.SKINS["d02"]), ("DA02", "sanguigna"))
        self.assertEqual(len(self.ids), len(self.parts), "Teil-IDs doppelt")
        asms = {a["id"] for a in self.data["ASSEMBLIES"]}
        self.assertEqual(asms, {a["id"] for a in self.basic["ASSEMBLIES"]}, "Baugruppen wie die Familie")
        self.assertEqual({p["asm"] for p in self.parts} - asms, set())
        self.assertEqual(kanon.klasse("DA02"), "Langwaffe")
        self.assertEqual(len(set(davinci.MODELS.values())), len(davinci.MODELS))
        self.assertEqual(len({davinci.load(k, SNAP)["META"]["id"] for k in davinci.MODELS}), len(davinci.MODELS), "Modell-IDs eindeutig")

    def test_anchors_points_actions(self):
        A = self.data["ANCHORS"]
        for name in ("Socket_Hand", "Socket_SupportHand", "Socket_Muzzle", "Socket_MagWell", "Socket_Charge", "Socket_Eye"):
            self.assertIn(name, A)
            self.assertIn(A[name]["part"], self.ids, name)
        self.assertEqual(tuple(A["Socket_Hand"]["at"]), (0, 0, 0))
        for k, v in self.data["ACTIONS"].items():
            for pid in v["keys"]:
                self.assertIn("move", self.ids[pid], f"{k}: {pid} ohne Bewegung")
        shots = [e for e in self.data["ACTIONS"]["fire_burst"]["events"] if e[1] == "shot"]
        self.assertEqual(len(shots), 3, "Salve aus drei Schüssen")
        sys.path.insert(0, str(SNAP))
        try:
            variant = importlib.import_module("basic.variant")
            self.assertEqual(variant.problems(variant.as_module(copy.deepcopy(self.data))), [])
        finally:
            sys.path.remove(str(SNAP))
            extended._purge()

    def test_family_interfaces(self):
        self.assertEqual((self.ids["grip"]["mat"], self.ids["grip"]["iface"]), ("rubber", "BGM-1"))
        self.assertEqual(self.ids["mag_well"]["iface"], "BMW-R")
        self.assertEqual(self.ids["muzzle"]["iface"], "BMZ-15")
        self.assertEqual(self.ids["rail"]["iface"], "BRI-22")
        self.assertEqual((self.ids["upper"]["mat"], self.ids["handguard"]["mat"], self.ids["stock"]["mat"]), ("shell", "graphite", "shell"))
        own = {p["id"]: p for p in self.parts if p["asm"] == "ammo"}
        basic = {p["id"]: p for p in self.basic["PARTS"] if p["asm"] == "ammo"}
        shape = lambda pts: [(round(f - min(q[0] for q in pts), 6), round(u, 6)) for f, u in pts]   # noqa: E731
        self.assertEqual(shape(own["magazine"]["pts"]), shape(basic["magazine"]["pts"]), "Magazinform wie BASIC-02 (BMW-R)")
        self.assertNotEqual(shape(own["magazine"]["pts"]), shape(self.ids["mag_well"]["pts"]))   # Gegenprobe: andere Form

    def test_budgets(self):
        weapon = [p for p in self.parts if p["asm"] != "sight"]   # das Kastenvisier H4 bringt als Schnittstelle eigene Leuchten mit
        self.assertEqual(lights(weapon), ["ammo_counter", "pulse_rings"])
        self.assertEqual({p["asm"] for p in self.parts if p["mat"] == "energy"} - {"sight"}, {"receiver"})
        self.assertEqual(accent_functions(self.parts), ["charging_handle", "mag_release", "selector"])
        self.assertEqual([p["id"] for p in self.parts if p["shape"] == "text"], ["text_r"])
        self.assertEqual(graphics(self.parts), ["linea_band"])

    def test_sight_line(self):
        bore = self.ids["barrel"]["c"][0]
        eye = self.data["ANCHORS"]["Socket_Eye"]["at"][1]
        self.assertTrue(SIGHT_RANGE[0] <= eye - bore <= SIGHT_RANGE[1], eye - bore)
        self.assertEqual(bore, 100, "Laufachse wie BASIC-02")

    def test_own_silhouette(self):
        """Eigene Form gegen BASIC-02, alle EXTENDED-Langwaffen und DA01 (Kanon › 2); Gegenprobe: DA02 gegen sich selbst."""
        own = {"BA02": extended.side_iou(self.basic["PARTS"], self.parts),
               "DA01": extended.side_iou(davinci.load("d01", SNAP)["PARTS"], self.parts, **FRAME)}
        for key in extended.MODELS:
            if kanon.klasse(extended.sheet_id(key)) == "Langwaffe":
                own[extended.sheet_id(key)] = extended.side_iou(extended.load(key, SNAP)["PARTS"], self.parts, **FRAME)
        self.assertLess(max(own.values()), IOU_MAX, max(own.items(), key=lambda kv: kv[1]))
        self.assertGreaterEqual(extended.side_iou(self.parts, self.parts), 0.99)

    def test_no_floating_parts(self):
        self.assertEqual(len(extended.components(self.parts)), 1, extended.components(self.parts)[1:])
        moved = copy.deepcopy(self.parts)   # Gegenprobe: Salvenanzeige 40 mm nach außen → eigene Gruppe
        for item in next(p for p in moved if p["id"] == "pulse_rings")["items"]:
            item.update(a0=60, a1=66)
        self.assertGreater(len(extended.components(moved)), 1)

    def test_proportions(self):
        f = [b for p in self.parts if (b := extended.bounds(p))]
        length = max(b[1][0] for b in f) - min(b[0][0] for b in f)
        self.assertAlmostEqual(length / 1000, self.data["META"]["reference_length_m"], delta=0.005)

    def test_top_line_and_one_angle(self):
        """Gerade Oberkante über Schale, Schaft und Nasenkappe; genau ein Schrägwinkel (18°), gespiegelt um den Griff. Gegenprobe: ein
        zweiter Winkel (Schaftrücken fällt um 10 mm) wird gemeldet."""
        top = self.c["TOP"]
        for pid in ("upper", "stock", "nose_cap"):
            self.assertEqual(max(u for _, u in self.ids[pid]["pts"]), top, pid)
        main = [self.ids[pid] for pid in ("upper", "lower", "handguard", "nose_cap", "stock")]
        self.assertEqual(slant_angles(main), {round(SLOPE_DEG), round(180 - SLOPE_DEG)})
        self.assertAlmostEqual(math.degrees(math.atan(self.c["SLOPE"])), SLOPE_DEG)
        bent = copy.deepcopy(main)
        bent[-1]["pts"] = [(f, u - 10 if f == min(q[0] for q in bent[-1]["pts"]) and u == top else u) for f, u in bent[-1]["pts"]]
        self.assertNotEqual(slant_angles(bent) - slant_angles(main), set())

    def test_terzina_ports(self):
        """Leitmerkmal 2: drei gleich große Fenster, gleich weit, auf einer Höhe in der Kassette, offen (Leuchtring lässt ≥ 13 mm Radius
        frei), Rahmen innerhalb der Kassette und unter dem Lauf. Gegenproben: gefüllter Ring, fehlender Schnitt, zweites Maß."""
        ports, pu, pr = self.c["PORTS"], self.c["PORT_U"], self.c["PORT_R"]
        self.assertEqual(len(ports), 3)
        self.assertEqual(len({b - a for a, b in zip(ports, ports[1:])}), 1, "gleich weit")
        for f in ports:
            self.assertTrue(port_open(self.parts, (f, pu), 13.0), f)
        frames = [i for i in self.ids["port_frames"]["items"]]
        self.assertEqual(len(frames), 6, "Rahmen beidseitig")
        self.assertEqual(len({i["r"] for i in frames}), 1, "gleich groß")
        self.assertGreater(pu - frames[0]["r"], self.c["CAS_LOW"], "Rahmen über der Kassettenunterkante")
        self.assertLess(pu + frames[0]["r"], self.c["BORE"] - 10, "Rahmen unter dem Lauf")
        self.assertLess(max(ports) + frames[0]["r"], min(f for f, _ in self.ids["nose_cap"]["pts"]), "vor der Nasenkappe zu Ende")
        filled = copy.deepcopy(self.parts)
        for item in next(p for p in filled if p["id"] == "pulse_rings")["items"]:
            item["r_in"] = 2.0
        self.assertFalse(port_open(filled, (ports[0], pu), 13.0))
        uncut = copy.deepcopy(self.parts)
        up = next(p for p in uncut if p["id"] == "upper")
        up["cuts"] = [q for q in up["cuts"] if not (q.get("shape") == "cyl" and tuple(q["c"]) == (ports[1], pu))]
        self.assertFalse(port_open(uncut, (ports[1], pu), 13.0))
        blocked = self.parts + [dict(self.ids["bolt_carrier"], id="plug", f0=ports[2] - 5, f1=ports[2] + 5, u0=pu - 5, u1=pu + 5)]
        self.assertFalse(port_open(blocked, (ports[2], pu), 13.0))
        edge = self.parts + [dict(self.ids["bolt_carrier"], id="edge", f0=ports[0] + 10, f1=ports[0] + 16, u0=pu - 3, u1=pu + 3)]
        self.assertFalse(port_open(edge, (ports[0], pu), 13.0), "Teil am Rand des Freiraums, Mitte frei")

    def test_cassette_is_one_field(self):
        """Leitmerkmal 1: die Schale reicht als ein Teil vom Gehäuseende bis zur Nasenkappe und unter der Fuge bis zur Kassettenunterkante
        (Kassette ≥ 90 mm tief); die Schale ist die größte Rolle der Seite."""
        up = self.ids["upper"]
        self.assertEqual(min(u for _, u in up["pts"]), self.c["CAS_LOW"])
        self.assertGreaterEqual(self.c["TOP"] - self.c["CAS_LOW"], 90)
        self.assertEqual(max(f for f, _ in up["pts"]), min(f for f, _ in self.ids["nose_cap"]["pts"]))
        shares = extended_lines.role_shares(self.parts)
        self.assertEqual(max(shares, key=shares.get), "shell")

    def test_thumbhole_closed(self):
        def enclosed(parts):
            mask = extended.side_mask(parts)
            labels, n = ndimage.label(~mask)
            border = set(labels[0]) | set(labels[-1]) | set(labels[:, 0]) | set(labels[:, -1])
            return max([int((labels == i).sum()) for i in range(1, n + 1) if i not in border] or [0])
        self.assertGreater(enclosed(self.parts), 8000)
        open_stock = copy.deepcopy(self.parts)
        s = next(p for p in open_stock if p["id"] == "stock")
        s["pts"] = [(f, max(u, 40)) for f, u in s["pts"]]
        self.assertLess(enclosed(open_stock), 8000)

    def test_shaped_sections(self):
        ids = ("upper", "lower", "handguard", "nose_cap", "stock")
        self.assertEqual([pid for pid in ids if boxy(self.ids[pid])], [])

    def test_magazine_ahead_of_guard(self):
        guard = max(f for f, _ in self.ids["trigger_guard"]["pts"])
        mag = min(f for f, _ in self.ids["magazine"]["pts"])
        self.assertGreater(mag, guard)

    def test_detail_and_clarity_in_band(self):
        row = {**kanon.detail(self.parts), **kanon.clarity(self.parts)}
        problems = [k for k in ("axis", "dirs", "parts", "forms", "round", "mats") if row[k] < BAND[k]]
        problems += ["boxy"] if row["boxy"] > BAND["boxy"] else []
        self.assertEqual(problems, [], row)

    def test_source_hash(self):
        a = davinci.source("d02", SNAP)
        self.assertEqual(a, davinci.source("d02", SNAP))
        self.assertIn("formgen/models/davinci/d02_davinci.py", a["files"])
        self.assertNotIn("basic/pilot/w02_pulse_rifle_v21.py", a["files"], "kein Umbau von BASIC-02")
        self.assertFalse(any("models/extended" in f or "d01_davinci" in f for f in a["files"]), "kein Umbau von EA02 oder DA01")

    def test_series_sheet(self):
        """DA02 kommt allein über das Register in Serienbau und Website (Blattadapter wie DA01): Nummer 02, Typ, Signature-Skin."""
        from formgen.models.weapons import design_sheets
        from formgen.models.weapons.authored import SERIES
        self.assertIn("DA02", SERIES["DaVinci"])   # volle Reihe: TestDaVinci03.test_series_sheet
        info = design_sheets.DAVINCI["DA02"].author(SNAP)["INFO"]
        self.assertEqual((info["num"], info["type"], info["type_de"], info["source_id"], info["signature_skin"]),
                         ("02", "pulse_rifle", "Impulsgewehr", "DAVINCI-02", "sanguigna"))

    def test_snapshot_released(self):
        self.assertFalse(any(n == "basic" or n.startswith("basic.") for n in sys.modules))
        self.assertNotIn(str(SNAP), sys.path)


@unittest.skipIf(SNAP is None, REASON)
class TestSanguigna(unittest.TestCase):
    """Signature-Skin von DA02 (Kanon › 5 wie Sfumato): Hauptfarbe dominiert, Sekundärfarbe deutlich, Akzent sparsam, Leuchte hebt sich ab,
    eigener Ton gegen die übrigen Skins."""

    @classmethod
    def setUpClass(cls):
        cls.parts = davinci.load("d02", SNAP)["PARTS"]
        with (davinci.ROOT / "skins.toml").open("rb") as stream:
            cls.skins = tomllib.load(stream)["skins"]
        cls.style = cls.skins["sanguigna"]

    def test_declared(self):
        self.assertTrue(self.style["formgen"])
        self.assertIn("sanguigna", extended_lines.skins(), "auch als Finish frei wählbar")
        self.assertEqual(len(set(davinci.SKINS.values())), len(davinci.SKINS), "je Modell ein eigener Signature-Skin")

    def test_shares_and_contrast(self):
        shares = extended_lines.role_shares(self.parts)
        self.assertGreaterEqual(shares["shell"], 0.5, "Hauptfarbe dominiert")
        self.assertGreaterEqual(shares["graphite"] + shares.get("anodized", 0), 0.15, "Sekundärfarbe Papier deutlich")
        self.assertLessEqual(shares.get("accent", 0) + shares.get("trim", 0), 0.05, "Akzent sparsam")
        r = self.style["roles"]
        self.assertGreaterEqual(extended_lines.delta_e(r["shell"], r["graphite"]), 10)
        self.assertGreaterEqual(extended_lines.delta_e(r["energy"], r["shell"]), 25)
        others = [s["roles"]["shell"] for k, s in self.skins.items() if k != "sanguigna" and "shell" in s.get("roles", {})]
        self.assertGreaterEqual(min(extended_lines.delta_e(r["shell"], o) for o in others), 10, "eigener Schalenton")
        frames_trim = [dict(p, mat="trim") if p["id"] == "port_frames" else p for p in self.parts]   # Gegenprobe: blanke Rahmen (Runde 2)
        self.assertGreater(extended_lines.role_shares(frames_trim).get("trim", 0), 0.05)

    def test_finish(self):
        s = davinci.skin("sanguigna")
        self.assertEqual(s["shell"]["color"], self.style["roles"]["shell"])
        self.assertGreater(s["trim"]["metal"], 0.9)
        self.assertLess(s["trim"]["rough"], s["shell"]["rough"], "Roségold glänzt mehr als die Beschichtung")


def front_iou(a, b, f0):
    """Seiten-IoU nur vor f0 (die Front ohne den gemeinsamen Daumenlochschaft und das Gehäuse), Rahmen wie FRAME."""
    j = int(f0 - FRAME["lo"][0])
    ma, mb = extended.side_mask(a, **FRAME)[:, j:], extended.side_mask(b, **FRAME)[:, j:]
    return float((ma & mb).sum() / (ma | mb).sum())


def silhouette_low(parts, f):
    """Unterkante der Seitensilhouette (u, mm) in der Spalte f; Rahmen wie FRAME (1 mm je Pixel)."""
    m = extended.side_mask(parts, **FRAME)
    rows = np.nonzero(m[:, int(f - FRAME["lo"][0])])[0]
    return FRAME["lo"][1] + FRAME["size"][1] - 1 - rows.max()


@unittest.skipIf(SNAP is None, REASON)
class TestDaVinci03(unittest.TestCase):
    """DaVinci-03 „Cannocchiale“ (0.80 „Vantage“): Spähergewehr, Front als Auszugsfernrohr in drei Stufen unter der geraden Oberkante."""

    @classmethod
    def setUpClass(cls):
        cls.data = davinci.load("d03", SNAP)
        cls.parts = cls.data["PARTS"]
        cls.ids = {p["id"]: p for p in cls.parts}
        cls.basic = extended.load_basic("03", SNAP)
        sys.path.insert(0, str(SNAP))
        try:
            cls.mod = importlib.import_module(davinci.module_name("d03"))
            cls.c = {k: getattr(cls.mod, k) for k in ("TOP", "SLOPE", "STAGES", "F_START", "F_RISE", "COLLAR", "LENS_C", "LENS_R", "HALF", "BORE")}
        finally:
            sys.path.remove(str(SNAP))
            extended._purge((davinci.module_name("d03"),))

    def test_fields_ids_and_sheet(self):
        for k in ("META", "PARTS", "ASSEMBLIES", "ANCHORS", "POINTS", "ACTIONS"):
            self.assertIn(k, self.data)
        meta = self.data["META"]
        self.assertEqual((meta["id"], meta["series"], meta["type"], meta["sheet_id"], meta["skin"]),
                         ("DAVINCI-03", "DaVinci", "scout_rifle", "DA03", "bronzo"))
        self.assertEqual((davinci.sheet_id("d03"), davinci.SKINS["d03"]), ("DA03", "bronzo"))
        self.assertEqual(len(self.ids), len(self.parts), "Teil-IDs doppelt")
        asms = {a["id"] for a in self.data["ASSEMBLIES"]}
        self.assertEqual({p["asm"] for p in self.parts} - asms, set())
        self.assertEqual(kanon.klasse("DA03"), "Langwaffe")
        self.assertEqual(len({davinci.load(k, SNAP)["META"]["id"] for k in davinci.MODELS}), len(davinci.MODELS), "Modell-IDs eindeutig")
        self.assertEqual(len(set(davinci.SHEETS.values())), len(davinci.SHEETS), "Blatt-IDs eindeutig")

    def test_anchors_points_actions(self):
        A = self.data["ANCHORS"]
        for name in ("Socket_Hand", "Socket_SupportHand", "Socket_Muzzle", "Socket_MagWell", "Socket_Charge", "Socket_Eye"):
            self.assertIn(name, A)
            self.assertIn(A[name]["part"], self.ids, name)
        self.assertEqual(tuple(A["Socket_Hand"]["at"]), (0, 0, 0))
        for k, v in self.data["ACTIONS"].items():
            for pid in v["keys"]:
                self.assertIn("move", self.ids[pid], f"{k}: {pid} ohne Bewegung")
        self.assertEqual([e for e in self.data["ACTIONS"]["fire_semi"]["events"] if e[1] == "shot"], [(2, "shot")], "Einzelschuss")
        sys.path.insert(0, str(SNAP))
        try:
            variant = importlib.import_module("basic.variant")
            self.assertEqual(variant.problems(variant.as_module(copy.deepcopy(self.data))), [])
        finally:
            sys.path.remove(str(SNAP))
            extended._purge()

    def test_family_interfaces(self):
        """Griff BGM-1, Magazinform wie BASIC-03 (BMW-R), Zielfernrohr Z1 auf zwei Schienen BRI-22, Mündung BMZ-15."""
        self.assertEqual((self.ids["grip"]["mat"], self.ids["grip"]["iface"]), ("rubber", "BGM-1"))
        self.assertEqual(self.ids["mag_well"]["iface"], "BMW-R")
        self.assertEqual(self.ids["muzzle"]["iface"], "BMZ-15")
        self.assertEqual((self.ids["rail"]["iface"], self.ids["rail_front"]["iface"]), ("BRI-22", "BRI-22"))
        self.assertEqual({p["id"] for p in self.parts if p["asm"] == "sight"} & {"scope_keel", "scope_mount_r"}, {"scope_keel", "scope_mount_r"},
                         "Zielfernrohr Z1 „Tropfen“")
        for pid in ("upper", "draw2", "draw3", "stock"):
            self.assertEqual(self.ids[pid]["mat"], "shell", pid)
        own = {p["id"]: p for p in self.parts if p["asm"] == "ammo"}
        basic = {p["id"]: p for p in self.basic["PARTS"] if p["asm"] == "ammo"}
        self.assertEqual(own["magazine"]["pts"], basic["magazine"]["pts"], "Magazin wie BASIC-03 (gleicher Schacht f 92)")

    def test_budgets(self):
        weapon = [p for p in self.parts if p["asm"] != "sight"]   # Visier als Schnittstelle zählt nicht mit (0.79)
        self.assertEqual(lights(weapon), ["ammo_counter", "focus_glow"])
        self.assertEqual(accent_functions(self.parts), ["charging_handle", "mag_release", "selector"])
        self.assertEqual([p["id"] for p in self.parts if p["shape"] == "text"], ["text_r"])
        self.assertEqual(self.ids["text_r"]["text"], "DAVINCI-03  ED.I")
        self.assertEqual(graphics(self.parts), ["linea_band"])
        extra = weapon + [dict(self.ids["focus_glow"], id="second_glow")]   # Gegenprobe: dritte Leuchte
        self.assertEqual(len(lights(extra)), 3)

    def test_sight_line(self):
        bore = self.ids["barrel"]["c"][0]
        eye = self.data["ANCHORS"]["Socket_Eye"]["at"][1]
        self.assertTrue(SIGHT_RANGE[0] <= eye - bore <= SIGHT_RANGE[1], eye - bore)
        self.assertEqual(bore, 96, "Laufachse wie BASIC-03")

    def test_own_silhouette(self):
        """Eigene Form gegen BASIC-03, alle EXTENDED-Langwaffen, DA01 und DA02 (Kanon › 2). Die Front (vor dem ersten Auszug) muss sich
        deutlicher von DA01/DA02 unterscheiden als das Ganze, das den Daumenlochschaft teilt. Gegenprobe: DA03 gegen sich selbst."""
        own = {"BA03": extended.side_iou(self.basic["PARTS"], self.parts)}
        for key in ("d01", "d02"):
            own[davinci.sheet_id(key)] = extended.side_iou(davinci.load(key, SNAP)["PARTS"], self.parts, **FRAME)
        for key in extended.MODELS:
            if kanon.klasse(extended.sheet_id(key)) == "Langwaffe":
                own[extended.sheet_id(key)] = extended.side_iou(extended.load(key, SNAP)["PARTS"], self.parts, **FRAME)
        self.assertLess(max(own.values()), IOU_MAX, max(own.items(), key=lambda kv: kv[1]))
        for key in ("d01", "d02"):
            front = front_iou(davinci.load(key, SNAP)["PARTS"], self.parts, self.c["F_START"])
            self.assertLess(front, 0.72, key)
            self.assertLess(front, own[davinci.sheet_id(key)] - 0.05, f"{key}: Front unterscheidet stärker als das Ganze")
        start = self.c["F_START"]   # Gegenprobe: DA03 mit der Front von DA01 (alle Teile vor f 140 ersetzt) fällt durch
        d01 = davinci.load("d01", SNAP)["PARTS"]
        borrowed = [p for p in self.parts if (b := extended.bounds(p)) is None or b[0][0] < start]             + [p for p in d01 if (b := extended.bounds(p)) and b[1][0] > start]
        self.assertGreaterEqual(front_iou(d01, borrowed, start), 0.72)

    def test_no_floating_parts(self):
        self.assertEqual(len(extended.components(self.parts)), 1, extended.components(self.parts)[1:])
        moved = copy.deepcopy(self.parts)   # Gegenprobe: Linsenring 40 mm nach außen → eigene Gruppe
        next(p for p in moved if p["id"] == "lens_ring").update(a0=60, a1=63)
        self.assertGreater(len(extended.components(moved)), 1)

    def test_proportions(self):
        f = [b for p in self.parts if (b := extended.bounds(p))]
        length = max(b[1][0] for b in f) - min(b[0][0] for b in f)
        self.assertAlmostEqual(length / 1000, self.data["META"]["reference_length_m"], delta=0.005)

    def test_top_line_and_one_angle(self):
        """Gerade Oberkante über Schale, alle Auszüge und Schaft; genau ein Schrägwinkel (18°), gespiegelt um den Griff. Gegenprobe: ein
        zweiter Winkel (Schaftrücken fällt um 10 mm) wird gemeldet."""
        top = self.c["TOP"]
        for pid in ("upper", "draw2", "draw3", "stock"):
            self.assertEqual(max(u for _, u in self.ids[pid]["pts"]), top, pid)
        main = [self.ids[pid] for pid in ("upper", "draw2", "draw3", "lower", "handguard", "stock")]
        self.assertEqual(slant_angles(main), {round(SLOPE_DEG), round(180 - SLOPE_DEG)})
        self.assertAlmostEqual(math.degrees(math.atan(self.c["SLOPE"])), SLOPE_DEG)
        bent = copy.deepcopy(main)
        bent[-1]["pts"] = [(f, u - 10 if f == min(q[0] for q in bent[-1]["pts"]) and u == top else u) for f, u in bent[-1]["pts"]]
        self.assertNotEqual(slant_angles(bent) - slant_angles(main), set())

    def test_cannocchiale_stages(self):
        """Leitmerkmal 1: drei Auszüge, jeder schmaler (≥ 3 mm) und mit höherer Unterkante (≥ 15 mm, im 160-px-Inventarbild bei 997 mm
        Länge ≥ 2,4 px); jeder Auszug beginnt im vorigen (verdeckt unter dem Ring), die Stufen sind in der Silhouette zu sehen. Zwei blanke
        Auszugsringe an den Stufenenden, größer als ihr Auszug. Gegenproben: gleich breite Stufe, flache Stufe, Ring kleiner als Auszug."""
        stages = [self.ids[pid] for pid in ("upper", "draw2", "draw3")]
        lows = [min(u for _, u in p["pts"]) for p in stages]
        ends = [max(f for f, _ in p["pts"]) for p in stages]
        self.assertEqual([(e, lo, w / 2) for e, lo, w in zip(ends, lows, [p["w"] for p in stages])], [tuple(s) for s in self.c["STAGES"]])

        def stepped(parts):
            ws = [p["w"] for p in parts]
            lo = [min(u for _, u in p["pts"]) for p in parts]
            return all(a - b >= 3 for a, b in zip(ws, ws[1:])) and all(b - a >= 15 for a, b in zip(lo, lo[1:]))
        self.assertTrue(stepped(stages))
        for prev, nxt in zip(stages, stages[1:]):
            start = min(f for f, _ in nxt["pts"])
            end = max(f for f, _ in prev["pts"])
            self.assertTrue(end - self.c["COLLAR"] < start < end, f"{nxt['id']} beginnt unter dem Ring von {prev['id']}")
        # Silhouette: Unterkante je Stufe (Mitte der Stufe; die erste mit der Griffleiste darunter)
        mids = [(self.c["F_START"] + ends[0]) / 2, (ends[0] + ends[1]) / 2, (ends[1] + self.c["F_RISE"]) / 2]
        low = [silhouette_low(self.parts, f) for f in mids]
        self.assertTrue(all(b - a >= 15 for a, b in zip(low, low[1:])), low)
        collars = self.ids["collars"]
        self.assertEqual(collars["mat"], "trim")
        self.assertEqual([i["f1"] for i in collars["items"]], ends[:2], "Ringe an den Stufenenden")
        for item, stage in zip(collars["items"], stages):
            xs = [x for x, _ in item["pts"]]
            self.assertGreater(max(xs), stage["w"] / 2, f"Ring größer als {stage['id']}")
            self.assertLess(min(u for _, u in item["pts"]), min(u for _, u in stage["pts"]))
        flat = copy.deepcopy(stages)
        flat[1]["w"] = flat[0]["w"]
        self.assertFalse(stepped(flat))
        shallow = copy.deepcopy(stages)
        shallow[2]["pts"] = [(f, lows[1] + 5 if u == lows[2] else u) for f, u in stages[2]["pts"]]
        self.assertFalse(stepped(shallow))
        flat_parts = [dict(p, pts=[(f, low[0] if u == lows[1] else u) for f, u in p["pts"]]) if p["id"] == "draw2" else p
                      for p in self.parts]   # Gegenprobe: zweiter Auszug so tief wie der erste mit Griffleiste → keine Stufe
        self.assertLess(silhouette_low(flat_parts, mids[1]) - low[0], 15)
        shrunk = copy.deepcopy(collars["items"][0])   # Gegenprobe: Ring kleiner als der Auszug
        shrunk["pts"] = [(x * 0.9, u) for x, u in shrunk["pts"]]
        self.assertLessEqual(max(x for x, _ in shrunk["pts"]), stages[0]["w"] / 2)

    def test_obiettivo_lens(self):
        """Leitmerkmal 2 und Blickfang: Stufenlinse links auf dem ersten Auszug – drei konzentrische Stufen, jede kleiner und weiter
        außen, innen die Leuchte; ganz auf der Fläche des ersten Auszugs (vor dem Gehäuse, unter der Goldlinie, über der Unterkante).
        Gegenproben: Stufen gleich weit draußen, Linse ins Gehäuse verschoben."""
        rings = [self.ids[pid] for pid in ("lens_ring", "lens_mount", "focus_glow")]
        c = tuple(self.c["LENS_C"])

        def stepped_lens(rs):
            return (all(tuple(r["c"]) == c for r in rs) and all(a["r"] > b["r"] for a, b in zip(rs, rs[1:]))
                    and all(a["a1"] < b["a1"] for a, b in zip(rs, rs[1:])) and all(r["a1"] > self.c["HALF"] for r in rs))
        self.assertTrue(stepped_lens(rings))
        self.assertEqual(lights(rings), ["focus_glow"])
        self.assertEqual([r["r"] for r in rings], list(self.c["LENS_R"]))
        f1, low1, _ = self.c["STAGES"][0]
        r = rings[0]["r"]

        def on_first(fc, uc):
            return self.c["F_START"] < fc - r and fc + r < f1 - self.c["COLLAR"] and low1 < uc - r and uc + r < self.c["TOP"] - 12
        self.assertTrue(on_first(*c), "auf dem ersten Auszug zwischen Unterkante und Goldlinie")
        same = copy.deepcopy(rings)
        same[2]["a1"] = same[1]["a1"]
        self.assertFalse(stepped_lens(same))
        self.assertFalse(on_first(c[0] - 200, c[1]), "Gegenprobe: im Gehäuse wie der Oculus von DA01")
        self.assertFalse(on_first(c[0], self.c["TOP"] - 20), "Gegenprobe: über der Goldlinie")

    def test_one_colour_field(self):
        """Eine große Farbfläche: Schale, Auszüge und Schaft in `shell` sind die größte Rolle der Seite (≥ 50 %)."""
        shares = extended_lines.role_shares(self.parts)
        self.assertEqual(max(shares, key=shares.get), "shell")
        self.assertGreaterEqual(shares["shell"], 0.5)
        split = [dict(p, mat="graphite") if p["id"] in ("draw2", "draw3", "stock") else p for p in self.parts]   # Gegenprobe
        self.assertLess(extended_lines.role_shares(split)["shell"], 0.5)

    def test_thumbhole_closed(self):
        def enclosed(parts):
            mask = extended.side_mask(parts)
            labels, n = ndimage.label(~mask)
            border = set(labels[0]) | set(labels[-1]) | set(labels[:, 0]) | set(labels[:, -1])
            return max([int((labels == i).sum()) for i in range(1, n + 1) if i not in border] or [0])
        self.assertGreater(enclosed(self.parts), 8000)
        open_stock = copy.deepcopy(self.parts)
        s = next(p for p in open_stock if p["id"] == "stock")
        s["pts"] = [(f, max(u, 40)) for f, u in s["pts"]]
        self.assertLess(enclosed(open_stock), 8000)

    def test_shaped_sections(self):
        ids = ("upper", "draw2", "draw3", "lower", "handguard", "stock")
        self.assertEqual([pid for pid in ids if boxy(self.ids[pid])], [])
        self.assertTrue(boxy(dict(self.ids["draw2"], cuts=[])))   # Gegenprobe: Auszug ohne Fasen

    def test_magazine_ahead_of_guard(self):
        guard = max(f for f, _ in self.ids["trigger_guard"]["pts"])
        mag = min(f for f, _ in self.ids["magazine"]["pts"])
        self.assertGreater(mag, guard)
        self.assertLess(mag - 12, guard, "Gegenprobe: Schacht f 80 wie BASIC-02 läge im Bügel")

    def test_detail_and_clarity_in_band(self):
        row = {**kanon.detail(self.parts), **kanon.clarity(self.parts)}
        problems = [k for k in ("axis", "dirs", "parts", "forms", "round", "mats") if row[k] < BAND[k]]
        problems += ["boxy"] if row["boxy"] > BAND["boxy"] else []
        self.assertEqual(problems, [], row)

    def test_source_hash(self):
        a = davinci.source("d03", SNAP)
        self.assertEqual(a, davinci.source("d03", SNAP))
        self.assertIn("formgen/models/davinci/d03_davinci.py", a["files"])
        self.assertNotIn("basic/pilot/w03_scout_rifle_v21.py", a["files"], "kein Umbau von BASIC-03")
        self.assertFalse(any("models/extended" in f or "d01_davinci" in f or "d02_davinci" in f for f in a["files"]),
                         "kein Umbau von EA03, DA01 oder DA02")

    def test_series_sheet(self):
        """DA03 kommt allein über das Register in Serienbau und Website; der Blattadapter kennt das Spähergewehr als Typ 03 (0.80)."""
        from formgen.models.weapons import design_sheets
        from formgen.models.weapons.authored import SERIES
        self.assertIn("DA03", SERIES["DaVinci"])   # die volle Reihe prüft der DA04-Test (0.81)
        info = design_sheets.DAVINCI["DA03"].author(SNAP)["INFO"]
        self.assertEqual((info["num"], info["type"], info["type_de"], info["source_id"], info["signature_skin"]),
                         ("03", "scout_rifle", "Scout-Gewehr", "DAVINCI-03", "bronzo"))
        nums = {sid: design_sheets.DAVINCI[sid].author(SNAP)["INFO"]["num"] for sid in ("DA01", "DA02")}
        self.assertEqual(nums, {"DA01": "01", "DA02": "02"}, "bisherige Nummern unverändert")
        from unittest import mock
        odd = copy.deepcopy(self.data)
        odd["META"]["type"] = "sniper_rifle"   # Gegenprobe: unbekannter Typ hat keine Nummer
        with mock.patch.object(design_sheets.DesignSheet, "make", return_value=odd):
            with self.assertRaises(KeyError):
                design_sheets.DAVINCI["DA03"].author(SNAP)

    def test_snapshot_released(self):
        self.assertFalse(any(n == "basic" or n.startswith("basic.") for n in sys.modules))
        self.assertNotIn(str(SNAP), sys.path)


@unittest.skipIf(SNAP is None, REASON)
class TestBronzo(unittest.TestCase):
    """Signature-Skin von DA03 (Kanon › 5 wie Sfumato/Sanguigna): Bronze mit Grünspan-Patina; Hauptfarbe dominiert, Sekundärfarbe
    deutlich, Akzent sparsam, Leuchte hebt sich ab, eigener Ton gegen alle übrigen Skins, deutlich anders als Sfumato und Sanguigna."""

    @classmethod
    def setUpClass(cls):
        cls.parts = davinci.load("d03", SNAP)["PARTS"]
        with (davinci.ROOT / "skins.toml").open("rb") as stream:
            cls.skins = tomllib.load(stream)["skins"]
        cls.style = cls.skins["bronzo"]

    def test_declared(self):
        self.assertTrue(self.style["formgen"])
        self.assertIn("bronzo", extended_lines.skins(), "auch als Finish frei wählbar")
        self.assertEqual(len(set(davinci.SKINS.values())), len(davinci.SKINS), "je Modell ein eigener Signature-Skin")

    def test_shares_and_contrast(self):
        shares = extended_lines.role_shares(self.parts)
        self.assertGreaterEqual(shares["shell"], 0.5, "Hauptfarbe dominiert")
        self.assertGreaterEqual(shares["graphite"] + shares.get("anodized", 0), 0.15, "Sekundärfarbe Patina deutlich")
        self.assertLessEqual(shares.get("accent", 0) + shares.get("trim", 0), 0.05, "Akzent sparsam")
        r = self.style["roles"]
        self.assertGreaterEqual(extended_lines.delta_e(r["shell"], r["graphite"]), 10)
        self.assertGreaterEqual(extended_lines.delta_e(r["energy"], r["shell"]), 25)
        others = [s["roles"]["shell"] for k, s in self.skins.items() if k != "bronzo" and "shell" in s.get("roles", {})]
        self.assertGreaterEqual(min(extended_lines.delta_e(r["shell"], o) for o in others), 10, "eigener Schalenton")
        for name in ("sfumato", "sanguigna"):   # die beiden Signature-Skins der Serie: Haupt- und Sekundärfarbe deutlich anders
            o = self.skins[name]["roles"]
            self.assertGreaterEqual(extended_lines.delta_e(r["shell"], o["shell"]), 20, name)
            self.assertGreaterEqual(extended_lines.delta_e(r["graphite"], o["graphite"]), 20, name)
        shell_mag = [dict(p, mat="shell") if p["id"] == "magazine" else p for p in self.parts]   # Gegenprobe: Magazin in der Schale (r0)
        shares = extended_lines.role_shares(shell_mag)
        self.assertLess(shares["graphite"] + shares.get("anodized", 0), 0.15)

    def test_finish(self):
        s = davinci.skin("bronzo")
        self.assertEqual(s["shell"]["color"], self.style["roles"]["shell"])
        self.assertGreater(s["trim"]["metal"], 0.9)
        self.assertLess(s["trim"]["rough"], s["shell"]["rough"], "Messingringe glänzen mehr als die Bronzeschale")


BAND_K = dict(axis=0.62, dirs=0.82, parts=20, forms=29, round=0.15, mats=10, boxy=0.39)   # Kanon-Messblock 0.42.2, Klasse Kompakt
VISIER_K = (29.0, 72.0)        # Kanon-Messblock 0.42.2, Klasse Kompakt: Visierlinie über der Laufachse (min / max)


def front_mask(parts, f0):
    """Seitensilhouette nur vor f0, Rahmen wie FRAME."""
    return extended.side_mask(parts, **FRAME)[:, int(f0 - FRAME["lo"][0]):]


def enclosed(parts):
    """Größte geschlossene Öffnung der Seitensilhouette (mm²)."""
    labels, n = ndimage.label(~extended.side_mask(parts))
    border = set(labels[0]) | set(labels[-1]) | set(labels[:, 0]) | set(labels[:, -1])
    return max([int((labels == i).sum()) for i in range(1, n + 1) if i not in border] or [0])


@unittest.skipIf(SNAP is None, REASON)
class TestDaVinci04(unittest.TestCase):
    """DaVinci-04 „Anello“ (0.81 „Signet“): Handkanone, die Schleife der Serie als geschlossener Fingerring, Siegelfassung als Blickfang."""

    @classmethod
    def setUpClass(cls):
        cls.data = davinci.load("d04", SNAP)
        cls.parts = cls.data["PARTS"]
        cls.ids = {p["id"]: p for p in cls.parts}
        cls.basic = extended.load_basic("04", SNAP)
        sys.path.insert(0, str(SNAP))
        try:
            cls.mod = importlib.import_module(davinci.module_name("d04"))
            cls.c = {k: getattr(cls.mod, k) for k in ("TOP", "SLOPE", "BORE", "CYL_F", "SH_LOW", "RING_F", "RING_B", "RT", "RW",
                                                       "CASTONE", "CAST_R", "GRIP_TOP", "HOLE")}
        finally:
            sys.path.remove(str(SNAP))
            extended._purge((davinci.module_name("d04"),))
        cls.f_front = cls.c["CYL_F"][1] + 1.5   # Front = vor der Trommelstirn (Rahmenfenster vorn)

    def test_fields_ids_and_sheet(self):
        for k in ("META", "PARTS", "ASSEMBLIES", "ANCHORS", "POINTS", "ACTIONS"):
            self.assertIn(k, self.data)
        meta = self.data["META"]
        self.assertEqual((meta["id"], meta["series"], meta["type"], meta["type_de"], meta["sheet_id"], meta["skin"]),
                         ("DAVINCI-04", "DaVinci", "hand_cannon", "Handfeuerwaffe", "DA04", "porpora"))
        self.assertEqual(meta["type_de"], self.basic["META"]["type_de"], "type_de wie BASIC-04 und EA04")
        self.assertEqual((davinci.sheet_id("d04"), davinci.SKINS["d04"]), ("DA04", "porpora"))
        self.assertEqual(len(self.ids), len(self.parts), "Teil-IDs doppelt")
        asms = {a["id"] for a in self.data["ASSEMBLIES"]}
        self.assertEqual({p["asm"] for p in self.parts} - asms, set())
        self.assertEqual(kanon.klasse("DA04"), "Kompakt")
        self.assertEqual(len({davinci.load(k, SNAP)["META"]["id"] for k in davinci.MODELS}), len(davinci.MODELS), "Modell-IDs eindeutig")
        self.assertEqual(len(set(davinci.SHEETS.values())), len(davinci.SHEETS), "Blatt-IDs eindeutig")

    def test_anchors_points_actions(self):
        A = self.data["ANCHORS"]
        for name in ("Socket_Hand", "Socket_SupportHand", "Socket_Muzzle", "Socket_MagWell", "Socket_Eye"):
            self.assertIn(name, A)
            self.assertIn(A[name]["part"], self.ids, name)
        self.assertEqual(tuple(A["Socket_Hand"]["at"]), (0, 0, 0))
        for k, v in self.data["ACTIONS"].items():
            for pid in v["keys"]:
                self.assertIn("move", self.ids[pid], f"{k}: {pid} ohne Bewegung")
        self.assertEqual([e for e in self.data["ACTIONS"]["fire_da"]["events"] if e[1] == "shot"], [(7, "shot")], "Double Action")
        sys.path.insert(0, str(SNAP))
        try:
            variant = importlib.import_module("basic.variant")
            self.assertEqual(variant.problems(variant.as_module(copy.deepcopy(self.data))), [])
        finally:
            sys.path.remove(str(SNAP))
            extended._purge()

    def test_family_interfaces(self):
        """Griff BGM-1, Kimme/Korn K1 „Klammer“, Trommel mit den Maßen von BASIC-04 (Achse, Radius, Länge), Laufachse u 71."""
        self.assertEqual((self.ids["grip"]["mat"], self.ids["grip"]["iface"]), ("rubber", "BGM-1"))
        self.assertTrue({"sight_mount", "sight_rear", "sight_front", "sight_status"} <= set(self.ids), "Visier K1")
        own, basic = self.ids["cylinder"], next(p for p in self.basic["PARTS"] if p["id"] == "cylinder")
        self.assertEqual([own[k] for k in ("c", "r", "a0", "a1")], [basic[k] for k in ("c", "r", "a0", "a1")], "Trommel wie BASIC-04")
        self.assertEqual(self.ids["barrel"]["c"][0], 71, "Laufachse wie BASIC-04")
        for pid in ("upper", "anello"):
            self.assertEqual(self.ids[pid]["mat"], "shell", pid)
        self.assertEqual(self.ids["frame"]["mat"], "graphite")

    def test_budgets(self):
        weapon = [p for p in self.parts if p["asm"] != "sight"]   # Visier als Schnittstelle zählt nicht mit (0.79)
        self.assertEqual(lights(weapon), ["ammo_counter", "castone_glow"])
        self.assertEqual(accent_functions(self.parts), ["cylinder_latch", "hammer"])
        self.assertEqual([p["id"] for p in self.parts if p["shape"] == "text"], ["text_r"])
        self.assertEqual(self.ids["text_r"]["text"], "DAVINCI-04  ED.I")
        self.assertEqual(graphics(self.parts), ["linea_band"])
        extra = weapon + [dict(self.ids["castone_glow"], id="second_glow")]   # Gegenprobe: dritte Leuchte
        self.assertEqual(len(lights(extra)), 3)

    def test_sight_line(self):
        """Visierlinie 38 über der Laufachse wie EA04 (Sattel 98 + K1), im Band der Kompakten."""
        bore = self.ids["barrel"]["c"][0]
        eye = self.data["ANCHORS"]["Socket_Eye"]["at"][1]
        self.assertEqual(eye - bore, 38)
        self.assertTrue(VISIER_K[0] <= eye - bore <= VISIER_K[1])

    def test_own_silhouette(self):
        """Eigene Form gegen BASIC-04, Volt-04 Service, alle kompakten EXTENDED und DA01–DA03 (Kanon › 2). Die Front vor der Trommel
        unterscheidet sich von BASIC-04 und EA04 deutlicher als das Ganze, das Griff, Rahmen und Trommel der Familie teilt.
        Gegenprobe: DA04 mit der Front von BASIC-04 fällt durch."""
        from formgen.models.weapons.volt04 import SHEETS as VOLT04
        refs = {"BA04": self.basic["PARTS"], "K04": VOLT04["K04"].make(SNAP)["PARTS"]}
        refs.update({davinci.sheet_id(k): davinci.load(k, SNAP)["PARTS"] for k in ("d01", "d02", "d03")})
        for key in extended.MODELS:
            if kanon.klasse(extended.sheet_id(key)) == "Kompakt":
                refs[extended.sheet_id(key)] = extended.load(key, SNAP)["PARTS"]
        own = {k: extended.side_iou(v, self.parts, **FRAME) for k, v in refs.items()}
        self.assertLess(max(own.values()), IOU_MAX, max(own.items(), key=lambda kv: kv[1]))
        self.assertIn("EA04", own)
        for key in ("BA04", "EA04"):
            front = front_iou(refs[key], self.parts, self.f_front)
            self.assertLess(front, 0.72, key)
            self.assertLess(front, own[key] - 0.05, f"{key}: Front unterscheidet stärker als das Ganze")
        start = self.f_front
        borrowed = [p for p in self.parts if (b := extended.bounds(p)) is None or b[0][0] < start]             + [p for p in self.basic["PARTS"] if (b := extended.bounds(p)) and b[1][0] > start]
        self.assertGreaterEqual(front_iou(self.basic["PARTS"], borrowed, start), 0.72)

    def test_no_floating_parts(self):
        self.assertEqual(len(extended.components(self.parts)), 1, extended.components(self.parts)[1:])
        moved = copy.deepcopy(self.parts)   # Gegenprobe: Steinfassung 40 mm nach außen → eigene Gruppe
        next(p for p in moved if p["id"] == "castone_bezel").update(a0=60, a1=63)
        self.assertGreater(len(extended.components(moved)), 1)

    def test_proportions(self):
        f = [b for p in self.parts if (b := extended.bounds(p))]
        length = max(b[1][0] for b in f) - min(b[0][0] for b in f)
        self.assertAlmostEqual(length / 1000, self.data["META"]["reference_length_m"], delta=0.005)

    def test_top_line_and_one_angle(self):
        """Gerade Oberkante des Laufmantels; genau ein Schrägwinkel (18°, Nase) an Mantel, Ring und Rahmen. Gegenprobe: ein zweiter
        Winkel (Ringpfosten oben 20 mm zurückgesetzt) wird gemeldet."""
        top = self.c["TOP"]
        self.assertEqual(max(u for _, u in self.ids["upper"]["pts"]), top)
        self.assertLessEqual(max(u for _, u in self.ids["anello"]["pts"]), top)
        main = [self.ids[pid] for pid in ("upper", "anello", "frame")]
        self.assertEqual(slant_angles(main), {round(SLOPE_DEG)})
        self.assertAlmostEqual(math.degrees(math.atan(self.c["SLOPE"])), SLOPE_DEG)
        bent = copy.deepcopy(main)
        rf = self.c["RING_F"]
        bent[1]["pts"] = [(f - 20 if f == rf and u > 0 else f, u) for f, u in bent[1]["pts"]]
        self.assertNotEqual(slant_angles(bent) - slant_angles(main), set())

    def test_anello_ring(self):
        """Leitmerkmal 1: Der Ring ist geschlossen (Öffnung > 8 000 mm² in der Seitensilhouette), sitzt unten auf der Höhe der
        Griffkappe und oben am Laufmantel; vor dem Griff liegt kein Ringmaterial (Innenkante folgt dem Griff BGM-1). Gegenproben:
        offener Pfosten, Innenkante 15 mm weiter vorn."""
        self.assertGreater(enclosed(self.parts), 8000)
        ring = self.ids["anello"]
        self.assertEqual(min(u for _, u in ring["pts"]), min(u for _, u in self.ids["grip_cap"]["pts"]), "Boden auf Höhe der Griffkappe")
        self.assertGreater(max(u for _, u in ring["pts"]), self.c["SH_LOW"], "steckt im Laufmantel")

        def ahead_of_grip(r):
            """Zeilen zwischen Ringboden und Griffoberkante mit Ringmaterial bis 30 mm vor der Griffvorderkante (Finger der Griffhand)."""
            mr = extended.side_mask([r], **FRAME)
            mg = extended.side_mask([self.ids["grip"]], **FRAME)
            top_u = FRAME["lo"][1] + FRAME["size"][1] - 1
            hits = 0
            for i in np.nonzero(mg.any(axis=1))[0]:
                if self.c["RING_B"] + self.c["RT"] + 2 <= top_u - i <= self.c["GRIP_TOP"] - 2:
                    j = int(np.nonzero(mg[i])[0].max())
                    hits += int(mr[i, j + 1:j + 30].any())
            return hits
        self.assertEqual(ahead_of_grip(ring), 0)
        moved = copy.deepcopy(ring)
        moved["cuts"][0]["pts"] = [(f + 15 if f < 40 else f, u) for f, u in moved["cuts"][0]["pts"]]
        self.assertGreater(ahead_of_grip(moved), 0)
        post_cut = dict(shape="prof", pts=[(self.c["RING_F"] - 20, -40), (self.c["RING_F"] + 5, -40), (self.c["RING_F"] + 5, -30),
                                           (self.c["RING_F"] - 20, -30)], w=60)
        opened = [dict(p, cuts=p["cuts"] + [post_cut]) if p["id"] == "anello" else p for p in self.parts]
        self.assertLess(enclosed(opened), 8000)

    def test_castone(self):
        """Leitmerkmal 2 und Blickfang: Siegelkopf, Fassung und Leuchtstein konzentrisch auf dem Ringpfosten; der Kopf ist größer als
        der Pfosten (steht vor wie ein Siegelring), Fassung und Stein nur links (Ego-Seite). Gegenproben: in den Mantel verschoben,
        Kopf kleiner als der Pfosten."""
        seat, bezel, glow = (self.ids[pid] for pid in ("castone_seat", "castone_bezel", "castone_glow"))
        c = tuple(self.c["CASTONE"])
        self.assertTrue(all(tuple(p["c"]) == c for p in (seat, bezel, glow)))
        self.assertEqual(lights([seat, bezel, glow]), ["castone_glow"])
        self.assertEqual((bezel["mat"], bezel["r"], glow["r"]), ("trim",) + tuple(self.c["CAST_R"]))
        self.assertTrue(bezel["a0"] > 0 and glow["a0"] > 0, "Fassung und Stein links")
        self.assertLess(seat["a0"], 0, "Kopf quer durch den Pfosten")
        ring = self.ids["anello"]   # Pfosten und Öffnung aus der Geometrie des Rings (Richter 0.81, 4a)
        hole = ring["cuts"][0]["pts"]
        post = (max(f for f, _ in hole), max(f for f, _ in ring["pts"]))
        low, high = min(u for _, u in hole), max(u for _, u in hole)
        self.assertEqual(post[1] - post[0], self.c["RT"])

        def on_post(p):
            (fc, uc), r = p["c"], p["r"]
            return post[0] <= fc <= post[1] and low < uc - r and uc + r < high and r > (post[1] - post[0]) / 2
        self.assertTrue(on_post(seat))
        self.assertFalse(on_post(dict(seat, c=(c[0], 60))), "Gegenprobe: in den Laufmantel verschoben")
        self.assertFalse(on_post(dict(seat, c=(c[0] - 40, c[1]))), "Gegenprobe: in die Öffnung verschoben")
        self.assertFalse(on_post(dict(seat, r=5.0)), "Gegenprobe: kleiner als der Pfosten")

    def test_one_colour_field(self):
        """Eine große Farbfläche: Laufmantel und Ring in `shell` sind die größte Rolle der Seite (≥ 50 %)."""
        shares = extended_lines.role_shares(self.parts)
        self.assertEqual(max(shares, key=shares.get), "shell")
        self.assertGreaterEqual(shares["shell"], 0.5)
        split = [dict(p, mat="graphite") if p["id"] == "anello" else p for p in self.parts]   # Gegenprobe: Ring als Rahmen
        self.assertLess(extended_lines.role_shares(split)["shell"], 0.5)

    def test_shaped_sections(self):
        ids = ("upper", "anello", "frame")
        self.assertEqual([pid for pid in ids if boxy(self.ids[pid])], [])
        self.assertTrue(boxy(dict(self.ids["anello"], cuts=self.ids["anello"]["cuts"][:1])))   # Gegenprobe: Ring ohne Fasen

    def test_detail_and_clarity_in_band(self):
        row = {**kanon.detail(self.parts), **kanon.clarity(self.parts)}
        problems = [k for k in ("axis", "dirs", "parts", "forms", "round", "mats") if row[k] < BAND_K[k]]
        problems += ["boxy"] if row["boxy"] > BAND_K["boxy"] else []
        self.assertEqual(problems, [], row)

    def test_fill_with_opening(self):
        """Füllgrad aus der Seitensilhouette mit Schnitten (der Kanon misst ohne Booleans und zählt die Ringöffnung als gefüllt, 0,67):
        über dem Band der Kompakten (≤ 0,40) nur um den Ring selbst, ≤ 0,50 (Richter 0.81, 4b). Gegenprobe: Ring ohne Öffnung."""
        def fill(parts):
            m = extended.side_mask(parts)
            rows, cols = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0))
            return m.sum() / ((rows[-1] - rows[0] + 1) * (cols[-1] - cols[0] + 1))
        self.assertLessEqual(fill(self.parts), 0.50)
        self.assertGreater(fill([dict(p, cuts=[]) if p["id"] == "anello" else p for p in self.parts]), 0.50)

    def test_source_hash(self):
        a = davinci.source("d04", SNAP)
        self.assertEqual(a, davinci.source("d04", SNAP))
        self.assertIn("formgen/models/davinci/d04_davinci.py", a["files"])
        self.assertNotIn("basic/pilot/w04_hand_cannon_v21.py", a["files"], "kein Umbau von BASIC-04")
        self.assertFalse(any("models/extended" in f or any(f"d0{n}_davinci" in f for n in (1, 2, 3)) for f in a["files"]),
                         "kein Umbau von EA04 oder DA01–DA03")

    def test_series_sheet(self):
        """DA04 kommt allein über das Register in Serienbau und Website; der Blattadapter kennt die Handkanone als Typ 04 (0.81)."""
        from formgen.models.weapons import design_sheets
        from formgen.models.weapons.authored import SERIES
        self.assertEqual(SERIES["DaVinci"], ("DA01", "DA02", "DA03", "DA04"))
        info = design_sheets.DAVINCI["DA04"].author(SNAP)["INFO"]
        self.assertEqual((info["num"], info["type"], info["type_de"], info["source_id"], info["signature_skin"]),
                         ("04", "hand_cannon", "Handfeuerwaffe", "DAVINCI-04", "porpora"))
        nums = {sid: design_sheets.DAVINCI[sid].author(SNAP)["INFO"]["num"] for sid in ("DA01", "DA02", "DA03")}
        self.assertEqual(nums, {"DA01": "01", "DA02": "02", "DA03": "03"}, "bisherige Nummern unverändert")
        from unittest import mock
        odd = copy.deepcopy(self.data)
        odd["META"]["type"] = "side_arm"   # Gegenprobe: unbekannter Typ hat keine Nummer
        with mock.patch.object(design_sheets.DesignSheet, "make", return_value=odd):
            with self.assertRaises(KeyError):
                design_sheets.DAVINCI["DA04"].author(SNAP)

    def test_snapshot_released(self):
        self.assertFalse(any(n == "basic" or n.startswith("basic.") for n in sys.modules))
        self.assertNotIn(str(SNAP), sys.path)


@unittest.skipIf(SNAP is None, REASON)
class TestPorpora(unittest.TestCase):
    """Signature-Skin von DA04 (Kanon › 5 wie Sfumato/Sanguigna/Bronzo): Silberstift auf purpurn grundiertem Papier; Hauptfarbe
    dominiert, Sekundärfarbe deutlich, Akzent sparsam, Leuchte hebt sich ab, eigener Ton gegen alle übrigen Skins, deutlich anders als
    die drei Signature-Skins der Serie."""

    @classmethod
    def setUpClass(cls):
        cls.parts = davinci.load("d04", SNAP)["PARTS"]
        with (davinci.ROOT / "skins.toml").open("rb") as stream:
            cls.skins = tomllib.load(stream)["skins"]
        cls.style = cls.skins["porpora"]

    def test_declared(self):
        self.assertTrue(self.style["formgen"])
        self.assertIn("porpora", extended_lines.skins(), "auch als Finish frei wählbar")
        self.assertEqual(len(set(davinci.SKINS.values())), len(davinci.SKINS), "je Modell ein eigener Signature-Skin")

    def test_shares_and_contrast(self):
        shares = extended_lines.role_shares(self.parts)
        self.assertGreaterEqual(shares["shell"], 0.5, "Hauptfarbe dominiert")
        self.assertGreaterEqual(shares["graphite"] + shares.get("anodized", 0), 0.15, "Sekundärfarbe Silber deutlich")
        self.assertLessEqual(shares.get("accent", 0) + shares.get("trim", 0), 0.05, "Akzent sparsam")
        r = self.style["roles"]
        self.assertGreaterEqual(extended_lines.delta_e(r["shell"], r["graphite"]), 10)
        self.assertGreaterEqual(extended_lines.delta_e(r["energy"], r["shell"]), 25)
        others = [s["roles"]["shell"] for k, s in self.skins.items() if k != "porpora" and "shell" in s.get("roles", {})]
        self.assertGreaterEqual(min(extended_lines.delta_e(r["shell"], o) for o in others), 10, "eigener Schalenton")
        for name in ("sfumato", "sanguigna", "bronzo"):   # die Signature-Skins der Serie: Haupt- und Sekundärfarbe deutlich anders
            o = self.skins[name]["roles"]
            self.assertGreaterEqual(extended_lines.delta_e(r["shell"], o["shell"]), 20, name)
            self.assertGreaterEqual(extended_lines.delta_e(r["graphite"], o["graphite"]), 20, name)
        dark_drum = [dict(p, mat="dark_metal") if p["id"] == "cylinder" else p for p in self.parts]   # Gegenprobe: Trommel dunkel (r0)
        shares = extended_lines.role_shares(dark_drum)
        self.assertLess(shares["graphite"] + shares.get("anodized", 0), 0.15)

    def test_finish(self):
        s = davinci.skin("porpora")
        self.assertEqual(s["shell"]["color"], self.style["roles"]["shell"])
        self.assertGreater(s["trim"]["metal"], 0.9)
        self.assertLess(s["trim"]["rough"], s["shell"]["rough"], "Goldfassung glänzt mehr als die Beschichtung")


@unittest.skipIf(SNAP is None, REASON)
class TestExportStamp(unittest.TestCase):
    """Export nur bei fehlenden oder veralteten Dateien (Projektregel); Blender wird hier nie gestartet."""

    def test_current(self):
        from formgen import ballon_kit
        data = davinci.load("d01", SNAP)
        want = davinci.stamp("d01", data, ballon_kit.snapshot())
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            files = davinci.outputs("d01", data, target)
            self.assertFalse(davinci.current(target, want, files))
            for f in files:
                f.write_bytes(b"x")
            (target / "export.json").write_text(json.dumps(want))
            self.assertTrue(davinci.current(target, want, files))
            self.assertFalse(davinci.current(target, dict(want, skin_sha256="0"), files))   # Gegenprobe: Skin geändert
            (target / "export.json").write_text(json.dumps(want)[:20])                     # Richter R4: abgeschnittener Stempel
            self.assertFalse(davinci.current(target, want, files))
            (target / "export.json").write_text("")
            self.assertFalse(davinci.current(target, want, files))
            davinci.write_stamp(target / "export.json", want)                              # atomar geschrieben, wieder gültig
            self.assertTrue(davinci.current(target, want, files))
            self.assertEqual([p.name for p in target.iterdir() if p.name.startswith(".export.json")], [], "keine Restdatei")
            files[0].unlink()
            self.assertFalse(davinci.current(target, want, files))                          # Gegenprobe: Datei fehlt


@unittest.skipIf(SNAP is None, REASON)
class TestPreviewStamp(unittest.TestCase):
    """Vorschau nur bei fehlenden oder veralteten Bildern (Richter 0.52, Befund 7); gerendert wird hier nicht."""

    def test_current(self):
        from unittest import mock
        want = davinci.preview_stamp("d01", (40, 20), ("side_left",), SNAP)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            files = davinci.preview_files("d01", out, ("side_left",))
            for f in files:
                f.write_bytes(b"x")
            (out / "preview.json").write_text(json.dumps(want))
            with mock.patch.object(davinci, "evaluate", side_effect=AssertionError("kein Rendern bei passendem Stempel")):
                self.assertEqual(davinci.preview("d01", out, (40, 20), ("side_left",), SNAP), files)
            self.assertFalse(davinci.current(out, dict(want, skin="0"), files, name="preview.json"))   # Gegenprobe: Skin geändert
            self.assertFalse(davinci.current(out, dict(want, size=[80, 40]), files, name="preview.json"))   # Gegenprobe: Größe
            self.assertEqual(want["clay"], tomllib.loads((davinci.ROOT / "skins.toml").read_text())["render"]["clay"])   # R7: Farbe aus skins.toml
            self.assertFalse(davinci.current(out, dict(want, clay="#000000"), files, name="preview.json"))   # Gegenprobe: Clay geändert
            import hashlib   # Richter R6: der Vorschaucode (Clay-Farbe, Bogen) steht im Stempel; geändert → ungültig
            self.assertEqual(want["preview_code"], hashlib.sha256(Path(davinci.__file__).read_bytes()).hexdigest())
            changed = dict(want, preview_code=hashlib.sha256(b"anderer Vorschaucode").hexdigest())
            self.assertFalse(davinci.current(out, changed, files, name="preview.json"))
            with mock.patch.object(davinci, "evaluate", side_effect=RuntimeError("gerendert")):   # Gegenprobe: force rendert
                with self.assertRaisesRegex(RuntimeError, "gerendert"):
                    davinci.preview("d01", out, (40, 20), ("side_left",), SNAP, force=True)

    def test_only_missing_views(self):
        """Richter R5: passt der Stempel und fehlt nur eine Ansicht, wird genau diese gerendert; Gegenprobe: veralteter Stempel → alle."""
        from unittest import mock
        from PIL import Image
        from formgen import raster
        views = ("side_left", "top")
        want = davinci.preview_stamp("d01", (40, 20), views, SNAP)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            files = davinci.preview_files("d01", out, views)
            for f in files:
                Image.new("RGB", (40, 20)).save(f)
            davinci.write_stamp(out / "preview.json", want)
            files[1].unlink()
            calls = []
            fake = lambda ev, view, w, h, skin, **kw: calls.append((skin, view)) or Image.new("RGB", (w, h))   # noqa: E731
            with mock.patch.object(davinci, "evaluate", return_value={"parts": []}), \
                    mock.patch.object(raster, "framing", return_value={"scale": 1.0, "center": [0, 0, 0]}), \
                    mock.patch.object(raster, "render", side_effect=fake):
                davinci.preview("d01", out, (40, 20), views, SNAP)
                self.assertEqual(calls, [("clay", "top")])
                self.assertTrue(davinci.current(out, want, files, name="preview.json"))
                calls.clear()
                davinci.write_stamp(out / "preview.json", dict(want, skin="0"))   # Gegenprobe: veralteter Stempel
                davinci.preview("d01", out, (40, 20), views, SNAP)
                self.assertEqual(len(calls), 4)


if __name__ == "__main__":
    unittest.main()
