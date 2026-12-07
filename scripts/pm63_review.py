"""Review sheets for one remodel pass of the PM-63 RAK (Pillow, numpy).

    py -I scripts/pm63_review.py RENDER_DIR [X0 Y0 X1 Y1 ZOOM]      (RENDER_DIR = render_pm63.py's output folder)

Without a box: RENDER_DIR/pm63_cmp.jpg (the measuring photo, the render in its frame, a 50 % blend) and
RENDER_DIR/pm63_views.jpg (the model's other views), the outline by column, photo beside render, in the
builder's (L, H) mm, and RENDER_DIR/pm63_cmp_<key>.jpg for each other level photo (stock out, right side, cocked). With a box in the photo's pixels: RENDER_DIR/pm63_cmp_X0_Y0.jpg, photo | render at ZOOM.
The photo's dark gun on a pale cloth: foreground = darker than 80 (glare on the steel reads as cloth: an edge that
jumps is glare, not shape); the acrylic stand does not count.
"""
import os, sys
import numpy as np
from PIL import Image
d = sys.argv[1].rstrip("/") + "/"
S, X0, Y0 = 7.096, 122.0, 728.0
ph = Image.open("references/pm63/grids/sally_004_level.jpg").convert("RGB")
r = Image.open(d + "pm63_photo_left.png").convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
rr = Image.alpha_composite(Image.new("RGBA", ph.size, (214, 210, 206, 255)), r).convert("RGB")
if len(sys.argv) > 2:
    x0, y0, x1, y1, z = [float(v) for v in sys.argv[2:7]]
    box = (int(x0), int(y0), int(x1), int(y1))
    a, b = ph.crop(box), rr.crop(box)
    sz = (int(a.width * z), int(a.height * z))
    out = Image.new("RGB", (sz[0] * 2 + 6, sz[1]))
    out.paste(a.resize(sz, Image.LANCZOS), (0, 0)); out.paste(b.resize(sz, Image.LANCZOS), (sz[0] + 6, 0))
    name = d + "pm63_cmp_%d_%d.jpg" % box[:2]
    out.save(name, quality=88)
    print(name, out.size)
    sys.exit()
box = (60, 380, 2540, 1480)
parts = [im.crop(box).resize((1240, 550), Image.LANCZOS) for im in (ph, rr, Image.blend(ph, rr, 0.5))]
out = Image.new("RGB", (1240, 550 * 3 + 8))
for i, im in enumerate(parts):
    out.paste(im, (0, i * 554))
out.save(d + "pm63_cmp.jpg", quality=88)


def view(name, w):
    im = Image.open(d + name).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getbbox())
    im = Image.alpha_composite(Image.new("RGBA", im.size, (150, 150, 152, 255)), im).convert("RGB")
    return im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)


rows = [[view("pm63_in_right.png", 900), view("pm63_out_left.png", 900)], [view("pm63_out_right.png", 900), view("pm63_in_top.png", 900)],
        [view("pm63_out_q_left.png", 900), view("pm63_out_q_right.png", 900)], [view("pm63_in_q_front.png", 900), view("pm63_in_q_rear.png", 900)],
        [view("pm63_in_bottom.png", 900), view("pm63_rear.png", 300)]]
sheet = Image.new("RGB", (1832, sum(max(i.height for i in row) + 12 for row in rows) + 12), (58, 58, 60))
y = 12
for row in rows:
    for i, im in enumerate(row):
        sheet.paste(im, (12 + i * 912, y))
    y += max(i.height for i in row) + 12
sheet.save(d + "pm63_views.jpg", quality=86)
fp = np.asarray(ph).astype(int).sum(2) / 3 < 80
fr = np.asarray(r)[..., 3] > 128


def run(fg, x):
    ys = np.nonzero(fg[:1500, x])[0]
    return "   none     " if not len(ys) else "%6.1f %6.1f" % (100 - (ys[0] - Y0) / S, 100 - (ys[-1] - Y0) / S)


print("    L   photo top/bottom  render top/bottom")
for L in range(2, 334, 12):
    x = int(round(X0 + L * S))
    print("%5d   %s     %s" % (L, run(fp, x), run(fr, x)))
print(d + "pm63_cmp.jpg", d + "pm63_views.jpg")
# the other level photos (scripts/pm63_points.json "_extras.photos"): photo | render | blend, cut to the gun
import json
for key, v in json.load(open("scripts/pm63_points.json"))["_extras"]["photos"].items():
    ph = Image.open("references/pm63/grids/" + v[0]).convert("RGB")
    r = Image.open(d + "pm63_photo_%s.png" % key).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    rr = Image.alpha_composite(Image.new("RGBA", ph.size, (214, 210, 206, 255)), r).convert("RGB")
    x0, y0, x1, y1 = r.getbbox()
    box = (max(x0 - 40, 0), max(y0 - 40, 0), min(x1 + 40, ph.width), min(y1 + 40, ph.height))
    parts = [im.crop(box) for im in (ph, rr, Image.blend(ph, rr, 0.5))]
    f = 1400 / parts[0].width
    parts = [im.resize((1400, int(im.height * f)), Image.LANCZOS) for im in parts]
    out = Image.new("RGB", (1400, sum(im.height + 6 for im in parts)))
    y = 0
    for im in parts:
        out.paste(im, (0, y)); y += im.height + 6
    out.save(d + "pm63_cmp_%s.jpg" % key, quality=88)
    print(d + "pm63_cmp_%s.jpg" % key)
