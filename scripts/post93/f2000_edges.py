"""Outline of the F2000's measuring photo beside the render's, in the builder's (L, H) mm (Pillow, numpy).

    py -I scripts/post93/f2000_edges.py RENDER_DIR L0 L1 STEP      per column: photo top / bottom H, render top / bottom

Photo: references/f2000/search/fn_fs2000_photo_from_above_overhead_top/01.jpg (O1: X0 3670, Y0 690 = H 143, 5.24 px a
mm, muzzle right); foreground = dark grey (red under 112), median filtered: the table and most of its shadow stay out; shine on the gun
can read as table. Render: RENDER_DIR/f2000_nomag_photo.png (render_f2000_m17.py
... F2000 nomag: the window L -10..700, H -60..262 at 3 px a mm, mirrored here). The FS2000's barrel is longer than the
F2000's: columns ahead of the nose (L < 84) do not compare.
"""
import os
import sys
import numpy as np
from PIL import Image

d, a, b, st = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
S, X0, Y0, ROW_H = 5.24, 3670.0, 690.0, 143.0
ph = np.asarray(Image.open("references/f2000/search/fn_fs2000_photo_from_above_overhead_top/01.jpg").convert("RGB")).astype(int)
fp = (ph[..., 0] < 112) & (ph[..., 1] < 105)          # the gun is dark grey; the table and its shadow keep their red
from PIL import ImageFilter                           # noqa: E402
fp = np.asarray(Image.fromarray((fp * 255).astype("uint8")).filter(ImageFilter.MedianFilter(9))) > 128
r = Image.open(os.path.join(d, "f2000_nomag_photo.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
fr = np.asarray(r)[..., 3] > 128
LA, LB, HA, HB, R = -10.0, 700.0, -60.0, 262.0, 3.0


def photo(L):
    x = int(round(X0 - L * S))
    if not 0 <= x < fp.shape[1]:
        return None
    ys = np.nonzero(fp[:, x])[0]
    return (ROW_H - (ys[0] - Y0) / S, ROW_H - (ys[-1] - Y0) / S) if len(ys) else None


def render(L):
    x = int(round((LB - L) * R))                 # the photo's handedness: muzzle right
    ys = np.nonzero(fr[:, x])[0]
    return (HB - ys[0] / R, HB - ys[-1] / R) if len(ys) else None


print("    L   photo top  bot    render top  bot    d top  d bot")
L = a
while L <= b:
    p_, q = photo(L), render(L)
    if p_ and q:
        print("%5.0f   %7.1f %6.1f   %8.1f %6.1f   %+5.1f %+6.1f" % (L, p_[0], p_[1], q[0], q[1], q[0] - p_[0], q[1] - p_[1]))
    L += st
