# Rails, the 9A-91's side mount, cheek pads, butt pads and stocks (parts.py).
# Pads and stocks keep the shapes measured on each gun and photo (build_cheekpads.py, build_universal_pad.py,
# build_buttpads.py, build_aps.py, post93/build_rsh12.py) and are painted new. The leather and nylon pads and the
# round holders are as they were.

def screws(n, spots, side_, x, z=0.0, r=2.3):
    """Socket head screws standing out of a side face at x: spots along y."""
    for y in spots:
        a, b = sorted((x, x + side_ * 1.7))
        n.turn([(a, 0), (a, r), (b - .4 * (side_ > 0), r), (b, r - .4), (b, 0)] if side_ > 0 else [(a, 0), (a, r - .4), (a + .4, r), (b, r), (b, 0)], z, "stain", seg=14, axis="x", at=y)
        n.disc(y, z, r * .5, -1, "L" if side_ > 0 else "R", mul=.3)


def side_rail(n, L, sd):                                               # rails/search 01.jpg, 03.jpg, 11.png
    h = L / 2
    n.rail(-h, h, 0.0, "ano", x0=0.0, h=3.5, side=sd)
    k = int((L + 4.6) // 10)
    a = -h + (L - (k * 10 - 4.8)) / 2 + 7.6                            # the middle of the first gap
    screws(n, (a, a + 10 * (k - 2)), sd, sd * 1.0, 0.0, 2.2)
    n.rect(-h, h, -.3, .3, -.3, 0, "L" if sd > 0 else "R")


def flat_rail(n, L, up):
    h = L / 2
    n.rail(-h, h, 0.0, "ano", up=up, h=9.0)
    k = int((L + 4.6) // 10)
    a = -h + (L - (k * 10 - 4.8)) / 2 + 7.6
    for y in (a, a + 10 * (k - 2)):
        z = (2.8, 4.2) if up > 0 else (-4.2, -2.8)
        n.turn([(z[0], 0), (z[0], 2.2), (z[1], 2.2), (z[1], 0)], 0, "stain", seg=14, axis="z", at=y)
        n.disc(y, 0, 1.2, -1, "T" if up > 0 else "B", mul=.3)


def saddle_rail(n, L, w, drop):                                        # rails/search/uzi_picatinny_top_cover_rail 05.jpg, 15.jpg
    h = L / 2
    flat_rail(n, L, 1)
    n.box(-h, h, -2.2, 0, 10.6, .01, "nit")                            # the plate in strips: the rail hides only the middle one
    n.pair([(-h, -2.2), (h, -2.2), (h, 0), (-h, 0)], 10.6, w, .01, "nit")
    n.pair([(-h, -drop), (h, -drop), (h, 0), (-h, 0)], w - 2, w, .4, "nit")
    for s in (1, -1):
        screws(n, (-h + 6, h - 6), s, s * w, -drop / 2 + .4, 2.1)
    n.line([(-h + 2, -1), (h - 2, -1)], .5, -.35)


for _nm, _fn in {
        "AUG_RAIL_LEFT": lambda n: side_rail(n, 41, 1), "AUG_RAIL_RIGHT": lambda n: side_rail(n, 99, -1),
        "MINIUZI_RAIL_LEFT": lambda n: side_rail(n, 45, 1), "UZI_RAIL_LEFT": lambda n: side_rail(n, 60, 1),
        "TMP_RAIL_LEFT": lambda n: side_rail(n, 42, 1), "TMP_RAIL_RIGHT": lambda n: side_rail(n, 42, -1),
        "TMP_RAIL_UP": lambda n: flat_rail(n, 120, 1), "UZI_RAIL_DOWN": lambda n: flat_rail(n, 90, -1), "MINIUZI_RAIL_DOWN": lambda n: flat_rail(n, 60, -1),
        "UZI_RAIL_UP": lambda n: saddle_rail(n, 100, 23, 5.5), "MINIUZI_RAIL_UP": lambda n: saddle_rail(n, 45, 22, 7.5)}.items():
    part(_nm, size=(256, 256), tol=.12)(_fn)


@part("9A91_AK_Mount", tol=.1)
def _(n):                                                              # the AK side rail mount's look (GoM's AK_Mount), low for the 9A-91
    n.rail(-40, 40, -.4, "ano", h=5.9)
    n.plate([(-30, -2.4), (30, -2.4), (30, 0), (-30, 0)], 10.6, .01, "nit")
    n.plate([(-30, -2.4), (30, -2.4), (30, 0), (-30, 0)], 8.1, .01, "nit", x0=18.7)
    n.plate(rounded([(-30, -52.3), (30, -52.3), (30, -2), (-30, -2)], 2.5), 2.1, .7, "nit",
            holes=[rounded([(-19, -27), (19, -27), (16, -6), (-16, -6)], 3)], x0=24.7)
    n.plate([(-30, -52.3), (30, -52.3), (30, -49.2), (-30, -49.2)], 3.6, .5, "nit", x0=19.6)
    n.plate([(-30, -30.4), (30, -30.4), (30, -27.2), (-30, -27.2)], 3.6, .5, "nit", x0=19.6)
    n.pin(-10, -39.8, 4.3, 26.6, 29.3, "stain", 16)
    n.plate(rounded([(-10, -42.6), (20, -41.6), (24, -40), (24, -38.4), (20, -37.4), (-10, -37)], 1), .9, .4, "steel", x0=28)
    n.disc(-10, -39.8, 1.6, -1, "L", mul=.4)
    for y in (-25, 25):
        n.pin(y, -46, 2.2, 26.6, 28, "stain", 12)
        n.disc(y, -46, 1.1, -1, "L", mul=.35)
    n.line([(-28, -30), (28, -30)], .6, -.4, "L")


def by_colour(n, main="hpoly"):
    """Materials from the old model's pieces: big ones the plastic, knobs, screws, holes."""
    for i, s in enumerate(n.old):
        d = s.hi - s.lo
        n.mats[i] = main if max(d) > 60 else "hpoly"


@part("CHEEKPAD_AUG_AUG", like=("CHEEKPAD_AUG_AUGA3", "CHEEKPAD_AUG_AUGHBAR", "CHEEKPAD_AUG_AUGPARA"), repaint=True, size=(512, 512))
def _(n):                                                              # cheekpad_universal/user_aug_riser_cod.png
    for i, m in {1: "dark", 2: "dark", 3: "ano", 4: "steel", 5: "stain", 6: "stain", 7: "deep", 8: "deep", 9: "ano", 10: "steel", 11: "stain", 12: "stain", 13: "deep", 14: "deep"}.items():
        n.mats[i] = m
    n.line([(-287, 74), (-200, 74), (-186, 66), (-104, 66)], .7, -.35)


@part("CHEEKPAD_HK_G3", like=("CHEEKPAD_HK_MP5A2",), repaint=True)
def _(n):                                                              # cheekpad_risers/.../hk_g3_cheek_riser.../12.jpg, 04.jpg
    for i in (1, 2, 3, 4):
        n.mats[i] = "stain"
    for y, z in ((-264.5, 19.5), (-193.6, 28.4)):
        n.disc(y, z, 3.4, -.5)
        n.line([(y - 1.6, z), (y + 1.6, z)], .6, -.8, on=["stain"])


@part("CHEEKPAD_P90_P90TR", repaint=True)
def _(n):                                                              # cheekpad_risers/search/ps90_p90_cheek_riser_haga 04.webp, 06.webp (upside down)
    for i in (1, 2, 5, 6):
        n.mats[i] = "stain"
    n.mats[3] = n.mats[4] = "deep"
    for y, z in ((-226.7, -42.2), (-154.9, -40)):
        n.disc(y, z, 3.4, -.5)
        n.disc(y, z, 1.1, -1, on=["stain"], mul=.35)
    n.rect(-223, -186.4, -68.6, -49.2, -.45, 6)
    n.line([(-231, -35), (-147, -35)], .7, -.35)


@part("CHEEKPAD_UP1_AK47", like=("CHEEKPAD_UP1_AK74", "CHEEKPAD_UP1_RPD", "CHEEKPAD_UP1_RPK", "CHEEKPAD_UP1_RPK74"), repaint=True)
def _(n):                                                              # cheekpad_up1/search 10.jpg, 07.jpg; cheekpad_strap/.../21.jpg
    for i in (1, 2, 7, 8):
        n.mats[i] = "ano"
    for i in (5, 6, 9, 10, 11, 12, 15, 16, 17, 18):
        n.mats[i] = "stain"
    n.mats[13] = n.mats[14] = "deep"
    n.flatten = (3, 4)
    n.dec("poly", "T", rrect(-200, -100, -6, 6, 2), d=.5, ribs=(4.0, .5, 0))
    for y, z in ((-156.7, -20.5), (-144.4, -18.3), (-130.8, -16), (-152.1, -51.7), (-127.5, -41.2)):
        n.disc(y, z, 1.4, -1, on=["stain"], mul=.4)


@part("CHEEKPAD_UNIVERSAL_AR15", like=tuple("CHEEKPAD_UNIVERSAL_" + q for q in ("AUG", "AUGA3", "AUGHBAR", "AUGPARA", "G3", "M16A1", "M16A2", "M16A2_M203", "MK11", "MP5A2", "SR25")), repaint=True, size=(512, 512))
def _(n):                                                              # cheekpad_universal/user_universal_cheek_pad.png, search 01.jpg
    for i, m in {1: "ano", 2: "ano", 3: "dark", 4: "dark", 5: "shoe", 6: "steel", 7: "stain", 8: "stain", 9: "deep", 10: "deep", 11: "deep", 12: "deep", 13: "dark", 14: "dark", 15: "shoe", 16: "steel", 17: "stain", 18: "stain", 19: "deep", 20: "deep", 21: "deep", 22: "deep"}.items():
        n.mats[i] = m


@part("BUTTPAD_AUG", repaint=True, size=(512, 256))
def _(n):                                                              # buttpads/user_KWUM7.png
    n.mats[0] = "shoe"
    n.dec("poly", "K", rrect(-19, 19, -80, 40, 8), d=.6, ribs=(6, .5, 90))


@part("BUTTPAD_P90", like=("BUTTPAD_PS90",), repaint=True, size=(512, 256))
def _(n):                                                              # buttpads/user_KWUM8.png
    n.mats[0] = "shoe"


@part("APS_STOCK", repaint=True, size=(512, 256))
def _(n):                                                              # aps/search/.../09.jpg, aps/user/stock_on_table.png
    n.mats[:] = ["bakel", "bakel", "dark", "nit"]
    n.line([(-300.4, -14), (-300.4, 86)], 1.0, -.7, on=["bakel"])
    n.dec("line", "TB", [(-290, 0), (-10, 0)], w=.8, d=-.5)            # the two halves' seam
    for y, z in ((-309, 60), (-309, 8), (-222, 26)):
        n.disc(y, z, 3.0, -.3, rgb=(118, 112, 100), alpha=.9)
        n.line([(y - 2.2, z - 1), (y + 2.2, z + 1)], .8, -.8)
    n.disc(-279, 23.3, 5.6, -.8, "L", mul=.45)
    n.rect(-281.6, -276.4, 20.7, 25.9, .8, 0, "L", mul=1.6)


@part("RSH12_STOCK", repaint=True, size=(512, 512))
def _(n):                                                              # rsh12/grids/stock_g_*.png
    n.mats[:] = ["shoe", "ano", "hpoly", "stain", "stain", "dark", "ano", "stain", "ano"]
    n.dec("poly", "K", rrect(-17, 17, -122, -15, 5), d=.7, ribs=(5.5, .5, 90))
    for z in (-108, -84, -60, -36):
        n.disc(-318, z, 2.4, -1.4, "LR", on=["shoe"], mul=.4)
    n.dec("poly", "LR", circle(-249.5, -93, 9), d=.6, ribs=(3.2, .5, 45), on=["dark"])
    n.disc(-283.5, -64, 3.4, -.8, "LR", on=["stain"], mul=.6)
    n.line([(-300, -8), (-130, -8)], .8, -.4, on=["ano"])
