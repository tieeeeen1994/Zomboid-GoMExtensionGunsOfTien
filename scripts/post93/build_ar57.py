"""AR-57 family on Guns of Marz's M4A1 lower (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/post93/build_ar57.py [-- GUN ...]

User, 2026-12-20 (TODO.md "AR-57 family"): the 5.7x28mm upper for AR-15 lowers that feeds from the P90's magazine
lying on top and drops its cases through the empty magazine well. Two guns (four were built first, two uppers x
two barrels; the user kept these):
    AR57      the original Rhineland Arms / AR57 LLC upper (2008; Picatinny rails top, sides, bottom), 12 in PDW
    AR57ULTC  Panzer Arms' ULT upper (M-LOK handguard), 16 in
GoM's M4A1 gives the lower receiver, A2 grip, trigger, buffer tube and M4 stock at its own size (the measuring
photo's gun has exactly those); its upper, carrying handle, bolt and everything ahead of the receiver are dropped.

Frame of the tables: (L, H) real mm on the measuring photo, references/ar57/o1_left.jpg (photo_edges.py "ar57": the
original 12 in PDW from its left, level, 1.961 px a mm from the lower's pins): L back from the brake's tip, H up with
the bore at 100. To GoM: `Y(L)` real mm ahead of the pivot pin, stretched 1.057 behind it (GoM's lower is that much
longer between its pins: 171.1 mm against the real 161.9), `Z(H)` real mm about GoM's bore.
Widths have no level top view: the tray holds our 46 mm magazine (so 51 mm outside), the receiver is GoM's lower's
width; the rest is by eye from the 3/4 photos (docs/ar57_coverage.md).

Writes per gun (P = Contents/mods/GoMExtensionGunsOfTienPost93/42/media):
    P/models_X/weapons/firearms/GunsOfTienPost93_<GUN>.fbx   <GUN>_BODY (sights up), _BODY_FD (folded), _BOLT (a block seen through the magazine
                                                             well, where the cases drop), _HANDLE (the folding
                                                             charging handle on the right), _STOCK (GoM's M4 stock)
    scripts/post93/<gun>_points.json
The guns keep GoM's M4A1 texture (weapons/firearms/assault_rifles/M4A1).
"""

import json
import os
import re
import sys

import bmesh
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import build_sr25 as sr  # noqa: E402
import build_mk11 as mk  # noqa: E402
import build_hk416 as hk  # noqa: E402

ROOT = sr.ROOT
P93 = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
R = sr.R

# user, 2026-12-20, on the first sheet of four (two uppers x two barrels): "Drop AR57C and AR57ULT"
GUNS = {"AR57": ("quad", 12), "AR57ULTC": ("ult", 16)}
# Flip-up sights (user, the same day: "why are there no iron sights?"): the upper ships with bare rails, the front
# riser's short rail being there for a front sight; owners' and the LE AR57 PDW's photos show a folding pair
# (references/ar57/search/ar57_pdw_5_7x28_rifle_left_side/08, .../ar_five_seven_upper_receiver_p90_magazine_top_view/
# 20). A generic pair, not a named make (a guess): L of each base's front and its rail's crossbar tops (H); the line
# of sight 30 mm over the rear rail, clear of the magazine. Up in <GUN>_BODY, folded in <GUN>_BODY_FD (any optic:
# IronSights.lua)
SIGHTS = {"quad": {"front": (93.0, 141.7), "rear": (533.0, 139.7)},
          "ult": {"front": (104.0, 138.0), "rear": (533.0, 136.0)}}
SIGHT_LINE = 30.0

# GoM's M4A1 lower: its pins (mm ahead of / over the grip origin, read off the mesh) and the photo's
PIVOT_Y, TAKEDOWN_Y = 211.35, 40.25
PIVOT_L, TAKEDOWN_L = 347.8, 509.7
STRETCH = (PIVOT_Y - TAKEDOWN_Y) / (TAKEDOWN_L - PIVOT_L)
DARK = (0.504, 0.598, 0.527, 0.621)        # a near-black patch of GoM's M4A1 texture (windows, slots, holes)

# the P90's magazine (main mod's 57x28Magazine50_P90: 271 x 46 x 24.1 mm, origin at its front end's bottom, lying back)
MAG_LEN, MAG_HALF = 271.0, 23.0
MAG_L, TRAY_H = 133.6, 115.6               # its front end against the catch; the tray's floor (its top at the rail's)
TRAY_HALF, WALL = 23.5, 2.0                # the tray's inside half width and its side walls (top H 120)
RECV_BOT = 80.5                            # the upper's underside, inside the lower as GoM's own upper's (z 22.9): at
                                           # the photo's seam (H 85-87) gap_scan.py found slits over the pivot and
                                           # the takedown pin
RECV_HALF = 14.5                           # the upper where it sits on GoM's lower (13.5)
BOTTOM_OUT = 21.2                          # the bottom rail's spine under the bore (crossbar faces at H 71.8)
RAIL_OUT = 32.7                            # the top rails' spine over the bore (crossbar tops at H 139.7)
ULT_RAIL_OUT = 29.0                        # the ULT's top rails (crossbar tops at H 136 on photo u1)
ULT_MUZZLE = -84.0                         # the ULT 16 in's brake tip (photo u1)
HANDLE_TRAVEL = 50.0                       # a guess: no photo shows the handle drawn back


def Y(L):
    return PIVOT_Y + (PIVOT_L - L) * (1.0 if L <= PIVOT_L else STRETCH)


def gom_points(model):
    text = open(f"{sr.GOM}/scripts/MarzWeapons/models/weapons/assault_rifles.txt", encoding="utf-8").read()
    m = re.search(r"\bmodel\s+%s\s*\{(.*?)\n    \}" % model, text, re.S)
    out = {}
    for a in re.finditer(r"attachment\s+(\w+)\s*\{(.*?)\}", m.group(1), re.S):
        off = [float(x) for x in re.search(r"offset\s*=\s*([-\d. ]+),", a.group(2)).group(1).split()]
        rot = [float(x) for x in re.search(r"rotate\s*=\s*([-\d. ]+),", a.group(2)).group(1).split()]
        out[a.group(1)] = {"offset": off, "rotate": rot}
    return out


def flat_patch(bm, uv, comp, factor=1.0):
    """A flat patch of GoM's texture as bright as the island: the mean texel under its faces' middles as a neutral
    grey, then the most even, least coloured 8 px block of the texture nearest to it (sr.uv_patch takes one face's box, which on the M4A1's busy
    256 px atlas landed on a shadow: the upper came out as dark as the window patch)."""
    import numpy as np
    img = bpy.data.images.load(f"{sr.GOM}/textures/weapons/firearms/assault_rifles/M4A1.png", check_existing=True)
    w, h = img.size
    px = np.array(img.pixels[:]).reshape(h, w, 4)[..., :3]          # row 0 = the bottom, as UV v
    cols = []
    for f in {f for v in comp for f in v.link_faces}:
        u = sum((l[uv].uv.x for l in f.loops)) / len(f.loops)
        v = sum((l[uv].uv.y for l in f.loops)) / len(f.loops)
        cols.append(px[min(h - 1, int(v % 1.0 * h)), min(w - 1, int(u % 1.0 * w))])
    return grey_patch(float(np.mean(np.array(cols))) * factor, px)     # its mean brightness, neutral


def grey_patch(level, px=None):
    """The most even, least coloured 8 px block of GoM's M4A1 texture nearest to the grey `level` (0..1)."""
    import numpy as np
    if px is None:
        img = bpy.data.images.load(f"{sr.GOM}/textures/weapons/firearms/assault_rifles/M4A1.png", check_existing=True)
        px = np.array(img.pixels[:]).reshape(img.size[1], img.size[0], 4)[..., :3]
    h, w = px.shape[:2]
    target = np.full(3, level)
    best, score = None, 1e9
    n = 8
    for by in range(0, h, n):
        for bx in range(0, w, n):
            blk = px[by:by + n, bx:bx + n].reshape(-1, 3)
            m = blk.mean(0)
            sc = float(np.abs(m - target).sum() + 4.0 * blk.std(0).sum() + 3.0 * (m.max() - m.min()))
            if sc < score:
                best, score = (bx, by), sc
    bx, by = best
    print("patch for", [round(float(c), 3) for c in target], "at", best, "score %.3f" % score)
    return (bx + 1.5) / w, (by + 1.5) / h, (bx + n - 1.5) / w, (by + n - 1.5) / h


class Kit:
    """Drawing in the photo's (L, H) frame on one bmesh."""

    def __init__(self, bm, uv, bore, groove=None):
        self.bm, self.uv, self.B, self.groove = bm, uv, bore, groove      # groove: the rails' spine paint

    def Y(self, L):
        return Y(L)

    def Z(self, H):
        return self.B + H - 100.0

    def box(self, patch, La, Lb, Ha, Hb, xa, xb):
        ya, yb = self.Y(La), self.Y(Lb)
        sr.box(self.bm, self.uv, patch, ((xa + xb) / 2.0, (ya + yb) / 2.0, (self.Z(Ha) + self.Z(Hb)) / 2.0),
               (abs(xb - xa), abs(ya - yb), Hb - Ha))

    def prism(self, patch, section, La, Lb):
        """section [(x, H)], convex."""
        ya, yb = sorted((self.Y(La), self.Y(Lb)))
        mk.prism(self.bm, self.uv, patch, [(x, self.Z(h)) for x, h in section], ya, yb)

    def loft(self, patch, cols, chamfer):
        """cols [(L, H_top, H_bot, half)]."""
        hk.loft(self.bm, self.uv, patch, sorted((self.Y(L), self.Z(t), self.Z(b), w) for L, t, b, w in cols), chamfer)

    def rail(self, patch, La, Lb, side, centre_h, base_out, teeth_out=None):
        """mk.rail with the spine in the darker `groove` paint, so the slots read from the side."""
        ya, yb = sorted((self.Y(La), self.Y(Lb)))
        c = self.B if side in ("top", "bottom") else self.Z(centre_h)

        def section(prof, out0):
            pts = []
            for u, t in prof:
                o = out0 + t
                pts.append({"top": (u, c + o), "bottom": (-u, c - o), "left": (o, c - u), "right": (-o, c + u)}[side])
            return pts
        mk.prism(self.bm, self.uv, self.groove or patch, section(mk.SPINE, base_out), ya, yb)
        y = ya + 4.0
        while y + mk.TOOTH_LEN <= yb - 2.0:
            mk.prism(self.bm, self.uv, patch, section(mk.CROSSBAR, base_out + mk.RAIL_BASE[1]), y, y + mk.TOOTH_LEN)
            y += mk.PITCH

    def lathe(self, patch, profile, seg=20):
        """profile [(L, r)] about the bore, from the rear forward."""
        sr.lathe(self.bm, self.uv, patch, self.B, [(self.Y(L), r) for L, r in profile], seg=seg)

    def disc(self, patch, x, L, H, r, out=0.4):
        s = 1.0 if x > 0 else -1.0
        sr.lathe_x(self.bm, self.uv, patch, (x - s * 0.2, self.Y(L), self.Z(H)), [(0.0, r), (s * (out + 0.2), r)], seg=12)


def strip_lower(bm, comps):
    """GoM's M4A1 body down to its lower: everything of the upper receiver (over the lower's deck, ahead of the
    buffer tube), the open dust cover and the barrel group goes. Returns the texture islands needed first."""
    drop = []
    for c in comps:
        ys = [sr.gy(v) for v in c]
        zs = [sr.gz(v) for v in c]
        xs = [v.co.x / R for v in c]
        upper = min(zs) >= 22.5 and max(ys) > 14.0
        cover = max(xs) < -15.0 and 110.0 < min(ys) and max(ys) < 205.0 and 5.0 < min(zs) and len(c) > 100
        if upper or cover or min(ys) >= 212.0:
            drop.append(c)
    return drop


def quad_upper(k, black, steel):
    """The original upper (photo o1; o2 and the 3840 px close-ups for what a side view cannot give)."""
    T = TRAY_H
    out = TRAY_HALF + WALL
    # the receiver: the narrow part on the lower, the rear block with its rounded tail, the shelf under the rail
    k.prism(black, mk.chamfered(-RECV_HALF, RECV_HALF, RECV_BOT, 106.0, 2.0), 321.0, 402.0)
    k.loft(black, [(400.0, 120.0, RECV_BOT, RECV_HALF), (512.0, 120.0, RECV_BOT, RECV_HALF),
                   (519.0, 119.0, 82.0, RECV_HALF), (525.0, 116.0, 90.0, RECV_HALF),
                   (533.0, 114.0, 92.0, RECV_HALF - 2.0)], 2.0)     # ... on into GoM's buffer ring (no slit before it)
    top = 100.0 + RAIL_OUT
    k.loft(black, [(405.0, top, 119.0, 10.6), (527.0, top, 119.0, 10.6), (538.0, top, 124.0, 10.6),
                   (548.0, top, 129.5, 10.6)], 1.0)
    k.rail(black, 548.0, 407.0, "top", None, RAIL_OUT)
    ya, yb = sorted((Y(548.0), Y(407.0)))
    y = ya + 4.0 + mk.TOOTH_LEN / 2.0
    while y < yb - 4.0:                       # the round lightening holes along the rail's base, one under each crossbar
        for s in (-1.0, 1.0):
            sr.lathe_x(k.bm, k.uv, DARK, (s * 7.6, y, k.Z(top + 1.5)), [(0.0, 1.6), (s * 0.5, 1.6)], seg=10)
        y += mk.PITCH
    for s in (-1.0, 1.0):                     # the charging handle's slot in the shelf (the handle is its own node)
        k.box(DARK, 419.0, 447.0, 121.0, 130.5, s * 10.5, s * 10.9)
        # the groove under the shelf
        k.box(DARK, 432.0, 524.0, 112.5, 115.0, s * (RECV_HALF - 0.1), s * (RECV_HALF + 0.3))
    # the strap screwed along the left side, its wider rear end, three screws
    k.box(black, 335.0, 490.0, 91.0, 100.0, RECV_HALF - 0.5, RECV_HALF + 0.9)
    k.box(black, 477.0, 492.0, 89.0, 101.5, RECV_HALF - 0.5, RECV_HALF + 1.2)
    for L in (345.0, 439.0, 484.5):
        k.disc(steel, RECV_HALF + 1.2, L, 95.5, 2.2)
    # the tray's rear: the wide plate over the receiver's front, cut away at the feed tower, whose round seat shows
    k.prism(black, [(RECV_HALF, 88.0), (out, 96.0), (out, T), (-out, T), (-out, 96.0), (-RECV_HALF, 88.0)], 323.0, 363.5)
    rear = Y(MAG_L) - MAG_LEN
    sr.lathe_z(k.bm, k.uv, steel, (0.0, rear + 24.0, k.Z(104.0)), [(0.0, 17.5), (T - 104.0, 17.5)], seg=24)
    # the handguard: an octagon under the tray's floor, the two tray walls, the nose
    body = [(11.0, 79.0), (out, 96.0), (out, T), (-out, T), (-out, 96.0), (-11.0, 79.0)]
    k.prism(black, body, 325.0, 77.0)
    k.prism(black, [(x * 0.92, 100.0 + (h - 100.0) * 0.92) for x, h in body], 78.0, 71.5)
    for s in (-1.0, 1.0):
        k.prism(black, [(s * TRAY_HALF, T - 1.0), (s * out, T - 1.0), (s * out, 120.0), (s * TRAY_HALF, 120.0)][::int(s)],
                361.0, 131.0)
        k.rail(black, 300.0, 88.0, "left" if s > 0 else "right", 106.5, out)
        tooth = out + mk.RAIL_BASE[1] + mk.RAIL_TOOTH[1]
        for L0 in (96.0, 136.5, 177.0, 217.5, 258.0):          # the oval windows through the side rails
            k.box(DARK, L0, L0 + 32.0, 103.0, 110.5, s * (out - 0.5), s * (tooth + 0.2))
        k.box(black, 303.0, 323.0, 97.0, 116.0, s * (out - 0.5), s * (out + 6.0))     # the plain pad behind each rail
        # the lower row of ovals, on the chamfer between the side and the bottom
        def cx(h):
            return 11.0 + (h - 79.0) * (out - 11.0) / 17.0
        nx, nh = 0.74, -0.67
        for La, Lb in ((82.0, 108.0), (117.0, 149.0), (157.0, 190.0), (198.0, 230.0), (239.0, 272.0), (280.0, 312.0)):
            sec = [(cx(87.0), 87.0), (cx(93.5), 93.5), (cx(93.5) + nx * 0.4, 93.5 + nh * 0.4),
                   (cx(87.0) + nx * 0.4, 87.0 + nh * 0.4)]
            k.prism(DARK, [(s * x, h) for x, h in sec][::int(s)], La, Lb)
    k.rail(black, 302.0, 80.0, "bottom", None, BOTTOM_OUT)
    k.box(black, 297.5, 346.0, 72.0, 86.5, -9.0, 9.0)
    # the front riser with its short rail, the magazine catch behind it
    # (its rail stands 2 mm over the rear one in the photo; crossbars at L 95, 105, 115, 125)
    k.loft(black, [(77.0, 115.5, T - 1.0, 17.0), (84.0, 124.5, T - 1.0, 17.0), (91.0, top + 2.0, T - 1.0, 17.0),
                   (131.0, top + 2.0, T - 1.0, 17.0)], 5.0)
    k.rail(black, 131.65, 89.0, "top", None, RAIL_OUT + 2.0)
    k.box(black, 127.5, 133.4, T - 1.0, 144.0, -8.0, 8.0)
    return {"top": k.B + RAIL_OUT + mk.RAIL_BASE[1] + mk.RAIL_TOOTH[1],
            "bottom": k.B - BOTTOM_OUT - mk.RAIL_BASE[1] - mk.RAIL_TOOTH[1],
            # 1.2 mm inside the side rails' crossbar faces: GoM's lights and lasers floated 0.6-0.8 x 0.001 off
            # them with the HK416's relations (fit_audit.py, 2026-12-20; GoM's own sit 0.3-1.0 in)
            "side": out + mk.RAIL_BASE[1] + mk.RAIL_TOOTH[1] - 1.2, "side_h": k.Z(106.5), "hg_front": 75.0,
            "foregrip_L": 230.0, "bipod_L": 135.0, "light_L": 150.0}


def ult_upper(k, black, steel):
    """Panzer Arms' ULT upper (photo u1: references/ar57/u1_ult_right.jpg, the 16 in upper from its right, level,
    3.454 px a mm from the rear rail's pitch, the same (L, H) frame through its pivot lug and bore). The receiver
    and tray are the original's; the rails sit 3.7 mm lower, the handguard is a slim M-LOK one (slots on the side
    and on the slanting lower flank, a short rail under it) and the charging handle is a knob on top."""
    T = TRAY_H
    out = TRAY_HALF + WALL
    k.prism(black, mk.chamfered(-RECV_HALF, RECV_HALF, RECV_BOT, 106.0, 2.0), 321.0, 402.0)
    k.loft(black, [(400.0, 120.0, RECV_BOT, RECV_HALF), (512.0, 120.0, RECV_BOT, RECV_HALF),
                   (519.0, 119.0, 82.0, RECV_HALF), (525.0, 116.0, 90.0, RECV_HALF),
                   (533.0, 114.0, 92.0, RECV_HALF - 2.0)], 2.0)     # ... on into GoM's buffer ring (no slit before it)
    top = 100.0 + ULT_RAIL_OUT
    k.loft(black, [(405.0, top, 119.0, 10.6), (527.0, top, 119.0, 10.6), (538.0, top, 121.0, 10.6),
                   (548.0, top, 125.0, 10.6)], 1.0)
    k.rail(black, 548.0, 427.0, "top", None, ULT_RAIL_OUT)
    for i in range(12):                       # the small holes along the shelf, under the rail
        for s in (-1.0, 1.0):
            k.disc(DARK, s * 10.6, 430.0 + 10.0 * i, 126.5, 0.9)
    # the right side: the long bright bar with its catch, the small window over the well
    k.box(steel, 432.0, 498.0, 100.5, 102.5, -RECV_HALF + 0.3, -RECV_HALF - 0.7)
    k.box(steel, 413.0, 430.0, 94.5, 98.0, -RECV_HALF + 0.3, -RECV_HALF - 0.4)
    k.prism(black, [(RECV_HALF, 88.0), (out, 96.0), (out, T), (-out, T), (-out, 96.0), (-RECV_HALF, 88.0)], 323.0, 363.5)
    rear = Y(MAG_L) - MAG_LEN
    sr.lathe_z(k.bm, k.uv, steel, (0.0, rear + 24.0, k.Z(104.0)), [(0.0, 17.5), (T - 104.0, 17.5)], seg=24)
    # the handguard: upright sides down to the ridge at H 104.5, then slanting in to a 24 mm flat bottom
    body = [(12.0, 79.0), (out, 104.5), (out, T), (-out, T), (-out, 104.5), (-12.0, 79.0)]
    k.prism(black, body, 325.0, 88.0)
    k.prism(black, [(x * 0.8, 100.0 + (h - 100.0) * 0.85) for x, h in body], 89.0, 78.0)

    def cx(h):
        return 12.0 + (h - 79.0) * (out - 12.0) / 25.5
    nx, nh = 0.884, -0.468
    for s in (-1.0, 1.0):
        k.prism(black, [(s * TRAY_HALF, T - 1.0), (s * out, T - 1.0), (s * out, 120.0), (s * TRAY_HALF, 120.0)][::int(s)],
                361.0, 131.0)
        for La in (94.0, 133.0, 172.0, 211.0, 250.0, 289.0):            # M-LOK slots on the side
            k.box(DARK, La, La + 32.0, 107.0, 113.0, s * (out - 0.5), s * (out + 0.4))
        for La in (102.0, 141.0, 180.0, 220.0, 259.0):                 # ... and on the lower flank
            sec = [(cx(93.0), 93.0), (cx(99.0), 99.0), (cx(99.0) + nx * 0.4, 99.0 + nh * 0.4),
                   (cx(93.0) + nx * 0.4, 93.0 + nh * 0.4)]
            k.prism(DARK, [(s * x, h) for x, h in sec][::int(s)], La, La + 32.0)
    for La in (180.0, 220.0, 259.0):                                   # ... and under it
        k.box(DARK, La, La + 32.0, 78.6, 79.4, -3.5, 3.5)
    # the nose block with its short rail (five holes along its base), the magazine catch; the short rail under the nose
    ftop = 100.0 + ULT_RAIL_OUT + 2.0
    k.loft(black, [(88.0, 118.0, T - 1.0, 15.0), (100.0, ftop, T - 1.0, 15.0), (131.0, ftop, T - 1.0, 15.0)], 4.0)
    k.rail(black, 131.65, 101.0, "top", None, ULT_RAIL_OUT + 2.0)
    k.box(black, 127.5, 133.4, T - 1.0, 144.0, -8.0, 8.0)
    k.box(black, 88.0, 127.0, 80.5, 88.0, -9.0, 9.0)
    # the bottom rail: the photo has it under the nose (L 127-89); on the front of the three M-LOK slots there instead,
    # so its foregrip is under the left hand of GoM's rifle foregrip hold (user, 2026-12-24)
    k.rail(black, 215.0, 177.0, "bottom", None, 19.0)
    for i in range(5):
        for s in (-1.0, 1.0):
            k.disc(DARK, s * 15.0, 104.0 + 6.5 * i, 128.0, 1.1)
            k.disc(DARK, s * 9.0, 91.0 + 7.7 * i, 86.5, 1.1)
    k.box(black, 300.0, 346.0, 76.0, 86.5, -9.0, 9.0)
    return {"top": k.B + ULT_RAIL_OUT + mk.RAIL_BASE[1] + mk.RAIL_TOOTH[1],
            "bottom": k.B - 19.0 - mk.RAIL_BASE[1] - mk.RAIL_TOOTH[1],
            "side": out + 2.0, "side_h": k.Z(110.0), "hg_front": 78.0,
            "foregrip_L": 196.0, "bipod_L": 196.0, "light_L": 150.0}


def brake(k, steel, m, r_barrel, r, length, ports):
    """A plain ported brake from the muzzle tip L = m back `length`."""
    k.lathe(steel, [(m + length, r_barrel), (m + length, r), (m + 2.0, r), (m, r - 1.5), (m, 3.0)])
    for i in range(ports):
        for s in (-1.0, 1.0):
            k.disc(DARK, s * (r - 0.1), m + 9.0 + 9.0 * i, 100.0, r * 0.27)


def barrel(k, steel, upper):
    """The original 12 in: the photo's barrel and three-port brake. The ULT 16 in: its thin barrel and small
    three-port brake (photo u1). Returns (canon L, muzzle L)."""
    if upper == "ult":
        m = ULT_MUZZLE
        k.lathe(steel, [(330.0, 7.3), (m + 41.0, 7.3), (m + 41.0, 3.0)])
        brake(k, steel, m, 7.3, 8.3, 42.0, 3)
        return m + 42.0, m
    # (photo_edges: collar r 10.4 to L 58, the thick rear section r 13.6 to L 34, the ported front r 11.2)
    k.lathe(steel, [(330.0, 9.0), (72.0, 9.0), (72.0, 10.4), (58.0, 10.4), (58.0, 13.6), (34.0, 13.6),
                    (34.0, 11.2), (2.0, 11.2), (0.0, 9.0), (0.0, 3.0)])
    for L in (27.0, 18.0, 9.0):
        for s in (-1.0, 1.0):
            k.disc(DARK, s * 11.1, L, 100.0, 2.8)
    # `canon` at the step between the brake's two sections: GoM's and our muzzle parts (r 13.4, 52-58 mm) then
    # sleeve its ported front and leave the thick rear as a collar; at the collar's rear (L 72) the brake hid them
    # whole (muzzle_fit_audit.py, 2026-12-20)
    return 34.0, 0.0


def add_sights(k, black, upper, up):
    """The folding sights, up (a post between two wings on the front riser's rail, an aperture plate at the rear
    rail's end) or folded (each a low block on its rail: the rear one 3 mm, under every GoM optic's body as the
    HK416's). User, 2026-12-20: "if they're foldable, let it fold" (for an hour the optic body had none: "when there
    is sight or scope, iron sight should be gone" meant out of the way, not off the gun)."""
    (fl, ft), (rl, rt) = SIGHTS[upper]["front"], SIGHTS[upper]["rear"]
    line = rt + SIGHT_LINE
    if not up:
        k.box(black, fl, fl + 14.0, ft - 1.0, ft + 4.0, -7.0, 7.0)
        k.box(black, fl + 14.0, fl + 30.0, ft - 0.5, ft + 2.5, -6.0, 6.0)        # the leaf lying back on the rail
        k.box(black, rl, rl + 14.0, rt - 1.0, rt + 3.0, -7.0, 7.0)
        return
    c = fl + 7.0
    k.box(black, fl, fl + 14.0, ft - 1.0, ft + 8.0, -7.0, 7.0)
    for s in (-1.0, 1.0):
        k.box(black, c - 3.5, c + 3.5, ft + 7.0, line + 3.0, s * 4.2, s * 6.4)
    k.box(black, c - 1.0, c + 1.0, ft + 7.0, line, -0.9, 0.9)
    c = rl + 7.0
    k.box(black, rl, rl + 14.0, rt - 1.0, rt + 8.0, -7.0, 7.0)
    k.box(black, c - 1.6, c + 1.6, rt + 7.0, line + 4.5, -6.2, 6.2)
    k.box(DARK, c - 1.8, c + 1.8, line - 2.2, line + 2.2, -2.2, 2.2)             # the aperture, through the plate


def build(gun):
    upper = GUNS[gun][0]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=f"{sr.GOM}/models_X/weapons/firearms/M4A1.fbx")
    objs = {o.name.split(".")[0]: o for o in set(bpy.data.objects) - before if o.type == 'MESH'}
    body = objs["M4A1_BODY"]
    bm = bmesh.new()
    bm.from_mesh(body.data)
    uv = bm.loops.layers.uv.active
    comps = sr.islands(bm)
    ahead = [c for c in comps if min(sr.gy(v) for v in c) >= 212.0]
    brl = max((c for c in ahead if max(v.co.x for v in c) / R < 12.0),
              key=lambda c: max(sr.gy(v) for v in c) - min(sr.gy(v) for v in c))
    zs = [sr.gz(v) for v in brl]
    B = (min(zs) + max(zs)) / 2.0
    # the upper is painted as GoM's lower receiver (one anodised colour): its rear half's island
    recv = next(c for c in comps if min(sr.gz(v) for v in c) < -5.0 and max(sr.gz(v) for v in c) < 31.0
                and min(sr.gy(v) for v in c) < 12.0 and max(sr.gy(v) for v in c) > 130.0)
    steel, black, groove = flat_patch(bm, uv, brl), flat_patch(bm, uv, recv), flat_patch(bm, uv, recv, 0.6)
    bmesh.ops.delete(bm, geom=[v for c in strip_lower(bm, comps) for v in c], context='VERTS')
    old = set(bm.faces)
    k = Kit(bm, uv, B, groove)
    f = (quad_upper if upper == "quad" else ult_upper)(k, black, steel)
    canon, muzzle = barrel(k, steel, upper)
    bmesh.ops.recalc_face_normals(bm, faces=[x for x in bm.faces if x not in old])
    out = []
    for name, up in (("_BODY", True), ("_BODY_FD", False)):        # the sights up, and folded under an optic
        b2 = bm.copy()
        old2 = set(b2.faces)
        add_sights(Kit(b2, b2.loops.layers.uv.active, B, groove), black, upper, up)
        bmesh.ops.recalc_face_normals(b2, faces=[x for x in b2.faces if x not in old2])
        me = bpy.data.meshes.new(gun + name)
        b2.to_mesh(me)
        b2.free()
        for mat in body.data.materials:
            me.materials.append(mat)
        out.append(bpy.data.objects.new(gun + name, me))
    bm.free()
    # the bolt: a block over the magazine well (the cases drop through it); the handle: a knob and its folding
    # paddle on the shelf's right side
    for name, parts in (("_BOLT", [("box", steel, 352.0, 392.0, 84.0, 94.0, -8.0, 8.0)]),
                        ("_HANDLE", [("box", steel, 426.0, 437.0, 121.5, 130.0, -10.0, -15.0),
                                     ("box", black, 424.0, 446.0, 119.5, 132.0, -15.0, -18.0)] if upper == "quad" else
                                    [("box", black, 424.0, 432.0, 127.0, 139.0, -5.0, -13.0)])):
        m2 = bpy.data.meshes.new(gun + name)
        b2 = bmesh.new()
        u2 = b2.loops.layers.uv.new("UVMap")
        k2 = Kit(b2, u2, B)
        for _, patch, La, Lb, Ha, Hb, xa, xb in parts:
            k2.box(patch, La, Lb, Ha, Hb, xa, xb)
        bmesh.ops.recalc_face_normals(b2, faces=b2.faces)
        b2.to_mesh(m2)
        b2.free()
        for mat in body.data.materials:
            m2.materials.append(mat)
        out.append(bpy.data.objects.new(gun + name, m2))
    for o in out:
        o.matrix_world = body.matrix_world.copy()
        bpy.context.scene.collection.objects.link(o)
    st = objs["M4A1_STOCK"]
    st.name = st.data.name = gun + "_STOCK"
    out.append(st)
    for o in set(bpy.data.objects) - before:
        if o not in out:
            bpy.data.objects.remove(o)
    return out, f, B, canon, muzzle


def g(v):
    return round(v * R, 4) + 0.0


def points(gun, f, B, canon, muzzle):
    gom = gom_points("M4A1")
    k = Kit(None, None, B)
    pts = {n: gom[n] for n in ("bolt_fired", "world", "stock_folded")}
    side, sh = f["side"], f["side_h"]
    pts.update({
        "muzzle": {"offset": [0.0, g(Y(muzzle)), g(B)], "rotate": [-90.0, 0.0, -180.0]},
        "canon": {"offset": [0.0, g(Y(canon)), g(B)], "rotate": [0.0, 0.0, 0.0]},
        "magazine": {"offset": [0.0, g(Y(MAG_L)), g(k.Z(TRAY_H))], "rotate": [0.0, 0.0, 0.0]},
        "stock": {"offset": [0.0, 0.0, 0.0], "rotate": [0.0, 0.0, 0.0]},
        "handle_back": {"offset": [0.0, g(-HANDLE_TRAVEL), 0.0], "rotate": [0.0, 0.0, 0.0]},
        # GoM's optics over the rear rail's middle; the HK416's relations for parts on rails
        "scope": {"offset": [0.0, g(Y(470.0)), round(g(f["top"]) - 0.0032, 4)], "rotate": [0.0, 0.0, 0.0]},
        "foregrip": {"offset": [0.0, g(Y(f["foregrip_L"])), round(g(f["bottom"]) + 0.003, 4)], "rotate": [0.0, 0.0, 0.0]},
        "bipod": {"offset": [0.0, g(Y(f["bipod_L"])), round(g(f["bottom"]) + 0.003 - 0.0044, 4)],
                  "rotate": [0.0, 0.0, 0.0]},
        "light_left": {"offset": [round(g(side) + 0.0007, 4), g(Y(f["light_L"])), g(sh)], "rotate": [0.0, 0.0, 0.0]},
        "laser_right": {"offset": [round(-g(side) - 0.0018, 4), g(Y(f["light_L"])), round(g(sh) - 0.0008, 4)],
                        "rotate": [0.0, 0.0, 0.0]},
    })
    length = 760.0 - muzzle
    pts["_extras"] = {"bore_mm": round(B, 2), "k": R, "upper": GUNS[gun][0], "barrel_in": GUNS[gun][1],
                      "rail_faces_mm": {n: round(v, 2) for n, v in f.items()}, "canon_L": round(canon, 1),
                      "muzzle_L": round(muzzle, 1), "length_mm": round(length, 1),
                      "pivot": [PIVOT_L, PIVOT_Y], "stretch": round(STRETCH, 4),
                      "photo_map": "y = 211.35 + (347.8 - L) [x 1.0568 behind the pivot], z = bore + H - 100"}
    return pts


def main():
    if sr.GOM is None:
        sys.exit("Guns of Marz not found")
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for gun in (args or list(GUNS)):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        objs, f, B, canon, muzzle = build(gun)
        pts = points(gun, f, B, canon, muzzle)
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs:
            o.select_set(True)
        path = os.path.join(P93, "models_X/weapons/firearms/GunsOfTienPost93_%s.fbx" % gun)
        bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'MESH'})
        with open(os.path.join(HERE, gun.lower() + "_points.json"), "w") as fh:
            json.dump(pts, fh, indent=2)
            fh.write("\n")
        print("wrote", path, json.dumps(pts["_extras"]))


if __name__ == "__main__":
    main()
