"""ProMag's 55-round drum for the FN Five-seveN and the Banshee Mk57s (Blender 5.2, headless; scripts/drums.py).

    blender -b --factory-startup -P scripts/post93/build_fiveseven_drum.py

User, 2026-12-20: "let's also add extended five-seven mags"; the mod had the 20 and the 30, and the only bigger real
one found is ProMag's 55-round drum (gunmagwarehouse's listing), so that. build_deagle_drum.py's way: a single
drum under a tower, in the size 55 real 5.7x28mm rounds need (`capacity`: 7.95 x 40.5 mm rounds in rings round a 20 mm
hub and one over another in the tower), fitted to our 20-round magazine (its long axis, the middle of its top) and
drawn in the pistol's space as the pistol's magazines are. Its size is what the rounds need (no published size
found); its parts are read off dealer photos (`build`).

Writes (Post-93):
    models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_drum.fbx    57x28Magazine55_FIVESEVEN
    textures/weapons/GunsOfTienPost93/57x28Magazine55_FIVESEVEN.png    128
"""

import math
import os
import sys

sys.dont_write_bytecode = True
import bpy
import numpy as np
from mathutils import Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import build_mp7 as kit  # noqa: E402
import drums  # noqa: E402

MEDIA = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
NAME = "57x28Magazine55_FIVESEVEN"
DIA, LENGTH, WALL, PLAY = 7.95, 40.5, 2.2, 0.3
DRUM = dict(kind="single", r=38.0, h=23.0, neck=10.0, lever=False, cal="57", rounds=55)


def capacity(r, drop):
    """Rounds in a drum of outer radius `r` and a tower `drop` mm tall (its lips take the top 6)."""
    rounds, ring = int((drop - 6.0) / (DIA + PLAY)), r - WALL - PLAY - DIA / 2
    while ring - DIA / 2 >= 10.0:
        rounds += int(math.pi / math.asin((DIA + PLAY) / 2 / ring))
        ring -= DIA + PLAY
    return rounds


def build(s, xf):
    """drums.build's single drum with ProMag's detail (user, 2026-12-20, on the plain disc beside the real one:
    "needs more detail"), read off the dealer photos in references/fiveseven_drum/search/ (02 a 3/4, 06 face on, 01
    / 12 the back with its window): sunken end panels, a ribbed rim of twelve lobes, four screw lugs at the
    corners, a hex winding knob on the front, a curved window on the back, a wide shoulder under the long tower
    with its witness slots. The round faces look forward and back, as the real one's (the tower is narrow in the
    face-on photo)."""
    b = kit.Builder()
    r, h, drop, tw, td = s["r"], s["h"], s["drop"], s["tw"], s["td"]
    cz = -(drop + r)
    at = xf @ Matrix.Translation((0.0, 0.0, cz))
    drums._tower(b, s, xf, cz + r - s["neck"])
    for i in range(5):                                          # witness slots down both sides of the tower
        z = -16.0 - 15.0 * i
        if z - 3.0 > cz + r:
            for sg in (-1.0, 1.0):
                b.box(sg * tw - 0.4, sg * tw + 0.4, -4.0, 4.0, z - 1.6, z + 1.6, mat="dark", xf=xf)
    drums._drum(b, xf, 0.0, cz, r, h, 32, panel=True)       # the full radius the rounds need; the lobes stand on it
    for i in range(12):                                         # the rim's lobes
        b.box(-4.2, 4.2, -h + 3.0, h - 3.0, r - 3.0, r + 2.6, mat="magpoly", bevel=1.2,
              xf=at @ Matrix.Rotation(math.radians(30.0 * i + 15.0), 4, "Y"))
    for i in range(4):                                          # the screw lugs and their screws
        lug = at @ Matrix.Rotation(math.radians(90.0 * i + 45.0), 4, "Y")
        b.lathe("y", (0.0, 0.0, r + 1.5), [(-h + 1.0, 0.0), (-h + 1.0, 4.6), (h - 1.0, 4.6), (h - 1.0, 0.0)],
                seg=10, mat="magpoly", xf=lug)
        b.lathe("y", (0.0, 0.0, r + 1.5), [(h - 1.2, 0.0), (h - 1.2, 2.1), (h - 0.3, 2.1), (h - 0.3, 0.0)],
                seg=8, mat="metal", xf=lug)
    b.lathe("y", (0.0, 0.0, cz), [(h - 2.5, 0.0), (h - 2.5, 13.0), (h - 0.8, 12.0), (h - 0.8, 0.0)], seg=20,
            mat="magpoly", xf=xf)
    b.lathe("y", (0.0, 0.0, cz), [(h - 1.0, 0.0), (h - 1.0, 7.0), (h + 4.5, 6.4), (h + 4.5, 0.0)], seg=6,
            mat="metal", xf=xf)                                 # the winding knob
    for i in range(7):                                          # the window on the back: an arc over the top
        b.box(-3.4, 3.4, -h + 1.4, -h + 2.3, r - 15.0, r - 8.0, mat="dark",
              xf=at @ Matrix.Rotation(math.radians(-45.0 + 15.0 * i), 4, "Y"))
    # the shoulder under the tower and the collar round its foot, the drum's foot
    b.box(-tw - 7.0, tw + 7.0, -td - 2.0, td + 2.0, cz + r - 14.0, cz + r - 3.0, mat="magpoly", bevel=3.0, xf=xf)
    b.box(-tw - 3.0, tw + 3.0, -td - 2.0, td + 2.0, cz + r - 6.0, cz + r + 5.0, mat="magpoly", bevel=2.0, xf=xf)
    b.box(-r * 0.4, r * 0.4, -h + 5.0, h - 5.0, cz - r - 1.0, cz - r + 6.0, mat="magpoly", bevel=1.5, xf=xf)
    drums._top_round(b, s, xf)
    return b.to_object(NAME)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    drums.cycles_scene(bpy)
    mag = kit.import_mesh(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_magazines.fbx"),
                          "57x28Magazine20_FIVESEVEN")
    xf, (tw, td) = drums.fit_to(mag, kit.K, kit.K)
    co = np.array([v.co[:] for v in mag.data.vertices])
    axis = np.linalg.svd(co - co.mean(axis=0))[2][0]
    drop = float(np.ptp(co @ axis)) / kit.K - 4.0               # the whole magazine, base plate included
    assert capacity(DRUM["r"], drop) >= DRUM["rounds"], capacity(DRUM["r"], drop)
    assert 2 * max(td, DRUM["h"]) >= LENGTH + 2 * WALL - 0.2, "a round does not lie in it"
    s = drums.spec(DRUM, tw=tw, td=td, drop=drop)
    ob = build(s, xf)
    drums.texture_one(ob, s, xf, kit, os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93", NAME + ".png"))
    kit.export([ob], os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_drum.fbx"))
    b = kit.bounds_of(ob)
    print("DRUM drop %.1f, half width %.1f, half depth %.1f mm, holds %d; tris %d min %s max %s"
          % (drop, tw, td, capacity(DRUM["r"], drop), b["tris"], b["min"], b["max"]))


main()
