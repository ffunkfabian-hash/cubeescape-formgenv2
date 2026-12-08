"""DaVinci-04 „Anello“ – Premium-Handkanone, viertes Modell der Serie DaVinci (Formgen v2 0.81 „Signet“).

Reines Spiel-Asset für Cube Escape / KYBOS (keine reale Herstellung). Eigenes Modell im BALLON-Kit-Vokabular (reines Python, kein bpy).
Keine Teile oder Umbauten von BASIC-04, EXTENDED-04 oder DaVinci-01 bis -03: aus `basic.common` kommen nur genormte
Familienschnittstellen (Griffmodul BGM-1, Kimme/Korn K1 „Klammer“, Schraubenköpfe) und Hilfen; Trommel, Kran und Laufachse haben die
Maße von BASIC-04. Geladen über `formgen.davinci`, Vorschau über den v2-Raster, Export über BALLONs unverändertes
`tools/blender_build.main`.

Formsprache (Auswahl unter drei Formstudien S1 Anello, S2 Tamburo, S3 Scalpello: docs/davinci.md; Nutzerwahl 07.12.2026)
- Leitmerkmal 1 „Anello“: Die Schleife der Serie (der Daumenlochschaft von DA01–DA03) wird zum Fingerring. Ein geschlossener Bügel
  läuft vom Griffboden waagerecht nach vorn und senkrecht hinauf zum Laufmantel; er umschließt Abzug und Finger. Seine Innenkante
  hinten folgt dem Griff (BGM-1, 15°), damit vor dem Griff kein Material die Finger stört. Mantel und Ring bilden eine Farbfläche.
- Leitmerkmal 2 „Castone“: Vorn links am Ring sitzt wie der Kopf eines Siegelrings eine runde Fassung mit Leuchtstein (Ladeanzeige).
  Sie ist größer als der Ringpfosten, der eine Blickfang, und liegt in der Ego-Ansicht links unten im Bild.
- Gerade Oberkante (TOP) vom Hahn bis zur Stirn mit dunkler Rückenleiste und der einzigen Goldlinie; ein Schrägwinkel (18° wie DA01–DA03):
  die Nase des Laufmantels steigt nach vorn. Alle übrigen langen Außenkanten waagerecht oder senkrecht.
- Negativraum: der Ring (Familie DaVinci) und das Trommelfenster mit der freien Trommel (Typ Handkanone).
- Zweiton: Schale `shell` (Laufmantel, Ring) über Graphit (Rahmen); Fuge waagerecht auf der Griffoberkante.
- Querschnitte: Schulterfasen am Laufmantel, Kielfasen am Mantel und am Ring.
- Budgets: 1 Blickfang (Castone), 2 Leuchtfunktionen ohne Visier (Castone, Kammeranzeige), 1 Grafikband (Goldlinie), 1 Schrift
  (rechts), 2 Akzent-Bedienfunktionen in Champagnergold (Trommelriegel, Hahn).

Herkunft der Zahlen: V = Vorgabe (Familie/Schnittstelle, BASIC-04 Pilot v2.1, EA04, `basic.common`, DA01–DA03), A = Annahme (Studie S1
0.81 und Ausbau, an den Rastervorschauen gesichtet), G = gemessen. Zahlen ohne Kennung sind A. Maße mm; f nach vorn, u nach oben,
x nach links; Socket_Hand = 0.
"""
import math

from basic.common import part, prof, box, cyl, cut_box, screws, mirror, assemblies, grip_v21, klammer, R_BODY, R_MID, R_SMALL, R_FINE
from basic.variant import collect

META = dict(id='DAVINCI-04', num='D04', sheet_id='DA04', series='DaVinci', type='hand_cannon', type_de='Handfeuerwaffe',
            type_en='Hand Cannon', family='BASIC', name='DaVinci', nick='Anello', skin='porpora', ammo='primary',
            fire='semi_auto_double_action', reference_length_m=0.305,
            reference_length_source='G: Hülle des Netzes (extended.bounds), BASIC-04 0,32 m (V)',
            inspired_by='BASIC-Familie (Materialrollen, Schichtung, Radien); DaVinci-01 bis -03 (Oberkante, Schrägwinkel, Schleife)',
            summary='Premium-Handkanone: geschlossener Fingerring vom Griffboden zum Laufmantel, Siegelfassung mit Leuchtstein, '
                    'gerade Oberkante, freie Trommel.')
ASSEMBLIES = assemblies('receiver', 'barrel', 'ammo', 'sight', 'grip_controls', 'mechanism')   # V: wie BASIC-04

GRIP_TOP = 24          # V: Griffoberkante = Rahmenunterkante BASIC-04
BORE = 71              # V: Laufachse = oberste Kammer BASIC-04
CYL_U, CYL_R, CYL_F = 57, 22.5, (19.5, 78.5)   # V: Trommel BASIC-04 (Achse, Radius, Länge 59)
CH = 14                # V: Kammerkreis (BORE − CYL_U)
TOP = 96               # A (Studie S1): gerade Oberkante 25 über der Laufachse
DECK = TOP + 2         # A: Oberkante der Rückenleiste, trägt Kimme und Korn
STRAP = CYL_U + CYL_R + 1.5    # V(EA04): Unterkante Oberbrücke 1,5 über der Trommel (u 81)
WIN_U = CYL_U - CYL_R - 1.5    # V(EA04): Unterkante Trommelfenster (u 33)
FR_W, SH_W = 34, 30    # V: Rahmenbreite BASIC-04; A: Laufmantel und Brücke 30 (BASIC-04 26, EA04 32)
FRONT, F_RISE = 262, 222       # A (Studie S1): Stirn; Nase steigt ab hier (Kante 42 mm, ≥ 40 für die Winkelprüfung)
SH_LOW = 46            # A (Studie S1): Unterkante des Laufmantels, 25 unter der Laufachse (gespiegelt zur Oberkante)
SLOPE = math.tan(math.radians(18))   # V(DA01): einziger Schrägwinkel
F_FRAME = 104          # V(BASIC-04): Rahmen reicht unter dem Mantel bis f 104
# Anello: Ring vorn bis f 160, Boden auf Höhe der Griffkappe (u −79, V BGM-1), Stab 12 stark, Breite 24, untere Vorderecke 14 gefast
RING_F, RING_B, RT, RW, RC = 160, -79, 12, 24, 14
GRIP_TILT = math.tan(math.radians(15))   # V: Neigung BGM-1 (grip_v21)
CASTONE = (RING_F - 6, -14)    # A: Siegelfassung mittig auf dem Ringpfosten, halbe Höhe der Öffnung
CAST_R = (10.0, 6.8)   # A: Fassung außen (größer als der halbe Pfosten 6 → steht wie ein Siegelkopf vor), Stein
BAND = TOP - 10        # A: Goldlinie 1,4 mm hoch unter der Schulterfase (Fase 7 tief)
PIVOT = (CYL_U - 27, 14)   # V(EA04): Kranachse (u, x) unten links im Rahmen


def grip_front(u, gap=-1.0):
    """V: Vorderkante des Griffs BGM-1 (grip_v21: f = u·tan 15° + 16 … 23), hier mit gap Abstand; Innenkante des Rings hinten.
    19: A, Mitte der gewellten Vorderkante; dass kein Ringmaterial vor dem Griff liegt, prüft `test_anello_ring` (Richter 0.81, 5a)."""
    return u * GRIP_TILT + 19 + gap


def shoulders(f0, f1, half, top, w=5.0, h=7.0):
    """Schulterfasen als Querprofil-Schnitt beidseitig (wie DA01–DA03, am schmaleren Mantel 5 × 7)."""
    return [dict(shape='xprof', f0=f0, f1=f1, cu=0, pts=[(sx * (half - w), top + 1), (sx * (half + 2), top + 1), (sx * (half + 2), top - h)])
            for sx in (1, -1)]


def keel(f0, f1, half, low, w=4.0, h=6.0):
    """Kielfasen unten beidseitig (wie DA01–DA03)."""
    return [dict(shape='xprof', f0=f0, f1=f1, cu=0, pts=[(sx * (half - w), low - 1), (sx * (half + 2), low - 1), (sx * (half + 2), low + h)])
            for sx in (1, -1)]


HOLE = [(grip_front(RING_B + RT), RING_B + RT), (RING_F - RT - RC, RING_B + RT), (RING_F - RT, RING_B + RT + RC), (RING_F - RT, 36),
        (grip_front(36), 36)]   # A: Öffnung des Rings; hinten an der Griffvorderkante, oben unter dem Rahmen bzw. dem Ringsteg (u 36)

P = []
# ---------------------------------------------------------------- Laufmantel mit Oberbrücke und Ring (eine Farbfläche)
P += [
    prof('upper', 'Laufmantel mit Oberbrücke', 'Shroud with top strap', 'receiver', 'shell',
         'Brücke über der Trommel und Laufmantel bis zur Stirn; trägt Rückenleiste, Kimme und Korn; Nase im 18°-Winkel',
         'auf den Rahmen gesetzt (Fuge über dem Trommelfenster und vor der Trommel), vorn am Ring verschraubt',
         [(-14, 89), (CYL_F[0] - 1.5, 89), (CYL_F[0] - 1.5, STRAP), (CYL_F[1] + 1.5, STRAP), (CYL_F[1] + 1.5, SH_LOW), (F_RISE, SH_LOW),
          (FRONT, SH_LOW + (FRONT - F_RISE) * SLOPE), (FRONT, TOP - 8), (FRONT - 8, TOP), (-14, TOP)], SH_W, bevel=R_BODY,
         cuts=shoulders(-15, FRONT + 1, SH_W / 2, TOP) + keel(CYL_F[1] + 1, F_RISE, SH_W / 2, SH_LOW)
         + [cut_box(-36, -8, 84, TOP + 6, 9),                                                          # Hahnschlitz
            dict(shape='cyl', axis='f', c=(BORE, 0), a0=FRONT - 7, a1=FRONT + 2, r=10.5, segs=32)]),   # Mündungsmulde
    prof('anello', 'Fingerring', 'Finger ring', 'grip_controls', 'shell',
         'Geschlossene Schleife vom Griffboden zum Laufmantel um Abzug und Finger (Leitmerkmal 1, Schleife der Serie)',
         'hinten im Griffboden verschraubt (verdeckt), vorn in den Laufmantel gesteckt',
         [(-6, RING_B), (RING_F - RC, RING_B), (RING_F, RING_B + RC), (RING_F, SH_LOW + 1), (F_FRAME - 4, SH_LOW + 1),
          (F_FRAME - 4, GRIP_TOP), (-6, GRIP_TOP)], RW, bevel=R_MID,
         cuts=[dict(shape='prof', pts=HOLE, w=60)] + keel(-6, RING_F - RC, RW / 2, RING_B, w=3.5, h=5.0)),
]
# ---------------------------------------------------------------- Rahmen (Graphit) mit Trommelfenster und Hahnschlitz
P += [
    prof('frame', 'Rahmen', 'Frame', 'receiver', 'graphite', 'Trägt Trommel, Hahn, Abzug, Griff und Laufmantel; Trommelfenster',
         'Grundkörper', [(-13.5, GRIP_TOP), (F_FRAME, GRIP_TOP), (F_FRAME, SH_LOW), (CYL_F[1] + 1.5, SH_LOW), (CYL_F[1] + 1.5, WIN_U),
                         (CYL_F[0] - 1.5, WIN_U), (CYL_F[0] - 1.5, 89), (-19, 89), (-26, 85), (-30.5, 77), (-31, 63), (-26, 48)],   # V: Kontur hinten BASIC-04/EA04
         FR_W, bevel=R_MID, cuts=[cut_box(-36, -8, 64, 95, 9)] + keel(-13.5, F_FRAME, FR_W / 2, GRIP_TOP, w=3.0, h=4.0)),
    prof('hammer', 'Hahn', 'Hammer', 'mechanism', 'accent', 'Wird gespannt und schlägt beim Schuss vor; breiter Sporn (Bedienung)',
         'Drehpunkt hinten im Rahmen', [(-24, 62), (-12, 62), (-10, 84), (-15, 93), (-29, 98), (-36, 97), (-37, 92), (-26, 84)], 8, bevel=R_FINE,
         move=dict(kind='rotate', pivot=(-19, 66, 0), axis='x', range_deg=(0, 28), event='cock', expect=((-36, 96, 0), (-1, 0, 0)))),
    cyl('cylinder_latch', 'Trommelriegel', 'Cylinder latch', 'grip_controls', 'accent', 'Gibt den Kran frei (Daumen)',
        'links am Rahmen, gleitet nach vorn', 'x', (6, 40), FR_W / 2 - 0.5, FR_W / 2 + 3, 4.2, segs=20,
        move=dict(kind='translate', pivot=(6, 40, FR_W / 2), vector_mm=(6, 0, 0), event='reload', expect=((6, 40, FR_W / 2), (1, 0, 0)))),
    part('frame_screws', 'Rahmenschrauben', 'Frame screws', 'receiver', 'multi', 'trim', 'Halten Laufmantel und Ring am Rahmen',
         'seitlich am Rahmenbug', bevel=0.2, items=mirror(screws([(92, 30), (92, 40)], FR_W / 2, r=1.7, h=0.7))),
]
# ---------------------------------------------------------------- Kran und Trommel (V: Maße BASIC-04, Bewegungen wie EA04)
_chambers = [dict(shape='cyl', axis='f', c=(CYL_U + CH * math.cos(math.radians(a)), CH * math.sin(math.radians(a))),
                  a0=CYL_F[1] - 5, a1=CYL_F[1] + 1, r=4.6, segs=16) for a in range(0, 360, 60)]
_grooves = [dict(shape='cyl', axis='f', c=(CYL_U, 0), a0=f, a1=f + 3, r=CYL_R + 1, r_in=CYL_R - 1.6, segs=48) for f in (28, 63)]
P += [
    part('crane', 'Kran', 'Crane', 'mechanism', 'multi', 'dark_metal', 'Trägt die Trommel; schwenkt nach links unten aus',
         'Achse unten links im Rahmen', bevel=R_FINE,
         move=dict(kind='rotate', pivot=(50, PIVOT[0], PIVOT[1]), axis='f', range_deg=(0, -90), event='reload',
                   note='Trommel schwenkt vollständig links neben den Rahmen', expect=((50, CYL_U, 0), (0, 0, 1))),
         items=[dict(shape='cyl', axis='f', c=PIVOT, a0=CYL_F[0], a1=CYL_F[1] + 1.5, r=3.2, segs=12),
                dict(shape='xprof', f0=CYL_F[1], f1=CYL_F[1] + 1.5, cu=CYL_U,
                     pts=[(-4.5, 3), (4.5, 3), (PIVOT[1] + 4, PIVOT[0] - CYL_U + 2), (PIVOT[1] - 3, PIVOT[0] - CYL_U - 3)])]),
    # A: Trommel in der Sekundärfarbe (anodized) wie das Magazin von DA03; in dark_metal lag die Sekundärfarbe bei 10,5 % (Kanon › 5: ≥ 15 %)
    cyl('cylinder', 'Trommel', 'Cylinder', 'ammo', 'anodized', 'Sechs Kammern, zwei Rillenringe; dreht je Schuss um 60°',
        'auf dem Kran gelagert', 'f', (CYL_U, 0), CYL_F[0], CYL_F[1], CYL_R, bevel=R_SMALL, segs=48, parent_part='crane',
        cuts=_chambers + _grooves, move=dict(kind='rotate', pivot=(50, CYL_U, 0), axis='f', range_deg=(0, -60), event='fire',
                                              note='oben nach links (von hinten gesehen gegen den Uhrzeigersinn)',
                                              expect=((50, BORE, 0), (0, 0, 1)))),
]
# ---------------------------------------------------------------- Rückenleiste, Kammeranzeige, Goldlinie, Schrift
P += [
    box('spine', 'Rückenleiste', 'Spine', 'receiver', 'dark_metal', 'Leitlinie der Oberkante; trägt Kimme, Kammeranzeige und Korn',
        'auf den Laufmantel geschraubt, Stufe 2 mm', -14, FRONT - 12, TOP - 1, DECK, 14, bevel=1.0),
    box('spine_cap', 'Leistenkappe', 'Spine end cap', 'receiver', 'trim', 'Blanker Abschluss der Rückenleiste vorn',
        'vorn auf der Leiste', FRONT - 12, FRONT - 8, TOP - 1, DECK + 0.4, 14.8, bevel=0.5),
    box('counter_bezel', 'Anzeigenrahmen', 'Counter bezel', 'receiver', 'anodized', 'Fasst die Kammeranzeige (zum Auge)',
        'in die Rückenleiste gesetzt', 24, 52, DECK - 0.4, DECK + 1.2, 11, bevel=0.5),
    box('ammo_counter', 'Kammeranzeige', 'Chamber counter', 'receiver', 'energy', 'Volle Kammern, im Blick beim Zielen',
        'im Anzeigenrahmen', 27, 49, DECK + 0.8, DECK + 1.5, 7, bevel=0.2),
    part('linea_band', 'Goldlinie', 'Gold line', 'receiver', 'multi', 'decal',
         'Feine Linie unter der Schulterfase vom Trommelfenster bis vor die Nase (einziges Grafikband)', 'aufgedruckt, beidseitig', bevel=0,
         items=[dict(shape='prof', pts=[(CYL_F[0], BAND), (F_RISE - 6, BAND), (F_RISE - 6, BAND + 1.4), (CYL_F[0], BAND + 1.4)], w=0.6,
                     x=sx * (SH_W / 2 + 0.05)) for sx in (1, -1)]),
    # A: rechts auf dem Laufmantel vor dem Rahmen (f 112 … ≈ 154), unter der Laufachse; linksbündig, läuft nach vorn
    part('text_r', 'Schriftzug', 'Lettering', 'receiver', 'text', 'decal', 'Kennung „DAVINCI-04 ED.I“ (einzige Schrift, Editionsmarke)',
         'aufgedruckt', bevel=0, text='DAVINCI-04  ED.I', size=4.2, f=112, u=55, x=-SH_W / 2 - 0.05, side=-1, depth=0.12),
]
# ---------------------------------------------------------------- Castone: Siegelfassung mit Leuchtstein links am Ring (Blickfang)
_x = RW / 2
P += [
    # A: Siegelkopf quer durch den Pfosten (r1: nur links – rechts stand ein halber Kreis über dem Pfosten)
    cyl('castone_seat', 'Siegelkopf', 'Signet head', 'grip_controls', 'anodized', 'Runder Kopf des Rings, trägt die Fassung',
        'quer durch den Ringpfosten gesteckt', 'x', CASTONE, -_x - 1.4, _x + 1.4, CAST_R[0] + 2.5, segs=40, bevel=0.6),
    cyl('castone_bezel', 'Steinfassung', 'Stone bezel', 'grip_controls', 'trim', 'Blanke Fassung des Leuchtsteins (Leitmerkmal 2)',
        'auf der Siegelplatte', 'x', CASTONE, _x + 1.0, _x + 3.4, CAST_R[0], r_in=CAST_R[1] - 0.3, segs=40, bevel=0.5),
    cyl('castone_glow', 'Leuchtstein', 'Glow stone', 'grip_controls', 'energy', 'Ladeanzeige: leuchtet bei gespanntem Hahn (Blickfang)',
        'hinter Glas in der Fassung', 'x', CASTONE, _x + 0.5, _x + 3.0, CAST_R[1], segs=40, bevel=0),
    part('ring_screws', 'Ringschrauben', 'Ring screws', 'grip_controls', 'multi', 'trim', 'Halten den Ring im Laufmantel',
         'seitlich am Ringsteg', bevel=0.2, items=mirror(screws([(112, 41.5), (140, 41.5)], RW / 2, r=1.6, h=0.6))),
]
# ---------------------------------------------------------------- Lauf und Mündung
P += [
    cyl('barrel', 'Lauf', 'Barrel', 'barrel', 'metal', 'Führt das Geschoss', 'in den Rahmen geschraubt', 'f', (BORE, 0),
        CYL_F[1] + 1, FRONT - 4, 7.5, segs=24),                    # V: r 7,5 wie BASIC-04
    cyl('muzzle', 'Mündungsring', 'Muzzle ring', 'barrel', 'trim', 'Blanke Krone in der Mündungsmulde; Socket_Muzzle',
        'in die Stirn gepresst', 'f', (BORE, 0), FRONT - 7, FRONT - 3, 10.3, r_in=5.6, segs=32, bevel=0.5),
]
# ---------------------------------------------------------------- Griff, Abzug, Bügel (BGM-1 v2.1), Visier K1 „Klammer“
P += grip_v21(top=GRIP_TOP)
_sight, SIGHT_ANCHORS = klammer(-2, FRONT - 16, DECK)
P += _sight
PARTS = P

# ---------------------------------------------------------------- Anker, Weltpunkte, Aktionen (V: wie EA04)
ANCHORS = {
    'Socket_Hand': dict(at=(0, 0, 0), part='grip', note='Haupthand, auf der Griffachse (V: BGM-1)'),
    'Socket_SupportHand': dict(at=(-4, -34, 17), part='grip', note='Stützhand umfasst die Griffhand von links (V wie BASIC-04)'),
    'Socket_Muzzle': dict(at=(FRONT - 3, BORE, 0), part='muzzle', note='Stirn des Mündungsrings auf der Laufachse'),
    'Socket_MagWell': dict(at=(CYL_F[1], CYL_U, 0), part='cylinder', note='Ladestelle: Trommelstirn (ausgeschwenkt beim Nachladen)'),
}
ANCHORS.update(SIGHT_ANCHORS)
EJECT = dict(at=(CYL_F[0] - 4, CYL_U, 4), dir=(0.35, 0.3, 1.0), case='revolver', on='reload', event='eject', part='cylinder',
             ring=dict(r_mm=CH, n=6), speed_k=0.35, life_k=2.0,
             src='V wie BASIC-04/EA04: beim Nachladen hinten aus den Kammern, langsam nach außen und etwas nach vorn')
EGO_GRIPS = {
    'grip':    dict(contact=(-3, -6, -16.5), palm=(0.15, 0.0, 1.0), fingers=(1.0, -0.06, 0.0), fingers_pose='trigger',
                    src='V: Griff BGM-1 wie die Familie; die Finger liegen im Ring'),
    'support': dict(contact=(-2, -34, 19), palm=(0.1, 0.0, -1.0), fingers=(0.75, -0.66, 0.0), fingers_pose='grip',
                    src='V wie BASIC-04/EA04: links an Griff und Griffhand'),
    'mag':     dict(part='cylinder', contact=(48, CYL_U, CYL_R + 1.5), palm=(0.0, 0.0, -1.0), fingers=(1.0, 0.25, 0.0),
                    fingers_pose='mag_hold', src='V wie EA04: links an der Trommel, folgt dem Kran'),
    'charge':  dict(part='cylinder_latch', contact=(6, 40, FR_W / 2 + 3.5), palm=(0.0, 0.0, -1.0), fingers=(0.6, 0.8, 0.0),
                    fingers_pose='pinch', src='V wie EA04: am Trommelriegel links (Daumen)'),
}
POINTS = collect(EJECT, EGO_GRIPS, dict(grip='grip', support='grip'))
ACTIONS = {
    'fire_da': dict(de='Schuss Double Action (Hahn, Trommel)', frames=14, step=1, keys={
        'trigger': [(0, 0), (6, 1), (10, 0)], 'hammer': [(0, 0), (6, 1), (7, 0)], 'cylinder': [(0, 0), (6, 1), (14, 1)]},
        events=[(7, 'shot')]),
    'reload': dict(de='Trommel ausschwenken, laden, einschwenken', frames=72, keys={
        'cylinder_latch': [(0, 0), (6, 1), (14, 0)], 'crane': [(0, 0), (8, 0), (18, 1), (52, 1), (62, 0)]},
        events=[(18, 'cylinder_open'), (24, 'eject'), (40, 'rounds_in'), (62, 'cylinder_closed')], view=(0.55, -0.65, 0.5)),
}
EXPLODE = {'sight': (0, 90, 0), 'ammo': (0, 0, 80), 'barrel': (110, 0, 0), 'grip_controls': (-10, -80, 0), 'mechanism': (0, 0, 60),
           'receiver': (0, 0, 0)}
HERO = (0.78, -0.50, 0.40)   # A: Produktbild von links vorn oben – Ring, Siegelfassung (Blickfang) und Trommel zur Kamera
