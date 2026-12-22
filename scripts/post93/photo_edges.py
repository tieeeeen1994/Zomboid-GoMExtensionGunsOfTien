"""Outline of a gun in its measuring photo, in its builder's (L, H) mm, and of a render framed as that photo beside it
(Pillow, numpy). mk14_edges.py for any photo in PHOTOS: studio photos on white or with an alpha channel.

    python -I scripts/post93/photo_edges.py PHOTO L0 L1 STEP [H0 H1] [RENDER.png] [--rows] [--diff MM] [--poly]

PHOTO: a key of PHOTOS. Frame: L mm back from the photo's X0 column (muzzle towards -L), H mm up with the bore at
H 100 on row Y0; `dir` +1 when the muzzle is on the photo's left (L grows with x), -1 on its right.
Per column (or per row with --rows): the photo's foreground runs, then the render's (alpha), as H (or L) intervals.
--diff MM: only the columns (rows) whose outermost edges differ by more than MM.
--poly (columns only): the outermost top and bottom edge per column as two Python lists, to paste into a builder.
RENDER is framed as the photo (the gun's render_*.py `*_photo` view); `mirror` flips it when the review scene shows
the gun's other side.
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PHOTOS = {
    # the Army's XM5 / XM7 photo (PEO Soldier, 2022): left side, suppressor fitted; 2.0126 px a mm from the top rail's
    # pitch (FFT over 50 teeth); 918 mm long against the published 36 in with suppressor
    "m7": {"file": "references/m7/m1_army_left.png", "s": 2.0126, "x0": 411.0, "y0": 113.25, "dir": 1, "mask": "white", "mirror": True},
    # SIG's own photo of the 16 in MCX-SPEAR: left side, 8.18 px a mm, levelled and scaled to 4.0 (same receiver,
    # stock, grip and controls as the M7; a longer handguard and barrel)
    "spear16": {"file": "references/m7/s1_left_4px.png", "s": 4.0, "x0": 415.0, "y0": 226.5, "dir": 1, "mask": "alpha"},
    # SIG's photo of the 13 in MCX-SPEAR (sigsauer.com mcx-spear-web-13r-2.jpg): the RIGHT side, muzzle right, 1.1868 px
    # a mm from the rail; the M7's right side (port, dust cover, controls)
    "m7r": {"file": "references/m7/r1_sig13_right.jpg", "s": 1.1868, "x0": 907.0, "y0": 333.0, "dir": -1, "mask": "white", "mirror": True},
    # the XM8 carbine (Task & Purpose / SIG, 2026): the RIGHT side, muzzle right, short SLX fitted. The rail's pitch
    # gives 2.2434 px a mm, but the magazine-to-grip span then reads 1.6 % long and the handguard 69.5 mm tall against
    # M1's 68.5 (the rail is nearer the camera): 2.27 fits both. L in the M7's frame, x0 from the grip's rear
    "m8": {"file": "references/m8/x1_xm8_right.png", "s": 2.27, "x0": 1708.7, "y0": 121.6, "dir": -1, "mask": "white", "mirror": True},
    # the Army's M250 photo (Commons File:M250 Automatic Rifle.jpg, Todd Mozes, public domain): the RIGHT side, muzzle
    # right, turned 5.8 degrees level; 3.42 px a mm from 8 pitches of the handguard's top rail (the receiver's rivets,
    # 40.0 mm apart on the level 2022 photo, give 3.41); 1068 mm butt to can against the published 1,064. The sling,
    # the XM157 on the cover and the pouch are in the mask
    "m250": {"file": "references/m250/a1_level.png", "s": 3.42, "x0": 2548.0, "y0": 609.5, "dir": -1, "mask": "white",
             "white": 690, "mirror": True},
    # the Army's 2022 XM250 photo (level, orthographic; ecured.cu's 1400 px copy): the RIGHT side, 1.202 px a mm from
    # the top rail (FFT over 600 px); the early stock and a longer barrel, the same receiver and handguard
    "xm250": {"file": "references/m250/b1_xm250_right.jpg", "s": 1.202, "x0": 919.0, "y0": 191.0, "dir": -1,
              "mask": "white", "white": 700},
    # the M250A1 at AUSA 2026 (TWZ, Howard Altman): a show photo from the right and above, rectified into the M250's
    # frame by a homography through 14 receiver rivets (scripts/post93/m250_rectify.py -> references/m250/t1_rectified.png, 2.5 px a mm). Only
    # the right side's plane is true; the barrel and stock are 3-5 mm off by parallax. No mask (grey wall): grids only
    # the VKS (Vykhlop): the Kalashnikov magazine's field strip photo with its parts put back together
    # (scripts/post93/vks_composite.py): the RIGHT side, muzzle right, 1.569 px a mm (1125 mm with the can)
    "vks": {"file": "references/vks/m1_assembled.png", "s": 1.569, "x0": 1105.0, "y0": 308.5, "dir": -1,
            "mask": "alpha", "mirror": True},
    "m250a1": {"file": "references/m250/t1_rectified.png", "s": 2.5, "x0": 1800.0, "y0": 225.0, "dir": -1,
               "mask": "white", "mirror": True},
    # the early RSh-12 (KBP's studio photo, warfiles.ru 2015, cut out on white): the LEFT side, muzzle left; 1.887 px a
    # mm from the top rail's pitch (FFT over 13 teeth: 351 mm crown to grip against KBP's 357); L from the barrel's
    # crown (x 16), bore H 100 on row 254. The photo's height is stretched: crown-to-grip reads 351 mm by the rail but
    # the height 173 against KBP's 159, so e1_kbp_left_fix.png is the photo squeezed to 0.92 of its height (159.4)
    "rsh12": {"file": "references/rsh12/e1_kbp_left_fix.png", "s": 1.887, "x0": 16.0, "y0": 254.0, "dir": 1,
              "mask": "white", "white": 470, "mirror": True},
    # the late RSh-12 (IMFDB's RSh12-2.jpg, serial 130014, Army-2018): the LEFT side, muzzle left, seen a little from
    # above, on yellow cloth (dark gun: "white" 330). Its muzzle end is nearer the camera (3/4): only the rear half
    # (cylinder, frame, guard, grip) is placed in rsh12m_r's frame, by the cylinder's faces (L 142 / 215 = x 412 /
    # 640: 3.15 px a mm) and the frame's bottom over the guard (H 73 = row 263); brake and housing read long here
    "rsh12m": {"file": "references/rsh12/RSh12-2.jpg", "s": 3.15, "x0": -35.3, "y0": 178.0, "dir": 1,
               "mask": "white", "white": 330, "mirror": True},
    # the KelTec P50 (KelTec's studio photo, references/p50/k1_left.jpg, 1086 px): the LEFT side, muzzle left, level;
    # 2.153 px a mm from the published 15 in (818 px); L from the muzzle (x 138), bore H 100 on row 168
    "p50": {"file": "references/p50/k1_left.jpg", "s": 2.153, "x0": 138.0, "y0": 168.0, "dir": 1, "mask": "white",
            "white": 660},
    # the original AR-57 PDW (12 in) on an AR-15 lower with an M4 stock (references/ar57/o1_left.jpg, a dealer's studio
    # photo, 1536 px): the LEFT side, muzzle left, level; 1.961 px a mm from the lower's pins (6.375 in apart = 317.5
    # px), cross-checked by the P90 magazine (531 px = our 271 mm) and the length (1490 px = 760 mm against the
    # published 30 in); L from the brake's tip (x 22), bore H 100 on row 324 (the brake's middle)
    "ar57": {"file": "references/ar57/o1_left.jpg", "s": 1.961, "x0": 22.0, "y0": 324.0, "dir": 1, "mask": "white",
             "white": 600},
    # the late RSh-12's RIGHT side in a hand (pikabu 2026 / Kalashnikov magazine, 1200 px): muzzle right, 3.75 px a mm
    # from the side rail block's pitch (37.5 px); no clean mask (grey-green wall, the hand): grids only
    "rsh12m_r": {"file": "references/rsh12/l2_kalash_right.jpg", "s": 3.75, "x0": 1165.0, "y0": 324.5, "dir": -1,
                 "mask": "white", "white": 330},
    # the SP101 .357 3 in (Ruger's studio photo, serial 574-51514, square 1600 px): the RIGHT side, muzzle right, level;
    # 7.71 px a mm from the published 8.0 in (1567 px); the barrel then reads 77 mm against 77.7 (3.06 in). L from
    # the muzzle's crown (x 1587); the bore's row from the cylinder (axis 10 mm under it, a five-shot's chamber circle)
    "sp101": {"file": "references/sp101/a3_right.jpg", "s": 7.71, "x0": 1587.0, "y0": 477.0, "dir": -1, "mask": "white",
              "mirror": True},
    # the SP101 .357 2.25 in: the RIGHT side, muzzle right, in the 3 in gun's frame; 6.867 px a mm from the published 7.2 in (1256 px)
    "sp101_2": {"file": "references/sp101/a2_right.png", "s": 6.867, "x0": 1413.5, "y0": 356.0, "dir": -1,
                "mask": "white", "white": 660, "mirror": True},
    # the walnut 10/22 carbine (an auction house's studio photo, 2057 px): the RIGHT side, muzzle right; 1.982 px a mm
    # from the published 37 in (1863 px). A scope on its base hides the receiver's top
    "ruger1022": {"file": "references/ruger1022/c1_right.jpg", "s": 1.982, "x0": 1952.0, "y0": 211.5, "dir": -1,
                  "mask": "white", "white": 520, "mirror": True},
    # the birch 10/22 carbine (Ruger's studio photo, 1320 px): the LEFT side, muzzle left, no scope; 1.396 px a mm
    "ruger1022_l": {"file": "references/ruger1022/c2_left.jpg", "s": 1.396, "x0": 5.0, "y0": 568.5, "dir": 1,
                    "mask": "white", "white": 640, "mirror": True},
}


def load(key):
    p = PHOTOS[key]
    im = Image.open(os.path.join(ROOT, p["file"]))
    if p["mask"] == "alpha":
        fg = np.asarray(im.convert("RGBA"))[..., 3] > 128
    else:
        fg = np.asarray(im.convert("RGB")).astype(int).sum(2) < p.get("white", 705)
    return p, fg


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rows = "--rows" in sys.argv
    poly = "--poly" in sys.argv
    diff = None
    if "--diff" in sys.argv:
        diff = float(sys.argv[sys.argv.index("--diff") + 1])
        args.remove(sys.argv[sys.argv.index("--diff") + 1])
    p, fp = load(args[0])
    S, X0, Y0, D = p["s"], p["x0"], p["y0"], p["dir"]
    a, b, st = float(args[1]), float(args[2]), float(args[3])
    h0, h1 = (float(args[4]), float(args[5])) if len(args) > 5 else (-120.0, 160.0)
    render = args[6] if len(args) > 6 else None
    fr = None
    if render:
        r = Image.open(render).convert("RGBA")
        if p.get("mirror"):
            r = r.transpose(Image.FLIP_LEFT_RIGHT)
        r = r.resize((fp.shape[1], fp.shape[0]), Image.LANCZOS)
        fr = np.asarray(r)[..., 3] > 128

    def X(L):
        return int(round(X0 + D * L * S))

    def Y(H):
        return int(round(Y0 + (100.0 - H) * S))

    def toL(x):
        return D * (x - X0) / S

    def toH(y):
        return 100.0 - (y - Y0) / S

    def spans(mask, lo, hi, conv):
        lo, hi = max(lo, 0), min(hi, len(mask))
        d = np.diff(np.concatenate(([0], mask[lo:hi].astype(np.int8), [0])))
        out = []
        for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            if e - s >= 2:
                u, v = conv(s + lo), conv(e + lo - 1)
                out.append((min(u, v), max(u, v)))
        return sorted(out)

    def line(mask, v):
        if rows:
            y = Y(v)
            if not 0 <= y < mask.shape[0]:
                return []
            xa, xb = sorted((X(h0), X(h1)))
            return spans(mask[y], xa, xb, toL)
        x = X(v)
        if not 0 <= x < mask.shape[1]:
            return []
        return spans(mask[:, x], Y(h1), Y(h0), toH)

    def fmt(s):
        return " ".join("%.1f..%.1f" % q for q in s)

    tops, bottoms = [], []
    v = a
    while v <= b + 1e-6:
        s1 = line(fp, v)
        s2 = line(fr, v) if fr is not None else None
        if poly:
            if s1:
                tops.append((round(v, 1), round(s1[-1][1], 1)))
                bottoms.append((round(v, 1), round(s1[0][0], 1)))
        elif diff is not None:
            e1 = (s1[0][0], s1[-1][1]) if s1 else None
            e2 = (s2[0][0], s2[-1][1]) if s2 else None
            if e1 and e2 and max(abs(e1[0] - e2[0]), abs(e1[1] - e2[1])) > diff:
                print("%6.1f  photo %6.1f %6.1f | render %6.1f %6.1f | d %5.1f %5.1f"
                      % (v, e1[0], e1[1], e2[0], e2[1], e2[0] - e1[0], e2[1] - e1[1]))
            elif (e1 is None) != (e2 is None):
                print("%6.1f  photo %s | render %s" % (v, e1, e2))
        else:
            print("%6.1f  %s%s" % (v, fmt(s1), "   |   " + fmt(s2) if s2 is not None else ""))
        v += st
    if poly:
        print("TOP =", tops)
        print("BOTTOM =", bottoms)


if __name__ == "__main__":
    main()
