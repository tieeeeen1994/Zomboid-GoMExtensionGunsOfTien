"""Outlines of the VKS's parts in F1 (the field strip photo), each in the gun's (L, H) mm (build_vks.py's frame):
L back from the handguard's front face, H up with the bore at H 100. Per column: the part's dark runs.

    python -I scripts/post93/vks_parts.py PART L0 L1 STEP [--rows H0 H1 STEP]
PART: upper, lower, mag, can
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vks_composite as C  # noqa: E402

S, X0, Y0 = 1.569, 985.0, 268.5          # F1 upper frame: px a mm, the handguard's front, the bore's row
PARTS = {"upper": (C.UPPER, (0, 0)), "lower": (C.LOWER, C.LOWER_D), "mag": (C.MAG, C.MAG_D), "can": (C.CAN, C.CAN_D)}


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    part = a[0]
    (x0, y0, x1, y1), (dx, dy) = PARTS[part]
    f = np.asarray(Image.open(os.path.join(ROOT, "references/vks/f1_fieldstrip.jpg")).convert("RGB")).astype(int)
    fg = f.sum(2) < int(os.environ.get("THR", 600))
    m = np.zeros_like(fg)
    m[y0:y1, x0:x1] = fg[y0:y1, x0:x1]
    if part == "lower":
        yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
        m &= ~((xx > 640) & (yy < 434)) & ~((yy > 650) & (xx > 540))

    def L(x):
        return (X0 - (x + dx)) / S

    def H(y):
        return 100.0 + (Y0 - (y + dy)) / S

    def X(Lm):
        return int(round(X0 - Lm * S - dx))

    def Y(Hm):
        return int(round(Y0 - (Hm - 100.0) * S - dy))

    def runs(v, conv):
        d = np.diff(np.concatenate(([0], v.astype(np.int8), [0])))
        return [(conv(s), conv(e - 1)) for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]) if e - s >= 2]

    if "--rows" in sys.argv:
        i = sys.argv.index("--rows")
        h0, h1, st = (float(v) for v in sys.argv[i + 1:i + 4])
        h = h1
        while h >= h0 - 1e-6:
            y = Y(h)
            if 0 <= y < m.shape[0]:
                print("H %6.1f  " % h + " ".join("%.1f..%.1f" % tuple(sorted(r)) for r in runs(m[y], L)))
            h -= st
        return
    l0, l1, st = float(a[1]), float(a[2]), float(a[3])
    v = l0
    while v <= l1 + 1e-6:
        x = X(v)
        if 0 <= x < m.shape[1]:
            print("L %6.1f  " % v + " ".join("%.1f..%.1f" % tuple(sorted(r)) for r in runs(m[:, x], H)))
        v += st


if __name__ == "__main__":
    main()
