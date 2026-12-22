"""Writes the MP7A1 / P90 TR / Five-seveN / UCP Prototype / SCAR-L / SCAR-H / UMP45 / UMP9 / Steyr AUG A3, Para and HBAR
/ KRISS Vector .45, 9mm, CRB and SDP / PS90 Carbine / MDRx .223 and .308 / Mk 11 / HK416 / Grozas item and model scripts, their parts, repair recipes and names for Guns of Tien - Post-93
(the AUGs' points: build_aug3.py's auga3 / augpara / aughbar_points.json; the Vectors': build_vector.py's
vector_points.json / vector9_points.json, build_vectorcrb.py's vectorcrb_points.json, build_vectorsdp.py's
vectorsdp_points.json; the MDRx's: build_mdr.py's mdr223 / mdr308_points.json).

Run after the model builders (build_mp7.py / build_p90.py / build_fiveseven.py / build_ucp.py / build_scar.py /
build_ump.py), which write the attachment points to mp7_points.json, p90_points.json, fiveseven_points.json,
ucp_points.json, scarl_points.json, scarh_points.json and ump_points.json next to this script:
python3 scripts/post93/gen_post93_guns.py
The Five-seveN is the item MarzGuns.FIVESEVEN: Guns of Marz names it ("5.7x28mm Five-SeveN" in its ItemName.json; ours
renames it "Five-SeveN", 2026-11-01) but ships nothing else, so its item block (items_fiveseven.txt) is in GoM's module and everything it uses is ours.
Icons are item_GunsOfTienPost93_<name>.png (prefixed, so another mod's MP7 or P90 icon cannot replace them).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import muzzle_devices as MD  # noqa: E402
import gom_data  # noqa: E402
ROOT = os.path.join(HERE, '..', '..', 'Contents', 'mods', 'GoMExtensionGunsOfTienPost93', '42', 'media')
M = 'GunsOfTienPost93'
TEX = 'weapons/GunsOfTienPost93'

# Sight windows: GoM's November 2026 update gave each class of gun its own optimal range (gom_data.py). Each of our guns
# takes the window of its closest GoM gun, read from GoM's script at every run. The SV-99 (.22 LR, range 30) has no
# GoM equal: it takes the carbines' window, not the bolt-action rifles' 13-27.
GOM_EQUIVALENT = {
    'FIVESEVEN': 'M92FS',                                                              # pistols 2-8 (the UCP too)
    'MP7A1': 'MP5K', 'VECTORSDP': 'MP5K', 'HK416QR22': 'TEC9',                         # short SMGs 2-10
    'KEDR': 'MAC10',
    'P90TR': 'MP5', 'UMP45': 'MP5', 'UMP9': 'MP5', 'VECTOR45': 'MP5', 'VECTOR9': 'MP5', 'AUGPARA': 'MP5',  # SMGs 3-11
    'VECTORCRB': 'CAMP_CARBINE', 'PS90': 'CAMP_CARBINE', 'GROZA2': 'AKS74U', 'GROZA4': 'ASVAL',  # short carbines 4-13
    '9A91': 'ASVAL',
    'SCARL': 'M4A1', 'HK416': 'M4A1', 'SV99': 'M4A1',                                  # carbines 5-14
    'AUGA3': 'FAMAS', 'MDR223': 'M16A1', 'GROZA1': 'AK47',                             # assault rifles 7-17 (AK 6-16)
    'SCARH': 'FAL', 'MDR308': 'FAL', 'HK417': 'FAL', 'AUGHBAR': 'M60',                 # battle rifles and LMGs 9-20
    'MK11': 'SVD', 'HK417S': 'SVD', 'VSK94': 'SVD',                                    # marksman rifles 11-23
    'SV98': 'M24',                                                                     # bolt-action sniper 14-28
    'GROZAGL_GP25': 'M203_Weapon',                                                     # the launcher, as GoM's M203
    'A91M': 'AK47',                                                                    # assault rifles 6-16
    'A91M_GL': 'M203_Weapon',                                                          # its launcher
    'A91MPROTO': 'FAL', 'A91MPROTO_GL': 'M203_Weapon',                                 # battle rifles 9-20; its launcher
    'AN94': 'AK74',                                                                    # assault rifles (AK 6-16)
    'ASH12': 'ASVAL',                                                                  # short carbines 4-13
    'MK14': 'M14',                                                                     # battle rifles 9-20
    'DEAGLEAUTO': 'DEAGLE',                                                            # its own base (3-9)
    'SAIGA12': 'BENELLI_M4',                                                           # semi-automatic shotguns 2-7
    'M7': 'FAL', 'M8': 'M4A1',                                                         # battle rifle 9-20, carbine 5-14
    'M250': 'M60', 'M250A1': 'M60',                                                    # LMGs 9-20
    'RSH12': 'SW629',                                                                  # pistols (the .44 Magnum)
    'VKS': 'M24',                                                                      # bolt-action sniper 14-28
}
SIGHT = {gun: gom_data.sight(gom) for gun, gom in GOM_EQUIVALENT.items()}

# GoM accessories the guns can carry, drawn at the gun's points (same lists as the MP5's ModelWeaponPart lines).
# optic -> how far the UMPs draw it forward and raised (its own `scope` point): the PSO-1's side bracket went into the
# receiver (fit_audit.py, 2026-10-26), and the long scopes' eyepieces into the fixed rear sight housing (12.2 x 0.001
# over the scope point; 2026-11-13, CLAUDE.md "Iron sights under optics"): each moved forward just past it, their
# rings still on the top rail (the LRX12X's front ring at its last crossbar)
UMP_OPTIC_OFFSET = {'PSO1_Scope': (0.030, 0.0056), 'LR10X_Scope': (0.027, 0.0), 'LRX12X_Scope': (0.029, 0.0)}
OPTICS = ['EXPS1_Sight', 'EXPS3_Sight', 'ElcanX2_Scope', 'LR10X_Scope', 'Aimpoint_Sight', 'TA28_Scope', 'LR4X_Scope',
          'OKP3_Sight', 'ReflexS2_Sight', 'JS14_Sight', 'Kobra_Sight', 'TR06X_Scope', 'PSO1_Scope', 'LRX12X_Scope']
LASERS = ['AimRight_Laser', 'LRX-7_Laser']
LIGHTS = ['BrightPoint-5_Light', 'SR7_Light']


def write(path, text):
    # every gun's muzzle part lines and our `canon` points come from the table (muzzle_devices.py patch_*)
    if os.path.basename(path).startswith('items_'):
        text = MD.patch_items(text, M)
    elif os.path.basename(path).startswith('models_'):
        text = MD.patch_models(text, M)
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w') as f:
        f.write(text)


def load_points(name):
    with open(os.path.join(HERE, name)) as f:
        return json.load(f)


def vec(value):
    """A point from the builders' JSON: [x, y, z], {"x":..}, or {"offset": [...], "rotate": [...]}."""
    if isinstance(value, dict):
        if 'offset' in value:
            return vec(value['offset'])
        if 'x' in value:
            return [value['x'], value['y'], value['z']]
    return list(value)


def rot(value):
    if isinstance(value, dict) and 'rotate' in value:
        return list(value['rotate'])
    return None


def attachment(name, value, rotate=None):
    o = vec(value)
    r = rotate if rotate is not None else rot(value)
    line = f"        attachment {name} {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f},"
    if r is not None:
        line += f" rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f},"
    return line + " }\n"


# The iron sights follow the optic (CLAUDE.md "Iron sights under optics"; Gunworks' ConditionalModel in
# shared/GunsOfTienPost93/IronSights.lua picks the model from the Scope slot): gun -> [(model suffix, FBX file, body
# node)], the first being the gun's own model (no optic, sights up). Every state has the gun's points and texture. The
# other states come from scripts/post93/build_sight_states.py (GunsOfTienPost93_<file>_Sights.fbx); the HK416's
# from its builder (hk416()).
SIGHT_STATES = {
    'MP7A1': [('', 'MP7A1', 'MP7A1_BODY'), ('_RD', 'MP7A1_Sights', 'MP7A1_BODY_RD'),
              ('_FD', 'MP7A1_Sights', 'MP7A1_BODY_FD')],
    'MP7A2': [('', 'MP7A2', 'MP7A2_BODY'), ('_RD', 'MP7A2_Sights', 'MP7A2_BODY_RD'),
              ('_FD', 'MP7A2_Sights', 'MP7A2_BODY_FD')],
    'SCARL': [('', 'SCARL_Sights', 'SCARL_BODY_UP'), ('_RD', 'SCARL_Sights', 'SCARL_BODY_RD'),
              ('_FD', 'SCARL_Sights', 'SCARL_BODY_FD'), ('_FDX', 'SCARL_Sights', 'SCARL_BODY_FDX')],
    'SCARH': [('', 'SCARH_Sights', 'SCARH_BODY_UP'), ('_RD', 'SCARH_Sights', 'SCARH_BODY_RD'),
              ('_FD', 'SCARH_Sights', 'SCARH_BODY_FD')],
    'VECTOR45': [('', 'VECTOR_Sights', 'VECTOR_BODY_UP'), ('_RD', 'VECTOR_Sights', 'VECTOR_BODY_RD'),
                 ('_FD', 'VECTOR', 'VECTOR_BODY')],
    'VECTOR9': [('', 'VECTOR_Sights', 'VECTOR9_BODY_UP'), ('_RD', 'VECTOR_Sights', 'VECTOR9_BODY_RD'),
                ('_FD', 'VECTOR', 'VECTOR9_BODY')],
    'VECTORCRB': [('', 'VECTORCRB_Sights', 'VECTORCRB_BODY_UP'), ('_RD', 'VECTORCRB_Sights', 'VECTORCRB_BODY_RD'),
                  ('_FD', 'VECTORCRB', 'VECTORCRB_BODY')],
    'VECTORSDP': [('', 'VECTORSDP_Sights', 'VECTORSDP_BODY_UP'), ('_RD', 'VECTORSDP_Sights', 'VECTORSDP_BODY_RD'),
                  ('_FD', 'VECTORSDP', 'VECTORSDP_BODY')],
}


def sight_state_models(gun, points, extra_points):
    return [gun_model(gun + suffix, 'GunsOfTienPost93_' + file, node, points, extra_points, texture=gun)
            for suffix, file, node in SIGHT_STATES[gun]]


def gun_model(model, file, node_body, points, extra_points, texture=None):
    out = f"""
    model {model} {{
        mesh     = weapons/firearms/{file}|{node_body},
        texture  = {TEX}/{texture or model},
        cullFace = None,
"""
    out += attachment('muzzle', points['muzzle'], rot(points['muzzle']) or [-90, 0, -180])
    out += attachment('world', points.get('world', [0.02, 0.13, 0]), rot(points.get('world', {})) or [180, 0, 180])
    for name in ['magazine', 'scope', 'rail_up', 'rail_left', 'rail_right', 'laser_right', 'light_left', 'canon',
                 'bolt_fired', 'handle_back'] + extra_points:
        if name in points:
            out += attachment(name, points[name])
    return out + "    }\n"


def pistol_model(name, points):
    """GoM's pistol model scripts (its Glock 17): the points it uses, each with GoM's rotate; body + slide."""
    out = f"""
    model {name} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{name}|{name}_BODY,
        texture  = {TEX}/{name},
        cullFace = None,
"""
    for point in ('muzzle', 'slide_fired', 'world', 'rail_up', 'scope', 'underbarrel', 'canon'):
        out += attachment(point, points[point])
    return out + f"""    }}

    model {name}_SLIDE {{
        mesh     = weapons/firearms/GunsOfTienPost93_{name}|{name}_SLIDE,
        texture  = {TEX}/{name},
        cullFace = None,
    }}
"""


def models(mp7, mp7a2, p90, fiveseven, ucp, scarl, scarh, ump):
    out = [f"module {M} {{\n"]
    out += sight_state_models('MP7A1', mp7, ['stock_folded', 'foregrip_deployed', 'rifle_back', 'rifle_back_bag'])
    # MP7A1_1H / MP7A2_1H: the same model, kept for guns saved with it (a one-hand swap until 2026-10-28)
    out.append(gun_model('MP7A1', 'GunsOfTienPost93_MP7A1', 'MP7A1_BODY', mp7,
                         ['stock_folded', 'foregrip_deployed', 'rifle_back', 'rifle_back_bag'])
               .replace('    model MP7A1 {', '    model MP7A1_1H {', 1))
    # the MP7A2's body and texture are its own; bolt carrier, handle and stock are the A1's models (MP7A1_BOLT /
    # MP7A1_HANDLE / MP7A1_STOCK)
    out += sight_state_models('MP7A2', mp7a2, ['stock_folded', 'rail_down', 'foregrip', 'rifle_back', 'rifle_back_bag'])
    out.append(gun_model('MP7A2', 'GunsOfTienPost93_MP7A2', 'MP7A2_BODY', mp7a2,
                         ['stock_folded', 'rail_down', 'foregrip', 'rifle_back', 'rifle_back_bag']).replace('    model MP7A2 {', '    model MP7A2_1H {', 1))
    out.append(gun_model('P90TR', 'GunsOfTienPost93_P90TR', 'P90TR_BODY', p90, ['rifle_back', 'rifle_back_bag']))
    out.append(pistol_model('FIVESEVEN', fiveseven))
    out.append(pistol_model('UCP', ucp))
    scar_points = ['stock', 'stock_folded', 'rail_down', 'foregrip', 'bipod']
    out += sight_state_models('SCARL', scarl, scar_points)
    out += sight_state_models('SCARH', scarh, scar_points)
    # both UMPs are one mesh (UMP_BODY) with their own textures (markings); bolt and stock shared
    for gun in UMPS:
        out.append(gun_model(gun, 'GunsOfTienPost93_UMP', 'UMP_BODY', ump, ['stock', 'stock_folded', 'rail_down', 'foregrip']))
    # GoM's optics drawn on the UMPs through a model of their own, raised where its mount went into the receiver
    # (scripts/fit_audit.py, 2026-10-26: the PSO-1's side bracket 6.9 x 0.001 into the UMP against 1.3 on GoM's guns)
    for o, (dy, dz) in UMP_OPTIC_OFFSET.items():
        out.append(f"""
    model {o}_UMP {{
        mesh     = weapons/parts/scopes|{o},
        texture  = weapons/parts/scopes/{o},
        cullFace = None,
        attachment scope {{ offset = 0.0000 {dy:.4f} {dz:.4f}, rotate = 0.0000 0.0000 0.0000, }}
    }}
""")
    for model, file, node, tex in [
            ('SCARL_BOLT', 'firearms/GunsOfTienPost93_SCARL', 'SCARL_BOLT', 'SCARL'),
            ('SCARH_BOLT', 'firearms/GunsOfTienPost93_SCARH', 'SCARH_BOLT', 'SCARH'),
            # one folding stock for both SCARs, drawn at each gun's stock / stock_folded point
            ('SCAR_STOCK', 'parts/GunsOfTienPost93_SCAR_parts', 'SCAR_STOCK', 'SCAR_STOCK'),
            # the charging handle's texels are the same in both UMP textures
            ('UMP_BOLT', 'firearms/GunsOfTienPost93_UMP', 'UMP_BOLT', 'UMP9'),
            ('UMP_HANDLE', 'firearms/GunsOfTienPost93_UMP', 'UMP_HANDLE', 'UMP9'),
            ('UMP_STOCK', 'parts/GunsOfTienPost93_UMP_parts', 'UMP_STOCK', 'UMP_STOCK'),
            # the MP7's bolt carrier in its ejection port, and its T charging handle (moved only while racked)
            ('MP7A1_BOLT', 'firearms/GunsOfTienPost93_MP7A1', 'MP7A1_BOLT', 'MP7A1'),
            ('MP7A1_HANDLE', 'firearms/GunsOfTienPost93_MP7A1', 'MP7A1_HANDLE', 'MP7A1'),
            ('MP7A1_STOCK', 'firearms/GunsOfTienPost93_MP7A1', 'MP7A1_STOCK', 'MP7A1'),
            ('MP7A1_FOREGRIP', 'firearms/GunsOfTienPost93_MP7A1', 'MP7A1_FOREGRIP', 'MP7A1'),
            ('P90TR_BOLT', 'firearms/GunsOfTienPost93_P90TR', 'P90TR_BOLT', 'P90TR'),
            ('P90TR_HANDLE', 'firearms/GunsOfTienPost93_P90TR', 'P90TR_HANDLE', 'P90TR')]:
        out.append(f"""
    model {model} {{
        mesh     = weapons/{file}|{node},
        texture  = {TEX}/{tex},
        cullFace = None,
    }}
""")
    parts = [(f'46x30Magazine{n}_MP7', 'magazines/GunsOfTienPost93_MP7_magazines') for n in (20, 30, 40, 60)]
    # the P90's magazine is the main mod's since 2026-11-03 (its gen_scripts.py ammo_57x28()); the SP90 and the mount
    # device stay here (user, 2026-11-03: post-1993), and fit the main mod's P90 too
    parts += [(p, 'parts/GunsOfTienPost93_P90_parts') for p in ('P90_Suppressor', 'P90_Muzzle_Mount_Device')]
    # GoM's pistol magazines are modelled where they sit in the gun (no `magazine` point) with this floor pose
    parts += [(f'57x28Magazine{n}_FIVESEVEN', 'magazines/GunsOfTienPost93_FIVESEVEN_magazines') for n in (20, 30)]
    parts += [(f'46x30Magazine{n}_UCP', 'magazines/GunsOfTienPost93_UCP_magazines') for n in (20, 40)]
    parts += [(p, 'parts/GunsOfTienPost93_MP7_parts') for p in ('MP7_Suppressor', 'MP7_Muzzle_Mount_Device')]
    parts += [(p, 'parts/GunsOfTienPost93_FIVESEVEN_parts') for p in ('FIVESEVEN_Suppressor',
                                                                       'FIVESEVEN_Muzzle_Mount_Device')]
    parts += [('UCP_Muzzle_Mount_Device', 'parts/GunsOfTienPost93_UCP_parts')]
    parts += [(f'762x51Magazine{n}_SCARH', 'magazines/GunsOfTienPost93_SCARH_magazines') for n in (20, 10, 50)]
    # the 7.62x51mm mount device's model is the main mod's (gen_scripts.py nato762_mount(), 2026-12-06)
    parts += [('SCARH_Suppressor', 'parts/GunsOfTienPost93_SCAR_parts')]
    parts += [(m, 'magazines/GunsOfTienPost93_UMP_magazines') for m in UMP_MAGS]
    # the pistol magazines in the reload's off hand: Gunworks draws them at Bip01_Prop2 through their own point of that
    # name (build_mp7.py bip01_prop2(), each points file's _extras.prop2; the long one shares its gun's 20's)
    prop2 = {f'57x28Magazine{n}_FIVESEVEN': fiveseven['_extras']['prop2'] for n in (20, 30)}
    prop2.update({f'46x30Magazine{n}_UCP': ucp['_extras']['prop2'] for n in (20, 40)})
    for node, file in parts:
        hand = ''
        if node in prop2:
            o, r = prop2[node]['offset'], prop2[node]['rotate']
            hand = (f"\n        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, "
                    f"rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}")
        out.append(f"""
    model {node} {{
        mesh     = weapons/{file}|{node},
        texture  = {TEX}/{node},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}{hand}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_guns.txt', ''.join(out))


# Guns whose charging handle does not reciprocate (user, 2026-10-30; all of ours but the SCARs): GoM's Bolt part
# draws the bolt carrier, and the main mod's ChargingHandle part (shared/GunsOfTien/ChargingHandle.lua) the handle,
# back only while racked. The UMPs and AUGs add theirs in ump_parts() / aug3_parts().
HANDLE_GUNS = {'MP7A1', 'P90TR', 'PS90'}


def handle_lines(model):
    w = "        ModelWeaponPart              = "
    return [f"{w}GunsOfTien.ChargingHandle_Forward {model} handle handle,",
            f"{w}GunsOfTien.ChargingHandle_Back {model} handle_back handle_back,"]


def model_parts(gun, mags, rails, suppressor, mount, stock, foregrip=False):
    lines = [f"        ModelWeaponPart              = MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
             f"        ModelWeaponPart              = MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,"]
    if gun in HANDLE_GUNS:
        lines += handle_lines(f"{M}.{gun}_HANDLE")
    if stock:
        lines += [f"        ModelWeaponPart              = {M}.{gun}_Integrated_Stock_Folded {M}.{gun}_STOCK stock_folded stock_folded,",
                  f"        ModelWeaponPart              = {M}.{gun}_Integrated_Stock_Deployed {M}.{gun}_STOCK stock stock,"]
    if foregrip:
        # the front grip is modelled folded: no foregrip_folded point, so the folded part is drawn at the origin
        lines += [f"        ModelWeaponPart              = {M}.{gun}_Integrated_Foregrip_Folded {M}.{gun}_FOREGRIP foregrip_folded foregrip_folded,",
                  f"        ModelWeaponPart              = {M}.{gun}_Integrated_Foregrip_Deployed {M}.{gun}_FOREGRIP foregrip_deployed foregrip_deployed,"]
    lines += [f"        ModelWeaponPart              = {M}.{m} {M}.{m} magazine magazine," for m in mags]
    lines += [f"        ModelWeaponPart              = {M}.{mount} {M}.{mount} canon canon,",
              f"        ModelWeaponPart              = {M}.{suppressor} {M}.{suppressor} canon canon,"]
    lines += MD.model_lines("        ModelWeaponPart              = ", f"{M}.{gun}")
    lines += [f"        ModelWeaponPart              = MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"        ModelWeaponPart              = MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    # the lit laser's beam (main mod: shared/GunsOfTien/Lasers.lua adds these lines to GoM's own guns at load)
    lines += [f"        ModelWeaponPart              = GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"GunsOfTien.LaserBeam_{o.replace('-', '')} laser_right laser_right," for o in LASERS]
    lines += [f"        ModelWeaponPart              = MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    return '\n'.join(lines) + '\n'


GUN_COMMON = """        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M1911Drop,
        EjectAmmoStartSound          = M1911EjectAmmoStart,
        EjectAmmoSound               = M1911EjectAmmo,
        EjectAmmoStopSound           = M1911EjectAmmoStop,
        EquipSound                   = M1911Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M1911InsertAmmoStart,
        InsertAmmoSound              = M1911InsertAmmo,
        InsertAmmoStopSound          = M1911InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = M9Shoot,
        UnequipSound                 = M16UnEquip,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
        KnockBackOnNoDeath           = true,
        KnockdownMod                 = 3.0,
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
        JamGunChance                 = 1,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        PiercingBullets              = true,
        MaxHitcount                  = 2,
"""

# The MP7 and the P90 are held like a pistol, as GoM holds its MP5K, TEC9 and MAC10: Handgun swing animation,
# handgun reload mechanics, one hand when not aiming (their models are built upside down to match). Unlike those they
# never fit a holster: AttachmentType stays Rifle (the back slot), and their models' rifle_back / rifle_back_bag
# attachments turn them upright there.
GUN_HANDGUN = (GUN_COMMON
               .replace("WeaponReloadType             = boltaction,", "WeaponReloadType             = handgun,")
               .replace("        TwoHandWeapon                = true,\n", "")
               .replace("        RequiresEquippedBothHands    = true,\n", "")
               .replace("        IdleAnim                     = Idle_Weapon2,\n", "")
               .replace("SwingAnim                    = Rifle,", "SwingAnim                    = Handgun,")
               .replace("MuzzleFlashModelKey          = muzzle_flash_shotgun,",
                        "MuzzleFlashModelKey          = muzzle_flash_handgun,"))
assert GUN_HANDGUN.count("Handgun") == 1 and "TwoHandWeapon" not in GUN_HANDGUN
# The MP7s and the P90 are one-handed, held like GoM's MP5K (GoM's animations only since 2026-10-29: the MP7s were
# two-handed for our short SMG stance from 2026-10-26 to then).


# GoM's pistol parts the Five-seveN takes (the ModelWeaponPart lines of GoM's Glock 17 / M92FS)
PISTOL_SIGHTS = ['PL4_Sight', 'PM2_Sight', 'PS1_Sight']
# GoM's two pistol lights (LP: compact weapon light; TL: a flashlight in a clamp, the pre-rail way) and its three
# pistol lasers, all on the underbarrel rail (one at a time: GoM gives them all PartType Underbarrel). No lasers from
# 2026-10-16 until 2026-11-13 (user: "all our pistols should be able to be attached a laser attachment").
PISTOL_POINTERS = ['LP_Light', 'TL_Light']
PISTOL_LASERS = ['PJ-3_Laser', 'PX1_Laser', 'TR-1_Laser']


def pistol_laser_lines():
    """GoM's pistol lasers and their beams (the main mod's Lasers.lua) at the underbarrel point, as on the Glock 21."""
    lines = [f"        ModelWeaponPart             = MarzGuns.{o} MarzGuns.{o} underbarrel underbarrel,"
             for o in PISTOL_LASERS]
    lines += [f"        ModelWeaponPart             = GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"GunsOfTien.LaserBeam_{o.replace('-', '')} underbarrel underbarrel," for o in PISTOL_LASERS]
    return lines


def fiveseven_item():
    """MarzGuns.FIVESEVEN, as GoM's pistols (GLOCK17 is the template) on our 5.7x28mm. Light recoil (HitChance 57,
    RecoilDelay 9), M92FS-class damage, pierces 2 with the standard SS190 round like the P90 (its script round, which
    Gunworks never profiles), realistic sound (the main mod's model: 5.7x28mm ~6.7 gr from a 122 mm barrel = 148 / 42;
    the M16 is 175 / 50). Takes GoM's Beretta mount and pistol sights, its pistol lasers and lights on the rail, the
    5.7x28mm family's mount device (shared with the P90, as GoM's pistols share theirs) and its own SFN-57 suppressor
    (user, 2026-10-16: one suppressor per gun)."""
    parts = [f"        ModelWeaponPart             = MarzGuns.Slide_Lock {M}.FIVESEVEN_SLIDE slide_Lock slide_Lock,",
             f"        ModelWeaponPart             = MarzGuns.Slide_Fired {M}.FIVESEVEN_SLIDE slide_fired slide_fired,"]
    parts += [f"        ModelWeaponPart             = {M}.57x28Magazine{n}_FIVESEVEN {M}.57x28Magazine{n}_FIVESEVEN "
              f"magazine magazine," for n in (20, 30, 55)]      # 55: ProMag's drum (gen_p50_mk57.py, 2026-12-20)
    parts += ["        ModelWeaponPart             = MarzGuns.Beretta_Mount MarzGuns.Beretta_Mount rail_up rail_up,"]
    parts += [f"        ModelWeaponPart             = MarzGuns.{s} MarzGuns.{s} scope scope," for s in PISTOL_SIGHTS]
    parts += pistol_laser_lines()
    parts += [f"        ModelWeaponPart             = MarzGuns.{s} MarzGuns.{s} underbarrel underbarrel,"
              for s in PISTOL_POINTERS]
    # the shared mount device item, drawn on the pistol as its own threaded-barrel adapter
    parts += [f"        ModelWeaponPart             = {M}.P90_Muzzle_Mount_Device {M}.FIVESEVEN_Muzzle_Mount_Device canon canon,",
              f"        ModelWeaponPart             = {M}.FIVESEVEN_Suppressor {M}.FIVESEVEN_Suppressor canon canon,"]
    write(f'scripts/{M}/items_fiveseven.txt', f"""module MarzGuns {{
    imports {{ Base }}

    item FIVESEVEN {{
        MinDamage                   = 0.6,
        MaxDamage                   = 1.0,
        CriticalChance              = 25.0,
        AimingPerkCritModifier      = 6,
        CritDmgMultiplier           = 4.0,
        HitChance                   = 57,
        AimingPerkHitChanceModifier = 4,
        Aimingtime                  = 18,
        RecoilDelay                 = 9,
        MaxRange                    = 22.0,
        AimingPerkRangeModifier     = 0,
        MinSightRange               = {SIGHT['FIVESEVEN'][0]},
        MaxSightRange               = {SIGHT['FIVESEVEN'][1]},
        MinRange                    = 0.61,
        MinAngle                    = 0.95,
        AimingPerkMinAngleModifier  = 0.05,
        FireMode                    = Single,
        FireModePossibilities       = Single,
        JamGunChance                = 1.0,
        ConditionLowerChanceOneIn   = 230,
        ConditionMax                = 10,
        PushBackMod                 = 0.3,
        StopPower                   = 4.0,
        DoorDamage                  = 5,

        Projectilecount             = 1,
        MaxHitcount                 = 2,
        PiercingBullets             = true,

        DisplayCategory             = Weapon,
        ItemType                    = base:weapon,
        SubCategory                 = Firearm,
        AttachmentType              = Holster,
        Tags                        = base:hasmetal;base:firearm,
        Weight                      = 0.6,
        MetalValue                  = 25.0,
        IsAimedFirearm              = true,
        Ranged                      = true,
        AmmoType                    = gunsoftienpost93:bullet_57x28,
        AmmoBox                     = {M}.57x28_Box,
        ClipSize                    = 20,
        MagazineType                = {M}.57x28Magazine20_FIVESEVEN,
        MaxAmmo                     = 20,
        Reloadtime                  = 30,
        WeaponReloadType            = handgun,
        UseEndurance                = false,
        MinimumSwingtime            = 0.5,
        Swingtime                   = 0.5,
        SwingAmountBeforeImpact     = 0.0,

        Icon                        = GunsOfTienPost93_FIVESEVEN,
        RunAnim                     = Run_Weapon2,
        SwingAnim                   = Handgun,
        WeaponSprite                = {M}.FIVESEVEN,
        AimReleaseSound             = M9AimRelease,
        BreakSound                  = M9Break,
        BringToBearSound            = M9BringToBear,
        ClickSound                  = M9Jam,
        DropSound                   = M9Drop,
        EjectAmmoStartSound         = M9EjectAmmoStart,
        EjectAmmoSound              = M9EjectAmmo,
        EjectAmmoStopSound          = M9EjectAmmoStop,
        EquipSound                  = M9Equip,
        HitSound                    = BulletImpact,
        ImpactSound                 = null,
        InsertAmmoStartSound        = M9InsertAmmoStart,
        InsertAmmoSound             = M9InsertAmmo,
        InsertAmmoStopSound         = M9InsertAmmoStop,
        RackSound                   = M9Rack,
        ShellFallSound              = M9CartridgeFall,
        SwingSound                  = M9Shoot,
        UnequipSound                = M9UnEquip,
        SoundGain                   = 1.5,
        SoundRadius                 = 148,
        SoundVolume                 = 42,
        NPCSoundBoost               = 1.5,
        MuzzleFlashModelKey         = muzzle_flash_handgun,
        SplatBloodOnNoDeath         = true,
        SplatNumber                 = 3,
        SplatSize                   = 3,

        OnCreate                    = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}

        KnockBackOnNoDeath          = true,
        ToHitModifier               = 1.5,
    }}
}}
""")


def ucp_item():
    """GunsOfTienPost93.UCP, "UCP Prototype" (user, 2026-10-17): H&K's 4.6x30mm companion pistol to the MP7, prototypes
    from about 2004, cancelled 2009. Built and registered like the Five-seveN (GoM's pistol pattern). Published: 200 mm,
    130 mm barrel, 850 g, 20 rounds, 695 m/s. DM11 from it carries a little less energy than SS190 from the Five-seveN
    (1.6 g at 695 m/s against 2.0 g at about 650), so damage 0.55-0.95 (Five-seveN 0.6-1.0); weight 0.85 for 850 g (GoM's
    USP and M92FS weigh about their real kilograms); pierces 2 with DM11 like
    the MP7; light recoil. Realistic sound (the main mod's model: 4.6x30mm ~6 gr from 130 mm against the MP7's 180 mm =
    125 / 36). Takes GoM's Beretta mount and pistol sights, its pistol lasers and lights (as the Five-seveN), and the
    MP7's mount device (drawn as UCP_Muzzle_Mount_Device) and Rotex-II suppressor (user: "use the MP7 suppressor")."""
    parts = [f"        ModelWeaponPart             = MarzGuns.Slide_Lock {M}.UCP_SLIDE slide_Lock slide_Lock,",
             f"        ModelWeaponPart             = MarzGuns.Slide_Fired {M}.UCP_SLIDE slide_fired slide_fired,",
             f"        ModelWeaponPart             = {M}.46x30Magazine20_UCP {M}.46x30Magazine20_UCP magazine magazine,",
             f"        ModelWeaponPart             = {M}.46x30Magazine40_UCP {M}.46x30Magazine40_UCP magazine magazine,",
             "        ModelWeaponPart             = MarzGuns.Beretta_Mount MarzGuns.Beretta_Mount rail_up rail_up,"]
    parts += [f"        ModelWeaponPart             = MarzGuns.{s} MarzGuns.{s} scope scope," for s in PISTOL_SIGHTS]
    parts += pistol_laser_lines()
    parts += [f"        ModelWeaponPart             = MarzGuns.{s} MarzGuns.{s} underbarrel underbarrel,"
              for s in PISTOL_POINTERS]
    parts += [f"        ModelWeaponPart             = {M}.MP7_Muzzle_Mount_Device {M}.UCP_Muzzle_Mount_Device canon canon,",
              f"        ModelWeaponPart             = {M}.MP7_Suppressor {M}.MP7_Suppressor canon canon,"]
    block = open(os.path.join(ROOT, f'scripts/{M}/items_fiveseven.txt')).read()
    body = block[block.index('    item FIVESEVEN {'):block.rindex('}')]
    for a, b in [('item FIVESEVEN {', 'item UCP {'),
                 ('MinDamage                   = 0.6,', 'MinDamage                   = 0.55,'),
                 ('MaxDamage                   = 1.0,', 'MaxDamage                   = 0.95,'),
                 ('HitChance                   = 57,', 'HitChance                   = 56,'),
                 ('StopPower                   = 4.0,', 'StopPower                   = 3.5,'),
                 ('Weight                      = 0.6,', 'Weight                      = 0.85,'),
                 ('AmmoType                    = gunsoftienpost93:bullet_57x28,',
                  'AmmoType                    = gunsoftienpost93:bullet_46x30,'),
                 (f'AmmoBox                     = {M}.57x28_Box,', f'AmmoBox                     = {M}.46x30_Box,'),
                 (f'MagazineType                = {M}.57x28Magazine20_FIVESEVEN,',
                  f'MagazineType                = {M}.46x30Magazine20_UCP,'),
                 ('Icon                        = GunsOfTienPost93_FIVESEVEN,', 'Icon                        = GunsOfTienPost93_UCP,'),
                 (f'WeaponSprite                = {M}.FIVESEVEN,', f'WeaponSprite                = {M}.UCP,'),
                 ('SoundRadius                 = 148,', 'SoundRadius                 = 125,'),
                 ('SoundVolume                 = 42,', 'SoundVolume                 = 36,')]:
        assert body.count(a) == 1, a
        body = body.replace(a, b)
    start = body.index('        ModelWeaponPart')
    end = body.index('\n\n        KnockBackOnNoDeath')
    body = body[:start] + '\n'.join(parts) + body[end:]
    return body


# GoM's foregrips, on the MP7A2's bottom rail (GoM draws them at the gun's `foregrip` point)
FOREGRIPS = ['Stub_Foregrip', 'MKC_Foregrip', 'MK2_Foregrip']


def mp7_item(name):
    """The MP7A1, or the MP7A2 (user, 2026-10-18): the same gun with a rail handguard for the A1's folding grip. Both use
    the A1's bolt, stock, magazines and muzzle parts; the A2 takes GoM's foregrips on its bottom rail instead."""
    a2 = name == 'MP7A2'
    mp7_mags = [f'46x30Magazine{n}_MP7' for n in (20, 30, 40, 60)]
    parts = model_parts('MP7A1', mp7_mags, None, 'MP7_Suppressor', 'MP7_Muzzle_Mount_Device', True, not a2)
    if a2:
        parts += ''.join(f"        ModelWeaponPart              = MarzGuns.{g} MarzGuns.{g} foregrip foregrip,\n"
                         for g in FOREGRIPS)
    return f"""
    item {name} {{
        MinDamage                    = 0.9,
        MaxDamage                    = 1.4,
        CriticalChance               = 20.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 52,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 35,
        RecoilDelay                  = 12,
        MaxRange                     = 28.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['MP7A1'][0]},
        MaxSightRange                = {SIGHT['MP7A1'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        ConditionLowerChanceOneIn    = 220,
        StopPower                    = 2.0,
        Weight                       = 1.5,
        MetalValue                   = 25.0,
{GUN_HANDGUN}        AmmoType                     = gunsoftienpost93:bullet_46x30,
        AmmoBox                      = {M}.46x30_Box,
        MagazineType                 = {M}.46x30Magazine20_MP7,
        MaxAmmo                      = 20,
        Reloadtime                   = 22,
        Icon                         = GunsOfTienPost93_{name},
        WeaponSprite                 = {M}.{name},
        SoundGain                    = 1.6,
        SoundRadius                  = 114,
        SoundVolume                  = 33,
{parts}    }}
"""


def items(mp7, p90):
    mp7_mags = [f'46x30Magazine{n}_MP7' for n in (20, 30, 40, 60)]
    p90_mags = ['57x28Magazine50_P90']
    mp7s = f'MP7A1;{M}.MP7A2'                          # both MP7s take every MP7 magazine
    out = [f"module {M} {{\n    imports {{ Base }}\n"]
    # Realistic sound (the main mod's model, M16 = 175 / 50): 4.6x30 ~6 gr, 180 mm barrel; 5.7x28 ~6.7 gr, 263 mm.
    out.append(mp7_item('MP7A1'))
    out.append(mp7_item('MP7A2'))
    out.append(f"""
    item P90TR {{
        MinDamage                    = 1.0,
        MaxDamage                    = 1.5,
        CriticalChance               = 20.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 55,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 35,
        RecoilDelay                  = 12,
        MaxRange                     = 32.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['P90TR'][0]},
        MaxSightRange                = {SIGHT['P90TR'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        ConditionLowerChanceOneIn    = 220,
        StopPower                    = 2.0,
        Weight                       = 2.0,
        MetalValue                   = 25.0,
{GUN_HANDGUN}        AmmoType                     = gunsoftienpost93:bullet_57x28,
        AmmoBox                      = {M}.57x28_Box,
        MagazineType                 = {M}.57x28Magazine50_P90,
        MaxAmmo                      = 50,
        Reloadtime                   = 28,
        Icon                         = GunsOfTienPost93_P90TR,
        WeaponSprite                 = {M}.P90TR,
        SoundGain                    = 1.7,
        SoundRadius                  = 118,
        SoundVolume                  = 34,
{model_parts('P90TR', p90_mags, None, 'P90_Suppressor', 'P90_Muzzle_Mount_Device', False)}    }}
""")
    # Weights by GoM's own (user, 2026-10-17: "use the GoM standard"): its MP5 20 / 30 / 60 = 0.08 / 0.18 / 0.22, the
    # 50-60 round pistol-calibre magazines 0.2-0.25 (M92FS 50, M93R 60, AK 60).
    for mag, cap, weight, ammo, guns in [(mp7_mags[0], 20, 0.08, 'bullet_46x30', mp7s),
                                         (mp7_mags[1], 30, 0.18, 'bullet_46x30', mp7s),
                                         (mp7_mags[2], 40, 0.2, 'bullet_46x30', mp7s),
                                         (mp7_mags[3], 60, 0.22, 'bullet_46x30', mp7s)]:    # drum, as the MP5's 60
        out.append(f"""
    item {mag} {{
        AmmoType         = gunsoftienpost93:{ammo},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {M}.{guns},
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    # GoM's pistol magazines: standard 0.05 (Glock 17, M92FS 15, P226, USP 12), extended 0.2 (M92FS 30, USP 20), drums
    # 0.2-0.25 (M93R 60, M92FS 50)
    for mag, cap, weight, gun, ammo in [('57x28Magazine20_FIVESEVEN', 20, 0.05, 'MarzGuns.FIVESEVEN', 'bullet_57x28'),
                                        ('57x28Magazine30_FIVESEVEN', 30, 0.2, 'MarzGuns.FIVESEVEN', 'bullet_57x28'),
                                        ('46x30Magazine20_UCP', 20, 0.05, f'{M}.UCP', 'bullet_46x30'),
                                        ('46x30Magazine40_UCP', 40, 0.2, f'{M}.UCP', 'bullet_46x30')]:
        out.append(f"""
    item {mag} {{
        AmmoType         = gunsoftienpost93:{ammo},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {gun},
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in [('MP7A1_Integrated_Stock_Folded', 'StockIntegrated', None),
                                ('MP7A1_Integrated_Stock_Deployed', 'StockIntegrated', 0.2),
                                ('MP7A1_Integrated_Foregrip_Folded', 'ForegripIntegrated', None),
                                ('MP7A1_Integrated_Foregrip_Deployed', 'ForegripIntegrated', None),
                                ('MP7A1_Integrated_Rail_Up', 'RailUp', None),
                                ('MP7A1_Integrated_Rail_Left', 'RailLeft', None),
                                ('MP7A1_Integrated_Rail_Right', 'RailRight', None),
                                ('MP7A2_Integrated_Rail_Down', 'RailDown', None),
                                ('P90TR_Integrated_Rail_Up', 'RailUp', None),
                                ('P90TR_Integrated_Rail_Left', 'RailLeft', None),
                                ('P90TR_Integrated_Rail_Right', 'RailRight', None)]:
        w = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        out.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{w}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    # the 5.7x28mm family's mount device fits the P90 and the Five-seveN; each has its own suppressor
    # GoM's weights (user, 2026-10-17): suppressors 0.8-1.2 whatever their size, matched by size: the Rotex-II (34 x 190
    # mm) and the SFN-57 (33 x 170) as its P45 (33 x 181) 0.8, the SP90 (38 x 172) as its NDR 0.9; every mount device 0.5
    for part, ptype, weight, gun in [('MP7_Suppressor', 'Canon', 0.8, f'{M}.MP7A1;{M}.MP7A2;{M}.UCP'),
                                     ('MP7_Muzzle_Mount_Device', 'CanonMount', 0.5, f'{M}.MP7A1;{M}.MP7A2;{M}.UCP'),
                                     ('P90_Suppressor', 'Canon', 0.9, f'{M}.P90TR;{M}.PS90;GunsOfTien.P90;{M}.AR57;{M}.AR57ULTC;{M}.P50;{M}.BANSHEE5;{M}.BANSHEE8'),
                                     ('FIVESEVEN_Suppressor', 'Canon', 0.8, 'MarzGuns.FIVESEVEN'),
                                     ('P90_Muzzle_Mount_Device', 'CanonMount', 0.5,
                                      f'{M}.P90TR;MarzGuns.FIVESEVEN;{M}.PS90;GunsOfTien.P90;{M}.AR57;{M}.AR57ULTC;{M}.P50;{M}.BANSHEE5;{M}.BANSHEE8')]:
        out.append(f"""
    item {part} {{{can_durability(part)}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_{part},
        Weight           = {weight},
        WeightModifier   = {weight},
        MountOn          = {gun},
        PartType         = {ptype},
        WorldStaticModel = {M}.{part},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
    out.append(ucp_item())
    out += scar_items()
    out += ump_items()
    out.append("}\n")
    write(f'scripts/{M}/items_guns.txt', ''.join(out))
    write(f'scripts/{M}/fixing_guns.txt', f"""module Base {{
    fixing Fix MP7A1 {{
        Require = {M}.MP7A1,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix MP7A2 {{
        Require = {M}.MP7A2,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix P90TR {{
        Require = {M}.P90TR,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix FIVESEVEN {{
        Require = MarzGuns.FIVESEVEN,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix UCP {{
        Require = {M}.UCP,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix SCARL {{
        Require = {M}.SCARL,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix SCARH {{
        Require = {M}.SCARH,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix UMP45 {{
        Require = {M}.UMP45,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}

    fixing Fix UMP9 {{
        Require = {M}.UMP9,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
{can_fixing()}
}}
""")


# ==================================================================================================
# FN SCAR-L (Mk 16 STD) and SCAR-H (Mk 17 LB), user 2026-10-20 (build_scar.py)
# ==================================================================================================

# GoM's "STANAG" profile, read from GoM (gom_data.py): its items, and the model GoM draws each with (the HK416 is
# drawn at GoM's size and names GoM's model; the SCAR-L and MDRx .223 draw the main mod's `<item>_GoT` copies)
GOM_STANAGS = gom_data.stanags()
STANAGS = [s['item'] for s in GOM_STANAGS]
STANAG_MODEL = {s['item']: s['model'] for s in GOM_STANAGS}
# Suppressors wear and break as GoM's since its November 2026 update (its items/attachments/suppressors.txt): a
# ConditionMax and a 1 in N chance per shot to lose a point (Gunworks' AttachmentsDurability, registered in Guns.lua:
# a broken can comes off into the inventory), repaired with GoM's Repair Pack or a second can of the same kind
# (fixing_guns.txt, GoM's fixing.txt numbers). Each by GoM's can of its class: the pistol-calibre cans as its M&P
# (100 / 15), the 7.62x51mm SOCOM762-RC as its MKI (60 / 15). The Groza-4's integral can is part of the gun.
CAN_DURABILITY = {'MP7_Suppressor': (100, 15), 'P90_Suppressor': (100, 15), 'FIVESEVEN_Suppressor': (100, 15),
                  'SCARH_Suppressor': (60, 15), '9A91_Suppressor': (75, 10),      # the 9x39mm can as GoM's PBS-1
                  'ASH12_Suppressor': (60, 10), 'ASH12_Suppressor_Long': (75, 10),  # the ASh-12's: as the 9A-91's,
                                                                                    # the compact one a little less
                  'SLX68_Suppressor': (60, 15), 'SLX68_Suppressor_Short': (60, 15),  # the 6.8x51mm cans: the SOCOM762-RC's
                  'VKS_Suppressor': (75, 10)}                                        # the VKS's: the ASh-12's long can's

def can_durability(part):
    """The durability lines of a suppressor item ("" for any other part)."""
    if part not in CAN_DURABILITY:
        return ''
    cmax, chance = CAN_DURABILITY[part]
    return (f"\n        ConditionMax              = {cmax},"
            f"\n        ConditionLowerChanceOneIn = {chance},")


def can_fixing():
    """GoM's suppressor repairs (its fixing.txt) for our cans."""
    return ''.join(f"""
    fixing Fix {part} {{
        Require = {M}.{part},
        Fixer   = MarzGuns.RepairPack; Aiming=5,
        Fixer   = {M}.{part}; MetalWelding=2,
    }}
""" for part in CAN_DURABILITY)

AR_MUZZLE = ['MKI_Suppressor', 'NDR_Suppressor', 'LR2_Compensator', 'LX_Flashhider', 'Trix42_Muzzlebreak']
SCARH_MAGS = ['762x51Magazine20_SCARH', '762x51Magazine10_SCARH', '762x51Magazine50_SCARH']


def scar_parts(gun):
    """GoM rifle parts on the SCARs' integral rails (their points in scarl / scarh_points.json), the shared folding
    stock, the charging handle; the SCAR-L's GoM STANAG magazines and AR muzzle parts, the SCAR-H's own."""
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,",
             f"{w}{M}.SCAR_Integrated_Stock_Folded {M}.SCAR_STOCK stock_folded stock_folded,",
             f"{w}{M}.SCAR_Integrated_Stock_Deployed {M}.SCAR_STOCK stock stock,"]
    if gun == 'SCARL':
        # GoM's STANAG magazines through the main mod's models at our size (gen_scripts.py stanag_got)
        lines += [f"{w}MarzGuns.{m} GunsOfTien.{m}_GoT magazine magazine," for m in STANAGS]
        lines += [f"{w}MarzGuns.AR_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,"]
        lines += [f"{w}MarzGuns.{p} MarzGuns.{p} canon canon," for p in AR_MUZZLE]
    else:
        lines += [f"{w}{M}.{m} {M}.{m} magazine magazine," for m in SCARH_MAGS]
        lines += [f"{w}{M}.SCARH_Muzzle_Mount_Device {M}.SCARH_Muzzle_Mount_Device canon canon,",
                  f"{w}{M}.SCARH_Suppressor {M}.SCARH_Suppressor canon canon,"]
        lines += MD.model_lines(w, f"{M}.{gun}")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.{b} MarzGuns.{b} bipod bipod," for b in ('Bipod_Deployed', 'Bipod_Folded')]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    return '\n'.join(lines) + '\n'


# Sounds: GoM's M4A1 (M16 events) and FAL (M14 events, MSR788Shoot) sets. Realistic sound (the main mod's model,
# M16 = 175 / 50): 5.56 from 13.8" = 196 / 56, 7.62x51 from 20" = 216 / 62.
SCAR_SOUNDS = {
    'SCARL': dict(prefix='M16', shoot='M16Shoot', gain=1.9, radius=196, volume=56),
    'SCARH': dict(prefix='M14', shoot='MSR788Shoot', gain=2.5, radius=216, volume=62),
}


def scar_item(gun, stats):
    snd = SCAR_SOUNDS[gun]
    p = snd['prefix']
    body = f"""
    item {gun} {{
        MinDamage                    = {stats['min']},
        MaxDamage                    = {stats['max']},
        CriticalChance               = {stats['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = {stats['critmult']},
        HitChance                    = {stats['hit']},
        AimingPerkHitChanceModifier  = {stats['hitmod']},
        Aimingtime                   = {stats['aim']},
        RecoilDelay                  = {stats['recoil']},
        MaxRange                     = {stats['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {stats['minsight']},
        MaxSightRange                = {stats['maxsight']},
        MinRange                     = 0.61,
        MinAngle                     = {stats['minangle']},
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {stats['jam']},
        ConditionLowerChanceOneIn    = {stats['cond']},
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = {stats['stop']},
        DoorDamage                   = {stats['door']},
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {stats['weight']},
        MetalValue                   = {stats['metal']},
        FireMode                     = {stats['firemode']},
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {stats['ammo']},
        AmmoBox                      = {stats['box']},
        ClipSize                     = {stats['clip']},
        MagazineType                 = {stats['mag']},
        MaxAmmo                      = {stats['clip']},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = {p}AimRelease,
        BreakSound                   = {p}Break,
        BringToBearSound             = {p}BringToBear,
        ClickSound                   = {p}Jam,
        DropSound                    = {p}Drop,
        EjectAmmoStartSound          = {p}EjectAmmoStart,
        EjectAmmoSound               = {p}EjectAmmo,
        EjectAmmoStopSound           = {p}EjectAmmoStop,
        EquipSound                   = {p}Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = {p}InsertAmmoStart,
        InsertAmmoSound              = {p}InsertAmmo,
        InsertAmmoStopSound          = {p}InsertAmmoStop,
        RackSound                    = {p}Rack,
        ShellFallSound               = {p}CartridgeFall,
        SwingSound                   = {snd['shoot']},
        UnequipSound                 = {p}UnEquip,
        SoundGain                    = {snd['gain']},
        SoundRadius                  = {snd['radius']},
        SoundVolume                  = {snd['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{scar_parts(gun)}        KnockBackOnNoDeath           = true,
    }}
"""
    return body


def scar_items():
    """The SCAR-L as GoM's M4A1 (its 14.5" barrel against the Mk 16's 13.8": the same damage), a little steadier
    (FN's soft-shooting piston gun), more durable; the SCAR-H LB as GoM's FAL (21" barrel against the LB's 20": the
    same damage and range) but lighter and quicker to aim (3.9 kg against 4.25, folding stock, pistol grip). Both
    select fire (Auto / Single, no burst); weights at the real kilograms as GoM's rifles."""
    out = [scar_item('SCARL', dict(min=1.0, max=1.4, crit=18.0, critmult=3.5, hit=52, hitmod=5, aim=15, recoil=12,
                                   range=40.0, minsight=SIGHT['SCARL'][0], maxsight=SIGHT['SCARL'][1], minangle=0.965, jam=0.75, cond=250,
                                   stop=1.8, door=3, weight=3.3, metal=30.0, firemode='Auto',
                                   ammo='swmg:bullet_556x45', box='MarzGuns.556x45_Box', clip=30,
                                   mag='MarzGuns.556x45Magazine30_STANAG')),
           scar_item('SCARH', dict(min=1.3, max=1.8, crit=30.0, critmult=5.0, hit=52, hitmod=4, aim=50, recoil=15,
                                   range=60.0, minsight=SIGHT['SCARH'][0], maxsight=SIGHT['SCARH'][1], minangle=0.95, jam=0.5, cond=240,
                                   stop=2.0, door=6, weight=3.9, metal=40.0, firemode='Single',
                                   ammo='swmg:bullet_762x51', box='MarzGuns.762x51_Box', clip=20,
                                   mag=f'{M}.762x51Magazine20_SCARH'))]
    # FN's steel SCAR-H magazines (GoM's FAL 20 weighs 0.2) and ProMag's 50-round drum (GoM's 5.56 drums: 60 = 0.4,
    # 100 = 0.6)
    for mag, cap, weight in ((SCARH_MAGS[0], 20, 0.2), (SCARH_MAGS[1], 10, 0.12), (SCARH_MAGS[2], 50, 0.5)):
        out.append(f"""
    item {mag} {{
        AmmoType         = swmg:bullet_762x51,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {M}.SCARH,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in [('SCAR_Integrated_Stock_Folded', 'StockIntegrated', None),
                                ('SCAR_Integrated_Stock_Deployed', 'StockIntegrated', 0.2),
                                ('SCAR_Integrated_Rail_Up', 'RailUp', None),
                                ('SCAR_Integrated_Rail_Down', 'RailDown', None),
                                ('SCAR_Integrated_Rail_Left', 'RailLeft', None),
                                ('SCAR_Integrated_Rail_Right', 'RailRight', None)]:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        out.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    # GoM's weights: its heaviest suppressors 1.2 for the 7.62 can (38 x 190 mm); every mount device 0.5. The MDRx .308
    # takes both (5/8x24, as the SCAR-H; user, 2026-11-04).
    # The mount device moved to the main mod on 2026-12-06 (gen_scripts.py nato762_mount(): the main mod's SR-25 and
    # GoM's M14, G3, FAL... take it, and without Post-93 they had no mount for their devices)
    for part, ptype, weight in (('SCARH_Suppressor', 'Canon', 1.2),):
        out.append(f"""
    item {part} {{{can_durability(part)}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_{part},
        Weight           = {weight},
        WeightModifier   = {weight},
        MountOn          = {M}.SCARH;{M}.MDR308;{M}.MK11;{M}.HK417;{M}.HK417S;{M}.MK14,
        PartType         = {ptype},
        WorldStaticModel = {M}.{part},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
    return out


# ==================================================================================================
# H&K UMP45 and UMP9, user 2026-10-22 (build_ump.py)
# ==================================================================================================

UMPS = ['UMP45', 'UMP9']
UMP_MAGS = ['9x19Magazine30_UMP', '45Magazine25_UMP', '45Magazine20_UMP', '45Magazine10_UMP']
UMP_GUN_MAGS = {'UMP45': UMP_MAGS[1:], 'UMP9': UMP_MAGS[:1]}


def ump_parts(gun):
    """GoM's MP5 accessories on the UMPs' integral rails (their points in ump_points.json): its optics, foregrips,
    lasers and lights, no bipods; at canon the UMP45 GoM's .45 mount device and P45 suppressor, as its MAC-10, the UMP9
    the 9x19mm mount device, AWC Mk9 and GoM's M&P and Shh9 (every 9mm can on every 9mm gun since 2026-11-23);
    the shared folding stock and charging handle; each gun's own magazines."""
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.UMP_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.UMP_BOLT bolt_fired bolt_fired,",
             f"{w}GunsOfTien.ChargingHandle_Forward {M}.UMP_HANDLE handle handle,",
             f"{w}GunsOfTien.ChargingHandle_Back {M}.UMP_HANDLE handle_back handle_back,",
             f"{w}{M}.UMP_Integrated_Stock_Folded {M}.UMP_STOCK stock_folded stock_folded,",
             f"{w}{M}.UMP_Integrated_Stock_Deployed {M}.UMP_STOCK stock stock,"]
    lines += [f"{w}{M}.{m} {M}.{m} magazine magazine," for m in UMP_GUN_MAGS[gun]]
    if gun == 'UMP45':
        lines += [f"{w}MarzGuns.45_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,",
                  f"{w}MarzGuns.P45_Suppressor MarzGuns.P45_Suppressor canon canon,"]
    else:
        # the 9mm cans at our size (their `_GoT` models)
        lines += [f"{w}GunsOfTien.SMG9_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT canon canon,",
                  f"{w}GunsOfTien.Mk9_Suppressor GunsOfTien.Mk9_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.M&P_Suppressor GunsOfTien.M&P_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.Shh9_Suppressor GunsOfTien.Shh9_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.Pistol_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT canon canon,"]
    lines += [f"{w}MarzGuns.{o} {(M + '.' + o + '_UMP') if o in UMP_OPTIC_OFFSET else 'MarzGuns.' + o} scope scope,"
              for o in OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    return '\n'.join(lines) + '\n'


# GoM's MP5 (9mm, M9Shoot) and its .45 guns' shot (MAC-10, M1911: M1911Shoot), the MP5's other sounds. Realistic sound
# (the main mod's model, M16 = 175 / 50): 9mm and .45 from the UMP's 200 mm (7.9") barrel = 96 / 28 and 70 / 20 (the
# .45 is subsonic).
UMP_STATS = {
    # the MP5's numbers; 2.3 kg x GoM's SMG weight ratio (~0.78)
    'UMP9': dict(min=1.0, max=1.6, crit=20.0, hit=50, aim=40, recoil=15, range=30.0, stop=2.0, weight=1.8, clip=30,
                 ammo='swmg:bullet_9x19', box='MarzGuns.9x19_Box', shoot='M9Shoot', radius=96, volume=28),
    # user, 2026-10-22: the .45 hits harder than the MP5 for its slower fire, recoil and smaller magazine; a little
    # less accurate and shorter-ranged (heavier recoil, slower round); 2.5 kg
    'UMP45': dict(min=1.1, max=1.8, crit=25.0, hit=48, aim=40, recoil=17, range=28.0, stop=2.5, weight=1.9, clip=25,
                  ammo='swmg:bullet_45', box='MarzGuns.45_Box', shoot='M1911Shoot', radius=70, volume=20),
}


def ump_item(gun):
    s = UMP_STATS[gun]
    return f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['UMP45'][0]},
        MaxSightRange                = {SIGHT['UMP45'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 220,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = {s['stop']},
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = 30.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Burst/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {s['ammo']},
        AmmoBox                      = {s['box']},
        ClipSize                     = {s['clip']},
        MagazineType                 = {M}.{UMP_GUN_MAGS[gun][0]},
        MaxAmmo                      = {s['clip']},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M1911Drop,
        EjectAmmoStartSound          = M1911EjectAmmoStart,
        EjectAmmoSound               = M1911EjectAmmo,
        EjectAmmoStopSound           = M1911EjectAmmoStop,
        EquipSound                   = M1911Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M1911InsertAmmoStart,
        InsertAmmoSound              = M1911InsertAmmo,
        InsertAmmoStopSound          = M1911InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = {s['shoot']},
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 2.0,
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{ump_parts(gun)}        KnockBackOnNoDeath           = true,
        KnockdownMod                 = 4.0,
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
    }}
"""


def ump_items():
    """Both UMPs as GoM's MP5 is made (UMP_STATS), select fire with H&K's two-round burst (user, 2026-10-22)."""
    out = [ump_item(gun) for gun in UMPS]
    # H&K's polymer magazines by GoM's weights: its MP5 30 = 0.18; Thompson 30 / 20 = 0.15 / 0.1; pistol 0.05
    for mag, cap, weight, ammo, gun in (('9x19Magazine30_UMP', 30, 0.18, 'swmg:bullet_9x19', 'UMP9'),
                                        ('45Magazine25_UMP', 25, 0.15, 'swmg:bullet_45', 'UMP45'),
                                        ('45Magazine20_UMP', 20, 0.1, 'swmg:bullet_45', 'UMP45'),
                                        ('45Magazine10_UMP', 10, 0.05, 'swmg:bullet_45', 'UMP45')):
        out.append(f"""
    item {mag} {{
        AmmoType         = {ammo},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {M}.{gun},
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in [('UMP_Integrated_Stock_Folded', 'StockIntegrated', None),
                                ('UMP_Integrated_Stock_Deployed', 'StockIntegrated', 0.2),
                                ('UMP_Integrated_Rail_Up', 'RailUp', None),
                                ('UMP_Integrated_Rail_Down', 'RailDown', None),
                                ('UMP_Integrated_Rail_Left', 'RailLeft', None),
                                ('UMP_Integrated_Rail_Right', 'RailRight', None)]:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        out.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    return out


# ==================================================================================================
# KRISS Vector .45 and 9mm, user 2026-10-30 (build_vector.py; docs/post93_design.md)
# ==================================================================================================

VECTORS = ['VECTOR45', 'VECTOR9', 'VECTORCRB', 'VECTORSDP']
# the Vector CRB (user, 2026-11-03: ".45 ACP gets the longer barrel"; build_vectorcrb.py) is the Vector .45 as KRISS's
# CRB Enhanced: its own body (M-LOK handguard, the 16" barrel's shroud) and M4-type stock, the .45's magazines, muzzle
# parts, bolt, handle and side rails
# the Vector SDP ("9x19 gets the shorter one"; build_vectorsdp.py) is the Vector 9mm without its stock, held like a
# pistol as it is: its own turned body, the 9mm's magazines, muzzle parts and turned bolt, handle and side rails
VECTOR_BASE = {'VECTORCRB': 'VECTOR45', 'VECTORSDP': 'VECTOR9'}
VECTOR_NO_STOCK = {'VECTORSDP'}
# Glock's magazines (KRISS built the Vector's well for them): the .45 the main mod's Glock 21 13 and KRISS's MagEx2 30
# (ours; it fits the Glock 21 too), the 9mm GoM's Glock 17 17, Glock's 33 and KRISS's MagEx2 40 (ours; they fit GoM's
# Glock 17 too). (item, the model drawn on the Vector at `magazine`)
VECTOR_MAGS = {
    'VECTOR45': [('GunsOfTien.45Magazine13_GLOCK21', '45Magazine13_VECTOR'),
                 (f'{M}.45Magazine30_GLOCK21', '45Magazine30_VECTOR'),
                 (f'{M}.45Magazine40_DRUM', '45Magazine40_VECTOR')],
    'VECTOR9': [('MarzGuns.9x19Magazine17_GLOCK', '9x19Magazine17_VECTOR'),
                (f'{M}.9x19Magazine33_GLOCK', '9x19Magazine33_VECTOR'),
                (f'{M}.9x19Magazine40_GLOCK', '9x19Magazine40_VECTOR'),
                (f'{M}.9x19Magazine50_D50', '9x19Magazine50_VECTOR'),
                (f'{M}.9x19Magazine100_CMAG', '9x19Magazine100_VECTOR')],
}
VECTOR_MAGS['VECTORCRB'] = VECTOR_MAGS['VECTOR45']
VECTOR_MAGS['VECTORSDP'] = VECTOR_MAGS['VECTOR9']
# our magazines: (item, rounds, weight, ammo, the pistol, the Vector, the pistol-space model (its StaticModel and what
# the pistol draws), that model's texture, its Bip01_Prop2 in vector_points.json). GoM's weights: its pistol
# magazines 0.05, its Thompson 20 / 30 = 0.1 / 0.15.
VECTOR_OWN_MAGS = [
    ('45Magazine30_GLOCK21', 30, 0.15, 'swmg:bullet_45', 'GunsOfTien.GLOCK21', 'VECTOR45', '45Magazine30_GLOCK21',
     'weapons/GunsOfTien/45Magazine13_GLOCK21', 'glock21_45Magazine30_prop2'),
    ('9x19Magazine33_GLOCK', 33, 0.1, 'swmg:bullet_9x19', 'MarzGuns.GLOCK17', 'VECTOR9', '9x19Magazine33_GLOCK17',
     'weapons/magazines/pistols/9x19Magazine17_Glock', 'glock17_prop2'),
    ('9x19Magazine40_GLOCK', 40, 0.12, 'swmg:bullet_9x19', 'MarzGuns.GLOCK17', 'VECTOR9', '9x19Magazine40_GLOCK17',
     'weapons/magazines/pistols/9x19Magazine17_Glock', 'glock17_prop2'),
    # the drums (2026-12-02, scripts/drums.py), each its own mesh and texture in the pistol's space, the hand's point
    # of the pistol's own magazine (same top): ProMag's Glock 21 drum, Magpul's D-50 GL9, Beta's 9mm C-Mag. Weights
    # GoM's: its M92FS 50 drum 0.25, its MP5 100 drum 0.33.
    ('45Magazine40_DRUM', 40, 0.25, 'swmg:bullet_45', 'GunsOfTien.GLOCK21', 'VECTOR45', '45Magazine40_GLOCK21',
     f'{TEX}/45Magazine40_GLOCK21', 'glock21_45Magazine13_prop2'),
    ('9x19Magazine50_D50', 50, 0.25, 'swmg:bullet_9x19', 'MarzGuns.GLOCK17', 'VECTOR9', '9x19Magazine50_GLOCK17',
     f'{TEX}/9x19Magazine50_GLOCK17', 'glock17_prop2'),
    ('9x19Magazine100_CMAG', 100, 0.33, 'swmg:bullet_9x19', 'MarzGuns.GLOCK17', 'VECTOR9', '9x19Magazine100_GLOCK17',
     f'{TEX}/9x19Magazine100_GLOCK17', 'glock17_prop2'),
]
VECTOR_MAG_MODELS = ['45Magazine13_VECTOR', '45Magazine30_VECTOR', '9x19Magazine17_VECTOR', '9x19Magazine33_VECTOR',
                     '9x19Magazine40_VECTOR', '45Magazine40_VECTOR', '9x19Magazine50_VECTOR', '9x19Magazine100_VECTOR']
# Stats (docs/post93_design.md): GoM's MAC-10 (its other 1000+ rpm SMG) and our UMPs; a 5.5" barrel, under the UMPs'
# 7.9": the .45 a little under the UMP45, the 9mm a little under the UMP9; KRISS's Super V recoil system keeps both
# steadier than any other SMG here (recoil 12 / 11 against the UMPs' 17 / 15; aiming 35 against 40). 2.7 kg x GoM's
# SMG weight ratio (~0.78). Sounds from sound_model.py (5.5": .45 = 78 / 22, 9mm = 107 / 31).
VECTOR_STATS = {
    'VECTOR45': dict(min=1.0, max=1.6, crit=22.0, hit=52, aim=35, recoil=12, range=25.0, stop=2.5, weight=2.1,
                     clip=13, ammo='swmg:bullet_45', box='MarzGuns.45_Box', shoot='M1911Shoot', radius=78, volume=22),
    'VECTOR9': dict(min=0.9, max=1.4, crit=20.0, hit=52, aim=35, recoil=11, range=25.0, stop=2.0, weight=2.0,
                    clip=17, ammo='swmg:bullet_9x19', box='MarzGuns.9x19_Box', shoot='M9Shoot', radius=107, volume=31),
    # The CRB: the Vector .45 with a 16" barrel against 5.5" (230gr .45 ACP at about 1000 ft/s against 850, ~35% more
    # energy, still subsonic), as the PS90 against the P90 TR: more damage and range, steadier and more accurate from
    # two hands and 3.5 kg (7.8 lb x GoM's SMG weight ratio ~0.78 = 2.7), slower to bring up; GoM's .45 Camp Carbine
    # (16.5", 1.0-1.3, hit 55, range 30) is semi-automatic. Sound: sound_model.py's .45 from 16" = 57 / 16.
    'VECTORCRB': dict(min=1.1, max=1.8, crit=22.0, hit=57, aim=40, recoil=11, range=32.0, stop=2.5, weight=2.7,
                      clip=13, ammo='swmg:bullet_45', box='MarzGuns.45_Box', shoot='M1911Shoot', radius=57, volume=16,
                      minsight=SIGHT['VECTORCRB'][0], maxsight=SIGHT['VECTORCRB'][1]),
    # The SDP: the Vector 9mm's 5.5" barrel (its damage and sound) without a stock: the SMG with its stock folded
    # (hit 52, aim 35) a little less steady, lighter and quicker to bring up, shorter-ranged; 5.9 lb (2.7 kg, the
    # SMG's weight less its 0.2 stock part).
    'VECTORSDP': dict(min=0.9, max=1.4, crit=20.0, hit=50, aim=33, recoil=12, range=22.0, stop=2.0, weight=1.9,
                      clip=17, ammo='swmg:bullet_9x19', box='MarzGuns.9x19_Box', shoot='M9Shoot', radius=107,
                      volume=31),
}


def vector_parts(gun):
    """GoM's accessories on the Vectors: optics on the integral top rail, foregrips on the integral bottom rail,
    lights and lasers on GoM's optional Picatinny_Rail_Left / _Right drawn as KRISS's side rails (VECTOR_RAIL_LEFT /
    _RIGHT); at canon the .45 GoM's .45 mount device and P45, the 9mm the main mod's 9x19mm SMG mount device and Mk9
    (the UMPs' way); the gun's own stock colour, the bolt in the port, the charging handle; its magazines. The 9mm
    draws the turned nodes of its pistol-held model (VECTOR9_*)."""
    w = "        ModelWeaponPart              = "
    tex = VECTOR_BASE.get(gun, gun)
    n = 'VECTOR9' if tex == 'VECTOR9' else 'VECTOR'
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.{n}_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.{n}_BOLT bolt_fired bolt_fired,",
             f"{w}GunsOfTien.ChargingHandle_Forward {M}.{n}_HANDLE handle handle,",
             f"{w}GunsOfTien.ChargingHandle_Back {M}.{n}_HANDLE handle_back handle_back,"]
    if gun not in VECTOR_NO_STOCK:
        lines += [f"{w}{M}.VECTOR_Integrated_Stock_Folded {M}.{gun}_STOCK stock_folded stock_folded,",
                  f"{w}{M}.VECTOR_Integrated_Stock_Deployed {M}.{gun}_STOCK stock stock,"]
    lines += [f"{w}{item} {M}.{model} magazine magazine," for item, model in VECTOR_MAGS[gun]]
    if tex == 'VECTOR45':
        lines += [f"{w}MarzGuns.45_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,",
                  f"{w}MarzGuns.P45_Suppressor MarzGuns.P45_Suppressor canon canon,"]
    else:
        lines += [f"{w}GunsOfTien.SMG9_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT canon canon,",
                  f"{w}GunsOfTien.Mk9_Suppressor GunsOfTien.Mk9_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.M&P_Suppressor GunsOfTien.M&P_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.Shh9_Suppressor GunsOfTien.Shh9_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.Pistol_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT canon canon,"]
    lines += MD.model_lines(w, f"{M}.{gun}")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.Picatinny_Rail_Left {M}.{n}_RAIL_LEFT rail_left rail_left,",
              f"{w}MarzGuns.Picatinny_Rail_Right {M}.{n}_RAIL_RIGHT rail_right rail_right,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    return '\n'.join(lines) + '\n'


def vector_item(gun):
    """The UMP's item block (ump_item) with the Vector's stats, magazines and parts."""
    s = VECTOR_STATS[gun]
    block = ump_item('UMP45')
    head, tail = block.split("        MinDamage", 1)
    tail = "        MinDamage" + tail
    for key, value in (('MinDamage', s['min']), ('MaxDamage', s['max']), ('CriticalChance', s['crit']),
                       ('HitChance', s['hit']), ('Aimingtime', s['aim']), ('RecoilDelay', s['recoil']),
                       ('MaxRange', s['range']), ('StopPower', s['stop']), ('Weight', s['weight']),
                       ('AmmoType', s['ammo']), ('AmmoBox', s['box']), ('ClipSize', s['clip']),
                       ('MagazineType', VECTOR_MAGS[gun][0][0]), ('MaxAmmo', s['clip']),
                       ('Icon', f'GunsOfTienPost93_{gun}'), ('WeaponSprite', f'{M}.{gun}'),
                       ('SwingSound', s['shoot']), ('SoundRadius', s['radius']), ('SoundVolume', s['volume']),
                       ('ConditionLowerChanceOneIn', 200), ('MinSightRange', s.get('minsight', SIGHT[gun][0])),
                       ('MaxSightRange', s.get('maxsight', SIGHT[gun][1]))):
        lines = tail.split('\n')
        hits = [i for i, l in enumerate(lines) if l.split('=')[0].strip() == key]
        assert len(hits) == 1, key
        name = lines[hits[0]].split('=')[0]
        lines[hits[0]] = f"{name}= {value},"
        tail = '\n'.join(lines)
    tail = tail.replace(ump_parts('UMP45'), vector_parts(gun))
    assert vector_parts(gun) in tail
    if VECTOR_BASE.get(gun, gun) == 'VECTOR9':
        # held like a pistol (user, 2026-11-01), as the MP7s and the P90 (GUN_HANDGUN): one hand when not aiming,
        # Handgun swing, handgun reload mechanics; still the back slot, never a holster
        for a, c in (("WeaponReloadType             = boltaction,", "WeaponReloadType             = handgun,"),
                     ("        TwoHandWeapon                = true,\n", ""),
                     ("        RequiresEquippedBothHands    = true,\n", ""),
                     ("        IdleAnim                     = Idle_Weapon2,\n", ""),
                     ("SwingAnim                    = Rifle,", "SwingAnim                    = Handgun,"),
                     ("MuzzleFlashModelKey          = muzzle_flash_shotgun,",
                      "MuzzleFlashModelKey          = muzzle_flash_handgun,")):
            assert tail.count(a) == 1, a
            tail = tail.replace(a, c)
    return head.replace('item UMP45 {', f'item {gun} {{') + tail


def vectors():
    """Models, items and repairs of the Vectors (files of their own: models_vector.txt, items_vector.txt,
    fixing_vector.txt). One mesh for the SMGs, each its own texture (colour and markings); the 9mm is held like a
    pistol, so it draws the .45's nodes turned (VECTOR9_*, build_vector.py) at its turned points (vector9_points.json).
    The CRB has a body and stock of its own (build_vectorcrb.py) and draws the .45's other nodes; the SDP a turned
    body of its own and no stock (build_vectorsdp.py), the 9mm's other turned nodes."""
    pts = load_points('vector_points.json')
    pts9 = load_points('vector9_points.json')
    prop2 = pts['_extras']['pistol_magazines']
    out = [f"module {M} {{\n"]
    out += sight_state_models('VECTOR45', pts, ['stock', 'stock_folded', 'rail_down', 'foregrip'])
    out += sight_state_models('VECTOR9', pts9,
                              ['stock', 'stock_folded', 'rail_down', 'foregrip', 'rifle_back', 'rifle_back_bag'])
    out += sight_state_models('VECTORCRB', load_points('vectorcrb_points.json'),
                              ['stock', 'stock_folded', 'rail_down', 'foregrip'])
    out += sight_state_models('VECTORSDP', load_points('vectorsdp_points.json'),
                              ['rail_down', 'foregrip', 'rifle_back', 'rifle_back_bag'])
    for n, tex in (('VECTOR', 'VECTOR45'), ('VECTOR9', 'VECTOR9')):
        for part in ('BOLT', 'HANDLE', 'RAIL_LEFT', 'RAIL_RIGHT'):
            out.append(f"""
    model {n}_{part} {{
        mesh     = weapons/firearms/GunsOfTienPost93_VECTOR|{n}_{part},
        texture  = {TEX}/{tex},
        cullFace = None,
    }}
""")
    for gun, node, fbx in (('VECTOR45', 'VECTOR_STOCK', 'parts/GunsOfTienPost93_VECTOR_parts'),
                           ('VECTOR9', 'VECTOR9_STOCK', 'parts/GunsOfTienPost93_VECTOR_parts'),
                           ('VECTORCRB', 'VECTORCRB_STOCK', 'firearms/GunsOfTienPost93_VECTORCRB')):
        out.append(f"""
    model {gun}_STOCK {{
        mesh     = weapons/{fbx}|{node},
        texture  = {TEX}/{gun}_STOCK,
        cullFace = None,
    }}
""")
    # the magazines as they sit in the Vector: origin at the feed lips, raked as the well
    for mag in VECTOR_MAG_MODELS:
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_VECTOR_magazines|{mag},
        texture  = {TEX}/{mag},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    # our magazines in the pistol's own space (drawn on the Glock 21 / GoM's Glock 17, and the item's model): the
    # pistol's magazine stretched below its middle (or a drum fitted to it), with its texture, GoM's floor pose and the
    # hand's point
    for item, *_, model, tex, p in VECTOR_OWN_MAGS:
        o, r = prop2[p]['offset'], prop2[p]['rotate']
        out.append(f"""
    model {model} {{
        mesh     = weapons/magazines/GunsOfTienPost93_VECTOR_magazines|{model},
        texture  = {tex},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_vector.txt', ''.join(out))

    items = [f"module {M} {{\n"] + [vector_item(g) for g in VECTORS]
    for mag, cap, weight, ammo, pistol, gun, model, *_ in VECTOR_OWN_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = {ammo},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {pistol};{';'.join(f'{M}.{g}' for g in VECTORS if VECTOR_BASE.get(g, g) == gun)},
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{model},
        WorldStaticModel = {M}.{model},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in [('VECTOR_Integrated_Stock_Folded', 'StockIntegrated', None),
                                ('VECTOR_Integrated_Stock_Deployed', 'StockIntegrated', 0.2),
                                ('VECTOR_Integrated_Rail_Up', 'RailUp', None),
                                ('VECTOR_Integrated_Rail_Down', 'RailDown', None)]:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_vector.txt', ''.join(items))
    write(f'scripts/{M}/fixing_vector.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in VECTORS) + "}\n")


# ==================================================================================================
# Steyr AUG A3, AUG Para and AUG HBAR, user 2026-10-28 (build_aug3.py; docs/post93_design.md)
# ==================================================================================================

AUG3 = ['AUGA3', 'AUGPARA', 'AUGHBAR']
AUG3_MAGS = {
    'AUGA3': ['GunsOfTien.556x45Magazine30_AUG', 'GunsOfTien.556x45Magazine42_AUG',    # the A1's (main mod), its
              'GunsOfTien.556x45Magazine100_AUG'],                                         # C-Mag too (2026-12-02)
    'AUGPARA': [f'{M}.9x19Magazine25_AUG', f'{M}.9x19Magazine32_AUG'],
    'AUGHBAR': [f'{M}.762x39Magazine30_AUG', f'{M}.762x39Magazine50_AUG'],
}
# our magazines: (item, rounds, weight, ammo, gun): GoM's weights (MP5 30 = 0.18, AK 30 = 0.2, its AK drum 75 = 0.6)
AUG3_OWN_MAGS = [('9x19Magazine25_AUG', 25, 0.15, 'swmg:bullet_9x19', 'AUGPARA'),
                 ('9x19Magazine32_AUG', 32, 0.18, 'swmg:bullet_9x19', 'AUGPARA'),
                 ('762x39Magazine30_AUG', 30, 0.2, 'swmg:bullet_762x39', 'AUGHBAR'),
                 ('762x39Magazine50_AUG', 50, 0.4, 'swmg:bullet_762x39', 'AUGHBAR')]
# Stats (docs/post93_design.md: balanced on each gun's real rate of fire and what reviews say): the A3 the A1's, the
# Para from GoM's MP5, the HBAR from GoM's AK-47. Sounds from sound_model.py (5.56 from 20" = the A1's 175 / 50, 9mm
# from 16.5" = 77 / 22, 7.62x39 from 24.4" = 155 / 44); the A1's M16 handling sounds, the round's shot (GoM's MP5 9mm,
# its AK-47's JS14Shoot).
AUG3_STATS = {
    'AUGA3': dict(min=1.0, max=1.8, crit=25.0, critmult=4.2, hit=45, hitmod=5, aim=45, recoil=15, range=50.0,
                  minsight=SIGHT['AUGA3'][0], maxsight=SIGHT['AUGA3'][1], jam=0.8, cond=200, condmax=10, stop=2.0, door=6, weight=3.6, metal=50.0,
                  ammo='swmg:bullet_556x45', box='MarzGuns.556x45_Box', clip=30, shoot='M16Shoot', gain=2.2,
                  radius=175, volume=50),
    'AUGPARA': dict(min=1.0, max=1.7, crit=20.0, critmult=4.0, hit=52, hitmod=4, aim=40, recoil=13, range=35.0,
                    minsight=SIGHT['AUGPARA'][0], maxsight=SIGHT['AUGPARA'][1], jam=0.8, cond=200, condmax=10, stop=2.0, door=5, weight=3.3,
                    metal=40.0, ammo='swmg:bullet_9x19', box='MarzGuns.9x19_Box', clip=25, shoot='M9Shoot', gain=2.0,
                    radius=77, volume=22),
    'AUGHBAR': dict(min=1.6, max=1.9, crit=25.0, critmult=6.0, hit=55, hitmod=4, aim=65, recoil=13, range=60.0,
                    minsight=SIGHT['AUGHBAR'][0], maxsight=SIGHT['AUGHBAR'][1], jam=0.8, cond=220, condmax=15, stop=2.0, door=6, weight=4.9,
                    metal=60.0, ammo='swmg:bullet_762x39', box='MarzGuns.762x39_Box', clip=30, shoot='JS14Shoot',
                    gain=2.0, radius=155, volume=44),
}


def aug3_parts(gun):
    """Every A3-receiver AUG: the A1's bolt carrier, the charging handle (moved only while racked), the A1's folding
    grip parts (the Para draws its own sand handle and grip), its magazines, GoM's optics on the integral top rail,
    lasers on the integral right rail, lights on GoM's optional left rail drawn as the main mod's short AUG_RAIL_LEFT
    (scripts/build_rails.py, the A1's too); the A3
    GoM's AR muzzle family, the Para the main mod's 9x19mm SMG mount and Mk9 (their `_GoT` models), the HBAR its
    integrated bipod and no muzzle parts."""
    w = "        ModelWeaponPart              = "
    handle = f'{M}.AUGPARA_HANDLE' if gun == 'AUGPARA' else 'GunsOfTien.AUG_HANDLE'
    grip = f'{M}.AUGPARA_FOREGRIP' if gun == 'AUGPARA' else 'GunsOfTien.AUG_FOREGRIP'
    lines = [f"{w}MarzGuns.Bolt_Lock GunsOfTien.AUG_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired GunsOfTien.AUG_BOLT bolt_fired bolt_fired,"]
    lines += handle_lines(handle)
    lines += [f"{w}GunsOfTien.AUG_Integrated_Foregrip_Folded {grip} foregrip_folded foregrip_folded,",
              f"{w}GunsOfTien.AUG_Integrated_Foregrip_Deployed {grip} foregrip_deployed foregrip_deployed,"]
    lines += [f"{w}{m} {m} magazine magazine," for m in AUG3_MAGS[gun]]
    if gun == 'AUGA3':
        lines += [f"{w}MarzGuns.AR_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,"]
        lines += [f"{w}MarzGuns.{p} MarzGuns.{p} canon canon," for p in AR_MUZZLE]
    elif gun == 'AUGPARA':
        lines += [f"{w}GunsOfTien.SMG9_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT canon canon,",
                  f"{w}GunsOfTien.Mk9_Suppressor GunsOfTien.Mk9_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.M&P_Suppressor GunsOfTien.M&P_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.Shh9_Suppressor GunsOfTien.Shh9_Suppressor_GoT canon canon,",
                  f"{w}MarzGuns.Pistol_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT canon canon,"]
    else:
        lines += [f"{w}{M}.AUGHBAR_Integrated_Bipod_Folded {M}.AUGHBAR_BIPOD_FOLDED integrated_bipod integrated_bipod,",
                  f"{w}{M}.AUGHBAR_Integrated_Bipod_Deployed {M}.AUGHBAR_BIPOD_DEPLOYED integrated_bipod "
                  f"integrated_bipod,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.Picatinny_Rail_Left GunsOfTien.AUG_RAIL_LEFT rail_left rail_left,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    return '\n'.join(lines) + '\n'


def aug3_item(gun):
    s = AUG3_STATS[gun]
    return f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = {s['critmult']},
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = {s['hitmod']},
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {s['minsight']},
        MaxSightRange                = {s['maxsight']},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {s['jam']},
        ConditionLowerChanceOneIn    = {s['cond']},
        ConditionMax                 = {s['condmax']},
        PushBackMod                  = 0.3,
        StopPower                    = {s['stop']},
        DoorDamage                   = {s['door']},
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = {s['metal']},
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {s['ammo']},
        AmmoBox                      = {s['box']},
        MagazineType                 = {AUG3_MAGS[gun][0]},
        MaxAmmo                      = {s['clip']},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = {s['shoot']},
        UnequipSound                 = M16UnEquip,
        SoundGain                    = {s['gain']},
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{aug3_parts(gun)}        KnockBackOnNoDeath           = true,
    }}
"""


def augs():
    """Models, items and repairs of the three A3-receiver AUGs (files of their own: models_aug.txt, items_aug.txt,
    fixing_aug.txt)."""
    pts = {g: load_points(g.lower() + '_points.json') for g in AUG3}
    out = [f"module {M} {{\n"]
    for gun in AUG3:
        extra = ['foregrip_deployed', 'foregrip_folded'] + (['integrated_bipod'] if gun == 'AUGHBAR' else [])
        out.append(gun_model(gun, f'GunsOfTienPost93_{gun}', f'{gun}_BODY', pts[gun], extra))
    for model, file, tex in [('AUGPARA_HANDLE', 'GunsOfTienPost93_AUGPARA', 'AUGPARA'),
                             ('AUGPARA_FOREGRIP', 'GunsOfTienPost93_AUGPARA', 'AUGPARA'),
                             ('AUGHBAR_BIPOD_FOLDED', 'GunsOfTienPost93_AUGHBAR', 'AUGHBAR'),
                             ('AUGHBAR_BIPOD_DEPLOYED', 'GunsOfTienPost93_AUGHBAR', 'AUGHBAR')]:
        out.append(f"""
    model {model} {{
        mesh     = weapons/firearms/{file}|{model},
        texture  = {TEX}/{tex},
        cullFace = None,
    }}
""")
    # the off hand's magazine during GoM's FAMAS reload: GoM's STANAG point as it is (gen_scripts.py GOM_STANAG_PROP2)
    for mag, *_ in AUG3_OWN_MAGS:
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_AUG_magazines|{mag},
        texture  = {TEX}/{mag},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = 0.0200 0.0538 -0.0146, rotate = -94.9600 23.4300 -89.8200, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_aug.txt', ''.join(out))

    items = [f"module {M} {{\n"] + [aug3_item(g) for g in AUG3]
    for mag, cap, weight, ammo, gun in AUG3_OWN_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = {ammo},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {M}.{gun},
        PartType         = Clip,
        Tags             = {'base:hasmetal;' if gun == 'AUGPARA' else ''}base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype in [('AUG_Integrated_Rail_Up', 'RailUp'), ('AUG_Integrated_Rail_Right', 'RailRight'),
                        ('AUGHBAR_Integrated_Bipod_Folded', 'BipodIntegrated'),
                        ('AUGHBAR_Integrated_Bipod_Deployed', 'BipodIntegrated')]:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_aug.txt', ''.join(items))
    # GoM repairs its FAMAS with Aiming=3, as the main mod's AUG A1
    write(f'scripts/{M}/fixing_aug.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in AUG3) + "}\n")


# ==================================================================================================
# PS90 Carbine, user 2026-11-03 (build_ps90.py)
# ==================================================================================================

# The P90 TR's numbers for the PS90's 16" (407 mm) barrel against the TR's 263 mm: SS190 leaves it at about
# 850 m/s against 715 (~40% more energy), so more damage and range; two hands and 3.3 kg steady it (2.6 = GoM's SMG
# weight ratio ~0.78), and it comes up slower. Sound: the main mod's model, the 5.7x28mm's barrel 263 -> 407 mm =
# -1.9 dB (118 / 34 -> 104 / 30).
PS90_STATS = dict(min=1.1, max=1.7, hit=57, aim=40, recoil=11, range=40.0, minsight=SIGHT['PS90'][0], maxsight=SIGHT['PS90'][1], weight=2.6,
                  radius=104, volume=30)


def ps90():
    """The PS90 Carbine (user, 2026-11-03; files of its own: models_ps90.txt, items_ps90.txt, fixing_ps90.txt): the
    TR's body with the PS90's long barrel and an M-LOK handguard, held as a rifle, so drawn upright at
    ps90_points.json. Takes the P90's magazine, mount device and SP90 (their MountOn in items()), GoM's optics on the
    receiver's rail, its foregrips under the handguard and its lights and lasers on its sides (four hidden integral
    rail parts; the handguard's M-LOK slots carry them, no rails drawn)."""
    pts = load_points('ps90_points.json')
    s = PS90_STATS
    out = [f"module {M} {{\n"]
    out.append(gun_model('PS90', 'GunsOfTienPost93_PS90', 'PS90_BODY', pts, ['rail_down', 'foregrip']))
    for part in ('BOLT', 'HANDLE'):
        out.append(f"""
    model PS90_{part} {{
        mesh     = weapons/firearms/GunsOfTienPost93_PS90|PS90_{part},
        texture  = {TEX}/PS90,
        cullFace = None,
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_ps90.txt', ''.join(out))
    parts = model_parts('PS90', ['57x28Magazine50_P90'], None, 'P90_Suppressor', 'P90_Muzzle_Mount_Device', False)
    parts += ''.join(f"        ModelWeaponPart              = MarzGuns.{g} MarzGuns.{g} foregrip foregrip,\n"
                     for g in FOREGRIPS)
    items = [f"module {M} {{\n    imports {{ Base }}\n", f"""
    item PS90 {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = 20.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {s['minsight']},
        MaxSightRange                = {s['maxsight']},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        ConditionLowerChanceOneIn    = 220,
        StopPower                    = 2.0,
        Weight                       = {s['weight']},
        MetalValue                   = 30.0,
{GUN_COMMON}        AmmoType                     = gunsoftienpost93:bullet_57x28,
        AmmoBox                      = {M}.57x28_Box,
        MagazineType                 = {M}.57x28Magazine50_P90,
        MaxAmmo                      = 50,
        Reloadtime                   = 28,
        Icon                         = GunsOfTienPost93_PS90,
        WeaponSprite                 = {M}.PS90,
        SoundGain                    = 1.7,
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
{parts}    }}
"""]
    for side in ('Up', 'Down', 'Left', 'Right'):
        items.append(f"""
    item PS90_Integrated_Rail_{side} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = Rail{side},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_ps90.txt', ''.join(items))
    write(f'scripts/{M}/fixing_ps90.txt', f"""module Base {{
    fixing Fix PS90 {{
        Require = {M}.PS90,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")

# ==================================================================================================
# Desert Tech MDRx .223 and .308, user 2026-11-04 (build_mdr.py; docs/post93_design.md)
# ==================================================================================================

MDRS = ['MDR223', 'MDR308']
# Magpul's SR-25-pattern PMAG LR/SR and its D-50 drum: (item, rounds, weight) at GoM's weights (its FAL 20 = 0.2
# steel, so a polymer 20 0.15; the SCAR-H drum 0.5)
PMAGS = [('762x51Magazine10_PMAG', 10, 0.1), ('762x51Magazine20_PMAG', 20, 0.15),
         ('762x51Magazine25_PMAG', 25, 0.18), ('762x51Magazine50_PMAG', 50, 0.5)]
# Semi-automatic only (user, 2026-11-04), as GoM's AR-15 and M14: FireMode and FireModePossibilities Single (GoM's
# since its November 2026 update; Gunworks' real single fire through RealSingleFire.lua).
# The .223 from GoM's AR-15 (the same round from a 16" barrel against its 20": its damage), steadier and slower to
# come up (a 3.7 kg bullpup); the .308 from GoM's M14 (22" against the MDR's 20": a little less top damage), quicker to
# aim. Sounds from sound_model.py (5.56 from 16" = 187 / 53, 7.62x51 from 20" = 216 / 62, the SCAR-H's); GoM's AR-15
# (M16 events) and M14 (M14 events, the SCAR-H's MSR788Shoot) handling sounds.
# RecoilDelay paces semi-automatic fire (the next shot waits for it, ~30 units a second at Aiming 0); user,
# 2026-11-11: fire faster, so 13 -> 10 and 16 -> 12 (about a third quicker than GoM's AR-15 / M14).
MDR_STATS = {
    'MDR223': dict(min=0.8, max=1.6, crit=20.0, critmult=3.5, hit=52, hitmod=4, aim=35, recoil=10, range=50.0,
                   minsight=SIGHT['MDR223'][0], maxsight=SIGHT['MDR223'][1], minangle=0.965, jam=1.0, cond=220, condmax=15, stop=2.0, door=4,
                   weight=3.7, metal=45.0, ammo='swmg:bullet_556x45', box='MarzGuns.556x45_Box', clip=30,
                   mag='MarzGuns.556x45Magazine30_STANAG', prefix='M16', shoot='M16Shoot', gain=2.0, radius=187,
                   volume=53),
    'MDR308': dict(min=1.2, max=2.1, crit=40.0, critmult=4.5, hit=52, hitmod=5, aim=50, recoil=12, range=60.0,
                   minsight=SIGHT['MDR308'][0], maxsight=SIGHT['MDR308'][1], minangle=0.95, jam=1.0, cond=240, condmax=10, stop=2.0, door=5,
                   weight=4.1, metal=55.0, ammo='swmg:bullet_762x51', box='MarzGuns.762x51_Box', clip=20,
                   mag=f'{M}.762x51Magazine20_PMAG', prefix='M14', shoot='MSR788Shoot', gain=2.5, radius=216,
                   volume=62),
}


def mdr_parts(gun):
    """The bolt carrier in the right side's window (GoM's Bolt swap), the ambidextrous charging handle (back only while
    racked), the magazines (GoM's STANAGs at our size on the .223, the PMAGs on the .308), the muzzle parts (GoM's AR
    family on the .223, the SCAR-H's mount and SOCOM762-RC on the .308), GoM's optics on the top rail (a hidden
    integral part), lights and lasers on GoM's optional Picatinny_Rail_Left / _Right drawn as our M-LOK sections
    (MDR*_RAIL_LEFT / _RIGHT; user, 2026-11-04). The .223 takes GoM's foregrips under its handguard (a hidden
    integral part); the .308 has BLK LBL's ALX bipod handguard, whose legs fold into its underside (no foregrips),
    drawn at `integrated_bipod` as the AUG HBAR's. No GoM bipod on either (user, 2026-11-04)."""
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,"]
    lines += handle_lines(f"{M}.{gun}_HANDLE")
    if gun == 'MDR223':
        lines += [f"{w}MarzGuns.{m} GunsOfTien.{m}_GoT magazine magazine," for m in STANAGS]
        lines += [f"{w}MarzGuns.AR_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,"]
        lines += [f"{w}MarzGuns.{p} MarzGuns.{p} canon canon," for p in AR_MUZZLE]
    else:
        lines += [f"{w}{M}.{m} {M}.{m} magazine magazine," for m, _, _ in PMAGS]
        lines += [f"{w}GunsOfTien.762x51Magazine20_SR25 GunsOfTien.762x51Magazine20_SR25 magazine magazine,"]
        lines += [f"{w}{M}.SCARH_Muzzle_Mount_Device {M}.SCARH_Muzzle_Mount_Device canon canon,",
                  f"{w}{M}.SCARH_Suppressor {M}.SCARH_Suppressor canon canon,"]
        lines += MD.model_lines(w, f"{M}.{gun}")
        lines += [f"{w}{M}.MDR308_Integrated_Bipod_Folded {M}.MDR308_BIPOD_FOLDED integrated_bipod integrated_bipod,",
                  f"{w}{M}.MDR308_Integrated_Bipod_Deployed {M}.MDR308_BIPOD_DEPLOYED integrated_bipod "
                  f"integrated_bipod,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    if gun == 'MDR223':
        lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.Picatinny_Rail_Left {M}.{gun}_RAIL_LEFT rail_left rail_left,",
              f"{w}MarzGuns.Picatinny_Rail_Right {M}.{gun}_RAIL_RIGHT rail_right rail_right,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    return '\n'.join(lines) + '\n'


def mdr_item(gun):
    s = MDR_STATS[gun]
    p = s['prefix']
    return f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = {s['critmult']},
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = {s['hitmod']},
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {s['minsight']},
        MaxSightRange                = {s['maxsight']},
        MinRange                     = 0.61,
        MinAngle                     = {s['minangle']},
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {s['jam']},
        ConditionLowerChanceOneIn    = {s['cond']},
        ConditionMax                 = {s['condmax']},
        PushBackMod                  = 0.3,
        StopPower                    = {s['stop']},
        DoorDamage                   = {s['door']},
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = {s['metal']},
        FireMode                     = Single,
        FireModePossibilities        = Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {s['ammo']},
        AmmoBox                      = {s['box']},
        MagazineType                 = {s['mag']},
        MaxAmmo                      = {s['clip']},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = {p}AimRelease,
        BreakSound                   = {p}Break,
        BringToBearSound             = {p}BringToBear,
        ClickSound                   = {p}Jam,
        DropSound                    = {p}Drop,
        EjectAmmoStartSound          = {p}EjectAmmoStart,
        EjectAmmoSound               = {p}EjectAmmo,
        EjectAmmoStopSound           = {p}EjectAmmoStop,
        EquipSound                   = {p}Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = {p}InsertAmmoStart,
        InsertAmmoSound              = {p}InsertAmmo,
        InsertAmmoStopSound          = {p}InsertAmmoStop,
        RackSound                    = {p}Rack,
        ShellFallSound               = {p}CartridgeFall,
        SwingSound                   = {s['shoot']},
        UnequipSound                 = {p}UnEquip,
        SoundGain                    = {s['gain']},
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{mdr_parts(gun)}        KnockBackOnNoDeath           = true,
    }}
"""


def mdrs():
    """Models, items and repairs of the two MDRx rifles and the PMAGs (files of their own: models_mdr.txt,
    items_mdr.txt, fixing_mdr.txt)."""
    pts = {g: load_points(g.lower() + '_points.json') for g in MDRS}
    out = [f"module {M} {{\n"]
    for gun in MDRS:
        out.append(gun_model(gun, f'GunsOfTienPost93_{gun}', f'{gun}_BODY', pts[gun],
                             ['integrated_bipod'] if gun == 'MDR308' else ['rail_down', 'foregrip']))
        parts = ['BOLT', 'HANDLE', 'RAIL_LEFT', 'RAIL_RIGHT']
        if gun == 'MDR308':
            parts += ['BIPOD_FOLDED', 'BIPOD_DEPLOYED']
        for part in parts:
            tex = f"{gun}_BIPOD" if part.startswith('BIPOD') else gun
            out.append(f"""
    model {gun}_{part} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_{part},
        texture  = {TEX}/{tex},
        cullFace = None,
    }}
""")
    # the off hand's magazine during GoM's FAMAS reload: GoM's STANAG point as it is (modelled about the feed lips,
    # hanging down, as GoM's STANAGs; gen_scripts.py GOM_STANAG_PROP2)
    for mag, _, _ in PMAGS:
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_PMAG_magazines|{mag},
        texture  = {TEX}/{mag},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = 0.0200 0.0538 -0.0146, rotate = -94.9600 23.4300 -89.8200, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_mdr.txt', ''.join(out))

    items = [f"module {M} {{\n"] + [mdr_item(g) for g in MDRS]
    for mag, cap, weight in PMAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = swmg:bullet_762x51,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {M}.MDR308;{M}.MK11;GunsOfTien.SR25,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    # the hidden integral top and bottom rails (the sides take GoM's optional rails), the ALX's legs
    for part, ptype in [('MDR_Integrated_Rail_Up', 'RailUp'), ('MDR_Integrated_Rail_Down', 'RailDown'),
                        ('MDR308_Integrated_Bipod_Folded', 'BipodIntegrated'),
                        ('MDR308_Integrated_Bipod_Deployed', 'BipodIntegrated')]:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_mdr.txt', ''.join(items))
    # GoM repairs its FAMAS (its other bullpup) with Aiming=3, as the AUGs
    write(f'scripts/{M}/fixing_mdr.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in MDRS) + "}\n")


# Knight's Mk 11 Mod 0 (user, 2026-11-12; docs/post93_design.md "Knight's Mk 11 Mod 0"; meshes and points:
# scripts/post93/build_mk11.py on the main mod's SR-25 receiver and GoM's AR15 texture; registries:
# shared/GunsOfTienPost93/MK11.lua). Moddable: integrated Picatinny rails on all four sides (hidden parts, modelled in
# the body) for GoM's optics, foregrips, bipods, lights and lasers; the 7.62x51mm mount device and SOCOM762-RC; the
# SR-25 pattern magazines (the main mod's KAC 20, the PMAGs); GoM's AR bolt and charging handle parts drawn with its
# own nodes. Semi-automatic only. Stats from the MDRx .308 (the same 20" 7.62x51, GoM's M14 base) with a match
# barrel's accuracy (HitChance 56) and GoM's M14 pace (RecoilDelay 14); weight 4.5 (9.8 lb empty, GoM's M14 4.2 for
# 4.5 kg); sound 216 / 62 from sound_model.py (7.62x51 from 20", as the SCAR-H and MDRx .308).
MK11_TEX = 'weapons/firearms/assault_rifles/AR15'
MK11_RAILS = [('MK11_Integrated_Rail_Up', 'RailUp'), ('MK11_Integrated_Rail_Down', 'RailDown'),
              ('MK11_Integrated_Rail_Left', 'RailLeft'), ('MK11_Integrated_Rail_Right', 'RailRight')]


def mk11():
    pts = load_points('mk11_points.json')
    out = [f"module {M} {{\n", f"""
    model MK11 {{
        mesh     = weapons/firearms/GunsOfTienPost93_MK11|MK11_BODY,
        texture  = {MK11_TEX},
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'charging_handle_open', 'canon', 'scope', 'foregrip',
                 'bipod', 'light_left', 'laser_right'):
        out.append(attachment(name, pts[name]))
    out.append("    }\n")
    for node in ('BOLT', 'CHARGING_HANDLE'):
        out.append(f"""
    model MK11_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_MK11|MK11_{node},
        texture  = {MK11_TEX},
        cullFace = None,
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_mk11.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.MK11_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.MK11_BOLT bolt_fired bolt_fired,",
             f"{w}MarzGuns.Charging_Handle_Close {M}.MK11_CHARGING_HANDLE charging_handle_lock charging_handle_lock,",
             f"{w}MarzGuns.Charging_Handle_Open {M}.MK11_CHARGING_HANDLE charging_handle_open charging_handle_open,",
             f"{w}GunsOfTien.762x51Magazine20_SR25 GunsOfTien.762x51Magazine20_SR25 magazine magazine,"]
    lines += [f"{w}{M}.{m} {M}.{m} magazine magazine," for m, _, _ in PMAGS]
    lines += [f"{w}{M}.SCARH_Muzzle_Mount_Device {M}.SCARH_Muzzle_Mount_Device canon canon,",
              f"{w}{M}.SCARH_Suppressor {M}.SCARH_Suppressor canon canon,"]
    lines += MD.model_lines(w, f"{M}.MK11")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.{b} MarzGuns.{b} bipod bipod," for b in ('Bipod_Deployed', 'Bipod_Folded')]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    items = [f"module {M} {{\n", f"""
    item MK11 {{
        MinDamage                    = 1.2,
        MaxDamage                    = 2.1,
        CriticalChance               = 40.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.5,
        HitChance                    = 56,
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = 50,
        RecoilDelay                  = 14,
        MaxRange                     = 60.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['MK11'][0]},
        MaxSightRange                = {SIGHT['MK11'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1.0,
        ConditionLowerChanceOneIn    = 260,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 4.5,
        MetalValue                   = 55.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x51,
        AmmoBox                      = MarzGuns.762x51_Box,
        MagazineType                 = GunsOfTien.762x51Magazine20_SR25,
        MaxAmmo                      = 20,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_MK11,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.MK11,
        AimReleaseSound              = M14AimRelease,
        BreakSound                   = M14Break,
        BringToBearSound             = M14BringToBear,
        ClickSound                   = M14Jam,
        DropSound                    = M14Drop,
        EjectAmmoStartSound          = M14EjectAmmoStart,
        EjectAmmoSound               = M14EjectAmmo,
        EjectAmmoStopSound           = M14EjectAmmoStop,
        EquipSound                   = M14Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M14InsertAmmoStart,
        InsertAmmoSound              = M14InsertAmmo,
        InsertAmmoStopSound          = M14InsertAmmoStop,
        RackSound                    = M14Rack,
        ShellFallSound               = M14CartridgeFall,
        SwingSound                   = MSR788Shoot,
        UnequipSound                 = M14UnEquip,
        SoundGain                    = 2.5,
        SoundRadius                  = 216,
        SoundVolume                  = 62,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for part, ptype in MK11_RAILS:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_mk11.txt', ''.join(items))
    # GoM repairs its M14 / PSG-1 with Aiming=3
    write(f'scripts/{M}/fixing_mk11.txt', f"""module Base {{
    fixing Fix MK11 {{
        Require = {M}.MK11,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.MK11'] = 'Mk 11 Mod 0 Semi-Automatic Rifle'     # GoM's "PSG-1 Semi-Automatic Rifle" (user, 2026-11-12)
    for part, ptype in MK11_RAILS:
        names[f'{M}.{part}'] = 'Mk 11 Integrated Rail (%s)' % ptype[4:]
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# H&K HK416 D14.5RS (user, 2026-11-13; docs/post93_design.md "H&K HK416 D14.5RS"; meshes and points:
# scripts/post93/build_hk416.py on GoM's AR15 and its texture; registries: shared/GunsOfTienPost93/HK416.lua).
# Three bodies for the iron sights (Gunworks' ConditionalModel picks one from the optic: HK416 both up, HK416_RD rear
# folded for a red dot or holographic sight, HK416_FD both folded for a magnified scope), all with the same points.
# GoM's STANAG magazines through GoM's own models (the gun is at GoM's AR15 size, as its M4A1), GoM's AR muzzle parts,
# integrated rails on all four sides (hidden parts, modelled in the body), H&K's telescopic stock as its own part
# pair. Stats: GoM's M4A1 (the same 14.5" 5.56) with the SCAR-L's steadier hold and durability (another piston
# gun: HitChance 52, condition 1 in 250, jam 0.75); Auto / Single (H&K's safe / semi / auto) at 850 rpm (H&K);
# weight 3.5 (3.49 kg empty, GoM's rifles weigh their kilograms); sound 193 / 55 (the main mod's model for GoM's
# M4A1: 5.56 from 14.5").
HK416_TEX = 'weapons/firearms/assault_rifles/AR15'
HK416_BODIES = [('HK416', 'HK416_BODY'), ('HK416_RD', 'HK416_BODY_RD'), ('HK416_FD', 'HK416_BODY_FD'),
                ('HK416_RDX', 'HK416_BODY_RDX'), ('HK416_FDX', 'HK416_BODY_FDX')]
HK416_PARTS = [('HK416_Integrated_Stock_Folded', 'StockIntegrated', None),
               ('HK416_Integrated_Stock_Deployed', 'StockIntegrated', 0.2),
               ('HK416_Integrated_Rail_Up', 'RailUp', None), ('HK416_Integrated_Rail_Down', 'RailDown', None),
               ('HK416_Integrated_Rail_Left', 'RailLeft', None), ('HK416_Integrated_Rail_Right', 'RailRight', None)]


def hk416():
    pts = load_points('hk416_points.json')
    out = [f"module {M} {{\n"]
    for model, node in HK416_BODIES:
        out.append(f"""
    model {model} {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK416|{node},
        texture  = {TEX}/HK416,
        cullFace = None,
""")
        for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'charging_handle_open', 'canon', 'stock_folded',
                     'scope', 'foregrip', 'bipod', 'light_left', 'laser_right'):
            out.append(attachment(name, pts[name]))
        out.append("    }\n")
    # H&K's selector labels on their own small texture (the AR15's has no red or white), drawn through the always
    # fitted left rail part
    out.append(f"""
    model HK416_MARKINGS {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK416|HK416_MARKINGS,
        texture  = {TEX}/HK416_MARKINGS,
        cullFace = None,
    }}
""")
    for node in ('BOLT', 'CHARGING_HANDLE', 'STOCK'):
        out.append(f"""
    model HK416_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK416|HK416_{node},
        texture  = {TEX}/HK416,
        cullFace = None,
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_hk416.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.HK416_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.HK416_BOLT bolt_fired bolt_fired,",
             f"{w}MarzGuns.Charging_Handle_Close {M}.HK416_CHARGING_HANDLE charging_handle_lock charging_handle_lock,",
             f"{w}MarzGuns.Charging_Handle_Open {M}.HK416_CHARGING_HANDLE charging_handle_open charging_handle_open,",
             f"{w}{M}.HK416_Integrated_Stock_Folded {M}.HK416_STOCK stock_folded stock_folded,",
             f"{w}{M}.HK416_Integrated_Stock_Deployed {M}.HK416_STOCK stock stock,",
             f"{w}{M}.HK416_Integrated_Rail_Left {M}.HK416_MARKINGS markings markings,"]
    lines += [f"{w}MarzGuns.{m} MarzGuns.{STANAG_MODEL[m]} magazine magazine," for m in STANAGS]
    lines += [f"{w}MarzGuns.AR_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,"]
    lines += [f"{w}MarzGuns.{p} MarzGuns.{p} canon canon," for p in AR_MUZZLE]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.{b} MarzGuns.{b} bipod bipod," for b in ('Bipod_Deployed', 'Bipod_Folded')]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    items = [f"module {M} {{\n", f"""
    item HK416 {{
        MinDamage                    = 1.0,
        MaxDamage                    = 1.4,
        CriticalChance               = 18.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 3.5,
        HitChance                    = 52,
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = 15,
        RecoilDelay                  = 13,
        MaxRange                     = 40.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['HK416'][0]},
        MaxSightRange                = {SIGHT['HK416'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.75,
        ConditionLowerChanceOneIn    = 250,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 1.8,
        DoorDamage                   = 3,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 3.5,
        MetalValue                   = 30.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_556x45,
        AmmoBox                      = MarzGuns.556x45_Box,
        ClipSize                     = 30,
        MagazineType                 = MarzGuns.556x45Magazine30_STANAG,
        MaxAmmo                      = 30,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_HK416,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.HK416,
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = M16Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 1.9,
        SoundRadius                  = 193,
        SoundVolume                  = 55,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for part, ptype, weight in HK416_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_hk416.txt', ''.join(items))
    # GoM repairs its M4A1 with Aiming=3
    write(f'scripts/{M}/fixing_hk416.txt', f"""module Base {{
    fixing Fix HK416 {{
        Require = {M}.HK416,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.HK416'] = 'HK416 Assault Rifle'                 # GoM's "M4A1 Assault Rifle" (user, 2026-11-13)
    names[f'{M}.HK416_Integrated_Stock_Folded'] = 'HK416 Integrated Stock (Folded)'
    names[f'{M}.HK416_Integrated_Stock_Deployed'] = 'HK416 Integrated Stock (Deployed)'
    for part, ptype, _ in HK416_PARTS[2:]:
        names[f'{M}.{part}'] = 'HK416 Integrated Rail (%s)' % ptype[4:]
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# H&K HK417 16" "Recce" and 20" "Sniper" (user, 2026-11-13, TODO.md "the HK416 / HK417 set"; docs/post93_design.md
# "H&K HK417"; meshes and points: scripts/post93/build_hk417.py on GoM's AR15 and its texture; registries:
# shared/GunsOfTienPost93/HK417.lua). The HK416's 7.62x51mm big brother in its original pattern (2006-): one receiver,
# H&K's grip and telescopic stock, H&K's own translucent 10 and 20-round magazines (profile "7.62x51mm HK417": real
# HK417 magazines fit neither the SR-25 nor the SCAR-H), four integrated rails (hidden parts as the HK416's), the
# SCAR-H's 7.62x51mm mount device and SOCOM762-RC at canon (5/8x24, as the SCAR-H), iron sights following the optic
# (the HK416's states). Auto / Single at 600 rpm (H&K).
# Stats: the Recce as our SCAR-H (the same 16" 7.62x51), a little steadier from the free-floating barrel and its
# weight (HitChance 53, jam 0.5, condition 1 in 250 as the HK416), 4.1 (about 4.05 kg); the Sniper as our Mk 11 (20",
# an accurized barrel: HitChance 56, crit 40) but select fire, 4.3 (about 4.23 kg), slower to bring up.
# Sound from sound_model.py's 7.62x51 (46 grains, 22" reference): 16" 231 / 66, 20" 216 / 62; the SCAR-H's and
# Mk 11's shot (MSR788Shoot at gain 2.5), GoM's M16 handling sounds.
HK417_GUNS = {
    'HK417': dict(name='HK417 Battle Rifle', min=1.3, max=1.8, crit=30.0, critmult=5.0, hit=53, aim=50, recoil=15,
                  range=60.0, sight=SIGHT['HK417'], cond=250, weight=4.1, radius=231, volume=66),
    'HK417S': dict(name='HK417 Marksman Rifle', min=1.3, max=2.1, crit=40.0, critmult=5.0, hit=56, aim=55, recoil=15,
                   range=65.0, sight=SIGHT['HK417S'], cond=260, weight=4.3, radius=216, volume=62),
}
HK417_STATES = ['', '_RD', '_FD']
HK417_MAGS = [('762x51Magazine20_HK417', 20, 0.15), ('762x51Magazine10_HK417', 10, 0.1),
              ('762x51Magazine50_HK417', 50, 0.5)]        # H&K's 50-round drum (2026-12-02; the D-50 / SCAR-H drum's 0.5)
HK417_DRUM = '762x51Magazine50_HK417'                     # its own mesh file and texture (build_hk417.py build_drum)
HK417_PARTS = [('HK417_Integrated_Stock_Folded', 'StockIntegrated', None),
               ('HK417_Integrated_Stock_Deployed', 'StockIntegrated', 0.2),
               ('HK417_Integrated_Rail_Up', 'RailUp', None), ('HK417_Integrated_Rail_Down', 'RailDown', None),
               ('HK417_Integrated_Rail_Left', 'RailLeft', None), ('HK417_Integrated_Rail_Right', 'RailRight', None)]


def hk417():
    allpts = load_points('hk417_points.json')
    out = [f"module {M} {{\n"]
    for gun in HK417_GUNS:
        pts = allpts[gun]
        for suffix in HK417_STATES:
            out.append(f"""
    model {gun}{suffix} {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK417|{gun}_BODY{suffix},
        texture  = {TEX}/HK417,
        cullFace = None,
""")
            for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'charging_handle_open', 'canon', 'stock_folded',
                         'scope', 'foregrip', 'bipod', 'light_left', 'laser_right'):
                out.append(attachment(name, pts[name]))
            out.append("    }\n")
    out.append(f"""
    model HK417_MARKINGS {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK417|HK417_MARKINGS,
        texture  = {TEX}/HK416_MARKINGS,
        cullFace = None,
    }}
""")
    for node in ('BOLT', 'CHARGING_HANDLE', 'STOCK'):
        out.append(f"""
    model HK417_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK417|HK417_{node},
        texture  = {TEX}/HK417,
        cullFace = None,
    }}
""")
    # the magazines in GoM's STANAG frame at the gun's `magazine` point, GoM's floor pose
    for mag, _, _ in HK417_MAGS:
        fbx, tex = (('GunsOfTienPost93_HK417_drum', mag) if mag == HK417_DRUM
                    else ('GunsOfTienPost93_HK417_magazines', 'HK417_MAG'))
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/{fbx}|{mag},
        texture  = {TEX}/{tex},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_hk417.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.HK417_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.HK417_BOLT bolt_fired bolt_fired,",
             f"{w}MarzGuns.Charging_Handle_Close {M}.HK417_CHARGING_HANDLE charging_handle_lock charging_handle_lock,",
             f"{w}MarzGuns.Charging_Handle_Open {M}.HK417_CHARGING_HANDLE charging_handle_open charging_handle_open,",
             f"{w}{M}.HK417_Integrated_Stock_Folded {M}.HK417_STOCK stock_folded stock_folded,",
             f"{w}{M}.HK417_Integrated_Stock_Deployed {M}.HK417_STOCK stock stock,",
             f"{w}{M}.HK417_Integrated_Rail_Left {M}.HK417_MARKINGS markings markings,"]
    lines += [f"{w}{M}.{m} {M}.{m} magazine magazine," for m, _, _ in HK417_MAGS]
    lines += [f"{w}{M}.SCARH_Muzzle_Mount_Device {M}.SCARH_Muzzle_Mount_Device canon canon,",
              f"{w}{M}.SCARH_Suppressor {M}.SCARH_Suppressor canon canon,"]
    lines += MD.model_lines(w, f"{M}.HK417")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.{b} MarzGuns.{b} bipod bipod," for b in ('Bipod_Deployed', 'Bipod_Folded')]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    items = [f"module {M} {{\n"]
    for gun, s in HK417_GUNS.items():
        items.append(f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = {s['critmult']},
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {s['sight'][0]},
        MaxSightRange                = {s['sight'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.5,
        ConditionLowerChanceOneIn    = {s['cond']},
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 6,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = 45.0,
        FireMode                     = Single,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x51,
        AmmoBox                      = MarzGuns.762x51_Box,
        ClipSize                     = 20,
        MagazineType                 = {M}.762x51Magazine20_HK417,
        MaxAmmo                      = 20,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = MSR788Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 2.5,
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
""")
    # H&K's polymer magazines: GoM's weights (its FAL / SCAR-H 20 0.15, PMAG 10 0.1)
    for mag, rounds, weight in HK417_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = swmg:bullet_762x51,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {';'.join(f'{M}.{g}' for g in HK417_GUNS)},
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in HK417_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_hk417.txt', ''.join(items))
    write(f'scripts/{M}/fixing_hk417.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in HK417_GUNS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, s in HK417_GUNS.items():
        names[f'{M}.{gun}'] = s['name']                 # GoM's "G3 Battle Rifle", "M24 Sniper Rifle"
    names[f'{M}.762x51Magazine20_HK417'] = 'HK417 20Rds 7.62x51mm Magazine'
    names[f'{M}.762x51Magazine10_HK417'] = 'HK417 10Rds 7.62x51mm Magazine'
    names[f'{M}.762x51Magazine50_HK417'] = 'HK417 50Rds Drum 7.62x51mm Magazine'     # as "SCAR-H 50Rds Drum ..."
    names[f'{M}.HK417_Integrated_Stock_Folded'] = 'HK417 Integrated Stock (Folded)'
    names[f'{M}.HK417_Integrated_Stock_Deployed'] = 'HK417 Integrated Stock (Deployed)'
    for part, ptype, _ in HK417_PARTS[2:]:
        names[f'{M}.{part}'] = 'HK417 Integrated Rail (%s)' % ptype[4:]
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Walther's HK416 .22 LR pistol (user, 2026-11-13: both generations decided, then "let's use walther's": only this
# one ships, the M-LOK one is shelved; docs/post93_design.md "H&K HK416 .22 LR pistols"; meshes and points:
# scripts/post93/build_hk416_22.py on GoM's AR15 and its texture; registries: shared/GunsOfTienPost93/HK416_22.lua).
# Carl Walther's HK416 .22 Tactical Pistol (about 2009/10-2018): blowback .22 LR, no stock and no buffer tube, a short
# quad rail, the barrel in a long round shroud (a plain barrel shroud, not a suppressor: user, 2026-11-13, "Plain
# shroud, loud", replacing the integral suppressor first decided), H&K-style hooded front and rotary diopter rear on
# the rail, H&K's grip and selector labels.
# Held like a pistol (the Vector SDP's way: turned nodes and points, GoM's handgun item lines, the back slot),
# semi-automatic only as the real pistol (user, 2026-11-14; it was select fire Auto / Single): FireMode Single, no
# FireModePossibilities, as the MDRs. Iron sights: the rear taken off under any
# red dot (HK416QR22_RD), both under a magnified scope (_FD). H&K's polymer .22 magazines, 10 straight, 20 and 30
# curved, in the main mod's ".22 LR" family. Rails: optics on the top, GoM's foregrips underneath (user, 2026-11-13:
# "let it take a foregrip", as the pistol-held MP7A2 and Vector SDP do), lights left, lasers right (integrated,
# hidden parts as the HK416's).
# Stats (.22 LR from 9": about 137 J against a 9 mm pistol's 500): damage 0.3-0.6, crit 25, HitChance 55, aiming 20,
# almost no recoil (6), range 22, a dirty rimfire blowback wears (1 in 180) and jams more (1.0); weight 2.2 (5.0 lb
# empty, 2.27 kg). Sound: sound_model.py's .22 LR from 9" (2 grains, subsonic from this barrel), 71 / 20; the shot
# is the main mod's .22 LR sound, GunsOfTien_22LRShoot (sounds_22lr.txt: vanilla's Trapper carbine event, every .22
# LR gun's), at GoM's
# pistol gain 1.5, with the handgun muzzle flash.
HK416QR22_BODIES = [('HK416QR22', 'HK416QR22_BODY'), ('HK416QR22_RD', 'HK416QR22_BODY_RD'),
                    ('HK416QR22_FD', 'HK416QR22_BODY_FD')]
HK416QR22_MAGS = [('22LRMagazine10_HK416', 10, 0.06), ('22LRMagazine20_HK416', 20, 0.08),
                  ('22LRMagazine30_HK416', 30, 0.12)]
HK416QR22_PARTS = [('HK416QR22_Integrated_Rail_Up', 'RailUp'), ('HK416QR22_Integrated_Rail_Down', 'RailDown'),
                   ('HK416QR22_Integrated_Rail_Left', 'RailLeft'), ('HK416QR22_Integrated_Rail_Right', 'RailRight')]


def hk416qr22():
    pts = load_points('hk416_22_points.json')['HK416QR22']
    out = [f"module {M} {{\n"]
    for model, node in HK416QR22_BODIES:
        out.append(f"""
    model {model} {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK416QR22|{node},
        texture  = {HK416_TEX},
        cullFace = None,
""")
        for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'charging_handle_open', 'scope', 'foregrip',
                     'light_left', 'laser_right', 'rifle_back', 'rifle_back_bag'):
            out.append(attachment(name, pts[name]))
        # the .22 LR mount and the Sparrow 22 (muzzle_devices.py): the shroud's front on the bore, where the real
        # barrel's thread sits under the end cap (the points file's own `canon` is the rail's end, unused)
        out.append(attachment('canon', pts['muzzle']['offset'], [0, 0, 0]))
        out.append("    }\n")
    out.append(f"""
    model HK416QR22_MARKINGS {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK416QR22|HK416QR22_MARKINGS,
        texture  = {TEX}/HK416_MARKINGS,
        cullFace = None,
    }}
""")
    for node in ('BOLT', 'CHARGING_HANDLE'):
        out.append(f"""
    model HK416QR22_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_HK416QR22|HK416QR22_{node},
        texture  = {HK416_TEX},
        cullFace = None,
    }}
""")
    # the magazines upright in GoM's STANAG frame (the gun's turned `magazine` point turns them), GoM's floor pose
    for mag, _, _ in HK416QR22_MAGS:
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_HK416_22_magazines|{mag},
        texture  = {TEX}/HK416_22_MAG,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_hk416_22.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.HK416QR22_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.HK416QR22_BOLT bolt_fired bolt_fired,",
             f"{w}MarzGuns.Charging_Handle_Close {M}.HK416QR22_CHARGING_HANDLE charging_handle_lock "
             f"charging_handle_lock,",
             f"{w}MarzGuns.Charging_Handle_Open {M}.HK416QR22_CHARGING_HANDLE charging_handle_open "
             f"charging_handle_open,",
             f"{w}{M}.HK416QR22_Integrated_Rail_Left {M}.HK416QR22_MARKINGS markings markings,"]
    lines += [f"{w}{M}.{m} {M}.{m} magazine magazine," for m, _, _ in HK416QR22_MAGS]
    lines += MD.model_lines(w, f"{M}.HK416QR22")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    items = [f"module {M} {{\n", f"""
    item HK416QR22 {{
        MinDamage                    = 0.3,
        MaxDamage                    = 0.6,
        CriticalChance               = 25.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 3.0,
        HitChance                    = 55,
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = 20,
        RecoilDelay                  = 6,
        MaxRange                     = 22.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['HK416QR22'][0]},
        MaxSightRange                = {SIGHT['HK416QR22'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1.0,
        ConditionLowerChanceOneIn    = 180,
        ConditionMax                 = 10,
        PushBackMod                  = 0.2,
        StopPower                    = 0.8,
        DoorDamage                   = 1,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 2.2,
        MetalValue                   = 25.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_22lr,
        AmmoBox                      = GunsOfTien.22LR_Box,
        ClipSize                     = 20,
        MagazineType                 = {M}.22LRMagazine20_HK416,
        MaxAmmo                      = 20,
        Reloadtime                   = 25,
        WeaponReloadType             = handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_HK416QR22,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Handgun,
        WeaponSprite                 = {M}.HK416QR22,
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = GunsOfTien_22LRShoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 1.5,
        SoundRadius                  = 71,
        SoundVolume                  = 20,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_handgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for mag, rounds, weight in HK416QR22_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = gunsoftien:bullet_22lr,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {M}.HK416QR22,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype in HK416QR22_PARTS:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_hk416_22.txt', ''.join(items))
    write(f'scripts/{M}/fixing_hk416_22.txt', f"""module Base {{
    fixing Fix HK416QR22 {{
        Require = {M}.HK416QR22,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.HK416QR22'] = 'HK416 .22 Quad Rail Pistol'          # named by its rail (user, 2026-11-13)
    names[f'{M}.22LRMagazine10_HK416'] = 'HK416 10Rds .22 LR Magazine'
    names[f'{M}.22LRMagazine20_HK416'] = 'HK416 20Rds .22 LR Magazine'
    names[f'{M}.22LRMagazine30_HK416'] = 'HK416 30Rds .22 LR Extended Magazine'
    for part, ptype in HK416QR22_PARTS:
        names[f'{M}.{part}'] = 'HK416 .22 Integrated Rail (%s)' % ptype[4:]
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# The OTs-14 Groza (user, 2026-11-11 / 12; docs/post93_design.md "OTs-14 Groza family"; meshes and points:
# scripts/post93/build_groza.py; registries: shared/GunsOfTienPost93/Groza.lua). TsKIB SOO's bullpup on the AKS-74U's
# mechanism, shown in April 1994. Three regular guns on one atlas (the GP-25 version is its own, later):
# - GROZA1 "Groza-1": 7.62x39, the long barrel (GROZA_BODY), forend and front grip; GoM's "762x39" magazines (its 30
#   and 75 box at our size, the main mod's RPK 40 and drum); GoM's AK muzzle mount and PBS-1 (so US Subsonic cycles it);
# - GROZA2 "Groza-2 Prototype": 5.45x39, the compact OTs-14-4A of the user's photo, no forend; held like a pistol
#   (user, 2026-11-12: "hold Groza-2 using handgun stance"), as GoM's MP5K and our MP7: GROZA2_HELD (the body turned
#   180 degrees about the bore) and its turned points (groza_points.json "held"), GoM's handgun item lines
#   (GUN_HANDGUN's); GoM's "545x39" magazines (Bakelite 30 / 45 / 60, the 100 drum) at our size; GoM's AK muzzle
#   mount and PBS-1 as the Groza-1 (user, 2026-11-23: "Can't Groza-2 take this too?"), as GoM's AK-74 and AKS-74U;
# - GROZA4 "Groza-4": 9x39, the short barrel in the forend (GROZA4_BODY), front grip; GoM's AS VAL 10 / 20 / 30 at our
#   size; its suppressor built in (user, 2026-11-12: "9x39 default ammo is treated as subsonic... but the gun took the
#   stats into its own", GoM's AS VAL): the quiet sound in the gun's own stats (GoM's AS VAL lines, CapGunRevolverShoot
#   at gain 0.8, no muzzle flash) and the can drawn by a hidden part that cannot come off (as the SR-25's scope).
# All: GoM's Picatinny Rail (Up) drawn as GROZA_RAIL_UP (a base clamped on the carrying handle with GoM's own rail on
# it) and GoM's optics on it; the AK carrier and handle as one part on GoM's bolt swap; Auto / Single at 700 rpm.
# Stats from GoM's AK-47 (Groza-1), AKS-74U (Groza-2) and AS VAL (Groza-4), a bullpup's steadier hold (HitChance a
# little up); sounds from sound_model.py: 7.62x39 from 16.5" = 175 / 50 (GoM's AK-47's), 5.45 from about 8" =
# 205 / 59 (its AKS-74U's), the Groza-4 24 / 6: a bit louder than GoM's AS VAL (22 / 6 in the main mod's
# SoundTable, the user's figure for the integrally suppressed guns), as in real life (user, 2026-11-12: "make the groza
# louder as it's louder in real life", then "just a bit", "like maybe a 24 / 6"): the AS VAL's can wraps a ported barrel, the
# Groza's is a plain can on the muzzle of an ordinary one.
GROZAS = {
    'GROZA1': dict(body='GROZA_BODY', mag_point='magazine_762x39', muzzle='muzzle_long', canon='long',
                   name='Groza-1 Assault Rifle', min=1.5, max=1.8, crit=25.0, critmult=6.0, hit=52, aim=50,
                   range=50.0, sight=SIGHT['GROZA1'], jam=0.5, cond=300, weight=3.0, ammo='swmg:bullet_762x39',
                   box='MarzGuns.762x39_Box', mag='MarzGuns.762x39Magazine30', clip=30, shoot='JS14Shoot', gain=2.0,
                   radius=175, volume=50),
    'GROZA2': dict(body='GROZA2_HELD', held=True, mag_point='magazine_545x39', muzzle='muzzle_compact', canon='compact',
                   name='Groza-2 Prototype Assault Rifle', min=1.0, max=1.6, crit=25.0, critmult=3.0, hit=35, aim=25,
                   range=40.0, sight=SIGHT['GROZA2'], jam=0.5, cond=250, weight=2.6, ammo='swmg:bullet_545x39',
                   box='MarzGuns.545x39_Box', mag='MarzGuns.545x39Magazine30_Bakelite', clip=30, shoot='JS14Shoot',
                   gain=2.0, radius=205, volume=59),
    'GROZA4': dict(body='GROZA4_BODY', mag_point='magazine', muzzle='muzzle', canon='integral', flash=False,
                   name='Groza-4 Assault Rifle', min=0.7, max=1.4, crit=20.0, critmult=4.5, hit=52, aim=35,
                   range=45.0, sight=SIGHT['GROZA4'], jam=1.0, cond=250, weight=2.7, ammo='swmg:bullet_9x39',
                   box='MarzGuns.9x39_Box', mag='MarzGuns.9x39Magazine20', clip=20, shoot='CapGunRevolverShoot',
                   gain=0.8, radius=24, volume=6),
}
# GROZAGL "Groza-1 Assault Rifle with GP-25" (user, 2026-11-12: "Make the Groza-1 with GP-25 now"), built as GoM's
# M16A2_M203 (its "M16A2 Assault Rifle with M203"): the Groza-1 on GROZAGL_BODY (the GP-25's casing as the handguard,
# its trigger base in place of the rifle's guard), the Groza-1's stats, parts and magazines, heavier by the launcher
# (GoM: the M16A2 3.4, with the M203 4.7; the GP-25 is 1.5 kg and replaces the forend: 3.0 + 1.2); a hidden
# GROZAGL_GP25_Integrated part (PartType Underbarrel, GoM's M16A2_M203_Integrated) that Gunworks' Underbarrel swaps for
# the launcher weapon GROZAGL_GP25 (shared/GunsOfTienPost93/Groza.lua), drawn with its own model: the same body with
# its muzzle at the GP-25's bore (`muzzle_gl`), as GoM's M16A2_M203_Underbarrel.
GROZAS['GROZAGL'] = dict(GROZAS['GROZA1'], body='GROZAGL_BODY', name='Groza-1 Assault Rifle with GP-25', weight=4.2)
GROZA_GL_LAUNCHER_MODEL = dict(GROZAS['GROZAGL'], muzzle='muzzle_gl', canon_muzzle='muzzle_long')

GROZA_MAGS = {   # GoM's magazines each takes, and the model it is drawn with at our size
    'GROZA1': [('MarzGuns.762x39Magazine30', 'GunsOfTien.762x39Magazine30_GoT'),
               ('MarzGuns.762x39Magazine75', 'GunsOfTien.762x39Magazine75_GoT'),
               ('GunsOfTien.762x39Magazine40_RPK', 'GunsOfTien.762x39Magazine40_RPK'),
               ('GunsOfTien.762x39Drum75_RPK', 'GunsOfTien.762x39Drum75_RPK')],
    'GROZA2': [('MarzGuns.545x39Magazine%s' % n, 'GunsOfTien.545x39Magazine%s_GoT' % n)
               for n in ('30_Bakelite', '45_Bakelite', '60_Bakelite', '100_Drum')],
    'GROZA4': [('MarzGuns.9x39Magazine%d' % n, f'{M}.9x39Magazine%d_GoT' % n) for n in (10, 20, 30)],
}
GROZA_MAGS['GROZAGL'] = GROZA_MAGS['GROZA1']
GROZA_GOT_SCALE = round(0.603 / 0.645, 4)          # GoM's rifles' magazines at our size (build_rpk.py's SCALE)
GOM_9X39_PROP2 = ('0.0279 0.0937 -0.0020', '-86.2737 31.4012 -93.4148')   # GoM's own, kept unscaled (HandMagazines)
# the AK thread: GoM's AK-47 has its canon 0.0096 behind the end of its barrel (14.9 mm at 0.645), 0.0090 at our 0
# .603. Until 2026-12-01 this was 0.0282, taken from GoM's AK-47 muzzle *point*, which sits 0.02 ahead of its barr
# el: parts started 3 cm too far back and the AKM slant compensator ended flush with the barrel (scripts/muzzle_fit_audit.py)
GROZA_AK_CANON_BACK = 0.0090


def grozas():
    pts = load_points('groza_points.json')
    out = [f"module {M} {{\n"]
    for gun, g in list(GROZAS.items()) + [('GROZAGL_GP25', GROZA_GL_LAUNCHER_MODEL)]:
        muzzle = pts[g['muzzle']]
        if g.get('held'):           # held like a pistol: the turned body's points, all of them precomputed
            out.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTienPost93_GROZA|{g['body']},
        texture  = {TEX}/GROZA,
        cullFace = None,
""")
            for name, value in pts['held'].items():
                out.append(attachment(name, value))
            if g['canon'] == 'compact':
                # the Groza-1's AK canon (GROZA_AK_CANON_BACK behind the muzzle, on the bore) on the turned body;
                # GoM's AK mount and PBS-1 (modelled upright) turned with it, as its magazines and optics
                o = pts['held']['muzzle']['offset']
                out.append(attachment('canon', [o[0], round(o[1] - GROZA_AK_CANON_BACK, 4), o[2]],
                                      pts['held']['magazine']['rotate']))
            out.append("    }\n")
            continue
        out.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTienPost93_GROZA|{g['body']},
        texture  = {TEX}/GROZA,
        cullFace = None,
""")
        out.append(attachment('muzzle', muzzle, [-90, 0, -180]))
        out.append(attachment('world', pts['world']))
        out.append(attachment('magazine', pts[g['mag_point']]))
        for name in ('bolt_fired', 'rail_up', 'scope'):
            out.append(attachment(name, pts[name]))
        if g['canon'] == 'integral':
            out.append(attachment('canon', pts['canon']))
        elif g['canon'] == 'long':
            o = pts[g.get('canon_muzzle', g['muzzle'])]['offset']
            out.append(attachment('canon', [o[0], round(o[1] - GROZA_AK_CANON_BACK, 4), o[2]], [0, 0, 0]))
        out.append("    }\n")
    for node in ('GROZA_BOLT', 'GROZA_RAIL_UP'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_GROZA|{node},
        texture  = {TEX}/GROZA,
        cullFace = None,
    }}
""")
    out.append(f"""
    model GROZA_Suppressor {{
        mesh     = weapons/parts/GunsOfTienPost93_GROZA_parts|GROZA_Suppressor,
        texture  = {TEX}/GROZA_Suppressor,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    for n in (10, 20, 30):
        out.append(f"""
    model 9x39Magazine{n}_GoT {{
        mesh     = weapons/magazines/assault_rifles|9x39Magazine{n},
        texture  = weapons/magazines/assault_rifles/9x39Magazine{n},
        cullFace = None,
        scale    = {GROZA_GOT_SCALE:.4f},
        attachment Bip01_Prop2 {{ offset = {GOM_9X39_PROP2[0]}, rotate = {GOM_9X39_PROP2[1]}, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_groza.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    items = [f"module {M} {{\n"]
    for gun, g in GROZAS.items():
        lines = [f"{w}MarzGuns.Bolt_Lock {M}.GROZA_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {M}.GROZA_BOLT bolt_fired bolt_fired,"]
        lines += [f"{w}{mag} {model} magazine magazine," for mag, model in GROZA_MAGS[gun]]
        lines += [f"{w}MarzGuns.Picatinny_Rail_Up {M}.GROZA_RAIL_UP rail_up rail_up,"]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
        if g['canon'] in ('long', 'compact'):
            lines += [f"{w}MarzGuns.AK_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,",
                      f"{w}MarzGuns.PBS-1_Suppressor MarzGuns.PBS-1_Suppressor canon canon,"]
            lines += MD.model_lines(w, f"{M}.{gun}")
        elif g['canon'] == 'integral':
            lines += [f"{w}{M}.GROZA4_Integrated_Suppressor {M}.GROZA_Suppressor canon canon,"]
        if gun == 'GROZAGL':
            gl_lines = list(lines)      # the launcher weapon draws the rifle's parts too (Gunworks clones them onto it)
        text = f"""
    item {gun} {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = {g['critmult']},
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = 15,
        MaxRange                     = {g['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {g['sight'][0]},
        MaxSightRange                = {g['sight'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {g['jam']},
        ConditionLowerChanceOneIn    = {g['cond']},
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 40.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {g['ammo']},
        AmmoBox                      = {g['box']},
        MagazineType                 = {g['mag']},
        MaxAmmo                      = {g['clip']},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = {g['shoot']},
        UnequipSound                 = M16UnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""
        if g.get('held'):           # GoM's handgun-held lines (GUN_HANDGUN's edits of GUN_COMMON)
            for a, b in (("WeaponReloadType             = boltaction,", "WeaponReloadType             = handgun,"),
                         ("        TwoHandWeapon                = true,\n", ""),
                         ("        RequiresEquippedBothHands    = true,\n", ""),
                         ("        IdleAnim                     = Idle_Weapon2,\n", ""),
                         ("SwingAnim                    = Rifle,", "SwingAnim                    = Handgun,"),
                         ("MuzzleFlashModelKey          = muzzle_flash_shotgun,",
                          "MuzzleFlashModelKey          = muzzle_flash_handgun,")):
                assert a in text, a
                text = text.replace(a, b)
        if g.get('flash') is False:  # GoM's AS VAL has no muzzle flash
            text = text.replace("        MuzzleFlashModelKey          = muzzle_flash_shotgun,\n", "")
        items.append(text)
    # The GP-25 as a weapon (GoM's M203_Weapon / CAR15_M203_Weapon, its stats and sounds: 40mm, one round, GoM's
    # double-barrel reload), drawn as the Groza with its muzzle at the GP-25's bore. Its VOG-25 grenade is caseless, so
    # nothing is left to pull out (ManuallyRemoveSpentRounds false; GoM's M203 keeps its spent case). GoM's 40mm
    # family (the M203's rounds) stands in for the VOG-25: the same 40 mm bore, and GoM has no other grenade round.
    items.append(f"""
    item GROZAGL_GP25 {{
        MinDamage                    = 1.8,
        MaxDamage                    = 2.0,
        CriticalChance               = 70.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 12.0,
        HitChance                    = 65,
        AimingPerkHitChanceModifier  = 4,
        AimingMod                    = 2.0,
        Aimingtime                   = 40,
        MaxRange                     = 10.0,
        MinSightRange                = {SIGHT['GROZAGL_GP25'][0]},
        MaxSightRange                = {SIGHT['GROZAGL_GP25'][1]},
        MinRange                     = 0.67,
        MinAngle                     = 0.9,
        JamGunChance                 = 0,
        ConditionLowerChanceOneIn    = 50,
        ConditionMax                 = 8,
        DoorDamage                   = 30,
        MaxHitcount                  = 9,
        PiercingBullets              = false,
        Projectilecount              = 9,
        ProjectileSpread             = 3.5,
        ProjectileWeightCenter       = 1.0,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        AttachmentType               = Rifle,
        Weight                       = {GROZAS['GROZAGL']['weight']},
        MetalValue                   = 80.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        IsAimedFirearm               = true,
        IsAimedHandWeapon            = true,
        AmmoType                     = swmg:round_40mm_buckshot,
        AmmoBox                      = MarzGuns.40mm_Box_Buckshot,
        MaxAmmo                      = 1,
        HaveChamber                  = false,
        InsertAllBulletsReload       = true,
        needtobeclosedoncereload     = true,
        Icon                         = GunsOfTienPost93_GROZAGL,
        AimReleaseSound              = DoubleBarrelShotgunAimRelease,
        BreakSound                   = DoubleBarrelShotgunBreak,
        BringToBearSound             = DoubleBarrelShotgunBringToBear,
        ClickSound                   = DoubleBarrelShotgunJam,
        DropSound                    = DoubleBarrelShotgunDrop,
        EjectAmmoStartSound          = DoubleBarrelShotgunEjectAmmoStart,
        EjectAmmoSound               = DoubleBarrelShotgunEjectAmmo,
        EjectAmmoStopSound           = DoubleBarrelShotgunEjectAmmoStop,
        EquipSound                   = DoubleBarrelShotgunEquip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = DoubleBarrelShotgunInsertAmmoStart,
        InsertAmmoSound              = DoubleBarrelShotgunInsertAmmo,
        InsertAmmoStopSound          = DoubleBarrelShotgunInsertAmmoStop,
        ManuallyRemoveSpentRounds    = false,
        MuzzleFlashModelKey          = muzzle_flash_shotgun_double_barrel,
        PushBackMod                  = 0.8,
        RackAfterShoot               = false,
        Ranged                       = true,
        RangeFalloff                 = true,
        RecoilDelay                  = 30,
        Reloadtime                   = 25,
        RequiresEquippedBothHands    = true,
        RunAnim                      = Run_Weapon2,
        ShellFallSound               = DoubleBarrelShotgunCartridgeFall,
        SoundGain                    = 4.0,
        SoundRadius                  = 300,
        SoundVolume                  = 300,
        StopPower                    = 40.0,
        SubCategory                  = Firearm,
        SwingSound                   = DoubleBarrelShotgunShoot,
        Swingtime                    = 2.0,
        Tags                         = base:hasmetal;base:firearm,
        TwoHandWeapon                = true,
        UnequipSound                 = DoubleBarrelShotgunUnEquip,
        UseEndurance                 = false,
        WeaponReloadType             = doublebarrelshotgun,
        WeaponSprite                 = {M}.GROZAGL_GP25,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 5,
        AngleFalloff                 = true,
        KnockBackOnNoDeath           = true,
{chr(10).join(gl_lines)}
    }}

    item GROZAGL_GP25_Integrated {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = Underbarrel,
        Weight          = 0.2,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    # the Groza-4's built-in can: a hidden part that cannot come off (the SR-25's integrated parts), no stats of its own
    items.append(f"""
    item GROZA4_Integrated_Suppressor {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = Canon,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    for n in (10, 20, 30):     # GoM's AS VAL magazines at our size in the off hand (the main mod's HandMagazines.lua)
        items.append(f"""
    item 9x39Magazine{n}_Hand {{
        DisplayCategory  = WeaponMagazine,
        ItemType         = base:normal,
        Icon             = 9x39Magazine{n},
        Weight           = 0.0,
        Hidden           = true,
        StaticModel      = {M}.9x39Magazine{n}_GoT,
        WorldStaticModel = {M}.9x39Magazine{n}_GoT,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_groza.txt', ''.join(items))
    # GoM repairs its AKs with Aiming=3
    write(f'scripts/{M}/fixing_groza.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in GROZAS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, g in GROZAS.items():
        names[f'{M}.{gun}'] = g['name']      # GoM's "AS VAL Assault Rifle"; "Prototype" as the UCP's (user)
    names.pop(f'{M}.GROZA_Suppressor', None)          # detachable until 2026-11-12
    names[f'{M}.GROZA4_Integrated_Suppressor'] = 'Groza-4 Integrated Suppressor'
    names[f'{M}.GROZAGL_GP25'] = 'GP-25 Grenade Launcher'                     # GoM: "M203 Grenade Launcher"
    names[f'{M}.GROZAGL_GP25_Integrated'] = 'GP-25 Integrated Grenade Launcher'
    for n in (10, 20, 30):
        names[f'{M}.9x39Magazine{n}_Hand'] = f'AS VAL {n}Rds 9x39mm Magazine'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Izhmash SV-98 (user, 2026-11-20; docs/post93_design.md "SV-98 and SV-99"; meshes and points:
# scripts/post93/build_sv98.py; registries: shared/GunsOfTienPost93/SV98.lua). The plywood-stock rifle of 1998-2000:
# its own 10-round magazine, the rail on the receiver (modelled; a hidden integrated rail is the parent of GoM's
# optics, the Mk 11's way), the bipod in the forend (two hidden parts drawn with their own models, GoM's M24 way),
# GoM's bolt swap (the bolt and handle back). Stats: GoM's M24 (the closest GoM gun, its 7.62x51 from 24") with the
# 7.62x54R's 7N1 / 7N14 a little harder (Min / Max 1.75 / 2.05), the 650 mm cold-hammered barrel steadier (Hit 57),
# 5.8 kg (Kalashnikov's figure without optic or suppressor; GoM's M24 5.3) slower to bring up (Aiming Time 70, higher
# is slower); GoM's M24 sounds and shot; sound 220 / 63 (the main mod's sound_model.py: 7.62x54R from 25.6").
SV98_TEX = f'{TEX}/SV98'
SV98_MAG = '762x54Magazine10_SV98'
# The SV-98's magazines: name -> FBX file, rounds, weight. The 20 is an invented one (user, 2026-11-25: "introduce a
# 20-round mag which is also compatible with SV-98"; scripts/post93/build_sv98_mag20.py), made for the A-91M
# Prototype, which takes both (a91m() below); so both list both guns in MountOn.
SV98_MAGS = {SV98_MAG: ('GunsOfTienPost93_SV98_magazines', 10, 0.15),
             '762x54Magazine20_SV98': ('GunsOfTienPost93_SV98_magazine20', 20, 0.25)}
SV98_PARTS = [('SV98_Integrated_Rail_Up', 'RailUp', None), ('SV98_Integrated_Bipod_Folded', 'BipodIntegrated', None),
              ('SV98_Integrated_Bipod_Deployed', 'BipodIntegrated', 0.7)]
GOM_SVD_MAG_PROP2 = {'offset': [0.0730, 0.0595, -0.0008], 'rotate': [-86.2737, 31.4012, -93.4148]}


def sv98():
    pts = load_points('sv98_points.json')
    out = [f"module {M} {{\n", f"""
    model SV98 {{
        mesh     = weapons/firearms/GunsOfTienPost93_SV98|SV98_BODY,
        texture  = {SV98_TEX},
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'scope'):
        out.append(attachment(name, pts[name]))
    # the 7.62x54mmR mount and the TGP-V (muzzle_devices.py): where the can screws on in place of the thread
    # protector sleeve, the front sight band's front, 30 mm (build_sv98.py SLEEVE) behind the muzzle
    o = pts['muzzle']['offset']
    out.append(attachment('canon', [o[0], round(o[1] - 30.0 * 0.000603, 4), o[2]], [0, 0, 0]))
    out.append("    }\n")
    for node in ('BOLT', 'BIPOD_FOLDED', 'BIPOD_DEPLOYED'):
        out.append(f"""
    model SV98_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_SV98|SV98_{node},
        texture  = {SV98_TEX},
        cullFace = None,
    }}
""")
    for mag, (mag_file, _, _) in SV98_MAGS.items():
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/{mag_file}|{mag},
        texture  = {TEX}/{mag},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{attachment('Bip01_Prop2', GOM_SVD_MAG_PROP2)}    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_sv98.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.SV98_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.SV98_BOLT bolt_fired bolt_fired,",
             f"{w}{M}.SV98_Integrated_Bipod_Folded {M}.SV98_BIPOD_FOLDED integrated_bipod integrated_bipod,",
             f"{w}{M}.SV98_Integrated_Bipod_Deployed {M}.SV98_BIPOD_DEPLOYED integrated_bipod integrated_bipod,",
             ] + [f"{w}{M}.{mag} {M}.{mag} magazine magazine," for mag in SV98_MAGS]
    lines += MD.model_lines(w, f"{M}.SV98")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    items = [f"module {M} {{\n", f"""
    item SV98 {{
        MinDamage                    = 1.75,
        MaxDamage                    = 2.05,
        CriticalChance               = 35.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 57,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 70,
        RecoilDelay                  = 17,
        MaxRange                     = 62.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['SV98'][0]},
        MaxSightRange                = {SIGHT['SV98'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 220,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 20.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = true,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 5.8,
        MetalValue                   = 45.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x54,
        AmmoBox                      = MarzGuns.762x54_Box,
        MagazineType                 = {M}.{SV98_MAG},
        MaxAmmo                      = 10,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        RackAfterShoot               = true,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_SV98,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.SV98,
        AimReleaseSound              = MSR788AimRelease,
        BreakSound                   = MSR788Break,
        BringToBearSound             = MSR788BringToBear,
        ClickSound                   = MSR788Jam,
        DropSound                    = MSR788Drop,
        EjectAmmoStartSound          = MSR788EjectAmmoStart,
        EjectAmmoSound               = MSR788EjectAmmo,
        EjectAmmoStopSound           = MSR788EjectAmmoStop,
        EquipSound                   = MSR788Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = MSR788InsertAmmoStart,
        InsertAmmoSound              = MSR788InsertAmmo,
        InsertAmmoStopSound          = MSR788InsertAmmoStop,
        RackSound                    = MSR788Rack,
        ShellFallSound               = MSR788CartridgeFall,
        SwingSound                   = MSR788Shoot,
        UnequipSound                 = MSR788UnEquip,
        SoundGain                    = 3.0,
        SoundRadius                  = 220,
        SoundVolume                  = 63,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_hunting_rifle,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for mag, (_, rounds, weight) in SV98_MAGS.items():
        items.append(f"""
    item {mag} {{
        AmmoType         = swmg:bullet_762x54,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {M}.SV98;{M}.A91MPROTO,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in SV98_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_sv98.txt', ''.join(items))
    # GoM repairs its M24 with Aiming=3
    write(f'scripts/{M}/fixing_sv98.txt', f"""module Base {{
    fixing Fix SV98 {{
        Require = {M}.SV98,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.SV98'] = 'SV-98 Sniper Rifle'                   # GoM's "M24 Sniper Rifle"
    names[f'{M}.{SV98_MAG}'] = 'SV-98 10Rds 7.62x54mm Magazine'  # GoM's "SVD 10Rds 7.62x54mm Magazine"
    names[f'{M}.762x54Magazine20_SV98'] = 'SV-98 20Rds 7.62x54mm Magazine'
    names[f'{M}.SV98_Integrated_Rail_Up'] = 'SV-98 Integrated Rail (Up)'
    names[f'{M}.SV98_Integrated_Bipod_Folded'] = 'SV-98 Integrated Bipod (Folded)'
    names[f'{M}.SV98_Integrated_Bipod_Deployed'] = 'SV-98 Integrated Bipod (Deployed)'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Izhmash SV-99 (user, 2026-11-20; docs/post93_design.md "SV-98 and SV-99"; meshes and points:
# scripts/post93/build_sv99.py; registries: shared/GunsOfTienPost93/SV99.lua): the .22 LR toggle-action rifle, one
# item (user, 2026-11-20: "choose only one SV-99"; the polymer stock's shape in green plywood; a second item for the
# black stock was dropped), its 5-round magazine, the rail (hidden integrated part, the SV-98's way), the bipod parts
# and the built-in suppressor (never seen without it: its quiet sound is the guns' own). The toggle lever is
# GoM's Bolt part drawn at its pivot (`bolt_lock`) and swung back there (`bolt_fired`). Stats: the HK416 .22's from a
# 350 mm barrel (0.35-0.65), a match rifle's steadiness (Hit 60, crits x3), slow to bring up for a .22 (Aiming Time 35)
# and quiet: GoM's AS VAL's suppressed shot and gain, radius / volume 20 / 5 (sound_model.py's formula: .22 LR at
# 2 grains from 13.8", subsonic as the SV-99 fires it at 345 m/s, -17 dB for the can). Weights: Kalashnikov's 3.4 kg
# without scope or suppressor (polymer) and 4.5 with both; plywood a little heavier.
SV99_MAG = '22LRMagazine5_SV99'
SV99_GUNS = {'SV99': {'name': 'SV-99 Sniper Rifle', 'weight': 4.0}}
SV99_PARTS = [('SV99_Integrated_Rail_Up', 'RailUp', None), ('SV99_Integrated_Bipod_Folded', 'BipodIntegrated', None),
              ('SV99_Integrated_Bipod_Deployed', 'BipodIntegrated', 0.5)]


def sv99():
    allpts = load_points('sv99_points.json')
    out = [f"module {M} {{\n"]
    for gun in SV99_GUNS:
        pts = allpts[gun]
        out.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTienPost93_SV99|{gun}_BODY,
        texture  = {TEX}/{gun},
        cullFace = None,
""")
        for name in ('muzzle', 'world', 'magazine', 'bolt_lock', 'bolt_fired', 'scope'):
            out.append(attachment(name, pts[name]))
        out.append("    }\n")
        for node in ('BOLT', 'BIPOD_FOLDED', 'BIPOD_DEPLOYED'):
            out.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_SV99|{gun}_{node},
        texture  = {TEX}/{gun},
        cullFace = None,
    }}
""")
    out.append(f"""
    model {SV99_MAG} {{
        mesh     = weapons/magazines/GunsOfTienPost93_SV99_magazines|{SV99_MAG},
        texture  = {TEX}/{SV99_MAG},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{attachment('Bip01_Prop2', GOM_SVD_MAG_PROP2)}    }}
}}
""")
    write(f'scripts/{M}/models_sv99.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    items = [f"module {M} {{\n"]
    for gun, g in SV99_GUNS.items():
        lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,",
                 f"{w}{M}.SV99_Integrated_Bipod_Folded {M}.{gun}_BIPOD_FOLDED integrated_bipod integrated_bipod,",
                 f"{w}{M}.SV99_Integrated_Bipod_Deployed {M}.{gun}_BIPOD_DEPLOYED integrated_bipod integrated_bipod,",
                 f"{w}{M}.{SV99_MAG} {M}.{SV99_MAG} magazine magazine,"]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
        items.append(f"""
    item {gun} {{
        MinDamage                    = 0.35,
        MaxDamage                    = 0.65,
        CriticalChance               = 30.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 3.0,
        HitChance                    = 60,
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = 35,
        RecoilDelay                  = 8,
        MaxRange                     = 30.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['SV99'][0]},
        MaxSightRange                = {SIGHT['SV99'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1.0,
        ConditionLowerChanceOneIn    = 220,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 0.8,
        DoorDamage                   = 1,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 30.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_22lr,
        AmmoBox                      = GunsOfTien.22LR_Box,
        MagazineType                 = {M}.{SV99_MAG},
        MaxAmmo                      = 5,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        RackAfterShoot               = true,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = MSR788AimRelease,
        BreakSound                   = MSR788Break,
        BringToBearSound             = MSR788BringToBear,
        ClickSound                   = MSR788Jam,
        DropSound                    = MSR788Drop,
        EjectAmmoStartSound          = MSR788EjectAmmoStart,
        EjectAmmoSound               = MSR788EjectAmmo,
        EjectAmmoStopSound           = MSR788EjectAmmoStop,
        EquipSound                   = MSR788Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = MSR788InsertAmmoStart,
        InsertAmmoSound              = MSR788InsertAmmo,
        InsertAmmoStopSound          = MSR788InsertAmmoStop,
        RackSound                    = MSR788Rack,
        ShellFallSound               = MSR788CartridgeFall,
        SwingSound                   = CapGunRevolverShoot,
        UnequipSound                 = MSR788UnEquip,
        SoundGain                    = 0.8,
        SoundRadius                  = 20,
        SoundVolume                  = 5,
        NPCSoundBoost                = 1.0,
        MuzzleFlashModelKey          = muzzle_flash_handgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 1,
        SplatSize                    = 1,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
    }}
""")
    items.append(f"""
    item {SV99_MAG} {{
        AmmoType         = gunsoftien:bullet_22lr,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{SV99_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 5,
        MountOn          = {M}.SV99,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = 0.03,
        WeightModifier   = 0.03,
        StaticModel      = {M}.{SV99_MAG},
        WorldStaticModel = {M}.{SV99_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in SV99_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_sv99.txt', ''.join(items))
    write(f'scripts/{M}/fixing_sv99.txt', "module Base {\n" + ''.join(f"""    fixing Fix {gun} {{
        Require = {M}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in SV99_GUNS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, g in SV99_GUNS.items():
        names[f'{M}.{gun}'] = g['name']
    names[f'{M}.{SV99_MAG}'] = 'SV-99 5Rds .22 LR Magazine'
    names[f'{M}.SV99_Integrated_Rail_Up'] = 'SV-99 Integrated Rail (Up)'
    names[f'{M}.SV99_Integrated_Bipod_Folded'] = 'SV-99 Integrated Bipod (Folded)'
    names[f'{M}.SV99_Integrated_Bipod_Deployed'] = 'SV-99 Integrated Bipod (Deployed)'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# SureFire's muzzle devices for the 7.62x51mm mount (the main mod's scripts/muzzle_devices.py has the table; meshes:
# scripts/build_muzzle_devices.py, icons: scripts/make_muzzle_device_art.py): items, models, names.
# KBP 9A-91 and VSK-94 (user, 2026-11-24, TODO.md "9x39 release"; docs/post93_design.md "9A-91 and VSK-94"; meshes and
# points: scripts/post93/build_9a91.py; registries: shared/GunsOfTienPost93/9A91.lua). The current 9A-91 (left sight
# rail, selector on the right, folding charging handle) and its 1995 sniper version on the same receiver; both on
# 9x39mm (GoM's SP-5, the main mod's SP-6), their own 20-round steel magazine (sources agree it is not the AS VAL's),
# select fire at 700 rpm (9A-91 600-800, VSK-94 700), GoM's AK reload, GoM's AK side mount on the left rail and GoM's
# optics on it, and the same detachable can on the threaded barrel (the VSK-94's is not integral, unlike the VSS's)
# behind a 9x39mm mount device, GoM's way (the can's wear and repairs: CAN_DURABILITY, fixing_guns.txt). Stats from
# GoM's AS VAL (the same round from a 200 / 230 mm barrel): the 9A-91 lighter and quicker (1.9 kg, Aiming Time 30)
# but less steady (Hit 45, its short sight base); the VSK-94 a marksman's (Hit 55, crits 30 x5, Aiming Time 45,
# range 45; GoM's SVD's sight window). Sounds by sound_model.py's formula: 9x39 from 7.9" = 106 / 30, from 9.1" =
# 102 / 29 (no supersonic crack); with the can the AS VAL's 22 / 6 (9A91.lua), not GoM's x0.3. Bare: GoM's AKS-74U's shot (GoM has no unsuppressed 9x39
# gun); with the can GoM's rifle cans' (CapGunRevolverShoot, 9A91.lua).
GUN_9A91_TEX = f'{TEX}/9A91'
GUN_9A91_MAG = '9x39Magazine20_9A91'
GUN_9A91_GUNS = {
    # damage: the can's x0.9 brings them back to GoM's AS VAL's 0.7-1.4 (9A-91) and 0.75-1.45 (VSK-94), so a canned
    # 9A-91 hits as the VAL does (user, 2026-11-24); bare they hit a little harder
    '9A91': dict(body='9A91_BODY', name='9A-91 Assault Rifle', min=0.78, max=1.56, crit=20.0, critmult=4.5, hit=45,
                aim=30, recoil=13, range=38.0, jam=1.0, cond=250, cmax=15, weight=1.9, radius=106, volume=30,
                gain=1.8, stock=True),
    'VSK94': dict(body='VSK94_BODY', name='VSK-94 Sniper Rifle', min=0.83, max=1.61, crit=30.0, critmult=5.0, hit=55,
                  aim=45, recoil=14, range=45.0, jam=1.0, cond=250, cmax=15, weight=2.8, radius=102, volume=29,
                  gain=1.8, stock=False),
}
GUN_9A91_PARTS = [('9A91_Integrated_Stock_Folded', 'StockIntegrated', None),
             ('9A91_Integrated_Stock_Deployed', 'StockIntegrated', 0.2)]


def a91():
    allpts = load_points('a91_points.json')
    prop2 = allpts['_mag_prop2']
    out = [f"module {M} {{\n"]
    for gun, g in GUN_9A91_GUNS.items():
        pts = allpts[gun]
        out.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTienPost93_9A91|{g['body']},
        texture  = {GUN_9A91_TEX},
        cullFace = None,
""")
        for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'rail_up', 'scope', 'canon'):
            out.append(attachment(name, pts[name]))
        out.append("    }\n")
    for node in ('9A91_BOLT', '9A91_STOCK_FOLDED', '9A91_STOCK_DEPLOYED'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_9A91|{node},
        texture  = {GUN_9A91_TEX},
        cullFace = None,
    }}
""")
    out.append(f"""
    model {GUN_9A91_MAG} {{
        mesh     = weapons/magazines/GunsOfTienPost93_9A91_magazines|{GUN_9A91_MAG},
        texture  = {TEX}/{GUN_9A91_MAG},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{attachment('Bip01_Prop2', prop2)}    }}
""")
    for node in ('9A91_Suppressor', '9A91_Muzzle_Mount_Device'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/parts/GunsOfTienPost93_9A91_parts|{node},
        texture  = {TEX}/9A91_Suppressor,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    # the look of GoM's AK Mounting Rail on these two guns (build_9a91.py build_ak_mount): GoM's truss stands 33 mm
    # over this low receiver, so its item is drawn as a low bracket of ours, as the AUGs draw GoM's side rail
    out.append(f"""
    model 9A91_AK_Mount {{
        mesh     = weapons/parts/GunsOfTienPost93_9A91_parts|9A91_AK_Mount,
        texture  = {TEX}/9A91_AK_Mount,
        cullFace = None,
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_a91.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    guns = ';'.join(f'{M}.{gun}' for gun in GUN_9A91_GUNS)
    items = [f"module {M} {{\n"]
    for gun, g in GUN_9A91_GUNS.items():
        lines = [f"{w}MarzGuns.Bolt_Lock {M}.9A91_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {M}.9A91_BOLT bolt_fired bolt_fired,"]
        if g['stock']:
            lines += [f"{w}{M}.9A91_Integrated_Stock_Folded {M}.9A91_STOCK_FOLDED stock stock,",
                      f"{w}{M}.9A91_Integrated_Stock_Deployed {M}.9A91_STOCK_DEPLOYED stock stock,"]
        lines += [f"{w}{M}.{GUN_9A91_MAG} {M}.{GUN_9A91_MAG} magazine magazine,",
                  f"{w}{M}.9A91_Muzzle_Mount_Device {M}.9A91_Muzzle_Mount_Device canon canon,",
                  f"{w}{M}.9A91_Suppressor {M}.9A91_Suppressor canon canon,",
                  f"{w}MarzGuns.AK_Mount {M}.9A91_AK_Mount rail_up rail_up,"]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
        items.append(f"""
    item {gun} {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = {g['critmult']},
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = {g['recoil']},
        MaxRange                     = {g['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT[gun][0]},
        MaxSightRange                = {SIGHT[gun][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {g['jam']},
        ConditionLowerChanceOneIn    = {g['cond']},
        ConditionMax                 = {g['cmax']},
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 40.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_9x39,
        AmmoBox                      = MarzGuns.9x39_Box,
        MagazineType                 = {M}.{GUN_9A91_MAG},
        MaxAmmo                      = 20,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = JS14Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
""")
    items.append(f"""
    item {GUN_9A91_MAG} {{
        AmmoType         = swmg:bullet_9x39,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{GUN_9A91_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 20,
        MountOn          = {guns},
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = 0.25,
        WeightModifier   = 0.25,
        StaticModel      = {M}.{GUN_9A91_MAG},
        WorldStaticModel = {M}.{GUN_9A91_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}

    item 9A91_Suppressor {{{can_durability('9A91_Suppressor')}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_9A91_Suppressor,
        Weight           = 0.9,
        WeightModifier   = 0.9,
        MountOn          = {guns},
        PartType         = Canon,
        WorldStaticModel = {M}.9A91_Suppressor,
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}

    item 9A91_Muzzle_Mount_Device {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_9A91_Muzzle_Mount_Device,
        Weight           = 0.3,
        WeightModifier   = 0.3,
        MountOn          = {guns},
        PartType         = CanonMount,
        WorldStaticModel = {M}.9A91_Muzzle_Mount_Device,
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
    for part, ptype, weight in GUN_9A91_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_a91.txt', ''.join(items))
    # GoM repairs its AKs and SVD with Aiming=3 (the can's repairs are in fixing_guns.txt, can_fixing())
    write(f'scripts/{M}/fixing_a91.txt', "module Base {\n" + "".join(f"""    fixing Fix {gun} {{
        Require = {M}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in GUN_9A91_GUNS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, g in GUN_9A91_GUNS.items():
        names[f'{M}.{gun}'] = g['name']                     # GoM's "AS VAL Assault Rifle", "M24 Sniper Rifle"
    names[f'{M}.{GUN_9A91_MAG}'] = '9A-91 20Rds 9x39mm Magazine'  # GoM's "M14 20Rds 7.62x51mm Magazine"
    names[f'{M}.9A91_Suppressor'] = '9A-91 Suppressor (9x39mm Weapons)'
    names[f'{M}.9A91_Muzzle_Mount_Device'] = '9x39mm Family Muzzle Mounting Device'
    names[f'{M}.9A91_Integrated_Stock_Folded'] = '9A-91 Integrated Stock (Folded)'
    names[f'{M}.9A91_Integrated_Stock_Deployed'] = '9A-91 Integrated Stock (Deployed)'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# KBP A-91M (user, 2026-11-25; docs/post93_design.md "KBP A-91M"; meshes and points: scripts/post93/build_a91m.py;
# registries: shared/GunsOfTienPost93/A91M.lua). The 1998 bullpup with its 40 mm launcher under the barrel, built as
# the Groza-1 with the GP-25 (GoM's M16A2_M203 way): the rifle with a hidden <gun>_GL_Integrated part (PartType
# Underbarrel) that Gunworks swaps for the launcher weapon <gun>_GL, drawn as the same body with its muzzle at the
# tube's bore. It takes GoM's "762x39" magazines as the Groza-1. Stats: the Groza-1's (GoM's AK-47 with the bullpup's
# steadier hold, the same 415 mm barrel class), 4.0 kg (GunRF 3.97). Sound by sound_model.py: 7.62x39 from 16.3" =
# 175 / 50 (GoM's AK-47's shot). The launcher: GoM's M203_Weapon's numbers, GoM's 40mm family (standing in for the
# VOG-25), caseless. The 5.56A-91 export version was built beside it and removed (user, 2026-11-25).
# Names in the game (user, 2026-11-25: "let's name these A-91M 39 and A-91M 54 Prototype"): the calibre's case
# length after the name; comments and docs still say "A-91M" and "A-91M Prototype".
A91M_GUNS = {
    'A91M': dict(name='A-91M 39 Assault Rifle', min=1.5, max=1.8, crit=25.0, critmult=6.0, hit=52, aim=50, recoil=15,
                 range=50.0, jam=0.5, cond=300, cmax=10, weight=4.0, ammo='swmg:bullet_762x39',
                 box='MarzGuns.762x39_Box', mag='MarzGuns.762x39Magazine30', clip=30, shoot='JS14Shoot', gain=2.0,
                 radius=175, volume=50, gl_name='A-91M 39 Grenade Launcher'),
    # The A-91M Prototype: the first A-91M's body, its launcher over the barrel (scripts/post93/build_a91m_proto.py;
    # CLAUDE.md "A-91M Prototype"). The real gun is 7.62x39; the game's is the long-barrelled one of the two in
    # 7.62x54R (user, 2026-11-25: "can we use a different calibre for the longer barrel too? Like 7.62x51 or 7.62x54.
    # We can call this prototype"; picked 7.62x54R) on the SV-98's magazines: its 10 and the 20 made for this gun
    # (SV98_MAGS; GoM's SVD 10 at first, too few for automatic fire). A battle rifle in the game's
    # numbers: the HK417's damage with the round's reach (Max 1.9, the SVU's), a heavy nose and a sight line over the
    # launcher (Hit 50, Aimingtime 56), more kick on automatic (RecoilDelay 18, the SVU's), a rimmed round in a
    # prototype (Jam 1.0), 4.8 kg. The body is the photo's stretched for the round (build_a91m_proto.py: the rear
    # 23 mm longer, the barrel 35 mm): about 22" of barrel, so MaxRange 60 (the HK417's) and, by sound_model.py,
    # 7.62x54R from 22" = 231 / 66, GoM's SVD's shot. No muzzle parts: its flash hider is fixed and no mount of ours
    # is cut for this barrel. The launcher weapon draws the body with the sight leaf raised (<gun>_BODY_GL)
    'A91MPROTO': dict(name='A-91M 54 Prototype Battle Rifle', min=1.3, max=1.9, crit=30.0, critmult=5.0, hit=50, aim=56,
                      recoil=18, range=60.0, jam=1.0, cond=250, cmax=10, weight=4.8, ammo='swmg:bullet_762x54',
                      box='MarzGuns.762x54_Box', mag=f'{M}.762x54Magazine20_SV98', clip=20, shoot='MSR700Shoot',
                      gain=2.0, radius=231, volume=66, gl_name='A-91M 54 Prototype Grenade Launcher',
                      points='a91m_proto_points.json', file='A91MPROTO', gl_body='A91MPROTO_BODY_GL',
                      mags=[(f'{M}.{mag}', f'{M}.{mag}') for mag in SV98_MAGS], muzzle=False),
}
A91M_AK_MAGS = GROZA_MAGS['GROZA1']          # GoM's AK-47 30 / 75, the main mod's RPK 40 / drum, at our size


def a91m():
    out = [f"module {M} {{\n"]
    for gun, g in A91M_GUNS.items():
        pts = load_points(g.get('points', 'a91m_points.json'))[gun]
        file = g.get('file', 'A91M')                 # the gun's FBX and texture (GunsOfTienPost93_<file>)
        for model, muzzle, body in ((gun, 'muzzle', gun + '_BODY'),
                                    (gun + '_GL', 'muzzle_gl', g.get('gl_body', gun + '_BODY'))):
            out.append(f"""
    model {model} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{file}|{body},
        texture  = {TEX}/{file},
        cullFace = None,
""")
            out.append(attachment('muzzle', pts[muzzle], [-90, 0, -180]))
            for name in ('world', 'magazine', 'bolt_fired', 'rail_up', 'scope', 'canon'):
                out.append(attachment(name, pts[name]))
            out.append("    }\n")
        for node in (gun + '_BOLT', gun + '_RAIL_UP'):
            out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{file}|{node},
        texture  = {TEX}/{file},
        cullFace = None,
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_a91m.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    items = [f"module {M} {{\n"]
    for gun, g in A91M_GUNS.items():
        lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,"]
        lines += [f"{w}{mag} {model} magazine magazine," for mag, model in g.get('mags', A91M_AK_MAGS)]
        if g.get('muzzle', True):
            # GoM's AK mount, its PBS-1 (user, 2026-11-26: "let's allow A-91M 34 to be used with PBS please"; no
            # source shows one on the gun, so it was left off at first) and the AK 7.62 muzzle devices
            lines += [f"{w}MarzGuns.AK_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,",
                      f"{w}MarzGuns.PBS-1_Suppressor MarzGuns.PBS-1_Suppressor canon canon,"]
            lines += MD.model_lines(w, f"{M}.{gun}")
        lines += [f"{w}MarzGuns.Picatinny_Rail_Up {M}.{gun}_RAIL_UP rail_up rail_up,"]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
        items.append(f"""
    item {gun} {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = {g['critmult']},
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = {g['recoil']},
        MaxRange                     = {g['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT[gun][0]},
        MaxSightRange                = {SIGHT[gun][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {g['jam']},
        ConditionLowerChanceOneIn    = {g['cond']},
        ConditionMax                 = {g['cmax']},
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 40.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {g['ammo']},
        AmmoBox                      = {g['box']},
        MagazineType                 = {g['mag']},
        MaxAmmo                      = {g['clip']},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = {g['shoot']},
        UnequipSound                 = M16UnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
""")
        # the launcher as a weapon: GoM's M203_Weapon's stats and sounds, as the Groza's GP-25; it draws the rifle's
        # parts too (Gunworks clones them onto it)
        items.append(f"""
    item {gun}_GL {{
        MinDamage                    = 1.8,
        MaxDamage                    = 2.0,
        CriticalChance               = 70.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 12.0,
        HitChance                    = 65,
        AimingPerkHitChanceModifier  = 4,
        AimingMod                    = 2.0,
        Aimingtime                   = 40,
        MaxRange                     = 10.0,
        MinSightRange                = {SIGHT[gun + '_GL'][0]},
        MaxSightRange                = {SIGHT[gun + '_GL'][1]},
        MinRange                     = 0.67,
        MinAngle                     = 0.9,
        JamGunChance                 = 0,
        ConditionLowerChanceOneIn    = 50,
        ConditionMax                 = 8,
        DoorDamage                   = 30,
        MaxHitcount                  = 9,
        PiercingBullets              = false,
        Projectilecount              = 9,
        ProjectileSpread             = 3.5,
        ProjectileWeightCenter       = 1.0,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        AttachmentType               = Rifle,
        Weight                       = {g['weight']},
        MetalValue                   = 80.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        IsAimedFirearm               = true,
        IsAimedHandWeapon            = true,
        AmmoType                     = swmg:round_40mm_buckshot,
        AmmoBox                      = MarzGuns.40mm_Box_Buckshot,
        MaxAmmo                      = 1,
        HaveChamber                  = false,
        InsertAllBulletsReload       = true,
        needtobeclosedoncereload     = true,
        Icon                         = GunsOfTienPost93_{gun},
        AimReleaseSound              = DoubleBarrelShotgunAimRelease,
        BreakSound                   = DoubleBarrelShotgunBreak,
        BringToBearSound             = DoubleBarrelShotgunBringToBear,
        ClickSound                   = DoubleBarrelShotgunJam,
        DropSound                    = DoubleBarrelShotgunDrop,
        EjectAmmoStartSound          = DoubleBarrelShotgunEjectAmmoStart,
        EjectAmmoSound               = DoubleBarrelShotgunEjectAmmo,
        EjectAmmoStopSound           = DoubleBarrelShotgunEjectAmmoStop,
        EquipSound                   = DoubleBarrelShotgunEquip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = DoubleBarrelShotgunInsertAmmoStart,
        InsertAmmoSound              = DoubleBarrelShotgunInsertAmmo,
        InsertAmmoStopSound          = DoubleBarrelShotgunInsertAmmoStop,
        ManuallyRemoveSpentRounds    = false,
        MuzzleFlashModelKey          = muzzle_flash_shotgun_double_barrel,
        PushBackMod                  = 0.8,
        RackAfterShoot               = false,
        Ranged                       = true,
        RangeFalloff                 = true,
        RecoilDelay                  = 30,
        Reloadtime                   = 25,
        RequiresEquippedBothHands    = true,
        RunAnim                      = Run_Weapon2,
        ShellFallSound               = DoubleBarrelShotgunCartridgeFall,
        SoundGain                    = 4.0,
        SoundRadius                  = 300,
        SoundVolume                  = 300,
        StopPower                    = 40.0,
        SubCategory                  = Firearm,
        SwingSound                   = DoubleBarrelShotgunShoot,
        Swingtime                    = 2.0,
        Tags                         = base:hasmetal;base:firearm,
        TwoHandWeapon                = true,
        UnequipSound                 = DoubleBarrelShotgunUnEquip,
        UseEndurance                 = false,
        WeaponReloadType             = doublebarrelshotgun,
        WeaponSprite                 = {M}.{gun}_GL,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 5,
        AngleFalloff                 = true,
        KnockBackOnNoDeath           = true,
{chr(10).join(lines)}
    }}

    item {gun}_GL_Integrated {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = Underbarrel,
        Weight          = 0.2,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_a91m.txt', ''.join(items))
    # GoM repairs its AKs with Aiming=3
    write(f'scripts/{M}/fixing_a91m.txt', "module Base {\n" + "".join(f"""    fixing Fix {gun} {{
        Require = {M}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in A91M_GUNS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gone in ('A91M556', 'A91M556_GL', 'A91M556_GL_Integrated', '556x45Magazine30_A91M',   # removed 2026-11-25
                 '762A91M', '762A91M_GL', '762A91M_GL_Integrated'):                           # renamed A91MPROTO
        names.pop(f'{M}.{gone}', None)
    for gun, g in A91M_GUNS.items():
        names[f'{M}.{gun}'] = g['name']
        names[f'{M}.{gun}_GL'] = g['gl_name']                            # GoM: "M203 Grenade Launcher"
        names[f'{M}.{gun}_GL_Integrated'] = g['gl_name'].replace('Grenade', 'Integrated Grenade')
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Nikonov AN-94 (user, 2026-12-04; model: scripts/post93/build_an94.py, CLAUDE.md "AN-94"; registries:
# shared/GunsOfTienPost93/AN94.lua). 5.45x39mm on GoM's AK-74 magazines (GROZA_MAGS['GROZA2'], drawn at our size).
# Stats: GoM's AK-74's (same round, 405 mm barrel against 415), 3.85 kg (Izhmash / Wikipedia); its edge is the
# two-round burst at 1800 rpm (AN94.lua), not the script numbers. Sound by sound_model.py: 5.45 from 15.9" = 167 / 48,
# GoM's AK-74's shot. Selector single / 2 / auto ("ОД 2 АВ" on the gun): Auto / Burst / Single. The muzzle brake is
# fixed (no muzzle parts); GoM's AK side mount on the left dovetail, drawn as AN94_MOUNT; the side-folding stock is
# one mesh at `stock` (deployed) or `stock_folded` (turned onto the right side about its hinge pin).
AN94 = dict(name='AN-94 Assault Rifle', min=1.3, max=1.9, crit=30.0, critmult=6.0, hit=45, aim=55, recoil=15,
            range=50.0, jam=0.5, cond=300, cmax=15, weight=3.85, gain=2.0, radius=167, volume=48)
AN94_PARTS = [('AN94_Integrated_Stock_Folded', None), ('AN94_Integrated_Stock_Deployed', 0.2)]


def an94():
    pts = load_points('an94_points.json')['AN94']
    out = [f"module {M} {{\n", f"""
    model AN94 {{
        mesh     = weapons/firearms/GunsOfTienPost93_AN94|AN94_BODY,
        texture  = {TEX}/AN94,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'rail_up', 'scope', 'stock', 'stock_folded'):
        out.append(attachment(name, pts[name]))
    out.append("    }\n")
    for node in ('AN94_BOLT', 'AN94_STOCK', 'AN94_MOUNT'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_AN94|{node},
        texture  = {TEX}/AN94,
        cullFace = None,
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_an94.txt', ''.join(out))

    g = AN94
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.AN94_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.AN94_BOLT bolt_fired bolt_fired,",
             f"{w}{M}.AN94_Integrated_Stock_Folded {M}.AN94_STOCK stock_folded stock_folded,",
             f"{w}{M}.AN94_Integrated_Stock_Deployed {M}.AN94_STOCK stock stock,"]
    lines += [f"{w}{mag} {model} magazine magazine," for mag, model in GROZA_MAGS['GROZA2']]
    lines += [f"{w}MarzGuns.AK_Mount {M}.AN94_MOUNT rail_up rail_up,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    items = [f"module {M} {{\n", f"""
    item AN94 {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 4,
        CritDmgMultiplier            = {g['critmult']},
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 3,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = {g['recoil']},
        MaxRange                     = {g['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['AN94'][0]},
        MaxSightRange                = {SIGHT['AN94'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {g['jam']},
        ConditionLowerChanceOneIn    = {g['cond']},
        ConditionMax                 = {g['cmax']},
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 6,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 50.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Burst/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_545x39,
        AmmoBox                      = MarzGuns.545x39_Box,
        MagazineType                 = MarzGuns.545x39Magazine30_Bakelite,
        MaxAmmo                      = 30,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_AN94,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.AN94,
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = JS14Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for part, weight in AN94_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = StockIntegrated,
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_an94.txt', ''.join(items))
    # GoM repairs its AKs with Aiming=3
    write(f'scripts/{M}/fixing_an94.txt', f"""module Base {{
    fixing Fix AN94 {{
        Require = {M}.AN94,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.AN94'] = g['name']                                     # GoM's "AK-74 Assault Rifle"
    names[f'{M}.AN94_Integrated_Stock_Folded'] = 'AN-94 Integrated Stock (Folded)'
    names[f'{M}.AN94_Integrated_Stock_Deployed'] = 'AN-94 Integrated Stock (Deployed)'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# KBP's ASh-12 (user, 2026-12-05: "ash-12 pls", the 2011 gun; model: scripts/post93/build_ash12.py, CLAUDE.md
# "12.7x55mm for the ASh-12.7"; registries: shared/GunsOfTienPost93/ASH12.lua). 12.7x55mm (the PS-12 family, Post-93's
# "12.7x55mm" ammunition family) from its own 10 and 20 round magazines (the 20 by default). Two bodies: ASH12 (the
# carrying handle with its rail, both iron sights up) and ASH12_SC (no handle, the front sight folded: user, "when you
# install a scope in Ash 12, the carry handle is removed and the iron sights undeployed"), switched by Gunworks'
# ConditionalModel from the Scope slot (ASH12.lua); each model has its own `scope` point. Muzzle: its own compact and
# long cans and brake (P1L's real parts), each needing the "12.7x55mm Family Muzzle Mounting Device" (user, GoM's
# rule); the gun spawns bare (user: "suppressor is optional"). GoM's foregrips on the bottom rail. Stats (user,
# 2026-12-05: "Hits like 7.62x51, short range"): our HK417's damage and crits, range 40 (the 9A-91's class: a heavy
# subsonic bullet, sighted to 300 m on the museum placard), GoM's AS VAL's sight window, more kick than the HK417
# (RecoilDelay 18, the SVU's), 5.2 kg (Modern Firearms, without can). Sound by sound_model.py's formula: 12.7x55 PS-12
# as 30 grains (a guess: 33 g at about 290 m/s is twice the 9x39's energy, the 9x39 being 15) from its own barrel, no
# crack = 131 / 37, GoM's AK shot; the cans in ASH12.lua. Selector "ОД / АВ": Auto / Single.
ASH12 = dict(name='ASh-12 Assault Rifle', min=1.3, max=1.8, crit=30.0, critmult=5.0, hit=48, aim=50, recoil=18,
             range=40.0, jam=0.8, cond=250, cmax=15, weight=5.2, gain=2.0, radius=131, volume=37)
# (item, rounds, weight): a guess from the 9A-91's 20 (0.25) and the round's 53 g
ASH12_MAGS = [('127x55Magazine20_ASH12', 20, 0.35), ('127x55Magazine10_ASH12', 10, 0.2)]
# (item, PartType, weight, name): the weights are guesses (no published masses)
ASH12_MUZZLE = [('ASH12_Suppressor', 'Canon', 0.7, 'ASh-12 Compact Suppressor (12.7x55mm Weapons)'),
                ('ASH12_Suppressor_Long', 'Canon', 1.2, 'ASh-12 Long Suppressor (12.7x55mm Weapons)'),
                ('ASH12_Muzzle_Brake', 'Canon', 0.4, 'ASh-12 Muzzle Brake (12.7x55mm Weapons)'),
                ('ASH12_Muzzle_Mount_Device', 'CanonMount', 0.3, '12.7x55mm Family Muzzle Mounting Device')]
# the rails modelled in the body as hidden integrated parts, the parents GoM's optics and foregrips need (GoM's rule:
# attachment_audit.py found them unfittable without; the HK416's way)
ASH12_RAILS = [('ASH12_Integrated_Rail_Up', 'RailUp', 'ASh-12 Integrated Rail (Up)'),
               ('ASH12_Integrated_Rail_Down', 'RailDown', 'ASh-12 Integrated Rail (Down)'),
               ('ASH12_Integrated_Rail_Left', 'RailLeft', 'ASh-12 Integrated Rail (Left)'),
               ('ASH12_Integrated_Rail_Right', 'RailRight', 'ASh-12 Integrated Rail (Right)')]


def ash12():
    allpts = load_points('ash12_points.json')
    prop2 = allpts['_mag_prop2']
    out = [f"module {M} {{\n"]
    for model, body, tex in (('ASH12', 'ASH12_BODY', 'ASH12'), ('ASH12_SC', 'ASH12_BODY_SC', 'ASH12_SC')):
        pts = allpts[model]
        out.append(f"""
    model {model} {{
        mesh     = weapons/firearms/GunsOfTienPost93_ASH12|{body},
        texture  = {TEX}/{tex},
        cullFace = None,
""")
        for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'rail_up', 'scope', 'canon', 'foregrip',
                     'light_left', 'laser_right'):
            out.append(attachment(name, pts[name]))
        out.append("    }\n")
    out.append(f"""
    model ASH12_BOLT {{
        mesh     = weapons/firearms/GunsOfTienPost93_ASH12|ASH12_BOLT,
        texture  = {TEX}/ASH12,
        cullFace = None,
    }}
""")
    for mag, _, _ in ASH12_MAGS:
        o, r = prop2[mag]['offset'], prop2[mag]['rotate']
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_ASH12_magazines|{mag},
        texture  = {TEX}/ASH12_magazines,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
""")
    for part, _, _, _ in ASH12_MUZZLE:
        out.append(f"""
    model {part} {{
        mesh     = weapons/parts/GunsOfTienPost93_ASH12_parts|{part},
        texture  = {TEX}/ASH12_parts,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_ash12.txt', ''.join(out))

    g = ASH12
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.ASH12_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.ASH12_BOLT bolt_fired bolt_fired,"]
    lines += [f"{w}{M}.{mag} {M}.{mag} magazine magazine," for mag, _, _ in ASH12_MAGS]
    lines += [f"{w}{M}.{part} {M}.{part} canon canon," for part, _, _, _ in ASH12_MUZZLE]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{f} MarzGuns.{f} foregrip foregrip," for f in FOREGRIPS]
    # GoM's lights and lasers on the handguard's short side rails (the model has had them since pass 3)
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    items = [f"module {M} {{\n", f"""
    item ASH12 {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 4,
        CritDmgMultiplier            = {g['critmult']},
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 3,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = {g['recoil']},
        MaxRange                     = {g['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['ASH12'][0]},
        MaxSightRange                = {SIGHT['ASH12'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {g['jam']},
        ConditionLowerChanceOneIn    = {g['cond']},
        ConditionMax                 = {g['cmax']},
        PushBackMod                  = 0.4,
        StopPower                    = 3.0,
        DoorDamage                   = 8,
        Projectilecount              = 1,
        MaxHitCount                  = 2,
        PiercingBullets              = true,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 60.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftienpost93:bullet_127x55,
        AmmoBox                      = {M}.127x55_Box,
        MagazineType                 = {M}.{ASH12_MAGS[0][0]},
        MaxAmmo                      = {ASH12_MAGS[0][1]},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_ASH12,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.ASH12,
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = JS14Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for mag, rounds, weight in ASH12_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = gunsoftienpost93:bullet_127x55,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {M}.ASH12,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight, _ in ASH12_MUZZLE:
        guns = ';'.join([f'{M}.ASH12'] + [f'{M}.{gun}' for gun in RSH12_GUNS if part in RSH12_MUZZLE])
        items.append(f"""
    item {part} {{{can_durability(part)}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_{part},
        Weight           = {weight},
        WeightModifier   = {weight},
        MountOn          = {guns},
        PartType         = {ptype},
        WorldStaticModel = {M}.{part},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
    for part, ptype, _ in ASH12_RAILS:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_ash12.txt', ''.join(items))
    # GoM repairs its AKs and SVD with Aiming=3 (the cans' repairs are in fixing_guns.txt, can_fixing())
    write(f'scripts/{M}/fixing_ash12.txt', """module Base {
    fixing Fix ASH12 {
        Require = %s.ASH12,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }
}
""" % M)
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.ASH12'] = g['name']
    names[f'{M}.127x55Magazine20_ASH12'] = 'ASh-12 20Rds 12.7x55mm Magazine'
    names[f'{M}.127x55Magazine10_ASH12'] = 'ASh-12 10Rds 12.7x55mm Magazine'
    for part, _, _, name in ASH12_MUZZLE:
        names[f'{M}.{part}'] = name
    for part, _, name in ASH12_RAILS:
        names[f'{M}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# The US Navy's Mk 14 Mod 0 Enhanced Battle Rifle (user, 2026-12-10: "MK 14 EBR"; model: scripts/post93/build_mk14.py,
# CLAUDE.md "Mk 14 Mod 0 EBR"; registries: shared/GunsOfTienPost93/MK14.lua). An M14 with an 18 in barrel in Sage's
# aluminium chassis: 7.62x51mm from GoM's own M14 magazine (drawn at the size N1's magazine has, `_GoT`; its off-hand
# copy `_Hand`), select fire as the Navy's guns (Auto / Single, starts on Single), the telescoping stock on Gunworks'
# FoldingStock (one mesh at `stock` / `stock_folded`), four integrated rails (hidden parts as the HK417's) for GoM's
# optics, foregrips, bipods, lights and lasers, and at `canon` the 7.62x51mm mount device with the SOCOM762-RC and the
# main mod's 7.62 muzzle devices (drawn over its own flash hider, as on the HK417).
# Stats from GoM's M14 (1.2-2.2, crit 40 x4.5, Hit 50, Aimingtime 60, RecoilDelay 15, range 60, 4.2), follow-GoM rule:
# 4 in less barrel (max 2.0, crit 35: between it and our 16 in HK417's 1.8 / 30), the pistol grip and adjustable
# stock and cheek rest steadier (Hit 52) and handier (Aimingtime 55) than the M14's wooden stock, but 5.1 kg real
# against the M14's 4.5 (GoM 4.2 -> 4.8). Sound by sound_model.py: 7.62x51 from 18 in = 223 / 64 (16 in 231 / 66,
# 20 in 216 / 62), GoM's M14 shot and handling sounds.
MK14 = dict(name='Mk 14 EBR Battle Rifle', min=1.2, max=2.0, crit=35.0, critmult=4.5, hit=52, aim=55,
            recoil=15, range=60.0, jam=1, cond=280, cmax=10, weight=4.8, gain=2.5, radius=223, volume=64)
MK14_GOM_MAG = '762x51Magazine20_M14'
GOM_M14_PROP2 = ('0.0555 0.0410 -0.0136', '-94.9579 23.4252 -89.8201')      # GoM's own (its model script)
MK14_PARTS = [('MK14_Integrated_Stock_Folded', 'StockIntegrated', None, 'Mk 14 Integrated Stock (Folded)'),
              ('MK14_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'Mk 14 Integrated Stock (Deployed)'),
              ('MK14_Integrated_Rail_Up', 'RailUp', None, 'Mk 14 Integrated Rail (Up)'),
              ('MK14_Integrated_Rail_Down', 'RailDown', None, 'Mk 14 Integrated Rail (Down)'),
              ('MK14_Integrated_Rail_Left', 'RailLeft', None, 'Mk 14 Integrated Rail (Left)'),
              ('MK14_Integrated_Rail_Right', 'RailRight', None, 'Mk 14 Integrated Rail (Right)')]


def mk14():
    allpts = load_points('mk14_points.json')
    pts, scale = allpts['MK14'], allpts['_extras']['mag_scale']
    out = [f"module {M} {{\n", f"""
    model MK14 {{
        mesh     = weapons/firearms/GunsOfTienPost93_MK14|MK14_BODY,
        texture  = {TEX}/MK14,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'canon', 'rail_up', 'scope', 'foregrip', 'bipod',
                 'light_left', 'laser_right', 'stock', 'stock_folded'):
        out.append(attachment(name, pts[name]))
    out.append("    }\n")
    for node in ('MK14_BOLT', 'MK14_STOCK'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_MK14|{node},
        texture  = {TEX}/MK14,
        cullFace = None,
    }}
""")
    out.append(f"""
    model {MK14_GOM_MAG}_GoT {{
        mesh     = weapons/magazines/battle_rifles|{MK14_GOM_MAG},
        texture  = weapons/magazines/battle_rifles/{MK14_GOM_MAG},
        cullFace = None,
        scale    = {scale:.4f},
        attachment Bip01_Prop2 {{ offset = {GOM_M14_PROP2[0]}, rotate = {GOM_M14_PROP2[1]}, }}
    }}
}}
""")
    write(f'scripts/{M}/models_mk14.txt', ''.join(out))

    g = MK14
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.MK14_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.MK14_BOLT bolt_fired bolt_fired,",
             f"{w}{M}.MK14_Integrated_Stock_Folded {M}.MK14_STOCK stock_folded stock_folded,",
             f"{w}{M}.MK14_Integrated_Stock_Deployed {M}.MK14_STOCK stock stock,",
             f"{w}MarzGuns.{MK14_GOM_MAG} {M}.{MK14_GOM_MAG}_GoT magazine magazine,",
             f"{w}{M}.SCARH_Muzzle_Mount_Device {M}.SCARH_Muzzle_Mount_Device canon canon,",
             f"{w}{M}.SCARH_Suppressor {M}.SCARH_Suppressor canon canon,"]
    lines += MD.model_lines(w, f"{M}.MK14")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{f} MarzGuns.{f} foregrip foregrip," for f in FOREGRIPS]
    lines += [f"{w}MarzGuns.{b} MarzGuns.{b} bipod bipod," for b in ('Bipod_Deployed', 'Bipod_Folded')]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    items = [f"module {M} {{\n", f"""
    item MK14 {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = {g['critmult']},
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = {g['recoil']},
        MaxRange                     = {g['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['MK14'][0]},
        MaxSightRange                = {SIGHT['MK14'][1]},
        MinRange                     = 0.91,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = {g['jam']},
        ConditionLowerChanceOneIn    = {g['cond']},
        ConditionMax                 = {g['cmax']},
        PushBackMod                  = 0.6,
        StopPower                    = 2.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 55.0,
        FireMode                     = Single,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x51,
        AmmoBox                      = MarzGuns.762x51_Box,
        ClipSize                     = 20,
        MagazineType                 = MarzGuns.{MK14_GOM_MAG},
        MaxAmmo                      = 20,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_MK14,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.MK14,
        AimReleaseSound              = M14AimRelease,
        BreakSound                   = M14Break,
        BringToBearSound             = M14BringToBear,
        ClickSound                   = M14Jam,
        DropSound                    = M14Drop,
        EjectAmmoStartSound          = M14EjectAmmoStart,
        EjectAmmoSound               = M14EjectAmmo,
        EjectAmmoStopSound           = M14EjectAmmoStop,
        EquipSound                   = M14Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M14InsertAmmoStart,
        InsertAmmoSound              = M14InsertAmmo,
        InsertAmmoStopSound          = M14InsertAmmoStop,
        RackSound                    = M14Rack,
        ShellFallSound               = M14CartridgeFall,
        SwingSound                   = M14Shoot,
        UnequipSound                 = M14UnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        NPCSoundBoost                = 2.0,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}

    item {MK14_GOM_MAG}_Hand {{
        DisplayCategory  = WeaponMagazine,
        ItemType         = base:normal,
        Icon             = {MK14_GOM_MAG},
        Weight           = 0.0,
        Hidden           = true,
        StaticModel      = {M}.{MK14_GOM_MAG}_GoT,
        WorldStaticModel = {M}.{MK14_GOM_MAG}_GoT,
    }}
"""]
    for part, ptype, weight, _ in MK14_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_mk14.txt', ''.join(items))
    # GoM repairs its M14 with Aiming=3
    write(f'scripts/{M}/fixing_mk14.txt', f"""module Base {{
    fixing Fix MK14 {{
        Require = {M}.MK14,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.MK14'] = g['name']
    names[f'{M}.{MK14_GOM_MAG}_Hand'] = 'M14 20Rds 7.62x51mm Magazine'      # hidden; GoM's name
    for part, _, _, name in MK14_PARTS:
        names[f'{M}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Izhmash's Saiga-12K (made from 1997; user, 2026-12-10: "Saiga-12 ... as the companion gun"; model:
# scripts/post93/build_saiga12.py, CLAUDE.md "Saiga-12K"; registries: shared/GunsOfTienPost93/SAIGA12.lua). The 12
# gauge Kalashnikov with the 430 mm barrel, an AK-74M grip and side-folding stock: 12 gauge shells (GoM's "12Gauge"
# family, so buckshot, slugs and the main mod's birdshot and Dragon's Breath) from its own five and eight round box
# magazines, semi-automatic only, GoM's AK reload and bolt swap, the stock on Gunworks' FoldingStock (one mesh at
# `stock` / `stock_folded`), GoM's AK side mount drawn as SAIGA12_MOUNT with GoM's optics on it, and at `canon` (the
# thread protector's rear) the main mod's 12 gauge mount with its chokes and muzzle devices (muzzle_devices.py).
# Stats, follow-GoM rule: GoM's Benelli M4, its other semi-automatic 12 gauge with a barrel of this class (18.5 in
# against 16.9): damage, crits, hit chance, aiming time, recoil, range, jam, wear and sight window are the M4's
# (GoM gives every 12 gauge the same 1.5-2.2 whatever its barrel); 3.5 kg (Izhmash: 3.5 against the M4's 3.82).
# Sound by sound_model.py: 12 gauge from 16.9 in = 188 / 54 (the M4's 18.5 in gives 184 / 53), GoM's shotgun shot
# and handling sounds with the AA-12's magazine sounds (its other box-fed 12 gauge).
SAIGA12 = dict(name='Saiga-12K Semi-Shotgun', min=1.5, max=2.2, crit=70.0, critmult=12.0, hit=65, aim=40, recoil=28,
               range=20.0, jam=1, cond=200, cmax=10, weight=3.5, gain=2.0, radius=188, volume=54)
# (item, rounds, weight, name): GoM's "12 Gauge AA-12 8Rds Magazine" weighs 0.2
SAIGA12_MAGS = [('12GMagazine5_SAIGA12', 5, 0.15, '12 Gauge Saiga-12 5Rds Magazine'),
                ('12GMagazine8_SAIGA12', 8, 0.2, '12 Gauge Saiga-12 8Rds Magazine'),
                # MD Arms' MD-20 drum (user, 2026-12-10); weight and name as GoM's "12 Gauge AA-12 Drum 20Rds Magazine"
                ('12GMagazine20_SAIGA12', 20, 0.3, '12 Gauge Saiga-12 Drum 20Rds Magazine')]
SAIGA12_PARTS = [('SAIGA12_Integrated_Stock_Folded', None, 'Saiga-12 Integrated Stock (Folded)'),
                 ('SAIGA12_Integrated_Stock_Deployed', 0.2, 'Saiga-12 Integrated Stock (Deployed)')]


def saiga12():
    allpts = load_points('saiga12_points.json')
    pts, prop2 = allpts['SAIGA12'], allpts['_mag_prop2']
    out = [f"module {M} {{\n", f"""
    model SAIGA12 {{
        mesh     = weapons/firearms/GunsOfTienPost93_SAIGA12|SAIGA12_BODY,
        texture  = {TEX}/SAIGA12,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'canon', 'rail_up', 'scope', 'stock', 'stock_folded'):
        out.append(attachment(name, pts[name]))
    out.append("    }\n")
    for node in ('SAIGA12_BOLT', 'SAIGA12_STOCK', 'SAIGA12_MOUNT'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_SAIGA12|{node},
        texture  = {TEX}/SAIGA12,
        cullFace = None,
    }}
""")
    for mag, _, _, _ in SAIGA12_MAGS:
        o, r = prop2[mag]['offset'], prop2[mag]['rotate']
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_SAIGA12_magazines|{mag},
        texture  = {TEX}/{'SAIGA12_drum' if mag == '12GMagazine20_SAIGA12' else 'SAIGA12_parts'},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_saiga12.txt', ''.join(out))

    g = SAIGA12
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.SAIGA12_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.SAIGA12_BOLT bolt_fired bolt_fired,",
             f"{w}{M}.SAIGA12_Integrated_Stock_Folded {M}.SAIGA12_STOCK stock_folded stock_folded,",
             f"{w}{M}.SAIGA12_Integrated_Stock_Deployed {M}.SAIGA12_STOCK stock stock,"]
    lines += [f"{w}{M}.{mag} {M}.{mag} magazine magazine," for mag, _, _, _ in SAIGA12_MAGS]
    lines += [f"{w}MarzGuns.AK_Mount {M}.SAIGA12_MOUNT rail_up rail_up,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += MD.model_lines(w, f"{M}.SAIGA12")
    items = [f"module {M} {{\n", f"""
    item SAIGA12 {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 10,
        CritDmgMultiplier            = {g['critmult']},
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 4,
        AimingMod                    = 2.0,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = {g['recoil']},
        MaxRange                     = {g['range']},
        MinSightRange                = {SIGHT['SAIGA12'][0]},
        MaxSightRange                = {SIGHT['SAIGA12'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.9,
        JamGunChance                 = {g['jam']},
        ConditionLowerChanceOneIn    = {g['cond']},
        ConditionMax                 = {g['cmax']},
        PushBackMod                  = 0.8,
        StopPower                    = 20.0,
        DoorDamage                   = 30,
        Projectilecount              = 9,
        ProjectileSpread             = 1.0,
        ProjectileWeightCenter       = 1.0,
        MaxHitcount                  = 9,
        PiercingBullets              = false,
        RangeFalloff                 = true,
        AngleFalloff                 = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 45.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        IsAimedFirearm               = true,
        IsAimedHandWeapon            = true,
        Ranged                       = true,
        AmmoType                     = swmg:shell_12g_buckshot,
        AmmoBox                      = MarzGuns.12Gauge_Box_Buckshot,
        MagazineType                 = {M}.{SAIGA12_MAGS[0][0]},
        MaxAmmo                      = {SAIGA12_MAGS[0][1]},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        RackAfterShoot               = false,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        Swingtime                    = 2.0,
        Icon                         = GunsOfTienPost93_SAIGA12,
        RunAnim                      = Run_Weapon2,
        WeaponSprite                 = {M}.SAIGA12,
        AimReleaseSound              = JS2000ShotgunAimRelease,
        BreakSound                   = JS2000ShotgunBreak,
        BringToBearSound             = JS2000ShotgunBringToBear,
        ClickSound                   = JS2000ShotgunJam,
        DropSound                    = JS2000ShotgunDrop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = JS2000ShotgunEquip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = JS2000ShotgunRack,
        ShellFallSound               = JS2000ShotgunCartridgeFall,
        SwingSound                   = JS2000ShotgunShoot,
        UnequipSound                 = JS2000ShotgunUnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 5,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for mag, rounds, weight, _ in SAIGA12_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = swmg:shell_12g_buckshot,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {M}.SAIGA12,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, weight, _ in SAIGA12_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = StockIntegrated,
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_saiga12.txt', ''.join(items))
    # GoM repairs its AA-12 and Benelli M4 as its other shotguns
    write(f'scripts/{M}/fixing_saiga12.txt', f"""module Base {{
    fixing Fix SAIGA12 {{
        Require = {M}.SAIGA12,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.SAIGA12'] = g['name']                # GoM's "SPAS-12 Semi-Shotgun"
    for mag, _, _, name in SAIGA12_MAGS:
        names[f'{M}.{mag}'] = name                   # GoM's "12 Gauge AA-12 8Rds Magazine"
    for part, _, name in SAIGA12_PARTS:
        names[f'{M}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# The US Army's M7 rifle and M8 carbine (SIG's MCX-SPEAR in 6.8x51mm; user, 2026-12-14: "let's implement the four of
# them"; model: scripts/post93/build_m7.py, CLAUDE.md "M7 and M8"; registries: shared/GunsOfTienPost93/M7.lua). The M7
# (XM5 / XM7, chosen 2022): 13 in barrel, SIG's stock on a hinge (Gunworks' FoldingStock: one mesh at `stock` /
# `stock_folded`, folded onto the left side). The M8 (XM8, 2026): 11 in barrel, the handguard 45 mm shorter, no
# hinge (its stock is part of the body: no toggle). Both: 6.8x51mm from their own 20 and 25-round magazines (SR-25
# pattern; the Army issues 20s, SIG sells both), Auto / Single, GoM's AR-15 reload with the rear T-handle
# (<GUN>_CHARGING_HANDLE) and the bolt carrier in the port (<GUN>_BOLT), four integrated rails (hidden parts, shared)
# for GoM's optics, foregrips, bipods, lights and lasers, and at `canon` the 6.8x51mm mount device with SIG's SLX
# suppressor and the XM8's shorter one (drawn over the flash hider).
# Stats (follow-GoM rule, from our 16 in 7.62x51mm HK417: 1.3-1.8, crit 30 x5, Hit 53, Aimingtime 50, range 60, 4.1):
# the 135 gr ball from 13 in carries about what the 7.62 does from 16 (Wikipedia ".277 Fury": 2,750 ft/s from 16 in),
# so the M7 keeps its damage and range, lighter (3.8 kg: 8.38 lb) and handier (Aimingtime 48); the M8's 11 in barrel
# loses about 150 ft/s (SIG, twz.com 2026-03: 2,850 against 3,000 with the hybrid load): max 1.7, range 55, Hit 51,
# Aimingtime 44, 3.3 kg (7.33 lb). The round goes through two targets (the family's rule, Ammunition.lua).
# Sound by sound_model.py's formula with the 7.62x51's 46 grains and 22 in reference (the case is the .308's; the
# 80,000 psi loads are louder still: not modelled): 13 in 246 / 70, 11 in 259 / 74; the HK417's shot and GoM's M16
# handling sounds. 650 rpm (the user's figure, 2026-12-15; M7.lua).
# Damage x 10/11 (user, 2026-12-14: the round "smaller than 7.62 counterpart, but bigger/heavier than the smaller
# rounds", and for the guns' damage "by the same percentage you used on weight": 0.015 / 0.0165), 2 decimals: the M7
# 1.18-1.64 (the 1.3-1.8 above; our 5.56mm HK416 does 1.0-1.4), the M8 1.18-1.55. Nothing else scaled.
M7_GUNS = {
    'M7': dict(name='M7 Battle Rifle', min=1.18, max=1.64, crit=30.0, critmult=5.0, hit=53, aim=48, recoil=15,
               range=60.0, cond=250, weight=3.8, radius=246, volume=70, stock=True),
    'M8': dict(name='M8 Carbine', min=1.18, max=1.55, crit=28.0, critmult=5.0, hit=51, aim=44, recoil=15,
               range=55.0, cond=250, weight=3.3, radius=259, volume=74, stock=False),
}
# (item, rounds, weight, name): GoM's 20-round rifle magazines weigh 0.15
M7_MAGS = [('68x51Magazine20_M7', 20, 0.15, 'M7 20Rds 6.8x51mm Magazine'),
           ('68x51Magazine25_M7', 25, 0.2, 'M7 25Rds 6.8x51mm Magazine')]
M7_PARTS = [('M7_Integrated_Stock_Folded', 'StockIntegrated', None, 'M7 Integrated Stock (Folded)'),
            ('M7_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'M7 Integrated Stock (Deployed)'),
            ('M7_Integrated_Rail_Up', 'RailUp', None, 'M7 Integrated Rail (Up)'),
            ('M7_Integrated_Rail_Down', 'RailDown', None, 'M7 Integrated Rail (Down)'),
            ('M7_Integrated_Rail_Left', 'RailLeft', None, 'M7 Integrated Rail (Left)'),
            ('M7_Integrated_Rail_Right', 'RailRight', None, 'M7 Integrated Rail (Right)')]
# (item, part type, weight, name): SIG's SLX is 1.46 lb, the XM8's shorter can 1.31 (twz.com); GoM's cans weigh 0.5-0.7
# on this scale, the mount GoM's 0.3. Every 6.8x51mm gun takes them (the M250s list themselves in M68_GUNS).
M68_MUZZLE = [('SLX68_Suppressor', 'Canon', 0.7, 'SLX68 Suppressor (6.8x51mm Weapons)'),
              ('SLX68_Suppressor_Short', 'Canon', 0.6, 'SLX68 Short Suppressor (6.8x51mm Weapons)'),
              ('68x51_Muzzle_Mount_Device', 'CanonMount', 0.3, '6.8x51mm Family Muzzle Mounting Device')]
M68_GUNS = ['M7', 'M8', 'M250', 'M250A1']
FLIP_SIGHT_STATES = ['', '_RD', '_FD']        # scripts/post93/flip_sights.py: sights up / rear folded / both folded


def m68_muzzle_lines(w):
    return [f"{w}{M}.{part} {M}.{part} canon canon," for part, _, _, _ in M68_MUZZLE]


def rail_part_lines(w, bipods=True):
    lines = [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    lines += [f"{w}MarzGuns.{f} MarzGuns.{f} foregrip foregrip," for f in FOREGRIPS]
    if bipods:
        lines += [f"{w}MarzGuns.{b} MarzGuns.{b} bipod bipod," for b in ('Bipod_Deployed', 'Bipod_Folded')]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
    return lines


def m7():
    allpts = load_points('m7_points.json')
    prop2 = allpts['_mag_prop2']
    out = [f"module {M} {{\n"]
    for gun, s in M7_GUNS.items():
        pts = allpts[gun]
        # the iron sights' states (IronSights.lua): up, the rear folded under a red dot, both under a scope
        for state in FLIP_SIGHT_STATES:
            out.append(f"""
    model {gun}{state} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_BODY{state},
        texture  = {TEX}/{gun},
        cullFace = None,
""")
            for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'charging_handle_open', 'canon', 'rail_up',
                         'scope', 'foregrip', 'bipod', 'light_left', 'laser_right') + (
                             ('stock', 'stock_folded') if s['stock'] else ()):
                out.append(attachment(name, pts[name]))
            out.append("    }\n")
        for node in ('BOLT', 'CHARGING_HANDLE') + (('STOCK',) if s['stock'] else ()):
            out.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_{node},
        texture  = {TEX}/{gun},
        cullFace = None,
    }}
""")
    for mag, _, _, _ in M7_MAGS:
        o, r = prop2[mag]['offset'], prop2[mag]['rotate']
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_M7_magazines|{mag},
        texture  = {TEX}/M7_magazines,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
""")
    for part, _, _, _ in M68_MUZZLE:
        out.append(f"""
    model {part} {{
        mesh     = weapons/parts/GunsOfTienPost93_M7_parts|{part},
        texture  = {TEX}/M7_parts,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_m7.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    items = [f"module {M} {{\n"]
    for gun, s in M7_GUNS.items():
        lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,",
                 f"{w}MarzGuns.Charging_Handle_Close {M}.{gun}_CHARGING_HANDLE charging_handle_lock charging_handle_lock,",
                 f"{w}MarzGuns.Charging_Handle_Open {M}.{gun}_CHARGING_HANDLE charging_handle_open charging_handle_open,"]
        if s['stock']:
            lines += [f"{w}{M}.M7_Integrated_Stock_Folded {M}.M7_STOCK stock_folded stock_folded,",
                      f"{w}{M}.M7_Integrated_Stock_Deployed {M}.M7_STOCK stock stock,"]
        lines += [f"{w}{M}.{mag} {M}.{mag} magazine magazine," for mag, _, _, _ in M7_MAGS]
        lines += m68_muzzle_lines(w) + rail_part_lines(w)
        items.append(f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = {s['critmult']},
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT[gun][0]},
        MaxSightRange                = {SIGHT[gun][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.5,
        ConditionLowerChanceOneIn    = {s['cond']},
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 6,
        Projectilecount              = 1,
        MaxHitcount                  = 2,
        PiercingBullets              = true,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = 45.0,
        FireMode                     = Single,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftienpost93:bullet_68x51,
        AmmoBox                      = {M}.68x51_Box,
        ClipSize                     = 20,
        MagazineType                 = {M}.{M7_MAGS[0][0]},
        MaxAmmo                      = 20,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = MSR788Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 2.5,
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
""")
    for mag, rounds, weight, _ in M7_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = gunsoftienpost93:bullet_68x51,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {';'.join(f'{M}.{g}' for g in M7_GUNS)},
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight, _ in M68_MUZZLE:
        items.append(f"""
    item {part} {{{can_durability(part)}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_{part},
        Weight           = {weight},
        WeightModifier   = {weight},
        MountOn          = {';'.join(f'{M}.{g}' for g in M68_GUNS)},
        PartType         = {ptype},
        WorldStaticModel = {M}.{part},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
    for part, ptype, weight, _ in M7_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_m7.txt', ''.join(items))
    # GoM repairs its battle rifles with Aiming=3
    write(f'scripts/{M}/fixing_m7.txt', "module Base {\n" + ''.join(f"""    fixing Fix {gun} {{
        Require = {M}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in M7_GUNS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, s in M7_GUNS.items():
        names[f'{M}.{gun}'] = s['name']
    for item, _, _, name in M7_MAGS + M68_MUZZLE + M7_PARTS:
        names[f'{M}.{item}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# The US Army's M250 automatic rifle and its M250A1 (SIG's LMG-6.8; user, 2026-12-14: "let's implement the four of
# them"; model: scripts/post93/build_m250.py, CLAUDE.md "M250 and M250A1"; registries: shared/GunsOfTienPost93/
# M250.lua). Belt-fed 6.8x51mm on GoM's M60 pattern, as the main mod's PKM: the body, the feed cover and both bipods
# as hidden integrated parts drawn in the gun's space, the 100-round pouch (and the 50) as the Clip, nine belt rounds
# (GoM's Bullet_1..9), GoM's M60 reload with the pouch in the off hand. Unlike the PKM: Auto / Single (the M250 has
# a semi-automatic setting), a telescoping stock on Gunworks' FoldingStock (one mesh at `stock` / `stock_folded`),
# hidden integrated rails for GoM's optics (top), foregrips (under the handguard), lights and lasers (its sides), the
# 6.8x51mm mount with SIG's two cans at `canon` (M68_MUZZLE), and the 6.8 belt link (Post-93's BeltLinks.lua).
# The M250 (type classified 2025): the fielded 16 in barrel. The M250A1 (AUSA, October 2026; not yet adopted): 13 in
# tapered barrel with a carrying handle, Magpul stock, wider trigger guard.
# Stats from GoM's M60 (1.6-2.0, crit 25 x5, Hit 20, Aimingtime 70, range 60, 7.5 for its 10.5 kg) by the follow-GoM
# rule: the 6.8 from 16 in against the 7.62 from 22 (our M7's 1.3-1.8 against GoM's battle rifles' 1.2-2.2: an LMG
# keeps the higher floor) 1.5-1.9, the A1's 13 in 1.5-1.8; 5.9 kg against 10.5, so far handier (Aimingtime 62, the A1
# 58) and, from a closed feed tray on a light gun with a recoil buffer, steadier in the hand (Hit 24); 4.2 on GoM's
# scale (5.9 kg x 7.5 / 10.5), the A1 3.9 (its weight is not published: a guess of 5.5 kg). 550 rpm (the user's
# figure, 2026-12-15; M250.lua). Sound by sound_model.py's formula (see M7_GUNS): 16 in 231 / 66, 13 in 246 / 70; the M7's shot.
# Damage: x 10/11 as the M7's (see M7_GUNS) gave 1.36-1.73 and 1.36-1.64, the M250's top under the main mod's
# 5.56mm M249 (1.0-1.8). User, 2026-12-15: "make M250 stronger than m249": 1.4-1.9 and 1.4-1.85, floor and top
# both over the M249's and under GoM's M60's (1.6-2.0).
M250_GUNS = {
    'M250': dict(name='M250 Light Machine Gun', min=1.4, max=1.9, crit=25.0, hit=24, aim=62, range=60.0,
                 weight=4.2, radius=231, volume=66),
    'M250A1': dict(name='M250A1 Light Machine Gun', min=1.4, max=1.85, crit=25.0, hit=24, aim=58, range=57.0,
                   weight=3.9, radius=246, volume=70),
}
# (item, rounds, weight, name): GoM's "M60 100Rds 7.62x51mm Box" weighs 0.9; a soft pouch is lighter than a steel box
M250_BOXES = [('68x51Box100_M250', 100, 0.6, 'M250 100Rds 6.8x51mm Pouch'),
              ('68x51Box50_M250', 50, 0.4, 'M250 50Rds 6.8x51mm Pouch')]
M250_PARTS = [('M250_Feed_Cover', 'FeedCover', None, 'M250 Feed Cover'),
              ('M250_Integrated_Bipod_Folded', 'BipodIntegrated', None, 'M250 Integrated Bipod (Folded)'),
              ('M250_Integrated_Bipod_Deployed', 'BipodIntegrated', None, 'M250 Integrated Bipod (Deployed)'),
              ('M250_Integrated_Stock_Folded', 'StockIntegrated', None, 'M250 Integrated Stock (Folded)'),
              ('M250_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'M250 Integrated Stock (Deployed)'),
              ('M250_Integrated_Rail_Up', 'RailUp', None, 'M250 Integrated Rail (Up)'),
              ('M250_Integrated_Rail_Down', 'RailDown', None, 'M250 Integrated Rail (Down)'),
              ('M250_Integrated_Rail_Left', 'RailLeft', None, 'M250 Integrated Rail (Left)'),
              ('M250_Integrated_Rail_Right', 'RailRight', None, 'M250 Integrated Rail (Right)')]
# GoM's M60 box's hand point and bounds (gen_scripts.py GOM_M60_BOX_PROP2 / _BOUNDS): ours is moved onto its pouch
GOM_M60_BOX_PROP2 = {'offset': [-0.0657, 0.0593, -0.0856], 'rotate': [-64.1581, 20.8578, -90.9064]}
GOM_M60_BOX_BOUNDS = ([0.0354, 0.0406, -0.0201], [0.1242, 0.0878, 0.0689])


def rotate_xyz(rotate, v):
    """The engine's rotateXYZ (degrees, Rx . Ry . Rz) applied to v (gen_scripts.py's)."""
    x, y, z = v
    for axis, deg in reversed(list(zip('xyz', rotate))):
        c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        if axis == 'x':
            y, z = c * y - s * z, s * y + c * z
        elif axis == 'y':
            x, z = c * x + s * z, -s * x + c * z
        else:
            x, y = c * x - s * y, s * x + c * y
    return [x, y, z]


def prop2_moved(point, bounds_from, bounds_to):
    """`point` (a magazine's Bip01_Prop2) for a model with bounds_to, so that its bounding-box middle lands where the
    middle of bounds_from does in the hand (gen_scripts.py's)."""
    d = [(bounds_from[0][i] + bounds_from[1][i] - bounds_to[0][i] - bounds_to[1][i]) / 2 for i in range(3)]
    t = rotate_xyz(point['rotate'], d)
    return {'offset': [round(point['offset'][i] + t[i], 4) for i in range(3)], 'rotate': list(point['rotate'])}


def m250():
    allpts = load_points('m250_points.json')
    out = [f"module {M} {{\n"]
    for gun in M250_GUNS:
        pts = allpts[gun]
        for state in FLIP_SIGHT_STATES:                 # the iron sights' states, as the M7's
            out.append(f"""
    model {gun}{state} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_BODY{state},
        texture  = {TEX}/{gun},
        cullFace = None,
""")
            for name in ('muzzle', 'world', 'box', 'belt', 'bolt_fired', 'canon', 'cover', 'bipod_folded',
                         'bipod_deployed', 'rail_up', 'scope', 'foregrip', 'light_left', 'laser_right', 'stock',
                         'stock_folded', 'carry_handle'):
                if name in pts:
                    out.append(attachment(name, pts[name]))
            out.append("    }\n")
        for node in ('BOLT', 'COVER', 'BIPOD_FOLDED', 'BIPOD_DEPLOYED', 'STOCK'):
            out.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_{node},
        texture  = {TEX}/{gun},
        cullFace = None,
    }}
""")
    for box, _, _, _ in M250_BOXES:
        bd = allpts['_bounds'][box]
        p2 = prop2_moved(GOM_M60_BOX_PROP2, GOM_M60_BOX_BOUNDS, (bd['min'], bd['max']))
        o, r = p2['offset'], p2['rotate']
        out.append(f"""
    model {box} {{
        mesh     = weapons/firearms/GunsOfTienPost93_M250_box|{box},
        texture  = {TEX}/68x51Box_M250,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
""")
    for i in range(1, 10):                  # the belt's nine visible rounds, in the gun's space (the M249's way)
        out.append(f"""
    model 68x51_M250_{i} {{
        mesh     = weapons/firearms/GunsOfTienPost93_M250_box|68x51_M250_{i},
        texture  = {TEX}/68x51Box_M250,
        cullFace = None,
    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_m250.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    items = [f"module {M} {{\n"]
    for gun, s in M250_GUNS.items():
        lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,",
                 f"{w}{M}.M250_Feed_Cover {M}.{gun}_COVER cover cover,",
                 f"{w}{M}.M250_Integrated_Bipod_Folded {M}.{gun}_BIPOD_FOLDED bipod_folded bipod_folded,",
                 f"{w}{M}.M250_Integrated_Bipod_Deployed {M}.{gun}_BIPOD_DEPLOYED bipod_deployed bipod_deployed,",
                 f"{w}{M}.M250_Integrated_Stock_Folded {M}.{gun}_STOCK stock_folded stock_folded,",
                 f"{w}{M}.M250_Integrated_Stock_Deployed {M}.{gun}_STOCK stock stock,"]
        lines += [f"{w}{M}.{box} {M}.{box} box box," for box, _, _, _ in M250_BOXES]
        lines += [f"{w}MarzGuns.Bullet_{i} {M}.68x51_M250_{i} belt belt," for i in range(1, 10)]
        lines += m68_muzzle_lines(w) + rail_part_lines(w, bipods=False)
        items.append(f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 5.0,
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = 15,
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT[gun][0]},
        MaxSightRange                = {SIGHT[gun][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.8,
        ConditionLowerChanceOneIn    = 260,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 7,
        Projectilecount              = 1,
        MaxHitcount                  = 2,
        PiercingBullets              = true,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = 80.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftienpost93:bullet_68x51,
        AmmoBox                      = {M}.68x51_Box,
        MagazineType                 = {M}.{M250_BOXES[0][0]},
        MaxAmmo                      = 100,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = MSR788Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 2.5,
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
""")
    for box, rounds, weight, _ in M250_BOXES:
        items.append(f"""
    item {box} {{
        AmmoType         = gunsoftienpost93:bullet_68x51,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{box},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {';'.join(f'{M}.{g}' for g in M250_GUNS)},
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{box},
        WorldStaticModel = {M}.{box},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight, _ in M250_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_m250.txt', ''.join(items))
    # GoM repairs both its machine guns with Aiming=6
    write(f'scripts/{M}/fixing_m250.txt', "module Base {\n" + ''.join(f"""    fixing Fix {gun} {{
        Require = {M}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=6,
    }}
""" for gun in M250_GUNS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, s in M250_GUNS.items():
        names[f'{M}.{gun}'] = s['name']
    for item, _, _, name in M250_BOXES + M250_PARTS:
        names[f'{M}.{item}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


def muzzle_devices():
    models = [f"module {M} {{\n"]
    items = [f"module {M} {{\n"]
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path)) if os.path.exists(path) else {}
    for d in MD.of_mod('post93'):
        node = d['node']
        weight = MD.weight_of(d)
        models.append(f"""
    model {node} {{
        mesh     = weapons/parts/GunsOfTienPost93_muzzle_devices|{node},
        texture  = {TEX}/{node},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
        items.append(f"""
    item {node} {{{MD.durability_of(d)}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_{node},
        Weight           = {weight},
        WeightModifier   = {weight},
        MountOn          = {';'.join(d['guns'])},
        PartType         = Canon,
        WorldStaticModel = {M}.{node},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
        names[MD.full_type(d)] = d['name']
    models += MD.models_of('post93')
    models.append("}\n")
    items.append("}\n")
    write(f'scripts/{M}/fixing_muzzle_devices.txt', "module Base {\n" + MD.fixing_of('post93') + "}\n")
    write(f'scripts/{M}/models_muzzle_devices.txt', ''.join(models))
    write(f'scripts/{M}/items_muzzle_devices.txt', ''.join(items))
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


def translations():
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path)) if os.path.exists(path) else {}
    # GoM's naming: model and class, no maker ("MP5 Submachine Gun", "MP5 Integrated Stock (Folded)").
    names.update({
        f'{M}.MP7A1': 'MP7A1 Submachine Gun',                 # the variant named since the A2 (user, 2026-10-18)
        f'{M}.MP7A2': 'MP7A2 Submachine Gun',
        f'{M}.MP7A2_Integrated_Rail_Down': 'MP7 Integrated Rail (Down)',
        # the TR, since the main mod's P90 with the ring sight took the plain name (user, 2026-11-03)
        f'{M}.P90TR': 'P90 TR Submachine Gun',
        f'{M}.46x30Magazine20_MP7': 'MP7 20Rds 4.6x30mm Magazine',
        f'{M}.46x30Magazine30_MP7': 'MP7 30Rds 4.6x30mm Magazine',
        f'{M}.46x30Magazine40_MP7': 'MP7 40Rds 4.6x30mm Magazine',
        f'{M}.46x30Magazine60_MP7': 'MP7 60Rds Drum 4.6x30mm Magazine',
        # MarzGuns.FIVESEVEN itself is named by GoM ("5.7x28mm Five-SeveN"); its magazines in GoM's style
        f'{M}.57x28Magazine20_FIVESEVEN': 'Five-SeveN 20Rds 5.7x28mm Magazine',
        f'{M}.57x28Magazine30_FIVESEVEN': 'Five-SeveN 30Rds 5.7x28mm Extended Magazine',
        f'{M}.UCP': 'UCP Prototype Pistol',                           # user, 2026-10-17; "Pistol" 2026-11-26
        f'{M}.46x30Magazine20_UCP': 'UCP 20Rds 4.6x30mm Magazine',
        f'{M}.46x30Magazine40_UCP': 'UCP 40Rds Drum 4.6x30mm Magazine',
        f'{M}.MP7A1_Integrated_Stock_Folded': 'MP7 Integrated Stock (Folded)',
        f'{M}.MP7A1_Integrated_Stock_Deployed': 'MP7 Integrated Stock (Deployed)',
        f'{M}.MP7A1_Integrated_Foregrip_Folded': 'MP7 Integrated Foregrip (Folded)',
        f'{M}.MP7A1_Integrated_Foregrip_Deployed': 'MP7 Integrated Foregrip (Deployed)',
        f'{M}.MP7A1_Integrated_Rail_Up': 'MP7 Integrated Rail (Up)',
        f'{M}.MP7A1_Integrated_Rail_Left': 'MP7 Integrated Rail (Left)',
        f'{M}.MP7A1_Integrated_Rail_Right': 'MP7 Integrated Rail (Right)',
        f'{M}.P90TR_Integrated_Rail_Up': 'P90 TR Integrated Rail (Up)',
        f'{M}.P90TR_Integrated_Rail_Left': 'P90 TR Integrated Rail (Left)',
        f'{M}.P90TR_Integrated_Rail_Right': 'P90 TR Integrated Rail (Right)',
        f'{M}.MP7_Suppressor': 'Rotex-II Suppressor (4.6x30mm Weapons)',
        f'{M}.MP7_Muzzle_Mount_Device': '4.6x30mm Family Muzzle Mounting Device',
        f'{M}.P90_Suppressor': 'SP90 Suppressor',          # model only, no calibre (user, 2026-10-16)
        f'{M}.FIVESEVEN_Suppressor': 'SFN-57 Suppressor',
        f'{M}.P90_Muzzle_Mount_Device': '5.7x28mm Family Muzzle Mounting Device',
        # GoM: "FN FAL Battle Rifle", "FN FNC Assault Rifle", "FAL 20Rds 7.62x51mm Magazine"
        f'{M}.SCARL': 'SCAR-L Assault Rifle',
        f'{M}.SCARH': 'SCAR-H Battle Rifle',
        f'{M}.762x51Magazine20_SCARH': 'SCAR-H 20Rds 7.62x51mm Magazine',
        f'{M}.762x51Magazine10_SCARH': 'SCAR-H 10Rds 7.62x51mm Magazine',
        f'{M}.762x51Magazine50_SCARH': 'SCAR-H 50Rds Drum 7.62x51mm Magazine',     # as the MP7's 60 drum
        f'{M}.SCAR_Integrated_Stock_Folded': 'SCAR Integrated Stock (Folded)',
        f'{M}.SCAR_Integrated_Stock_Deployed': 'SCAR Integrated Stock (Deployed)',
        f'{M}.SCAR_Integrated_Rail_Up': 'SCAR Integrated Rail (Up)',
        f'{M}.SCAR_Integrated_Rail_Down': 'SCAR Integrated Rail (Down)',
        f'{M}.SCAR_Integrated_Rail_Left': 'SCAR Integrated Rail (Left)',
        f'{M}.SCAR_Integrated_Rail_Right': 'SCAR Integrated Rail (Right)',
        f'{M}.SCARH_Suppressor': 'SOCOM762-RC Suppressor (7.62x51mm Weapons)',
        # GoM: "MP5 Submachine Gun", "MP5 30Rds 9x19mm Magazine", "Thompson 20Rds .45 ACP Magazine", "G36 30Rds
        # 5.56x45mm Translucent Magazine" (the UMP45's are smoked translucent polymer)
        f'{M}.UMP45': 'UMP45 Submachine Gun',
        f'{M}.UMP9': 'UMP9 Submachine Gun',
        f'{M}.9x19Magazine30_UMP': 'UMP9 30Rds 9x19mm Magazine',
        f'{M}.45Magazine25_UMP': 'UMP45 25Rds .45 ACP Translucent Magazine',
        f'{M}.45Magazine20_UMP': 'UMP45 20Rds .45 ACP Translucent Magazine',
        f'{M}.45Magazine10_UMP': 'UMP45 10Rds .45 ACP Translucent Magazine',
        f'{M}.UMP_Integrated_Stock_Folded': 'UMP Integrated Stock (Folded)',
        f'{M}.UMP_Integrated_Stock_Deployed': 'UMP Integrated Stock (Deployed)',
        f'{M}.UMP_Integrated_Rail_Up': 'UMP Integrated Rail (Up)',
        f'{M}.UMP_Integrated_Rail_Down': 'UMP Integrated Rail (Down)',
        f'{M}.UMP_Integrated_Rail_Left': 'UMP Integrated Rail (Left)',
        f'{M}.UMP_Integrated_Rail_Right': 'UMP Integrated Rail (Right)',
        # the main mod's "AUG A1 Assault Rifle" and "AUG 30Rds 5.56x45mm Magazine"; the HBAR's 50 is long, as
        # GoM's "Extended" magazines
        f'{M}.AUGA3': 'AUG A3 Assault Rifle',
        f'{M}.AUGPARA': 'AUG Para Submachine Gun',
        f'{M}.AUGHBAR': 'AUG HBAR Light Machine Gun',
        f'{M}.9x19Magazine25_AUG': 'AUG Para 25Rds 9x19mm Magazine',
        f'{M}.9x19Magazine32_AUG': 'AUG Para 32Rds 9x19mm Magazine',
        f'{M}.762x39Magazine30_AUG': 'AUG 30Rds 7.62x39mm Magazine',
        f'{M}.762x39Magazine50_AUG': 'AUG 50Rds 7.62x39mm Extended Magazine',
        f'{M}.AUG_Integrated_Rail_Up': 'AUG Integrated Rail (Up)',
        f'{M}.AUG_Integrated_Rail_Right': 'AUG Integrated Rail (Right)',
        f'{M}.AUGHBAR_Integrated_Bipod_Folded': 'AUG HBAR Integrated Bipod (Folded)',
        f'{M}.AUGHBAR_Integrated_Bipod_Deployed': 'AUG HBAR Integrated Bipod (Deployed)',
        # GoM: "Glock-17 17Rds 9x19mm Magazine"; the main mod's "Glock-21 13Rds .45 ACP Magazine"
        # no maker in the name (user, 2026-11-01), as GoM's "MP5 Submachine Gun"
        f'{M}.VECTOR45': 'Vector .45 Submachine Gun',
        f'{M}.VECTOR9': 'Vector 9mm Submachine Gun',
        # KRISS's 16" Vector CRB; GoM names carbines "<model> Carbine" (SKS Carbine, Camp Carbine), as the PS90
        f'{M}.VECTORCRB': 'Vector .45 Carbine',
        # KRISS's stockless SDP, a pistol (as the CRB is the carbine)
        f'{M}.VECTORSDP': 'Vector 9mm Pistol',
        # GoM's own name for the Five-seveN is "5.7x28mm Five-SeveN": the calibre dropped (user, 2026-11-01), GoM's
        # spelling kept as our magazines have it. Translations merge by key in mod order, so ours wins.
        'MarzGuns.FIVESEVEN': 'Five-SeveN Pistol',
        f'{M}.45Magazine30_GLOCK21': 'Glock-21 30Rds .45 ACP Extended Magazine',
        f'{M}.9x19Magazine33_GLOCK': 'Glock-17 33Rds 9x19mm Extended Magazine',
        f'{M}.9x19Magazine40_GLOCK': 'Glock-17 40Rds 9x19mm Extended Magazine',
        # the drums (2026-12-02): GoM's "M92FS 50Rds 9x19mm Drum Magazine", "BETA CMAG 100Rds 5.56x45mm Magazine",
        # our "PMAG 50Rds Drum 7.62x51mm Magazine"
        f'{M}.45Magazine40_DRUM': 'Glock-21 40Rds .45 ACP Drum Magazine',
        f'{M}.9x19Magazine50_D50': 'Glock-17 PMAG 50Rds 9x19mm Drum Magazine',
        f'{M}.9x19Magazine100_CMAG': 'Glock-17 BETA CMAG 100Rds 9x19mm Magazine',
        f'{M}.VECTOR_Integrated_Stock_Folded': 'Vector Integrated Stock (Folded)',
        f'{M}.VECTOR_Integrated_Stock_Deployed': 'Vector Integrated Stock (Deployed)',
        f'{M}.VECTOR_Integrated_Rail_Up': 'Vector Integrated Rail (Up)',
        f'{M}.VECTOR_Integrated_Rail_Down': 'Vector Integrated Rail (Down)',
        # the TR is "P90 Submachine Gun"; GoM names carbines "<model> Carbine" (its SKS Carbine); the PS90 is
        # FN's 16" carbine, whose handguard this one is made for (user, 2026-11-03: "call it PS90")
        f'{M}.PS90': 'PS90 Carbine',
        f'{M}.PS90_Integrated_Rail_Up': 'PS90 Integrated Rail (Up)',
        f'{M}.PS90_Integrated_Rail_Down': 'PS90 Integrated Rail (Down)',
        f'{M}.PS90_Integrated_Rail_Left': 'PS90 Integrated Rail (Left)',
        f'{M}.PS90_Integrated_Rail_Right': 'PS90 Integrated Rail (Right)',
        # GoM: "Mini-14 Semi-Automatic Rifle", "PSG-1 Semi-Automatic Rifle"; Desert Tech's model name and calibre
        # (user, 2026-11-04: "MDR .223 and MDR .308"; the MDRx, the shell these are modelled on)
        f'{M}.MDR223': 'MDRx .223 Semi-Automatic Rifle',
        f'{M}.MDR308': 'MDRx .308 Semi-Automatic Rifle',
        # the SR-25-pattern magazines named like GoM's STANAGs ("STANAG 30Rds 5.56x45mm Magazine"; user, 2026-11-04:
        # "something like PMAG 20 ROUND"), the drum as the MP7's and SCAR-H's
        f'{M}.762x51Magazine10_PMAG': 'PMAG 10Rds 7.62x51mm Magazine',
        f'{M}.762x51Magazine20_PMAG': 'PMAG 20Rds 7.62x51mm Magazine',
        f'{M}.762x51Magazine25_PMAG': 'PMAG 25Rds 7.62x51mm Magazine',
        f'{M}.762x51Magazine50_PMAG': 'PMAG 50Rds Drum 7.62x51mm Magazine',
        f'{M}.MDR_Integrated_Rail_Up': 'MDRx Integrated Rail (Up)',
        f'{M}.MDR_Integrated_Rail_Down': 'MDRx Integrated Rail (Down)',
        f'{M}.MDR308_Integrated_Bipod_Folded': 'MDRx .308 ALX Bipod (Folded)',
        f'{M}.MDR308_Integrated_Bipod_Deployed': 'MDRx .308 ALX Bipod (Deployed)',
    })
    for moved in ('57x28Magazine50_P90', 'SCARH_Muzzle_Mount_Device'):    # the main mod's now
        names.pop(f'{M}.{moved}', None)
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    # the gun tooltip's row for the MP7A1's folding grip (Tooltip_weapon_<PartType>), named like GoM's "Stock (Integrated)"
    tip_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tips = json.load(open(tip_path)) if os.path.exists(tip_path) else {}
    tips['Tooltip_weapon_ForegripIntegrated'] = 'Foregrip (Integrated)'
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tips, indent=2) + '\n')


# PP-91 Kedr (user, 2026-11-26: "For makarov guns, let's add Skorpion and Kedr"; docs/post93_design.md "PP-91 Kedr";
# meshes and points: scripts/post93/build_kedr.py; registries: shared/GunsOfTienPost93/Kedr.lua). Dragunov's 9x18mm
# submachine gun, in production at Zlatoust from 1994: held like a pistol and holstered as the MP7 and the main mod's
# TMP and Skorpion (the model turned, GoM's MP5K reload), its top-folding stock two hidden parts drawn in place (GoM's
# MAC-10 way), the bolt's side in the right ejection port and the cocking handle on the left one Bolt part on GoM's
# swap. It fires the main mod's 9x18mm Makarov round and Post-93's later loads. No muzzle parts (no muzzle family in
# 9x18; the Kedr-B's integral can is another gun) and no rails. Real: 120 mm barrel, 1.57 kg, 800-1000 rpm, 20 and
# 30-round magazines. Stats a step over the main mod's Skorpion vz. 82 (0.5-0.85 from 113 mm) and wilder (1000 rpm
# without the Skorpion's rate reducer). Sound from sound_model.py's formula: 3.9 grains against the PM's 3.7" barrel,
# no crack -> f = 0.375, 66 / 19.
KEDR_MAGS = [(20, 0.09), (30, 0.13)]
KEDR_STATS = dict(min=0.5, max=0.9, crit=25.0, hit=46, aim=25, recoil=11, range=23.0, stop=3.5, weight=1.2,
                  radius=66, volume=19, sight=SIGHT['KEDR'], angle=(0.95, 0.05), knock=2.0, mag=20)
KEDR_PARTS = [('KEDR_Integrated_Stock_Folded', 'StockIntegrated', None, 'Kedr Integrated Stock (Folded)'),
              ('KEDR_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'Kedr Integrated Stock (Deployed)')]


def kedr_mag(rounds):
    return f'9x18Magazine{rounds}_KEDR'


def kedr():
    pts = load_points('kedr_points.json')
    s = KEDR_STATS
    models = [f"module {M} {{\n", f"""
    model KEDR {{
        mesh     = weapons/firearms/GunsOfTienPost93_KEDR|KEDR_BODY,
        texture  = {TEX}/KEDR,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired'):
        models.append(attachment(name, pts[name]))
    # the 9x18mm mount and the Kedr-B can (muzzle_devices.py): the muzzle; the can's model reaches back over the
    # barrel to the receiver's front, as the Kedr-B's expansion chamber does
    models.append(attachment('canon', pts['muzzle']['offset'], [0, 0, 0]))
    models.append("    }\n")
    for node in ('BOLT', 'STOCK_FOLDED', 'STOCK_DEPLOYED'):
        models.append(f"""
    model KEDR_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_KEDR|KEDR_{node},
        texture  = {TEX}/KEDR,
        cullFace = None,
    }}
""")
    for r, _ in KEDR_MAGS:
        models.append(f"""
    model {kedr_mag(r)} {{
        mesh     = weapons/magazines/GunsOfTienPost93_KEDR_magazines|{kedr_mag(r)},
        texture  = {TEX}/{kedr_mag(r)},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    models.append("}\n")
    write(f'scripts/{M}/models_kedr.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {M}.KEDR_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.KEDR_BOLT bolt_fired bolt_fired,",
             f"{w}{M}.KEDR_Integrated_Stock_Folded {M}.KEDR_STOCK_FOLDED stock stock,",
             f"{w}{M}.KEDR_Integrated_Stock_Deployed {M}.KEDR_STOCK_DEPLOYED stock stock,"]
    parts += [f"{w}{M}.{kedr_mag(r)} {M}.{kedr_mag(r)} magazine magazine," for r, _ in KEDR_MAGS]
    parts += MD.model_lines(w, f"{M}.KEDR")
    items = [f"module {M} {{\n", f"""
    item KEDR {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {s['sight'][0]},
        MaxSightRange                = {s['sight'][1]},
        MinRange                     = 0.61,
        MinAngle                     = {s['angle'][0]},
        AimingPerkMinAngleModifier   = {s['angle'][1]},
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 220,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = {s['stop']},
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = 20.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_9x18,
        AmmoBox                      = GunsOfTien.9x18_Box,
        ClipSize                     = {s['mag']},
        MagazineType                 = {M}.{kedr_mag(s['mag'])},
        MaxAmmo                      = {s['mag']},
        Reloadtime                   = 30,
        AttachmentType               = Holster,
        WeaponReloadType             = handgun,
        SwingAnim                    = Handgun,
        MuzzleFlashModelKey          = muzzle_flash_handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_KEDR,
        RunAnim                      = Run_Weapon2,
        WeaponSprite                 = {M}.KEDR,
        AimReleaseSound              = M9AimRelease,
        BreakSound                   = M9Break,
        BringToBearSound             = M9BringToBear,
        ClickSound                   = M9Jam,
        DropSound                    = M9Drop,
        EjectAmmoStartSound          = M9EjectAmmoStart,
        EjectAmmoSound               = M9EjectAmmo,
        EjectAmmoStopSound           = M9EjectAmmoStop,
        EquipSound                   = M9Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M9InsertAmmoStart,
        InsertAmmoSound              = M9InsertAmmo,
        InsertAmmoStopSound          = M9InsertAmmoStop,
        RackSound                    = M9Rack,
        ShellFallSound               = M9CartridgeFall,
        SwingSound                   = M9Shoot,
        UnequipSound                 = M9UnEquip,
        SoundGain                    = 1.5,
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
        NPCSoundBoost                = 1.5,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
        KnockdownMod                 = {s['knock']},
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
    }}
"""]
    for r, weight in KEDR_MAGS:
        items.append(f"""
    item {kedr_mag(r)} {{
        AmmoType         = gunsoftien:bullet_9x18,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{kedr_mag(r)},
        ItemType         = base:weaponpart,
        MaxAmmo          = {r},
        MountOn          = {M}.KEDR,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{kedr_mag(r)},
        WorldStaticModel = {M}.{kedr_mag(r)},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight, _ in KEDR_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_kedr.txt', ''.join(items))
    # GoM repairs its SMGs with Aiming=3
    write(f'scripts/{M}/fixing_kedr.txt', f"""module Base {{
    fixing Fix KEDR {{
        Require = {M}.KEDR,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.KEDR'] = 'PP-91 Kedr Submachine Gun'
    for r, _ in KEDR_MAGS:
        names[f'{M}.{kedr_mag(r)}'] = f'Kedr {r}Rds 9x18mm Magazine'
    for part, _, _, name in KEDR_PARTS:
        names[f'{M}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# PP-19 Bizon family (user, 2026-11-27; CLAUDE.md and docs/post93_design.md "PP-19 Bizon family"; meshes and points:
# scripts/post93/build_bizon.py, icons and the magazines' off-hand points: make_bizon_art.py; registries:
# shared/GunsOfTienPost93/Bizon.lua). Four guns on one AK receiver at GoM's AKS-74U origin, all rifle-held and
# two-handed, never holstered (the stockless PP-19 too), reloading with GoM's AK reload:
# - PP-19 Bizon (1993, 9x18mm, 195 mm, no stock, its own 64 helical, its compensator modelled on the body);
# - Bizon-2-01 (9x19mm, 225 mm, the AKS-74 folding stock, its own 53 helical, the 9x19mm muzzle family);
# - Bizon-2-07 (1997, 7.62x25mm, the barrel lengthened game-style to 345 mm past a railed handguard, a fixed
#   AK-74-style stock, the real 35 box and an invented 45 helical in one profile, the RPK's 40 + drum way; its
#   handguard's integrated left and right rails for lights and lasers);
# - Vityaz (PP-19-01, 2004, 9x19mm, the AKS-74 stock with a flatter fold, its own 30 box and the clipped pair as
#   Gunworks' stacked pack, GoM's MP5 jungle pair way: two items, one per side, MaxAmmo 60, the side-2 item drawn as
#   the pair moved one magazine over, at `magazine_2`).
# Optics: GoM's AK side mount on the modelled dovetail on all four (the -2-07 too, user 2026-11-28: "bizon-2-07
# should use AK mount for top rail instead"; its handguard's top rail then taken off the mesh), drawn with
# GoM's own mesh at GoM's AKS-74U points (the same receiver at the same origin and scale). GoM's optional
# Picatinny rails: PP-19 and -2-01 Left / Right on the handguard, Vityaz Down / Left / Right. No optional top rail
# on the PP-19 and -2-01, though Q5 listed one: GoM's AK mount and Picatinny_Rail_Up are both PartType RailUp and an
# optic has one `scope` point, which can sit on only one of them (12 mm apart in height). The AK mount was kept
# (2026-11-28, the user away; see TODO.md). Rail and accessory points use GoM's offsets (its M249: scope 2.3 mm over
# rail_up, lights 6.2 mm out, lasers 7.3 mm out and 0.8 down, foregrips 2.5 mm under rail_down).
# Muzzles: the -2-01 and Vityaz the main mod's 9x19mm family (every 9mm can, as the UMP9); the -2-07 none: no
# 7.62x25mm muzzle family exists (the PPSh-41 and TT-33 have none either); the PP-19's compensator is part of its body.
# Stats against their peers (the user's list): the PP-19 a step over the Kedr (0.5-0.9 from 120 mm) and two-handed
# but stockless; the -2-01 and Vityaz GoM's MP5 (1.0-1.6, Hit 50, Aimingtime 40) with their stock folded at GoM's
# AKS-74U stock stats less (Hit -8, Aimingtime +4), so open they match or pass it; the -2-07 a step over the PPSh-41
# (0.9-1.45 from 269 mm) for its 345 mm barrel and fixed stock. Sound by sound_model.py's formula: 9x18 3.9 gr from
# 7.7" 57 / 16, 9x19 from 8.9" and 9.3" 93 / 27 and 92 / 26, 7.62x25 8 gr from 13.6" 90 / 26.
BIZON_K = 0.000603
GOM_AK_RAIL_UP = {'offset': [0.0, 0.0764, 0.0225], 'rotate': [0.0, 0.0, 0.0]}     # GoM's AKS-74U model
GOM_AK_SCOPE = {'offset': [0.0, 0.0904, 0.0471], 'rotate': [0.0, 0.0, 0.0]}
BIZON_MAGS = {   # item -> (rounds, weight, ammo, profile key, name)
    '9x18Magazine64_BIZON': (64, 0.35, 'gunsoftien:bullet_9x18', 'Bizon 64Rds 9x18mm Helical Magazine'),
    '9x19Magazine53_BIZON': (53, 0.35, 'swmg:bullet_9x19', 'Bizon 53Rds 9x19mm Helical Magazine'),
    '762x25Magazine35_BIZON': (35, 0.2, 'gunsoftien:bullet_762x25', 'Bizon-2-07 35Rds 7.62x25mm Magazine'),
    '762x25Magazine45_BIZON': (45, 0.35, 'gunsoftien:bullet_762x25',
                               'Bizon-2-07 45Rds 7.62x25mm Helical Magazine (Invented)'),
    '9x19Magazine30_VITYAZ': (30, 0.15, 'swmg:bullet_9x19', 'Vityaz 30Rds 9x19mm Magazine'),
    # GoM's MP5 pair: both sides MaxAmmo 60, Gunworks' stacked pack takes 30 a side (StackedMagazines.GetSideCapacity)
    '9x19Magazine30_VITYAZ_PAIR': (60, 0.3, 'swmg:bullet_9x19', 'Vityaz Dual 30Rds 9x19mm Magazine'),
    '9x19Magazine30_VITYAZ_PAIR_2': (60, 0.3, 'swmg:bullet_9x19', 'Vityaz Dual 30Rds 9x19mm Magazine'),
}
BIZON_GUNS = {
    'BIZON': dict(name='PP-19 Bizon Submachine Gun', body='BIZON_BODY', min=0.55, max=0.95, crit=25.0, hit=46, aim=30,
                  recoil=11, range=25.0, weight=1.7, gain=1.7, radius=57, volume=16, sight='MP5K',
                  ammo='gunsoftien:bullet_9x18', box='GunsOfTien.9x18_Box', mag='9x18Magazine64_BIZON',
                  mags=['9x18Magazine64_BIZON'], ak_mount=True, rails=('Left', 'Right'), muzzle=False, stock=None),
    'BIZON201': dict(name='Bizon-2-01 Submachine Gun', body='BIZON201_BODY', min=1.0, max=1.55, crit=20.0, hit=44,
                     aim=42, recoil=14, range=30.0, weight=1.9, gain=2.0, radius=93, volume=27, sight='MP5',
                     ammo='swmg:bullet_9x19', box='MarzGuns.9x19_Box', mag='9x19Magazine53_BIZON',
                     mags=['9x19Magazine53_BIZON'], ak_mount=True, rails=('Left', 'Right'), muzzle=True,
                     stock=('BIZON_STOCK_FOLDED', 'BIZON_STOCK_DEPLOYED')),
    'BIZON207': dict(name='Bizon-2-07 Submachine Gun', body='BIZON207_BODY', min=1.0, max=1.55, crit=18.0, hit=52,
                     aim=40, recoil=14, range=35.0, weight=2.4, gain=2.0, radius=90, volume=26, sight='CAMP_CARBINE',
                     ammo='gunsoftien:bullet_762x25', box='GunsOfTien.762x25_Box', mag='762x25Magazine35_BIZON',
                     mags=['762x25Magazine35_BIZON', '762x25Magazine45_BIZON'], ak_mount=True,
                     rails=('Left', 'Right'), integrated=True, muzzle=False, stock=None),
    'VITYAZ': dict(name='Vityaz Submachine Gun', body='VITYAZ_BODY', min=1.0, max=1.6, crit=20.0, hit=44, aim=42,
                   recoil=15, range=30.0, weight=2.3, gain=2.0, radius=92, volume=26, sight='MP5',
                   ammo='swmg:bullet_9x19', box='MarzGuns.9x19_Box', mag='9x19Magazine30_VITYAZ',
                   mags=['9x19Magazine30_VITYAZ', '9x19Magazine30_VITYAZ_PAIR', '9x19Magazine30_VITYAZ_PAIR_2'],
                   ak_mount=True, rails=('Down', 'Left', 'Right'), muzzle=True,
                   stock=('VITYAZ_STOCK_FOLDED', 'BIZON_STOCK_DEPLOYED')),
}
BIZON_NINE = ['GunsOfTien.SMG9_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT',
              'GunsOfTien.Mk9_Suppressor GunsOfTien.Mk9_Suppressor_GoT',
              'MarzGuns.M&P_Suppressor GunsOfTien.M&P_Suppressor_GoT',
              'MarzGuns.Shh9_Suppressor GunsOfTien.Shh9_Suppressor_GoT',
              'MarzGuns.Pistol_Muzzle_Mount_Device GunsOfTien.SMG9_Muzzle_Mount_Device_GoT']
RAIL_POINT = {'Up': 'rail_up', 'Down': 'rail_down', 'Left': 'rail_left', 'Right': 'rail_right'}


def moved(point, d):
    return {'offset': [round(point['offset'][i] + d[i], 4) for i in range(3)], 'rotate': list(point['rotate'])}


def bizon_points():
    """Every point each gun's model needs, from bizon_points.json plus GoM's AK mount and rail offsets."""
    allpts = load_points('bizon_points.json')
    common = {k: allpts[k] for k in ('magazine', 'bolt_fired', 'world')}
    side = {'rail_left': allpts['handguard_side_left'], 'rail_right': allpts['handguard_side_right']}
    out = {}
    for gun, g in BIZON_GUNS.items():
        p = dict(common)
        p.update(allpts[gun])
        if g['ak_mount']:
            p['rail_up'], p['scope'] = GOM_AK_RAIL_UP, GOM_AK_SCOPE
        else:
            p['scope'] = moved(p['rail_up'], (0.0, 0.0, 0.0023))
        if gun == 'VITYAZ':
            # its lower handguard's sides (build_bizon.py V_LOWER, W_HG): photo L 120, H 130
            for s, x in (('rail_left', 1), ('rail_right', -1)):
                p[s] = {'offset': [round(x * 15.0 * BIZON_K, 4), round((454.4527 - 120.0) * BIZON_K, 4),
                                   round((130.0 - 104.156) * BIZON_K, 4)], 'rotate': [0.0, 0.0, 0.0]}
            p['foregrip'] = moved(p['rail_down'], (0.0, 0.0, -0.0025))
            # the pair's side 2: the second magazine (build_bizon.py build_vityaz_mag: V_MAG_W + 3 mm to the left,
            # its lips 15 mm lower along the 5 degree rake) moved into the well
            a = math.radians(5.0)
            p['magazine_2'] = moved(p['magazine'], (-25.0 * BIZON_K, -15.0 * math.sin(a) * BIZON_K,
                                                    15.0 * math.cos(a) * BIZON_K))
        elif gun != 'BIZON207':
            p.update(side)
        p['light_left'] = moved(p['rail_left'], (0.0062, 0.0, 0.0))
        p['laser_right'] = moved(p['rail_right'], (-0.0073, 0.0, -0.0008))
        out[gun] = p
    return out, allpts['_mag_prop2']


def bizon():
    pts, prop2 = bizon_points()
    # every gun's points as its model script has them, for render_ad_guns.py (generated; do not edit)
    with open(os.path.join(HERE, 'bizon_model_points.json'), 'w') as fh:
        json.dump(pts, fh, indent=2)
        fh.write('\n')
    out = [f"module {M} {{\n"]
    for gun, g in BIZON_GUNS.items():
        out.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTienPost93_BIZON|{g['body']},
        texture  = {TEX}/{gun if gun in ('VITYAZ', 'BIZON207') else 'BIZON'},
        cullFace = None,
""")
        for name in sorted(pts[gun]):
            out.append(attachment(name, pts[gun][name]))
        out.append("    }\n")
    for node in ('BIZON_BOLT', 'BIZON_STOCK_FOLDED', 'BIZON_STOCK_DEPLOYED', 'VITYAZ_STOCK_FOLDED'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_BIZON|{node},
        texture  = {TEX}/BIZON,
        cullFace = None,
    }}
""")
    for mag in BIZON_MAGS:
        node = mag.replace('_PAIR_2', '_PAIR')
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_BIZON_magazines|{node},
        texture  = {TEX}/{node},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{attachment('Bip01_Prop2', prop2[node])}    }}
""")
    out.append("}\n")
    write(f'scripts/{M}/models_bizon.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    items = [f"module {M} {{\n"]
    hidden = []
    for gun, g in BIZON_GUNS.items():
        lines = [f"{w}MarzGuns.Bolt_Lock {M}.BIZON_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {M}.BIZON_BOLT bolt_fired bolt_fired,"]
        if g['stock']:
            folded, deployed = g['stock']
            lines += [f"{w}{M}.{gun}_Integrated_Stock_Folded {M}.{folded} stock stock,",
                      f"{w}{M}.{gun}_Integrated_Stock_Deployed {M}.{deployed} stock stock,"]
            hidden += [(f'{gun}_Integrated_Stock_Folded', 'StockIntegrated', None),
                       (f'{gun}_Integrated_Stock_Deployed', 'StockIntegrated', 0.2)]
        for mag in g['mags']:
            at = ('magazine_box' if mag == '762x25Magazine35_BIZON' else
                  'magazine_2' if mag.endswith('_PAIR_2') else 'magazine')
            lines.append(f"{w}{M}.{mag} {M}.{mag} {at} {at},")
        if g['muzzle']:
            lines += [f"{w}{pair} canon canon," for pair in BIZON_NINE]
        if g['ak_mount']:
            lines.append(f"{w}MarzGuns.AK_Mount MarzGuns.AK_Mount rail_up rail_up,")
        if g.get('integrated'):
            hidden += [(f'{gun}_Integrated_Rail_{s}', f'Rail{s}', None) for s in g['rails']]
        else:
            lines += [f"{w}MarzGuns.Picatinny_Rail_{s} MarzGuns.Picatinny_Rail_{s} {RAIL_POINT[s]} {RAIL_POINT[s]},"
                      for s in g['rails']]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
        if 'Down' in g['rails']:
            lines += [f"{w}MarzGuns.{f} MarzGuns.{f} foregrip foregrip," for f in FOREGRIPS]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
        lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
                  f"laser_right laser_right," for o in LASERS]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
        sight = gom_data.sight(g['sight'])
        items.append(f"""
    item {gun} {{
        MinDamage                    = {g['min']},
        MaxDamage                    = {g['max']},
        CriticalChance               = {g['crit']},
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = {g['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {g['aim']},
        RecoilDelay                  = {g['recoil']},
        MaxRange                     = {g['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {sight[0]},
        MaxSightRange                = {sight[1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 200,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {g['weight']},
        MetalValue                   = 30.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {g['ammo']},
        AmmoBox                      = {g['box']},
        MagazineType                 = {M}.{g['mag']},
        MaxAmmo                      = {BIZON_MAGS[g['mag']][0]},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_{gun},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.{gun},
        AimReleaseSound              = M16AimRelease,
        BreakSound                   = M16Break,
        BringToBearSound             = M16BringToBear,
        ClickSound                   = M16Jam,
        DropSound                    = M16Drop,
        EjectAmmoStartSound          = M16EjectAmmoStart,
        EjectAmmoSound               = M16EjectAmmo,
        EjectAmmoStopSound           = M16EjectAmmoStop,
        EquipSound                   = M16Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M16InsertAmmoStart,
        InsertAmmoSound              = M16InsertAmmo,
        InsertAmmoStopSound          = M16InsertAmmoStop,
        RackSound                    = M16Rack,
        ShellFallSound               = M16CartridgeFall,
        SwingSound                   = M9Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = {g['gain']},
        SoundRadius                  = {g['radius']},
        SoundVolume                  = {g['volume']},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}
""")
    for mag, (rounds, weight, ammo, _) in BIZON_MAGS.items():
        guns = ';'.join(f'{M}.{gun}' for gun, g in BIZON_GUNS.items() if mag in g['mags'])
        node = mag.replace('_PAIR_2', '_PAIR')
        items.append(f"""
    item {mag} {{
        AmmoType         = {ammo},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{node},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {guns},
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {M}.{mag},
        WorldStaticModel = {M}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight in hidden:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_bizon.txt', ''.join(items))
    # GoM repairs its AKs and SMGs with Aiming=3
    write(f'scripts/{M}/fixing_bizon.txt', "module Base {\n" + "".join(f"""    fixing Fix {gun} {{
        Require = {M}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in BIZON_GUNS) + "}\n")
    # the Vityaz pair taped and parted, GoM's MakeJungleMag_MP5 / SeparateJungleMag_MP5 word for word
    write(f'scripts/{M}/recipes_bizon.txt', f"""module {M} {{
    imports {{ Base }}

    craftRecipe GunsOfTienPost93_MakeVityazDualMag {{
        timedAction = Making,
        Time        = 50,
        OnCreate    = MarzGuns_OnCreate.ReturnAmmoList,
        category    = Weaponry,
        Tags        = InHandCraft,
        inputs {{
            item 1 [Base.DuctTape],
            item 2 [{M}.9x19Magazine30_VITYAZ] flags[Prop2],
        }}
        outputs {{
            item 1 {M}.9x19Magazine30_VITYAZ_PAIR,
        }}
    }}

    craftRecipe GunsOfTienPost93_SeparateVityazDualMag {{
        timedAction = Making,
        Time        = 50,
        OnCreate    = MarzGuns_OnCreate.ReturnAmmoList,
        category    = Weaponry,
        Tags        = InHandCraft,
        inputs {{
            item 1 [{M}.9x19Magazine30_VITYAZ_PAIR;{M}.9x19Magazine30_VITYAZ_PAIR_2] flags[Prop2],
        }}
        outputs {{
            item 2 {M}.9x19Magazine30_VITYAZ,
        }}
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, g in BIZON_GUNS.items():
        names[f'{M}.{gun}'] = g['name']
    for mag, (_, _, _, name) in BIZON_MAGS.items():
        names[f'{M}.{mag}'] = name
    for gun, label in (('BIZON201', 'Bizon-2-01'), ('VITYAZ', 'Vityaz')):
        names[f'{M}.{gun}_Integrated_Stock_Folded'] = f'{label} Integrated Stock (Folded)'
        names[f'{M}.{gun}_Integrated_Stock_Deployed'] = f'{label} Integrated Stock (Deployed)'
    for s in BIZON_GUNS['BIZON207']['rails']:
        names[f'{M}.BIZON207_Integrated_Rail_{s}'] = f'Bizon-2-07 Integrated Rail ({s})'
    names.pop(f'{M}.BIZON207_Integrated_Rail_Up', None)      # dropped 2026-11-28: its optics go on the AK mount
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    rec_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Recipes.json')
    recs = json.load(open(rec_path)) if os.path.exists(rec_path) else {}
    recs['GunsOfTienPost93_MakeVityazDualMag'] = 'Make Vityaz Dual Magazine'
    recs['GunsOfTienPost93_SeparateVityazDualMag'] = 'Separate Vityaz Dual Magazine'
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(recs, indent=2, ensure_ascii=False) + '\n')


# A drum for GoM's Mini-14 (2026-12-02, the drum audit; meshes: scripts/build_mini14_drums.py, registries:
# shared/GunsOfTienPost93/Mini14.lua): ProMag's 65-round drum (modern; KCI's 100-round twin drum is a clone
# of the main mod's Beta C-Mag, not made again). Drawn at the gun's `magazine` point with GoM's 30's floor pose
# and hand point (its longer magazines share the short one's). Weight GoM's: its PMAG 60 drum 0.45.
MINI14_PROP2 = {'offset': [0.0259, 0.0852, -0.0075], 'rotate': [-87.6135, 14.7051, -90.4939]}   # GoM's 30's


def mini14_drum():
    name, mag = '223Magazine65_Mini14', M
    o, r = MINI14_PROP2['offset'], MINI14_PROP2['rotate']
    write('scripts/GunsOfTienPost93/models_mini14.txt', f"""module {mag} {{
    model {name} {{
        mesh     = weapons/magazines/GunsOfTienPost93_MINI14_drum|{name},
        texture  = weapons/GunsOfTienPost93/{name},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
}}
""")
    write('scripts/GunsOfTienPost93/items_mini14.txt', f"""module {mag} {{
    item {name} {{
        AmmoType         = swmg:bullet_556x45,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{name},
        ItemType         = base:weaponpart,
        MaxAmmo          = 65,
        MountOn          = MarzGuns.MINI_14;GunsOfTien.AC556,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = 0.45,
        WeightModifier   = 0.45,
        StaticModel      = {mag}.{name},
        WorldStaticModel = {mag}.{name},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{mag}.{name}'] = 'Mini-14 65Rds 5.56x45mm Drum Magazine'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Ruger's BX-25 for the main mod's 10/22s (user, 2026-12-22; 2011, so Post-93; mesh: scripts/build_ruger1022.py, registry:
# shared/GunsOfTienPost93/R1022.lua): 25 rounds, item and hand point written by the main mod's generator.
def bx25():
    import gen_scripts as G
    name = '22LRMagazine25_BX25'
    bounds = json.load(open(G.R1022_POINTS))['_bounds'][name]
    write(f'scripts/{M}/models_ruger1022.txt', f"module {M} {{\n" + G.r1022_mag_model(
        name, f'{M}_R1022_BX25', f'{M}/{name}', bounds) + "}\n")
    write(f'scripts/{M}/items_ruger1022.txt', f"module {M} {{\n" + G.magazine_item(
        name, 'gunsoftien:bullet_22lr', 25, ['GunsOfTien.' + g for g in G.R1022_GUNS], 'riflemagazine', '0.1', M)
        + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.{name}'] = 'BX-25 25Rds .22 LR Magazine'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# TsKIB SOO's VKS / VSSK "Vykhlop" (user, 2026-12-15: "Let's make rsh-12 and VKS or Vykhlop"; model:
# scripts/post93/build_vks.py, coverage docs/vks_coverage.md; registries: shared/GunsOfTienPost93/VKS.lua). The FSB's
# 2002 bullpup bolt-action rifle in 12.7x55mm STs-130 (its own family, gen_post93_ammo.py), registered as our SV-98:
# its 5-round magazine, the rail on the receiver (a hidden integrated part, the parent of GoM's optics), the bipod in
# the handguard (two hidden parts drawn with their own models), GoM's bolt swap. Folding iron sights up with no optic,
# both folded under any (IronSights.lua: the `_FD` body). The suppressor comes off since 2026-12-16 (user: "Detachable,
# may spawn without"; the real can comes off for transport, F1): VKS_Suppressor, its own part at `canon` (no mount
# device: it slides into the handguard's socket), GoM's can rule (x0.9 damage, no flash, its can shot) and the sound
# the integral can had. Stats: the SV-98's with
# - the heavy 59-76 g bullet a little harder: bare 2.0 / 2.4 (the 1.8 / 2.15 it had with the can, / 0.9), crits x4.5
#   as the ASh-12's family,
# - subsonic at 290-295 m/s and 600 m against the SV-98's 1000: range 50 (SV-98 62, ASh-12 40),
# - 6.5 kg with can and scope, 5 kg without either (ru.wikipedia; SV-98 5.8): the gun 5.0, the can 1.0 (a guess:
#   the rest of the 1.5 is the scope's), Aiming Time 75 (SV-98 70), heavier recoil (RecoilDelay 20),
# - the bullpup's 450 mm barrel inside a 1125 mm gun, steady on its bipod: Hit 55 (SV-98 57),
# - sound by sound_model.py (the PS-12's 30 grains as the ASh-12's, its own barrel, no crack): bare 131 / 37 with the
#   ASh-12's shot (JS14Shoot, gain 2.0: the same round's sound), with its can 40 / 11 (-17 dB, the integral can's
#   number; 34 / 9 tried and dropped, user 2026-12-16: "keep the old one ... it's more accurate"), GoM's can shot;
# - reload: GoM's FAMAS reload (bullpup, magazine behind the grip, as the ASh-12 and A-91M), racked after each shot.
VKS = dict(name='VKS Sniper Rifle', mag='127x55Magazine5_VKS', mag_name='VKS 5Rds 12.7x55mm Magazine',
           can='VKS_Suppressor', can_name='VKS Suppressor (VKS)', can_weight=1.0)
VKS_PARTS = [('VKS_Integrated_Rail_Up', 'RailUp', None, 'VKS Integrated Rail (Up)'),
             ('VKS_Integrated_Bipod_Folded', 'BipodIntegrated', None, 'VKS Integrated Bipod (Folded)'),
             ('VKS_Integrated_Bipod_Deployed', 'BipodIntegrated', 0.7, 'VKS Integrated Bipod (Deployed)')]


def vks():
    pts = dict(load_points('vks_points.json')['VKS'])
    # GoM's optics floated 0.6-1.3 x 0.001 over the rail (fit_audit.py, 2026-12-15; on GoM's guns they sit 1-1.5 in):
    # the point 1 lower
    o = pts['scope']['offset']
    pts['scope'] = dict(pts['scope'], offset=[o[0], o[1], round(o[2] - 0.001, 4)])
    prop2 = load_points('vks_points.json')['_mag_prop2'][VKS['mag']]
    out = [f"module {M} {{\n"]
    for model, node in (('VKS', 'VKS_BODY'), ('VKS_FD', 'VKS_BODY_FD')):
        out.append(gun_model(model, 'GunsOfTienPost93_VKS', node, pts, [], texture='VKS'))
    out.append(f"""
    model {VKS['can']} {{
        mesh     = weapons/firearms/GunsOfTienPost93_VKS|VKS_SUPPRESSOR,
        texture  = {TEX}/VKS,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    for node in ('BOLT', 'BIPOD_FOLDED', 'BIPOD_DEPLOYED'):
        out.append(f"""
    model VKS_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_VKS|VKS_{node},
        texture  = {TEX}/VKS,
        cullFace = None,
    }}
""")
    out.append(f"""
    model {VKS['mag']} {{
        mesh     = weapons/magazines/GunsOfTienPost93_VKS_magazines|{VKS['mag']},
        texture  = {TEX}/VKS,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{attachment('Bip01_Prop2', prop2)}    }}
}}
""")
    write(f'scripts/{M}/models_vks.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.VKS_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.VKS_BOLT bolt_fired bolt_fired,",
             f"{w}{M}.VKS_Integrated_Bipod_Folded {M}.VKS_BIPOD_FOLDED integrated_bipod integrated_bipod,",
             f"{w}{M}.VKS_Integrated_Bipod_Deployed {M}.VKS_BIPOD_DEPLOYED integrated_bipod integrated_bipod,",
             f"{w}{M}.{VKS['mag']} {M}.{VKS['mag']} magazine magazine,",
             f"{w}{M}.{VKS['can']} {M}.{VKS['can']} canon canon,"]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in OPTICS]
    items = [f"module {M} {{\n", f"""
    item VKS {{
        MinDamage                    = 2.0,
        MaxDamage                    = 2.4,
        CriticalChance               = 35.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.5,
        HitChance                    = 55,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 75,
        RecoilDelay                  = 20,
        MaxRange                     = 50.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['VKS'][0]},
        MaxSightRange                = {SIGHT['VKS'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 200,
        ConditionMax                 = 10,
        PushBackMod                  = 0.4,
        StopPower                    = 25.0,
        DoorDamage                   = 6,
        Projectilecount              = 1,
        MaxHitCount                  = 2,
        PiercingBullets              = true,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 5.0,
        MetalValue                   = 50.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftienpost93:bullet_127x55sts,
        AmmoBox                      = {M}.127x55STs_Box,
        MagazineType                 = {M}.{VKS['mag']},
        MaxAmmo                      = 5,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        RackAfterShoot               = true,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTienPost93_VKS,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {M}.VKS,
        AimReleaseSound              = MSR788AimRelease,
        BreakSound                   = MSR788Break,
        BringToBearSound             = MSR788BringToBear,
        ClickSound                   = MSR788Jam,
        DropSound                    = MSR788Drop,
        EjectAmmoStartSound          = MSR788EjectAmmoStart,
        EjectAmmoSound               = MSR788EjectAmmo,
        EjectAmmoStopSound           = MSR788EjectAmmoStop,
        EquipSound                   = MSR788Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = MSR788InsertAmmoStart,
        InsertAmmoSound              = MSR788InsertAmmo,
        InsertAmmoStopSound          = MSR788InsertAmmoStop,
        RackSound                    = MSR788Rack,
        ShellFallSound               = MSR788CartridgeFall,
        SwingSound                   = JS14Shoot,
        UnequipSound                 = MSR788UnEquip,
        SoundGain                    = 2.0,
        SoundRadius                  = 131,
        SoundVolume                  = 37,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_hunting_rifle,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
        KnockBackOnNoDeath           = true,
    }}

    item {VKS['mag']} {{
        AmmoType         = gunsoftienpost93:bullet_127x55sts,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{VKS['mag']},
        ItemType         = base:weaponpart,
        MaxAmmo          = 5,
        MountOn          = {M}.VKS,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = 0.2,
        WeightModifier   = 0.2,
        StaticModel      = {M}.{VKS['mag']},
        WorldStaticModel = {M}.{VKS['mag']},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}

    item {VKS['can']} {{{can_durability(VKS['can'])}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_{VKS['can']},
        Weight           = {VKS['can_weight']},
        WeightModifier   = {VKS['can_weight']},
        MountOn          = {M}.VKS,
        PartType         = Canon,
        WorldStaticModel = {M}.{VKS['can']},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
"""]
    for part, ptype, weight, _ in VKS_PARTS:
        wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ""
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write(f'scripts/{M}/items_vks.txt', ''.join(items))
    # GoM repairs its M24 with Aiming=3, as the SV-98
    write(f'scripts/{M}/fixing_vks.txt', f"""module Base {{
    fixing Fix VKS {{
        Require = {M}.VKS,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.VKS'] = VKS['name']
    names[f"{M}.{VKS['mag']}"] = VKS['mag_name']
    names[f"{M}.{VKS['can']}"] = VKS['can_name']
    for part, _, _, label in VKS_PARTS:
        names[f'{M}.{part}'] = label
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# KBP's RSh-12 assault revolver (user, 2026-12-15: "Let's make rsh-12 and VKS"), both real versions (models:
# scripts/post93/build_rsh12.py, coverage docs/rsh12_coverage.md; registries: shared/GunsOfTienPost93/RSh12.lua):
# - RSH12, the early one (2000s, KBP's placard: 357 x 53 x 159 mm, 2.2 kg): long vented shroud, Picatinny top and bottom;
# - RSH12M, the one shown from Army-2018 on ("RSh-12 (2018)": no published designation; serial 130014): short frame,
#   open cylinder window, short rail housing with side rails, a slotted muzzle brake, grooved grip.
# Both fire the ASh-12's short PS-12 family (ru.wikipedia: "под тот же патрон 12,7x55 мм, что и ... АШ-12"; the
# cylinders measure 73-75 mm, too short for the 97 mm STs-130), five in the cylinder from the BOTTOM chamber, swung out
# to the left, double action only. Registered as GoM registers its Rhino (the bottom-chamber revolver): GoM's revolver
# parts (cylinder ready / fired / open, hammer ready / fired), its revolver reload, its speedloader pattern with our
# own 5-round moon clip (the MTs-569 photo shows real ones), the gun in the calibre's family. The rails are hidden
# integrated parts (the Desert Eagle Auto's way): the top one of GoM's pistol sights, its PRL-1 and the red dots, the
# bottom one of the foregrips; GoM's pistol lasers and lights need no parent; the RSH12M's side rails take GoM's rifle
# lights and lasers (the ASh-12's). Stats on GoM's S&W 629 (the .44 Magnum, the same muzzle energy class: about
# 1.5 kJ for the 33 g PS-12 from a short barrel against the .44's 1.6):
# - RSH12: 1.2-1.85, crits x5 (the heavy bullet, the ASh-12's family), Hit 46 (double action only, 2.2 kg),
#   Aiming Time 55 (629: 50), RecoilDelay 22 (629: 17), range 20, 2.2 kg; sound_model.py's formula (the PS-12's
#   30 grains, the ASh-12's 450 mm barrel as reference, 150 mm here, no crack): 182 / 52;
# - RSH12M: the barrel shorter (about 100 mm, a guess from the 307 mm gun) and a muzzle brake: 1.15-1.8, Hit 44,
#   RecoilDelay 19 (the brake), Aiming Time 48 (shorter, 2.0 kg: a guess), range 18, sound 204 / 58.
#   DROPPED (user, 2026-12-15: "let's keep the old rsh12. drop the new one."): only RSH12 is built and generated.
# Sounds: GoM's S&W 629's (MagnumShoot...).
RSH12_GUNS = {
    'RSH12': dict(name='RSh-12 Revolver', tex='RSh12', min=1.2, max=1.85, hit=46, aim=55, recoil=22, range=20.0,
                  weight=2.2, radius=182, volume=52,
                  rails=[('RSH12_Integrated_Rail_Up', 'RailUp', 'RSh-12 Integrated Rail (Up)'),
                         ('RSH12_Integrated_Rail_Down', 'RailDown', 'RSh-12 Integrated Rail (Down)')]),
}
RSH12_CLIP = '127x55MoonClip5_RSH12'
# KBP's placard (2014) lists a stock, a foregrip and a "tactical suppressor" for the early gun; none was ever
# photographed (user, 2026-12-16: "let's add it then. add the suppressor as well", then picked):
# - the stock is the MTs-569 carbine's real skeleton stock (the same frame family) in the grip's base, sized to the
#   placard's 679 mm (build_rsh12.py `--only stock`, its own FBX and texture), fixed; GoM's commonest shoulder stock
#   numbers (its AKS-74U / AS VAL / G36C deployed: Hit +8, Aiming Time -4), 0.6 kg (a guess: an aluminium skeleton);
# - the cans are the ASh-12's two (KBP's gun of the same round; the placard's 830 - 679 = 151 mm past the muzzle fits
#   the compact one: my reading), on its 12.7x55mm mount, at `canon` 4 mm ahead of the crown (build_rsh12.py); on it
#   a little louder than on the ASh-12, 38 / 10 and 28 / 8 (ASH12.lua; user: "a little bit louder"); no brake.
RSH12_MUZZLE = ('ASH12_Muzzle_Mount_Device', 'ASH12_Suppressor', 'ASH12_Suppressor_Long')
RSH12_STOCK = 'RSH12_Stock'
# GoM's pistol parts (its pistol sights, PRL-1, pistol lasers and lights) are modelled for its upside-down pistols and
# hang on points with no turn (its S&W 629's `scope` / `scope_large` / `rail_up`: rotate 0); the rifle parts (red dots,
# foregrips) need the half turn our points carry (-180 0 -180). With the turn the pistol parts stood upside down in
# the frame (fit_audit.py, 2026-12-15: 4-9 x 0.001 deeper in than on GoM's guns). So they get points of their own with
# no turn: `scope_pistol` and `scope_large` RSH12_SIGHT_OVER over the top rail's face (`rail_up`; -Z is up: the guns
# are modelled upside down), `underbarrel` RSH12_UNDER under the bottom rail's (`rail_down`), each set so the parts'
# feet sit 1-5 x 0.001 into the rail (GoM's own guns: 1-2; the parts differ in their feet); red dots keep `scope`.
RSH12_SIGHT_OVER = 0.0055
RSH12_UNDER = 0.0055
RSH12_RED_DOTS = ['EXPS1_Sight', 'EXPS3_Sight', 'Aimpoint_Sight', 'OKP3_Sight', 'ReflexS2_Sight', 'JS14_Sight',
                  'Kobra_Sight']                                   # IronSights.lua's RED_DOTS


def rsh12():
    allpts = load_points('rsh12_points.json')
    out = [f"module {M} {{\n"]
    for gun, g in RSH12_GUNS.items():
        pts = dict(allpts[gun])
        top, bottom = pts['rail_up']['offset'][2], pts['rail_down']['offset'][2]
        for name, src, z in (('scope_pistol', 'scope', top + RSH12_SIGHT_OVER),
                             ('scope_large', 'scope_large', top + RSH12_SIGHT_OVER),
                             ('underbarrel', 'underbarrel', bottom + RSH12_UNDER)):
            o = pts[src]['offset']
            pts[name] = dict(offset=[o[0], o[1], round(z, 4)], rotate=[0.0, 0.0, 0.0])
        out.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{g['tex']}|{gun}_BODY,
        texture  = {TEX}/{g['tex']},
        cullFace = None,
""")
        out += [attachment(name, pt) for name, pt in pts.items()]
        out.append("    }\n")
        for node in ('CYLINDER_READY', 'CYLINDER_FIRED', 'CYLINDER_OPEN', 'HAMMER_READY', 'HAMMER_FIRED'):
            out.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{g['tex']}|{gun}_{node},
        texture  = {TEX}/{g['tex']},
        cullFace = None,
    }}
""")
    # the stock is drawn about the gun's `stock` point (the arm where it leaves the grip), upside down as the gun; lying
    # on the floor it is centred on its length and laid on its side as the gun's own `world` lays the gun
    out.append(f"""
    model {RSH12_STOCK} {{
        mesh     = weapons/parts/GunsOfTienPost93_RSh12_stock|RSH12_STOCK,
        texture  = {TEX}/RSh12_Stock,
        cullFace = None,
        attachment world {{ offset = -0.0120 0.0920 0.0000, rotate = 0.0000 0.0000 0.0000, }}
    }}
""")
    out.append(f"""
    model {RSH12_CLIP} {{
        mesh     = weapons/magazines/GunsOfTienPost93_RSh12_clip|{RSH12_CLIP},
        texture  = {TEX}/{RSH12_CLIP},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
}}
""")
    write(f'scripts/{M}/models_rsh12.txt', ''.join(out))

    w = "        ModelWeaponPart             = "
    items = [f"module {M} {{\n"]
    for gun, g in RSH12_GUNS.items():
        lines = [f"{w}MarzGuns.Hammer_Close {M}.{gun}_HAMMER_READY hammer hammer,",
                 f"{w}MarzGuns.Hammer_Open {M}.{gun}_HAMMER_FIRED hammer hammer,",
                 f"{w}MarzGuns.Cylinder_Close {M}.{gun}_CYLINDER_READY cylinder cylinder,",
                 f"{w}MarzGuns.Cylinder_Open {M}.{gun}_CYLINDER_FIRED cylinder cylinder,",
                 f"{w}MarzGuns.Cylinder_Reload {M}.{gun}_CYLINDER_OPEN cylinder cylinder,"]
        lines += [f"{w}MarzGuns.{s} MarzGuns.{s} scope_pistol scope_pistol," for s in PISTOL_SIGHTS]
        lines += [f"{w}MarzGuns.{s} MarzGuns.{s} scope scope," for s in RSH12_RED_DOTS]
        lines.append(f"{w}MarzGuns.PRL1_Scope MarzGuns.PRL1_Scope scope_large scope_large,")
        lines += pistol_laser_lines()
        lines += [f"{w}MarzGuns.{s} MarzGuns.{s} underbarrel underbarrel," for s in PISTOL_POINTERS]
        lines += [f"{w}MarzGuns.{f} MarzGuns.{f} foregrip foregrip," for f in FOREGRIPS]
        lines += [f"{w}{M}.{part} {M}.{part} canon canon," for part in RSH12_MUZZLE]
        if 'stock' in allpts[gun]:
            lines.append(f"{w}{M}.{RSH12_STOCK} {M}.{RSH12_STOCK} stock stock,")
        if 'rail_left' in allpts[gun]:
            lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in LASERS]
            lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
                      f"laser_right laser_right," for o in LASERS]
            lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in LIGHTS]
        items.append(f"""
    item {gun} {{
        MinDamage                   = {g['min']},
        MaxDamage                   = {g['max']},
        CriticalChance              = 20.0,
        AimingPerkCritModifier      = 6,
        CritDmgMultiplier           = 5.0,
        HitChance                   = {g['hit']},
        AimingPerkHitChanceModifier = 4,
        Aimingtime                  = {g['aim']},
        RecoilDelay                 = {g['recoil']},
        MaxRange                    = {g['range']},
        AimingPerkRangeModifier     = 0,
        MinSightRange               = {SIGHT['RSH12'][0]},
        MaxSightRange               = {SIGHT['RSH12'][1]},
        MinRange                    = 0.61,
        MinAngle                    = 0.95,
        AimingPerkMinAngleModifier  = 0.05,
        JamGunChance                = 0,
        ConditionLowerChanceOneIn   = 200,
        ConditionMax                = 10,
        PushBackMod                 = 0.35,
        StopPower                   = 14.0,
        DoorDamage                  = 5,
        Projectilecount             = 1,
        MaxHitcount                 = 2,
        PiercingBullets             = true,
        DisplayCategory             = Weapon,
        ItemType                    = base:weapon,
        SubCategory                 = Firearm,
        AttachmentType              = Holster,
        Tags                        = base:hasmetal;base:firearm,
        Weight                      = {g['weight']},
        MetalValue                  = 35.0,
        FireMode                    = Single,
        FireModePossibilities       = Single,
        IsAimedFirearm              = true,
        Ranged                      = true,
        AmmoType                    = gunsoftienpost93:bullet_127x55,
        AmmoBox                     = {M}.127x55_Box,
        ClipSize                    = 5,
        MaxAmmo                     = 5,
        Reloadtime                  = 30,
        WeaponReloadType            = revolver,
        HaveChamber                 = false,
        ManuallyRemoveSpentRounds   = true,
        UseEndurance                = false,
        MinimumSwingtime            = 0.5,
        Swingtime                   = 0.5,
        SwingAmountBeforeImpact     = 0.0,
        Icon                        = GunsOfTienPost93_{gun},
        RunAnim                     = Run_Weapon2,
        SwingAnim                   = Handgun,
        WeaponSprite                = {M}.{gun},
        AimReleaseSound             = MagnumAimRelease,
        BreakSound                  = MagnumBreak,
        BringToBearSound            = MagnumBringToBear,
        ClickSound                  = MagnumJam,
        DropSound                   = MagnumDrop,
        EjectAmmoStartSound         = MagnumEjectAmmoStart,
        EjectAmmoSound              = MagnumEjectAmmo,
        EjectAmmoStopSound          = MagnumEjectAmmoStop,
        EquipSound                  = MagnumEquip,
        HitSound                    = BulletImpact,
        ImpactSound                 = null,
        InsertAmmoStartSound        = MagnumInsertAmmoStart,
        InsertAmmoSound             = MagnumInsertAmmo,
        InsertAmmoStopSound         = MagnumInsertAmmoStop,
        ShellFallSound              = MagnumCartridgeFall,
        SwingSound                  = MagnumShoot,
        UnequipSound                = MagnumUnEquip,
        SoundGain                   = 1.5,
        SoundRadius                 = {g['radius']},
        SoundVolume                 = {g['volume']},
        NPCSoundBoost               = 1.5,
        MuzzleFlashModelKey         = muzzle_flash_revolver,
        SplatBloodOnNoDeath         = true,
        SplatNumber                 = 3,
        SplatSize                   = 3,
        KnockBackOnNoDeath          = true,
        OnCreate                    = MarzGuns_OnCreate.AttachParts,
{chr(10).join(lines)}
    }}
""")
        for part, ptype, _ in g['rails']:
            items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append(f"""
    item {RSH12_STOCK} {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTienPost93_{RSH12_STOCK},
        Weight           = 0.6,
        WeightModifier   = 0.6,
        MountOn          = {';'.join(M + '.' + g for g in RSH12_GUNS)},
        PartType         = Stock,
        WorldStaticModel = {M}.{RSH12_STOCK},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
    items.append(f"""
    item {RSH12_CLIP} {{
        AmmoType         = gunsoftienpost93:bullet_127x55,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{RSH12_CLIP},
        ItemType         = base:weaponpart,
        MaxAmmo          = 5,
        MountOn          = {';'.join(M + '.' + g for g in RSH12_GUNS)},
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = 0.03,
        WeightModifier   = 0.03,
        StaticModel      = {M}.{RSH12_CLIP},
        WorldStaticModel = {M}.{RSH12_CLIP},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
}}
""")
    write(f'scripts/{M}/items_rsh12.txt', ''.join(items))
    # GoM repairs its revolvers with Aiming=3 (its RHINO's fixing)
    write(f'scripts/{M}/fixing_rsh12.txt', "module Base {\n" + ''.join(f"""    fixing Fix {gun} {{
        Require = {M}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in RSH12_GUNS) + "}\n")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for gun, g in RSH12_GUNS.items():
        names[f'{M}.{gun}'] = g['name']
        for part, _, label in g['rails']:
            names[f'{M}.{part}'] = label
    names[f'{M}.{RSH12_CLIP}'] = '5Rds 12.7x55mm Moon Clip'          # GoM's "6Rds .38 Special/.357 Magnum Speedloader"
    names[f'{M}.{RSH12_STOCK}'] = 'RSh-12 Skeleton Stock'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Desert Eagle Auto Prototype (user, 2026-12-13: "Let's add an extra then. Dessert Eagle Auto Prototype."; model:
# scripts/post93/build_deagle_auto.py; registries: shared/GunsOfTienPost93/DeagleAuto.lua). Invented: the real gun was only
# ever semi-automatic. GoM's DEAGLE item copied at every run (its round, damage, range, magazines, sounds), with
# - Auto / Single by its selector, starting on Single;
# - a barrel 2 in longer (8 in): Max Damage 2.0 -> 2.1, Hit Chance 35 -> 36, range 20 -> 22, and with the selector's
#   works heavier (2.0 -> 2.2) and slower to aim (40 -> 44);
# - a prototype's reliability: jams twice as often (1 -> 2) and wears a quarter faster (1 in 200 -> 150 shots);
# - sound_model.py's .50 AE from 8 in, 170 / 49 (GoM's 6 in gun 185 / 53);
# - today's Mark XIX's two built-in rails (the user's photo, the same day), hidden parts that cannot come off: the top one
#   takes GoM's pistol sights and PRL-1 without its Heavy Pistol Rail, and its red dots (at `scope_rail`, turned for a
#   gun held like a pistol); the bottom one GoM's pistol lasers and lights, or a foregrip.
DEAGLE_AUTO_NAME = 'Desert Eagle Auto Prototype Pistol'     # as "UCP Prototype Pistol"
DEAGLE_DRUM = '50Magazine30_DEAGLE'                        # build_deagle_drum.py: an invented drum for both Desert Eagles
DEAGLE_AUTO_RAILS = [('DEAGLEAUTO_Integrated_Rail_Up', 'RailUp'), ('DEAGLEAUTO_Integrated_Rail_Down', 'RailDown')]
DEAGLE_AUTO_OPTICS = ['EXPS1_Sight', 'EXPS3_Sight', 'Aimpoint_Sight', 'OKP3_Sight', 'ReflexS2_Sight', 'JS14_Sight',
                      'Kobra_Sight']                       # IronSights.lua's RED_DOTS


def deagle_auto():
    import re
    pts = load_points('deagle_auto_points.json')
    rel = 'scripts/MarzWeapons/items/weapons/pistols.txt'
    path = next(os.path.join(r, rel) for r in gom_data.GOM if os.path.isfile(os.path.join(r, rel)))
    gom = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    a = gom.index('    item DEAGLE {')
    item = gom[a:gom.index('\n    }\n', a) + 7].replace('    item DEAGLE {', '    item DEAGLEAUTO {')
    rep = {'Weight': '2.2', 'Aimingtime': '44', 'MaxDamage': '2.1', 'HitChance': '36', 'MaxRange': '22.0', 'JamGunChance': '2', 'ConditionLowerChanceOneIn': '150',
           'FireModePossibilities': 'Auto/Single', 'Tags': 'base:hasmetal;base:firearm',
           'Icon': 'GunsOfTienPost93_DEAGLEAUTO', 'WeaponSprite': f'{M}.DEAGLEAUTO',
           'SoundRadius': '170', 'SoundVolume': '49',
           'MinSightRange': str(SIGHT['DEAGLEAUTO'][0]), 'MaxSightRange': str(SIGHT['DEAGLEAUTO'][1])}
    for k, v in rep.items():
        item, n = re.subn(r'(\n        %s\s*=\s*)[^,\n]+,' % re.escape(k), r'\g<1>%s,' % v, item)
        assert n == 1, k
    assert item.count('MarzGuns.DEAGLE_SLIDE') == 2
    item = item.replace('MarzGuns.DEAGLE_SLIDE', f'{M}.DEAGLEAUTO_SLIDE')
    item = item.replace('        FireModePossibilities ', '        CyclicRateMultiplier        = 1.0,\n        FireModePossibilities ', 1)
    w = "        ModelWeaponPart             = "
    rail = f"{w}MarzGuns.Heavy_Pistol_Rail MarzGuns.Heavy_Pistol_Rail rail_up rail_up,\n"
    assert item.count(rail) == 1
    item = item.replace(rail, '')
    lines = [l for l in pistol_laser_lines() if 'LaserBeam_' in l]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope_rail scope_rail," for o in DEAGLE_AUTO_OPTICS]
    lines.append(f"{w}{M}.{DEAGLE_DRUM} {M}.{DEAGLE_DRUM} magazine magazine,")
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    item = item.replace('        KnockBackOnNoDeath', '\n'.join(lines) + '\n        KnockBackOnNoDeath', 1)
    for part, ptype in DEAGLE_AUTO_RAILS:
        item += f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
"""
    item += f"""
    item {DEAGLE_DRUM} {{
        AmmoType         = swmg:bullet_50,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{DEAGLE_DRUM},
        ItemType         = base:weaponpart,
        MaxAmmo          = 30,
        MountOn          = MarzGuns.DEAGLE;{M}.DEAGLEAUTO,
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = 0.3,
        WeightModifier   = 0.3,
        StaticModel      = {M}.{DEAGLE_DRUM},
        WorldStaticModel = {M}.{DEAGLE_DRUM},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""
    write(f'scripts/{M}/items_deagle_auto.txt', f"module {M} {{\n\n{item}}}\n")
    out = [f"""module {M} {{

    model DEAGLEAUTO {{
        mesh     = weapons/firearms/GunsOfTienPost93_DEAGLEAUTO|DEAGLEAUTO_BODY,
        texture  = {TEX}/DEAGLEAUTO,
        cullFace = None,
"""]
    out += [attachment(name, pt) for name, pt in pts.items()]
    out.append(f"""    }}

    model DEAGLEAUTO_SLIDE {{
        mesh     = weapons/firearms/GunsOfTienPost93_DEAGLEAUTO|DEAGLEAUTO_SLIDE,
        texture  = {TEX}/DEAGLEAUTO,
        cullFace = None,
    }}

    model {DEAGLE_DRUM} {{
        mesh     = weapons/magazines/GunsOfTienPost93_DEAGLE_drum|{DEAGLE_DRUM},
        texture  = {TEX}/{DEAGLE_DRUM},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = -0.0107 0.0022 -0.0624, rotate = 7.4929 -4.9199 -40.7737, }}
    }}
}}
""")
    write(f'scripts/{M}/models_deagle_auto.txt', ''.join(out))
    write(f'scripts/{M}/fixing_deagle_auto.txt', f"""module Base {{
    fixing Fix DEAGLEAUTO {{
        Require = {M}.DEAGLEAUTO,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{M}.DEAGLEAUTO'] = DEAGLE_AUTO_NAME
    names[f'{M}.{DEAGLE_DRUM}'] = '.50 AE 30Rds Drum Magazine'           # GoM's ".50 AE 8Rds Magazine"
    for part, ptype in DEAGLE_AUTO_RAILS:
        names[f'{M}.{part}'] = 'Desert Eagle Auto Integrated Rail (%s)' % ptype[4:]
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    mp7 = load_points('mp7_points.json')
    mp7a2 = load_points('mp7a2_points.json')
    p90 = load_points('p90_points.json')
    fiveseven = load_points('fiveseven_points.json')
    ucp = load_points('ucp_points.json')
    scarl = load_points('scarl_points.json')
    scarh = load_points('scarh_points.json')
    ump = load_points('ump_points.json')
    models(mp7, mp7a2, p90, fiveseven, ucp, scarl, scarh, ump)
    fiveseven_item()                      # before items(): ucp_item() copies its block
    items(mp7, p90)
    augs()
    vectors()
    ps90()
    mdrs()
    mk11()
    hk416()
    hk416qr22()
    hk417()
    grozas()
    sv98()
    sv99()
    a91()
    a91m()
    an94()
    ash12()
    mk14()
    saiga12()
    m7()
    m250()
    vks()
    rsh12()
    deagle_auto()
    kedr()
    bizon()
    muzzle_devices()
    mini14_drum()
    bx25()
    import gen_f2000_m17      # the F2000 family and the M17 / M18 (2026-12-19)
    gen_f2000_m17.run(sys.modules[__name__])
    import gen_ar57           # the AR-57 family (2026-12-20)
    gen_ar57.run(sys.modules[__name__])
    import gen_p50_mk57       # the KelTec P50, the Banshee Mk57s, the Five-seveN drum (2026-12-20)
    gen_p50_mk57.run(sys.modules[__name__])
    translations()
    print('written under', os.path.normpath(ROOT))
