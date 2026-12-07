"""docs/sa26_passes.png: the Sa vz. 26 model beside its photos (Pillow).

    python3 -I scripts/make_sa26_passes.py RENDER_DIR       (RENDER_DIR = render_sa26.py's output folder)

Rows: both sides and both folded sides, photo | model; the model's quarter views; close-ups cut from the measuring
photo's frame (trigger, muzzle, rear, butt plate). Renders are flipped left-right: game space is the mirror image
of the real gun.
"""
import os, sys
sys.path.append(os.path.expanduser("~/ZomboidHub/tools/py"))
from PIL import Image, ImageDraw, ImageFont
d = sys.argv[1].rstrip("/") + "/"
W, BG = 1000, (58, 58, 60)
F = ImageFont.truetype(next(p for p in ("C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf") if os.path.exists(p)), 22)


def fit(im, w=W, h=None):
    im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)
    return im if h is None else im.crop((0, 0, w, min(h, im.height)))


def R(name, pad=30):
    im = Image.open(d + name).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    box = im.getbbox()
    im = im.crop((max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, im.width), min(box[3] + pad, im.height)))
    bg = Image.new("RGBA", im.size, (150, 150, 152, 255))
    return Image.alpha_composite(bg, im).convert("RGB")


def photo(path, box=None):
    im = Image.open(path).convert("RGB")
    return im.crop(box) if box else im


def pair(a, b, h):
    row = Image.new("RGB", (2 * W + 12, h), BG)
    for i, im in enumerate((a, b)):
        f = min(W / im.width, h / im.height)
        im = im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS)
        row.paste(im, (i * (W + 12) + (W - im.width) // 2, (h - im.height) // 2))
    return row


S = "references/sa26/"
O26 = S + "search/samopal_vz_26_top_view/02.jpg"
rows = [
    ("Right side, stock open: the measuring photo | the model", pair(photo(O26, (120, 480, 2400, 1340)), R("sa26_open_right.png"), 400)),
    ("Left side: Prague Military History Institute's vz. 26 | the model", pair(photo(S + "search/samopal_vz_26_pohled_shora_detail/13.jpg", (0, 60, 800, 340)), R("sa26_open_left.png"), 380)),
    ("Stock folded, right: a 1952 gun | the model", pair(photo(S + "raw/mz_000.jpg", (0, 850, 3840, 2500)), R("sa26_folded_right.png"), 440)),
    ("Stock folded, left (the photo's butt plate is swung forward; ours hangs as a foregrip, as on the right)", pair(photo(S + "raw/mz_004.jpg", (0, 950, 3840, 2600)), R("sa26_folded_left.png"), 440)),
    ("Three-quarter views of the model", pair(R("sa26_open_q_right.png"), R("sa26_folded_q_front.png"), 520)),
    ("", pair(R("sa26_open_q_left.png"), R("sa26_open_q_rear.png"), 520)),
]
# close-ups from the measuring photo's frame: photo | model
ph = Image.open(O26).convert("RGB")
rr = Image.open(d + "sa26_photo_right_full.png").convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
rr = Image.alpha_composite(Image.new("RGBA", rr.size, (150, 150, 152, 255)), rr).convert("RGB")
for title, box in (("Trigger, guard and safety", (1380, 680, 1640, 850)), ("Muzzle, barrel nut and front sight", (1960, 500, 2360, 740)),
                   ("Rear cap, rear sight and hinge block", (860, 500, 1260, 760)), ("Butt plate", (130, 770, 420, 1130))):
    rows.append((title + ": photo | model", pair(ph.crop(box), rr.crop(box), 420)))
H = sum(r.height + 44 for _, r in rows) + 20
s = Image.new("RGB", (2 * W + 12 + 40, H), BG)
dr = ImageDraw.Draw(s)
y = 10
for title, r in rows:
    dr.text((20, y + 8), title, font=F, fill=(235, 235, 235))
    s.paste(r, (20, y + 40))
    y += r.height + 44
s.save("docs/sa26_passes.png")
print("docs/sa26_passes.png", s.size)
