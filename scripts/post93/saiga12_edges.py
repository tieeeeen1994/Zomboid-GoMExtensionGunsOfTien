"""Outline of the Saiga-12K in its measuring photo R1 (references/saiga12/r1_saygakz_right.jpg) in the builder's
(L, H) mm, and of a render framed as that photo beside it (Pillow, numpy). mk14_edges.py for this gun.

    python -I scripts/post93/saiga12_edges.py L0 L1 STEP [H0 H1] [RENDER.png] [--rows] [--diff MM] [--thr 200]

--diff MM: only the columns (rows) whose outermost edges differ by more than MM, as "photo first/last | render
first/last | differences". R1 is a black gun on white: --thr is the grey level under which a pixel is the gun
(200: the silhouette; 40-70: the darkest parts only, for the lines between parts).

Per column (or per row with --rows): the photo's dark runs, then the render's (alpha), as H (or L) intervals.
RENDER = render_saiga12.py's saiga12_photo.png (the photo's own frame, mirrored here as the review scene is).
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

S, X0, Y0 = 1.8516, 1756.0, 591.0
args = [a for a in sys.argv[1:] if not a.startswith("--")]
rows = "--rows" in sys.argv
diff = None
thr = 200.0
if "--thr" in sys.argv:
    thr = float(sys.argv[sys.argv.index("--thr") + 1])
    args.remove(sys.argv[sys.argv.index("--thr") + 1])
if "--diff" in sys.argv:
    diff = float(sys.argv[sys.argv.index("--diff") + 1])
    args.remove(sys.argv[sys.argv.index("--diff") + 1])
a, b, st = float(args[0]), float(args[1]), float(args[2])
h0, h1 = (float(args[3]), float(args[4])) if len(args) > 4 else (-130.0, 150.0)
render = args[5] if len(args) > 5 else None
ph = np.asarray(Image.open("references/saiga12/r1_saygakz_right.jpg").convert("L").filter(ImageFilter.GaussianBlur(1.0)))
fp = ph < thr
fr = None
if render:
    r = Image.open(render).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    fr = np.asarray(r)[..., 3] > 128


def X(L):
    return int(round(X0 - L * S))


def Y(H):
    return int(round(Y0 + (100.0 - H) * S))


def spans(mask, lo, hi, conv):
    d = np.diff(np.concatenate(([0], mask[lo:hi].astype(np.int8), [0])))
    out = []
    for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
        if e - s >= 3:
            p, q = conv(s + lo), conv(e + lo - 1)
            out.append((min(p, q), max(p, q)))
    return out


def runs(mask, lo, hi, conv):
    return " ".join("%.1f..%.1f" % s for s in spans(mask, lo, hi, conv))


def ends(mask, lo, hi, conv):
    s = spans(mask, lo, hi, conv)
    return (max(q for _, q in s), min(p for p, _ in s)) if s else None


v = a
while diff is not None and v <= b + 1e-6:
    if rows:
        y = Y(v)
        e1 = ends(fp[y], X(h1), X(h0), lambda x: (X0 - x) / S)
        e2 = ends(fr[y], X(h1), X(h0), lambda x: (X0 - x) / S)
    else:
        x = X(v)
        e1 = ends(fp[:, x], Y(h1), Y(h0), lambda y: 100.0 - (y - Y0) / S)
        e2 = ends(fr[:, x], Y(h1), Y(h0), lambda y: 100.0 - (y - Y0) / S)
    if e1 and e2 and max(abs(e1[0] - e2[0]), abs(e1[1] - e2[1])) > diff:
        print("%6.1f  photo %6.1f %6.1f | render %6.1f %6.1f | d %5.1f %5.1f" % (v, e1[0], e1[1], e2[0], e2[1],
                                                                             e2[0] - e1[0], e2[1] - e1[1]))
    elif (e1 is None) != (e2 is None):
        print("%6.1f  photo %s | render %s" % (v, e1, e2))
    v += st
while diff is None and v <= b + 1e-6:
    if rows:
        y = Y(v)
        line = runs(fp[y], X(h1), X(h0), lambda x: (X0 - x) / S)
        if fr is not None:
            line += "   |   " + runs(fr[y], X(h1), X(h0), lambda x: (X0 - x) / S)
    else:
        x = X(v)
        line = runs(fp[:, x], Y(h1), Y(h0), lambda y: 100.0 - (y - Y0) / S)
        if fr is not None:
            line += "   |   " + runs(fr[:, x], Y(h1), Y(h0), lambda y: 100.0 - (y - Y0) / S)
    print("%6.1f  %s" % (v, line))
    v += st
