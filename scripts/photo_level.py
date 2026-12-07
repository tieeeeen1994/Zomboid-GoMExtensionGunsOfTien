"""Level a side photo and put it in a builder's (L, H) frame from landmarks whose mm are known (Pillow, numpy).

    py -I scripts/photo_level.py PHOTO OUT.jpg x,y,L,H x,y,L,H [...] [--flip] [--bore 100]

Each landmark: its pixel in PHOTO and its (L, H) mm in the builder's frame (measured on the gun's measuring photo).
Fits scale, turn and shift by least squares, writes PHOTO turned level (same size, about its centre) and prints
"X0 Y0 S" for scripts/photo_grid.py and the residual of each landmark in mm. --flip for a photo with the muzzle on
the right. Two landmarks give an exact fit; three or more show how far the photo's gun differs (lens, another gun).
"""
import math
import sys

import numpy as np
from PIL import Image

args = [a for a in sys.argv[1:] if not a.startswith("--")]
flip = "--flip" in sys.argv
bore = float(sys.argv[sys.argv.index("--bore") + 1]) if "--bore" in sys.argv else 100.0
if "--bore" in sys.argv:
    args.remove(sys.argv[sys.argv.index("--bore") + 1])
photo, out = args[0], args[1]
pts = np.array([[float(v) for v in a.split(",")] for a in args[2:]])
px = pts[:, 0] + 1j * pts[:, 1]
mm = (-pts[:, 2] if flip else pts[:, 2]) - 1j * (pts[:, 3] - bore)        # the level frame: x along L, y down
# px = a * mm + b (complex a = scale and turn), least squares
A = np.stack([mm, np.ones_like(mm)], 1)
(a, b), *_ = np.linalg.lstsq(A, px, rcond=None)
S, turn = abs(a), math.degrees(math.atan2(a.imag, a.real))
im = Image.open(photo).convert("RGB")
c = complex(im.width / 2, im.height / 2)
im.rotate(turn, resample=Image.BICUBIC, center=(c.real, c.imag), fillcolor=(255, 255, 255)).save(out, quality=93)
# a point p of the photo lands at c + (p - c) * exp(-i turn) in the level one
origin = c + (b - c) * complex(math.cos(math.radians(-turn)), math.sin(math.radians(-turn)))
print("%s: turned %.2f degrees; X0 Y0 S = %.1f %.1f %.4f%s" % (out, turn, origin.real, origin.imag, S, "  --flip" if flip else ""))
for p, m in zip(px, mm):
    r = (p - (a * m + b)) / S
    print("   residual %.2f mm" % abs(r))
