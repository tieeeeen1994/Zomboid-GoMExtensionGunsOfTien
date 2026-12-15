"""Contact sheets of the VKS: docs/post93_vks_passes.png (side and 3/4 of every pass) and docs/post93_vks_preview.png
(the last pass from every side, both sight / bipod states, with a GoM optic, photo over render).

    python -I scripts/post93/vks_sheet.py
"""
import os

from PIL import Image, ImageDraw

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PASSES = os.path.join(ROOT, "references/vks/passes")
NAMES = [("p0", "pass 0: first build"), ("p1", "1: reference matching (sights, receiver top, lug, magazine floor)"),
         ("p2", "2: trigger and guard (F1 at 8x), bipod hinge to the front"),
         ("p3", "3: handguard as arched sections, slots cut through, barrel inside"),
         ("p4", "4: stock and butt (pad taper, port cover, bosses, safety)"),
         ("p5", "5: bipod, sights, controls (handle's lip, sling loops, guard front)"),
         ("p6", "6: slits (gap_scan.py)"),
         ("p7", "7: cover plates, handle slot cut, screws, pad ribs, magazine panels sunk"),
         ("final", "final (48 samples)")]
GREY = (140, 140, 140, 255)


def tile(path, w, h, flip=False):
    im = Image.open(path).convert("RGBA")
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)       # the review scene is the gun's mirror
    im.thumbnail((w, h), Image.LANCZOS)
    out = Image.new("RGBA", (w, h), GREY)
    out.alpha_composite(im, ((w - im.width) // 2, (h - im.height) // 2))
    return out


def passes():
    w, h = 900, 360
    sheet = Image.new("RGBA", (2 * w, (h + 24) * len(NAMES)), (255, 255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (p, label) in enumerate(NAMES):
        y = i * (h + 24)
        d.text((6, y + 4), label, fill=(0, 0, 0))
        sheet.alpha_composite(tile(os.path.join(PASSES, p, "vks_left.png"), w, h, True), (0, y + 24))
        sheet.alpha_composite(tile(os.path.join(PASSES, p, "vks_q_left.png"), w, h), (w, y + 24))
    sheet.convert("RGB").save(os.path.join(ROOT, "docs/post93_vks_passes.png"))


def preview():
    f = os.path.join(PASSES, "final")
    cells = [("vks_right.png", True, "right side (sights up, bipod folded)"), ("vks_left.png", True, "left side"),
             ("vks_q_left.png", False, "3/4 left"), ("vks_q_right.png", False, "3/4 right"),
             ("vks_fd_deployed_q_left.png", False, "sights folded (_FD), bipod deployed"),
             ("vks_LR4X_Scope_q_right.png", False, "GoM LR4X on the rail (_FD)"),
             ("vks_top.png", False, "top"), ("vks_q_front.png", False, "3/4 front"),
             ("vks_tg_left.png", True, "trigger and guard"), ("vks_st_q_rear_left.png", False, "butt"),
             ("vks_hg_q_left.png", False, "handguard, folded bipod"), ("vks_fd_deployed_hg_q_left.png", False, "deployed bipod")]
    w, h = 900, 380
    cols = 2
    rows = (len(cells) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * w, rows * (h + 24)), (255, 255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (name, flip, label) in enumerate(cells):
        x, y = (i % cols) * w, (i // cols) * (h + 24)
        d.text((x + 6, y + 4), label, fill=(0, 0, 0))
        sheet.alpha_composite(tile(os.path.join(f, name), w, h, flip), (x, y + 24))
    sheet.convert("RGB").save(os.path.join(ROOT, "docs/post93_vks_preview.png"))


passes()
preview()
print("docs/post93_vks_passes.png, docs/post93_vks_preview.png")
