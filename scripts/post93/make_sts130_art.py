#!/usr/bin/env python3
"""Icons and world-model textures for Post-93's 12.7x55mm STs-130 rounds and boxes (gen_post93_ammo.py, calibre
127x55STs), the VKS's (2026-12-15).

Derived from Guns of Marz's own PNGs and meshes (read only) with the helpers of make_art.py, make_68x51_art.py's way;
nothing is hand-edited and every run writes the same bytes.

Rounds. GoM has no STs-130: drawn on its 762x51_Round mesh (Nato_Round_Base: brass case, copper bullet), which
gen_post93_ammo.py scales to the real 97 mm (a stand-in: its case has a neck, the real one is straight). Colours from
two photos: the four labelled rounds (references/vks/search/всск_выхлоп_магазин/19.jpg: PT, PT2, VPS, PU) and three
filled cases (вкс_выхлоп_вид_сверху/18.jpg: VPS, PT2, PT). Every round has the red sealant ring at the case mouth.
  STs-130   the standard round: plain copper (no photo of it labelled; the PT's jacket)
  PT        sniper: plain copper
  PT2       solid bronze sniper: the whole bullet a pale dull bronze
  VPS       higher penetration: a stepped bullet, a short copper point on a dull grey-pink sleeve (painted, the mesh's
            ogive is not stepped)
Boxes. Our own model of the real case (build_sts130_box.py): a black hinged plastic case of five, rounds lying in
ribbed slots (18.jpg), the lid open flat beside it. The real lid carries a plain white warning sticker (26.jpg); ours,
inside the open lid, is ours: the wolverine (make_127x55_art.draw_wolverine, original art) and "12.7x55" on a navy
band, the load's name, "x5", a stripe in the load's colour (no maker's name: user, 2026-12-16, "never add animal
names ever again"; ROSOMAKHA until then). No real maker's name or mark.

Usage:  python -I scripts/post93/make_sts130_art.py              rounds and the stickers (box_art/sts130_*)
        blender -b --factory-startup -P scripts/post93/build_sts130_box.py   the box model and its textures
        python -I scripts/post93/make_sts130_art.py --icons      also the box icons (needs the model)
        python -I scripts/post93/make_sts130_art.py --sheet [P]  also a contact sheet (default docs/post93_sts130_art_sheet.png)
"""

import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import make_art as A  # noqa: E402
import make_ammo_art as M  # noqa: E402
import make_127x55_art as R127  # noqa: E402  (draw_wolverine, the boxes' colours)

ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media/textures")
SHEET = os.path.join(ROOT, "docs/post93_sts130_art_sheet.png")
PREFIX = "GunsOfTienPost93_127x55STs_"
GEO, BASE_TEX, BASE_ICON = "762x51_Round", "Nato_Round_Base", "item_762x51_Round_Base.png"

RING = (168, 30, 34)             # the sealant ring at the case mouth (18.jpg)
RING_TO = 0.05                   # of the bullet's length from the mouth
BRONZE = (178, 150, 98)          # PT2's solid bronze, dull (18.jpg's top right case)
SLEEVE = (150, 124, 116)         # VPS's sleeve, grey with a pink cast (18.jpg's left case)
POINT_FROM = 0.72                # VPS's copper point: the last 28 % (19.jpg: about 11 of 40 mm)
WHITE = (238, 236, 228)

# art suffix: (bullet paint layers after the ring, sticker label, stripe colour)
def loads():
    return {
        "STs130": ([], "STs-130", (176, 92, 52)),
        "PT": ([], "STs-130PT", (52, 104, 62)),
        "PT2": ([(RING_TO, 1.0, BRONZE)], "STs-130PT2", (150, 120, 60)),
        "VPS": ([(RING_TO, POINT_FROM, SLEEVE)], "STs-130VPS", A.set_hue(R127.RED, A.hue_of(M.gom("AP")["tip"])[0])),
    }


def paint_list(art):
    layers, _, _ = loads()[art]
    return [(0.0, RING_TO, RING)] + layers


def make_round(art):
    base = Image.open(os.path.join(A.GOM_ROUNDS, BASE_TEX + ".png")).convert("RGBA")
    world = A.paint_round_texture(base, A.bullet_fractions(GEO), paint_list(art))
    icon = Image.open(os.path.join(A.GOM_TEX, BASE_ICON)).convert("RGBA")
    icon = A.transfer_icon(icon, A.load_mesh(A.ROUNDS_FBX, GEO), A.CAMERAS[BASE_ICON], base, world)
    return icon, world


# The sticker inside the box's open lid, painted onto build_sts130_box.py's model (Blender's Python has no Pillow):
# STICKER_MM wide (across the slots) by tall (along the rounds), PX texels a mm, the image's top the lid's far end.
PX = 4
STICKER_MM = (72, 56)
BOX_ART = os.path.join(HERE, "box_art")


def sticker(art):
    _, label, stripe = loads()[art]
    w, h = STICKER_MM[0] * PX, STICKER_MM[1] * PX
    img = Image.new("RGBA", (w, h), WHITE + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, w - 1, 70), fill=R127.NAVY)
    M.picture(img, R127.draw_wolverine(), (6, 4, 72, 66))
    # no maker's name (user, 2026-12-16: "for box art, remove the animal name. never add animal names ever again"):
    # the calibre takes its place on the band
    M.text(img, (80, 10, w - 10, 60), "12.7x55", R127.CREAM)
    d.rectangle((0, 78, w - 1, 98), fill=stripe)
    M.text(img, (14, 108, w - 14, 162), label, R127.NAVY)
    M.text(img, (14, 172, w - 14, 212), "x5", R127.NAVY)
    d.rectangle((1, 1, w - 2, h - 2), outline=(190, 188, 180))
    return img


def build():
    written = []
    for art in loads():
        rnd = PREFIX + "Round_" + art
        icon, world = make_round(art)
        written += [(save(icon, os.path.join(OUT, "item_%s.png" % rnd)), "render of %s" % GEO),
                    (save(world, os.path.join(OUT, "worlditems", "GunsOfTienPost93", "Rounds", rnd + ".png")),
                     "%s.png repainted" % BASE_TEX),
                    (save(sticker(art), os.path.join(BOX_ART, "sts130_%s_sticker.png" % art)), "lid sticker")]
    return written


BOX_FBX = os.path.join(os.path.dirname(OUT), "models_X", "weapons", "parts", "GunsOfTienPost93_STs130_Box.fbx")
BOX_NODE = "GunsOfTienPost93_STs130_Box"
# from above the tray's front corner, so the five rounds and the sticker in the open lid both show
BOX_CAMERA = {"yaw": 200.0, "pitch": 58.0, "roll": 0.0, "bbox": (1, 1, 31, 31)}


def box_icons():
    """Rendered from build_sts130_box.py's model and textures with make_mp7_art.py's renderer in a neutral light, as
    make_127x55_art.box_icons."""
    import make_mp7_art as RR
    mag = json.load(open(RR.CAMERAS_JSON))["magazine"]["light"]
    grey = [sum(c[0] for c in mag["coef"]) / 3.0 * 1.25, sum(c[1] for c in mag["coef"]) / 3.0 * 1.25]
    light = {"dir": mag["dir"], "coef": [grey, grey, grey]}
    tris = [([(p[1], p[2], p[0]) for p in ps], uvs) for ps, uvs in RR.load_game(BOX_FBX, BOX_NODE)]
    written = []
    for art in loads():
        box = PREFIX + "Box_" + art
        tex = RR.img(os.path.join(OUT, "worlditems", "GunsOfTienPost93", "Boxes", box + ".png"))
        icon = RR.shade([(tris, 0)], [tex], dict(BOX_CAMERA), light)
        written.append((save(icon, os.path.join(OUT, "item_%s.png" % box)), "render of %s" % BOX_NODE))
    return written


def save(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    return path


def contact_sheet(path, scale=6):
    cell = 32 * scale
    pad, label_h = 12, 18
    font = ImageFont.truetype(A.FONT, 13)
    arts = list(loads())
    icons = [("GoM 7.62x51 Round", Image.open(os.path.join(A.GOM_TEX, BASE_ICON)))]
    icons += [(a, Image.open(os.path.join(OUT, "item_%sRound_%s.png" % (PREFIX, a)))) for a in arts]
    boxes = [(a + " box", os.path.join(OUT, "item_%sBox_%s.png" % (PREFIX, a))) for a in arts]
    icons += [(t, Image.open(p)) for t, p in boxes if os.path.exists(p)]
    per_row = 5
    rows = (len(icons) + per_row - 1) // per_row
    width = pad + per_row * (cell + pad)
    height = pad + rows * (label_h + cell + pad) + label_h + 2 * STICKER_MM[1] * 2 + pad
    sheet = Image.new("RGBA", (max(width, pad + 4 * (STICKER_MM[0] * 2 + pad)), height), (78, 80, 88, 255))
    d = ImageDraw.Draw(sheet)
    for i, (text, img) in enumerate(icons):
        x = pad + (i % per_row) * (cell + pad)
        y = pad + (i // per_row) * (label_h + cell + pad)
        d.text((x, y), text, font=font, fill=(255, 255, 255, 255))
        d.rectangle((x, y + label_h, x + cell - 1, y + label_h + cell - 1), fill=(96, 98, 108, 255))
        sheet.alpha_composite(img.convert("RGBA").resize((cell, cell), Image.NEAREST), (x, y + label_h))
    y = pad + rows * (label_h + cell + pad)
    for i, a in enumerate(arts):
        x = pad + i * (STICKER_MM[0] * 2 + pad)
        d.text((x, y), a + " sticker", font=font, fill=(255, 255, 255, 255))
        st = Image.open(os.path.join(BOX_ART, "sts130_%s_sticker.png" % a)).resize((STICKER_MM[0] * 2, STICKER_MM[1] * 2))
        sheet.alpha_composite(st, (x, y + label_h))
    sheet.save(path)


if __name__ == "__main__":
    for path, source in build() + (box_icons() if "--icons" in sys.argv else []):
        img = Image.open(path)
        print("%-80s %dx%d %s  <- %s" % (os.path.relpath(path, ROOT), img.width, img.height, img.mode, source))
    if "--sheet" in sys.argv:
        i = sys.argv.index("--sheet")
        target = sys.argv[i + 1] if len(sys.argv) > i + 1 and not sys.argv[i + 1].startswith("--") else SHEET
        contact_sheet(target)
        print("sheet", target)
