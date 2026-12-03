"""See-through check of a remodel pass (the rule in CLAUDE.md "A model's first pass is never shown"): every region of
a side render that is enclosed by the model but see-through, with the photo's mean brightness there. A region the
photo does not show as background (under --floor) is a slit between bodies that meet, a floating part, or shine
modelled as a hole. make_a91m_art.openings for any gun (Pillow + numpy).

    py -I scripts/openings.py PHOTO RENDER [--mirror] [--floor 180]

RENDER is framed exactly as PHOTO (render_2026_12_guns.py's *_photo_* views), any size: the photo is scaled to it.
"""

import argparse

import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("photo")
ap.add_argument("render")
ap.add_argument("--mirror", action="store_true")
ap.add_argument("--floor", type=float, default=180.0)
a = ap.parse_args()

r = Image.open(a.render).convert("RGBA")
if a.mirror:
    r = r.transpose(Image.FLIP_LEFT_RIGHT)
solid = np.asarray(r)[..., 3] > 128
ph = np.asarray(Image.open(a.photo).convert("L").resize(r.size, Image.LANCZOS)).astype(float)
bg = ~solid
reach = np.zeros_like(bg)
reach[0, :], reach[-1, :], reach[:, 0], reach[:, -1] = bg[0, :], bg[-1, :], bg[:, 0], bg[:, -1]
while True:                                          # flood the background in from the border
    g = reach.copy()
    g[1:, :] |= reach[:-1, :]
    g[:-1, :] |= reach[1:, :]
    g[:, 1:] |= reach[:, :-1]
    g[:, :-1] |= reach[:, 1:]
    g &= bg
    if (g == reach).all():
        break
    reach = g
hole = bg & ~reach
seen = np.zeros_like(hole)
bad = 0
for sy, sx in zip(*np.nonzero(hole)):
    if seen[sy, sx]:
        continue
    seen[sy, sx] = True
    stack, cells = [(sy, sx)], []
    while stack:
        y, x = stack.pop()
        cells.append((y, x))
        for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= yy < hole.shape[0] and 0 <= xx < hole.shape[1] and hole[yy, xx] and not seen[yy, xx]:
                seen[yy, xx] = True
                stack.append((yy, xx))
    if len(cells) < 3:
        continue
    ys, xs = np.array(cells).T
    mean = ph[ys, xs].mean()
    flag = mean < a.floor
    bad += flag
    print("opening %5d px at x %d..%d, y %d..%d: photo %.0f%s" % (len(cells), xs.min(), xs.max(), ys.min(), ys.max(),
                                                                   mean, "  <-- not background" if flag else ""))
print("%d flagged" % bad)
