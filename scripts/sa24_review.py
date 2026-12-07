"""Review sheet for the Sa vz. 24's wooden stock against the Prague museum photo (Pillow, numpy).

    py -I scripts/sa24_review.py RENDER_DIR      (RENDER_DIR = render_sa26.py's output folder)

Writes RENDER_DIR/sa24_cmp.jpg (photo | render | blend, then the stock at 2x), docs/sa24_passes.png (the photo
beside the model, then the model's other views) and prints the stock's top and bottom
edge by column, photo beside render, in the builder's (L, H) mm. The photo's frame: L 0 at x 22.8 (the builder's
3 mm shift in), 1.704 px a mm, the bore at y 486; its soft shadow under the stock reads as stock (bottoms read low).
"""
import os, sys
import numpy as np
from PIL import Image
d = sys.argv[1].rstrip("/") + "/"
S, X0, Y0 = 1.704, 22.8, 486.0
ph = Image.open("references/sa26/search/samopal_vz_24_wooden_stock/02.jpg").convert("RGB")
r = Image.open(d + "sa24_photo_left.png").convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT).resize(ph.size, Image.LANCZOS)
rr = Image.alpha_composite(Image.new("RGBA", ph.size, (236, 236, 232, 255)), r).convert("RGB")
box = (0, 380, 1201, 880)
parts = [ph.crop(box), rr.crop(box), Image.blend(ph, rr, 0.5).crop(box)]
sb = (600, 420, 1201, 800)
for im in (ph, rr):
    parts.append(im.crop(sb).resize((1202, 760), Image.LANCZOS))
out = Image.new("RGB", (1202, sum(i.height + 4 for i in parts)))
y = 0
for im in parts:
    out.paste(im, (0, y)); y += im.height + 4
out.save(d + "sa24_cmp.jpg", quality=88)
fp = np.asarray(ph).astype(int).sum(2) / 3 < 185
fr = np.asarray(r)[..., 3] > 128


def run(fg, x):
    ys = np.nonzero(fg[380:900, x])[0]
    ys = ys[ys + 380 > Y0 + 12 * S]                      # under the tube
    return "   none     " if not len(ys) else "%6.1f %6.1f" % (100 - (ys[0] + 380 - Y0) / S, 100 - (ys[-1] + 380 - Y0) / S)


print("    L   photo top/bottom  render top/bottom")
for L in range(450, 690, 15):
    x = int(round(X0 + L * S))
    print("%5d   %s     %s" % (L, run(fp, x), run(fr, x)))
print(d + "sa24_cmp.jpg", out.size)


def view(name, w):
    im = Image.open(d + name).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getbbox())
    im = Image.alpha_composite(Image.new("RGBA", im.size, (150, 150, 152, 255)), im).convert("RGB")
    return im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)


rows = [[ph.crop(box), rr.crop(box)], [parts[3], parts[4]], [view("sa24_right.png", 1200), view("sa24_top.png", 1200)],
        [view("sa24_q_left.png", 1200), view("sa24_q_right.png", 1200)], [view("sa24_q_rear.png", 1200), view("sa24_rear.png", 300)]]
sheet = Image.new("RGB", (2440, sum(max(i.height for i in r) + 16 for r in rows) + 16), (58, 58, 60))
y = 16
for r in rows:
    for i, im in enumerate(r):
        sheet.paste(im, (16 + i * 1216, y))
    y += max(i.height for i in r) + 16
sheet.save("docs/sa24_passes.png")
print("docs/sa24_passes.png", sheet.size)
