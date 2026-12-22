# Muzzle devices, suppressors and mounts (parts.py). Real mm, the origin at the rear face on the bore axis.
# Sizes: as in build_muzzle_devices.py's notes (measured there on the same photos); shapes redrawn over the photos
# named at each part (references/muzzle/<folder>).
import muzzle_devices as MD


def hole(r, n=14):
    return circle(0, 0, r, n)


def at(pts, y, x=0.0):
    return [(a + y, b + x) for a, b in pts]


def lens(y0, y1, w, p=.18, n=4):
    """A long slot with pointed-round ends, w wide."""
    L, q = y1 - y0, []
    for i in range(n + 1):
        t = i / n
        q.append((y0 + L * p * t, w / 2 * math.sin(math.pi / 2 * t)))
    top = q + [(y0 + y1 - a, b) for a, b in q[::-1]]
    return top + [(a, -b) for a, b in top[::-1] if b > .01][:]


def pill(y0, y1, w, n=5):
    return slot(y0 + w / 2, 0, y1 - w / 2, 0, w, n)


# ---- Russian ----------------------------------------------------------------------------------------------------
@part("AKM_Slant_Compensator", k=.00064)
def _(n):                                                              # akm_slant/akm_slant_02.jpg
    R0 = 11.0
    b = n.body([(0, 10.8), (.8, 11.8), (3.0, 11.8), (3.8, 11.0), (4.2, 9.9), (6.6, 9.9), (7.2, 11.0), (19, 11), (42.6, 11.0), (44, 9.8)], "phos", 28, rear=7.6)
    n.carve(b, [side([(20, 14), (20.6, 8.6), (22, 5.4), (24.4, 3.4), (28, 2.2), (45, -1.4), (46, 14)], 20, -28), drill(13, 41.2, 8.2), drill(40, 46, 5.0)], "phos")
    n.groove(5.4, 11, 2.0, -.7)
    n.rect(-.5, 2.6, 8, 12, -1.4, view="T")
    n.band(41.4, 43, 11, -.25)


def ak74(n, bore):                                                     # ak74_brake/ak74_brake_00.jpg, _04.jpg, _07.jpg
    b = n.body([(0, 12.6), (1.0, 13.7), (14.6, 13.7), (16, 13.0), (72.6, 13.0), (75.2, 13.0), (76, 12.2), (76, 8.6), (76.4, 8.2), (81, 8.2), (82, 7.2)], "nit", 28, rear=9.0)
    n.carve(b, [drill(20, 71.8, 9.4), punch(rrect(56, 71.8, -9.6, 9.6, 2.4), -20, 20, 90), drill(70, 84, bore)]
            + [punch(at(hole(1.7, 12), y), 6, 16, a) for y, a in ((30, -38), (34, 0), (38, 38))]
            + [punch(rrect(-1, 3.2, -2, 2), 10.5, 16, a) for a in (0, 180)])
    n.groove(16.2, 14, .9, -.5)
    n.band(3.4, 14.2, 13.7, .25, stipple=.6)
    n.groove(75.0, 13, .5, -.3)


@part("AK74_Muzzle_Brake", k=.00064)
def _(n):
    ak74(n, 2.9)


@part("AK74_Muzzle_Brake_762", k=.00064)
def _(n):
    ak74(n, 4.3)


@part("AKS74U_Muzzle_Booster", k=.00064)
def _(n):                                                              # aks74u_booster
    b = n.body([(0, 11.2), (.8, 12.0), (10.6, 12.0), (12.2, 14.0), (51, 14.0), (53.6, 13.3), (56, 11.4), (58.0, 8.8), (59, 8.5), (61, 8.5), (62.4, 8.9), (79, 13.8), (80, 14.0), (80, 12.9)], "nit", 28, rear=8.6)
    n.carve(b, [drill(62.0, 80.2, 6.2, 12.9), drill(54, 63, 3.2)] + [punch(rrect(74.4, 82, -1.5, 1.5), 8, 17, a) for a in (0, 180)])
    n.band(1.2, 10, 12, .4, ribs=(2.2, .5, 90))
    n.groove(14.6, 14, .8, -.5)
    n.groove(49.4, 14, .7, -.4)
    n.rect(20, 32, -1.4, 1.4, -.5, 1.4, view="LR")


@part("PBS4_Suppressor", k=.00064, size=(512, 256))
def _(n):                                                              # pbs4/raw/mf_000.jpg, search 01.jpg
    n.body([(0, 9), (19, 9), (19, 20.6), (20.4, 22), (62, 22), (64, 23.8), (116, 23.8), (117.4, 24.6), (142, 24.6), (143.4, 23.8), (171.6, 23.8), (173.6, 21.8), (174, 14.4), (175, 13.5), (228.6, 13.5), (230, 12.2), (230.4, 5), (243, 5)], "nit", 32, bore=2.9, rear=6)
    n.knurl(21.4, 61, 22, 2.4)
    n.knurl(118.6, 141, 24.6, 2.4)
    for y in (66.6, 114.4, 146, 169.6):
        n.groove(y, 24, .8, -.5)
    n.groove(179, 14, .8, -.5)
    n.mark(["ПБС-4", "№ 0317"], 90, 5)


@part("Bramit_Suppressor", k=.000612, size=(512, 256))
def _(n):                                                              # bramit/raw/c_003.jpg, c_004.jpg
    n.body([(-20, 15.0), (-19, 16.0), (60, 16.0), (62.6, 18.0), (134, 18.0), (138, 17.8), (142, 16.4), (145, 13.6), (146, 10.6)], "blue", 28, bore=4.2, rear=8.2)
    n.knurl(66, 130, 18, 2.4)
    for y in (-14, 56.4):
        n.groove(y, 16, .9, -.5)
    n.groove(64.4, 18, .8, -.5)
    n.groove(132.4, 18, .8, -.5)
    for y in (30, 48):
        n.disc(y, 0, 1.5, -1.4, "TB", mul=.5)
    n.rect(-20, -8, -2.2, 2.2, -1.2, 0, "T", mul=.6)
    n.mark(["БРАМИТ", "1941 г."], 8, 4)


@part("TGPV_Suppressor", size=(512, 256))
def _(n):                                                              # tgpv/search 06.webp, 08.jpg, 14.webp
    n.body([(0, 13.6), (1, 14.5), (13, 14.5), (14, 15.8), (15.4, 17), (27, 17), (29, 20), (247, 20), (250, 17.6)], "ano", 32, bore=4.2, rear=8)
    n.knurl(1.6, 12.6, 14.5, 2.2)
    n.knurl(36, 60, 20, 2.6)
    for y in (33, 63, 243):
        n.groove(y, 20, .9, -.5)
    for s in (1, -1):
        n.disc(21, 0, 2.4, -1, "LR" if s > 0 else "TB", mul=.6)
    n.disc(0, 0, 12.5, -.4, "F")
    n.mark(["ТГП-В", "7,62"], 84, 4.6)


@part("KedrB_Suppressor", size=(256, 256))
def _(n):                                                              # kedrb/raw/gunrf_000.jpg (upside down: the lug at +z)
    n.body([(-61, 15.6), (-60, 16.8), (11, 16.8), (13.4, 15.2), (134, 15.2), (138, 12.6)], "blue", 28, bore=4.8, rear=8.4)
    n.plate([(-58, 14), (-58, 20.6), (-56.4, 22), (-42, 22), (-39, 19), (-37, 14)], 3, .6, "blue")
    n.flutes(18, 96, 15.2, 2.9, -.6)
    for y in (-56, 6):
        n.groove(y, 17, .8, -.5)
    n.groove(15.6, 15.4, .9, -.6)
    n.groove(130, 15.4, .7, -.4)
    n.mark(["ПП-91-01"], 112, 3.4)


@part("9A91_Suppressor", "9A91_Muzzle_Mount_Device", size=(512, 256))
def _(n):                                                              # 9a91/search 03.jpg, 16.jpg
    if n.name == "9A91_Muzzle_Mount_Device":
        n.body([(-2, 14.8), (-1, 15.6), (10.8, 15.6), (12, 14.4), (12, 9.0), (22.6, 9.0), (23.4, 8.2)], "nit", 28, bore=5.0, rear=9.6)
        n.knurl(-.4, 10.4, 15.6, 2.2)
        n.thread(13, 22.4, 9.0)
        return
    L = 307.0
    n.body([(0, 12.2), (.8, 13), (4.6, 15.4), (9, 21), (10, 21.5), (L - 6.4, 21.5), (L - 5.4, 22.1), (L - 1.4, 22.1), (L, 20.6)], "nit", 32, bore=6.4, rear=9.6)
    n.knurl(22, 84, 21.5, 3.0)
    for y in (14, 19, 87, 150, 226, L - 10):
        n.groove(y, 21.5, 1.0, -.5)
    n.disc(0, 0, 13, -.5, "F")
    for a in (45, 225):
        n.disc(16.8 * math.cos(math.radians(a)), 16.8 * math.sin(math.radians(a)), 1.8, -1, "F", mul=.5)
    n.mark(["9x39", "№ 9411"], 118, 5)


@part("ASH12_Muzzle_Brake", "ASH12_Muzzle_Mount_Device", "ASH12_Suppressor", "ASH12_Suppressor_Long", size=(512, 512))
def _(n):                                                              # ash12/search 04.jpg, 08.jpg, 15.png
    if n.name == "ASH12_Muzzle_Brake":
        b = n.body([(-56, 15.8), (-55, 17), (-26.4, 17), (-25, 15.6), (29, 15.6), (31, 17), (78.4, 17), (80, 15.4)], "nit", 32)
        n.carve(b, [drill(34.4, 76, 12), drill(74, 82, 7)] + [punch(rrect(y0, y1, -8.6, 8.6, 2.6), -20, 20, 90) for y0, y1 in ((36, 53.6), (58.6, 74.4))])
        n.knurl(-53, -28.6, 17, 2.4)
        for y in (-22, 26.4, 33):
            n.groove(y, 16, .9, -.5)
        n.mark(["12,7x55"], 0, 4)
    elif n.name == "ASH12_Muzzle_Mount_Device":
        n.body([(-31, 14.8), (-30.2, 15.6), (-.2, 15.6), (.8, 14.6)], "nit", 28, bore=8, depth=6)
        n.thread(-29, -1.6, 15.6, 1.8)
    elif n.name == "ASH12_Suppressor":
        n.body([(-97, 14.4), (-96, 15.2), (-64.8, 15.2), (-64, 14.2), (-62.6, 14.2), (-61.8, 15), (-9, 15), (-4.4, 21.4), (0, 30.4), (1.4, 31.5), (26.4, 31.5), (28, 30), (141, 30), (142.6, 31.5), (166.6, 31.5), (170, 28.4)], "nit", 36, bore=8, rear=9)
        n.knurl(4, 24, 31.5, 3.2)
        n.flutes(145, 164, 31.5, 4.4, -.8)
        for y in (31, 84.5, 138.4):
            n.groove(y, 30, 1.0, -.5)
        n.disc(0, 0, 25, -.5, "F")
        for i in range(10):
            a = 2 * math.pi * i / 10
            n.disc(18.5 * math.cos(a), 18.5 * math.sin(a), 3.4, -1.6, "F", mul=.3)
        n.mark(["АШ-12", "12,7x55"], 60, 7)
    else:
        b = n.body([(-82, 15), (-81, 16), (-50, 16), (-49, 15), (-49, 13.5), (-1, 13.5), (-1, 38.6), (.6, 42), (9.6, 42), (11.4, 44), (374.6, 44), (377, 42.5), (388.6, 42.5), (392, 39)], "nit", 40, bore=8, rear=9)
        n.carve(b, [punch(rrect(-84, -77.6, -2.2, 2.2), 10.6, 22, 60 * i + 30) for i in range(6)], None)
        n.knurl(16, 66, 44, 4.0)
        for y in (13.6, 69, 190, 282, 371):
            n.groove(y, 44, 1.3, -.5)
        n.disc(0, 0, 34, -.5, "F")
        for i in range(12):
            a = 2 * math.pi * i / 12
            n.disc(26 * math.cos(a), 26 * math.sin(a), 4.4, -1.6, "F", mul=.3)
        n.mark(["АШ-12", "12,7x55 мм"], 120, 9)


@part("GROZA_Suppressor", size=(512, 256))
def _(n):                                                              # groza/search 05.jpg, 07.jpg, 01.jpg
    n.body([(-2, 19), (0, 21), (62, 21), (64.4, 19.8), (161, 19.8), (163, 21), (164, 21), (166, 19)], "nit", 32, bore=5.2, rear=8)
    n.knurl(4, 20, 21, 2.8)
    for y in (23, 60, 68, 157):
        n.groove(y, 21, .9, -.5)
    n.disc(0, 0, 13, -.5, "F")
    n.mark(["ОЦ-14-4", "№ 0062"], 42, 4.6)


# ---- Western ----------------------------------------------------------------------------------------------------
@part("MP5_Flash_Hider")
def _(n):                                                              # mp5_flash_hider: HK Parts' photos
    b = n.body([(0, 14), (1, 15), (17.6, 15), (19, 13.8), (19.6, 11.6), (21, 10), (77, 10), (78, 9.2)], "grey", 28)
    n.carve(b, [drill(28, 79, 7.8), drill(-1, 29, 7.8), punch(rrect(5, 13.6, -4.4, 4.4, 1), 9, 17, 90)]
            + [punch(lens(35, 73, 4.6, .3), 4, 14, 45 + 90 * i) for i in range(4)])
    n.knurl(1.4, 17, 15, 1.9)
    n.rect(4.4, 14.2, -5, 5, -.5, 1, "R")
    n.box(6, 13, -4, 4, 1.4, .3, "nit", x0=11.6)
    n.groove(24, 10, .7, -.4)


def clark(n, bore):                                                    # clark_comp/clark_comp_02.png (Clark's own), _05.jpg
    b = n.body([(0, 11), (.8, 12), (37, 12), (38, 11)], "blue", 32)
    n.flats(b, -1, 39, 10.5)
    n.carve(b, [drill(6, 33.6, 7.6), drill(-1, 39, bore)] + [punch(rrect(y, y + 7, -9.4, 9.4, 3.4), 1.5, 15) for y in (10.6, 22.4)])
    n.groove(5, 12, .7, -.4)
    n.disc(5.4, -2, 1.3, -1, "LR", mul=.5)
    n.mark(["CLARK", "CUSTOM"], 24, 2.6, z=-4)


for _nm, _k, _b in (("Clark_Compensator", .00071, 6.0), ("Clark_Compensator_9mm", .00072, 4.9), ("Clark_Compensator_45", .0007, 6.0)):
    part(_nm, k=_k, turned=True)(lambda n, b=_b: clark(n, b))


@part("Cutts_Compensator", k=.00066)
def _(n):                                                              # cutts/cutts_06.jpg
    b = n.body([(0, 12.4), (.7, 13), (12.6, 13), (13.6, 12), (45, 12), (49, 11.6), (52.4, 10.4), (55.2, 8.4), (57.2, 6.6), (58, 5.6)], "blue", 28)
    n.carve(b, [drill(9, 50, 9), drill(-1, 59, 5.6)] + [punch(rrect(y, y + 3.4, -14, 14), 1.6, 16) for y in (16.4, 22, 27.6, 33.2)])
    n.disc(6.4, -2.4, 1.9, -1.6, "LR", mul=.35)
    n.disc(6.4, -2.4, 2.6, -.3, "LR")
    n.groove(13.4, 13, .7, -.4)
    n.mark(["THE CUTTS", "COMPENSATOR"], 30, 2.5, z=-4.4)
    n.mark(["PAT. PEND."], 46, 1.7, z=-1)


def surefire(n, front, L, name):
    b = n.body([(0, 11.4), (.8, 13), (3.4, 13), (4, 12.4), (8.4, 12.4), (9, 11.4), (10.4, 11.4), (11, 12.3), (18, 12.3), (18.6, 11.6)] + front, "nit", 28, rear=7.6)
    n.flats(b, 11.2, 17.8, 11.2)
    n.band(4.2, 8.2, 12.4, -.6, ribs=(2.2, .45, 90))
    for y in (20.6, 23):
        n.groove(y, 11.6, .9, -.8, mul=.7)
    n.mark(name.split("-"), 14.5, 1.9 if len(name) < 9 else 1.3)
    n.mark(["SUREFIRE"], 2, 1.5, "TB")
    return b


@part("SF3P_Flash_Hider")
def _(n):                                                              # sf3p/sf3p_00.jpg, _08.jpg
    b = surefire(n, [(64.6, 11.4), (66, 10.4)], 66, "SF3P-762")
    n.carve(b, [drill(24, 67, 8.6), drill(16, 25, 4.2)] + [punch(rrect(28, 70, -3, 3, 2.6), 0, 20, 60 + 120 * i) for i in range(3)])
    n.groove(48, 11.6, .5, -.3)


@part("SFMB_Muzzle_Brake")
def _(n):                                                              # sfmb/sfmb_02.jpg
    b = surefire(n, [(48, 11.6), (48.4, 11.2), (64.6, 11.2), (66, 10)], 66, "SFMB-762")
    n.carve(b, [drill(24, 62, 8.4), drill(60, 67, 4.4)] + [punch(rrect(y0, y1, -6.2, 6.2, 2.8), -15, 15, 90) for y0, y1 in ((35, 47), (51.4, 61))]
            + [punch(at(hole(1.6, 10), 29), 5, 15, a) for a in (25, 65, 115, 155, 205, 245, 295, 335)])


@part("WarComp_Flash_Hider")
def _(n):                                                              # warcomp/warcomp_02.jpg
    b = surefire(n, [(66.6, 11.5), (68, 10.4)], 68, "WARCOMP-762")
    n.carve(b, [drill(24, 69, 8.6), drill(16, 25, 4.2)] + [punch(rrect(37, 72, -3, 3, 2.6), 0, 20, 60 + 120 * i) for i in range(3)]
            + [punch(at(hole(1.9, 10), y), 5, 15, a) for y, a in ((26.6, -50), (26.6, 0), (26.6, 50), (31, -25), (31, 25), (35.4, -50), (35.4, 0), (35.4, 50))])
    n.groove(50, 11.6, .5, -.3)


@part("Vector_Flash_Hider")
def _(n):                                                              # vector_flash_hider/vector_fh45_00.jpg
    r, L = 11.1, 50.4
    b = n.body([(0, 10.4), (.7, r), (7.6, r), (8.3, 10.4), (8.6, 9.2), (11, 9.2), (11.4, 10.4), (12, r), (L - 1.4, r), (L, 9.9)], "nit", 28, rear=5)
    n.carve(b, [drill(13, L + 1, 6.9)] + [punch(lens(15.4, 46, 5.0, .16), 3, 13, 45 + 90 * i) for i in range(4)])
    n.band(1.2, 7, r, -.35, ribs=(7.4, .3, 90))


@part("M2_Flash_Hider", k=.000607)
def _(n):                                                              # m2hider/raw/ria_000.jpg
    b = n.body([(-3.6, 15), (2, 15.8), (86, 28.6), (90, 29), (94, 29)], "phos", 32, rear=7.6)
    n.carve(b, [drill(0, 95, 7.6, 28.2, 32), drill(-5, 2, 7.6)], "dark")
    n.body([(-10, 18), (-9, 19), (-4, 19), (-3, 18)], "phos", 28, rear=7.6)
    n.plate([(-10, -17), (-3, -17), (-3, -33), (-5, -35), (-98, -35), (-100, -33), (-100, -25), (-86, -25), (-86, -31.4), (-10, -31.4)], 4.6, .8, "phos")
    n.pin(-93, -28.6, 2.2, -6, 6, "steel")
    n.groove(4, 17, .8, -.4)
    n.groove(86, 29, 1.0, -.4)
    n.mark(["HIDER, FLASH, M2"], 56, 3, view="TB")


@part("Lyman_Cutts_Compensator", k=.00064, size=(256, 256))
def _(n):                                                              # cutts_shotgun/raw/ria2_001.jpg, comp_generic 07.jpg
    b = n.body([(0, 15.4), (1, 16.5), (9.4, 16.5), (10.6, 15), (123.6, 15), (126.8, 13.5), (134.6, 13.5), (136, 12), (148.6, 12), (150, 10.8)], "blue", 28)
    cuts = [punch([(y - 1.7, -7.5), (y + 1.7, -7.5), (y + 6.7, 7.5), (y + 3.3, 7.5)], 9, 20, a) for a in (42, -42, 138, -138) for y in [29 + 13 * i for i in range(6)]]
    n.carve(b, [drill(13, 123, 12), drill(-1, 151, 9.3)] + cuts)
    n.knurl(127.4, 134, 13.5, 2)
    n.groove(13, 15, .8, -.5)
    n.groove(142, 12, .6, -.3)
    n.mark(["LYMAN CUTTS COMP."], 66, 3.2, "LR", z=0)


@part("Maxim_Silencer", k=.000634, size=(512, 256))
def _(n):                                                              # maxim15/raw/ria_001.jpg
    n.body([(-31, 15), (-30, 16), (-19, 16), (-18, 15)], "blue", 6, rear=7.9).prof = None
    n.body([(-18.5, 11.8), (-18, 12.5), (26, 12.5), (27, 11.8)], "blue", 28)
    b = n.body([(26.5, 11.2), (27.4, 12), (196, 12), (200, 11), (202.4, 9), (203, 7.6)], "blue", 28, bore=4.2)
    n.shells[-1].V[:, 2] -= 2                                          # Maxim's eccentric tube: the bore near its top
    n.shells[-2].V[:, 2] -= 2
    for q in n.shells[-2:]:
        q.prof = None
    n.band(85, 137, 14, .7, ribs=(4.2, .5, 0))
    for y in (-14, 21, 33, 190):
        n.groove(y, 14, .8, -.5)
    n.mark(["MAXIM SILENCER CO.", "HARTFORD CONN. U.S.A."], 60, 2.6, z=-2)


@part("Salvo12_Suppressor", k=.00062, size=(512, 256))
def _(n):                                                              # salvo12/search 06.jpg, 10.jpg, 05.jpg
    sect = [(-17, 16), (17, 16), (28, 5), (28, -53), (22, -59), (-22, -59), (-28, -53), (-28, 5)]
    N, y0, y1 = 11, 14.0, 310.0
    st = (y1 - y0 - 8) / N

    def ring(y, d):
        return [(x - math.copysign(d, x), y, z - d if z > 0 else z + d) for x, z in sect]
    for i in range(N):
        a = y0 + i * st
        n.rings([ring(a, .9), ring(a + .7, 0), ring(a + st - .7, 0), ring(a + st, .9)], "ano")
    n.rings([ring(y1 - 8, .9), ring(y1 - 7.4, 0), ring(y1 - 2.4, 0), ring(y1, 2.4)], "nit")
    n.body([(0, 12.2), (.8, 13), (13.4, 13), (15, 13)], "nit", 24, rear=9.6)
    n.disc(0, 0, 10, -1, "F", rgb=(16, 16, 17), alpha=1)
    n.disc(0, 0, 11.6, -.6, "F")
    for x, z in ((-20, -8), (20, -8), (-17, -52), (17, -52)):
        n.disc(x, z, 2.6, -1, "F", mul=.5)
    n.disc(0, -36, 13, -.5, "F")
    n.disc(0, -36, 8, .5, "F")
    n.flutes(2, 12, 13, 2.6)
    n.mark(["SALVO 12"], y0 + 2.5 * st, 6, z=-24)


@part("Sparrow22_Suppressor", size=(256, 256))
def _(n):                                                              # sparrow/search 03.jpg, 15.jpg, 04.jpg
    b = n.body([(0, 11.8), (1.4, 13.5), (13, 13.5), (13.3, 13.0), (13.9, 13.0), (14.2, 13.5), (118, 13.5), (118.3, 13.0), (118.9, 13.0), (119.2, 13.5), (127.6, 13.5), (129, 12)], "ano", 28, bore=3.4, rear=6.4)
    n.carve(b, [punch(rrect(-1, 6.4, -2.6, 2.6, 1.2), 12.0, 18, 60 * i) for i in range(6)] + [punch(rrect(124.6, 131, -1.5, 1.5), 11.4, 18, 60 * i) for i in range(6)], None)
    n.mark(["SPARROW 22", ".22 LR"], 62, 3.6)


@part("Deagle_Muzzle_Brake", k=.000636, tol=.12)
def _(n):                                                              # deagle_brake: raw/ria_000.jpg, search 08.jpg (upside down: +z is the underside)
    sect = [(-15.4, 11.8), (-9.5, -9.0), (-5.0, -13.0), (5.0, -13.0), (9.5, -9.0), (15.4, 11.8), (15.4, 28.6), (6.8, 32.5), (-6.8, 32.5), (-15.4, 28.6)]

    def ring(y, d):
        return [(x - math.copysign(min(d, abs(x)), x), y, z + (d if z < 0 else (-d if z > 30 else 0))) for x, z in sect]
    b = n.rings([ring(0, 0), ring(30.4, 0), ring(32, 1.4)], "blue")
    n.carve(b, [drill(-1, 33, 6.6)] + [punch([(a + 1.2, c) for a, c in pill(y - 2.4, y + 2.4, 4.79, 5)] and slot(y, -4.2, y + 1.0, 4.6, 4.6, 5), 4, 24, a) for y in (6, 15, 24) for a in (90, -90)])
    n.disc(0, 0, 8.4, -.6, "F")
    n.mark(["50AE"], 16, 3.6, z=22)


# ---- Post-93 cans ----------------------------------------------------------------------------------------------
@part("Mk9_Suppressor", k=.00072, size=(512, 256))
def _(n):                                                              # mk9/search 01.jpg, 02.jpg
    L, r = 304.8, 25.4
    n.body([(-1.5, 13), (-.5, 15), (.6, 16), (17, 16), (18.4, 16), (19.4, 17.5), (21.6, 17.5), (22.4, 21), (23.4, r - 1), (24.6, r), (L - 12.6, r), (L - 12, r - .7), (L - 11, r - .7), (L - 10.4, r), (L - 2.6, r), (L, r - 2.6)], "grey", 36, bore=7, rear=11.4)
    n.knurl(2, 16.6, 16, 2.4)
    for y in (29, 33):
        n.groove(y, r, .9, -.5)
    n.disc(0, 0, 17, -.5, "F")
    for a in (0, 180):
        n.disc(21 * math.cos(math.radians(a)), 0, 1.7, -1, "F", mul=.4)
    n.mark(["AUTOMATIC WEAPONS CO.", "MODEL Mk 9", "9 mm   A-774"], 150, 5.0, rgb=(60, 60, 62))


@part("SMG9_Muzzle_Mount_Device", k=.00072)
def _(n):                                                              # mount3lug/search 09.jpg, 11.jpg, 15.jpg
    b = n.body([(-1, 12.6), (0, 13.5), (10.8, 13.5), (12, 12.4), (12.6, 11.6), (28.6, 11.6), (30, 10.4)], "nit", 28, bore=5.6, rear=9.6)
    n.flats(b, 1.4, 10, 12.4)
    for k in range(3):
        a = 120.0 * k
        s = n.plate([(16.4, 9.6), (16.4, 13.4), (17.2, 14.2), (24, 14.2), (25.6, 12.6), (25.6, 9.6)], 4.2, .5, "nit")
        s.V = s.V @ ry(a).T
    n.groove(27, 11.6, .6, -.4)
    n.mark(["1/2x28"], 5.6, 1.6, "LR")


@part("P90_Suppressor", size=(256, 256))
def _(n):                                                              # sp90/search 03.jpg, 10.jpg
    L = 172.0
    n.body([(4, 13), (4.8, 13.8), (29.6, 13.8), (31, 16.4), (32.6, 18.4), (34, 19), (L - 9.4, 19), (L - 6, 18.3), (L - 3, 16.6), (L - 1, 14), (L, 11.4)], "ano", 32, bore=4.6, rear=10)
    n.knurl(6, 28.4, 13.8, 2.4)
    n.groove(54, 19, .8, -.6)
    for i in range(6):
        a = math.pi / 3 * i
        n.disc(10.2 * math.cos(a), 10.2 * math.sin(a), 1.9, -1.4, "F", mul=.35)
    n.mark(["GEMTECH", "BOISE, ID", "SP90  5.7mm"], 104, 3.6)
    n.mark(["US PAT.", "5,559,302"], 43, 2.0)


@part("P90_Muzzle_Mount_Device")
def _(n):                                                              # sp90/search 10.jpg (the mount beside the can)
    b = n.body([(.5, 10.4), (1.6, 12.6), (13.6, 12.6), (14.6, 11.6), (18.6, 11.6), (19.6, 12.6), (44, 12.6), (45.5, 11.2)], "nit", 28, bore=6, rear=8)
    n.flutes(2.4, 13, 12.6, 2.6)
    n.groove(16.6, 12, 1.6, -.5)
    for y in (28, 38):
        n.disc(y, 0, 2.2, -1.6, "LRTB", mul=.3)
    n.groove(22.4, 12.6, .7, -.4)


@part("FIVESEVEN_Suppressor", size=(256, 256))
def _(n):                                                              # sfn57/search 05.jpg, 09.jpg
    L = 170.0
    n.body([(3, 13), (3.8, 13.8), (25, 13.8), (26.6, 15), (28.6, 16.5), (L - 5, 16.5), (L - 2, 15.6), (L, 13.2)], "ano", 32, bore=4.2, rear=9.4)
    n.knurl(5, 24, 13.8, 2.4)
    n.groove(33, 16.5, .8, -.5)
    n.groove(L - 9, 16.5, .8, -.5)
    n.disc(0, 0, 10.6, -.4, "F")
    for a in (45, 135, 225, 315):
        n.disc(8 * math.cos(math.radians(a)), 8 * math.sin(math.radians(a)), 1.2, -1, "F", mul=.4)
    n.mark(["GEMTECH", "BOISE, ID", "SFN-57  5.7mm"], 92, 3.4)


def adapter(r0, r1, bore):                                             # thread_protector/search 08.jpg, 14.jpg
    def f(n):
        n.body([(-.6, r0), (0, r0), (0, r1 - .7), (.7, r1), (14.2, r1), (15, r1 - .8)], "nit", 24, bore=bore, depth=8)
        n.knurl(1.2, 13.8, r1, 1.7, .6)
    return f


part("FIVESEVEN_Muzzle_Mount_Device")(adapter(6.2, 7.8, 3.4))
part("UCP_Muzzle_Mount_Device")(adapter(5.6, 7.4, 3.0))


@part("MP7_Suppressor", size=(256, 256))
def _(n):                                                              # rotex/search 08.png, 10.jpg, 02.jpg
    L = 190.0
    n.body([(0, 13.4), (1.6, 15), (20, 15), (22, 14.2), (23, 12.6), (25, 12.6), (25.6, 15.4), (27, 16.6), (29, 17.2), (L - 4.6, 17.2), (L - 1.6, 16.2), (L, 14.2)], "ano", 32, bore=4.2, rear=9.8)
    n.flutes(2, 20, 15, 3.6, -1.0, .45)
    n.plate([(23, 11), (22.4, 17.4), (24, 18.2), (31, 18.2), (36, 16.4), (36, 11)], 4.0, .7, "nit")
    n.groove(39, 17.2, .9, -.5)
    n.groove(L - 9, 17.2, .8, -.5)
    n.disc(0, 0, 11.4, -.7, "F")
    n.disc(0, 0, 6.6, .5, "F")
    n.mark(["B&T  4.6mm x30", "MP7  ROTEX-II"], 100, 3.6)


@part("MP7_Muzzle_Mount_Device")
def _(n):                                                              # rotex/search 07.jpg (the hider beside the can)
    b = n.body([(-2, 8.6), (-1, 9.6), (13.6, 9.6), (14.6, 8.9), (19, 8.9), (20, 9.6), (50, 9.6), (51.5, 8.4)], "nit", 24, bore=4.4, rear=6.6)
    n.flutes(0, 12.6, 9.6, 2.4)
    for a in "LRTB":
        n.rect(26, 45, -1.7, 1.7, -1.6, 1.7, a, mul=.4)
    n.groove(17, 9.4, 1.4, -.4)


@part("SCARH_Suppressor", size=(256, 256))
def _(n):                                                              # socomrc/search 15.webp, 04.jpg
    L, r = 190.0, 19.0
    b = n.body([(-2, 14.4), (-.8, 15.5), (3, 15.8), (4, 18), (5, r), (22, r), (23.4, 18), (24.4, 17.6), (25.4, 18), (26.4, r), (L - 1.2, r), (L, r - 1.2)], "ano", 36, bore=14.4, depth=5, rear=11.6)
    n.carve(b, [punch(rrect(L - 2.6, L + 2, -5, 5, 2.4), 15.4, 24, 60 * i) for i in range(6)] + [punch(rrect(7, 19, -3.2, 3.2, 3), 17.4, 24, 36 * i + 18) for i in range(10) if i != 2], None)
    n.body([(L - 6, 9), (L - 1, 9), (L, 8)], "nit", 24, bore=4.8, depth=5)
    n.plate([(4, 15), (4, 20.4), (6, 21), (15, 21), (18, 19.6), (18, 15)], 5.6, .8, "nit")
    n.mark(["SUREFIRE", "SOCOM762-RC2", "7.62 mm"], L - 34, 3.6)
    n.groove(31, r, .6, -.35)


@part("SCARH_Muzzle_Mount_Device")
def _(n):                                                              # sfmb/sfmb_02.jpg
    b = n.body([(-1, 12), (0, 13), (11.6, 13), (13, 14.5), (18.6, 14.5), (20, 13), (50.4, 13), (52, 11.6)], "nit", 28, bore=5.2, rear=10)
    n.band(13.4, 18.4, 14.5, -.6, ribs=(2.6, .45, 90))
    n.rect(1.4, 10.6, -7, 7, -.5, 0, "LR")
    for y in (22.6, 25.4):
        n.groove(y, 13, .9, -.7, mul=.7)
    for y0, y1 in ((30, 37.6), (40.4, 47.6)):
        n.rect(y0, y1, -5, 5, -2, 2.2, "LR", mul=.25)


@part("68x51_Muzzle_Mount_Device", "SLX68_Suppressor", "SLX68_Suppressor_Short", size=(512, 256), tol=.1)
def _(n):                                                              # slx/search 02.jpg, 06.jpg, 10.jpg; m7/search
    if n.name.startswith("68x51"):
        n.body([(-2, 12.6), (-1.2, 13.4), (6.2, 13.4), (7, 12.6)], "nit", 28, bore=9.6, depth=3)
        n.flutes(-.6, 5.6, 13.4, 2.8, -.8)
        return
    short = n.name.endswith("Short")
    r, c, L = (26.4, 27.0, 157.0) if short else (21.6, 44.0, 175.0)
    q = 22.5 if short else 20.6
    b = n.body([(-4 if short else -5, 11), (-3, 12), (0, q - 2.6), (1.6, q), (c - 6, q), (c - 5.4, q - .8), (c - 4.4, q - .8), (c - 3.8, q), (c, q)], "nit", 32, rear=9)
    n.carve(b, [punch(rrect(4, c - 10, -2.4, 2.4, 1.6), q - 1.3, q + 8, 36 * i) for i in range(10)], None)
    b = n.body([(c - .4, r - 1.2), (c + .8, r), (L - 1.2, r), (L, r - 1.2)], "bronze", 36, bore=r - 5, depth=3.4)
    n.carve(b, [punch(rrect(L - 5, L + 2, -3, 3, 1), r - 1.6, r + 9, 60 * i) for i in range(6)], None)
    n.body([(L - 6, 8.4), (L - .8, 8.4), (L - .2, 7.6)], "bronze", 24, bore=4.6, depth=5)
    for i in range(3):
        a = math.pi / 3 * i
        d = Vector((math.cos(a), 0, math.sin(a)))
        s = n.box(L - 3.4, L - 1.2, -1.4, 1.4, r - 4.6, .2, "bronze")
        s.V = s.V @ ry(math.degrees(a)).T
    n.groove(L - 12, r, .6, -.35)
    if short:                                                          # the heat shield's cut-outs
        for i in range(5):
            for z in (-14, 0, 14):
                n.dec("poly", "LRTB", rrect(c + 14 + i * 20, c + 28 + i * 20, z - 3, z + 3, 3), d=-1.1, mul=.55)
    n.mark(["SIG SAUER", "SLX68  6.8x51"], (c + L) / 2 if not short else L - 20, 3.6 if not short else 2.6, rgb=(70, 52, 34), view="L" if short else "LR")


# ---- the made-up line: one design a kind, at every family's size (muzzle_devices.py) -----------------------------
# (each starts 1.2 behind the muzzle point, over the barrel: flush on it a hairline of light showed)
def tb(n, bore, D, L):                                                 # brake_generic/search 15.jpg, 16.jpg
    r, rb, big = D / 2, bore / 2 + .3, L > 70
    q, c = .92 * r, .24 * L
    b = n.body([(-1.2, r - .8), (-.4, r), (c - 1.2, r), (c - .4, r - .7), (c, q - .9), (c + 1.8, q - .9), (c + 2.4, q), (L - 1.4, q), (L, q - 1.3)], "nit", 28)
    k = 3 if L > 52 else 2
    st = (L * .95 - c - 5) / k
    w = st * .66
    cuts = [punch([(y + .22 * x, x) for y, x in rrect(c + 4.6 + st * i, c + 4.6 + st * i + w, -.62 * r, .62 * r, w * .46)], .1 * r, 2 * r, a) for i in range(k) for a in (90, -90)]
    n.carve(b, [drill(c + 4, L * .95 - 1, .68 * r), drill(-2, L + 1, rb)] + cuts)
    n.knurl(1.4, c - 1.8, r, 1.8)


def tc(n, bore, D, L):                                                 # comp_generic/search 09.png, 02.jpg
    r, rb = D / 2, bore / 2 + .3
    c = .27 * L
    b = n.body([(-1.2, r - .8), (-.4, r), (c, r), (c + 1.6, .94 * r), (L - 1.6, .94 * r), (L, .94 * r - 1.6)], "nit", 28)
    n.flats(b, 1.6, c - 1.4, r * .87)
    k, a0 = 3, c + 3.4
    st = (L * .94 - a0) / k
    w = st * .62
    cuts = [punch(rrect(a0 + st * i, a0 + st * i + w, -.62 * r, .62 * r, w * .46), .1 * r, 2 * r, s * 52) for i in range(k) for s in (1, -1)]
    cuts += [punch(at(hole(min(1.5, .13 * r + .2), 10), a0 + st * i + w / 2), .3 * r, 2 * r, 0) for i in range(k)] if D < 30 else []
    n.carve(b, [drill(a0 - 1, L * .93, .62 * r), drill(-2, L + 1, rb)] + cuts)
    n.groove(c + 1.6, r, .7, -.4)


def tf(n, bore, D, L):                                                 # hider_generic/search 14.jpg, 04.jpg
    r, rb = D / 2, bore / 2 + .3
    q = .95 * r
    a, g = .13 * L, .055 * L
    b = n.body([(-1.2, r - .8), (-.5, r), (a, r), (a + .5, r * .8), (a + g, r * .8), (a + g + .5, q), (a + 2.1 * g, q), (a + 2.1 * g + .5, r * .8), (a + 3.1 * g, r * .8), (a + 3.1 * g + .5, q), (L - 1, q), (L, q - .9)], "nit", 28)
    n.flats(b, -1, a - .2, r * .86)
    s0 = a + 4.6 * g
    n.carve(b, [drill(s0 - 1, L + 1, .7 * r), drill(-2, s0, rb)] + [punch(lens(s0, L * .92, .36 * r, .2), .3 * r, 2 * r, 60 * i + 30) for i in range(6)])


def ts(n, bore, D, L):                                                 # can_generic/search 02.jpg, 14.png, 12.jpg
    r, rb = D / 2, bore / 2 + .3
    c, f = .09 * L, .93 * L
    big = D >= 49
    b = n.body([(-1.2, .74 * r), (-.2, .8 * r), (5, .8 * r), (6, .9 * r), (7.4, r - .4), (8.2, r), (c + 6, r), (c + 6.4, r - .6), (c + 7.4, r - .6), (c + 7.8, r), (f, r), (f + .4, r - .6), (f + 1.4, r - .6), (f + 1.8, r), (L - 1.8, r), (L, r - 1.8)], "ano", 32, bore=rb, rear=rb + 2)
    n.carve(b, [punch(rrect(9.4, c + 4.6, -.17 * r, .17 * r, .15 * r), .93 * r, 2 * r, 45 * i) for i in range(8)] + [punch(rrect(L - 3.4, L + 2, -.12 * r, .12 * r), .8 * r, 2 * r, 60 * i) for i in range(6)], None)
    n.flutes(1.4, 4.8, .8 * r, 2.2)
    if big:                                                            # the machine gun can: a fluted body
        for z in (-.62, 0, .62):
            n.dec("poly", "LRTB", rrect(.36 * L, .86 * L, z * r - 2, z * r + 2, 2), d=-1.1)
        ys = (.2, .32, .9)
    else:                                                              # weld lines of the baffles
        ys = [.42 + .065 * i for i in range(8)]
    for y in ys:
        n.groove(y * L, r, .7 if D > 30 else .6, -.45)
    n.disc(0, 0, .62 * r, -.5, "F")
    n.mark([n.name.split("_")[0].replace("TS", "TS-").replace("-LMG", "-LMG"), {5.9: ".22 / 5.7", 4.9: "4.6x30", 6.0: "5.7x28"}.get(bore, "%.1f mm" % (bore - .3))], .28 * L if not big else .26 * L, min(4.4, .2 * r))


def choke(n, bore, D, L, notches, flared):                             # chokes/search 07.jpg, 10.jpg, 13.jpg
    r, rb = D / 2, bore / 2 + .3
    if flared:
        b = n.body([(0, r - .8), (.8, r), (.34 * L, r), (.37 * L, r - 1), (.6 * L, r - 1), (.7 * L, r - .9), (L - 1, r + .5), (L, r + .6), (L, rb + 2)], "stain", 32)
        n.carve(b, [drill(-1, L + 1, rb), drill(.7 * L, L + .02, rb, rb + 2)])
    else:
        b = n.body([(0, r - .8), (.8, r), (.34 * L, r), (.37 * L, r - 1), (L - .8, r - 1), (L, r - 1.8)], "stain", 32)
        n.carve(b, [drill(-1, L + 1, rb)] + [punch(rrect(L - 2.6, L + 1, -1, 1), rb - 1, 2 * r, 360 / notches * i + 45) for i in range(notches)])
    n.knurl(1.4, .33 * L, r, 1.9)
    n.groove(.44 * L, r, .7, -.5)
    n.mark([{1: "FULL", 4: "IMP CYL", 0: "SPREADER"}[notches], "12 GA"], .68 * L, 3.0 if notches == 1 else 2.4, rgb=(52, 51, 50))


_KINDS = {"brake": tb, "comp": tc, "hider": tf, "can": ts, "choke": choke}
for _d in MD.DEVICES:
    if _d.get("invented"):
        part(_d["node"], k=_d["scale"], size=(512, 256) if _d["shape"][0] == "can" else (256, 256))(lambda n, s=_d["shape"]: _KINDS[s[0]](n, *s[1:]))
for _nm, (_kind, _b, _D, _L, _k, _t) in MD.MESH_SPECS.items():
    part(_nm, k=_k, turned=_nm.endswith("_Turned"), size=(512, 256) if _kind == "can" else (256, 256))(lambda n, s=(_kind, _b, _D, _L): _KINDS[s[0]](n, *s[1:]))
