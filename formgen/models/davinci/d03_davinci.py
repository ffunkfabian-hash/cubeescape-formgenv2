"""DaVinci-03 „Cannocchiale“ – Premium-Spähergewehr, drittes Modell der Serie DaVinci (Formgen v2 0.80 „Vantage“).

Reines Spiel-Asset für Cube Escape / KYBOS (keine reale Herstellung). Eigenes Modell im BALLON-Kit-Vokabular (reines Python, kein bpy).
Keine Teile oder Umbauten von BASIC-03, EXTENDED-03, DaVinci-01 oder DaVinci-02: aus `basic.common` kommen nur genormte
Familienschnittstellen (Griffmodul BGM-1, Zielfernrohr Z1 „Tropfen“ auf zwei Schienen BRI-22, Gewehrmagazin BMW-R, Feuerwahlhebel,
Ladehebel-Form, Schraubenköpfe) und Hilfen. Geladen über `formgen.davinci`, Vorschau über den v2-Raster, Export über BALLONs
unverändertes `tools/blender_build.main`.

Formsprache (Auswahl unter drei Formstudien S1 Cannocchiale, S2 Bilancia, S3 Riga: docs/davinci.md; Nutzerwahl 06.12.2026)
- Leitmerkmal 1 „Cannocchiale“: Die Front schiebt sich wie ein Auszugsfernrohr in drei Stufen aus. Jede Stufe ist schmaler (46/42/38)
  und flacher (Unterkante u 48/66/82); die Oberkante bleibt eine gerade Linie (TOP über die ganze Länge wie die Linea von DA01), nur die
  Unterkante tritt zurück. Zwei blanke Auszugsringe an den Stufen; die dunkle Rückenleiste und die einzige Goldlinie laufen
  über alle Stufen. Schale, Auszüge und Schaft bilden eine zusammenhängende Farbfläche.
- Leitmerkmal 2 „Obiettivo“: eine Stufenlinse links auf dem ersten Auszug (drei konzentrische Stufen nach außen, innen die
  Fokusanzeige) wiederholt das Fernrohr im Kleinen. Sie ist der eine Blickfang und sitzt vorn auf dem Fernrohrteil, nicht am Gehäuse
  wie der Oculus von DA01.
- Ein Schrägwinkel (18° wie DA01/DA02), gespiegelt um den Griff: Nase des dritten Auszugs steigt nach vorn, Strebe des
  Daumenlochschafts vom Griffboden nach hinten, Unterteil hinten im selben Winkel. Alle übrigen langen Kanten waagerecht oder senkrecht.
- Negativraum: Daumenlochschaft als geschlossene Schleife (Familie DaVinci).
- Zweiton: Schale `shell` über Graphit (Unterteil, Griffleiste unter dem ersten Auszug, Magazin, Wangenpolster); Fuge am Gehäuse waagerecht (u 80).
- Querschnitte: Schulterfasen 7 × 10 mm an Schale, Auszügen und Schaft, Kielfasen an den Auszügen, am Unterteil und an der Griffleiste;
  die Draufsicht verjüngt sich in den drei Stufen.
- Budgets: 1 Blickfang (Stufenlinse), 2 Leuchtfunktionen ohne Visier (Fokusanzeige, Munitionsanzeige), 1 Grafikband (Goldlinie),
  1 Schrift (rechts), 3 Akzent-Bedienfunktionen (Feuerwahlhebel, Magazinhalter, Ladehebel).

Herkunft der Zahlen: V = Vorgabe (Familie/Schnittstelle, BASIC-03 Pilot v2.1, EA03, `basic.common`, DA01/DA02), A = Annahme (Studie S1
0.80 und Ausbau, an den Rastervorschauen gesichtet), G = gemessen. Zahlen ohne Kennung sind A. Maße mm; f nach vorn, u nach oben,
x nach links; Socket_Hand = 0.
"""
import math

from basic.arms.ego import GRIPS as _EGO
from basic.common import (part, prof, box, cyl, cut_box, screws, mirror, rail, selector, charging_handle, grip_v21,
                          scope_tropfen, rifle_mag, R_BODY, R_MID, R_SMALL, R_FINE)
from basic.variant import collect

META = dict(id='DAVINCI-03', num='D03', sheet_id='DA03', series='DaVinci', type='scout_rifle', type_de='Scout-Gewehr',
            type_en='Scout Rifle', family='BASIC', name='DaVinci', nick='Cannocchiale', skin='bronzo', ammo='primary', fire='semi',
            reference_length_m=0.997, reference_length_source='G: Hülle des Netzes (extended.bounds), BASIC-03 0,99 m (V)',
            inspired_by='BASIC-Familie (Materialrollen, Schichtung, Radien); DaVinci-01/-02 (Oberkante, Schrägwinkel, Schleife)',
            summary='Premium-Spähergewehr: Front als Auszugsfernrohr in drei Stufen unter der geraden Oberkante, Stufenlinse, '
                    'Daumenlochschaft.')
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

BORE = 96            # V: Laufachse BASIC-03 / EA03
TOP = 128            # A (Studie S1): Oberkante 32 über der Laufachse wie DA01/DA02
SPLIT = 80           # A: Zweiton-Fuge waagerecht, 16 unter der Laufachse (DA02 84/100)
F_REAR = -120        # V(DA02): Gehäuseende
F_BUTT = -300        # V(EA03): Schaftende vor Zwischenlage und Kappe (Gesamtlänge 997 G, BASIC-03 0,99 m)
HALF = 23.0          # V(DA01): halbe Schalenbreite = erster Auszug
STOCK_HALF = 21.0    # V(DA01): Schaft 42 mm
SLOPE = math.tan(math.radians(18))   # V(DA01): einziger Schrägwinkel
# Cannocchiale: drei Auszüge (Ende f, Unterkante u, halbe Breite); jede Stufe 16 … 18 mm flacher und 4 mm schmaler (A, Studie S1)
STAGES = ((280, 48, 23.0), (420, 66, 21.0), (600, 82, 19.0))
F1, F2, F_NOSE = (s[0] for s in STAGES)
U1, U2, U3 = (s[1] for s in STAGES)
F_START = 140        # A: Beginn des ersten Auszugs (vor dem Magazinschacht)
F_RISE = 560         # A: Nase steigt ab hier im 18°-Winkel bis zur Stirn (Kante 42 mm, ≥ 40 für die Winkelprüfung)
COLLAR = 10.0        # A: Länge der Auszugsringe; 8 (Studie) war im 160-px-Bild unter 2 px
HG = 16.5            # A: Tiefe der Griffleiste unter dem ersten Auszug (wie DA02); 12 ergab nur 13,6 % Sekundärfarbe (Kanon › 5: ≥ 15 %)
LENS_C, LENS_R = (210, 86), (16.0, 12.0, 8.0)   # A: Stufenlinse: Mitte des ersten Auszugs, drei Stufen nach außen
RAIL_U = TOP - 4     # V(EA03): Schienen in die Leiste versenkt
CU = BORE + 64       # V(EA03): Visierlinie 64 über der Laufachse (Visierhöhe 66 ± 4)
F_OBJ = 74           # V(EA03): Ringstirn des Objektivs, Augenpunkt über dem Griff
SEAT_F, FOOT_F = (-54, -20), (40, 78)   # V(EA03): Schiene unter dem Rohrsattel / unter dem Klemmfuß
REAR_LOW = 40 + (-56 - F_REAR) * SLOPE  # A: Unterteil hinten steigt im Winkel zum Schaft (u ≈ 60,8)
BAND = TOP - 12      # A: Goldlinie 1,4 mm hoch, 2 mm unter der Schulterfase
MUZZLE = (640, 680)  # A (Studie S1): Kompensator 40 mm vor der Stirn


def nose_low(f):
    """A: Unterkante des dritten Auszugs – waagerecht bis F_RISE, dann 18° steigend bis zur Stirn."""
    return U3 + max(0.0, f - F_RISE) * SLOPE


def strut_low(f):
    """V(DA01): Unterkante der Schaftstrebe – 18° vom Griffboden (f −46, u −76) zur Schaftkappe."""
    return -76 + (-46 - f) * SLOPE


def strut_high(f):
    return strut_low(f) + 30


def shoulders(f0, f1, half, top, w=7.0, h=10.0):
    """Schulterfasen als Querprofil-Schnitt beidseitig (wie DA01/DA02)."""
    return [dict(shape='xprof', f0=f0, f1=f1, cu=0, pts=[(sx * (half - w), top + 1), (sx * (half + 2), top + 1), (sx * (half + 2), top - h)])
            for sx in (1, -1)]


def keel(f0, f1, half, low, w=6.0, h=9.0):
    """Kielfasen unten beidseitig (wie DA01/DA02)."""
    return [dict(shape='xprof', f0=f0, f1=f1, cu=0, pts=[(sx * (half - w), low - 1), (sx * (half + 2), low - 1), (sx * (half + 2), low + h)])
            for sx in (1, -1)]


def section(half, low, top, grow=0.0, w=7.0, h=10.0, kw=6.0, kh=9.0):
    """Querschnitt eines Auszugs (Schulter- und Kielfasen), um `grow` vergrößert: Form der Auszugsringe."""
    a, b = half + grow, w - grow * 0.4
    return [(-a + kw - grow * 0.4, low - grow), (a - kw + grow * 0.4, low - grow), (a, low + kh), (a, top - h), (a - b, top + grow),
            (-a + b, top + grow), (-a, top - h), (-a, low + kh)]


P = []
# ---------------------------------------------------------------- Gehäuse und drei Auszüge (eine Farbfläche)
P += [
    prof('upper', 'Oberes Gehäuse mit erstem Auszug', 'Upper receiver with first draw tube', 'receiver', 'shell',
         'Tragkörper für Verschluss, Lauf und Rückenleiste; vorn der erste, breiteste Auszug mit der Stufenlinse',
         'auf dem Unteren Gehäuse, Fuge waagerecht (zwei Querbolzen); vorn der zweite Auszug',
         [(F_REAR, SPLIT), (F_START, SPLIT), (F_START, U1), (F1, U1), (F1, TOP), (F_REAR, TOP)], 2 * HALF, bevel=R_BODY,
         cuts=shoulders(F_REAR - 1, F1 + 1, HALF, TOP) + keel(F_START, F1 + 1, HALF, U1)
         + [cut_box(22, 72, 87, 105, 18, x=-HALF),                     # Auswurffenster rechts
            cut_box(34, 132, 93, 107, 10, x=HALF)]),                   # Ladehebel-Nut links
    prof('draw2', 'Zweiter Auszug', 'Second draw tube', 'receiver', 'shell',
         'Mittlere Stufe des Fernrohrs: 4 mm schmaler, 18 mm flacher als der erste Auszug; führt den Lauf',
         'im ersten Auszug verschraubt (verdeckt unter dem Auszugsring)',
         [(F1 - 6, U2), (F2, U2), (F2, TOP), (F1 - 6, TOP)], 2 * STAGES[1][2], bevel=R_BODY,
         cuts=shoulders(F1 - 7, F2 + 1, STAGES[1][2], TOP) + keel(F1 - 7, F2 + 1, STAGES[1][2], U2)),
    prof('draw3', 'Dritter Auszug mit Nase', 'Third draw tube with nose', 'receiver', 'shell',
         'Schmalste Stufe; Nase steigt im 18°-Winkel zur Stirn, Laufaustritt in der Stirn',
         'im zweiten Auszug verschraubt (verdeckt unter dem Auszugsring)',
         [(F2 - 6, U3), (F_RISE, U3), (F_NOSE, nose_low(F_NOSE)), (F_NOSE, TOP - 10), (F_NOSE - 12, TOP), (F2 - 6, TOP)],
         2 * STAGES[2][2], bevel=R_BODY,
         cuts=shoulders(F2 - 7, F_NOSE + 1, STAGES[2][2], TOP, w=6.0, h=9.0) + keel(F2 - 7, F_RISE, STAGES[2][2], U3, w=5.0, h=7.0)),
    part('collars', 'Auszugsringe', 'Draw collars', 'receiver', 'multi', 'trim',
         'Zwei blanke Ringe an den Stufen des Fernrohrs (Leitmerkmal 1); Querschnitt wie der Auszug, 1 mm größer',
         'auf das Ende des ersten und zweiten Auszugs gepresst', bevel=R_FINE,
         items=[dict(shape='xprof', f0=f - COLLAR, f1=f, cu=0, pts=section(half, low, TOP - 0.4, grow=1.0)) for f, low, half in STAGES[:2]]),
    prof('lower', 'Unteres Gehäuse', 'Lower receiver', 'receiver', 'graphite', 'Griffmodul, Abzugsgruppe, Magazinschacht',
         'unter dem Oberen Gehäuse; Magazintrichter angeformt',
         [(F_REAR, SPLIT), (F_REAR, REAR_LOW), (-56, 40), (86, 40), (90, 22), (130, 22), (136, 40), (F_START, 40), (F_START, SPLIT)],
         2 * HALF - 2, bevel=R_BODY, cuts=keel(-56, 86, HALF - 1, 40)),
    prof('mag_well', 'Schachtlippe', 'Magazine well lip', 'receiver', 'trim', 'Blanke Einführkante des Magazintrichters',
         'unten am Trichter des Unterteils', [(91, 19.5), (129, 19.5), (130, 23), (90, 23)], 2 * HALF - 3, bevel=0.6, iface='BMW-R'),
    part('takedown_pins', 'Querbolzen', 'Takedown pins', 'receiver', 'multi', 'metal', 'Verbinden Ober- und Unterteil',
         'quer durch das Unterteil (lösbar)', bevel=0.4, items=mirror(screws([(-108, 70), (128, 68)], HALF - 1, r=3.4, h=1.0))),
    box('spine', 'Rückenleiste', 'Spine', 'receiver', 'dark_metal',
        'Versteift Schale und Auszüge; trägt die Schienen; Leitlinie der Oberkante über alle Stufen',
        'auf das Obere Gehäuse und die Auszüge geschraubt, Stufe 2,5 mm', -110, F_NOSE - 24, TOP - 1, TOP + 2.5, 16, bevel=1.2),
    box('spine_cap', 'Leistenkappe', 'Spine end cap', 'receiver', 'trim', 'Blanker Abschluss der Rückenleiste vorn',
        'vorn auf der Leiste', F_NOSE - 24, F_NOSE - 19, TOP - 1, TOP + 2.9, 16.8, bevel=0.5),
    box('counter_bezel', 'Anzeigenrahmen', 'Counter bezel', 'receiver', 'anodized', 'Fasst die Munitionsanzeige (zum Auge)',
        'in die Rückenleiste gesetzt', -104, -74, TOP + 2.0, TOP + 3.6, 13, bevel=0.5),
    box('ammo_counter', 'Munitionsanzeige', 'Ammo counter', 'receiver', 'energy', 'Füllstand oben, im Blick beim Zielen',
        'im Anzeigenrahmen', -100, -78, TOP + 3.2, TOP + 3.9, 8, bevel=0.2),
]
# Obiettivo: Stufenlinse links auf dem ersten Auszug – drei konzentrische Stufen nach außen, innen die Fokusanzeige (Blickfang)
_x = HALF
P += [
    cyl('lens_ring', 'Linsenring', 'Lens ring', 'receiver', 'trim', 'Äußere, blanke Stufe der Linse (Fassung)',
        'in den ersten Auszug gesetzt', 'x', LENS_C, _x - 1.0, _x + 1.2, LENS_R[0], r_in=LENS_R[1] - 0.4, segs=40, bevel=0.5),
    cyl('lens_mount', 'Linsentubus', 'Lens tube', 'receiver', 'anodized', 'Mittlere Stufe der Linse, tritt 2,4 mm heraus',
        'im Linsenring', 'x', LENS_C, _x - 1.0, _x + 2.4, LENS_R[1], r_in=LENS_R[2] - 0.4, segs=40, bevel=0.5),
    cyl('focus_glow', 'Fokusanzeige', 'Focus indicator', 'receiver', 'energy',
        'Innerste Stufe: leuchtet bei angelegtem Zielfernrohr (eine Leuchtfunktion; Blickfang mit der Linse)',
        'hinter Glas im Linsentubus', 'x', LENS_C, _x - 2.0, _x + 3.0, LENS_R[2], segs=40, bevel=0),
]
P += [
    part('linea_band', 'Goldlinie', 'Gold line', 'receiver', 'multi', 'decal',
         'Feine Linie unter der Schulterfase über alle drei Stufen (einziges Grafikband)', 'aufgedruckt, beidseitig', bevel=0,
         items=[dict(shape='prof', pts=[(f0, BAND), (f1, BAND), (f1, BAND + 1.4), (f0, BAND + 1.4)], w=0.6, x=sx * (half + 0.05))
                for (f0, f1, half) in ((F_REAR + 8, F1 - COLLAR, HALF), (F1, F2 - COLLAR, STAGES[1][2]), (F2, F_RISE - 6, STAGES[2][2]))
                for sx in (1, -1)]),
    # A: rechts auf der freien Fläche des ersten Auszugs (f 150 … ≈ 196), unter der Goldlinie; linksbündig, läuft nach vorn
    part('text_r', 'Schriftzug', 'Lettering', 'receiver', 'text', 'decal', 'Kennung „DAVINCI-03 ED.I“ (einzige Schrift, Editionsmarke)',
         'aufgedruckt', bevel=0, text='DAVINCI-03  ED.I', size=4.6, f=150, u=100, x=-HALF - 0.05, side=-1, depth=0.12),
]
# Verschluss im Auswurffenster rechts
P += [
    box('bolt_carrier', 'Verschlussträger', 'Bolt carrier', 'mechanism', 'metal', 'Lädt und verriegelt; läuft beim Schuss zurück',
        'im Oberen Gehäuse geführt', -30, 76, 89, 103, 22, bevel=R_SMALL, cuts=[cut_box(30, 66, 92, 100, 4, x=-11)],
        move=dict(kind='translate', pivot=(23, BORE, 0), vector_mm=(-34, 0, 0), event='fire')),
    prof('port_cover', 'Auswurfklappe', 'Ejection port cover', 'mechanism', 'dark_metal', 'Deckt das Auswurffenster ab',
         'Scharnier an der Unterkante', [(22, 87), (72, 87), (72, 105), (28, 105), (22, 99)], 1.6, bevel=R_FINE, x=-HALF - 0.6,
         move=dict(kind='rotate', pivot=(47, 87, -HALF - 1), axis='f', range_deg=(0, 75), event='fire',
                   expect=((47, 105, -HALF - 1), (0, 0, -1)))),
]
# Zwei Schienen BRI-22 (in die Rückenleiste versenkt) und Zielfernrohr Z1 „Tropfen“ (Scout-Standard, Sitz wie EA03)
P += [dict(p, mat='anodized', attach='in die Rückenleiste hinter dem Augenpunkt versenkt (fest)') for p in rail(*SEAT_F, RAIL_U)]
P += [dict(p, id='rail_front', de='Schiene vorn', en='Front rail', mat='anodized',
           attach='in die Rückenleiste unter dem Objektiv versenkt (fest)') for p in rail(*FOOT_F, RAIL_U)]
_sight, SIGHT_ANCHORS = scope_tropfen(F_OBJ, RAIL_U + 8, CU, weapon_type='scout_rifle', seat_u=RAIL_U + 8)
P += _sight
# ---------------------------------------------------------------- Griffleiste unter dem ersten Auszug
P += [
    prof('handguard', 'Griffleiste', 'Fore-end rail', 'support', 'graphite',
         'Griffbereich der Stützhand unter dem ersten Auszug; Kiel', 'unter den ersten Auszug geschraubt (Fuge)',
         [(F_START + 1, U1 - HG), (F1 - COLLAR - 2, U1 - HG), (F1 - COLLAR - 2, U1 + 0.5), (F_START + 1, U1 + 0.5)], 2 * HALF - 6,
         bevel=R_MID, cuts=keel(F_START + 1, F1 - COLLAR - 2, HALF - 3, U1 - HG, w=5.0, h=7.0)),
    prof('handguard_grip', 'Griffpolster', 'Grip pad', 'support', 'rubber', 'Rutschfeste Zone für die Stützhand',
         'unten auf die Griffleiste geklebt', [(160, U1 - HG - 3), (250, U1 - HG - 3), (250, U1 - HG + 2), (160, U1 - HG + 2)], 28, bevel=R_SMALL),
    part('handguard_screws', 'Griffleistenschrauben', 'Fore-end screws', 'support', 'multi', 'trim', 'Halten die Griffleiste',
         'seitlich', bevel=0.2, items=mirror(screws([(152, U1 - HG / 2), (F1 - COLLAR - 12, U1 - HG / 2)], HALF - 3.2, r=1.7, h=0.7))),
]
# ---------------------------------------------------------------- Lauf und Mündung
P += [
    cyl('barrel', 'Lauf', 'Barrel', 'barrel', 'metal', 'Führt das Geschoss; tritt aus der Stirn des dritten Auszugs',
        'im Oberen Gehäuse verschraubt', 'f', (BORE, 0), F_START, MUZZLE[0] + 4, 7.5, segs=32),   # V: r 7,5 wie BASIC-03
    cyl('muzzle', 'Kompensator', 'Compensator', 'barrel', 'dark_metal', 'Rundes Mündungsteil mit Ringnuten; Socket_Muzzle',
        'auf Laufende geschraubt (lösbar)', 'f', (BORE, 0), MUZZLE[0], MUZZLE[1], 12, r_in=5.0, segs=24, bevel=R_SMALL, iface='BMZ-15',
        cuts=[dict(shape='cyl', axis='f', c=(BORE, 0), a0=MUZZLE[0] + 6 + 6 * i, a1=MUZZLE[0] + 7.8 + 6 * i, r=14, r_in=10.6, segs=24)
              for i in range(3)] + [cut_box(MUZZLE[0] + 26 + 6 * i, MUZZLE[0] + 29 + 6 * i, BORE + 3, BORE + 16, 8) for i in range(2)]),
    cyl('muzzle_crown', 'Mündungskrone', 'Muzzle crown', 'barrel', 'trim', 'Blanke Stirnkante', 'vorn am Kompensator',
        'f', (BORE, 0), MUZZLE[1] - 2, MUZZLE[1] + 4, 10.5, r_in=5.5, segs=24, bevel=0.5),
]
# ---------------------------------------------------------------- Griff und Bedienung (Familienschnittstelle BGM-1)
P += grip_v21(top=40)
P += selector(6, 64, x=HALF - 1 + 1.5)
P += [dict(p, id='selector_r', de='Feuerwahlhebel rechts', en='Fire selector right', x=-HALF + 1 - 1.5) for p in selector(6, 64)]
P += charging_handle(98, 100, x=HALF + 0.5, travel=58)
P += [part('mag_release', 'Magazinhalter', 'Magazine release', 'grip_controls', 'cyl', 'accent', 'Löst das Magazin',
           'Druckknopf links', bevel=R_FINE, axis='x', c=(80, 56), a0=HALF - 2, a1=HALF + 2.5, r=4.5, segs=24,
           move=dict(kind='translate', pivot=(80, 56, HALF), vector_mm=(0, 0, -2.5), event='reload'))]
# ---------------------------------------------------------------- Magazin wie BASIC-03 (V: BMW-R, 36 × 72, 4°, Schacht f 92), Sichtschlitze
_m = rifle_mag(92, 62, depth=36, length=72, tilt=4, w=22, curve=2)
for p in _m:
    if p['id'] == 'magazine':
        p['de'], p['func'] = 'Magazin', 'Kurzes Kastenmagazin (8); entnehmbar'
        p['mat'] = 'graphite'   # A: in der Sekundärfarbe wie das Unterteil; als Schale lag die Sekundärfarbe bei 14,4 % (Kanon › 5: ≥ 15 %)
        p['cuts'] = [dict(shape='prof', pts=[(101 - 0.07 * (uu - 62), uu), (117 - 0.07 * (uu - 62), uu), (117 - 0.07 * (uu + 2.4 - 62), uu + 2.4),
                                             (101 - 0.07 * (uu + 2.4 - 62), uu + 2.4)], w=3, x=sx * 11)
                     for uu in (12, 2) for sx in (1, -1)]
    if p['id'] == 'magazine_base':
        p['mat'] = 'dark_metal'
    if p['id'] == 'magazine_round':
        p['mat'] = 'brass'
P += _m
# ---------------------------------------------------------------- Schaft: Daumenloch-Schleife (Familie DaVinci)
_web = [(-46, -76), (-40, -64), (-37, -52), (-33, -22), (-21, 12), (-12, 40)]   # V: 1 mm hinter dem Griffrücken BGM-1 (grip_v21)
HOLE = [(-140, TOP - 30), (F_BUTT + 44, TOP - 30), (F_BUTT + 32, TOP - 42), (F_BUTT + 32, strut_high(F_BUTT + 32) + 10),
        (F_BUTT + 44, strut_high(F_BUTT + 44)), (-62, strut_high(-62)), (-50, -36), (-46, -20), (-36, 12), (-46, 38), (-86, 52), (-140, 62)]
P += [
    prof('stock', 'Daumenlochschaft', 'Thumbhole stock', 'stock', 'shell',
         'Schleife aus Kamm, Kolbenrücken und Strebe; Oberkante setzt die Oberkante fort, Strebe im 18°-Winkel zum Griffboden',
         'an der Schaftverbindung verschraubt, Strebe am Griffboden', [(F_REAR, TOP), (F_BUTT, TOP), (F_BUTT, strut_low(F_BUTT))]
         + _web + [(-56, 40), (F_REAR, REAR_LOW)], 2 * STOCK_HALF, bevel=R_BODY,
         cuts=[dict(shape='prof', pts=HOLE, w=60)] + shoulders(F_BUTT - 1, F_REAR + 1, STOCK_HALF, TOP)),
    part('stock_collar', 'Schaftverbindung', 'Stock collar', 'stock', 'xprof', 'dark_metal',
         'Verriegelt Schaft und Gehäuse; Materialwechsel', 'Ring um die Fuge Gehäuse/Schaft', bevel=R_FINE,
         f0=F_REAR - 6, f1=F_REAR + 4, cu=0,
         pts=[(-HALF + 0.6, 62), (HALF - 0.6, 62), (HALF + 0.7, 68), (HALF + 0.7, TOP - 10.5),
              (HALF - 7.2, TOP + 0.6), (-HALF + 7.2, TOP + 0.6), (-HALF - 0.7, TOP - 10.5), (-HALF - 0.7, 68)]),
    part('cheek_pads', 'Wangenpolster', 'Cheek pads', 'stock', 'multi', 'graphite', 'Anlage für die Wange, beidseitig',
         'auf die Kammflanken geklebt', bevel=R_SMALL,
         items=[dict(shape='prof', pts=[(F_BUTT + 40, TOP - 28), (-160, TOP - 28), (-160, TOP - 10), (F_BUTT + 40, TOP - 10)], w=1.4,
                     x=sx * STOCK_HALF) for sx in (1, -1)]),
    part('sling_cups', 'Riemenaufnahmen', 'Sling cups', 'stock', 'multi', 'dark_metal', 'Schnellkupplung für den Trageriemen',
         'eingepresst, beidseitig am Kolbenrücken und vorn am zweiten Auszug', bevel=0.3,
         items=mirror([dict(shape='cyl', axis='x', c=(F_BUTT + 11, 70), a0=STOCK_HALF - 1.5, a1=STOCK_HALF + 1.2, r=6.0, r_in=2.6, segs=16),
                       dict(shape='cyl', axis='x', c=(F2 - 30, U2 + 10), a0=STAGES[1][2] - 1.5, a1=STAGES[1][2] + 1.2, r=5.5, r_in=2.4,
                            segs=16)])),
    part('stock_screws', 'Schaftschrauben', 'Stock screws', 'stock', 'multi', 'trim', 'Halten den Schaft an der Verbindung',
         'seitlich am Schaftpfosten', bevel=0.2, items=mirror(screws([(-130, 80), (-130, 98)], STOCK_HALF, r=1.7, h=0.7))),
    prof('butt_spacer', 'Zwischenlage', 'Butt spacer', 'stock', 'trim', 'Blanke Lage zwischen Schaft und Kappe',
         'zwischen Schaft und Kappe', [(F_BUTT, strut_low(F_BUTT) + 1), (F_BUTT, TOP - 0.5), (F_BUTT - 2.5, TOP - 0.5),
                                       (F_BUTT - 2.5, strut_low(F_BUTT) + 1)], 2 * STOCK_HALF - 1, bevel=0.4),
    prof('butt_pad', 'Schaftkappe', 'Butt pad', 'stock', 'rubber', 'Rutschfeste Anlage an der Schulter', 'auf das Schaftende gesteckt',
         [(F_BUTT - 2.5, strut_low(F_BUTT) - 1), (F_BUTT - 2.5, TOP), (F_BUTT - 9, TOP - 1), (F_BUTT - 13, TOP - 8),
          (F_BUTT - 13, strut_low(F_BUTT) + 8), (F_BUTT - 9, strut_low(F_BUTT) + 1)], 2 * STOCK_HALF + 1, bevel=R_MID,
         cuts=[cut_box(F_BUTT - 14, F_BUTT - 10, 12 + 14 * i, 15 + 14 * i, 50) for i in range(8)]),
]
PARTS = P

# ---------------------------------------------------------------- Anker, Weltpunkte, Aktionen
ANCHORS = {
    'Socket_Hand': dict(at=(0, 0, 0), part='grip', note='Haupthand, auf der Griffachse (V: BGM-1)'),
    'Socket_SupportHand': dict(at=(205, U1 - HG, 0), part='handguard', note='Mitte Griffleiste über dem Polster, Stützhand umgreift'),
    'Socket_Muzzle': dict(at=(MUZZLE[1] + 4, BORE, 0), part='muzzle_crown', note='Stirnfläche Mündungskrone auf der Laufachse'),
    'Socket_MagWell': dict(at=(110, 62, 0), part='mag_well', note='Einrastpunkt Magazin (V: BMW-R wie BASIC-03)'),
    'Socket_Charge': dict(at=(114, 100, HALF + 5), part='charging_handle', note='Griffpunkt Ladehebel links'),
}
ANCHORS.update(SIGHT_ANCHORS)
EJECT = dict(at=(47, 96, -HALF + 2), dir=(0.3, 0.4, -1.0), case='rifle',
             src='A: Mitte Auswurffenster rechts (port_cover), Hülse nach rechts, etwas hoch und vorn (wie EA03)')
_CONTACT = {'grip': ((-3, -6, -16.5), 'V: Griff BGM-1 wie die Familie'),
            'support': ((205, U1 - HG - 3, -2), 'A: unter dem Griffpolster'),
            'mag': ((114, 10, 11.5), 'V: linke Seite des Kastenmagazins wie BASIC-03'),
            'charge': ((114, 100, HALF + 5), 'A: Ladehebel links')}
EGO_GRIPS = {k: dict(g, contact=_CONTACT[k][0], src=_CONTACT[k][1]) for k, g in _EGO.items()}
POINTS = collect(EJECT, EGO_GRIPS, dict(eject='upper', grip='grip', support='handguard_grip'))
ACTIONS = {
    'fire_semi': dict(de='Einzelschuss (Verschluss, Auswurfklappe)', frames=12, step=1, keys={
        'trigger': [(0, 0), (2, 1), (6, 1), (9, 0)], 'port_cover': [(0, 0), (3, 1), (12, 1)],
        'bolt_carrier': [(0, 0), (2, 0), (3, 1), (6, 0)]},
        events=[(2, 'shot')], view=(-0.85, -0.25, 0.45)),
    'reload_empty': dict(de='Nachladen aus leerem Zustand', frames=80, keys={
        'mag_release': [(0, 0), (6, 1), (14, 0)],
        'magazine': [(0, 0), (6, 0), (16, 1), (32, 1), (48, 0)],
        'charging_handle': [(0, 0), (56, 0), (64, 1), (70, 0)],
        'port_cover': [(0, 1), (80, 1)]},
        events=[(16, 'mag_out'), (48, 'mag_seated'), (64, 'charge'), (72, 'ready')]),
}
EXPLODE = {'sight': (0, 120, 0), 'ammo': (30, -140, 0), 'stock': (-110, 0, 0), 'barrel': (160, 0, 0), 'support': (0, -60, 0),
           'grip_controls': (-10, -80, 0), 'mechanism': (0, 0, -90), 'receiver': (0, 0, 0)}
HERO = (0.78, -0.50, 0.40)   # A: Produktbild von links vorn oben – Stufen und Stufenlinse (Blickfang) zur Kamera
