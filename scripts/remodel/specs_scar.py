"""FN SCAR. Photos: references/scar/search fn_scar_l.../17.png (L), fn_scar_h.../22.jpg (H, STD: ours has the longer
upper of the TPRS)."""
SCAR_MATS = {"bronze": ((158, 127, 92), "speck"), "sand": ((150, 128, 101), "pebble")}


def scar_grip(b, h):
    pts = smooth([(-3, 4, 0), (-4, -12), (-12, -30), (-30, -60), (-44, -81), (-41, -86, 0), (-4, -96, 0), (4, -94), (7, -87), (3, -80), (13, -60), (18, -54), (26, -51), (29, -46), (25, -40),
                  (31, -30, 0), (34, 4, 0)], 3)
    b.plate([(y, z - h) for y, z in pts], 15, 6, "sand", steps=3)
    b.area([(y, z - h) for y, z in [(-10, -34), (12, -36), (2, -58), (-8, -80), (-22, -86), (-36, -80)]], .5, check=2.4, deep=16)


def scar_trigger(b, h):
    b.plate(smooth([(51, 4, 0), (61, 4, 0), (57.5, -8), (57.5, -18), (62, -27, 0), (59, -28.5, 0), (53, -19), (52, -8)], 3), 2.8, .8, "dark")


def scar_sights(g, up, rail, y, block, h):
    """The four pieces: rear up / folded on the rail at y, front up / folded on the gas block. rail: the crossbars' top."""
    r = g.part("rear_up")
    r.plate([(y - 22, rail - 5), (y - 22, rail + 5), (y - 16, rail + 9), (y + 4, rail + 7), (y + 18, rail + 3), (y + 20, rail - 5)], 11.5, 1.4, "dark")
    r.pin(y - 8, rail + 6, 9, -15.5, 16, "dark", 10, 1.5)
    r.pin(y + 10, rail + 1, 5, -13.5, 14, "steel", 12)
    r.plate([(y - 13, rail + 4), (y - 13, rail + 21), (y - 11, rail + 24), (y - 11, rail + 37), (y - 2, rail + 37), (y - 2, rail + 24), (y, rail + 21), (y, rail + 4)], 5.4, 1.4, "dark", steps=1)
    r.disc(0, rail + 31, 1.7, -1.5, "FK", mul=.2)
    r.area([(y - 12, rail + 17), (y, rail + 17), (y, rail + 21), (y - 12, rail + 21)], .4, "LRFK", ribs=(1.6, .5, 0))
    r = g.part("rear_fd")
    r.plate([(y - 22, rail - 6), (y - 22, rail + .6), (y - 20, rail + 1.6), (y + 16, rail + 1.6), (y + 20, rail - 6)], 12, .8, "dark")
    r.pin(y - 8, rail - 5, 6.4, -15.5, 16, "dark", 10, 1.5)
    r.pin(y + 10, rail - 5, 4, -13.5, 14, "steel", 12)
    c, z = block, rail - 100
    f = g.part("front_up")
    f.plate([(q[0] + c, q[1] + z) for q in smooth([(-10, 88, 0), (-10, 104), (-6, 114), (-5.5, 124), (-8, 138), (-8, 146, 0), (-4, 144.5), (2, 144.5), (8, 147, 0), (8, 138), (5, 126), (5.5, 114), (9, 104), (9, 88, 0)], 3)],
            7, 1.6, "dark", steps=1)
    f.pins(c, 100 + z, 5, 6, 10.5, "steel")
    f.disc(0, 139 + z, 5, -1.6, "FK", mul=.25)
    f.line([(c, 112 + z), (c, 130 + z)], 3, -.8)
    f = g.part("front_fd")
    f.plate([(q[0] + c, q[1] + z) for q in [(-10, 80), (-10, 95), (-5, 102), (6, 102), (12, 98), (30, 97), (46, 98.5), (48, 97), (46, 84.5), (30, 86), (12, 86), (9, 80)]], 7, 1.6, "dark", steps=1)
    f.pins(c, 93 + z, 5, 6, 10.5, "steel")
    f.line([(c + 14, 91.5 + z), (c + 42, 91.5 + z)], 3, -.8)


def scar_upper(b, y1, z0, top, back, slot0, slot1, side0, bot0, lever):
    """Receiver from the hinge to y1, its foot at z0, the crossbars' top at `top`."""
    t = top - 5
    b.plate([(-42, z0 - 2), (y1 - 3, z0 - 2), (y1, z0 + 2), (y1, t - 2), (-42, t - 2)], 21.5, 1.5, "bronze")
    b.plate([(-40, z0 + 34), (y1, z0 + 34), (y1, t - 6), (y1 - 4, t + .5), (-40, t + .5)], 25.5, 4.5, "bronze", steps=2)
    b.plate([(-40, z0), (y1, z0), (y1, z0 + 23), (-40, z0 + 23)], 25.5, 4, "bronze", steps=2)
    b.rail(-38, y1 - 2, top - 6, "bronze")
    b.line([(-40, t - 5.5), (y1, t - 5.5)], 1.1, -.7)
    s = z0 + 41
    b.area(slot(slot0, s, slot1, s, 7), -2.6, mul=.3)
    b.disc(slot0 + 1, s, 5, -2.6, mul=.3)
    for i in range(3):
        a = slot1 + 13 + i * 32
        if a + 23 < y1:
            b.area(slot(a, s, a + 20, s, 6), -2.6, mul=.25)
    for y, dz in ((-36, 14), (-24, 14), (-11, 18), (56, 18), (119, 18)):
        b.disc(y, z0 + dz, 4.4, -.5, mul=.45)
        b.screw(y, z0 + dz, 3, hexa=True)
    e = [(side0 - 95, z0 + 12), (side0 - 92, z0 + 5), (side0 - 86, z0 + 4), (side0 - 60, z0 + 4.5), (side0 - 47, z0 + 9), (side0 - 44, z0 + 12), (side0 - 47, z0 + 15), (side0 - 60, z0 + 20),
         (side0 - 86, z0 + 20), (side0 - 92, z0 + 19)]
    b.pair(e, 24, 28, 1.2, "dark")
    for i in range(3):
        b.screw(side0 - 86 + i * 12.5, z0 + 12, 3.2, hexa=True, on=["dark"])
    b.rect(92, 158, z0 + 12, z0 + 33, -2.6, 2, "R", mul=.2)
    b.plate([(78, z0 + 10), (88, z0 + 10), (90, z0 + 30), (84, z0 + 32)], 3, 1, "dark", x0=-24.5)
    for q in (1, -1):
        b.rail(side0, y1 - 1, z0 + 13, "dark", side=q, x0=q * 23.6)
    b.plate([(bot0, z0 + 2), (bot0, z0 - 9), (y1 - 6, z0 - 9), (y1 - 1, z0 - 4), (y1 - 1, z0 + 2)], 17, 1.6, "dark")
    b.line([(bot0, z0 - 3), (y1, z0 - 3)], 1, -.6, on=["dark"])
    b.rail(bot0 + 1, y1 - 5, z0 - 7.6, "dark", up=-1)
    # hinge
    b.plate([(back, z0 - 25), (back, t - 3), (-48, t - 3), (-48, z0 - 25)], 23, 1.6, "sand")
    for z in (z0 - 8, z0 + 4):
        b.rect(back, back + 6, z, z + 8, -1.5, 1, mul=.35, deep=8)
    b.plate([(-52, z0 - 27), (-52, t + 2), (-38, t + 2), (-38, z0 - 8), (-41, z0 - 27)], 24.5, 1.4, "dark")
    for a, c in ((z0 + 42, z0 + 55), (z0 + 24, z0 + 37), (z0 + 8, z0 + 19)):
        b.pair([(-53, a), (-51, c), (-45, c), (-43, (a + c) / 2 + 2), (-43, (a + c) / 2 - 2), (-45, a)], 24, 27.6, 1, "black")
    b.text("FN HERSTAL BELGIUM", 26, z0 + 45, 4, "L", (196, 186, 168))


def scar_controls(b, h, z0, half):
    b.pins(27, 21 - h, 7.6, half - 2, half + 2.6, "dark", 16)
    b.pair([(24, 15 - h), (30, 15 - h), (30, 26 - h), (18, 36 - h), (13, 36 - h), (13, 32 - h)], half + .6, half + 3.8, .8, "black")
    for a, z, r in ((48, 7, 3.6), (76, 17, 4), (7, 32, 4.4)):
        b.disc(a, z - h, r + .7, -.5, mul=.5)
        b.disc(a, z - h, r, .5, rgb=(40, 40, 41))
    # magazine catch between its fences, bolt catch
    for a, c in ((23, 28.5), (2, 6.5)):
        b.pair(rrect(82, 104, a - h, c - h, 2), half - 1, half + 3.4, 1, "sand")
    b.pins(87.5, 14 - h, 6.4, half - 2, half + 4.4, "dark", 12)
    b.pair(rrect(87, 122, 11.5 - h, 16 - h, 2), half - 1, half + 1.6, .8, "dark")
    b.pair(rrect(100, 123, 28 - h, 34 - h, 2.6), half - 1, half + 1.6, 1, "sand")
    b.plate([(83, 26 - h), (83, z0 + 4), (80.5, z0 + 7), (81, z0 + 15), (85, z0 + 18), (91, z0 + 18), (95, z0 + 15), (95.5, z0 + 7), (93, z0 + 4), (93, 26 - h)], 2.4, 1, "black", x0=26.6)
    b.area([(80, z0 + 5), (96, z0 + 5), (96, z0 + 18), (80, z0 + 18)], .4, "L", ribs=(2, .5, 90), on=["black"])


def scar_barrel(b, y1, z, end, hide):
    """Gas block ahead of the receiver at y1, barrel to its hider hide..end."""
    b.rod(y1 - 4, y1 + 46, z, 11.5, "steel", seg=18, ch=1.4)
    b.rod(y1 - 4, y1 + 44, z + 21, 7, "steel", seg=14)
    b.turn([(y1 + 30, 0), (y1 + 30, 8.6), (y1 + 41, 8.6), (y1 + 48, 6), (y1 + 48, 0)], z + 21, "dark", seg=10)
    b.plate([(y1 + 2, z), (y1 + 2, z + 21), (y1 + 34, z + 21), (y1 + 40, z)], 6.5, 1.5, "steel")
    b.plate([(y1 + 4, z + 20), (y1 + 4, z + 34), (y1 + 28, z + 34), (y1 + 30, z + 20)], 8.5, 1.4, "dark")
    b.screw(y1 + 22, z + 11, 2.6, hexa=True)
    b.rod(y1 + 40, hide + 4, z, 7.6, "dark", seg=14)
    b.turn([(hide, 0), (hide, 9.2), (hide + 12, 9.2), (hide + 13, 8), (hide + 16, 8), (hide + 17, 10.6), (end, 10.6), (end, 6), (end - 24, 6), (end - 24, 0)], z, "black", seg=18)
    b.cut([(end - 15, z - 3), (end + 2, z - 3), (end + 2, z + 3), (end - 15, z + 3)], ids=[len(b.shells) - 1])
    b.area(slot(hide + 21, z, end - 19, z, 4), -2, "LRTB" if z == 0 else "LR", mul=.2, on=["black"])


def scar_states(g, n, fdx):
    j = [("_UP", "rear_up", "front_up"), ("_RD", "rear_fd", "front_up"), ("_FD", "rear_fd", "front_fd")] + ([("_FDX", "front_fd")] if fdx else [])
    for s, *p in j:
        g.join(n + s, "main", *p)


@gun("SCARL", size=(1024, 1024), states="SCARL_BODY_.*")
def scarl(g):
    g.mats.update(SCAR_MATS)
    b = g.part("main")
    scar_upper(b, 366, 41, 100.3, -57, 90, 232, 259, 187, 88)
    b.plate([(-40, 43), (-40, 14), (-14, 13), (-6, 9), (-1, 2), (0, -5), (36, -5), (40, -1), (92, -1), (92, -27), (158, -17.5), (165, -17), (164, -5), (161, -2), (161, 17), (165, 23), (178, 27), (189, 31), (191, 43)],
            18, 2.4, "sand", steps=1)
    b.plate([(90, -28), (158, -18.5), (166.5, -18), (165, -7), (158, -9), (90, -18)], 19.6, 1.6, "sand")
    b.plate([(22, 0), (24, -31), (90, -31), (95, -27), (95, -20), (91, -23), (86, -27), (47, -27), (43, -23), (43, 0)], 8, 1.4, "sand", steps=1)
    b.disc(172, 33, 4.4, -.6, mul=.5)
    b.disc(172, 33, 3.4, .5, rgb=(44, 44, 45))
    scar_grip(b, 0)
    scar_trigger(b, 0)
    scar_controls(b, 0, 41, 18)
    scar_barrel(b, 366, 53, 588, 536)
    b.text("Mk 16 MOD 0  CAL. 5.56", 26, 47, 3.2, "L", (196, 186, 168))
    scar_sights(g, 0, 100.3, 2, 382, 0)
    scar_states(g, "SCARL_BODY", True)
    t = g["_BOLT"]
    t.clear()
    t.pin(213, 81, 5, 22, 33, "dark")
    t.turn([(31, 0), (31, 5), (33, 7), (42, 7), (43, 6), (43, 3.5), (39, 3.5), (39, 0)], 81, "black", axis="x", at=213)


@gun("SCARH", size=(1024, 1024), states="SCARH_BODY_.*")
def scarh(g):
    g.mats.update(SCAR_MATS)
    b = g.part("main")
    scar_upper(b, 540, 44.5, 103.1, -64, 268, 428, 334, 211, 94)
    b.plate([(-41, 46), (-41, 14), (-14, 13), (-6, 9), (-1, 2), (0, -5), (36, -5), (40, -2), (96, -2), (96, -32), (184, -14.5), (190, -14), (189, -4), (186, 0), (186, 16), (190, 22), (203, 26), (209, 31), (211, 46)],
            21, 2.4, "sand", steps=1)
    b.plate([(95, -33.5), (184, -16), (191.5, -15.5), (190, -5), (183, -5), (95, -22)], 22.6, 1.6, "sand")
    b.plate([(22, 0), (24, -34), (92, -34), (99, -31), (99, -20), (96, -25), (91, -29.5), (48, -29.5), (44, -25), (44, 0)], 8, 1.4, "sand", steps=1)
    b.disc(198, 34, 5, -.6, mul=.5)
    b.disc(198, 34, 4, .5, rgb=(44, 44, 45))
    scar_grip(b, 3)
    scar_trigger(b, 0)
    scar_controls(b, 0, 44.5, 21)
    scar_barrel(b, 540, 55, 756, 700)
    b.text("Mk 17 MOD 0  CAL. 7.62", 26, 50.5, 3.2, "L", (196, 186, 168))
    scar_sights(g, 0, 103.1, 2, 556, 0)
    scar_states(g, "SCARH_BODY", False)
    t = g["_BOLT"]
    t.clear()
    t.pin(420, 85, 5, 24, 35, "dark")
    t.turn([(33, 0), (33, 5), (35, 7), (43, 7), (44, 6), (44, 3.5), (40, 3.5), (40, 0)], 85, "black", axis="x", at=420)


@gun("SCARSTOCK", of="SCARL", model="GunsOfTienPost93.SCAR_STOCK", size=(512, 512))
def scarstock(g):
    """The folding stock both guns share, in the SCAR-L's frame (hinge face at y -57)."""
    g.mats.update(SCAR_MATS)
    b = g["SCAR_STOCK"]
    b.clear()
    b.plate([(-55, 9), (-55, 95), (-61, 96), (-68, 94.5), (-83, 90), (-158, 82), (-192, 74), (-197, 69), (-197, 49), (-180, 20), (-176, 11), (-168, 8)], 19, 7, "sand", steps=3)
    b.plate([(-150, 11), (-150, 66), (-236, 67.5), (-236, 11)], 15, 5, "sand", steps=2)
    b.line([(-55, 43), (-193, 43)], 1.1, -.8)
    b.line([(-193, 43), (-196, 48)], 1.1, -.8)
    b.disc(-180, 51, 4.8, -.7)
    b.disc(-180, 51, 4, .5)
    b.area(rrect(-98, -58, 55, 81, 8), -1.2, mul=.86)
    b.pins(-75, 68, 9.6, 17, 20.6, "dark", 8)
    b.area(circle(-60, 38, 13, 14, 90, 270) + [(-58, 25), (-58, 51)], -1, rgb=(36, 36, 37), check=1.8)
    b.line([(-68, 8), (-65, 22), (-59, 50), (-62, 82), (-57, 86)], 1, -.7)
    for i, n in enumerate("123"):
        b.text(n, -186 - i * 13, 38, 5, "LR", (96, 82, 64))
    b.plate(smooth([(-285, 68, 0), (-229, 67.5, 0), (-222, 20), (-214, 10, 0), (-219, -2), (-247, -60), (-257, -70), (-270, -74, 0), (-285, -74, 0)], 2), 17.5, 5, "sand",
            holes=[rrect(-266, -243, 58, 63.5, 2.6)], steps=2)
    b.line([(-229, 67), (-222, 22)], 1.2, -.8)
    for i in range(8):
        y, z = -219 - i * 3.9, -2 - i * 8.2
        b.plate([(y - 15, z + .5), (y - 14, z + 3), (y + 1.6, z + 5), (y + 3.4, z + 3), (y + 2, z + .6), (y - 13, z - 1.6)], 16.4, 2, "sand")
    b.pair([(-276, 37), (-242, 38), (-238, 12), (-247, 10), (-251, 15), (-272, 15), (-275, 11), (-280, 12), (-279, 28)], 15, 20, 1.6, "sand")
    b.pair([(-271, 35.5), (-248, 35.5), (-250, 16), (-272, 16), (-274, 26)], 18, 21.6, 1.6, "black")
    b.line([(-273, 26), (-249, 26)], 1, .7, on=["black"])
    b.disc(-276, 3, 4.6, -.7, mul=.5)
    b.disc(-276, 3, 3.6, .5, rgb=(60, 60, 60))
    b.plate(smooth([(-298, 62), (-296, 71), (-290, 74.5), (-275, 73), (-269, 68, 0), (-280, 64), (-283, 45), (-283, -71, 0), (-272, -74, 0), (-276, -81, 0), (-290, -82), (-297, -78), (-298.5, -60), (-296, -20), (-295, 20)], 2),
            20.5, 5, "rubber", steps=2)
    b.area([(-21, -78), (21, -78), (21, 70), (-21, 70)], .7, "K", ribs=(4, .5, 90), on=["rubber"])
