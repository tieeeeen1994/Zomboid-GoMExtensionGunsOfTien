"""The Post-93 guns, fitted out, for the Workshop art (Blender 5.2, headless).

    blender -b --factory-startup -P scripts/render_ad_guns.py -- OUT_DIR [NAME ...]

Renders OUT_DIR/ad_<name>.png (all of GUNS, or the names given): transparent orthographic Workbench renders of the
exported FBX files and textures. The MP7 and the P90 share one angle and scale (so the two keep their real sizes
against each other), muzzle to the right, seen from the left a little behind and above; the Five-seveN and the UCP
share another scale, each from the side its markings are on. Parts are placed at the guns' attachment points the way
the engine does (scripts/post93/render_p90.py); all four are held like pistols and so modelled upside down, so
everything is turned back upright. Game space is used as world space, the mirror image of the game
(render_fiveseven.py): the pistols' renders (`flip`) are mirrored back by make_workshop_art.py, which lays them out.

The main mod's sawn-off shotgun (preview5): GoM's Double Barrel whole (`db_full`: GoM's body and full barrels) and
sawn off (`db_sawn`: our stockless body from GunsOfTien_SawnStocks.fbx and GoM's sawn-off barrels), one view and scale
so the two keep their sizes against each other. GoM's rifle-held guns are modelled upright, so `files` specs are not
turned; their barrels are drawn at the gun's origin, as the engine draws them (no attachment point).

The SCAR-L and SCAR-H (preview6) are rifles, modelled upright (`rifle`: nothing turned), one view and scale so they
keep their real sizes against each other, the double barrel's view (mirrored back by make_workshop_art.py). A node
entry's file may name a folder (`parts/...`: the shared stock), and the SCAR-L's magazine is GoM's STANAG (`gom_mag`).
The UMP45 and UMP9 (preview7) the same way, from one body file with each gun's texture.

The suppressors added 2026-10-22 (preview8), one view and scale: the main mod's AWC Mk9 on GoM's MP5 and MP5A2
(`gom_smg`: GoM's own body, bolt, stock and 30-round magazine at its model script's magazine point, the Mk9 and its
mount device at the `canon` point build_mk9.py measured, scripts/smg9_points.json; the game gets it from
Suppressors.lua at run time) and on the UMP9 (`main_parts`), and GoM's P45 on the UMP45.

The main mod's M249 (preview9, `m249`): bipod deployed, feed cover closed, its 200-round box and belt, from its left.

The main mod's Uzi, Mini Uzi and Micro Uzi (preview10, `uzi` / `miniuzi` / `microuzi`): one view and scale so they keep
their real sizes against each other, from their left (the markings) after the mirror; the Uzi and Micro with the stock
folded, the Mini with it deployed (the user's photo), each with its standard magazine (scripts/uzi_points.json; the
Mini and Micro are modelled upside down and turned upright, the Uzi is rifle-held and upright).

Post-93's KRISS Vector .45 and 9mm (preview15, `vector45` / `vector9`): the UMPs' view and scale, from the upright
VECTOR_* nodes with each gun's texture (the 9mm's turned nodes match them in outline), stocks deployed.

Post-93's MDRx .223 and .308 (preview22, `mdr223` / `mdr308`): the SCARs' view and scale, both fitted out.

Post-93's Vector .45 Carbine and Vector 9mm Pistol (preview21, `vectorcrb` / `vectorsdp`): one view and scale, the
CRB from its upright nodes, the SDP from its turned ones turned back upright, both fitted out.

The main mod's Glock 21 (preview16, `glock21` / `glock21_fitted`): bare and with GoM's pistol parts, both from the bare
gun's camera so they line up, turned upright (`assembled` + `upright`), seen so the slide's markings read after the
mirror.

3.13.0 (2026-11-12): the main mod's SR-25 (preview23, `sr25`: KAC's 20, its bipod deployed, its scope in the body) and
Steyr TMP (preview24, `tmp` / `tmp_fitted`: bare, and on GoM's rails with an Aimpoint, SR7 light, LRX-7 laser and the
Mk9 on its mount, both from the bare gun's camera, turned upright); Post-93's Mk 11 Mod 0 (preview25, `mk11`: GoM's
LR10X, bipod and laser on its rails, KAC's 20, the SOCOM762-RC) and the four Grozas (preview26, `groza1` / `grozagl` /
`groza2` / `groza4`: one view and scale, each with GoM's standard magazine of its calibre at our size; the Groza-2
from its upright body).

3.15.0 (2026-11-14): Post-93's HK416 and HK416 .22 Quad Rail Pistol (preview27, `hk416` / `hk416qr22`, the .22
turned upright) and HK417 Battle / Marksman Rifles (preview28, `hk417` / `hk417s`): all four one view and scale, fitted
out, each with the sight body its optic picks.

3.16.0 (2026-11-19): the main mod's Walther PPK .22 LR (preview30, `ppk`: bare with its magazine, the Glock 21's view,
turned upright).

3.17.0 (2026-11-20): the main mod's SVU (preview31, `svu`: its folded-sights body under GoM's AK mount and PSO-1, GoM's
SVD magazine at our size) and Post-93's SV-98 / SV-99 (preview32, `sv98`: PSO-1, bipod deployed; `sv99`: LR4X,
bipod folded), one view and scale.

3.20.0 (2026-11-23): every real muzzle device alone (`dev_<node>`, scripts/muzzle_devices.py), its mesh scaled back
to real millimetres so all share one view and scale, for preview39 (the main mod's seven) and preview40 (Post-93's
SureFire three).

3.23.0 (2026-11-24): Post-93's 9A-91 and VSK-94 (preview42, `9a91`: stock deployed, our bracket for GoM's AK mount
with a Kobra, its can on the mount device; `vsk94`: the same with a PSO-1), one view and scale.
"""

import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import muzzle_devices as MD          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTienPost93/42/media")
MAIN_MEDIA = os.path.join(ROOT, "Contents/mods/GoMExtensionGunsOfTien/42/media")
TEX = os.path.join(MEDIA, "textures/weapons/GunsOfTienPost93")


def post93_file(rel):
    """A Post-93-named asset, wherever it lives: the P90's magazine, mount device and SP90 moved to the main mod on
    2026-11-03 under their old names and paths."""
    path = os.path.join(MEDIA, rel)
    return path if os.path.exists(path) else os.path.join(MAIN_MEDIA, rel)
GOM = next(p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps/workshop/content/108600/"
                                          "3722134990/mods/GunsOfMarz/42.16/media"),
                       "C:/Program Files (x86)/Steam/steamapps/workshop/content/108600/3722134990/mods/GunsOfMarz/"
                       "42.16/media") if os.path.isdir(p))
ARGS = sys.argv[sys.argv.index("--") + 1:]
OUT = ARGS[0]
UPRIGHT = Matrix.Rotation(math.pi, 4, 'Y')
VIEW = (-0.8, 0.5, -0.3)             # looking from the gun's left, a little behind and above: muzzle to the right
SCALE = 0.62                         # ortho width (game units) of the MP7 and P90 renders
SIZE = (1600, 900)
PISTOL_SCALE = 0.34                  # the same for the two pistols (fitted Five-seveN: 0.28 long)
PISTOL_SIZE = (2000, 1100)

GOM_DB = (os.path.join(GOM, "models_X/weapons/firearms/DOUBLEBARREL.fbx"),
          os.path.join(GOM, "textures/weapons/firearms/shotguns/DOUBLEBARREL.png"))
SAWN = os.path.join(MAIN_MEDIA, "models_X/weapons/firearms/GunsOfTien_SawnStocks.fbx")
DB_VIEW, DB_SCALE, DB_SIZE = (0.8, 0.45, -0.25), 0.78, (2400, 1000)

RIFLE_VIEW, RIFLE_SCALE, RIFLE_SIZE = (0.92, 0.3, -0.16), 0.98, (2400, 1000)
UMP_SCALE, UMP_SIZE = 0.62, (2400, 1400)
VECTOR_VARIANT_SCALE, VECTOR_VARIANT_SIZE = 0.8, (2400, 1400)     # preview21: the CRB is 0.54 long
SMG9_PARTS = os.path.join(MAIN_MEDIA, "models_X/weapons/parts/GunsOfTien_SMG9_parts.fbx")
SMG9_TEX = os.path.join(MAIN_MEDIA, "textures/weapons/GunsOfTien")
MK9_SCALE, MK9_SIZE = 0.82, (2400, 1000)

M249_SCALE, M249_SIZE = 0.86, (2400, 1300)
# the M249 from its left (box and belt side) after make_workshop_art.py mirrors it back: game space as world space is
# the game's mirror image, so the camera looks from the world's +X
M249_VIEW = (-0.92, 0.3, -0.2)
UZI_VIEW, UZI_SCALE, UZI_SIZE = (-0.92, 0.3, -0.2), 0.62, (2400, 1400)

# preview12, the AUGs: the main mod's A1 and Post-93's A3, Para and HBAR, drawn as the game draws them: body, bolt at
# its origin (bolt_lock), the front grip folded, a magazine, the HBAR's bipod folded (`assembled`: fbx, node,
# texture, point name or None in that gun's points file). A3 and HBAR use the A1's bolt and grip (main mod's AUG
# texture), as their item scripts do.
AUG_VIEW, AUG_SCALE, AUG_SIZE = (0.92, 0.3, -0.16), 0.62, (2400, 1200)
MAIN_FIRE = os.path.join(MAIN_MEDIA, "models_X/weapons/firearms")
MAIN_TEX = os.path.join(MAIN_MEDIA, "textures/weapons/GunsOfTien")
MAIN_AUG = os.path.join(MAIN_FIRE, "GunsOfTien_AUG.fbx")
MAIN_AUG_MAGS = os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_AUG_magazines.fbx")
POST_FIRE = os.path.join(MEDIA, "models_X/weapons/firearms")
POST_AUG_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_AUG_magazines.fbx")
A1_BOLT_GRIP = [(MAIN_AUG, "AUG_BOLT", os.path.join(MAIN_TEX, "AUG.png"), None),
                (MAIN_AUG, "AUG_HANDLE", os.path.join(MAIN_TEX, "AUG.png"), None),
                (MAIN_AUG, "AUG_FOREGRIP", os.path.join(MAIN_TEX, "AUG.png"), "foregrip_folded")]

# preview13, the Obrez: GoM's Mosin-Nagant whole and sawn off (our MOSIN_BODY_OBREZ), GoM's bolt at its origin,
# viewed like the sawn-off shotguns (DB_VIEW), one scale for both so the Obrez shows its true length
GOM_MOSIN = (os.path.join(GOM, "models_X/weapons/firearms/MOSIN.fbx"),
             os.path.join(GOM, "textures/weapons/firearms/bolt_rifles/MOSIN.png"))
MOSIN_SCALE, MOSIN_SIZE = 1.02, (2400, 900)

# preview16, the main mod's Glock 21: bare (as it was in 1993) and fitted out with GoM's Beretta mount and PS1 sight,
# TL light, .45 mount device and P45, at one scale and from the bare gun's camera, so the two line up (`assembled`
# with `upright`: modelled upside down like GoM's pistols); the UCP's view, so the slide's left-side markings face
# the camera after make_workshop_art.py mirrors it back
G21_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_GLOCK21.fbx")
G21_BARE = [(G21_FBX, "GLOCK21_BODY", os.path.join(MAIN_TEX, "GLOCK21.png"), None),
            (G21_FBX, "GLOCK21_SLIDE", os.path.join(MAIN_TEX, "GLOCK21.png"), None),
            (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_GLOCK21_magazines.fbx"),
             "45Magazine13_GLOCK21", os.path.join(MAIN_TEX, "45Magazine13_GLOCK21.png"), None)]
G21_VIEW, G21_SCALE, G21_SIZE = (-0.8, -0.3, -0.35), 0.46, (2400, 1400)

# preview66: Post-93's Desert Eagle Auto Prototype (2026-12-13), bare and fitted out on its two rails
DEAGLEAUTO_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_DEAGLEAUTO.fbx")
DEAGLEAUTO_BARE = [(DEAGLEAUTO_FBX, n, os.path.join(TEX, "DEAGLEAUTO.png"), None)
                   for n in ("DEAGLEAUTO_BODY", "DEAGLEAUTO_SLIDE")] + [
    (os.path.join(GOM, "models_X/weapons/magazines/pistols.fbx"), "50Magazine8_DEAGLE",
     os.path.join(GOM, "textures/weapons/magazines/pistols/50Magazine8_DEAGLE.png"), None)]
DEAGLE_DRUM = [(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_DEAGLE_drum.fbx"),
                "50Magazine30_DEAGLE", os.path.join(TEX, "50Magazine30_DEAGLE.png"), None)]

# preview30, the main mod's Walther PPK .22 LR (3.16.0, 2026-11-19): bare, its 8-round magazine in (modelled in gun
# space, no point), turned upright like the Glock 21 and from its view, so the slide's left-side inscriptions and the
# safety lever face the camera after make_workshop_art.py mirrors it back; scaled to its 155 mm against the Glock's 208
PPK_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_PPK.fbx")
PPK_BARE = [(PPK_FBX, "PPK_BODY", os.path.join(MAIN_TEX, "PPK.png"), None),
            (PPK_FBX, "PPK_SLIDE", os.path.join(MAIN_TEX, "PPK.png"), None),
            (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_PPK_magazines.fbx"),
             "22LRMagazine8_PPK", os.path.join(MAIN_TEX, "22LRMagazine8_PPK.png"), None)]
PPK_SCALE = round(G21_SCALE * 155 / 208, 3)

# preview44, the main mod's Tokarev TT-33 and PPSh-41 (2026-11-25): the pistol bare with its magazine in, as the PPK
# (the Glock 21's view, scaled to its 195 mm); the PPSh-41 with its drum on, from the RPKs' front quarter, scaled to
# its 843 mm against the RPK's 1040
TT33_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_TT33.fbx")
TT33_BARE = [(TT33_FBX, "TT33_BODY", os.path.join(MAIN_TEX, "TT33.png"), None),
             (TT33_FBX, "TT33_SLIDE", os.path.join(MAIN_TEX, "TT33.png"), None),
             (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_TT33_magazines.fbx"),
              "762x25Magazine8_TT33", os.path.join(MAIN_TEX, "762x25Magazine8_TT33.png"), None)]
TT33_SCALE = round(G21_SCALE * 195 / 208, 3)
PPSH41_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_PPSH41.fbx")
PPSH41_MAGS = os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_PPSH41_magazines.fbx")

# preview55 / 56 (2026-12-02, user: "m3 grease gun, ac-556, Makarov PM and Colt 635"): the Makarov PM bare with its
# magazine in (gun space, as the TT-33's), the Glock 21's view, scaled to its 161 mm; the M3 with its stock out and
# its 30, the RPKs' view scaled to its 757 mm; the Colt 635 (GoM's XM177 stock, bolt and AR-15 handle, the Uzi 32)
# and the AC-556 (GoM's Mini-14 bolt and 30) from the RPKs' view at the RPK's own scale, so the pair keeps their sizes
MAKAROV_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_MAKAROV.fbx")
MAKAROV_BARE = [(MAKAROV_FBX, "MAKAROV_BODY", os.path.join(MAIN_TEX, "MAKAROV.png"), None),
                (MAKAROV_FBX, "MAKAROV_SLIDE", os.path.join(MAIN_TEX, "MAKAROV.png"), None),
                (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_MAKAROV_magazines.fbx"),
                 "9x18Magazine8_MAKAROV", os.path.join(MAIN_TEX, "9x18Magazine8_MAKAROV.png"), None)]
MAKAROV_SCALE = round(G21_SCALE * 161 / 208, 3)
M3_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_M3.fbx")
XM177_TEX = os.path.join(GOM, "textures/weapons/firearms/assault_rifles/XM177.png")
MINI14_TEX = os.path.join(GOM, "textures/weapons/firearms/semi_rifles/MINI_14.png")
# preview57 / 58 (2026-12-02, user: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?"): the Galil ARM (bipod down)
# and SAR, stocks out, their 35, from the RPKs' view at one scale; the PKM with its box and bipod down, that view
# scaled to its 1192 mm; the Kiparis open with its 20, the Skorpion's view scaled to its 590 mm
GALIL_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_GALIL.fbx")
GALIL_TEX = os.path.join(MAIN_TEX, "GALIL.png")
GALIL_35 = (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_GALIL_magazines.fbx"),
            "556x45Magazine35_GALIL", os.path.join(MAIN_TEX, "556x45Magazine35_GALIL.png"), "magazine")
PKM_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_PKM.fbx")
KIPARIS_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_KIPARIS.fbx")


# preview17, the main mod's RPK and RPK-74 (2026-11-02): GoM's AK textures on our meshes; the RPK with its 75-round
# drum and its bipod deployed, the RPK-74 with GoM's Bakelite 45 (drawn at our scale, as its `_GoT` model) and its
# bipod folded (`assembled` tuples may carry a fifth item, the part model's scale; `points_key` picks the gun's own
# points in rpk_points.json)
RPK_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_RPK.fbx")
RPK_MAGS = os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_RPK_magazines.fbx")
GOM_AK_TEX = os.path.join(GOM, "textures/weapons/firearms/assault_rifles")
GOM_AK_MAGS = os.path.join(GOM, "models_X/weapons/magazines/assault_rifles.fbx")
RPK_SCALE = round(0.603 / 0.645, 4)
RPK_VIEW, RPK_ORTHO, RPK_SIZE = (0.88, -0.4, -0.2), 0.78, (2400, 1500)
# preview18, the main mod's RPD (2026-11-02): its drum fitted and its bipod deployed, from the RPKs' front quarter (the
# drum's round front face in view)
RPD_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_RPD.fbx")
RPD_DRUM = os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_RPD_drum.fbx")


# preview19 / preview20 (2026-11-03): the main mod's P90 with its ring sight (held like a pistol, so modelled upside
# down: `upright`) and Post-93's PS90 Carbine (rifle-held, upright), each bare and fitted out at one scale from the
# bare gun's camera (`centre_on_assembled`), seen from the gun's left (lights side) and mirrored back by
# make_workshop_art.py. The P90 family's magazine, mount and SP90 are the main mod's (moved 2026-11-03).
P90STD_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_P90.fbx")
P90_MAGS = os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_P90_magazines.fbx")
P90_PARTS = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_P90_parts.fbx")     # Post-93's
P90_PART_TEX = os.path.join(MAIN_MEDIA, "textures/weapons/GunsOfTienPost93")
P90_MAG = (P90_MAGS, "57x28Magazine50_P90", os.path.join(P90_PART_TEX, "57x28Magazine50_P90.png"), "magazine")
P90_MUZZLE = [(P90_PARTS, n, os.path.join(TEX, n + ".png"), "canon")
              for n in ("P90_Muzzle_Mount_Device", "P90_Suppressor")]
P90STD_BARE = [(P90STD_FBX, n, os.path.join(MAIN_TEX, "P90.png"), None)
               for n in ("P90_BODY", "P90_BOLT", "P90_HANDLE")] + [P90_MAG]
PS90_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_PS90.fbx")
PS90_BARE = [(PS90_FBX, n, os.path.join(TEX, "PS90.png"), None)
             for n in ("PS90_BODY", "PS90_BOLT", "PS90_HANDLE")] + [P90_MAG]
P90_VIEW, P90_SCALE, P90_SIZE = (-0.88, 0.32, -0.26), 0.5, (2400, 1500)
PS90_SCALE = 0.68                    # the PS90 with its SP90 is 0.15 longer
BOX_VIEW, BOX_SIZE = (-1.0, 0.0, 0.0), (800, 560)      # ammo box pictures: straight from the side


# 3.13.0 (2026-11-12): SR-25, TMP, Mk 11, Grozas
SR25_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_SR25.fbx")
GOM_AR15_TEX = os.path.join(GOM, "textures/weapons/firearms/assault_rifles/AR15.png")
KAC20 = (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_SR25_magazine.fbx"), "762x51Magazine20_SR25",
         os.path.join(GOM, "textures/weapons/magazines/assault_rifles/556x45Magazine20_STANAG.png"), "magazine")
TMP_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_TMP.fbx")
TMP_BARE = [(TMP_FBX, n, os.path.join(MAIN_TEX, "TMP.png"), p) for n, p in
            (("TMP_BODY", None), ("TMP_BOLT", None), ("TMP_HANDLE", None))] + [
    (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_TMP_magazines.fbx"), "9x19Magazine30_TMP",
     os.path.join(MAIN_TEX, "9x19Magazine30_TMP.png"), "magazine")]
RAILS_FBX = os.path.join(MAIN_MEDIA, "models_X/weapons/parts/GunsOfTien_rails.fbx")
TMP_VIEW, TMP_SCALE, TMP_SIZE = (-0.88, 0.32, -0.26), 0.5, (2400, 1500)

# preview45 / preview46, the Makarov release (2026-11-26; one page per mod): the main mod's Skorpion vz. 82 with its 24-round magazine and
# Post-93's PP-91 Kedr with its 30, both with their stocks open, from the TMP's side (their left, so the Skorpion's
# selector and the Kedr's cocking handle face the camera after make_workshop_art.py mirrors them back), one scale
SKORPION_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_SKORPION.fbx")
SKORPION_OPEN = [(SKORPION_FBX, n, os.path.join(MAIN_TEX, "SKORPION.png"), None) for n in
                 ("SKORPION_BODY", "SKORPION_BOLT", "SKORPION_STOCK_DEPLOYED")] + [
    (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_SKORPION_magazines.fbx"),
     "9x18Magazine24_SKORPION", os.path.join(MAIN_TEX, "9x18Magazine24_SKORPION.png"), "magazine")]
KEDR_FBX = os.path.join(MEDIA, "models_X/weapons/firearms/GunsOfTienPost93_KEDR.fbx")
KEDR_OPEN = [(KEDR_FBX, n, os.path.join(TEX, "KEDR.png"), None) for n in
             ("KEDR_BODY", "KEDR_BOLT", "KEDR_STOCK_DEPLOYED")] + [
    (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_KEDR_magazines.fbx"),
     "9x18Magazine30_KEDR", os.path.join(TEX, "9x18Magazine30_KEDR.png"), "magazine")]
MAKAROV_SCALE, MAKAROV_SIZE = 0.56, (2400, 1500)
KIPARIS_SCALE = round(MAKAROV_SCALE * 590 / 517, 3)     # the Skorpion's 517 mm open (its spec's scale) to 590
# the same guns with their stocks folded (the Skorpion's 24, the Kedr's 20), for each mod's own page
SKORPION_FOLDED = [(f, "SKORPION_STOCK_FOLDED" if n == "SKORPION_STOCK_DEPLOYED" else n, t, p)
                   for f, n, t, p in SKORPION_OPEN]
KEDR_FOLDED = [(f, {"KEDR_STOCK_DEPLOYED": "KEDR_STOCK_FOLDED", "9x18Magazine30_KEDR": "9x18Magazine20_KEDR"}.get(n, n),
                t.replace("9x18Magazine30_KEDR", "9x18Magazine20_KEDR"), p) for f, n, t, p in KEDR_OPEN]
MK11_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_MK11.fbx")
SCAR_PARTS = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_SCAR_parts.fbx")
GROZA_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_GROZA.fbx")
GROZA_TEX = os.path.join(TEX, "GROZA.png")
GROZA_VIEW, GROZA_SCALE, GROZA_SIZE = (0.92, 0.3, -0.16), 0.6, (2400, 1200)


def groza(body, mag_geo, mag_tex, mag_point, extra=()):
    """A Groza as its item script draws it: body, the carrier, GoM's magazine at our size (`_GoT`), more parts."""
    return [(GROZA_FBX, body, GROZA_TEX, None), (GROZA_FBX, "GROZA_BOLT", GROZA_TEX, None),
            (GOM_AK_MAGS, mag_geo, os.path.join(GOM, "textures/weapons/magazines/assault_rifles/%s.png" % mag_tex),
             mag_point, RPK_SCALE)] + list(extra)


def f2000(gun, body="", rails=False):
    """An F2000 as its item script draws it: body (`_FD` = the Tactical's sights folded), chute door and handle at the
    origin, GoM's STANAG 30 at our size; the Tactical's side rail sections."""
    fbx = os.path.join(POST_FIRE, "GunsOfTienPost93_%s.fbx" % gun)
    tex = os.path.join(TEX, gun + ".png")
    out = [(fbx, gun + "_BODY" + body, tex, None), (fbx, gun + "_BOLT", tex, None), (fbx, gun + "_HANDLE", tex, None),
           (os.path.join(GOM, "models_X/weapons/magazines/assault_rifles.fbx"), "556x45Magazine30_STANAG",
            os.path.join(GOM, "textures/weapons/magazines/assault_rifles/556x45Magazine30_STANAG.png"), "magazine",
            round(0.000603 / 0.00065, 4))]   # STANAG_GOT_SCALE (defined further down)
    if rails:
        out += [(fbx, gun + "_RAIL_LEFT", tex, "rail_left"), (fbx, gun + "_RAIL_RIGHT", tex, "rail_right")]
    return out


def m17(gun, mag):
    fbx = os.path.join(POST_FIRE, "GunsOfTienPost93_%s.fbx" % gun)
    return [(fbx, gun + "_BODY", os.path.join(TEX, gun + ".png"), None),
            (fbx, gun + "_SLIDE", os.path.join(TEX, gun + ".png"), None),
            (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M17_magazines.fbx"), mag,
             os.path.join(TEX, mag + ".png"), None)]


GOM_M4A1_TEX = os.path.join(GOM, "textures/weapons/firearms/assault_rifles/M4A1.png")
FS_MAGS = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_FIVESEVEN_%s.fbx")


def ar57(gun, body=""):
    """An AR-57 as its item script draws it: body (`_FD` = sights folded), bolt and handle at the origin, GoM's M4
    stock at its point, the P90's magazine on top."""
    fbx = os.path.join(POST_FIRE, "GunsOfTienPost93_%s.fbx" % gun)
    return [(fbx, gun + "_BODY" + body, GOM_M4A1_TEX, None), (fbx, gun + "_BOLT", GOM_M4A1_TEX, None),
            (fbx, gun + "_HANDLE", GOM_M4A1_TEX, None), (fbx, gun + "_STOCK", GOM_M4A1_TEX, "stock"),
            (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_P90_magazines.fbx"),
             "57x28Magazine50_P90", os.path.join(MAIN_MEDIA, "textures/weapons/GunsOfTienPost93/57x28Magazine50_P90.png"),
             "magazine")]


def banshee(gun, body, mag):
    """A Banshee Mk57: body, bolt, the stock out, a Five-seveN magazine (`magazines` file) or the drum."""
    fbx = os.path.join(POST_FIRE, "GunsOfTienPost93_%s.fbx" % gun)
    tex = os.path.join(TEX, gun + ".png")
    return [(fbx, gun + "_BODY" + body, tex, None), (fbx, gun + "_BOLT", tex, None),
            (fbx, gun + "_STOCK", tex, "stock"),
            (FS_MAGS % ("drum" if "55" in mag else "magazines"), mag, os.path.join(TEX, mag + ".png"), "magazine")]


def gom_part(cat, name, point, tex=None):
    """tex: the texture's name when it is not the node's (GoM's two bipod nodes share bipods/Bipod.png)."""
    return (os.path.join(GOM, "models_X/weapons/parts/%s.fbx" % cat),
            name, os.path.join(GOM, "textures/weapons/parts/%s/%s.png" % (cat, tex or name)), point)


# 3.15.0 (2026-11-14): Post-93's HK416 and HK416 .22 Quad Rail Pistol (preview27) and HK417s (preview28), one view
# and scale for all four, so the .22 shows its real size beside the rifle. All four are drawn at GoM's size with its AR15 texture and GoM's parts at scale 1, as their
# item scripts draw them: the sight body the fitted optic picks (IronSights.lua: `_RD` red dot, `_FD` magnified),
# bolt, charging handle and markings at the origin, the stock deployed. The .22 is held like a pistol, modelled
# upside down (`upright`).
HK416_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_HK416.fbx")
HK417_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_HK417.fbx")
HK22_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_HK416QR22.fbx")
HK_MARKS = os.path.join(TEX, "HK416_MARKINGS.png")
HK_SCALE, HK_SIZE = 1.1, (2400, 1000)


def hk(fbx, gun, body, stock=True):
    """An HK416 / HK417 / .22 body as its item script draws it (`gun` names the nodes, `body` the sight state)."""
    tex = GOM_AR15_TEX if gun == "HK416QR22" else os.path.join(TEX, gun + ".png")
    nodes = [(gun + "_BODY" + body, tex, None), (gun + "_BOLT", tex, None),
             (gun + "_CHARGING_HANDLE", tex, None), (gun + "_MARKINGS", HK_MARKS, None)]
    if stock:
        nodes.append((gun + "_STOCK", tex, "stock"))
    return [(fbx, n, t, p) for n, t, p in nodes]


HK417_MAG20 = (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_HK417_magazines.fbx"),
               "762x51Magazine20_HK417", os.path.join(TEX, "HK417_MAG.png"), "magazine")
SCARH_MUZZLE = [(SCAR_PARTS, n, os.path.join(TEX, n + ".png"), "canon")
                for n in ("SCARH_Muzzle_Mount_Device", "SCARH_Suppressor")]


# 3.17.0 (2026-11-20): the SVU (preview31) and the SV-98 / SV-99 (preview32). The SVU draws its sights-folded body
# under an optic (SVU.lua), GoM's SVD magazine through its `_GoT` model (scale 0.9102) and GoM's AK mount on
# `rail_up`; the SV-98's and SV-99's rails are part of their bodies, their bolts at the origin / at `bolt_lock`.
SVU_FBX = os.path.join(MAIN_FIRE, "GunsOfTien_SVU.fbx")
SVU_TEX = os.path.join(MAIN_TEX, "SVU.png")
SV98_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_SV98.fbx")
SV99_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_SV99.fbx")
SV_SCALE, SV_SIZE = 0.98, (2400, 1000)


def sv99(prefix, scope):
    tex = os.path.join(TEX, prefix + ".png")
    return [(SV99_FBX, prefix + "_BODY", tex, None), (SV99_FBX, prefix + "_BOLT", tex, "bolt_lock"),
            (SV99_FBX, prefix + "_BIPOD_FOLDED", tex, None),
            (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_SV99_magazines.fbx"),
             "22LRMagazine5_SV99", os.path.join(TEX, "22LRMagazine5_SV99.png"), "magazine"),
            gom_part("scopes", scope, "scope")]


# 3.23.0 (2026-11-24): the 9A-91 and VSK-94 (preview42), as their item scripts draw them: body, carrier, the 9A-91's
# stock deployed on `stock`, the 20-round magazine, the 9x39mm mount device and can on `canon`, GoM's AK mount drawn
# as our low bracket (A91 build: build_ak_mount) on `rail_up` with GoM's optic on `scope`
A91_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_9A91.fbx")
A91_TEX = os.path.join(TEX, "9A91.png")
A91_PARTS = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_9A91_parts.fbx")
A91_SCALE, A91_SIZE = 0.98, (2400, 1000)


def a91(body, scope, stock=True):
    parts = [(A91_FBX, body, A91_TEX, None), (A91_FBX, "9A91_BOLT", A91_TEX, None),
             (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_9A91_magazines.fbx"),
              "9x39Magazine20_9A91", os.path.join(TEX, "9x39Magazine20_9A91.png"), "magazine"),
             (A91_PARTS, "9A91_Muzzle_Mount_Device", os.path.join(TEX, "9A91_Suppressor.png"), "canon"),
             (A91_PARTS, "9A91_Suppressor", os.path.join(TEX, "9A91_Suppressor.png"), "canon"),
             (A91_PARTS, "9A91_AK_Mount", os.path.join(TEX, "9A91_AK_Mount.png"), "rail_up"),
             gom_part("scopes", scope, "scope")]
    if stock:
        parts.append((A91_FBX, "9A91_STOCK_DEPLOYED", A91_TEX, "stock"))
    return parts


# 3.25.0 (2026-11-25): the A-91M 39 and A-91M 54 Prototype (preview43), as their item scripts draw them: body (the
# launcher's leaf folded), bolt, magazine (GoM's AK-47 30 at our size / the 20-round SV-98 one), the handle's rail
# with GoM's optic on `scope`
def a91m(gun, magazine, scope):
    fbx, tex = os.path.join(POST_FIRE, "GunsOfTienPost93_%s.fbx" % gun), os.path.join(TEX, gun + ".png")
    return [(fbx, gun + "_BODY", tex, None), (fbx, gun + "_BOLT", tex, None), magazine,
            (fbx, gun + "_RAIL_UP", tex, "rail_up"), gom_part("scopes", scope, "scope")]


# 2026-11-28: the PP-19 Bizon family (Post-93's Bizon preview), as their item scripts draw them, at the points the
# generator resolved (gen_post93_guns.py bizon() writes post93/bizon_model_points.json): body, bolt, the stock open,
# the standard magazine, GoM's AK mount on `rail_up` with an optic on `scope` (the -2-07 with a laser on its right
# rail, the side this view shows), the Vityaz with GoM's bottom rail and a foregrip
BIZON_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_BIZON.fbx")
BIZON_TEX = os.path.join(TEX, "BIZON.png")
BIZON_MAGS_FBX = os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_BIZON_magazines.fbx")
GOM_RAILS = os.path.join(GOM, "models_X/weapons/parts/rails.fbx")


def bizon(body, mag, at, scope, stock=None, ak_mount=True, extra=()):
    own = os.path.join(TEX, body.replace("_BODY", "") + ".png")
    parts = [(BIZON_FBX, body, own if body in ("BIZON207_BODY", "VITYAZ_BODY") else BIZON_TEX, None), (BIZON_FBX, "BIZON_BOLT", BIZON_TEX, None),
             (BIZON_MAGS_FBX, mag, os.path.join(TEX, mag + ".png"), at), gom_part("scopes", scope, "scope")]
    if stock:
        parts.append((BIZON_FBX, stock, BIZON_TEX, None))
    if ak_mount:
        parts.append((GOM_RAILS, "AK_Mount", os.path.join(GOM, "textures/weapons/parts/rails/AK_Mount.png"), "rail_up"))
    return parts + list(extra)


# 3.34.0 (2026-12-15): Post-93's 6.8x51mm guns (preview68), one view and scale. The M7 and M8 as their item scripts
# draw them under an optic (`_FD`: both sights folded, the rule for any optic since 2026-12-15), their magazine, the 6.8 mount and one of SIG's cans; the
# M250s with the bipod down, the stock out, the 100-round pouch and the belt's nine rounds (drawn at the origin, as
# render_m250.py does), the M250 under a red dot, the M250A1 under a scope
M7_PARTS_FBX = os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_M7_parts.fbx")
M7_PARTS_TEX = os.path.join(TEX, "M7_parts.png")
M250_BOX_FBX = os.path.join(POST_FIRE, "GunsOfTienPost93_M250_box.fbx")
M250_BOX_TEX = os.path.join(TEX, "68x51Box_M250.png")


def m68_can(short=False):
    return [(M7_PARTS_FBX, n, M7_PARTS_TEX, "canon")
            for n in ("68x51_Muzzle_Mount_Device", "SLX68_Suppressor" + ("_Short" if short else ""))]


def m7(gun, mag, short, stock, extra):
    fbx, tex = os.path.join(POST_FIRE, "GunsOfTienPost93_%s.fbx" % gun), os.path.join(TEX, gun + ".png")
    nodes = [("BODY_FD", None), ("BOLT", None), ("CHARGING_HANDLE", None)] + ([("STOCK", "stock")] if stock else [])
    return [(fbx, "%s_%s" % (gun, n), tex, at) for n, at in nodes] + [
        (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_M7_magazines.fbx"), mag, os.path.join(TEX, "M7_magazines.png"),
         "magazine")] + m68_can(short) + list(extra)


def m250(gun, sights, extra):
    fbx, tex = os.path.join(POST_FIRE, "GunsOfTienPost93_%s.fbx" % gun), os.path.join(TEX, gun + ".png")
    nodes = (("BODY_" + sights, None), ("BOLT", None), ("COVER", "cover"), ("BIPOD_DEPLOYED", None), ("STOCK", "stock"))
    return [(fbx, "%s_%s" % (gun, n), tex, at) for n, at in nodes] + [
        (M250_BOX_FBX, "68x51Box100_M250", M250_BOX_TEX, "box")] + [
        (M250_BOX_FBX, "68x51_M250_%d" % i, M250_BOX_TEX, None) for i in range(1, 10)] + list(extra)


# the 10/22's rail and optic points (models_ruger1022.txt; not in ruger1022_points.json)
R1022_TOP = {"rail_up": {"offset": [0.0, 0.0805, 0.0205]}, "scope": {"offset": [0.0, 0.0829, 0.0239]}}


def r1022(gun, mag):
    return [(os.path.join(MAIN_FIRE, "GunsOfTien_%s.fbx" % gun), gun + n, os.path.join(MAIN_TEX, gun + ".png"), None)
            for n in ("_BODY", "_BOLT")] + [
        (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_R1022_magazines.fbx"), mag,
         os.path.join(MAIN_TEX, "22LRMagazines_R1022.png"), "magazine")]


def sp101(gun, cylinder="READY"):
    return [(os.path.join(MAIN_FIRE, "GunsOfTien_%s.fbx" % gun), gun + n, os.path.join(MAIN_TEX, gun + ".png"), None)
            for n in ("_BODY", "_CYLINDER_" + cylinder, "_HAMMER_FIRED")]


GUNS = {
    "bizon": {"points": "post93/bizon_model_points.json", "points_key": "BIZON",
              "assembled": bizon("BIZON_BODY", "9x18Magazine64_BIZON", "magazine", "Kobra_Sight"),
              "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "bizon201": {"points": "post93/bizon_model_points.json", "points_key": "BIZON201",
                 "assembled": bizon("BIZON201_BODY", "9x19Magazine53_BIZON", "magazine", "EXPS3_Sight",
                                    stock="BIZON_STOCK_DEPLOYED"),
                 "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "bizon207": {"points": "post93/bizon_model_points.json", "points_key": "BIZON207",
                 "assembled": bizon("BIZON207_BODY", "762x25Magazine35_BIZON", "magazine_box", "ElcanX2_Scope",
                                    extra=[gom_part("pointers", "AimRight_Laser", "laser_right")]),
                 "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "vityaz": {"points": "post93/bizon_model_points.json", "points_key": "VITYAZ",
               "assembled": bizon("VITYAZ_BODY", "9x19Magazine30_VITYAZ", "magazine", "Aimpoint_Sight",
                                  stock="BIZON_STOCK_DEPLOYED", extra=[
                                      (GOM_RAILS, "Picatinny_Rail_Down",
                                       os.path.join(GOM, "textures/weapons/parts/rails/Picatinny_Rail.png"), "rail_down"),
                                      gom_part("foregrips", "MKC_Foregrip", "foregrip")]),
               "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "a91m": {"points": "post93/a91m_points.json", "points_key": "A91M",
             "assembled": a91m("A91M", (os.path.join(GOM, "models_X/weapons/magazines/assault_rifles.fbx"),
                                        "762x39Magazine30",
                                        os.path.join(GOM, "textures/weapons/magazines/assault_rifles/762x39Magazine30.png"),
                                        "magazine", 0.603 / 0.645), "Aimpoint_Sight"),
             "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    # the A-91M 39 with GoM's AK mount and PBS-1 on its canon (2026-11-26), for checking the can sits on the muzzle
    "a91m_pbs": {"points": "post93/a91m_points.json", "points_key": "A91M",
                 "assembled": a91m("A91M", (os.path.join(GOM, "models_X/weapons/magazines/assault_rifles.fbx"),
                                            "762x39Magazine30",
                                            os.path.join(GOM, "textures/weapons/magazines/assault_rifles/762x39Magazine30.png"),
                                            "magazine", 0.603 / 0.645), "Aimpoint_Sight") + [
                     gom_part("muzzles", "Muzzle_Mount_Device", "canon"),
                     gom_part("suppressors", "PBS-1_Suppressor", "canon")],
                 "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "a91mproto": {"points": "post93/a91m_proto_points.json", "points_key": "A91MPROTO",
                  "assembled": a91m("A91MPROTO", (
                      os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_SV98_magazine20.fbx"),
                      "762x54Magazine20_SV98", os.path.join(TEX, "762x54Magazine20_SV98.png"), "magazine"),
                      "ElcanX2_Scope"),
                  "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "9a91": {"points": "post93/a91_points.json", "points_key": "9A91",
             "assembled": a91("9A91_BODY", "Kobra_Sight"),
             "view": RIFLE_VIEW, "scale": A91_SCALE, "size": A91_SIZE},
    "vsk94": {"points": "post93/a91_points.json", "points_key": "VSK94",
              "assembled": a91("VSK94_BODY", "PSO1_Scope", stock=False),
              "view": RIFLE_VIEW, "scale": A91_SCALE, "size": A91_SIZE},
    # 2026-12-04: Post-93's AN-94 as its item script draws it: body, the charging handle forward, the stock deployed,
    # GoM's AK-74 30 at our size, GoM's AK mount (drawn as AN94_MOUNT) on `rail_up` with GoM's PSO-1 on `scope`
    "an94": {"points": "post93/an94_points.json", "points_key": "AN94",
             "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_AN94.fbx"), n, os.path.join(TEX, "AN94.png"), p)
                           for n, p in (("AN94_BODY", None), ("AN94_BOLT", None), ("AN94_STOCK", "stock"),
                                        ("AN94_MOUNT", "rail_up"))]
             + [(os.path.join(GOM, "models_X/weapons/magazines/assault_rifles.fbx"), "545x39Magazine30",
                 os.path.join(GOM, "textures/weapons/magazines/assault_rifles/545x39Magazine30.png"), "magazine",
                 0.603 / 0.645), gom_part("scopes", "PSO1_Scope", "scope")],
             "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    # 2026-12-06: Post-93's ASh-12 with its carrying handle and sights up, its own 20 at `magazine`, the 12.7x55 mount
    # with its compact can on `canon`, as the user's reference photos show it
    "ash12": {"points": "post93/ash12_points.json", "points_key": "ASH12",
              "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_ASH12.fbx"), n, os.path.join(TEX, "ASH12.png"),
                             None) for n in ("ASH12_BODY", "ASH12_BOLT")]
              + [(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_ASH12_magazines.fbx"),
                  "127x55Magazine20_ASH12", os.path.join(TEX, "ASH12_magazines.png"), "magazine")]
              + [(os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_ASH12_parts.fbx"), n,
                  os.path.join(TEX, "ASH12_parts.png"), "canon")
                 for n in ("ASH12_Muzzle_Mount_Device", "ASH12_Suppressor")],
              "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    # 2026-12-16 (preview69): Post-93's VKS with its can, bipod deployed, its 5 and GoM's PSO-1 (both iron sights folded
    # under it, the `_FD` body); the RSh-12 with the MTs-569 stock, the ASh-12's compact can on the 12.7x55 mount, GoM's
    # EXPS3 and Stub foregrip (modelled upside down as GoM's pistols: `upright`), one scale for both (the rifles')
    "vks": {"points": "post93/vks_points.json", "points_key": "VKS",
            "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_VKS.fbx"), n, os.path.join(TEX, "VKS.png"), p)
                          for n, p in (("VKS_BODY_FD", None), ("VKS_BOLT", None), ("VKS_BIPOD_DEPLOYED", None),
                                       ("VKS_SUPPRESSOR", "canon"))]
            + [(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_VKS_magazines.fbx"),
                "127x55Magazine5_VKS", os.path.join(TEX, "VKS.png"), "magazine"),
               gom_part("scopes", "PSO1_Scope", "scope")],
            "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "rsh12": {"points": "post93/rsh12_points.json", "points_key": "RSH12", "upright": True,
              "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_RSh12.fbx"), n, os.path.join(TEX, "RSh12.png"),
                             None) for n in ("RSH12_BODY", "RSH12_CYLINDER_READY", "RSH12_HAMMER_FIRED")]
              + [(os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_RSh12_stock.fbx"), "RSH12_STOCK",
                  os.path.join(TEX, "RSh12_Stock.png"), "stock")]
              + [(os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_ASH12_parts.fbx"), n,
                  os.path.join(TEX, "ASH12_parts.png"), "canon")
                 for n in ("ASH12_Muzzle_Mount_Device", "ASH12_Suppressor")]
              + [gom_part("scopes", "EXPS3_Sight", "scope"), gom_part("foregrips", "Stub_Foregrip", "foregrip")],
              "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    # 2026-12-19 (preview70): Post-93's F2000 family, GoM's STANAG 30 through its `_GoT` scale: the F2000 bare and with
    # GoM's M9 bayonet; the Tactical with its side rails, an EXPS3 (sights folded, `_FD`), SR-7 light and LRX-7 laser;
    # the F2000 with the LG1. One view and scale for the four.
    "f2000": {"points": "post93/f2000_points.json", "assembled": f2000("F2000"), "view": RIFLE_VIEW,
              "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "f2000bay": {"points": "post93/f2000_points.json",
                 "assembled": f2000("F2000") + [(os.path.join(GOM, "models_X/weapons/melee/M9_BAYONET.fbx"), "M9_BAYONET",
                                                 os.path.join(GOM, "textures/weapons/melee/M9_BAYONET.png"), "bayonet")],
                 "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "f2000tac": {"points": "post93/f2000tac_points.json",
                 "assembled": f2000("F2000TAC", "_FD", rails=True) + [
                     gom_part("scopes", "EXPS3_Sight", "scope"), gom_part("pointers", "SR7_Light", "light_left"),
                     gom_part("pointers", "LRX-7_Laser", "laser_right")],
                 "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "f2000gl": {"points": "post93/f2000gl_points.json", "assembled": f2000("F2000GL"), "view": RIFLE_VIEW,
                "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    # (preview71): the M17 with the 9mm mount (drawn slim, as on GoM's pistols) and GoM's Shh9, the M18 with SIG's 21;
    # modelled upside down as GoM's pistols (`upright`), magazines in the gun's space (no point)
    "m17": {"points": "post93/m17_points.json", "upright": True, "centre_on_assembled": True,
            "assembled": m17("M17", "9x19Magazine17_M17") + [
                gom_part("muzzles", "Muzzle_Mount_Device", "canon") + (0.55,),
                gom_part("suppressors", "Shh9_Suppressor", "canon")],
            "view": G21_VIEW, "scale": G21_SCALE, "size": G21_SIZE},
    "m18": {"points": "post93/m18_points.json", "upright": True, "centre_on_assembled": True,
            "assembled": m17("M18", "9x19Magazine21_M17"), "view": G21_VIEW, "scale": G21_SCALE, "size": G21_SIZE},
    # 2026-12-20 (preview72): Post-93's 5.7x28mm ARs at the HK416's view and scale, GoM's M4A1 texture: the AR-57 PDW
    # with an Aimpoint (sights folded, `_FD`), MKC foregrip and AimRight laser; the ULT Carbine bare; the Banshee
    # Mk57 5in with the Five-seveN's 20; the 8in with the drum, an EXPS3, a Stub foregrip and an SR-7.
    "ar57": {"points": "post93/ar57_points.json",
             "assembled": ar57("AR57", "_FD") + [gom_part("scopes", "Aimpoint_Sight", "scope"),
                                                 gom_part("foregrips", "MKC_Foregrip", "foregrip"),
                                                 gom_part("pointers", "AimRight_Laser", "laser_right")],
             "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    "ar57ultc": {"points": "post93/ar57ultc_points.json", "assembled": ar57("AR57ULTC"),
                 "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    "banshee5": {"points": "post93/banshee5_points.json", "assembled": banshee("BANSHEE5", "", "57x28Magazine20_FIVESEVEN"),
                 "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    "banshee8": {"points": "post93/banshee8_points.json",
                 "assembled": banshee("BANSHEE8", "_FD", "57x28Magazine55_FIVESEVEN") + [
                     gom_part("scopes", "EXPS3_Sight", "scope"), gom_part("foregrips", "Stub_Foregrip", "foregrip"),
                     gom_part("pointers", "SR7_Light", "light_left")],
                 "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    # (preview73): the P50 (pistol-held, modelled upside down: `upright`) with the P90's magazine, an Aimpoint and the
    # SP90 on its mount, and the Five-seveN with the 55-round drum, at the P90's view and one scale
    "p50": {"points": "post93/p50_points.json", "upright": True, "centre_on_assembled": True,
            "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_P50.fbx"), "P50_" + n, os.path.join(TEX, "P50.png"), None)
                          for n in ("BODY", "BOLT", "HANDLE")] + [P90_MAG] + P90_MUZZLE + [
                gom_part("scopes", "Aimpoint_Sight", "scope")],
            "view": P90_VIEW, "scale": P90_SCALE, "size": P90_SIZE},
    "fiveseven_drum": {"points": "post93/fiveseven_points.json", "upright": True, "centre_on_assembled": True,
                       "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_FIVESEVEN.fbx"), n,
                                      os.path.join(TEX, "FIVESEVEN.png"), None)
                                     for n in ("FIVESEVEN_BODY", "FIVESEVEN_SLIDE")] + [
                           (FS_MAGS % "drum", "57x28Magazine55_FIVESEVEN",
                            os.path.join(TEX, "57x28Magazine55_FIVESEVEN.png"), None)],
                       "view": P90_VIEW, "scale": P90_SCALE, "size": P90_SIZE},
    # 2026-12-10: Post-93's Mk 14 EBR fitted out as preview25's Mk 11: the stock pulled out, GoM's M14 20 at the
    # model script's 0.945, the SOCOM762-RC on `canon`, GoM's LR10X, bipod and laser on its integrated rails
    "m7": {"points": "post93/m7_points.json", "points_key": "M7",
           "assembled": m7("M7", "68x51Magazine20_M7", False, True, [
               gom_part("scopes", "Aimpoint_Sight", "scope"), gom_part("foregrips", "MKC_Foregrip", "foregrip")]),
           "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "m8": {"points": "post93/m7_points.json", "points_key": "M8",
           "assembled": m7("M8", "68x51Magazine25_M7", True, False, [gom_part("scopes", "EXPS3_Sight", "scope")]),
           "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "m250": {"points": "post93/m250_points.json", "points_key": "M250",
             "assembled": m250("M250", "FD", [gom_part("scopes", "Aimpoint_Sight", "scope")]),
             "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": (2400, 1300)},
    "m250a1": {"points": "post93/m250_points.json", "points_key": "M250A1",
               "assembled": m250("M250A1", "FD", m68_can() + [gom_part("scopes", "TA28_Scope", "scope")]),
               "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": (2400, 1300)},
    "mk14": {"points": "post93/mk14_points.json", "points_key": "MK14",
             "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_MK14.fbx"), n, os.path.join(TEX, "MK14.png"), p)
                           for n, p in (("MK14_BODY", None), ("MK14_BOLT", None), ("MK14_STOCK", "stock"))]
             + [(os.path.join(GOM, "models_X/weapons/magazines/battle_rifles.fbx"), "762x51Magazine20_M14",
                 os.path.join(GOM, "textures/weapons/magazines/battle_rifles/762x51Magazine20_M14.png"), "magazine",
                 0.945)]
             + [(SCAR_PARTS, n, os.path.join(TEX, n + ".png"), "canon")
                for n in ("SCARH_Muzzle_Mount_Device", "SCARH_Suppressor")]
             + [gom_part("scopes", "LR10X_Scope", "scope"), gom_part("bipods", "Bipod_Deployed", "bipod", "Bipod"),
                gom_part("pointers", "AimRight_Laser", "laser_right")],
             "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    # 2026-12-10: Post-93's Saiga-12K with the stock out, MD Arms' 20-round drum, its AK side mount (SAIGA12_MOUNT on
    # `rail_up`) with GoM's Kobra on `scope`
    "saiga12": {"points": "post93/saiga12_points.json", "points_key": "SAIGA12",
                "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_SAIGA12.fbx"), n,
                               os.path.join(TEX, "SAIGA12.png"), p)
                              for n, p in (("SAIGA12_BODY", None), ("SAIGA12_BOLT", None), ("SAIGA12_STOCK", "stock"),
                                           ("SAIGA12_MOUNT", "rail_up"))]
                + [(os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_SAIGA12_magazines.fbx"),
                    "12GMagazine20_SAIGA12", os.path.join(TEX, "SAIGA12_drum.png"), "magazine"),
                   gom_part("scopes", "Kobra_Sight", "scope")],
                "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "svu": {"points": "svu_points.json",
            "assembled": [(SVU_FBX, "SVU_FD_BODY", SVU_TEX, None), (SVU_FBX, "SVU_BOLT", SVU_TEX, None),
                          (os.path.join(GOM, "models_X/weapons/magazines/semi_rifles.fbx"), "762x54Magazine10_SVD",
                           os.path.join(GOM, "textures/weapons/magazines/semi_rifles/762x54Magazine10_SVD.png"),
                           "magazine", 0.9102),
                          gom_part("rails", "AK_Mount", "rail_up"), gom_part("scopes", "PSO1_Scope", "scope")],
            "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "sv98": {"points": "post93/sv98_points.json",
             "assembled": [(SV98_FBX, n, os.path.join(TEX, "SV98.png"), None)
                           for n in ("SV98_BODY", "SV98_BOLT", "SV98_BIPOD_DEPLOYED")] + [
                 (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_SV98_magazines.fbx"),
                  "762x54Magazine10_SV98", os.path.join(TEX, "762x54Magazine10_SV98.png"), "magazine"),
                 gom_part("scopes", "PSO1_Scope", "scope")],
             "view": RIFLE_VIEW, "scale": SV_SCALE, "size": SV_SIZE},
    "sv99": {"points": "post93/sv99_points.json", "points_key": "SV99", "assembled": sv99("SV99", "LR4X_Scope"),
             "view": RIFLE_VIEW, "scale": SV_SCALE, "size": SV_SIZE},
    # preview27: the HK416 with an EXPS3 (rear sight folded), MKC foregrip, AimRight laser, AR mount + MKI and a
    # STANAG 30; the HK417 Battle Rifle with an Aimpoint, MKC and AimRight; the Sniper with an LR10X (both sights
    # folded), bipod and the SCAR-H's mount + SOCOM762-RC; both HK417s with H&K's 20; lasers on the right rail, the side this view shows (game space: -x)
    "hk416": {"points": "post93/hk416_points.json",
              "assembled": hk(HK416_FBX, "HK416", "_FD") + [
                  (os.path.join(GOM, "models_X/weapons/magazines/assault_rifles.fbx"), "556x45Magazine30_STANAG",
                   os.path.join(GOM, "textures/weapons/magazines/assault_rifles/556x45Magazine30_STANAG.png"),
                   "magazine"),
                  gom_part("muzzles", "Muzzle_Mount_Device", "canon"), gom_part("suppressors", "MKI_Suppressor", "canon"),
                  gom_part("scopes", "EXPS3_Sight", "scope"), gom_part("foregrips", "MKC_Foregrip", "foregrip"),
                  gom_part("pointers", "AimRight_Laser", "laser_right")],
              "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    "hk417": {"points": "post93/hk417_points.json", "points_key": "HK417",
              "assembled": hk(HK417_FBX, "HK417", "_FD") + [HK417_MAG20] + [
                  gom_part("scopes", "Aimpoint_Sight", "scope"), gom_part("foregrips", "MKC_Foregrip", "foregrip"),
                  gom_part("pointers", "AimRight_Laser", "laser_right")],
              "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    "hk417s": {"points": "post93/hk417_points.json", "points_key": "HK417S",
               "assembled": [(f, n.replace("HK417_BODY", "HK417S_BODY"), t, p)
                             for f, n, t, p in hk(HK417_FBX, "HK417", "_FD")] + [HK417_MAG20] + SCARH_MUZZLE + [
                   gom_part("scopes", "LR10X_Scope", "scope"), gom_part("bipods", "Bipod_Deployed", "bipod", "Bipod"),
                   gom_part("pointers", "AimRight_Laser", "laser_right")],
               "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    # preview28: the .22 pistol with an Aimpoint (the clamped-on rear sight off: `_RD`), MKC foregrip, AimRight and
    # H&K's 20-round magazine
    "hk416qr22": {"points": "post93/hk416_22_points.json", "points_key": "HK416QR22", "upright": True,
                  "assembled": hk(HK22_FBX, "HK416QR22", "_FD", stock=False) + [
                      (os.path.join(MEDIA, "models_X/weapons/magazines/GunsOfTienPost93_HK416_22_magazines.fbx"),
                       "22LRMagazine20_HK416", os.path.join(TEX, "HK416_22_MAG.png"), "magazine"),
                      gom_part("scopes", "Aimpoint_Sight", "scope"), gom_part("foregrips", "MKC_Foregrip", "foregrip"),
                      gom_part("pointers", "AimRight_Laser", "laser_right")],
                  "view": RIFLE_VIEW, "scale": HK_SCALE, "size": HK_SIZE},
    "sr25": {"points": "sr25_points.json",
             "assembled": [(SR25_FBX, n, GOM_AR15_TEX, pt) for n, pt in
                           (("SR25_BODY", None), ("SR25_BOLT", None), ("SR25_CHARGING_HANDLE", None),
                            ("SR25_BIPOD_DEPLOYED", "integrated_bipod"))] + [KAC20],
             "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "tmp": {"points": "tmp_points.json", "assembled": TMP_BARE, "upright": True, "centre_on_assembled": True,
            "view": TMP_VIEW, "scale": TMP_SCALE, "size": TMP_SIZE},
    "skorpion": {"points": "skorpion_points.json", "assembled": SKORPION_OPEN, "upright": True,
                 "centre_on_assembled": True, "view": TMP_VIEW, "scale": MAKAROV_SCALE, "size": MAKAROV_SIZE},
    "kedr": {"points": "post93/kedr_points.json", "assembled": KEDR_OPEN, "upright": True,
             "centre_on_assembled": True, "view": TMP_VIEW, "scale": MAKAROV_SCALE, "size": MAKAROV_SIZE},
    "skorpion_folded": {"points": "skorpion_points.json", "assembled": SKORPION_FOLDED, "upright": True,
                        "centre_on_assembled": True, "view": TMP_VIEW, "scale": MAKAROV_SCALE, "size": MAKAROV_SIZE},
    "kedr_folded": {"points": "post93/kedr_points.json", "assembled": KEDR_FOLDED, "upright": True,
                    "centre_on_assembled": True, "view": TMP_VIEW, "scale": MAKAROV_SCALE, "size": MAKAROV_SIZE},
    "tmp_fitted": {
        "points": "tmp_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": TMP_BARE + [(RAILS_FBX, "TMP_RAIL_" + s, os.path.join(MAIN_TEX, "Rails.png"), "rail_" + s.lower())
                                 for s in ("UP", "LEFT", "RIGHT")] + [
            gom_part("scopes", "Aimpoint_Sight", "scope"), gom_part("pointers", "SR7_Light", "light_left"),
            gom_part("pointers", "LRX-7_Laser", "laser_right")] + [
            (SMG9_PARTS, n, os.path.join(SMG9_TEX, n + ".png"), "canon", round(0.000603 / 0.00072, 4))
            for n in ("SMG9_Muzzle_Mount_Device", "Mk9_Suppressor")],
        "view": TMP_VIEW, "scale": TMP_SCALE, "size": TMP_SIZE,
    },
    "mk11": {"points": "post93/mk11_points.json",
             "assembled": [(MK11_FBX, n, GOM_AR15_TEX, None) for n in ("MK11_BODY", "MK11_BOLT", "MK11_CHARGING_HANDLE")]
             + [KAC20] + [(SCAR_PARTS, n, os.path.join(TEX, n + ".png"), "canon")
                          for n in ("SCARH_Muzzle_Mount_Device", "SCARH_Suppressor")] + [
                 gom_part("scopes", "LR10X_Scope", "scope"), gom_part("bipods", "Bipod_Deployed", "bipod", "Bipod"),
                 gom_part("pointers", "AimRight_Laser", "laser_right")],
             "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE},
    "groza1": {"points": "post93/groza_points.json",
               "assembled": groza("GROZA_BODY", "762x39Magazine30", "762x39Magazine30", "magazine_762x39", [
                   (GROZA_FBX, "GROZA_RAIL_UP", GROZA_TEX, "rail_up"), gom_part("scopes", "Kobra_Sight", "scope")]),
               "view": GROZA_VIEW, "scale": GROZA_SCALE, "size": GROZA_SIZE},
    "grozagl": {"points": "post93/groza_points.json",
                "assembled": groza("GROZAGL_BODY", "762x39Magazine30", "762x39Magazine30", "magazine_762x39"),
                "view": GROZA_VIEW, "scale": GROZA_SCALE, "size": GROZA_SIZE},
    "groza2": {"points": "post93/groza_points.json",
               "assembled": groza("GROZA2_BODY", "545x39Magazine30", "545x39Magazine30", "magazine_545x39"),
               "view": GROZA_VIEW, "scale": GROZA_SCALE, "size": GROZA_SIZE},
    "groza4": {"points": "post93/groza_points.json",
               "assembled": groza("GROZA4_BODY", "9x39Magazine20", "9x39Magazine20", "magazine", [
                   (os.path.join(MEDIA, "models_X/weapons/parts/GunsOfTienPost93_GROZA_parts.fbx"), "GROZA_Suppressor",
                    os.path.join(TEX, "GROZA_Suppressor.png"), "canon"),
                   (GROZA_FBX, "GROZA_RAIL_UP", GROZA_TEX, "rail_up"), gom_part("scopes", "LR4X_Scope", "scope")]),
               "view": GROZA_VIEW, "scale": GROZA_SCALE, "size": GROZA_SIZE},
    "p90std": {"points": "p90std_points.json", "assembled": P90STD_BARE, "upright": True, "centre_on_assembled": True,
               "view": P90_VIEW, "scale": P90_SCALE, "size": P90_SIZE},
    "p90std_fitted": {
        "points": "p90std_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": P90STD_BARE + [(P90STD_FBX, "P90_RAIL_" + s, os.path.join(MAIN_TEX, "P90.png"), "rail_" + s.lower())
                                    for s in ("LEFT", "RIGHT")] + [      # no SP90: Post-93's (the main mod's page)
            gom_part("pointers", "SR7_Light", "light_left"), gom_part("pointers", "AimRight_Laser", "laser_right")],
        "view": P90_VIEW, "scale": P90_SCALE, "size": P90_SIZE,
    },
    "ps90": {"points": "post93/ps90_points.json", "assembled": PS90_BARE, "centre_on_assembled": True,
             "view": P90_VIEW, "scale": PS90_SCALE, "size": P90_SIZE},
    "ps90_fitted": {
        "points": "post93/ps90_points.json", "centre_on_assembled": True,
        "assembled": PS90_BARE + P90_MUZZLE + [
            gom_part("scopes", "Aimpoint_Sight", "scope"), gom_part("pointers", "SR7_Light", "light_left"),
            gom_part("pointers", "AimRight_Laser", "laser_right"), gom_part("foregrips", "MKC_Foregrip", "foregrip")],
        "view": P90_VIEW, "scale": PS90_SCALE, "size": P90_SIZE,
    },
    "glock21": {"points": "glock21_points.json", "assembled": G21_BARE, "upright": True, "centre_on_assembled": True,
                "view": G21_VIEW, "scale": G21_SCALE, "size": G21_SIZE},
    "glock21_fitted": {
        "points": "glock21_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": G21_BARE + [gom_part("rails", "Beretta_Mount", "rail_up"), gom_part("scopes", "PS1_Sight", "scope"),
                                 gom_part("pointers", "TL_Light", "underbarrel"),
                                 gom_part("muzzles", "Muzzle_Mount_Device", "canon"),
                                 gom_part("suppressors", "P45_Suppressor", "canon")],
        "view": G21_VIEW, "scale": G21_SCALE, "size": G21_SIZE,
    },
    "deagleauto": {"points": "post93/deagle_auto_points.json", "assembled": DEAGLEAUTO_BARE, "upright": True,
                   "centre_on_assembled": True, "view": G21_VIEW, "scale": G21_SCALE, "size": G21_SIZE},
    "deagleauto_fitted": {
        "points": "post93/deagle_auto_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": DEAGLEAUTO_BARE + [gom_part("scopes", "EXPS3_Sight", "scope_rail"),
                                        gom_part("foregrips", "Stub_Foregrip", "foregrip")],
        "view": G21_VIEW, "scale": G21_SCALE, "size": G21_SIZE},
    "deagleauto_drum": {"points": "post93/deagle_auto_points.json", "assembled": DEAGLEAUTO_BARE[:2] + DEAGLE_DRUM,
                        "upright": True, "centre_on_assembled": True, "view": G21_VIEW, "scale": G21_SCALE,
                        "size": G21_SIZE},
    "ppk": {"points": "ppk_points.json", "assembled": PPK_BARE, "upright": True, "centre_on_assembled": True,
            "view": G21_VIEW, "scale": PPK_SCALE, "size": G21_SIZE},
    "tt33": {"points": "tt_points.json", "assembled": TT33_BARE, "upright": True, "centre_on_assembled": True,
             "view": G21_VIEW, "scale": TT33_SCALE, "size": G21_SIZE},
    "ppsh41": {
        "points": "ppsh41_points.json",
        "assembled": [(PPSH41_FBX, n, os.path.join(MAIN_TEX, "PPSH41.png"), None) for n in ("PPSH41_BODY", "PPSH41_BOLT")] + [
            (PPSH41_MAGS, "762x25Drum71_PPSH41", os.path.join(MAIN_TEX, "762x25Drum71_PPSH41.png"), "magazine")],
        "view": RPK_VIEW, "scale": round(RPK_ORTHO * 843 / 1040, 3), "size": RPK_SIZE,
    },
    "makarov": {"points": "makarov_points.json", "assembled": MAKAROV_BARE, "upright": True,
                "centre_on_assembled": True, "view": G21_VIEW, "scale": MAKAROV_SCALE, "size": G21_SIZE},
    "m3": {
        "points": "m3_points.json",
        "assembled": [(M3_FBX, "M3_BODY", os.path.join(MAIN_TEX, "M3.png"), None),
                      (M3_FBX, "M3_STOCK", os.path.join(MAIN_TEX, "M3.png"), "stock"),
                      (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_M3_magazines.fbx"),
                       "45Magazine30_M3", os.path.join(MAIN_TEX, "45Magazine30_M3.png"), "magazine")],
        "view": RPK_VIEW, "scale": round(RPK_ORTHO * 757 / 1040, 3), "size": RPK_SIZE,
    },
    "colt635": {
        "points": "colt635_points.json",
        "assembled": [(os.path.join(MAIN_FIRE, "GunsOfTien_COLT635.fbx"), "COLT635_BODY", XM177_TEX, None),
                      (os.path.join(GOM, "models_X/weapons/firearms/XM177.fbx"), "XM177_BOLT", XM177_TEX, None),
                      (os.path.join(GOM, "models_X/weapons/firearms/XM177.fbx"), "XM177_STOCK", XM177_TEX, None),
                      (os.path.join(GOM, "models_X/weapons/firearms/AR15.fbx"), "AR15_CHARGING_HANDLE",
                       os.path.join(GOM, "textures/weapons/firearms/assault_rifles/AR15.png"), None),
                      (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_UZI_magazines.fbx"),
                       "9x19Magazine32_UZI", os.path.join(MAIN_TEX, "9x19Magazine32_UZI.png"), "magazine")],
        "view": RPK_VIEW, "scale": RPK_ORTHO, "size": RPK_SIZE,
    },
    "ac556": {
        "points": "ac556_points.json",
        "assembled": [(os.path.join(MAIN_FIRE, "GunsOfTien_AC556.fbx"), "AC556_BODY", MINI14_TEX, None),
                      (os.path.join(GOM, "models_X/weapons/firearms/MINI_14.fbx"), "MINI_14_BOLT", MINI14_TEX, None),
                      (os.path.join(GOM, "models_X/weapons/magazines/semi_rifles.fbx"), "223Magazine30_Mini14",
                       os.path.join(GOM, "textures/weapons/magazines/semi_rifles/223Magazine30_Mini14.png"),
                       "magazine")],
        "view": RPK_VIEW, "scale": RPK_ORTHO, "size": RPK_SIZE,
    },
    # 2026-12-22 (preview74 / preview75): the main mod's 10/22s (the Carbine with GoM's rail, LR4X and the 25; the
    # International bare with its 10) and its SP101s, one view and scale each; "sp101_22_open": crane out, speedloader
    "r1022": {"points": "ruger1022_points.json", "points_key": "R1022", "extra": R1022_TOP,
              "assembled": r1022("R1022", "22LRMagazine25_R1022") + [
                  (GOM_RAILS, "Picatinny_Rail_Up", os.path.join(GOM, "textures/weapons/parts/rails/Picatinny_Rail.png"),
                   "rail_up"), gom_part("scopes", "LR4X_Scope", "scope")],
              "view": RPK_VIEW, "scale": RPK_ORTHO, "size": RPK_SIZE},
    "r1022intl": {"points": "ruger1022_points.json", "points_key": "R1022INTL",
                  "assembled": r1022("R1022INTL", "22LRMagazine10_R1022"),
                  "view": RPK_VIEW, "scale": RPK_ORTHO, "size": RPK_SIZE},
    "sp101_2": {"points": "sp101_points.json", "points_key": "SP101_2", "assembled": sp101("SP101_2"),
                "upright": True, "view": G21_VIEW, "scale": PPK_SCALE, "size": G21_SIZE},
    "sp101_3": {"points": "sp101_points.json", "points_key": "SP101_3", "assembled": sp101("SP101_3"),
                "upright": True, "view": G21_VIEW, "scale": PPK_SCALE, "size": G21_SIZE},
    "sp101_22": {"points": "sp101_points.json", "points_key": "SP101_22", "assembled": sp101("SP101_22"),
                 "upright": True, "view": G21_VIEW, "scale": PPK_SCALE, "size": G21_SIZE},
    "sp101_22_open": {"points": "sp101_points.json", "points_key": "SP101_22",
                      "assembled": sp101("SP101_22", "OPEN"),
                      "upright": True, "view": G21_VIEW, "scale": PPK_SCALE, "size": G21_SIZE},
    "galil_arm": {
        "points": "galil_points.json", "points_key": "GALIL_ARM",
        "assembled": [(GALIL_FBX, "GALIL_ARM_BODY", GALIL_TEX, None), (GALIL_FBX, "GALIL_BOLT", GALIL_TEX, None),
                      (GALIL_FBX, "GALIL_STOCK", GALIL_TEX, "stock"),
                      (GALIL_FBX, "GALIL_BIPOD_DEPLOYED", GALIL_TEX, None), GALIL_35],
        "view": RPK_VIEW, "scale": RPK_ORTHO, "size": (2400, 1700),
    },
    "galil_sar": {
        "points": "galil_points.json", "points_key": "GALIL_SAR",
        "assembled": [(GALIL_FBX, "GALIL_SAR_BODY", GALIL_TEX, None), (GALIL_FBX, "GALIL_BOLT", GALIL_TEX, None),
                      (GALIL_FBX, "GALIL_STOCK", GALIL_TEX, "stock"), GALIL_35],
        "view": RPK_VIEW, "scale": RPK_ORTHO, "size": (2400, 1700),
    },
    "pkm": {
        "points": "pkm_points.json",
        "assembled": [(PKM_FBX, n, os.path.join(MAIN_TEX, "PKM.png"), None) for n in ("PKM_BODY", "PKM_BIPOD_DEPLOYED")]
        + [(os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_PKM_box.fbx"), "762x54Box100_PKM",
            os.path.join(MAIN_TEX, "762x54Box100_PKM.png"), "magazine")]
        + [(os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_PKM_box.fbx"), "762x54_PKM_%d" % i,
            os.path.join(MAIN_TEX, "762x54Box100_PKM.png"), None) for i in range(1, 10)],
        "view": RPK_VIEW, "scale": round(RPK_ORTHO * 1192 / 1040, 3), "size": (2400, 1800),
    },
    "kiparis": {
        "points": "kiparis_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": [(KIPARIS_FBX, n, os.path.join(MAIN_TEX, "KIPARIS.png"), None)
                      for n in ("KIPARIS_BODY", "KIPARIS_BOLT", "KIPARIS_STOCK_DEPLOYED")]
        + [(os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_KIPARIS_magazines.fbx"),
            "9x18Magazine20_KIPARIS", os.path.join(MAIN_TEX, "9x18Magazine20_KIPARIS.png"), "magazine")],
        "view": TMP_VIEW, "scale": KIPARIS_SCALE, "size": MAKAROV_SIZE,
    },
    # preview61 / 62 (2026-12-08): the Sa vz. 26 (stock open) and vz. 24 with their 32 at one scale (the Kiparis's view,
    # scaled to their 686 mm); the PM-63 with its stock out, foregrip down and its 25, and the APS with its
    # holster-stock on (583 and 540 mm, one scale)
    "sa26": {
        "points": "sa26_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": [(os.path.join(MAIN_FIRE, "GunsOfTien_SA26.fbx"), n, os.path.join(MAIN_TEX, "SA26.png"), None)
                      for n in ("SA26_BODY", "SA26_BOLT", "SA26_STOCK_DEPLOYED")]
        + [(os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_SA26_magazines.fbx"),
            "762x25Magazine32_SA26", os.path.join(MAIN_TEX, "762x25Magazine32_SA26.png"), "magazine")],
        "view": TMP_VIEW, "scale": round(KIPARIS_SCALE * 686 / 590, 3), "size": MAKAROV_SIZE,
    },
    "sa24": {
        "points": "sa26_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": [(os.path.join(MAIN_FIRE, "GunsOfTien_SA24.fbx"), "SA24_BODY", os.path.join(MAIN_TEX, "SA24.png"), None),
                      (os.path.join(MAIN_FIRE, "GunsOfTien_SA26.fbx"), "SA26_BOLT", os.path.join(MAIN_TEX, "SA26.png"), None),
                      (os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_SA26_magazines.fbx"),
                       "762x25Magazine32_SA26", os.path.join(MAIN_TEX, "762x25Magazine32_SA26.png"), "magazine")],
        "view": TMP_VIEW, "scale": round(KIPARIS_SCALE * 686 / 590, 3), "size": MAKAROV_SIZE,
    },
    "pm63": {
        "points": "pm63_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": [(os.path.join(MAIN_FIRE, "GunsOfTien_PM63.fbx"), n, os.path.join(MAIN_TEX, "PM63.png"), None)
                      for n in ("PM63_BODY", "PM63_SLIDE", "PM63_DEPLOYED")]
        + [(os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_PM63_magazines.fbx"),
            "9x18Magazine25_PM63", os.path.join(MAIN_TEX, "9x18Magazine15_PM63.png"), "magazine")],
        "view": TMP_VIEW, "scale": KIPARIS_SCALE, "size": MAKAROV_SIZE,
    },
    "aps": {
        "points": "aps_points.json", "upright": True, "centre_on_assembled": True,
        "assembled": [(os.path.join(MAIN_FIRE, "GunsOfTien_APS.fbx"), n, os.path.join(MAIN_TEX, "APS.png"), None)
                      for n in ("APS_BODY", "APS_SLIDE")]
        + [(os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_APS_magazines.fbx"), "9x18Magazine20_APS",
            os.path.join(MAIN_TEX, "9x18Magazine20_APS.png"), None),
           (os.path.join(MAIN_MEDIA, "models_X/weapons/parts/GunsOfTien_APS_Stock.fbx"), "APS_STOCK",
            os.path.join(MAIN_TEX, "APS_Stock.png"), "stock")],
        "view": TMP_VIEW, "scale": KIPARIS_SCALE, "size": MAKAROV_SIZE,
    },
    # the main mod's Uzis (preview10): (gun, stock folded, magazine)
    "uzi": {"uzi": ("UZI", True, "9x19Magazine32_UZI"), "view": UZI_VIEW, "scale": UZI_SCALE, "size": UZI_SIZE},
    "miniuzi": {"uzi": ("MINIUZI", False, "9x19Magazine20_UZI"), "view": UZI_VIEW, "scale": UZI_SCALE,
                "size": UZI_SIZE},
    "microuzi": {"uzi": ("MICROUZI", True, "9x19Magazine20_UZI"), "view": UZI_VIEW, "scale": UZI_SCALE,
                 "size": UZI_SIZE},
    # the main mod's M249 (preview9): bipod deployed, feed cover closed, the 200-round box and its belt
    "m249": {"m249": True, "view": M249_VIEW, "scale": M249_SCALE, "size": M249_SIZE},
    # fitted out: the SCAR-L with GoM's EXPS3, MKC foregrip, AR mount + MKI; the SCAR-H with GoM's Elcan and bipod,
    # its own mount device and SOCOM762-RC suppressor; stocks deployed
    # the bodies below are the ones the fitted optic picks in game (IronSights.lua: `_FD`, both sights folded under
    # any optic since 2026-12-15; before, `_RD` kept the front up under a red dot), the Vectors' from their own file
    "scarl": {
        "rifle": True, "points": "post93/scarl_points.json",
        "fbx": "GunsOfTienPost93_SCARL", "tex": "SCARL",
        "nodes": [("SCARL_BODY_FD", None, "GunsOfTienPost93_SCARL_Sights", "SCARL"), ("SCARL_BOLT", None),
                  ("SCAR_STOCK", "stock", "parts/GunsOfTienPost93_SCAR_parts", "SCAR_STOCK")],
        "gom_mag": ("magazines/assault_rifles", "556x45Magazine30_STANAG", "magazine"),
        "parts": [],
        "gom": [("scopes", "EXPS3_Sight", "scope"), ("foregrips", "MKC_Foregrip", "foregrip"),
                ("muzzles", "Muzzle_Mount_Device", "canon"), ("suppressors", "MKI_Suppressor", "canon")],
        "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE,
    },
    "scarh": {
        "rifle": True, "points": "post93/scarh_points.json",
        "fbx": "GunsOfTienPost93_SCARH", "tex": "SCARH",
        "nodes": [("SCARH_BODY_FD", None, "GunsOfTienPost93_SCARH_Sights", "SCARH"), ("SCARH_BOLT", None),
                  ("SCAR_STOCK", "stock", "parts/GunsOfTienPost93_SCAR_parts", "SCAR_STOCK")],
        "mag": ("GunsOfTienPost93_SCARH_magazines", "762x51Magazine20_SCARH", "magazine"),
        "parts": [("GunsOfTienPost93_SCAR_parts", "SCARH_Muzzle_Mount_Device"),
                  ("GunsOfTienPost93_SCAR_parts", "SCARH_Suppressor")],
        "gom": [("scopes", "ElcanX2_Scope", "scope"), ("bipods", "Bipod_Deployed", "bipod")],
        "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE,
    },
    # the MDRx .223 and .308 (preview22): rifles like the SCARs, the same view and scale (the .308 with its 20" barrel
    # and the SOCOM762-RC is about as long as the SCAR-H fitted out); the .223 with GoM's EXPS3, MKC foregrip, AR mount +
    # MKI and a STANAG 30 (at our size), the .308 with GoM's Elcan, its ALX legs deployed (their own texture; no
    # foregrip fits under them), the SCAR-H's mount + SOCOM762-RC and a PMAG 20; both with GoM's right Picatinny rail
    # (our M-LOK section) and a laser on it, the side this view shows
    "mdr223": {
        "rifle": True, "points": "post93/mdr223_points.json",
        "fbx": "GunsOfTienPost93_MDR223", "tex": "MDR223",
        "nodes": [("MDR223_BODY", None), ("MDR223_BOLT", None), ("MDR223_HANDLE", None),
                  ("MDR223_RAIL_RIGHT", "rail_right")],
        "gom_mag": ("magazines/assault_rifles", "556x45Magazine30_STANAG", "magazine"),
        "parts": [],
        "gom": [("scopes", "EXPS3_Sight", "scope"), ("foregrips", "MKC_Foregrip", "foregrip"),
                ("muzzles", "Muzzle_Mount_Device", "canon"), ("suppressors", "MKI_Suppressor", "canon"),
                ("pointers", "LRX-7_Laser", "laser_right")],
        "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE,
    },
    "mdr308": {
        "rifle": True, "points": "post93/mdr308_points.json",
        "fbx": "GunsOfTienPost93_MDR308", "tex": "MDR308",
        "nodes": [("MDR308_BODY", None), ("MDR308_BOLT", None), ("MDR308_HANDLE", None),
                  ("MDR308_RAIL_RIGHT", "rail_right"),
                  ("MDR308_BIPOD_DEPLOYED", "integrated_bipod", "GunsOfTienPost93_MDR308", "MDR308_BIPOD")],
        "mag": ("GunsOfTienPost93_PMAG_magazines", "762x51Magazine20_PMAG", "magazine"),
        "parts": [("GunsOfTienPost93_SCAR_parts", "SCARH_Muzzle_Mount_Device"),
                  ("GunsOfTienPost93_SCAR_parts", "SCARH_Suppressor")],
        "gom": [("scopes", "ElcanX2_Scope", "scope"), ("pointers", "AimRight_Laser", "laser_right")],
        "view": RIFLE_VIEW, "scale": RIFLE_SCALE, "size": RIFLE_SIZE,
    },
    # the UMPs (preview7): rifles like the SCARs, the same view, a scale for their length; one body file for both, each
    # with its own texture; stocks deployed, fitted out with GoM's MP5 accessories (no muzzle parts; the UMP45's P45
    # suppressor came after preview7)
    "ump45": {
        "rifle": True, "points": "post93/ump_points.json",
        "fbx": "GunsOfTienPost93_UMP", "tex": "UMP45",
        "nodes": [("UMP_BODY", None), ("UMP_BOLT", None), ("UMP_HANDLE", None),
                  ("UMP_STOCK", "stock", "parts/GunsOfTienPost93_UMP_parts", "UMP_STOCK")],
        "mag": ("GunsOfTienPost93_UMP_magazines", "45Magazine25_UMP", "magazine"),
        "parts": [],
        # the laser: the view shows the right side (after the mirror), where a light on the left rail would be hidden
        "gom": [("scopes", "Aimpoint_Sight", "scope"), ("pointers", "AimRight_Laser", "laser_right")],
        "view": RIFLE_VIEW, "scale": UMP_SCALE, "size": UMP_SIZE,
    },
    "ump9": {
        "rifle": True, "points": "post93/ump_points.json",
        "fbx": "GunsOfTienPost93_UMP", "tex": "UMP9",
        "nodes": [("UMP_BODY", None), ("UMP_BOLT", None), ("UMP_HANDLE", None),
                  ("UMP_STOCK", "stock", "parts/GunsOfTienPost93_UMP_parts", "UMP_STOCK")],
        "mag": ("GunsOfTienPost93_UMP_magazines", "9x19Magazine30_UMP", "magazine"),
        "parts": [],
        "gom": [("scopes", "EXPS3_Sight", "scope"), ("foregrips", "MKC_Foregrip", "foregrip")],
        "view": RIFLE_VIEW, "scale": UMP_SCALE, "size": UMP_SIZE,
    },
    # the KRISS Vectors (preview15): laid out like the UMPs, from the upright nodes with each gun's texture (the 9mm's
    # turned VECTOR9_* nodes match them in outline, render_vector.py), stocks deployed, fitted out with GoM's
    # accessories; the .45's laser on GoM's right Picatinny Rail (the side the view shows after the mirror)
    "vector45": {
        "rifle": True, "points": "post93/vector_points.json",
        "fbx": "GunsOfTienPost93_VECTOR", "tex": "VECTOR45",
        "nodes": [("VECTOR_BODY", None), ("VECTOR_BOLT", None), ("VECTOR_HANDLE", None),
                  ("VECTOR_RAIL_RIGHT", "rail_right"),
                  ("VECTOR_STOCK", "stock", "parts/GunsOfTienPost93_VECTOR_parts", "VECTOR45_STOCK")],
        "mag": ("GunsOfTienPost93_VECTOR_magazines", "45Magazine30_VECTOR", "magazine"),
        "parts": [],
        "gom": [("scopes", "Aimpoint_Sight", "scope"), ("pointers", "AimRight_Laser", "laser_right")],
        "view": RIFLE_VIEW, "scale": UMP_SCALE, "size": UMP_SIZE,
    },
    "vector9": {
        "rifle": True, "points": "post93/vector_points.json",
        "fbx": "GunsOfTienPost93_VECTOR", "tex": "VECTOR9",
        "nodes": [("VECTOR_BODY", None), ("VECTOR_BOLT", None), ("VECTOR_HANDLE", None),
                  ("VECTOR_STOCK", "stock", "parts/GunsOfTienPost93_VECTOR_parts", "VECTOR9_STOCK")],
        "mag": ("GunsOfTienPost93_VECTOR_magazines", "9x19Magazine33_VECTOR", "magazine"),
        "parts": [],
        "gom": [("scopes", "EXPS3_Sight", "scope"), ("foregrips", "MKC_Foregrip", "foregrip")],
        "view": RIFLE_VIEW, "scale": UMP_SCALE, "size": UMP_SIZE,
    },
    # the Vector .45 Carbine (CRB Enhanced, rifle-held, upright: its own body and stock, the .45's other nodes) and the
    # Vector 9mm Pistol (SDP, held like a pistol: its turned body and the 9mm's turned nodes at vectorsdp_points.json,
    # turned back upright) for preview21, one view and scale so their sizes compare; GoM's laser on the right rail
    "vectorcrb": {
        "rifle": True, "points": "post93/vectorcrb_points.json",
        "fbx": "GunsOfTienPost93_VECTORCRB", "tex": "VECTORCRB",
        "nodes": [("VECTORCRB_BODY", None), ("VECTOR_BOLT", None, "GunsOfTienPost93_VECTOR", "VECTOR45"),
                  ("VECTOR_HANDLE", None, "GunsOfTienPost93_VECTOR", "VECTOR45"),
                  ("VECTOR_RAIL_RIGHT", "rail_right", "GunsOfTienPost93_VECTOR", "VECTOR45"),
                  ("VECTORCRB_STOCK", "stock", "GunsOfTienPost93_VECTORCRB", "VECTORCRB_STOCK")],
        "mag": ("GunsOfTienPost93_VECTOR_magazines", "45Magazine30_VECTOR", "magazine"),
        "parts": [],
        "gom": [("scopes", "Aimpoint_Sight", "scope"), ("foregrips", "MKC_Foregrip", "foregrip"),
                ("pointers", "AimRight_Laser", "laser_right")],
        "view": RIFLE_VIEW, "scale": VECTOR_VARIANT_SCALE, "size": VECTOR_VARIANT_SIZE,
    },
    "vectorsdp": {
        "points": "post93/vectorsdp_points.json",
        "fbx": "GunsOfTienPost93_VECTORSDP", "tex": "VECTORSDP",
        "nodes": [("VECTORSDP_BODY", None), ("VECTOR9_BOLT", None, "GunsOfTienPost93_VECTOR", "VECTOR9"),
                  ("VECTOR9_HANDLE", None, "GunsOfTienPost93_VECTOR", "VECTOR9"),
                  ("VECTOR9_RAIL_RIGHT", "rail_right", "GunsOfTienPost93_VECTOR", "VECTOR9")],
        "mag": ("GunsOfTienPost93_VECTOR_magazines", "9x19Magazine33_VECTOR", "magazine"),
        "parts": [],
        "gom": [("scopes", "EXPS3_Sight", "scope"), ("pointers", "AimRight_Laser", "laser_right")],
        "view": RIFLE_VIEW, "scale": VECTOR_VARIANT_SCALE, "size": VECTOR_VARIANT_SIZE,
    },
    # GoM's MP5 and MP5A2 with the main mod's mount device and AWC Mk9 (preview8), stocks deployed, nothing else fitted
    "mp5_mk9": {"gom_smg": "MP5", "view": RIFLE_VIEW, "scale": MK9_SCALE, "size": MK9_SIZE},
    "mp5a2_mk9": {"gom_smg": "MP5A2", "view": RIFLE_VIEW, "scale": MK9_SCALE, "size": MK9_SIZE},
    "ump9_mk9": {
        "rifle": True, "points": "post93/ump_points.json",
        "fbx": "GunsOfTienPost93_UMP", "tex": "UMP9",
        "nodes": [("UMP_BODY", None), ("UMP_BOLT", None), ("UMP_HANDLE", None),
                  ("UMP_STOCK", "stock", "parts/GunsOfTienPost93_UMP_parts", "UMP_STOCK")],
        "mag": ("GunsOfTienPost93_UMP_magazines", "9x19Magazine30_UMP", "magazine"),
        "parts": [], "gom": [], "main_parts": ["SMG9_Muzzle_Mount_Device", "Mk9_Suppressor"],
        "view": RIFLE_VIEW, "scale": MK9_SCALE, "size": MK9_SIZE,
    },
    "ump45_p45": {
        "rifle": True, "points": "post93/ump_points.json",
        "fbx": "GunsOfTienPost93_UMP", "tex": "UMP45",
        "nodes": [("UMP_BODY", None), ("UMP_BOLT", None), ("UMP_HANDLE", None),
                  ("UMP_STOCK", "stock", "parts/GunsOfTienPost93_UMP_parts", "UMP_STOCK")],
        "mag": ("GunsOfTienPost93_UMP_magazines", "45Magazine25_UMP", "magazine"),
        "parts": [], "gom": [("muzzles", "Muzzle_Mount_Device", "canon"), ("suppressors", "P45_Suppressor", "canon")],
        "view": RIFLE_VIEW, "scale": MK9_SCALE, "size": MK9_SIZE,
    },
    # world space is the game's mirror image, so these show the gun's right side, muzzle left, until
    # make_workshop_art.py mirrors them back to the game's view (left side, muzzle right)
    "db_full": {
        "files": [(GOM_DB[0], "DOUBLEBARREL_BODY", GOM_DB[1]), (GOM_DB[0], "DOUBLEBARREL_BARREL_CLOSE", GOM_DB[1])],
        "view": DB_VIEW, "scale": DB_SCALE, "size": DB_SIZE,
    },
    "db_sawn": {
        "files": [(SAWN, "DOUBLEBARREL_BODY_SAWNSTOCK", GOM_DB[1]),
                  (GOM_DB[0], "DOUBLEBARREL_BARREL_SAWNOFF_CLOSE", GOM_DB[1])],
        "view": DB_VIEW, "scale": DB_SCALE, "size": DB_SIZE,
    },
    "rpk": {
        "points": "rpk_points.json", "points_key": "RPK",
        "assembled": [(RPK_FBX, n, os.path.join(GOM_AK_TEX, "AK47.png"), None)
                      for n in ("RPK_BODY", "RPK_BOLT", "RPK_BIPOD_DEPLOYED")] + [
            (RPK_MAGS, "762x39Drum75_RPK", os.path.join(MAIN_TEX, "762x39Drum75_RPK.png"), "magazine")],
        "view": RPK_VIEW, "scale": RPK_ORTHO, "size": RPK_SIZE,
    },
    "rpk74": {
        "points": "rpk_points.json", "points_key": "RPK74",
        "assembled": [(RPK_FBX, n, os.path.join(GOM_AK_TEX, "AK74.png"), None)
                      for n in ("RPK74_BODY", "RPK74_BOLT", "RPK74_BIPOD_FOLDED")] + [
            (GOM_AK_MAGS, "545x39Magazine45", os.path.join(GOM, "textures/weapons/magazines/assault_rifles/"
                                                                "545x39Magazine45.png"), "magazine", RPK_SCALE)],
        "view": RPK_VIEW, "scale": RPK_ORTHO, "size": RPK_SIZE,
    },
    "rpd": {
        "points": "rpd_points.json",
        "assembled": [(RPD_FBX, n, os.path.join(MAIN_TEX, "RPD.png"), None)
                      for n in ("RPD_BODY", "RPD_BOLT", "RPD_BIPOD_DEPLOYED")] + [
            (RPD_DRUM, "762x39Drum100_RPD", os.path.join(MAIN_TEX, "762x39Drum100_RPD.png"), "magazine")],
        "view": RPK_VIEW, "scale": RPK_ORTHO, "size": (2400, 1800),
    },
    "aug": {
        "points": "aug_points.json",
        "assembled": [(MAIN_AUG, "AUG_BODY", os.path.join(MAIN_TEX, "AUG.png"), None)] + A1_BOLT_GRIP + [
            (MAIN_AUG_MAGS, "556x45Magazine30_AUG", os.path.join(MAIN_TEX, "556x45Magazine30_AUG.png"), "magazine")],
        "view": AUG_VIEW, "scale": AUG_SCALE, "size": AUG_SIZE,
    },
    "auga3": {
        "points": "post93/auga3_points.json",
        "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_AUGA3.fbx"), "AUGA3_BODY", os.path.join(TEX, "AUGA3.png"),
                       None)] + A1_BOLT_GRIP + [
            (MAIN_AUG_MAGS, "556x45Magazine30_AUG", os.path.join(MAIN_TEX, "556x45Magazine30_AUG.png"), "magazine")],
        "view": AUG_VIEW, "scale": AUG_SCALE, "size": AUG_SIZE,
    },
    "augpara": {
        "points": "post93/augpara_points.json",
        "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_AUGPARA.fbx"), node, os.path.join(TEX, "AUGPARA.png"),
                       point) for node, point in (("AUGPARA_BODY", None), ("AUGPARA_HANDLE", None),
                                                  ("AUGPARA_FOREGRIP", "foregrip_folded"))] + [
            (MAIN_AUG, "AUG_BOLT", os.path.join(MAIN_TEX, "AUG.png"), None)] + [
            (POST_AUG_MAGS, "9x19Magazine32_AUG", os.path.join(TEX, "9x19Magazine32_AUG.png"), "magazine")],
        "view": AUG_VIEW, "scale": AUG_SCALE, "size": AUG_SIZE,
    },
    "aughbar": {
        "points": "post93/aughbar_points.json",
        "assembled": [(os.path.join(POST_FIRE, "GunsOfTienPost93_AUGHBAR.fbx"), node, os.path.join(TEX, "AUGHBAR.png"),
                       point) for node, point in (("AUGHBAR_BODY", None),
                                                  ("AUGHBAR_BIPOD_FOLDED", "integrated_bipod"))] + A1_BOLT_GRIP + [
            (POST_AUG_MAGS, "762x39Magazine30_AUG", os.path.join(TEX, "762x39Magazine30_AUG.png"), "magazine")],
        "view": AUG_VIEW, "scale": AUG_SCALE, "size": AUG_SIZE,
    },
    "mosin_full": {
        "files": [(GOM_MOSIN[0], "MOSIN_BODY", GOM_MOSIN[1]), (GOM_MOSIN[0], "MOSIN_BOLT", GOM_MOSIN[1])],
        "view": DB_VIEW, "scale": MOSIN_SCALE, "size": MOSIN_SIZE,
    },
    "mosin_obrez": {
        "files": [(SAWN, "MOSIN_BODY_OBREZ", GOM_MOSIN[1]), (GOM_MOSIN[0], "MOSIN_BOLT", GOM_MOSIN[1])],
        # the camera of the whole rifle's render, so the two line up on the receiver in make_workshop_art.py
        "centre_on": [(GOM_MOSIN[0], "MOSIN_BODY", GOM_MOSIN[1]), (GOM_MOSIN[0], "MOSIN_BOLT", GOM_MOSIN[1])],
        "view": DB_VIEW, "scale": MOSIN_SCALE, "size": MOSIN_SIZE,
    },
    "mp7": {
        "points": "post93/mp7_points.json",
        "fbx": "GunsOfTienPost93_MP7A1", "tex": "MP7A1",
        "nodes": [("MP7A1_BODY_FD", None, "GunsOfTienPost93_MP7A1_Sights", "MP7A1"), ("MP7A1_BOLT", None), ("MP7A1_HANDLE", None), ("MP7A1_STOCK", "stock_folded"),
                  ("MP7A1_FOREGRIP", None)],
        "mag": ("GunsOfTienPost93_MP7_magazines", "46x30Magazine30_MP7", "magazine"),
        "parts": [("GunsOfTienPost93_MP7_parts", "MP7_Muzzle_Mount_Device"),
                  ("GunsOfTienPost93_MP7_parts", "MP7_Suppressor")],
        "gom": [("scopes", "EXPS3_Sight", "scope"), ("pointers", "AimRight_Laser", "laser_right")],
    },
    # the MP7A2 on its own (preview4): fitted out: GoM's Stub Foregrip on the bottom one, stock
    # deployed; its bolt and stock are nodes of the A1's file (a node entry may name its own file and texture)
    "mp7a2": {
        "points": "post93/mp7a2_points.json",
        "fbx": "GunsOfTienPost93_MP7A2", "tex": "MP7A2",
        "nodes": [("MP7A2_BODY_FD", None, "GunsOfTienPost93_MP7A2_Sights", "MP7A2"), ("MP7A1_BOLT", None, "GunsOfTienPost93_MP7A1", "MP7A1"),
                  ("MP7A1_HANDLE", None, "GunsOfTienPost93_MP7A1", "MP7A1"),
                  ("MP7A1_STOCK", None, "GunsOfTienPost93_MP7A1", "MP7A1")],
        "mag": ("GunsOfTienPost93_MP7_magazines", "46x30Magazine40_MP7", "magazine"),
        "parts": [("GunsOfTienPost93_MP7_parts", "MP7_Muzzle_Mount_Device"),
                  ("GunsOfTienPost93_MP7_parts", "MP7_Suppressor")],
        # no light: it would cover the side rail, the handguard being the point of the picture
        "gom": [("scopes", "EXPS3_Sight", "scope"), ("foregrips", "Stub_Foregrip", "foregrip")],
        "view": (-0.85, 0.42, -0.22), "scale": 0.68, "size": (2400, 1350),
    },
    "p90": {
        "points": "post93/p90_points.json",
        "fbx": "GunsOfTienPost93_P90TR", "tex": "P90TR",
        "nodes": [("P90TR_BODY", None), ("P90TR_BOLT", None), ("P90TR_HANDLE", None)],
        "mag": ("GunsOfTienPost93_P90_magazines", "57x28Magazine50_P90", "magazine"),
        "parts": [("GunsOfTienPost93_P90_parts", "P90_Muzzle_Mount_Device"),
                  ("GunsOfTienPost93_P90_parts", "P90_Suppressor")],
        "gom": [("scopes", "Aimpoint_Sight", "scope"), ("pointers", "BrightPoint-5_Light", "light_left"),
                ("pointers", "AimRight_Laser", "laser_right")],
    },
    # the pistols: magazines have no point (drawn at the gun's origin, as GoM's Glock's), the muzzle parts at canon;
    # views are in world space, i.e. before make_workshop_art.py mirrors them back (render_fiveseven.py's like_r /
    # like_usg, flatter): the Five-seveN's right side, muzzle right; the UCP's left side, muzzle left
    "fiveseven": {
        "points": "post93/fiveseven_points.json",
        "fbx": "GunsOfTienPost93_FIVESEVEN", "tex": "FIVESEVEN",
        "nodes": [("FIVESEVEN_BODY", None), ("FIVESEVEN_SLIDE", None)],
        "mag": ("GunsOfTienPost93_FIVESEVEN_magazines", "57x28Magazine20_FIVESEVEN", None),
        "parts": [("GunsOfTienPost93_FIVESEVEN_parts", "FIVESEVEN_Muzzle_Mount_Device"),
                  ("GunsOfTienPost93_FIVESEVEN_parts", "FIVESEVEN_Suppressor")],
        "gom": [],                   # only what the mod adds
        "view": (0.8, -0.3, -0.35), "scale": PISTOL_SCALE, "size": PISTOL_SIZE,
    },
    # Pictures on the ammo boxes (2026-11-13, make_ammo_art.py; user: no GoM eagle on our boxes): each calibre's gun,
    # bare, straight from the side as a box print shows it. 4.6x30mm: the MP7A1 (stock and grip folded, 30-round
    # magazine). (The 5.7x28mm boxes show no gun since 2026-11-13: their maker's wasp.)
    "box_mp7": {
        "points": "post93/mp7_points.json",
        "fbx": "GunsOfTienPost93_MP7A1", "tex": "MP7A1",
        "nodes": [("MP7A1_BODY", None), ("MP7A1_BOLT", None), ("MP7A1_HANDLE", None), ("MP7A1_STOCK", "stock_folded"),
                  ("MP7A1_FOREGRIP", None)],
        "mag": ("GunsOfTienPost93_MP7_magazines", "46x30Magazine30_MP7", "magazine"),
        "parts": [], "gom": [],
        "view": BOX_VIEW, "scale": 0.34, "size": BOX_SIZE,
    },
    # the 4.6x30mm Subsonic box shows the UCP (user, 2026-11-13), bare, with its 20-round magazine
    "box_ucp": {
        "points": "post93/ucp_points.json",
        "fbx": "GunsOfTienPost93_UCP", "tex": "UCP",
        "nodes": [("UCP_BODY", None), ("UCP_SLIDE", None)],
        "mag": ("GunsOfTienPost93_UCP_magazines", "46x30Magazine20_UCP", None),
        "parts": [], "gom": [],
        "view": BOX_VIEW, "scale": 0.24, "size": BOX_SIZE,
    },
    "ucp": {
        "points": "post93/ucp_points.json",
        "fbx": "GunsOfTienPost93_UCP", "tex": "UCP",
        "nodes": [("UCP_BODY", None), ("UCP_SLIDE", None)],
        "mag": ("GunsOfTienPost93_UCP_magazines", "46x30Magazine40_UCP", None),
        "parts": [("GunsOfTienPost93_UCP_parts", "UCP_Muzzle_Mount_Device"),
                  ("GunsOfTienPost93_MP7_parts", "MP7_Suppressor")],
        "gom": [],
        "view": (-0.8, -0.3, -0.35), "scale": PISTOL_SCALE, "size": PISTOL_SIZE,
    },
}


# the real muzzle devices alone (preview39 / preview40): `dev_<node>`, one view and scale (metres), real sizes
# (seen so the rear face, the end that screws on, is on the right: make_workshop_art.py mirrors it back to the game's
# view, front to the right as on the guns)
# 10 px per mm; the frame holds the longest part (the Salvo 12, 310 mm; it was 110 mm wide until 2026-12-01)
DEVICE_VIEW, DEVICE_SCALE, DEVICE_SIZE = (0.75, -0.45, -0.5), 0.40, (4000, 2545)
for _d in MD.DEVICES:
    GUNS["dev_" + _d["node"]] = {"device": (_d["mod"], _d["node"]), "view": DEVICE_VIEW, "scale": DEVICE_SCALE,
                                 "size": DEVICE_SIZE}


def load(path, texture, keep):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    img = bpy.data.images.load(texture, check_existing=True)
    m = bpy.data.materials.new(os.path.basename(texture))
    t = m.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = img
    t.interpolation = 'Closest'
    m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0])
    found = None
    for o in set(bpy.data.objects) - before:
        if o.name.split(".")[0] != keep:
            bpy.data.objects.remove(o)
            continue
        o.data.materials.clear()
        o.data.materials.append(m)
        # the node's own transform, which the engine applies and place() would overwrite (GoM's Muzzle_Mount_Device
        # has scaling 0.5: scale_audit.py mesh_of), baked into the mesh data
        own = (Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Scale(0.01, 4)).inverted() @ o.matrix_world
        if any(abs(own[i][j] - (1.0 if i == j else 0.0)) > 1e-5 for i in range(4) for j in range(4)):
            o.data.transform(own)
        found = o
    return found


# Our guns draw GoM's STANAG magazines and the main mod's Mk9 / SMG9 mount through models of their own scaled to our
# size (gen_scripts.py GOT_PART_SCALE / STANAG_GOT_SCALE; user, 2026-10-26)
GOT_PART_SCALE = round(0.000603 / 0.00072, 4)
STANAG_GOT_SCALE = round(0.000603 / 0.00065, 4)


def place(o, point=None, upright=True, scale=1.0):
    """Engine attachment transform (offset, then rotateXYZ in degrees, then the part model's own scale), turned upright
    (guns held like pistols are modelled upside down); mesh data z is game -z."""
    mat = Matrix.Identity(4)
    if point:
        rx, ry, rz = [math.radians(a) for a in point.get("rotate", [0, 0, 0])]
        mat = (Matrix.Translation(Vector(point["offset"])) @ Matrix.Rotation(rx, 4, 'X')
               @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z'))
    o.matrix_world = ((UPRIGHT if upright else Matrix.Identity(4)) @ mat @ Matrix.Scale(scale, 4)
                      @ Matrix.Diagonal((1.0, 1.0, -1.0, 1.0)))


def gom_smg(gun):
    """GoM's SMG as its item script draws it with the stock deployed (body, bolt and stock nodes at the origin), its
    30-round magazine at the model script's point, the Mk9 and its mount device at the measured `canon`."""
    fbx = os.path.join(GOM, "models_X/weapons/firearms/%s.fbx" % gun)
    tex = os.path.join(GOM, "textures/weapons/firearms/smgs/%s.png" % gun)
    objs = []
    for node in (gun + "_BODY", gun + "_BOLT", gun + "_STOCK"):
        o = load(fbx, tex, node)
        if o:                                            # the MP5A2's fixed stock is part of its body
            place(o, upright=False)
            objs.append(o)
    o = load(os.path.join(GOM, "models_X/weapons/magazines/smgs.fbx"),
             os.path.join(GOM, "textures/weapons/magazines/smgs/9x19Magazine30_MP5.png"), "9x19Magazine30_MP5")
    place(o, {"offset": [0.0, 0.1191, 0.0377]}, False)   # GoM's MP5 / MP5A2 model scripts
    objs.append(o)
    canon = json.load(open(os.path.join(HERE, "smg9_points.json")))["MarzGuns." + gun]
    for node in ("SMG9_Muzzle_Mount_Device", "Mk9_Suppressor"):
        o = load(SMG9_PARTS, os.path.join(SMG9_TEX, node + ".png"), node)
        place(o, canon, False)
        objs.append(o)
    return objs


def m249():
    """The M249 as its item script draws it with a full box: body, the closed feed cover at its point, the deployed
    bipod and the nine belt rounds (modelled in the gun's space), the box at its point (scripts/m249_points.json)."""
    pts = json.load(open(os.path.join(HERE, "m249_points.json")))
    gun = os.path.join(MAIN_MEDIA, "models_X/weapons/firearms/GunsOfTien_M249.fbx")
    box = os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_M249_box.fbx")
    tex, box_tex = os.path.join(SMG9_TEX, "M249.png"), os.path.join(SMG9_TEX, "556x45Box200_M249.png")
    objs = []
    for fbx, t, node, point in [(gun, tex, "M249_BODY", None), (gun, tex, "M249_COVER", "cover"),
                                (gun, tex, "M249_BIPOD_DEPLOYED", None), (box, box_tex, "556x45Box200_M249", "box")] + \
            [(box, box_tex, "556x45_M249_%d" % i, None) for i in range(1, 10)]:
        o = load(fbx, t, node)
        place(o, pts[point] if point else None, False)
        objs.append(o)
    return objs


def uzi(gun, folded, mag):
    """An Uzi as its item script draws it: body and cocking knob, the stock (the Uzi's two in-place nodes, the Mini's /
    Micro's one node at stock / stock_folded), the magazine at its point."""
    pts = json.load(open(os.path.join(HERE, "uzi_points.json")))[gun]
    up = pts["_extras"]["handgun_hold"]
    fbx = os.path.join(MAIN_MEDIA, "models_X/weapons/firearms/GunsOfTien_%s.fbx" % gun)
    tex = os.path.join(SMG9_TEX, gun + ".png")
    if gun == "UZI":
        stock = ("UZI_STOCK_FOLDED" if folded else "UZI_STOCK_DEPLOYED", None)
    else:
        stock = (gun + "_STOCK", "stock_folded" if folded else "stock")
    objs = []
    for node, point in ((gun + "_BODY", None), (gun + "_BOLT", None), (gun + "_HANDLE", None), stock):
        o = load(fbx, tex, node)
        place(o, pts[point] if point else None, up)
        objs.append(o)
    o = load(os.path.join(MAIN_MEDIA, "models_X/weapons/magazines/GunsOfTien_UZI_magazines.fbx"),
             os.path.join(SMG9_TEX, mag + ".png"), mag)
    place(o, pts["magazine"], up)
    objs.append(o)
    return objs


def device(mod, node):
    """One real muzzle device alone (preview39 / preview40), its mesh scaled back from game units to metres
    (scripts/muzzle_devices.py `scale` is game units per mm), so every device shares one ortho scale at its real size.
    The mesh runs along +Y from its rear face (origin)."""
    d = next(d for d in MD.DEVICES if d["node"] == node)
    media = MAIN_MEDIA if mod == "main" else MEDIA
    folder = "GunsOfTien" if mod == "main" else "GunsOfTienPost93"
    o = load(os.path.join(media, "models_X/weapons/parts/%s_muzzle_devices.fbx" % folder),
             os.path.join(media, "textures/weapons/%s/%s.png" % (folder, node)), node)
    place(o, upright=False, scale=0.001 / d["scale"])
    return [o]


def build(spec):
    if "device" in spec:
        return device(*spec["device"])
    if "uzi" in spec:
        return uzi(*spec["uzi"])
    if "m249" in spec:
        return m249()
    if "gom_smg" in spec:
        return gom_smg(spec["gom_smg"])
    if "assembled" in spec:
        points = json.load(open(os.path.join(HERE, spec["points"])))
        if "points_key" in spec:
            points = points[spec["points_key"]]
        objs = []
        for fbx, node, tex, point, *scale in spec["assembled"]:
            o = load(fbx, tex, node)
            place(o, points.get(point, spec.get("extra", {}).get(point)) if point else None,
                  upright=spec.get("upright", False),
                  scale=scale[0] if scale else 1.0)
            objs.append(o)
        return objs
    if "files" in spec:
        objs = []
        for fbx, node, tex in spec["files"]:
            o = load(fbx, tex, node)
            place(o, upright=False)
            objs.append(o)
        return objs
    points = json.load(open(os.path.join(HERE, spec["points"])))
    up = not spec.get("rifle", False)
    objs = []
    for node, point, *src in spec["nodes"]:
        fbx, tex = src if src else (spec["fbx"], spec["tex"])
        folder = "" if "/" in fbx else "firearms/"
        o = load(os.path.join(MEDIA, "models_X/weapons/%s%s.fbx" % (folder, fbx)), os.path.join(TEX, tex + ".png"), node)
        place(o, points[point] if point else None, up)
        objs.append(o)
    if "gom_mag" in spec:
        cat, node, point = spec["gom_mag"]
        o = load(os.path.join(GOM, "models_X/weapons/%s.fbx" % cat),
                 os.path.join(GOM, "textures/weapons/%s/%s.png" % (cat, node)), node)
        place(o, points[point] if point else None, up, STANAG_GOT_SCALE)
    else:
        f, node, point = spec["mag"]
        o = load(post93_file("models_X/weapons/magazines/%s.fbx" % f),
                 post93_file("textures/weapons/GunsOfTienPost93/%s.png" % node), node)
        place(o, points[point] if point else None, up)
    objs.append(o)
    for f, node in spec["parts"]:
        o = load(post93_file("models_X/weapons/parts/%s.fbx" % f),
                 post93_file("textures/weapons/GunsOfTienPost93/%s.png" % node), node)
        place(o, points["canon"], up)
        objs.append(o)
    for cat, node, point in spec["gom"]:
        tex = os.path.join(GOM, "textures/weapons/parts/%s/%s.png" % (cat, node))
        if not os.path.exists(tex):                      # GoM 42.16: both bipod nodes share bipods/Bipod.png
            tex = os.path.join(GOM, "textures/weapons/parts/%s/%s.png" % (cat, node.split("_")[0]))
        o = load(os.path.join(GOM, "models_X/weapons/parts/%s.fbx" % cat), tex, node)
        place(o, points[point], up)
        objs.append(o)
    for node in spec.get("main_parts", []):              # the main mod's Mk9 and its mount on a Post-93 gun
        o = load(SMG9_PARTS, os.path.join(SMG9_TEX, node + ".png"), node)
        place(o, points["canon"], up, GOT_PART_SCALE)
        objs.append(o)
    return objs


def centre_of(objs):
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    return [(min(p[i] for p in pts) + max(p[i] for p in pts)) / 2 for i in range(3)]


def main():
    os.makedirs(OUT, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'STUDIO'
    sc.display.shading.color_type = 'TEXTURE'
    sc.display.shading.show_cavity = True
    sc.display.shading.cavity_type = 'WORLD'
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'Standard'
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = 'ORTHO'
    cam.data.clip_end = 10.0
    sc.collection.objects.link(cam)
    sc.camera = cam
    for name, spec in GUNS.items():
        if ARGS[1:] and name not in ARGS[1:]:
            continue
        sc.render.resolution_x, sc.render.resolution_y = spec.get("size", SIZE)
        cam.data.ortho_scale = spec.get("scale", SCALE)
        d = Vector(spec.get("view", VIEW)).normalized()
        objs = build(spec)
        if "centre_on" in spec:
            centre = centre_of(build({"files": spec["centre_on"]}))
        elif spec.get("centre_on_assembled"):         # the bare gun's own parts (the Glock 21's first three)
            centre = centre_of(objs[:3])
        else:
            centre = centre_of(objs)
        for o in bpy.data.objects:
            if o.type == 'MESH':
                o.hide_render = o not in objs
        cam.location = Vector(centre) - d * 2.0
        cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(OUT, "ad_%s.png" % name)
        bpy.ops.render.render(write_still=True)


main()
