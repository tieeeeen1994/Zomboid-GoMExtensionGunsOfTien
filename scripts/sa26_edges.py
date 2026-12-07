"""Outline of the Sa vz. 26 in the measuring photo beside the render's, in the builder's (L, H) mm (Pillow, numpy).

    py -I scripts/sa26_edges.py RENDER_DIR L0 L1 STEP [H0 H1]     per column: photo top / bottom H, render top / bottom H

Foreground = not the orange backdrop (the photo; a cast shadow counts, so bottoms read low) / alpha (the render,
RENDER_DIR/sa26_photo_right_full.png, flipped as sa26_photo_compare.py does).
"""
import os, sys
import numpy as np
from PIL import Image
d, a, b, st = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
h0, h1 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 5 else (-120.0, 160.0)
S, X0, Y0 = 3.308, 2355.0, 634.5
ph = np.asarray(Image.open("references/sa26/search/samopal_vz_26_top_view/02.jpg").convert("RGB")).astype(int)
fp = ~((ph[..., 0] > 200) & (ph[..., 1] > 90) & (ph[..., 1] < 170) & (ph[..., 2] < 90))
r = Image.open(os.path.join(d, "sa26_photo_right_full.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
fr = np.asarray(r)[..., 3] > 128
ya, yb = int(Y0 + (100 - h1) * S), int(Y0 + (100 - h0) * S)


def run(fg, x):
    ys = np.nonzero(fg[ya:yb, x])[0]
    if not len(ys):
        return "   none     "
    return "%6.1f %6.1f" % (100 - (ys[0] + ya - Y0) / S, 100 - (ys[-1] + ya - Y0) / S)


print("    L   photo top/bottom  render top/bottom")
L = a
while L <= b:
    x = int(round(X0 - L * S))
    print("%5.0f   %s     %s" % (L, run(fp, x), run(fr, x)))
    L += st
