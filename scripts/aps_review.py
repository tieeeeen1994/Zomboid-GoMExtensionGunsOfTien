"""Review sheets for one pass of the APS Stechkin (Pillow, numpy).

    py -I scripts/aps_review.py RENDER_DIR [X0 Y0 X1 Y1 ZOOM]       (RENDER_DIR = render_aps.py's output folder)

Without a box: RENDER_DIR/aps_cmp.jpg (the measuring photo, the render in its frame, a 50 % blend),
RENDER_DIR/aps_views.jpg (the other views) and the outline, photo beside render, in the builder's (L, H) mm: top and
bottom by column, then front and rear by row (upright edges: a column scan never sees them). With a box in the
photo's pixels: RENDER_DIR/aps_cmp_X0_Y0.jpg, photo | render at ZOOM. The photo's gun on white: foreground = darker
than 215 (the two corner logos lie outside the rows and columns scanned).
"""
import sys
import numpy as np
from PIL import Image
d = sys.argv[1].rstrip("/") + "/"
S, X0, Y0 = 6.289, 36.0, 994.0
ph = Image.open("references/aps/grids/l3_level.jpg").convert("RGB")
r = Image.open(d + "photo_left.png").convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT).resize(ph.size, Image.LANCZOS)
rr = Image.alpha_composite(Image.new("RGBA", ph.size, (236, 236, 236, 255)), r).convert("RGB")
if len(sys.argv) > 2:
    x0, y0, x1, y1, z = [float(v) for v in sys.argv[2:7]]
    box = (int(x0), int(y0), int(x1), int(y1))
    big = Image.open(d + "photo_left.png").convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    big = Image.alpha_composite(Image.new("RGBA", big.size, (236, 236, 236, 255)), big).convert("RGB")
    a, b = ph.crop(box), big.crop(tuple(v * 2 for v in box))
    sz = (int(a.width * z), int(a.height * z))
    out = Image.new("RGB", (sz[0] * 2 + 6, sz[1]))
    out.paste(a.resize(sz, Image.LANCZOS), (0, 0)); out.paste(b.resize(sz, Image.LANCZOS), (sz[0] + 6, 0))
    name = d + "aps_cmp_%d_%d.jpg" % box[:2]
    out.save(name, quality=90); print(name, out.size); sys.exit()
parts = [im.resize((1152, 768), Image.LANCZOS) for im in (ph, rr, Image.blend(ph, rr, 0.5))]
out = Image.new("RGB", (1152 * 2 + 6, 768 * 2 + 6), (40, 40, 40))
for i, im in enumerate(parts):
    out.paste(im, ((i % 2) * 1158, (i // 2) * 774))
out.save(d + "aps_cmp.jpg", quality=88)


def view(name, w):
    im = Image.open(d + name).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getbbox())
    im = Image.alpha_composite(Image.new("RGBA", im.size, (150, 150, 152, 255)), im).convert("RGB")
    return im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)


rows = [[view("right.png", 900), view("q_left.png", 900)], [view("q_right.png", 900), view("q_top_left.png", 900)],
        [view("q_front_left.png", 900), view("q_back_right.png", 900)], [view("fired_left.png", 900), view("nomag_under.png", 700)],
        [view("top.png", 900), view("back.png", 260), view("front.png", 260), view("mag_q.png", 260)]]
sheet = Image.new("RGB", (1832, sum(max(i.height for i in row) + 12 for row in rows) + 12), (58, 58, 60))
y = 12
for row in rows:
    x = 12
    for im in row:
        sheet.paste(im, (x, y)); x += im.width + 12
    y += max(i.height for i in row) + 12
sheet.save(d + "aps_views.jpg", quality=86)
fp = np.asarray(ph).astype(int).sum(2) / 3 < 215
fr = np.asarray(r)[..., 3] > 128
fp[:60, :60] = False; fp[940:, 1440:] = False


def ends(v, lo, to_mm):
    i = np.nonzero(v)[0]
    return "   none     " if not len(i) else "%6.1f %6.1f" % (to_mm(i[0] + lo), to_mm(i[-1] + lo))


print("    L   photo top/bottom  render top/bottom")
for L in range(2, 226, 8):
    x = int(round(X0 + L * S))
    print("%5d   %s     %s" % (L, ends(fp[:, x], 0, lambda y: (Y0 - y) / S), ends(fr[:, x], 0, lambda y: (Y0 - y) / S)))
print("    H   photo front/rear  render front/rear")
for H in range(2, 154, 8):
    y = int(round(Y0 - H * S))
    print("%5d   %s     %s" % (H, ends(fp[y], 0, lambda x: (x - X0) / S), ends(fr[y], 0, lambda x: (x - X0) / S)))
print(d + "aps_cmp.jpg", d + "aps_views.jpg")
