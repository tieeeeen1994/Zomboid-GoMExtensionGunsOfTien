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
# RifleAmmoBox's faces on the texture: the top is x 0.5-28.7 (calibre, rule, gun), the long side 29-47 (panel and red
# frame), the ends 48-63. The top is 7.88 long by 3.83 wide and takes 126.8 by 28.2 texels, so a texel is 2.19 times
# as wide as it is long there: a gun drawn in square texels comes out that much too deep on the box and in the icon
# (GoM's FAL does; user, 2026-12-14, of ours: "it looks like it's squeezed"). Ours is drawn that much thinner on the
# texture, so it is right on the box and looks stretched only in the flat sheet.
TOP_STRETCH = (126.8 / 7.88) / (28.2 / 3.83)
GUN_LENGTH = 100                    # of the texture's 128 (user: "span its length by 3/4 at least"; GoM's FAL: 99)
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
    # the calibre drawn 1 / TOP_STRETCH as long and pulled out, so it reads true on the box, as the gun
    cal = A.render_text("6.8x51mm", 9, round(99 / TOP_STRETCH), ink, True).resize((9, 99), Image.LANCZOS)
    img.alpha_composite(cal, (1, 6))
    blank(img, GUN)
    # the print reads up the texture, so the viewer's up is the texture's left: the gun turned with it, muzzle up
    # the texture as GoM's FAL. box_art/box_m7.png: render_m7.py `m7 fd` (sights folded, stock out), cropped, in
    # GoM's drawing's greys
    gun = Image.open(os.path.join(HERE, "box_art", "box_m7.png")).convert("RGBA").rotate(90, expand=True)
    gun = gun.resize((round(GUN_LENGTH * gun.width / gun.height / TOP_STRETCH), GUN_LENGTH), Image.LANCZOS)
    x0, y0, x1, y1 = GUN
    img.alpha_composite(gun, (x0 + (x1 - x0 + 1 - gun.width) // 2, y0 + (y1 - y0 + 1 - gun.height) // 2))
    words(img, NATO, "20 RDS", blank(img, NATO))
    words(img, CAL_SIDE, "6.8x51mm", blank(img, CAL_SIDE))
    return img


INK_LUM, INK_GAIN, INK_DARK = 0.72, 1.6, 0.6
TOP_U = 28.7 / 64               # RifleAmmoBox's top face is the texture's x 0.5-28.7, its long side 29-47, its ends 48-63


def top_face(icon, gom_icon, tris, old_tex, new_tex, ss=4):
    """The icon's top face drawn from the new texture outright, in GoM's icon's own shading.

    transfer_icon adds the texture's change to GoM's icon, and GoM's icon draws its FAL darker and crisper than its
    texture does: with another gun over the FAL's place the change there is next to nothing, so the FAL stayed in
    the icon (user, 2026-12-14: "why does it have two guns???"). Here each pixel is the new texture's texels times
    the shade GoM's icon has there over its own texture; where GoM's icon shows its print (or its shade is off the
    face's median, the print drawn a pixel aside), the shade comes from the clean pixels around. GoM's icon also
    draws its print darker than 16-texel averages come out, so the print's share of a pixel counts INK_GAIN times
    and its colour is darkened by INK_DARK (both read against GoM's FAL at 10x; a flat shade and a paper-or-print
    threshold were tried and looked worse)."""
    grid = A.icon_uv_grid(tris, A.CAMERAS[BOX_ICON], icon.width, ss)
    old_px, new_px, src = old_tex.convert("RGB").load(), new_tex.convert("RGB").load(), gom_icon.load()
    tw, th = new_tex.size
    face = new_px[GUN[0] + 1, 1]
    paper_lum = A.lum(face)
    mean = lambda px, cs: [sum(px[c][k] for c in cs) / len(cs) for k in range(3)]
    cells = {}
    for y in range(icon.height):
        for x in range(icon.width):
            uvs = [grid[y * ss + j][x * ss + i] for j in range(ss) for i in range(ss)]
            if src[x, y][3] < 255 or any(uv is None or not 0.0 <= uv[0] < TOP_U for uv in uvs):
                continue
            at = [(min(tw - 1, int(uv[0] * tw)), min(th - 1, max(0, int((1 - uv[1]) * th)))) for uv in uvs]
            ink = [c for c in at if A.lum(new_px[c]) < INK_LUM * paper_lum]
            new = mean(new_px, at)
            if ink:
                paper = mean(new_px, [c for c in at if c not in ink]) if len(ink) < len(at) else face
                share = min(1.0, len(ink) / len(at) * INK_GAIN)
                dark = [v * INK_DARK for v in mean(new_px, ink)]
                new = [paper[k] * (1 - share) + dark[k] * share for k in range(3)]
            printed = any(A.lum(old_px[c]) < 0.8 * paper_lum for c in at)
            cells[x, y] = (mean(old_px, at), new, printed)
    ratios = {p: [src[p][k] / max(1.0, c[0][k]) for k in range(3)] for p, c in cells.items()}
    med = [sorted(r[k] for r in ratios.values())[len(ratios) // 2] for k in range(3)]
    clean = {p: r for p, r in ratios.items()
             if not cells[p][2] and all(0.85 < r[k] / med[k] < 1.2 for k in range(3))}
    out = icon.copy()
    dst = out.load()
    for (x, y), (_, new, _) in cells.items():
        shade = clean.get((x, y))
        if shade is None:
            near = [clean[x + i, y + j] for i in range(-2, 3) for j in range(-2, 3) if (x + i, y + j) in clean]
            shade = [sum(n[k] for n in near) / len(near) for k in range(3)] if near else med
        dst[x, y] = tuple(max(0, min(255, round(new[k] * shade[k]))) for k in range(3)) + (255,)
    return out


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
    tris = A.load_mesh(A.BOX_FBX % "RifleAmmoBox")
    icon = A.transfer_icon(icon, tris, A.CAMERAS[BOX_ICON], base, tex)
    return top_face(icon, Image.open(os.path.join(A.GOM_TEX, BOX_ICON)).convert("RGBA"), tris, base, tex), tex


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
