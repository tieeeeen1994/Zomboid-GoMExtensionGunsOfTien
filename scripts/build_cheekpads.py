"""Builds the Leather Cheek Pad models, one per gun (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_cheekpads.py [-- GUN ...]

What it is (docs/cheekpad_coverage.md, TODO.md "Cheek pads"): the lace-on leather pad of the US M1C / M1D Garand,
the best documented one (no source shows a pad issued with the Soviet 91/30 PU: searched 2026-12-11). References in
references/mosin_cheekpad/search/: m1d_garand_leather_cheek_pad/01 (the left side on a Garand: the outline read here),
/05 and m1c_cheek_pad_lacing_right_side_stock/03 (the flat pattern), /04 (the same pad laced on a sporter stock),
m1d_garand_leather_cheek_pad/04 (3/4 from above, pad off the gun: the laces bridge an open gap).

How it is made (the flat pattern, m1d/05): ONE piece of leather. Its cheek half carries the molded panel and, along its
lower edge, a curved row of brass grommets; it folds over the comb, the other half (the wing) runs down the right side,
under the stock and back up the cheek side, where its edge carries the second grommet row. A leather thong laced
between the two rows pulls the pad tight round the stock: between them is an open gap where the wood shows and only
the laces cross (user, 2026-12-11, rejecting the first build, which closed the sleeve and painted the laces: "the
bottom part ... are shoe laces. it's what keeps the pad together and tight around the stock").

Geometry, per gun (GUNS):
- The stock is measured from the gun's own mesh by rays (BVH): comb and belly lines from above and below, the butt
  plate's rear, the butt's height, and per station along the stock its section, cast from the section's middle every
  degree. Works for any stock shape (flat-sided low-poly, round, tapered).
- Leather: per station, the arc of the section from the cheek half's lower edge (UPPER, over the comb, down the right
  side, under the belly) to the wing's edge (LOWER) on the cheek side, sampled evenly; outer surface 3 mm out along the
  surface normal, inner 0.15 mm out, closed with rims (a solid sheet with clean edges, no daylight against the wood).
  Ahead of the lacing the leather's front-lower edge (CUT) bares the wrist's underside on both sides; the wing's front
  edge runs diagonally across the belly between the two (WING_FROM .. WING_FULL).
- The molded panel: rings of the outline offset along each vertex's bisector (a rounded edge, then a low dome), its
  base laid on the leather's surface by rays from the cheek side.
- Grommets: brass rings (6.5 mm across, 3 mm hole) in both rows, set into the leather's surface.
- Laces: flat thongs 3 mm wide, zig-zag between the rows across the gap, a little off the wood.
All shapes are read in photo 01's px (back from the butt plate, down from the comb) and laid on the gun's comb line,
scaled by butt height (photo 01's butt is 533 px; no maker gives the pad's size, searched 2026-12-11); a gun whose
stock is short for it gets `k` < 1 along the stock. Guesses, named: panel 10 mm proud, leather 3 mm, thong 3 x 1 mm,
grommets 6.5 mm (USGI brass eyelets of the size the photos show against the 3 mm thong).

Coordinates: game units, x to the gun's left (GoM's bolt handles are at -x: the right), y forward, z up. Mesh data is
(game x, game y, -game z) under GoM's node transform (rotation 90 X, scale 0.01); each pad's node copies its gun
body's transform, so the part drawn at a point at the gun's origin lands on the stock.

Writes media/models_X/weapons/parts/GunsOfTien_CheekPads.fbx (node CHEEKPAD_LEATHER_<GUN>), one shared texture
media/textures/weapons/GunsOfTien/CHEEKPAD_LEATHER.png (UVs are in photo 01's px, the same on every gun: left half
the cheek side with its stitching, right half the rest, a strip at the bottom for brass and thong) and
scripts/cheekpad_bounds.json (per gun: bounds, for gen_scripts.py cheekpads()' floor point, and what
render_cheekpads.py needs).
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

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
P93 = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
OUT = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTien_CheekPads.fbx")
TEX_DIR = os.path.join(MEDIA, "textures/weapons/GunsOfTien")
BOUNDS = os.path.join(HERE, "cheekpad_bounds.json")
GOM = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                           "3722134990/mods/GunsOfMarz/42.16/media"),
                        "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                        "42.16/media") if os.path.isdir(p)), None)

# ---- photo 01 (m1d_garand_leather_cheek_pad/01.jpg, 1200 x 800), read on a 50 px grid -------------------------
PHOTO = dict(butt_rear=1135, comb=205, butt_h=533)
REAR, FRONT = 845, 120                       # the leather's rear and front edges (px)
# the cheek half's lower edge (px, py), front to rear: the front-lower edge, then just under the grommet row
UPPER = [(120, 430), (180, 455), (260, 478), (340, 510), (375, 522), (455, 567), (525, 600), (605, 602), (680, 587),
         (765, 562), (820, 470), (845, 440)]
# the wing's edge on the cheek side, rear part only: just under the belly corner (py below the comb line, scaled to
# the gun's butt below); ahead of WING_FROM the wing is cut away like the cheek half (CUT), fully there from WING_FULL
LOWER_ABOVE_BELLY = 22                       # px above the belly line
# photo 01's stock bottom line (px, py), read on the grid (partly behind the sling: its run from the wrist to the toe)
BELLY_PX = [(120, 505), (250, 525), (400, 585), (600, 650), (845, 705), (1135, 745)]
WING_FROM, WING_FULL = 270, 345           # full under the first grommet pair (px 375)
# the panel's outline (px, py), clockwise from its front top corner
PANEL = [(225, 205), (790, 205), (800, 260), (800, 420), (760, 445), (700, 470), (600, 497), (500, 497),
         (400, 467), (320, 415), (255, 355), (215, 300), (205, 255)]
PANEL_TOP_MIN = 0.06                         # keep the panel's top below the comb's chamfer (x butt height)
GROMMETS = [375, 455, 525, 605, 680, 765, 820]   # px of each grommet pair
GROMMET_IN = 14                              # px from each edge to its grommet's centre
STITCH = [[(185, 192), (815, 192), (815, 350)],                          # top and rear margins
          [(185, 192), (135, 230), (130, 300), (150, 410), (255, 440)]]  # front margin

LEATHER_MM, PANEL_MM = 3.0, 10.0
DOME_MM = 1.0                                # the panel's top rises this much more towards its middle
GROMMET_R, GROMMET_HOLE, GROMMET_H = 3.25, 1.5, 1.0
THONG_W, THONG_T = 3.0, 1.0
LEATHER = np.array([0.50, 0.27, 0.13])
BRASS = np.array([0.72, 0.58, 0.25])
THONG = np.array([0.36, 0.20, 0.09])
TEX = 512
V_STRIP = 0.06                               # texture rows below this hold the brass and thong patches

def gom(name, folder, real):
    """A GoM gun: its <NAME>.fbx / <NAME>_BODY, texture folder, real overall length in mm (for the mm scale)."""
    return dict(fbx=GOM and f"{GOM}/models_X/weapons/firearms/{name}.fbx", node=f"{name}_BODY",
                tex=GOM and f"{GOM}/textures/weapons/firearms/{folder}/{name}.png", real=real)


def ours(media, fbx, node, tex, real):
    return dict(fbx=f"{media}/models_X/weapons/firearms/{fbx}.fbx", node=node, tex=f"{media}/textures/{tex}.png",
                real=real)


# gun -> mesh, texture (renders), real overall length (mm in game units = model length / it; only the leather's and
# the panel's thickness use it). k: the pad's length along the stock against photo 01's proportions (1 = as on the
# Garand), set where a stock is too short for it. Real lengths: makers' / the usual published figures.
GUNS = {
    "MOSIN": gom("MOSIN", "bolt_rifles", 1232),
    "M1_GARAND": gom("M1_GARAND", "battle_rifles", 1100),
    "M14": gom("M14", "battle_rifles", 1118),
    "M24": dict(gom("M24", "bolt_rifles", 1092), rear_off=48),     # the M24's butt spacer frame (side render)
    "REMINGTON_700": gom("REMINGTON_700", "bolt_rifles", 1060),
    "MODEL_70": dict(gom("MODEL_70", "bolt_rifles", 1130), node="Model_70_Body"),
    "M1903": gom("M1903", "bolt_rifles", 1098),
    "SKS": gom("SKS", "semi_rifles", 1020),
    "MINI_14": gom("MINI_14", "semi_rifles", 946),
    "CAMP_CARBINE": gom("CAMP_CARBINE", "semi_rifles", 908),
    "FAL": gom("FAL", "battle_rifles", 1090),
    "W1894": gom("W1894", "lever_rifles", 960),
    "M1895": gom("M1895", "lever_rifles", 1000),
    "W1873": gom("W1873", "lever_rifles", 1110),
    "W1873_CARBINE": dict(gom("W1873_CARBINE", "lever_rifles", 990), k=0.75),   # a short stock
    "REMINGTON_870": gom("REMINGTON_870", "shotguns", 1000),
    "MOSSBERG_590": gom("MOSSBERG_590", "shotguns", 1030),
    "TRENCHGUN": gom("TRENCHGUN", "shotguns", 990),
    "DOUBLEBARREL": dict(gom("DOUBLEBARREL", "shotguns", 1140), mm=0.00064),   # body without barrels: GoM's shotgun scale
    "STEVENS_555": dict(gom("STEVENS_555", "shotguns", 1150), mm=0.00064),   # body without barrels: GoM's shotgun scale
    "TOZ34": dict(gom("TOZ34", "shotguns", 1150), mm=0.00064),   # body without barrels: GoM's shotgun scale
    "AK47": gom("AK47", "assault_rifles", 880),
    "AK74": gom("AK74", "assault_rifles", 943),
    "AC556": dict(ours(MEDIA, "GunsOfTien_AC556", "AC556_BODY", "weapons/firearms/semi_rifles/MINI_14", 946),
                  tex=GOM and f"{GOM}/textures/weapons/firearms/semi_rifles/MINI_14.png"),
    "RPD": ours(MEDIA, "GunsOfTien_RPD", "RPD_BODY", "weapons/GunsOfTien/RPD", 1037),
    "RPK": dict(ours(MEDIA, "GunsOfTien_RPK", "RPK_BODY", "", 1040),
                tex=GOM and f"{GOM}/textures/weapons/firearms/assault_rifles/AK47.png"),
    "RPK74": dict(ours(MEDIA, "GunsOfTien_RPK", "RPK74_BODY", "", 1060),
                  tex=GOM and f"{GOM}/textures/weapons/firearms/assault_rifles/AK74.png"),
    "M16A1": gom("M16A1", "assault_rifles", 990),
    "M16A2": gom("M16A2", "assault_rifles", 1006),
    "M16A2_M203": gom("M16A2_M203", "assault_rifles", 1006),
    "AR15": gom("AR15", "assault_rifles", 990),
    "SR25": dict(ours(MEDIA, "GunsOfTien_SR25", "SR25_BODY", "", 1118),
                 tex=GOM and f"{GOM}/textures/weapons/firearms/assault_rifles/AR15.png"),
    "MK11": dict(ours(P93, "GunsOfTienPost93_MK11", "MK11_BODY", "", 1150),
                 tex=GOM and f"{GOM}/textures/weapons/firearms/assault_rifles/AR15.png"),
    "MP5A2": gom("MP5A2", "smgs", 680),
    "G3": gom("G3", "battle_rifles", 1025),
    "P90TR": ours(P93, "GunsOfTienPost93_P90TR", "P90TR_BODY", "weapons/GunsOfTienPost93/P90TR", 500),
    "AUG": ours(MEDIA, "GunsOfTien_AUG", "AUG_BODY", "weapons/GunsOfTien/AUG", 790),
    "AUGA3": ours(P93, "GunsOfTienPost93_AUGA3", "AUGA3_BODY", "weapons/GunsOfTienPost93/AUGA3", 790),
    "AUGPARA": ours(P93, "GunsOfTienPost93_AUGPARA", "AUGPARA_BODY", "weapons/GunsOfTienPost93/AUGPARA", 665),
    "AUGHBAR": ours(P93, "GunsOfTienPost93_AUGHBAR", "AUGHBAR_BODY", "weapons/GunsOfTienPost93/AUGHBAR", 900),
}
# the designs (docs/cheekpad_coverage.md "One design per family", user 2026-12-11): design -> guns built with it.
# Only LACE_ON is built so far; the other guns' entries above wait for their designs.
DESIGNS = {"LACE_ON": ["MOSIN", "M1_GARAND", "M1903", "M14", "SKS"],
           "UP1": ["AK47", "AK74", "RPK", "RPK74", "RPD"],
           "CUFF": ["W1894", "M1895", "W1873", "W1873_CARBINE", "MODEL_70", "REMINGTON_700"],
           "SHELL": ["REMINGTON_870", "MOSSBERG_590", "TRENCHGUN", "DOUBLEBARREL", "STEVENS_555", "TOZ34"],
           "NYLON": ["M24", "MINI_14", "AC556", "CAMP_CARBINE", "FAL"],
           "AR": ["M16A1", "M16A2", "M16A2_M203", "AR15", "SR25", "MK11"],
           "HK": ["MP5A2", "G3"],
           "P90": ["P90TR"],
           "AUG": ["AUG", "AUGA3", "AUGPARA", "AUGHBAR"]}
NODE = {"LACE_ON": "LEATHER", "UP1": "UP1", "CUFF": "CUFF", "SHELL": "SHELL", "NYLON": "NYLON", "AR": "AR",
        "HK": "HK", "P90": "P90", "AUG": "AUG"}             # model node CHEEKPAD_<NODE>_<GUN>
DESIGN_OF = {gun: d for d, guns in DESIGNS.items() for gun in guns}
BUILT = [gun for guns in DESIGNS.values() for gun in guns]


# ---- the stock, measured --------------------------------------------------------------------------------------
class Stock:
    def __init__(self, body, g):
        me = body.data
        self.verts = [Vector((v.co.x, v.co.y, -v.co.z)) for v in me.vertices]          # game coordinates
        self.bvh = BVHTree.FromPolygons(self.verts, [tuple(p.vertices) for p in me.polygons])
        self.rear = min(v.y for v in self.verts) + g.get("rear_off", 0.0) * g["mm"]   # past a butt spacer frame
        self.g = g
        # the butt's height: the tallest section within 60 mm of the rear (a steeply slanted butt plate leaves only
        # its heel near the rear end: the shotguns', the AKM's)
        hs = []
        for i in range(1, 13):
            at = self.rear + 5 * i * g["mm"]
            c, b = self.comb(at), self.belly(at)
            if c is not None and b is not None:
                hs.append(c - b)
        self.butt_h = max(hs)
        self.s = self.butt_h / PHOTO["butt_h"]                  # game units per photo px across the stock
        self.sy = self.s * g.get("k", 1.0)                      # ... along it

    def hit(self, origin, direction):
        loc, normal, _, _ = self.bvh.ray_cast(Vector(origin), Vector(direction).normalized(), 1.0)
        return loc, normal

    def comb(self, y):
        loc, _ = self.hit((0.0, y, 0.5), (0, 0, -1))
        return loc.z if loc else None

    def belly(self, y):
        loc, _ = self.hit((0.0, y, -0.5), (0, 0, 1))
        return loc.z if loc else None

    def y(self, px):
        return self.rear + (PHOTO["butt_rear"] - px) * self.sy

    def px(self, y):
        return PHOTO["butt_rear"] - (y - self.rear) / self.sy

    def z(self, px, py):
        """Photo (px, py) on this stock: py as a fraction of the photo's local stock height (comb to belly), laid on
        this stock's own comb-to-belly there, so a slimmer or deeper stock keeps the pad's layout (read as absolute
        heights, the lower edge stepped and grommets missed the stock on the Garand, M14 and M1903)."""
        y = self.y(px)
        c = self.comb(y)
        frac = (py - PHOTO["comb"]) / (interp(BELLY_PX, px) - PHOTO["comb"])
        return c - frac * (c - self.belly(y))

    def py(self, y, z):
        c = self.comb(y)
        px = self.px(y)
        return PHOTO["comb"] + (c - z) / max(c - self.belly(y), 1e-6) * (interp(BELLY_PX, px) - PHOTO["comb"])

    def section(self, y):
        """The stock's outline at y: points every degree from the section's middle, 0 = +x (cheek), 90 = top."""
        zc = (self.comb(y) + self.belly(y)) / 2
        locs = []
        for a in range(360):
            t = math.radians(a)
            loc, _ = self.hit((0.0, y, zc), (math.cos(t), 0.0, math.sin(t)))
            if loc is None:
                return None
            locs.append(Vector((loc.x, y, loc.z)))
        # normals from the outline itself, over +-4 degrees: a hit face's own normal jumps at the edges of a low-poly
        # stock, and the leather offset along it zigzagged (first rebuild, 2026-12-11)
        pts = []
        for a in range(360):
            d = locs[(a + 4) % 360] - locs[a - 4]
            n = Vector((d.z, 0.0, -d.x))
            if n.dot(Vector((locs[a].x, 0.0, locs[a].z - zc))) < 0:
                n = -n
            pts.append((locs[a], n.normalized()))
        return pts, zc

    def cheek_x(self, y, z):
        loc, _ = self.hit((0.5, y, z), (-1, 0, 0))
        return loc.x if loc else None


def interp(table, x):
    if x <= table[0][0]:
        return table[0][1]
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return table[-1][1]


def raw(p):
    return Vector((p.x, p.y, -p.z))


# ---- leather sheet --------------------------------------------------------------------------------------------
def leather_arc(st, y):
    """Points of the section from the cheek half's lower edge, over the comb, round the right side and the belly to
    the wing's edge (or to the cut on the right side ahead of the wing)."""
    sec = st.section(y)
    if sec is None:
        return None
    pts, zc = sec
    px = st.px(y)
    z_upper = st.z(px, interp(UPPER, px))
    belly = st.belly(y)
    # find the start: on the cheek side (x > 0), going up from the bottom, where z first passes z_upper
    def angle_of(z_target, side):
        """The fractional angle on that side where the outline crosses z_target (stations change smoothly)."""
        best = None
        for a in range(360):
            (p0, _), (p1, _) = pts[a], pts[(a + 1) % 360]
            if (p0.x > 0) != (side > 0) or (p1.x > 0) != (side > 0):
                continue
            lo, hi = min(p0.z, p1.z), max(p0.z, p1.z)
            if lo <= z_target <= hi and hi > lo:
                return a + (z_target - p0.z) / (p1.z - p0.z)
            d = min(abs(p0.z - z_target), abs(p1.z - z_target))
            if best is None or d < best[1]:
                best = (a, d)
        return float(best[0])
    a0 = angle_of(z_upper, +1)
    # the end: the wing's edge on the cheek side (rear), or the cut on the right side (front), between them a diagonal
    w = min(1.0, max(0.0, (px - WING_FROM) / (WING_FULL - WING_FROM)))
    z_lower = st.z(px, interp(BELLY_PX, px) - LOWER_ABOVE_BELLY)
    a_wing = angle_of(z_lower, +1)
    a_cut = angle_of(z_upper, -1)
    # go counter-clockwise from a0 (through 90, 180, 270) to the end
    def ccw(a):
        return (a - a0) % 360
    end = ccw(a_cut) + w * (ccw(a_wing) - ccw(a_cut))
    return pts, a0, end


def at_angle(pts, a):
    i0 = int(math.floor(a)) % 360
    f = a - math.floor(a)
    (p0, n0), (p1, n1) = pts[i0], pts[(i0 + 1) % 360]
    return p0.lerp(p1, f), n0.lerp(n1, f).normalized()


N_ARC = 72                                   # columns at fixed angles round the stock (5 degrees)


def sheet(st, mm, bm):
    """The leather: stations along the stock x columns at FIXED angles (columns laid out from the leather's edge
    rotated with it and twisted the sheet, 2026-12-11), the two columns at the edges snapped onto them, triangles
    where an edge crosses a cell; outer and inner surfaces, every open edge closed with a rim."""
    y0, y1 = st.y(REAR), st.y(FRONT)
    n_st = max(12, int((y1 - y0) / (6.0 * mm)))
    grid = []                                # per station: per column (outer, inner) or None
    for i in range(n_st + 1):
        y = y0 + (y1 - y0) * i / n_st
        arc = leather_arc(st, y)
        if arc is None:
            continue
        pts, a0, span = arc
        if span < 30:
            continue
        ccw = [((360.0 * j / N_ARC) - a0) % 360 for j in range(N_ARC)]
        cov = [c <= span for c in ccw]
        angle = [360.0 * j / N_ARC for j in range(N_ARC)]
        first = min((j for j in range(N_ARC) if cov[j]), key=lambda j: ccw[j])
        last = max((j for j in range(N_ARC) if cov[j]), key=lambda j: ccw[j])
        angle[first], angle[last] = a0, (a0 + span) % 360
        row = []
        for j in range(N_ARC):
            if not cov[j]:
                row.append(None)
                continue
            p, nn = at_angle(pts, angle[j])
            row.append((bm.verts.new(raw(p + nn * LEATHER_MM * mm)), bm.verts.new(raw(p + nn * 0.15 * mm))))
        grid.append(row)
    inner_of = {}
    outer_faces = []
    for r in range(len(grid) - 1):
        for j in range(N_ARC):
            k = (j + 1) % N_ARC
            corners = [grid[r][j], grid[r][k], grid[r + 1][k], grid[r + 1][j]]
            have = [c for c in corners if c is not None]
            if len(have) < 3:
                continue
            outer_faces.append(bm.faces.new([c[0] for c in have]))
            bm.faces.new([c[1] for c in have][::-1])
    for row in grid:
        for c in row:
            if c:
                inner_of[c[0]] = c[1]
    faces = list(outer_faces)
    rims = []
    for f in outer_faces:
        for e in f.edges:
            if len([lf for lf in e.link_faces if lf in set(outer_faces)]) == 1:
                a, b = e.verts
                rims.append((a, b))
    for a, b in set(rims):
        faces.append(bm.faces.new((a, b, inner_of[b], inner_of[a])))
    allf = list({f for v in inner_of for f in v.link_faces} | {f for v in inner_of.values() for f in v.link_faces})
    bmesh.ops.recalc_face_normals(bm, faces=allf)
    return allf


# ---- molded panel ---------------------------------------------------------------------------------------------
def convex_hull(pts):
    pts = sorted(set(pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def panel_outline():
    """The panel's outline in photo px as built (top below the comb's chamfer, convex hull, corners rounded by
    Chaikin twice so no ring overshoots a corner). The texture uses the same list."""
    top = PHOTO["comb"] + PANEL_TOP_MIN * PHOTO["butt_h"]
    pts = convex_hull([(float(px), float(max(py, top))) for px, py in PANEL])
    for _ in range(2):
        pts = [q for a, b in zip(pts, pts[1:] + pts[:1])
               for q in ((0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]),
                         (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1]))]
    return pts


def panel(st, mm, bm, outline_px=None, panel_mm=None):
    """The molded panel as a heightfield over a regular grid on the cheek side (2.5 mm cells): height from the
    distance to the outline, a quarter circle of radius R up to H, then a low dome (DOME_MM) towards the middle.
    Cells outside the outline sink 0.5 mm under the leather's surface, so the stepped footprint is never seen.
    (Rings of the outline and a filled cap shaded in streaks and wedges: thin faces; a regular grid shades evenly.)"""
    outline = [Vector((st.y(px), st.z(px, py))) for px, py in (outline_px or panel_outline())]
    H, R = (panel_mm or PANEL_MM) * mm, (panel_mm or PANEL_MM) * 0.6 * mm

    def dist(q):
        best = 1e9
        for a, b in zip(outline, outline[1:] + outline[:1]):
            ab = b - a
            t = max(0.0, min(1.0, (q - a).dot(ab) / max(ab.length_squared, 1e-12)))
            best = min(best, (a + ab * t - q).length)
        return best

    def inside(q):
        c = False
        for a, b in zip(outline, outline[1:] + outline[:1]):
            if (a.y > q.y) != (b.y > q.y) and q.x < a.x + (q.y - a.y) * (b.x - a.x) / (b.y - a.y):
                c = not c
        return c

    ys, zs = [p.x for p in outline], [p.y for p in outline]
    step = 2.5 * mm
    ny, nz = int((max(ys) - min(ys)) / step) + 3, int((max(zs) - min(zs)) / step) + 3
    y0, z0 = min(ys) - step, min(zs) - step
    dmax = max(dist(Vector((y0 + i * step, z0 + j * step))) for i in range(ny) for j in range(nz)
               if inside(Vector((y0 + i * step, z0 + j * step))))
    verts, ins = {}, {}
    for i in range(ny):
        for j in range(nz):
            q = Vector((y0 + i * step, z0 + j * step))
            x0 = st.cheek_x(q.x, q.y)
            if x0 is None:
                continue
            inn = inside(q)
            d = dist(q) if inn else 0.0
            t = min(1.0, d / R)
            h = H * math.sqrt(max(0.0, 1 - (1 - t) ** 2)) if inn else -0.5 * mm
            if inn and d > R:
                u = min(1.0, (d - R) / max(dmax - R, 1e-9))
                h += DOME_MM * mm * (1 - (1 - u) ** 2)
            verts[i, j] = bm.verts.new(raw(Vector((x0 + (LEATHER_MM - 0.5) * mm + h, q.x, q.y))))
            ins[i, j] = inn
    faces = []
    for i in range(ny - 1):
        for j in range(nz - 1):
            quad = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(k in verts for k in quad) and any(ins[k] for k in quad):
                f = bm.faces.new([verts[k] for k in quad])
                if f.normal.x < 0:
                    f.normal_flip()
                faces.append(f)
    # the corners outside the outline onto it (nearest point), so the footprint is the outline, not grid steps
    used = {k for k in verts if not ins[k] and any(f in faces for f in verts[k].link_faces)}
    for k in used:
        v = verts[k]
        q = Vector((v.co.y, -v.co.z))
        best, near = 1e9, q
        for a, b in zip(outline, outline[1:] + outline[:1]):
            ab = b - a
            t = max(0.0, min(1.0, (q - a).dot(ab) / max(ab.length_squared, 1e-12)))
            c = a + ab * t
            if (c - q).length < best:
                best, near = (c - q).length, c
        x0 = st.cheek_x(near.x, near.y)
        if x0 is not None:
            v.co = raw(Vector((x0 + (LEATHER_MM - 0.5) * mm, near.x, near.y)))
    bm.normal_update()
    for f in faces:
        if f.normal.x < 0:
            f.normal_flip()
    return faces


# ---- grommets and laces ---------------------------------------------------------------------------------------
def frame(normal):
    n = normal.normalized()
    t = Vector((0, 1, 0)) if abs(n.y) < 0.9 else Vector((1, 0, 0))
    u = (t - n * t.dot(n)).normalized()
    return n, u, n.cross(u)


def cheek_point(st, y, z):
    """The stock's surface on the cheek side at height z, from its section outline (a sideways ray missed the
    rounded bottom of some stocks), and the outline's normal there."""
    sec = st.section(y)
    if sec is None:
        return None, None
    pts, _ = sec
    for a in range(360):
        (p0, n0), (p1, n1) = pts[a], pts[(a + 1) % 360]
        if p0.x > 0 and p1.x > 0 and min(p0.z, p1.z) <= z <= max(p0.z, p1.z) and p0.z != p1.z:
            f = (z - p0.z) / (p1.z - p0.z)
            return p0.lerp(p1, f), n0.lerp(n1, f).normalized()
    best = min((p for p in pts if p[0].x > 0), key=lambda p: abs(p[0].z - z))
    return best


def surface_point(st, y, z, side=+1):
    """The leather's outer surface at (y, z) on the cheek side, and its normal (game coordinates)."""
    loc, nor = st.hit((0.5 * side, y, z), (-side, 0, 0))
    if loc is None:
        return None, None
    if nor.x * side < 0:
        nor = -nor
    return loc, nor


def grommet(bm, centre, normal, mm, faces):
    n, u, v = frame(normal)
    seg = 8
    ro, ri, h = GROMMET_R * mm, GROMMET_HOLE * mm, GROMMET_H * mm
    rings = []
    for r, dz in ((ro, -0.6 * h), (ro, 0.4 * h), (ri, 0.6 * h), (ri, -0.6 * h)):
        rings.append([bm.verts.new(raw(centre + n * dz + (u * math.cos(2 * math.pi * i / seg)
                                                          + v * math.sin(2 * math.pi * i / seg)) * r))
                      for i in range(seg)])
    made = []
    for r0, r1 in zip(rings, rings[1:] + rings[:1]):
        for i in range(seg):
            made.append(bm.faces.new((r0[i], r0[(i + 1) % seg], r1[(i + 1) % seg], r1[i])))
    bmesh.ops.recalc_face_normals(bm, faces=made)
    faces += made


def thong(bm, st, a, b, mm, faces, lift):
    """A flat thong from a to b (game points on the leather's surface) bowed across the gap: its middle lies on the
    wood plus `lift`."""
    steps = 5
    pts = []
    for i in range(steps + 1):
        p = a.lerp(b, i / steps)
        loc, nor = surface_point(st, p.y, p.z)
        bow = math.sin(math.pi * i / steps)
        q = p.lerp(loc + nor * lift, bow) if loc else p
        pts.append((q, nor if loc else Vector((1, 0, 0))))
    left, right = [], []
    for i, (p, nor) in enumerate(pts):
        d = (pts[min(i + 1, steps)][0] - pts[max(i - 1, 0)][0]).normalized()
        side = nor.cross(d).normalized() * THONG_W * mm / 2
        up = nor.normalized() * THONG_T * mm / 2
        left.append([bm.verts.new(raw(p + side + up)), bm.verts.new(raw(p + side - up))])
        right.append([bm.verts.new(raw(p - side + up)), bm.verts.new(raw(p - side - up))])
    made = []
    for i in range(steps):
        l0, l1, r0, r1 = left[i], left[i + 1], right[i], right[i + 1]
        made += [bm.faces.new((l0[0], r0[0], r1[0], l1[0])), bm.faces.new((l0[1], l1[1], r1[1], r0[1])),
                 bm.faces.new((l0[0], l1[0], l1[1], l0[1])), bm.faces.new((r0[0], r0[1], r1[1], r1[0]))]
    made += [bm.faces.new((left[0][0], left[0][1], right[0][1], right[0][0])),
             bm.faces.new((left[-1][0], right[-1][0], right[-1][1], left[-1][1]))]
    bmesh.ops.recalc_face_normals(bm, faces=made)
    faces += made


def lacing(st, mm, bm):
    """Grommets in both rows and the thong zig-zagging between them."""
    brass, laces = [], []
    ups, lows = [], []
    for px in GROMMETS:
        y = st.y(px)
        zu = st.z(px, interp(UPPER, px) - GROMMET_IN)
        pu, nu = cheek_point(st, y, zu)
        zl = st.z(px, interp(BELLY_PX, px) - LOWER_ABOVE_BELLY - GROMMET_IN)
        pl, nl = cheek_point(st, y, zl)
        if pu is None or pl is None:
            continue
        pu, pl = pu + nu * LEATHER_MM * mm, pl + nl * LEATHER_MM * mm
        grommet(bm, pu, nu, mm, brass)
        grommet(bm, pl, nl, mm, brass)
        ups.append(pu + nu * 0.8 * mm)
        lows.append(pl + nl * 0.8 * mm)
    for i in range(len(ups)):
        thong(bm, st, ups[i], lows[i], mm, laces, lift=1.2 * mm)
        if i + 1 < len(ups):
            thong(bm, st, lows[i], ups[i + 1], mm, laces, lift=2.0 * mm)
    # (photo 01's knot and tails at the rear grommet are left out: at the game's size they read as a stub)
    return brass, laces


# ---- UVs and texture ------------------------------------------------------------------------------------------
U0, U1 = FRONT - 20, REAR + 20
V0, V1 = PHOTO["comb"] - 40, PHOTO["comb"] + PHOTO["butt_h"] + 20


def uv_of(px, py, half):
    u = min(max((px - U0) / (U1 - U0), 0.0), 1.0)
    v = min(max((py - V0) / (V1 - V0), 0.0), 1.0)
    return half * 0.5 + 0.5 * u, 1.0 - v * (1.0 - V_STRIP)


# the texture's bottom strip: solid patches, one cell each
CELLS = ["brass", "thong", "polymer", "metal", "screw", "dark", "nylon", "canvas", "plain", "hull", "cord",
         "velcro"]
COLOURS = {"brass": BRASS, "thong": THONG, "polymer": np.array([0.13, 0.13, 0.13]),
           "metal": np.array([0.20, 0.21, 0.22]), "screw": np.array([0.32, 0.32, 0.33]),
           "dark": np.array([0.04, 0.04, 0.04]), "nylon": np.array([0.34, 0.30, 0.20]),
           "canvas": np.array([0.40, 0.37, 0.26]), "plain": LEATHER * 0.92, "hull": np.array([0.55, 0.08, 0.06]),
           "cord": np.array([0.06, 0.06, 0.06]), "velcro": np.array([0.24, 0.21, 0.14])}
PATCH = {k: ((i + 0.5) / len(CELLS), V_STRIP / 2) for i, k in enumerate(CELLS)}


def uv_map(o, st, kinds):
    me = o.data
    while me.uv_layers:
        me.uv_layers.remove(me.uv_layers[0])
    uvl = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        kind = kinds.get(poly.index, "leather")
        for li in poly.loop_indices:
            if kind in PATCH:
                uvl.data[li].uv = PATCH[kind]
                continue
            co = me.vertices[me.loops[li].vertex_index].co
            y, z = co.y, -co.z
            cheek = kind == "panel" or poly.normal.x > 0.35
            plan = not cheek and abs(poly.normal.z) > abs(poly.normal.x)
            px = st.px(y)
            py = PHOTO["comb"] + (((co.x + 0.05) / st.s) if plan else (st.comb(y) - z) / st.s)
            uvl.data[li].uv = uv_of(px, py, 0 if cheek else 1)


def texture():
    H = W = TEX
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:H, 0:W]
    grain = rng.normal(0, 1, (H // 2 + 1, W // 2 + 1)).repeat(2, 0).repeat(2, 1)[:H, :W]
    fine = rng.normal(0, 1, (H, W))
    img = LEATHER[None, None, :] * (1.0 + 0.03 * grain[..., None] + 0.02 * fine[..., None])

    def to_px(px, py, half=0):
        u, v = uv_of(px, py, half)
        return u * W, (1.0 - v) * H

    def seg(a, b, w, col, dash=None):
        a, b = np.array(a, float), np.array(b, float)
        ab = b - a
        L = max(np.linalg.norm(ab), 1e-6)
        t = np.clip(((xx - a[0]) * ab[0] + (yy - a[1]) * ab[1]) / L ** 2, 0, 1)
        d = np.hypot(xx - (a[0] + t * ab[0]), yy - (a[1] + t * ab[1]))
        mask = d <= w
        if dash:
            mask &= ((t * L) % (2 * dash)) < dash
        img[mask] = col

    thread = np.array([0.85, 0.78, 0.62])
    for line in STITCH:
        pts = [to_px(*p) for p in line]
        for a, b in zip(pts, pts[1:]):
            seg(a, b, 0.9, thread, dash=2.2)
    strip = int(V_STRIP * H)
    for i, k in enumerate(CELLS):
        img[H - strip:, i * W // len(CELLS):(i + 1) * W // len(CELLS)] = COLOURS[k]
    img = np.clip(img, 0, 1)
    rgba = np.concatenate([img, np.ones((H, W, 1))], axis=2)[::-1]
    im = bpy.data.images.new("CHEEKPADS", W, H)
    im.pixels.foreach_set(rgba.astype(np.float32).ravel())
    path = os.path.join(TEX_DIR, "CHEEKPADS.png")
    im.filepath_raw = path
    im.file_format = 'PNG'
    im.save()
    print("wrote", path)


# ---- UP-1 clamp-on riser (AK family) ---------------------------------------------------------------------------
# Photo: references/cheekpad_strap/search/ak_cheek_riser_strap_on_canvas/21.jpg (1280 x 853, an AKM's left side, butt
# to the left), read on a 50 px grid: wood rear px 300, comb line py 195, belly line UP1_BELLY; the polymer bar
# px 375-1097, py 72-197 (corners ~25 px), the tab px 670-825 down to py 215, the strap px 703-790 down to the plate,
# the I-shaped plate UP1_PLATE (4 Phillips screws, a hex bolt in the height slot). Same rule as the leather pad: px
# scaled by the local stock height, py as a fraction of it. The plate is on the left side in every photo (the side
# with the AKM's butt sling loop); no maker's page found (searched 2026-12-11). Guesses: bar width 0.85 x the comb's
# width, plate 3 mm, strap 2 mm.
UP1 = dict(rear=300, comb=195, ref_px=740)
UP1_BELLY = [(300, 750), (700, 690), (1000, 640), (1280, 600)]
UP1_BAR = (375, 1097, 72, 197)
UP1_TAB = (670, 825, 95, 215)
UP1_STRAP = (703, 790, 205, 305)
UP1_PLATE = [(603, 297), (877, 297), (877, 412), (855, 418), (855, 505), (868, 512), (868, 612), (840, 655),
             (640, 655), (603, 620), (603, 512), (648, 505), (648, 418), (603, 412)]
UP1_SCREWS = [(663, 378), (825, 378), (818, 535), (657, 572)]
UP1_BOLT = (740, 378)
UP1_SLOT = (718, 760, 400, 575)


class Up1Map:
    def __init__(self, st):
        self.st = st
        h = interp(UP1_BELLY, UP1["ref_px"]) - UP1["comb"]
        self.s = st.butt_h / h * 0.93       # the AKM's height at the plate is ~0.93 of its butt's (photo: 495 / 535)

    def y(self, px):
        return self.st.rear + (px - UP1["rear"]) * self.s

    def z(self, px, py):
        y = self.y(px)
        c, b = self.st.comb(y), self.st.belly(y)
        frac = (py - UP1["comb"]) / (interp(UP1_BELLY, px) - UP1["comb"])
        return c - frac * (c - b)


def box(bm, corners_fn, nu, nv, faces):
    """A closed box-like solid from a function (i, j, k) -> point, i in 0..nu, j in 0..nv, k in {0, 1}."""
    grid = {(i, j, k): bm.verts.new(raw(corners_fn(i, j, k))) for i in range(nu + 1) for j in range(nv + 1)
            for k in (0, 1)}
    made = []
    for k in (0, 1):
        for i in range(nu):
            for j in range(nv):
                made.append(bm.faces.new([grid[i, j, k], grid[i + 1, j, k], grid[i + 1, j + 1, k], grid[i, j + 1, k]]))
    for i in range(nu):
        for j in (0, nv):
            made.append(bm.faces.new([grid[i, j, 0], grid[i + 1, j, 0], grid[i + 1, j, 1], grid[i, j, 1]]))
    for j in range(nv):
        for i in (0, nu):
            made.append(bm.faces.new([grid[i, j, 0], grid[i, j + 1, 0], grid[i, j + 1, 1], grid[i, j, 1]]))
    bmesh.ops.recalc_face_normals(bm, faces=made)
    faces += made
    return made


def up1(st, mm, bm):
    m = Up1Map(st)
    poly, metal, screw, dark = [], [], [], []
    # the bar: a rounded box along the comb, its underside a straight line resting on the comb's higher end
    x0, x1, t0, t1 = UP1_BAR
    ya, yb = m.y(x0), m.y(x1)
    za, zb = st.comb(ya), st.comb(yb)
    hb = m.z(x0, t1) - m.z(x0, t0)
    hb = abs(hb)
    sec = st.section((ya + yb) / 2)
    top_w = max(p.x for p, _ in sec[0] if p.z > st.comb((ya + yb) / 2) - 4 * mm) if sec else 8 * mm
    half = 0.85 * top_w
    n_st, ring = 24, 20
    r = min(hb, 2 * half) * 0.35
    rows = []
    for i in range(n_st + 1):
        t = i / n_st
        y = ya + (yb - ya) * t
        base = max(za + (zb - za) * t, st.comb(y)) + 0.2 * mm
        end = min(t, 1 - t) * (yb - ya)                  # rounded ends: the section shrinks over the last r
        k = math.sqrt(max(0.0, 1 - (1 - min(1.0, end / r)) ** 2)) if r > 0 else 1.0
        k = max(k, 0.25)
        cz = base + hb / 2
        pts = []
        for j in range(ring):
            a = 2 * math.pi * j / ring
            # a rounded rectangle: superellipse
            cx, sz = math.cos(a), math.sin(a)
            ex = math.copysign(abs(cx) ** 0.4, cx) * half * k
            ez = math.copysign(abs(sz) ** 0.4, sz) * hb / 2 * k
            pts.append(bm.verts.new(raw(Vector((ex, y, cz + ez)))))
        rows.append(pts)
    for r0, r1 in zip(rows, rows[1:]):
        for j in range(ring):
            poly.append(bm.faces.new((r0[j], r0[(j + 1) % ring], r1[(j + 1) % ring], r1[j])))
    poly.append(bm.faces.new(rows[0][::-1]))
    poly.append(bm.faces.new(rows[-1]))
    bmesh.ops.recalc_face_normals(bm, faces=poly)
    # the tab on the bar's left face, down past the comb's edge
    a0, a1, b0, b1 = UP1_TAB
    xs = half - 0.5 * mm
    box(bm, lambda i, j, k: Vector((xs + k * 2.5 * mm, m.y(a0 + (a1 - a0) * i),
                                    m.z(a0 + (a1 - a0) * i, b0 + (b1 - b0) * j))), 1, 1, poly)
    # strap and plate: thin metal laid on the stock's left side (conformed, 0.3 mm into the wood: no daylight)

    # strap and plate are flat steel: one plane x = a + b y + c z fitted (least squares) to the stock's side under
    # them, set so the plate's highest contact sinks 0.5 mm into the wood (bent to the side, they folded)
    samples = []
    for px, py in UP1_PLATE + [(UP1_STRAP[0], UP1_STRAP[2]), (UP1_STRAP[1], UP1_STRAP[2])]:
        y, z = m.y(px), m.z(px, py)
        x = st.cheek_x(y, z)
        if x is not None:
            samples.append((y, z, x))
    A = np.array([[1.0, y, z] for y, z, _ in samples])
    coef = np.linalg.lstsq(A, np.array([x for _, _, x in samples]), rcond=None)[0]
    lift0 = max(x - (coef[0] + coef[1] * y + coef[2] * z) for y, z, x in samples) - 0.5 * mm

    def on_side(px, py, lift):
        y, z = m.y(px), m.z(px, py)
        return Vector((coef[0] + coef[1] * y + coef[2] * z + lift0 + lift, y, z))
    a0, a1, b0, b1 = UP1_STRAP
    box(bm, lambda i, j, k: on_side(a0 + (a1 - a0) * i, b0 + (b1 - b0) * j / 3, k * 2.0 * mm), 1, 3, metal)
    # the plate: its I-shaped outline (concave: triangulated by ear clipping, not fanned), extruded 3 mm
    out = UP1_PLATE
    lo = [bm.verts.new(raw(on_side(px, py, 0.0))) for px, py in out]
    hi = [bm.verts.new(raw(on_side(px, py, 3.0 * mm))) for px, py in out]
    n = len(out)
    made = [bm.faces.new((lo[i], lo[(i + 1) % n], hi[(i + 1) % n], hi[i])) for i in range(n)]
    for ring in (hi, lo[::-1]):
        made += bmesh.ops.triangulate(bm, faces=[bm.faces.new(ring)], quad_method='BEAUTY',
                                      ngon_method='EAR_CLIP')["faces"]
    bmesh.ops.recalc_face_normals(bm, faces=made)
    metal += made
    # the height slot (a dark inlay 0.2 mm proud) and the screws and bolt (short 8-sided heads)
    a0, a1, b0, b1 = UP1_SLOT
    box(bm, lambda i, j, k: on_side(a0 + (a1 - a0) * i, b0 + (b1 - b0) * j / 4, 3.0 * mm + k * 0.2 * mm), 1, 4, dark)
    for (px, py), rad, kind in [(p, 9, screw) for p in UP1_SCREWS] + [(UP1_BOLT, 13, screw)]:
        c = on_side(px, py, 3.0 * mm)
        rr = rad * m.s
        seg = 8
        ring0 = [bm.verts.new(raw(c + Vector((0, math.cos(2 * math.pi * q / seg) * rr,
                                                  math.sin(2 * math.pi * q / seg) * rr)))) for q in range(seg)]
        ring1 = [bm.verts.new(raw(c + Vector((1.2 * mm, math.cos(2 * math.pi * q / seg) * rr * 0.8,
                                                  math.sin(2 * math.pi * q / seg) * rr * 0.8)))) for q in range(seg)]
        made = [bm.faces.new((ring0[q], ring0[(q + 1) % seg], ring1[(q + 1) % seg], ring1[q])) for q in range(seg)]
        made += [bm.faces.new(ring1), bm.faces.new(ring0[::-1])]
        bmesh.ops.recalc_face_normals(bm, faces=made)
        kind += made
    return [("polymer", poly), ("metal", metal), ("screw", screw), ("dark", dark)]


# ---- the other designs: one engine, a spec each -----------------------------------------------------------------
# docs/cheekpad_coverage.md "One design per family". Every spec is read in photo 01's frame (px back from the butt,
# py as a fraction of the local comb-to-belly height through BELLY_PX), like the lace-on pad, so each design keeps its
# proportions on any stock. References per design in the spec's comment; sizes of the sold products where makers
# give them (Tourbon cheek rests 17-20 x 11.5-14 cm, the photos' 6 cartridge loops), else named guesses.

def angle_of(pts, z_target, side):
    """The fractional angle on that side of a section where the outline crosses z_target."""
    best = None
    for a in range(360):
        (p0, _), (p1, _) = pts[a], pts[(a + 1) % 360]
        if (p0.x > 0) != (side > 0) or (p1.x > 0) != (side > 0):
            continue
        lo, hi = min(p0.z, p1.z), max(p0.z, p1.z)
        if lo <= z_target <= hi and hi > lo:
            return a + (z_target - p0.z) / (p1.z - p0.z)
        d = min(abs(p0.z - z_target), abs(p1.z - z_target))
        if best is None or d < best[1]:
            best = (a, d)
    return float(best[0])


def side_point(st, y, z, side):
    """The stock's surface on one side (+1 cheek, -1 right) at height z, and the outline's normal there."""
    sec = st.section(y)
    if sec is None:
        return None, None
    pts, _ = sec
    return at_angle(pts, angle_of(pts, z, side))


def sheet_g(st, mm, bm, y0, y1, arc_at, thick, lift=None, step=4.0, top=None):
    """A closed sheet round the stock between y0 and y1: arc_at(y) -> (pts, a0, span) or None, columns at fixed
    angles (as sheet()) plus the exact edge angles, consecutive stations joined by a zipper (triangles by angle), so
    an edge that moves along the stock stays smooth instead of stepping a column at a time; thickness `thick` mm, an
    extra outward offset lift(angle, t along) in game units."""
    n_st = max(10, int(abs(y1 - y0) / (step * mm)))
    rows = []                                    # per station: a0 and [(angle from a0, outer, inner)]
    for i in range(n_st + 1):
        t = i / n_st
        y = y0 + (y1 - y0) * t
        arc = arc_at(y)
        if arc is None or arc[2] < 20:
            continue
        pts, a0, span = arc
        angs = [0.0] + sorted(((360.0 * j / N_ARC) - a0) % 360 for j in range(N_ARC)
                              if 0.5 < ((360.0 * j / N_ARC) - a0) % 360 < span - 0.5) + [span]
        row = []
        for d in angs:
            a = (a0 + d) % 360
            p, nn = at_angle(pts, a)
            extra = lift(a, t) if lift else 0.0
            q = p + nn * (thick * mm + extra)
            if top is not None and nn.z > 0.5:       # a riser's top: a straight line over the comb, bridging dips
                q = Vector((q.x, q.y, max(q.z, top(y, t))))
            row.append((d, bm.verts.new(raw(q)), bm.verts.new(raw(p + nn * 0.15 * mm))))
        rows.append((a0, row))
    made = []
    for (a0r, A), (a0s, B) in zip(rows, rows[1:]):
        shift = (a0s - a0r + 180) % 360 - 180        # B's angles on A's origin
        Bp = [(d + shift, o, n) for d, o, n in B]
        i = j = 0
        while i < len(A) - 1 or j < len(Bp) - 1:
            if j >= len(Bp) - 1 or (i < len(A) - 1 and A[i + 1][0] <= Bp[j + 1][0]):
                tri = (A[i], A[i + 1], Bp[j])
                i += 1
            else:
                tri = (A[i], Bp[j + 1], Bp[j])
                j += 1
            made.append(bm.faces.new([v[1] for v in tri]))
            made.append(bm.faces.new([v[2] for v in tri][::-1]))
    # rims: the open edges of the outer surface to the inner one
    inner_of = {o: n for _, row in rows for _, o, n in row}
    outer = {f for f in made if all(v in inner_of for v in f.verts)}
    for f in list(outer):
        for e in f.edges:
            if len([lf for lf in e.link_faces if lf in outer]) == 1:
                a, b = e.verts
                made.append(bm.faces.new((a, b, inner_of[b], inner_of[a])))
    bmesh.ops.recalc_face_normals(bm, faces=made)
    return made


def wrap_arc(st, edge_py):
    """A wrap from the cheek side's lower edge, over the comb, down the right side to the same height: the gap
    under the belly is where it is laced (or, ahead of the lacing, the front edge rises: edge_py(px))."""
    def arc_at(y):
        sec = st.section(y)
        if sec is None:
            return None
        pts, _ = sec
        z = st.z(st.px(y), edge_py(st.px(y)))
        a0 = angle_of(pts, z, +1)
        a1 = angle_of(pts, z, -1)
        return pts, a0, (a1 - a0) % 360
    return arc_at


def saddle_arc(st, wing):
    """A riser's saddle: over the comb, down each side to `wing` of the local height. Where the stock is hollow
    (the MP5A2's sling slot: the section rays leave through it) the last good section is used, so the saddle
    bridges it as the real cheek piece does."""
    last = {}

    def arc_at(y):
        sec = st.section(y)
        if sec is None or max(p.z for p, _ in sec[0]) < st.comb(y) - 1e-4 or \
                sum(1 for p, _ in sec[0] if p.z > st.comb(y) - 0.002) < 20:
            sec = last.get("sec")
            if sec is None:
                return None
            sec = ([(Vector((p.x, y, p.z)), n) for p, n in sec[0]], sec[1])
        last["sec"] = sec
        pts, _ = sec
        px = st.px(y)
        z = st.z(px, PHOTO["comb"] + wing * (interp(BELLY_PX, px) - PHOTO["comb"]))
        a0 = angle_of(pts, z, +1)
        a1 = angle_of(pts, z, -1)
        return pts, a0, (a1 - a0) % 360
    return arc_at


def cyl(bm, c, axis, r, h, faces, seg=10, r2=None):
    """A closed cylinder (or a frustum, r2) from c along axis, game units."""
    axis = axis.normalized()
    u = axis.cross(Vector((1, 0, 0)) if abs(axis.x) < 0.9 else Vector((0, 1, 0))).normalized()
    v = axis.cross(u)
    rings = []
    for k, rr in ((0, r), (1, r2 if r2 is not None else r)):
        rings.append([bm.verts.new(raw(c + axis * h * k + (u * math.cos(2 * math.pi * q / seg)
                                                             + v * math.sin(2 * math.pi * q / seg)) * rr))
                      for q in range(seg)])
    made = [bm.faces.new((rings[0][q], rings[0][(q + 1) % seg], rings[1][(q + 1) % seg], rings[1][q]))
            for q in range(seg)]
    made += [bm.faces.new(rings[1]), bm.faces.new(rings[0][::-1])]
    bmesh.ops.recalc_face_normals(bm, faces=made)
    faces += made


def ribbon(bm, pts, normals, w, t, faces):
    """A flat strip through pts (game points), width w, thickness t."""
    L, R = [], []
    for i, (p, nn) in enumerate(zip(pts, normals)):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        side = nn.cross(d).normalized() * w / 2
        up = nn.normalized() * t / 2
        L.append((bm.verts.new(raw(p + side + up)), bm.verts.new(raw(p + side - up))))
        R.append((bm.verts.new(raw(p - side + up)), bm.verts.new(raw(p - side - up))))
    made = []
    for i in range(len(pts) - 1):
        l0, l1, r0, r1 = L[i], L[i + 1], R[i], R[i + 1]
        made += [bm.faces.new((l0[0], r0[0], r1[0], l1[0])), bm.faces.new((l0[1], l1[1], r1[1], r0[1])),
                 bm.faces.new((l0[0], l1[0], l1[1], l0[1])), bm.faces.new((r0[0], r0[1], r1[1], r1[0]))]
    made += [bm.faces.new((L[0][0], L[0][1], R[0][1], R[0][0])), bm.faces.new((L[-1][0], R[-1][0], R[-1][1], L[-1][1]))]
    bmesh.ops.recalc_face_normals(bm, faces=made)
    faces += made


def under_lacing(st, mm, bm, pxs, edge_py, thick, eyelet, cord_w, ring_faces, cord_faces):
    """Grommets (or cord eyelets) along both lower edges and a cord laced tight under the belly between them,
    zig-zag: each run follows the stock's section round the belly, 0.6 mm off the wood (a straight run sat as a
    chord under a rounded belly and showed daylight at its corners)."""
    rows = []
    for px in pxs:
        y = st.y(px)
        z = st.z(px, edge_py(px) - GROMMET_IN)
        pa, na = side_point(st, y, z, +1)
        pb, nb = side_point(st, y, z, -1)
        if pa is None or pb is None:
            continue
        if eyelet:
            grommet(bm, pa + na * thick * mm, na, mm, ring_faces)
            grommet(bm, pb + nb * thick * mm, nb, mm, ring_faces)
        rows.append((y, z, pa, na, pb, nb))

    def run(ya, za, side_a, yb, zb, side_b):
        """A cord from (ya, za) on one side, under the belly, to (yb, zb) on the other: points on the sections
        between, sampled along the angle round the bottom."""
        pts, nrm = [], []
        n = 10
        for i in range(n + 1):
            t = i / n
            y = ya + (yb - ya) * t
            sec = st.section(y)
            if sec is None:
                continue
            sp, _ = sec
            a1 = angle_of(sp, za, side_a)
            a2 = angle_of(sp, zb, side_b)
            # the way round under the belly: from the cheek side (about 300-360) down through 270 to the right
            # (180-270), i.e. decreasing angle from a1 to a2
            span = (a1 - a2) % 360
            if span > 300:
                span = 360 - span
                a = (a1 + span * t) % 360
            else:
                a = (a1 - span * t) % 360
            p, nn = at_angle(sp, a)
            lift = (thick if i in (0, n) else 0.0) * mm + 0.6 * mm + cord_w * mm * 0.0
            pts.append(p + nn * lift)
            nrm.append(nn)
        if len(pts) > 1:
            ribbon(bm, pts, nrm, cord_w * mm, 1.0 * mm, cord_faces)
    for i, (y, z, pa, na, pb, nb) in enumerate(rows):
        run(y, z, +1, y, z, -1)
        if i + 1 < len(rows):
            y2, z2 = rows[i + 1][0], rows[i + 1][1]
            run(y, z, -1, y2, z2, +1)


def loops_on(st, mm, bm, pxs, py_c, side, r_mm, len_frac, thick, band_faces, round_faces, base_faces=None):
    """Loops standing on a side, upright: a leather band round each round (r_mm, the round's radius); with
    round_faces the round itself (shotshell hull or cartridge case) shows above and below the band."""
    for px in pxs:
        y = st.y(px)
        h = st.comb(y) - st.belly(y)
        zc = st.z(px, py_c)
        p, nn = side_point(st, y, zc, side)
        if p is None:
            continue
        r = r_mm * st.g["mm"]
        c = p + nn * (thick * mm + r * 0.85)
        L = len_frac * h
        band = 0.45 * L
        cyl(bm, c - Vector((0, 0, band / 2)), Vector((0, 0, 1)), r * 1.12, band, band_faces, seg=10)
        if round_faces is not None:
            cyl(bm, c - Vector((0, 0, L / 2)), Vector((0, 0, 1)), r, L, round_faces, seg=10)
            if base_faces is not None:                   # the brass head at the bottom (shotshells)
                cyl(bm, c - Vector((0, 0, L / 2 + 0.1 * L)), Vector((0, 0, 1)), r * 1.03, 0.22 * L, base_faces,
                    seg=10)


def box_on(st, mm, bm, px0, px1, py0, py1, side, depth_mm, faces, lift_mm=0.0):
    """A block lying on a side: its back on a plane fitted to the side there, depth_mm out."""
    corners = [(px, py) for px in (px0, px1) for py in (py0, py1)]
    smp = []
    for px, py in corners:
        y, z = st.y(px), st.z(px, py)
        p, nn = side_point(st, y, z, side)
        if p is not None:
            smp.append((y, z, p.x))
    if len(smp) < 3:
        return
    A = np.array([[1.0, y, z] for y, z, _ in smp])
    coef = np.linalg.lstsq(A, np.array([x for *_, x in smp]), rcond=None)[0]
    base = (max if side > 0 else min)(x - (coef[0] + coef[1] * y + coef[2] * z) for y, z, x in smp)

    def pt(i, j, k):
        px, py = (px0, px1)[i], (py0, py1)[j]
        y, z = st.y(px), st.z(px, py)
        x = coef[0] + coef[1] * y + coef[2] * z + base + side * (lift_mm * mm - 0.4 * mm + k * depth_mm * mm)
        return Vector((x, y, z))
    box(bm, pt, 1, 1, faces)


DESIGN_SPECS = {
    # Tourbon-style leather cartridge cuff (references/mosin_cheekpad/search/lace_on_leather_cheek_pad_rifle_stock/10,
    # 08, 15, 18; rifle_cheek_rest_leather_two_straps_buckles/08, 15, 16): over the butt from 45 px ahead of it to a
    # front edge slanting forward towards the top, padded on top of the cheek side, laced under the belly through a
    # perforated edge, six cartridge loops on the right side (empty, as in the photos)
    "CUFF": dict(rear=1090, front=430, edge=lambda px: interp(BELLY_PX, px) - 28 if px > 640
                 else PHOTO["comb"] + 150 + (interp(BELLY_PX, 640) - 28 - PHOTO["comb"] - 150) * (px - 430) / 210,
                 lace_px=[700, 790, 880, 970, 1050], loops=dict(px=[700, 745, 790, 835, 880, 925], py=470, side=-1,
                 r=4.6, len=0.36, rounds=False), pad=8.0, colour="plain", thick=3.0),
    # the shotgun's shell holder cheek pad (the same sweep: Tourbon's shotgun version, rifle_cheek_rest_.../09 on a
    # pump gun): a cuff with five 12 gauge shells upright in loops on the right side, red hulls, brass heads
    "SHELL": dict(rear=1090, front=440, edge=lambda px: interp(BELLY_PX, px) - 28 if px > 640
                  else PHOTO["comb"] + 150 + (interp(BELLY_PX, 640) - 28 - PHOTO["comb"] - 150) * (px - 440) / 200,
                  lace_px=[700, 790, 880, 970, 1050], loops=dict(px=[690, 760, 830, 900, 970], py=480, side=-1,
                  r=9.3, len=0.48, rounds=True), pad=8.0, colour="plain", thick=3.0),
    # nylon cheek rest (references/mosin_cheekpad/search/mosin_nagant_leather_cheek_riser/03, 05, 11, 12, 21;
    # cheekpad_strap/search/kalashnikov_.../03-05, 07, 13, 16, 20): a Cordura sleeve over the butt, shock-cord laced
    # under the belly, a Velcro panel with foam inserts raising the cheek side, a magazine pouch on the right
    "NYLON": dict(rear=1085, front=470, edge=lambda px: interp(BELLY_PX, px) - 30,
                  lace_px=[620, 720, 820, 920, 1020], pouch=(760, 1000, 330, 560), pad=12.0, colour="nylon",
                  thick=4.0, cord=True),
    # polymer cheek risers: a saddle over the comb with wings down both sides. AR: a snap-on A2 stock riser
    # (invented, the user's call 2026-12-11: no maker sells one for the A2 fixed stock that the sweep found);
    # HK: HK's clip-on cheek piece (hkparts / robertrtg pages: held by the stock's push-pin bushings: two pins a
    # side); P90 TR: Haga Defense's Gen 4 (fnspecialties: "raises the cheek weld by about an inch", 25 mm);
    # AUG: Tact-Wrap's Cordura cheek rest (nylon)
    "AR": dict(rear=1080, front=560, wing=0.2, rise=11.0, colour="polymer", thick=3.0),
    "HK": dict(rear=1085, front=520, wing=0.55, rise=9.0, colour="polymer", thick=3.0, pins=True),
    "P90": dict(rear=1070, front=610, wing=0.35, rise=25.0, colour="polymer", thick=3.0),
    "AUG": dict(rear=1070, front=560, wing=0.6, rise=12.0, colour="nylon", thick=4.0),
}


def design_g(st, mm, bm, spec):
    groups = []
    y0, y1 = st.y(spec["rear"]), st.y(spec["front"])
    colour = spec["colour"]
    if "edge" in spec:                               # wraps: cuff, shell holder, nylon
        pad = spec.get("pad", 0.0) * mm

        def lift(a, t):                               # padding on the cheek side's upper half, tapering at the ends
            d = (a - 40 + 180) % 360 - 180            # degrees from the cheek side's upper half (40 degrees)
            k = max(0.0, math.cos(math.radians(d) * 1.4))
            return pad * k * min(1.0, 6 * t, 6 * (1 - t))
        groups.append((colour, sheet_g(st, mm, bm, y0, y1, wrap_arc(st, spec["edge"]), spec["thick"], lift,
                                       step=2.0)))      # fine stations: the slanted front edge stays smooth
        rings, cords = [], []
        under_lacing(st, mm, bm, spec["lace_px"], spec["edge"], spec["thick"], not spec.get("cord"),
                     2.0 if spec.get("cord") else 3.0, rings, cords)
        groups += [("brass", rings), ("cord" if spec.get("cord") else "thong", cords)]
        if "loops" in spec:
            lp = spec["loops"]
            band, rounds, heads = [], [], []
            loops_on(st, mm, bm, lp["px"], lp["py"], lp["side"], lp["r"], lp["len"], spec["thick"], band,
                     rounds if lp["rounds"] else None, heads if lp["rounds"] else None)
            groups += [(colour, band), ("hull", rounds), ("brass", heads)]
        if "pouch" in spec:
            a0, a1, b0, b1 = spec["pouch"]
            pouch, flap = [], []
            box_on(st, mm, bm, a0, a1, b0, b1, -1, 14.0, pouch, lift_mm=spec["thick"])
            box_on(st, mm, bm, a0 - 4, a1 + 4, b0 - 4, b0 + (b1 - b0) * 0.35, -1, 2.0, flap,
                   lift_mm=spec["thick"] + 14.0)
            vel = []
            box_on(st, mm, bm, 640, 1000, 240, 430, +1, 1.2, vel, lift_mm=spec["thick"] + spec.get("pad", 0) * 0.9)
            groups += [(colour, pouch), ("velcro", flap), ("velcro", vel)]
    else:                                            # risers: a saddle with a raised top
        rise = spec["rise"] * mm

        def lift(a, t):
            k = max(0.0, math.cos(math.radians(a - 90)) ) ** 0.5 if 0 < a < 180 else 0.0
            e = min(1.0, 8 * t, 8 * (1 - t)) ** 0.5
            return rise * min(1.0, k * 1.6) * e
        ca, cb = st.comb(y0), st.comb(y1)
        hi_c = max(ca, cb)

        def top_line(y, t):                          # flat over the comb's higher end, rounded down at the ends
            e = min(1.0, 8 * t, 8 * (1 - t)) ** 0.5
            return hi_c + (spec["thick"] * mm + rise) * e - (1 - e) * rise
        groups.append((colour, sheet_g(st, mm, bm, y0, y1, saddle_arc(st, spec["wing"]), spec["thick"], lift,
                                       step=4.0, top=top_line)))
        if spec.get("pins"):
            pins = []
            for px in (spec["rear"] - 80, spec["front"] + 80):
                y = st.y(px)
                z = st.z(px, PHOTO["comb"] + spec["wing"] * 0.7 * (interp(BELLY_PX, px) - PHOTO["comb"]))
                for sd in (+1, -1):
                    p, nn = side_point(st, y, z, sd)
                    if p is not None:
                        cyl(bm, p + nn * spec["thick"] * mm * 0.5, nn, 2.5 * mm, spec["thick"] * mm + 1.0 * mm, pins,
                            seg=8)
            groups.append(("metal", pins))
    return groups


# ---- build ------------------------------------------------------------------------------------------------------
def build(gun, g):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=g["fbx"])
    objs = {o.name: o for o in set(bpy.data.objects) - before}
    body = objs[g["node"]]
    ys = [v.co.y for v in body.data.vertices]
    g = dict(g, mm=g.get("mm") or (max(ys) - min(ys)) / g["real"])
    st = Stock(body, g)
    mm = g["mm"]
    design = DESIGN_OF[gun]
    me = bpy.data.meshes.new(f"CHEEKPAD_{NODE[design]}_{gun}")
    o = bpy.data.objects.new(me.name, me)
    bpy.context.collection.objects.link(o)
    o.matrix_world = body.matrix_world.copy()
    bm = bmesh.new()
    kinds = {}
    if design == "UP1":
        groups = up1(st, mm, bm)
    elif design in DESIGN_SPECS:
        groups = design_g(st, mm, bm, DESIGN_SPECS[design])
    else:
        groups = [("leather", sheet(st, mm, bm)), ("panel", panel(st, mm, bm))]
        brass, laces = lacing(st, mm, bm)
        groups += [("brass", brass), ("thong", laces)]
    for kind, faces in groups:
        if kind in ("panel", "thong", "polymer", "plain", "nylon", "hull", "cord"):
            for f in faces:
                f.smooth = True
        else:
            for f in faces:
                f.smooth = False
    bm.faces.index_update()
    for kind, faces in groups:
        for f in faces:
            kinds[f.index] = kind
    bm.to_mesh(me)
    bm.free()
    uv_map(o, st, kinds)
    for ob in objs.values():
        bpy.data.objects.remove(ob)
    ps = [(v.co.x, v.co.y, -v.co.z) for v in me.vertices]
    lo, hi = [round(min(p[i] for p in ps), 5) for i in range(3)], [round(max(p[i] for p in ps), 5) for i in range(3)]
    print(gun, len(ps), "verts", lo, hi, "butt %.4f, s %.6f" % (st.butt_h, st.s))
    gl = [min(v[i] for v in st.verts) for i in range(3)], [max(v[i] for v in st.verts) for i in range(3)]
    cy = (lo[1] + hi[1]) / 2
    return o, dict(bounds=[lo, hi], gun_bounds=gl, fbx=g["fbx"], node=g["node"], tex=g["tex"], mm=mm,
                   pad_node=me.name, centre=[0.0, cy, (st.comb(cy) + st.belly(cy)) / 2])


def main():
    only = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    bpy.ops.wm.read_factory_settings(use_empty=True)
    texture()
    keep, info = [], {}
    if os.path.exists(BOUNDS) and only:
        info = json.load(open(BOUNDS))
    for gun, g in GUNS.items():
        if gun not in BUILT or (only and gun not in only):
            continue
        try:
            o, data = build(gun, g)
        except Exception as e:                       # one gun's stock that the rays cannot read stops only that gun
            import traceback
            traceback.print_exc()
            print("FAILED", gun, e)
            continue
        keep.append(o)
        info[gun] = data
    if only and os.path.exists(OUT):                 # keep the other guns' nodes
        before = set(bpy.data.objects)
        bpy.ops.import_scene.fbx(filepath=OUT)
        for ob in set(bpy.data.objects) - before:
            if ob.type == 'MESH' and ob.name.split("_", 2)[-1] not in only:
                keep.append(ob)
            else:
                bpy.data.objects.remove(ob)
    bpy.ops.object.select_all(action='DESELECT')
    for o in keep:
        o.select_set(True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    bpy.ops.export_scene.fbx(filepath=OUT, use_selection=True, object_types={'MESH'})
    print("wrote", OUT)
    with open(BOUNDS, "w") as fh:
        json.dump(info, fh, indent=2)
        fh.write("\n")
    print("wrote", BOUNDS)


main()
