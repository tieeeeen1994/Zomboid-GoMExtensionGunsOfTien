"""Render the AN-94 through a camera recovered by an94_camfit.py and lay it over the photo (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/an94_camrender.py -- CAM.npy PHOTO OUT_DIR CANT [CANT ...]

One render per magazine cant (degrees, foot to the right): OUT_DIR/cam_cant+NN.png (the model alone) and
ov_cant+NN.png (the photo with the model tinted orange over it). The review scene is the mirror image of the real gun
(+X = the gun's left, +Y forward, +Z up, see an94_camfit.py), so the camera is mirrored into it and the render is
flipped back.
"""

import json
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix

argv = sys.argv[sys.argv.index("--") + 1:]
CAM, PHOTO, OUT = argv[0], argv[1], argv[2]
CANTS = [float(c) for c in argv[3:]]
RA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_an94.py")
sys.argv = ["render_an94", "--", OUT]
ra = {"__file__": RA, "__name__": "render_an94"}
exec(compile(open(RA).read().rsplit("\nmain()", 1)[0], RA, "exec"), ra)      # its helpers, not its main()


def rot(r):
    th = np.linalg.norm(r)
    k = r / th
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K


def main():
    ra["setup"]()
    pts = json.load(open(os.path.join(ra["HERE"], "an94_points.json")))
    gun, k = pts["AN94"], pts["_extras"]["k"]
    L0, H0 = pts["_extras"]["photo_origin_mm"]
    fbx = os.path.join(ra["MEDIA"], "models_X/weapons/firearms/GunsOfTienPost93_AN94.fbx")
    tex = os.path.join(ra["TEX"], "AN94.png")
    body, bolt, stock = (ra["load"](fbx, tex, n) for n in ("AN94_BODY", "AN94_BOLT", "AN94_STOCK"))
    mag = ra["load"](os.path.join(ra["GOM"], "models_X/weapons/magazines/assault_rifles.fbx"),
                     os.path.join(ra["GOM"], "textures/weapons/magazines/assault_rifles/545x39Magazine30.png"),
                     "545x39Magazine30")
    ra["place"](body)
    ra["place"](bolt)
    ra["place"](stock, gun["stock"])
    photo = bpy.data.images.load(os.path.abspath(PHOTO))
    W, H = photo.size
    p = np.load(CAM)
    R, t, f = rot(p[:3]), p[3:6], p[6]
    pos = -R.T @ t                                       # mm, x right, y forward (-L), z up
    S = np.diag([-1.0, 1.0, 1.0])
    cw = S @ R.T @ np.diag([1.0, -1.0, -1.0]) @ S        # mirrored into the scene; the image is flipped back below
    cam = bpy.data.objects["cam"]
    cam.data.type = 'PERSP'
    cam.data.sensor_fit = 'HORIZONTAL'
    cam.data.sensor_width = 36.0
    cam.data.lens = f * 36.0 / W
    cam.data.clip_start = 0.001
    loc = (-k * pos[0], k * (pos[1] + L0), k * (pos[2] - H0))
    cam.matrix_world = Matrix([list(cw[i]) + [loc[i]] for i in range(3)] + [[0, 0, 0, 1]])
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = W, H
    base = np.array(photo.pixels[:]).reshape(H, W, 4)
    for c in CANTS:
        pt = dict(gun["magazine"])
        pt["rotate"] = [gun["magazine"]["rotate"][0], c, 0.0]
        ra["place"](mag, pt, ra["MAG_SCALE"])
        name = "cam_cant%+03d.png" % int(round(c))
        sc.render.filepath = os.path.join(OUT, name)
        bpy.ops.render.render(write_still=True)
        img = bpy.data.images.load(sc.render.filepath)
        px = np.array(img.pixels[:]).reshape(H, W, 4)[:, ::-1]
        img.pixels[:] = px.ravel()
        img.save()
        a = px[:, :, 3:4] * 0.45
        ov = base.copy()
        ov[:, :, :3] = base[:, :, :3] * (1 - a) + np.array([1.0, 0.25, 0.0]) * a
        o = bpy.data.images.new("ov", W, H)
        o.pixels[:] = ov.ravel()
        o.filepath_raw = os.path.join(OUT, "ov" + name[3:])
        o.file_format = 'PNG'
        o.save()


main()
