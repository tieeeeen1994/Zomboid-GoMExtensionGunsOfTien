"""The AR-57s' review sheet: each measuring photo with the model directly under it, same window, same scale
(Pillow, numpy).

    py -I scripts/post93/ar57_review.py RENDER_DIR OUT.jpg

RENDER_DIR holds render_ar57.py's `<gun>_world` / `<gun>_world_r` (and the 3/4 views) of AR57 and AR57ULTC. User,
2026-12-20, on a sheet of small dark renders beside thin photo strips: "what the hell should i review? I'm not seeing
the proper pics": so one photo, one render of exactly that window under it, the render's shadows lifted (the guns
are near-black: nothing showed), then two large 3/4 views a gun.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WORLD, PX = (-250.0, 680.0, -130.0, 110.0), 3.0                    # render_ar57.py's
PIVOT_L, PIVOT_Y, STRETCH, BORE = 347.8, 211.35, 1.0568, 42.74     # build_ar57.py's
BG = (188, 194, 206)
W = 1760
FONT = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26)


def lift(im):
    """Shadows up: the near-black model against the photos' lit guns."""
    a = np.asarray(im.convert("RGBA")).astype(float)
    a[..., :3] = 255.0 * (a[..., :3] / 255.0) ** 0.5
    out = Image.new("RGBA", im.size, BG + (255,))
    out.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA"))
    return out.convert("RGB")


def model_window(render, right, La, Lb, Ha, Hb, s):
    """The world render resampled to the photo's (L, H) window at s px a mm; right = the gun's right side, muzzle
    on the right (L falls across the picture)."""
    r = np.asarray(Image.open(render).convert("RGBA"))
    y0, y1, z0, z1 = WORLD
    L = La + (np.arange(int((Lb - La) * s)) + 0.5) / s
    if right:
        L = L[::-1]
    y = PIVOT_Y + (PIVOT_L - L) * np.where(L <= PIVOT_L, 1.0, STRETCH)
    col = np.clip(np.round(((y1 - y) if right else (y - y0)) * PX).astype(int), 0, r.shape[1] - 1)
    H = Hb - (np.arange(int((Hb - Ha) * s)) + 0.5) / s
    row = np.clip(np.round((z1 - (BORE + H - 100.0)) * PX).astype(int), 0, r.shape[0] - 1)
    return lift(Image.fromarray(r[row][:, col], "RGBA"))


def titled(im, text):
    im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS)
    out = Image.new("RGB", (W, im.height + 40), (236, 236, 236))
    out.paste(im, (0, 40))
    ImageDraw.Draw(out).text((10, 5), text, fill=(20, 20, 20), font=FONT)
    return out


def quarter(path):
    im = ImageOps.mirror(Image.open(path).convert("RGBA"))
    return lift(im.crop(im.getbbox()))


def main():
    R, out = sys.argv[1], sys.argv[2]
    ref = os.path.join(ROOT, "references/ar57")
    tiles = []
    # AR-57 PDW: the left-side photo (1.961 px a mm, muzzle x 22, bore row 324), L -12..560, H 20..150
    La, Lb, Ha, Hb, s, x0, yb = -12.0, 560.0, 20.0, 150.0, 1.961, 22.0, 324.0
    box = (int(x0 + La * s), int(yb + (100 - Hb) * s), int(x0 + Lb * s), int(yb + (100 - Ha) * s))
    tiles.append(titled(Image.open(os.path.join(ref, "o1_left.jpg")).convert("RGB").crop(box),
                        "1. REAL  AR-57 PDW (original upper, 12 in)  -  left side"))
    tiles.append(titled(model_window(os.path.join(R, "ar57_world.png"), False, La, Lb, Ha, Hb, 3.0),
                        "1. MODEL  AR-57 PDW  -  same window, same scale"))
    # AR-57 ULT Carbine: the upper's right-side photo (3.454 px a mm, L 0 at x 1906.3, bore row 848), muzzle right
    La, Lb, Ha, Hb, s, x0, yb = -90.0, 555.0, 60.0, 150.0, 3.454, 1906.3, 848.0
    box = (int(x0 - Lb * s), int(yb + (100 - Hb) * s), int(x0 - La * s), int(yb + (100 - Ha) * s))
    photo = Image.open(os.path.join(ref, "u1_ult_right.jpg")).convert("RGB")
    canvas = Image.new("RGB", (box[2] - box[0], box[3] - box[1]), (255, 255, 255))
    canvas.paste(photo, (-box[0], -box[1]))
    tiles.append(titled(canvas, "2. REAL  ULT upper, 16 in (photo of the upper alone)  -  right side"))
    tiles.append(titled(model_window(os.path.join(R, "ar57ultc_world_r.png"), True, La, Lb, Ha, Hb, 3.0),
                        "2. MODEL  AR-57 ULT Carbine  -  same window, same scale (on its lower)"))
    for gun, name in (("ar57", "AR-57 PDW"), ("ar57ultc", "AR-57 ULT Carbine")):
        a, b = quarter(os.path.join(R, gun + "_q_left.png")), quarter(os.path.join(R, gun + "_q_right.png"))
        h = max(a.height, b.height)
        pair = Image.new("RGB", (a.width + b.width + 20, h), BG)
        pair.paste(a, (0, (h - a.height) // 2))
        pair.paste(b, (a.width + 20, (h - b.height) // 2))
        tiles.append(titled(pair, "3. MODEL  %s  -  from the front left and the front right" % name))
    sheet = Image.new("RGB", (W, sum(t.height for t in tiles) + 10 * len(tiles)), (70, 70, 70))
    y = 0
    for t in tiles:
        sheet.paste(t, (0, y))
        y += t.height + 10
    sheet.save(out, quality=90)
    print(out, sheet.size)


main()
