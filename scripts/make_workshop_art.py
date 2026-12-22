#!/usr/bin/env python3
"""Workshop art for GoM Extension: Guns of Tien (Python 3 + Pillow).

    python3 scripts/make_workshop_art.py [--renders DIR] [NAME ...]

Writes preview.png (exactly 256x256, what the game's Workshop uploader accepts: the title and the ammunition),
preview2.png (1024x1024, an ad for both mods, under Steam's 1 MB image limit, added on the Steam page by hand),
preview3.png (1024x1024, the Post-93 pistols, added the same way), preview4.png (1024x1024, the MP7A2, the same),
preview5.png (1024x1024, the sawn-off shotguns, the same), preview6.png (1024x1024, the SCAR-L and SCAR-H, the same), preview7.png (1024x1024, the UMP45 and UMP9, the same), preview8.png (1024x1024, the suppressors added 2026-10-22, the same), preview9.png (1024x1024, the M249 and belt links, the same), preview10.png (1024x1024, the Uzi, Mini Uzi and Micro Uzi, the same), preview11.png (1024x1024, the short SMG stance, the same), preview12.png (1024x1024, the AUG A1, the same),
preview13.png (1024x1024, the Mosin-Nagant Obrez, the same), preview14.png (1024x1024, Post-93's AUG A3, Para and HBAR,
the same), preview15.png (1024x1024, Post-93's KRISS Vector .45 and 9mm, the same), preview17.png (1024x1024, the RPK
and RPK-74, the same), preview18.png (1024x1024, the RPD, the same), preview16.png (1024x1024, the
Glock 21, the same), preview21.png (1024x1024, Post-93's Vector .45 Carbine and Vector 9mm Pistol, the same), preview22.png (1024x1024,
Post-93's MDRx .223 and .308, the same), preview23-26 (3.13.0: SR-25, Steyr TMP, Mk 11, Grozas, the same),
preview27.png (1024x1024, Post-93's HK416 and HK416 .22 Quad Rail Pistol, the same), preview28.png (1024x1024,
Post-93's HK417 battle and marksman rifles, the same), preview29.png (1024x1024, the .22 LR loads, the same),
preview30.png (1024x1024, the Walther PPK, the same), preview31.png (1024x1024, the SVU, the same), preview32.png
(1024x1024, Post-93's SV-98 and SV-99, the same), preview42.png (1024x1024, Post-93's 9A-91 and VSK-94, the same),
preview43.png (1024x1024, Post-93's A-91M 39 and A-91M 54 Prototype, the same),
preview44.png (1024x1024, the Tokarev TT-33 and the PPSh-41, the same),
preview45.png (1024x1024, the Skorpion vz. 82, the same), preview46.png (Post-93's PP-91 Kedr), preview47.png
(the main mod's ammunition of 3.25.0: two calibres and eleven special loads), preview48.png (Post-93's thirteen
later loads), preview59.png (Post-93's AN-94), preview60.png (Post-93's ASh-12 and its 12.7x55mm),
preview63.png (Post-93's Mk 14 EBR), preview64.png (Post-93's Saiga-12K), preview66.png (Post-93's Desert Eagle Auto Prototype), preview67.png (3.33.0's stock parts), preview65.png (the cheek pads and
risers, from tmp/cheekpads); the main mod and the add-on each get pages of their own (user, 2026-11-26),
preview39 / 40 (the real muzzle devices, one page per mod), preview50 / 51 (the real suppressors, one per mod),
preview52 (the made-up TS / TB / TC / TF line), preview53 (the shotgun chokes),
preview38.png (1024x1024, the Ammo Maker part cartons and crates,
the same; previews 33-37 are scripts/make_loot_previews.py's)
and, for each mod's 42/ folder, poster.png (512x512) and icon.png (128x128) for the in-game mod list; NAME (preview,
preview2 ... preview16, posters, icons) writes only those. The guns come from scripts/render_ad_guns.py (Blender), whose renders it reads from --renders (default
tmp/ad); preview11's posed figures from scripts/anim/render_stance_ad.py (Blender, same folder); the ammo boxes are the mods' own 32 px inventory icons, scaled up without smoothing.
"""

import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MAIN = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media/textures")
POST = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media/textures")
GOM = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                            "3722134990/mods/GunsOfMarz/42.16/media/textures"),
                         "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                         "42.16/media/textures") if os.path.isdir(p)), None)
RENDERS = sys.argv[sys.argv.index("--renders") + 1] if "--renders" in sys.argv else os.path.join(ROOT, "tmp/ad")
ONLY = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--renders"]


def _first(*paths):
    return next((p for p in paths if os.path.isfile(p)), None)


IMPACT = _first("/System/Library/Fonts/Supplemental/Impact.ttf", "C:/Windows/Fonts/impact.ttf")
BOLD = _first("C:/Windows/Fonts/bahnschrift.ttf", "/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf",
              "/System/Library/Fonts/Supplemental/Arial Narrow Bold.ttf", "C:/Windows/Fonts/arialbd.ttf")

AMBER = (255, 196, 64)
INK = (14, 15, 18)


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight and path.lower().endswith("bahnschrift.ttf"):
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
    return f


def background(size):
    """Light steel grey, brightest behind the guns, a faint warm tint there, and faint diagonal stripes."""
    w, h = size
    k = w / 512
    bg = Image.new("RGB", size)
    px = bg.load()
    for y in range(h):
        for x in range(w):
            dx, dy = (x - w * 0.5) / w, (y - h * 0.52) / h
            v = max(0.0, 1.0 - (dx * dx + dy * dy) * 2.2)
            px[x, y] = (int(112 + 70 * v), int(116 + 70 * v), int(122 + 70 * v))
    glow = Image.new("L", size, 0)
    ImageDraw.Draw(glow).ellipse((40 * k, 120 * k, w - 40 * k, 380 * k), fill=40)
    glow = glow.filter(ImageFilter.GaussianBlur(60 * k))
    bg = Image.composite(Image.new("RGB", size, (214, 196, 160)), bg, glow)
    stripes = Image.new("L", size, 0)
    d = ImageDraw.Draw(stripes)
    step = round(14 * k)
    for x in range(-h, w, step):
        d.line([(x, h), (x + h, 0)], fill=10, width=round(4 * k))
    return Image.composite(Image.new("RGB", size, (90, 94, 100)), bg, stripes)


def has_glyph(f, c):
    """False when the font draws c as its missing-glyph box (DIN Alternate on the Mac has no middle dot)."""
    def drawn(ch):
        im = Image.new("L", (f.size * 2, f.size * 2), 0)
        ImageDraw.Draw(im).text((f.size // 2, f.size // 2), ch, font=f, fill=255)
        return im.tobytes()
    return drawn(c) != drawn("\u0378")


def text_layer(size, xy, text, f, fill, stroke=0, stroke_fill=INK, anchor="la", spacing=0):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if spacing:
        x, y = xy
        total = sum(d.textlength(c, font=f) for c in text) + spacing * (len(text) - 1)
        if anchor[0] == "m":
            x -= total / 2
        elif anchor[0] == "r":
            x -= total
        dot = "·" in text and not has_glyph(f, "·")
        for c in text:
            if c == "·" and dot:            # drawn by hand where the font lacks it, halfway up the capitals
                l, t, r, b = d.textbbox((x, y), "H", font=f, anchor="l" + anchor[1])
                cx, cy, rad = x + d.textlength("·", font=f) / 2, (t + b) / 2, max(1.0, f.size * 0.09)
                d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=fill)
            else:
                d.text((x, y), c, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill,
                       anchor="l" + anchor[1])
            x += d.textlength(c, font=f) + spacing
    else:
        d.text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill, anchor=anchor)
    return layer


def shadow(layer, offset=(0, 4), blur=4, alpha=200):
    a = layer.getchannel("A").filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * alpha // 255)
    s = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    s.putalpha(ImageChops.offset(a, *offset))
    return s


def paste_with_shadow(page, layer, offset=(0, 4), blur=4, alpha=200):
    page.alpha_composite(shadow(layer, offset, blur, alpha))
    page.alpha_composite(layer)


def gun(name, scale, flip=False):
    """A render cropped and scaled; flip mirrors a pistol's render back to the game's view (render_ad_guns.py)."""
    im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)


def icon(path, px):
    if not os.path.exists(path) and path.startswith(POST):
        # the P90's magazine, mount device, SP90 and the SS190 box keep their Post-93 names in the main mod
        # (moved 2026-11-03 for its P90)
        path = MAIN + path[len(POST):]
    return Image.open(path).convert("RGBA").resize((px, px), Image.NEAREST)


def placed(size, im, xy):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    layer.alpha_composite(im, xy)
    return layer


def save_under(page, path, limit=1_000_000):
    """PNG under Steam's 1 MB preview limit: full colour if it fits, else an adaptive 256-colour palette."""
    page.save(path, optimize=True)
    if os.path.getsize(path) > limit:
        page.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(path, optimize=True)
    print("wrote %s (%d bytes)" % (path, os.path.getsize(path)))


def preview(path, W=1024):
    """The ad, laid out on a 512 grid and drawn at W x W."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")

    # title: the item's name, plainly
    page.alpha_composite(text_layer(size, (W // 2, u(44)), "GUNS OF MARZ EXTENSION", font(BOLD, u(30), b"Bold"),
                                    (28, 30, 34, 255), anchor="mm", spacing=u(2)))

    # the hero: the main mod's new ammunition, two rows of boxes
    rows = [["item_9x19_Box_HP.png", "item_9x19_Box_PPP.png", "item_45_Box_P.png", "item_9x39_Box_SP6.png"],
            ["item_762x39_Box_US.png", "item_762x39_Box_SteelCore.png", "item_12Gauge_Box_Birdshot.png",
             "item_3006_Box_SP.png"]]
    px = 32 * round(100 * k / 32)                 # whole multiples of the 32 px icons stay crisp
    step = px - u(12)
    for r, row in enumerate(rows):
        x0 = (W - (len(row) * step + u(12))) // 2 + (u(-18) if r == 0 else u(18))
        for n, name in enumerate(row):
            lift = u((0, 6, 2, 8)[n])
            paste_with_shadow(page, placed(size, icon(os.path.join(MAIN, name), px),
                                           (x0 + n * step, u(86 + r * 86) + lift)), (0, u(5)), u(4), 200)

    # the optional add-on: a framed panel with the two guns, same scale (true sizes against each other)
    top, bottom = u(306), u(410)
    panel = Image.new("RGBA", size, (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle((u(116), top, W - u(116), bottom), radius=u(8), fill=(255, 255, 255, 46),
                         outline=(60, 64, 70, 140), width=max(1, u(1)))
    page.alpha_composite(panel)
    page.alpha_composite(text_layer(size, (W // 2, top + u(12)), "OPTIONAL  ·  POST-1993 ADD-ON",
                                    font(BOLD, u(11), b"Bold"), (40, 42, 48, 255), anchor="mm", spacing=u(2)))
    s = 0.118 * k
    mp7, p90 = gun("mp7", s), gun("p90", s)
    gy = bottom - u(8)
    paste_with_shadow(page, placed(size, mp7, (W // 2 - u(6) - mp7.width, gy - mp7.height)), (0, u(5)), u(5), 150)
    paste_with_shadow(page, placed(size, p90, (W // 2 + u(6), gy - p90.height)), (0, u(5)), u(5), 150)

    # selling points: a dark band with four amber-ticked lines
    band = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(band).rectangle((0, u(424), W, H), fill=(8, 9, 11, 215))
    page.alpha_composite(band)
    d = ImageDraw.Draw(page)
    d.line([(0, u(424)), (W, u(424))], fill=AMBER + (255,), width=u(3))
    f = font(BOLD, u(19), b"Bold")
    for n, text in enumerate(("NEW AMMUNITION WITH AMMO MAKER RECIPES", "ADJUSTED STATS",
                              "2 NEW OPTIONAL GUNS FOR POST-1993")):
        x, y = 22, 432 + n * 26
        d.rectangle((u(x), u(y + 4), u(x + 10), u(y + 14)), fill=AMBER)
        d.text((u(x + 18), u(y)), text, font=f, fill=(238, 238, 238))

    save_under(page.convert("RGB"), path)


def preview3(path, W=1024):
    """The Post-93 pistols, laid out on a 512 grid: each gun fitted out at true size against the other, beside its
    name and a row of its parts as inventory slots (the 32 px icons at 2x); no text band."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "POST-1993 PISTOLS", 40, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")

    s = 0.19 * k
    rows = [  # gun, its side of the page, name, calibre, parts, top
        ("fiveseven", "right", "FN FIVE-SEVEN", "5.7X28MM", ["57x28Magazine20_FIVESEVEN", "57x28Magazine30_FIVESEVEN",
                                                           "FIVESEVEN_Suppressor", "57x28_Box_SS190"], 112),
        ("ucp", "left", "H&K UCP PROTOTYPE", "4.6X30MM", ["46x30Magazine20_UCP", "46x30Magazine40_UCP",
                                                         "MP7_Suppressor", "46x30_Box_DM11"], 288),
    ]
    slot, gap = u(36), u(4)
    for name, side, label, calibre, parts, top in rows:
        im = gun(name, s, flip=True)
        x = W - u(14) - im.width if side == "right" else u(14)
        paste_with_shadow(page, placed(size, im, (x, u(top))), (0, u(6)), u(6), 160)
        # the name block on the other side, level with the gun's middle (the UCP's drum hangs below it)
        bx = u(24) if side == "right" else W - u(24)
        anchor = "l" if side == "right" else "r"
        by = u(top) + round(im.height * (0.5 if side == "right" else 0.38)) - u(38)
        page.alpha_composite(text_layer(size, (bx, by), label, font(BOLD, u(17), b"Bold"), (28, 30, 34, 255),
                                        anchor=anchor + "a"))
        page.alpha_composite(text_layer(size, (bx, by + u(22)), calibre, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor=anchor + "a", spacing=u(1)))
        row_w = len(parts) * slot + (len(parts) - 1) * gap
        sx = bx if side == "right" else bx - row_w
        sy = by + u(40)
        slots = Image.new("RGBA", size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(slots)
        for n, part in enumerate(parts):
            x0 = sx + n * (slot + gap)
            sd.rounded_rectangle((x0, sy, x0 + slot, sy + slot), radius=u(3), fill=(255, 255, 255, 52),
                                 outline=(60, 64, 70, 150), width=max(1, u(1)))
            ic = icon(os.path.join(POST, "item_GunsOfTienPost93_%s.png" % part), 64 * round(k / 2))
            slots.alpha_composite(ic, (x0 + (slot - ic.width) // 2, sy + (slot - ic.height) // 2))
        paste_with_shadow(page, slots, (0, u(2)), u(2), 120)

    save_under(page.convert("RGB"), path)


def slot_row(page, icons, cx, y, label):
    """A centred row of inventory slots (512-grid units) under a small label; icons are full paths of 32 px icons."""
    W = page.size[0]
    k = W / 512

    def u(v):
        return round(v * k)

    size = page.size
    slot, gap = u(36), u(4)
    row_w = len(icons) * slot + (len(icons) - 1) * gap
    page.alpha_composite(text_layer(size, (u(cx), u(y)), label, font(BOLD, u(11), b"Bold"), (60, 64, 70, 255),
                                    anchor="ma", spacing=u(1)))
    sx, sy = u(cx) - row_w // 2, u(y + 18)
    slots = Image.new("RGBA", size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(slots)
    for n, path in enumerate(icons):
        x0 = sx + n * (slot + gap)
        sd.rounded_rectangle((x0, sy, x0 + slot, sy + slot), radius=u(3), fill=(255, 255, 255, 52),
                             outline=(60, 64, 70, 150), width=max(1, u(1)))
        ic = icon(path, 64 * round(k / 2))
        slots.alpha_composite(ic, (x0 + (slot - ic.width) // 2, sy + (slot - ic.height) // 2))
    paste_with_shadow(page, slots, (0, u(2)), u(2), 120)


def preview4(path, W=1024):
    """The MP7A2, laid out on a 512 grid like preview3: the gun fitted out (stock deployed, GoM's Stub Foregrip on the
    bottom rail, EXPS3 sight, suppressor; render_ad_guns.py "mp7a2", mirrored back to the game's view), then two rows
    of inventory slots: what it shares with the MP7A1, and what its rails take from Guns of Marz."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "H&K MP7A2", 40, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")

    im = gun("mp7a2", 1.0, flip=True)
    s = min(u(480) / im.width, u(250) / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    paste_with_shadow(page, placed(size, im, ((W - im.width) // 2, u(112))), (0, u(6)), u(6), 160)

    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("46x30Magazine20_MP7"), post("46x30Magazine30_MP7"), post("46x30Magazine40_MP7"),
                    post("46x30Magazine60_MP7"), post("MP7_Suppressor"), post("46x30_Box_DM11")],
             256, 358, "4.6X30MM  ·  THE MP7A1'S MAGAZINES, DRUM AND SUPPRESSOR")
    slot_row(page, [gom("Stub_Foregrip"), gom("MKC_Foregrip"), gom("MK2_Foregrip"), gom("EXPS3_Sight"),
                    gom("BrightPoint-5_Light"), gom("AimRight_Laser")],
             256, 428, "RAIL HANDGUARD  ·  GUNS OF MARZ FOREGRIPS, SIGHTS, LIGHTS, LASERS")

    save_under(page.convert("RGB"), path)


def preview5(path, W=1024):
    """The sawn-off shotguns, laid out on a 512 grid like preview4: GoM's Double Barrel whole and, under it at the same
    scale and lined up on the receiver, sawn off (stock and barrels; render_ad_guns.py "db_full" / "db_sawn", mirrored
    back to the game's view), then one row of inventory slots: the six offcuts of the three guns."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "SAWN-OFF SHOTGUNS", 40, "GUNS OF MARZ EXTENSION")

    full = Image.open(os.path.join(RENDERS, "ad_db_full.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    sawn = Image.open(os.path.join(RENDERS, "ad_db_sawn.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    box = full.getchannel("A").getbbox()
    s = u(440) / (box[2] - box[0])          # one scale for both, so the sawn-off one shows its true size
    full = full.resize((round(full.width * s), round(full.height * s)), Image.LANCZOS)
    sawn = sawn.resize((round(sawn.width * s), round(sawn.height * s)), Image.LANCZOS)
    x0 = (W - round((box[2] - box[0]) * s)) // 2 - round(box[0] * s)
    y_full = u(92) - round(box[1] * s)
    sbox = sawn.getchannel("A").getbbox()
    y_sawn = u(232) - sbox[1]
    paste_with_shadow(page, placed(size, full, (x0, y_full)), (0, u(6)), u(6), 160)
    paste_with_shadow(page, placed(size, sawn, (x0, y_sawn)), (0, u(6)), u(6), 160)

    # what sawing off does, beside the sawn-off gun
    bx = x0 + sbox[2] + u(14)
    by = y_sawn + sbox[1] + u(14)
    page.alpha_composite(text_layer(size, (bx, by), "SAWN OFF", font(BOLD, u(17), b"Bold"), (28, 30, 34, 255)))
    for n, line in enumerate(("FITS A HOLSTER", "QUICKER TO AIM IN", "LESS ACCURATE")):
        page.alpha_composite(text_layer(size, (bx, by + u(24 + n * 15)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), spacing=u(1)))

    # only what this mod adds (user, 2026-10-19: "just add the what we add"): the offcuts, which name the three guns
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    guns = ("DOUBLEBARREL", "STEVENS_555", "TOZ34")
    slot_row(page, [p for g in guns for p in (main(g + "_StockOffcut"), main(g + "_BarrelOffcuts"))],
             256, 380, "DOUBLE BARREL  ·  STEVENS 555  ·  TOZ-34")
    page.alpha_composite(text_layer(size, (W // 2, u(446)), "OFFCUTS: SCRAP WOOD TO BURN, SCRAP STEEL TO SMELT",
                                    font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), anchor="ma", spacing=u(1)))

    save_under(page.convert("RGB"), path)


def preview6(path, W=1024):
    """The SCAR-L and SCAR-H, laid out on a 512 grid like preview5: both fitted out at one scale, so they keep their
    real sizes against each other, lined up on the butt (render_ad_guns.py "scarl" / "scarh", mirrored back to the
    game's view), each under its name; then one row of inventory slots of what this mod adds besides the guns (the
    SCAR-H's magazines, drum, suppressor and mount device) and a line on what the SCAR-L takes from Guns of Marz."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    # no big title (user, 2026-10-20): the guns' own names carry the page, the add-on line on top
    page.alpha_composite(text_layer(size, (W // 2, u(34)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))

    ims = {}
    for name in ("scarl", "scarh"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    s = u(468) / ims["scarh"].width             # one scale for both: the SCAR-H (longest) fills the width
    x0 = (W - round(ims["scarh"].width * s)) // 2
    y = u(62)
    for name, label, sub in (("scarl", "FN SCAR-L", "MK 16  ·  5.56X45MM"),
                             ("scarh", "FN SCAR-H", "MK 17 LONG BARREL  ·  7.62X51MM")):
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        big = font(BOLD, u(17), b"Bold")
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        # after the name's own width (a fixed 92 overlapped it in Bahnschrift, 2026-12-01)
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(big.getlength(label)) + u(8), y + u(5)), sub,
                                        font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + u(24))), (0, u(6)), u(6), 160)
        y += u(24) + im.height + u(16)

    # only what this mod adds besides the guns (preview5's rule): the SCAR-H's magazines, drum and muzzle parts
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    slot_row(page, [post("SCARH"), post("762x51Magazine20_SCARH"), post("762x51Magazine10_SCARH"),
                    post("762x51Magazine50_SCARH"), post("SCARH_Suppressor"), post("SCARH_Muzzle_Mount_Device")],
             256, 400, "SCAR-H  ·  MAGAZINES, 50-ROUND DRUM, SUPPRESSOR")
    for n, line in enumerate(("SCAR-L TAKES GUNS OF MARZ STANAG MAGAZINES",
                              "FOLDING STOCK  ·  RAILS FOR GUNS OF MARZ SIGHTS, GRIPS, BIPODS")):
        page.alpha_composite(text_layer(size, (W // 2, u(464 + n * 16)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor="ma", spacing=u(1)))

    save_under(page.convert("RGB"), path)


def preview7(path, W=1024):
    """The UMP45 and UMP9, laid out like preview6: both fitted out at one scale (render_ad_guns.py "ump45" / "ump9",
    mirrored back to the game's view), each under its name, then one row of inventory slots (each gun and its
    magazines) and a line on what they have in common."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, u(34)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))

    ims = {}
    for name in ("ump45", "ump9"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    s = u(300) / max(im.width for im in ims.values())     # one scale for both: they are the same gun
    y = u(58)
    for name, label, sub, dx in (("ump45", "H&K UMP45", ".45 ACP", -u(36)), ("ump9", "H&K UMP9", "9X19MM", u(36))):
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = (W - im.width) // 2 + dx
        big = font(BOLD, u(17), b"Bold")
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(big.getlength(label)) + u(8), y + u(5)), sub,
                                        font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + u(24))), (0, u(6)), u(6), 160)
        y += u(24) + im.height + u(10)

    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    slot_row(page, [post("UMP45"), post("45Magazine25_UMP"), post("45Magazine20_UMP"), post("45Magazine10_UMP"),
                    post("UMP9"), post("9x19Magazine30_UMP")],
             256, 404, "UMP45  ·  25, 20, 10-ROUND  ·  UMP9  ·  30-ROUND")
    page.alpha_composite(text_layer(size, (W // 2, u(466)), "SIDE-FOLDING STOCK  ·  TWO-ROUND BURST",
                                    font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), anchor="ma", spacing=u(1)))

    save_under(page.convert("RGB"), path)


def preview8(path, W=1024):
    """The two suppressors added 2026-10-22, laid out like preview7: the main mod's AWC Mk9 on GoM's MP5 and on the
    UMP9, GoM's P45 on the UMP45 (render_ad_guns.py "mp5_mk9" / "ump9_mk9" / "ump45_p45", one view and scale, so the
    guns keep their real sizes, mirrored back to the game's view), each under its name and its can; then the parts in a
    slot row (ours, then GoM's P45 and .45 mount that the UMP45 now takes)."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "NEW SUPPRESSORS", 36, "GUNS OF MARZ EXTENSION")

    names = ("mp5_mk9", "ump9_mk9", "ump45_p45")
    ims = {}
    for name in names:
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    s = u(290) / max(im.width for im in ims.values())     # one scale for all three
    y = u(80)
    big, small = font(BOLD, u(15), b"Bold"), font(BOLD, u(10), b"Bold")
    for name, label, sub, dx in (("mp5_mk9", "MP5", "AWC MK9", -u(40)),
                                 ("ump9_mk9", "UMP9", "AWC MK9  ·  POST-93 ADD-ON", 0),
                                 ("ump45_p45", "UMP45", "P45  ·  POST-93 ADD-ON", u(40))):
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = (W - im.width) // 2 + dx
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(big.getlength(label)) + u(8), y + u(4)), sub, small,
                                        (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + u(18))), (0, u(5)), u(5), 160)
        y += u(18) + im.height + u(6)

    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("Mk9_Suppressor"), main("SMG9_Muzzle_Mount_Device"), gom("P45_Suppressor"),
                    gom("Muzzle_Mount_Device")], 256, 412, "AWC MK9 + 9MM SMG MOUNT  ·  P45 + .45 MOUNT")
    save_under(page.convert("RGB"), path)


def preview9(path, W=1024):
    """The M249 and belt links (2026-10-22), laid out like preview8: the gun with its box and belt, bipod deployed
    (render_ad_guns.py "m249", seen from its left, mirrored back to the game's view), then the box and both kinds of
    belt links with their boxes in a slot row."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "M249 LIGHT MACHINE GUN", 36, "GUNS OF MARZ EXTENSION")
    im = Image.open(os.path.join(RENDERS, "ad_m249.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getchannel("A").getbbox())
    s = u(470) / im.width
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    y = u(118)
    paste_with_shadow(page, placed(size, im, ((W - im.width) // 2, y)), (0, u(6)), u(6), 160)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    slot_row(page, [main("M249"), main("556x45Box200_M249"), main("M27_Link"), main("LinkBox_M27"),
                    main("M13_Link"), main("LinkBox_M13")], 256, 360, "200-ROUND BELTS  ·  M27 AND M13 BELT LINKS")
    # the change existing players must know about (user, 2026-10-22): belt boxes now take links
    page.alpha_composite(text_layer(size, (W // 2, u(438)), "LMG BELTS NOW NEED LINKS", font(BOLD, u(15), b"Bold"),
                                    (28, 30, 34, 255), anchor="ma", spacing=u(1)))
    page.alpha_composite(text_layer(size, (W // 2, u(460)),
                                    "M249 AND GOM'S M60  ·  ONE LINK PER ROUND LOADED  ·  FIRED LINKS EJECT",
                                    font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    save_under(page.convert("RGB"), path)


def preview10(path, W=1024):
    """The Uzi, Mini Uzi and Micro Uzi (2026-10-23), laid out like preview8: the three at one scale (render_ad_guns.py
    "uzi" / "miniuzi" / "microuzi", from their left, mirrored back to the game's view), so they keep their real sizes,
    staggered, each under its name and rate of fire; then the guns and their shared magazines in a slot row, and the
    suppressor they all take."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "UZI · MINI UZI · MICRO UZI", 36, "GUNS OF MARZ EXTENSION")
    names = ("uzi", "miniuzi", "microuzi")
    ims = {}
    for name in names:
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    # one scale for all three (their real sizes), as large as fits: the widest within 330, the three stacked in 250
    s = min(u(330) / max(im.width for im in ims.values()), u(250) / sum(im.height for im in ims.values()))
    y = u(78)
    big, small = font(BOLD, u(15), b"Bold"), font(BOLD, u(10), b"Bold")
    for name, label, sub, dx in (("uzi", "UZI", "600 RPM", -u(70)),
                                 ("miniuzi", "MINI UZI", "950 RPM  ·  FITS A HOLSTER", u(10)),
                                 ("microuzi", "MICRO UZI", "1200 RPM  ·  FITS AN ANKLE HOLSTER", u(60))):
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = (W - im.width) // 2 + dx
        line_w = u(4) + round(big.getlength(label)) + u(8) + round(small.getlength(sub)) + len(sub) * u(1)
        x0 = min(x0, W - u(24) - line_w)                  # the name line stays on the page
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(big.getlength(label)) + u(8), y + u(4)), sub, small,
                                        (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + u(18))), (0, u(5)), u(5), 160)
        y += u(18) + im.height + u(6)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    slot_row(page, [main(g) for g in ("UZI", "MINIUZI", "MICROUZI")] +
             [main("9x19Magazine%d_UZI" % r) for r in (20, 25, 32, 40, 50)],
             256, 404, "ONE SET OF MAGAZINES  ·  20, 25, 32, 40, 50-ROUND")
    page.alpha_composite(text_layer(size, (W // 2, u(466)), "AWC MK9 SUPPRESSOR FITS ALL THREE",
                                    font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    save_under(page.convert("RGB"), path)


def preview11(path, W=1024):
    """The short SMG stance (2026-10-24): four game characters in four of its poses, one gun each
    (scripts/anim/render_stance_ad.py "carried" / "aimed" / "crouched" / "running": a survivor, a police officer, a
    woman in a hoodie, a soldier, dressed from the game's files; one scale, so the figures keep their sizes), standing
    on one line, each over its pose and gun, then preview2's dark band with the selling points."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "SHORT SMG STANCE", 36, "UZI  ·  MINI UZI  ·  MP5K  ·  MP7")
    shots = (("carried", "CARRIED", "UZI"), ("aimed", "AIMED", "MP5K"), ("crouched", "SNEAKING", "MP7"),
             ("running", "RUNNING", "UZI"))
    ims = {}
    for name, _, _ in shots:
        im = Image.open(os.path.join(RENDERS, "stance_%s.png" % name)).convert("RGBA")
        ims[name] = im.crop(im.getchannel("A").getbbox())
    gap = u(4)
    big, small = font(BOLD, u(15), b"Bold"), font(BOLD, u(10), b"Bold")
    band_top = u(424)
    # spacing from the title: the gun names end as far above the band as the title starts below the page's top, the
    # pose labels sit just under the feet, and the figures fill the room between the subtitle and the labels
    d = ImageDraw.Draw(page)
    title_top = d.textbbox((W // 2, u(36)), "SHORT SMG STANCE", font=font(BOLD, u(30), b"Bold"), anchor="mm")[1]
    sub_bottom = d.textbbox((W // 2, u(66)), "UZI", font=font(BOLD, u(14), b"Bold"), anchor="mm")[3]
    name_h = d.textbbox((0, 0), "UZI", font=small, anchor="la")[3]
    label_y = band_top - title_top - name_h - u(18)
    ground = label_y - u(8)
    top = sub_bottom + u(10)
    s = min((ground - top) / max(im.height for im in ims.values()),
            (W - u(28) - gap * (len(shots) - 1)) / sum(im.width for im in ims.values()))
    scaled = {n: im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS) for n, im in ims.items()}
    x = (W - sum(im.width for im in scaled.values()) - gap * (len(shots) - 1)) // 2
    for name, label, gun_name in shots:
        im = scaled[name]
        paste_with_shadow(page, placed(size, im, (x, ground - im.height)), (0, u(5)), u(5), 150)
        cx = x + im.width // 2
        page.alpha_composite(text_layer(size, (cx, label_y), label, big, (28, 30, 34, 255), anchor="ma",
                                        spacing=u(1)))
        page.alpha_composite(text_layer(size, (cx, label_y + u(18)), gun_name, small, (60, 64, 70, 255), anchor="ma",
                                        spacing=u(1)))
        x += im.width + gap
    band(page, ["EVERY RIFLE ANIMATION REMADE FOR THEM", "BOTH HANDS ON THE GUN, CARRIED CLOSE",
                "OWN RELOADS, SNEAKING, SITTING AND EMOTES"], 424)
    save_under(page.convert("RGB"), path)


def preview_small(path, W=256):
    """The in-game uploader's preview: exactly 256x256. The title and the main mod's ammunition, boxes at 2x."""
    page = background((W, W)).convert("RGBA")
    k = W / 256
    page.alpha_composite(text_layer(page.size, (W // 2, round(26 * k)), "GUNS OF MARZ", font(BOLD, round(26 * k), b"Bold"),
                                    (28, 30, 34, 255), anchor="mm", spacing=round(1 * k)))
    page.alpha_composite(text_layer(page.size, (W // 2, round(52 * k)), "EXTENSION", font(BOLD, round(17 * k), b"Bold"),
                                    (60, 64, 70, 255), anchor="mm", spacing=round(3 * k)))
    rows = [["item_9x19_Box_HP.png", "item_45_Box_P.png", "item_9x39_Box_SP6.png"],
            ["item_762x39_Box_SteelCore.png", "item_12Gauge_Box_Birdshot.png", "item_3006_Box_SP.png"]]
    px = 64 * round(k)                             # 2x the 32 px icons, crisp
    step = px + round(8 * k)
    for r, row in enumerate(rows):
        x0 = (W - (len(row) * step - round(8 * k))) // 2 + round((-12 if r == 0 else 12) * k)
        for n, name in enumerate(row):
            lift = round((0, 5, 2)[n] * k)
            paste_with_shadow(page, placed(page.size, icon(os.path.join(MAIN, name), px),
                                           (x0 + n * step, round((76 + r * 80) * k) + lift)),
                              (0, round(3 * k)), round(3 * k), 200)
    page.convert("RGB").save(path, optimize=True)
    print("wrote %s (%d bytes)" % (path, os.path.getsize(path)))


def band(page, lines, top):
    """The dark band along the bottom with amber-ticked lines (512-grid units, scaled to the page)."""
    W, H = page.size
    k = W / 512

    def u(v):
        return round(v * k)

    layer = Image.new("RGBA", page.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle((0, u(top), W, H), fill=(8, 9, 11, 215))
    page.alpha_composite(layer)
    d = ImageDraw.Draw(page)
    d.line([(0, u(top)), (W, u(top))], fill=AMBER + (255,), width=u(3))
    f = font(BOLD, u(19), b"Bold")
    for n, text in enumerate(lines):
        x, y = 22, top + 8 + n * 26
        d.rectangle((u(x), u(y + 4), u(x + 10), u(y + 14)), fill=AMBER)
        d.text((u(x + 18), u(y)), text, font=f, fill=(238, 238, 238))


def title(page, text, y=44, sub=None):
    W = page.size[0]
    k = W / 512
    page.alpha_composite(text_layer(page.size, (W // 2, round(y * k)), text, font(BOLD, round(30 * k), b"Bold"),
                                    (28, 30, 34, 255), anchor="mm", spacing=round(2 * k)))
    if sub:
        page.alpha_composite(text_layer(page.size, (W // 2, round((y + 30) * k)), sub, font(BOLD, round(14 * k), b"Bold"),
                                        (60, 64, 70, 255), anchor="mm", spacing=round(2 * k)))


def boxes_rows(page, rows, folder, y0, row_step, px_grid, stagger=18):
    W = page.size[0]
    k = W / 512
    px = 32 * max(1, round(px_grid * k / 32))
    step = px - round(12 * k)
    for r, row in enumerate(rows):
        x0 = (W - (len(row) * step + round(12 * k))) // 2 + round((-stagger if r == 0 else stagger) * k) * (len(rows) > 1)
        for n, name in enumerate(row):
            lift = round((0, 6, 2, 8, 4)[n % 5] * k)
            paste_with_shadow(page, placed(page.size, icon(os.path.join(folder, name), px),
                                           (x0 + n * step, round((y0 + r * row_step) * k) + lift)),
                              (0, round(5 * k)), round(4 * k), 200)


def poster_main(path, W=512):
    """In-game mod list poster of GoM Extension: Guns of Tien: its ammunition."""
    page = background((W, W)).convert("RGBA")
    title(page, "GUNS OF MARZ EXTENSION", 48)
    boxes_rows(page, [["item_9x19_Box_HP.png", "item_9x19_Box_PPP.png", "item_45_Box_P.png", "item_9x39_Box_SP6.png"],
                      ["item_762x39_Box_US.png", "item_762x39_Box_SteelCore.png", "item_12Gauge_Box_Birdshot.png",
                       "item_3006_Box_SP.png"]], MAIN, 150, 100, 96)
    band(page, ["NEW AMMUNITION WITH AMMO MAKER RECIPES", "ADJUSTED STATS"], 448)
    save_under(page.convert("RGB"), path)


def poster_post93(path, W=512):
    """In-game mod list poster of the Post-93 add-on: the MP7 and the P90 and their rounds."""
    page = background((W, W)).convert("RGBA")
    k = W / 512
    title(page, "POST-1993 ADD-ON", 44, "FOR GUNS OF MARZ EXTENSION")
    s = 0.235 * k
    mp7, p90 = gun("mp7", s), gun("p90", s)
    paste_with_shadow(page, placed(page.size, p90, ((W - p90.width) // 2 + round(26 * k), round(322 * k) - p90.height)),
                      (0, round(8 * k)), round(8 * k), 170)
    paste_with_shadow(page, placed(page.size, mp7, ((W - mp7.width) // 2 - round(26 * k), round(96 * k))),
                      (0, round(8 * k)), round(8 * k), 170)
    boxes_rows(page, [["item_GunsOfTienPost93_46x30_Box_DM11.png", "item_GunsOfTienPost93_46x30_Box_SS.png",
                       "item_GunsOfTienPost93_57x28_Box_SS190.png", "item_GunsOfTienPost93_57x28_Box_SB193.png",
                       "item_GunsOfTienPost93_57x28_Box_SS197SR.png"]], POST, 334, 0, 72)
    band(page, ["MP7 AND P90 WITH MAGAZINES AND SUPPRESSORS", "4.6X30MM AND 5.7X28MM AMMUNITION"], 422)
    save_under(page.convert("RGB"), path)


def preview12(path, W=1024):
    """The main mod's AUG A1 (2026-10-29), alone and large (render_ad_guns.py "aug", from its right, mirrored back to
    the game's view), what sets it apart under it, then it and its two magazines in a slot row and two lines. Post-93's
    AUGs have their own page, preview14 (user: one preview per mod)."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "STEYR AUG A1", 40, "GUNS OF MARZ EXTENSION")
    im = Image.open(os.path.join(RENDERS, "ad_aug.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getchannel("A").getbbox())
    s = min(u(440) / im.width, u(200) / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    paste_with_shadow(page, placed(size, im, ((W - im.width) // 2, u(92))), (0, u(6)), u(6), 160)
    y = u(92) + im.height + u(14)
    page.alpha_composite(text_layer(size, (W // 2, y), "5.56MM  ·  1.5X SCOPE", font(BOLD, u(13), b"Bold"),
                                    (28, 30, 34, 255), anchor="ma", spacing=u(1)))
    # a few short lines (user, 2026-10-29: the A1's page has room for words)
    for n, line in enumerate(("700 RPM  ·  AUTO OR SINGLE", "FOLDING FRONT GRIP")):
        page.alpha_composite(text_layer(size, (W // 2, y + u(22 + n * 15)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    slot_row(page, [main("556x45Magazine30_AUG"), main("556x45Magazine42_AUG")], 256, 380, "MAGAZINES")
    save_under(page.convert("RGB"), path)


def preview14(path, W=1024):
    """Post-93's AUG A3, Para and HBAR (2026-10-29), at one scale (render_ad_guns.py "auga3" / "augpara" / "aughbar",
    mirrored back to the game's view), so they keep their real sizes: two on top, the long HBAR under them, each under
    its name and what sets it apart; then the three and the magazines they take in a slot row, and what they share."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "AUG A3  ·  PARA  ·  HBAR", 36, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    guns = (("auga3", "AUG A3", "5.56MM", 134, 84),
            ("augpara", "AUG PARA", "9MM", 390, 84),
            ("aughbar", "AUG HBAR", "7.62X39MM", 256, 210))
    ims = {}
    for name, *_ in guns:
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    # one scale for all three: the longest 240 wide, each within 100 tall
    s = min(u(240) / max(im.width for im in ims.values()), u(100) / max(im.height for im in ims.values()))
    big, small = font(BOLD, u(15), b"Bold"), font(BOLD, u(9), b"Bold")
    for name, label, sub, cx, y in guns:
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = u(cx) - im.width // 2
        page.alpha_composite(text_layer(size, (x0 + u(4), u(y)), label, big, (28, 30, 34, 255)))
        page.alpha_composite(text_layer(size, (x0 + u(4), u(y) + u(17)), sub, small, (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, u(y) + u(30))), (0, u(5)), u(5), 160)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("556x45Magazine30_AUG"), main("556x45Magazine42_AUG"),
                    post("9x19Magazine25_AUG"), post("9x19Magazine32_AUG"),
                    post("762x39Magazine30_AUG"), post("762x39Magazine50_AUG")], 256, 354, "MAGAZINES")
    # the A3 takes GoM's AR family (mount device, suppressors, compensator, flash hider, brake), the Para the main
    # mod's 9x19mm SMG mount device and Mk9 (Post-93 AUG.lua; the HBAR takes none)
    slot_row(page, [gom(n) for n in ("Muzzle_Mount_Device", "MKI_Suppressor", "NDR_Suppressor", "LR2_Compensator",
                                     "LX_Flashhider", "Trix42_Muzzlebreak")] +
             [main("SMG9_Muzzle_Mount_Device"), main("Mk9_Suppressor")], 256, 420, "MUZZLE PARTS")
    save_under(page.convert("RGB"), path)


def preview15(path, W=1024):
    """The KRISS Vector .45 and 9mm (2026-11-01), laid out like preview7: both fitted out at one scale
    (render_ad_guns.py "vector45" / "vector9", mirrored back to the game's view), each under its name, calibre and how
    it is held; then one row of slots (each gun and the Glock magazines it takes) and what they share."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, u(34)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))

    ims = {}
    for name in ("vector45", "vector9"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    # one scale for both (the same gun); taller than the UMPs, so each within 125 tall too, clear of the slot row
    s = min(u(300) / max(im.width for im in ims.values()), u(125) / max(im.height for im in ims.values()))
    y = u(58)
    for name, label, sub, dx in (("vector45", "KRISS VECTOR .45", ".45 ACP  ·  TWO-HANDED", -u(36)),
                                 ("vector9", "KRISS VECTOR 9MM", "9X19MM  ·  ONE-HANDED", u(36))):
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = (W - im.width) // 2 + dx
        big = font(BOLD, u(17), b"Bold")
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(big.getlength(label)) + u(8), y + u(5)), sub,
                                        font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + u(24))), (0, u(6)), u(6), 160)
        y += u(24) + im.height + u(10)

    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("VECTOR45"), main("45Magazine13_GLOCK21"), post("45Magazine30_GLOCK21"),
                    post("VECTOR9"), gom("9x19Magazine17_GLOCK"), post("9x19Magazine33_GLOCK"),
                    post("9x19Magazine40_GLOCK")],
             256, 404, "GLOCK MAGAZINES  ·  .45: 13, 30  ·  9MM: 17, 33, 40")
    for n, line in enumerate(("SUPER V  ·  1200 RPM  ·  TWO-ROUND BURST  ·  LITTLE RECOIL",
                              "THE LONG MAGAZINES FIT THE GLOCK 21 AND GLOCK 17 TOO")):
        page.alpha_composite(text_layer(size, (W // 2, u(462 + n * 16)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    save_under(page.convert("RGB"), path)


def preview16(path, W=1024):
    """The main mod's Glock 21 (2026-11-01), laid out like preview13: bare, as it was in 1993, and under it at the same
    scale and from the same camera, so they line up, fitted out with Guns of Marz's pistol parts (render_ad_guns.py
    "glock21" / "glock21_fitted", mirrored back to the game's view: its left side, the slide's markings reading
    right), what sets it apart beside the bare gun, then its magazines and the parts it takes in a slot row."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "GLOCK 21", 36, "GUNS OF MARZ EXTENSION")

    bare = Image.open(os.path.join(RENDERS, "ad_glock21.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    fitted = Image.open(os.path.join(RENDERS, "ad_glock21_fitted.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    fbox, bbox = fitted.getchannel("A").getbbox(), bare.getchannel("A").getbbox()
    # one scale for both: the fitted gun up to 440 wide, the two stacked within 260 tall, clear of the slot row
    s = min(u(440) / (fbox[2] - fbox[0]), u(260) / (fbox[3] - fbox[1] + bbox[3] - bbox[1]))
    bare = bare.resize((round(bare.width * s), round(bare.height * s)), Image.LANCZOS)
    fitted = fitted.resize((round(fitted.width * s), round(fitted.height * s)), Image.LANCZOS)
    fbox = fitted.getchannel("A").getbbox()
    bbox = bare.getchannel("A").getbbox()
    x0 = (W - (fbox[2] - fbox[0])) // 2 - fbox[0]
    y_bare = u(96) - bbox[1]
    y_fit = y_bare + bbox[3] + u(24) - fbox[1]
    paste_with_shadow(page, placed(size, bare, (x0, y_bare)), (0, u(6)), u(6), 160)
    paste_with_shadow(page, placed(size, fitted, (x0, y_fit)), (0, u(6)), u(6), 160)

    # what sets it apart, left of the bare gun (the muzzle points that way)
    bx = x0 + bbox[0] - u(16)
    by = y_bare + bbox[1] + u(6)
    page.alpha_composite(text_layer(size, (bx, by), ".45 ACP  ·  13 ROUNDS", font(BOLD, u(15), b"Bold"),
                                    (28, 30, 34, 255), anchor="ra"))
    for n, line in enumerate(("AS IN 1993: NO ACCESSORY RAIL", "NO FINGER GROOVES",
                              "FOUND WITH GUNS OF MARZ'S GLOCK 17")):
        page.alpha_composite(text_layer(size, (bx, by + u(22 + n * 15)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor="ra", spacing=u(1)))

    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("GLOCK21"), main("45Magazine13_GLOCK21"), gom("45_Box"), gom("Beretta_Mount"),
                    gom("PS1_Sight"), gom("TL_Light"), gom("Muzzle_Mount_Device"), gom("P45_Suppressor")],
             256, 392, "GUNS OF MARZ PISTOL SIGHTS, LIGHTS, LASERS AND P45")
    page.alpha_composite(text_layer(size, (W // 2, u(458)), "30-ROUND EXTENDED MAGAZINE WITH THE POST-93 ADD-ON",
                                    font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    save_under(page.convert("RGB"), path)


def preview17(path, W=1024):
    """The main mod's RPK and RPK-74 (2026-11-02), laid out like preview15: both at one scale from the front quarter
    (render_ad_guns.py "rpk" / "rpk74", mirrored back to the game's view), the RPK with its 75-round drum and its bipod
    deployed, the RPK-74 with Guns of Marz's Bakelite 45 and its bipod folded, each under its name and calibre; then
    one row of slots (both guns, their own magazines, Guns of Marz's AK magazines and boxes) and what sets them apart."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "RPK  ·  RPK-74", 34, "GUNS OF MARZ EXTENSION")

    ims = {}
    for name in ("rpk", "rpk74"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    # one scale for both (the same length): up to 440 wide, the two with their labels within 300 tall
    s = min(u(440) / max(im.width for im in ims.values()), u(250) / sum(im.height for im in ims.values()))
    y = u(80)
    for name, label, sub, dx in (("rpk", "RPK", "7.62X39MM", -u(10)), ("rpk74", "RPK-74", "5.45X39MM", u(10))):
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = (W - im.width) // 2 + dx
        big = font(BOLD, u(17), b"Bold")
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(big.getlength(label)) + u(8), y + u(5)), sub,
                                        font(BOLD, u(11), b"Bold"), (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + u(24))), (0, u(6)), u(6), 160)
        y += u(24) + im.height + u(8)

    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("RPK"), main("762x39Magazine40_RPK"), main("762x39Drum75_RPK"), gom("762x39Magazine30"),
                    gom("762x39_Box"), main("RPK74"), gom("545x39Magazine45"), gom("545x39_Box")],
             256, 404, "AK MAGAZINES  ·  RPK 40 AND 75 DRUM")
    for n, line in enumerate(("600 RPM  ·  FOLDING BIPOD", "THE 40 AND DRUM FIT THE AK-47 TOO")):
        page.alpha_composite(text_layer(size, (W // 2, u(462 + n * 16)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    save_under(page.convert("RGB"), path)


def preview18(path, W=1024):
    """The main mod's RPD (2026-11-02), one gun on its own page as preview12: its drum fitted and its bipod deployed
    from the front quarter (render_ad_guns.py "rpd", mirrored back to the game's view, as preview17), what it is under
    the title, then a row of slots (the gun, its belt drum, Guns of Marz's 7.62x39 box) and what sets it apart."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "RPD", 34, "GUNS OF MARZ EXTENSION")
    page.alpha_composite(text_layer(size, (W // 2, u(92)), "7.62X39MM",
                                    font(BOLD, u(13), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(1)))
    im = Image.open(os.path.join(RENDERS, "ad_rpd.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getchannel("A").getbbox())
    s = min(u(470) / im.width, u(260) / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    paste_with_shadow(page, placed(size, im, ((W - im.width) // 2, u(112))), (0, u(6)), u(6), 160)

    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("RPD"), main("762x39Drum100_RPD"), gom("762x39_Box")], 256, 404,
             "100-ROUND BELT DRUM")
    for n, line in enumerate(("700 RPM  ·  AUTOMATIC ONLY  ·  FOLDING BIPOD",)):
        page.alpha_composite(text_layer(size, (W // 2, u(462 + n * 16)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    save_under(page.convert("RGB"), path)


def preview13(path, W=1024):
    """The Mosin-Nagant Obrez (2026-10-29), laid out like preview5: GoM's Mosin-Nagant whole and, under it at the same
    scale and from the same camera, so they line up on the receiver, sawn into an Obrez (render_ad_guns.py "mosin_full"
    / "mosin_obrez", mirrored back to the game's view), what the cuts do beside it, then one row of slots: the gun after
    each cut and the three offcuts."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "MOSIN-NAGANT OBREZ", 36, "GUNS OF MARZ EXTENSION")

    full = Image.open(os.path.join(RENDERS, "ad_mosin_full.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    obrez = Image.open(os.path.join(RENDERS, "ad_mosin_obrez.png")).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    box = full.getchannel("A").getbbox()
    s = u(460) / (box[2] - box[0])          # one scale for both, so the Obrez shows its true size
    full = full.resize((round(full.width * s), round(full.height * s)), Image.LANCZOS)
    obrez = obrez.resize((round(obrez.width * s), round(obrez.height * s)), Image.LANCZOS)
    x0 = (W - round((box[2] - box[0]) * s)) // 2 - round(box[0] * s)
    y_full = u(88) - round(box[1] * s)
    obox = obrez.getchannel("A").getbbox()
    y_obrez = u(214) - obox[1]
    paste_with_shadow(page, placed(size, full, (x0, y_full)), (0, u(6)), u(6), 160)
    paste_with_shadow(page, placed(size, obrez, (x0, y_obrez)), (0, u(6)), u(6), 160)

    # what the cuts do, beside the Obrez
    bx = x0 + obox[2] + u(16)
    by = y_obrez + obox[1] + u(4)
    page.alpha_composite(text_layer(size, (bx, by), "OBREZ", font(BOLD, u(17), b"Bold"), (28, 30, 34, 255)))
    # the Mac's 3.5.0 preview13's wording (user, 2026-10-29)
    for n, line in enumerate(("FITS A HOLSTER", "IRON SIGHTS KEPT", "QUICKER TO AIM IN", "LESS ACCURATE, LOUDER")):
        page.alpha_composite(text_layer(size, (bx, by + u(24 + n * 15)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), spacing=u(1)))

    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_MOSIN_%s.png" % n)
    slot_row(page, [main(n) for n in ("SawnStock", "SawnBarrel", "SawnBoth", "StockOffcut", "BarrelOffcut",
                                      "ForendOffcut")],
             256, 370, "SAW OFF THE BARREL, THE STOCK, OR BOTH")
    # what saws it takes (user, 2026-10-29: "specify you need to saw the parts"; the barrel recipe takes base:metalsaw /
    # base:smallsaw, vanilla's Hacksaw and Small Hacksaw)
    for n, line in enumerate(("STOCK: ANY SAW  ·  BARREL: A HACKSAW",
                              "EVERY SAWN-OFF GUN NAMED AND DRAWN FOR ITS CUTS")):
        page.alpha_composite(text_layer(size, (W // 2, u(436 + n * 16)), line, font(BOLD, u(11), b"Bold"),
                                        (60, 64, 70, 255), anchor="ma", spacing=u(1)))
    save_under(page.convert("RGB"), path)


def bare_and_fitted(page, bare_name, fitted_name, top, max_w=440, max_h=270):
    """preview16's pair: the bare gun over the same gun fitted out, at one scale from one camera so they line up
    (render_ad_guns.py's `centre_on_assembled` pairs), mirrored back to the game's view, centred. Returns the bottom
    of the fitted gun (page pixels)."""
    W = page.size[0]
    size = page.size
    k = W / 512

    def u(v):
        return round(v * k)

    bare = Image.open(os.path.join(RENDERS, "ad_%s.png" % bare_name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    fitted = Image.open(os.path.join(RENDERS, "ad_%s.png" % fitted_name)).convert("RGBA").transpose(
        Image.FLIP_LEFT_RIGHT)
    fbox, bbox = fitted.getchannel("A").getbbox(), bare.getchannel("A").getbbox()
    s = min(u(max_w) / (fbox[2] - fbox[0]), u(max_h) / (fbox[3] - fbox[1] + bbox[3] - bbox[1]))
    bare = bare.resize((round(bare.width * s), round(bare.height * s)), Image.LANCZOS)
    fitted = fitted.resize((round(fitted.width * s), round(fitted.height * s)), Image.LANCZOS)
    fbox = fitted.getchannel("A").getbbox()
    bbox = bare.getchannel("A").getbbox()
    x0 = (W - (fbox[2] - fbox[0])) // 2 - fbox[0]
    y_bare = u(top) - bbox[1]
    y_fit = y_bare + bbox[3] + u(18) - fbox[1]
    paste_with_shadow(page, placed(size, bare, (x0, y_bare)), (0, u(6)), u(6), 160)
    paste_with_shadow(page, placed(size, fitted, (x0, y_fit)), (0, u(6)), u(6), 160)
    return y_fit + fbox[3]


def caption(page, y, text, big=False):
    W = page.size[0]
    k = W / 512
    page.alpha_composite(text_layer(page.size, (W // 2, round(y * k)), text,
                                    font(BOLD, round((13 if big else 11) * k), b"Bold"), (60, 64, 70, 255),
                                    anchor="ma", spacing=round(k)))


def preview19(path, W=1024):
    """The main mod's P90 with its ring sight (2026-11-03), laid out like preview16 / preview18: what it is under the
    title, bare as FN made it from 1990 over it fitted out with Guns of Marz's optional side rails, SR7 light and
    AimRight laser (render_ad_guns.py "p90std" / "p90std_fitted"; no SP90, Post-93's); then a slot row (the gun, its
    magazine, SS190, Guns of Marz's rail and accessories) and two lines."""
    page = background((W, W)).convert("RGBA")
    title(page, "FN P90", 36, "GUNS OF MARZ EXTENSION")
    caption(page, 86, "5.7X28MM  ·  50 ROUNDS  ·  900 RPM", big=True)
    bare_and_fitted(page, "p90std", "p90std_fitted", 112, max_w=400, max_h=262)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    p93 = lambda n: os.path.join(MAIN, "item_GunsOfTienPost93_%s.png" % n)     # kept names, main mod files
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("P90"), p93("57x28Magazine50_P90"), p93("57x28_Box_SS190"), gom("Picatinny_Rail"),
                    gom("SR7_Light"), gom("AimRight_Laser")],
             256, 398, "OPTIONAL SIDE RAILS FOR LIGHTS AND LASERS")
    caption(page, 458, "AS FN MADE IT IN 1990, WITH ITS RING SIGHT")
    caption(page, 474, "THE SP90, P90 TR AND PS90 CARBINE COME WITH THE POST-93 ADD-ON")
    save_under(page.convert("RGB"), path)


def preview20(path, W=1024):
    """Post-93's PS90 Carbine (2026-11-03), laid out like preview19: bare over fitted out with Guns of Marz's Aimpoint,
    MKC foregrip, SR7 light and AimRight laser on its M-LOK handguard and the SP90 on its mount (render_ad_guns.py
    "ps90" / "ps90_fitted"); then a slot row and one line. Text only for what plays (user, 2026-11-03: no barrel
    lengths or M-LOK)."""
    page = background((W, W)).convert("RGBA")
    title(page, "FN PS90 CARBINE", 36, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "5.7X28MM  ·  HELD AS A RIFLE", big=True)
    bare_and_fitted(page, "ps90", "ps90_fitted", 112, max_w=430, max_h=262)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    p93 = lambda n: os.path.join(MAIN, "item_GunsOfTienPost93_%s.png" % n)     # the P90 family's parts: main mod
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("PS90"), p93("57x28Magazine50_P90"), p93("57x28_Box_SS190"), post("P90_Suppressor"),
                    gom("MKC_Foregrip"), gom("SR7_Light"), gom("AimRight_Laser")],
             256, 398, "TAKES THE P90'S MAGAZINE AND SP90")
    caption(page, 462, "OPTICS, FOREGRIPS, LIGHTS AND LASERS")
    save_under(page.convert("RGB"), path)

def preview21(path, W=1024):
    """Post-93's Vector .45 Carbine (CRB Enhanced) and Vector 9mm Pistol (SDP) (2026-11-03), laid out like preview15:
    both fitted out at one scale (render_ad_guns.py "vectorcrb" / "vectorsdp", mirrored back to the game's view), the
    CRB across the top under its name, the SDP tucked under the CRB's shroud with its name to its left; then a slot
    row (each gun and the Glock magazines it takes) and one line. Text only for what plays (user, 2026-11-03: no
    barrel length, stock or handguard notes)."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, u(34)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))
    ims = {}
    for name in ("vectorcrb", "vectorsdp"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    # one scale for both (one camera in render_ad_guns.py), so the carbine's length against the pistol's shows
    s = u(380) / ims["vectorcrb"].width
    crb, sdp = [ims[n].resize((round(ims[n].width * s), round(ims[n].height * s)), Image.LANCZOS)
                for n in ("vectorcrb", "vectorsdp")]
    big, small = font(BOLD, u(17), b"Bold"), font(BOLD, u(11), b"Bold")

    def label(x, y, name, sub, anchor_right=False):
        if anchor_right:
            page.alpha_composite(text_layer(size, (x, y), name, big, (28, 30, 34, 255), anchor="ra"))
            page.alpha_composite(text_layer(size, (x, y + u(22)), sub, small, (60, 64, 70, 255), anchor="ra",
                                            spacing=u(1)))
        else:
            page.alpha_composite(text_layer(size, (x, y), name, big, (28, 30, 34, 255)))
            page.alpha_composite(text_layer(size, (x + round(big.getlength(name)) + u(8), y + u(5)), sub, small,
                                            (60, 64, 70, 255), spacing=u(1)))

    x_crb, y_crb = (W - crb.width) // 2 - u(16), u(76)
    label(x_crb + u(4), u(52), "KRISS VECTOR .45 CARBINE", ".45 ACP")
    paste_with_shadow(page, placed(size, crb, (x_crb, y_crb)), (0, u(6)), u(6), 160)
    # the SDP right-aligned with the CRB's muzzle end, just under whatever of the CRB hangs over its columns
    x_sdp = x_crb + crb.width - sdp.width + u(24)
    alpha = crb.getchannel("A").load()
    lowest = max((y for x in range(max(0, x_sdp - x_crb), crb.width) for y in range(crb.height - 1, -1, -1)
                  if alpha[x, y] > 40 and (y == crb.height - 1 or alpha[x, y + 1] <= 40)), default=0)
    y_sdp = y_crb + lowest + u(8)
    paste_with_shadow(page, placed(size, sdp, (x_sdp, y_sdp)), (0, u(6)), u(6), 160)
    label(x_sdp - u(6), y_sdp + sdp.height // 2 - u(16), "KRISS VECTOR 9MM PISTOL", "9X19MM  ·  ONE-HANDED",
          anchor_right=True)

    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("VECTORCRB"), main("45Magazine13_GLOCK21"), post("45Magazine30_GLOCK21"),
                    post("VECTORSDP"), gom("9x19Magazine17_GLOCK"), post("9x19Magazine33_GLOCK"),
                    post("9x19Magazine40_GLOCK")],
             256, 404, "TAKES GLOCK MAGAZINES  ·  .45: 13, 30  ·  9MM: 17, 33, 40")
    page.alpha_composite(text_layer(size, (W // 2, u(466)), "1200 RPM  ·  TWO-ROUND BURST", small, (60, 64, 70, 255),
                                    anchor="ma", spacing=u(1)))
    return save_under(page.convert("RGB"), path)


def preview22(path, W=1024):
    """Post-93's MDRx .223 and .308 (2026-11-04), laid out like preview6: both fitted out at one scale
    (render_ad_guns.py "mdr223" / "mdr308", mirrored back to the game's view), lined up on the butt, each under its
    name; then a slot row of what the add-on adds besides the guns (the .308's PMAGs and D-50) and two lines. Text only
    for what plays (user, 2026-11-03: no barrel lengths or M-LOK)."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, u(34)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))
    ims = {}
    for name in ("mdr223", "mdr308"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    widest = max(im.width for im in ims.values())
    # one scale for both: the longer fills the width unless the two (bullpups: tall for their length) would then run
    # into the slot row
    tall = sum(im.height for im in ims.values())
    s = min(u(468) / widest, (u(388) - u(62) - 2 * u(40)) / tall)
    x_right = (W + round(widest * s)) // 2       # lined up on the butt (on the right after the mirror)
    y = u(62)
    big, small = font(BOLD, u(17), b"Bold"), font(BOLD, u(11), b"Bold")
    for name, label, sub in (("mdr223", "MDRX .223", "DESERT TECH  ·  5.56X45MM  ·  SEMI-AUTOMATIC"),
                             ("mdr308", "MDRX .308", "DESERT TECH  ·  7.62X51MM  ·  SEMI-AUTOMATIC")):
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = x_right - im.width
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(big.getlength(label)) + u(8), y + u(5)), sub, small,
                                        (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + u(24))), (0, u(6)), u(6), 160)
        y += u(24) + im.height + u(16)

    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    slot_row(page, [post("MDR223"), post("MDR308"), post("762x51Magazine10_PMAG"), post("762x51Magazine20_PMAG"),
                    post("762x51Magazine25_PMAG"), post("762x51Magazine50_PMAG")],
             256, 400, ".308  ·  PMAG 10, 20, 25 AND D-50 DRUM")
    for n, line in enumerate((".223 TAKES GUNS OF MARZ STANAG MAGAZINES  ·  .308 THE SCAR-H SUPPRESSOR",
                              "GUNS OF MARZ SIGHTS, GRIPS, LIGHTS AND LASERS  ·  .308 FOLDING BIPOD")):
        page.alpha_composite(text_layer(size, (W // 2, u(464 + n * 16)), line, small, (60, 64, 70, 255),
                                        anchor="ma", spacing=u(1)))
    return save_under(page.convert("RGB"), path)


def single_gun(page, name, top, max_w=470, max_h=250, bottom=None):
    """preview18's one gun: render_ad_guns.py's ad_<name>.png mirrored back to the game's view, centred under `top`
    (or, given `bottom`, centred between the two: a long rifle is width-bound and would leave a gap above the slots)."""
    W = page.size[0]
    k = W / 512
    im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getchannel("A").getbbox())
    s = min(round(max_w * k) / im.width, round(max_h * k) / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    y = round(top * k) if bottom is None else (round(top * k) + round(bottom * k) - im.height) // 2
    paste_with_shadow(page, placed(page.size, im, ((W - im.width) // 2, y)), (0, round(6 * k)), round(6 * k), 160)
    return y + im.height


def preview23(path, W=1024):
    """The main mod's SR-25 (3.13.0), one gun on its page as preview18: KAC's 20, the bipod deployed (render_ad_guns.py
    "sr25"), then a slot row (the gun, its magazine, Guns of Marz's 7.62x51 box) and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "SR-25", 34, "GUNS OF MARZ EXTENSION")
    caption(page, 86, "7.62X51MM  ·  SEMI-AUTOMATIC", big=True)
    single_gun(page, "sr25", 104, max_h=240, bottom=386)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("SR25"), main("762x51Magazine20_SR25"), gom("762x51_Box")], 256, 398, "20-ROUND MAGAZINE")
    caption(page, 462, "BUILT-IN 3.5-10X SCOPE  ·  FOLDING BIPOD")
    caption(page, 478, "WITH THE POST-93 ADD-ON, MAGPUL PMAGS AND THE D-50 FIT IT TOO")
    save_under(page.convert("RGB"), path)


def preview24(path, W=1024):
    """The main mod's Steyr TMP (3.13.0), laid out like preview19: bare over fitted out with Guns of Marz's rails, an
    Aimpoint, SR7 light, LRX-7 laser and the Mk9 on its mount (render_ad_guns.py "tmp" / "tmp_fitted"), then a slot row
    and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "STEYR TMP", 36, "GUNS OF MARZ EXTENSION")
    caption(page, 86, "9X19MM  ·  900 RPM  ·  HELD ONE-HANDED", big=True)
    bare_and_fitted(page, "tmp", "tmp_fitted", 112, max_w=380, max_h=262)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("TMP"), main("9x19Magazine15_TMP"), main("9x19Magazine30_TMP"), gom("9x19_Box"),
                    main("SMG9_Muzzle_Mount_Device"), main("Mk9_Suppressor"), gom("Picatinny_Rail"),
                    gom("Aimpoint_Sight"), gom("SR7_Light"), gom("LRX-7_Laser")],
             256, 398, "15 AND 30-ROUND MAGAZINES  ·  AWC MK9")
    caption(page, 462, "FITS A HOLSTER  ·  OPTIONAL RAILS FOR RED DOTS, LIGHTS AND LASERS")
    save_under(page.convert("RGB"), path)


def preview25(path, W=1024):
    """Post-93's Mk 11 Mod 0 (3.13.0), one gun on its page as preview18 with the add-on's header: fitted out with Guns
    of Marz's LR10X, bipod and AimRight on its rails, KAC's 20 and the SOCOM762-RC (render_ad_guns.py "mk11")."""
    page = background((W, W)).convert("RGBA")
    title(page, "MK 11 MOD 0", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "7.62X51MM  ·  SEMI-AUTOMATIC", big=True)
    single_gun(page, "mk11", 104, max_h=240, bottom=386)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("MK11"), main("762x51Magazine20_SR25"), post("762x51Magazine20_PMAG"),
                    post("762x51Magazine50_PMAG"), post("SCARH_Muzzle_Mount_Device"), post("SCARH_Suppressor"),
                    gom("LR10X_Scope"), gom("Bipod_Deployed"), gom("AimRight_Laser")],
             256, 398, "SR-25 MAGAZINES  ·  PMAGS  ·  SOCOM762-RC")
    caption(page, 462, "RAILS ON ALL FOUR SIDES: OPTICS, FOREGRIPS, BIPODS, LIGHTS AND LASERS")
    save_under(page.convert("RGB"), path)


def preview59(path, W=1024):
    """Post-93's AN-94 (2026-12-04), one gun on its page as preview25: the stock out, GoM's AK-74 30, GoM's AK mount
    with its PSO-1 (render_ad_guns.py "an94"), then a slot row and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "AN-94", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "5.45X39MM  ·  TWO ROUNDS AT 1800 RPM, THEN 600", big=True)
    single_gun(page, "an94", 104, max_h=240, bottom=386)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("AN94"), gom("545x39Magazine30"), gom("545x39Magazine45"), gom("545x39Magazine60"),
                    gom("545x39Magazine100"), gom("545x39_Box"), gom("AK_Mount"), gom("PSO1_Scope"),
                    gom("Kobra_Sight")],
             256, 398, "GUNS OF MARZ AK-74 MAGAZINES  ·  AK SIDE MOUNT")
    caption(page, 462, "SINGLE, TWO-ROUND BURST OR AUTOMATIC  ·  SIDE-FOLDING STOCK")
    caption(page, 478, "FOUND WITH THE RUSSIAN GUNS")
    save_under(page.convert("RGB"), path)


def preview60(path, W=1024):
    """Post-93's ASh-12 and its 12.7x55mm (2026-12-06), one gun on its page as preview59: the carrying handle up, its
    own 20, the 12.7x55 mount with its compact can (render_ad_guns.py "ash12"), then a slot row and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "ASH-12", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "12.7X55MM BULLPUP  ·  650 RPM", big=True)
    single_gun(page, "ash12", 104, max_h=240, bottom=386)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    slot_row(page, [post("ASH12"), post("127x55Magazine20_ASH12"), post("127x55Magazine10_ASH12"),
                    post("ASH12_Muzzle_Mount_Device"), post("ASH12_Suppressor"), post("ASH12_Suppressor_Long"),
                    post("ASH12_Muzzle_Brake"), post("127x55_Box_PS12"), post("127x55_Box_PS12B")],
             256, 398, "ITS OWN 10 AND 20  ·  CANS AND BRAKE ON THE 12.7X55 MOUNT")
    caption(page, 462, "AUTOMATIC OR SINGLE  ·  ANY OPTIC TAKES THE CARRYING HANDLE OFF")
    caption(page, 478, "FOUR LOADS IN BOXES OF 10  ·  FOUND WITH THE RUSSIAN GUNS")
    save_under(page.convert("RGB"), path)


def preview26(path, W=1024):
    """Post-93's four Grozas (3.13.0): one scale for all (render_ad_guns.py "groza1" / "grozagl" / "groza2" /
    "groza4"), two by two, each under its name and calibre; then a slot row and what plays."""
    H = W
    size = (W, H)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "OTS-14 GROZA", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "BULLPUP  ·  700 RPM", big=True)
    guns = (("groza1", "GROZA-1", "7.62X39MM"), ("grozagl", "GROZA-1 WITH GP-25", "7.62X39MM  ·  40MM"),
            ("groza2", "GROZA-2", "5.45X39MM  ·  ONE-HANDED"), ("groza4", "GROZA-4", "9X39MM  ·  SUPPRESSED"))
    ims = {}
    for name, _, _ in guns:
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    widest = max(im.width for im in ims.values())
    tallest = max(im.height for im in ims.values())
    s = min(u(236) / widest, u(108) / tallest)          # one scale: the GP-25 version fills its column
    big, small = font(BOLD, u(13), b"Bold"), font(BOLD, u(9), b"Bold")
    for n, (name, label, sub_) in enumerate(guns):
        cx = u(132) if n % 2 == 0 else u(380)
        y = u(108) + (n // 2) * u(142)
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        page.alpha_composite(text_layer(size, (cx, y), label, big, (28, 30, 34, 255), anchor="ma"))
        page.alpha_composite(text_layer(size, (cx, y + u(16)), sub_, small, (60, 64, 70, 255), anchor="ma",
                                        spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (cx - im.width // 2, y + u(30) + (u(108) - im.height) // 2)),
                          (0, u(5)), u(5), 160)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("GROZA1"), post("GROZAGL"), post("GROZA2"), post("GROZA4"), gom("762x39Magazine30"),
                    gom("545x39Magazine30"), gom("9x39Magazine20"), gom("40mm_Box"), gom("PBS-1_Suppressor")],
             256, 398, "GUNS OF MARZ AK, AK-74 AND AS VAL MAGAZINES")
    caption(page, 462, "OPTICS ON THE CARRYING HANDLE  ·  GP-25 FROM THE RADIAL MENU")
    caption(page, 478, "GROZA-1 TAKES THE PBS-1  ·  GROZA-4 HAS ITS SUPPRESSOR BUILT IN")
    save_under(page.convert("RGB"), path)


def stock_closeup(path):
    """A render_cheekpads.py close-up, faded out on the sides where its frame cuts the gun."""
    im = Image.open(path).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    # the close-ups cut the gun at the frame: fade each side that the cut runs along (alpha still full there)
    a = im.getchannel("A")
    fade = Image.new("L", im.size, 255)
    fw, fh = im.width // 4, im.height // 4
    for side, run in (("l", [a.getpixel((0, y)) for y in range(im.height)]),
                      ("t", [a.getpixel((x, 0)) for x in range(im.width)]),
                      ("r", [a.getpixel((im.width - 1, y)) for y in range(im.height)])):
        if sum(v > 200 for v in run) < len(run) * 0.2:
            continue
        g = Image.linear_gradient("L").rotate({"l": 90, "t": 0, "r": 270}[side])     # 0 at the cut
        g = g.resize((fw, im.height) if side in "lr" else (im.width, fh))
        box = {"l": (0, 0), "t": (0, 0), "r": (im.width - fw, 0)}[side]
        region = fade.crop(box + (box[0] + g.width, box[1] + g.height))
        fade.paste(ImageChops.multiply(region, g), box)
    im.putalpha(ImageChops.multiply(a, fade))
    return im


def preview65(path, W=1024):
    """The cheek pads and risers (3.32.0, 2026-12-12; user: "can we add a cheek pads preview"): one stock close-up per
    design, the cheek side from a little above and behind as the review sheets show it (scripts/render_cheekpads.py
    `<GUN>_q_cheek_above`, already in the game's handedness), with the part's icon and name; what the bonus does under
    the title and which guns take each design in the band. The renders are tmp/cheekpads (render_cheekpads.py)."""
    page = background((W, W)).convert("RGBA")
    k = W / 512

    def u(v):
        return round(v * k)

    title(page, "CHEEK PADS AND RISERS", 34, "GUNS OF MARZ EXTENSION")
    caption(page, 78, "WITH A MAGNIFIED SCOPE: AIMING TIME -5, HIT CHANCE +3%", big=True)
    caption(page, 95, "FITTED AND REMOVED WITH A SCREWDRIVER")
    cards = [("MOSIN", "Leather_Cheek_Pad", "LACE-ON LEATHER PAD"), ("AK74", "UP1_Cheek_Riser", "UP-1 RISER"),
             ("G3", "HK_Cheek_Piece", "HK CHEEK PIECE"), ("AUG", "AUG_Cheek_Rest", "AUG RISER"),
             ("P90TR", "P90_Cheek_Riser", "P90 RISER")]
    renders = os.path.join(ROOT, "tmp/cheekpads")
    cw, ch, top = 156, 98, 114                        # card size and the first row's top (512-grid)
    for n, (gun, item, name) in enumerate(cards):
        row, col = divmod(n, 3)
        cols = 3 if row == 0 else len(cards) - 3
        cx = 256 + (col - (cols - 1) / 2) * (cw + 6)
        y = top + row * (ch + 30)
        im = stock_closeup(os.path.join(renders, "%s_q_cheek_above.png" % gun))
        s = min(u(cw - 8) / im.width, u(ch - 8) / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        paste_with_shadow(page, placed(page.size, im, (u(cx) - im.width // 2, u(y + ch / 2) - im.height // 2)),
                          (0, u(4)), u(5), 160)
        ic = icon(os.path.join(MAIN, "item_GunsOfTien_%s.png" % item), 32 * round(k))
        lab = font(BOLD, u(11), b"Bold")
        tw = ImageDraw.Draw(page).textlength(name, font=lab)
        x0 = u(cx) - (ic.width + u(4) + tw) / 2
        page.alpha_composite(ic, (round(x0), u(y + ch + 2)))
        page.alpha_composite(text_layer(page.size, (round(x0 + ic.width + u(4)), u(y + ch + 2) + ic.height // 2), name,
                                        lab, (28, 30, 34, 255), anchor="lm", spacing=u(1)))
    band(page, ["Leather pad: Mosin, Garand, M1903, M14, SKS",
                "UP-1 riser: AK-47, AK-74, RPK, RPK-74, RPD",
                "HK piece: MP5A2, G3    AUG riser: every AUG",
                "P90 riser: P90 TR (Post-93 add-on)",
                "Built in: PSG-1, PS90, SV-98, Mk 14, MDRx"], 376)
    save_under(page.convert("RGB"), path)


def preview67(path, W=1024):
    """The stock parts of 3.33.0 (user, 2026-12-13: a page of their own, preview65 stays): the rifles' cartridge holder,
    the nylon cheek rest, the universal pad and the P90 and AUG stock pads, laid out as preview65 (tmp/cheekpads,
    render_cheekpads.py), what each does under its name."""
    page = background((W, W)).convert("RGBA")
    k = W / 512

    def u(v):
        return round(v * k)

    title(page, "NEW STOCK PARTS", 34, "GUNS OF MARZ EXTENSION")
    for cx, y, shot, item, name, line in (
            (94, 88, "HOLDER_M24_q_cheek_above", "Cartridge_Holder", "CARTRIDGE HOLDER", "RELOADING 15% FASTER"),
            (256, 88, "MINI_14_q_cheek_above", "Nylon_Cheek_Rest", "NYLON CHEEK REST", "SCOPED: AIMING -5, HIT +3%"),
            (418, 88, "UNIVERSAL_G3_q_cheek_above", "Universal_Cheek_Pad", "UNIVERSAL PAD", "SCOPED: AIMING -5, HIT +3%"),
            (166, 232, "BUTT_PS90_q_cheek_behind", "P90_Stock_Pad", "P90 STOCK PAD", "AUTO SPREAD -10%, HIT +2%"),
            (346, 232, "BUTT_AUG_q_cheek_behind", "AUG_Stock_Pad", "AUG STOCK PAD", "AUTO SPREAD -10%, HIT +2%")):
        im = stock_closeup(os.path.join(ROOT, "tmp/cheekpads", "%s.png" % shot))
        s = min(u(150) / im.width, u(98) / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        paste_with_shadow(page, placed(page.size, im, (u(cx) - im.width // 2, u(y + 50) - im.height // 2)), (0, u(4)), u(5), 160)
        ic = icon(os.path.join(MAIN, "item_GunsOfTien_%s.png" % item), 32 * round(k))
        lab = font(BOLD, u(11), b"Bold")
        tw = ImageDraw.Draw(page).textlength(name, font=lab)
        x0 = u(cx) - (ic.width + u(4) + tw) / 2
        page.alpha_composite(ic, (round(x0), u(y + 98)))
        page.alpha_composite(text_layer(page.size, (round(x0 + ic.width + u(4)), u(y + 98) + ic.height // 2), name, lab,
                                        (28, 30, 34, 255), anchor="lm", spacing=u(1)))
        page.alpha_composite(text_layer(page.size, (u(cx), u(y + 129)), line, font(BOLD, u(9), b"Bold"), (60, 64, 70, 255),
                                        anchor="ma", spacing=u(0.4)))
    band(page, ["Holder: five bolt-action and three lever-action rifles",
                "Nylon rest: Mini-14, AC-556, Camp Carbine, FAL",
                "Universal pad: M16s, AR-15, SR-25, MP5A2, G3, AUGs",
                "Stock pads: P90, P90 TR, PS90 and every AUG",
                "Shell holder on shotguns: reloading 15% faster too"], 376)
    save_under(page.convert("RGB"), path)


def mod_icon(path, item, W=128):
    """128 px in-game mod list icon: one inventory icon scaled up crisp on the poster's background."""
    page = background((W, W)).convert("RGBA")
    px = 32 * (W * 7 // 8 // 32)
    paste_with_shadow(page, placed(page.size, icon(item, px), ((W - px) // 2, (W - px) // 2)), (0, 3), 3, 200)
    page.convert("RGB").save(path, optimize=True)
    print("wrote", path)


def preview72(path, W=1024):
    """Post-93's 5.7x28mm ARs (3.37.0, 2026-12-20), preview49's page (render_ad_guns.py "ar57": an Aimpoint, MKC
    foregrip, laser; "ar57ultc": bare; "banshee5": the Five-seveN's 20; "banshee8": the drum, an EXPS3, a foregrip,
    a light)."""
    four_guns(path, (("ar57", "AR-57 PDW", "5.7X28MM  ·  900 RPM"),
                     ("ar57ultc", "AR-57 ULT CARBINE", "5.7X28MM  ·  900 RPM"),
                     ("banshee5", "BANSHEE MK57 5IN", "5.7X28MM  ·  SEMI-AUTO"),
                     ("banshee8", "BANSHEE MK57 8IN", "TAKES THE DRUM")),
              ("AR57", "AR57ULTC", "BANSHEE5", "BANSHEE8", "57x28Magazine20_FIVESEVEN", "57x28Magazine30_FIVESEVEN",
               "57x28Magazine55_FIVESEVEN"),
              "AR-57S: THE P90'S MAGAZINE ON TOP  ·  BANSHEES: THE FIVE-SEVEN'S MAGAZINES",
              ((462, "SIGHTS FOLD UNDER AN OPTIC  ·  OPTICS, LIGHTS, LASERS, FOREGRIPS"),), W)


def preview73(path, W=1024):
    """Post-93's KelTec P50 and the 55-round Five-seveN drum (3.37.0, 2026-12-20), as gun_pair: the P50 with the
    P90's magazine, an Aimpoint and the SP90 ("p50"); the Five-seveN with the drum ("fiveseven_drum")."""
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gun_pair(path, (("p50", "P50", "5.7X28MM  ·  THE P90'S 50-ROUND MAGAZINE"),
                    ("fiveseven_drum", "FIVE-SEVEN", "55-ROUND DRUM")),
             [post("P50"), os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(POST)))),
                                        "GoMExtensionGunsOfTien/42/media/textures/item_GunsOfTienPost93_57x28Magazine50_P90.png"),
              post("P90_Suppressor"), post("57x28Magazine55_FIVESEVEN")],
             "THE P50 TAKES THE P90'S MAGAZINE AND SUPPRESSOR",
             ("P50: OPTICS ON ITS RAIL  ·  5.7X28MM MUZZLE PARTS",
              "THE DRUM ALSO FITS THE BANSHEE MK57S"), W, bottom=384, slot_y=398, gap=14)


def preview74(path, W=1024):
    """The main mod's 10/22 Carbine and International (2026-12-22), as gun_pair (render_ad_guns.py "r1022": GoM's rail,
    LR4X and the 25; "r1022intl": bare, its 10)."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gun_pair(path, (("r1022", "10/22 CARBINE", ".22 LR  \u00b7  SEMI-AUTOMATIC"),
                    ("r1022intl", "10/22 INTERNATIONAL", ".22 LR  \u00b7  WALNUT TO THE MUZZLE")),
             [main("R1022"), main("R1022INTL"), main("22LRMagazine10_R1022"), main("22LRMagazine25_R1022"),
              main("22LRMagazine30_R1022"), main("TS6_Suppressor"), main("22LR_Box")],
             "10, 25 AND 30-ROUND MAGAZINES  \u00b7  THE TS-6 SUPPRESSOR",
             ("LIGHT AND QUIET, NEXT TO NO RECOIL  \u00b7  OPTICS ON GUNS OF MARZ'S TOP RAIL",
              "FOUND WITH THE CIVILIAN AND HUNTING RIFLES"), W, bottom=384, slot_y=398, gap=14,
             header="GUNS OF MARZ EXTENSION")


def preview75(path, W=1024):
    """The main mod's three SP101s (2026-12-22), preview49's page (render_ad_guns.py "sp101_2", "sp101_3", "sp101_22"
    and "sp101_22_open", the crane out)."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    four_guns(path, (("sp101_2", "SP101 2.25-INCH", ".357 MAGNUM  \u00b7  5 SHOTS  \u00b7  ANKLE HOLSTER"),
                     ("sp101_3", "SP101 3-INCH", ".357 MAGNUM  \u00b7  5 SHOTS"),
                     ("sp101_22", "SP101 4-INCH", ".22 LR  \u00b7  6 SHOTS"),
                     ("sp101_22_open", "SPEEDLOADERS", "ONE FOR THE .357S, ONE FOR THE .22")),
              [main("SP101_2"), main("SP101_3"), main("SP101_22"), main("38357SpeedLoader5_SP101"),
               main("22LRSpeedLoader6_SP101"), gom("357_Box"), gom("38_Box"), main("22LR_Box")],
              "THE .357S ALSO FIRE .38 SPECIAL",
              ((462, "FOUND WITH THE CIVILIAN REVOLVERS, THE .357S WITH THE POLICE'S TOO"),), W,
              header="GUNS OF MARZ EXTENSION")


def gun_pair(path, guns, slots, slot_label, lines, W=1024, bottom=396, slot_y=414, gap=22,
             header="OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION"):
    """Two (or more) guns laid out like preview6 (no big title, the add-on line on top): both fitted out at one scale (their
    render_ad_guns.py renders, mirrored back), each centred, under its name, calibre and rate; then a slot
    row and what plays. guns = ((render name, label, sub-label), ...)."""
    size = (W, W)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, u(34)), header,
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))
    ims = {}
    for name, _, _ in guns:
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    label_h, gap, top, bottom = u(24), u(gap), u(64), u(bottom)
    s = min((bottom - top - len(guns) * label_h - (len(guns) - 1) * gap) / sum(im.height for im in ims.values()),
            u(468) / max(im.width for im in ims.values()))
    x0 = (W - round(max(im.width for im in ims.values()) * s)) // 2
    big, small = font(BOLD, u(17), b"Bold"), font(BOLD, u(11), b"Bold")
    y = top
    for name, label, sub_ in guns:
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        x0 = (W - im.width) // 2                    # each gun centred on the page (user, 2026-11-14)
        page.alpha_composite(text_layer(size, (x0 + u(4), y), label, big, (28, 30, 34, 255)))
        lw = ImageDraw.Draw(page).textlength(label, font=big)
        page.alpha_composite(text_layer(size, (x0 + u(4) + round(lw) + u(10), y + u(5)), sub_, small,
                                        (60, 64, 70, 255), spacing=u(1)))
        paste_with_shadow(page, placed(size, im, (x0, y + label_h)), (0, u(6)), u(6), 160)
        y += label_h + im.height + gap
    slot_row(page, slots, 256, slot_y, slot_label)
    for n, line in enumerate(lines):
        caption(page, 462 + n * 16, line)
    save_under(page.convert("RGB"), path)


def preview27(path, W=1024):
    """Post-93's HK416 and HK416 .22 Quad Rail Pistol (3.15.0), laid out like preview21 (user: rifle and pistol on one
    page): one camera and scale (render_ad_guns.py "hk416" / "hk416qr22"), the rifle across the top, the pistol under
    its muzzle end with its name to its left; then a slot row and one line."""
    size = (W, W)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, u(34)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))
    ims = {}
    for name in ("hk416", "hk416qr22"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    s = u(440) / ims["hk416"].width
    rifle, pistol = [ims[n].resize((round(ims[n].width * s), round(ims[n].height * s)), Image.LANCZOS)
                     for n in ("hk416", "hk416qr22")]
    big, small = font(BOLD, u(17), b"Bold"), font(BOLD, u(11), b"Bold")
    x_r = (W - rifle.width) // 2
    x_p = x_r + rifle.width - pistol.width - u(8)          # room on its left for the in-game name
    alpha = rifle.getchannel("A").load()
    lowest = max((y for x in range(max(0, x_p - x_r), rifle.width) for y in range(rifle.height - 1, -1, -1)
                  if alpha[x, y] > 40 and (y == rifle.height - 1 or alpha[x, y + 1] <= 40)), default=0)
    # the name line, rifle and pistol centred between the add-on line and the slot row
    block = u(26) + lowest + u(14) + pistol.height
    y_r = (u(50) + u(416) - block) // 2 + u(26)
    page.alpha_composite(text_layer(size, (x_r + u(4), y_r - u(26)), "HK416 ASSAULT RIFLE", big, (28, 30, 34, 255)))
    page.alpha_composite(text_layer(size, (x_r + u(4) + round(big.getlength("HK416 ASSAULT RIFLE")) + u(8), y_r - u(21)),
                                    "5.56X45MM  ·  850 RPM  ·  STANAG MAGAZINES", small, (60, 64, 70, 255), spacing=u(1)))
    paste_with_shadow(page, placed(size, rifle, (x_r, y_r)), (0, u(6)), u(6), 160)
    y_p = y_r + lowest + u(14)
    paste_with_shadow(page, placed(size, pistol, (x_p, y_p)), (0, u(6)), u(6), 160)
    ly = y_p + pistol.height // 2 - u(16)
    page.alpha_composite(text_layer(size, (x_p - u(10), ly), "HK416 .22 QUAD RAIL PISTOL", big, (28, 30, 34, 255), anchor="ra"))
    page.alpha_composite(text_layer(size, (x_p - u(10), ly + u(22)), ".22 LR  ·  900 RPM  ·  ONE-HANDED", small,
                                    (60, 64, 70, 255), anchor="ra", spacing=u(1)))
    page.alpha_composite(text_layer(size, (x_p - u(10), ly + u(37)), "10, 20 AND 30-ROUND MAGAZINES", small,
                                    (60, 64, 70, 255), anchor="ra", spacing=u(1)))
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("HK416"), gom("556x45Magazine30_STANAG"), post("HK416QR22"), post("22LRMagazine10_HK416"),
                    post("22LRMagazine20_HK416"), post("22LRMagazine30_HK416")],
             256, 412, "")
    save_under(page.convert("RGB"), path)


def preview28(path, W=1024):
    """Post-93's HK417 Battle Rifle and Marksman Rifle (3.15.0), as gun_pair: Aimpoint, MKC, AimRight ("hk417"); LR10X,
    bipod, the SCAR-H's mount + SOCOM762-RC ("hk417s"); both with H&K's 20."""
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    gun_pair(path, (("hk417", "HK417 BATTLE RIFLE", "7.62X51MM  ·  600 RPM"),
                    ("hk417s", "HK417 MARKSMAN RIFLE", "7.62X51MM  ·  600 RPM")),
             [post("HK417"), post("HK417S"), post("762x51Magazine10_HK417"), post("762x51Magazine20_HK417")],
             "10 AND 20-ROUND MAGAZINES", (), W)


def preview29(path, W=1024):
    """The main mod's .22 LR (3.14.0 / 3.15.0): the four loads two by two, each its box with the round tucked into its
    corner (32 px inventory icons scaled up crisp), the load's name and what it does in play; then two lines."""
    size = (W, W)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, ".22 LR AMMUNITION", 40, "GUNS OF MARZ EXTENSION")
    caption(page, 92, "A NEW CALIBRE  ·  BOXES OF 50, CARTONS AND CRATES", big=True)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    loads = (("", ".22 LR", ("THE STANDARD ROUND",)),
             ("_SS", "SUBSONIC", ("QUIETEST, A LITTLE WEAKER", "SELF-LOADERS RACK EACH SHOT")),
             ("_HP", "HOLLOW POINT", ("HITS HARDER", "MORE CRITICAL HITS")),
             ("_HV", "HYPER VELOCITY", ("HITS HARDEST", "LOUDER, MORE GUN WEAR")))
    big, small = font(BOLD, u(17), b"Bold"), font(BOLD, u(11), b"Bold")
    box_px, round_px = 32 * max(1, round(64 * k / 32)), 32 * max(1, round(40 * k / 32))
    group = box_px + round_px // 3              # the box with the round over its lower right corner
    for n, (suffix, name, lines) in enumerate(loads):
        cx, y = u(128 + 256 * (n % 2)), u(124 + 142 * (n // 2))
        x = cx - group // 2
        paste_with_shadow(page, placed(size, icon(main("22LR_Box" + suffix), box_px), (x, y)), (0, u(4)), u(4), 190)
        paste_with_shadow(page, placed(size, icon(main("22LR_Round" + suffix), round_px),
                                       (x + box_px - round_px * 2 // 3, y + box_px - round_px * 3 // 4)),
                          (0, u(3)), u(3), 190)
        ty = y + box_px + round_px // 4 + u(8)
        page.alpha_composite(text_layer(size, (cx, ty), name, big, (28, 30, 34, 255), anchor="ma"))
        for m, line in enumerate(lines):
            page.alpha_composite(text_layer(size, (cx, ty + u(24 + m * 15)), line, small, (60, 64, 70, 255),
                                            anchor="ma", spacing=u(1)))
    caption(page, 434, "SPECIAL LOADS ARE MADE WITH AMMO MAKER, NOT FOUND", big=True)
    # the main mod has no .22 gun: the pistol and the boxes in loot come with the add-on (its Loot.lua)
    caption(page, 454, "POST-93 ADD-ON: THE HK416 .22 PISTOL, AND BOXES WHERE 9MM BOXES ARE")
    save_under(page.convert("RGB"), path)


def preview30(path, W=1024):
    """The main mod's Walther PPK .22 LR (3.16.0), one gun on its page as preview18 / preview23: bare with its
    magazine (render_ad_guns.py "ppk", mirrored back to the game's view: its left side, the inscriptions and the safety
    lever), then a slot row (the gun, its magazine, the .22 LR box) and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "WALTHER PPK", 34, "GUNS OF MARZ EXTENSION")
    caption(page, 86, ".22 LR  ·  SEMI-AUTOMATIC", big=True)
    single_gun(page, "ppk", 108, max_w=420, max_h=250, bottom=386)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    slot_row(page, [main("PPK"), main("22LRMagazine8_PPK"), main("22LR_Box")], 256, 398, "8-ROUND MAGAZINE")
    caption(page, 462, "FITS AN ANKLE HOLSTER")
    caption(page, 478, "CARRIED BY CIVILIAN ZOMBIES  ·  SOLD IN GUN STORES")
    save_under(page.convert("RGB"), path)


def preview31(path, W=1024):
    """The main mod's SVU (3.17.0), one gun on its page as preview23: its sights folded under Guns of Marz's AK mount
    and PSO-1, GoM's SVD magazine (render_ad_guns.py "svu"), then a slot row and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "SVU", 34, "GUNS OF MARZ EXTENSION")
    caption(page, 86, "7.62X54MMR  ·  SEMI-AUTOMATIC  ·  BULLPUP", big=True)
    single_gun(page, "svu", 104, max_h=240, bottom=386)
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [main("SVU"), gom("762x54Magazine10_SVD"), gom("762x54_Box"), gom("AK_Mount"), gom("PSO1_Scope")],
             256, 398, "GUNS OF MARZ SVD MAGAZINES AND OPTICS")
    caption(page, 462, "FOLDING IRON SIGHTS  ·  OPTICS ON THE AK MOUNT")
    caption(page, 478, "FOUND WHERE GUNS OF MARZ'S SVD IS")
    save_under(page.convert("RGB"), path)


def preview32(path, W=1024):
    """Post-93's SV-98 and SV-99 (3.17.0), as gun_pair: the SV-98 with a PSO-1, bipod deployed ("sv98"); the SV-99
    with an LR4X, bipod folded ("sv99"). One SV-99 (user, 2026-11-20: "I only want three guns")."""
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    gun_pair(path, (("sv98", "SV-98", "7.62X54MMR  ·  BOLT-ACTION"),
                    ("sv99", "SV-99", ".22 LR  ·  STRAIGHT-PULL  ·  SUPPRESSED")),
             [post("SV98"), post("SV99"), post("762x54Magazine10_SV98"), post("22LRMagazine5_SV99"),
              gom("762x54_Box"), os.path.join(MAIN, "item_GunsOfTien_22LR_Box.png")],
             "10 AND 5-ROUND MAGAZINES",
             ("FOLDING BIPODS  ·  RAILS FOR GUNS OF MARZ OPTICS",), W, bottom=384, slot_y=398, gap=14)


def preview42(path, W=1024):
    """Post-93's 9A-91 and VSK-94 (3.23.0), as gun_pair: the 9A-91 stock deployed, a Kobra on the AK mount, its can
    ("9a91"); the VSK-94 with a PSO-1 and the can ("vsk94"); then their slot row and what plays."""
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    gun_pair(path, (("9a91", "9A-91", "9X39MM  ·  700 RPM  ·  FOLDING STOCK"),
                    ("vsk94", "VSK-94", "9X39MM  ·  700 RPM  ·  MARKSMAN")),
             [post("9A91"), post("VSK94"), post("9x39Magazine20_9A91"), post("9A91_Muzzle_Mount_Device"),
              post("9A91_Suppressor"), gom("9x39_Box")],
             "THEIR OWN 20-ROUND MAGAZINE AND SUPPRESSOR",
             ("AS QUIET AS THE AS VAL WITH THE CAN ON  ·  OPTICS ON THE AK MOUNT",), W, bottom=384, slot_y=398,
             gap=14)


def preview69(path, W=1024):
    """Post-93's VKS and RSh-12 (2026-12-16), as gun_pair: the VKS with its can, a PSO-1 and the bipod down ("vks");
    the RSh-12 with the MTs-569 stock, the ASh-12's compact can, an EXPS3 and a foregrip ("rsh12")."""
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gun_pair(path, (("vks", "VKS", "12.7X55MM STS-130  ·  BOLT-ACTION  ·  SUPPRESSED"),
                    ("rsh12", "RSH-12", "12.7X55MM  ·  5-SHOT REVOLVER")),
             [post("VKS"), post("127x55Magazine5_VKS"), post("VKS_Suppressor"), post("127x55STs_Box_STs130"),
              post("RSH12"), post("127x55MoonClip5_RSH12"), post("RSH12_Stock"), post("ASH12_Suppressor")],
             "THE VKS'S 5 AND CAN  ·  THE RSH-12'S MOON CLIP, STOCK AND THE ASH-12'S CANS",
             ("VKS: QUIET WITH ITS CAN, LOUD WITHOUT  ·  FOLDING BIPOD  ·  OPTICS",
              "RSH-12: RED DOTS, PISTOL SIGHTS, FOREGRIPS, LIGHTS AND LASERS"), W, bottom=384, slot_y=398, gap=14)


def preview70(path, W=1024):
    """Post-93's F2000 family (3.36.0, 2026-12-19), preview49's page (render_ad_guns.py "f2000": bare; "f2000bay": GoM's
    M9 bayonet; "f2000tac": side rails, an EXPS3, SR-7 light and LRX-7 laser; "f2000gl": the LG1)."""
    four_guns(path, (("f2000", "F2000", "5.56X45MM  ·  850 RPM  ·  1.6X SIGHT"),
                     ("f2000bay", "F2000", "TAKES GUNS OF MARZ'S BAYONETS"),
                     ("f2000tac", "F2000 TACTICAL", "OPTICS  ·  LIGHTS AND LASERS"),
                     ("f2000gl", "F2000 WITH LG1", "40MM GRENADE LAUNCHER")),
              ("F2000", "F2000TAC", "F2000GL"),
              "GUNS OF MARZ'S STANAG MAGAZINES AND AR MUZZLE PARTS",
              ((462, "SIGHTS FOLD UNDER AN OPTIC  ·  LG1 ON THE UNDERBARREL KEY"),), W)


def preview71(path, W=1024):
    """Post-93's SIG M17 and M18 (3.36.0, 2026-12-19), as gun_pair: the M17 with the 9mm mount and GoM's Shh9 ("m17"),
    the M18 with SIG's 21 ("m18")."""
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gun_pair(path, (("m17", "M17", "9X19MM  ·  SUPPRESSOR ON THE 9MM MOUNT"),
                    ("m18", "M18", "9X19MM  ·  FITS AN ANKLE HOLSTER")),
             [post("M17"), post("M18"), post("9x19Magazine17_M17"), post("9x19Magazine21_M17"),
              post("9x19Magazine23_M17")],
             "SIG'S 17, 21 AND 23-ROUND MAGAZINES FOR BOTH",
             ("PISTOL SIGHTS, LASERS AND LIGHTS  ·  EVERY 9MM SUPPRESSOR",
              "9MM BRAKE, COMPENSATOR AND FLASH HIDER"), W, bottom=384, slot_y=398, gap=14)


def four_guns(path, guns, slots, slot_label, lines, W=1024, header="OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION"):
    """Four guns two by two at one scale, each under its name and figures (gun_pair's look), then a slot row of
    icons and what plays. guns: (render name, label, figures); slots: Post-93 icon names or full paths; lines:
    (y, text)."""
    size = (W, W)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, u(34)), header,
                                    font(BOLD, u(14), b"Bold"), (60, 64, 70, 255), anchor="mm", spacing=u(2)))
    ims = {}
    for name, _, _ in guns:
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims[name] = im.crop(im.getchannel("A").getbbox())
    cell_w, label_h, top, rows_h = u(232), u(36), u(56), u(170)
    s = min(cell_w / max(im.width for im in ims.values()),
            (rows_h - label_h - u(8)) / max(im.height for im in ims.values()))
    big, small = font(BOLD, u(16), b"Bold"), font(BOLD, u(9), b"Bold")
    for n, (name, label, sub_) in enumerate(guns):
        cx = u(132) if n % 2 == 0 else u(380)
        y = top + (n // 2) * rows_h
        page.alpha_composite(text_layer(size, (cx, y), label, big, (28, 30, 34, 255), anchor="ma"))
        page.alpha_composite(text_layer(size, (cx, y + u(19)), sub_, small, (60, 64, 70, 255), anchor="ma",
                                        spacing=u(1)))
        im = ims[name].resize((round(ims[name].width * s), round(ims[name].height * s)), Image.LANCZOS)
        y_im = y + label_h + (rows_h - label_h - u(8) - im.height) // 2
        paste_with_shadow(page, placed(size, im, (cx - im.width // 2, y_im)), (0, u(6)), u(6), 160)
    slot_row(page, [n if os.path.isabs(n) else os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n) for n in slots],
             256, 404, slot_label)
    for y, text in lines:
        caption(page, y, text)
    save_under(page.convert("RGB"), path)


def preview49(path, W=1024):
    """Post-93's PP-19 Bizon family: four guns two by two at one scale (render_ad_guns.py "bizon": a Kobra on GoM's AK
    mount; "bizon201": stock open, an EXPS3; "bizon207": an Elcan on its rail and a laser; "vityaz": stock open, an
    Aimpoint and a foregrip on GoM's bottom rail), each under its name and figures (gun_pair's look; four stacked
    were too small to read); then the guns and their magazines in a slot row and what plays."""
    four_guns(path, (("bizon", "PP-19 BIZON", "9X18MM  ·  650 RPM  ·  64-ROUND HELICAL"),
                     ("bizon201", "BIZON-2-01", "9X19MM  ·  680 RPM  ·  FOLDING STOCK"),
                     ("bizon207", "BIZON-2-07", "7.62X25MM  ·  700 RPM  ·  RAILED HANDGUARD"),
                     ("vityaz", "VITYAZ", "9X19MM  ·  750 RPM  ·  DUAL MAGAZINES")),
              ("BIZON", "BIZON201", "BIZON207", "VITYAZ", "9x18Magazine64_BIZON", "9x19Magazine53_BIZON",
               "762x25Magazine35_BIZON", "762x25Magazine45_BIZON", "9x19Magazine30_VITYAZ",
               "9x19Magazine30_VITYAZ_PAIR"),
              "ONE MAGAZINE FAMILY PER CALIBRE",
              ((462, "OPTICS ON THE AK SIDE MOUNT  ·  TWO-HANDED, NEVER HOLSTERED"),), W)


def preview68(path, W=1024):
    """Post-93's 6.8x51mm guns (3.34.0, 2026-12-15), preview49's page (render_ad_guns.py "m7": stock out, the 20,
    an Aimpoint, a foregrip, the SLX; "m8": the 25, an EXPS3, the short can; "m250": bipod down, the 100-round
    pouch, an Aimpoint; "m250a1": a TA28 and the SLX)."""
    four_guns(path, (("m7", "M7", "6.8X51MM  ·  650 RPM  ·  FOLDING STOCK"),
                     ("m8", "M8", "6.8X51MM  ·  650 RPM  ·  SHORTER AND LIGHTER"),
                     ("m250", "M250", "6.8X51MM  ·  550 RPM  ·  100-ROUND BELT"),
                     ("m250a1", "M250A1", "6.8X51MM  ·  550 RPM  ·  LIGHTER AND HANDIER")),
              ("M7", "M8", "M250", "M250A1", "68x51Magazine20_M7", "68x51Magazine25_M7", "68x51Box100_M250",
               "68x51Box50_M250", "SLX68_Suppressor", "SLX68_Suppressor_Short"),
              "THEIR OWN MAGAZINES, POUCHES AND SUPPRESSORS",
              ((462, "AUTO OR SINGLE  ·  FOUR LOADS  ·  IRON SIGHTS FOLD UNDER AN OPTIC"),), W)


def preview43(path, W=1024):
    """Post-93's A-91M 39 and A-91M 54 Prototype (3.25.0), as gun_pair: the 39 with GoM's AK-47 30 and an Aimpoint
    ("a91m"); the 54 Prototype with the 20-round magazine and an Elcan ("a91mproto"); then their slot row."""
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    gun_pair(path, (("a91m", "A-91M 39", "7.62X39MM  \u00b7  700 RPM"),
                    ("a91mproto", "A-91M 54 PROTOTYPE", "7.62X54MMR  \u00b7  600 RPM")),
             [post("A91M"), post("A91MPROTO"), gom("762x39Magazine30"), post("762x54Magazine20_SV98"),
              gom("762x39_Box"), gom("762x54_Box"), gom("40mm_Box")],
             "GUNS OF MARZ AK MAGAZINES  \u00b7  A NEW 20-ROUND SV-98 MAGAZINE",
             ("40MM LAUNCHER UNDER THE BARREL, OR OVER IT  \u00b7  OPTICS ON THE HANDLE",), W, bottom=384, slot_y=398,
             gap=14)


def preview44(path, W=1024):
    """The main mod's Tokarev TT-33 and PPSh-41 (the Tokarev release): the PPSh-41 with its drum across the top and
    the pistol under it, both at their real sizes against each other (render_ad_guns.py "ppsh41" and "tt33",
    mirrored back to the game's view; the pistol's render is finer). Each gun's name and numbers stand in the free
    space beside it (the PPSh-41's under its trigger guard, the pistol's to its right), none squeezed between the guns
    (user, 2026-11-26: "preview 44 can use some work in the spacing"); then one row of slots and what plays."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    long_over_pistol(path, "PPSH-41  ·  TT-33",
                     ("ppsh41", 0.78 * 843 / 1040, "PPSH-41", "7.62X25MM  ·  900 RPM", 0.365),
                     ("tt33", 0.46 * 195 / 208, ("TOKAREV TT-33", "7.62X25MM", "SEMI-AUTOMATIC")),
                     [main("PPSH41"), main("762x25Drum71_PPSH41"), main("762x25Magazine35_PPSH41"), main("TT33"),
                      main("762x25Magazine8_TT33"), main("762x25_Box")],
                     "71-ROUND DRUM  ·  35-ROUND BOX  ·  8-ROUND MAGAZINE",
                     ("THE TOKAREV ROUND AND ITS STEEL CORE AND SUBSONIC LOADS",
                      "FOUND WITH THE WARTIME GUNS  ·  THE PISTOL IN GUN STORES TOO"), W)


def preview55(path, W=1024):
    """The main mod's M3 and Makarov PM (2026-12-02), laid out as preview44: the M3 with its stock out and its 30
    across the top, the pistol under it at their real sizes (render_ad_guns.py "m3" and "makarov")."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    long_over_pistol(path, "M3  ·  MAKAROV PM",
                     ("m3", round(0.78 * 757 / 1040, 3), "M3 GREASE GUN", ".45 ACP  ·  450 RPM", LABEL_M3),
                     ("makarov", round(0.46 * 161 / 208, 3), ("MAKAROV PM", "9X18MM MAKAROV", "SEMI-AUTOMATIC")),
                     [main("M3"), main("45Magazine30_M3"), gom("45Magazine30_MAC10"), gom("45_Box"), main("MAKAROV"),
                      main("9x18Magazine8_MAKAROV"), main("9x18_Box")],
                     "ITS OWN 30 AND THE MAC-10'S  ·  8-ROUND MAGAZINE",
                     ("THE M3 IN ARMY STORAGE AND WITH THE WARTIME GUNS",
                      "THE MAKAROV ON CIVILIANS AND IN GUN STORES"), W)


LABEL_M3 = 0.30          # the M3's name under its barrel, ahead of the magazine (mirrored: the muzzle on the left)


def preview56(path, W=1024):
    """The main mod's Colt 635 and AC-556 (2026-12-02), as gun_pair at one scale (render_ad_guns.py "colt635": GoM's
    XM177 stock out, the Uzi 32; "ac556": GoM's Mini-14 30), the main mod's line on top."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    gun_pair(path, (("colt635", "MODEL 635", "9X19MM  ·  900 RPM  ·  UZI MAGAZINES"),
                    ("ac556", "AC-556", "5.56X45MM  ·  750 RPM  ·  SELECT FIRE")),
             [main("COLT635"), main("9x19Magazine32_UZI"), gom("9x19_Box"), main("AC556"),
              gom("223Magazine30_Mini14"), gom("556x45_Box")],
             "THE UZI'S AND THE MINI-14'S MAGAZINES",
             ("GUNS OF MARZ'S RAILS AND OPTICS  ·  FOUND ON POLICE ZOMBIES",), W, bottom=384, slot_y=398, gap=14,
             header="GUNS OF MARZ EXTENSION")


def preview57(path, W=1024):
    """The main mod's Galil ARM and SAR (2026-12-02), as gun_pair at one scale (render_ad_guns.py "galil_arm": bipod
    down, "galil_sar"; both with their 35), the main mod's line on top."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    gun_pair(path, (("galil_arm", "GALIL ARM", "5.56X45MM  \u00b7  650 RPM  \u00b7  BIPOD"),
                    ("galil_sar", "GALIL SAR", "5.56X45MM  \u00b7  650 RPM  \u00b7  SHORT")),
             [main("GALIL_ARM"), main("GALIL_SAR"), main("556x45Magazine35_GALIL"), main("556x45Magazine50_GALIL"),
              gom("223_Box")],
             "35 AND 50-ROUND MAGAZINES",
             ("SIDE-FOLDING STOCK  \u00b7  GUNS OF MARZ'S TOP RAIL  \u00b7  IMPORTS IN GUN STORES",), W, bottom=384,
             slot_y=398, gap=14, header="GUNS OF MARZ EXTENSION")


def preview58(path, W=1024):
    """The main mod's PKM and Kiparis (2026-12-02), laid out as preview44 / 55: the PKM with its box and bipod down
    across the top, the Kiparis open under it at their real sizes (render_ad_guns.py "pkm" and "kiparis")."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    long_over_pistol(path, "PKM  \u00b7  KIPARIS",
                     ("pkm", round(0.78 * 1192 / 1040, 3), "PKM", "7.62X54MMR  \u00b7  650 RPM", LABEL_PKM),
                     ("kiparis", round(0.56 * 590 / 517, 3), ("KIPARIS", "9X18MM MAKAROV", "850 RPM")),
                     [main("PKM"), main("762x54Box100_PKM"), gom("762x54_Box"), main("KIPARIS"),
                      main("9x18Magazine20_KIPARIS"), main("9x18Magazine30_KIPARIS"), main("9x18_Box")],
                     "100-ROUND BELT BOX  \u00b7  20 AND 30-ROUND MAGAZINES",
                     ("SOVIET GUNS WITH THE RUSSIAN LOOT",
                      "THE KIPARIS TAKES THE 9X18 MUZZLE PARTS"), W)


LABEL_PKM = 0.42         # the PKM's name under its box, clear of the bipod (mirrored: the muzzle on the right)


def preview63(path, W=1024):
    """Post-93's Mk 14 EBR (2026-12-10), one gun on its page as preview59: the stock out, GoM's M14 20, the
    SOCOM762-RC, GoM's LR10X, bipod and laser on its rails (render_ad_guns.py "mk14"), then a slot row and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "MK 14 EBR", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "7.62X51MM  ·  AUTOMATIC OR SINGLE AT 725 RPM", big=True)
    single_gun(page, "mk14", 104, max_h=240, bottom=386)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("MK14"), gom("762x51Magazine20_M14"), gom("762x51_Box"),
                    post("SCARH_Muzzle_Mount_Device"), post("SCARH_Suppressor"), gom("LR10X_Scope"),
                    gom("Bipod_Deployed"), gom("AimRight_Laser")],
             256, 398, "GUNS OF MARZ M14 MAGAZINES  ·  SOCOM762-RC")
    caption(page, 462, "RAILS ON ALL FOUR SIDES: OPTICS, FOREGRIPS, BIPODS, LIGHTS AND LASERS")
    caption(page, 478, "TELESCOPING STOCK  ·  FOUND WITH THE ARMY RIFLES")
    save_under(page.convert("RGB"), path)


def preview64(path, W=1024):
    """Post-93's Saiga-12K (2026-12-10), one gun on its page as preview59: the stock out, MD Arms' 20-round drum, its
    AK side mount with GoM's Kobra (render_ad_guns.py "saiga12"), then a slot row and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "SAIGA-12K", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "12 GAUGE  ·  SEMI-AUTOMATIC", big=True)
    single_gun(page, "saiga12", 104, max_h=240, bottom=386)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("SAIGA12"), post("12GMagazine5_SAIGA12"), post("12GMagazine8_SAIGA12"),
                    post("12GMagazine20_SAIGA12"), gom("12Gauge_Box_Buckshot"), gom("12Gauge_Box_Slug"),
                    gom("AK_Mount"), gom("Kobra_Sight"), post("Salvo12_Suppressor")],
             256, 398, "ITS OWN 5 AND 8  ·  MD ARMS' 20-ROUND DRUM  ·  AK SIDE MOUNT")
    caption(page, 462, "EVERY 12 GAUGE SHELL  ·  SIDE-FOLDING STOCK  ·  CHOKES AND THE SALVO 12")
    caption(page, 478, "FOUND WITH THE RUSSIAN GUNS")
    save_under(page.convert("RGB"), path)

def preview66(path, W=1024):
    """Post-93's Desert Eagle Auto Prototype (2026-12-13): two guns at one scale in the bottom left and top right
    corners (the user's pick over four, stacked or side by side): fitted out on its two rails, and with the 30-round drum
    (render_ad_guns.py "deagleauto_fitted" / "_drum"), then a slot row and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "DESERT EAGLE AUTO", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "PROTOTYPE  ·  .50 AE  ·  AUTOMATIC OR SINGLE AT 600 RPM", big=True)
    k = W / 512
    ims = []
    for name in ("deagleauto_fitted", "deagleauto_drum"):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims.append(im.crop(im.getchannel("A").getbbox()))
    s = 255 * k / max(im.width for im in ims)
    for im, x, y in zip(ims, (52, 205), (228, 114)):
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        paste_with_shadow(page, placed(page.size, im, (round(x * k), round(y * k))), (0, round(6 * k)),
                          round(6 * k), 160)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    gom = lambda n: os.path.join(GOM, "item_%s.png" % n)
    slot_row(page, [post("DEAGLEAUTO"), gom("50Magazine8_DEAGLE"), gom("50Magazine12_DEAGLE"), post("50Magazine30_DEAGLE"),
                    gom("50_Box"), gom("EXPS3_Sight"), gom("TL_Light"), gom("Stub_Foregrip")],
             256, 398, "DESERT EAGLE MAGAZINES  ·  30-ROUND DRUM, FITS THE ORIGINAL TOO")
    caption(page, 462, "TOP AND BOTTOM RAILS BUILT IN: SIGHTS, A FOREGRIP OR A LIGHT OR LASER")
    caption(page, 478, "RARE: LATE HOMES, SURVIVOR AND BANDIT BAGS")
    save_under(page.convert("RGB"), path)


def preview61(path, W=1024):
    """The main mod's Sa vz. 26 and vz. 24 (2026-12-08), as gun_pair at one scale (render_ad_guns.py "sa26": stock
    open, "sa24"; both with the 32)."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gun_pair(path, (("sa26", "SA VZ. 26", "7.62X25MM TOKAREV  ·  650 RPM  ·  FOLDING STOCK"),
                    ("sa24", "SA VZ. 24", "7.62X25MM TOKAREV  ·  650 RPM  ·  WOODEN STOCK")),
             [main("SA26"), main("SA24"), main("762x25Magazine32_SA26"), main("762x25_Box")],
             "ONE 32-ROUND MAGAZINE FOR BOTH",
             ("HELD LIKE THE UZI  ·  FOUND WITH THE RUSSIAN LOOT",), W, bottom=384, slot_y=398, gap=14,
             header="GUNS OF MARZ EXTENSION")


def preview62(path, W=1024):
    """The main mod's PM-63 RAK and APS Stechkin (2026-12-08), as gun_pair at one scale (render_ad_guns.py "pm63":
    stock out, foregrip down, its 25; "aps": with its holster-stock on)."""
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gun_pair(path, (("pm63", "PM-63 RAK", "9X18MM MAKAROV  ·  650 RPM"),
                    ("aps", "APS STECHKIN", "9X18MM MAKAROV  ·  SINGLE OR 750 RPM")),
             [main("PM63"), main("9x18Magazine15_PM63"), main("9x18Magazine25_PM63"), main("APS"),
              main("9x18Magazine20_APS"), main("APS_Holster_Stock"), main("9x18_Box")],
             "15, 25 AND 20-ROUND MAGAZINES  ·  THE APS'S HOLSTER-STOCK",
             ("THE PM-63'S STOCK AND FOREGRIP OPEN TOGETHER", "FOUND WITH THE RUSSIAN LOOT"), W, bottom=384,
             slot_y=398, gap=14, header="GUNS OF MARZ EXTENSION")


def long_over_pistol(path, heading, long_spec, pistol_spec, slots, slot_label, lines, W=1024):
    """A long gun across the top and a pistol under it at their real sizes (preview44's layout). long_spec = (render,
    its camera's game units across the render, name, numbers, where its name stands across it); pistol_spec = (render,
    units across, (name, line, line)); then the slot row and the lines."""
    size = (W, W)
    k = W / 512

    def u(v):
        return round(v * k)

    long_name, long_units, long_label, long_sub, label_at = long_spec
    pistol_name, pistol_units, plines = pistol_spec
    PISTOL_K = long_units / pistol_units          # game units a pixel: the long gun's over the pistol's
    page = background(size).convert("RGBA")
    title(page, heading, 34, "GUNS OF MARZ EXTENSION")
    ims = {}
    for name, f in ((long_name, 1.0), (pistol_name, 1.0 / PISTOL_K)):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        im = im.crop(im.getchannel("A").getbbox())
        ims[name] = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    s = min(u(470) / max(im.width for im in ims.values()), u(250) / sum(im.height for im in ims.values()))
    long, pistol = [ims[n].resize((round(ims[n].width * s), round(ims[n].height * s)), Image.LANCZOS)
                    for n in (long_name, pistol_name)]
    big, mid = font(BOLD, u(17), b"Bold"), font(BOLD, u(13), b"Bold")
    dark, grey = (28, 30, 34, 255), (60, 64, 70, 255)
    # the long gun across the top; its name under it, clear of the gun's drop shadow (user, 2026-11-26: "nearer to
    # the center and avoid touching the ppsh shadow outline")
    x0, y0 = (W - long.width) // 2, u(90)
    paste_with_shadow(page, placed(size, long, (x0, y0)), (0, u(6)), u(6), 160)
    cx, ty = x0 + round(long.width * label_at), y0 + long.height - u(22)
    page.alpha_composite(text_layer(size, (cx, ty), long_label, big, dark, anchor="ma", spacing=u(1)))
    page.alpha_composite(text_layer(size, (cx, ty + u(24)), long_sub, mid, grey, anchor="ma", spacing=u(1)))
    # the pistol in the middle of the space left under it, its name and numbers to its right
    label_w = round(max(big.getlength(plines[0]), mid.getlength(plines[2])) * 1.12)
    gap = u(24)
    px = (W - (pistol.width + gap + label_w)) // 2
    top, bottom = y0 + long.height + u(22), u(390)      # under the long gun's two lines
    py = top + (bottom - top - pistol.height) // 2
    paste_with_shadow(page, placed(size, pistol, (px, py)), (0, u(6)), u(6), 160)
    tx, ty = px + pistol.width + gap, py + (pistol.height - u(62)) // 2
    page.alpha_composite(text_layer(size, (tx, ty), plines[0], big, dark, spacing=u(1)))
    for n, line in enumerate(plines[1:]):
        page.alpha_composite(text_layer(size, (tx, ty + u(26) + n * u(18)), line, mid, grey, spacing=u(1)))
    slot_row(page, slots, 256, 398, slot_label)
    for n, line in enumerate(lines):
        caption(page, 462 + n * 16, line)
    save_under(page.convert("RGB"), path)


def folded_and_open(page, folded, opened, top, specs, bottom=380):
    """One gun twice at one scale (render_ad_guns.py's renders, mirrored back to the game's view): stock folded at
    the upper left with `specs` (the first line large) and "STOCK FOLDED" in the free space to its right, stock open
    under it with "STOCK OPEN" in the free space under its stock. No text between the guns (user, 2026-11-26: "make
    use of the empty spaces and put the text there ... you're cramping the texts with the models")."""
    size = page.size
    k = size[0] / 512

    def u(v):
        return round(v * k)

    ims = []
    for name in (folded, opened):
        im = Image.open(os.path.join(RENDERS, "ad_%s.png" % name)).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
        ims.append(im.crop(im.getchannel("A").getbbox()))
    gap = u(16)
    s = min(u(452) / ims[1].width, (u(bottom) - u(top) - gap) / (ims[0].height + ims[1].height))
    fold, full = [im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS) for im in ims]
    x0 = (size[0] - full.width) // 2                  # both guns' muzzles on one line
    y = u(top) + (u(bottom) - u(top) - gap - fold.height - full.height) // 2
    paste_with_shadow(page, placed(size, fold, (x0, y)), (0, u(6)), u(6), 160)
    paste_with_shadow(page, placed(size, full, (x0, y + fold.height + gap)), (0, u(6)), u(6), 160)
    # right of the folded gun: the specs, then the state
    big, mid, small = font(BOLD, u(17), b"Bold"), font(BOLD, u(13), b"Bold"), font(BOLD, u(11), b"Bold")
    tx = x0 + fold.width + u(26)
    block = u(22) + (len(specs) - 1) * u(18) + u(26)
    ty = y + (fold.height - block) // 2
    page.alpha_composite(text_layer(size, (tx, ty), specs[0], big, (28, 30, 34, 255), spacing=u(1)))
    for n, line in enumerate(specs[1:]):
        page.alpha_composite(text_layer(size, (tx, ty + u(24) + n * u(18)), line, mid, (60, 64, 70, 255), spacing=u(1)))
    page.alpha_composite(text_layer(size, (tx, ty + u(24) + (len(specs) - 1) * u(18) + u(10)), "STOCK FOLDED", small,
                                    (96, 100, 108, 255), spacing=u(1)))
    # under the open stock, right of the grip
    page.alpha_composite(text_layer(size, (x0 + round(full.width * 0.76), y + fold.height + gap + round(full.height * 0.80)),
                                    "STOCK OPEN", small, (96, 100, 108, 255), anchor="ma", spacing=u(1)))


def preview45(path, W=1024):
    """The main mod's Skorpion vz. 82 (the Makarov release; the main mod and the add-on each get a page of their
    own, user 2026-11-26): the gun with its stock folded and open at one scale (render_ad_guns.py "skorpion_folded"
    and "skorpion"), its numbers beside the folded gun, then a row of slots and what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "SKORPION VZ. 82", 34, "GUNS OF MARZ EXTENSION")
    folded_and_open(page, "skorpion_folded", "skorpion", 84, ("9X18MM MAKAROV", "850 RPM", "ONE-HANDED"))
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    slot_row(page, [main("SKORPION"), main("9x18Magazine12_SKORPION"), main("9x18Magazine24_SKORPION"),
                    main("9x18Magazine30_SKORPION"), main("9x18_Box")], 256, 398, "12, 24 AND 30-ROUND MAGAZINES")
    caption(page, 462, "HOLSTERED LIKE A PISTOL  ·  FOLDING STOCK")
    caption(page, 478, "A SMUGGLED GUN  \u00b7  FOUND WITH THE RUSSIAN GUNS")
    save_under(page.convert("RGB"), path)


def preview46(path, W=1024):
    """Post-93's PP-91 Kedr, on its own page as the add-on's other guns (the add-on line on top): stock folded and
    open at one scale (render_ad_guns.py "kedr_folded" and "kedr"), its numbers beside the folded gun, then its
    slots and what plays."""
    size = (W, W)
    k = W / 512
    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, round(34 * k)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, round(14 * k), b"Bold"), (60, 64, 70, 255), anchor="mm",
                                    spacing=round(2 * k)))
    page.alpha_composite(text_layer(size, (W // 2, round(62 * k)), "PP-91 KEDR", font(BOLD, round(26 * k), b"Bold"),
                                    (28, 30, 34, 255), anchor="mm", spacing=round(2 * k)))
    folded_and_open(page, "kedr_folded", "kedr", 88, ("9X18MM MAKAROV", "1000 RPM", "ONE-HANDED"))
    main = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    slot_row(page, [post("KEDR"), post("9x18Magazine20_KEDR"), post("9x18Magazine30_KEDR"), main("9x18_Box"),
                    post("9x18_Box_PMM"), post("9x18_Box_RG028")], 256, 398, "20 AND 30-ROUND MAGAZINES")
    caption(page, 462, "HOLSTERED LIKE A PISTOL  ·  FOLDING STOCK")
    caption(page, 478, "A SMUGGLED GUN  \u00b7  FOUND WITH THE RUSSIAN GUNS")
    save_under(page.convert("RGB"), path)


def ammo_row(page, entries, y, px_grid, cell):
    """A centred row of ammunition boxes (32 px inventory icons scaled up crisp), each over two short lines: the
    calibre and the load. entries = ((icon path, line, line), ...); y and cell in 512ths of the page."""
    size = page.size
    k = size[0] / 512

    def u(v):
        return round(v * k)

    px = 32 * max(1, round(px_grid * k / 32))
    name, sub = font(BOLD, u(8.5), b"Bold"), font(BOLD, u(7.5), b"Bold")
    x0 = (size[0] - len(entries) * u(cell)) // 2
    for n, (path, a, b) in enumerate(entries):
        cx = x0 + n * u(cell) + u(cell) // 2
        paste_with_shadow(page, placed(size, icon(path, px), (cx - px // 2, u(y))), (0, u(4)), u(4), 190)
        ty = u(y) + px + u(4)
        page.alpha_composite(text_layer(size, (cx, ty), a, name, (28, 30, 34, 255), anchor="ma"))
        page.alpha_composite(text_layer(size, (cx, ty + u(11)), b, sub, (60, 64, 70, 255), anchor="ma"))


def preview47(path, W=1024):
    """The main mod's ammunition of 3.25.0: the two new calibres' boxes (7.62x25mm Tokarev with its two special
    loads, 9x18mm Makarov) in a row, then the eleven special loads of the special rounds audit in two rows, each
    box over its calibre and load; then what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "NEW AMMUNITION", 36, "GUNS OF MARZ EXTENSION")
    caption(page, 82, "TWO NEW CALIBRES  ·  BOXES OF 50, CARTONS AND CRATES", big=True)
    own = lambda n: os.path.join(MAIN, "item_GunsOfTien_%s.png" % n)
    gom = lambda n: os.path.join(MAIN, "item_%s.png" % n)
    ammo_row(page, ((own("762x25_Box"), "7.62X25MM TOKAREV", "THE STANDARD ROUND"),
                    (own("762x25_Box_SC"), "7.62X25MM", "STEEL CORE"),
                    (own("762x25_Box_SS"), "7.62X25MM", "SUBSONIC"),
                    (own("9x18_Box"), "9X18MM MAKAROV", "THE STANDARD ROUND")), 104, 56, 112)
    caption(page, 204, "ELEVEN NEW SPECIAL LOADS", big=True)
    ammo_row(page, ((gom("762x51_Box_M61"), "7.62X51MM M61", "ARMOUR PIERCING"),
                    (gom("3006_Box_M2"), ".30-06 M2", "ARMOUR PIERCING"),
                    (gom("545x39_Box_7N10"), "5.45X39MM 7N10", "ARMOUR PIERCING"),
                    (gom("545x39_Box_7U1"), "5.45X39MM 7U1", "SUBSONIC"),
                    (gom("762x54_Box_B32"), "7.62X54MMR B-32", "AP INCENDIARY"),
                    (gom("12Gauge_Box_Flechette"), "12 GAUGE", "FLECHETTES")), 226, 48, 84)
    ammo_row(page, ((gom("38_Box_P"), ".38 SPECIAL", "+P"),
                    (gom("38_Box_HP"), ".38 SPECIAL", "HOLLOW POINT"),
                    (gom("357_Box_HP"), ".357 MAGNUM", "HOLLOW POINT"),
                    (gom("44_Box_HP"), ".44 MAGNUM", "HOLLOW POINT"),
                    (gom("44_Box_Special"), ".44 SPECIAL", "A MILDER ROUND")), 318, 48, 84)
    caption(page, 414, "ARMOUR PIERCING GOES THROUGH UP TO 5 TARGETS", big=True)
    caption(page, 436, "HOLLOW POINTS AND +P HIT HARDER  ·  SUBSONIC IS QUIETER")
    caption(page, 452, "THE B-32 SETS ZOMBIES ON FIRE  ·  FLECHETTES FLY FURTHER AND TIGHTER")
    caption(page, 474, "STANDARD BOXES IN GUN STORES  \u00b7  SPECIAL LOADS FROM AMMO MAKER")
    save_under(page.convert("RGB"), path)


def preview48(path, W=1024):
    """Post-93's ammunition of 3.25.0: the thirteen later loads, each box over its calibre and load, under the
    add-on line; then what plays."""
    size = (W, W)
    k = W / 512
    page = background(size).convert("RGBA")
    page.alpha_composite(text_layer(size, (W // 2, round(34 * k)), "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION",
                                    font(BOLD, round(14 * k), b"Bold"), (60, 64, 70, 255), anchor="mm",
                                    spacing=round(2 * k)))
    page.alpha_composite(text_layer(size, (W // 2, round(62 * k)), "LATER LOADS", font(BOLD, round(26 * k), b"Bold"),
                                    (28, 30, 34, 255), anchor="mm", spacing=round(2 * k)))
    caption(page, 80, "THIRTEEN SPECIAL LOADS FROM AFTER 1993", big=True)
    post = lambda n: os.path.join(POST, "item_GunsOfTienPost93_%s.png" % n)
    ammo_row(page, ((post("762x25_Box_HP"), "7.62X25MM", "HOLLOW POINT"),
                    (post("9x18_Box_PMM"), "9X18MM PMM", "OVERPRESSURE"),
                    (post("9x18_Box_RG028"), "9X18MM RG028", "ARMOUR PIERCING"),
                    (post("9x19_Box_7N21"), "9X19MM 7N21", "ARMOUR PIERCING"),
                    (post("9x39_Box_PAB9"), "9X39MM PAB-9", "ARMOUR PIERCING")), 104, 56, 100)
    ammo_row(page, ((post("545x39_Box_7N22"), "5.45X39MM 7N22", "ARMOUR PIERCING"),
                    (post("762x39_Box_HP"), "7.62X39MM", "HOLLOW POINT"),
                    (post("762x54_Box_7N13"), "7.62X54MMR 7N13", "ARMOUR PIERCING"),
                    (post("762x54_Box_SP"), "7.62X54MMR", "SOFT POINT")), 204, 56, 100)
    ammo_row(page, ((post("46x30_Box_DM21"), "4.6X30MM", "DM21"),
                    (post("3030_Box_FTX"), ".30-30", "FTX"),
                    (post("50_Box_HP"), ".50 AE", "HOLLOW POINT"),
                    (post("12Gauge_Box_DragonsBreath"), "12 GAUGE", "DRAGON'S BREATH")), 304, 56, 100)
    caption(page, 410, "ARMOUR PIERCING GOES THROUGH MORE TARGETS", big=True)
    caption(page, 432, "HOLLOW AND SOFT POINTS HIT HARDER  ·  THE PMM HITS HARDEST")
    caption(page, 448, "DRAGON'S BREATH SETS ZOMBIES ON FIRE")
    caption(page, 474, "SPECIAL LOADS ARE MADE WITH AMMO MAKER, NOT FOUND")
    save_under(page.convert("RGB"), path)


AMMO_MAKER_TEXTURES = next((p for p in (
    os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/2788256295/mods/"
                       "AmmoMaker/common/media/textures"),
    "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/2788256295/mods/AmmoMaker/common/media/textures")
    if os.path.isdir(p)), None)
PZ_MEDIA = next((p for p in (
    os.path.expanduser("~/Library/Application Support/Steam/steamapps/common/ProjectZomboid/Project Zomboid.app/"
                       "Contents/Java/media"),
    "C:/Program Files (x86)/Steam/steamapps/common/ProjectZomboid/media") if os.path.isdir(p)), None)


def vanilla_icon(name, px):
    """A vanilla inventory icon (Item_<name>) out of media/texturepacks/UI2.pack, scaled up crisp. The pack is a run
    of entries (int32 name length, name, eight int32s x, y, w, h, offsetX, offsetY, originalW, originalH), each
    page's entries followed by that page's PNG atlas (the reader of TienInspectWeapon's make_art.py)."""
    import io
    import re
    import struct
    blob = open(os.path.join(PZ_MEDIA, "texturepacks", "UI2.pack"), "rb").read()
    want = ("Item_" + name).encode()
    at = blob.find(struct.pack("<i", len(want)) + want)
    if at < 0:
        raise SystemExit("no %s in UI2.pack" % want.decode())
    x, y, w, h, ox, oy, ow, oh = struct.unpack_from("<8i", blob, at + 4 + len(want))
    start = blob.find(b"\x89PNG\r\n\x1a\n", at)
    end = blob.find(b"IEND\xaeB`\x82", start) + 8
    sheet = Image.open(io.BytesIO(blob[start:end])).convert("RGBA")
    im = Image.new("RGBA", (ow, oh), (0, 0, 0, 0))
    im.paste(sheet.crop((x, y, x + w, y + h)), (ox, oy))
    return im.resize((px, px), Image.NEAREST)


def preview38(path, W=1024):
    """The main mod's Ammo Maker part cartons and crates (3.19.0): three rows of Ammo Maker part box -> carton ->
    crate (its 64 px icons and vanilla's mail parcels Parcel5 / Parcel1, scaled up crisp), then what plays."""
    size = (W, W)
    k = W / 512

    def u(v):
        return round(v * k)

    page = background(size).convert("RGBA")
    title(page, "AMMO MAKER PARTS", 40, "GUNS OF MARZ EXTENSION")
    caption(page, 92, "PACKED INTO CARTONS AND CRATES", big=True)
    px = u(64)
    carton, crate = vanilla_icon("Parcel5", px), vanilla_icon("Parcel1", px)
    am = lambda n: icon(os.path.join(AMMO_MAKER_TEXTURES, "Item_ammomaker_%s.png" % n), px)
    rows = (("BoxBulletsRifleM", "BULLETS"), ("BoxCasingsBottleneckM", "CASINGS"), ("BoxPrimerM", "PRIMERS"))
    big, small = font(BOLD, u(17), b"Bold"), font(BOLD, u(11), b"Bold")
    ink, soft = (28, 30, 34, 255), (60, 64, 70, 255)
    cols = (110, 256, 402)
    for n, (box, name) in enumerate(rows):
        top = 118 + 92 * n
        for cx, im in zip(cols, (am(box), carton, crate)):
            paste_with_shadow(page, placed(size, im, (u(cx) - px // 2, u(top))), (0, u(4)), u(4), 190)
        for cx, label in zip(cols, (name, "CARTON", "CRATE")):
            page.alpha_composite(text_layer(size, (u(cx), u(top + 68)), label, small, soft, anchor="ma",
                                            spacing=u(1)))
        for cx, count in ((183, "15"), (329, "5")):
            mid = u(top + 32)
            page.alpha_composite(text_layer(size, (u(cx), mid - u(6)), count + " \u00d7", big, ink, anchor="mb"))
            d = ImageDraw.Draw(page)
            d.line([(u(cx - 22), mid + u(4)), (u(cx + 16), mid + u(4))], fill=ink, width=u(3))
            d.polygon([(u(cx + 24), mid + u(4)), (u(cx + 14), mid - u(2)), (u(cx + 14), mid + u(10))], fill=ink)
    caption(page, 400, "15 BOXES OR BAGS MAKE A CARTON  ·  5 CARTONS A CRATE", big=True)
    caption(page, 422, "BULLETS, CASINGS, FIRED BRASS, PRIMERS, HULLS, SLUGS, PELLETS, FILLER")
    caption(page, 440, "THEY OPEN BACK UP  ·  MADE BY PLAYERS, NEVER FOUND")
    caption(page, 458, "SANDBOX OPTION, ON BY DEFAULT")
    save_under(page.convert("RGB"), path)


def device_scale(nodes, width_px):
    """One scale for a page of muzzle devices: the longest render (cropped) `width_px` wide, the rest at the same
    scale, so they keep their real sizes against each other."""
    widest = 0
    for node in nodes:
        im = Image.open(os.path.join(RENDERS, "ad_dev_%s.png" % node))
        box = im.getchannel("A").getbbox()
        widest = max(widest, box[2] - box[0])
    return width_px / widest


def wrapped(words, f, width, sep="  ·  ", spacing=0):
    """Words joined by `sep`, broken into lines no wider than `width` px (text_layer's letter spacing included)."""
    measure = ImageDraw.Draw(Image.new("L", (1, 1)))
    lines, line = [], ""
    for w in words:
        trial = w if not line else line + sep + w
        if line and measure.textlength(trial, font=f) + len(trial) * spacing > width:
            lines.append(line)
            line = w
        else:
            line = trial
    return lines + [line]


def device_cells(page, cells, top, cell_w, scale, img_h):
    """Muzzle devices in a row (512-grid units): each render (render_ad_guns.py `dev_<node>`, mirrored back to the
    game's view, at `scale` from device_scale) bottom-aligned in its cell, then its name, the guns it fits (both
    wrapped to the cell) and what it does. `cells` = [(node, name, guns, effect)], centred on the page."""
    W = page.size[0]
    k = W / 512

    def u(v):
        return round(v * k)

    name_f, small = font(BOLD, u(11), b"Bold"), font(BOLD, u(9), b"Bold")
    ink, soft = (28, 30, 34, 255), (60, 64, 70, 255)
    x0 = 256 - cell_w * len(cells) / 2
    for n, (node, name, guns, effect) in enumerate(cells):
        cx = x0 + cell_w * (n + 0.5)
        im = gun("dev_" + node, scale, flip=True)
        paste_with_shadow(page, placed(page.size, im, (u(cx) - im.width // 2, u(top + img_h) - im.height)),
                          (0, u(4)), u(4), 190)
        y = top + img_h + 8
        for text in wrapped(name.split(" "), name_f, u(cell_w - 8), " ", u(0.5)):
            page.alpha_composite(text_layer(page.size, (u(cx), u(y)), text, name_f, ink, anchor="ma",
                                            spacing=u(0.5)))
            y += 14
        y += 2
        lines = [(t, soft) for t in wrapped(guns, small, u(cell_w - 8), spacing=u(0.5)) if t]
        lines += [(t, ink) for t in wrapped(effect.split("  ·  "), small, u(cell_w - 8), spacing=u(0.5))]
        for text, colour in lines:                      # the effect breaks at its dots when the cell is narrow
            page.alpha_composite(text_layer(page.size, (u(cx), u(y)), text, small, colour, anchor="ma",
                                            spacing=u(0.5)))
            y += 12


# what each kind does in play (muzzle_devices.py BONUS; all three also remove the flash and quieten the shot a little)
COMP, BRAKE, HIDER = "AIMING TIME -3  ·  AUTO SPREAD -10%", "AIMING TIME -5  ·  AUTO SPREAD -5%", "HIT CHANCE +2%"
CAN = "SOUND TO 30%  ·  DAMAGE TO 90%"


def preview39(path, W=1024):
    """The main mod's real muzzle devices (3.20.0; redone 2026-12-01 with the M2 hider, the Lyman Cutts and the one
    Clark): the eight at their real sizes (render_ad_guns.py `dev_<node>`), each with the guns it fits and what it
    does, four over four; then what plays."""
    page = background((W, W)).convert("RGBA")
    title(page, "MUZZLE DEVICES", 40, "GUNS OF MARZ EXTENSION")
    caption(page, 92, "REAL FLASH HIDERS, COMPENSATORS AND BRAKES", big=True)
    # one scale: the Lyman Cutts (150 mm) 96 units wide, so the M2 with its arm (184 mm) fills its cell
    scale = device_scale(["Lyman_Cutts_Compensator"], round(W * 96 / 512))
    device_cells(page, [
        ("AKM_Slant_Compensator", "AKM SLANT COMPENSATOR", ["AK-47", "RPK", "SKS"], COMP),
        ("AK74_Muzzle_Brake", "AK-74 MUZZLE BRAKE", ["AK-47", "AK-74", "AKS-74U", "RPK", "RPK-74", "SKS"], BRAKE),
        ("AKS74U_Muzzle_Booster", "AKS-74U MUZZLE BOOSTER", ["AK-74", "AKS-74U", "RPK-74"], HIDER),
        ("MP5_Flash_Hider", "H&K THREE-LUG FLASH HIDER", ["MP5A3", "MP5A2", "MP5K"], HIDER),
    ], 104, 124, scale, 40)
    device_cells(page, [
        ("Clark_Compensator", "CLARK COMPENSATOR", ["BERETTA 92FS", "HI-POWER", "P226", "M1911"], COMP),
        ("Cutts_Compensator", "CUTTS COMPENSATOR", ["THOMPSON"], COMP),
        ("M2_Flash_Hider", "M2 FLASH HIDER", ["M1 GARAND"], HIDER),
        ("Lyman_Cutts_Compensator", "LYMAN CUTTS COMPENSATOR", ["REMINGTON 870", "MOSSBERG 590"], COMP),
    ], 246, 128, scale, 56)
    caption(page, 410, "EACH FITS ONLY THE GUNS THE REAL ONE WAS MADE FOR", big=True)
    caption(page, 431, "ALL REMOVE THE MUZZLE FLASH AND QUIETEN THE SHOT A LITTLE")
    caption(page, 447, "ON ITS CALIBRE'S MUZZLE MOUNT")
    caption(page, 463, "FOUND WHERE GUNS OF MARZ'S MUZZLE DEVICES ARE")
    caption(page, 479, "POST-93 ADD-ON: THE GROZAS AND THE A-91M TAKE THE AK ONES")
    save_under(page.convert("RGB"), path)


def preview40(path, W=1024):
    """Post-93's real muzzle devices (3.20.0; redone 2026-12-01 with the Vector hider and the Desert Eagle brake):
    SureFire's three over the other two, at their real sizes, each with the guns it fits."""
    page = background((W, W)).convert("RGBA")
    title(page, "MUZZLE DEVICES", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "REAL FLASH HIDERS, COMPENSATORS AND BRAKES", big=True)
    caption(page, 104, "7.62X51MM GUNS:  FN SCAR-H  ·  G3  ·  HK417 BATTLE  ·  HK417 MARKSMAN  ·  M24")
    caption(page, 120, "MDRX .308  ·  MK 11  ·  PSG-1  ·  REMINGTON 700  ·  SR-25")
    scale = device_scale(["SF3P_Flash_Hider", "SFMB_Muzzle_Brake", "WarComp_Flash_Hider", "Vector_Flash_Hider",
                          "Deagle_Muzzle_Brake"], round(W * 110 / 512))
    device_cells(page, [
        ("SF3P_Flash_Hider", "SUREFIRE SF3P FLASH HIDER", ["7.62X51MM GUNS", "FN FAL", "M14", "MP7A1", "MP7A2"],
         HIDER),
        ("SFMB_Muzzle_Brake", "SUREFIRE SFMB MUZZLE BRAKE", ["7.62X51MM GUNS"], BRAKE),
        ("WarComp_Flash_Hider", "SUREFIRE WARCOMP", ["7.62X51MM GUNS"], COMP),
    ], 138, 164, scale, 56)
    device_cells(page, [
        ("Vector_Flash_Hider", "KRISS VECTOR FLASH HIDER", ["VECTOR .45", "VECTOR .45 CARBINE", "VECTOR 9MM",
                                                             "VECTOR 9MM PISTOL"], HIDER),
        ("Deagle_Muzzle_Brake", "DESERT EAGLE MUZZLE BRAKE", ["DESERT EAGLE"], BRAKE),
    ], 276, 190, scale, 62)
    caption(page, 428, "EACH FITS ONLY THE GUNS THE REAL ONE WAS MADE FOR", big=True)
    caption(page, 450, "ALL REMOVE THE MUZZLE FLASH AND QUIETEN THE SHOT A LITTLE")
    caption(page, 467, "ON ITS CALIBRE'S MUZZLE MOUNT")
    caption(page, 484, "FOUND WHERE GUNS OF MARZ'S MUZZLE DEVICES ARE")
    save_under(page.convert("RGB"), path)


def preview50(path, W=1024):
    """The main mod's real suppressors of 2026-12-01 (PBS-4, Bramit, Maxim Model 15), at their real sizes."""
    page = background((W, W)).convert("RGBA")
    title(page, "SUPPRESSORS", 40, "GUNS OF MARZ EXTENSION")
    caption(page, 92, "REAL SUPPRESSORS FOR THE CALIBRES THAT HAD NONE", big=True)
    scale = device_scale(["PBS4_Suppressor", "Bramit_Suppressor", "Maxim_Silencer"], round(W * 140 / 512))
    device_cells(page, [
        ("PBS4_Suppressor", "PBS-4 SUPPRESSOR", ["AK-74", "AKS-74U", "RPK-74"], CAN),
        ("Bramit_Suppressor", "BRAMIT SUPPRESSOR", ["MOSIN-NAGANT", "RUBBER WIPES:", "WEARS OUT FASTEST"], CAN),
        ("Maxim_Silencer", "MAXIM MODEL 15 SILENCER", ["M1903"], CAN),
    ], 130, 160, scale, 110)
    caption(page, 380, "NO MUZZLE FLASH", big=True)
    caption(page, 402, "WEAR AND ARE REPAIRED AS GUNS OF MARZ'S SUPPRESSORS")
    caption(page, 419, "ON ITS CALIBRE'S MUZZLE MOUNT")
    caption(page, 436, "FOUND WHERE GUNS OF MARZ'S SUPPRESSORS ARE")
    caption(page, 453, "POST-93 ADD-ON: THE GROZA-2 TAKES THE PBS-4")
    save_under(page.convert("RGB"), path)


def preview51(path, W=1024):
    """Post-93's real suppressors of 2026-12-01 (TGP-V, Salvo 12, Kedr-B, Sparrow 22), at their real sizes."""
    page = background((W, W)).convert("RGBA")
    title(page, "SUPPRESSORS", 34, "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION")
    caption(page, 86, "REAL SUPPRESSORS FOR THE CALIBRES THAT HAD NONE", big=True)
    scale = device_scale(["TGPV_Suppressor", "Salvo12_Suppressor", "KedrB_Suppressor", "Sparrow22_Suppressor"],
                         round(W * 150 / 512))
    device_cells(page, [
        ("Salvo12_Suppressor", "SILENCERCO SALVO 12", ["REMINGTON 870", "MOSSBERG 590", "BENELLI M4"], CAN),
        ("TGPV_Suppressor", "TGP-V SUPPRESSOR", ["SV-98"], CAN),
    ], 110, 200, scale, 100)
    device_cells(page, [
        ("KedrB_Suppressor", "KEDR-B SUPPRESSOR", ["PP-91 KEDR"], CAN),
        ("Sparrow22_Suppressor", "SILENCERCO SPARROW 22", ["HK416 .22"], CAN),
    ], 268, 200, scale, 60)
    caption(page, 410, "NO MUZZLE FLASH", big=True)
    caption(page, 432, "WEAR AND ARE REPAIRED AS GUNS OF MARZ'S SUPPRESSORS")
    caption(page, 449, "ON ITS CALIBRE'S MUZZLE MOUNT")
    caption(page, 466, "FOUND WHERE GUNS OF MARZ'S SUPPRESSORS ARE")
    save_under(page.convert("RGB"), path)


def preview52(path, W=1024):
    """The made-up line that gives every calibre all four kinds (2026-12-01): the four shapes at the 9mm size, then
    one line per bore class."""
    page = background((W, W)).convert("RGBA")
    title(page, "A PART FOR EVERY CALIBRE", 40, "GUNS OF MARZ EXTENSION")
    caption(page, 92, "WHERE NO REAL PART EXISTS, A PLAIN LINE FILLS THE GAP", big=True)
    flash = ["NO MUZZLE FLASH"]
    scale = device_scale(["TS9_Suppressor"], round(W * 180 / 512))      # one scale: the can under the three devices
    device_cells(page, [
        ("TB9_Muzzle_Brake", "TB  ·  MUZZLE BRAKE", flash, BRAKE),
        ("TC9_Compensator", "TC  ·  COMPENSATOR", flash, COMP),
        ("TF9_Flash_Hider", "TF  ·  FLASH HIDER", flash, HIDER),
    ], 106, 160, scale, 46)
    device_cells(page, [("TS9_Suppressor", "TS  ·  SUPPRESSOR", [], CAN + "  ·  NO MUZZLE FLASH")], 212, 300, scale, 86)
    k = W / 512
    name_f, small = font(BOLD, round(11 * k), b"Bold"), font(BOLD, round(10 * k), b"Bold")
    rows = [("-6", ".22 LR  ·  4.6X30MM  ·  5.45X39MM  ·  5.7X28MM"),
            ("-9", "9X19MM  ·  9X18MM  ·  9X39MM  ·  .38 / .357"),
            ("-30", "7.62X39MM  ·  7.62X25MM  ·  7.62X54MMR  ·  .30-06  ·  .30-30  ·  7.62X51MM"),
            ("-45", ".45 ACP  ·  .44  ·  .45-70  ·  .50 AE"),
            ("-12", "12 GAUGE  ·  NO SUPPRESSOR"),
            ("-LMG", "LIGHT MACHINE GUNS  ·  A SUPPRESSOR FOR SUSTAINED FIRE")]
    for n, (tag, text) in enumerate(rows):
        y = round((346 + n * 14) * k)
        page.alpha_composite(text_layer(page.size, (round(74 * k), y), tag, name_f, (28, 30, 34, 255), anchor="ra",
                                        spacing=round(0.5 * k)))
        page.alpha_composite(text_layer(page.size, (round(84 * k), y), text, small, (60, 64, 70, 255),
                                        spacing=round(0.5 * k)))
    caption(page, 436, "NAMED BY KIND AND BORE: \"TB-9\" IS THE 9MM MUZZLE BRAKE", big=True)
    caption(page, 457, "FITS EVERY GUN OF ITS CALIBRES THAT TAKES A MUZZLE MOUNT")
    caption(page, 473, "REVOLVERS TAKE NO SUPPRESSOR")
    caption(page, 489, "FOUND WHERE GUNS OF MARZ'S MUZZLE DEVICES AND SUPPRESSORS ARE")
    save_under(page.convert("RGB"), path)


def preview53(path, W=1024):
    """The shotgun chokes (2026-12-01): the three tubes, what each does, the guns, the one-slot rule."""
    page = background((W, W)).convert("RGBA")
    title(page, "SHOTGUN CHOKES", 40, "GUNS OF MARZ EXTENSION")
    caption(page, 92, "TIGHTEN THE PATTERN, OR SPREAD IT", big=True)
    scale = device_scale(["Full_Choke", "Improved_Choke", "Spreader_Choke"], round(W * 70 / 512))
    device_cells(page, [
        ("Full_Choke", "FULL CHOKE", ["TIGHTEST PATTERN"], "PELLET SPREAD -0.4  ·  RANGE +2"),
        ("Improved_Choke", "IMPROVED CYLINDER CHOKE", ["A LITTLE TIGHTER"], "PELLET SPREAD -0.2  ·  RANGE +1"),
        ("Spreader_Choke", "SPREADER CHOKE", ["WIDER PATTERN UP CLOSE"], "PELLET SPREAD +0.4  ·  RANGE -2"),
    ], 130, 160, scale, 90)
    caption(page, 318, "REMINGTON 870  ·  MOSSBERG 590  ·  BENELLI M4  ·  AA-12", big=True)
    caption(page, 338, "SPAS-12  ·  TRENCH GUN  ·  MODEL 1887", big=True)
    caption(page, 372, "ON THE 12 GAUGE MUZZLE MOUNT, IN THE MUZZLE PARTS' SLOT:")
    caption(page, 389, "A CHOKE, OR A BRAKE, COMPENSATOR, FLASH HIDER OR SUPPRESSOR")
    caption(page, 414, "ALSO FOR 12 GAUGE: THE TB-12 BRAKE, TC-12 COMPENSATOR")
    caption(page, 431, "AND TF-12 FLASH HIDER")
    caption(page, 456, "FOUND WHERE GUNS OF MARZ'S MUZZLE DEVICES ARE")
    save_under(page.convert("RGB"), path)


if __name__ == "__main__":
    def want(name):
        return not ONLY or name in ONLY

    main_dir = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42")
    post_dir = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42")
    if want("preview2"):
        preview(os.path.join(ROOT, "preview2.png"))      # the full ad, added on the Steam page by hand
    if want("preview3"):
        preview3(os.path.join(ROOT, "preview3.png"))     # the pistols, added the same way
    if want("preview4"):
        preview4(os.path.join(ROOT, "preview4.png"))     # the MP7A2, added the same way
    if want("preview5"):
        preview5(os.path.join(ROOT, "preview5.png"))     # the sawn-off shotguns, added the same way
    if want("preview6"):
        preview6(os.path.join(ROOT, "preview6.png"))     # the SCAR-L and SCAR-H, added the same way
    if want("preview7"):
        preview7(os.path.join(ROOT, "preview7.png"))     # the UMP45 and UMP9, added the same way
    if want("preview8"):
        preview8(os.path.join(ROOT, "preview8.png"))     # the new suppressors, added the same way
    if want("preview9"):
        preview9(os.path.join(ROOT, "preview9.png"))     # the M249 and belt links, added the same way
    if want("preview10"):
        preview10(os.path.join(ROOT, "preview10.png"))   # the Uzis, added the same way
    if want("preview11"):
        preview11(os.path.join(ROOT, "preview11.png"))   # the short SMG stance, added the same way
    if want("preview12"):
        preview12(os.path.join(ROOT, "preview12.png"))   # the AUG A1, added the same way
    if want("preview13"):
        preview13(os.path.join(ROOT, "preview13.png"))   # the Mosin-Nagant Obrez, added the same way
    if want("preview14"):
        preview14(os.path.join(ROOT, "preview14.png"))   # Post-93's AUGs, added the same way
    if want("preview15"):
        preview15(os.path.join(ROOT, "preview15.png"))   # Post-93's Vectors, added the same way
    if want("preview16"):
        preview16(os.path.join(ROOT, "preview16.png"))   # the Glock 21, added the same way
    if want("preview17"):
        preview17(os.path.join(ROOT, "preview17.png"))   # the RPK and RPK-74, added the same way
    if want("preview18"):
        preview18(os.path.join(ROOT, "preview18.png"))   # the RPD, added the same way
    if want("preview19"):
        preview19(os.path.join(ROOT, "preview19.png"))   # the main mod's P90, added the same way
    if want("preview20"):
        preview20(os.path.join(ROOT, "preview20.png"))   # Post-93's PS90 Carbine, added the same way
    if want("preview21"):
        preview21(os.path.join(ROOT, "preview21.png"))   # Post-93's Vector CRB and SDP, added the same way
    if want("preview22"):
        preview22(os.path.join(ROOT, "preview22.png"))   # Post-93's MDRx .223 and .308, added the same way
    if want("preview23"):
        preview23(os.path.join(ROOT, "preview23.png"))   # the SR-25 (3.13.0), added the same way
    if want("preview24"):
        preview24(os.path.join(ROOT, "preview24.png"))   # the Steyr TMP (3.13.0), added the same way
    if want("preview25"):
        preview25(os.path.join(ROOT, "preview25.png"))   # Post-93's Mk 11 Mod 0 (3.13.0), added the same way
    if want("preview26"):
        preview26(os.path.join(ROOT, "preview26.png"))   # Post-93's Grozas (3.13.0), added the same way
    if want("preview27"):
        preview27(os.path.join(ROOT, "preview27.png"))   # Post-93's HK416 and .22 pistol (3.15.0), added the same way
    if want("preview28"):
        preview28(os.path.join(ROOT, "preview28.png"))   # Post-93's HK417s (3.15.0), added the same way
    if want("preview29"):
        preview29(os.path.join(ROOT, "preview29.png"))   # the main mod's .22 LR loads, added the same way
    if want("preview30"):
        preview30(os.path.join(ROOT, "preview30.png"))   # the Walther PPK (3.16.0), added the same way
    if want("preview31"):
        preview31(os.path.join(ROOT, "preview31.png"))   # the SVU (3.17.0), added the same way
    if want("preview38"):
        preview38(os.path.join(ROOT, "preview38.png"))   # Ammo Maker part cartons (3.19.0), added the same way
    if want("preview39"):
        preview39(os.path.join(ROOT, "preview39.png"))   # the real muzzle devices (3.20.0), added the same way
    if want("preview40"):
        preview40(os.path.join(ROOT, "preview40.png"))   # Post-93's SureFire devices (3.20.0), added the same way
    for _n, _f in ((50, preview50), (51, preview51), (52, preview52), (53, preview53)):
        if want("preview%d" % _n):                       # the muzzle parts of 2026-12-01: real cans, the made-up
            _f(os.path.join(ROOT, "preview%d.png" % _n))  # line, the chokes
    if want("preview32"):
        preview32(os.path.join(ROOT, "preview32.png"))   # Post-93's SV-98 and SV-99 (3.17.0), added the same way
    if want("preview42"):
        preview42(os.path.join(ROOT, "preview42.png"))   # Post-93's 9A-91 and VSK-94 (3.23.0), added the same way
    if want("preview43"):
        preview43(os.path.join(ROOT, "preview43.png"))   # Post-93's A-91M 39 and 54 Prototype (3.25.0), the same way
    if want("preview44"):
        preview44(os.path.join(ROOT, "preview44.png"))   # the Tokarev TT-33 and PPSh-41, added the same way
    if want("preview57"):
        preview57(os.path.join(ROOT, "preview57.png"))   # the main mod's Galil ARM and SAR (2026-12-02)
    if want("preview58"):
        preview58(os.path.join(ROOT, "preview58.png"))   # the main mod's PKM and Kiparis (2026-12-02)
    if want("preview61"):
        preview61(os.path.join(ROOT, "preview61.png"))   # the main mod's Sa vz. 26 and vz. 24 (2026-12-08)
    if want("preview62"):
        preview62(os.path.join(ROOT, "preview62.png"))   # the main mod's PM-63 RAK and APS Stechkin (2026-12-08)
    if want("preview59"):
        preview59(os.path.join(ROOT, "preview59.png"))   # Post-93's AN-94 (2026-12-04)
    if want("preview60"):
        preview60(os.path.join(ROOT, "preview60.png"))   # Post-93's ASh-12 and 12.7x55mm (2026-12-06)
    if want("preview63"):
        preview63(os.path.join(ROOT, "preview63.png"))   # Post-93's Mk 14 EBR (2026-12-10)
    if want("preview64"):
        preview64(os.path.join(ROOT, "preview64.png"))   # Post-93's Saiga-12K (2026-12-10)
    if want("preview68"):
        preview68(os.path.join(ROOT, "preview68.png"))   # Post-93's M7, M8, M250 and M250A1 (2026-12-15)
    if want("preview72"):
        preview72(os.path.join(ROOT, "preview72.png"))   # Post-93's AR-57s and Banshee Mk57s (2026-12-20)
    if want("preview74"):
        preview74(os.path.join(ROOT, "preview74.png"))   # the main mod's 10/22s (2026-12-22)
    if want("preview75"):
        preview75(os.path.join(ROOT, "preview75.png"))   # the main mod's SP101s (2026-12-22)
    if want("preview73"):
        preview73(os.path.join(ROOT, "preview73.png"))   # Post-93's P50 and the Five-seveN drum (2026-12-20)
    if want("preview70"):
        preview70(os.path.join(ROOT, "preview70.png"))   # Post-93's F2000 family (2026-12-19)
    if want("preview71"):
        preview71(os.path.join(ROOT, "preview71.png"))   # Post-93's SIG M17 and M18 (2026-12-19)
    if want("preview69"):
        preview69(os.path.join(ROOT, "preview69.png"))   # Post-93's VKS and RSh-12 (2026-12-16)
    if want("preview67"):
        preview67(os.path.join(ROOT, "preview67.png"))   # the cartridge holder and the nylon rest (2026-12-13)
    if want("preview66"):
        preview66(os.path.join(ROOT, "preview66.png"))   # Post-93's Desert Eagle Auto Prototype (2026-12-13)
    if want("preview65"):
        preview65(os.path.join(ROOT, "preview65.png"))   # the cheek pads and risers (2026-12-12)
    if want("preview55"):
        preview55(os.path.join(ROOT, "preview55.png"))   # the main mod's M3 and Makarov PM (2026-12-02)
    if want("preview56"):
        preview56(os.path.join(ROOT, "preview56.png"))   # the main mod's Colt 635 and AC-556 (2026-12-02)
    if want("preview45"):
        preview45(os.path.join(ROOT, "preview45.png"))   # the main mod's Skorpion vz. 82
    if want("preview46"):
        preview46(os.path.join(ROOT, "preview46.png"))   # Post-93's PP-91 Kedr
    if want("preview47"):
        preview47(os.path.join(ROOT, "preview47.png"))   # the main mod's new calibres and special loads (3.25.0)
    if want("preview48"):
        preview48(os.path.join(ROOT, "preview48.png"))   # Post-93's later loads (3.25.0)
    if want("preview49"):
        preview49(os.path.join(ROOT, "preview49.png"))   # Post-93's PP-19 Bizon family
    if want("preview"):
        preview_small(os.path.join(ROOT, "preview.png"))
    if want("posters"):
        poster_main(os.path.join(main_dir, "poster.png"))
        poster_post93(os.path.join(post_dir, "poster.png"))
    if want("icons"):
        mod_icon(os.path.join(main_dir, "icon.png"), os.path.join(MAIN, "item_9x19_Box_HP.png"))
        mod_icon(os.path.join(post_dir, "icon.png"), os.path.join(POST, "item_GunsOfTienPost93_P90TR.png"))
