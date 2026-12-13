"""Builds the Cartridge Holder models, one per bolt-action and lever-action rifle (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_round_holders.py

What it is (user, 2026-12-13: "I want the bolt action ones to be the same as shell holder but it's their calibre instead
on the side"): Guns of Marz's Shellholder (an elastic sleeve round the buttstock, rounds in loops on the cheek side) with
the rifle's own cartridges. References: references/cheekpad_strap/search/kalashnikov_stock_cheek_pad_buckle_strap/03, 04,
07 (a row of stitched elastic loops). GoM's side (the gun's left), count (5, also what each of these rifles loads) and colours.

- Sleeve: the stock's section measured by rays (as build_cheekpads.py) at stations along it, its convex hull (elastic
  spans the hollows) 1.4 mm out.
- Loops: one elastic band as a wave over the rounds, stitched down between them.
- Rounds: lathed from the cartridges' real dimensions (CIP / SAAMI, mm) at the gun's own scale, bullets down, standing on
  the stock's middle line.

Writes models_X/weapons/parts/GunsOfTien_RoundHolders.fbx (node ROUNDHOLDER_<GUN>, in the gun's own space: drawn at a
point at its origin, shared/GunsOfTien/StockAmmo.lua), textures/weapons/GunsOfTien/ROUNDHOLDERS.png and
scripts/round_holders.json (bounds for gen_scripts.py round_holders(), what render_cheekpads.py needs).

Coordinates as build_cheekpads.py: x to the gun's left, y forward, z up; mesh data is (x, y, -z).
"""

import json
import math
import os
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(os.path.dirname(HERE), "Contents/mods/GoMExtensionGunsOfTien/42/media")
GOM = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                           "3722134990/mods/GunsOfMarz/42.16/media"),
                        "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                        "42.16/media") if os.path.isdir(p)), None)

# cartridge -> [(mm from the head, diameter)] of the case, then the bullet's (diameter, overall length)
ROUNDS = {
    "762x51": ([(0, 11.2), (0.4, 12.0), (1.4, 12.0), (1.4, 10.4), (3.2, 10.4), (4.2, 11.94), (39.6, 11.5), (43.6, 8.7),
                (51.2, 8.7)], 7.82, 69.9),
    "3006": ([(0, 11.2), (0.4, 12.0), (1.4, 12.0), (1.4, 10.4), (3.2, 10.4), (4.2, 11.96), (49.5, 11.2), (53.6, 8.63),
              (63.3, 8.63)], 7.82, 84.8),
    "762x54": ([(0, 13.6), (0.4, 14.48), (1.6, 14.48), (1.6, 12.2), (3.5, 12.37), (39.3, 11.6), (45.0, 8.53), (53.7, 8.53)], 7.92,
               77.2),
    "223": ([(0, 8.8), (0.4, 9.6), (1.1, 9.6), (1.1, 8.4), (2.9, 8.4), (3.6, 9.58), (36.5, 9.0), (39.6, 6.43),
             (44.7, 6.43)], 5.7, 57.4),
    "3030": ([(0, 12.0), (0.4, 12.85), (1.6, 12.85), (1.6, 10.6), (3.5, 10.72), (36.5, 10.2), (40.7, 8.38), (51.8, 8.38)],
             7.82, 64.8),
    "4570": ([(0, 14.6), (0.4, 15.44), (1.8, 15.44), (1.8, 12.7), (3.5, 12.83), (30.0, 12.5), (53.5, 12.2)], 11.63, 64.8),
    "357": ([(0, 10.4), (0.4, 11.18), (1.5, 11.18), (1.5, 9.5), (3.0, 9.63), (20.0, 9.63), (32.8, 9.63)], 9.07, 40.4),
}
FLAT = {"3030", "4570", "357"}                # flat-nosed bullets: a tube magazine's rounds stand nose to primer
# gun -> file, body node, real length (mm), cartridge, rounds, the sleeve's rear and front (mm ahead of the butt's rear)
GUNS = {
    "M24": ("M24", "M24_BODY", 1092, "762x51", 5, 72, 170),
    "REMINGTON_700": ("REMINGTON_700", "REMINGTON_700_BODY", 1060, "762x51", 5, 45, 143),
    "MODEL_70": ("MODEL_70", "Model_70_Body", 1130, "223", 5, 45, 130),
    "M1903": ("M1903", "M1903_BODY", 1098, "3006", 5, 45, 143),
    "MOSIN": ("MOSIN", "MOSIN_BODY", 1232, "762x54", 5, 45, 143),
    "W1894": ("W1894", "W1894_BODY", 960, "3030", 5, 45, 143),
    "M1895": ("M1895", "M1895_BODY", 1000, "4570", 5, 45, 143),
    "W1873": ("W1873", "W1873_BODY", 1110, "357", 5, 55, 141),
    # not the 1873 Short Carbine (user, 2026-12-13: "carbine gets no pads and no slots")
}
OUT_MM, BAND_MM, GAP_MM = 1.4, 1.2, 2.6       # the sleeve's and the loops' thickness, the stitching between two rounds
ANGLES = [i * 10 for i in range(36)]
# texture cells, u0, v0, u1, v1 (the atlas is drawn by texture())
CELL = {"sleeve": (0.0, 0.5, 1.0, 1.0), "band": (0.0, 0.25, 1.0, 0.5), "brass": (0.0, 0.125, 1.0, 0.25),
        "copper": (0.0, 0.0, 0.5, 0.125), "head": (0.5, 0.0, 1.0, 0.125)}


def hull(pts):
    pts = sorted(set(pts))

    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


class Stock:
    def __init__(self, body):
        self.verts = [Vector((v.co.x, v.co.y, -v.co.z)) for v in body.data.vertices]
        self.bvh = BVHTree.FromPolygons(self.verts, [tuple(p.vertices) for p in body.data.polygons])
        self.rear, self.front = min(v.y for v in self.verts), max(v.y for v in self.verts)

    def hit(self, o, d):
        return self.bvh.ray_cast(Vector(o), Vector(d), 1.0)[0]

    def middle(self, y):
        return (self.hit((0.001, y, 0.5), (0, 0, -1)).z + self.hit((0.001, y, -0.5), (0, 0, 1)).z) / 2

    def ring(self, y, out, angles=ANGLES):
        """The sleeve's section at y: the stock's convex hull, `out` outward, at `angles` round the middle (0 = the left,
        90 = the comb), rising; build_nylon_rest.py passes an open run of them."""
        zc = self.middle(y)
        raw = []
        for a in range(0, 360, 2):
            t = math.radians(a)
            d = Vector((math.cos(t), 0.0, math.sin(t)))
            # from outside (the AR stocks have their buffer tube inside), but the belly from the middle (sling
            # swivels hang under the belly)
            p = self.hit(Vector((0.0, y, zc)) + d * 0.5, -d) if abs(a - 270) > 35 else self.hit((0.0, y, zc), d)
            raw.append((round(p.x, 6), round(p.z - zc, 6)))
        h = hull(raw)
        edges = []
        for (x0, z0), (x1, z1) in zip(h, h[1:] + h[:1]):
            n = Vector((z1 - z0, 0.0, x0 - x1)).normalized()
            edges.append((n.x, n.z, n.x * x0 + n.z * z0 + out))
        rad = []
        for a in angles:                          # the offset hull as the nearest of its edge planes along each ray
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            rad.append(min(d / (nx * c + nz * s) for nx, nz, d in edges if nx * c + nz * s > 1e-6))
        if out > 0:                               # a stock corner between two rays: the chord moves out past it
            k, push = len(angles), [1.0] * len(angles)
            for x, z in h:
                a = math.degrees(math.atan2(z, x))
                for i in range(k if angles[-1] - angles[0] + angles[1] - angles[0] > 359.9 else k - 1):
                    j = (i + 1) % k
                    step, f = (angles[j] - angles[i]) % 360, (a - angles[i]) % 360
                    if f <= step:
                        f, step = math.radians(f), math.radians(step)
                        chord = rad[i] * rad[j] * math.sin(step) / (rad[i] * math.sin(f) + rad[j] * math.sin(step - f))
                        need = (math.hypot(x, z) + 0.7 * out) / chord
                        push[i], push[j] = max(push[i], need), max(push[j], need)
                        break
            rad = [r * f for r, f in zip(rad, push)]
        return [Vector((r * math.cos(math.radians(a)), y, zc + r * math.sin(math.radians(a)))) for a, r in zip(angles, rad)]


def build(gun):
    path, node, real, cal, count, y0, y1 = GUNS[gun]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=f"{GOM}/models_X/weapons/firearms/{path}.fbx")
    new = list(set(bpy.data.objects) - before)
    body = next(o for o in new if o.name.split(".")[0] == node)
    st, world = Stock(body), body.matrix_world.copy()
    mm = (st.front - st.rear) / real
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")

    def face(vs, cell, uvs, smooth=True):
        try:
            f = bm.faces.new(vs)
        except ValueError:
            return
        u0, v0, u1, v1 = CELL[cell]
        for loop, (u, v) in zip(f.loops, uvs):
            loop[uv].uv = (u0 + (u1 - u0) * (0.01 + 0.98 * u), v0 + (v1 - v0) * (0.04 + 0.92 * v))
        f.smooth = smooth

    # the sleeve: rings along the stock, closed at both ends by a rim down to the wood
    ya, yb, n = st.rear + y0 * mm, st.rear + y1 * mm, 7
    rings = []
    for i in range(n + 1):
        y = ya + (yb - ya) * i / n
        rings.append([bm.verts.new(p) for p in st.ring(y, OUT_MM * mm)])
    k = len(ANGLES)
    for i in range(n):
        for j in range(k):
            a, b = rings[i], rings[i + 1]
            face([a[j], a[(j + 1) % k], b[(j + 1) % k], b[j]], "sleeve",
                 [(i / n, j / k), (i / n, (j + 1) / k), ((i + 1) / n, (j + 1) / k), ((i + 1) / n, j / k)])
    for i, y in ((0, ya), (n, yb)):
        inner = [bm.verts.new(p) for p in st.ring(y, -0.6 * mm)]
        rim = [bm.verts.new(v.co) for v in rings[i]]
        for j in range(k):
            q = [inner[j], inner[(j + 1) % k], rim[(j + 1) % k], rim[j]]
            face(q if i == 0 else q[::-1], "sleeve", [(0.0, 0.0), (0.0, 0.02), (0.01, 0.02), (0.01, 0.0)], False)

    def side(y, z):                               # the sleeve's left face
        ring = st.ring(y, OUT_MM * mm)
        pts = [p for p in ring if p.x > 0]
        pts.sort(key=lambda p: p.z)
        for p, q in zip(pts, pts[1:]):
            if p.z <= z <= q.z:
                return p.x + (q.x - p.x) * (z - p.z) / max(q.z - p.z, 1e-9)
        return max(p.x for p in pts)

    case, bullet, length = ROUNDS[cal]
    r = max(d for _, d in case[3:]) / 2
    pitch = 2 * r + 2 * BAND_MM + GAP_MM * 0.6
    cy = (ya + yb) / 2
    ys = [cy + (i - (count - 1) / 2) * pitch * mm for i in range(count)]
    mid = [st.middle(y) for y in ys]
    slope = (mid[-1] - mid[0]) / (ys[-1] - ys[0])
    centre = [(mid[0] + mid[-1]) / 2 + slope * (y - cy) for y in ys]          # one straight line along the middle
    xs = max(side(y, z) for y, z in zip(ys, centre))                          # the rounds stand in one plane

    # the rounds, heads up
    prof = [(h, d / 2, "brass") for h, d in case] + [(case[-1][0], bullet / 2, "copper")]
    ogive = length - case[-1][0]
    prof += [(case[-1][0] + ogive * t, bullet / 2 * w, "copper") for t, w in
             (((0.2, 1.0), (0.5, 0.94), (0.8, 0.8), (1.0, 0.62)) if cal in FLAT else
              ((0.2, 1.0), (0.5, 0.82), (0.8, 0.45), (1.0, 0.1)))]
    seg = 10
    for y, zc in zip(ys, centre):
        x = xs + (r + 0.2) * mm
        top = zc + length / 2 * mm
        loops = [[bm.verts.new((x + rad * mm * math.cos(math.tau * s / seg), y + rad * mm * math.sin(math.tau * s / seg),
                                top - h * mm)) for s in range(seg)] for h, rad, _ in prof]
        face(loops[0], "head", [(0.5 + 0.48 * math.cos(math.tau * s / seg), 0.5 + 0.48 * math.sin(math.tau * s / seg))
                                for s in range(seg)], False)
        for a, b, (h0, _, _), (h1, _, kind) in zip(loops, loops[1:], prof, prof[1:]):
            for s in range(seg):
                t = (s + 1) % seg
                face([a[s], b[s], b[t], a[t]], kind, [(s / seg, h0 / length), (s / seg, h1 / length),
                                                      ((s + 1) / seg, h1 / length), ((s + 1) / seg, h0 / length)])
        face(loops[-1][::-1], "copper", [(0.5, 0.9)] * seg, False)

    # the loops: a band over the rounds' middle, down on the sleeve between them
    ro, half = r + 0.2 + BAND_MM, 13.0 if length > 60 else 11.0 if length > 50 else 8.0
    wave = []                                     # (y, height off the sleeve), one outline for the whole row
    for i, y in enumerate(ys):
        wave.append((y - pitch / 2 * mm, 0.6 * mm))
        for a in range(150, 29, -20):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            wave.append((y + ro * c * mm, (r + 0.2 + ro * s) * mm))
    wave.append((ys[-1] + pitch / 2 * mm, 0.6 * mm))
    wave = [(wave[0][0] - 3.0 * mm, 0.6 * mm)] + wave + [(wave[-1][0] + 3.0 * mm, 0.6 * mm)]
    shift = 2.0                                   # mm toward the head: over the case, clear of the shoulder
    rows = []
    for dz in (half, -half):
        rows.append([bm.verts.new((xs + h, y, (mid[0] + mid[-1]) / 2 + slope * (y - cy) + (dz + shift) * mm))
                     for y, h in wave])
    m = len(wave)
    for i in range(m - 1):
        face([rows[1][i], rows[1][i + 1], rows[0][i + 1], rows[0][i]], "band",
             [(i / (m - 1), 0.0), ((i + 1) / (m - 1), 0.0), ((i + 1) / (m - 1), 1.0), (i / (m - 1), 1.0)])
    for row, flip in ((rows[0], False), (rows[1], True)):                   # the band's edges, down to the sleeve
        top = [bm.verts.new(v.co) for v in row]
        inn = [bm.verts.new((max(v.co.x - BAND_MM * mm, xs - 1.5 * mm), v.co.y, v.co.z)) for v in row]
        for i in range(m - 1):
            q = [top[i], top[i + 1], inn[i + 1], inn[i]]
            face(q[::-1] if flip else q, "band", [(0.0, 0.0), (0.02, 0.0), (0.02, 0.05), (0.0, 0.05)], False)
    for i, flip in ((0, False), (m - 1, True)):                             # its two ends
        a, b = rows[0][i].co, rows[1][i].co
        q = [bm.verts.new(p) for p in (a, b, Vector((xs - 1.5 * mm, b.y, b.z)), Vector((xs - 1.5 * mm, a.y, a.z)))]
        face(q[::-1] if flip else q, "band", [(0.0, 0.0)] * 4, False)

    for v in bm.verts:
        v.co.z = -v.co.z
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new("ROUNDHOLDER_" + gun)
    bm.to_mesh(me)
    bm.free()
    for o in new:
        bpy.data.objects.remove(o)
    ob = bpy.data.objects.new(me.name, me)
    bpy.context.collection.objects.link(ob)
    ob.matrix_world = world
    co = [(v.co.x, v.co.y, -v.co.z) for v in me.vertices]
    bounds = [[round(f(c[i] for c in co), 5) for i in range(3)] for f in (min, max)]
    print("BUILT %s: %d x %s, %d tris, sleeve %d mm, row %.0f mm" % (gun, count, cal, len(me.polygons), y1 - y0,
                                                                    pitch * count))
    assert pitch * count + 6.0 <= y1 - y0, "the row is longer than the sleeve"
    return ob, dict(bounds=bounds, gun_bounds=[[min(v[i] for v in st.verts) for i in range(3)],
                                              [max(v[i] for v in st.verts) for i in range(3)]],
                    fbx=f"{GOM}/models_X/weapons/firearms/{path}.fbx", node=node, mm=mm, pad_node=me.name,
                    tex=next(p for p in (f"{GOM}/textures/weapons/firearms/{d}/{gun}.png" for d in ("bolt_rifles", "lever_rifles"))
                             if os.path.isfile(p)), centre=[0.0, cy, st.middle(cy)])


def texture(path, size=128):
    """The atlas: GoM's Shellholder elastic (its dark greys, ribbed), brass, copper, the case head with its primer."""
    rng = np.random.default_rng(1)
    v, u = np.mgrid[0:size, 0:size] / size
    img = np.zeros((size, size, 3))

    def cell(name):
        u0, v0, u1, v1 = CELL[name]
        m = (u >= u0) & (u < u1) & (v >= v0) & (v < v1)
        return m, (u - u0) / (u1 - u0), (v - v0) / (v1 - v0)
    noise = rng.normal(0, 1, (size, size, 1))
    m, cu, cv = cell("sleeve")
    rib = np.where((np.arange(size) % 4 < 2)[None, :, None], 1.0, 0.88)
    img[m] = ((np.array([74, 70, 68]) * rib + noise * 2.5))[m]
    img[m & ((cu < 0.07) | (cu > 0.93))] *= 0.62                              # the hems
    m, cu, cv = cell("band")
    img[m] = (np.array([92, 87, 84]) * np.where((np.arange(size) % 4 < 2)[:, None, None], 1.0, 0.86) + noise * 2.5)[m]
    img[m & ((cv < 0.12) | (cv > 0.88))] *= 0.7
    m, cu, cv = cell("brass")
    img[m] = (np.array([196, 152, 72]) + noise * 3)[m]
    img[m & (cv < 0.06)] *= 0.8
    m, cu, cv = cell("copper")
    img[m] = (np.array([176, 100, 62]) + noise * 3)[m]
    m, cu, cv = cell("head")
    rr = np.hypot(cu - 0.5, cv - 0.5)
    img[m] = (np.array([188, 146, 70]) + noise * 2)[m]
    img[m & (rr < 0.2)] = (172, 160, 140)
    img[m & (rr >= 0.2) & (rr < 0.26)] *= 0.55
    im = bpy.data.images.new("ROUNDHOLDER", size, size)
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
    bpy.ops.export_scene.fbx(filepath=os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTien_RoundHolders.fbx"), use_selection=True,
                             object_types={"MESH"})
    texture(os.path.join(MEDIA, "textures/weapons/GunsOfTien/ROUNDHOLDERS.png"))
    with open(os.path.join(HERE, "round_holders.json"), "w") as fh:
        json.dump({g: d for g, (_, d) in zip(GUNS, built)}, fh, indent=1)
        fh.write("\n")


if __name__ == "__main__":
    main()
