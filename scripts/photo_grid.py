"""Crops of a level reference photo with a millimetre grid, for reading profile points off it (Pillow).

    py scripts/photo_grid.py PHOTO X0 Y0 S  L_FROM L_TO H_FROM H_TO  ZOOM OUT.png [--step 5] [--bore 100] [--flip]

Frame (as build_m3.py's): L back from the muzzle tip in real mm, H up with the bore at --bore. X0 / Y0 = the muzzle
tip's column and the bore's row in the photo, S its px per mm. --flip for a photo with the muzzle on the right (L then
grows leftwards). Red lines every STEP mm along L (labelled every 10), blue along H. aug_photo_grid.py is the AUG's
own copy of this.
"""

import argparse

import os, sys
sys.path.append(os.path.expanduser("~/ZomboidHub/tools/py"))
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("photo")
ap.add_argument("x0", type=float)
ap.add_argument("y0", type=float)
ap.add_argument("s", type=float)
for k in ("la", "lb", "ha", "hb", "zoom"):
    ap.add_argument(k, type=float)
ap.add_argument("out")
ap.add_argument("--step", type=float, default=5.0)
ap.add_argument("--bore", type=float, default=100.0)
ap.add_argument("--flip", action="store_true")
a = ap.parse_args()

sign = -1.0 if a.flip else 1.0


def px(L, H):
    return a.x0 + sign * L * a.s, a.y0 - (H - a.bore) * a.s


im = Image.open(a.photo).convert("RGB")
xa, ya = px(a.la, a.hb)
xb, yb = px(a.lb, a.ha)
box = (int(min(xa, xb)), int(min(ya, yb)), int(max(xa, xb)), int(max(ya, yb)))
c = im.crop(box)
c = c.resize((int(c.width * a.zoom), int(c.height * a.zoom)), Image.LANCZOS)
d = ImageDraw.Draw(c)


def cx(L):
    return (px(L, 0)[0] - box[0]) * a.zoom


def cy(H):
    return (px(0, H)[1] - box[1]) * a.zoom


k = int(a.la // a.step)
while k * a.step <= a.lb:
    L = k * a.step
    major = abs(L / 10 - round(L / 10)) < 1e-6
    x = cx(L)
    d.line([(x, 0), (x, c.height)], fill=(255, 0, 0) if major else (255, 150, 150), width=1)
    if major:
        d.text((x + 2, 2), "%g" % L, fill=(200, 0, 0))
    k += 1
k = int(a.ha // a.step)
while k * a.step <= a.hb:
    H = k * a.step
    major = abs(H / 10 - round(H / 10)) < 1e-6
    y = cy(H)
    d.line([(0, y), (c.width, y)], fill=(0, 0, 255) if major else (150, 150, 255), width=1)
    if major:
        d.text((2, y + 1), "%g" % H, fill=(0, 0, 200))
    k += 1
c.save(a.out)
print(a.out, c.size)
