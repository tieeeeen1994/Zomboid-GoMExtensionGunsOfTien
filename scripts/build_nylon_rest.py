"""Builds the Nylon Cheek Rest models, one per gun (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_nylon_rest.py

The second build (user, 2026-12-13; the first, build_cheekpads.py's NYLON wrap, was taken out on 2026-12-12: a shiny
sleeve with its riser on the side, broken Velcro and a crumpled rear end). Read off the real one,
references/mosin_cheekpad/search/mosin_nagant_leather_cheek_riser/21 (the cheek side), 03 and 12: a Cordura sleeve over
the comb, open under the belly, webbing bound round every edge, one big stitched Velcro panel a side, a foam roll along
the top, five brass eyelets a side and a shock cord laced between them under the stock, knotted at the rear. No magazine
pouch (the photos' other version has one). Guesses, named: sleeve 2 mm, roll 24 mm high, cord 3 mm, eyelets 9 mm.

The stock is measured by build_round_holders.py's Stock (rays, convex hull). The sleeve's arc runs from the cheek side's
lower edge over the comb to the right side's; both sides share one half of the texture. Coordinates as there.

Writes models_X/weapons/parts/GunsOfTien_NylonRests.fbx (node CHEEKPAD_NYLON_<GUN>, in the gun's own space),
textures/weapons/GunsOfTien/NYLONREST.png and scripts/nylon_rests.json (bounds for gen_scripts.py cheekpads(),
what a review render needs).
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

# gun -> file, body node, gun texture, real length (mm), the sleeve's rear and front (mm ahead of the butt's rear)
GUNS = {
    "MINI_14": (f"{GOM}/models_X/weapons/firearms/MINI_14.fbx", "MINI_14_BODY", "semi_rifles/MINI_14", 946, 30, 185),
    "AC556": (f"{MEDIA}/models_X/weapons/firearms/GunsOfTien_AC556.fbx", "AC556_BODY", "semi_rifles/MINI_14", 946, 30, 185),
    "CAMP_CARBINE": (f"{GOM}/models_X/weapons/firearms/CAMP_CARBINE.fbx", "CAMP_CARBINE_BODY", "semi_rifles/CAMP_CARBINE",
                     908, 36, 191),
    "FAL": (f"{GOM}/models_X/weapons/firearms/FAL.fbx", "FAL_BODY", "battle_rifles/FAL", 1090, 30, 172),
}
THICK, GAP, ROLL_H, CORD_R, EYELET_R, EYELETS = 2.0, 11.0, 24.0, 1.5, 4.5, 5     # mm; GAP: the sleeve's edge over the belly
STATIONS, ARC = 10, 28
# texture cells, u0, v0, u1, v1
CELL = {"side": (0.0, 0.375, 1.0, 1.0), "roll": (0.0, 0.125, 1.0, 0.375), "cord": (0.0, 0.0, 0.25, 0.125),
        "brass": (0.25, 0.0, 0.5, 0.125), "dark": (0.5, 0.0, 0.75, 0.125), "lining": (0.75, 0.0, 1.0, 0.125)}


def build(gun):
    path, node, tex, real, y0, y1 = GUNS[gun]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    new = list(set(bpy.data.objects) - before)
    body = next(o for o in new if o.name.split(".")[0] == node)
    st, world = Stock(body), body.matrix_world.copy()
    mm = (st.front - st.rear) / real
    ya, yb = st.rear + y0 * mm, st.rear + y1 * mm
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")

    def face(vs, cell, uvs=None, smooth=True):
        try:
            f = bm.faces.new(vs)
        except ValueError:
            return
        u0, v0, u1, v1 = CELL[cell]
        for loop, (u, v) in zip(f.loops, uvs or [(0.5, 0.5)] * len(vs)):
            loop[uv].uv = (u0 + (u1 - u0) * (0.01 + 0.98 * u), v0 + (v1 - v0) * (0.02 + 0.96 * v))
        f.smooth = smooth

    def belly(y):
        return st.hit((0.001, y, -0.5), (0, 0, 1)).z

    def comb(y):
        return st.hit((0.001, y, 0.5), (0, 0, -1)).z

    def edge_angle(y, up):
        """The angle (below the middle, negative) at which the left side is `up` mm over the belly."""
        zc, z = st.middle(y), belly(y) + up * mm
        return math.degrees(math.atan2(z - zc, st.hit((0.5, y, z), (-1, 0, 0)).x))

    def arc(y, out):
        a = edge_angle(y, GAP)
        return st.ring(y, out, [a + (180 - 2 * a) * i / ARC for i in range(ARC + 1)])

    # the sleeve: outside, inside at its edges only (a rim down to the stock)
    ys = [ya + (yb - ya) * i / STATIONS for i in range(STATIONS + 1)]
    grid = [arc(y, THICK * mm) for y in ys]

    def v_of(ring):                               # 0 at the lower edge .. 1 at the comb's middle, the same on both sides
        s = [0.0]
        for p, q in zip(ring, ring[1:]):
            s.append(s[-1] + (q - p).length)
        half = s[ARC // 2]
        return [min(d, s[-1] - d) / half if half else 0.0 for d in s]
    vs = [v_of(r) for r in grid]
    out = [[bm.verts.new(p) for p in r] for r in grid]
    for i in range(STATIONS):
        for j in range(ARC):
            face([out[i][j], out[i][j + 1], out[i + 1][j + 1], out[i + 1][j]], "side",
                 [(i / STATIONS, vs[i][j]), (i / STATIONS, vs[i][j + 1]), ((i + 1) / STATIONS, vs[i + 1][j + 1]),
                  ((i + 1) / STATIONS, vs[i + 1][j])])
    rim = [(i, 0) for i in range(STATIONS + 1)] + [(STATIONS, j) for j in range(1, ARC + 1)] \
        + [(i, ARC) for i in range(STATIONS - 1, -1, -1)] + [(0, j) for j in range(ARC - 1, 0, -1)]
    inner = [arc(y, -0.5 * mm) for y in ys]
    top = [bm.verts.new(grid[i][j]) for i, j in rim]
    low = [bm.verts.new(inner[i][j]) for i, j in rim]
    for k in range(len(rim)):
        m = (k + 1) % len(rim)
        face([top[k], top[m], low[m], low[k]], "side", [(0.02, 0.03)] * 4, False)

    # the foam roll along the comb: a half-round cushion, its ends drawn in
    half = max(p.x for p in grid[STATIONS // 2]) * 0.98
    steps = (0.0, 0.015, 0.045, 0.1, 0.35, 0.65, 0.9, 0.955, 0.985, 1.0)       # close at the rounded ends
    n, seg, rings = len(steps) - 1, 12, []
    r0, r1 = ya + 0.1 * (yb - ya), yb - 0.1 * (yb - ya)
    for i, t in enumerate(steps):
        y = r0 + (r1 - r0) * t
        e = min(t, 1 - t) * (r1 - r0) / mm                                 # mm from the nearer end
        k = math.sqrt(max(0.0, 1 - max(0.0, 1 - e / 12.0) ** 2)) if 0 < i < n else 0.0
        w, h, z = half * (0.9 + 0.1 * k), ROLL_H * mm * (0.72 + 0.28 * k), comb(y) - 2.0 * mm
        rings.append([Vector((w * math.copysign(abs(math.cos(a)) ** 0.7, math.cos(a)), y, z + h * math.sin(a) ** 0.8))
                      for a in (math.pi * s / seg for s in range(seg + 1))])
    rv = [[bm.verts.new(p) for p in r] for r in rings]
    for i in range(n):
        for s in range(seg):
            face([rv[i][s], rv[i][s + 1], rv[i + 1][s + 1], rv[i + 1][s]], "roll",
                 [(steps[i], s / seg), (steps[i], (s + 1) / seg), (steps[i + 1], (s + 1) / seg), (steps[i + 1], s / seg)])
    for r, flip in ((rings[0], True), (rings[-1], False)):
        cap = [bm.verts.new(p) for p in r]
        face(cap[::-1] if flip else cap, "roll", [(0.01, s / seg) for s in range(seg + 1)], False)

    # eyelets and the cord
    def spot(y, side, off, up=GAP + 9.0):
        """A point on the sleeve's `side` (+1 cheek), `up` mm over the belly, `off` mm out of it, and its outward normal."""
        a = edge_angle(y, up)
        p, q = (st.ring(y, THICK * mm, [a - 3, a + 3]))
        c, t = (p + q) / 2, (q - p).normalized()
        nrm = Vector((t.z, 0.0, -t.x))
        c = c + nrm * off * mm
        return Vector((side * c.x, c.y, c.z)), Vector((side * nrm.x, 0.0, nrm.z))

    def eyelet(y, side):
        c, nrm = spot(y, side, 0.0)
        u, w = Vector((0, 1, 0)), nrm.cross(Vector((0, 1, 0)))
        rings_ = []
        for r, lift in ((EYELET_R, -0.2), (EYELET_R * 0.9, 1.0), (EYELET_R * 0.55, 1.0), (EYELET_R * 0.5, 0.3)):
            rings_.append([bm.verts.new(c + (u * math.cos(math.tau * s / 10) + w * math.sin(math.tau * s / 10)) * r * mm
                                        + nrm * lift * mm) for s in range(10)])
        for a, b in zip(rings_, rings_[1:]):
            for s in range(10):
                q = [a[s], a[(s + 1) % 10], b[(s + 1) % 10], b[s]]
                face(q, "brass")
        face([bm.verts.new(v.co) for v in rings_[-1]], "dark", None, False)

    def tube(pts, r=CORD_R):
        prev, first = None, None
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            a = d.cross(Vector((0.13, 0.31, 0.94))).normalized()
            b = d.cross(a)
            ring = [bm.verts.new(p + (a * math.cos(math.tau * s / 6) + b * math.sin(math.tau * s / 6)) * r * mm)
                    for s in range(6)]
            if prev:
                for s in range(6):
                    t = (s + 1) % 6
                    face([prev[s], prev[t], ring[t], ring[s]], "cord", [(0, i / 8 % 1), (1, i / 8 % 1), (1, i / 8 % 1),
                                                                        (0, i / 8 % 1)])
            first, prev = first or ring, ring
        face(first[::-1], "cord", None, False)
        face(prev, "cord", None, False)

    def under(y_a, side_a, y_b, side_b):
        """The cord from an eyelet down over the sleeve's edge, across under the belly and up to the other side's."""
        (p, pn), (q, qn) = spot(y_a, side_a, 1.2), spot(y_b, side_b, 1.2)
        pts = [p - pn * 1.0 * mm]
        pts.append(p + pn * 1.2 * mm)
        for t in np.linspace(0.12, 0.88, 11):
            y = y_a + (y_b - y_a) * t
            a0 = edge_angle(y, GAP + 4.0)
            a = a0 + (-180 - 2 * a0) * (t - 0.12) / 0.76                # left side, under, to the right side
            near = (st.ring(y, (THICK + CORD_R + 0.3) * mm if t in (0.12, 0.88) else (CORD_R + 1.2) * mm, [a - 4, a, a + 4]))[1]
            pts.append(Vector((side_a * near.x, near.y, near.z)))
        pts += [q + qn * 1.2 * mm, q - qn * 1.0 * mm]
        tube(pts)

    ey = [ya + (yb - ya) * (0.13 + 0.74 * i / (EYELETS - 1)) for i in range(EYELETS)]
    for y in ey:
        for side in (1, -1):
            eyelet(y, side)
    for i in range(EYELETS):                       # down the cheek side slanting back, as on the photos
        under(ey[i], 1, ey[max(i - 1, 0)], -1)
    under(ey[-1], 1, ey[-1], -1)                   # the front pair, straight across
    # the knot and its two ends at the rear, on the cheek side
    c, nrm = spot(ey[0], 1, 2.5)
    k = c + Vector((0.0, -6.0 * mm, -3.0 * mm))
    tube([c, k])
    for a, b in ((Vector((0, -3, -2)), Vector((0, 3, 2))), (Vector((0, -2, 3)), Vector((0, 2, -3)))):
        tube([k + a * mm, k + nrm * 1.2 * mm, k + b * mm], 2.0)
    for dy, dz in ((-9.0, -27.0), (-2.0, -30.0)):
        tube([k, k + Vector((0.0008, dy * 0.4 * mm, dz * 0.35 * mm)), k + Vector((0.0003, dy * mm, dz * mm))])

    for v in bm.verts:
        v.co.z = -v.co.z
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new("CHEEKPAD_NYLON_" + gun)
    bm.to_mesh(me)
    bm.free()
    for o in new:
        bpy.data.objects.remove(o)
    ob = bpy.data.objects.new(me.name, me)
    bpy.context.collection.objects.link(ob)
    ob.matrix_world = world
    co = [(v.co.x, v.co.y, -v.co.z) for v in me.vertices]
    bounds = [[round(f(c[i] for c in co), 5) for i in range(3)] for f in (min, max)]
    cy = (ya + yb) / 2
    print("BUILT", gun, len(me.polygons), "tris")
    return ob, dict(bounds=bounds, gun_bounds=[[min(v[i] for v in st.verts) for i in range(3)],
                                              [max(v[i] for v in st.verts) for i in range(3)]],
                    fbx=path, node=node, tex=f"{GOM}/textures/weapons/firearms/{tex}.png", mm=mm, pad_node=me.name,
                    centre=[0.0, cy, st.middle(cy)])


def texture(path, size=256):
    """Cordura, webbing, Velcro and thread in the photo's tan-green."""
    rng = np.random.default_rng(2)
    v, u = np.mgrid[0:size, 0:size] / size
    img = np.zeros((size, size, 3))
    yy, xx = np.mgrid[0:size, 0:size]
    noise = rng.normal(0, 1, (size, size, 1))
    weave = np.where((xx + yy) % 2 == 0, 1.05, 0.9)[..., None]
    cloth = np.array([117, 105, 70]) * weave + noise * 3
    webbing = np.array([98, 88, 60]) * np.where((xx // 2 + yy) % 3 == 0, 0.74, 1.0)[..., None] + noise * 2

    def cell(name):
        u0, v0, u1, v1 = CELL[name]
        return (u >= u0) & (u < u1) & (v >= v0) & (v < v1), (u - u0) / (u1 - u0), (v - v0) / (v1 - v0)
    m, cu, cv = cell("side")
    img[m] = cloth[m]
    edge = np.minimum(np.minimum(cu, 1 - cu) / 0.065, cv / 0.10)                # the binding round the edges
    img[m & (edge < 1)] = webbing[m & (edge < 1)]
    img[m & (edge >= 0.86) & (edge < 1.05)] *= 0.62                            # its shadow and thread
    panel = (cu > 0.12) & (cu < 0.88) & (cv > 0.27) & (cv < 0.80)
    fuzz = np.array([158, 145, 100]) + rng.normal(0, 9, (size, size, 1))
    img[m & panel] = fuzz[m & panel]
    inset = np.minimum(np.minimum(cu - 0.12, 0.88 - cu) * 155, np.minimum(cv - 0.27, 0.80 - cv) * 100)     # about mm
    img[m & panel & (inset < 0.9)] *= 0.7
    dash = (xx // 3) % 2 == 0
    img[m & panel & (np.abs(inset - 3.5) < 0.45) & ((xx + yy) // 3 % 2 == 0)] *= 0.62                       # stitching
    img[m & panel & (np.abs(cv - 0.54) < 0.004) & dash] *= 0.62
    m, cu, cv = cell("roll")
    img[m] = cloth[m] * 1.04
    img[m & ((np.abs(cv - 0.1) < 0.02) | (np.abs(cv - 0.9) < 0.02) | (cu < 0.015) | (cu > 0.985))] *= 0.66  # its seams
    for name, colour in (("cord", (92, 88, 62)), ("brass", (150, 112, 62)), ("dark", (28, 26, 20)), ("lining", (80, 72, 50))):
        m, cu, cv = cell(name)
        img[m] = (np.array(colour) + noise * 3)[m]
    m, cu, cv = cell("cord")
    img[m & ((xx + yy) % 4 < 1)] *= 0.75
    im = bpy.data.images.new("NYLONREST", size, size)
    px = np.ones((size, size, 4), np.float32)
    px[..., :3] = np.clip(img, 0, 255) / 255
    im.pixels.foreach_set(px.ravel())
    im.filepath_raw, im.file_format = path, "PNG"
    im.save()


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    built = [build(g) for g in GUNS]
    bpy.ops.object.select_all(action="DESELECT")
    for o, _ in built:
        o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTien_NylonRests.fbx"),
                             use_selection=True, object_types={"MESH"})
    texture(os.path.join(MEDIA, "textures/weapons/GunsOfTien/NYLONREST.png"))
    with open(os.path.join(HERE, "nylon_rests.json"), "w") as fh:
        json.dump({g: d for g, (_, d) in zip(GUNS, built)}, fh, indent=1)
        fh.write("\n")


if __name__ == "__main__":
    main()
