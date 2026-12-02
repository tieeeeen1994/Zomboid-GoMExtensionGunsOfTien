"""Lay a model's side render on a studio photo of the real gun: fit scale and offset, write the overlay (Pillow, numpy).

    py -I scripts/photo_fit.py PHOTO RENDER.png OUT.png [--mirror] [--window X0 Y0 X1 Y1] [--scale LO HI]
                               [--threshold 200] [--crop X0 Y0 X1 Y1 ZOOM] [--fit S DX DY]

For guns built on a Guns of Marz mesh, which has no photo frame of its own (our own meshes use photo_overlay.py with
their builder's frame). PHOTO: a level side photo on a white ground. RENDER: an orthographic side render with a
transparent background; --mirror flips it first (renders show game space mirrored). --window: the part of the render
(its own px, after the flip) that must lie on the photo: the receiver and grip, leaving out stocks, magazines and
barrels that differ. The fit maximises (render pixels on the gun) - (render pixels on the ground) over scale and
offset; the trigger guard's and carrying handle's openings pin it. Prints "fit S DX DY" (photo px = render px * S +
D); --fit skips the search. OUT: the photo with the render's outline in red; --crop X0 Y0 X1 Y1 ZOOM (photo px) writes
that part enlarged instead, photo | render | overlay, for the part-by-part check.
"""

import argparse

import numpy as np
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("photo")
ap.add_argument("render")
ap.add_argument("out")
ap.add_argument("--mirror", action="store_true")
ap.add_argument("--window", type=float, nargs=4)
ap.add_argument("--scale", type=float, nargs=2, default=(0.5, 2.0))
ap.add_argument("--threshold", type=int, default=200)
ap.add_argument("--crop", type=float, nargs=5)
ap.add_argument("--fit", type=float, nargs=3)
a = ap.parse_args()

photo = Image.open(a.photo).convert("RGB")
ren = Image.open(a.render).convert("RGBA")
if a.mirror:
    ren = ren.transpose(Image.FLIP_LEFT_RIGHT)
P = np.asarray(photo.convert("L")) < a.threshold
R = np.asarray(ren)[..., 3] > 100
W = np.zeros_like(R)
if a.window:
    x0, y0, x1, y1 = [int(v) for v in a.window]
    W[y0:y1, x0:x1] = True
else:
    W[:] = True
RW = R & W


def score_map(p, r):
    """sum r * (2p - 1) at every offset of r in p (FFT cross-correlation)."""
    H, Wd = p.shape[0] + r.shape[0], p.shape[1] + r.shape[1]
    f = np.fft.rfft2(2.0 * p - 1.0, (H, Wd)) * np.conj(np.fft.rfft2(r.astype(float), (H, Wd)))
    return np.fft.irfft2(f, (H, Wd))


def search(k, scales, around=None):
    """Best (score, s, dx, dy) at a 1 / k reduction."""
    p = np.asarray(Image.fromarray(P).resize((P.shape[1] // k, P.shape[0] // k), Image.BOX)).astype(float)
    best = None
    for s in scales:
        w, h = max(1, int(round(R.shape[1] * s / k))), max(1, int(round(R.shape[0] * s / k)))
        r = np.asarray(Image.fromarray(RW).resize((w, h), Image.BOX)).astype(float)
        m2 = score_map(p, r)                            # negative offsets wrap to the far end
        H, Wd = m2.shape
        cand = []
        for sl_y, oy in ((slice(0, p.shape[0]), 0), (slice(H - r.shape[0], H), -H)):
            for sl_x, ox in ((slice(0, p.shape[1]), 0), (slice(Wd - r.shape[1], Wd), -Wd)):
                sub = m2[sl_y, sl_x]
                iy, ix = np.unravel_index(np.argmax(sub), sub.shape)
                cand.append((sub[iy, ix], s, (ix + sl_x.start + ox) * k, (iy + sl_y.start + oy) * k))
        c = max(cand)
        if best is None or c[0] > best[0]:
            best = c
    return best


if a.fit:
    s, dx, dy = a.fit
else:
    lo, hi = a.scale
    b = search(8, np.linspace(lo, hi, 31))
    for k, span, n in ((4, (hi - lo) / 30, 13), (2, (hi - lo) / 180, 9), (1, (hi - lo) / 700, 7)):
        b = search(k, np.linspace(b[1] - span, b[1] + span, n))
    _, s, dx, dy = b
    print("fit %.4f %d %d" % (s, dx, dy))

w, h = int(round(ren.width * s)), int(round(ren.height * s))
rs = ren.resize((w, h), Image.LANCZOS)
layer = Image.new("RGBA", photo.size, (0, 0, 0, 0))
layer.paste(rs, (int(dx), int(dy)))
alpha = np.asarray(layer)[..., 3] > 100
edge = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.FIND_EDGES)) > 60
over = np.asarray(photo).copy()
over[edge] = (255, 0, 0)
over = Image.fromarray(over)
if a.crop:
    x0, y0, x1, y1, z = a.crop
    box = (int(x0), int(y0), int(x1), int(y1))
    size = (int((x1 - x0) * z), int((y1 - y0) * z))
    grey = Image.new("RGB", photo.size, (150, 150, 150))
    grey.paste(layer, (0, 0), layer)
    parts = [im.crop(box).resize(size, Image.LANCZOS) for im in (photo, grey, over)]
    sheet = Image.new("RGB", (size[0] * 3 + 20, size[1]), (40, 40, 40))
    for i, im in enumerate(parts):
        sheet.paste(im, (i * (size[0] + 10), 0))
    sheet.save(a.out)
else:
    over.save(a.out)
print(a.out)
