"""The real muzzle devices of both mods (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/build_muzzle_devices.py -- [--size 1024] [--debug DIR] [--rebake A,B]

`--rebake A,B` bakes only the textures whose node name contains A or B, and those not on disk yet (the bake is the
slow part, and a mesh that did not change unwraps the same); every mesh is always rebuilt and exported.

Writes the meshes and 128 px textures of every device in scripts/muzzle_devices.py (user, 2026-11-23: "Option A",
real devices built from scratch):
    main    Contents/mods/GoMExtensionGunsOfTien/42/media/models_X/weapons/parts/GunsOfTien_muzzle_devices.fbx
            .../textures/weapons/GunsOfTien/<node>.png
    Post-93 Contents/mods/GoMExtensionGunsOfTienPost93/42/media/models_X/weapons/parts/GunsOfTienPost93_muzzle_devices.fbx
            .../textures/weapons/GunsOfTienPost93/<node>.png

Each device is modelled in real millimetres (references in references/muzzle/<device>/, SOURCES.txt) with its origin
at its rear face on the bore axis, along +Y (where the gun's `canon` point is: the barrel's threads or lugs), then
scaled by its `scale` (game units per mm, the proportion of the guns that wear it). Turned parts are lathes; ports,
windows, slots and the slant cut are Boolean differences (exact solver) before the scale.
"""

import sys as _sys
_sys.dont_write_bytecode = True
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "post93"))
sys.path.insert(0, HERE)
import build_mp7 as kit  # noqa: E402
import muzzle_devices as MD  # noqa: E402

MEDIA = {"main": os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media"),
         "post93": os.path.join(kit.ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")}
TEX = {"main": "textures/weapons/GunsOfTien", "post93": "textures/weapons/GunsOfTienPost93"}
FBX = {"main": "models_X/weapons/parts/GunsOfTien_muzzle_devices.fbx",
       "post93": "models_X/weapons/parts/GunsOfTienPost93_muzzle_devices.fbx"}
MATS = ["metal", "dark"]
REBAKE = sys.argv[sys.argv.index("--rebake") + 1].split(",") if "--rebake" in sys.argv else None
kit.MATS[:] = MATS
SEG = 24


# ==================================================================================================
# Helpers
# ==================================================================================================

def solid(build, name):
    """A Builder filled by `build(b)`, as an object in mm (z already mirrored as the FBX wants)."""
    b = kit.Builder()
    build(b)
    return b.to_object(name, scale_mm=False)


def cut(ob, *cutters):
    """Boolean difference of every cutter from `ob`, applied; the cutters are removed."""
    for c in cutters:
        mod = ob.modifiers.new("cut", 'BOOLEAN')
        mod.operation = 'DIFFERENCE'
        mod.solver = 'EXACT'
        mod.object = c
        bpy.context.view_layer.objects.active = ob
        bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(c)
    return ob


def tube(b, y0, y1, r_out, r_in, mat="metal"):
    b.lathe("y", (0, 0, 0), [(y0, r_in), (y0, r_out), (y1, r_out), (y1, r_in)], seg=SEG, mat=mat)


def cyl_cutter(name, y0, y1, r, axis="y", at=(0, 0, 0), rot=None, seg=16):
    """A cylinder to cut with: along `axis` from y0 to y1 (its own length), radius r, moved to `at`, turned by `rot`."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(y0, 0), (y0, r), (y1, r), (y1, 0)], seg=seg, mat="dark")
    ob = solid(build, name)
    m = Matrix.Identity(4)
    if axis == "x":
        m = Matrix.Rotation(math.radians(90), 4, 'Z')
    elif axis == "z":
        m = Matrix.Rotation(math.radians(90), 4, 'X')
    if rot is not None:
        m = rot @ m
    m = Matrix.Translation(Vector((at[0], at[1], -at[2]))) @ m      # object space has z mirrored
    ob.data.transform(m)
    return ob


def box_cutter(name, x0, x1, y0, y1, z0, z1, rot=None):
    def build(b):
        b.box(x0, x1, y0, y1, z0, z1, mat="dark", xf=rot)
    return solid(build, name)


def finish(ob, scale):
    """mm -> game units; z was mirrored by Builder.to_object."""
    ob.data.transform(Matrix.Scale(scale, 4))
    return ob


# ==================================================================================================
# The devices (real mm, origin at the rear face on the bore axis, +Y forward, +Z up, +X the gun's left)
# ==================================================================================================

def akm_slant():
    """AKM slant compensator (Soviet, 1959): 14x1 LH, about 44 x 22 mm. A rear flange with the retaining notch, a
    groove, the body, and the front cut away on a slant over its top and right so the gas pushes the muzzle down and
    left; the lower left lip stays (references/muzzle/akm_slant: roninsgrips' side view, Arsenal's Bulgarian one)."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 4.2), (0, 11.8), (3.4, 11.8), (3.6, 9.9), (7.0, 9.9), (7.2, 11.0),
                                  (44.0, 11.0), (44.0, 4.2)], seg=SEG, mat="metal")
    ob = solid(build, "AKM_Slant_Compensator")
    tilt = Matrix.Rotation(math.radians(-30), 4, 'Y')            # the cut faces up and to the shooter's right
    wedge = box_cutter("w", -20, 20, 22.0, 60.0, 0.0, 30.0,
                       rot=Matrix.Translation(Vector((0, 22.0, 2.5))) @ Matrix.Rotation(math.radians(-22), 4, 'X')
                       @ Matrix.Translation(Vector((0, -22.0, 0))))
    wedge.data.transform(tilt)
    cavity = cyl_cutter("c", 14.0, 46.0, 7.0)
    return cut(ob, wedge, cavity)


def ak74_brake(bore_r=2.9, name="AK74_Muzzle_Brake"):
    """AK-74 muzzle brake (Izhmash, 1974): 24x1.5 RH, about 82 x 26.5 mm. Rear collar with the pin notches, the body
    with three small vent holes on top, the big window through both sides near the front, and the front nose
    (references/muzzle/ak74_brake: Arsenal's AK-141, measured on its side view, 0.1 mm a pixel). Drawn on the
    7.62x39 AKs too, as its 7.62 version (references/muzzle/ak74_brake_762: Century's "Modern 74"): the same
    outside, a 7.62 bore."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 9.0), (0, 13.7), (15.5, 13.7), (16.0, 13.25), (73.5, 13.25), (74.0, 8.0),
                                  (82.0, 8.0), (82.0, 2.9)], seg=SEG, mat="metal")
    ob = solid(build, name)
    chamber = cyl_cutter("c", 20.0, 73.8, 9.5)
    window = box_cutter("wnd", -20, 20, 57.0, 73.5, -9.0, 9.0)
    holes = [cyl_cutter("h%d" % i, -15.0, 15.0, 1.5, axis="z", at=(0, 31.0 + 2.5 * i, 0),
                        rot=Matrix.Rotation(math.radians(a), 4, 'Y')) for i, a in enumerate((-35, 0, 35))]
    notches = [box_cutter("n%d" % i, -2.0, 2.0, -1.0, 3.0, 11.5, 15.0, rot=Matrix.Rotation(math.radians(a), 4, 'Y'))
               for i, a in enumerate((0, 180))]
    bore = cyl_cutter("b", -1.0, 83.0, bore_r)
    return cut(ob, chamber, window, *holes, *notches, bore)


def aks74u_booster():
    """AKS-74U muzzle booster (about 1979): 24x1.5 RH, about 80 mm. A narrow rear section on the barrel, the
    expansion chamber, a rounded shoulder down to a waist, then the flash cone flaring forward to a wide mouth with
    two notches (references/muzzle/aks74u_booster: Commons' AKS74U (noBG), proportions only; no drawing found)."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 9.0), (0, 12.0), (11.0, 12.0), (12.0, 14.0), (52.0, 14.0), (55.0, 12.5),
                                  (58.0, 8.5), (61.0, 8.5), (80.0, 14.0), (80.0, 12.8), (62.0, 6.5), (60.0, 3.0)],
                seg=SEG, mat="metal")
    ob = solid(build, "AKS74U_Muzzle_Booster")
    chamber = cyl_cutter("c", 13.0, 54.0, 11.5)
    bore = cyl_cutter("b", -1.0, 62.0, 3.0)
    notches = [box_cutter("n%d" % i, -1.5, 1.5, 74.0, 81.0, 8.0, 16.0, rot=Matrix.Rotation(math.radians(a), 4, 'Y'))
               for i, a in enumerate((0, 180))]
    return cut(ob, chamber, bore, *notches)


def mp5_flash_hider():
    """H&K's three-lug flash hider for the MP5 (HK 221127): a knurled latch collar that slips over the lugs, then a
    tube with four long pointed slots and a closed front; about 78 x 30 mm (B&T's copy 84 x 30; measured on H&K's
    own photo, references/muzzle/mp5_flash_hider/mp5_flash_hider_12.jpg, collar taken as 30 mm)."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 7.5), (0, 15.0), (19.0, 15.0), (19.5, 12.0), (20.5, 10.0), (76.5, 10.0),
                                  (78.0, 9.0), (78.0, 7.0)], seg=SEG, mat="metal")
    ob = solid(build, "MP5_Flash_Hider")
    inner = cyl_cutter("i", 28.0, 79.0, 7.5)
    sleeve = cyl_cutter("s", -1.0, 28.5, 7.5)
    latch = box_cutter("l", -4.0, 4.0, 3.0, 9.0, -16.0, -13.0)
    slots = []
    for i in range(4):
        r = Matrix.Rotation(math.radians(45 + 90 * i), 4, 'Y')
        slots.append(box_cutter("s%d" % i, -1.6, 1.6, 40.0, 72.0, 5.0, 14.0, rot=r))
        slots.append(box_cutter("t%d" % i, -0.8, 0.8, 37.0, 75.0, 5.0, 14.0, rot=r))     # the pointed ends
    return cut(ob, inner, sleeve, latch, *slots)


def clark_comp(cal, name=None):
    """Clark Custom's IPSC race compensator (1980s, 0.575-40 on a race barrel): a short cylinder with flats on its
    sides and two wide ports across its top, about 38 x 24 mm (references/muzzle/clark_comp: Clark's own photo of the
    .38 Super / 9mm and .45 comps side by side, and one on a barrel). The two differ in bore (Clark: .390 / .475 in)."""
    bore = 4.9 if cal == "9mm" else 6.0
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, bore), (0, 11.0), (0.8, 12.0), (37.2, 12.0), (38.0, 11.0), (38.0, bore)],
                seg=SEG, mat="metal")
    ob = solid(build, name or "Clark_Compensator_" + ("9mm" if cal == "9mm" else "45"))
    flats = [box_cutter("f%d" % i, x0, x1, -1.0, 39.0, -14.0, 14.0)
             for i, (x0, x1) in enumerate(((10.5, 14.0), (-14.0, -10.5)))]
    chamber = cyl_cutter("c", 7.0, 34.0, 7.5)
    ports = [box_cutter("p%d" % i, -8.5, 8.5, y, y + 6.5, 3.0, 14.0) for i, y in enumerate((13.0, 24.0))]
    return cut(ob, *flats, chamber, *ports)


def cutts():
    """The Cutts compensator (Thompson 1928, 1927): screwed on the 3/4-28 muzzle and pinned. A rear collar (the
    front sight's base on the gun; the blade stays the gun's own), the body with four slots across its top and a
    domed nose; about 58 x 24 mm (measured on an original, references/muzzle/cutts/cutts_06.jpg, body taken as 24 mm)."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 7.0), (0, 13.0), (13.0, 13.0), (13.5, 12.0), (48.0, 12.0), (52.0, 11.0),
                                  (55.0, 9.0), (57.0, 6.5), (58.0, 4.5)], seg=SEG, mat="metal")
    ob = solid(build, "Cutts_Compensator")
    chamber = cyl_cutter("c", 9.0, 52.0, 9.0)
    slots = [box_cutter("s%d" % i, -13.0, 13.0, y, y + 2.6, 2.4, 16.0)
             for i, y in enumerate((18.0, 23.0, 28.0, 33.0))]
    bore = cyl_cutter("b", -1.0, 59.0, 5.8)
    pin = cyl_cutter("p", -15.0, 15.0, 1.6, axis="x", at=(0, 6.5, -4.0))
    return cut(ob, chamber, bore, pin, *slots)


def sf3p():
    """SureFire SF3P-762 (5/8-24, SR25, M15x1, FAL and M14 versions), 66 mm: the rear lock collar with the ratchet
    teeth the SOCOM762-RC's latch catches, the bearing surface the can seals on, then three prongs with long open
    slots (references/muzzle/sf3p: SureFire's product shots)."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 6.0), (0, 13.0), (8.5, 13.0), (9.0, 11.5), (10.5, 11.5), (11.0, 12.2), (16.0, 12.2), (17.0, 11.3), (66.0, 11.3), (66.0, 9.2)], seg=SEG, mat="metal")
    ob = solid(build, "SF3P_Flash_Hider")
    inner = cyl_cutter("i", 22.0, 67.0, 9.2)
    tines = [box_cutter("t%d" % i, -2.3, 2.3, 26.0, 67.0, 0.0, 20.0,
                        rot=Matrix.Rotation(math.radians(60 + 120 * i), 4, 'Y')) for i in range(3)]
    teeth = [box_cutter("r%d" % i, -0.9, 0.9, 0.8, 7.5, 12.2, 16.0, rot=Matrix.Rotation(math.radians(15 * i), 4, 'Y'))
             for i in range(24)]
    bore = cyl_cutter("b", -1.0, 67.0, 4.2)
    return cut(ob, inner, *tines, *teeth, bore)


def sfmb():
    """SureFire SFMB-762 brake, 66 mm: the SF3P's collar and bearing surface, then a closed body with two big windows
    through each side, a small round port behind them, and a closed front around the bore (references/muzzle/sfmb)."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 6.0), (0, 13.0), (8.5, 13.0), (9.0, 11.5), (10.5, 11.5), (11.0, 12.2), (16.0, 12.2), (17.0, 11.3), (64.5, 11.3), (66.0, 10.3), (66.0, 4.6)], seg=SEG,
                mat="metal")
    ob = solid(build, "SFMB_Muzzle_Brake")
    inner = cyl_cutter("i", 24.0, 62.0, 8.5)
    windows = [box_cutter("w%d" % i, -15.0, 15.0, y, y + 8.5, -6.0, 6.0) for i, y in enumerate((40.0, 51.5))]
    port = cyl_cutter("p", -15.0, 15.0, 1.8, axis="x", at=(0, 33.0, 0))
    teeth = [box_cutter("r%d" % i, -0.9, 0.9, 0.8, 7.5, 12.2, 16.0, rot=Matrix.Rotation(math.radians(15 * i), 4, 'Y'))
             for i in range(24)]
    bore = cyl_cutter("b", -1.0, 67.0, 4.6)
    return cut(ob, inner, *windows, port, *teeth, bore)


def warcomp():
    """SureFire WarComp-762 (5/8-24, M15x1), 68 mm: the SF3P's collar, bearing surface and three prongs, with a
    cluster of round compensator ports on top behind the slots (references/muzzle/warcomp: SureFire's shot)."""
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, 6.0), (0, 13.0), (8.5, 13.0), (9.0, 11.5), (10.5, 11.5), (11.0, 12.2), (16.0, 12.2), (17.0, 11.5), (68.0, 11.5), (68.0, 9.2)], seg=SEG, mat="metal")
    ob = solid(build, "WarComp_Flash_Hider")
    inner = cyl_cutter("i", 20.0, 69.0, 9.0)
    tines = [box_cutter("t%d" % i, -2.3, 2.3, 34.0, 69.0, 0.0, 20.0,
                        rot=Matrix.Rotation(math.radians(60 + 120 * i), 4, 'Y')) for i in range(3)]
    ports = [cyl_cutter("p%d" % i, 0.0, 15.0, 1.7, axis="z", at=(0, y, 0),
                        rot=Matrix.Rotation(math.radians(a), 4, 'Y'))
             for i, (y, a) in enumerate(((22.0, -25), (22.0, 25), (27.0, -40), (27.0, 0), (27.0, 40)))]
    teeth = [box_cutter("r%d" % i, -0.9, 0.9, 0.8, 7.5, 12.2, 16.0, rot=Matrix.Rotation(math.radians(15 * i), 4, 'Y'))
             for i in range(24)]
    bore = cyl_cutter("b", -1.0, 69.0, 4.2)
    return cut(ob, inner, *tines, *ports, *teeth, bore)


def vector_hider(od, name):
    """KRISS's Gen 3 Vector flash hider (.45 on .578x28, 9mm on 1/2-28; references/muzzle/vector_flash_hider:
    KRISS's photos): a plain rear collar, a narrow groove, then a tube with four long slots ending before a closed
    front ring with a chamfer. Measured on the .45's side view in diameters (2.27 long, collar 0.16, groove to 0.23,
    slots 0.29 - 0.92); `od` assumed (the .45's 22.2 mm, drawn on every Vector)."""
    L = 2.27 * od
    R = od / 2
    def build(b):
        b.lathe("y", (0, 0, 0), [(0, R * 0.42), (0, R), (0.16 * L, R), (0.165 * L, R * 0.84), (0.225 * L, R * 0.84),
                                  (0.23 * L, R), (L - 1.2, R), (L, R - 1.0), (L, R * 0.62)], seg=SEG, mat="metal")
    ob = solid(build, name)
    inner = cyl_cutter("i", 0.26 * L, L + 1.0, R * 0.62)
    rear = cyl_cutter("r", -1.0, 0.27 * L, R * 0.42)
    slots = []
    for i in range(4):
        r = Matrix.Rotation(math.radians(90 * i), 4, 'Y')
        slots.append(box_cutter("s%d" % i, -R * 0.2, R * 0.2, 0.33 * L, 0.88 * L, R * 0.4, R + 2.0, rot=r))
        slots.append(box_cutter("t%d" % i, -R * 0.1, R * 0.1, 0.29 * L, 0.92 * L, R * 0.4, R + 2.0, rot=r))
    return cut(ob, inner, rear, *slots)


# ==================================================================================================
# Calibre gaps filled with real parts (2026-12-01; TODO.md "Muzzle devices for every calibre"): suppressors and the
# devices of the new family mounts. Few of these have published dimensions, so each is measured on a photo against
# one known or assumed size (references/muzzle/<part>/, SOURCES.tsv). A part made of several solids is cut solid by
# solid and joined (`join`): the exact Boolean wants one closed shell.
# ==================================================================================================

def rings(y0, y1, r, depth, n):
    """Lathe profile of n ring grooves from y0 to y1 (knurling, ribs): starts at (y0, r), ends at (y1, r)."""
    step = (y1 - y0) / n
    pts = []
    for i in range(n):
        a = y0 + i * step
        pts += [(a, r), (a + step * 0.5, r), (a + step * 0.55, r - depth), (a + step * 0.95, r - depth)]
    return pts + [(y1, r)]


def turned(name, profile, seg=SEG, centre=(0, 0, 0)):
    return solid(lambda b: b.lathe("y", centre, profile, seg=seg, mat="metal"), name)


def lathe_cutter(name, profile, centre=(0, 0, 0)):
    return solid(lambda b: b.lathe("y", centre, profile, seg=SEG, mat="dark"), name)


def join(name, *obs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = ob.data.name = name
    return ob


def pbs4():
    """PBS-4 (about 1979, the AKS-74UB's): a steel can with a stack of steel baffles, no rubber wipe, 24x1.5 RH in
    place of the booster. No published size; modernfirearms' AKS-74UB side view (references/muzzle/pbs4/raw/
    mf_000.jpg) at 0.756 mm a pixel (front sight block to the butt = 730 - 80 mm): 243 x 47.6 mm. A neck on the
    thread, the knurled rear collar, the body with a knurled band, a slim front tube and the bore stub."""
    prof = ([(0, 6.0), (0, 9.0), (19, 9.0)] + rings(19, 64, 22.0, 0.8, 9) + [(64, 23.8), (117, 23.8)]
            + rings(117, 143, 24.6, 0.8, 5) + [(143, 23.8), (173, 23.8), (174, 13.5), (230, 13.5), (231, 5.0),
                                              (243, 5.0), (243, 2.9)])
    return cut(turned("PBS4_Suppressor", prof), cyl_cutter("b", -1.0, 244.0, 2.9))


def bramit():
    """The Bramit device (Mitin brothers, 1940) for the Mosin 91/30: two chambers closed by rubber wipes, slipped
    over the muzzle and locked like the bayonet. About 147 x 32 mm (0.5 kg); on the museum rifle (references/muzzle/
    bramit/raw/c_003.jpg) 5.0 lengths to a diameter, the front half a little wider and knurled, a rounded cap, and
    the tube starting just ahead of the front sight (20 mm of it over the barrel)."""
    prof = ([(-20, 4.2), (-20, 16.0), (62, 16.0)] + rings(62, 132, 18.0, 0.7, 14)
            + [(138, 18.0), (143, 16.0), (146, 12.0), (146, 4.2)])
    vents = [box_cutter("v%d" % i, -1.2, 1.2, y, y + 2.4, 10.0, 20.0) for i, y in enumerate((30.0, 100.0))]
    return cut(turned("Bramit_Suppressor", prof), cyl_cutter("b", -21.0, 147.0, 4.2), *vents)


def maxim15():
    """Maxim Silencer Company's Model 15 (the "Government Model" for the .30 M1903, 1910s): the coupling that takes
    the place of the front sight band (a hexagonal lock nut and a sleeve over the muzzle, the gun's sight standing
    through it), and the tube with its band of ribs, a little below the bore (Maxim's eccentric tubes keep the sight
    line clear). Measured on Rock Island's rifle (references/muzzle/maxim15/raw/ria_001.jpg) at 0.757 mm a pixel
    (butt to muzzle = 1097 mm; the barrel reads 15.6 mm): tube 176 x 24 mm, coupling 58 mm. The 1909 press gave the
    first model as 6 3/4 x 1 5/16 in."""
    nut = cut(turned("n", [(-31, 7.9), (-31, 16.0), (-18, 16.0), (-18, 7.9)], seg=6), cyl_cutter("nb", -32.0, -17.0, 7.9))
    sleeve = cut(turned("s", [(-18.5, 7.9), (-18.5, 12.5), (27, 12.5), (27, 7.9)]), cyl_cutter("sb", -19.0, 28.0, 7.9))
    tube = turned("t", [(26.5, 4.2), (26.5, 12.0), (85, 12.0)] + rings(85, 137, 12.0, 1.0, 10)[1:]
                  + [(196, 12.0), (201, 10.5), (203, 8.0), (203, 4.2)], centre=(0, 0, -2.0))
    tube = cut(tube, cyl_cutter("tb", 25.0, 204.0, 4.2))
    return join("Maxim_Silencer", sleeve, nut, tube)


def m2_flash_hider():
    """Hider, Flash, M2 (1945, the M1C's): a sheet-steel cone on a ring round the muzzle, held by an arm that
    hooks on the bayonet lug. No drawing found; Rock Island's M1C (references/muzzle/m2hider/raw/ria_000.jpg, a
    three-quarter view) gives the cone 1.62 lengths to its mouth and a throat 0.56 of the mouth, the mouth about
    3.7 barrels wide: 94 mm long, 58 mm mouth, 32 mm throat. The arm runs under the gas cylinder to the lug
    (GoM's M1 Garand: 31 mm under the bore, 86-105 mm behind the muzzle)."""
    ring = cut(turned("r", [(-10, 7.6), (-10, 19.0), (-3, 19.0), (-3, 7.6)]), cyl_cutter("rb", -11.0, -2.0, 7.6))
    cone = cut(turned("c", [(-3.5, 15.0), (88, 29.0), (94, 29.0)]),
               lathe_cutter("ci", [(1, 7.4), (88, 27.2), (95, 28.4)]), cyl_cutter("cb", -4.5, 2.0, 7.4))
    arm = solid(lambda b: (b.box(-5, 5, -10, -3, -35, -17, mat="metal"),
                           b.box(-4, 4, -100, -3, -35, -31.5, mat="metal"),
                           b.box(-5, 5, -100, -86, -31.5, -25, mat="metal")), "a")
    return join("M2_Flash_Hider", cone, ring, arm)


def lyman_cutts():
    """The Lyman Cutts Compensator for shotguns (1926 on): brazed or screwed to a cut-back barrel, a slotted
    expansion body and an interchangeable choke tube in its front. Measured on a Winchester Model 12 (references/
    muzzle/cutts_shotgun/raw/ria2_001.jpg): the body 1.37 barrels wide and 3.9 diameters long, six slanted slots in
    each of four rows, a collar at the rear; on a 12 gauge barrel (21.5 mm) 30 x 150 mm with the tube."""
    prof = [(0, 9.3), (0, 16.5), (10, 16.5), (10.5, 15.0), (125, 15.0), (127, 13.5), (135, 13.5), (136, 12.0),
            (148, 12.0), (150, 10.5), (150, 9.3)]
    slots = []
    for row, a in enumerate((40, -40, 140, -140)):
        for i in range(6):
            xf = (Matrix.Rotation(math.radians(a), 4, 'Y') @ Matrix.Translation(Vector((0, 32.0 + 13.0 * i, 0)))
                  @ Matrix.Rotation(math.radians(24), 4, 'X'))
            slots.append(box_cutter("s%d_%d" % (row, i), -7.5, 7.5, -2.3, 2.3, 9.0, 20.0, rot=xf))
    return cut(turned("Lyman_Cutts_Compensator", prof), cyl_cutter("c", 13.0, 123.0, 12.5), *slots,
               cyl_cutter("b", -1.0, 151.0, 9.3))


def salvo12():
    """SilencerCo Salvo 12 (2014): the first production shotgun can, twelve aluminium sections on rods, screwed
    into the barrel's choke thread; 12.19 x 2.21 x 2.96 in (310 x 56 x 75 mm), the bore near its top so the bead
    stays in view (SilencerCo's figures; references/muzzle/salvo12: Rock Island's pair)."""
    sect = [(-19, 16), (19, 16), (28, 7), (28, -50), (19, -59), (-19, -59), (-28, -50), (-28, 7)]
    n, y0, y1 = 12, 14.0, 310.0
    step = (y1 - y0) / n
    body = solid(lambda b: [b.prism("y", sect, y0 + i * step, y0 + (i + 1) * step, mat="metal", bevel=0.7)
                            for i in range(n - 1)], "body")
    front = cut(solid(lambda b: b.prism("y", sect, y1 - step, y1, mat="metal", bevel=1.6), "front"),
                cyl_cutter("fb", y1 - step - 1.0, y1 + 1.0, 10.0))
    stub = cut(turned("stub", [(0, 9.3), (0, 13.0), (14.5, 13.0), (14.5, 9.3)]), cyl_cutter("sb", -1.0, 15.5, 9.3))
    return join("Salvo12_Suppressor", body, front, stub)


def tgpv():
    """TGP-V, the SV-98's tactical suppressor: screwed on in place of the thread protector sleeve, from the front
    sight band forward. Kalashnikov's side view (references/sv98/sv98/kalA_vintovka-SV-98-6V10.jpg; 1375 mm with it)
    gives 250 x 40 mm: a knurled lock collar, a neck and the plain tube."""
    prof = [(0, 8.0)] + rings(0, 14, 14.5, 0.8, 5) + [(14, 17.0), (28, 17.0), (29, 20.0), (246, 20.0), (250, 17.5),
                                                      (250, 4.2)]
    return cut(turned("TGPV_Suppressor", prof), cyl_cutter("b", -1.0, 251.0, 4.2))


def kedrb():
    """The PP-91-01 Kedr-B's silencer (gunrf.ru: an expansion chamber round the ported barrel and a detachable
    silencer screwed onto it; 671 mm against the Kedr's 530). zonawar's photo (references/muzzle/kedrb/raw/
    gunrf_000.jpg, 443 mm folded = 0.534 mm a pixel): the chamber 34 mm across from the receiver's front, the
    silencer 30 x 124 mm with a long knurled band. Origin at the Kedr's muzzle, 61 mm ahead of the receiver. The
    Kedr is held like a pistol, so modelled upside down: the lug under the chamber is at +z here."""
    prof = ([(-61, 7.6), (-61, 16.8), (13, 16.8), (14, 15.2)] + rings(14, 100, 15.2, 0.5, 24)[1:]
            + [(135, 15.2), (138, 13.5), (138, 4.8)])
    tube = cut(turned("t", prof), cyl_cutter("b", -62.0, 139.0, 4.8))
    lug = solid(lambda b: b.box(-3, 3, -57, -40, 15, 22, mat="metal"), "l")
    return join("KedrB_Suppressor", tube, lug)


def sparrow22():
    """SilencerCo Sparrow 22 (2010): 5.08 x 1.06 in (129 x 27 mm), 1/2-28, a plain tube with a grooved rear cap and
    a front cap line (SilencerCo's figures)."""
    prof = ([(0, 3.2)] + rings(0, 12, 13.5, 0.6, 5) + [(118, 13.5), (118, 13.0), (119.5, 13.0), (119.5, 13.5),
                                                       (127, 13.5), (129, 12.0), (129, 3.2)])
    return cut(turned("Sparrow22_Suppressor", prof), cyl_cutter("b", -1.0, 130.0, 3.2))


# GoM's Desert Eagle barrel in section at its muzzle (x, z in mm from the bore at GoM's 0.636 of real size; the hull
# of the mesh's last 19 mm, its underlug left out): the brake carries the barrel's outline on. The pistol is modelled
# upside down (as every gun held like one), so +z here is the gun's underside: the bore sits in the upper third
DEAGLE_SECTION = [(-15.4, 11.8), (-9.5, -9.0), (-5.0, -13.0), (5.0, -13.0), (9.5, -9.0), (15.4, 11.8), (15.4, 28.6),
                  (6.8, 32.5), (-6.8, 32.5), (-15.4, 28.6)]


def deagle_brake():
    """Magnum Research's Desert Eagle muzzle brake (the Mark XIX's integral-brake barrels, 2010s): the barrel carried
    on 32 mm with three upright oval ports in each upper flank (Rock Island's .50 AE, references/muzzle/
    deagle_brake/raw/ria_000.jpg, 0.319 mm a pixel over the pistol's 305 mm: ports 5 x 9 mm at 6, 16 and 26 mm from
    the front, 8 to 19 mm under the barrel's top, which is the bore's height). The real one is part of the barrel;
    here it is the barrel's front, fitted on the mount."""
    ob = solid(lambda b: b.prism("y", DEAGLE_SECTION, 0.0, 32.0, mat="metal", bevel=0.8), "Deagle_Muzzle_Brake")
    ports = [box_cutter("p%d%d" % (i, s), 4.0 * s, 22.0 * s, y - 2.5, y + 2.5, -5.0, 6.0)
             for i, y in enumerate((6.0, 16.0, 26.0)) for s in (1, -1)]
    return cut(ob, *ports, cyl_cutter("b", -1.0, 33.0, 6.6))


# ==================================================================================================
# Invented parts (muzzle_devices.py INVENTED: no real part fills these gaps): one plain design per kind, sized by
# the table (bore, outer diameter, length in mm). Brake, hider and can look the same turned over; the compensator
# has a top, so it is also built turned for the guns modelled upside down (`turn`).
# ==================================================================================================

def turn(ob):
    """Half a turn about the bore, for guns modelled upside down (muzzle_devices.py TURNED)."""
    ob.data.transform(Matrix.Rotation(math.pi, 4, 'Y'))
    return ob


def inv_brake(name, bore, D, L):
    """A rear collar, then a body with two windows through each side and a closed top and bottom."""
    R, rb = D / 2, bore / 2 + 0.3
    ob = turned(name, [(0, rb), (0, R), (0.18 * L, R), (0.2 * L, 0.92 * R), (L - 1.5, 0.92 * R), (L, 0.92 * R - 1.2),
                       (L, rb)])
    windows = [box_cutter("w%d" % i, -D, D, a * L, c * L, -0.42 * R, 0.42 * R)
               for i, (a, c) in enumerate(((0.30, 0.52), (0.62, 0.86)))]
    return cut(ob, cyl_cutter("c", 0.26 * L, 0.92 * L, 0.66 * R), *windows, cyl_cutter("b", -1.0, L + 1.0, rb))


def inv_comp(name, bore, D, L):
    """A rear collar, then a body with three ports across its top and a tapered nose."""
    R, rb = D / 2, bore / 2 + 0.3
    ob = turned(name, [(0, rb), (0, R), (0.16 * L, R), (0.2 * L, 0.94 * R), (L - 2.5, 0.94 * R), (L, 0.76 * R),
                       (L, rb)])
    ports = [box_cutter("p%d" % i, -0.6 * R, 0.6 * R, a * L, (a + 0.13) * L, 0.2 * R, D)
             for i, a in enumerate((0.30, 0.50, 0.70))]
    return cut(ob, cyl_cutter("c", 0.26 * L, 0.9 * L, 0.6 * R), *ports, cyl_cutter("b", -1.0, L + 1.0, rb))


def inv_hider(name, bore, D, L):
    """A rear collar, then a cage of six long slots with a closed front ring."""
    R, rb = D / 2, bore / 2 + 0.3
    ob = turned(name, [(0, rb), (0, R), (0.2 * L, R), (0.24 * L, 0.86 * R), (L - 1.5, 0.86 * R),
                       (L, 0.86 * R - 1.0), (L, 0.58 * R)])
    slots = [box_cutter("s%d" % i, -0.17 * R, 0.17 * R, 0.36 * L, 0.9 * L, 0.3 * R, D,
                        rot=Matrix.Rotation(math.radians(60 * i), 4, 'Y')) for i in range(6)]
    return cut(ob, cyl_cutter("i", 0.3 * L, L + 1.0, 0.58 * R), cyl_cutter("b", -1.0, 0.32 * L, rb), *slots)


def inv_can(name, bore, D, L):
    """A plain tube: a grooved rear cap, the seam of the front cap, a chamfered front."""
    R, rb = D / 2, bore / 2 + 0.3
    prof = ([(0, rb)] + rings(0, 0.09 * L, R, 0.7, 4) + [(0.9 * L, R), (0.9 * L, R - 0.6), (0.91 * L, R - 0.6),
                                                        (0.91 * L, R), (L - 2.0, R), (L, R - 2.0), (L, rb)])
    return cut(turned(name, prof), cyl_cutter("b", -1.0, L + 1.0, rb))


def inv_choke(name, bore, D, L, notches, flared):
    """An extended choke tube's part past the muzzle (muzzle_devices.py CHOKES): a knurled band behind a plain
    body, `notches` cut in the front rim (Briley's marks), or a flared mouth for the spreader."""
    R, rb = D / 2, bore / 2 + 0.3
    body = [(0, rb), (0, R)] + rings(0.06 * L, 0.42 * L, R, 0.6, 7) + [(0.48 * L, R - 0.8)]
    if flared:                                                  # the mouth opens out over its last 30%
        body += [(0.7 * L, R - 0.8), (L, R + 0.6), (L, rb)]
    else:
        body += [(L - 1.0, R - 0.8), (L, R - 1.8), (L, rb)]
    ob = turned(name, body)
    cutters = [cyl_cutter("b", -1.0, L + 1.0, rb)]
    if flared:                                                  # the mouth opens 2 mm over its last 30%
        cutters.append(lathe_cutter("f", [(0.7 * L, 0), (0.7 * L, rb), (L + 0.01, rb + 2.0), (L + 1.0, rb + 2.0),
                                          (L + 1.0, 0)]))
    for i in range(notches):
        cutters.append(box_cutter("n%d" % i, -0.9, 0.9, L - 2.0, L + 1.0, rb, D,
                                  rot=Matrix.Rotation(math.radians(360.0 / max(notches, 1) * i), 4, 'Y')))
    return cut(ob, *cutters)


INVENTED = {"brake": inv_brake, "comp": inv_comp, "hider": inv_hider, "can": inv_can, "choke": inv_choke}


def builder_of(d, name=None):
    """The mesh builder of a table device: its own (BUILDERS) or its invented shape; turned where the table says."""
    node = name or d["node"]
    if "shape" in d:
        build = lambda: INVENTED[d["shape"][0]](node, *d["shape"][1:])            # noqa: E731
    else:
        build = BUILDERS[d["node"]]
    if d.get("turned") or node.endswith("_Turned"):
        return lambda: turn(build())
    return build


# meshes of muzzle_devices.MODELS that are no device's own: node -> (builder, game units per mm)
MESHES = {
    "AK74_Muzzle_Brake_762": (lambda: ak74_brake(4.3, "AK74_Muzzle_Brake_762"), 0.00064),
}

BUILDERS = {
    "AKM_Slant_Compensator": akm_slant,
    "AK74_Muzzle_Brake": ak74_brake,
    "AKS74U_Muzzle_Booster": aks74u_booster,
    "MP5_Flash_Hider": mp5_flash_hider,
    "Clark_Compensator": lambda: clark_comp("45", "Clark_Compensator"),     # merged: the .45's wider bore
    "Clark_Compensator_9mm": lambda: clark_comp("9mm"),
    "Cutts_Compensator": cutts,
    "Clark_Compensator_45": lambda: clark_comp("45"),
    "SF3P_Flash_Hider": sf3p,
    "SFMB_Muzzle_Brake": sfmb,
    "WarComp_Flash_Hider": warcomp,
    "Vector_Flash_Hider": lambda: vector_hider(22.2, "Vector_Flash_Hider"),
    "PBS4_Suppressor": pbs4,
    "Bramit_Suppressor": bramit,
    "Maxim_Silencer": maxim15,
    "M2_Flash_Hider": m2_flash_hider,
    "Lyman_Cutts_Compensator": lyman_cutts,
    "Salvo12_Suppressor": salvo12,
    "TGPV_Suppressor": tgpv,
    "KedrB_Suppressor": kedrb,
    "Sparrow22_Suppressor": sparrow22,
    "Deagle_Muzzle_Brake": deagle_brake,
}


# ==================================================================================================
# Painting: GoM's look (the Mk9's `common`): grain, light from above, AO, bright worn edges
# ==================================================================================================

BASE = {"metal": (46, 46, 48), "dark": (22, 22, 23)}            # sRGB: phosphate / black oxide, the port faces


def paint(maps):
    p, n, mat = maps["pos"], maps["nrm"], maps["mat"]
    col = np.zeros(p.shape, np.float32)
    for i, name in enumerate(MATS):
        col[mat == i] = BASE[name]
    ao_s, ao_b, edge = maps["occ"][..., 0], maps["occ"][..., 1], maps["occ"][..., 2]
    mott = kit.vnoise(p, 6.0, 1) * 0.6 + kit.vnoise(p, 1.6, 2) * 0.4
    col *= (0.92 + 0.16 * mott)[..., None]
    col *= (0.97 + 0.08 * np.clip(n[..., 2], -1, 1))[..., None]
    occ = (0.7 + 0.3 * np.clip(ao_b, 0, 1) ** 1.3) * (0.74 + 0.26 * np.clip(ao_s, 0, 1))
    col *= occ[..., None]
    e = np.clip(edge * 9.0, 0, 1)
    convex = e * np.clip((ao_s - 0.55) / 0.4, 0, 1)
    wear = 55.0 * (0.75 + 0.5 * kit.vnoise(p, 2.5, 5))
    col += (convex * wear)[..., None] * np.array([1.0, 0.97, 0.92])
    col *= (1.0 - 0.3 * e * (1 - np.clip((ao_s - 0.4) / 0.4, 0, 1)))[..., None]
    return np.clip(col, 0, 255)


def texture(ob, size, path):
    bake = max(size * 4, kit.BAKE // (256 // size) if size < 256 else kit.BAKE)
    maps = kit.bake_maps(ob, [ob], bake)
    if kit.DEBUG:
        kit.dump_maps(maps, os.path.join(kit.DEBUG, ob.name))
    col = paint(maps)
    m = maps["cover"]
    col = kit.dilate(np.where(m[..., None], col, 0), m, 4 * (bake // size))
    kit.save_png(col, size, path)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.seed = 0
    scene.cycles.use_denoising = False
    scene.render.bake.margin = 0
    scene.world = bpy.data.worlds.new("w")
    scene.world.color = (0, 0, 0)
    for mod in ("main", "post93"):
        obs = []
        jobs = [(d["node"], builder_of(d), d["scale"], d.get("tex", 128)) for d in MD.of_mod(mod)]
        for node, (m, mesh, _) in sorted(MD.MODELS.items()):
            if m != mod or mesh != node:
                continue
            if node in MESHES:
                jobs.append((node, MESHES[node][0], MESHES[node][1], 128))
            else:                                   # an invented part at another family's size, or turned
                kind, bore, D, L, scale, tex = MD.MESH_SPECS[node]
                jobs.append((node, builder_of(dict(node=node, shape=(kind, bore, D, L))), scale, tex))
        for node, build, scale, size in jobs:
            ob = finish(build(), scale)
            kit.unwrap([ob], 0.012)
            os.makedirs(os.path.join(MEDIA[mod], TEX[mod]), exist_ok=True)
            png = os.path.join(MEDIA[mod], TEX[mod], node + ".png")
            if REBAKE is None or not os.path.exists(png) or any(t in node for t in REBAKE):
                texture(ob, size, png)
            b = kit.bounds_of(ob)
            print("%-24s tris %5d  min %s  max %s" % (node, b["tris"], b["min"], b["max"]))
            obs.append(ob)
        kit.export(obs, os.path.join(MEDIA[mod], FBX[mod]))


if __name__ == "__main__":
    main()
