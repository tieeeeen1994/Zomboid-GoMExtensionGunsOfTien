"""Find thin see-through slits in a side render: parts that should meet but do not (Pillow, numpy).

    py -I scripts/gap_scan.py RENDER.png PX_PER_MM [MAX_MM 3.0] [OUT.png]

RENDER: an orthographic side render with a transparent background. Reports every run of background at most MAX_MM
long with model on both sides of it, along rows and along columns, grouped into spots (pixel box, size in mm,
pixels). OUT: the render on orange with the slits in magenta. A real opening narrower than MAX_MM (a sight notch,
a sling loop) is reported too: read the list, do not trust it blindly.
"""
import sys
import numpy as np
from PIL import Image

im = Image.open(sys.argv[1]).convert("RGBA")
s = float(sys.argv[2])
lim = int(round((float(sys.argv[3]) if len(sys.argv) > 3 else 3.0) * s))
bg = np.asarray(im)[..., 3] < 128


def thin(m):
    """Background pixels in a row-wise run of at most `lim` px with foreground at both ends."""
    out = np.zeros_like(m)
    for y in range(m.shape[0]):
        row = m[y]
        if row.all() or not row.any():
            continue
        d = np.diff(np.concatenate(([0], row.view(np.int8), [0])))
        for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            if a > 0 and b < len(row) and b - a <= lim:
                out[y, a:b] = True
    return out


slit = thin(bg) | thin(bg.T).T
# group into spots: 8-connected components by flood fill
seen = np.zeros_like(slit)
spots = []
for y, x in zip(*np.nonzero(slit)):
    if seen[y, x]:
        continue
    stack, pts = [(y, x)], []
    seen[y, x] = True
    while stack:
        cy, cx = stack.pop()
        pts.append((cy, cx))
        for ny in (cy - 1, cy, cy + 1):
            for nx in (cx - 1, cx, cx + 1):
                if 0 <= ny < slit.shape[0] and 0 <= nx < slit.shape[1] and slit[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
    ys, xs = zip(*pts)
    spots.append((len(pts), min(xs), min(ys), max(xs), max(ys)))
for n, x0, y0, x1, y1 in sorted(spots, reverse=True):
    if n >= 6:
        print("x %4d-%4d  y %4d-%4d   %5.1f x %4.1f mm   %4d px" % (x0, x1, y0, y1, (x1 - x0 + 1) / s, (y1 - y0 + 1) / s, n))
if len(sys.argv) > 4:
    out = np.asarray(Image.alpha_composite(Image.new("RGBA", im.size, (238, 140, 50, 255)), im).convert("RGB")).copy()
    out[slit] = (255, 0, 255)
    Image.fromarray(out).save(sys.argv[4])
