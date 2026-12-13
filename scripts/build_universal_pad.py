"""Builds the Universal Cheek Pad models, one per gun (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_universal_pad.py

What it is (user, 2026-12-13, with a picture from another game: references/cheekpad_universal/user_universal_cheek_pad.png;
"this universal cheek pad should also fit MP5, G3 and AUG as well as the stocks of M16, SR-25. AR-15 and Mk 11"): an
adjustable saddle. Two plates clamp the stock's sides, a moulded saddle over the comb slides up and down on them and is
held by two star knobs through slots. Real ones: references/cheekpad_risers/search/ar_15_a2_stock_cheek_riser/08, 10 and
references/cheekpad_universal/search/. The outlines are read off the user's picture at 7.07 px a mm for a saddle 151 mm
long (a guess from the real ones; its length is not given); the knobs' ends of the bolts on the right side are ours.

The saddle's top stands LIFT over the comb on every gun, the G3's fit (user: "the G3 one looks good. make all use the G3
setting"; before that each gun's height followed its scope, 12 to 46 mm).

Coordinates as build_round_holders.py. Writes models_X/weapons/parts/GunsOfTien_UniversalPads.fbx (node
CHEEKPAD_UNIVERSAL_<GUN>), textures/weapons/GunsOfTien/UNIVERSALPAD.png and scripts/universal_pads.json.
"""

import json
import math
import os
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_round_holders import GOM, MEDIA, Stock  # noqa: E402

P93 = MEDIA.replace("GoMExtensionGunsOfTien/42", "GoMExtensionGunsOfTienPost93/42")
GUNS = json.load(open(os.path.join(HERE, "cheekpad_bounds.json")))        # the MP5A2, G3 and AUGs (their own pads' entries)
for _gun, _fbx, _tex, _real in (
        *((g, f"{GOM}/models_X/weapons/firearms/{g}.fbx", g, r)
          for g, r in (("M16A1", 990), ("M16A2", 1006), ("M16A2_M203", 1006), ("AR15", 990))),
        ("SR25", f"{MEDIA}/models_X/weapons/firearms/GunsOfTien_SR25.fbx", "AR15", 1118),
        ("MK11", f"{P93}/models_X/weapons/firearms/GunsOfTienPost93_MK11.fbx", "AR15", 1150)):
    GUNS[_gun] = dict(fbx=_fbx, node=_gun + "_BODY", real=_real, tex=f"{GOM}/textures/weapons/firearms/assault_rifles/{_tex}.png")
L = 151.0
LIFT = 21                         # the saddle's top over the comb (mm)
# gun -> the pad's rear end (mm ahead of the butt's rear)
BACK = {"M16A1": 26, "M16A2": 26, "M16A2_M203": 26, "AR15": 26, "SR25": 28, "MK11": 28, "MP5A2": 14, "G3": 24,
        "AUG": 30, "AUGA3": 30, "AUGPARA": 30, "AUGHBAR": 30}
# texture cells, u0, v0, u1, v1
CELL = {"saddle": (0.0, 0.5, 1.0, 1.0), "plate": (0.0, 0.25, 0.5, 0.5), "recess": (0.5, 0.25, 0.75, 0.5),
        "edge": (0.75, 0.25, 1.0, 0.5), "knob": (0.0, 0.0, 0.25, 0.25), "steel": (0.25, 0.0, 0.5, 0.25),
        "dark": (0.5, 0.0, 0.75, 0.25)}
# the saddle's lower edge (mm behind its front, mm under its top), the wing's front edge and the rear's chamfer included
LOW = [(0.0, 14.0), (2.0, 19.0), (30.0, 46.0), (56.0, 46.0), (72.0, 35.0), (94.0, 30.0), (141.0, 30.0), (148.0, 23.0), (L, 17.0)]
ARCH = 31.0                       # the saddle's round top starts here; ahead of it only the two wings (the charging handle)
CORNER, THICK, PLATE = 13.0, 3.0, 2.6


def interp(table, x):
    for (a, p), (b, q) in zip(table, table[1:]):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return table[-1][1]


def build(gun):
    info = GUNS[gun]
    back = BACK[gun]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=info["fbx"])
    new = list(set(bpy.data.objects) - before)
    body = next(o for o in new if o.name.split(".")[0] == info["node"])
    st, world = Stock(body), body.matrix_world.copy()
    mm = info.get("mm") or (st.front - st.rear) / info["real"]
    front = st.rear + (back + L) * mm
    comb = max(st.hit((0.001, front - p * mm, 0.5), (0, 0, -1)).z for p in (30, 60, 90, 120, 145))
    # the stock's widest place under the plates, both sides
    half = max(abs(h.x) for p in range(8, 150, 6) for dz in range(4, 46, 4) for s in (1, -1)
               for h in [st.hit((0.5 * s, front - p * mm, comb - dz * mm), (-s, 0, 0))] if h) / mm
    x_plate = half + 0.3 + PLATE                  # the plates' outside, the saddle's inside
    x_out = x_plate + 0.3 + THICK
    top = LIFT                                     # mm over the comb
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")

    def co(x, p, z):
        """x mm left, p mm behind the saddle's front, z mm over the comb."""
        return Vector((x * mm, front - p * mm, comb + z * mm))

    def face(vs, cell, uvs=None, smooth=False):
        try:
            f = bm.faces.new(vs)
        except ValueError:
            return None
        u0, v0, u1, v1 = CELL[cell]
        for loop, (u, v) in zip(f.loops, uvs or [(0.5, 0.5)] * len(vs)):
            loop[uv].uv = (u0 + (u1 - u0) * (0.02 + 0.96 * min(max(u, 0), 1)), v0 + (v1 - v0) * (0.02 + 0.96 * min(max(v, 0), 1)))
        f.smooth = smooth
        return f

    def outward(f, centre):
        if f and (f.calc_center_median() - centre).dot(f.normal) < 0:
            f.normal_flip()

    # ---- the saddle: a sheet (outside), its inside and the rim between them
    angles = [0, 16, 32, 48, 64, 78, 90]           # the round shoulder, then flat over the top
    ps = sorted({p for p, _ in LOW} | {ARCH, 8.0, 15.0, 22.0, 44.0, 83.0, 110.0, 126.0})

    def section(p, inset):
        """Half the section at p, from the lower edge up to the middle: (x, z) pairs, `inset` mm inside."""
        x, c = x_out - inset, CORNER - inset
        low, pts = interp(LOW, p), []
        z0 = top - CORNER                          # where the shoulder starts
        for k in range(4):
            pts.append((x, (top - low) + (z0 - (top - low)) * k / 3))
        for a in angles[1:]:
            r = math.radians(a)
            pts.append((x - c + c * math.cos(r), z0 + c * math.sin(r)))
        pts.append((0.0, top - inset))
        return pts
    wing = 4 + 1                                   # the rows of a wing: the side and the shoulder's start
    sheets = []
    for inset in (0.0, THICK):
        g = {}
        for i, p in enumerate(ps):
            s = section(p, inset)
            full = s + [(-x, z) for x, z in s[-2::-1]]
            for j, (x, z) in enumerate(full):
                g[i, j] = bm.verts.new(co(x, p, z))
        sheets.append(g)
    n = len(full)
    quads = [(i, j) for i in range(len(ps) - 1) for j in range(n - 1)
             if ps[i] >= ARCH or j < wing or j >= n - 1 - wing]
    inside = Vector((0.0, front - 75 * mm, comb + (top - 25) * mm))
    edges = {}
    for i, j in quads:
        keys = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        uvs = [(ps[a] / L, abs(b - (n - 1) / 2) / ((n - 1) / 2)) for a, b in keys]
        for g, flip in ((sheets[0], False), (sheets[1], True)):
            f = face([g[k] for k in (keys[::-1] if flip else keys)], "saddle", uvs[::-1] if flip else uvs, True)
        for a, b in zip(keys, keys[1:] + keys[:1]):
            if (b, a) in edges:
                del edges[b, a]
            else:
                edges[a, b] = True
    bm.normal_update()
    for a, b in edges:                             # the rim, its own vertices so it shades flat
        o, q = sheets
        face([bm.verts.new(v.co) for v in (o[b], o[a], q[a], q[b])], "edge")
    # which way the sheet faces: one quad on the left side decides
    probe = next(f for f in bm.faces if f.smooth and abs(f.calc_center_median().x - x_out * mm) < 1e-6)
    if probe.normal.x < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)

    def prism(outline, x0, x1, side, cell, bevel=0.8):
        """A flat plate with the outline (p, z), from x0 to x1 (outside, bevelled), on `side`."""
        cx, cz = (sum(v[k] for v in outline) / len(outline) for k in (0, 1))
        w, h = (max(abs(v[k] - c) for v in outline) for k, c in ((0, cx), (1, cz)))
        small = [(cx + (p - cx) * (1 - bevel / w), cz + (z - cz) * (1 - bevel / h)) for p, z in outline]
        mid = co(side * (x0 + x1) / 2, cx, cz)
        rings = [[co(side * x, p, z) for p, z in pts] for x, pts in ((x0, outline), (x1 - bevel, outline), (x1, small))]
        for a, b, c_ in ((rings[0], rings[1], cell), (rings[1], rings[2], "edge")):
            for i in range(len(a)):
                j = (i + 1) % len(a)
                f = face([bm.verts.new(v) for v in (a[i], a[j], b[j], b[i])], c_)
                f.normal_update()
                outward(f, mid)
        f = face([bm.verts.new(v) for v in rings[2]], cell, [((p - cx) / w / 2 + 0.5, (z - cz) / h / 2 + 0.5) for p, z in small])
        f.normal_update()
        outward(f, mid)

    def decal(outline, x, side, cell):
        f = face([bm.verts.new(co(side * x, p, z)) for p, z in outline], cell)
        f.normal_update()
        if f.normal.x * side < 0:
            f.normal_flip()

    # ---- the plates
    knob_z, knobs = top - 35.0, (85.0, 122.0)
    foot = top - 73.0
    for side in (1, -1):
        a, b, r = 40.0, 141.0, 7.0
        outline = [(a, top - 20), (b, top - 20)]
        outline += [(b - r + r * math.cos(t), foot + r - r * math.sin(t)) for t in np.linspace(0, math.pi / 2, 4)]
        outline += [(a + r - r * math.sin(t), foot + r - r * math.cos(t)) for t in np.linspace(0, math.pi / 2, 4)]
        prism(outline, half + 0.3, x_plate, side, "plate")
        for k in knobs:
            s0 = knob_z - 8.0                      # the slanted recess and the slot under each knob
            s1 = max(foot + 4.0, knob_z - 36.0)
            decal([(k - 12, s0), (k + 8, s0), (k + 17, s1), (k - 3, s1)], x_plate + 0.06, side, "recess")
            decal([(k - 1.9, s0), (k + 1.9, s0), (k + 1.9, max(foot + 7, knob_z - 25)), (k - 1.9, max(foot + 7, knob_z - 25))],
                  x_plate + 0.12, side, "dark")

    # ---- the star knobs on the left, the bolts' heads on the right
    def turned(p, z, side, prof, radius, cell, seg):
        """A part turned about the x axis: prof = (x out of the plate, scale of radius(angle))."""
        rings = [[co(side * x, p + s * radius(t) * math.cos(t), z + s * radius(t) * math.sin(t))
                  for t in (math.tau * i / seg for i in range(seg))] for x, s in prof]
        mid = co(side * prof[0][0], p, z)
        for m, (a, b) in enumerate(zip(rings, rings[1:])):
            for i in range(seg):
                j = (i + 1) % seg
                f = face([bm.verts.new(v) for v in (a[i], a[j], b[j], b[i])], "edge" if m == 1 and cell == "knob" else cell)
                if f:
                    f.normal_update()
                    outward(f, mid)
        f = face([bm.verts.new(v) for v in rings[-1]], cell)
        f.normal_update()
        if f.normal.x * side < 0:
            f.normal_flip()

    def star(t):
        return 12.0 - 3.2 * max(0.0, math.cos(6 * t)) ** 5

    def disc(t):
        return 1.0
    for k in knobs:
        turned(k, knob_z, 1, [(x_out - 2.5, 0.6), (x_out + 1.5, 0.6)], star, "knob", 12)
        turned(k, knob_z, 1, [(x_out + 0.5, 1.0), (x_out + 7.0, 1.0), (x_out + 8.2, 0.9)], star, "knob", 48)
        turned(k, knob_z, 1, [(x_out + 8.2, 5.0), (x_out + 8.5, 4.6)], disc, "steel", 10)
        turned(k, knob_z, 1, [(x_out + 8.5, 2.9), (x_out + 8.6, 2.9)], disc, "dark", 10)
        turned(k, knob_z, -1, [(x_plate, 5.5), (x_out + 1.2, 5.5), (x_out + 2.2, 4.4)], disc, "steel", 12)
        turned(k, knob_z, -1, [(x_out + 2.2, 2.2), (x_out + 2.3, 2.2)], disc, "dark", 6)

    for v in bm.verts:
        v.co.z = -v.co.z
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new("CHEEKPAD_UNIVERSAL_" + gun)
    bm.to_mesh(me)
    bm.free()
    for o in new:
        bpy.data.objects.remove(o)
    ob = bpy.data.objects.new(me.name, me)
    bpy.context.collection.objects.link(ob)
    ob.matrix_world = world
    used = {v for f in me.polygons for v in f.vertices}
    pts = [(me.vertices[i].co.x, me.vertices[i].co.y, -me.vertices[i].co.z) for i in used]
    print("BUILT %s: %d tris, stock half width %.1f mm" % (gun, len(me.polygons), half))
    return ob, dict(fbx=info["fbx"], node=info["node"], tex=info["tex"], mm=mm,
                    gun_bounds=[[f(v[i] for v in st.verts) for i in range(3)] for f in (min, max)], bounds=[[round(f(c[i] for c in pts), 5) for i in range(3)] for f in (min, max)], pad_node=me.name,
                    centre=[0.0, front - L / 2 * mm, comb - 8 * mm])


def texture(path, size=128):
    """Black moulded polymer, a little worn at its edges."""
    rng = np.random.default_rng(3)
    v, u = np.mgrid[0:size, 0:size] / size
    img = np.zeros((size, size, 3))
    noise = rng.normal(0, 1, (size, size, 1))
    for name, (u0, v0, u1, v1) in CELL.items():
        m = (u >= u0) & (u < u1) & (v >= v0) & (v < v1)
        img[m] = (np.array({"saddle": (58, 58, 60), "plate": (48, 48, 50), "recess": (29, 29, 30), "edge": (92, 92, 94),
                            "knob": (64, 64, 66), "steel": (96, 96, 98), "dark": (12, 12, 13)}[name]) + noise * 1.8)[m]
    im = bpy.data.images.new("UNIVERSALPAD", size, size)
    px = np.ones((size, size, 4), np.float32)
    px[..., :3] = np.clip(img, 0, 255) / 255
    im.pixels.foreach_set(px.ravel())
    im.filepath_raw, im.file_format = path, "PNG"
    im.save()


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    built = [build(g) for g in BACK]
    bpy.ops.object.select_all(action="DESELECT")
    for o, _ in built:
        o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTien_UniversalPads.fbx"),
                             use_selection=True, object_types={"MESH"})
    texture(os.path.join(MEDIA, "textures/weapons/GunsOfTien/UNIVERSALPAD.png"))
    with open(os.path.join(HERE, "universal_pads.json"), "w") as fh:
        json.dump({g: d for g, (_, d) in zip(BACK, built)}, fh, indent=1)
        fh.write("\n")


if __name__ == "__main__":
    main()
