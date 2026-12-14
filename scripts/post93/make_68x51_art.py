#!/usr/bin/env python3
"""Icons and world-model textures for the 6.8x51mm rounds, their boxes and the M250's belt link (GoM Extension: Guns
of Tien - Post-93; names from gen_post93_ammo.py).

Derived from Guns of Marz's 7.62x51mm art (read only) with ../make_art.py's helpers, as its ROUNDS_POST93 / BOXES_POST93
sets are, but run on its own: a full make_art.py run on Windows redraws every released box label in another font.

Rounds: GoM's 762x51_Round mesh and Nato_Round_Base texture (the 6.8x51 has the 7.62x51's case: a stand-in, the real
bullet is narrower). FMJ plain; Hybrid the case's base in stainless steel (SIG's hybrid case: steel base, brass body);
AP a black point (the M61's paint; no real tip colour found); Hunting a white polymer tip (the bonded hunting bullet's).
Boxes: GoM's 7.62x51 rifle box with its calibre prints redrawn as 6.8x51mm, the FAL drawing and "NATO" replaced by
the M7 (GoM's rifle boxes show the rifle. First built with the 5.7x28 boxes' IRON WASP maker, then a maker of its
own, BLACK RAM; user, 2026-12-14: "why are we reusing the wasp logo too?", then "I don't like the box art. can we
just remove the animal text and use the GUN like the other rifle boxes?"), "NATO" by "20 RDS", then
GoM's variant treatment (accent band and label in the load's colour, the drawn bullet's point painted).
Link: the main mod's M13 link and link box art (the model is its mesh) in a tan of its own, the box's "LINK M13"
stencil taken off (the real link's designation was not found).

Usage:  python -I scripts/post93/make_68x51_art.py [--sheet [P]]     (default sheet docs/post93_68x51_art_sheet.png)
"""

import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import make_art as A  # noqa: E402
import make_ammo_art as MA  # noqa: E402  (_rgb)

ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media/textures")
MAIN = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media/textures")
SHEET = os.path.join(ROOT, "docs/post93_68x51_art_sheet.png")
P = "GunsOfTienPost93_68x51_"
GEO, BASE_TEX, BASE_ICON = "762x51_Round", "Nato_Round_Base", "item_762x51_Round_Base.png"
BOX_TEX, BOX_ICON = "762x51_Box", "item_762x51_Box.png"

WHITE_TIP = (236, 236, 228)
STEEL_HEAD = 0.15           # the hybrid case's steel base: the rear 15 % of the round (about 11 of 71.8 mm; a reading
                            # of SIG's photos, not a published size)
# art suffix: (bullet paint, steel case base, box band, box ink, box label)
LOADS = {
    "FMJ": ([], False, (160, 168, 118), (44, 52, 24), "FMJ"),
    "Hybrid": ([], True, (192, 202, 212), (46, 56, 72), "HYBRID"),
    "AP": ([(A.GOM_PAINT_FROM, 1.0, A.BLACK)], False, None, None, "AP"),             # GoM's AP box colours
    "Hunting": ([(0.72, 1.0, WHITE_TIP)], False, (247, 172, 96), (150, 62, 10), "HUNTING"),
}


def steel_base(tex):
    """The case's base (and the head / primer islands) repainted stainless steel, shading kept."""
    tris = A.load_mesh(A.ROUNDS_FBX, GEO)
    grid = A.texel_positions(tris, tex.width, tex.height)
    fractions = A.bullet_fractions(GEO)
    axis = max(range(3), key=lambda k: max(abs(p[k]) for ps, _ in tris for p in ps))
    cells = [(x, y) for y in range(tex.height) for x in range(tex.width) if grid[y][x] is not None]
    point = max(fractions, key=fractions.get)
    sign = 1.0 if grid[point[1]][point[0]] is not None and grid[point[1]][point[0]][axis] > 0 else -1.0
    values = {c: sign * grid[c[1]][c[0]][axis] for c in cells}
    lo, hi = min(values.values()), max(values.values())
    out = tex.copy()
    px = out.load()
    head = [c for c in cells if (values[c] - lo) / (hi - lo) < STEEL_HEAD and px[c][3] > 0]
    ref = A._median([A.lum(px[c]) for c in head])
    for c in head:
        px[c] = A.paint(px[c], A.STEEL, ref)
    # the island gutters round them, so the mip-mapped edge is not brass
    for x, y in list(head):
        for n in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= n[0] < tex.width and 0 <= n[1] < tex.height and grid[n[1]][n[0]] is None and px[n][3] > 0:
                px[n] = A.paint(px[n], A.STEEL, ref)
    return out


def make_round(art):
    paint, steel, _, _, _ = LOADS[art]
    base = Image.open(os.path.join(A.GOM_ROUNDS, BASE_TEX + ".png")).convert("RGBA")
    world = A.paint_round_texture(base, A.bullet_fractions(GEO), paint) if paint else base.copy()
    if steel:
        world = steel_base(world)
    icon = Image.open(os.path.join(A.GOM_TEX, BASE_ICON)).convert("RGBA")
    icon = A.transfer_icon(icon, A.load_mesh(A.ROUNDS_FBX, GEO), A.CAMERAS[BASE_ICON], base, world)
    return icon, world


# GoM's 762x51_Box (64 x 128), read at 10x with a texel grid: what is blanked and redrawn (x0, y0, x1, y1 inclusive)
CAL_LEFT = (0, 3, 9, 106)           # "7.62x51mm" up the main face (the grey rule at x 10-11 stays)
GUN = (12, 2, 30, 106)              # the FAL drawing
NATO = (33, 83, 43, 121)            # "NATO" inside its red frame
CAL_SIDE = (52, 43, 59, 122)        # "7.62x51mm" up the side strip's panel


def blank(img, rect):
    """Fill rect with its background (the median of its brighter half: the print is the darker part); returns the
    print's ink."""
    x0, y0, x1, y1 = rect
    px = img.load()
    cells = sorted((px[x, y] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)), key=A.lum)
    bg = A._median_colour(cells[len(cells) // 2:])
    ink = A._median_colour(cells[:max(1, len(cells) // 10)])
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px[x, y] = tuple(bg) + (255,)
    return ink


def words(img, rect, text, ink):
    x0, y0, x1, y1 = rect
    img.alpha_composite(A.render_text(text, x1 - x0 + 1, y1 - y0 + 1, ink, True), (x0, y0))


def box_template():
    """GoM's 7.62x51 box as a 6.8x51mm box with the M7 where GoM's has the FAL, before the load's colours."""
    img = Image.open(os.path.join(A.GOM_BOXES, BOX_TEX + ".png")).convert("RGBA")
    ink = blank(img, CAL_LEFT)
    words(img, (1, 6, 9, 104), "6.8x51mm", ink)
    blank(img, GUN)
    # the print reads up the texture, so the viewer's up is the texture's left: the gun turned with it, muzzle up
    # the texture as GoM's FAL. box_art/box_m7.png: render_m7.py `m7 fd` (sights folded, stock out), cropped, in
    # GoM's drawing's greys
    gun = Image.open(os.path.join(HERE, "box_art", "box_m7.png")).convert("RGBA").rotate(90, expand=True)
    x0, y0, x1, y1 = GUN
    gun.thumbnail((x1 - x0 - 1, y1 - y0 - 3), Image.LANCZOS)
    img.alpha_composite(gun, (x0 + (x1 - x0 + 1 - gun.width) // 2, y0 + (y1 - y0 + 1 - gun.height) // 2))
    words(img, NATO, "20 RDS", blank(img, NATO))
    words(img, CAL_SIDE, "6.8x51mm", blank(img, CAL_SIDE))
    return img


def make_box(art, template, sch):
    paint, _, band, ink, label = LOADS[art]
    if band is None:
        band, ink = sch["AP"]["band"], sch["AP"]["text"]
    base = Image.open(os.path.join(A.GOM_BOXES, BOX_TEX + ".png")).convert("RGBA")
    tex = template.copy()
    cfg = A.RIFLE_BOXES["762x51"]
    A.paint_bullet_drawing(tex, cfg["bullet"], paint)
    A.recolour_band(tex, band, cfg.get("band_tolerance", 70))
    A.draw_label(tex, A.LABEL_RECT, label, band, ink)
    icon = Image.open(os.path.join(A.GOM_TEX, BOX_ICON)).convert("RGBA")
    icon = A.transfer_icon(icon, A.load_mesh(A.BOX_FBX % "RifleAmmoBox"), A.CAMERAS[BOX_ICON], base, tex)
    return icon, tex


TAN = 36.0                     # hue of the link's and its box's coat


def tan(img, sat, plain=False):
    """The main mod's link art in tan; plain: the yellow stencil taken off first (each stencil texel takes the
    median of the paint round it)."""
    out = img.convert("RGBA").copy()
    px = out.load()
    if plain:
        def stencil(c):
            return c[3] > 0 and c[0] > 150 and c[1] > 130 and c[2] < 0.72 * c[0] and c[0] - c[2] > 60
        marked = {(x, y) for y in range(out.height) for x in range(out.width) if stencil(px[x, y])}
        for x, y in marked:
            near = [px[i, j] for j in range(max(0, y - 4), min(out.height, y + 5))
                    for i in range(max(0, x - 4), min(out.width, x + 5)) if (i, j) not in marked and px[i, j][3] > 0]
            if near:
                px[x, y] = tuple(A._median_colour(near)) + (px[x, y][3],)
    for y in range(out.height):
        for x in range(out.width):
            c = px[x, y]
            if c[3] > 0:
                h, s, v = A.hue_of(c)
                r, g, b = MA._rgb(TAN / 360.0, sat, min(1.0, v * 1.12))[:3]
                px[x, y] = (A.clamp8(r), A.clamp8(g), A.clamp8(b), c[3])
    return out


def save(img, path, rgb=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    (img.convert("RGB") if rgb else img).save(path)
    return path


def build():
    sch = A.schemes()
    template = box_template()
    made = []
    for art in LOADS:
        icon, world = make_round(art)
        save(icon, os.path.join(OUT, "item_%sRound_%s.png" % (P, art)))
        save(world, os.path.join(OUT, "worlditems/GunsOfTienPost93/Rounds/%sRound_%s.png" % (P, art)))
        bicon, btex = make_box(art, template, sch)
        save(bicon, os.path.join(OUT, "item_%sBox_%s.png" % (P, art)))
        save(btex, os.path.join(OUT, "worlditems/GunsOfTienPost93/Boxes/%sBox_%s.png" % (P, art)), rgb=True)
        made.append((art, icon, world, bicon, btex))
    links = []
    for src, name, sat, plain in (("M13_Link", "68x51_Link", 0.30, False), ("LinkBox_M13", "LinkBox_68x51", 0.34, True)):
        tex = tan(Image.open(os.path.join(MAIN, "weapons/GunsOfTien/%s.png" % src)), sat, plain)
        icon = tan(Image.open(os.path.join(MAIN, "item_GunsOfTien_%s.png" % src)), sat, plain)
        save(tex, os.path.join(OUT, "weapons/GunsOfTienPost93/%s.png" % name))
        save(icon, os.path.join(OUT, "item_GunsOfTienPost93_%s.png" % name))
        links.append((icon, tex))
    return made, links


def sheet(made, links, path):
    k = 6
    cells = []
    for _, icon, world, bicon, btex in made:
        cells += [icon.resize((32 * k, 32 * k), Image.NEAREST), world.resize((128 * 3, 128 * 3), Image.NEAREST),
                  bicon.resize((32 * k, 32 * k), Image.NEAREST), btex.convert("RGBA").resize((64 * k, 128 * k), Image.NEAREST)]
    for icon, tex in links:
        cells += [icon.resize((32 * k, 32 * k), Image.NEAREST), tex.resize((tex.width * 3, tex.height * 3), Image.NEAREST)]
    out = Image.new("RGBA", (sum(c.width + 8 for c in cells), max(c.height for c in cells)), (88, 88, 92, 255))
    x = 0
    for c in cells:
        out.alpha_composite(c, (x, 0))
        x += c.width + 8
    save(out, path, rgb=True)


if __name__ == "__main__":
    made, links = build()
    if "--sheet" in sys.argv:
        i = sys.argv.index("--sheet")
        sheet(made, links, sys.argv[i + 1] if len(sys.argv) > i + 1 else SHEET)
    print("written under", os.path.normpath(OUT))
