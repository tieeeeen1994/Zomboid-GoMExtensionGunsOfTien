"""Part-by-part check of a model against its measuring photo (Pillow): the photo's crop beside the model's render of
the same frame, and the render's outline in red over the photo.

    py -I scripts/photo_overlay.py PHOTO X0 Y0 S  L_FROM L_TO H_FROM H_TO  RENDER.png OUT.png [--bore 100] [--flip]
                                   [--mirror] [--zoom 1.0]

Frame as scripts/photo_grid.py: L back from the muzzle in mm, H up with the bore at --bore; X0 / Y0 = the muzzle
tip's column and the bore's row in the photo, S its px per mm, --flip for a photo with the muzzle on the right.
RENDER is an orthographic render of exactly that (L, H) window with a transparent background (render_*.py's crops),
any size; --mirror flips it left-right first (a render taken from the other side). OUT: photo | render | photo with
the render's outline (red) and its interior edges left out.
"""

import argparse

import numpy as np
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("photo")
ap.add_argument("x0", type=float)
ap.add_argument("y0", type=float)
ap.add_argument("s", type=float)
for k in ("la", "lb", "ha", "hb"):
    ap.add_argument(k, type=float)
ap.add_argument("render")
ap.add_argument("out")
ap.add_argument("--bore", type=float, default=100.0)
ap.add_argument("--flip", action="store_true")
ap.add_argument("--mirror", action="store_true")
ap.add_argument("--zoom", type=float, default=1.0)
a = ap.parse_args()

sign = -1.0 if a.flip else 1.0
xa, xb = sorted((a.x0 + sign * a.la * a.s, a.x0 + sign * a.lb * a.s))
ya, yb = a.y0 - (a.hb - a.bore) * a.s, a.y0 - (a.ha - a.bore) * a.s
w, h = int(round((xb - xa) * a.zoom)), int(round((yb - ya) * a.zoom))
im = Image.open(a.photo).convert("RGB")
canvas = Image.new("RGB", (int(round(xb - xa)), int(round(yb - ya))), (255, 255, 255))
canvas.paste(im, (-int(round(xa)), -int(round(ya))))
photo = canvas.resize((w, h), Image.LANCZOS)
r = Image.open(a.render).convert("RGBA")
if a.mirror:
    r = r.transpose(Image.FLIP_LEFT_RIGHT)
r = r.resize((w, h), Image.LANCZOS)
alpha = np.asarray(r)[..., 3] > 100
edge = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.FIND_EDGES)) > 60
over = np.asarray(photo).copy()
over[edge] = (255, 0, 0)
grey = Image.new("RGB", (w, h), (150, 150, 150))
grey.paste(r, (0, 0), r)
sheet = Image.new("RGB", (w * 3 + 20, h), (40, 40, 40))
sheet.paste(photo, (0, 0))
sheet.paste(grey, (w + 10, 0))
sheet.paste(Image.fromarray(over), (2 * w + 20, 0))
sheet.save(a.out)
print(a.out, sheet.size)
