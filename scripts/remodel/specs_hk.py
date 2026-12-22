"""HK416 / HK417 / HK417S. Photos: references/hk416/imfdb/HK416_14.5_Current.jpg, hk417/imfdb/HK417_16.jpg."""


def hk_furniture(b, s, dz):
    """Receiver extension and pistol grip on the body, the slim-line stock on its node (dz: the HK417 sits higher)."""
    b.rod(-158, 14, 41 + dz, 15.6, "dark", seg=18)
    b.plate([(-156, 18 + dz), (-156, 34 + dz), (-36, 34 + dz), (-36, 22 + dz), (-42, 18 + dz)], 6, 1, "dark")
    for i in range(6):
        b.disc(-146 + i * 20, 22 + dz, 2.6, -1.6, on=["dark"], mul=.3)
    b.turn([(2, 0), (2, 19), (9, 19), (10, 17), (15, 17), (15, 0)], 41 + dz, "steel", seg=18)
    b.area([(1, 20), (9, 20), (9, 64), (1, 64)], .6, "LRTB", ribs=(5, .6, 90), on=["steel"])
    pts = [(42, 6, 0), (45, -8), (38, -23), (21, -46), (8, -76), (2, -102), (-2, -110), (0, -114, 0), (51, -114, 0), (53, -107), (51, -99), (60, -75), (63, -68, 0), (71, -67, 0), (69, -61, 0),
           (68, -52), (74, -42), (86, -36, 0), (86, -8, 0)]
    b.plate(smooth(pts, 3), 15.5, 7, "poly", steps=3)
    b.area(smooth([(49, -20), (66, -34), (62, -52), (54, -72), (45, -98), (10, -98), (15, -74), (28, -46)], 3), -.6, on=["poly"], mul=.9, deep=20)
    b.area(smooth([(49, -23), (64, -35), (60, -52), (52, -72), (43, -96), (12, -96), (17, -74), (30, -46)], 3), .5, on=["poly"], stipple=.8, deep=20)
    b.line([(2, -106), (50, -106)], 1.2, -.8, on=["poly"])
    b.rect(20, 40, -112, -108.5, -.8, 1, on=["poly"], mul=.4)
    if s is None:
        return
    s.clear()
    z = lambda pts: [(p[0], p[1] + dz) + tuple(p[2:]) for p in pts]
    s.plate(z([(-240, 14), (-240, 60), (-76, 60.5), (-71, 56), (-71, 20), (-92, 18), (-99, 12), (-240, 12)]), 19.5, 8, "poly", steps=3)
    s.plate(z([(-240, 20), (-94, 20), (-99, 12), (-106, -4), (-107, -9.5), (-155, -9.5), (-171, -21), (-197, -51), (-216, -62.5), (-250, -62.5), (-250, 20)]), 14, 4, "poly", steps=2)
    s.plate(z(smooth([(-262, -62.5, 0), (-268, -20), (-269, 10), (-267, 40), (-262, 62), (-256, 66), (-246, 68), (-233, 68), (-228, 62, 0), (-230, 0), (-236, -62.5, 0)], 2)), 21, 5, "poly", steps=2)
    s.pins(-242, 60 + dz, 5, 17, 21.6, "steel", 12)
    s.disc(-242, 60 + dz, 2.8, -1.6, mul=.2, on=["steel"])
    zig = [(-266 + (18 if i % 2 else 0) + abs(i - 6) * .5, 46 - i * 8.4 + dz) for i in range(13)]
    s.area(z([(-271, -56), (-271, 52), (-246, 52), (-242, -56)]), -1.2, "LR", mul=.72, on=["poly"], deep=5)
    s.line(zig, 2.6, 1.6, on=["poly"], deep=5)
    s.line(z([(-243, 56), (-239, -58)]), 1.4, -.9)
    s.area([(-20, -60), (20, -60), (20, 62), (-20, 62)], .8, "K", ribs=(5, .55, 90), on=["poly"])
    s.area(z(slot(-222, 8, -190, 8, 5)), -2, mul=.2)
    s.line(z([(-238, 24), (-78, 24)]), 1, -.7)
    for q in ([(-222, 1), (-186, 1), (-176, -10), (-186, -14), (-222, -14)], [(-222, -18), (-190, -18), (-202, -34), (-222, -34)], [(-222, -38), (-206, -38), (-218, -56), (-222, -56)]):
        s.area(z(q), -.7)
    s.line(z([(-182, 1), (-168, 1), (-160, -7)]), 1.4, .6)
    s.box(-122, -108, -13 + dz, -4 + dz, 8, 1.4, "poly")
    s.text("HK", -205, -45 + dz, 7, "L", (92, 93, 95))


def hk_receiver(b, zr, zb, dz, yf, wf, well):
    """zr rail foot, zb bore, yf upper's front face, wf magazine well's front face, well = its lower rim (rear z, front z)."""
    h = zr + 1                                                       # the fire selector's marks are a node of their own, just proud of the receiver
    b.plate([(7, 24), (7, 53 + dz), (16, 56 + dz), (56, 56 + dz), (60, h), (yf + 2, h), (yf + 2, 24)], 17.5, 6, "dark", steps=3)
    b.rail(58, yf + 1, zr, "dark")
    b.plate([(7, 28), (7, 10), (28, 7), (38, 3), (44, -5), (46, -14), (84, -14), (84, -10), (140, -10), (140, 28)], 13.8 if dz else 13.1, 2.4, "dark", steps=1)
    b.line([(8, 28.5), (yf, 28.5)], 1.2, -.9, on=["dark"])
    b.line([(18, 45 + dz), (112, 45 + dz)], 1, .7, on=["dark"])
    # magazine well
    r, f = well
    b.plate([(131, 29), (131, r), (wf + 4, f), (wf + 4, f + 7), (wf, f + 10), (wf, 14), (wf + 8, 21), (yf, 24), (yf, 29)], 17.4, 3, "dark", steps=1)
    b.plate([(130, r - .8), (wf + 5, f - .8), (wf + 5, f + 6), (130, r + 6)], 19, 1.8, "dark")
    for a in (148, 164):
        b.line([(a, 24), (a, r + 8)], 3, .8, on=["dark"], deep=12)
    b.plate([(yf - 14, 14), (yf - 14, 29), (yf + 1, 29), (yf + 1, 16), (yf - 2, 12.5), (yf - 11, 12.5)], 16.6, 1.4, "dark", steps=1)
    b.pins(yf - 6.5, 19, 4.2, 14, 18, "steel")
    b.pins(14, 17, 4.6, 12, 15.4, "steel")
    # guard and trigger
    b.guard([(78, -41), (132, -41)], 3.6, 5.6, "dark")
    b.plate([(72, -10), (72, -40), (77, -43), (88, -43), (88, -39), (84, -35), (82, -26), (84, -14), (92, -9)], 9, 1.6, "dark", steps=1)
    b.plate([(124, -9), (131, -15), (133, -25), (130, -35), (125, -39), (125, -43), (140, -43), (140, -9)], 9, 1.6, "dark", steps=1)
    b.plate(smooth([(93, -6, 0), (104, -6, 0), (99.5, -16), (100, -25), (106, -35, 0), (102.5, -36.5, 0), (95, -26), (93.5, -14)], 3), 3, .9, "steel")
    # controls: selectors, bolt catch, magazine catch, forward assist, case deflector
    b.pins(72, 4, 7, 12, 19.4 if dz else 18.3, "dark", 14)
    b.pair([(62, 0), (68, -2), (74, 3), (70, 9), (60, 8), (48, 8), (47, 4)], 12, 19.4 if dz else 18.3, 1, "steel")
    b.disc(114, 8, 2.6, .5, on=["dark"])
    b.disc(96, -1, 2.6, .5, on=["dark"])
    b.plate([(126, 11), (126, 27), (123.5, 31), (125, 37), (130, 39), (135, 37), (136, 31), (133, 27), (133, 11)], 2.6, 1, "steel", x0=18.6)
    b.pair(rrect(124, 160, 1.5, 7.5, 3), 14, 18.8, 1.2, "dark")
    b.pin(140, 18, 5.6, -13, -21, "steel", 14)
    b.plate([(152, 14), (152, 26), (170, 26), (170, 14)], 2, .8, "dark", x0=-18)
    b.turn([(90, 0), (90, 6), (93, 8.4), (101, 8.4), (103, 6), (120, 6), (124, 0)], 51 + dz, "dark", x=-20, seg=12)
    b.area([(93, 30), (101, 30), (101, 62 + dz), (93, 62 + dz)], .5, "RTB", ribs=(2.4, .5, 90), on=["dark"], deep=12)
    b.plate([(117, 34), (121, 52), (128, 60), (138, 57), (138, 36)], 4.5, 2, "dark", x0=-19.5)
    p0, p1 = 141, wf - 1
    b.cut([(p0, 35 + dz), (p1, 35 + dz), (p1, 52 + dz), (p0, 52 + dz)], -30, -8, ids=[0])
    b.plate([(p0 - 2, 24), (p0 - 2, 32 + dz), (p1 + 2, 32 + dz), (p1 + 2, 24)], 1.4, .6, "dark", x0=-19)
    b.pin(p0 + 4, 33 + dz, 2, -17, -20, "steel", 8)
    b.text("HK", 176, 10, 9, "L", (150, 152, 154), on=["dark"])


def hk_rails(b, zr, zb, dz, yf, ye, side0):
    """The free-floating quad rail from the receiver to ye."""
    b.plate([(yf, 19 + dz), (yf, zr + 1.5), (ye - 3, zr + 1.5), (ye + 1, zr - 5), (ye + 1, 24 + dz), (ye - 4, 17 + dz), (yf + 8, 17 + dz)], 23, 9, "dark", steps=2)
    b.rail(yf + 3, ye - 3, zr, "dark")
    b.rail(yf + 18, ye - 8, 18 + dz, "dark", up=-1)
    zc = 38 + dz * 1.8
    for q in (1, -1):
        b.rail(side0, ye - 9, zc, "dark", side=q, x0=q * 22.6)
    b.pair([(yf + 3, zc - 9), (yf + 6, zc - 11), (yf + 12, zc - 9), (yf + 12, zc + 9), (yf + 6, zc + 11), (yf + 3, zc + 9)], 20, 25.6, 1.4, "steel")
    n = 4
    w = (ye - 12 - (yf + 40)) / n
    for i in range(n):
        a = yf + 44 + i * w
        for z in (zc - 13.4, zc + 13.4):
            b.area(slot(a, z, a + w - 16, z, 4.6), -2.6, on=["dark"], mul=.12, deep=14)
        b.area(slot(a, 0, a + w - 16, 0, 6), -2, "TB", on=["dark"], mul=.2, deep=2)
    b.disc(ye - 20, zc - 13, 6, -2, on=["dark"], mul=.2, deep=14)
    b.disc(ye - 20, zc - 13, 7.2, .5, on=["dark"], deep=14)
    b.disc(ye - 20, zc - 13, 5.4, -2.4, on=["dark"], mul=.2, deep=14)
    b.rect(yf + 24, yf + 44, zc - 17, zc - 5, .8, 1.5, on=["dark"], deep=14)
    b.screw(yf + 34, zc - 11, 3, on=["dark"])


def hk_front(b, zb, ye, end):
    """Gas block, barrel and birdcage."""
    b.plate([(ye, 24), (ye, zb + 18), (ye + 6, zb + 20), (ye + 17, zb + 18), (ye + 19, zb + 8), (ye + 19, zb - 10), (ye + 14, zb - 17), (ye + 4, zb - 19)], 12.5, 4, "dark", steps=1)
    b.pins(ye + 9, zb + 14, 4, 10, 15, "steel")
    b.pins(ye + 10, zb - 11, 2.6, 10, 13.6, "steel")
    m = ye + 66
    b.turn([(ye - 40, 0), (ye - 40, 9), (m - 22, 9), (m - 18, 7.6), (m, 7.6), (m + 1, 9), (end - 56, 9), (end - 55, 7.6), (end - 50, 7.6), (end - 50, 0)], zb, "steel", seg=16)
    b.turn([(end - 54, 0), (end - 54, 9), (end - 48, 9), (end - 47, 7.4), (end - 45, 7.4), (end - 44, 10), (end - 41, 10), (end - 40, 8), (end - 37, 8), (end - 36, 10), (end - 32, 10), (end - 31, 8.8),
            (end - 27, 8.8), (end - 26, 10.4), (end - 1, 10.4), (end, 9.6), (end, 6), (end - 24, 6), (end - 24, 0)], zb, "steel", seg=18)
    for z in (zb - 4.6, zb + 4.6):
        b.area(slot(end - 21, z, end - 5, z, 3.4), -2, "LR", mul=.12, on=["steel"])
    for x in (-4.6, 4.6):
        b.area(slot(end - 21, x, end - 5, x, 3.4), -2, "T", mul=.12, on=["steel"])


def hk_sights(g, zr, rs, ye, zb, s=""):
    """HK's drum rear on the rail from rs, folding front on the gas block. zr: the rail's foot."""
    t = zr + 5.4
    r = g.part("rear_up" + s)
    r.plate([(rs, t - 5), (rs, t + 12), (rs + 6, t + 16), (rs + 30, t + 15), (rs + 33, t + 10), (rs + 34, t - 5)], 12, 1.6, "dark", steps=1)
    r.pins(rs + 16, t + 4, 5, 10, 14.6, "steel", 12)
    r.disc(rs + 16, t + 4, 3, -.9, on=["steel"], mul=.5)
    r.pair([(rs + 4, t + 13), (rs + 2, t + 22), (rs + 8, t + 28), (rs + 13, t + 28), (rs + 18, t + 14)], 8.5, 11.5, .8, "dark")
    r.turn([(t + 13, 0), (t + 13, 9), (t + 15, 10), (t + 26, 10), (t + 29, 8), (t + 29, 0)], 0, "dark", axis="z", at=rs + 21, seg=14)
    r.disc(rs + 21, t + 21, 3.4, -1.6, "LR", on=["dark"], mul=.2)
    r.disc(0, t + 22, 3, -1.6, "FK", on=["dark"], mul=.2, deep=12)
    r.area([(rs + 11, t + 14.5), (rs + 31, t + 14.5), (rs + 31, t + 17), (rs + 11, t + 17)], .5, "LRFK", ribs=(1.8, .5, 0), on=["dark"])
    r = g.part("rear_fd" + s)
    r.plate([(rs, t - 5), (rs, t + 1), (rs + 2, t + 2), (rs + 32, t + 2), (rs + 34, t), (rs + 34, t - 5)], 12, 1, "dark")
    r.pins(rs + 16, t - 4, 4, 10, 14.6, "steel", 12)
    f = g.part("front_up" + s)
    y = ye + 9
    f.plate([(y - 5.5, zb + 16), (y - 5.5, zb + 36), (y - 4, zb + 40), (y - 4.6, zb + 54), (y - 3, zb + 60), (y + 4, zb + 60), (y + 5, zb + 54), (y + 4.4, zb + 40), (y + 6, zb + 34), (y + 6, zb + 16)], 7.5, 1.5, "dark", steps=1)
    f.disc(0, zb + 51, 5, -2, "FK", mul=.2)
    f.line([(0, zb + 46), (0, zb + 51)], 1.6, 1.4, "FK", mul=1.5)
    f.disc(y, zb + 51, 2.6, -1, mul=.4)
    f.line([(y, zb + 42), (y, zb + 26)], 1.4, -.6)
    f = g.part("front_fd" + s)
    f.plate([(y - 5, zb + 14), (y - 5, zb + 21), (y + 2, zb + 23), (y + 44, zb + 23), (y + 47, zb + 21), (y + 47, zb + 14.5), (y + 8, zb + 14)], 7.5, 1.5, "dark", steps=1)


def hk_small(g, n, zb, dz, p0, p1):
    t = g[n + "_BOLT"]
    t.clear()
    t.box(p0 - 6, p1 + 4, 33.5 + dz, 53.5 + dz, 2, 0, "bare", x0=-10.4)
    t.line([(p0 + 14, 43 + dz), (p1, 43 + dz)], 5, -1, "R", mul=.6)
    c = g[n + "_CHARGING_HANDLE"]
    c.clear()
    c.plate([(24, 57 + dz), (24, 65 + dz), (30, 67 + dz), (58, 67 + dz), (58, 55.5 + dz), (30, 55.5 + dz)], 8, 1.4, "dark")
    c.plate([(26, 57 + dz), (26, 65 + dz), (34, 66 + dz), (38, 62 + dz), (37, 57 + dz)], 25, 2.4, "dark", steps=1)
    c.plate([(27, 57 + dz), (27, 65 + dz), (48, 65 + dz), (50, 58 + dz)], 4, 1, "steel", x0=22)
    c.area([(24, 8), (38, 8), (38, 26), (24, 26)], .6, "TB", ribs=(2.6, .5, 0), on=["steel"])


@gun("HK416", size=(1024, 1024), tex="weapons/GunsOfTienPost93/HK416", states="HK416_BODY.*")
def hk416(g):
    b = g.part("main")
    hk_receiver(b, 65, 43, 0, 218, 203, (-43, -36))
    hk_furniture(b, g["HK416_STOCK"], 0)
    hk_rails(b, 65, 43, 0, 218, 447, 250)
    hk_front(b, 43, 447, 619)
    hk_sights(g, 65, 66, 447, 43)
    hk_small(g, "HK416", 43, 0, 141, 202)
    b.text("HK 416", 176, -12, 7, "L", (160, 162, 164), on=["dark"])
    b.text("Cal. 5.56mmx45", 176, -20, 4, "L", (160, 162, 164), on=["dark"])
    for n, *p in (("", "rear_up", "front_up"), ("_RD", "rear_fd", "front_up"), ("_FD", "rear_fd", "front_fd"), ("_RDX", "front_up"), ("_FDX", "front_fd")):
        g.join("HK416_BODY" + n, "main", *p)


@gun("HK417", size=(1024, 1024), tex="weapons/GunsOfTienPost93/HK417", states="HK417S?_BODY.*")
def hk417(g):
    """HK417 and the long HK417S: one receiver, two hand guards and barrels."""
    b = g.part("main")
    hk_receiver(b, 68.5, 45, 2.5, 240, 221, (-46, -36))
    hk_furniture(b, g["HK417_STOCK"], 2.5)
    hk_small(g, "HK417", 45, 2.5, 141, 220)
    b.text("HK 417", 190, -10, 7, "L", (160, 162, 164), on=["dark"])
    b.text("Cal. 7.62mmx51", 190, -18, 4, "L", (160, 162, 164), on=["dark"])
    for w, s, ye, end in (("HK417_BODY", "", 472, 695), ("HK417S_BODY", "_s", 571, 796)):
        f = g.part("front" + s)
        hk_rails(f, 68.5, 45, 2.5, 240, ye, 246)
        hk_front(f, 45, ye, end)
        hk_sights(g, 68.5, 24, ye, 45, s)
        for n, *p in (("", "rear_up", "front_up"), ("_RD", "rear_fd", "front_up"), ("_FD", "rear_fd", "front_fd")):
            g.join(w + n, "main", "front" + s, *(q + s for q in p))
