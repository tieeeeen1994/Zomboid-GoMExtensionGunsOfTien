"""Renders for docs/post93_vks_vs_real.png (vks_vs_real.py): the deployed bipod from the muzzle with everything ahead of
the handguard's face clipped away (B1's view), and 3/4 views from the photos' sides (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/vks_vs_real_render.py -- ABS_OUT_DIR
"""
import json
import os
import sys

import bpy
from mathutils import Vector

sys.argv = sys.argv[:sys.argv.index("--") + 1] + [sys.argv[sys.argv.index("--") + 1], "fd", "deployed"]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "render_vks.py"), encoding="utf-8").read()
src = src[:src.rindex("main()")]          # reuse its load / place / render / setup
exec(compile(src, "render_vks.py", "exec"))

setup()
pts = json.load(open(os.path.join(HERE, "vks_points.json"), encoding="utf-8"))
g, ex = pts["VKS"], pts["_extras"]
k = ex["k"]
L0, H0 = ex["photo_origin_mm"]
fbx = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_VKS.fbx")
tex = os.path.join(TEX, "VKS.png")
objs = [load(fbx, tex, n) for n in ("VKS_BODY_FD", "VKS_BOLT", "VKS_BIPOD_DEPLOYED")]
mag = load(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_VKS_magazines.fbx"), tex,
           "127x55Magazine5_VKS")
for o in objs:
    place(o)
place(mag, g["magazine"])
show_only(objs + [mag])


def C(L, H):
    return Vector((0.0, (L0 - L) * k, (H - H0) * k))


cam = bpy.data.objects["cam"]
# B1's frame: from the muzzle, 2.155 px a mm, the bore at row 122 of 680 (B1's crop 0..460 x 20..700), centre column
# 226: clip away everything ahead of L 1 (the can, its neck)
w, h, s = 460, 680, 2.155
centre = C(13.0, 100.0 - (h / 2 - (122 - 20)) / s)
cam.data.clip_start = 2.0 - (13.0 - 1.0) * k
cam.data.clip_end = 10.0
render("b1_front", (0, -1, 0), centre, (h / s) * k, w * 2, h * 2)      # ortho scale = the taller side
cam.data.clip_start, cam.data.clip_end = 0.01, 100.0
# 3/4 from the front-left and above (R1 / R2 are the left side: the scene's +X is the gun's left; flip afterwards)
render("q_front_left", (-0.55, -0.72, -0.42), C(150.0, 60.0), 900.0 * k, 1600, 1100)
# the right side with the bipod down (Lazarev's D1), M1's scale
render("side_right_deployed", (1, 0, 0), C(85.0, 40.0), 1250.0 * k, 2 * 1961, 2 * 700)
