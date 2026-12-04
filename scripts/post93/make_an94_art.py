"""AN-94 review sheets (Pillow).

    py -I scripts/post93/make_an94_art.py PASSES_DIR

PASSES_DIR holds one folder per remodel pass (p0 .. p10), each filled by render_an94.py and an94_sheets.py
(tmp/an94/pass.sh N). Writes:
    docs/post93_an94_passes.png    every pass: the right side (mirrored back to the true view) and the 3/4 from the left
    docs/post93_an94_preview.png   the last pass: the measuring photo over the model framed the same, the overlays of
                                   the trigger group, grip and muzzle, and the 3/4, front and rear views
Game space is the mirror image of the game's view, so side renders are flipped left-right before they are shown.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
D = sys.argv[1]
PASSES = sorted((p for p in os.listdir(D) if p.startswith("p") and p[1:].isdigit()), key=lambda p: int(p[1:]))
BG = (46, 46, 48)
GREY = (150, 150, 150)


def font(size):
    for f in ("C:/Windows/Fonts/bahnschrift.ttf", "C:/Windows/Fonts/arial.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def trimmed(path, mirror=False):
    im = Image.open(path).convert("RGBA")
    if mirror:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im.crop(im.getbbox())


def fit(im, w, h):
    im = im.copy()
    im.thumbnail((w, h), Image.LANCZOS)
    return im


def on_grey(im):
    g = Image.new("RGB", im.size, GREY)
    g.paste(im, (0, 0), im)
    return g


NOTES = {
    "p0": "first build: profiles off the 5 mm grid crops of c_002",
    "p1": "magazine seat fitted to the photo (IoU 0.81); sight ring, drum, handguard cap, ribs, rear sight guards, stock curve",
    "p2": "sight read off a 14 px/mm crop; trigger traced off the photo; guard measured column by column",
    "p3": "left side off c_003: selector bar, rail recess, marks, button, hinge stud; rounder sections",
    "p4": "brake as one figure-8 body (c_021, c_001), keyhole ports left, recessed discs right",
    "p5": "receiver's lower front to H 60, handguard foot and cut-back corner (12 px/mm crop)",
    "p6": "brake size measured off the render; stock latch, sling loop, lower-edge slot",
    "p7": "bright lower tube, chequered grip panel, rounded handguard ends, mag catch toe, worn edges",
    "p8": "bayonet plate, sight base step and barrel sleeve (c_021); drum knurling",
    "p9": "left-side overlay on c_003; stock release lever on the left",
    "p10": "tones a step lighter; brake outline unfolded (its shell had been inside out); back faces culled",
    "p11": "your review: charging handle = arm + knob pointing out (c_001/c_002/c_004); stock re-traced, butt pad, normals",
}


def passes_sheet():
    f, fs = font(30), font(20)
    rows = []
    for p in PASSES:
        side = os.path.join(D, p, "an94_right.png")
        q = os.path.join(D, p, "an94_q_left.png")
        if not os.path.exists(side):
            continue
        a = on_grey(fit(trimmed(side, True), 1100, 300))
        b = on_grey(fit(trimmed(q), 600, 300))
        row = Image.new("RGB", (1800, 360), BG)
        d = ImageDraw.Draw(row)
        d.text((16, 10), "PASS %s" % p[1:], font=f, fill=(235, 235, 235))
        d.text((170, 16), NOTES.get(p, ""), font=fs, fill=(200, 200, 200))
        row.paste(a, (16, 52))
        row.paste(b, (1180, 52))
        rows.append(row)
    sheet = Image.new("RGB", (1800, 360 * len(rows)), BG)
    for i, r in enumerate(rows):
        sheet.paste(r, (0, i * 360))
    out = os.path.join(ROOT, "docs/post93_an94_passes.png")
    sheet.save(out)
    print(out, sheet.size)


def preview_sheet():
    last = os.path.join(D, PASSES[-1])
    photo = Image.open(os.path.join(ROOT, "references/an94/raw/c_002.jpg")).convert("RGB")
    render = Image.open(os.path.join(last, "an94_photo.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    box = (0, 440, 1920, 1060)
    ph, rd = photo.crop(box), on_grey(render.crop(box))
    W = 1920
    f = font(34)
    parts = []
    t = Image.new("RGB", (W, 60), BG)
    ImageDraw.Draw(t).text((16, 10), "AN-94: Commons' 'AN-94 Abakan (3)' (right side) over the model, framed the same",
                           font=f, fill=(235, 235, 235))
    parts += [t, ph, rd]
    for name in ("trig", "grip", "muzzle"):
        ov = Image.open(os.path.join(last, "ov_%s.png" % name)).convert("RGB")
        parts.append(fit(ov, W, 420))
    views = Image.open(os.path.join(last, "views.png")).convert("RGB")
    parts.append(fit(views, W, 2400))
    H = sum(p.height + 10 for p in parts)
    sheet = Image.new("RGB", (W, H), BG)
    y = 0
    for p in parts:
        sheet.paste(p, (0, y))
        y += p.height + 10
    out = os.path.join(ROOT, "docs/post93_an94_preview.png")
    sheet.save(out)
    print(out, sheet.size)


passes_sheet()
preview_sheet()
