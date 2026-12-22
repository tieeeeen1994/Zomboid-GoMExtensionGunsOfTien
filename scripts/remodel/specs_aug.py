"""Steyr AUG family, traced from references/aug/search/steyr_aug_a1_swarovski_scope_left_side/13.jpg (4800 px, right side,
an AUG/USR: its web behind the magazine and its plain muzzle are not the A1's): mm y = 0.1692 px - 350.5, z = 153.7 - 0.1692 py;
A3 M1 and Para from aug_variants."""


def aug_stock(g, col, para=False):
    b = g["_BODY"]
    b.clear()
    if g.name == "AUG":                                              # the sight is painted apart: it hangs over the stock
        b = g.part("main")
        g.join("AUG_BODY", "main", "sight")
    low = [(-331, 28), (44, 28), (52, 24.4), (185, 24.4), (185, 10), (164, 9), (148, 7), (134, 3), (100, 4), (60, 6), (-12, 6), (-26, 5.6), (-44, 4), (-60, 0), (-72, -6), (-79, -13),
           (-82, -21), (-120, -27), (-153, -32), (-170, -34), (-192, -42), (-214, -52), (-233, -66), (-242, -76), (-243, -83), (-238, -90), (-238, -97), (-245, -101), (-306, -102), (-316, -60), (-325, -10)]
    b.plate(low, 21.8, 4, col, steps=2)
    b.plate([(-333, 28), (-333, 46), (-326, 57), (-315, 63), (-302, 65), (28, 64), (35, 67.4), (43, 68), (47, 64), (48, 36), (51, 28), (40, 23), (-324, 23)], 23.5, 9, col, steps=3)
    pad = [(-326, 55), (-334, 46), (-338, 34), (-337, 20), (-328, -20), (-318, -60), (-309, -99), (-304, -103), (-298, -102.4), (-306, -64), (-316, -20), (-325, 24), (-327.6, 40)]
    b.plate(pad, 22.6, 2.4, "rubber", steps=1)
    b.area([(-24, -104), (24, -104), (24, 56), (-24, 56)], .5, "K", ribs=(4, .5, 90), on=["rubber"])
    # ejection port on the right, its cover on the left
    b.rect(-168, -88, 45, 56, -3, 2.5, "R", rgb=(26, 25, 24), on=[col])
    b.line(rrect(-169.4, -86.6, 43.8, 57.2, 3) + [(-169.4, 46)], 1.2, .6, "R", on=[col])
    b.rect(-168, -84, 45, 60.5, .7, 2, "L", on=[col])
    b.line(rrect(-168, -84, 45, 60.5, 2) + [(-168, 47)], .9, -.8, "L", on=[col])
    b.text("STEYR-MANNLICHER AUSTRIA", -243, 11, 3.2, "R", (70, 75, 66), on=[col])
    for y, z in ((-309, 57), (-164, -14), (-284, -91)):
        b.disc(y, z, 4.4, -1.2, mul=.3, on=[col])
        b.screw(y, z, 2.8, hexa=True, on=[col])
    b.disc(-289, 0, 4.6, -.8, "R", rgb=(26, 27, 28), on=[col])
    b.disc(-289, 0, 2.6, .4, "R", rgb=(44, 45, 47), on=[col])
    b.area(slot(-289, 14, -300, -8, 21), -1.6, "L", on=[col])
    b.line(slot(-289, 14, -300, -8, 15) + [(-284, 18)], 2.2, 1.6, "L", rgb=(44, 45, 47), on=[col])
    b.disc(-303, 6, 5.5, 1.2, "L", rgb=(44, 45, 47), on=[col])
    b.pair(rrect(-78, -60, 13, 26, 1), 19, 24.4, .8, "dark")
    b.area(rrect(-77, -61, 14, 25, .6), .6, ribs=(2.2, .5, 0), on=["dark"], deep=20)
    b.pair(rrect(28, 39, 9, 19.5, 1), 17, 24, .8, "dark")
    b.area(rrect(29, 38, 10, 18.6, .6), .6, ribs=(1.8, .5, 90), on=["dark"], deep=18)
    # grip and hand guard in one
    hoop = smooth([(1, 12, 0), (1, -6), (0, -15), (-6, -25), (-15, -36), (-21, -50), (-25, -66), (-27, -82), (-27.4, -95), (-24, -101, 0), (40, -100.6), (53, -97), (64, -87), (110, -24), (121, -10), (134, 1), (150, 7), (168, 11, 0)], 2)
    hole = smooth([(60, 5.4, 0), (90, 5.4), (100, 3), (106, -4), (106, -14), (100, -24), (60, -77), (51, -87), (40, -91), (27, -91), (19, -86), (15.6, -77), (18, -68), (30, -44), (37, -30), (44, -24), (54, -22, 0)], 2)
    b.plate(hoop, 9, 2.4, col, holes=[hole], steps=2)
    b.plate(smooth([(0.6, 14, 0), (0.6, -6), (-.4, -15), (-6.4, -25), (-15.4, -36), (-21.4, -50), (-25.4, -66), (-27.6, -82), (-28, -95), (-26, -101.6, 0), (18, -101.6, 0), (14, -86), (14.6, -76), (18, -68), (30, -44), (37, -30), (43, -24),
                    (52.6, -22.4, 0), (52.6, 14, 0)], 2), 16, 7, col, steps=3)
    b.plate(smooth([(51, 9, 0), (71, 9, 0), (68, 1), (67, -7), (72, -18, 0), (70, -19.4, 0), (51, -19.4, 0)], 3), 4.6, 1, "dark")
    if not para:
        b.plate([(-198, -40), (-193, -42), (-185, -48), (-174, -40), (-160, -31), (-158, -24), (-180, -28)], 7, 1.2, "dark")
        b.area([(-196, -50), (-164, -50), (-164, -36), (-196, -36)], .5, "LRB", ribs=(2.4, .5, 0), on=["dark"], deep=12)
    # receiver with its charging handle slot, trunnion, gas cylinder, collar
    b.plate([(46, 22), (206, 22), (206, 57), (46, 60)], 19, 2.4, "dark", steps=1)
    b.area([(50, 34), (194, 34), (194, 53), (50, 53)], .9, "LR", on=["dark"], mul=1.12, deep=8)
    b.line([(50, 33), (196, 33)], 1.4, -1, on=["dark"], deep=8)
    b.line([(50, 53.6), (196, 53.6)], 1.2, -.9, on=["dark"], deep=8)
    for y in (98, 138):
        b.area(slot(y, 49.6, y + 32, 49.6, 7), -2.4, "LR", on=["dark"], mul=.25, deep=10)
    b.plate([(183, 13), (212, 13), (216, 22), (216, 56), (183, 58)], 15, 2.4, "steel", steps=1)
    b.rod(205, 252, 29, 7, "dark", seg=14)
    b.turn([(248, 0), (248, 4.4), (252, 4.4), (252, 6.4), (257, 6.4), (257, 0)], 29, "bare", seg=12)
    b.pins(190, 11, 5, 5, 16, "dark")
    b.turn([(204, 0), (204, 12), (207, 13), (246, 13), (250, 11), (250, 0)], 43.4, "steel", seg=18)
    b.text("AUG 556", 227, 45, 4, "L", deep=6)
    return b


def aug_barrel(b, end, r=7.7, hider=True):
    top = 382 if end == 455 else end - 62
    if hider:
        b.turn([(245, 0), (245, r), (top, r), (top, 9.6), (top + 8, 9.6), (top + 9, r), (top + 17, r), (top + 18, 9.4), (top + 38, 8.6), (end - 9, 8.4), (end - 8, 9.6),
                (end, 9.6), (end, 5), (end - 6, 5), (end - 6, 0)], 43.4, "dark", seg=16)
        b.area(slot(top + 42, 43.4, end - 12, 43.4, 4), -2, "LRTB", mul=.2)
        b.area(slot(top + 42, 0, end - 12, 0, 4), -2, "TB", mul=.2)
    else:
        b.turn([(245, 0), (245, r + 1.5), (285, r + 1.5), (288, r), (end - 22, r), (end - 21, r + .8), (end, r + .8), (end, 4.8), (end - 6, 4.8), (end - 6, 0)], 43.4, "dark", seg=16)
        b.area([(end - 19, 30), (end - 2, 30), (end - 2, 56), (end - 19, 56)], .5, "LRTB", ribs=(2.6, .5, 0))


def aug_parts(g, col):
    if g.name in ("AUG", "AUGPARA"):
        h = g["_HANDLE"]
        h.clear()
        h.plate([(164, 39), (164, 60), (169, 67), (178, 71), (192, 70), (194, 65), (189, 58), (190, 50), (197, 45), (197, 39)], 4.2, 1.8, col, x0=24.4, steps=1)
        h.box(168, 196, 39, 46, 3, .5, "dark", x0=20)
        h.disc(178, 53, 3, -.8, "L", mul=.4)
        h.line([(168, 63), (190, 63)], 1, -.6, "L")
        f = g["_FOREGRIP"]
        f.clear()
        f.grip([(219, 9, 189.6, 9, 13), (219.6, 5, 187, 6, 14.6), (218.6, -6, 188, -6, 14.6), (218, -18, 190.6, -18, 13.6), (218.4, -34, 191.4, -34, 13.4), (220, -50, 189, -50, 14.2),
                (221.6, -66, 187, -66, 15), (222.4, -80, 186.6, -80, 15.4), (224, -92, 187.6, -92, 15), (224.6, -96, 190, -96, 13.6)], col, 2.3, 18)
        f.rod(198, 214, 15, 7.5, "steel", seg=10)
        f.box(197, 215, 6, 16, 8, 1, "steel")
        f.line([(188, 0), (219, 0)], 1, -.7)
        f.area([(180, -60), (225, -60), (225, -96), (180, -96)], .25, stipple=.5)


def aug_flat_top(b, r):
    b.plate([(-88, 60), (-88, 72), (-76, 80.4), (186, 80.4), (206, 70), (212, 58), (212, 52), (150, 52), (44, 56)], 13.5, 2.2, "dark", steps=1)
    b.line([(-86, 66), (200, 66)], 1.1, -.8, deep=10)
    b.rail(-78, 186, 80, "dark")
    for y in (92, 128):
        b.area(slot(y, 60, y + 26, 60, 6), -1.4, mul=.3, on=["dark"], deep=12)
    b.pin(8, 70, 7, 12, 17, "steel")
    b.screw(8, 70, 5, "L", on=["steel"])
    b.rail(74, 173, 43, "dark", side=-1, x0=-18.4)


@gun("AUG", size=(1024, 1024))
def aug(g):
    b = aug_stock(g, "olive")
    aug_barrel(b, 455)
    main, b = b, g.part("sight")
    b.turn([(-73, 0), (-73, 11.6), (-71, 11.6), (-71, 14.8), (-68, 14.8), (-67, 14), (8, 13.8), (20, 12.4), (126, 12.4), (127, 13.2), (138, 13.2), (138, 10.5), (134, 10.5), (134, 0)],
           114.4, "dark", seg=20)
    b.disc(0, 114.4, 9.6, -.8, "FK", rgb=(70, 86, 104), on=["dark"])
    b.line([(-50, 100), (-50, 129)], 1.2, -.7, deep=6)
    web = smooth([(-6, 108, 0), (0, 102), (18, 96), (31, 87), (41, 74), (45.4, 62), (47, 50, 0), (203, 50, 0), (207, 55, 0), (194, 58), (177, 65), (160, 75), (146, 87), (138.6, 98), (138, 108, 0)], 2)
    b.plate(web, 7.8, 2.4, "dark", steps=1, holes=[smooth([(54, 101.4, 0), (49, 98), (49.6, 91), (56, 79), (61, 67), (64, 64.6, 0), (144, 64.6), (149, 67), (147, 72), (139, 79), (130, 90), (124, 98), (117, 101.4, 0)], 2)])
    b.plate([(47, 54), (47, 63), (50, 65), (176, 65), (190, 60), (203, 54)], 14.5, 3, "dark", steps=1)
    for y in (28, 56):
        b.pair(rrect(y - 4, y + 4, 112, 126, 1.6), 8, 13.4, 1, "dark")
        b.disc(y, 122.6, 1.7, -1, on=["dark"], mul=.3, deep=8)
    b.area(slot(86, 113, 96, 113, 4.6), .8, "LR", on=["dark"], deep=8)
    b.plate([(182, 58), (184, 71), (188, 75), (193, 72), (196, 57)], 4.4, 1.2, "dark", steps=1)
    b.tube([(0, 175, 80), (0, 178, 81), (0, 190, 74), (0, 210, 63), (0, 212, 60), (0, 209, 58.4), (0, 196, 63), (0, 176, 76), (0, 175, 80)], 1.7, "dark", 6)
    b.turn([(91, 0), (91, 6.6), (92, 7.8), (102, 7.8), (102, 0)], 0, "dark", at=73, axis="z", seg=16)
    b.turn([(124, 0), (124, 7.4), (129, 7.4), (130.4, 6), (130.4, 0)], 0, "dark", at=73, axis="z", seg=16)
    b.pins(73, 113, 8, 10, 16.5, "dark", 18)
    b.disc(73, 113, 5.6, -.8, on=["dark"], mul=.7, deep=4)
    b.area([(63, 88), (83, 88), (83, 97), (63, 97)], .5, ribs=(2, .5, 0), on=["dark"])
    b.plate([(124, 124), (126, 129.6), (136, 129.6), (138, 126), (138, 122)], 4, 1, "dark")
    b = main
    b.text("STEYR", -5, 53, 5, "L", (176, 178, 170))
    b.text("MANNLICHER", -8, 46, 5, "L", (176, 178, 170))
    aug_parts(g, "olive")
    t = g["_BOLT"]
    t.clear()
    t.box(-134, -106, 46, 55, .4, 0, "black", x0=-23.6)
    t.line([(-126, 46), (-126, 55)], 1.2, -.6, "R")


@gun("AUGA3", size=(1024, 1024))
def auga3(g):
    b = aug_stock(g, "olive")
    aug_flat_top(b, 0)
    aug_barrel(b, 455)
    b.text("AUG A3", -8, 47, 5, "L", (176, 178, 170))


@gun("AUGHBAR", size=(1024, 1024))
def aughbar(g):
    b = aug_stock(g, "olive")
    aug_flat_top(b, 0)
    aug_barrel(b, 565, 9.4)
    b.text("AUG HBAR", -8, 47, 5, "L", (176, 178, 170))
    b.rod(468, 490, 43.4, 13, "steel")
    b.box(468, 490, 23, 38, 10, 1.4, "steel")
    b.pin(479, 27, 3, -13, 13, "dark")
    for n in ("_BIPOD_DEPLOYED", "_BIPOD_FOLDED"):
        g[n].mat("dark")
        g[n].mat("steel", (0, 1))


@gun("AUGPARA", size=(1024, 1024))
def augpara(g):
    g.mats["tan"] = ((152, 140, 108), "pebble")                       # sand, as the user wants the Para
    b = aug_stock(g, "tan", True)
    aug_flat_top(b, 0)
    aug_barrel(b, 330, hider=False)
    b.text("AUG 9mm", -8, 47, 5, "L", (60, 58, 52))
    b.plate([(-166, -22), (-88, -18), (-92, -31), (-100, -33), (-102, -76), (-96, -80), (-140, -82), (-142, -33), (-160, -32)], 15.5, 2, "poly", steps=1)
    b.plate([(-144, -30), (-196, -48), (-192, -52), (-150, -80), (-144, -88), (-138, -82), (-138, -30)], 7.5, 1.2, "poly", holes=[[(-150, -40), (-176, -48), (-150, -66)]])
    b.line([(-140, -76), (-102, -76)], 1.2, -.7)
    b.line([(-140, -36), (-102, -36)], 1.2, -.7)
    aug_parts(g, "tan")


def aug_mag(g, n):
    """The clear waffle magazine: rear and front edges traced, n rows of pads; the 42 is the same one carried on."""
    g.mats["clear"] = ((132, 104, 78), "plain")
    b = next(iter(g.nodes.values()))
    b.clear()
    rear = [(-146, -4), (-151, -31), (-150, -48), (-145.4, -70), (-138.6, -92), (-130, -117), (-124.6, -131)]
    front = [(-84, 4), (-87, -20), (-83.6, -44), (-77, -69), (-70, -93), (-63, -112), (-60, -120)]
    if n > 6:
        rear += [(-116, -150), (-104, -174), (-97, -186)]
        front += [(-53, -137), (-42, -158), (-36, -169)]
    b.plate(rear + front[::-1], 12.4, 2.6, "clear", steps=1)
    v = np.append(0, np.cumsum(np.hypot(*np.diff(np.array(rear), axis=0).T)))
    v = v / v[-1]

    def P(u, t):
        a, c = ([np.interp(t, v, [q[i] for q in e]) for i in (0, 1)] for e in (rear, front))
        return a[0] * (1 - u) + c[0] * u, a[1] * (1 - u) + c[1] * u
    t0, t1 = (v[1] + v[2]) / 2, 1 - 5 / 130 * 6 / n
    ts = np.linspace(t0, t1, 14)
    for u in (.12, .37, .62, .87):                                   # the ribs down its length, cartridges dark behind them
        b.line([P(u, t) for t in ts], 2, .5, on=["clear"], mul=1.06)
    for u in (.245, .495, .745):
        b.line([P(u, t) for t in ts], 8, -.25, on=["clear"], mul=.9)
    for i in range(n):
        t = t0 + (t1 - t0) * (i + .35) / (n - .3)
        for u in (.0, .245, .495, .745, 1.0):
            w = .075 if 0 < u < 1 else .04
            (y0, z0), (y1, z1) = P(max(u - w, .02), t), P(min(u + w, .98), t)
            b.area(slot(y0, z0, y1, z1, 8.4), .9, on=["clear"], mul=1.12)
    (ry, rz), (fy, fz) = rear[-1], front[-1]
    d = np.array([fy - ry, fz - rz]) / np.hypot(fy - ry, fz - rz)
    q = np.array([d[1], -d[0]])                                      # out of the bottom
    c = lambda a, h: tuple((np.array([ry, rz]) + d * a + q * h))
    L = float(np.hypot(fy - ry, fz - rz))
    b.plate([c(-3, -2), c(-4, 3), c(-1, 9.4), c(L + 1, 9.4), c(L + 5, 5), c(L + 5, -4), c(L + 2, -5)], 14, 2.6, "dark", steps=1)
    b.area([c(3, 2), c(L, 2), c(L, 7), c(3, 7)], -.7, on=["dark"], mul=.8)


@gun("AUGMAG30", of="AUG", model="GunsOfTien.556x45Magazine30_AUG", size=(512, 512))
def augmag30(g):
    aug_mag(g, 6)


@gun("AUGMAG42", of="AUG", model="GunsOfTien.556x45Magazine42_AUG", size=(512, 512))
def augmag42(g):
    aug_mag(g, 9)
