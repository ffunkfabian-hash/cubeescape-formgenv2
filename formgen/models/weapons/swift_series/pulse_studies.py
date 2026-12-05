"""Geschlossene Außenformen der zwölf Swift-Impulsgewehre.

Jede Linie hat vier eigene Konturen. Die Höhen sind Entwurfskoordinaten der
Seitenansicht, die Breiten beschreiben die sichtbaren Fasen im Spielmodell.
"""


def casing(s, materials, tail, body, fore, palm):
    for (key, title, group), mat, outline in zip(
        (("tail", "Schulterfläche", "stock"), ("body", "Deckfläche", "receiver"),
         ("fore", "Stirnhaube", "barrel"), ("palm", "Untergehäuse", "support")),
        materials, (tail, body, fore, palm),
    ):
        s.shell(key, title, group, mat, outline)


def spindle(s):
    """Spindle trägt die helle Spindelhaube mit einer doppelten Fuge an der langen BASIC-Front."""
    casing(s, ("graphite","shell","shell","graphite"),
           [(-315,33,119,17),(-297,36,128,20),(-259,58,128,19),(-163,81,118,16),(-120,74,115,17)],
           [(-166,79,115,17),(-140,68,132,22),(-91,68,139,23),(74,68,139,23),(113,76,135,22),(147,85,129,19)],
           [(104,77,129,20),(134,75,136,23),(234,78,136,23),(285,85,132,21),(337,96,122,16)],
           [(-151,71,91,16),(-103,51,94,22),(26,48,94,22),(71,35,94,23),(138,39,99,23),(152,59,101,21),(252,66,103,20),(337,95,107,14)])
    for i,t in enumerate((.53,.59)):
        s.inlay(f"seam{i}","Doppelnaht","fore","graphite",[(t,.19,.5),(t+.014,.19,.5),(t+.053,.83,.5),(t+.039,.83,.5)])
    s.inlay("eye","Spindelauge","body","dark_metal",[(.25,.50,.6),(.37,.65,1),(.72,.65,1),(.65,.50,.6)])


def reed(s):
    """Reed führt das Schilfblatt als helle geschlossene Haube mit einer einzelnen dunklen Blattader."""
    casing(s, ("shell","shell","shell","graphite"),
           [(-278,28,118,18),(-263,30,133,20),(-201,41,134,20),(-122,56,124,18)],
           [(-210,72,126,17),(-179,66,139,21),(-118,71,143,22),(39,81,143,22),(113,85,132,19)],
           [(88,86,129,18),(110,85,132,20),(188,83,130,20),(238,91,123,17),(270,96,119,14)],
           [(-259,33,85,17),(-208,32,89,20),(-146,24,96,21),(-89,31,100,21),(-64,47,105,19),(75,51,109,20),(178,62,107,19),(270,95,106,13)])
    s.inlay("vein","Blattader","body","dark_metal",[(.15,.42,.8),(.42,.64,1),(.86,.64,1),(.55,.53,1)])
    s.inlay("leaf","Blattspitze","fore","graphite",[(.16,.52,1),(.37,.61,1),(.88,.52,1),(.41,.44,1)])


def sundown(s):
    """Sundown verbindet den abgesenkten Sandschaft mit einer dunklen Horizontfläche und der Messingsonne."""
    casing(s, ("shell","graphite","shell","dark_metal"),
           [(-329,20,104,19),(-311,21,116,21),(-278,38,116,21),(-209,72,127,18),(-136,76,123,19)],
           [(-189,77,116,17),(-153,65,141,24),(-117,65,145,24),(62,65,145,24),(89,73,137,22),(137,78,130,18)],
           [(99,82,130,18),(143,78,132,21),(263,84,131,21),(315,94,118,16)],
           [(-159,64,96,17),(-132,54,94,22),(57,48,96,23),(79,35,97,23),(146,40,101,22),(181,62,103,21),(253,67,103,20),(315,90,104,14)])
    s.inlay("sun","Halbe Messingsonne","body","brass",[(.28,.45,1),(.29,.57,1),(.32,.68,1),(.36,.69,1),(.40,.58,1),(.41,.45,1)])
    s.inlay("horizon","Horizont","body","trim",[(.14,.36,1),(.77,.36,1),(.85,.44,1),(.19,.44,1)])


def tollgate(s):
    """Tollgate trägt drei Torstriche am gedrungenen oliven Frontblock."""
    casing(s, ("graphite","dark_metal","shell","graphite"),
           [(-267,24,130,20),(-254,24,143,23),(-193,30,143,22),(-148,46,134,19)],
           [(-213,72,132,20),(-192,64,146,23),(-128,64,148,24),(60,64,148,24),(81,77,136,21),(112,83,136,20)],
           [(75,77,132,20),(105,75,139,23),(204,75,139,23),(217,86,131,21),(247,88,131,19)],
           [(-253,27,91,19),(-203,27,91,22),(-168,21,91,22),(-95,25,93,22),(-75,47,94,21),(65,47,98,22),(84,43,105,22),(200,54,107,21),(247,82,108,17)])
    for i,t in enumerate((.21,.40,.59)):
        s.inlay(f"gate{i}","Torstrich","fore","graphite",[(t,.27,1),(t+.055,.27,1),(t+.15,.77,1),(t+.095,.77,1)])
    s.inlay("badge","Torzeichen","body","shell",[(.19,.47,1),(.29,.70,1),(.43,.51,1),(.32,.31,1)])


def wayfarer(s):
    """Wayfarer legt ein durchgehendes Holzband unter das stahlblaue Deck."""
    casing(s, ("shell","dark_metal","dark_metal","shell"),
           [(-355,17,99,19),(-336,17,111,21),(-287,35,117,21),(-220,68,121,18),(-132,64,116,17)],
           [(-183,75,113,17),(-149,66,130,21),(-100,68,137,23),(54,72,137,23),(119,79,128,19)],
           [(97,83,125,17),(156,89,126,19),(292,93,125,18),(342,96,120,14)],
           [(-215,67,91,16),(-155,59,92,21),(-40,49,95,21),(59,42,100,22),(147,45,103,22),(178,66,106,21),(252,76,106,18),(342,96,108,13)])
    s.inlay("trail","Messingpfad","palm","brass",[(.45,.46,.7),(.63,.56,.7),(.84,.60,.7),(.64,.62,.7)])
    s.inlay("dial","Kompass","body","brass",[(.20,.46,1),(.24,.68,1),(.29,.48,1),(.24,.29,1)])


def scrip(s):
    """Scrip setzt den Messingeinband auf einen kurzen Kassettenkörper mit Holzrücken."""
    casing(s, ("shell","graphite","dark_metal","shell"),
           [(-269,26,125,21),(-258,25,142,23),(-206,32,142,23),(-154,48,130,19)],
           [(-224,70,127,21),(-201,61,146,24),(-155,60,149,25),(40,62,149,25),(63,76,138,22),(104,79,131,20)],
           [(74,79,131,21),(105,76,134,22),(177,77,134,22),(193,85,125,18),(225,88,125,17)],
           [(-252,29,86,18),(-201,27,89,22),(-168,20,94,22),(-99,22,93,22),(-80,44,97,21),(73,45,102,22),(139,46,104,22),(155,64,103,20),(225,84,103,15)])
    s.inlay("folio","Messingeinband","body","brass",[(.10,.42,1),(.19,.76,1),(.74,.76,1),(.87,.46,1),(.78,.32,1),(.21,.32,1)])
    s.inlay("page","Einbandfeld","body","graphite",[(.18,.46,2),(.23,.66,2),(.71,.66,2),(.79,.48,2),(.74,.42,2),(.25,.42,2)])


def switchyard(s):
    """Switchyard zeichnet eine versetzte Stufe ins lange Deck und bindet das vordere Holz mit dunklen Querbändern."""
    casing(s, ("shell","dark_metal","shell","graphite"),
           [(-328,40,106,18),(-315,42,118,21),(-256,59,118,19),(-176,80,126,16),(-136,71,119,18)],
           [(-186,76,119,19),(-155,65,145,23),(-133,65,145,24),(-39,65,145,24),(-21,65,134,23),(113,75,134,22),(137,86,123,18)],
           [(103,82,129,19),(141,80,134,22),(243,80,134,22),(257,86,125,19),(329,91,125,17)],
           [(-164,66,93,16),(-116,53,95,21),(45,48,96,22),(76,37,96,23),(139,38,100,23),(160,57,102,21),(263,66,102,20),(329,87,104,15)])
    for i,t in enumerate((.27,.68)):
        s.inlay(f"tie{i}","Querband","fore","graphite",[(t,.13,1),(t+.035,.13,1),(t+.035,.88,1),(t,.88,1)])
    s.inlay("switch","Weiche","body","trim",[(.14,.48,1),(.44,.49,1),(.71,.70,1),(.46,.57,1)])


def kestrel(s):
    """Kestrel hat einen geknickten Schwingenrücken und ein nach vorn auslaufendes Federfeld aus Holz."""
    casing(s, ("graphite","dark_metal","dark_metal","shell"),
           [(-296,37,104,18),(-285,34,120,20),(-236,53,125,19),(-176,83,141,17),(-122,73,126,18)],
           [(-177,86,124,17),(-133,68,143,23),(-92,67,152,24),(43,72,152,24),(68,86,138,20),(118,90,127,17)],
           [(93,91,127,17),(147,85,137,21),(213,89,137,20),(239,97,126,17),(300,93,119,15)],
           [(-147,67,95,16),(-104,58,96,21),(28,50,100,22),(86,40,102,22),(135,47,106,21),(171,69,106,20),(247,83,109,17),(300,91,105,13)])
    s.inlay("wing","Schwingenfeld","body","graphite",[(.11,.48,1),(.33,.73,1),(.79,.67,1),(.86,.45,1),(.47,.35,1)])
    s.inlay("quill","Federkiel","body","brass",[(.26,.57,2),(.56,.60,2),(.69,.49,2),(.54,.54,2)])


def halo(s):
    """Halo trägt eine Elfenbeinwölbung auf einer geschlossenen Goldflanke mit blauem Emailzeichen."""
    casing(s, ("shell","shell","shell","trim"),
           [(-324,43,107,17),(-305,42,119,19),(-245,62,132,18),(-178,79,133,17),(-129,78,123,17)],
           [(-195,84,117,16),(-146,73,140,21),(-102,76,149,24),(23,79,149,24),(79,85,140,22),(146,87,127,18)],
           [(103,92,127,18),(150,89,133,20),(230,89,132,20),(286,96,127,17),(320,99,119,14)],
           [(-168,72,99,16),(-116,56,101,21),(31,48,106,22),(72,39,106,23),(128,45,107,22),(163,59,109,21),(254,75,108,19),(320,97,107,13)])
    s.inlay("inset","Kobaltemail","body","accent",[(.24,.63,1),(.34,.62,1),(.41,.34,1),(.31,.36,1)])
    s.inlay("rim","Goldsaum","fore","trim",[(.15,.39,.7),(.39,.46,.7),(.82,.48,.7),(.64,.53,.7),(.38,.52,.7)])


def rook(s):
    """Rook staffelt die Petrolhaube und setzt die drei hellen Zinnen als versenkt wirkende Frontfelder um."""
    casing(s, ("shell","shell","shell","trim"),
           [(-292,28,128,20),(-275,29,142,23),(-225,34,142,23),(-209,46,132,21),(-154,55,131,19)],
           [(-228,75,130,20),(-199,67,144,24),(-161,67,144,24),(-145,67,153,25),(-38,69,153,25),(-24,69,140,23),(107,78,140,22)],
           [(81,82,136,21),(107,76,139,23),(177,76,139,23),(192,84,130,21),(249,86,130,18)],
           [(-275,32,91,17),(-214,31,92,22),(-187,22,94,22),(-104,24,95,22),(-82,44,96,22),(67,46,105,23),(139,42,104,23),(156,58,105,20),(211,63,105,19),(249,81,105,16)])
    for i,t in enumerate((.16,.38,.60)):
        s.inlay(f"stone{i}","Helle Zinne","fore","trim",[(t,.25,1),(t+.085,.25,1),(t+.16,.75,1),(t+.075,.75,1)])
    s.inlay("step","Stufenkante","body","trim",[(.23,.47,1),(.29,.68,1),(.63,.68,1),(.59,.55,1),(.33,.55,1)])


def moonwake(s):
    """Moonwake legt den roten Lackfächer über eine einzige geschlossene Flanke."""
    casing(s, ("shell","shell","shell","graphite"),
           [(-287,33,115,18),(-271,31,133,21),(-219,42,142,21),(-146,60,131,19)],
           [(-218,80,127,18),(-181,66,145,23),(-120,70,152,24),(25,75,152,24),(63,82,145,22),(116,88,132,19)],
           [(88,90,132,19),(128,88,138,21),(196,87,138,21),(238,93,128,18),(271,96,123,15)],
           [(-268,36,92,16),(-212,34,94,21),(-158,25,98,22),(-99,29,98,22),(-74,45,102,21),(26,45,105,21),(84,40,108,22),(155,51,108,21),(230,75,108,18),(271,94,108,13)])
    for i,(t,h) in enumerate(((.14,.43),(.23,.71),(.40,.81),(.57,.81))):
        s.inlay(f"fold{i}","Dunkle Fächerfalte","body","graphite",[(t,h,.65),(t+.040,h+.012,.8),(.82,.30,.8)])
    s.inlay("pin","Fächeröse","body","trim",[(.796,.31,1.3),(.819,.40,1.3),(.843,.30,1.3),(.818,.24,1.3)])


def parhelion(s):
    """Parhelion zeigt zwei große dunkle Schliffflächen und eine schmale eingelassene Eisnaht."""
    casing(s, ("graphite","graphite","dark_metal","graphite"),
           [(-299,26,119,18),(-275,27,141,21),(-216,37,141,21),(-141,60,126,18)],
           [(-228,73,125,18),(-195,60,145,23),(-153,62,148,24),(44,67,148,24),(82,78,137,21),(124,83,131,19)],
           [(96,84,130,18),(130,80,135,21),(205,80,135,21),(245,92,125,18),(279,93,120,15)],
           [(-281,30,87,17),(-215,29,88,21),(-173,22,91,22),(-99,26,95,22),(-76,44,96,21),(62,46,100,21),(110,42,103,22),(168,53,104,21),(238,75,105,18),(279,91,106,14)])
    # Beide Facetten teilen sich dieselbe räumliche Kante. Die Fassung zeichnet
    # ihren Umriss nach und bleibt unter den äußeren Kristallflächen.
    left = (-163, 106, 31)
    right = (48, 117, 31)
    upper = (-88, 136, 25.8)
    lower = (-41, 83, 25.8)
    bezel = [(-176,105),(-91,140),(-80,140),(61,118),(62,114),
             (-39,78),(-50,78),(-175,101)]
    for suffix, side in (("l", -1), ("r", 1)):
        s.profile("facet_seat_"+suffix, "Gefaste Kristallfassung", "receiver",
                  "dark_metal", bezel, 4.8, .9, side*23)
        for key, title, material, corners in (
            ("facet1", "Oberer Spiegelschliff", "metal", (left, upper, right)),
            ("facet2", "Unterer Rauchglasschliff", "dark_metal", (left, right, lower)),
        ):
            outer = [(x,y,side*z) for x,y,z in corners]
            inner = [(x,y,side*23) for x,y,_ in corners]
            s.parts.append(dict(id=key+"_"+suffix, de=title, asm="receiver",
                                mat=material, shape="hull", points=[list(p) for p in outer+inner],
                                bevel=0))
        # Nur ein Abschnitt der langen Falzkante fängt cyanfarbenes Licht.
        s.profile("ice_"+suffix, "Eisnaht im Facettengrat", "receiver", "energy",
                  [(-84,109.9),(-78,111.2),(-5,114.6),(1,114.5),(-8,113.1)],
                  .6, 0, side*31)
        # Das dunkle Anzeigefeld liegt im Ausschnitt der dickeren Metallfassung.
        window = [(140,107),(147,119),(195,119),(202,110),(198,101),(149,101)]
        aperture = [(146,107),(151,115),(192,115),(196,110),(193,105),(151,105)]
        s.profile("window_rim_"+suffix, "Gefaster Fensterrand", "barrel", "metal",
                  window, 4, .55, side*21.6)
        s.parts[-1]["cuts"] = [dict(shape="prof", pts=[list(p) for p in aperture],
                                    w=8, x=side*21.6)]
        s.profile("window_glass_"+suffix, "Zurückliegendes Rauchglas", "barrel",
                  "graphite", aperture, 1, 0, side*21.25)
        for i, x in enumerate((154,166,178)):
            s.profile(f"index_{suffix}{i}", "Glasindex", "barrel",
                      "accent" if i == 0 else "metal",
                      [(x,108),(x+6,108),(x+9,112),(x+3,112)], .55, 0, side*22)
        for i, (x,y) in enumerate(((-177,115),(58,107))):
            s.parts.append(dict(id=f"pin_{suffix}{i}", de="Bündiger Fassungsstift",
                                asm="receiver", mat="trim", shape="cyl", axis="x", c=[x,y],
                                a0=side*23.6-1.6, a1=side*23.6+1.6, r=2.3, segs=8, bevel=.25))


STUDIES = dict(A=spindle, B=reed, C=sundown, D=tollgate, E=wayfarer, F=scrip,
               G=switchyard, H=kestrel, J=halo, K=rook, L=moonwake, M=parhelion)

# Stirnlänge, Frontbreite und -höhe, Fassung, Visierposition und Visierfamilie.
FINISH = {
    "A": (36,23,21,"shell",-33,"BASIC"), "B": (30,20,20,"shell",-32,"EXTENDED"),
    "C": (44,28,24,"brass",-35,"BASIC"), "D": (29,31,29,"shell",-47,"EXTENDED"),
    "E": (44,21,20,"brass",-38,"BASIC"), "F": (28,29,26,"brass",-46,"EXTENDED"),
    "G": (38,24,21,"shell",-83,"BASIC"), "H": (35,23,21,"trim",-25,"BASIC"),
    "J": (32,26,21,"trim",-50,"BASIC"), "K": (28,31,28,"trim",-87,"EXTENDED"),
    "L": (29,24,22,"shell",-59,"EXTENDED"), "M": (34,23,22,"metal",-61,"EXTENDED"),
}
