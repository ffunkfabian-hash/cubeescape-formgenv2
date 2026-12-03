"""Objektfestes Swift-Furnier. Raster und GLB verwenden dieselben Koordinaten und dieselbe Maserung."""
import io
import numpy as np
from PIL import Image


# Gestaltungswerte der abgenommenen Wayfarer-/Scrip-Studien. Projektion im gemeinsamen Modellraum.
U_ORIGIN = 0.5
V_ORIGIN = 0.22
CROSS_SLOPE = 0.29
GRAIN_HEIGHT = 0.25


def coordinates(world):
    x, y, z = np.moveaxis(world, -1, 0)
    return U_ORIGIN - y, (V_ORIGIN - z - CROSS_SLOPE * x) / GRAIN_HEIGHT


def grain(u, v):
    # glTF nutzt ohne Sampler REPEAT. Auch das Raster wiederholt die Textur über die Kachelgrenzen.
    u, v = np.remainder(u, 1.0), np.remainder(v, 1.0)
    # Frequenzen und Kontrast stammen aus dem ausgewählten Furniermuster beider Studien.
    warp = 0.16 * np.sin(19*u + 0.65*np.sin(6*v)) + 0.052*np.sin(53*u + 5*v)
    knot = np.exp(-((u - 0.185) / 0.064)**2 - ((v - 0.55) / 0.25)**2)
    phase = 2*np.pi * (15*v + 2.7*warp + 0.85*knot)
    pores = np.exp(-((np.sin(phase) + 0.76) / 0.19)**2)
    fibres = np.sin(5.2*phase + 43*u) * np.sin(0.75*phase + 12*u)
    return 1 + 0.067*np.sin(phase) - 0.17*pores + 0.035*fibres + 0.05*np.sin(0.31*phase + 1.1)


def texture(color):
    width, height = 1024, 512
    v, u = np.mgrid[:height, :width]
    tone = np.array(list(bytes.fromhex(color.lstrip("#"))))
    rgb = grain((u + 0.5) / width, (v + 0.5) / height)[:, :, None] * tone
    output = io.BytesIO()
    Image.fromarray(np.clip(rgb, 0, 255).astype("uint8")).save(output, format="PNG")
    return output.getvalue()
