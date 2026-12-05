"""Außenformen für fiktive Swift-Impulsgewehre im Autorenkit.

Kit-Koordinaten und Relieftiefen sind gestalterische Annahmen. Jede Linie zeichnet
ihre eigenen Hauptvolumen. Gemeinsame Werkzeuge erzeugen Querschnitte und Intarsien.
"""
from pathlib import Path
from dataclasses import dataclass

from ..volt01 import VoltSheet
from . import pulse_studies, relief, controls


class Sculpture:
    def __init__(self):
        self.parts = []
        self.surfaces = {}
        self.anchors = {}

    def socket(self, name, part, point):
        self.anchors[name] = dict(part=part, at=list(point))

    def shell(self, key, title, group, material, stations):
        """Querschnitte längs der Silhouette: Position, Unterkante, Oberkante, Halbbreite."""
        rings = []
        for x, low, high, width in stations:
            rings.append([[x, round(low + h * (high - low), 3), round(w * width, 3)]
                          for h, w in ((1,.54),(.78,1),(.24,1),(0,.55),
                                       (0,-.55),(.24,-1),(.78,-1),(1,-.54))])
        self.parts.append(dict(id=key, de=title, asm=group, mat=material, shape="loft",
                               rings=rings, bevel=0))
        self.surfaces[key] = (group, stations)
        if key == "fore":
            x, low, high, _ = stations[-1]
            self.socket("Socket_Muzzle", key, (x, (low + high) / 2, 0))
        if key == "palm":
            x, low, _, _ = stations[len(stations)//2]
            self.socket("Socket_SupportHand", key, (x, low, 0))

    def profile(self, key, title, group, material, points, width, bevel=1.5, offset=0):
        self.parts.append(dict(id=key, de=title, asm=group, mat=material, shape="prof",
                               pts=[list(p) for p in points], w=width, x=offset, bevel=bevel))

    def inlay(self, key, title, host, material, vertices):
        """Relief beider Flanken. Eckpunkte liegen relativ zur jeweiligen Außenhaut."""
        group, stations = self.surfaces[host]
        points = []
        widths = []
        for along, height, relief in vertices:
            x = stations[0][0] + along * (stations[-1][0] - stations[0][0])
            for left, right in zip(stations, stations[1:]):
                if left[0] <= x <= right[0]:
                    t = (x - left[0]) / (right[0] - left[0])
                    low, high, width = (a+t*(b-a) for a,b in zip(left[1:],right[1:]))
                    side = min(1, .55+.45*height/.24, .54+.46*(1-height)/.22)
                    points.append((x, low+height*(high-low), width*side, relief))
                    widths.append(width)
                    break
            else:
                raise ValueError(f"{key}: Reliefpunkt außerhalb von {host}")
        # Die Fassung reicht bis in die Haut. Ihre sichtbare Fläche liegt auch dort
        # außerhalb der Schale, wo diese zwischen zwei Schmuckecken breiter wird.
        xmin, xmax = min(p[0] for p in points), max(p[0] for p in points)
        surface_width = max(widths + [w for x,_,_,w in stations if xmin <= x <= xmax])
        for suffix, sign in (("l",-1),("r",1)):
            outer = [[round(x,3),round(y,3),round(sign*(surface_width+r),3)] for x,y,z,r in points]
            inner = [[round(x,3),round(y,3),round(sign*(z-2),3)] for x,y,z,_ in points]
            self.parts.append(dict(id=f"{key}_{suffix}", de=title, asm=group, mat=material,
                                   shape="hull", points=outer+inner, bevel=0))

    def sight(self, x, deck, family):
        classic = family == "BASIC"
        half = 36 if classic else 27
        width, height = (34, 33) if classic else (40, 35)
        # Eigene visuelle Baugruppe: Sockel mit Kerben, offener Rahmen und farbige Seitenmarke.
        self.profile("sight_base","Visiersockel","sight","graphite",[
            (x-half,deck-2),(x+half,deck-2),(x+half,deck+4),
            (x+half-5,deck+8),(x-half+5,deck+8),(x-half,deck+4)],25,1)
        for i in range(5 if classic else 3):
            pos = x-half+8+i*8
            self.profile(f"sight_ridge_{i}","Sockelrippe","sight","dark_metal",[
                (pos,deck+7),(pos+5,deck+7),(pos+4,deck+11),(pos+1,deck+11)],27,.4)
        self.shell("sight_shoe","Rahmenfuß","sight","dark_metal",[
            (x-9,deck+5,deck+12,12),(x-3,deck+5,deck+16,16),
            (x+20,deck+5,deck+16,16),(x+24,deck+5,deck+10,13)])
        self.parts.append(dict(id="sight_window",de="Offener Visierrahmen",asm="sight",
                               mat="graphite",shape="frame",f0=x+7,f1=x+(17 if classic else 22),
                               cu=deck+12+height/2,ow=width,oh=height,iw=width-10,ih=height-10,
                               r_out=7 if classic else 3,r_in=4 if classic else 1.5,bevel=0))
        self.inlay("sight_mark","Farbmarke","sight_shoe","accent",
                   [(.24,.34,1),(.67,.34,1),(.73,.65,1),(.30,.65,1)])
        self.socket("Socket_Sight","sight_base",(x,deck,0))

    def finish(self, nose_length, nose_width, nose_height, bezel, sight_x, family):
        x, low, high, _ = self.surfaces["fore"][1][-1]
        y = (low+high)/2
        h, w, end = nose_height/2, nose_width/2, x+nose_length
        self.shell("beacon","Impulsstirn","barrel","dark_metal",[
            (x-8,y-h*.85,y+h*.85,w*.88),(x+8,y-h,y+h,w),
            (end-13,y-h*.76,y+h*.76,w*.82),(end-10,y-h*1.04,y+h*1.04,w),
            (end,y-h*1.04,y+h*1.04,w)])
        self.shell("lens","Lichtglas","barrel","energy",[
            (end-.4,y-h*.44,y+h*.44,w*.68),(end+.7,y-h*.38,y+h*.38,w*.62)])
        self.socket("Socket_Muzzle", "lens", (end+.7,y,0))
        self.inlay("bezel","Stirneinfassung","beacon",bezel,[(.42,.22,1),(.51,.21,1),(.63,.78,1),(.53,.78,1)])
        tail = self.surfaces["tail"][1]
        x,low,high,w = tail[0]
        self.shell("heel","Schulterkante","stock","rubber",[
            (x-6,low+2,high-2,w),(x-2,low-1,high+1,w+1),(x+7,low,high,w)])
        stations = self.surfaces["body"][1]
        left, right = next((a,b) for a,b in zip(stations,stations[1:]) if a[0] <= sight_x < b[0])
        if left[2] != right[2]:
            raise ValueError("Das Visier benötigt eine ebene Deckfläche")
        self.sight(sight_x, left[2], family)

    def center_on_hand(self):
        dx,dy,_ = self.anchors["Socket_Hand"]["at"]
        def move(point):
            point[0] = round(point[0]-dx,3)
            point[1] = round(point[1]-dy,3)
        for part in self.parts:
            if part["shape"] == "frame":
                part["f0"] -= dx
                part["f1"] -= dx
                part["cu"] -= dy
            for ring in part.get("rings", []):
                for point in ring:
                    move(point)
            for point in part.get("points", part.get("pts", [])):
                move(point)
            for cut in part.get("cuts", []):
                for point in cut.get("pts", []):
                    move(point)
            if part["shape"] == "cyl" and part["axis"] == "x":
                move(part["c"])
        for anchor in self.anchors.values():
            move(anchor["at"])


@dataclass(frozen=True, kw_only=True)
class RegisteredEcho(VoltSheet):
    parent: VoltSheet
    directory: Path = Path(__file__).parent

    @property
    def skin(self):
        return self.parent.skin


class EchoSheet(RegisteredEcho):
    @property
    def source_path(self):
        return Path(pulse_studies.__file__)

    def author(self, snap):
        reference = self.parent.author(snap)
        line = reference["INFO"]["variant"]
        name = "Echo-" + reference["INFO"]["nick"].removeprefix("Swift-")
        sculpture = Sculpture()
        study = pulse_studies.STUDIES[line]
        study(sculpture)
        controls.attach(sculpture, line, pulse_studies.FINISH[line][-1])
        relief.insert(sculpture.parts, line, automatic=False)
        sculpture.finish(*pulse_studies.FINISH[line])
        sculpture.center_on_hand()
        info = dict(id=self.id, kind="weapon", nick=name, name_de=name, name_en=name,
                    num="02", variant=line, type="pulse_rifle", type_de="Impulsgewehr",
                    source_id=self.id, signature_skin=self.skin, hero_with_sight=True,
                    provenance=dict(kind="Annahme", source=study.__doc__))
        return dict(INFO=info, ASSEMBLIES=reference["ASSEMBLIES"], PARTS=sculpture.parts,
                    ANCHORS=sculpture.anchors)
