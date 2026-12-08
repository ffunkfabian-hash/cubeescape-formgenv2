"""DaVinci-02 „Terzina“ – Premium-Impulsgewehr, zweites Modell der Serie DaVinci (Formgen v2 0.79 „Triplet“).

Reines Spiel-Asset für Cube Escape / KYBOS (keine reale Herstellung). Eigenes Modell im BALLON-Kit-Vokabular (reines Python, kein bpy).
Keine Teile oder Umbauten von BASIC-02, EXTENDED-02 oder DaVinci-01: aus `basic.common` kommen nur genormte Familienschnittstellen
(Griffmodul BGM-1, Kastenvisier H4 auf Schiene BRI-22, Gewehrmagazin BMW-R, Feuerwahlhebel, Ladehebel-Form, Schraubenköpfe) und Hilfen.
Geladen über `formgen.davinci`, Vorschau über den v2-Raster, Export über BALLONs unverändertes `tools/blender_build.main`.

Formsprache (Auswahl unter drei Formstudien S1 Terzina, S2 Ala, S3 Vitruvio: docs/davinci.md; Nutzerwahl 05.12.2026)
- Leitmerkmal 1 „Kassette“: eine tiefe, ruhige Laufkassette (u 34 … TOP, 98 mm, darunter die Griffleiste) aus der Schale; Schale und Kassette bilden eine
  zusammenhängende Farbfläche vom Schaft bis zur Nasenkappe. Darüber die gerade Oberkante (TOP über die ganze Länge, wie die Linea
  von DA01) mit Rückenleiste aus dunklem Titan und der einzigen Goldlinie.
- Leitmerkmal 2 „Terzina“: drei runde Taktfenster ganz durch die Kassette (Salve = drei), gleich groß, gleich weit, auf einer Höhe;
  papierfarbene Rahmen (Sekundärfarbe) beidseitig, in jedem Fenster ein Leuchtring auf der Mittelebene (Salvenanzeige, eine Leuchtfunktion). Das Trio ist der eine
  Blickfang; die Fenster bleiben in der Silhouette offen.
- Ein Schrägwinkel (18° wie DA01), gespiegelt um den Griff: Nase der Kassette steigt nach vorn, Strebe des Daumenlochschafts vom Griff-
  boden nach hinten, Unterteil hinten im selben Winkel. Alle übrigen langen Kanten waagerecht oder senkrecht.
- Negativraum: Daumenlochschaft als geschlossene Schleife (Familie DaVinci), dazu die drei Fenster.
- Zweiton: Schale `shell` über Graphit (Unterteil, Griffleiste unter der Kassette, Wangenpolster); Fuge am Gehäuse waagerecht (u 84).
- Querschnitte: Schulterfasen 7 × 10 mm an Schale und Schaft, Kielfasen an Unterteil und Griffleiste, Draufsicht-Verjüngung der Front
  hinter den Fenstern.
- Budgets: 1 Blickfang (Fenster-Trio), 2 Leuchtfunktionen (Salvenanzeige, Munitionsanzeige), 1 Grafikband (Goldlinie), 1 Schrift
  (rechts), 3 Akzent-Bedienfunktionen (Feuerwahlhebel, Magazinhalter, Ladehebel).

Herkunft der Zahlen: V = Vorgabe (Familie/Schnittstelle, BASIC-02 Pilot v2.1, `basic.common`, DA01), A = Annahme (Entwurf 0.79, an den
Rastervorschauen gesichtet), G = gemessen. Zahlen ohne Kennung sind A. Maße mm; f nach vorn, u nach oben, x nach links; Socket_Hand = 0.
"""
import math

from basic.arms.ego import GRIPS as _EGO
from basic.common import (part, prof, box, cyl, cut_box, screws, mirror, rail, selector, charging_handle, grip_v21,
                          holo_kasten, rifle_mag, R_BODY, R_MID, R_SMALL, R_FINE)
from basic.variant import collect

META = dict(id='DAVINCI-02', num='D02', sheet_id='DA02', series='DaVinci', type='pulse_rifle', type_de='Impulsgewehr',
            type_en='Pulse Rifle', family='BASIC', name='DaVinci', nick='Terzina', skin='sanguigna', ammo='primary', fire='burst',
            burst=3, reference_length_m=0.845, reference_length_source='G: Hülle des Netzes (extended.bounds), BASIC-02 0,82 m (V)',
            inspired_by='BASIC-Familie (Materialrollen, Schichtung, Radien); DaVinci-01 (Oberkante, Schrägwinkel, Schleife)',
            summary='Premium-Impulsgewehr: tiefe Laufkassette unter der geraden Oberkante, drei runde Taktfenster, Daumenlochschaft.')
ASSEMBLIES = [
    dict(id='receiver', de='Hauptgehäuse', en='Receiver'),
    dict(id='barrel', de='Lauf', en='Barrel'),
    dict(id='ammo', de='Munitionsversorgung', en='Ammunition feed'),
    dict(id='sight', de='Visier', en='Sight'),
    dict(id='grip_controls', de='Griff und Bedienung', en='Grip and controls'),
    dict(id='support', de='Stützbereich', en='Support'),
    dict(id='stock', de='Schaft', en='Stock'),
    dict(id='mechanism', de='Bewegliche Mechanik', en='Moving mechanism'),
]

BORE = 100           # V: Laufachse BASIC-02
TOP = 132            # A: Oberkante; 32 über der Laufachse wie DA01 → Visierlinie TOP + 10,5 + 26 = 168,5 → 68,5 über dem Lauf
SPLIT = 84           # V(DA01): Zweiton-Fuge waagerecht
F_REAR, F_RISE, F_CAP, F_NOSE = -120, 372, 430, 466   # A: Gehäuseende, Beginn Nasenschräge, Fuge Kassette/Nasenkappe, Stirn
F_BUTT = -290        # A: Schaftende vor Zwischenlage und Kappe (Gesamtlänge 845 G, BASIC-02 0,82 m)
HALF = 23.0          # V(DA01): halbe Schalenbreite
CAS_LOW = 34         # A: Unterkante der Kassette (Leitmerkmal 1: 98 mm tief), darunter die Griffleiste 16,5 mm
SLOPE = math.tan(math.radians(18))   # V(DA01): einziger Schrägwinkel
REAR_LOW = 42 + (-56 - F_REAR) * SLOPE   # A: Unterteil hinten steigt im Winkel zum Schaft (u ≈ 62,8)
PORTS = (222, 290, 358)                  # A: Taktfenster, Abstand 68 mm
PORT_U, PORT_R = 64, 19.0                # A: Fenster Ø 38, 8 mm unter dem Lauf; Rahmen Ø 46 endet 7 mm über der Kassettenunterkante
BAND = TOP - 12      # A: Goldlinie 1,4 mm hoch, 2 mm unter der Schulterfase
STOCK_HALF = 21.0    # V(DA01): Schaft 42 mm


def nose_low(f):
    """A: Unterkante der Kassette/Nase – waagerecht bis F_RISE, dann 18° steigend."""
    return CAS_LOW + max(0.0, f - F_RISE) * SLOPE


def strut_low(f):
    """V(DA01): Unterkante der Schaftstrebe – 18° vom Griffboden (f −46, u −76) zur Schaftkappe."""
    return -76 + (-46 - f) * SLOPE


def strut_high(f):
    return strut_low(f) + 30


def shoulders(f0, f1, half, top, w=7.0, h=10.0):
    """Schulterfasen als Querprofil-Schnitt beidseitig (wie DA01)."""
    return [dict(shape='xprof', f0=f0, f1=f1, cu=0, pts=[(sx * (half - w), top + 1), (sx * (half + 2), top + 1), (sx * (half + 2), top - h)])
            for sx in (1, -1)]


def keel(f0, f1, half, low, w=6.0, h=9.0):
    """Kielfasen unten beidseitig (wie DA01)."""
    return [dict(shape='xprof', f0=f0, f1=f1, cu=0, pts=[(sx * (half - w), low - 1), (sx * (half + 2), low - 1), (sx * (half + 2), low + h)])
            for sx in (1, -1)]


def cw(pts):
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    return list(pts[::-1]) if area > 0 else list(pts)


def taper(stations, u0, u1, out=60.0):
    """Draufsicht-Verjüngung beidseitig (wie DA01)."""
    left = [(f, w) for f, w in stations] + [(stations[-1][0], out), (stations[0][0], out)]
    right = [(stations[0][0], -out), (stations[-1][0], -out)] + [(f, -w) for f, w in stations[::-1]]
    return [dict(shape='plan', pts=cw(left), u0=u0, u1=u1), dict(shape='plan', pts=cw(right), u0=u0, u1=u1)]


FRONT_W = [(384, HALF), (F_CAP, 20.0), (F_NOSE + 4, 20.0)]           # A: Verjüngung erst vor dem letzten Rahmen (Rahmen bleiben plan)

P = []
# ---------------------------------------------------------------- Gehäuse und Kassette (eine Schale)
P += [
    prof('upper', 'Oberes Gehäuse mit Laufkassette', 'Upper receiver with barrel cassette', 'receiver', 'shell',
         'Tragkörper für Verschluss, Lauf und Rückenleiste; Kassette umschließt den Lauf, trägt die Taktfenster',
         'auf dem Unteren Gehäuse, Fuge waagerecht (zwei Querbolzen); vorn Nasenkappe',
         [(F_REAR, SPLIT), (140, SPLIT), (140, CAS_LOW), (F_RISE, CAS_LOW), (F_CAP, nose_low(F_CAP)), (F_CAP, TOP), (F_REAR, TOP)],
         2 * HALF, bevel=R_BODY,
         cuts=shoulders(F_REAR - 1, F_CAP + 1, HALF, TOP) + keel(140, F_RISE + 10, HALF, CAS_LOW) + taper(FRONT_W, CAS_LOW - 2, TOP + 2)
         + [dict(shape='cyl', axis='x', c=(f, PORT_U), a0=-HALF - 3, a1=HALF + 3, r=PORT_R, segs=32) for f in PORTS]   # Fenster ganz durch
         + [cut_box(28, 84, 88, 110, 18, x=-HALF),                     # Auswurffenster rechts
            cut_box(34, 132, 93, 107, 10, x=HALF)]),                   # Ladehebel-Nut links
    prof('lower', 'Unteres Gehäuse', 'Lower receiver', 'receiver', 'graphite', 'Griffmodul, Abzugsgruppe, Magazinschacht',
         'unter dem Oberen Gehäuse; Magazintrichter angeformt',
         [(F_REAR, SPLIT), (F_REAR, REAR_LOW), (-56, 42), (80, 42), (84, 22), (134, 22), (140, CAS_LOW), (140, SPLIT)],
         2 * HALF - 2, bevel=R_BODY, cuts=keel(-56, 80, HALF - 1, 42)),
    prof('mag_well', 'Schachtlippe', 'Magazine well lip', 'receiver', 'trim', 'Blanke Einführkante des Magazintrichters',
         'unten am Trichter des Unterteils', [(83, 19.5), (131, 19.5), (132, 23), (82, 23)], 43, bevel=0.6, iface='BMW-R'),
    part('takedown_pins', 'Querbolzen', 'Takedown pins', 'receiver', 'multi', 'metal', 'Verbinden Ober- und Unterteil',
         'quer durch das Unterteil (lösbar)', bevel=0.4, items=mirror(screws([(-108, 72), (128, 70)], HALF - 1, r=3.4, h=1.0))),
    box('spine', 'Rückenleiste', 'Spine', 'receiver', 'dark_metal', 'Versteift die Schale; trägt die Schiene; Leitlinie der Oberkante',
        'auf das Obere Gehäuse geschraubt, Stufe 2,5 mm', -110, F_CAP - 10, TOP - 1, TOP + 2.5, 16, bevel=1.2),
    box('spine_cap', 'Leistenkappe', 'Spine end cap', 'receiver', 'trim', 'Blanker Abschluss der Rückenleiste vorn',
        'vorn auf der Leiste', F_CAP - 10, F_CAP - 5, TOP - 1, TOP + 2.9, 16.8, bevel=0.5),
    box('counter_bezel', 'Anzeigenrahmen', 'Counter bezel', 'receiver', 'anodized', 'Fasst die Munitionsanzeige (zum Auge)',
        'in die Rückenleiste gesetzt', -104, -74, TOP + 2.0, TOP + 3.6, 13, bevel=0.5),
    box('ammo_counter', 'Munitionsanzeige', 'Ammo counter', 'receiver', 'energy', 'Füllstand oben, im Blick beim Zielen',
        'im Anzeigenrahmen', -100, -78, TOP + 3.2, TOP + 3.9, 8, bevel=0.2),
]
# Terzina: drei Taktfenster mit Rahmen in der Sekundärfarbe und Leuchtringen (Blickfang, Salvenanzeige)
P += [
    part('port_frames', 'Fensterrahmen', 'Port bezels', 'receiver', 'multi', 'anodized',
         'Rahmen der drei Taktfenster, beidseitig; in der Sekundärfarbe (im Skin Papier), damit das Trio auf der Schale steht',
         'in die Kassette gepresst', bevel=0.6,
         items=[dict(shape='cyl', axis='x', c=(f, PORT_U), a0=sx * HALF - 1.0, a1=sx * HALF + 1.6, r=PORT_R + 4.0, r_in=PORT_R - 0.6,
                     segs=32) if sx > 0 else
                dict(shape='cyl', axis='x', c=(f, PORT_U), a0=sx * HALF - 1.6, a1=sx * HALF + 1.0, r=PORT_R + 4.0, r_in=PORT_R - 0.6,
                     segs=32) for f in PORTS for sx in (1, -1)]),
    part('pulse_rings', 'Salvenanzeige', 'Burst rings', 'receiver', 'multi', 'energy',
         'Drei Leuchtringe, je Salvenschuss einer (eine Leuchtfunktion; Blickfang mit den Fenstern)',
         'auf der Mittelebene in den Fenstern, von beiden Seiten sichtbar', bevel=0,
         items=[dict(shape='cyl', axis='x', c=(f, PORT_U), a0=-3.0, a1=3.0, r=PORT_R + 0.5, r_in=PORT_R - 4.5, segs=32) for f in PORTS]),
    part('linea_band', 'Goldlinie', 'Gold line', 'receiver', 'multi', 'decal', 'Feine Linie unter der Schulterfase (einziges Grafikband)',
         'aufgedruckt, beidseitig', bevel=0,
         items=[dict(shape='prof', pts=[(F_REAR + 8, BAND), (F_RISE - 6, BAND), (F_RISE - 6, BAND + 1.4), (F_REAR + 8, BAND + 1.4)], w=0.6,
                     x=sx * (HALF + 0.05)) for sx in (1, -1)]),
    # A: rechts auf der freien Kassettenfläche vor den Fenstern (f 150 … ≈ 196), unter der Goldlinie; linksbündig, läuft nach vorn
    part('text_r', 'Schriftzug', 'Lettering', 'receiver', 'text', 'decal', 'Kennung „DAVINCI-02 ED.I“ (einzige Schrift, Editionsmarke)',
         'aufgedruckt', bevel=0, text='DAVINCI-02  ED.I', size=4.6, f=150, u=104, x=-HALF - 0.05, side=-1, depth=0.12),
]
# Verschluss im Auswurffenster rechts
P += [
    box('bolt_carrier', 'Verschlussträger', 'Bolt carrier', 'mechanism', 'metal', 'Lädt und verriegelt; läuft je Salvenschuss zurück',
        'im Oberen Gehäuse geführt', -20, 96, 90, 110, 26, bevel=R_SMALL, cuts=[cut_box(36, 78, 95, 105, 4, x=-13)],
        move=dict(kind='translate', pivot=(40, BORE, 0), vector_mm=(-42, 0, 0), event='fire')),
    prof('port_cover', 'Auswurfklappe', 'Ejection port cover', 'mechanism', 'dark_metal', 'Deckt das Auswurffenster ab',
         'Scharnier an der Unterkante', [(28, 88), (84, 88), (84, 110), (34, 110), (28, 104)], 1.6, bevel=R_FINE, x=-HALF - 0.6,
         move=dict(kind='rotate', pivot=(56, 88, -HALF - 1), axis='f', range_deg=(0, 75), event='fire',
                   expect=((56, 110, -HALF - 1), (0, 0, -1)))),
]
# Schiene und Kastenvisier H4 (Impuls-Standard, Familienschnittstelle BRI-22) auf der Rückenleiste
P += rail(-44, 60, TOP + 2.5)
P[-1]['cuts'] = [cut_box(-38 + 12 * i, -32 + 12 * i, TOP + 6.5, TOP + 11.5, 30) for i in range(8)]
_sight, SIGHT_ANCHORS = holo_kasten(-12, TOP + 10.5, weapon_type='pulse_rifle')
P += _sight
# ---------------------------------------------------------------- Griffleiste und Nase
P += [
    prof('handguard', 'Griffleiste', 'Fore-end rail', 'support', 'graphite',
         'Griffbereich der Stützhand unter der Kassette; Kiel', 'unter die Kassette geschraubt (Fuge)',
         [(141, CAS_LOW - 16), (F_RISE - 8, CAS_LOW - 16), (F_RISE - 8, CAS_LOW + 0.5), (141, CAS_LOW + 0.5)], 2 * HALF - 6, bevel=R_MID,
         cuts=keel(141, F_RISE - 8, HALF - 3, CAS_LOW - 16, w=5.0, h=7.0)),
    prof('handguard_grip', 'Griffpolster', 'Grip pad', 'support', 'rubber', 'Rutschfeste Zone für die Stützhand',
         'unten auf die Griffleiste geklebt', [(200, CAS_LOW - 19), (340, CAS_LOW - 19), (340, CAS_LOW - 14), (200, CAS_LOW - 14)],
         28, bevel=R_SMALL),
    part('handguard_screws', 'Griffleistenschrauben', 'Fore-end screws', 'support', 'multi', 'trim', 'Halten die Griffleiste',
         'seitlich', bevel=0.2, items=mirror(screws([(156, CAS_LOW - 8), (F_RISE - 22, CAS_LOW - 8)], HALF - 3.2, r=1.7, h=0.7))),
    prof('nose_cap', 'Nasenkappe', 'Nose cap', 'barrel', 'dark_metal', 'Schließt die Kassette; führt den Lauf; Stirnfase',
         'auf die Kassette geschraubt (Fuge)',
         [(F_CAP, nose_low(F_CAP)), (454, nose_low(454)), (F_NOSE, 92), (F_NOSE, 120), (454, TOP), (F_CAP, TOP)], 40, bevel=R_MID,
         cuts=shoulders(F_CAP - 1, F_NOSE + 1, 20.0, TOP, w=6.0, h=9.0)),
    cyl('nose_bushing', 'Laufbuchse', 'Barrel bushing', 'barrel', 'trim', 'Führt den Lauf in der Nasenkappe; blanke Stufe',
        'in die Nasenkappe gepresst', 'f', (BORE, 0), F_NOSE - 4, F_NOSE + 3, 12.5, r_in=10.2, segs=32, bevel=0.5),
]
# ---------------------------------------------------------------- Lauf und Mündung
P += [
    cyl('barrel', 'Lauf', 'Barrel', 'barrel', 'metal', 'Führt das Geschoss', 'im Oberen Gehäuse verschraubt',
        'f', (BORE, 0), 140, 500, 10, segs=32),
    cyl('muzzle', 'Kompensator', 'Compensator', 'barrel', 'dark_metal', 'Rundes Mündungsteil mit Ringnuten und Ports; Socket_Muzzle',
        'auf Laufende geschraubt (lösbar)', 'f', (BORE, 0), 494, 538, 15, r_in=5.5, segs=24, bevel=R_SMALL, iface='BMZ-15',
        cuts=[dict(shape='cyl', axis='f', c=(BORE, 0), a0=500 + 5 * i, a1=501.8 + 5 * i, r=17, r_in=13.6, segs=24) for i in range(3)]
        + [cut_box(518 + 7 * i, 522 + 7 * i, BORE + 4, BORE + 20, 9) for i in range(2)]),
    cyl('muzzle_crown', 'Mündungskrone', 'Muzzle crown', 'barrel', 'trim', 'Blanke Stirnkante', 'vorn am Kompensator',
        'f', (BORE, 0), 536, 542, 13.5, r_in=6, segs=24, bevel=0.6),
]
# ---------------------------------------------------------------- Griff und Bedienung (Familienschnittstelle BGM-1)
P += grip_v21(top=42)
P += selector(8, 68, x=HALF - 1 + 1.5)
P += [dict(p, id='selector_r', de='Feuerwahlhebel rechts', en='Fire selector right', x=-HALF + 1 - 1.5) for p in selector(8, 68)]
P += charging_handle(98, 100, x=HALF + 0.5, travel=58)
P += [part('mag_release', 'Magazinhalter', 'Magazine release', 'grip_controls', 'cyl', 'accent', 'Löst das Magazin',
           'Druckknopf links', bevel=R_FINE, axis='x', c=(70, 58), a0=HALF - 2, a1=HALF + 2.5, r=5, segs=24,
           move=dict(kind='translate', pivot=(70, 58, HALF), vector_mm=(0, 0, -2.5), event='reload'))]
# ---------------------------------------------------------------- Magazin wie BASIC-02 (V: BMW-R, 38 × 104, 4°), Sichtschlitze
# A: 8 mm weiter vorn als an BASIC-02 (f 80 läge 3 mm im Abzugsbügel BGM-1), wie DA01 (f 88)
_m = rifle_mag(88, 62, depth=38, length=104, tilt=4, w=24, curve=0)
for p in _m:
    if p['id'] == 'magazine':
        p['cuts'] = [dict(shape='prof', pts=[(98 - 0.07 * (uu - 62), uu), (116 - 0.07 * (uu - 62), uu), (116 - 0.07 * (uu + 2.4 - 62), uu + 2.4),
                                             (98 - 0.07 * (uu + 2.4 - 62), uu + 2.4)], w=3, x=sx * 12)
                     for uu in (-14, -24, -34) for sx in (1, -1)]
    if p['id'] == 'magazine_base':
        p['mat'] = 'dark_metal'
    if p['id'] == 'magazine_round':
        p['mat'] = 'brass'
P += _m
# ---------------------------------------------------------------- Schaft: Daumenloch-Schleife (Familie DaVinci)
_web = [(-46, -76), (-40, -64), (-37, -52), (-33, -22), (-21, 12), (-12, 42)]   # V: 1 mm hinter dem Griffrücken BGM-1 (grip_v21)
HOLE = [(-140, TOP - 30), (-256, TOP - 30), (-268, TOP - 42), (-268, strut_high(-268) + 10), (-256, strut_high(-256)),
        (-62, strut_high(-62)), (-50, -36), (-46, -20), (-36, 12), (-46, 40), (-86, 54), (-140, 66)]
P += [
    prof('stock', 'Daumenlochschaft', 'Thumbhole stock', 'stock', 'shell',
         'Schleife aus Kamm, Kolbenrücken und Strebe; Oberkante setzt die Oberkante fort, Strebe im 18°-Winkel zum Griffboden',
         'an der Schaftverbindung verschraubt, Strebe am Griffboden', [(F_REAR, TOP), (F_BUTT, TOP), (F_BUTT, strut_low(F_BUTT))]
         + _web + [(-56, 42), (F_REAR, REAR_LOW)], 2 * STOCK_HALF, bevel=R_BODY,
         cuts=[dict(shape='prof', pts=HOLE, w=60)] + shoulders(F_BUTT - 1, F_REAR + 1, STOCK_HALF, TOP)),
    part('stock_collar', 'Schaftverbindung', 'Stock collar', 'stock', 'xprof', 'dark_metal',
         'Verriegelt Schaft und Gehäuse; Materialwechsel', 'Ring um die Fuge Gehäuse/Schaft', bevel=R_FINE,
         f0=F_REAR - 6, f1=F_REAR + 4, cu=0,
         pts=[(-HALF + 0.6, 62), (HALF - 0.6, 62), (HALF + 0.7, 68), (HALF + 0.7, TOP - 10.5),
              (HALF - 7.2, TOP + 0.6), (-HALF + 7.2, TOP + 0.6), (-HALF - 0.7, TOP - 10.5), (-HALF - 0.7, 68)]),
    part('cheek_pads', 'Wangenpolster', 'Cheek pads', 'stock', 'multi', 'graphite', 'Anlage für die Wange, beidseitig',
         'auf die Kammflanken geklebt', bevel=R_SMALL,
         items=[dict(shape='prof', pts=[(-250, TOP - 26), (-164, TOP - 26), (-164, TOP - 12), (-250, TOP - 12)], w=1.4,
                     x=sx * STOCK_HALF) for sx in (1, -1)]),
    part('sling_cups', 'Riemenaufnahmen', 'Sling cups', 'stock', 'multi', 'dark_metal', 'Schnellkupplung für den Trageriemen',
         'eingepresst, beidseitig am Kolbenrücken und vorn an der Kassette', bevel=0.3,
         items=mirror([dict(shape='cyl', axis='x', c=(-279, 70), a0=STOCK_HALF - 1.5, a1=STOCK_HALF + 1.2, r=6.0, r_in=2.6, segs=16),
                       dict(shape='cyl', axis='x', c=(405, 62), a0=21.6 - 1.5, a1=21.6 + 1.2, r=5.5, r_in=2.4, segs=16)])),
    part('stock_screws', 'Schaftschrauben', 'Stock screws', 'stock', 'multi', 'trim', 'Halten den Schaft an der Verbindung',
         'seitlich am Schaftpfosten', bevel=0.2, items=mirror(screws([(-130, 80), (-130, 98)], STOCK_HALF, r=1.7, h=0.7))),
    prof('butt_spacer', 'Zwischenlage', 'Butt spacer', 'stock', 'trim', 'Blanke Lage zwischen Schaft und Kappe',
         'zwischen Schaft und Kappe', [(F_BUTT, strut_low(F_BUTT) + 1), (F_BUTT, TOP - 0.5), (F_BUTT - 2.5, TOP - 0.5),
                                       (F_BUTT - 2.5, strut_low(F_BUTT) + 1)], 2 * STOCK_HALF - 1, bevel=0.4),
    prof('butt_pad', 'Schaftkappe', 'Butt pad', 'stock', 'rubber', 'Rutschfeste Anlage an der Schulter', 'auf das Schaftende gesteckt',
         [(F_BUTT - 2.5, strut_low(F_BUTT) - 1), (F_BUTT - 2.5, TOP), (F_BUTT - 9, TOP - 1), (F_BUTT - 13, TOP - 8),
          (F_BUTT - 13, strut_low(F_BUTT) + 8), (F_BUTT - 9, strut_low(F_BUTT) + 1)], 2 * STOCK_HALF + 1, bevel=R_MID,
         cuts=[cut_box(F_BUTT - 14, F_BUTT - 10, 16 + 14 * i, 19 + 14 * i, 50) for i in range(8)]),
]
PARTS = P

# ---------------------------------------------------------------- Anker, Weltpunkte, Aktionen
ANCHORS = {
    'Socket_Hand': dict(at=(0, 0, 0), part='grip', note='Haupthand, auf der Griffachse (V: BGM-1)'),
    'Socket_SupportHand': dict(at=(270, CAS_LOW - 16, 0), part='handguard', note='Mitte Griffleiste über dem Polster, Stützhand umgreift'),
    'Socket_Muzzle': dict(at=(542, BORE, 0), part='muzzle_crown', note='Stirnfläche Mündungskrone auf der Laufachse'),
    'Socket_MagWell': dict(at=(107, 62, 0), part='mag_well', note='Einrastpunkt Magazin (Schnittstelle BMW-R)'),
    'Socket_Charge': dict(at=(114, 100, HALF + 5), part='charging_handle', note='Griffpunkt Ladehebel links'),
}
ANCHORS.update(SIGHT_ANCHORS)
EJECT = dict(at=(56, 99, -20), dir=(0.3, 0.4, -1.0), case='rifle',
             src='A: Mitte Auswurffenster rechts (port_cover), Hülse nach rechts, etwas hoch und vorn (wie BASIC-02)')
_CONTACT = {'grip': ((-3, -6, -16.5), 'V: Griff BGM-1 wie die Familie'),
            'support': ((270, CAS_LOW - 19, -2), 'A: unter dem Griffpolster'),
            'mag': ((116, -14, 12.5), 'A: linke Magazinseite'),
            'charge': ((114, 100, HALF + 5), 'A: Ladehebel links')}
EGO_GRIPS = {k: dict(g, contact=_CONTACT[k][0], src=_CONTACT[k][1]) for k, g in _EGO.items()}
POINTS = collect(EJECT, EGO_GRIPS, dict(eject='upper', grip='grip', support='handguard_grip'))
ACTIONS = {
    'fire_burst': dict(de='Salve aus drei Schüssen (Verschluss sichtbar)', frames=24, step=1, keys={
        'trigger': [(0, 0), (3, 1), (12, 1), (14, 0)], 'port_cover': [(0, 0), (4, 1), (24, 1)],
        'bolt_carrier': [(0, 0), (3, 0), (5, 1), (7, 0), (9, 1), (11, 0), (13, 1), (15, 0)]},
        events=[(3, 'shot'), (7, 'shot'), (11, 'shot')], view=(-0.85, -0.25, 0.45)),
    'reload_empty': dict(de='Nachladen aus leerem Zustand', frames=84, keys={
        'mag_release': [(0, 0), (6, 1), (14, 0)],
        'magazine': [(0, 0), (6, 0), (18, 1), (34, 1), (50, 0)],
        'charging_handle': [(0, 0), (58, 0), (66, 1), (72, 0)],
        'port_cover': [(0, 1), (84, 1)]},
        events=[(18, 'mag_out'), (50, 'mag_seated'), (66, 'charge'), (72, 'ready')]),
}
EXPLODE = {'sight': (0, 110, 0), 'ammo': (30, -140, 0), 'stock': (-110, 0, 0), 'barrel': (150, 0, 0), 'support': (0, -60, 0),
           'grip_controls': (-10, -80, 0), 'mechanism': (0, 0, -90), 'receiver': (0, 0, 0)}
HERO = (0.78, -0.50, 0.40)   # A: Produktbild von links vorn oben – Taktfenster (Blickfang) zur Kamera
