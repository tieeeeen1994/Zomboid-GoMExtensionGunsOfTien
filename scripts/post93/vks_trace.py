"""Outer outline of one VKS part in F1 as a simplified polygon in build_vks.py's (L, H) mm (holes filled).

    python -I scripts/post93/vks_trace.py PART [TOL_MM] [L0 L1 H0 H1]     (an optional window: only that piece)
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vks_parts as P  # noqa: E402  (its main() runs only as a script)


def outer(m):
    """Moore-neighbour trace of the outer boundary of the blob holding the top-left-most pixel (pixel centres)."""
    h, w = m.shape
    pad = np.zeros((h + 2, w + 2), bool)
    pad[1:-1, 1:-1] = m
    ys, xs = np.nonzero(pad)
    i = np.lexsort((xs, ys))[0]
    start = (int(ys[i]), int(xs[i]))
    ring = [(0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1)]   # clockwise from west
    p, back = start, (start[0], start[1] - 1)
    out = [start]
    for _ in range(400000):
        k0 = ring.index((back[0] - p[0], back[1] - p[1]))
        prev = back
        for k in range(1, 9):
            dy, dx = ring[(k0 + k) % 8]
            q = (p[0] + dy, p[1] + dx)
            if pad[q]:
                back, p = prev, q
                break
            prev = q
        if p == start:
            break
        out.append(p)
    return [(x - 1, y - 1) for y, x in out]


def rdp(pts, tol):
    if len(pts) < 3:
        return pts
    a, b = np.array(pts[0], float), np.array(pts[-1], float)
    ab = b - a
    n = np.hypot(*ab) or 1.0
    d = [abs(ab[0] * (p[1] - a[1]) - ab[1] * (p[0] - a[0])) / n for p in pts[1:-1]]
    i = int(np.argmax(d)) + 1
    if d[i - 1] > tol:
        return rdp(pts[:i + 1], tol)[:-1] + rdp(pts[i:], tol)
    return [pts[0], pts[-1]]


def mask(part):
    (x0, y0, x1, y1), (dx, dy) = P.PARTS[part]
    f = np.asarray(Image.open(os.path.join(P.ROOT, "references/vks/f1_fieldstrip.jpg")).convert("RGB")).astype(int)
    fg = f.sum(2) < int(os.environ.get("THR", 600))
    m = np.zeros_like(fg)
    m[y0:y1, x0:x1] = fg[y0:y1, x0:x1]
    if part == "lower":
        yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
        m &= ~((xx > 640) & (yy < 434)) & ~((yy > 650) & (xx > 540))
    # fill holes: flood the background from the border
    return fill_holes(m), dx, dy


def fill_holes(m):
    free = ~m
    out = np.zeros_like(m)
    out[0, :], out[-1, :], out[:, 0], out[:, -1] = free[0, :], free[-1, :], free[:, 0], free[:, -1]
    while True:
        g = out.copy()
        g[1:] |= out[:-1]
        g[:-1] |= out[1:]
        g[:, 1:] |= out[:, :-1]
        g[:, :-1] |= out[:, 1:]
        g &= free
        if (g == out).all():
            return ~out
        out = g


def main():
    part = sys.argv[1]
    tol = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
    m, dx, dy = mask(part)
    if len(sys.argv) > 6:
        l0, l1, h0, h1 = (float(v) for v in sys.argv[3:7])
        yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
        L = (P.X0 - (xx + dx)) / P.S
        H = 100.0 + (P.Y0 - (yy + dy)) / P.S
        m &= (L >= l0) & (L <= l1) & (H >= h0) & (H <= h1)
    pts = outer(m)
    mm = [(round((P.X0 - (x + dx)) / P.S, 1), round(100.0 + (P.Y0 - (y + dy)) / P.S, 1)) for x, y in pts]
    far = int(np.argmax([(x - mm[0][0]) ** 2 + (y - mm[0][1]) ** 2 for x, y in mm]))
    s = rdp(mm[:far + 1], tol)[:-1] + rdp(mm[far:] + [mm[0]], tol)[:-1]
    print(len(pts), "->", len(s))
    print(s)


if __name__ == "__main__":
    main()
