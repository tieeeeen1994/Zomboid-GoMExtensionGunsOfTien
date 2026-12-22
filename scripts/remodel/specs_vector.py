"""KRISS Vector family. Photos: references/vector/search/..._fde_side_view/14.jpg (SDP, left) and 06.jpg (SMG, right),
crb_enhanced_left.png."""
VEC = {"VECTOR45": (126, 106, 78), "VECTOR9": (178, 160, 120), "VECTORCRB": (124, 104, 76), "VECTORSDP": (176, 158, 119)}


def vec_body(b, rear, rail0, rail1):
    """Upper from y rear, grip, guard loops, the action's housing; every Vector has these."""
    b.plate([(rear, 2), (rear, 26), (rear + 8, 34), (322, 34), (328, 28), (328, -2), (240, -2), (232, 0)], 21.5, 6, "shell", steps=2)
    b.box(rail0, rail1 + 1, 31, 35, 11.5, 1.2, "dark")
    b.rail(rail0 + 1, rail1, 33.5, "dark")
    b.line([(rear + 2, 27), (326, 27)], .9, -.6, on=["shell"])
    # grip and the frame round its front
    b.plate(smooth([(-4, 6, 0), (6, 2), (14, -7), (14, -20), (6, -36), (-5, -60), (-13, -88), (-12, -95, 0), (2, -100, 0), (29, -103, 0), (32, -94), (46, -58), (56, -36), (60, -27), (59, -16), (63, 6, 0)], 3),
            15.5, 6.5, "shell", steps=3)
    b.area(smooth([(10, -38), (36, -32), (14, -92), (-8, -88), (-4, -64)], 3), .6, on=["shell"], stipple=.8, deep=20)
    b.line(smooth([(10, -38), (36, -32), (14, -92), (-8, -88), (-4, -64), (10, -38)], 3, False), 1, -.7, on=["shell"], deep=20)
    b.area([(44, -34), (62, -34), (34, -100), (18, -96)], .6, on=["shell"], ribs=(5, .5, 90), deep=20)
    b.guard([(52, -26), (60, -32), (76, -38), (114, -38.6)], 4, 7, "shell", 1)
    b.plate([(-6, -92), (-8, -98), (30, -112), (56, -121), (78, -127), (100, -127), (100, -108), (84, -97), (56, -111), (30, -101), (28, -92)], 9.5, 2, "shell", steps=1)
    b.rect(0, 14, -103, -97, -.8, 1, on=["shell"], mul=.3)
    b.plate(smooth([(76, 4, 0), (90, 4, 0), (86, -8), (87, -18), (92, -26, 0), (88, -27, 0), (80, -16), (77, -6)], 3), 3.2, .9, "black")
    # housing of the action
    h = [(108, 2), (113, -7), (111, -24), (106, -38), (90, -88), (82, -98), (70, -108), (66, -118), (80, -127), (146, -127), (150, -122), (197, -122), (201, -118), (205, -102), (213, -74), (223, -51),
         (232, -42), (246, -36), (246, 2)]
    b.plate(h, 24, 5, "shell", steps=2)
    b.line(smooth([(98, -124), (100, -100), (112, -58), (122, -26), (132, -10), (148, -3), (184, -2)], 4, False), 1.3, -.9, on=["shell"], deep=14)
    b.area([(214, -48), (226, -48), (206, -122), (192, -122)], .8, on=["shell"], ribs=(5, .5, 90), deep=14)
    b.area([(218, -46), (229, -48), (223, -66), (212, -66)], 0, on=["shell"], rgb=(38, 38, 40), deep=14)
    b.area(slot(107, -104, 118, -75, 7), -2.4, on=["shell"], rgb=(20, 20, 21))
    q = slot(168, -100, 190, -46, 17)
    b.line(q + [q[0]], 1, -.7, on=["shell"])
    for q in ([(132, -36), (164, -36), (148, -62)], [(139, -40), (157, -40), (148, -55)]):
        b.line(q + [q[0]], 1.3, -.8, on=["shell"])
    for y, z in ((120, 14), (260, 17), (77, -115), (139, -115)):
        b.disc(y, z, 7.4, -.9, on=["shell"], mul=.7)
        b.screw(y, z, 4.4, hexa=True, on=["shell"])
    for y, z in ((225, 26), (188, 13), (173, -52), (155, -103), (308, -16)):
        b.disc(y, z, 4.4, -.5, on=["shell"], mul=.55)
        b.screw(y, z, 2.8, hexa=True, on=["shell"])
    # front block over its rail, gills
    b.plate([(238, 2), (238, -30), (242, -33.5), (326, -33.5), (328, -30), (328, 2)], 21.8, 3, "shell", steps=1)
    b.box(243, 325, -36, -31, 11.5, 1, "dark")
    b.rail(244, 324, -33.5, "dark", up=-1)
    b.area([(168, -5), (240, -5), (240, -22), (168, -22)], .8, on=["shell"], ribs=(5, .5, 90))
    b.line([(326, -.5), (242, -.5)], 1, -.8, on=["shell"])
    b.area([(-20, 4), (20, 4), (20, 28), (-20, 28)], -.8, "F", on=["shell"], deep=6)
    # left: charging slot, bolt release; right: port
    b.area(slot(182, 2, 252, 2, 5), -2.4, "L", on=["shell"], rgb=(18, 18, 19))
    b.plate([(184, -6), (226, -6), (227, -18), (222, -31), (196, -31), (194, -22), (184, -20)], 1.8, 1, "black", x0=24.6)
    b.plate([(186, -10), (222, -10), (222, -17), (186, -17)], 1.6, .8, "dark", x0=26.6)
    b.disc(204, -25, 3, .6, "L", on=["black"], mul=1.3)
    b.disc(214, -25, 3, .6, "L", on=["black"], mul=1.3)
    b.cut([(174, -4), (174, 30), (218, 30), (218, -4)], -30, -12, ids=[i for i, s in enumerate(b.shells) if s.F and s.mat == "shell" and s.hi[1] > 200])
    b.line(rrect(171, 221, -7, 33, 2) + [(173, -7)], 1.4, .7, "R", on=["shell"])
    # selector both sides
    b.pair([(36, 14), (40, 23), (48, 25), (56, 24), (57, 17), (51, 14)], 20.5, 24, 1, "dark")
    b.pins(51, 19.5, 3.6, 21, 25.4, "steel", 12)
    b.area(rrect(44, 50, 8, 11.6, .8), 0, rgb=(214, 212, 204), on=["shell"])
    b.text("KRISS VECTOR", 296, 14, 4.6, "R", (206, 204, 196), on=["shell"])
    b.text("KRISS", 300, 17, 5, "L", (206, 204, 196), on=["shell"])


def vec_muzzle(b, end, cap):
    b.rod(320, end, -16.4, 8.4 if not cap else 7.6, "dark", seg=16, bore=5)
    b.rod(320, 326, -16.4, 12, "dark", seg=16)
    if cap:
        b.rod(336, end, -16.4, 8.8, "dark", seg=18, bore=5)
        b.area([(338, -30), (end - 2, -30), (end - 2, 30), (338, 30)], .5, "LRTB", on=["dark"], ribs=(2.2, .5, 90), deep=30)


def vec_sights(g):
    r = g.part("rear_fd")
    r.plate([(4, 36), (4, 39), (8, 41), (48, 41), (52, 38.5), (52, 36)], 11, 1, "black")
    r.pins(42, 37, 3, 8, 13, "dark", 10)
    r = g.part("rear_up")
    r.plate([(24, 36), (24, 42), (28, 44.5), (50, 44.5), (54, 41), (54, 36)], 11, 1.2, "black")
    r.pins(38, 41, 3.4, 8, 13.4, "dark", 12)
    r.plate([(33, 43), (33, 57), (35, 63), (40, 64), (43, 60), (43, 43)], 7.6, 1.4, "black", steps=1)
    r.disc(0, 57, 2.4, -1.6, "FK", mul=.2)
    r.line([(38, 46), (38, 56)], 1.6, -.7)
    f = g.part("front_fd")
    f.plate([(274, 36), (274, 38.5), (278, 41), (318, 41), (322, 39), (322, 36)], 11, 1, "black")
    f.pins(284, 37, 3, 8, 13, "dark", 10)
    f = g.part("front_up")
    f.plate([(272, 36), (272, 41), (276, 44.5), (300, 44.5), (304, 41), (304, 36)], 11, 1.2, "black")
    f.pins(288, 41, 3.4, 8, 13.4, "dark", 12)
    f.pair([(284, 43), (283, 60), (285, 67), (291, 67), (293, 60), (294, 43)], 4.6, 7.6, .8, "black")
    f.plate([(284, 43), (284, 49), (293, 49), (293, 43)], 6.4, .6, "black")
    f.plate([(287, 48), (287, 60), (289.6, 60), (289.6, 48)], 1.2, .3, "dark")


def vec_states(g, n, *more):
    for s, *p in (("_UP", "rear_up", "front_up"), ("_RD", "rear_fd", "front_up"), ("", "rear_fd", "front_fd")):
        g.join(n + s, "main", *p, *more)


def vec_parts(g, n):
    t = g[n + "_BOLT"]
    t.clear()
    t.box(176, 217, 0, 27, 1.6, .4, "bare", x0=-14)
    t.line([(180, 14), (212, 14)], 5, -1, "R", mul=.6)
    h = g[n + "_HANDLE"]
    h.clear()
    h.plate([(246, -3), (246, 7), (250, 9), (310, 9), (310, -1), (260, -1), (256, -4)], 3, 1, "black", x0=23.4)
    h.plate([(246, -4), (246, 9), (258, 9), (262, 4), (262, -4)], 4, 1.4, "black", x0=28)
    h.area([(247, -3), (260, -3), (260, 8), (247, 8)], .5, "L", ribs=(2.4, .5, 0), on=["black"])
    for q, s in ((1, "LEFT"), (-1, "RIGHT")):
        r = g[n + "_RAIL_" + s]
        r.clear()
        r.rail(242, 304, -16, "dark", side=q, x0=q * 21, h=5)
        for y in (249.5, 299.5):
            r.disc(y, -16, 2.4, -.8, mul=.4)


def vec_smg(g, n):
    g.mats["shell"] = (VEC[g.name], "pebble")
    b = g.part("main")
    vec_body(b, -13, 27, 324)
    b.plate([(-14, 1), (-14, 31), (-6, 34), (4, 34), (4, 1)], 16, 3, "dark")
    vec_muzzle(b, 341, False)
    vec_sights(g)
    vec_states(g, n)
    vec_parts(g, "VECTOR" if g.name == "VECTOR45" else "VECTOR9")



@gun("VECTOR45", size=(1024, 1024), states="VECTOR_BODY.*")
def vector45(g):
    vec_smg(g, "VECTOR_BODY")


@gun("VECTOR9", size=(1024, 1024), states="VECTOR9_BODY.*")
def vector9(g):
    vec_smg(g, "VECTOR9_BODY")


@gun("VECTORSDP", size=(1024, 1024), states="VECTORSDP_BODY.*")
def vectorsdp(g):
    g.mats["shell"] = (VEC[g.name], "pebble")
    b = g.part("main")
    vec_body(b, -33, -31, 324)
    vec_muzzle(b, 355, True)
    b.turn([(-45, 0), (-45, 10), (-40, 15), (-30, 16.5), (-30, 0)], 17.5, "dark", seg=18)
    b.rod(-57, -43, 17.5, 6.4, "dark", seg=12)
    b.turn([(-52, 9), (-52, 13), (-48.6, 13), (-48.6, 9)], 20, "bare", seg=18)
    b.pin(-50, 32, 3, -4, 4, "steel", 10)
    vec_sights(g)
    vec_states(g, "VECTORSDP_BODY")


@gun("VECTORCRB", size=(1024, 1024), states="VECTORCRB_BODY.*")
def vectorcrb(g):
    g.mats["shell"] = (VEC[g.name], "pebble")
    g.mats["shroud"] = ((92, 94, 104), "speck")
    b = g.part("main")
    vec_body(b, -13, 27, 326)
    b.plate([(-14, 1), (-14, 31), (-6, 34), (4, 34), (4, 1)], 16, 3, "dark")
    # M-LOK hand guard
    b.plate([(318, -40), (318, 6), (322, 18), (322, 33), (326, 35), (426, 35), (436, 28), (446, 12), (452, -6), (452, -36), (446, -46), (330, -46)], 22.4, 10, "shell", steps=3)
    b.line([(322, 33), (328, 16), (314, -8), (244, -8)], 1.4, -1, on=["shell"])
    b.box(324, 432, 31, 35, 11.5, 1.2, "dark")
    b.rail(327, 432, 33.5, "dark")
    for a, c, z in ((340, 374, 20), (388, 424, 20), (334, 354, 4), (370, 404, 4), (420, 441, 4), (330, 352, -16), (370, 404, -16), (420, 444, -16)):
        b.area(slot(a, z, c, z, 8.6), -3, on=["shell"], rgb=(22, 22, 23))
    for y in (362, 412):
        for z in (4, -16):
            b.disc(y, z, 1.6, -1, mul=.3, on=["shell"])
    b.area([(334, -29), (448, -29), (448, -47), (334, -47)], 1, on=["shell"], ribs=(9, .5, -45))
    b.box(364, 446, -49, -44, 11.5, 1, "dark")
    b.rail(365, 445, -46.5, "dark", up=-1)
    b.turn([(436, 0), (436, 22), (440, 24), (622, 24), (627, 21.5), (628, 20), (628, 6), (618, 6), (618, 0)], -16.4, "shroud", seg=26)
    b.area([(476, -4), (614, -4), (614, 8), (476, 8)], .9, "LR", on=["shroud"], ribs=(9, .5, -45), deep=20)
    b.text("KRISS", 590, -20, 5, "L", (206, 208, 214), on=["shroud"], deep=6)
    vec_sights(g)
    vec_states(g, "VECTORCRB_BODY")


def vec_stock(g):
    g.mats["shell"] = (VEC[g.kw["of"]], "pebble")
    b = next(iter(g.nodes.values()))
    b.clear()
    b.plate([(-10, 1), (-10, 30), (-28, 31), (-46, 25), (-148, 19.5), (-156, 16), (-163, -10), (-196, -10), (-196, -32), (-166, -32), (-178, -90), (-196, -90), (-196, -124), (-176, -132), (-162, -124), (-158, -96),
             (-138, -28), (-126, -4), (-46, -3), (-28, 0)], 11.5, 4, "shell", steps=2)
    b.plate([(-10, 1.5), (-10, 30), (-29, 30.5), (-36, 27), (-36, 0), (-29, 0)], 16, 3, "shell", steps=1)
    b.line([(-40, 11), (-148, 8)], 1.2, .7)
    b.line([(-150, -6), (-168, -88)], 1.2, .7)
    for y, z in ((-180, -21), (-180, -107)):
        b.disc(y, z, 6.4, -.8, mul=.7, on=["shell"])
        b.screw(y, z, 4, hexa=True, on=["shell"])
    b.plate([(-196, -34), (-196, -88), (-192, -88), (-192, -34)], 6, .6, "dark")
    b.plate([(-237, -18), (-233, -11), (-200, -9), (-194, -13), (-194, -134), (-200, -137), (-232, -137), (-237, -130)], 13.5, 4, "rubber", steps=2)
    b.area([(-238, -136), (-229, -136), (-229, -10), (-238, -10)], .8, "LRK", ribs=(6, .5, 90), on=["rubber"], deep=40)
    b.area([(-14, -136), (14, -136), (14, -10), (-14, -10)], .8, "K", ribs=(6, .5, 90), on=["rubber"])
    b.line([(-226, -13), (-226, -134)], 1.2, -.8, on=["rubber"])
    for z in (2, 17):
        b.turn([(z, 0), (z, 4), (z + 1, 5), (z + 11, 5), (z + 12, 4), (z + 12, 0)], 0, "dark", x=-20, axis="z", at=-13, seg=12)
        b.box(-22, -12, z + 1, z + 11, 3, .6, "dark", x0=-17.5)


@gun("VECTOR45STOCK", of="VECTOR45", model="GunsOfTienPost93.VECTOR45_STOCK", size=(512, 512))
def vector45stock(g):
    vec_stock(g)


@gun("VECTOR9STOCK", of="VECTOR9", model="GunsOfTienPost93.VECTOR9_STOCK", size=(512, 512))
def vector9stock(g):
    vec_stock(g)


@gun("VECTORCRBSTOCK", of="VECTORCRB", model="GunsOfTienPost93.VECTORCRB_STOCK", size=(512, 512))
def vectorcrbstock(g):
    g.mats["shell"] = (VEC["VECTORCRB"], "pebble")
    b = g["VECTORCRB_STOCK"]
    b.clear()
    b.rod(-60, -10, 18, 14, "dark", seg=18)
    b.turn([(-26, 0), (-26, 16.4), (-14, 16.4), (-14, 0)], 17, "dark", seg=18)
    b.area([(-26, 0), (-14, 0), (-14, 34), (-26, 34)], .6, "LRTB", ribs=(5, .6, 90), on=["dark"])
    b.plate([(-38, 34), (-37, 4), (-42, -14), (-54, -22), (-112, -28), (-136, -38), (-146, -54), (-158, -84), (-166, -90), (-198, -90), (-198, 35), (-44, 35)], 19.5, 7, "shell", steps=3)
    b.line([(-44, 16), (-194, 16)], 1.6, -1, on=["shell"])
    b.line([(-46, 0), (-112, -6)], 1.2, -.7, on=["shell"])
    b.pair([(-96, -4), (-148, -14), (-150, -24), (-140, -28), (-100, -20), (-92, -12)], 17, 21, 1.4, "dark")
    b.area([(-148, -26), (-96, -26), (-96, -4), (-148, -4)], .5, "LR", ribs=(4, .5, 20), on=["dark"])
    for q in ([(-190, 8), (-160, 8), (-152, -30), (-190, -30)], [(-190, -38), (-154, -38), (-168, -80), (-190, -80)]):
        b.area(q, -1.6, on=["shell"], mul=.82)
    b.line([(-188, -78), (-156, -40)], 3, 1, on=["shell"])
    b.pins(-182, -20, 6.4, 17, 20.4, "dark", 14)
    b.disc(-182, -20, 3.4, -1.4, mul=.3, on=["dark"])
    b.plate([(-207, 32), (-203, 37), (-196, 37), (-195, -90), (-198, -92), (-206, -90)], 20.8, 3, "rubber", steps=1)
    b.area([(-20, -90), (20, -90), (20, 36), (-20, 36)], .7, "K", ribs=(5, .5, 90), on=["rubber"])
    for z in (4, 18):
        b.turn([(z, 0), (z, 4), (z + 1, 5), (z + 9, 5), (z + 10, 4), (z + 10, 0)], 0, "dark", x=-22, axis="z", at=-13, seg=12)
        b.box(-22, -12, z + 1, z + 9, 4, .6, "dark", x0=-18)
