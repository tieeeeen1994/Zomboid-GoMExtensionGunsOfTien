"""Trace a dark part's outline off its measuring photo (a trigger in its guard's window): the largest dark region
inside an (L, H) box, its outline as (L, H) points in the photo frame of scripts/photo_overlay.py.

    py -I scripts/trace_part.py PHOTO X0 Y0 S  L_FROM L_TO H_FROM H_TO [--flip] [--dark 110] [--step 1.0]
                                [--seed L,H] [--png OUT]

--dark: grey level under which a pixel is the part; --step: point spacing along the outline in mm;
--warm N: trace warm pixels (red - blue > N) instead of dark ones; --seed: a point inside the part (else the largest region); --png: the box, 8x, with the outline drawn.
"""

import argparse

import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("photo")
for k in ("x0", "y0", "s", "la", "lb", "ha", "hb"):
    ap.add_argument(k, type=float)
ap.add_argument("--bore", type=float, default=100.0)
ap.add_argument("--flip", action="store_true")
ap.add_argument("--dark", type=float, default=110.0)
ap.add_argument("--step", type=float, default=1.0)
ap.add_argument("--warm", type=float, help="trace pixels whose red exceeds blue by this much (an orange grip)")
ap.add_argument("--seed")
ap.add_argument("--png")
a = ap.parse_args()

UP = 8                                                  # trace on an 8x upsampled box: sub-pixel outlines
sign = -1.0 if a.flip else 1.0
xa, xb = sorted((a.x0 + sign * a.la * a.s, a.x0 + sign * a.lb * a.s))
ya, yb = a.y0 - (a.hb - a.bore) * a.s, a.y0 - (a.ha - a.bore) * a.s
im = Image.open(a.photo).convert("RGB").crop((int(xa), int(ya), int(xb) + 1, int(yb) + 1))
im = np.asarray(im.resize((im.width * UP, im.height * UP), Image.BICUBIC)).astype(float)
ox, oy = int(xa), int(ya)


def to_lh(px, py):
    x, y = ox + px / UP, oy + py / UP
    return sign * (x - a.x0) / a.s, a.bore - (y - a.y0) / a.s


def to_px(L, H):
    x, y = a.x0 + sign * L * a.s, a.y0 - (H - a.bore) * a.s
    return (x - ox) * UP, (y - oy) * UP


dark = (im[..., 0] - im[..., 2] > a.warm) if a.warm is not None else (im.mean(axis=2) < a.dark)
lab = np.zeros(dark.shape, int)
n = 0
sizes = {}
for sy, sx in zip(*np.nonzero(dark)):
    if lab[sy, sx]:
        continue
    n += 1
    lab[sy, sx] = n
    st, c = [(sy, sx)], 0
    while st:
        y, x = st.pop()
        c += 1
        for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= yy < dark.shape[0] and 0 <= xx < dark.shape[1] and dark[yy, xx] and not lab[yy, xx]:
                lab[yy, xx] = n
                st.append((yy, xx))
    sizes[n] = c
if a.seed:
    px, py = to_px(*map(float, a.seed.split(",")))
    keep = lab[int(py), int(px)]
    assert keep, "seed is not on a dark pixel"
else:
    keep = max(sizes, key=sizes.get)
m = lab == keep

# Moore-neighbour boundary walk from the top-left pixel of the region
H, W = m.shape
ys, xs = np.nonzero(m)
start = (ys.min(), xs[ys == ys.min()].min())
nb = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]
path, cur, d = [start], start, 6
while True:
    for k in range(8):
        dd = (d + k) % 8
        y, x = cur[0] + nb[dd][0], cur[1] + nb[dd][1]
        if 0 <= y < H and 0 <= x < W and m[y, x]:
            cur, d = (y, x), (dd + 5) % 8
            break
    if cur == start:
        break
    path.append(cur)

pts = [to_lh(x + 0.5, y + 0.5) for y, x in path]
out, acc = [pts[0]], 0.0
for p, q in zip(pts, pts[1:]):
    acc += ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    if acc >= a.step:
        out.append(q)
        acc = 0.0
print("[" + ", ".join("(%.1f, %.1f)" % p for p in out) + "]")
print("# %d points, L %.1f..%.1f, H %.1f..%.1f" % (len(out), min(p[0] for p in out), max(p[0] for p in out),
                                                   min(p[1] for p in out), max(p[1] for p in out)))
if a.png:
    rgb = Image.open(a.photo).convert("RGB").crop((ox, oy, int(xb) + 1, int(yb) + 1))
    rgb = rgb.resize((rgb.width * UP, rgb.height * UP), Image.BICUBIC)
    dr = ImageDraw.Draw(rgb)
    dr.line([to_px(*p) for p in out + out[:1]], fill=(255, 0, 0), width=3)
    rgb.save(a.png)
