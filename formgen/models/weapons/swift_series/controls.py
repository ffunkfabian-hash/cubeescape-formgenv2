"""Äußere Kit-Profile der BA02/EA02-Spielmodelle. Beide verwenden dasselbe Griffmodul."""
from copy import deepcopy
from functools import lru_cache
import json
from pathlib import Path


# Seitliche Anordnung in der jeweiligen Echo-Silhouette (Entwurfskoordinaten).
PLACEMENT = {
    "A": (1,113), "B": (17,-125), "C": (3,116), "D": (14,-120),
    "E": (-5,109), "F": (7,-130), "G": (7,120), "H": (18,132),
    "J": (-8,106), "K": (2,-140), "L": (12,-127), "M": (7,-135),
}


@lru_cache(maxsize=1)
def profiles():
    return json.loads(Path(__file__).with_name("control_profiles.json").read_bytes())


def lower_edge(sculpture, x):
    heights = []
    for key in ("tail", "body", "palm", "fore"):
        for a,b in zip(sculpture.surfaces[key][1], sculpture.surfaces[key][1][1:]):
            if a[0] <= x <= b[0]:
                t = (x-a[0])/(b[0]-a[0])
                heights.append(a[1]+t*(b[1]-a[1]))
                break
    return min(heights)


def place(parts, templates, dx, dy):
    for template in templates:
        part = deepcopy(template)
        for profile in (part, *part.get("cuts", [])):
            profile["pts"] = [[x+dx,y+dy] for x,y in profile["pts"]]
        parts.append(part)


def attach(s, line, family):
    grip_x, mag_x = PLACEMENT[line]
    kit = profiles()
    # Griff, Bügel und Abzug bilden eine zusammenhängende visuelle Gruppe.
    top = max(lower_edge(s,grip_x+x) for x in (0,32,76)) + 3
    grip_y = top - 40
    place(s.parts, kit["grip"], grip_x, grip_y)
    s.socket("Socket_Hand", "grip", (grip_x,grip_y,0))

    reference = kit[family]
    # Die sichtbare Länge folgt der Höhe des Referenzmagazins relativ zur Griffhand.
    # Eine höhere lokale Unterkante kann den Ansatz weiter in die Schale verschieben.
    seating_height = max(lower_edge(s,mag_x+x) for x in (-19,0,19)) + 10
    mag_y = max(grip_y + reference["origin"][1], seating_height)
    dx = mag_x-reference["origin"][0]
    dy = mag_y-reference["origin"][1]
    place(s.parts, reference["magazine"], dx, dy)
    s.socket("Socket_MagWell", "magazine", (mag_x,mag_y,0))

    # Drei kleine Echo-Farbmarken laufen mit der vorhandenen Kante des Magazinfußes.
    base = next(p for p in s.parts if p["id"] == "magazine_base")
    (x0,y0),(x1,y1) = base["pts"][:2]
    for i, t in enumerate((.33,.46,.59),1):
        x, y = x0+t*(x1-x0), y0+t*(y1-y0)-3.4
        points = [(x,y),(x+1.6,y),(x+2.2,y-2.2),(x+.6,y-2.2)]
        for suffix, side in (("l",1),("r",-1)):
            s.profile(f"tick{i}_{suffix}", "Lichttakt", "ammo", "energy", points,
                      .7, 0, side*base["w"]/2)
