"""Drums for GoM's Mini-14 (Blender 5.2, headless; 2026-12-02, scripts/drums.py).

    blender -b --factory-startup -P scripts/build_mini14_drums.py

GoM's Mini-14 has only its own 10 / 20 / 30 (its magazines fit no other gun). Two drums for it (user, 2026-12-02:
"All confirmed"): Beta's C-Mag in the main mod (Beta's list includes the Mini-14, and Commons has one fitted: "Beta-C
Mini-14 SM.jpg"; the C-Mag dates from 1987) and ProMag's 65-round drum in Post-93 (modern). KCI's 100-round twin drum
is a clone of the Beta C-Mag, so it was not made a third item.

Both are fitted to GoM's 30-round Mini-14 magazine (its long axis, the middle of its top 30 mm), at GoM's scale for this
gun (its body's length against Ruger's 946 mm Ranch rifle), the drums' tops 4 mm under the stock's underside at the
magazine point (read from GoM's body mesh). Drawn at the gun's `magazine` point as GoM's magazines are.

Writes:
    main mod   models_X/weapons/magazines/GunsOfTien_MINI14_drum.fbx         223Magazine100_Mini14
               textures/weapons/GunsOfTien/223Magazine100_Mini14.png        128
    Post-93    models_X/weapons/magazines/GunsOfTienPost93_MINI14_drum.fbx   223Magazine65_Mini14
               textures/weapons/GunsOfTienPost93/223Magazine65_Mini14.png   128
"""

import sys as _sys
_sys.dont_write_bytecode = True
import os
import sys

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
sys.path.insert(0, HERE)
import build_mp7 as kit  # noqa: E402
import drums  # noqa: E402

MAIN = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
P93 = os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
RANCH_MM = 946.0                    # Ruger Mini-14 Ranch, 18.5" barrel: overall length
MAG_POINT = (0.0, 0.1168, 0.0190)   # GoM's MINI_14 `magazine` (semi_rifles.txt)
PROMAG_65 = dict(kind="single", r=56.0, h=38.0, neck=16.0, lever=False, cal="556", rounds=65)


def game(ob):
    return np.array([v.co[:] for v in ob.data.vertices]) * np.array([1.0, 1.0, -1.0])


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    drums.cycles_scene(bpy)
    body = kit.import_mesh(os.path.join(kit.GOM, "models_X/weapons/firearms/MINI_14.fbx"), "MINI_14_BODY")
    mag = kit.import_mesh(os.path.join(kit.GOM, "models_X/weapons/magazines/semi_rifles.fbx"), "223Magazine30_Mini14")
    g = game(body)
    k_gom = float(np.ptp(g[:, 1])) / RANCH_MM
    # the stock's underside within 40 mm of the magazine point, fore and aft
    near = g[np.abs(g[:, 1] - MAG_POINT[1]) < 40.0 * k_gom]
    drop = (MAG_POINT[2] - near[:, 2].min()) / k_gom + 4.0
    # the 30's frame: data relative to the magazine point already (drawn there)
    xf, (tw, td) = drums.fit_to(mag, k_gom, kit.K, up_game=(0.0, 0.0, 1.0))
    print("MINI14 k %.6f per mm, drums' top %.1f mm under the lips, clip half width %.1f, half depth %.1f"
          % (k_gom, drop, tw, td))
    for base, name, media, sub, fbx in (
            (drums.CMAG_556, "223Magazine100_Mini14", MAIN, "GunsOfTien", "GunsOfTien_MINI14_drum.fbx"),
            (PROMAG_65, "223Magazine65_Mini14", P93, "GunsOfTienPost93", "GunsOfTienPost93_MINI14_drum.fbx")):
        s = drums.spec(base, tw=tw, td=td, drop=drop)
        ob = drums.build(s, xf, name, kit.Builder)
        drums.texture_one(ob, s, xf, kit, os.path.join(media, "textures/weapons", sub, name + ".png"))
        kit.export([ob], os.path.join(media, "models_X/weapons/magazines", fbx))
        b = kit.bounds_of(ob)
        print("MINI14 %-24s tris %5d  min %s  max %s" % (name, b["tris"], b["min"], b["max"]))


if __name__ == "__main__":
    main()
