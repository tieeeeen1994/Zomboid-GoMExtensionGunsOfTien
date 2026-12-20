"""Drum magazines added to guns that had none (2026-12-02; the drum audit of that day, built for every gun the
user picked: "All identified"). Imported by the gun builders (Blender 5.2), never run alone.

Two kinds, both modelled in a magazine-local frame in millimetres (origin at the feed lips' top centre, x across,
y toward the muzzle, z up; the magazine's axis runs straight down -z) and mapped into a gun's frame by a matrix:
    cmag    Beta's C-Mag (1987): two drums either side of a straight feed clip, joined under it by the housing's
            bridge; 12-sided drums with sunken end panels and a hub, as GoM's own STANAG C-Mag is drawn
            (`556x45Magazine100_CMAG`, rendered 2026-12-02 for this). The 5.56 housing is the same on every gun,
            the 9mm one thinner (Beta's MP5 version: 284 x 120 x 44 mm); only the feed clip differs.
    single  one round drum under a feed tower (Magpul's D-50 GL9, ProMag's Glock 21 drum, HK's 7.62 drum).
Every drum faces front and back, its axis along the barrel (the user's rule: "every drum in this mod faces front and
back"; Commons "Beta C Mag 001/002.jpg", Melbr00ks, CC BY-SA 3.0, show the C-Mag's faces to the front and back).

A gun builder calls `build(spec, xf, name, Builder)` with its own `kit.Builder` (so its materials and export apply)
and a matrix from the local frame to the Builder's frame (game mm at the mod's K: x across, y forward, z up):
`raked(rake, shift)` for a magazine hung from a gun's `magazine` point with a built-in rake (the Vectors), or
`fit_to(ref, ...)` for a pistol whose magazines are modelled in the pistol's own space (GoM's Glock 17, our
Glock 21: no magazine point, drawn at the gun's origin, upside down, data z = toward the lips). `paint(maps, spec,
xf, col, mats)` paints in the drum's own frame (the bake maps give Builder mm).
"""

import math

import numpy as np
from mathutils import Matrix, Vector

# spec fields (mm): kind, r (drum radius), h (half the drum's depth along the barrel), tw / td (half the feed
# clip's width / depth), drop (feed lips down to the drums' top), cal (the top round), mat (the gun's material for
# black magazine polymer, default "magpoly"), plus per kind:
#   cmag: gap (feed clip to each drum), bridge (the housing under the clip: its depth below the drums' centre)
#   single: neck (how far the tower runs into the drum), lever (a winding knob on the front face)
CMAG_556 = dict(kind="cmag", r=52.0, h=40.0, gap=3.0, cal="556", rounds=100)
CMAG_9 = dict(kind="cmag", r=57.0, h=22.0, gap=3.0, cal="9", rounds=100)
D50_GL9 = dict(kind="single", r=50.0, h=23.0, neck=14.0, lever=True, cal="9", rounds=50)
PROMAG_G21 = dict(kind="single", r=54.0, h=26.0, neck=16.0, lever=False, cal="45", rounds=40)
HK_DRUM = dict(kind="single", r=64.25, h=45.0, neck=20.0, lever=True, cal="308", rounds=50)

ROUND = {  # (case length, case radius, bullet length, bullet radius at the case mouth)
    "9": (19.0, 4.9, 10.0, 4.5), "45": (22.8, 6.0, 9.2, 5.6), "556": (44.7, 4.8, 12.0, 2.85),
    "308": (51.2, 6.0, 20.0, 3.9), "50": (32.6, 6.9, 8.3, 6.3), "57": (28.9, 3.97, 11.6, 2.85),
}


def spec(base, **kw):
    s = dict(base)
    s.update(kw)
    return s


# ==================================================================================================
# Frames
# ==================================================================================================

def raked(rake, shift=0.0):
    """Local -> Builder for a magazine hung from its feed lips with the base swept toward the butt by `rake`
    radians (build_vector.py's mag_axis / sweep: across-the-magazine is (0, cos a, -sin a)), the body moved
    `shift` mm toward the butt."""
    return Matrix.Rotation(-rake, 4, 'X') @ Matrix.Translation((0.0, -shift, 0.0))


def fit_to(ref, k_ref, k, up_game=(0.0, 0.0, -1.0), fwd_game=(0.0, 1.0, 0.0)):
    """Local -> Builder for a magazine modelled where `ref` (an imported magazine mesh, FBX data = game units with
    z negated) sits: its long axis (PCA) pointed at the feed lips (`up_game`, game space; GoM's pistols are upside
    down, so -z), forward along `fwd_game` made square to it, the origin level with its top, in the middle of its top
    30 mm (lips cut level on a raked body put any thinner slice's middle on a corner), the scale from real mm at
    `k_ref` game units per mm (the ref's gun) to the Builder's mm at `k`. The ref must be clearly longer than deep
    (the HK417's squat 10 gave PCA its depth as the long axis).
    Returns (matrix, dims): dims = the ref's half width and half depth (mm) over its top 30 mm."""
    co = np.array([v.co[:] for v in ref.data.vertices]) * np.array([1.0, 1.0, -1.0]) / k_ref     # real mm, game
    c = co.mean(axis=0)
    _, _, vt = np.linalg.svd(co - c)
    a = vt[0] / np.linalg.norm(vt[0])
    if a @ np.array(up_game) < 0:
        a = -a
    f = np.array(fwd_game, float)
    f = f - (f @ a) * a
    f /= np.linalg.norm(f)
    x = np.cross(f, a)
    s = co @ a
    near = co[s > s.max() - 30.0]                           # the top 30 mm: its middle across and fore-and-aft
    px, pf = near @ x, near @ f
    top = x * (px.max() + px.min()) / 2.0 + f * (pf.max() + pf.min()) / 2.0 + a * s.max()
    dims = (float(np.ptp(px)) / 2.0, float(np.ptp(pf)) / 2.0)
    sc = k_ref / k
    m = Matrix.Identity(4)
    for i in range(3):
        m[i][0], m[i][1], m[i][2] = x[i] * sc, f[i] * sc, a[i] * sc
        m[i][3] = top[i] * sc
    return m, dims


# ==================================================================================================
# Geometry
# ==================================================================================================

def _top_round(b, s, xf, mat_case="brass", mat_bullet="copper"):
    cl, cr, bl, br = ROUND[s["cal"]]
    cz = -cr - 0.6
    y0 = -cl * 0.55
    b.lathe("y", (0, 0, cz), [(y0, 0), (y0, cr), (y0 + cl - 0.5, cr), (y0 + cl, br)], seg=8, mat=mat_case, xf=xf)
    b.lathe("y", (0, 0, cz), [(y0 + cl, br), (y0 + cl + bl * 0.55, br * 0.9), (y0 + cl + bl * 0.9, br * 0.45),
                              (y0 + cl + bl, 0)], seg=8, mat=mat_bullet, xf=xf)


def _tower(b, s, xf, bottom):
    tw, td = s["tw"], s["td"]
    b.box(-tw, tw, -td, td, bottom, -4.0, mat=s.get("mat", "magpoly"), bevel=1.0, xf=xf)
    b.box(-tw + 2.0, tw - 2.0, -td + 2.0, td - 2.0, -4.5, 0.0, mat="metal", bevel=0.6, xf=xf)   # the feed lips


def _drum(b, xf, cx, cz, r, h, seg, panel=True, mat="magpoly"):
    """A drum on the y axis at (cx, cz): chamfered rim, sunken end panels and a hub on each face."""
    c = (cx, 0.0, cz)
    if panel:
        prof = [(-h + 2.0, 0.0), (-h + 2.0, r - 9.0), (-h, r - 7.0), (-h, r - 2.5), (-h + 2.5, r),
                (h - 2.5, r), (h, r - 2.5), (h, r - 7.0), (h - 2.0, r - 9.0), (h - 2.0, 0.0)]
    else:
        prof = [(-h, 0.0), (-h, r - 3.0), (-h + 3.0, r), (h - 3.0, r), (h, r - 3.0), (h, 0.0)]
    b.lathe("y", c, prof, seg=seg, mat=mat, xf=xf, phase=0.5)
    for sgn in (-1, 1):
        b.lathe("y", c, [(sgn * (h - 2.5), 0.0), (sgn * (h - 2.5), 9.0), (sgn * (h - 0.5), 8.0),
                         (sgn * (h - 0.5), 0.0)], seg=12, mat=mat, xf=xf)


def build(s, xf, name, Builder):
    """The drum magazine `s` as one object named `name`, through the gun's Builder and its Builder -> FBX step."""
    b = Builder()
    r, h, drop = s["r"], s["h"], s["drop"]
    m = s.get("mat", "magpoly")
    cz = -(drop + r)
    if s["kind"] == "cmag":
        cx = s["tw"] + s["gap"] + r
        _tower(b, s, xf, cz - r * 0.35)
        for sgn in (-1, 1):
            _drum(b, xf, sgn * cx, cz, r, h, 12, mat=m)
        # the housing's bridge under the clip: joins the drums' inner sides below their centres
        b.box(-cx + r * 0.5, cx - r * 0.5, -h + 3.0, h - 3.0, cz - r * 0.62, cz + r * 0.1, mat=m,
              bevel=1.5, xf=xf)
        b.box(-s["tw"] - 2.0, s["tw"] + 2.0, -h - 1.0, h + 1.0, cz - r * 0.66, cz - r * 0.45, mat="metal",
              bevel=0.8, xf=xf)                                         # the clip's latch plate on the bridge
    else:
        _tower(b, s, xf, cz + r - s["neck"])
        _drum(b, xf, 0.0, cz, r, h, 32, panel=False, mat=m)
        b.box(-s["tw"] - 3.0, s["tw"] + 3.0, -s["td"] - 2.0, s["td"] + 2.0, cz + r - 10.0, cz + r + 4.0,
              mat=m, bevel=2.0, xf=xf)                          # the neck's collar on the drum
        if s.get("lever"):
            b.lathe("y", (0.0, 0.0, cz), [(h - 0.5, 0.0), (h - 0.5, 10.0), (h + 5.0, 10.0), (h + 5.0, 0.0)],
                    seg=14, mat=m, xf=xf)
            b.box(-15.0, 15.0, h + 5.0, h + 9.0, cz - 3.5, cz + 3.5, mat=m, bevel=1.0, xf=xf)
        b.box(-r * 0.4, r * 0.4, -h + 5.0, h - 5.0, cz - r - 3.0, cz - r + 6.0, mat=m, bevel=1.5, xf=xf)
    _top_round(b, s, xf)
    return b.to_object(name)


GOM_BLACK = (60, 59, 58)           # GoM's C-Mag / M92FS drum textures' median (2026-12-02); the guns' "magpoly" is ~34

# ==================================================================================================
# Painting: Builder mm (the bake maps' pos, game z) back to the drum's frame
# ==================================================================================================

def local(maps, xf):
    inv = np.array(xf.inverted())
    p = maps["pos"]
    q = p @ inv[:3, :3].T + inv[:3, 3]
    n = maps["nrm"] @ np.array(xf.to_3x3().inverted().transposed()).T
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6)
    return q, n


def paint(maps, s, xf, col, kit):
    """Seams and hub rings, in place on `col` (base colours set); `kit` = build_mp7 (its MATS). No capacity
    numbers: GoM's C-Mag has none, and they blur to smudges on a 128 texture (tried 2026-12-02)."""
    mats = kit.MATS
    q, n = local(maps, xf)
    x, y, z = q[..., 0], q[..., 1], q[..., 2]
    mp = maps["mat"] == mats.index(s.get("mat", "magpoly"))
    col[mp] = GOM_BLACK                                            # GoM's black magazine polymer, whatever the gun's
    r, h = s["r"], s["h"]
    cz = -(s["drop"] + r)
    centres = ([-1.0, 1.0] if s["kind"] == "cmag" else [0.0])
    cx0 = (s["tw"] + s["gap"] + r) if s["kind"] == "cmag" else 0.0
    for sgn in centres:
        cx = sgn * cx0
        rr = np.hypot(x - cx, z - cz)
        rim = mp & (np.abs(n[..., 1]) < 0.4) & (rr > r - 4.0) & (np.abs(y) < h)
        col[rim & (np.abs(y) < 0.7)] *= 0.55                       # the two shells' seam round the rim
        face = mp & (np.abs(n[..., 1]) > 0.7) & (rr < r - 6.0)
        col[face & (np.abs(rr - 13.0) < 0.9)] *= 0.6               # the hub's ring
        col[face & (np.abs(rr - (r - 12.0)) < 0.9)] *= 0.7        # the panel's edge
    col[mp & (np.abs(n[..., 1]) > 0.7) & (z > cz + r) & (np.abs(x) < s["tw"] + 0.5)] *= 0.85   # the clip's sides


# ==================================================================================================
# For a gun builder without a Builder pipeline of its own (build_hk417.py): bake, paint and save one drum
# ==================================================================================================

COLOURS = {"magpoly": (34, 34, 36), "metal": (54, 55, 58), "dark": (26, 26, 27), "brass": (150, 118, 62),
           "copper": (140, 82, 52)}


def cycles_scene(bpy):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.seed = 0
    sc.cycles.use_denoising = False
    sc.render.bake.margin = 0
    sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0, 0, 0)


def texture_one(ob, s, xf, kit, path, size=128):
    """Unwrap, bake and paint `ob` alone into a `size` PNG at `path`: base colours, drums.paint, then the light
    occlusion and edge wear the gun builders' `common` gives (without their grain)."""
    kit.unwrap([ob], 0.012)
    bake = size * 4
    maps = kit.bake_maps(ob, [ob], bake)
    mat = maps["mat"]
    col = np.zeros(maps["pos"].shape, np.float32)
    for i, name in enumerate(kit.MATS):
        col[mat == i] = COLOURS.get(name, (40, 40, 42))
    paint(maps, s, xf, col, kit)
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    col *= ((0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1)))[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    col += (e * np.clip((ao_s - 0.55) / 0.4, 0, 1) * 40.0)[..., None]
    col = kit.dilate(np.clip(col, 0, 255), maps["cover"], 4 * (bake // size))
    kit.save_png(col, size, path)
