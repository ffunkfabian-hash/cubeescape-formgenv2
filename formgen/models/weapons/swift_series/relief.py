"""Linienreliefs für Swift und Echo. Alle Koordinaten sind gestalterische Kit-Annahmen."""
from math import cos, pi, sin


# Mittelpunkt in der Seitenansicht, Halbachsen und Tiefe der sichtbaren Außenhaut.
# Die Positionen für Typ 01 folgen den ursprünglichen JSON-Modellen, Typ 02
# benutzt die unverschobenen Koordinaten der jeweils eigenen Echo-Studie.
MOUNTS = {
    "A": ((12,104,68,12,25.9), (-17,106,77,14,25)),
    "B": ((20,104,73,11,21.5), (176,108,57,14,21)),
    "C": ((34,115,53,12,26.2), (203,108,57,17,21)),
    "D": ((54,106,50,16,25.5), (-122,108,38,19,25)),
    "E": ((6,114,21,17,25.2), (-106,104,22,18,24)),
    "F": ((24,113,60,11,28), (-64,105,67,13,27)),
    "G": ((7,114,67,13,26.7), (-36,109,66,15,25)),
    "H": ((0,114,73,15,29.8), (161,111,52,14,21)),
    "J": ((-7,98,33,16,29), (-84,110,30,17,25)),
    "K": ((-68,104,44,16,36.3), (-64,107,55,17,26)),
    "L": ((-62,89,13,8,31), (55,103,14,9,25)),
}

# Außenkontur, Metall des Randes, Grund des Einsatzes.
FRAMES = {
    "A": (((-1,-.15),(-.70,.82),(.69,1),(1,.15),(.72,-.8),(-.73,-.84)), "metal","graphite"),
    "B": (((-1,0),(-.62,.65),(.05,1),(.67,.75),(1,.14),(.31,-.85),(-.45,-.58)), "shell","graphite"),
    "C": (((-1,-.87),(-.93,.10),(-.62,.79),(-.32,1),(.41,.95),(.81,.55),(1,-.80)), "dark_metal","graphite"),
    "D": (((-1,-1),(-1,.50),(-.77,1),(.63,1),(.97,.57),(.97,-.66),(.69,-1)), "shell","graphite"),
    "E": (tuple((cos(i*pi/6),sin(i*pi/6)) for i in range(12)), "brass","graphite"),
    "F": (((-1,-.58),(-.86,.97),(.70,.97),(1,.45),(.85,-.97),(-.74,-.97)), "brass","dark_metal"),
    "G": (((-1,-.73),(-1,.26),(-.74,.81),(-.12,.81),(.02,1),(.9,1),(1,.48),(.75,-.10),(.09,-.10),(-.14,-.73)), "dark_metal","graphite"),
    "H": (((-1,-.35),(-.55,.97),(.23,.77),(1,.03),(.52,-.30),(.23,-.83),(-.19,-.55),(-.50,-.87)), "dark_metal","graphite"),
    "J": (((-1,.78),(-.41,.84),(.23,1),(1,.55),(.78,-.32),(.39,-.96),(-.23,-.83)), "trim","accent"),
    "K": (((-1,-1),(-1,.74),(-.67,.74),(-.67,1),(-.09,1),(-.09,.72),(.43,.72),(.43,.96),(.94,.96),(.94,-.49),(.70,-1)), "trim","graphite"),
    "L": (tuple((cos(i*pi/5),sin(i*pi/5)) for i in range(10)), "trim","dark_metal"),
}


class Relief:
    def __init__(self, parts, mount, group):
        self.parts = parts
        self.f, self.u, self.w, self.h, self.depth = mount
        self.group = group

    def outline(self, points):
        return [[round(self.f + x*self.w, 3), round(self.u + y*self.h, 3)] for x,y in points]

    def profile(self, name, title, material, points, bottom, top, bevel=0, hole=None):
        for suffix, side in (("l",1),("r",-1)):
            offset = side*(self.depth + (bottom+top)/2)
            part = dict(id=f"relief_{name}_{suffix}", de=title, asm=self.group, mat=material,
                        shape="prof", pts=self.outline(points), w=top-bottom, x=offset, bevel=bevel)
            if hole:
                part["cuts"] = [dict(shape="prof", pts=self.outline(hole), w=top-bottom+4, x=offset)]
            self.parts.append(part)

    def fold(self, name, title, material, points):
        # Die Eckpunkte tragen individuelle Tiefen. Das Licht bricht über den Grat.
        for suffix, side in (("l",1),("r",-1)):
            outline = self.outline([(x,y) for x,y,_ in points])
            front = [[x,y,side*(self.depth+v[2])] for (x,y),v in zip(outline,points)]
            back = [[x,y,side*(self.depth+.8)] for x,y in outline]
            self.parts.append(dict(id=f"relief_{name}_{suffix}", de=title, asm=self.group,
                                   mat=material, shape="hull", points=front+back, bevel=0))


def insert(parts, line, automatic):
    if line == "M":
        if automatic:
            crystal_edges(parts)
        return
    group = "barrel" if not automatic and line in "BCH" else "receiver"
    r = Relief(parts, MOUNTS[line][0 if automatic else 1], group)
    contour, rim, bed = FRAMES[line]
    hole = [(x*.90, y*.72) for x,y in contour]
    r.profile("seat", "Einlassgrund", bed, contour, -5, 1)
    r.profile("rim", "Gefaste Einfassung", rim, contour, .55, 3.8, .45, hole)
    if line == "A":
        r.fold("spool", "Spindelkiel", "metal", [(-.77,-.03,1.3),(-.38,.35,2.1),(.69,.10,3.8),(-.20,-.23,1.8)])
        for i,x in enumerate((-.31,-.16)):
            r.profile(f"thread{i}", "Keramikfaden", "shell", [(x,-.32),(x+.035,-.32),(x+.11,.37),(x+.075,.37)],2.3,4)
    elif line == "B":
        blade = [(-.74,.02,1.2),(-.20,.53,1.5),(.69,.13,3.9)]
        r.fold("blade", "Obere Blatthälfte", "shell", blade)
        r.fold("blade_shadow", "Untere Blatthälfte", "metal", [blade[0],blade[-1],(-.17,-.37,1.3)])
    elif line == "C":
        arc = [(cos(i*pi/12)*.39, -.19+sin(i*pi/12)*.72) for i in range(13)]
        r.profile("sun", "Halbe Messingsonne", "brass", arc, .9, 3.35, .45)
        r.fold("horizon", "Horizontkante", "trim", [(-.75,-.38,1.5),(.76,-.38,1.5),(.65,-.19,3.6),(-.72,-.19,3.6)])
    elif line == "D":
        for i,x in enumerate((-.65,-.23,.19)):
            r.fold(f"lintel{i}", "Abgeschrägter Torstein", "shell", [(x,-.60,1.3),(x+.22,-.60,1.3),(x+.40,.57,4.2),(x+.18,.57,4.2)])
    elif line == "E":
        r.fold("north", "Obere Kompassnadel", "brass", [(-.60,-.42,1.5),(-.04,.23,4.3),(.64,.42,1.5)])
        r.fold("south", "Untere Kompassnadel", "metal", [(-.60,-.42,1.5),(.64,.42,1.5),(.04,-.23,4.3)])
        for i,x in enumerate((-.58,0,.58)):
            r.profile(f"mark{i}", "Teilstrich", "brass", [(x-.04,.47),(x+.04,.47),(x+.04,.58),(x-.04,.58)],1,2.3)
    elif line == "F":
        for i,y in enumerate((-.35,-.06,.23)):
            r.fold(f"page{i}", "Gestufter Blattschnitt", "brass" if i==1 else "metal",
                   [(-.73,y,1.4),(.59-i*.12,y,2),(.72-i*.12,y+.12,3.6),(-.62,y+.14,2.3)])
    elif line == "G":
        r.fold("track", "Weichenzunge", "metal", [(-.82,-.38,1.3),(-.10,-.32,3.1),(.15,.16,3.6),(.07,.22,2.1),(-.18,-.13,1.6)])
        r.fold("rail", "Gleiskante", "brass", [(-.78,.18,1.4),(-.58,.35,3.5),(.78,.42,3.5),(.69,.21,1.4)])
    elif line == "H":
        for i,(x,y) in enumerate(((-.64,.25),(-.23,.29),(.19,.17))):
            r.fold(f"vane{i}", "Federfahne", "metal" if i==0 else "brass",
                   [(x-.10,y-.45,1.4),(x+.22,y+.21,3.9),(x+.45,y+.07,1.35)])
    elif line == "J":
        r.fold("star", "Emailstern", "trim", [(-.57,.32,1.3),(-.13,.14,3.9),(.53,-.42,1.4),(.09,-.09,3.3)])
        r.fold("cross", "Querstrahl", "shell", [(-.11,-.48,1.3),(-.13,.14,3.9),(.21,.49,1.4),(.05,.0,2.8)])
    elif line == "K":
        for i,x in enumerate((-.71,-.25,.21)):
            r.fold(f"merlon{i}", "Gestufte Zinne", "shell", [(x,-.57,1.3),(x+.28,-.57,1.3),(x+.28,.23+.14*(i%2),4),(x,.23+.14*(i%2),4)])
    elif line == "L":
        r.fold("pivot", "Geschliffene Fächeröse", "brass", [(-.57,-.03,1.5),(-.04,.55,2),(.56,-.03,2),(-.04,-.44,4)])
        fan_edges(parts, automatic)


def fan_edges(parts, automatic):
    # Die neuen Lackkanten sitzen direkt auf den vorhandenen Fächerrippen.
    if automatic:
        for i in (1,3,5):
            trace_face(parts, f"leaf_{i}_l", f"fan{i}", "Lichtkante im Lack", "dark_metal", .035)
    else:
        for i in range(4):
            trace_face(parts, f"fold{i}_r", f"fan{i}", "Gefalteter Lacksteg", "shell", .23)


def trace_face(parts, host, key, title, material, breadth):
    source = next(p for p in parts if p["id"] == host)
    a,b,c = source["points"][:3]
    def point(b_weight, c_weight, lift):
        return [round(a[i]+b_weight*(b[i]-a[i])+c_weight*(c[i]-a[i]),3) for i in (0,1)] + [
            round(abs(a[2]+b_weight*(b[2]-a[2])+c_weight*(c[2]-a[2]))+lift,3)]
    edge = [point(.13,.01,.9),point(.82,.01,1.4),point(.77,breadth,.6),point(.18,breadth,.45)]
    for suffix,side in (("l",1),("r",-1)):
        pts = [[x,y,side*(z-d)] for d in (0,2) for x,y,z in edge]
        parts.append(dict(id=f"relief_{key}_{suffix}",de=title,asm=source["asm"],
                          mat=material,shape="hull",points=pts,bevel=0))


def crystal_edges(parts):
    for key, host, material in (("ice", "eis_l_2","energy"),("silver","eis_l_4","metal"),
                                ("smoke","nacht_l_2","trim")):
        trace_face(parts,host,key,"Lichtkante im Kristallschliff",material,.068)
    r = Relief(parts, (72,83,22,6,30), "receiver")
    border = [(-1,-.37),(-.65,.86),(.76,.86),(1,.2),(.65,-.81),(-.7,-.81)]
    aperture = [(x*.84,y*.60) for x,y in border]
    r.profile("seat","Rauchglas","graphite",border,-7,1)
    r.profile("rim","Kristallfassung","dark_metal",border,.6,3,.4,aperture)
    r.fold("tick","Eisindex","energy",[(-.49,-.25,1.3),(.29,-.25,1.3),(.47,.19,2.7),(-.30,.19,2.7)])
