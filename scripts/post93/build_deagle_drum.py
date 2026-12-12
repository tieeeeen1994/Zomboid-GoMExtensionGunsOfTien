"""A 30-round .50 AE drum for both Desert Eagles (Blender 5.2, headless; scripts/drums.py).

    blender -b --factory-startup -P scripts/post93/build_deagle_drum.py

User, 2026-12-13 ("let's add a drum mag... should only be available in post93 tho"). Invented: no drum was found for the real
gun. ProMag's Glock 21 drum (drums.PROMAG_G21) in the size 30 real cartridges need (user: "that looks big. did you
actually try to use the actual .50 bullets and fitting 30 there?": the first one, 56 mm by a rough guess, would have
held 49): `capacity()` lays 13.9 x 40.9 mm rounds in rings inside the wall, round a 20 mm hub for the spring, and one
over another in the tower: 15 + 8 + 8. Fitted to GoM's 8-round magazine (its long axis, the middle of its top 30 mm) at
GoM's scale for the gun, the drum's top just under that magazine's base; drawn in the gun's space as GoM's are.
The drum swings `TILT` forward of the raked tower (user: "tilt forward a little bit").

Writes (Post-93):
    models_X/weapons/magazines/GunsOfTienPost93_DEAGLE_drum.fbx    50Magazine30_DEAGLE
    textures/weapons/GunsOfTienPost93/50Magazine30_DEAGLE.png       128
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
NAME = "50Magazine30_DEAGLE"
K_DEAGLE = 0.000636                 # GoM's Desert Eagle (build_deagle_auto.py)
DIA, LENGTH, WALL, PLAY = 13.9, 40.9, 2.2, 0.3       # .50 AE's body and overall length; the drum's wall
DRUM = dict(kind="single", r=44.0, h=23.0, neck=10.0, lever=False, cal="50", rounds=30)
TILT = 12.0                         # degrees forward; the grip's rake is about 9, so 3 past plumb


def capacity(r, drop):
    """Rounds in a drum of outer radius `r` and a tower `drop` mm tall (its lips take the top 6)."""
    rounds, ring = int((drop - 6.0) / (DIA + PLAY)), r - WALL - PLAY - DIA / 2
    while ring - DIA / 2 >= 10.0:
        rounds += int(math.pi / math.asin((DIA + PLAY) / 2 / ring))
        ring -= DIA + PLAY
    return rounds


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    drums.cycles_scene(bpy)
    mag = kit.import_mesh(os.path.join(kit.GOM, "models_X/weapons/magazines/pistols.fbx"), "50Magazine8_DEAGLE")
    xf, (tw, td) = drums.fit_to(mag, K_DEAGLE, kit.K)
    co = np.array([v.co[:] for v in mag.data.vertices])
    axis = np.linalg.svd(co - co.mean(axis=0))[2][0]
    drop = float(np.ptp(co @ axis)) / K_DEAGLE - 4.0            # the whole magazine, base plate included
    # its top slice, cut level on a raked body, reads a little forward: the tower 2.3 mm back, inside the grip
    xf, td = xf @ Matrix.Translation((0.0, -2.3, 0.0)), 22.6
    assert capacity(DRUM["r"], drop) >= DRUM["rounds"], capacity(DRUM["r"], drop)
    assert 2 * min(td, DRUM["h"]) >= LENGTH + 2 * WALL - 0.2, "a round does not lie in it"
    s = drums.spec(DRUM, tw=tw, td=td, drop=drop)
    ob = drums.build(s, xf, NAME, kit.Builder)
    drums.texture_one(ob, s, xf, kit, os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93", NAME + ".png"))
    # after the bake, which paints by the straight drum: everything but the tower swings round the tower's foot
    data = Matrix.Diagonal((kit.K, kit.K, -kit.K, 1.0)) @ xf @ Matrix.Translation((0.0, 0.0, -drop))
    swing, inv = data @ Matrix.Rotation(math.radians(TILT), 4, "X"), data.inverted()
    for v in ob.data.vertices:
        p = inv @ v.co
        if p.z < 4.5 and not (abs(p.z + DRUM["neck"]) < 1.1 and abs(p.x) < tw + 0.1 and abs(p.y) < td + 0.1):
            v.co = swing @ p
    kit.export([ob], os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_DEAGLE_drum.fbx"))
    b = kit.bounds_of(ob)
    print("DRUM drop %.1f, half width %.1f, half depth %.1f mm; tris %d min %s max %s"
          % (drop, tw, td, b["tris"], b["min"], b["max"]))


main()
