#!/usr/bin/env python3
"""Icons and world-model textures for Post-93's 12.7x55mm rounds and boxes (gen_post93_ammo.py, calibre 127x55),
the ASh-12.7's PS-12 family (2026-12-05).

Everything is derived from Guns of Marz's own PNGs and meshes (read only) with the helpers of make_art.py and
make_ammo_art.py, as make_762x25_9x18_art.py does; nothing is hand-edited and every run writes the same bytes.

Rounds. GoM has no 12.7x55mm: drawn on its 4570_Round mesh (the nearest long straight rifle case; the .45-70 is
rimmed and shoulderless, the 12.7x55 rimless with a slight shoulder: a stand-in) with its own texture,
Pistol_Standard_Round_Base (brass: Wikipedia's ShAK-12 page calls the case brass). Icons rendered with a camera fitted
to GoM's item_4570_Round_Base.png (make_art.fit_camera). Colours from a photo of the four real rounds beside
their labels (references/ash12/search/аш_12_магазин_10_патронов/09.jpg): every bullet in GoM's copper jacket (the
texture's own bullet is brass-yellow), then
  PS-12  heavy ("с тяжёлой пулей"): plain copper
  PS-12A light ("с лёгкой пулей"): a grey steel point over the copper
  PS-12B armour piercing ("с бронебойной пулей"): a small black tip
  PD-12  duplex ("двухпульный"): the whole visible bullet grey
Boxes. Our own model of the real box (build_127x55_box.py; user, 2026-12-06: "boxes only contain 10 rounds", "let's
make our own model"): аш_12_магазин_10_патронов/24.jpg, a narrow kraft carton opening at the top, ten rounds bullet
up in a 2 x 5 divider, stamped in blue. Its print ("make the boxes good looking though like what we have right
now"): kraft card, a snarling wolverine's head (draw_wolverine, original art) beside "12.7x55" on a printed navy
panel (no maker's name: user, 2026-12-16, "never add animal names ever again"; ROSOMAKHA until then), the load in a blue stamped frame with "x10", a broad stripe
in the load's colour; the ends the calibre and load in blue. Drawn here as canvases (box_art/127x55_<load>_side /
_end.png) that the Blender script paints onto the model; the icons are rendered from that model (box_icons, after
the Blender run). Earlier: GoM's 9x19 handgun box repainted (2026-12-05, dark brown and khaki; then kraft).
No real maker's name or mark.

Usage:  py scripts/post93/make_127x55_art.py              rounds and the box prints (box_art/127x55_*)
        blender -b --factory-startup -P scripts/post93/build_127x55_box.py   the box model and its textures
        py scripts/post93/make_127x55_art.py --icons      also the box icons (needs the model)
        py scripts/post93/make_127x55_art.py --sheet [P]  also write a contact sheet (default docs/post93_127x55_art_sheet.png)
"""

import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
import make_art as A  # noqa: E402
import make_ammo_art as M  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media/textures")
SHEET = os.path.join(ROOT, "docs/post93_127x55_art_sheet.png")
PREFIX = "GunsOfTienPost93_"

GEOMETRY, TEXTURE = "4570_Round", "Pistol_Standard_Round_Base"
CAMERA = dict(yaw=269.0, pitch=10.5, roll=45.0, bbox=(0, 0, 32, 32))   # fitted to item_4570_Round_Base.png

CREAM = (232, 222, 192)
KRAFT = (190, 160, 118)        # the real box's card, in light (24.jpg: 165,143,129 shaded to 210,200,198 lit)
STAMP = (44, 70, 140)          # its blue stamp ink
NAVY = (30, 40, 74)            # the maker's printed panel
RED = (150, 40, 34)
STEEL_GREY = (150, 154, 160)
LEAD_GREY = (118, 120, 126)
TIP_BLACK = (30, 30, 32)



def draw_wolverine(size=400):
    """The boxes' mascot: a wolverine's head, front on and snarling: the broad dark brown head with the pale tan band
    over the brow and down the cheeks that marks a wolverine, small round ears, small fierce eyes, the black muzzle,
    the mouth open on its fangs. Drawn here (original art), 4x supersampled, outlined and cropped to itself so it
    reads at 25 texels."""
    k = 4
    img = Image.new("RGBA", (220 * k, 200 * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    OUTL, FUR, DARK = (14, 10, 8, 255), (70, 48, 32, 255), (34, 24, 18, 255)
    TAN, MUZZLE, MOUTH, FANG = (204, 168, 112, 255), (26, 20, 16, 255), (150, 34, 30, 255), (246, 240, 222, 255)
    # ears: small, low and set wide on the flat skull
    for ear in ((14, 56, 44, 84), (176, 56, 206, 84)):
        d.ellipse(P([ear[:2], ear[2:]]), fill=FUR, outline=OUTL, width=3 * k)
        d.ellipse(P([(ear[0] + 9, ear[1] + 9), (ear[2] - 9, ear[3] - 9)]), fill=DARK)
    # head: low, flat-topped and wide, heavy jowls, a short blunt muzzle
    head = [(24, 78), (52, 56), (110, 50), (168, 56), (196, 78), (210, 112), (196, 144), (166, 168), (138, 184),
            (110, 188), (82, 184), (54, 168), (24, 144), (10, 112)]
    d.polygon(P(head), fill=FUR)
    # the pale band: a broad stripe across the brow running down both sides of the head to the jowls
    d.polygon(P([(24, 80), (52, 60), (110, 56), (168, 60), (196, 80), (210, 112), (200, 140), (186, 132),
                 (186, 104), (164, 80), (110, 72), (56, 80), (34, 104), (34, 132), (20, 140), (10, 112)]), fill=TAN)
    d.polygon(P(head), outline=OUTL, width=4 * k)
    # dark mask between the eyes down to the muzzle
    d.polygon(P([(80, 82), (140, 82), (132, 128), (110, 140), (88, 128)]), fill=DARK)
    # angry brows and small eyes
    for eye, brow in (((72, 92, 90, 108), [(60, 82), (96, 98)]), ((130, 92, 148, 108), [(160, 82), (124, 98)])):
        d.ellipse(P([eye[:2], eye[2:]]), fill=(214, 164, 44, 255), outline=OUTL, width=2 * k)
        d.ellipse(P([(eye[0] + 6, eye[1] + 4), (eye[2] - 6, eye[3] - 4)]), fill=OUTL)
        d.line(P(brow), fill=OUTL, width=6 * k)
    # muzzle and nose
    d.ellipse(P([(82, 118), (138, 158)]), fill=MUZZLE, outline=OUTL, width=2 * k)
    d.polygon(P([(96, 120), (124, 120), (118, 134), (102, 134)]), fill=(8, 8, 8, 255))
    # snarling open mouth with fangs top and bottom
    mouth = [(78, 156), (142, 156), (132, 184), (110, 190), (88, 184)]
    d.polygon(P(mouth), fill=MOUTH, outline=OUTL, width=3 * k)
    for x in (90, 124):
        d.polygon(P([(x, 156), (x + 8, 156), (x + 4, 172)]), fill=FANG, outline=OUTL, width=k)
        d.polygon(P([(x + 1, 184), (x + 7, 184), (x + 4, 170)]), fill=FANG, outline=OUTL, width=k)
    for x in (100, 107, 114):
        d.polygon(P([(x, 156), (x + 5, 156), (x + 2, 162)]), fill=FANG)
    img = img.crop(img.getbbox())
    s = size / max(img.size)
    return img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.LANCZOS)


# The box's own model (build_127x55_box.py, Blender) is painted from these prints, drawn here because Blender's Python
# has no Pillow: one per load for the long sides (both alike) and one for the ends, PX texels a mm, the image's top
# the box's open top. Sizes in build_127x55_box.py's BOX (outer 36 x 87 x 80 mm).
PX = 4
SIDE_MM, END_MM = (87, 80), (36, 80)
BOX_ART = os.path.join(HERE, "box_art")


def side_canvas(spec):
    """The long side: the navy panel (the wolverine and "12.7x55" in cream), the load's name in
    a stamped frame in blue ink with the count, a broad stripe in the load's colour."""
    w, h = SIDE_MM[0] * PX, SIDE_MM[1] * PX
    img = Image.new("RGBA", (w, h), KRAFT + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((10, 14, w - 11, 150), fill=NAVY)
    M.picture(img, draw_wolverine(), (16, 18, 140, 146))
    # no maker's name (user, 2026-12-16: "for box art, remove the animal name. never add animal names ever again")
    M.text(img, (148, 40, w - 20, 124), "12.7x55", CREAM)
    d.rectangle((0, 170, w - 1, 196), fill=spec["stripe"])
    for k in range(3):                                   # the stamp's frame, a little heavy as a hand stamp
        d.rectangle((24 + k, 216 + k, 250 - k, 300 - k), outline=STAMP)
    M.text(img, (34, 226, 240, 290), spec["load"], STAMP)
    M.text(img, (262, 236, w - 16, 282), "x10", STAMP)
    return img


def end_canvas(spec):
    """The ends: the stripe at the sides' height, calibre, load and count in blue reading bottom to top."""
    w, h = END_MM[0] * PX, END_MM[1] * PX
    img = Image.new("RGBA", (w, h), KRAFT + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 170, w - 1, 196), fill=spec["stripe"])
    M.text(img, (30, 14, w - 30, 160), "12.7x55", STAMP, True)
    M.text(img, (34, 206, w - 34, h - 14), spec["load"], STAMP, True)
    return img


COPPER = None


def make_round(tip, f0):
    global COPPER
    if COPPER is None:
        COPPER = M.copper()
    M.REF_ICON, M.REF_GEOMETRY, M.REF_TEXTURE = "item_9x19_Round_Base.png", "9x19_Round", TEXTURE
    M._model = None
    fractions = A.bullet_fractions(GEOMETRY)
    # the bullet in GoM's copper jacket (Nato_Round_Base's), so the tips stand out as on GoM's own rounds
    base = M.paint_texture(Image.open(os.path.join(A.GOM_ROUNDS, TEXTURE + ".png")).convert("RGBA"), fractions,
                           [(0.0, 1.0, COPPER, 1.0)])
    icon = M.render_round_icon(GEOMETRY, base, CAMERA)
    if tip is None:
        return icon, base
    world = M.paint_texture(base, fractions, [(f0, 1.0, tip, 1.0)])
    icon = A.paint_round_icon(icon, GEOMETRY, CAMERA, fractions, [(f0, 1.0, M.icon_colour(tip))])
    return icon, world


# (art suffix, (paint colour, from f) or None, box label, side text, lid sticker, box colour, label band, label ink)
# the PD-12 box olive (user, 2026-12-05: "duplex and light looks the same": both were grey-blue)
def loads():
    ap = M.gom("AP")
    return [("PS12", None, "PS-12", "PS-12 HEAVY", "STANDARD", RED, (236, 226, 200), (60, 24, 20)),
            ("PS12A", (STEEL_GREY, 0.45), "PS-12A", "PS-12A LIGHT", "LIGHT", (92, 104, 120), (220, 226, 234),
             (36, 44, 58)),
            ("PS12B", (TIP_BLACK, 0.75), "PS-12B AP", "PS-12B AP", "AP", A.set_hue(RED, A.hue_of(ap["tip"])[0]),
             ap["band"], ap["text"]),
            ("PD12", (LEAD_GREY, 0.0), "PD-12", "PD-12 DUPLEX", "DUPLEX", (74, 92, 48), (222, 230, 204),
             (36, 48, 24))]


def build():
    written = []
    for art, tip, label, side, sticker, colour, band, ink in loads():
        rnd, box = "%s127x55_Round_%s" % (PREFIX, art), "%s127x55_Box_%s" % (PREFIX, art)
        icon, world = make_round(*(tip or (None, 0.0)))
        written += [(save(icon, os.path.join(OUT, "item_%s.png" % rnd)), "render of %s" % GEOMETRY),
                    (save(world, os.path.join(OUT, "worlditems", "GunsOfTienPost93", "Rounds", rnd + ".png")),
                     "%s.png, tip %s" % (TEXTURE, tip))]
        spec = dict(stripe=colour, load=label)
        written += [(save(side_canvas(spec), os.path.join(BOX_ART, "127x55_%s_side.png" % art)), "side print"),
                    (save(end_canvas(spec), os.path.join(BOX_ART, "127x55_%s_end.png" % art)), "end print")]
    return written


BOX_FBX = os.path.join(os.path.dirname(OUT), "models_X", "weapons", "parts", "GunsOfTienPost93_127x55_Box.fbx")
BOX_NODE = "GunsOfTienPost93_127x55_Box"
# seen steeply from above a front corner, so the divider's ten slots with their tips and one long side's print all
# show (pitch 35 hid the tips behind the rim)
BOX_CAMERA = {"yaw": 330.0, "pitch": 60.0, "roll": 0.0, "bbox": (2, 2, 30, 30)}


def box_icons():
    """The box icons, rendered from build_127x55_box.py's model and textures with make_mp7_art.py's renderer in a
    neutral light (its magazine light, the channels averaged, as make_m249_art.py's link boxes)."""
    import make_mp7_art as R
    mag = json.load(open(R.CAMERAS_JSON))["magazine"]["light"]
    grey = [sum(c[0] for c in mag["coef"]) / 3.0 * 1.25, sum(c[1] for c in mag["coef"]) / 3.0 * 1.25]
    light = {"dir": mag["dir"], "coef": [grey, grey, grey]}
    # the model is built height along x; the renderer's upright frame is (y, z, x)
    tris = [([(p[1], p[2], p[0]) for p in ps], uvs) for ps, uvs in R.load_game(BOX_FBX, BOX_NODE)]
    written = []
    for art, *_ in loads():
        box = "%s127x55_Box_%s" % (PREFIX, art)
        tex = R.img(os.path.join(OUT, "worlditems", "GunsOfTienPost93", "Boxes", box + ".png"))
        icon = R.shade([(tris, 0)], [tex], dict(BOX_CAMERA), light)
        written.append((save(icon, os.path.join(OUT, "item_%s.png" % box)), "render of %s" % BOX_NODE))
    return written


def save(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    return path


COL = 310


def contact_sheet(path, scale=6):
    cell = 32 * scale
    pad, label_h = 12, 18
    font = ImageFont.truetype(A.FONT, 13)
    arts = [l[0] for l in loads()]
    icons = [("GoM .45-70 Round", Image.open(os.path.join(A.GOM_TEX, "item_4570_Round_Base.png")))]
    icons += [(a, Image.open(os.path.join(OUT, "item_%s127x55_Round_%s.png" % (PREFIX, a)))) for a in arts]
    icons += [("GoM 556x45 Box", Image.open(os.path.join(A.GOM_TEX, "item_556x45_Box.png")))]
    icons += [(a + " box", Image.open(os.path.join(OUT, "item_%s127x55_Box_%s.png" % (PREFIX, a)))) for a in arts]
    per_row = 5
    rows = (len(icons) + per_row - 1) // per_row
    width = max(pad + per_row * (cell + pad), pad + len(arts) * (COL + pad))
    height = pad + rows * (label_h + cell + pad) + (label_h + 256 + pad) + 240
    sheet = Image.new("RGBA", (width, height), (78, 80, 88, 255))
    d = ImageDraw.Draw(sheet)
    for i, (text, img) in enumerate(icons):
        x = pad + (i % per_row) * (cell + pad)
        y = pad + (i // per_row) * (label_h + cell + pad)
        d.text((x, y), text, font=font, fill=(255, 255, 255, 255))
        d.rectangle((x, y + label_h, x + cell - 1, y + label_h + cell - 1), fill=(96, 98, 108, 255))
        sheet.alpha_composite(img.convert("RGBA").resize((cell, cell), Image.NEAREST), (x, y + label_h))
    y = pad + rows * (label_h + cell + pad)
    for i, a in enumerate(arts):
        x = pad + i * (COL + pad)
        d.text((x, y), a + " side print / texture", font=font, fill=(255, 255, 255, 255))
        sheet.alpha_composite(Image.open(os.path.join(BOX_ART, "127x55_%s_side.png" % a)).resize((174, 160)),
                              (x, y + label_h))
        tex = Image.open(os.path.join(OUT, "worlditems", "GunsOfTienPost93", "Boxes", "%s127x55_Box_%s.png" % (PREFIX, a)))
        sheet.alpha_composite(tex.convert("RGBA").resize((128, 128), Image.LANCZOS), (x + 180, y + label_h))
    y += label_h + 256 + pad
    d.text((pad, y), "emblem (original art): a wolverine, no name", font=font, fill=(255, 255, 255, 255))
    bg = Image.new("RGBA", (220, 220), NAVY + (255,))
    em = draw_wolverine(200)
    bg.alpha_composite(em, ((220 - em.width) // 2, (220 - em.height) // 2))
    sheet.alpha_composite(bg, (pad, y + label_h))
    sheet.save(path)


if __name__ == "__main__":
    for path, source in build() + (box_icons() if "--icons" in sys.argv else []):
        img = Image.open(path)
        print("%-80s %dx%d %s  <- %s" % (os.path.relpath(path, ROOT), img.width, img.height, img.mode, source))
    if "--sheet" in sys.argv:
        i = sys.argv.index("--sheet")
        target = sys.argv[i + 1] if len(sys.argv) > i + 1 else SHEET
        contact_sheet(target)
        print("sheet", target)
