#!/usr/bin/env python3
"""Review sheet for one gun's cheek pad: the reference photos beside render_cheekpads.py's views (Python 3 + Pillow).

    py scripts/cheekpad_review.py RENDER_DIR GUN [OUT.jpg]

Default OUT: docs/cheekpad_<gun>_review.jpg. References: photo 01 (the outline and lacing on a Garand) and the
flat pattern (how the piece wraps), references/mosin_cheekpad/search/.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REF = os.path.join(ROOT, "references/mosin_cheekpad/search")
FONT = ImageFont.truetype(next(p for p in ("C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf")
                               if os.path.exists(p)), 26)


DESIGNS = {"UP1": ["AK47", "AK74", "RPK", "RPK74", "RPD"],
           "CUFF": ["W1894", "M1895", "W1873", "W1873_CARBINE", "MODEL_70", "REMINGTON_700"],
           "SHELL": ["REMINGTON_870", "MOSSBERG_590", "TRENCHGUN", "DOUBLEBARREL", "STEVENS_555", "TOZ34"],
           "NYLON": ["M24", "MINI_14", "AC556", "CAMP_CARBINE", "FAL"],
           "AR": ["M16A1", "M16A2", "M16A2_M203", "AR15", "SR25", "MK11"], "HK": ["MP5A2", "G3"],
           "P90": ["P90TR"], "AUG": ["AUG", "AUGA3", "AUGPARA", "AUGHBAR"]}
SWEEPS = {"CUFF": "references/mosin_cheekpad/search/lace_on_leather_cheek_pad_rifle_stock/sheet.png",
          "SHELL": "references/cheekpad_strap/search/kalashnikov_stock_cheek_pad_buckle_strap/sheet.png",
          "NYLON": "references/mosin_cheekpad/search/mosin_nagant_leather_cheek_riser/sheet.png",
          "AR": "references/cheekpad_risers/search/ar_15_a2_stock_cheek_riser/sheet.png",
          "HK": "references/cheekpad_risers/search/hk_g3_mp5_cheek_piece_stock/sheet.png",
          "P90": "references/cheekpad_risers/search/ps90_p90_cheek_riser_haga/sheet.png",
          "AUG": "references/cheekpad_risers/search/steyr_aug_cheek_rest_tact_wrap/sheet.png"}


def tile(path, w):
    im = Image.open(path).convert("RGBA")
    im = im.resize((w, int(im.height * w / im.width)))
    bg = Image.new("RGB", im.size, (48, 48, 48))
    bg.paste(im, (0, 0), im)
    return bg


def main():
    rd, gun = sys.argv[1], sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(ROOT, "docs", "cheekpad_%s_review.jpg" % gun.lower())
    design = next((d for d, guns in DESIGNS.items() if gun in guns), "LACE_ON")
    if design not in ("LACE_ON", "UP1"):            # the other designs: their sweep's contact sheet as reference
        sw = os.path.join(ROOT, SWEEPS[design])
        refs = [(sw, "Reference sweep (contact sheet)")] * 3
        cells = [refs[0], (os.path.join(rd, gun + "_cheek.png"), gun + ", cheek (left) side"),
                 (os.path.join(rd, gun + "_right.png"), "right side"),
                 (os.path.join(rd, gun + "_q_cheek_below.png"), "3/4 from below"),
                 (os.path.join(rd, gun + "_q_cheek_above.png"), "3/4 from above"),
                 (os.path.join(rd, gun + "_bottom.png"), "from below")]
        return sheet(cells, rd, gun, out)
    up1 = design == "UP1"
    R = os.path.join(ROOT, "references/cheekpad_strap/search/ak_cheek_riser_strap_on_canvas")
    refs = ([(os.path.join(R, "21.jpg"), "Reference: UP-1 on an AKM, left side"),
             (os.path.join(R, "24.jpg"), "Reference: UP-1, 3/4"),
             (os.path.join(R, "09.jpg"), "Reference: UP-1 on a wooden AK stock")] if up1 else
            [(os.path.join(REF, "m1d_garand_leather_cheek_pad/01.jpg"), "Reference: the M1D pad laced on a Garand"),
             (os.path.join(REF, "m1c_cheek_pad_lacing_right_side_stock/04.jpg"), "Reference: laced on a sporter stock"),
             (os.path.join(REF, "m1d_garand_leather_cheek_pad/05.jpg"), "Reference: the flat pattern (one piece)")])
    cells = [
        refs[0],
        (os.path.join(rd, gun + "_cheek.png"), gun + (" + UP-1, left side" if up1 else " + pad, cheek (left) side")),
        refs[1],
        (os.path.join(rd, gun + "_q_cheek_below.png"), "3/4 from below" if up1 else "3/4 from below: the laced gap"),
        refs[2],
        (os.path.join(rd, gun + "_q_cheek_above.png"), "3/4 from above"),
        (os.path.join(rd, gun + "_bottom.png"), "from below: the wing round the belly"),
        (os.path.join(rd, gun + "_right.png"), "right side"),
    ]
    return sheet(cells, rd, gun, out)


def sheet(cells, rd, gun, out):
    W = 900
    tiles = [(tile(p, W), t) for p, t in cells]
    rows = [tiles[i:i + 2] for i in range(0, len(tiles), 2)]
    whole = tile(os.path.join(rd, gun + "_whole_cheek.png"), 2 * W)
    H = sum(max(t.height for t, _ in r) + 40 for r in rows) + whole.height + 40
    sheet = Image.new("RGB", (2 * W, H), (30, 30, 30))
    d = ImageDraw.Draw(sheet)
    y = 0
    for r in rows:
        h = max(t.height for t, _ in r)
        for i, (t, text) in enumerate(r):
            d.text((i * W + 8, y + 6), text, fill=(230, 230, 230), font=FONT)
            sheet.paste(t, (i * W, y + 40))
        y += h + 40
    d.text((8, y + 6), "whole gun, as the game shows it", fill=(230, 230, 230), font=FONT)
    sheet.paste(whole, (0, y + 40))
    sheet.save(out, quality=88)
    print("wrote", out, sheet.size)


main()
