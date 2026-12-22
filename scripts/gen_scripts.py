"""Writes the item, model and recipe scripts and the item / recipe translations of GoM Extension: Guns of Tien.

Run from anywhere: python3 scripts/gen_scripts.py. The round table below is the one source of truth; registries.lua
and the Lua profiles use the same full types.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import muzzle_devices as MD  # noqa: E402
import gom_data  # noqa: E402

GOM_STANAGS = gom_data.stanags()

# Sight windows: GoM's November 2026 update gave each class of gun its own optimal range (gom_data.py). Each of our guns
# takes the window of its closest GoM gun, read from GoM's script at every run.
GOM_EQUIVALENT = {
    'UZI': 'MP5', 'MINIUZI': 'MAC10', 'MICROUZI': 'MAC10', 'TMP': 'MAC10', 'P90': 'MP5',  # SMGs 3-11, short 2-10
    'SKORPION': 'MAC10',
    'PPSH41': 'THOMPSON',
    'AUG': 'FAMAS',                                                                    # assault rifle 7-17
    'M249': 'M60', 'RPD': 'M60', 'RPK': 'M60',                                         # LMGs 9-20
    'SR25': 'SVD', 'SVU': 'SVD',                                                       # marksman rifles 11-23
    'GLOCK21': 'M1911', 'PPK': 'GLOCK17', 'TT33': 'M1911', 'MAKAROV': 'GLOCK17',       # pistols 2-8
    'M3': 'THOMPSON', 'COLT635': 'MP5',                                                # 2026-12-02
    'AC556': 'MINI_14',
    'GALIL_ARM': 'FNC', 'GALIL_SAR': 'XM177',                                           # 2026-12-02
    'PKM': 'M60',
    'KIPARIS': 'MAC10',
    'SA26': 'THOMPSON', 'SA24': 'THOMPSON', 'PM63': 'MAC10', 'APS': 'M1911',             # 2026-12-08
    'SP101_2': 'DETECTIVE_38', 'SP101_3': 'RHINO', 'SP101_22': 'RHINO', 'R1022': 'CAMP_CARBINE',   # 2026-12-22
}
SIGHT = {gun: gom_data.sight(gom) for gun, gom in GOM_EQUIVALENT.items()}

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Contents', 'mods', 'GoMExtensionGunsOfTien',
                    '42', 'media')
MODULE = 'GunsOfTien'

# Per calibre: round weight, rounds per box, GoM round mesh (in Rounds.fbx), mesh scale, box mesh, box scale, box
# weight / carton weight / crate weight (GoM's base box of that calibre), carton icon + model.
CALIBRES = {
    '762x39': dict(weight='0.012', per_box=20, mesh='762x39_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                   box_scale='0.6', box_w='0.216', carton_w='2.074', crate_w='6.637', military=True, name='7.62x39mm'),
    '9x19': dict(weight='0.009', per_box=50, mesh='9x19_Round', scale='0.015', box_mesh='WorldItems/HandGunAmmoBox',
                 box_scale='0.4', box_w='0.405', carton_w='3.888', crate_w='12.442', military=False, name='9x19mm'),
    '45': dict(weight='0.0145', per_box=50, mesh='45_Round', scale='0.015', box_mesh='WorldItems/HandGunAmmoBox',
               box_scale='0.4', box_w='0.653', carton_w='6.269', crate_w='20.061', military=False, name='.45 ACP'),
    '9x39': dict(weight='0.0115', per_box=20, mesh='9x39_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                 box_scale='0.6', box_w='0.207', carton_w='1.987', crate_w='6.358', military=True, name='9x39mm'),
    '3006': dict(weight='0.019', per_box=20, mesh='3006_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                 box_scale='0.6', box_w='0.342', carton_w='3.283', crate_w='10.506', military=True,
                 name='.30-06 Springfield'),
    '308': dict(weight='0.0175', per_box=20, mesh='762x51_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                box_scale='0.6', box_w='0.315', carton_w='3.024', crate_w='9.677', military=True,
                name='.308 Winchester'),
    '3030': dict(weight='0.015', per_box=20, mesh='3030_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                 box_scale='0.6', box_w='0.27', carton_w='2.592', crate_w='8.294', military=True, name='.30-30'),
    '12Gauge': dict(weight='0.031', per_box=25, mesh='12Gauge_Shell', scale='0.012',
                    box_mesh='WorldItems/BoxOfShotGunShells', box_scale='0.6', box_w='0.698', carton_w='6.701',
                    crate_w='21.443', military=True, name='12 Gauge', shell=True),
    # Special rounds audit (2026-11-25): GoM's calibres that had no load of ours; weights from GoM's boxes (round =
    # box / (per box x 0.9), its packing rule)
    '762x51': dict(weight='0.0165', per_box=20, mesh='762x51_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                   box_scale='0.6', box_w='0.297', carton_w='2.851', crate_w='9.123', military=True, name='7.62x51mm'),
    '545x39': dict(weight='0.007', per_box=20, mesh='545x39_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                   box_scale='0.6', box_w='0.126', carton_w='1.21', crate_w='3.872', military=True, name='5.45x39mm'),
    '762x54': dict(weight='0.016', per_box=20, mesh='762x54_Round', scale='0.015', box_mesh='WorldItems/RifleAmmoBox',
                   box_scale='0.6', box_w='0.288', carton_w='2.765', crate_w='8.848', military=True,
                   name='7.62x54mm'),
    '38': dict(weight='0.01', per_box=50, mesh='38_Round', scale='0.015', box_mesh='WorldItems/HandGunAmmoBox',
               box_scale='0.4', box_w='0.45', carton_w='4.32', crate_w='13.824', military=False, name='.38 Special'),
    '357': dict(weight='0.0115', per_box=50, mesh='357_Round', scale='0.015', box_mesh='WorldItems/HandGunAmmoBox',
                box_scale='0.4', box_w='0.518', carton_w='4.973', crate_w='15.914', military=False,
                name='.357 Magnum'),
    '44': dict(weight='0.016', per_box=25, mesh='44_Round', scale='0.015', box_mesh='WorldItems/HandGunAmmoBox',
               box_scale='0.4', box_w='0.36', carton_w='3.456', crate_w='11.059', military=False, name='.44 Magnum'),
}

# Rounds: (calibre, variant item suffix, art suffix, English variant name)
ROUNDS = [
    ('762x39', 'US', 'US', 'US'),
    ('762x39', 'SP', 'SP', 'Soft Point'),
    ('762x39', 'SteelCore', 'SteelCore', 'Steel Core'),
    ('9x19', 'Subsonic', 'SS', '147gr'),
    ('9x19', 'HollowPoint', 'HP', 'Hollow Point'),
    ('9x19', 'PPP', 'PPP', '[+P+]'),
    ('45', 'HollowPoint', 'HP', 'Hollow Point'),
    ('45', 'P', 'P', '[+P]'),
    ('9x39', 'SP6', 'SP6', 'SP-6'),
    ('3006', 'SP', 'SP', 'Soft Point'),
    ('308', 'SP', 'SP', 'Soft Point'),
    ('12Gauge', 'Birdshot', 'Birdshot', 'Birdshot'),
    # Special rounds audit (2026-11-25; TODO.md "Special rounds audit"), each checked to exist before 1993
    ('762x51', 'M61', 'M61', 'M61'),
    ('3006', 'M2', 'M2', 'M2'),
    ('545x39', '7U1', '7U1', '7U1'),
    ('545x39', '7N10', '7N10', '7N10'),
    ('38', 'P', 'P', '[+P]'),
    ('38', 'HollowPoint', 'HP', 'Hollow Point'),
    ('357', 'HollowPoint', 'HP', 'Hollow Point'),
    ('44', 'Special', 'Special', 'Special'),
    ('44', 'HollowPoint', 'HP', 'Hollow Point'),
    ('12Gauge', 'Flechette', 'Flechette', 'Flechette'),
    ('762x54', 'B32', 'B32', 'B-32'),
]

# GoM's naming: '<calibre> <name> Round / Box', 'Carton of <calibre> <name> Boxes', +P in square brackets; a real
# load name gets its use after it in parentheses, as GoM writes 'MKI Suppressor (5.56mm Rifles)'.
USAGE = {('762x39', 'US'): 'Subsonic', ('762x39', 'SteelCore'): 'Armor Piercing', ('9x19', 'Subsonic'): 'Subsonic',
         ('9x39', 'SP6'): 'Armor Piercing', ('762x51', 'M61'): 'Armor Piercing', ('3006', 'M2'): 'Armor Piercing',
         ('545x39', '7U1'): 'Subsonic', ('762x54', 'B32'): 'Incendiary'}
# A round that is a cartridge of its own in another's guns: its whole name instead of '<calibre> <name>'.
FULL_NAME = {('44', 'Special'): '.44 Special'}


# The ids registered in media/registries.lua (gunsoftien:<id>).
AMMO_IDS = {
    ('762x39', 'US'): 'bullet_762x39_us', ('762x39', 'SP'): 'bullet_762x39_sp',
    ('762x39', 'SteelCore'): 'bullet_762x39_steel_core', ('9x19', 'Subsonic'): 'bullet_9x19_subsonic',
    ('9x19', 'HollowPoint'): 'bullet_9x19_hollow_point', ('9x19', 'PPP'): 'bullet_9x19_ppp',
    ('45', 'HollowPoint'): 'bullet_45_hollow_point', ('45', 'P'): 'bullet_45_p', ('9x39', 'SP6'): 'bullet_9x39_sp6',
    ('3006', 'SP'): 'bullet_3006_sp', ('308', 'SP'): 'bullet_308_sp',
    ('12Gauge', 'Birdshot'): 'shell_12g_birdshot',
    ('762x51', 'M61'): 'bullet_762x51_m61', ('3006', 'M2'): 'bullet_3006_m2', ('545x39', '7U1'): 'bullet_545x39_7u1',
    ('545x39', '7N10'): 'bullet_545x39_7n10', ('38', 'P'): 'bullet_38_p', ('38', 'HollowPoint'): 'bullet_38_hollow_point',
    ('357', 'HollowPoint'): 'bullet_357_hollow_point', ('44', 'Special'): 'bullet_44_special',
    ('44', 'HollowPoint'): 'bullet_44_hollow_point', ('12Gauge', 'Flechette'): 'shell_12g_flechette',
    ('762x54', 'B32'): 'bullet_762x54_b32',
}


def round_item(cal, var):
    return f"{cal}_Shell_{var}" if CALIBRES[cal].get('shell') else f"{cal}_Bullet_{var}"


def round_art(cal, art):
    return f"{cal}_Shell_{art}" if CALIBRES[cal].get('shell') else f"{cal}_Round_{art}"


def box_art(cal, art):
    return f"{cal}_Box_{art}"


def write(path, text):
    # every gun's muzzle part lines and our `canon` points come from the table (muzzle_devices.py patch_*)
    if os.path.basename(path).startswith('items_'):
        text = MD.patch_items(text, MODULE)
    elif os.path.basename(path).startswith('models_'):
        text = MD.patch_models(text, MODULE)
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w') as f:
        f.write(text)


def items():
    out = [f"module {MODULE} {{\n    imports {{ Base }}\n"]
    for cal, var, art, _ in ROUNDS:
        c = CALIBRES[cal]
        shell = c.get('shell')
        tags = 'base:ammo;base:shotgunshell' if shell else 'base:ammo'
        out.append(f"""
    item {round_item(cal, var)} {{
        DisplayCategory  = Ammo,
        ItemType         = base:normal,
        Weight           = {c['weight']},
        Icon             = {round_art(cal, art)},
        count            = {6 if shell else 5},
        MetalValue       = 1.0,
        WorldStaticModel = {MODULE}.{round_art(cal, art)},
        Tags             = {tags},
        AmmoType         = gunsoftien:{AMMO_IDS[(cal, var)]},
    }}
""")
    for cal, var, art, _ in ROUNDS:
        c = CALIBRES[cal]
        per = c['per_box']
        sounds = ('BoxOfShellsPlaceAll', 'BoxOfShellsPlaceOne') if c.get('shell') else \
            ('BoxOfRoundsPlaceAll', 'BoxOfRoundsPlaceOne')
        gift = '        AlwaysWelcomeGift  = true,\n' if per == 20 else ''
        metal = {20: '40.0', 25: '24.0', 50: '30.0'}[per]
        out.append(f"""
    item {cal}_Box_{var} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {c['box_w']},
        Icon               = {box_art(cal, art)},
{gift}        MetalValue         = {metal},
        PlaceMultipleSound = {sounds[0]},
        PlaceOneSound      = {sounds[1]},
        StaticModel        = {MODULE}.{box_art(cal, art)},
        WorldStaticModel   = {MODULE}.{box_art(cal, art)},
        DoubleClickRecipe  = GunsOfTien_OpenBoxOf{per}Bullets,
        Tags               = base:hasmetal;base:ignorezombiedensity;base:ammo;gunsoftien:ammobox{per};gunsoftien:ammobox,
    }}
""")
        parcel_icon, parcel_model = ('Parcel_Medium_Military', 'Parcel_Military_Medium') if c['military'] else \
            ('Parcel_Medium_Ammo', 'Parcel_Ammo_Medium')
        out.append(f"""
    item {cal}_Carton_{var} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {c['carton_w']},
        Icon               = {parcel_icon},
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = {parcel_model},
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocarton,
        DoubleClickRecipe  = GunsOfTien_OpenCartonOfBoxesOfAmmo,
    }}

    item {cal}_Crate_{var} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {c['crate_w']},
        Icon               = Ammo_Crate,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = MarzGuns.Ammo_Crate,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocrate,
        DoubleClickRecipe  = GunsOfTien_OpenCrateOfBoxesOfAmmo,
    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTien/items_ammo.txt', ''.join(out))


def models():
    out = [f"module {MODULE} {{\n"]
    for cal, var, art, _ in ROUNDS:
        c = CALIBRES[cal]
        out.append(f"""
    model {round_art(cal, art)} {{
        mesh    = Worlditems/Ammunition/Rounds|{c['mesh']},
        texture = worlditems/GunsOfTien/Rounds/{round_art(cal, art)},
        scale   = {c['scale']},
    }}

    model {box_art(cal, art)} {{
        mesh    = {c['box_mesh']},
        texture = worlditems/GunsOfTien/Boxes/{box_art(cal, art)},
        scale   = {c['box_scale']},
    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTien/models_ammo.txt', ''.join(out))


def recipes():
    def mapper(pairs):
        width = max(len(a) for a, _ in pairs)
        return ''.join(f"            {a.ljust(width)} = {b},\n" for a, b in pairs)

    out = ["module Base {\n"]
    for per, action in ((20, 'OpenAmmoBox'), (25, 'OpenShellsBox'), (50, 'OpenAmmoBox')):
        rows = [(cal, var) for cal, var, _, _ in ROUNDS if CALIBRES[cal]['per_box'] == per]
        if not rows:
            continue
        opened = [(f"{MODULE}.{round_item(c, v)}", f"{MODULE}.{c}_Box_{v}") for c, v in rows]
        packed = [(f"{MODULE}.{c}_Box_{v}", f"{MODULE}.{round_item(c, v)}") for c, v in rows]
        rounds = [f"{MODULE}.{round_item(c, v)}" for c, v in rows]
        if per == 50:                       # the 5.7x28mm SS190 kept under Post-93's names (ammo_57x28()), .22 LR
            for q in EXTRA_50:
                opened.append((q['round'], q['box']))
                packed.append((q['box'], q['round']))
                rounds.append(q['round'])
        inputs = ';'.join(rounds)
        out.append(f"""
    craftRecipe GunsOfTien_OpenBoxOf{per}Bullets {{
        timedAction = {action},
        time        = 15,
        category    = Packing,
        recipeGroup = OpenBox,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneInDark;CanBeDoneWhileWalking,
        inputs {{
            item 1 tags[gunsoftien:ammobox{per}] mappers[ammoType] flags[Prop2;AllowFavorite;InheritFavorite],
        }}
        outputs {{
            item {per} mapper:ammoType,
        }}
        itemMapper ammoType {{
{mapper(opened)}        }}
    }}

    craftRecipe GunsOfTien_Place{per}BulletsInBox {{
        timedAction = PlaceAmmoInBox,
        time        = 15,
        category    = Packing,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneWhileWalking,
        inputs {{
            item {per} [{inputs}] mappers[ammoType] flags[AllowFavorite;InheritFavorite;IsExclusive],
        }}
        outputs {{
            item 1 mapper:ammoType,
        }}
        itemMapper ammoType {{
{mapper(packed)}        }}
    }}
""")
    all_rows = [(cal, var) for cal, var, _, _ in ROUNDS]
    for name, action, time, tags, tag, count, pairs in (
            ('GunsOfTien_OpenCartonOfBoxesOfAmmo', 'UnPackBox', 50, 'InHandCraft;CanBeDoneInDark',
             'gunsoftien:ammocarton', 12, [(f"{MODULE}.{c}_Box_{v}", f"{MODULE}.{c}_Carton_{v}") for c, v in all_rows]
             + [(q['box'], q['carton']) for q in EXTRA_50]),
            ('GunsOfTien_PlaceBoxesOfAmmoInCarton', 'PackingBox', 50, 'InHandCraft', 'gunsoftien:ammobox', 12,
             [(f"{MODULE}.{c}_Carton_{v}", f"{MODULE}.{c}_Box_{v}") for c, v in all_rows]
             + [(q['carton'], q['box']) for q in EXTRA_50]),
            ('GunsOfTien_OpenCrateOfBoxesOfAmmo', 'UnPackBox', 100, 'InHandCraft;CanBeDoneInDark',
             'gunsoftien:ammocrate', 4, [(f"{MODULE}.{c}_Carton_{v}", f"{MODULE}.{c}_Crate_{v}") for c, v in all_rows]
             + [(q['carton'], q['crate']) for q in EXTRA_50]),
            ('GunsOfTien_PlaceBoxesOfAmmoInCrates', 'PackingBox', 100, 'InHandCraft', 'gunsoftien:ammocarton', 4,
             [(f"{MODULE}.{c}_Crate_{v}", f"{MODULE}.{c}_Carton_{v}") for c, v in all_rows]
             + [(q['crate'], q['carton']) for q in EXTRA_50])):
        opening = name.startswith('GunsOfTien_Open')
        in_count, out_count = (1, count) if opening else (count, 1)
        flags = 'AllowFavorite;InheritFavorite' if opening else 'AllowFavorite;InheritFavorite;IsExclusive'
        out.append(f"""
    craftRecipe {name} {{
        timedAction = {action},
        time        = {time},
        category    = Packing,
        canWalk     = true,
        Tags        = {tags};CanBeDoneWhileWalking,
        inputs {{
            item {in_count} tags[{tag}] mappers[ammoType] flags[{flags}],
        }}
        outputs {{
            item {out_count} mapper:ammoType,
        }}
        itemMapper ammoType {{
{mapper(pairs)}        }}
    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTien/recipes_ammo.txt', ''.join(out))


def translations():
    names = {}
    for cal, var, _, label in ROUNDS:
        c = CALIBRES[cal]
        unit = 'Shell' if c.get('shell') else 'Round'
        use = f" ({USAGE[(cal, var)]})" if (cal, var) in USAGE else ""
        full = FULL_NAME.get((cal, var), f"{c['name']} {label}")
        names[f"{MODULE}.{round_item(cal, var)}"] = f"{full} {unit}{use}"
        names[f"{MODULE}.{cal}_Box_{var}"] = f"{full} Box{use}"
        names[f"{MODULE}.{cal}_Carton_{var}"] = f"Carton of {full} Boxes{use}"
        names[f"{MODULE}.{cal}_Crate_{var}"] = f"Crate of {full} Boxes{use}"
    # GoM's plain rounds, named for what they are (translations merge by key, the later mod wins).
    names.update({
        'SWMG.9x39_Bullet': '9x39mm SP-5 Round',
        'MarzGuns.9x39_Box': '9x39mm SP-5 Box',
        'MarzGuns.9x39_Carton': 'Carton of 9x39mm SP-5 Boxes',
        'MarzGuns.9x39_Crate': 'Crate of 9x39mm SP-5 Boxes',
        'SWMG.545x39_Bullet': '5.45x39mm 7N6 Round',
        'MarzGuns.545x39_Box': '5.45x39mm 7N6 Box',
        'MarzGuns.545x39_Carton': 'Carton of 5.45x39mm 7N6 Boxes',
        'MarzGuns.545x39_Crate': 'Crate of 5.45x39mm 7N6 Boxes',
    })
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    recipes_tr = {}
    for per in sorted({CALIBRES[c]['per_box'] for c, _, _, _ in ROUNDS}):
        recipes_tr[f"GunsOfTien_OpenBoxOf{per}Bullets"] = f"Open Box ({per} Bullets)"
        recipes_tr[f"GunsOfTien_Place{per}BulletsInBox"] = f"Pack Ammo in Box ({per} Bullets)"
    recipes_tr.update({
        'GunsOfTien_OpenCartonOfBoxesOfAmmo': 'Open Carton of Ammo Boxes',
        'GunsOfTien_PlaceBoxesOfAmmoInCarton': 'Place Ammo Boxes in Carton',
        'GunsOfTien_OpenCrateOfBoxesOfAmmo': 'Open Crate of Ammo Boxes',
        'GunsOfTien_PlaceBoxesOfAmmoInCrates': 'Place Ammo Boxes in Crate',
    })
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(recipes_tr, indent=2) + '\n')


# Ammo Maker types this mod adds (shared/GunsOfTien/AmmoMaker.lua): type -> (English name, tooltip description).
AMMOMAKER_TYPES = [
    ('762x39SS', '7.62x39mm US', '7.62x39mm US sub sonic round - 1960s'),
    ('762x39SP', '7.62x39mm SP', '7.62x39mm SP soft point round - 1980s'),
    ('9x19ParaSS', '9mm Luger SS', '9mm Luger SS 147gr sub sonic round - 1988'),
    ('9x19ParaHP', '9mm Luger HP', '9mm Luger HP hollow point round - 1970s'),
    ('9x19ParaPPP', '9mm Luger +P+', '9mm Luger +P+ high pressure round - 1980s'),
    ('45ACPHP', '.45 ACP HP', '.45 ACP HP hollow point round - 1970s'),
    ('45ACPP', '.45 ACP +P', '.45 ACP +P high pressure round - 1980s'),
    ('3006SpringSP', '.30-06 Springfield SP', '.30-06 Springfield SP soft point round - 1910s'),
    ('308WinSP', '.308 Winchester SP', '.308 Winchester SP soft point round - 1952'),
    ('12Bird', '12 bore birdshot', '12 bore birdshot (aka. 12-gauge) - 18.5mm - 1860'),
    ('22LRSS', '.22 LR SS', '.22 long rifle SS 40gr sub sonic round - 1930s'),
    ('22LRHP', '.22 LR HP', '.22 long rifle HP hollow point round - 1963'),
    ('22LRHV', '.22 LR HV', '.22 long rifle HV hyper velocity round - 1976'),
    ('762x25TokAP', '7.62x25mm Tokarev Pst', '7.62x25mm Tokarev Pst steel core round - 1950s'),
    ('762x25TokSS', '7.62x25mm Tokarev SS', '7.62x25mm Tokarev SS heavy sub sonic round - 1960s'),
    # Special rounds audit (2026-11-25). The M61, M2 and B-32 are on copies of Ammo Maker's AP types (its own may
    # carry another mod's round: one recipe per type)
    ('308WinM61', '7.62x51mm M61', '7.62x51mm M61 armour piercing round - 1950s'),
    ('3006SpringM2', '.30-06 Springfield M2', '.30-06 Springfield M2 armour piercing round - 1939'),
    ('545x39SS', '5.45x39mm 7U1', '5.45x39mm 7U1 sub sonic round - 1985'),
    ('545x39PP', '5.45x39mm 7N10', '5.45x39mm 7N10 improved penetration round - 1992'),
    ('38SPP', '.38 Special +P', '.38 Special +P high pressure round - 1974'),
    ('38SPHP', '.38 Special HP', '.38 Special HP hollow point round - 1963'),
    ('357MagHP', '.357 Magnum HP', '.357 Magnum HP hollow point round - 1963'),
    ('44Spec', '.44 Special', '.44 Smith & Wesson Special round - 1907'),
    ('44MagHP', '.44 Magnum HP', '.44 Magnum HP hollow point round - 1979'),
    ('12Flech', '12 bore flechette', '12 bore flechette (aka. 12-gauge) - 18.5mm - 1960s'),
    ('762x54RB32', '7.62x54mmR B-32', '7.62x54mmR B-32 armour piercing incendiary round - 1932'),
]


def ammomaker():
    # Ammo Maker is optional (as in Guns of Marz): without it AmmoMaker.lua hides these recipes. A recipe whose
    # timedAction does not exist throws in OnScriptsLoaded and stops that pass for every recipe after it, so the
    # placeholders use copies of Ammo Maker's MakeAmmo / ProduceAmmo (only its sound names, played when crafting).
    timed = """/* Ammo Maker's MakeAmmo / ProduceAmmo under names of our own, so the placeholders in recipes_ammomaker.txt load
   without Ammo Maker (a recipe whose timedAction is missing breaks script loading). Its sounds play only with it. */

module Base {

	timedAction GunsOfTien_MakeAmmo
	{
		metabolics = Default,
		actionAnim = Making,
		sound = MakeAmmo,
	}

	timedAction GunsOfTien_ProduceAmmo
	{
		metabolics = Default,
		actionAnim = Making,
		sound = ProduceAmmo,
	}
}
"""
    write('scripts/GunsOfTien/timedactions_ammomaker.txt', timed)
    out = ["/* Placeholders Ammo Maker fills from shared/GunsOfTien/AmmoMaker.lua (recipe:Load at OnInitGlobalModData), hidden without it. */\n\nmodule Base {\n"]
    for name, _, _ in AMMOMAKER_TYPES:
        out.append(f"""
\tcraftRecipe Make{name}
\t{{
\t\ttimedAction = GunsOfTien_MakeAmmo,
\t\tTime = 30,
\t\tTags = InHandCraft,
\t\tNeedToBeLearn = False,
\t\tcategory = AmmoMakerAmmo,
\t\txpAward = Reloading:3,
\t\tToolTip = Tooltip_Recipe_Make{name},
\t\tinputs {{}}
\t\toutputs {{}}
\t}}

\tcraftRecipe Produce{name}
\t{{
\t\ttimedAction = GunsOfTien_ProduceAmmo,
\t\tTime = 100,
\t\tTags = AnySurfaceCraft;CanBeDoneFromFloor,
\t\tNeedToBeLearn = False,
\t\tcategory = AmmoMakerAmmo,
\t\txpAward = Reloading:10,
\t\tToolTip = Tooltip_Recipe_Produce{name},
\t\tinputs {{}}
\t\toutputs {{}}
\t}}
""")
    out.append("}\n")
    write('scripts/GunsOfTien/recipes_ammomaker.txt', ''.join(out))
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/Recipes.json')
    recipes_tr = json.load(open(path))
    tooltips = {}
    for name, label, desc in AMMOMAKER_TYPES:
        recipes_tr[f"Make{name}"] = f"Make {label}"
        recipes_tr[f"Produce{name}"] = f"Produce {label}"
        # sentences end with a full stop (user, 2026-10-19), unlike Ammo Maker's own recipe tooltips
        tooltips[f"Tooltip_Recipe_Make{name}"] = f"Assemble {desc}."
        tooltips[f"Tooltip_Recipe_Produce{name}"] = f"Assemble {label} rounds with reloading press."
    # This mod's own Ammo Maker parts (scripts/GunsOfTien/items_ammomaker_parts.txt), named in Ammo Maker's style.
    recipes_tr.update({
        'GunsOfTien_MakeSoftPointBullet': 'Make Soft Point Bullet',
        'GunsOfTien_MakeBirdshot': 'Pour Birdshot Pellets',
        'GunsOfTien_ProduceBirdshot': 'Pour Birdshot Pellets (Furnace)',
        'GunsOfTien_MakeFlechettes': 'Make Flechettes',
    })
    tooltips.update({
        'Tooltip_Recipe_GunsOfTien_MakeSoftPointBullet': 'File the jacket off the nose of a standard rifle bullet so the lead shows.',
        'Tooltip_Recipe_GunsOfTien_MakeBirdshot': 'Pour molten iron from small iron items through a strainer into water.',
        'Tooltip_Recipe_GunsOfTien_ProduceBirdshot': 'Pour molten iron from a crucible through a strainer into water.',
        'Tooltip_Item_GunsOfTien_BulletRifleSSP': 'Small size soft point rifle bullet. Craftable from standard bullets with a file.',
        'Tooltip_Item_GunsOfTien_BulletRifleMSP': 'Medium size soft point rifle bullet. Craftable from standard bullets with a file.',
        'Tooltip_Item_GunsOfTien_Birdshot': 'Birdshot pellets for shotgun shells. Poured through a strainer into water at any furnace.',
        'Tooltip_Item_GunsOfTien_BoxBulletsRifleSSP': 'Box of 25 Bullets Rifle S SP',
        'Tooltip_Item_GunsOfTien_BoxBulletsRifleMSP': 'Box of 25 Bullets Rifle M SP',
        'Tooltip_Item_GunsOfTien_BoxBirdshot': 'Box of 25 Birdshot Pellets',
        'Tooltip_Recipe_GunsOfTien_MakeFlechettes': 'Cut nails short and file fins into them: small steel darts for shotgun shells.',
        'Tooltip_Item_GunsOfTien_Flechettes': 'Small steel darts for flechette shotgun shells. Filed from nails.',
        'Tooltip_Item_GunsOfTien_BoxFlechettes': 'Box of 25 Flechette Pouches',
    })
    # The gun tooltip names each fitted part's row "Tooltip_weapon_<PartType>" (HandWeapon.DoTooltip); GoM and
    # Gunworks translate most part types but not these, which showed as raw keys (user, 2026-10-18). Animated1-9 are
    # the M60's visible belt rounds.
    tooltips.update({
        'Tooltip_weapon_LaserRifle': 'Laser',
        'Tooltip_weapon_LightRifle': 'Weapon Light',
        'Tooltip_weapon_BayonetIntegrated': 'Bayonet (Integrated)',
        'Tooltip_weapon_BayonetKnife': 'Bayonet',
        'Tooltip_weapon_BoosterScope': 'Magnifier',
        'Tooltip_weapon_Shellholder': 'Shell Holder',
        'Tooltip_weapon_UnderbarrelChamber': 'Underbarrel Chamber',
        # GoM's pistol lasers and lights (pointers.txt), untranslated by GoM (audit of 2026-12-22)
        'Tooltip_weapon_Pistol_Underbarrel': 'Pistol Underbarrel',
        'Tooltip_weapon_Cheekpad': 'Cheek Pad',
        # GoM's own charging handle parts (animated.txt, GoM update of 2026-11-04), worded as ours
        'Tooltip_weapon_Charging_Handle': 'Charging Handle',
    })
    tooltips.update({'Tooltip_weapon_Animated%d' % n: 'Belt Round %d' % n for n in range(1, 10)})
    # Item tooltips GoM's scripts name but never translated (scripts/check_gom_translations.py lists them). Its break
    # action barrels are real, detachable parts (the _Open item is the same barrel with the action broken open, swapped
    # in by GoM's animations); GoM gives stats only to the double-barrel's sawn-off ones (AttachmentCustomStats.lua sets
    # Aiming Time 30, Hit Chance 70, spread 2.0, range 15 against the gun's 40 / 65 / 0.6 / 20, the same on all three
    # guns), and SawnStock.lua gives the Stevens 555's and TOZ-34's the same (user, 2026-10-19). The Masterkey's key is
    # a leftover name. The sawn-off barrels' stats are Information lines in GoM's attachment style (client
    # GunsOfTien/Tooltips.lua, user 2026-10-19), not part of this text.
    full = 'Full-length barrels for the %s.'
    sawn = 'Sawn-off barrels for the %s.'
    tooltips.update({
        'Tooltip_DOUBLEBARREL_Barrel_Close': full % 'double-barrel shotgun',
        'Tooltip_DOUBLEBARREL_Barrel_Open': full % 'double-barrel shotgun',
        'Tooltip_DOUBLEBARREL_Barrel_Sawnoff_Close': sawn % 'double-barrel shotgun',
        'Tooltip_DOUBLEBARREL_Barrel_Sawnoff_Open': sawn % 'double-barrel shotgun',
        'Tooltip_DOUBLE_DEUCE_Barrel_Close': full % 'Double Deuce',
        'Tooltip_DOUBLE_DEUCE_Barrel_Open': full % 'Double Deuce',
        'Tooltip_STEVENS_555_Barrel_Close': full % 'Model 555',
        'Tooltip_STEVENS_555_Barrel_Open': full % 'Model 555',
        'Tooltip_STEVENS_555_Barrel_Sawnoff_Close': sawn % 'Model 555',
        'Tooltip_TOZ34_Barrel_Close': full % 'TOZ-34',
        'Tooltip_TOZ34_Barrel_Open': full % 'TOZ-34',
        'Tooltip_TOZ34_Barrel_Sawnoff_Close': sawn % 'TOZ-34',
        'Tooltip_Rail': 'Underbarrel 12 gauge shotgun for the M16A2, 5 buckshot shells. Switch between rifle and '
                        'shotgun from the firearm radial menu.',
    })
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names.update({
        'GunsOfTien.BulletRifleSSP': 'Bullet Rifle S SP',
        'GunsOfTien.BulletRifleMSP': 'Bullet Rifle M SP',
        'GunsOfTien.Birdshot': 'Birdshot Pellets',
        'GunsOfTien.BoxBulletsRifleSSP': 'Box Bullets Rifle S SP',
        'GunsOfTien.BoxBulletsRifleMSP': 'Box Bullets Rifle M SP',
        'GunsOfTien.BoxBirdshot': 'Box Birdshot Pellets',
        'GunsOfTien.Flechettes': 'Flechettes',
        'GunsOfTien.BoxFlechettes': 'Box Flechettes',
    })
    # GoM items without a name: the hidden weapon a fitted bayonet stabs with, and explosion fragments (debris models)
    names['MarzGuns.Attack_Bayonet'] = 'Bayonet'
    names.update({'MarzGuns.frag_%d' % n: 'Fragment' for n in range(16)})
    # GoM's charging handle parts (GoM update of 2026-11-04): Close = handle forward, Open = pulled back, as ours
    names['MarzGuns.Charging_Handle_Close'] = 'Charging Handle (Forward)'
    names['MarzGuns.Charging_Handle_Open'] = 'Charging Handle (Back)'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(recipes_tr, indent=2) + '\n')
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tooltips, indent=2) + '\n')


# Cartons and crates of Ammo Maker's part boxes and bags (user, 2026-11-21, with Ammo Maker's author's permission;
# he plans the same in Ammo Maker, so sandbox option GunsOfTien.AmmoPartCartons can switch ours off). Its boxes and
# bags hold 25 parts each (its generated PackAmmoParts / UnpackAmmoParts); 15 boxes make a carton and 5 cartons a
# crate (user). Made by players only, never loot. Each packing step is 0.8 x the weight it holds, Guns of Marz's rule
# for its ammunition cartons and crates. (full type, Ammo Maker's English name, weight) from its 42.20 scripts and
# ItemName.json; this mod's own part boxes last. The recipes' inputs, outputs and mappers name Ammo Maker's items,
# so they are placeholders here, filled by shared/GunsOfTien/AmmoPartCartons.lua only with Ammo Maker (an itemMapper
# naming a missing item throws and stops every recipe after it).
PART_BOXES_PER_CARTON = 15
PART_CARTONS_PER_CRATE = 5
AMMOMAKER_PART_BOXES = [(f"ammomaker.ammomaker_{t}", n, w) for t, n, w in (
    ('BoxBulletsRifleS', 'Box Bullets Rifle S', 0.075), ('BoxBulletsRifleSAP', 'Box Bullets Rifle S AP', 0.075),
    ('BoxBulletsRifleSHP', 'Box Bullets Rifle S HP', 0.075), ('BoxBulletsRifleSTR', 'Box Bullets Rifle S TR', 0.075),
    ('BoxBulletsRifleM', 'Box Bullets Rifle M', 0.15), ('BoxBulletsRifleMAP', 'Box Bullets Rifle M AP', 0.15),
    ('BoxBulletsRifleMHP', 'Box Bullets Rifle M HP', 0.15), ('BoxBulletsRifleMTR', 'Box Bullets Rifle M TR', 0.15),
    ('BoxBulletsRifleL', 'Box Bullets Rifle L', 0.75), ('BoxBulletsRifleLAP', 'Box Bullets Rifle L AP', 0.75),
    ('BoxBulletsRifleLHP', 'Box Bullets Rifle L HP', 0.75), ('BoxBulletsRifleLTR', 'Box Bullets Rifle L TR', 0.75),
    ('BoxBulletsHandgunS', 'Box Bullets Handgun S', 0.075),
    ('BoxBulletsHandgunSAP', 'Box Bullets Handgun S AP', 0.075),
    ('BoxBulletsHandgunSHP', 'Box Bullets Handgun S HP', 0.075),
    ('BoxBulletsHandgunSTR', 'Box Bullets Handgun S TR', 0.075),
    ('BoxBulletsHandgunM', 'Box Bullets Handgun M', 0.15), ('BoxBulletsHandgunMAP', 'Box Bullets Handgun M AP', 0.15),
    ('BoxBulletsHandgunMHP', 'Box Bullets Handgun M HP', 0.15),
    ('BoxBulletsHandgunMTR', 'Box Bullets Handgun M TR', 0.15),
    ('BoxBulletsHandgunL', 'Box Bullets Handgun L', 0.3), ('BoxBulletsHandgunLAP', 'Box Bullets Handgun L AP', 0.3),
    ('BoxBulletsHandgunLHP', 'Box Bullets Handgun L HP', 0.3), ('BoxBulletsHandgunLTR', 'Box Bullets Handgun L TR', 0.3),
    ('BoxBalls00', 'Box Balls 00', 1.0), ('BoxPyroFiller12', 'Box Pyro Filler 12', 0.2),
    ('BoxSlugs12', 'Box Slugs 12', 0.5),
    ('BoxCasingsBottleneckS', 'Box Casings Bottleneck S', 0.075),
    ('BoxCasingsBottleneckM', 'Box Casings Bottleneck M', 0.15),
    ('BoxCasingsBottleneckL', 'Box Casings Bottleneck L', 0.3),
    ('BoxCasingsBottleneckMRim', 'Box Casings Bottleneck M Rim', 0.18),
    ('BoxCasingsStraightS', 'Box Casings Straight S', 0.03), ('BoxCasingsStraightM', 'Box Casings Straight M', 0.075),
    ('BoxCasingsStraightL', 'Box Casings Straight L', 0.15),
    ('BoxCasingsStraightSRim', 'Box Casings Straight S Rim', 0.045),
    ('BoxCasingsStraightMRim', 'Box Casings Straight M Rim', 0.09),
    ('BoxCasingsStraightLRim', 'Box Casings Straight L Rim', 0.18),
    ('BoxHullsShotgunS', 'Box Hulls Shotgun S', 0.195), ('BoxHullsShotgunL', 'Box Hulls Shotgun L', 0.39),
    ('BoxPrimerS', 'Box Primer S', 0.025), ('BoxPrimerM', 'Box Primer M', 0.05), ('BoxPrimerL', 'Box Primer L', 0.1),
    ('BagCasingsBottleneckSOld', 'Bag Casings Bottleneck S Old', 0.075),
    ('BagCasingsBottleneckMOld', 'Bag Casings Bottleneck M Old', 0.15),
    ('BagCasingsBottleneckLOld', 'Bag Casings Bottleneck L Old', 0.3),
    ('BagCasingsBottleneckMRimOld', 'Bag Casings Bottleneck M Rim Old', 0.18),
    ('BagCasingsStraightSOld', 'Bag Casings Straight S Old', 0.03),
    ('BagCasingsStraightMOld', 'Bag Casings Straight M Old', 0.075),
    ('BagCasingsStraightLOld', 'Bag Casings Straight L Old', 0.15),
    ('BagCasingsStraightSRimOld', 'Bag Casings Straight S Rim Old', 0.045),
    ('BagCasingsStraightMRimOld', 'Bag Casings Straight M Rim Old', 0.09),
    ('BagCasingsStraightLRimOld', 'Bag Casings Straight L Rim Old', 0.18),
    ('BagHullsFiredShotgunS', 'Bag Hulls Fired Shotgun S', 0.195),
    ('BagHullsFiredShotgunL', 'Bag Hulls Fired Shotgun L', 0.39),
)] + [
    (f"{MODULE}.BoxBulletsRifleSSP", 'Box Bullets Rifle S SP', 0.075),
    (f"{MODULE}.BoxBulletsRifleMSP", 'Box Bullets Rifle M SP', 0.15),
    (f"{MODULE}.BoxBirdshot", 'Box Birdshot Pellets', 1.0),
    (f"{MODULE}.BoxFlechettes", 'Box Flechettes', 1.0),
]
PART_CARTON_RECIPES = (
    # name, timed action, time, tags
    ('GunsOfTien_PlaceAmmoPartBoxesInCarton', 'PackingBox', 50, 'InHandCraft'),
    ('GunsOfTien_OpenCartonOfAmmoPartBoxes', 'UnPackBox', 50, 'InHandCraft;CanBeDoneInDark'),
    ('GunsOfTien_PlaceAmmoPartBoxesInCrate', 'PackingBox', 100, 'InHandCraft'),
    ('GunsOfTien_OpenCrateOfAmmoPartBoxes', 'UnPackBox', 100, 'InHandCraft;CanBeDoneInDark'),
)


def part_carton_id(box):
    """GunsOfTien.<box type without Ammo Maker's prefix>_Carton / _Crate"""
    return box.split('.', 1)[1].replace('ammomaker_', '')


# Hot Brass - Ammo Crafting (scripts/hbac.py has how it works). Only the rounds it has no recipe of its own for, each
# on its calibre's projectile, primer kind and counts from its own recipes (Make_9x19_Bullet 1 primer / 1 powder,
# Make_556x45_Bullet 2 / 2, Make_308_Bullet 3 / 3...), with the patterns it gave our rounds: a subsonic load one
# powder less (never under 1), a +P / +P+ load one more, every other load the plain one. Where it has no projectile
# for the calibre, the nearest it has (named below).
HBAC_ROUNDS = [
    # (round, projectile, projectiles, primer, primers, powder, unless mod id)
    ('GunsOfTien.22LR_Bullet', '22', 1, 'Pistol', 2, 1, None),                  # its VFE .22 recipe
    ('GunsOfTien.22LR_Bullet_Subsonic', '22', 1, 'Pistol', 2, 1, None),
    ('GunsOfTien.22LR_Bullet_HollowPoint', '22', 1, 'Pistol', 2, 1, None),
    ('GunsOfTien.22LR_Bullet_HyperVelocity', '22', 1, 'Pistol', 2, 2, None),
    # 7.62x25mm Tokarev: no projectile of its own; the 7.62x39's (.311, the Tokarev's .308-.311 bullet), counts as
    # its 5.7x28 (the case Hot Brass throws for it, a small bottleneck pistol case)
    ('GunsOfTien.762x25_Bullet', '762x39', 1, 'Pistol', 2, 2, None),
    ('GunsOfTien.762x25_Bullet_SteelCore', '762x39', 1, 'Pistol', 2, 2, None),
    ('GunsOfTien.762x25_Bullet_Subsonic', '762x39', 1, 'Pistol', 2, 1, None),
    # 9x18mm Makarov: the 9x19's projectile (9.27 against 9.02 mm) and counts
    ('GunsOfTien.9x18_Bullet', '9x19', 1, 'Pistol', 1, 1, None),
    ('GunsOfTien.762x51_Bullet_M61', '308', 1, 'Rifle', 3, 3, None),            # its GoM 7.62x51
    ('GunsOfTien.3006_Bullet_M2', '308', 1, 'Rifle', 3, 3, None),               # its .30-06 recipes
    ('GunsOfTien.545x39_Bullet_7U1', '545x39', 1, 'Rifle', 2, 1, None),
    ('GunsOfTien.545x39_Bullet_7N10', '545x39', 1, 'Rifle', 2, 2, None),
    ('GunsOfTien.38_Bullet_P', '38', 1, 'Pistol', 1, 2, None),
    ('GunsOfTien.38_Bullet_HollowPoint', '38', 1, 'Pistol', 1, 1, None),
    ('GunsOfTien.357_Bullet_HollowPoint', '357', 1, 'Pistol', 2, 2, None),
    # .44 Special: the .44 Magnum's case cut short with a milder charge, so one powder less
    ('GunsOfTien.44_Bullet_Special', '44', 1, 'Pistol', 3, 2, None),
    ('GunsOfTien.44_Bullet_HollowPoint', '44', 1, 'Pistol', 3, 3, None),
    # flechettes: ten uses of this mod's pouch (100 uses; Ammo Maker's 00 shell takes ten of its pouch too) in place
    # of its nine pellets; the pouch recipe (shared/GunsOfTien/AmmoMaker.lua) shows with Hot Brass - Ammo Crafting too
    ('GunsOfTien.12Gauge_Shell_Flechette', 'GunsOfTien.Flechettes', 10, 'Shotshell', 1, 3, None),
    ('GunsOfTien.762x54_Bullet_B32', '762x54', 1, 'Rifle', 3, 3, None),
    # SS190: its own recipe names it, but only while Post-93 (where the round used to be) is on
    ('GunsOfTienPost93.57x28_Bullet', '57x28', 1, 'Pistol', 2, 2, 'GoMExtensionGunsOfTienPost93'),
]


def hot_brass_ammo_crafting():
    import hbac
    hbac.generate(ROOT, HBAC_ROUNDS, 'scripts/gen_scripts.py', 'scripts/GunsOfTien/recipes_hbac.txt',
                  'lua/shared/GunsOfTien/HotBrassAmmoCraftingRounds.lua', write)


def ammomaker_part_cartons():
    items_out = ["/* Cartons and crates of Ammo Maker's part boxes and bags, packed and opened by the recipes in\n"
                 "   recipes_ammomaker_cartons.txt (filled by shared/GunsOfTien/AmmoPartCartons.lua). Generated by\n"
                 "   scripts/gen_scripts.py ammomaker_part_cartons(). */\n\n"
                 f"module {MODULE} {{\n    imports {{ Base }}\n"]
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    tips_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tips = json.load(open(tips_path))
    per_crate = PART_BOXES_PER_CARTON * PART_CARTONS_PER_CRATE
    for box, box_name, box_w in AMMOMAKER_PART_BOXES:
        short = part_carton_id(box)
        carton_w = round(box_w * PART_BOXES_PER_CARTON * 0.8, 3)
        crate_w = round(carton_w * PART_CARTONS_PER_CRATE * 0.8, 3)
        kind, parts = box_name.split(' ', 1)
        holder = 'bags' if kind == 'Bag' else 'boxes'
        label = f"Bags {parts}" if kind == 'Bag' else parts
        # Vanilla's mail parcels (user, 2026-11-21), so they never look like an ammunition carton or crate:
        # Base.Parcel_Medium's icon and model for a carton, Base.Parcel_ExtraLarge's for a crate.
        for sfx, weight, icon, model, recipe, count, of in (
                ('Carton', carton_w, 'Parcel5', 'Parcel4',
                 'GunsOfTien_OpenCartonOfAmmoPartBoxes', PART_BOXES_PER_CARTON, holder),
                ('Crate', crate_w, 'Parcel1', 'Parcel1',
                 'GunsOfTien_OpenCrateOfAmmoPartBoxes', PART_CARTONS_PER_CRATE, 'cartons')):
            item = f"{short}_{sfx}"
            items_out.append(f"""
    item {item} {{
        DisplayCategory    = AmmoParts,
        ItemType           = base:normal,
        Weight             = {weight:g},
        Icon               = {icon},
        WorldStaticModel   = {model},
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        DoubleClickRecipe  = {recipe},
        ToolTip            = Tooltip_Item_{MODULE}_{item},
    }}
""")
            names[f"{MODULE}.{item}"] = f"{sfx} {label}"
            total = 25 * PART_BOXES_PER_CARTON * (PART_CARTONS_PER_CRATE if sfx == 'Crate' else 1)
            tips[f"Tooltip_Item_{MODULE}_{item}"] = f"{sfx} of {count} {of} ({total} {parts})"
    items_out.append("}\n")
    write('scripts/GunsOfTien/items_ammomaker_cartons.txt', ''.join(items_out))

    recipes_out = ["/* Packing Ammo Maker's part boxes and bags into cartons and crates and opening them. Placeholders: their\n"
                   "   inputs, outputs and mappers name Ammo Maker's items, so shared/GunsOfTien/AmmoPartCartons.lua\n"
                   "   loads them only with Ammo Maker and hides them without it (or the packing ones while sandbox\n"
                   "   option GunsOfTien.AmmoPartCartons is off). Generated by scripts/gen_scripts.py. */\n\nmodule Base {\n"]
    for name, action, time, tags in PART_CARTON_RECIPES:
        recipes_out.append(f"""
\tcraftRecipe {name}
\t{{
\t\ttimedAction = {action},
\t\tTime = {time},
\t\tTags = {tags};CanBeDoneWhileWalking,
\t\tcanWalk = true,
\t\tNeedToBeLearn = False,
\t\tcategory = Packing,
\t\tinputs {{}}
\t\toutputs {{}}
\t}}
""")
    recipes_out.append("}\n")
    write('scripts/GunsOfTien/recipes_ammomaker_cartons.txt', ''.join(recipes_out))

    recipes_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Recipes.json')
    recipes_tr = json.load(open(recipes_path))
    recipes_tr.update({
        'GunsOfTien_PlaceAmmoPartBoxesInCarton': 'Place Ammo Part Boxes in Carton',
        'GunsOfTien_OpenCartonOfAmmoPartBoxes': 'Open Carton of Ammo Part Boxes',
        'GunsOfTien_PlaceAmmoPartBoxesInCrate': 'Place Ammo Part Boxes in Crate',
        'GunsOfTien_OpenCrateOfAmmoPartBoxes': 'Open Crate of Ammo Part Boxes',
    })
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(recipes_tr, indent=2) + '\n')
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tips, indent=2) + '\n')

    # The Lua table AmmoPartCartons.lua reads: box -> carton -> crate.
    rows = ''.join(f'    {{ "{box}", "{MODULE}.{part_carton_id(box)}_Carton", "{MODULE}.{part_carton_id(box)}_Crate" }},\n'
                   for box, _, _ in AMMOMAKER_PART_BOXES)
    write('lua/shared/GunsOfTien/AmmoPartCartonsTable.lua',
          "-- Generated by scripts/gen_scripts.py ammomaker_part_cartons(): { part box or bag, carton, crate }.\n"
          f"GunsOfTien_AmmoPartCartons = {{\n    boxesPerCarton = {PART_BOXES_PER_CARTON},\n"
          f"    cartonsPerCrate = {PART_CARTONS_PER_CRATE},\n{rows}}}\n")


# The lit laser's beam (shared/GunsOfTien/Lasers.lua, scripts/make_laser_beam.py): one hidden weapon part per GoM
# laser, fitted while it is lit and drawn by the engine at the gun's mount point for that laser (GoM's
# ModelWeaponPart lines: its rifle lasers on laser_right, its pistol lasers on underbarrel), then moved by the beam
# model's own attachment of the same name to the laser's lens. Lens = centre of the laser's lens in its own model
# space (game units, +Y forward, +Z up), measured on 2026-10-18 from front renders of GoM's pointers.fbx with its
# textures (the coloured aperture; AimRight's upper of its two, LRX-7's red one) and the mesh's front face.
# The beam models use shader gunsoftien_laser: vanilla's basicEffect without the lighting multiply, so the beam is
# always bright (scripts/make_laser_shader.py writes it into media/shaders).
# GoM's optional Picatinny rails on the main mod's guns (user, 2026-10-30), and the parts each side takes as GoM ties
# them (its AttachmentsRequiredParts.lua: Up optics, Down foregrips (and bipods), Left lights, Right lasers). The Uzi
# takes only GoM's red dots, the seven its MP5 and MP5K spawn with (its magnified scopes, 150 mm and longer at our
# scale, overhang the short top rail); the Mini Uzi only the Reflex S2, the one red dot that clears its cocking knob and
# front sight on its 45 mm rail (2026-10-30 overlap check); the M249 every optic but the four longest (they reach its
# carrying handle, modelled up), and none of GoM's bipods (it has its own). Registries and loot: AUG.lua, M249.lua,
# Uzi.lua.
RED_DOTS = ['ReflexS2_Sight', 'Kobra_Sight', 'OKP3_Sight', 'JS14_Sight', 'EXPS3_Sight', 'EXPS1_Sight', 'Aimpoint_Sight']
MINIUZI_OPTICS = ['ReflexS2_Sight']
M249_OPTICS = RED_DOTS + ['LR4X_Scope', 'TA28_Scope', 'ElcanX2_Scope']
FOREGRIPS = ['Stub_Foregrip', 'MKC_Foregrip', 'MK2_Foregrip']
RAIL_LASERS = ['AimRight_Laser', 'LRX-7_Laser']
RAIL_LIGHTS = ['BrightPoint-5_Light', 'SR7_Light']
RAIL_POINTS = {'Up': 'rail_up', 'Down': 'rail_down', 'Left': 'rail_left', 'Right': 'rail_right'}


def rail_parts(rails, optics=(), foregrips=False, lights=False, lasers=False):
    """ModelWeaponPart lines of GoM's rails and the parts on them: rails = {side: the model drawn for GoM's
    Picatinny_Rail_<side> (our short one, or GoM's own)}; each laser with its beam (Lasers.lua: the main mod's guns
    list their beams here, as Post-93's do)."""
    w = "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Picatinny_Rail_{s} {m} {RAIL_POINTS[s]} {RAIL_POINTS[s]}," for s, m in rails.items()]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in optics]
    if foregrips:
        lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    if lasers:
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in RAIL_LASERS]
        lines += [f"{w}{MODULE}.LaserBeam_{o.replace('-', '')} {MODULE}.LaserBeam_{o.replace('-', '')} "
                  f"laser_right laser_right," for o in RAIL_LASERS]
    if lights:
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in RAIL_LIGHTS]
    return lines


def rail_model(name):
    """One of our short rails (scripts/build_rails.py), drawn at the gun's point for it."""
    return f"""
    model {name} {{
        mesh     = weapons/parts/GunsOfTien_rails|{name},
        texture  = weapons/GunsOfTien/Rails,
        cullFace = None,
    }}
"""


LASER_LENS = {
    'AimRight_Laser': ('laser_right', (-0.0075, 0.0357, 0.0125)),
    'LRX-7_Laser': ('laser_right', (-0.0049, 0.0375, 0.0077)),
    'PJ-3_Laser': ('underbarrel', (0.0002, 0.0357, 0.0139)),
    'PX1_Laser': ('underbarrel', (0.0001, 0.0325, 0.0075)),
    'TR-1_Laser': ('underbarrel', (0.0002, 0.0260, 0.0080)),
}


def lasers():
    models = [f"module {MODULE} {{\n"]
    items = [f"module {MODULE} {{\n"]
    for laser, (point, (x, y, z)) in LASER_LENS.items():
        beam = 'LaserBeam_' + laser.replace('-', '')
        models.append(f"""
    model {beam} {{
        mesh     = weapons/parts/GunsOfTien_LaserBeam|GunsOfTien_LaserBeam,
        texture  = weapons/GunsOfTien/LaserBeam,
        shader   = gunsoftien_laser,
        cullFace = None,
        attachment {point} {{ offset = {x:.4f} {y:.4f} {z:.4f}, rotate = 0.0000 0.0000 0.0000, }}
    }}
""")
        items.append(f"""
    item {beam} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = LaserBeam,
        Weight          = 0.0,
        WeightModifier  = 0.0,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    models.append("}\n")
    items.append("}\n")
    write('scripts/GunsOfTien/models_lasers.txt', ''.join(models))
    write('scripts/GunsOfTien/items_lasers.txt', ''.join(items))
    # the gun tooltip's row while it is lit ("Laser Beam: On")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for laser in LASER_LENS:
        names[f'{MODULE}.LaserBeam_' + laser.replace('-', '')] = 'On'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    tip_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tips = json.load(open(tip_path))
    tips['Tooltip_weapon_LaserBeam'] = 'Laser Beam'
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tips, indent=2) + '\n')


# The 9x19mm SMG suppressor (user, 2026-10-22): GoM's 9mm cans (M&P, Shh9 on its Pistol mount) fit its pistols only.
# AWC's Mk9 (12.0" x 2.0", AWC's can for the Uzi, MAC and MP5) on its own mount device (Tim Bixler's three-lug adapter),
# for the 9mm SMGs whose real barrels take a can: GoM's MP5 and MP5A2 (three-lug barrel) here, the UMP9 (threaded)
# appended by Post-93 (and every 9mm pistol since 2026-11-23, below), the MP5K since 2026-12-01 (user: "mp5k should
# get from the mp5 family"; as the MP5K-N). Not the MP5SD (integral can); the TEC-9 since 2026-11-23 (MuzzleFamilies.lua). Mesh and textures:
# scripts/build_mk9.py; icons: scripts/make_mk9_art.py; GoM's guns get the `canon` point and their ModelWeaponPart
# lines at run time (shared/GunsOfTien/Suppressors.lua). Weights as GoM's: its biggest cans 1.2, every mount 0.5.
# The main mod's Uzis take it too (user, 2026-10-23: the real Mk9 took the Uzi barrel nut's place), listed in their
# own scripts (uzi() below).
# One 9mm mount (user, 2026-11-23: "let's merge mounting device of 9mm", named like the other families): GoM's Pistol
# mount, renamed "9x19mm Family Muzzle Mounting Device" (NINE_MOUNT_NAME), carries all three 9mm cans; the SMGs draw it with our adapter (`SMG9_Muzzle_Mount_Device_GoT`), and its MountOn
# gets the SMGs at run time (Suppressors.lua). Our own SMG9_Muzzle_Mount_Device stays defined for worlds that have
# one: same name, GoM's icon and floor model, every 9mm gun in its MountOn, accepted by all three cans, never spawned.
NINE_MOUNT = 'MarzGuns.Pistol_Muzzle_Mount_Device'
NINE_MOUNT_NAME = '9x19mm Family Muzzle Mounting Device'
SMG9_GUNS = ('MarzGuns.MP5;MarzGuns.MP5A2;MarzGuns.MP5K;GunsOfTien.UZI;GunsOfTien.MINIUZI;GunsOfTien.MICROUZI;GunsOfTien.UZI_2H;'
             'GunsOfTien.TMP')
GOM_9MM_PISTOLS = ('MarzGuns.M92FS;MarzGuns.M93R;MarzGuns.HIPOWER;MarzGuns.P226;MarzGuns.GLOCK17;MarzGuns.VP70M')
# Every 9mm can on every 9mm gun (user, 2026-11-23: "change the 9mm suppressor to also take into pistols and SMGs"): the
# Mk9 on GoM's pistols too (its MountOn; the TEC-9 in MuzzleFamilies.lua), GoM's M&P and Shh9 on the SMGs
# (Suppressors.lua, Post-93's files) through `<can>_GoT` models of GoM's meshes at our guns' size, and the three named
# "(9mm Weapons)" as GoM's P45 is "(.45 ACP Weapons)".
NINE_CAN_NAMES = {'MarzGuns.M&P_Suppressor': 'M&P Suppressor (9mm Weapons)',
                  'MarzGuns.Shh9_Suppressor': 'Shh9 Suppressor (9mm Weapons)'}
GOM_9MM_CANS = ('M&P_Suppressor', 'Shh9_Suppressor')
SMG9_PARTS = [('Mk9_Suppressor', 'Canon', 1.2, 'Mk9 Suppressor (9mm Weapons)'),
              ('SMG9_Muzzle_Mount_Device', 'CanonMount', 0.5, NINE_MOUNT_NAME)]
SMG9_LEGACY = 'SMG9_Muzzle_Mount_Device'
# The Mk9 wears and breaks as GoM's cans since its November 2026 update (items/attachments/suppressors.txt): GoM's
# M&P's ConditionMax 100, 1 in 15 per shot (Gunworks' AttachmentsDurability, registered in Suppressors.lua), repaired
# with GoM's Repair Pack or a second Mk9 (fixing_suppressors.txt, GoM's fixing.txt numbers).
MK9_DURABILITY = (100, 15)
# Both parts are built at GoM's SMG size (0.72 of real), while Guns of Tien's guns are drawn at the M16A2's proportion
# (0.603, user 2026-10-26): every gun that takes them (our Uzis, the UMP9, and since 2026-10-27 GoM's MP5 and MP5A2 on
# our MP5 models, Suppressors.lua) draws them through a second model of the same mesh, `<part>_GoT`, scaled down by as
# much (a gun's ModelWeaponPart line names the model it draws a part with).
GOT_PART_SCALE = round(0.000603 / 0.00072, 4)


# GoM's STANAG magazines at our size (user, 2026-10-26: "i want those with their own sizes"). GoM built them at 0.65
# of real size, as its rifles, and draws them so in its own ARs; our SCAR-L and MDRx .223 (Post-93) and M249, drawn at
# the M16A2's 0.603, draw them through `<magazine>_GoT`: the mesh and texture GoM draws that item with now, with
# `scale` = 0.603 / 0.65 (a part model's own scale, about its origin: the feed lips at the gun's `magazine` point).
# `<magazine>_Hand` is a hidden item with that model, which shared/GunsOfTien/HandMagazines.lua puts in the off hand
# during those guns' reloads in place of GoM's (Gunworks puts an item of the magazine's type there, drawn with its own
# model, placed by the model's own `Bip01_Prop2`: GoM's, kept unscaled, so the feed lips sit where GoM's do). GoM's
# guns keep GoM's models. The magazines, their models, icons and names are read from GoM (gom_data.py), so a GoM
# update needs only a new run (its November 2026 one drew the 50 / 75 / 150 with other models and added the jungle
# pair's second side, 556x45Magazine60_STANAG_2).
STANAG_GOT_SCALE = round(0.000603 / 0.00065, 4)


def stanag_got():
    models = [f"module {MODULE} {{\n"]
    items = [f"module {MODULE} {{\n"]
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for s in GOM_STANAGS:
        mag = s['item']
        models.append(f"""
    model {mag}_GoT {{
        mesh     = {s['mesh']},
        texture  = {s['texture']},
        cullFace = None,
        scale    = {STANAG_GOT_SCALE:.4f},
{m249_attachment('Bip01_Prop2', s['prop2'] or GOM_STANAG_PROP2)}    }}
""")
        items.append(f"""
    item {mag}_Hand {{
        DisplayCategory  = WeaponMagazine,
        ItemType         = base:normal,
        Icon             = {s['icon']},
        Weight           = 0.0,
        Hidden           = true,
        StaticModel      = {MODULE}.{mag}_GoT,
        WorldStaticModel = {MODULE}.{mag}_GoT,
    }}
""")
        names[f'{MODULE}.{mag}_Hand'] = s['name']
    models.append("}\n")
    items.append("}\n")
    write('scripts/GunsOfTien/models_stanag.txt', ''.join(models))
    write('scripts/GunsOfTien/items_stanag.txt', ''.join(items))
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


def smg_suppressor():
    models = [f"module {MODULE} {{\n"]
    items = [f"module {MODULE} {{\n"]
    for part, ptype, weight, _ in SMG9_PARTS:
        models.append(f"""
    model {part} {{
        mesh     = weapons/parts/GunsOfTien_SMG9_parts|{part},
        texture  = weapons/GunsOfTien/{part},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}

    model {part}_GoT {{
        mesh     = weapons/parts/GunsOfTien_SMG9_parts|{part},
        texture  = weapons/GunsOfTien/{part},
        scale    = {GOT_PART_SCALE:.4f},
    }}

    model {part}_MP5 {{
        mesh     = weapons/parts/GunsOfTien_SMG9_parts|{part},
        texture  = weapons/GunsOfTien/{part},
        scale    = {MP5_PART_SCALE:.4f},
    }}
""")
        legacy = part == SMG9_LEGACY      # looks like GoM's mount
        wear = ''
        if ptype == 'Canon':
            cmax, chance = MK9_DURABILITY
            wear = (f"\n        ConditionMax              = {cmax},"
                    f"\n        ConditionLowerChanceOneIn = {chance},")
        items.append(f"""
    item {part} {{{wear}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = {'Muzzle_Mount_Device' if legacy else f'GunsOfTien_{part}'},
        Weight           = {weight},
        WeightModifier   = {weight},
        MountOn          = {GOM_9MM_PISTOLS + ';' + SMG9_GUNS},
        PartType         = {ptype},
        WorldStaticModel = {'MarzGuns.Muzzle_Mount_Device' if legacy else f'{MODULE}.{part}'},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
    for can in GOM_9MM_CANS:
        models.append(f"""
    model {can}_GoT {{
        mesh     = weapons/parts/suppressors|{can},
        texture  = weapons/parts/suppressors/{can},
        cullFace = None,
        scale    = {GOT_PART_SCALE:.4f},
    }}

    model {can}_MP5 {{
        mesh     = weapons/parts/suppressors|{can},
        texture  = weapons/parts/suppressors/{can},
        cullFace = None,
        scale    = {MP5_PART_SCALE:.4f},
    }}
""")
    models.append("}\n")
    items.append("}\n")
    write('scripts/GunsOfTien/models_suppressors.txt', ''.join(models))
    write('scripts/GunsOfTien/items_suppressors.txt', ''.join(items))
    write('scripts/GunsOfTien/fixing_suppressors.txt', f"""module Base {{
    fixing Fix Mk9_Suppressor {{
        Require = {MODULE}.Mk9_Suppressor,
        Fixer   = MarzGuns.RepairPack; Aiming=5,
        Fixer   = {MODULE}.Mk9_Suppressor; MetalWelding=2,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for part, _, _, name in SMG9_PARTS:
        names[f'{MODULE}.{part}'] = name
    names[NINE_MOUNT] = NINE_MOUNT_NAME          # GoM's, renamed (translations merge by key, the later mod wins)
    names.update(NINE_CAN_NAMES)
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# The real muzzle devices (scripts/muzzle_devices.py, one table for every tool): the main mod's items and models (the
# SureFire ones are Post-93's, post93/gen_post93_guns.py), their names, and the Lua table MuzzleFamilies.lua and
# Tooltips.lua read. Meshes and textures: scripts/build_muzzle_devices.py; icons: scripts/make_muzzle_device_art.py.
def muzzle_devices():
    models = [f"module {MODULE} {{\n"]
    items = [f"module {MODULE} {{\n"]
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for d in MD.of_mod('main'):
        node = d['node']
        weight = MD.weight_of(d)
        # a choke's stats are the engine's part modifiers (muzzle_devices.py CHOKES)
        stats = (f"\n        ProjectileSpreadModifier = {d['spread']:g},\n        MaxRangeModifier = {d['range']:g},"
                 if d['kind'] == 'choke' else '')
        # a device drawn at another proportion than it was built (`drawn`, game units per mm)
        scale = (f"\n        scale    = {round(d['drawn'] / d['scale'], 4):.4f}," if d.get('drawn') else '')
        models.append(f"""
    model {node} {{
        mesh     = weapons/parts/GunsOfTien_muzzle_devices|{node},
        texture  = weapons/GunsOfTien/{node},{scale}
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
        items.append(f"""
    item {node} {{{MD.durability_of(d)}
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTien_{d.get('looks_as', node)},
        Weight           = {weight},
        WeightModifier   = {weight},{stats}
        MountOn          = {';'.join(d['guns'])},
        PartType         = Canon,
        WorldStaticModel = {MODULE}.{d.get('looks_as', node)},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
        names[MD.full_type(d)] = d['name']
    # the family mounts of the calibres that had none (MD.MOUNTS): GoM's mount in the hand and on the floor
    for m in MD.MOUNTS:
        items.append(f"""
    item {m['node']} {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = Muzzle_Mount_Device,
        Weight           = {MD.MOUNT_WEIGHT},
        WeightModifier   = {MD.MOUNT_WEIGHT},
        MountOn          = {';'.join(m['guns'])},
        PartType         = CanonMount,
        WorldStaticModel = MarzGuns.Muzzle_Mount_Device,
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
        names[f"{MODULE}.{m['node']}"] = m['name']
    models += MD.models_of('main')
    models.append("}\n")
    items.append("}\n")
    write('scripts/GunsOfTien/fixing_muzzle_devices.txt', "module Base {\n" + MD.fixing_of('main') + "}\n")
    write('scripts/GunsOfTien/models_muzzle_devices.txt', ''.join(models))
    write('scripts/GunsOfTien/items_muzzle_devices.txt', ''.join(items))
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    write('lua/shared/GunsOfTien/MuzzleDevicesTable.lua', MD.lua_table())
    write('lua/shared/GunsOfTien/MuzzleDeviceKinds.lua', MD.lua_kinds())



# Cheek pads (docs/cheekpad_coverage.md, TODO.md "Cheek pads"): one item per kind of part, PartType Cheekpad (a
# screwdriver to fit or remove it: shared/GunsOfTien/CheekPads.lua registers the tool), drawn on each gun by a model of
# its own (built round that gun's stock by scripts/build_cheekpads.py, in the gun's own space, so it is drawn at a
# `cheekpad` point at the gun's origin; CheekPads.lua adds the point and the model line to GoM's guns). The floor
# model is the first gun's, lying on its plain right side (floor_point, the offcuts' rule).
CHEEKPAD_BOUNDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cheekpad_bounds.json')
CHEEKPADS = {
    # item: (name, weight, node kind (CHEEKPAD_<KIND>_<GUN>, build_cheekpads.py NODE), { model node suffix: gun item })
    # the M1D-style lace-on pad (docs/cheekpad_coverage.md "One design per family"); the item id keeps its first name
    'Leather_Cheek_Pad': ('Lace-On Leather Cheek Pad', 0.2, 'LEATHER', {'MOSIN': 'MarzGuns.MOSIN', 'M1_GARAND': 'MarzGuns.M1_GARAND',
                                                             'M1903': 'MarzGuns.M1903', 'M14': 'MarzGuns.M14',
                                                             'SKS': 'MarzGuns.SKS'}),
    # the Russian UP-1 clamp-on riser for AK stocks (a polymer bar on a steel side plate, screwed on)
    'UP1_Cheek_Riser': ('UP-1 Cheek Riser', 0.25, 'UP1', {'AK47': 'MarzGuns.AK47', 'AK74': 'MarzGuns.AK74',
                                                         'RPK': 'GunsOfTien.RPK', 'RPK74': 'GunsOfTien.RPK74',
                                                         'RPD': 'GunsOfTien.RPD'}),
    # no pad on the shotguns (Guns of Marz's Shellholder, GoMAttachments.lua), the lever guns, Model 70, Remington 700
    # or M24 (the Cartridge Holder, round_holders())
    # a laced Cordura cheek rest with a foam roll (build_nylon_rest.py, files of its own; the first was taken out)
    'Nylon_Cheek_Rest': ('Nylon Cheek Rest', 0.25, 'NYLON', {
        'MINI_14': 'MarzGuns.MINI_14', 'AC556': 'GunsOfTien.AC556', 'CAMP_CARBINE': 'MarzGuns.CAMP_CARBINE',
        'FAL': 'MarzGuns.FAL'}),
    # polymer risers: the A2 fixed stocks, HK's fixed stocks, the P90 TR (Haga's), the AUGs (Tact-Wrap's, Cordura)
    # the adjustable saddle (build_universal_pad.py), beside the HK piece and the AUG rest, and the A2 stocks' only pad
    'Universal_Cheek_Pad': ('Universal Cheek Pad', 0.3, 'UNIVERSAL', {
        'M16A1': 'MarzGuns.M16A1', 'M16A2': ['MarzGuns.M16A2', 'MarzGuns.M16A3'], 'M16A2_M203': 'MarzGuns.M16A2_M203',
        'AR15': 'MarzGuns.AR15', 'SR25': 'GunsOfTien.SR25', 'MK11': 'GunsOfTienPost93.MK11',
        'MP5A2': 'MarzGuns.MP5A2', 'G3': 'MarzGuns.G3',
        'AUG': 'GunsOfTien.AUG', 'AUGA3': 'GunsOfTienPost93.AUGA3', 'AUGPARA': 'GunsOfTienPost93.AUGPARA',
        'AUGHBAR': 'GunsOfTienPost93.AUGHBAR'}),
    'HK_Cheek_Piece': ('HK Cheek Piece', 0.1, 'HK', {'MP5A2': 'MarzGuns.MP5A2', 'G3': 'MarzGuns.G3'}),
    'P90_Cheek_Riser': ('P90 Cheek Riser', 0.1, 'P90', {'P90TR': 'GunsOfTienPost93.P90TR'}),
    'AUG_Cheek_Rest': ('AUG Cheek Rest', 0.15, 'AUG', {
        'AUG': 'GunsOfTien.AUG', 'AUGA3': 'GunsOfTienPost93.AUGA3', 'AUGPARA': 'GunsOfTienPost93.AUGPARA',
        'AUGHBAR': 'GunsOfTienPost93.AUGHBAR'}),
}


def cheekpads():
    bounds = json.load(open(CHEEKPAD_BOUNDS))
    bounds.update(json.load(open(os.path.join(os.path.dirname(CHEEKPAD_BOUNDS), 'nylon_rests.json'))))
    universal = json.load(open(os.path.join(os.path.dirname(CHEEKPAD_BOUNDS), 'universal_pads.json')))
    models = [f"module {MODULE} {{\n"]
    items = [f"module {MODULE} {{\n"]
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    table = []
    for item, (name, weight, kind, guns) in CHEEKPADS.items():
        for suffix in guns:
            node = f"CHEEKPAD_{kind}_{suffix}"
            mesh, texture = {'NYLON': ('NylonRests', 'NYLONREST'), 'UNIVERSAL': ('UniversalPads', 'UNIVERSALPAD')}.get(
                kind, ('CheekPads', 'CHEEKPADS' if kind == 'LEATHER' else 'HARDPADS'))
            box = (universal if kind == 'UNIVERSAL' else bounds)[suffix]['bounds']
            models.append(f"""
    model {node} {{
        mesh     = weapons/parts/GunsOfTien_{mesh}|{node},
        texture  = weapons/GunsOfTien/{texture},

        attachment world {{
            offset = {floor_point(box)},
            rotate = 90.0000 0.0000 -90.0000,
        }}
    }}
""")
        first = f"CHEEKPAD_{kind}_{next(iter(guns))}"
        mount = [g for v in guns.values() for g in (v if isinstance(v, list) else [v])]
        for suffix, gs in guns.items():
            for gun in (gs if isinstance(gs, list) else [gs]):
                extra = ['GunsOfTien.MOSIN_SAWNBARREL'] if gun == 'MarzGuns.MOSIN' else []   # its sawn-barrel model
                table.append(f'    ["{MODULE}.{item}"] = T["{MODULE}.{item}"] or {{}},\n'
                             f'    T["{MODULE}.{item}"]["{gun}"] = {{ model = "{MODULE}.CHEEKPAD_{kind}_{suffix}", '
                             f'gunModels = {{ {", ".join(chr(34) + m + chr(34) for m in [gun] + extra)} }} }},\n')
        items.append(f"""
    item {item} {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTien_{item},
        Weight           = {weight},
        WeightModifier   = {weight},
        MountOn          = {';'.join(mount)},
        PartType         = Cheekpad,
        WorldStaticModel = {MODULE}.{first},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""")
        names[f"{MODULE}.{item}"] = name
    models.append("}\n")
    items.append("}\n")
    write('scripts/GunsOfTien/models_cheekpads.txt', ''.join(models))
    write('scripts/GunsOfTien/items_cheekpads.txt', ''.join(items))
    lua = ["-- Generated by scripts/gen_scripts.py cheekpads(): cheek part -> gun -> its pad model and the gun models that\n"
           "-- draw it (CheekPads.lua adds the points and lines). Do not edit.\n", "local T = {}\n"]
    for line in table:
        a, b = line.split(',\n', 1)
        key = a.split('"')[1]
        lua.append(f'T["{key}"] = T["{key}"] or {{}}\n' + b.replace('    T[', 'T[').rstrip(',\n') + '\n')
    lua.append("return T\n")
    write('lua/shared/GunsOfTien/CheekPadsTable.lua', ''.join(lua))
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')

# Cartridge Holder (user, 2026-12-13: the bolt-action rifles, then the lever guns but the 1873 Short Carbine, get GoM's shell holder "but it's their calibre instead"):
# scripts/build_round_holders.py's models, one per rifle; GoM's Shellholder's part type, weight and tools (none).
# shared/GunsOfTien/StockAmmo.lua adds the points and lines and the faster reload.
ROUND_HOLDER_GUNS = ['M24', 'REMINGTON_700', 'MODEL_70', 'M1903', 'MOSIN', 'W1894', 'M1895', 'W1873']


def round_holders():
    bounds = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round_holders.json')))
    models = ''.join(f"""
    model ROUNDHOLDER_{gun} {{
        mesh     = weapons/parts/GunsOfTien_RoundHolders|ROUNDHOLDER_{gun},
        texture  = weapons/GunsOfTien/ROUNDHOLDERS,

        attachment world {{
            offset = {floor_point(bounds[gun]['bounds'])},
            rotate = 90.0000 0.0000 -90.0000,
        }}
    }}
""" for gun in ROUND_HOLDER_GUNS)
    write('scripts/GunsOfTien/models_round_holders.txt', f"module {MODULE} {{\n{models}}}\n")
    write('scripts/GunsOfTien/items_round_holders.txt', f"""module {MODULE} {{

    item Cartridge_Holder {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTien_Cartridge_Holder,
        Weight           = 0.7,
        WeightModifier   = 0.7,
        MountOn          = {';'.join('MarzGuns.' + gun for gun in ROUND_HOLDER_GUNS)},
        PartType         = Shellholder,
        WorldStaticModel = {MODULE}.ROUNDHOLDER_{ROUND_HOLDER_GUNS[0]},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f"{MODULE}.Cartridge_Holder"] = 'Cartridge Holder'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# P90 and AUG stock pads (user, 2026-12-13): scripts/build_buttpads.py's models, vanilla's Recoil Pad part type, weight and
# tool; shared/GunsOfTien/StockPads.lua adds the points, lines and the bonus. item: (name, {gun: model node}), the first
# gun's model on the floor
BUTT_PADS = {
    'P90_Stock_Pad': ('P90 Stock Pad', {'GunsOfTien.P90': 'P90', 'GunsOfTienPost93.P90TR': 'P90',
                                        'GunsOfTienPost93.PS90': 'PS90'}),
    'AUG_Stock_Pad': ('AUG Stock Pad', {'GunsOfTien.AUG': 'AUG', 'GunsOfTienPost93.AUGA3': 'AUG',
                                        'GunsOfTienPost93.AUGPARA': 'AUG', 'GunsOfTienPost93.AUGHBAR': 'AUG'}),
}


def butt_pads():
    bounds = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'butt_pads.json')))
    models = ''.join(f"""
    model BUTTPAD_{node} {{
        mesh     = weapons/parts/GunsOfTien_ButtPads|BUTTPAD_{node},
        texture  = weapons/GunsOfTien/BUTTPADS,

        attachment world {{
            offset = {floor_point(bounds[node]['bounds'])},
            rotate = 90.0000 0.0000 -90.0000,
        }}
    }}
""" for node in ('P90', 'PS90', 'AUG'))
    write('scripts/GunsOfTien/models_butt_pads.txt', f"module {MODULE} {{\n{models}}}\n")
    items = ''.join(f"""
    item {item} {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTien_{item},
        Weight           = 0.1,
        WeightModifier   = 0.1,
        MountOn          = {';'.join(guns)},
        PartType         = RecoilPad,
        WorldStaticModel = {MODULE}.BUTTPAD_{next(iter(guns.values()))},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
""" for item, (_, guns) in BUTT_PADS.items())
    write('scripts/GunsOfTien/items_butt_pads.txt', f"module {MODULE} {{\n{items}}}\n")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names.update({f"{MODULE}.{item}": name for item, (name, _) in BUTT_PADS.items()})
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Sawn-off stocks (shared/GunsOfTien/SawnStock.lua, scripts/build_sawn_stocks.py): GoM's three break-action shotguns,
# the guns whose barrels GoM lets you saw off, get a hidden integrated stock part (the wooden stock, fitted at spawn)
# that the "Saw Off Shotgun Stock" recipe replaces with its sawn-off twin. The stockless body mesh is
# GunsOfTien_SawnStocks.fbx; Gunworks' ConditionalModel shows it while the sawn-off part is fitted: <GUN>_SAWNSTOCK
# with GoM's muzzle point (full barrels), <GUN>_SAWNSTOCK_SHORT with the muzzle at the end of GoM's sawn-off barrels
# (their mesh's front, measured 2026-10-19), so the flash leaves the real muzzle. The three holster points turn the
# upright rifle-held model the way GoM's pistols are modelled (upside down), as the P90's rifle_back does the other way.
# gun: (English name as GoM's barrel parts, GoM's muzzle offset, front of GoM's sawn-off barrel)
SAWN_STOCK_GUNS = {
    'DOUBLEBARREL': ('Double Barrel', (0.0, 0.4830, 0.0217), 0.3410),
    'STEVENS_555': ('Model 555', (0.0, 0.5418, 0.0250), 0.4180),
    'TOZ34': ('TOZ-34', (0.0, 0.5213, 0.0180), 0.3820),
}
SAWN_STOCK_WEIGHT = -0.5      # the buttstock sawn away (GoM's barrels: 3.0 full, 1.0 sawn off)
HOLSTER_POINTS = ('holster_right', 'holster_left', 'ShoulderHolster')
# The pieces sawn away are items (user, 2026-10-19), weighing what the gun or the barrels lose, so nothing appears or
# vanishes: the stock 0.5 (fuel and charcoal like Unusable Wood, which burns by weight), the barrel ends 2.0 (GoM's 3.0 ->
# 1.0; steel tagged "large" for smelting, 4 crucible uses = one Steel Bar, as vanilla's 2.0 Steel Bar). Meshes:
# build_sawn_stocks.py, bounds in sawn_offcuts.json; icons: make_offcut_art.py.
STOCK_OFFCUT_WEIGHT = -SAWN_STOCK_WEIGHT
BARREL_OFFCUTS_WEIGHT = 2.0
OFFCUT_BOUNDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sawn_offcuts.json')

# GoM's Mosin-Nagant sawn into an Obrez (3.5.0, 2026-10-29; shared/GunsOfTien/SawnStock.lua): two integrated parts,
# the stock (sawn off behind the grip, any saw) and the barrel (sawn off ahead of the rear sight with the forend, the
# front sight moved back; GoM's barrel recipe's metal saws), each a recipe of its own. Gunworks' ConditionalModel shows
# MOSIN_SAWNSTOCK, MOSIN_SAWNBARREL or MOSIN_OBREZ (both: fits a holster, the three holster points turning it as on the
# shotguns). Meshes in GunsOfTien_SawnStocks.fbx, texture GoM's MOSIN. The values below are those of the published
# 3.5.0 scripts: the generator changes and the Mosin part of build_sawn_stocks.py made on the Mac were lost, so the
# points and the offcuts' floor points are kept here as written then (not measured from sawn_offcuts.json, which has
# no Mosin entry), and the FBX / icons must not be rebuilt by build_sawn_stocks.py / make_offcut_art.py until they
# know the Mosin again (they would drop its nodes and icons).
# 2026-12-01: GoM moved its Mosin 0.0344 back in the hands (the same mesh; its MOSIN.fbx of 2026-10-30, the day after
# 3.5.0) and re-placed its scope, rail and bayonet points, and our copies kept the old place for a month: a Mosin
# jumped forward when sawn (found by scripts/gom_drift.py's COPY check). The three body nodes were moved by
# scripts/move_nodes.py (-0.0344; 96% of their vertices lie on GoM's mesh again, the rest are our cuts), and the
# points below are GoM's current ones for its own model (muzzle 0.5732, scope, rail_up, bayonet; bolt_fired and
# world it never changed), the sawn barrel's muzzle the old one less 0.0344. Until then: muzzle 0.6076 / 0.3250,
# z 0.0223, scope (0.1611, 0.0521), rail_up (0.1262, 0.0286), bayonet 0.5270.
MOSIN_TEX = 'weapons/firearms/bolt_rifles/MOSIN'
MOSIN_MUZZLE_Z = 0.0214
MOSIN_MUZZLE_Y = {'SAWNSTOCK': 0.5732, 'SAWNBARREL': 0.2906, 'OBREZ': 0.2906}   # GoM's full barrel, the sawn-off one
MOSIN_POINTS = [                          # name, offset, rotate (every model; bayonet only with the full barrel)
    ('bolt_fired', (-0.0207, -0.0458, 0.0199), (180.0, 89.6841, 180.0)),
    ('world', (0.0200, 0.1300, 0.0000), (180.0, 0.0, 180.0)),
    ('scope', (0.0000, 0.0762, 0.0395), (0.0, 0.0, 0.0)),
    ('rail_up', (0.0000, 0.0883, 0.0172), (0.0, 0.0, 0.0)),
]
MOSIN_BAYONET = (0.0000, 0.5040, 0.0006)
# offcut: (item, node, weight, floor point, tooltip, tags, display category)
MOSIN_OFFCUTS = [
    ('StockOffcut', 'STOCK_OFFCUT', 0.5, (-0.0100, -0.0879, -0.0352), 'Tooltip_GunsOfTien_StockOffcut',
     'base:isfirefuel;base:makewoodcharcoalsmall', 'Junk'),
    ('BarrelOffcut', 'BARREL_OFFCUT', 0.6, (-0.0039, 0.4661, 0.0170), 'Tooltip_GunsOfTien_BarrelOffcut',
     'base:hasmetal;base:smeltablesteelsmall', 'Material'),
    ('ForendOffcut', 'FOREND_OFFCUT', 0.3, (-0.0081, 0.4210, 0.0177), 'Tooltip_GunsOfTien_StockOffcut',
     'base:isfirefuel;base:makewoodcharcoalsmall', 'Junk'),
]
# integrated parts: (suffix, part type, weight modifier)
MOSIN_PARTS = [('Stock', 'StockIntegrated', 0.0), ('Stock_Sawnoff', 'StockIntegrated', SAWN_STOCK_WEIGHT),
               ('Barrel', 'BarrelIntegrated', 0.0), ('Barrel_Sawnoff', 'BarrelIntegrated', -0.9)]


def mosin_point(name, offset, rotate):
    return f"""
        attachment {name} {{
            offset = {offset[0]:.4f} {offset[1]:.4f} {offset[2]:.4f},
            rotate = {rotate[0]:.4f} {rotate[1]:.4f} {rotate[2]:.4f},
        }}
"""


def mosin_scripts(holsters):
    """The Obrez's model and item blocks (appended after the shotguns', as published)."""
    models, items = [], []
    for kind in ('SAWNSTOCK', 'SAWNBARREL', 'OBREZ'):
        body = mosin_point('muzzle', (0.0, MOSIN_MUZZLE_Y[kind], MOSIN_MUZZLE_Z), (-90.0, 0.0, -180.0))
        # the 7.62x54mmR mount and the Bramit (muzzle_devices.py): the bore's front on these meshes (0.5729 /
        # 0.2903, z 0.0217: GoM's own Mosin gets the same point from MuzzleFamilies.lua)
        body += mosin_point('canon', (0.0, MOSIN_MUZZLE_Y[kind] - 0.0003, 0.0217), (0.0, 0.0, 0.0))
        body += ''.join(mosin_point(*pt) for pt in MOSIN_POINTS)
        if kind == 'SAWNSTOCK':
            body += mosin_point('bayonet', MOSIN_BAYONET, (0.0, 0.0, 0.0))
        if kind == 'OBREZ':
            body += holsters
        models.append(f"""
    model MOSIN_{kind} {{
        mesh     = weapons/firearms/GunsOfTien_SawnStocks|MOSIN_BODY_{kind},
        texture  = {MOSIN_TEX},
        cullFace = None,
{body}    }}
""")
    for item, node, weight, floor, tip, tags, category in MOSIN_OFFCUTS:
        models.append(f"""
    model MOSIN_{item} {{
        mesh     = weapons/firearms/GunsOfTien_SawnStocks|MOSIN_{node},
        texture  = {MOSIN_TEX},
        cullFace = None,

        attachment world {{
            offset = {floor[0]:.4f} {floor[1]:.4f} {floor[2]:.4f},
            rotate = 90.0000 0.0000 -90.0000,
        }}
    }}
""")
        items.append(f"""
    item MOSIN_{item} {{
        DisplayCategory  = {category},
        ItemType         = base:normal,
        Weight           = {weight:.1f},
        Icon             = GunsOfTien_MOSIN_{item},
        WorldStaticModel = {MODULE}.MOSIN_{item},
        Tooltip          = {tip},
        Tags             = {tags},
    }}
""")
    for suffix, part, weight in MOSIN_PARTS:
        items.append(f"""
    item MOSIN_{suffix} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {part},
        Weight          = 0.0,
        WeightModifier  = {weight:.1f},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    return models, items


def floor_point(bounds):
    """The `world` point of an offcut: GoM's floor rotation for parts (90 0 -90, which the engine inverts: the model
    lies on its side, its x up), offset so that it rests on the floor (lowest x) centred along y and z."""
    (x0, y0, z0), (x1, y1, z1) = bounds
    return f"{x0:.4f} {(y0 + y1) / 2:.4f} {(z0 + z1) / 2:.4f}"


def sawn_stocks():
    offcuts = json.load(open(OFFCUT_BOUNDS))
    models = [f"module {MODULE} {{\n"]
    items = [f"module {MODULE} {{\n"]
    for gun, (_, (mx, my, mz), short_y) in SAWN_STOCK_GUNS.items():
        holsters = ''.join(f"""
        attachment {p} {{
            offset = 0.0000 0.0000 0.0000,
            rotate = -180.0000 0.0000 -180.0000,
        }}
""" for p in HOLSTER_POINTS)
        for suffix, y in (('', my), ('_SHORT', short_y)):
            models.append(f"""
    model {gun}_SAWNSTOCK{suffix} {{
        mesh     = weapons/firearms/GunsOfTien_SawnStocks|{gun}_BODY_SAWNSTOCK,
        texture  = weapons/firearms/shotguns/{gun},
        cullFace = None,

        attachment muzzle {{
            offset = {mx:.4f} {y:.4f} {mz:.4f},
            rotate = -90.0000 0.0000 -180.0000,
        }}

        attachment world {{
            offset = 0.0200 0.1300 0.0000,
            rotate = 180.0000 0.0000 180.0000,
        }}
{holsters}    }}
""")
        for item, node, bounds in (('StockOffcut', 'STOCK_OFFCUT', offcuts[gun]['stock']),
                                   ('BarrelOffcuts', 'BARREL_OFFCUTS', offcuts[gun]['barrels'])):
            models.append(f"""
    model {gun}_{item} {{
        mesh     = weapons/firearms/GunsOfTien_SawnStocks|{gun}_{node},
        texture  = weapons/firearms/shotguns/{gun},
        cullFace = None,

        attachment world {{
            offset = {floor_point(bounds)},
            rotate = 90.0000 0.0000 -90.0000,
        }}
    }}
""")
        items.append(f"""
    item {gun}_StockOffcut {{
        DisplayCategory  = Junk,
        ItemType         = base:normal,
        Weight           = {STOCK_OFFCUT_WEIGHT:.1f},
        Icon             = GunsOfTien_{gun}_StockOffcut,
        WorldStaticModel = {MODULE}.{gun}_StockOffcut,
        Tooltip          = Tooltip_GunsOfTien_StockOffcut,
        Tags             = base:isfirefuel;base:makewoodcharcoalsmall,
    }}

    item {gun}_BarrelOffcuts {{
        DisplayCategory  = Material,
        ItemType         = base:normal,
        Weight           = {BARREL_OFFCUTS_WEIGHT:.1f},
        Icon             = GunsOfTien_{gun}_BarrelOffcuts,
        WorldStaticModel = {MODULE}.{gun}_BarrelOffcuts,
        Tooltip          = Tooltip_GunsOfTien_BarrelOffcuts,
        Tags             = base:hasmetal;base:smeltablesteellarge,
    }}
""")
        for suffix, weight in (('', 0.0), ('_Sawnoff', SAWN_STOCK_WEIGHT)):
            items.append(f"""
    item {gun}_Stock{suffix} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = StockIntegrated,
        Weight          = 0.0,
        WeightModifier  = {weight:.1f},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    mosin_models, mosin_items = mosin_scripts(holsters)
    models += mosin_models
    items += mosin_items
    models.append("}\n")
    items.append("}\n")
    guns = ';'.join(f"MarzGuns.{gun}" for gun in SAWN_STOCK_GUNS)
    recipe = f"""/* Sawing the walnut buttstock off GoM's break-action shotguns behind the pistol grip, and the stock and barrel off
   GoM's Mosin-Nagant (the Obrez) (shared/GunsOfTien/SawnStock.lua). Any saw cuts wood, the barrel takes GoM's barrel
   recipe's metal saws; the gun is kept and gets its sawn-off part in OnCreate, which also hands over the offcuts (no
   outputs block, as vanilla's gas mask filter recipes). */

module Base {{

	craftRecipe GunsOfTien_SawOffShotgunStock
	{{
		timedAction = SawOffShotgun,
		time = 150,
		OnTest = GunsOfTien_SawnStock.OnTest,
		OnCreate = GunsOfTien_SawnStock.OnCreate,
		ToolTip = Tooltip_Recipe_GunsOfTien_SawOffShotgunStock,
		Tags = InHandCraft,
		category = Weaponry,
		inputs
		{{
			item 1 tags[base:saw;base:smallsaw;base:metalsaw;base:crudesaw] mode:keep flags[Prop1;MayDegrade],
			item 1 [{guns}] mode:keep flags[Prop2],
		}}
	}}

	craftRecipe GunsOfTien_SawOffRifleStock
	{{
		timedAction = SawOffShotgun,
		time = 150,
		OnTest = GunsOfTien_SawnStock.OnTest,
		OnCreate = GunsOfTien_SawnStock.OnCreate,
		ToolTip = Tooltip_Recipe_GunsOfTien_SawOffRifleStock,
		Tags = InHandCraft,
		category = Weaponry,
		inputs
		{{
			item 1 tags[base:saw;base:smallsaw;base:metalsaw;base:crudesaw] mode:keep flags[Prop1;MayDegrade],
			item 1 [MarzGuns.MOSIN] mode:keep flags[Prop2],
		}}
	}}

	craftRecipe GunsOfTien_SawOffRifleBarrel
	{{
		timedAction = GunsOfTien_SawOffShotgunBarrels,
		time = 200,
		OnTest = GunsOfTien_SawnStock.OnTestBarrel,
		OnCreate = GunsOfTien_SawnStock.OnCreateBarrel,
		ToolTip = Tooltip_Recipe_GunsOfTien_SawOffRifleBarrel,
		Tags = InHandCraft,
		category = Weaponry,
		inputs
		{{
			item 1 tags[base:metalsaw;base:smallsaw] mode:keep flags[Prop1;MayDegrade],
			item 1 [MarzGuns.MOSIN] mode:keep flags[Prop2],
		}}
	}}
}}
"""
    # GoM's barrel recipe uses vanilla's SawOffShotgun action, whose sound is the carpentry saw (Sawing, right for the
    # walnut stock); a hacksaw through steel barrels gets the metalworking one (CraftMetalSawing, vanilla's
    # SawSmallItemMetal). The game has only those two saw sounds. A recipe resolves its timedAction in OnScriptsLoaded,
    # before Lua, so SawnStock.lua hands this one to the action instead (ISHandcraftAction.new).
    timed = """/* The barrel cut's timed action (shared/GunsOfTien/SawnStock.lua): vanilla's SawOffShotgun with the metal sawing sound. */

module Base {

	timedAction GunsOfTien_SawOffShotgunBarrels
	{
		metabolics = MediumWork,
		actionAnim = SawOffShotgun,
		sound = CraftMetalSawing,
		prop1 = Base.Hacksaw,
		muscleStrainFactor = 0.0133,
		muscleStrainSkill = Strength,
		muscleStrainParts = Hand_R;ForeArm_R;UpperArm_R,
	}
}
"""
    write('scripts/GunsOfTien/timedactions_sawnstocks.txt', timed)
    write('scripts/GunsOfTien/models_sawnstocks.txt', ''.join(models))
    write('scripts/GunsOfTien/items_sawnstocks.txt', ''.join(items))
    write('scripts/GunsOfTien/recipes_sawnstocks.txt', recipe)
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for gun, (name, _, _) in SAWN_STOCK_GUNS.items():
        # GoM's style: "Double Barrel" / "Double Barrel Sawnoff"; shown in the gun tooltip's "Stock (Integrated)" row
        names[f'{MODULE}.{gun}_Stock'] = f'{name} Stock'
        names[f'{MODULE}.{gun}_Stock_Sawnoff'] = f'{name} Stock Sawnoff'
        names[f'{MODULE}.{gun}_StockOffcut'] = f'{name} Stock Offcut'
        # GoM calls the Double Barrel's barrels "Double Barrel" and the others' "<gun> Barrel"
        names[f'{MODULE}.{gun}_BarrelOffcuts'] = f'{name} Offcuts' if gun == 'DOUBLEBARREL' else f'{name} Barrel Offcuts'
    # the integrated parts name their state in the gun tooltip's "Stock (Integrated)" / "Barrel (Integrated)" rows
    # (user, 2026-10-30: "Full Barrel"); both rows are ours on the Mosin, while a shotgun's barrel row is GoM's part,
    # so the shotguns' stocks keep GoM's style
    for suffix, label in (('Stock', 'Full Stock'), ('Stock_Sawnoff', 'Sawn-Off Stock'), ('Barrel', 'Full Barrel'),
                          ('Barrel_Sawnoff', 'Sawn-Off Barrel'), ('StockOffcut', 'Mosin-Nagant Stock Offcut'),
                          ('BarrelOffcut', 'Mosin-Nagant Barrel Offcut'),
                          ('ForendOffcut', 'Mosin-Nagant Forend Offcut')):
        names[f'{MODULE}.MOSIN_{suffix}'] = label
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    rec_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Recipes.json')
    rec = json.load(open(rec_path))
    rec['GunsOfTien_SawOffShotgunStock'] = 'Saw Off Shotgun Stock'
    rec['GunsOfTien_SawOffRifleStock'] = 'Saw Off Rifle Stock'
    rec['GunsOfTien_SawOffRifleBarrel'] = 'Saw Off Rifle Barrel'
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(rec, indent=2) + '\n')
    tip_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tips = json.load(open(tip_path))
    tips['Tooltip_Recipe_GunsOfTien_SawOffShotgunStock'] = (
        "Saws the stock off behind the grip.")
    tips['Tooltip_GunsOfTien_StockOffcut'] = (
        "As good as scrap wood.")
    tips['Tooltip_GunsOfTien_BarrelOffcuts'] = (
        "As good as a steel bar.")
    tips['Tooltip_GunsOfTien_BarrelOffcut'] = "As good as steel scrap."
    tips['Tooltip_Recipe_GunsOfTien_SawOffRifleStock'] = "Saws the buttstock off, leaving a pistol grip."
    tips['Tooltip_Recipe_GunsOfTien_SawOffRifleBarrel'] = (
        "Saws the barrel and forend off ahead of the rear sight and moves the front sight back.")
    tips['Tooltip_weapon_BarrelIntegrated'] = "Barrel (Integrated)"     # the tooltip row of the Mosin's barrel part
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tips, indent=2) + '\n')


# M249 Light Machine Gun (docs/design.md 4d, scripts/build_m249.py, shared/GunsOfTien/M249.lua): the PIP gun, fed from
# its own 200-round box or GoM's STANAG magazines, belt rounds as GoM's M60 shows its own (GoM's Bullet_1..9 parts,
# our round models), the feed cover as a part (closed, or open while reloading), GoM's M60 stats pattern.
M249_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm249_points.json')
M249_BOX = '556x45Box200_M249'
M249_STANAGS = [s['item'] for s in GOM_STANAGS]   # GoM's "STANAG" profile, read from GoM (gom_data.py)
# The feed cover swings open and shut in the reload clips one of these steps a frame (m249_reload.py's COVER_STEP, the
# clip's gotFeedCover events): hinged where `cover` is, turned up `d` degrees (cover_open is 70).
M249_COVER_STEPS = (10, 20, 30, 40, 50, 60)
M249_PARTS = [  # hidden integrated parts: (item, part type, weight, English name)
    ('M249_Feed_Cover_Closed', 'FeedCover', None, 'M249 Feed Cover (Closed)'),
    ('M249_Feed_Cover_Open', 'FeedCover', None, 'M249 Feed Cover (Open)'),
] + [('M249_Feed_Cover_%d' % d, 'FeedCover', None, 'M249 Feed Cover (Opening)') for d in M249_COVER_STEPS] + [
    ('M249_Integrated_Bipod_Folded', 'BipodIntegrated', None, 'M249 Integrated Bipod (Folded)'),
    ('M249_Integrated_Bipod_Deployed', 'BipodIntegrated', 0.7, 'M249 Integrated Bipod (Deployed)'),
]


def m249_attachment(name, point):
    o, r = point['offset'], point['rotate']
    return (f"        attachment {name} {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, "
            f"rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}\n")


# `canon` of the guns given their calibre family's muzzle parts on 2026-11-23 (shared/GunsOfTien/MuzzleFamilies.lua,
# which appends them to the parts' MountOn): the rear of the gun's own flash hider (M249), else the bore's front
# (SR-25), on the bore axis, from muzzle_audit.py's bore front and the barrel's vertex rings. The AUG A1 has the A3's
# barrel and point.
CANON = {'AUG': [0.0, 0.2557, 0.0262], 'M249': [0.0, 0.3963, 0.0422], 'SR25': [0.0, 0.5017, 0.0271]}
AR_MUZZLE_LINES = ["MarzGuns.AR_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device"] + \
    [f"MarzGuns.{p} MarzGuns.{p}" for p in ('LR2_Compensator', 'LX_Flashhider', 'Trix42_Muzzlebreak')]


def canon_point(gun):
    return m249_attachment('canon', dict(offset=CANON[gun], rotate=[0.0, 0.0, 0.0]))


def canon_lines(w, pairs):
    return [f"{w}{p} canon canon," for p in pairs]


# The off hand's magazine (Bip01_Prop2): GoM's load / unload nodes for its FAMAS (the AUGs' "famas_rifle") and M60 (the
# M249's "m60_lmg") show the magazine in the off hand through Gunworks' attachToHand, placed by the magazine model's
# own point of that name (CLAUDE.md "The off hand's point on magazines"). GoM's way: one rotate per animation,
# the magazine placed by hand, longer magazines sharing their short one's point, and a magazine that seats like
# another taking its point as it is (the FAL's 20 and the G36's 30 take the STANAG's). The AUGs' magazines are built
# like GoM's rifle magazines (origin at the feed lips, the gun's axes), so they take the STANAG's, the FAMAS's only
# magazine (post93/gen_post93_guns.py has the same point for the A3s' magazines).
GOM_STANAG_PROP2 = {'offset': [0.0200, 0.0538, -0.0146], 'rotate': [-94.9600, 23.4300, -89.8200]}
# GoM's M60 box is modelled in the M60's own space (drawn at its `magazine` point, the gun's origin, unturned), ours
# about its feed opening (drawn at the M249's `box` point, unturned), so the axes agree and only the origins differ:
# ours gets the M60 box's rotate with its middle (bounding box, game space) where the M60 box's is. Vertex means are
# no good here: both lean to the detailed feed opening (ours by 32 mm). Bounds measured from GoM's lmgs.fbx.
GOM_M60_BOX_PROP2 = {'offset': [-0.0657, 0.0593, -0.0856], 'rotate': [-64.1581, 20.8578, -90.9064]}
GOM_M60_BOX_BOUNDS = ([0.0354, 0.0406, -0.0201], [0.1242, 0.0878, 0.0689])


def rotate_xyz(rotate, v):
    """The engine's rotateXYZ (degrees, Rx . Ry . Rz) applied to v."""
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
    middle of bounds_from does in the hand (drawn = bone x point x mesh: offset + R (middle_from - middle_to))."""
    d = [(bounds_from[0][i] + bounds_from[1][i] - bounds_to[0][i] - bounds_to[1][i]) / 2 for i in range(3)]
    t = rotate_xyz(point['rotate'], d)
    return {'offset': [round(point['offset'][i] + t[i], 4) for i in range(3)], 'rotate': list(point['rotate'])}


def m249():
    pts = json.load(open(M249_POINTS))
    tex = 'weapons/GunsOfTien'
    out = [f"module {MODULE} {{\n", f"""
    model M249 {{
        mesh     = weapons/firearms/GunsOfTien_M249|M249_BODY,
        texture  = {tex}/M249,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'box', 'belt', 'cover', 'cover_open', 'integrated_bipod', 'bolt_fired',
                 'handle_back') + tuple(RAIL_POINTS.values()) + ('scope', 'foregrip', 'light_left', 'laser_right'):
        out.append(m249_attachment(name, pts[name]))
    out.append(canon_point('M249'))
    for d in M249_COVER_STEPS:
        out.append(m249_attachment('cover_%d' % d, dict(offset=pts['cover']['offset'], rotate=[-float(d), 0.0, 0.0])))
    out.append("    }\n")
    for node in ('M249_COVER', 'M249_BIPOD_FOLDED', 'M249_BIPOD_DEPLOYED', 'M249_BOLT', 'M249_HANDLE'):
        out.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTien_M249|{node},
        texture  = {tex}/M249,
        cullFace = None,
    }}
""")
    # the box lies on its side on the floor (floor_point), like the offcuts; the belt rounds share its texture
    b = pts['_bounds'][M249_BOX]
    out.append(f"""
    model {M249_BOX} {{
        mesh     = weapons/magazines/GunsOfTien_M249_box|{M249_BOX},
        texture  = {tex}/{M249_BOX},
        cullFace = None,
        attachment world {{ offset = {floor_point((b['min'], b['max']))}, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', prop2_moved(GOM_M60_BOX_PROP2, GOM_M60_BOX_BOUNDS, (b['min'], b['max'])))}    }}
""")
    for i in range(1, 10):
        out.append(f"""
    model 556x45_M249_{i} {{
        mesh     = weapons/magazines/GunsOfTien_M249_box|556x45_M249_{i},
        texture  = {tex}/{M249_BOX},
        cullFace = None,
    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTien/models_m249.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}{MODULE}.M249_Feed_Cover_Closed {MODULE}.M249_COVER cover cover,",
             f"{w}{MODULE}.M249_Feed_Cover_Open {MODULE}.M249_COVER cover_open cover_open,"]
    parts += [f"{w}{MODULE}.M249_Feed_Cover_{d} {MODULE}.M249_COVER cover_{d} cover_{d}," for d in M249_COVER_STEPS]
    parts += [f"{w}{MODULE}.M249_Integrated_Bipod_Folded {MODULE}.M249_BIPOD_FOLDED integrated_bipod integrated_bipod,",
              f"{w}{MODULE}.M249_Integrated_Bipod_Deployed {MODULE}.M249_BIPOD_DEPLOYED integrated_bipod "
              f"integrated_bipod,",
              f"{w}{MODULE}.{M249_BOX} {MODULE}.{M249_BOX} box box,"]
    parts += [f"{w}MarzGuns.{m} {MODULE}.{m}_GoT magazine magazine," for m in M249_STANAGS]   # at our size
    parts += [f"{w}MarzGuns.Bullet_{i} {MODULE}.556x45_M249_{i} belt belt," for i in range(1, 10)]
    # the cocking handle, GoM's bolt swap (bolt_lock = the origin, as GoM's)
    parts += [f"{w}MarzGuns.Bolt_Lock {MODULE}.M249_BOLT bolt_lock bolt_lock,",
              f"{w}MarzGuns.Bolt_Fired {MODULE}.M249_BOLT bolt_fired bolt_fired,",
              f"{w}{MODULE}.ChargingHandle_Forward {MODULE}.M249_HANDLE handle handle,",
              f"{w}{MODULE}.ChargingHandle_Back {MODULE}.M249_HANDLE handle_back handle_back,"]
    # GoM's optional rails, its own models, on the feed cover and round the handguard (build_m249.py RAIL_UP / RAIL_HG)
    parts += rail_parts({s: f'MarzGuns.Picatinny_Rail_{s}' for s in RAIL_POINTS}, M249_OPTICS, foregrips=True,
                        lights=True, lasers=True)
    # GoM's AR muzzle mount and devices, no rifle can (MuzzleFamilies.lua)
    parts += canon_lines(w, AR_MUZZLE_LINES)
    items = [f"module {MODULE} {{\n", f"""
    item M249 {{
        MinDamage                    = 1.0,
        MaxDamage                    = 1.8,
        CriticalChance               = 25.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 35,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 60,
        RecoilDelay                  = 15,
        MaxRange                     = 55.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['M249'][0]},
        MaxSightRange                = {SIGHT['M249'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.9,
        ConditionLowerChanceOneIn    = 210,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 1.8,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 5.3,
        MetalValue                   = 45.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_556x45,
        AmmoBox                      = MarzGuns.556x45_Box,
        MagazineType                 = {MODULE}.{M249_BOX},
        MaxAmmo                      = 200,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_M249,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.M249,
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
        SoundGain                    = 2.5,
        SoundRadius                  = 180,
        SoundVolume                  = 51,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
    }}

    item {M249_BOX} {{
        AmmoType         = swmg:bullet_556x45,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{M249_BOX},
        ItemType         = base:weaponpart,
        MaxAmmo          = 200,
        MountOn          = {MODULE}.M249,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = 0.8,
        WeightModifier   = 0.8,
        StaticModel      = {MODULE}.{M249_BOX},
        WorldStaticModel = {MODULE}.{M249_BOX},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""]
    for part, ptype, weight, _ in M249_PARTS:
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
    write('scripts/GunsOfTien/items_m249.txt', ''.join(items))
    # GoM repairs both its machine guns with Aiming=6 (its M16A2: 3)
    write('scripts/GunsOfTien/fixing_m249.txt', f"""module Base {{
    fixing Fix M249 {{
        Require = {MODULE}.M249,
        Fixer   = MarzGuns.RepairPack; Aiming=6,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.M249'] = 'M249 Light Machine Gun'
    names[f'{MODULE}.{M249_BOX}'] = 'M249 200Rds 5.56x45mm Box'
    for part, _, _, name in M249_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    tip_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tips = json.load(open(tip_path))
    tips['Tooltip_weapon_FeedCover'] = 'Feed Cover'          # the gun tooltip's row for the fitted cover part
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tips, indent=2) + '\n')


# Belt links (docs/design.md 4e, scripts/build_links.py, shared/GunsOfTien/BeltLinks.lua): the M249's M27 and GoM's
# M60's M13 disintegrating links, consumed when a belt box is filled and given back when it is fired or emptied.
# (item, box, per box, link weight, links made from one small metal sheet, English names). A box weighs 0.9 of its
# links, GoM's ammo box bonus, so packing always pays (user, 2026-10-25). Link weights on GoM's ammo scale (about
# 0.0007 a gram): M27 about 2.0 g, M13 about 4.35 g (user, 2026-11-11).
LINKS = [
    ('M27_Link', 'LinkBox_M27', 200, 0.0014, 50, 'M27 5.56mm Belt Link', 'Box of M27 Belt Links'),
    ('M13_Link', 'LinkBox_M13', 100, 0.003, 40, 'M13 7.62mm Belt Link', 'Box of M13 Belt Links'),
]
LINKS_BOUNDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'links_bounds.json')


def belt_links():
    bounds = json.load(open(LINKS_BOUNDS))
    models, items = [f"module {MODULE} {{\n"], [f"module {MODULE} {{\n"]
    recipes = ["/* Belt links: open / pack a box of them, and stamp them from a small sheet of metal (vanilla's metalworking\n"
               "   tools; shared/GunsOfTien/BeltLinks.lua puts them to use). */\n\nmodule Base {\n"]
    for link, box, per, weight, made, link_name, box_name in LINKS:
        for node in (link, box):
            b = bounds[node]
            models.append(f"""
    model {node} {{
        mesh     = weapons/parts/GunsOfTien_Links|{node},
        texture  = weapons/GunsOfTien/{node},
        attachment world {{ offset = {floor_point((b['min'], b['max']))}, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
        items.append(f"""
    item {link} {{
        DisplayCategory  = AmmoParts,
        ItemType         = base:normal,
        Icon             = GunsOfTien_{link},
        WorldStaticModel = {MODULE}.{link},
        Weight           = {weight},
        Tags             = base:hasmetal,
        ToolTip          = Tooltip_Item_GunsOfTien_{link},
    }}

    item {box} {{
        DisplayCategory  = AmmoParts,
        ItemType         = base:normal,
        Icon             = GunsOfTien_{box},
        WorldStaticModel = {MODULE}.{box},
        Weight           = {round(per * weight * 0.9, 3)},
        ToolTip          = Tooltip_Item_GunsOfTien_{box},
    }}
""")
        recipes.append(f"""
    craftRecipe GunsOfTien_Open{box} {{
        timedAction = OpenAmmoBox,
        time        = 15,
        category    = Packing,
        recipeGroup = OpenBox,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneInDark;CanBeDoneWhileWalking,
        inputs {{
            item 1 [{MODULE}.{box}] flags[Prop2;AllowFavorite;InheritFavorite],
        }}
        outputs {{
            item {per} {MODULE}.{link},
        }}
    }}

    craftRecipe GunsOfTien_Pack{box} {{
        timedAction = PlaceAmmoInBox,
        time        = 15,
        category    = Packing,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneWhileWalking,
        inputs {{
            item {per} [{MODULE}.{link}] flags[AllowFavorite;InheritFavorite],
        }}
        outputs {{
            item 1 {MODULE}.{box},
        }}
    }}

    craftRecipe GunsOfTien_Make{link}s {{
        timedAction   = MakingHammer_Surface,
        time          = 300,
        Tags          = AnySurfaceCraft,
        SkillRequired = MetalWelding:2,
        xpAward       = MetalWelding:5,
        category      = AmmoMakerParts,
        NeedToBeLearn = False,
        ToolTip       = Tooltip_Recipe_GunsOfTien_Make{link}s,
        inputs {{
            item 1 [Base.SmallSheetMetal],
            item 1 tags[base:sheetmetalsnips] mode:keep flags[MayDegradeLight],
            item 1 tags[base:hammer] mode:keep flags[MayDegradeVeryLight],
            item 1 tags[base:metalworkingpunch] mode:keep flags[MayDegradeLight],
        }}
        outputs {{
            item {made} {MODULE}.{link},
        }}
    }}
""")
    models.append("}\n")
    items.append("}\n")
    recipes.append("}\n")
    write('scripts/GunsOfTien/models_links.txt', ''.join(models))
    write('scripts/GunsOfTien/items_links.txt', ''.join(items))
    write('scripts/GunsOfTien/recipes_links.txt', ''.join(recipes))
    # landing sounds of spent links (scripts/make_link_sounds.py), the events Hot Brass plays for its "Link" family
    # (shared/GunsOfTien/BeltLinks.lua); set up as Hot Brass's own casing sounds (volume 0.3, heard to 10 tiles)
    sounds = ["module Base\n{\n"]
    for surface in ('Concrete', 'Dirt', 'Grass', 'Puddles', 'Snow', 'Wood'):
        for n in range(1, 7):
            sounds.append(f"""    sound GunsOfTien_Link_{surface}_{n}
    {{
        category = Item,
        maxInstancesPerEmitter = 2,
        clip
        {{
            distanceMax = 10,
            volume = 0.3,
            file = media/sounds/gunsoftien_link_{surface.lower()}_{n:02d}.ogg,
        }}
    }}

""")
    sounds.append("}\n")
    write('scripts/GunsOfTien/sounds_links.txt', ''.join(sounds))
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    rec_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Recipes.json')
    rec = json.load(open(rec_path))
    tip_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tips = json.load(open(tip_path))
    for link, box, per, _, made, link_name, box_name in LINKS:
        names[f'{MODULE}.{link}'] = link_name
        names[f'{MODULE}.{box}'] = box_name
        short = link_name.split(' ')[0]                       # "M27"
        gun = 'M249' if short == 'M27' else 'M60'
        rec[f'GunsOfTien_Open{box}'] = f'Open {box_name}'
        rec[f'GunsOfTien_Pack{box}'] = f'Pack {link_name}s'
        rec[f'GunsOfTien_Make{link}s'] = f'Make {link_name}s'
        tips[f'Tooltip_Item_GunsOfTien_{link}'] = (
            f"Holds one round in the {gun}'s belt. Filling its belt box takes one link per round. Comes out of the "
            f"gun with its round's casing when fired.")
        tips[f'Tooltip_Item_GunsOfTien_{box}'] = f"{per} links, one {gun} belt."
        tips[f'Tooltip_Recipe_GunsOfTien_Make{link}s'] = f"Stamp {made} links out of a small sheet of metal."
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(rec, indent=2) + '\n')
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tips, indent=2) + '\n')


# Uzi, Mini Uzi and Micro Uzi (docs/design.md 4f, user 2026-10-23; meshes and points: scripts/build_uzi.py, icons:
# scripts/make_uzi_art.py, registries: shared/GunsOfTien/Uzi.lua). All three are held like a pistol (GoM's MP5K /
# MAC-10: models upside down, Handgun swing, handgun reload mechanics; the Uzi since 2026-10-30, user: "the rifle
# stance doesn't look good on it"). The Uzi still hangs on the back (AttachmentType Rifle, its model's rifle_back
# turns it upright there), the Mini and Micro are holstered; the Micro is HolsterSmall, as GoM's Detective .38, so it also fits vanilla's ankle holster: user, 2026-10-23,
# and every slot that takes Holster takes HolsterSmall too). One set of IMI magazines for all three. Stocks: the Uzi's two in-place nodes drawn at the origin (GoM's
# MAC-10 lines name a `stock` point its model lacks), the Mini's / Micro's one node at `stock` / `stock_folded`.
# UZI_2H: a two-handed Uzi kept unused (user, 2026-11-01: "keep the 2 handed uzi unused but existing ... Marz has a
# plan"): the Uzi held as a rifle (GoM's MP5), drawn from GunsOfTien_UZI_2H.fbx (the Uzi's nodes upright) on UZI.png,
# the Uzi's rails and icon, its own name; never in loot (Loot.lua lists only the three).
UZI_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uzi_points.json')
UZIS = ['UZI', 'MINIUZI', 'MICROUZI', 'UZI_2H']
UZI_RAILS = {'UZI': ('Up', 'Down', 'Left'), 'MINIUZI': ('Up', 'Down', 'Left')}   # none on the Micro (user, 2026-10-30)
UZI_MAGS = [(20, 0.08), (25, 0.12), (32, 0.15), (40, 0.2), (50, 0.22),   # GoM's MP5 20 / 30 / 60: 0.08 / 0.18 / 0.22
            (100, 0.33)]     # Beta's 9mm C-Mag (2026-12-02, scripts/drums.py): GoM's MP5 100 drum 0.33
UZI_NAMES = {'UZI': 'Uzi Submachine Gun', 'MINIUZI': 'Mini Uzi Submachine Gun',
             'MICROUZI': 'Micro Uzi Submachine Gun', 'UZI_2H': 'Uzi Submachine Gun (Two-Handed)'}
# Real: 260 / 197 / 117 mm barrels, 3.5 / 2.7 / 1.95 kg, 600 / 950 / 1200 rpm. Damage and handling between GoM's MP5
# (8.9", 1.0-1.6) and MP5K (4.5", 0.6-1.0) by barrel; weights by GoM's SMG ratio (~0.78 of the kilograms); sound from
# sound_model.py's model (9mm from a 10.2" / 7.8" / 4.6" barrel; the main mod's SoundTable is for GoM's guns only).
UZI_STATS = {
    'UZI': dict(min=1.0, max=1.6, crit=20.0, hit=50, aim=40, recoil=15, range=30.0, stop=2.0, weight=2.7,
                radius=89, volume=25, sight=SIGHT['UZI'], angle=(0.965, 0.01), knock=4.0, mag=32),
    'MINIUZI': dict(min=0.9, max=1.4, crit=20.0, hit=48, aim=30, recoil=13, range=27.0, stop=3.0, weight=2.1,
                    radius=97, volume=28, sight=SIGHT['MINIUZI'], angle=(0.96, 0.03), knock=3.0, mag=20),
    'MICROUZI': dict(min=0.6, max=1.0, crit=25.0, hit=45, aim=25, recoil=12, range=25.0, stop=4.0, weight=1.5,
                     radius=113, volume=32, sight=SIGHT['MICROUZI'], angle=(0.95, 0.05), knock=2.0, mag=20),
}
UZI_STATS['UZI_2H'] = UZI_STATS['UZI']
UZI_PARTS = [  # hidden integrated stocks: (item, part type, weight, English name); GoM's MAC-10 stock weighs 0.2
    ('UZI_Integrated_Stock_Folded', 'StockIntegrated', None, 'Uzi Integrated Stock (Folded)'),
    ('UZI_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'Uzi Integrated Stock (Deployed)'),
    ('MINIUZI_Integrated_Stock_Folded', 'StockIntegrated', None, 'Mini Uzi Integrated Stock (Folded)'),
    ('MINIUZI_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'Mini Uzi Integrated Stock (Deployed)'),
    ('MICROUZI_Integrated_Stock_Folded', 'StockIntegrated', None, 'Micro Uzi Integrated Stock (Folded)'),
    ('MICROUZI_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'Micro Uzi Integrated Stock (Deployed)'),
]


def uzi_mag(rounds):
    return f'9x19Magazine{rounds}_UZI'


def uzi_item(gun):
    s = UZI_STATS[gun]
    base = 'UZI' if gun == 'UZI_2H' else gun      # the two-handed Uzi shares the Uzi's texture, rails and icon
    rifle = base == 'UZI'     # the full-size Uzi: back slot, rifle handling sounds; held like a pistol as the others
    two = gun == 'UZI_2H'     # the unused two-handed one: held as a rifle (GoM's MP5)
    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.{gun}_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.{gun}_BOLT bolt_fired bolt_fired,",
             f"{w}{MODULE}.ChargingHandle_Forward {MODULE}.{gun}_HANDLE handle handle,",
             f"{w}{MODULE}.ChargingHandle_Back {MODULE}.{gun}_HANDLE handle_back handle_back,"]
    if rifle:
        parts += [f"{w}{MODULE}.UZI_Integrated_Stock_Folded {MODULE}.{gun}_STOCK_FOLDED stock stock,",
                  f"{w}{MODULE}.UZI_Integrated_Stock_Deployed {MODULE}.{gun}_STOCK_DEPLOYED stock stock,"]
    else:
        parts += [f"{w}{MODULE}.{gun}_Integrated_Stock_Folded {MODULE}.{gun}_STOCK stock_folded stock_folded,",
                  f"{w}{MODULE}.{gun}_Integrated_Stock_Deployed {MODULE}.{gun}_STOCK stock stock,"]
    parts += [f"{w}{MODULE}.{uzi_mag(r)} {MODULE}.{uzi_mag(r)} magazine magazine," for r, _ in UZI_MAGS]
    parts += [f"{w}{MODULE}.{p} {MODULE}.{p}_GoT canon canon," for p in ('SMG9_Muzzle_Mount_Device', 'Mk9_Suppressor')]
    parts += [f"{w}MarzGuns.{c} {MODULE}.{c}_GoT canon canon," for c in GOM_9MM_CANS]
    parts += [f"{w}{NINE_MOUNT} {MODULE}.SMG9_Muzzle_Mount_Device_GoT canon canon,"]
    if base in UZI_RAILS:
        # GoM's optional rails drawn as our short ones (build_rails.py): its red dots, foregrips and lights on them
        parts += rail_parts({s: f'{MODULE}.{base}_RAIL_{s.upper()}' for s in UZI_RAILS[base]},
                            MINIUZI_OPTICS if gun == 'MINIUZI' else RED_DOTS, foregrips=True, lights=True)
    # all pistol-held as GoM's MP5K (one-handed, Handgun swing: GoM's animations only since 2026-10-29, CLAUDE.md
    # "GoM's animations only"); the Uzi keeps the back slot and the M16 handling sounds, the Mini and Micro M9 sounds
    # and a holster
    snd = 'M16' if rifle else 'M9'
    attach = 'Rifle' if rifle else 'HolsterSmall' if gun == 'MICROUZI' else 'Holster'
    hold = f"""        AttachmentType               = {attach},
        WeaponReloadType             = handgun,
        SwingAnim                    = Handgun,
        MuzzleFlashModelKey          = muzzle_flash_handgun,
"""
    if two:      # rifle-held as GoM's MP5 (the Uzi's hold before 2026-10-30)
        hold = """        AttachmentType               = Rifle,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        IdleAnim                     = Idle_Weapon2,
        SwingAnim                    = Rifle,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
"""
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
        MetalValue                   = 30.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_9x19,
        AmmoBox                      = MarzGuns.9x19_Box,
        ClipSize                     = {s['mag']},
        MagazineType                 = {MODULE}.{uzi_mag(s['mag'])},
        MaxAmmo                      = {s['mag']},
        Reloadtime                   = {25 if rifle else 30},
{hold}        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_{base},
        RunAnim                      = Run_Weapon2,
        WeaponSprite                 = {MODULE}.{gun},
        AimReleaseSound              = {snd}AimRelease,
        BreakSound                   = {snd}Break,
        BringToBearSound             = {snd}BringToBear,
        ClickSound                   = {snd}Jam,
        DropSound                    = M9Drop,
        EjectAmmoStartSound          = M9EjectAmmoStart,
        EjectAmmoSound               = M9EjectAmmo,
        EjectAmmoStopSound           = M9EjectAmmoStop,
        EquipSound                   = {snd}Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M9InsertAmmoStart,
        InsertAmmoSound              = M9InsertAmmo,
        InsertAmmoStopSound          = M9InsertAmmoStop,
        RackSound                    = {snd}Rack,
        ShellFallSound               = M9CartridgeFall,
        SwingSound                   = M9Shoot,
        UnequipSound                 = {snd}UnEquip,
        SoundGain                    = {2.0 if rifle else 1.5},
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
"""


def uzi():
    pts = json.load(open(UZI_POINTS))
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n"]
    for gun in UZIS:
        p = pts[gun]
        base = 'UZI' if gun == 'UZI_2H' else gun
        models.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTien_{gun}|{gun}_BODY,
        texture  = {tex}/{base},
        cullFace = None,
""")
        names = ('muzzle', 'world', 'magazine', 'canon', 'bolt_fired', 'handle_back', 'stock', 'stock_folded',
                 'rifle_back', 'rifle_back_bag', 'rail_up', 'scope', 'rail_down', 'foregrip', 'rail_left',
                 'light_left')
        for name in names:
            if name in p:
                models.append(m249_attachment(name, p[name]))
        models.append("    }\n")
        if gun == 'MINIUZI':
            # the one-hand model OneHand.lua swapped in until 2026-10-28 (when CompactStance.lua still turned the gun
            # upright with a model point): the same model, kept for guns saved with it
            body = models[-1 - sum(1 for name in names if name in p) - 1:]
            models.append("".join(body).replace("    model MINIUZI {", "    model MINIUZI_1H {", 1))
        # <GUN>_BOLT = the bolt in the ejection port, <GUN>_HANDLE = the cocking knob (moved only while racked)
        nodes = ['BOLT', 'HANDLE'] + (['STOCK_FOLDED', 'STOCK_DEPLOYED'] if base == 'UZI' else ['STOCK'])
        for node in nodes:
            models.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTien_{gun}|{gun}_{node},
        texture  = {tex}/{base},
        cullFace = None,
    }}
""")
        for side in UZI_RAILS.get(gun, ()):
            models.append(rail_model(f'{gun}_RAIL_{side.upper()}'))
    for r, _ in UZI_MAGS:
        models.append(f"""
    model {uzi_mag(r)} {{
        mesh     = weapons/magazines/GunsOfTien_UZI_magazines|{uzi_mag(r)},
        texture  = {tex}/{uzi_mag(r)},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_uzi.txt', ''.join(models))

    items = [f"module {MODULE} {{\n"] + [uzi_item(gun) for gun in UZIS]
    guns = ';'.join(f'{MODULE}.{g}' for g in UZIS)
    for r, weight in UZI_MAGS:
        items.append(f"""
    item {uzi_mag(r)} {{
        AmmoType         = swmg:bullet_9x19,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{uzi_mag(r)},
        ItemType         = base:weaponpart,
        MaxAmmo          = {r},
        MountOn          = {guns},
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{uzi_mag(r)},
        WorldStaticModel = {MODULE}.{uzi_mag(r)},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight, _ in UZI_PARTS:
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
    write('scripts/GunsOfTien/items_uzi.txt', ''.join(items))
    # GoM repairs its SMGs with Aiming=3
    write('scripts/GunsOfTien/fixing_uzi.txt', "module Base {\n" + ''.join(f"""    fixing Fix {gun} {{
        Require = {MODULE}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in UZIS) + "}\n")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for gun in UZIS:
        names[f'{MODULE}.{gun}'] = UZI_NAMES[gun]
    for r, _ in UZI_MAGS:      # GoM's names ("MP5 30Rds 9x19mm Magazine", "MAC-10 40Rds .45 ACP Extended Magazine")
        names[f'{MODULE}.{uzi_mag(r)}'] = (f"Uzi BETA CMAG {r}Rds 9x19mm Magazine" if r == 100 else
                                           f"Uzi {r}Rds 9x19mm {'Extended ' if r >= 40 else ''}Magazine")
    for part, _, _, name in UZI_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Steyr TMP (docs/design.md 4m, user 2026-11-11: 15 and 30-round magazines only; meshes and points:
# scripts/build_tmp.py, icons: scripts/make_tmp_art.py, registries: shared/GunsOfTien/TMP.lua). Held like a pistol and
# holstered as the Mini Uzi (the model turned, GoM's MP5K reload), the main mod's 9x19mm SMG mount device and Mk9 on
# its threaded barrel (SMG9_GUNS), its front grip part of the frame (no part), no stock, no rails. Real: 130 mm barrel,
# 1.3 kg, 850-900 rpm. Stats beside the Micro Uzi (117 mm) and Mini Uzi (197 mm); the front grip and the lower rate
# hold it steadier than the Micro. Sound from sound_model.py's model: 9mm from a 5.1" barrel, f = 0.627 -> 110 / 31.
TMP_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tmp_points.json')
TMP_MAGS = [(15, 0.07), (30, 0.12)]      # Steyr's polymer magazines; GoM's MP5 20 / 30: 0.08 / 0.18 (steel)
TMP_STATS = dict(min=0.7, max=1.1, crit=25.0, hit=46, aim=25, recoil=12, range=25.0, stop=3.5, weight=1.0,
                 radius=110, volume=31, sight=SIGHT['TMP'], angle=(0.955, 0.04), knock=2.5, mag=30)


def tmp_mag(rounds):
    return f'9x19Magazine{rounds}_TMP'


def tmp():
    pts = json.load(open(TMP_POINTS))
    s = TMP_STATS
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model TMP {{
        mesh     = weapons/firearms/GunsOfTien_TMP|TMP_BODY,
        texture  = {tex}/TMP,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'canon', 'bolt_fired', 'handle_back', 'rail_up', 'scope', 'rail_left',
                 'light_left', 'rail_right', 'laser_right'):
        models.append(m249_attachment(name, pts[name]))
    models.append("    }\n")
    # GoM's optional rails drawn as our short ones (build_rails.py; user, 2026-11-12)
    for side in ('UP', 'LEFT', 'RIGHT'):
        models.append(rail_model(f'TMP_RAIL_{side}'))
    # TMP_BOLT = the bolt in the right ejection port, TMP_HANDLE = the cocking knob (moved only while racked)
    for node in ('BOLT', 'HANDLE'):
        models.append(f"""
    model TMP_{node} {{
        mesh     = weapons/firearms/GunsOfTien_TMP|TMP_{node},
        texture  = {tex}/TMP,
        cullFace = None,
    }}
""")
    for r, _ in TMP_MAGS:
        models.append(f"""
    model {tmp_mag(r)} {{
        mesh     = weapons/magazines/GunsOfTien_TMP_magazines|{tmp_mag(r)},
        texture  = {tex}/{tmp_mag(r)},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_tmp.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.TMP_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.TMP_BOLT bolt_fired bolt_fired,",
             f"{w}{MODULE}.ChargingHandle_Forward {MODULE}.TMP_HANDLE handle handle,",
             f"{w}{MODULE}.ChargingHandle_Back {MODULE}.TMP_HANDLE handle_back handle_back,"]
    parts += [f"{w}{MODULE}.{tmp_mag(r)} {MODULE}.{tmp_mag(r)} magazine magazine," for r, _ in TMP_MAGS]
    parts += [f"{w}{MODULE}.{p} {MODULE}.{p}_GoT canon canon," for p in ('SMG9_Muzzle_Mount_Device', 'Mk9_Suppressor')]
    parts += [f"{w}MarzGuns.{c} {MODULE}.{c}_GoT canon canon," for c in GOM_9MM_CANS]
    parts += [f"{w}{NINE_MOUNT} {MODULE}.SMG9_Muzzle_Mount_Device_GoT canon canon,"]
    # GoM's rails (top: red dots, as the Uzi's; left: lights; right: lasers)
    parts += rail_parts({s: f'{MODULE}.TMP_RAIL_{s.upper()}' for s in ('Up', 'Left', 'Right')}, RED_DOTS,
                        lights=True, lasers=True)
    items = [f"module {MODULE} {{\n", f"""
    item TMP {{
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
        AmmoType                     = swmg:bullet_9x19,
        AmmoBox                      = MarzGuns.9x19_Box,
        ClipSize                     = {s['mag']},
        MagazineType                 = {MODULE}.{tmp_mag(s['mag'])},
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
        Icon                         = GunsOfTien_TMP,
        RunAnim                      = Run_Weapon2,
        WeaponSprite                 = {MODULE}.TMP,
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
    for r, weight in TMP_MAGS:
        items.append(f"""
    item {tmp_mag(r)} {{
        AmmoType         = swmg:bullet_9x19,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{tmp_mag(r)},
        ItemType         = base:weaponpart,
        MaxAmmo          = {r},
        MountOn          = {MODULE}.TMP,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{tmp_mag(r)},
        WorldStaticModel = {MODULE}.{tmp_mag(r)},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    items.append("}\n")
    write('scripts/GunsOfTien/items_tmp.txt', ''.join(items))
    # GoM repairs its SMGs with Aiming=3
    write('scripts/GunsOfTien/fixing_tmp.txt', f"""module Base {{
    fixing Fix TMP {{
        Require = {MODULE}.TMP,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.TMP'] = 'TMP Machine Pistol'
    for r, _ in TMP_MAGS:      # GoM's names ("MP5 30Rds 9x19mm Magazine")
        names[f'{MODULE}.{tmp_mag(r)}'] = f"TMP {r}Rds 9x19mm Magazine"
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Skorpion vz. 82 (docs/design.md 4s, user 2026-11-26: "For makarov guns, let's add Skorpion and Kedr"; meshes and
# points: scripts/build_skorpion.py, icons: scripts/make_skorpion_art.py, registries: shared/GunsOfTien/Skorpion.lua).
# The Czechoslovak army's 9x18mm Makarov Skorpion of 1982: held like a pistol and holstered as the Mini Uzi and the
# TMP (the model turned, GoM's MP5K reload), its wire stock two hidden parts drawn in place (GoM's MAC-10 way, as the
# Uzi's), the bolt with both cocking knobs on GoM's Bolt swap. No muzzle parts (no muzzle family in 9x18) and no
# rails. Real: 113 mm barrel, 1.44 kg, about 850 rpm (the rate reducer in the grip), straight steel magazines of 12,
# 24 and 30. Stats under the Micro Uzi's (9x19 from 117 mm, 0.6-1.0): the Makarov round has about two thirds of the
# 9x19's energy; steadier than any Uzi (850 rpm from a 1.4 kg gun). Sound from sound_model.py's formula: 3.9 grains
# against the PM's 3.7" barrel, no crack (the round is subsonic) -> f = 0.38, 67 / 19.
SKORPION_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'skorpion_points.json')
SKORPION_MAGS = [(12, 0.06), (24, 0.1), (30, 0.13)]      # steel; the Uzi's 20 / 25 / 32: 0.08 / 0.12 / 0.15
SKORPION_STATS = dict(min=0.5, max=0.85, crit=25.0, hit=46, aim=24, recoil=10, range=22.0, stop=3.5, weight=1.1,
                      radius=67, volume=19, sight=SIGHT['SKORPION'], angle=(0.95, 0.05), knock=2.0, mag=24)
SKORPION_PARTS = [  # hidden integrated stocks: (item, part type, weight, English name); GoM's MAC-10 stock weighs 0.2
    ('SKORPION_Integrated_Stock_Folded', 'StockIntegrated', None, 'Skorpion Integrated Stock (Folded)'),
    ('SKORPION_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'Skorpion Integrated Stock (Deployed)'),
]


def skorpion_mag(rounds):
    return f'9x18Magazine{rounds}_SKORPION'


def skorpion():
    pts = json.load(open(SKORPION_POINTS))
    s = SKORPION_STATS
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model SKORPION {{
        mesh     = weapons/firearms/GunsOfTien_SKORPION|SKORPION_BODY,
        texture  = {tex}/SKORPION,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired'):
        models.append(m249_attachment(name, pts[name]))
    models.append("    }\n")
    # SKORPION_BOLT = the bolt under the top port with both cocking knobs; the two stocks are drawn in place
    for node in ('BOLT', 'STOCK_FOLDED', 'STOCK_DEPLOYED'):
        models.append(f"""
    model SKORPION_{node} {{
        mesh     = weapons/firearms/GunsOfTien_SKORPION|SKORPION_{node},
        texture  = {tex}/SKORPION,
        cullFace = None,
    }}
""")
    for r, _ in SKORPION_MAGS:
        models.append(f"""
    model {skorpion_mag(r)} {{
        mesh     = weapons/magazines/GunsOfTien_SKORPION_magazines|{skorpion_mag(r)},
        texture  = {tex}/{skorpion_mag(r)},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_skorpion.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.SKORPION_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.SKORPION_BOLT bolt_fired bolt_fired,",
             f"{w}{MODULE}.SKORPION_Integrated_Stock_Folded {MODULE}.SKORPION_STOCK_FOLDED stock stock,",
             f"{w}{MODULE}.SKORPION_Integrated_Stock_Deployed {MODULE}.SKORPION_STOCK_DEPLOYED stock stock,"]
    parts += [f"{w}{MODULE}.{skorpion_mag(r)} {MODULE}.{skorpion_mag(r)} magazine magazine," for r, _ in SKORPION_MAGS]
    items = [f"module {MODULE} {{\n", f"""
    item SKORPION {{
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
        AmmoBox                      = {MODULE}.9x18_Box,
        ClipSize                     = {s['mag']},
        MagazineType                 = {MODULE}.{skorpion_mag(s['mag'])},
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
        Icon                         = GunsOfTien_SKORPION,
        RunAnim                      = Run_Weapon2,
        WeaponSprite                 = {MODULE}.SKORPION,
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
    for r, weight in SKORPION_MAGS:
        items.append(f"""
    item {skorpion_mag(r)} {{
        AmmoType         = gunsoftien:bullet_9x18,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{skorpion_mag(r)},
        ItemType         = base:weaponpart,
        MaxAmmo          = {r},
        MountOn          = {MODULE}.SKORPION,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{skorpion_mag(r)},
        WorldStaticModel = {MODULE}.{skorpion_mag(r)},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight, _ in SKORPION_PARTS:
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
    write('scripts/GunsOfTien/items_skorpion.txt', ''.join(items))
    # GoM repairs its SMGs with Aiming=3
    write('scripts/GunsOfTien/fixing_skorpion.txt', f"""module Base {{
    fixing Fix SKORPION {{
        Require = {MODULE}.SKORPION,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.SKORPION'] = 'Skorpion vz. 82 Machine Pistol'
    for r, _ in SKORPION_MAGS:      # GoM's names ("MP5 30Rds 9x19mm Magazine")
        names[f'{MODULE}.{skorpion_mag(r)}'] = f"Skorpion {r}Rds 9x18mm {'Extended ' if r >= 30 else ''}Magazine"
    for part, _, _, name in SKORPION_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Knight's SR-25 Match (docs/design.md 4l, user 2026-11-11: the 1990 rifle, integrated scope and bipod; meshes and
# points: scripts/build_sr25.py, on GoM's AR15 texture; registries: shared/GunsOfTien/SR25.lua). Semi-automatic only
# (FireMode Single, as GoM's AR-15 / M14 / PSG-1); GoM's AR bolt and charging handle parts (Bolt_Lock / _Fired,
# Charging_Handle_Close / _Open) drawn with the SR-25's own nodes, as GoM draws its AR15's; KAC's 20 (the main mod's,
# "7.62x51mm SR-25" profile, which Post-93's PMAGs join); the integrated Leupold 3.5-10x a hidden Scope part (GoM's
# LR10X stats, user 2026-11-12) with no model (the scope is in the body's mesh); the integrated Harris two hidden
# BipodIntegrated parts drawn with the gun's own nodes. No muzzle parts or rails (the match rifle had none).
# Stats between GoM's M14 (1.2-2.2, aim 60) and PSG-1 (1.2-2.0, hit 50, aim 50): a 24" match barrel; 4.9 with the
# scope and bipod (GoM's PSG-1 4.5, M14 4.2); sound 205 / 59 from sound_model.py (7.62x51 from 24", GoM's M24's).
SR25_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sr25_points.json')
SR25_MAG = '762x51Magazine20_SR25'
SR25_TEX = 'weapons/firearms/assault_rifles/AR15'          # GoM's AR15, as the body is GoM's AR15 receiver
SR25_PARTS = [  # hidden integrated parts: (item, part type, English name)
    ('SR25_Integrated_Scope', 'Scope', 'SR-25 Integrated 3.5-10x Scope'),
    ('SR25_Integrated_Bipod_Folded', 'BipodIntegrated', 'SR-25 Integrated Bipod (Folded)'),
    ('SR25_Integrated_Bipod_Deployed', 'BipodIntegrated', 'SR-25 Integrated Bipod (Deployed)'),
]


def sr25():
    pts = json.load(open(SR25_POINTS))
    models = [f"module {MODULE} {{\n", f"""
    model SR25 {{
        mesh     = weapons/firearms/GunsOfTien_SR25|SR25_BODY,
        texture  = {SR25_TEX},
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'charging_handle_open', 'integrated_bipod'):
        models.append(m249_attachment(name, pts[name]))
    models.append(canon_point('SR25'))
    models.append("    }\n")
    for node in ('BOLT', 'CHARGING_HANDLE', 'BIPOD_FOLDED', 'BIPOD_DEPLOYED'):
        models.append(f"""
    model SR25_{node} {{
        mesh     = weapons/firearms/GunsOfTien_SR25|SR25_{node},
        texture  = {SR25_TEX},
        cullFace = None,
    }}
""")
    # KAC's 20: GoM's STANAG 20 grown to the SR-25 pattern (build_sr25.py), its texture and its off-hand point
    models.append(f"""
    model {SR25_MAG} {{
        mesh     = weapons/magazines/GunsOfTien_SR25_magazine|{SR25_MAG},
        texture  = weapons/magazines/assault_rifles/556x45Magazine20_STANAG,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', GOM_STANAG_PROP2)}    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_sr25.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.SR25_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.SR25_BOLT bolt_fired bolt_fired,",
             f"{w}MarzGuns.Charging_Handle_Close {MODULE}.SR25_CHARGING_HANDLE charging_handle_lock "
             f"charging_handle_lock,",
             f"{w}MarzGuns.Charging_Handle_Open {MODULE}.SR25_CHARGING_HANDLE charging_handle_open "
             f"charging_handle_open,",
             f"{w}{MODULE}.{SR25_MAG} {MODULE}.{SR25_MAG} magazine magazine,"]
    # Post-93's PMAGs and D-50 (its MountOn lists the SR-25, its MDR.lua puts them in the "7.62x51mm SR-25"
    # profile): drawn at the magazine point the Mk 11 shares with the SR-25. Only strings until such a part is
    # attached, so harmless without Post-93.
    parts += [f"{w}GunsOfTienPost93.762x51Magazine{n}_PMAG GunsOfTienPost93.762x51Magazine{n}_PMAG magazine magazine,"
              for n in (10, 20, 25, 50)]
    # the 7.62x51mm mount device (the main mod's since 2026-12-06, nato762_mount()) and Post-93's SOCOM762-RC
    # (MuzzleFamilies.lua; the can only strings without Post-93)
    parts += canon_lines(w, [f"GunsOfTienPost93.{p} GunsOfTienPost93.{p}"
                             for p in ('SCARH_Muzzle_Mount_Device', 'SCARH_Suppressor')])
    parts += MD.model_lines(w, f"{MODULE}.SR25")             # SureFire's devices (Post-93), strings without it
    parts += [f"{w}{MODULE}.SR25_Integrated_Bipod_Folded {MODULE}.SR25_BIPOD_FOLDED integrated_bipod integrated_bipod,",
             f"{w}{MODULE}.SR25_Integrated_Bipod_Deployed {MODULE}.SR25_BIPOD_DEPLOYED integrated_bipod "
             f"integrated_bipod,"]
    items = [f"module {MODULE} {{\n", f"""
    item SR25 {{
        MinDamage                    = 1.2,
        MaxDamage                    = 2.2,
        CriticalChance               = 35.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.5,
        HitChance                    = 55,
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = 55,
        RecoilDelay                  = 16,
        MaxRange                     = 60.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['SR25'][0]},
        MaxSightRange                = {SIGHT['SR25'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1,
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
        Weight                       = 4.9,
        MetalValue                   = 55.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x51,
        AmmoBox                      = MarzGuns.762x51_Box,
        MagazineType                 = {MODULE}.{SR25_MAG},
        MaxAmmo                      = 20,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_SR25,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.SR25,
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
        SoundRadius                  = 205,
        SoundVolume                  = 59,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
    }}

    item {SR25_MAG} {{
        AmmoType         = swmg:bullet_762x51,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{SR25_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 20,
        MountOn          = {MODULE}.SR25,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = 0.2,
        WeightModifier   = 0.2,
        StaticModel      = {MODULE}.{SR25_MAG},
        WorldStaticModel = {MODULE}.{SR25_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""]
    for part, ptype, _ in SR25_PARTS:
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
    write('scripts/GunsOfTien/items_sr25.txt', ''.join(items))
    # GoM repairs its PSG-1 and M14 with Aiming=3
    write('scripts/GunsOfTien/fixing_sr25.txt', f"""module Base {{
    fixing Fix SR25 {{
        Require = {MODULE}.SR25,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.SR25'] = 'SR-25 Semi-Automatic Rifle'          # GoM's "PSG-1 Semi-Automatic Rifle"
    names[f'{MODULE}.{SR25_MAG}'] = 'SR-25 20Rds 7.62x51mm Magazine'   # GoM's "FAL 20Rds 7.62x51mm Magazine"
    for part, _, name in SR25_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Steyr AUG A1 (docs/design.md 4g, user 2026-10-27: Steyr green, no muzzle parts; meshes and points:
# scripts/build_aug.py, icons: scripts/make_aug_art.py, registries: shared/GunsOfTien/AUG.lua). A bullpup held as a
# rifle, as GoM's FAMAS (its handling sounds and swing); its own 30 / 42 magazines; the integral 1.5x scope a hidden
# part with no model (the optic is in the body's mesh), the folding front grip two hidden parts drawn with one node at
# two points (shared/GunsOfTien/Foregrip.lua swaps them). No bayonet or muzzle parts: none fit a 1993 A1. GoM's
# optional left and right rails (user, 2026-10-30) drawn as our short AUG_RAIL_LEFT / _RIGHT (build_rails.py), its
# lights and lasers on them; no top rail (an optic over the integral scope would add its stats to the scope's).
AUG_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aug_points.json')
AUG_MAGS = [(30, 0.2), (42, 0.25),      # GoM's STANAG 30 weighs 0.2; Steyr's polymer 42 is a little heavier
            (100, 0.55)]                # Beta's C-Mag (2026-12-02, scripts/drums.py): GoM's C-Mag 0.55
AUG_PARTS = [  # hidden integrated parts: (item, part type, English name)
    ('AUG_Integrated_Foregrip_Folded', 'ForegripIntegrated', 'AUG Integrated Foregrip (Folded)'),
    ('AUG_Integrated_Foregrip_Deployed', 'ForegripIntegrated', 'AUG Integrated Foregrip (Deployed)'),
    ('AUG_Integrated_Scope', 'Scope', 'AUG A1 Integrated 1.5x Scope'),
]


def aug_mag(rounds):
    return f'556x45Magazine{rounds}_AUG'


def charging_handles():
    """The charging handle of guns whose handle does not reciprocate (every Guns of Tien gun but the SCARs: the
    Uzis, M249, AUGs, Post-93's MP7s, P90 and UMPs; user, 2026-10-30):
    GoM's Bolt part draws their bolt carrier, these two their handle, forward or (only while racked) back. Part items
    as GoM's Bolt_Lock / Bolt_Fired: no model of their own, never mounted or removed by hand
    (shared/GunsOfTien/ChargingHandle.lua swaps them)."""
    out = [f"module {MODULE} {{\n"]
    for state in ('Forward', 'Back'):
        out.append(f"""
    item ChargingHandle_{state} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = ChargingHandle,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTien/items_handles.txt', ''.join(out))
    # the gun tooltip's row for the fitted handle part ("Tooltip_weapon_<PartType>: <item name>"), as GoM words its
    # bolt's ("Bolt: Locked Bolt") and ours the M249's cover; shown as raw keys until 2026-10-31
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.ChargingHandle_Forward'] = 'Charging Handle (Forward)'
    names[f'{MODULE}.ChargingHandle_Back'] = 'Charging Handle (Back)'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
    tip_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tips = json.load(open(tip_path))
    tips['Tooltip_weapon_ChargingHandle'] = 'Charging Handle'
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tips, indent=2) + '\n')


def aug():
    pts = json.load(open(AUG_POINTS))
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model AUG {{
        mesh     = weapons/firearms/GunsOfTien_AUG|AUG_BODY,
        texture  = {tex}/AUG,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'handle_back', 'foregrip_deployed',
                 'foregrip_folded', 'rail_left', 'light_left', 'rail_right', 'laser_right'):
        models.append(m249_attachment(name, pts[name]))
    models.append(canon_point('AUG'))
    models.append("    }\n")
    # AUG_BOLT = the bolt carrier in the ejection port, AUG_HANDLE = the charging handle (moved only while racked)
    for node in ('BOLT', 'HANDLE', 'FOREGRIP'):
        models.append(f"""
    model AUG_{node} {{
        mesh     = weapons/firearms/GunsOfTien_AUG|AUG_{node},
        texture  = {tex}/AUG,
        cullFace = None,
    }}
""")
    # GoM's optional side rails, every AUG's (Post-93's A3s draw the left one too)
    for side in ('LEFT', 'RIGHT'):
        models.append(rail_model(f'AUG_RAIL_{side}'))
    for r, _ in AUG_MAGS:
        models.append(f"""
    model {aug_mag(r)} {{
        mesh     = weapons/magazines/GunsOfTien_AUG_magazines|{aug_mag(r)},
        texture  = {tex}/{aug_mag(r)},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', GOM_STANAG_PROP2)}    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_aug.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.AUG_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.AUG_BOLT bolt_fired bolt_fired,",
             f"{w}{MODULE}.ChargingHandle_Forward {MODULE}.AUG_HANDLE handle handle,",
             f"{w}{MODULE}.ChargingHandle_Back {MODULE}.AUG_HANDLE handle_back handle_back,",
             f"{w}{MODULE}.AUG_Integrated_Foregrip_Folded {MODULE}.AUG_FOREGRIP foregrip_folded foregrip_folded,",
             f"{w}{MODULE}.AUG_Integrated_Foregrip_Deployed {MODULE}.AUG_FOREGRIP foregrip_deployed foregrip_deployed,"]
    parts += [f"{w}{MODULE}.{aug_mag(r)} {MODULE}.{aug_mag(r)} magazine magazine," for r, _ in AUG_MAGS]
    parts += rail_parts({'Left': f'{MODULE}.AUG_RAIL_LEFT', 'Right': f'{MODULE}.AUG_RAIL_RIGHT'}, lights=True,
                        lasers=True)
    # GoM's AR muzzle family, as the A3 (MuzzleFamilies.lua)
    parts += canon_lines(w, AR_MUZZLE_LINES + [f"MarzGuns.{p} MarzGuns.{p}" for p in ('MKI_Suppressor',
                                                                                    'NDR_Suppressor')])
    # Stats (docs/design.md 4g): GoM's M16A1 damage (the same round from the same 20" barrel), between its FAMAS and
    # M16A1 in handling, GoM's FNC's reliability; 3.6 kg as GoM gives its FAMAS its real weight; sound 175 / 50 from
    # sound_model.py's model (5.56 from 20", the M16's own figure; the main mod's SoundTable is for GoM's guns only).
    items = [f"module {MODULE} {{\n", f"""
    item AUG {{
        MinDamage                    = 1.0,
        MaxDamage                    = 1.8,
        CriticalChance               = 25.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 4.2,
        HitChance                    = 45,
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = 45,
        RecoilDelay                  = 15,
        MaxRange                     = 50.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['AUG'][0]},
        MaxSightRange                = {SIGHT['AUG'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.8,
        ConditionLowerChanceOneIn    = 200,
        ConditionMax                 = 10,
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
        Weight                       = 3.6,
        MetalValue                   = 50.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_556x45,
        AmmoBox                      = MarzGuns.556x45_Box,
        MagazineType                 = {MODULE}.{aug_mag(30)},
        MaxAmmo                      = 30,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_AUG,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.AUG,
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
        SoundGain                    = 2.2,
        SoundRadius                  = 175,
        SoundVolume                  = 50,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for r, weight in AUG_MAGS:
        items.append(f"""
    item {aug_mag(r)} {{
        AmmoType         = swmg:bullet_556x45,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{aug_mag(r)},
        ItemType         = base:weaponpart,
        MaxAmmo          = {r},
        MountOn          = {MODULE}.AUG,
        PartType         = Clip,
        Tags             = base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{aug_mag(r)},
        WorldStaticModel = {MODULE}.{aug_mag(r)},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, _ in AUG_PARTS:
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
    write('scripts/GunsOfTien/items_aug.txt', ''.join(items))
    # GoM repairs its FAMAS with Aiming=3
    write('scripts/GunsOfTien/fixing_aug.txt', f"""module Base {{
    fixing Fix AUG {{
        Require = {MODULE}.AUG,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.AUG'] = 'AUG A1 Assault Rifle'                # GoM's "G36 Assault Rifle"; no maker names
    for r, _ in AUG_MAGS:      # GoM's names ("STANAG 30Rds 5.56x45mm Magazine", "MAC-10 40Rds .45 ACP Extended Magazine")
        names[f'{MODULE}.{aug_mag(r)}'] = (f"AUG BETA CMAG {r}Rds 5.56x45mm Magazine" if r == 100 else
                                           f"AUG {r}Rds 5.56x45mm {'Extended ' if r > 30 else ''}Magazine")
    for part, _, name in AUG_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# RPK and RPK-74 (user, 2026-11-02; docs/design.md 4j; meshes and points: scripts/build_rpk.py, icons:
# scripts/make_rpk_art.py, registries: shared/GunsOfTien/RPK.lua). GoM's AK-47 and AK-74 made into Kalashnikov's
# squad machine guns: GoM's AK pattern (bolt swap, AK mount and its optics, AK muzzle device and PBS-1, the "ak_rifle"
# reload) with the longer barrel, club-foot stock and folding bipod (GoM's M60 way: two hidden parts, each drawn
# with the gun's own bipod model). GoM's AK magazines are drawn on them through `<magazine>_GoT` (GoM's mesh at
# build_rpk.py's SCALE, as the STANAGs on the SCAR-L and M249); the RPK's 40 and 75-round drum are ours and fit GoM's
# AK-47 too (the real ones fit any AK), which draws them through `<magazine>_GoM` (our mesh scaled back to GoM's size;
# RPK.lua adds those model lines to GoM's AK-47 with DoParam).
RPK_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rpk_points.json')
RPK_MAG40 = '762x39Magazine40_RPK'
RPK_DRUM75 = '762x39Drum75_RPK'
# The RPK's own magazines, both also on GoM's AK-47: (item, rounds, weight, texture, English name). The 40 is GoM's 30
# bent on, on GoM's 30's texture; the drum (build_rpk.py drum75) has its own texture, GoM's 30's in one corner.
# Weights as GoM's: its 30 0.2, its 75 box and AK-74 drum 0.6.
RPK_OWN_MAGS = [
    (RPK_MAG40, 40, 0.3, 'weapons/magazines/assault_rifles/762x39Magazine30', 'RPK 40Rds 7.62x39mm Extended Magazine'),
    (RPK_DRUM75, 75, 0.6, 'weapons/GunsOfTien/762x39Drum75_RPK', 'RPK 75Rds Drum 7.62x39mm Magazine'),
]
GOM_AK_OPTICS = ['EXPS1_Sight', 'EXPS3_Sight', 'ElcanX2_Scope', 'LR10X_Scope', 'Aimpoint_Sight', 'TA28_Scope',
                 'LR4X_Scope', 'OKP3_Sight', 'ReflexS2_Sight', 'JS14_Sight', 'Kobra_Sight', 'TR06X_Scope', 'PSO1_Scope',
                 'LRX12X_Scope']
# GoM's magazines each gun takes: (GoM item, GoM mesh node, GoM texture)
RPK_GOM_MAGS = {
    'RPK': [('762x39Magazine30', '762x39Magazine30', '762x39Magazine30'),
            ('762x39Magazine75', '762x39Magazine75', '762x39Magazine75')],
    'RPK74': [(f'545x39Magazine{n}', f'545x39Magazine{n}'.replace('_Bakelite', '').replace('_Drum', ''),
               f'545x39Magazine{n}'.replace('_Bakelite', '').replace('_Drum', ''))
              for n in ('30_Bakelite', '45_Bakelite', '60_Bakelite', '100_Drum')],
}
GOM_AK_MAG_PROP2 = {'offset': [0.0299, 0.0802, -0.0023], 'rotate': [-86.2737, 31.4012, -93.4148]}   # GoM's 7.62x39 30
GOM_545_MAG_PROP2 = {'offset': [0.0328, 0.0820, -0.0021], 'rotate': [-86.2737, 31.4012, -93.4148]}  # GoM's 5.45 ones
GOM_AK_MAG_NAMES = {   # GoM's English names, for the hidden _Hand items (shown only in a debug item list)
    '762x39Magazine30': '7.62x39mm 30Rds Magazine', '762x39Magazine75': '7.62x39mm 75Rds Extended Magazine',
    '545x39Magazine30_Bakelite': 'Bakelite 30Rds 5.45x39mm Magazine',
    '545x39Magazine45_Bakelite': 'Bakelite 45Rds Extended 5.45x39mm Magazine',
    '545x39Magazine60_Bakelite': 'Bakelite 60Rds Extended 5.45x39mm Magazine',
    '545x39Magazine100_Drum': 'Drum 100Rds 5.45x39mm Magazine',
}
RPK_PARTS = [  # hidden integrated parts, shared by both guns (each draws its own bipod model): (item, English name)
    ('RPK_Integrated_Bipod_Folded', 'RPK Integrated Bipod (Folded)'),
    ('RPK_Integrated_Bipod_Deployed', 'RPK Integrated Bipod (Deployed)'),
]
# Stats against GoM's AK-47 / AK-74 (docs/design.md 4j): the 590 mm barrel (+30 m/s, +8 % energy) a little more
# damage and range, the heavier barrel and longer sight line steadier (Hit +5) but slower to bring up (Aiming Time
# +10, higher is slower), the real weights, a little more wear life; GoM's AK jam rate. Sound from sound_model.py's
# model for 23.2" barrels: 7.62x39 157 / 45, 5.45x39 149 / 43 (GoM's AKs 175 / 50, 166 / 47). The shot and its gain are
# GoM's for both rounds (user, 2026-11-02: "the same sounds as what round they shoot"): its AK-47, AK-74 and AKS-74U
# all fire JS14Shoot at SoundGain 2.0 (its PBS-1 swaps in CapGunRevolverShoot, a part stat, so on the RPKs too).
RPK_GUNS = {
    'RPK': {'name': 'RPK Light Machine Gun', 'round': 'swmg:bullet_762x39', 'box': 'MarzGuns.762x39_Box',
            'mag': RPK_MAG40, 'min': 1.55, 'max': 1.9, 'crit': 25.0, 'critmul': 6.0, 'hit': 55, 'aim': 70,
            'range': 55.0, 'weight': 4.8, 'sound': (157, 45), 'swing': 'JS14Shoot', 'icon': 'GunsOfTien_RPK'},
    'RPK74': {'name': 'RPK-74 Light Machine Gun', 'round': 'swmg:bullet_545x39', 'box': 'MarzGuns.545x39_Box',
              'mag': 'MarzGuns.545x39Magazine45_Bakelite', 'min': 1.35, 'max': 1.95, 'crit': 30.0, 'critmul': 6.0,
              'hit': 50, 'aim': 65, 'range': 55.0, 'weight': 4.7, 'sound': (149, 43), 'swing': 'JS14Shoot',
              'icon': 'GunsOfTien_RPK74'},
}


def rpk():
    pts = json.load(open(RPK_POINTS))
    scale = pts['_extras']['scale']
    models = [f"module {MODULE} {{\n"]
    for gun, gom_tex in (('RPK', 'AK47'), ('RPK74', 'AK74')):
        tex = f'weapons/firearms/assault_rifles/{gom_tex}'
        models.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTien_RPK|{gun}_BODY,
        texture  = {tex},
        cullFace = None,
""")
        for name in ('muzzle', 'bolt_fired', 'magazine', 'world', 'rail_up', 'scope', 'canon'):
            models.append(m249_attachment(name, pts[gun][name]))
        models.append("    }\n")
        for node in ('BOLT', 'BIPOD_FOLDED', 'BIPOD_DEPLOYED'):
            models.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTien_RPK|{gun}_{node},
        texture  = {tex},
        cullFace = None,
    }}
""")
        prop2 = GOM_AK_MAG_PROP2 if gun == 'RPK' else GOM_545_MAG_PROP2
        for item, node, mtex in RPK_GOM_MAGS[gun]:
            models.append(f"""
    model {item}_GoT {{
        mesh     = weapons/magazines/assault_rifles|{node},
        texture  = weapons/magazines/assault_rifles/{mtex},
        cullFace = None,
        scale    = {scale:.4f},
{m249_attachment('Bip01_Prop2', prop2)}    }}
""")
    for mag, _, _, mtex, _ in RPK_OWN_MAGS:
        models.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTien_RPK_magazines|{mag},
        texture  = {mtex},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', GOM_AK_MAG_PROP2)}    }}

    model {mag}_GoM {{
        mesh     = weapons/magazines/GunsOfTien_RPK_magazines|{mag},
        texture  = {mtex},
        cullFace = None,
        scale    = {1.0 / scale:.4f},
    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_rpk.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    items = [f"module {MODULE} {{\n"]
    for gun, s in RPK_GUNS.items():
        parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.{gun}_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {MODULE}.{gun}_BOLT bolt_fired bolt_fired,",
                 f"{w}{MODULE}.RPK_Integrated_Bipod_Folded {MODULE}.{gun}_BIPOD_FOLDED integrated_bipod integrated_bipod,",
                 f"{w}{MODULE}.RPK_Integrated_Bipod_Deployed {MODULE}.{gun}_BIPOD_DEPLOYED integrated_bipod integrated_bipod,"]
        if gun == 'RPK':
            parts += [f"{w}{MODULE}.{mag} {MODULE}.{mag} magazine magazine," for mag, *_ in RPK_OWN_MAGS]
        parts += [f"{w}MarzGuns.{item} {MODULE}.{item}_GoT magazine magazine," for item, _, _ in RPK_GOM_MAGS[gun]]
        parts.append(f"{w}MarzGuns.AK_Mount MarzGuns.AK_Mount rail_up rail_up,")
        parts += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in GOM_AK_OPTICS]
        parts += [f"{w}MarzGuns.AK_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,",
                  f"{w}MarzGuns.PBS-1_Suppressor MarzGuns.PBS-1_Suppressor canon canon,"]
        parts += MD.model_lines(w, f"{MODULE}.{gun}")
        mag = s['mag'] if '.' in s['mag'] else f"{MODULE}.{s['mag']}"
        maxammo = 40 if gun == 'RPK' else 45
        items.append(f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = {s['crit']},
        AimingPerkCritModifier       = 4,
        CritDmgMultiplier            = {s['critmul']},
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 3,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = 15,
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['RPK'][0]},
        MaxSightRange                = {SIGHT['RPK'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.5,
        ConditionLowerChanceOneIn    = 350,
        ConditionMax                 = 15,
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
        Weight                       = {s['weight']},
        MetalValue                   = 60.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = {s['round']},
        AmmoBox                      = {s['box']},
        MagazineType                 = {mag},
        MaxAmmo                      = {maxammo},
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = {s['icon']},
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.{gun},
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
        SwingSound                   = {s['swing']},
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 2.0,
        SoundRadius                  = {s['sound'][0]},
        SoundVolume                  = {s['sound'][1]},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
    }}
""")
    for mag, rounds, weight, _, _ in RPK_OWN_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = swmg:bullet_762x39,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {MODULE}.RPK;MarzGuns.AK47,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{mag},
        WorldStaticModel = {MODULE}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    # GoM's magazines in the off hand at our size during the RPKs' reloads (HandMagazines.lua), as the STANAGs' _Hand
    for gun in RPK_GUNS:
        for item, _, _ in RPK_GOM_MAGS[gun]:
            items.append(f"""
    item {item}_Hand {{
        DisplayCategory  = WeaponMagazine,
        ItemType         = base:normal,
        Icon             = {item.replace('_Bakelite', '').replace('_Drum', '') if gun == 'RPK74' else item},
        Weight           = 0.0,
        Hidden           = true,
        StaticModel      = {MODULE}.{item}_GoT,
        WorldStaticModel = {MODULE}.{item}_GoT,
    }}
""")
    for part, _ in RPK_PARTS:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = BipodIntegrated,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write('scripts/GunsOfTien/items_rpk.txt', ''.join(items))
    # GoM repairs its AKs with Aiming=3
    write('scripts/GunsOfTien/fixing_rpk.txt', "module Base {\n" + ''.join(f"""    fixing Fix {gun} {{
        Require = {MODULE}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in RPK_GUNS) + "}\n")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for gun, s in RPK_GUNS.items():
        names[f'{MODULE}.{gun}'] = s['name']                  # GoM's "M60 Machine Gun", ours "M249 Light Machine Gun"
    for mag, _, _, _, name in RPK_OWN_MAGS:       # GoM's "7.62x39mm 30Rds Magazine", ours "UCP 40Rds Drum ..."
        names[f'{MODULE}.{mag}'] = name
    for part, name in RPK_PARTS:
        names[f'{MODULE}.{part}'] = name
    for item, name in GOM_AK_MAG_NAMES.items():
        names[f'{MODULE}.{item}_Hand'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# SVU (user, 2026-11-20: the 1991 OTs-03, main mod; docs/design.md 4p; meshes and points: scripts/build_svu.py,
# icons: scripts/make_svu_art.py, registries: shared/GunsOfTien/SVU.lua). TsKIB SOO's bullpup SVD on GoM's SVD: GoM's
# 10-round magazine (drawn at our size, `_GoT`), GoM's SVD bolt swap (carrier and handle in one), GoM's AK mount and
# every optic GoM fits on its SVD, and two bodies: the folding sights raised (no optic) or folded (SVU_FD, any optic).
SVU_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svu_points.json')
SVU_MAG = '762x54Magazine10_SVD'
GOM_SVD_MAG_PROP2 = {'offset': [0.0730, 0.0595, -0.0008], 'rotate': [-86.2737, 31.4012, -93.4148]}   # GoM's model
GOM_SVD_OPTICS = ['EXPS1_Sight', 'EXPS3_Sight', 'ElcanX2_Scope', 'LR10X_Scope', 'Aimpoint_Sight', 'TA28_Scope',
                  'LR4X_Scope', 'OKP3_Sight', 'ReflexS2_Sight', 'JS14_Sight', 'Kobra_Sight', 'TR06X_Scope', 'PSO1_Scope',
                  'LRX12X_Scope']
# Stats against GoM's SVD (docs/design.md 4p): the 520 mm barrel (100 mm shorter; the MVD poster still gives 830 m/s)
# a little less damage and range, quicker to bring up (a bullpup, 900 mm against 1225: Aiming Time 45 against 50,
# higher is slower) but a shorter sight radius and a brake (Hit 48 against 50, RecoilDelay 18 against 20: the brake
# takes up to 40 % of the recoil), 4.4 kg with the PSO-1 (GoM's SVD 4.3, the SVD's own figure with its scope). Sound
# from sound_model.py's model for a 20.5" 7.62x54R barrel: 236 / 67 (GoM's SVD 223 / 64 at 24.4"). GoM's SVD's
# sounds and shot.
SVU = {'name': 'SVU Semi-Automatic Rifle', 'min': 1.15, 'max': 1.9, 'hit': 48, 'aim': 45, 'recoil': 18, 'range': 55.0,
       'weight': 4.4, 'sound': (236, 67)}


def svu():
    pts = json.load(open(SVU_POINTS))
    scale = pts['_extras']['scale']
    tex = 'weapons/GunsOfTien/SVU'
    models = [f"module {MODULE} {{\n"]
    for model, node in (('SVU', 'SVU_BODY'), ('SVU_FD', 'SVU_FD_BODY')):
        models.append(f"""
    model {model} {{
        mesh     = weapons/firearms/GunsOfTien_SVU|{node},
        texture  = {tex},
        cullFace = None,
""")
        for name in ('muzzle', 'bolt_fired', 'magazine', 'world', 'rail_up', 'scope'):
            models.append(m249_attachment(name, pts[name]))
        models.append("    }\n")
    models.append(f"""
    model SVU_BOLT {{
        mesh     = weapons/firearms/GunsOfTien_SVU|SVU_BOLT,
        texture  = {tex},
        cullFace = None,
    }}

    model {SVU_MAG}_GoT {{
        mesh     = weapons/magazines/semi_rifles|{SVU_MAG},
        texture  = weapons/magazines/semi_rifles/{SVU_MAG},
        cullFace = None,
        scale    = {scale:.4f},
{m249_attachment('Bip01_Prop2', GOM_SVD_MAG_PROP2)}    }}
}}
""")
    write('scripts/GunsOfTien/models_svu.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.SVU_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.SVU_BOLT bolt_fired bolt_fired,",
             f"{w}MarzGuns.{SVU_MAG} {MODULE}.{SVU_MAG}_GoT magazine magazine,",
             f"{w}MarzGuns.AK_Mount MarzGuns.AK_Mount rail_up rail_up,"]
    parts += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in GOM_SVD_OPTICS]
    s = SVU
    items = f"""module {MODULE} {{

    item SVU {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = 30.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = {s['recoil']},
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['SVU'][0]},
        MaxSightRange                = {SIGHT['SVU'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 200,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = true,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = {s['weight']},
        MetalValue                   = 45.0,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x54,
        AmmoBox                      = MarzGuns.762x54_Box,
        MagazineType                 = MarzGuns.{SVU_MAG},
        MaxAmmo                      = 10,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_SVU,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.SVU,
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
        SwingSound                   = MSR700Shoot,
        UnequipSound                 = M14UnEquip,
        SoundGain                    = 2.0,
        SoundRadius                  = {s['sound'][0]},
        SoundVolume                  = {s['sound'][1]},
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
    }}

    item {SVU_MAG}_Hand {{
        DisplayCategory  = WeaponMagazine,
        ItemType         = base:normal,
        Icon             = {SVU_MAG},
        Weight           = 0.0,
        Hidden           = true,
        StaticModel      = {MODULE}.{SVU_MAG}_GoT,
        WorldStaticModel = {MODULE}.{SVU_MAG}_GoT,
    }}
}}
"""
    write('scripts/GunsOfTien/items_svu.txt', items)
    # GoM repairs its SVD with Aiming=3
    write('scripts/GunsOfTien/fixing_svu.txt', f"""module Base {{
    fixing Fix SVU {{
        Require = {MODULE}.SVU,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.SVU'] = s['name']                       # GoM's "SVD Semi-Automatic Rifle"
    names[f'{MODULE}.{SVU_MAG}_Hand'] = 'SVD 10Rds 7.62x54mm Magazine'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# RPD (user, 2026-11-02: "Older RPD pls."; docs/design.md 4k; meshes and points: scripts/build_rpd.py, icons:
# scripts/make_rpd_art.py, registries: shared/GunsOfTien/RPD.lua). Degtyaryov's first-model squad machine gun on GoM's
# M60 pattern, as our M249: the body, the operating handle on the slide (reciprocating, so it is the gun's Bolt part on
# GoM's swap), two bipod parts drawn in the gun's space, and its 100-round belt drum as the Clip.
RPD_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rpd_points.json')
RPD_DRUM = '762x39Drum100_RPD'
RPD_PARTS = [  # hidden integrated parts: (item, part type, weight, English name); GoM's M60 bipod weighs 0.7 deployed
    ('RPD_Integrated_Bipod_Folded', 'BipodIntegrated', None, 'RPD Integrated Bipod (Folded)'),
    ('RPD_Integrated_Bipod_Deployed', 'BipodIntegrated', None, 'RPD Integrated Bipod (Deployed)'),
]


def rpd():
    pts = json.load(open(RPD_POINTS))
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model RPD {{
        mesh     = weapons/firearms/GunsOfTien_RPD|RPD_BODY,
        texture  = {tex}/RPD,
        cullFace = None,
"""]
    for name in ('muzzle', 'magazine', 'bolt_fired', 'world'):
        models.append(m249_attachment(name, pts[name]))
    models.append("    }\n")
    for node in ('BOLT', 'BIPOD_FOLDED', 'BIPOD_DEPLOYED'):
        models.append(f"""
    model RPD_{node} {{
        mesh     = weapons/firearms/GunsOfTien_RPD|RPD_{node},
        texture  = {tex}/RPD,
        cullFace = None,
    }}
""")
    bd = pts['_bounds'][RPD_DRUM]
    models.append(f"""
    model {RPD_DRUM} {{
        mesh     = weapons/magazines/GunsOfTien_RPD_drum|{RPD_DRUM},
        texture  = {tex}/{RPD_DRUM},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', prop2_moved(GOM_M60_BOX_PROP2, GOM_M60_BOX_BOUNDS, (bd['min'], bd['max'])))}    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_rpd.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.RPD_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.RPD_BOLT bolt_fired bolt_fired,",
             f"{w}{MODULE}.RPD_Integrated_Bipod_Folded {MODULE}.RPD_BIPOD_FOLDED integrated_bipod integrated_bipod,",
             f"{w}{MODULE}.RPD_Integrated_Bipod_Deployed {MODULE}.RPD_BIPOD_DEPLOYED integrated_bipod integrated_bipod,",
             f"{w}{MODULE}.{RPD_DRUM} {MODULE}.{RPD_DRUM} magazine magazine,"]
    # Stats (docs/design.md 4k): beside our M249 (GoM's M60 pattern): the RPK's 7.62x39 damage from its 520 mm barrel,
    # a little steadier than the M249 (lighter recoil, Hit 40), GoM's M60 handling and wear; 7.4 kg real drawn as the
    # M249 is (5.3 for 7.5 kg): 5.2; jams a little more than an M249 on a box (the drum's dirt trouble); full auto only.
    # Sound from sound_model.py's model: 7.62x39 from 20.5": 163 / 47; the shot and gain GoM's 7.62x39 guns' (JS14Shoot,
    # 2.0), not the M249's 5.56 (user, 2026-11-02).
    items = [f"module {MODULE} {{\n", f"""
    item RPD {{
        MinDamage                    = 1.55,
        MaxDamage                    = 1.9,
        CriticalChance               = 25.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 5.0,
        HitChance                    = 40,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 65,
        RecoilDelay                  = 15,
        MaxRange                     = 55.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['RPD'][0]},
        MaxSightRange                = {SIGHT['RPD'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 1.0,
        ConditionLowerChanceOneIn    = 230,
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
        Weight                       = 5.2,
        MetalValue                   = 70.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x39,
        AmmoBox                      = MarzGuns.762x39_Box,
        MagazineType                 = {MODULE}.{RPD_DRUM},
        MaxAmmo                      = 100,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_RPD,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.RPD,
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
        SoundGain                    = 2.0,
        SoundRadius                  = 163,
        SoundVolume                  = 47,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
    }}

    item {RPD_DRUM} {{
        AmmoType         = swmg:bullet_762x39,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{RPD_DRUM},
        ItemType         = base:weaponpart,
        MaxAmmo          = 100,
        MountOn          = {MODULE}.RPD,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = 0.8,
        WeightModifier   = 0.8,
        StaticModel      = {MODULE}.{RPD_DRUM},
        WorldStaticModel = {MODULE}.{RPD_DRUM},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""]
    for part, ptype, weight, _ in RPD_PARTS:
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
    write('scripts/GunsOfTien/items_rpd.txt', ''.join(items))
    # GoM repairs both its machine guns with Aiming=6
    write('scripts/GunsOfTien/fixing_rpd.txt', f"""module Base {{
    fixing Fix RPD {{
        Require = {MODULE}.RPD,
        Fixer   = MarzGuns.RepairPack; Aiming=6,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.RPD'] = 'RPD Light Machine Gun'
    names[f'{MODULE}.{RPD_DRUM}'] = 'RPD 100Rds 7.62x39mm Belt Drum'
    for part, _, _, name in RPD_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Glock 21 (user, 2026-10-30: Glock's .45 of 1990, the Gen 2 of 1993 with GoM's pistol parts anyway; meshes and points:
# scripts/build_glock21.py, icons: scripts/make_glock21_art.py, registries: shared/GunsOfTien/Glock21.lua). GoM's
# pistol pattern (its Glock 17 for the model and parts, its USP for the .45): body + slide drawn through
# MarzGuns.Slide_Lock / Slide_Fired, the magazine in the gun's own space, GoM's Beretta mount and pistol sights, its
# underbarrel lasers (each with its beam, Lasers.lua) and lights, its .45 mount device and P45 suppressor at `canon`.
GLOCK21_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'glock21_points.json')
GLOCK21_MAG = '45Magazine13_GLOCK21'
# The hand's point (Gunworks draws the magazine in the off hand at Bip01_Prop2 through the StaticModel's own point of
# that name): GoM's Glock 17 magazine's rotate, the offset moved so ours lands where GoM's does
# (post93/build_mp7.py bip01_prop2(), run by build_vector.py: vector_points.json _extras.pistol_magazines)
GLOCK21_MAG_PROP2 = ('-0.0148 -0.0029 -0.0516', '7.4929 -4.9199 -40.7737')
PISTOL_SIGHTS = ['PL4_Sight', 'PM2_Sight', 'PS1_Sight']
PISTOL_LASERS = ['PJ-3_Laser', 'PX1_Laser', 'TR-1_Laser']
PISTOL_LIGHTS = ['LP_Light', 'TL_Light']


def glock21():
    pts = json.load(open(GLOCK21_POINTS))
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model GLOCK21 {{
        mesh     = weapons/firearms/GunsOfTien_GLOCK21|GLOCK21_BODY,
        texture  = {tex}/GLOCK21,
        cullFace = None,
"""]
    for name in ('muzzle', 'slide_fired', 'world', 'rail_up', 'scope', 'underbarrel', 'canon'):
        models.append(m249_attachment(name, pts[name]))
    models.append(f"""    }}

    model GLOCK21_SLIDE {{
        mesh     = weapons/firearms/GunsOfTien_GLOCK21|GLOCK21_SLIDE,
        texture  = {tex}/GLOCK21,
        cullFace = None,
    }}

    model {GLOCK21_MAG} {{
        mesh     = weapons/magazines/GunsOfTien_GLOCK21_magazines|{GLOCK21_MAG},
        texture  = {tex}/{GLOCK21_MAG},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {GLOCK21_MAG_PROP2[0]}, rotate = {GLOCK21_MAG_PROP2[1]}, }}
    }}
}}
""")
    write('scripts/GunsOfTien/models_glock21.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Slide_Lock {MODULE}.GLOCK21_SLIDE slide_Lock slide_Lock,",
             f"{w}MarzGuns.Slide_Fired {MODULE}.GLOCK21_SLIDE slide_fired slide_fired,",
             f"{w}{MODULE}.{GLOCK21_MAG} {MODULE}.{GLOCK21_MAG} magazine magazine,",
             f"{w}MarzGuns.Beretta_Mount MarzGuns.Beretta_Mount rail_up rail_up,"]
    parts += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in PISTOL_SIGHTS]
    parts += [f"{w}MarzGuns.{o} MarzGuns.{o} underbarrel underbarrel," for o in PISTOL_LASERS]
    parts += [f"{w}{MODULE}.LaserBeam_{o.replace('-', '')} {MODULE}.LaserBeam_{o.replace('-', '')} underbarrel "
              f"underbarrel," for o in PISTOL_LASERS]
    parts += [f"{w}MarzGuns.{o} MarzGuns.{o} underbarrel underbarrel," for o in PISTOL_LIGHTS]
    parts += [f"{w}MarzGuns.45_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,",
              f"{w}MarzGuns.P45_Suppressor MarzGuns.P45_Suppressor canon canon,"]
    # Stats: GoM's USP (the same round from a 117 mm barrel against its 112), with Glock's 13 rounds, its 825 g
    # (GoM's USP weighs 0.74 for 780 g), GoM's Glock 17's durability, and the main mod's sound model (.45 from 4.6":
    # 83 / 24, as SoundTable.lua gives GoM's USP 84 / 24); GoM's .45 handling sounds (its M1911 set, as its USP).
    item = f"""module {MODULE} {{

    item GLOCK21 {{
        MinDamage                    = 1.0,
        MaxDamage                    = 1.1,
        CriticalChance               = 22.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 50,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 30,
        RecoilDelay                  = 15,
        MaxRange                     = 20.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['GLOCK21'][0]},
        MaxSightRange                = {SIGHT['GLOCK21'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.05,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 230,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 7.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Holster,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 0.8,
        MetalValue                   = 30.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_45,
        AmmoBox                      = MarzGuns.45_Box,
        ClipSize                     = 13,
        MagazineType                 = {MODULE}.{GLOCK21_MAG},
        MaxAmmo                      = 13,
        Reloadtime                   = 30,
        WeaponReloadType             = handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_GLOCK21,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Handgun,
        WeaponSprite                 = {MODULE}.GLOCK21,
        AimReleaseSound              = M1911AimRelease,
        BreakSound                   = M1911Break,
        BringToBearSound             = M1911BringToBear,
        ClickSound                   = M1911Jam,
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
        RackSound                    = M1911Rack,
        ShellFallSound               = M1911CartridgeFall,
        SwingSound                   = M1911Shoot,
        UnequipSound                 = M1911UnEquip,
        SoundGain                    = 1.5,
        SoundRadius                  = 83,
        SoundVolume                  = 24,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_handgun02,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
        KnockdownMod                 = 2.0,
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
    }}

    item {GLOCK21_MAG} {{
        AmmoType         = swmg:bullet_45,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{GLOCK21_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 13,
        MountOn          = {MODULE}.GLOCK21,
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = 0.05,
        WeightModifier   = 0.05,
        StaticModel      = {MODULE}.{GLOCK21_MAG},
        WorldStaticModel = {MODULE}.{GLOCK21_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
}}
"""
    write('scripts/GunsOfTien/items_glock21.txt', item)
    # GoM repairs its pistols with RepairPack, Aiming 3
    write('scripts/GunsOfTien/fixing_glock21.txt', f"""module Base {{
    fixing Fix GLOCK21 {{
        Require = {MODULE}.GLOCK21,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.GLOCK21'] = 'Glock-21 Pistol'                             # GoM's "Glock-17" (GOM_NAMES)
    names[f'{MODULE}.{GLOCK21_MAG}'] = 'Glock-21 13Rds .45 ACP Magazine'       # GoM's "USP 12Rds .45 ACP Magazine"
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Walther PPK in .22 LR (user, 2026-11-19: "one mag only", "should fit an ankle holster"; meshes and points:
# scripts/build_ppk.py, icons: scripts/make_ppk_art.py, registries: shared/GunsOfTien/PPK.lua). The Glock 21's pattern
# (GoM's pistols): body + slide drawn through MarzGuns.Slide_Lock / Slide_Fired, the magazine in the gun's own space;
# no GoM parts (build_ppk.py's docstring: they swamp a 155 mm pistol, and the .22 PPK had no rail or thread).
PPK_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ppk_points.json')
PPK_MAG = '22LRMagazine8_PPK'


def ppk():
    pts = json.load(open(PPK_POINTS))
    prop2 = pts['_extras']['mag_prop2']
    p2o = ' '.join('%.4f' % v for v in prop2['offset'])
    p2r = ' '.join('%.4f' % v for v in prop2['rotate'])
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model PPK {{
        mesh     = weapons/firearms/GunsOfTien_PPK|PPK_BODY,
        texture  = {tex}/PPK,
        cullFace = None,
"""]
    for name in ('muzzle', 'slide_fired', 'world'):
        models.append(m249_attachment(name, pts[name]))
    models.append(f"""    }}

    model PPK_SLIDE {{
        mesh     = weapons/firearms/GunsOfTien_PPK|PPK_SLIDE,
        texture  = {tex}/PPK,
        cullFace = None,
    }}

    model {PPK_MAG} {{
        mesh     = weapons/magazines/GunsOfTien_PPK_magazines|{PPK_MAG},
        texture  = {tex}/{PPK_MAG},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {p2o}, rotate = {p2r}, }}
    }}
}}
""")
    write('scripts/GunsOfTien/models_ppk.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Slide_Lock {MODULE}.PPK_SLIDE slide_Lock slide_Lock,",
             f"{w}MarzGuns.Slide_Fired {MODULE}.PPK_SLIDE slide_fired slide_fired,",
             f"{w}{MODULE}.{PPK_MAG} {MODULE}.{PPK_MAG} magazine magazine,"]
    # Stats: the HK416 .22's (the main mod's .22 LR in a 9" Post-93 pistol: 0.3-0.6, crit 25 x3.0) from a 3.3" barrel
    # (about 20 % less energy: 0.25-0.5), with GoM's pistol crit chance and a pistol's handling: lighter and quicker to
    # aim than GoM's 9mm pistols (Aimingtime 25 against 30), a soft blowback .22 (RecoilDelay 9, GoM's pistols 11-17),
    # short sights and barrel (HitChance 48, range 16), rimfire feeding (jam 1.5). Walther's 8 rounds (the PPK .22's
    # magazine; the later PPK/S .22 took 10), about 590 g (GoM's USP: 0.74 for 780 g, so 0.55). Sound from the main
    # mod's model (sound_model.py's formula: .22 LR, 2 grains, against an 18" barrel, no crack: 96 / 27 from 3.3"; the
    # HK416 .22's 71 / 20 from 9"), the .22 LR shot every .22 gun fires, GoM's pistol gain; GoM's M9 handling sounds
    # as its Glock 17. HolsterSmall: the Micro Uzi's and GoM's Detective .38's, so the ankle holster takes it too (every
    # vanilla slot that takes Holster takes HolsterSmall).
    item = f"""module {MODULE} {{

    item PPK {{
        MinDamage                    = 0.25,
        MaxDamage                    = 0.5,
        CriticalChance               = 22.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 3.0,
        HitChance                    = 48,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 25,
        RecoilDelay                  = 9,
        MaxRange                     = 16.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['PPK'][0]},
        MaxSightRange                = {SIGHT['PPK'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.05,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        JamGunChance                 = 1.5,
        ConditionLowerChanceOneIn    = 250,
        ConditionMax                 = 10,
        PushBackMod                  = 0.15,
        StopPower                    = 0.6,
        DoorDamage                   = 2,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = HolsterSmall,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 0.55,
        MetalValue                   = 20.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_22lr,
        AmmoBox                      = {Q22['box']},
        ClipSize                     = 8,
        MagazineType                 = {MODULE}.{PPK_MAG},
        MaxAmmo                      = 8,
        Reloadtime                   = 30,
        WeaponReloadType             = handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_PPK,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Handgun,
        WeaponSprite                 = {MODULE}.PPK,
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
        SwingSound                   = GunsOfTien_22LRShoot,
        UnequipSound                 = M9UnEquip,
        SoundGain                    = 1.5,
        SoundRadius                  = 96,
        SoundVolume                  = 27,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_handgun02,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 2,
        SplatSize                    = 2,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
        KnockdownMod                 = 1.0,
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
    }}

    item {PPK_MAG} {{
        AmmoType         = gunsoftien:bullet_22lr,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{PPK_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 8,
        MountOn          = {MODULE}.PPK,
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = 0.05,
        WeightModifier   = 0.05,
        StaticModel      = {MODULE}.{PPK_MAG},
        WorldStaticModel = {MODULE}.{PPK_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
}}
"""
    write('scripts/GunsOfTien/items_ppk.txt', item)
    # GoM repairs its pistols with RepairPack, Aiming 3
    write('scripts/GunsOfTien/fixing_ppk.txt', f"""module Base {{
    fixing Fix PPK {{
        Require = {MODULE}.PPK,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.PPK'] = 'PPK Pistol'                                     # no maker names (GOM_NAMES)
    names[f'{MODULE}.{PPK_MAG}'] = 'PPK 8Rds .22 LR Magazine'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Tokarev TT-33 in 7.62x25mm (user, 2026-11-25: the Tokarev release; named TT-33 on my recommendation: the TT-30 does
# not differ in play and every reference is a TT-33; meshes and points: scripts/build_tt.py, icons:
# scripts/make_tt_art.py, registries: shared/GunsOfTien/TT33.lua). The PPK's pattern (GoM's pistols): body + slide
# drawn through MarzGuns.Slide_Lock / Slide_Fired, the magazine in the gun's own space; no GoM parts (no rail, no
# threaded barrel).
TT33_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tt_points.json')
TT33_MAG = '762x25Magazine8_TT33'


def tt33():
    pts = json.load(open(TT33_POINTS))
    prop2 = pts['_extras']['mag_prop2']
    p2o = ' '.join('%.4f' % v for v in prop2['offset'])
    p2r = ' '.join('%.4f' % v for v in prop2['rotate'])
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model TT33 {{
        mesh     = weapons/firearms/GunsOfTien_TT33|TT33_BODY,
        texture  = {tex}/TT33,
        cullFace = None,
"""]
    for name in ('muzzle', 'slide_fired', 'world'):
        models.append(m249_attachment(name, pts[name]))
    models.append(f"""    }}

    model TT33_SLIDE {{
        mesh     = weapons/firearms/GunsOfTien_TT33|TT33_SLIDE,
        texture  = {tex}/TT33,
        cullFace = None,
    }}

    model {TT33_MAG} {{
        mesh     = weapons/magazines/GunsOfTien_TT33_magazines|{TT33_MAG},
        texture  = {tex}/{TT33_MAG},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {p2o}, rotate = {p2r}, }}
    }}
}}
""")
    write('scripts/GunsOfTien/models_tt33.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Slide_Lock {MODULE}.TT33_SLIDE slide_Lock slide_Lock,",
             f"{w}MarzGuns.Slide_Fired {MODULE}.TT33_SLIDE slide_fired slide_fired,",
             f"{w}{MODULE}.{TT33_MAG} {MODULE}.{TT33_MAG} magazine magazine,"]
    # Stats: GoM's 9mm service pistols (its Hi-Power and P226: 0.8-1.1, StopPower 5), whose energy the Tokarev round
    # matches with a lighter, narrower bullet, between them and GoM's M1911 in handling: small fixed sights and an
    # upright grip (HitChance 45: the Hi-Power's 40, the M1911's 50), crit 18 (15 / 20), Aimingtime 27 (30 / 25), a
    # sharp recoil (RecoilDelay 14: 13 / 15), eight rounds, 854 g (GoM's M1911: 1.1 for 1105 g, so 0.85), the
    # Hi-Power's durability. The plain round does not pierce (the Steel Core load does: Ammunition.lua). Sound from
    # the main mod's model (sound_model.py's formula: 8 grains from a 4.6" barrel, supersonic: 124 / 35; GoM's 9mm
    # pistols come to 114 / 33), GoM's 9mm shot and M9 handling sounds. Holster as GoM's pistols.
    item = f"""module {MODULE} {{

    item TT33 {{
        MinDamage                    = 0.8,
        MaxDamage                    = 1.1,
        CriticalChance               = 18.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 45,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 27,
        RecoilDelay                  = 14,
        MaxRange                     = 20.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['TT33'][0]},
        MaxSightRange                = {SIGHT['TT33'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.05,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 190,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 5.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Holster,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 0.85,
        MetalValue                   = 30.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_762x25,
        AmmoBox                      = {Q762x25['box']},
        ClipSize                     = 8,
        MagazineType                 = {MODULE}.{TT33_MAG},
        MaxAmmo                      = 8,
        Reloadtime                   = 30,
        WeaponReloadType             = handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_TT33,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Handgun,
        WeaponSprite                 = {MODULE}.TT33,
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
        SoundGain                    = 1.7,
        SoundRadius                  = 124,
        SoundVolume                  = 35,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_handgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
        KnockdownMod                 = 2.0,
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
    }}

    item {TT33_MAG} {{
        AmmoType         = gunsoftien:bullet_762x25,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{TT33_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 8,
        MountOn          = {MODULE}.TT33,
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = 0.05,
        WeightModifier   = 0.05,
        StaticModel      = {MODULE}.{TT33_MAG},
        WorldStaticModel = {MODULE}.{TT33_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
}}
"""
    write('scripts/GunsOfTien/items_tt33.txt', item)
    # GoM repairs its pistols with RepairPack, Aiming 3
    write('scripts/GunsOfTien/fixing_tt33.txt', f"""module Base {{
    fixing Fix TT33 {{
        Require = {MODULE}.TT33,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.TT33'] = 'TT-33 Pistol'                                   # no maker names (GOM_NAMES)
    names[f'{MODULE}.{TT33_MAG}'] = 'TT-33 8Rds 7.62x25mm Magazine'            # GoM's "USP 12Rds .45 ACP Magazine"
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Makarov PM in 9x18mm (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635"; the main mod: East
# German and Bulgarian surplus in US gun shops from 1991; meshes and points: scripts/build_makarov.py, icons:
# scripts/make_makarov_art.py, registries: shared/GunsOfTien/Makarov.lua). The TT-33's pattern (GoM's pistols): body +
# slide drawn through MarzGuns.Slide_Lock / Slide_Fired, the magazine in the gun's own space; no GoM parts (no rail);
# the 9x18mm muzzle parts as the TT-33 takes its calibre's (muzzle_devices.py).
MAKAROV_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'makarov_points.json')
MAKAROV_MAG = '9x18Magazine8_MAKAROV'


def makarov():
    pts = json.load(open(MAKAROV_POINTS))
    prop2 = pts['_extras']['mag_prop2']
    p2o = ' '.join('%.4f' % v for v in prop2['offset'])
    p2r = ' '.join('%.4f' % v for v in prop2['rotate'])
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model MAKAROV {{
        mesh     = weapons/firearms/GunsOfTien_MAKAROV|MAKAROV_BODY,
        texture  = {tex}/MAKAROV,
        cullFace = None,
"""]
    for name in ('muzzle', 'slide_fired', 'world'):
        models.append(m249_attachment(name, pts[name]))
    models.append(f"""    }}

    model MAKAROV_SLIDE {{
        mesh     = weapons/firearms/GunsOfTien_MAKAROV|MAKAROV_SLIDE,
        texture  = {tex}/MAKAROV,
        cullFace = None,
    }}

    model {MAKAROV_MAG} {{
        mesh     = weapons/magazines/GunsOfTien_MAKAROV_magazines|{MAKAROV_MAG},
        texture  = {tex}/{MAKAROV_MAG},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {p2o}, rotate = {p2r}, }}
    }}
}}
""")
    write('scripts/GunsOfTien/models_makarov.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Slide_Lock {MODULE}.MAKAROV_SLIDE slide_Lock slide_Lock,",
             f"{w}MarzGuns.Slide_Fired {MODULE}.MAKAROV_SLIDE slide_fired slide_fired,",
             f"{w}{MODULE}.{MAKAROV_MAG} {MODULE}.{MAKAROV_MAG} magazine magazine,"]
    # Stats: below GoM's 9mm service pistols (Hi-Power, P226: 0.8-1.1, StopPower 5): the 9x18mm carries about 60 % of
    # the 9x19mm's energy, so 0.7-1.0, StopPower 4, crit 15; small fixed sights and a heavy double-action pull
    # (HitChance 44, Aimingtime 26), a light blowback gun's snappy recoil (RecoilDelay 13), range 18; eight rounds,
    # 730 g (GoM's M1911: 1.1 for 1105 g, so 0.73); famously reliable (jam 1, condition 1 in 220). Sound from
    # sound_model.py's formula (9x18mm from a 3.7" barrel: 106 / 30; GoM's 9mm pistols 114 / 33), GoM's 9mm shot and
    # M9 handling sounds. HolsterSmall (user, 2026-12-02: 161 mm and 0.73 kg,
    # GoM's snub Detective .38's size; the PPK's and Micro Uzi's), so vanilla's ankle holster takes it too.
    item = f"""module {MODULE} {{

    item MAKAROV {{
        MinDamage                    = 0.7,
        MaxDamage                    = 1.0,
        CriticalChance               = 15.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 44,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 26,
        RecoilDelay                  = 13,
        MaxRange                     = 18.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['MAKAROV'][0]},
        MaxSightRange                = {SIGHT['MAKAROV'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.95,
        AimingPerkMinAngleModifier   = 0.05,
        FireMode                     = Single,
        FireModePossibilities        = Single,
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = 220,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 4.0,
        DoorDamage                   = 5,
        Projectilecount              = 1,
        MaxHitcount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = HolsterSmall,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 0.73,
        MetalValue                   = 30.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_9x18,
        AmmoBox                      = {Q9x18['box']},
        ClipSize                     = 8,
        MagazineType                 = {MODULE}.{MAKAROV_MAG},
        MaxAmmo                      = 8,
        Reloadtime                   = 30,
        WeaponReloadType             = handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_MAKAROV,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Handgun,
        WeaponSprite                 = {MODULE}.MAKAROV,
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
        SoundGain                    = 1.7,
        SoundRadius                  = 106,
        SoundVolume                  = 30,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_handgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
        KnockdownMod                 = 2.0,
        MultipleHitConditionAffected = false,
        ToHitModifier                = 1.5,
    }}

    item {MAKAROV_MAG} {{
        AmmoType         = gunsoftien:bullet_9x18,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{MAKAROV_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 8,
        MountOn          = {MODULE}.MAKAROV,
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = 0.05,
        WeightModifier   = 0.05,
        StaticModel      = {MODULE}.{MAKAROV_MAG},
        WorldStaticModel = {MODULE}.{MAKAROV_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
}}
"""
    write('scripts/GunsOfTien/items_makarov.txt', item)
    # GoM repairs its pistols with RepairPack, Aiming 3
    write('scripts/GunsOfTien/fixing_makarov.txt', f"""module Base {{
    fixing Fix MAKAROV {{
        Require = {MODULE}.MAKAROV,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.MAKAROV'] = 'Makarov PM Pistol'                                   # no maker names (GOM_NAMES)
    names[f'{MODULE}.{MAKAROV_MAG}'] = 'Makarov PM 8Rds 9x18mm Magazine'            # GoM's "USP 12Rds .45 ACP Magazine"
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# PPSh-41 in 7.62x25mm (user, 2026-11-23: the Tokarev release, with the TT-33; meshes and points:
# scripts/build_ppsh41.py, icons: scripts/make_ppsh41_art.py, registries: shared/GunsOfTien/PPSH41.lua). GoM's
# Thompson pattern (its closest gun): rifle-held, the cocking handle on GoM's Bolt_Lock / Bolt_Fired swap, the
# magazines at the gun's `magazine` point, no GoM parts (no rail, no thread; the compensator is part of the jacket).
PPSH41_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ppsh41_points.json')
PPSH41_DRUM, PPSH41_BOX = '762x25Drum71_PPSH41', '762x25Magazine35_PPSH41'
# The off hand's point: GoM gives its Thompson's three magazines one Bip01_Prop2 (their origins at the top); ours
# take it with their middles where GoM's drum's and 30-round box's are (bounds measured from GoM's smgs.fbx)
GOM_THOMPSON_MAG_PROP2 = {'offset': [0.0033, 0.0921, 0.0025], 'rotate': [-87.5316, 0.6323, -109.3767]}
GOM_THOMPSON_DRUM_BOUNDS = ([-0.0579, -0.0126, -0.1148], [0.0579, 0.0152, 0.0063])
GOM_THOMPSON_BOX_BOUNDS = ([-0.0080, -0.0127, -0.1524], [0.0080, 0.0122, 0.0082])
# item, rounds, weight (GoM's Thompson drum 0.35 and 30-round box 0.15), name
PPSH41_MAGS = [(PPSH41_DRUM, 71, '0.3', 'PPSh-41 71Rds 7.62x25mm Drum', GOM_THOMPSON_DRUM_BOUNDS),
               (PPSH41_BOX, 35, '0.15', 'PPSh-41 35Rds 7.62x25mm Magazine', GOM_THOMPSON_BOX_BOUNDS)]


def ppsh41():
    pts = json.load(open(PPSH41_POINTS))
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model PPSH41 {{
        mesh     = weapons/firearms/GunsOfTien_PPSH41|PPSH41_BODY,
        texture  = {tex}/PPSH41,
        cullFace = None,
"""]
    for name in ('muzzle', 'magazine', 'bolt_lock', 'bolt_fired', 'world'):
        models.append(m249_attachment(name, pts[name]))
    models.append(f"""    }}

    model PPSH41_BOLT {{
        mesh     = weapons/firearms/GunsOfTien_PPSH41|PPSH41_BOLT,
        texture  = {tex}/PPSH41,
        cullFace = None,
    }}
""")
    for mag, _, _, _, gom_bounds in PPSH41_MAGS:
        bd = pts['_bounds'][mag]
        models.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTien_PPSH41_magazines|{mag},
        texture  = {tex}/{mag},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', prop2_moved(GOM_THOMPSON_MAG_PROP2, gom_bounds, (bd['min'], bd['max'])))}    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_ppsh41.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.PPSH41_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.PPSH41_BOLT bolt_fired bolt_fired,"]
    parts += [f"{w}{MODULE}.{mag} {MODULE}.{mag} magazine magazine," for mag, _, _, _, _ in PPSH41_MAGS]
    # Stats: GoM's Thompson is its M1911 from a long barrel (0.9-1.2 to 1.0-1.6: x1.11 / x1.33); the same step on the
    # TT-33's 0.8-1.1 gives 0.9-1.45. Thompson handling (Hit 50, Aimingtime 40, range 30, its 3-11 sights), the
    # TT-33's crit 18 and the round's sharper recoil than a .45's (RecoilDelay 14), GoM's SMG wear (1 in 200), 3.63 kg
    # drawn as GoM's Thompson is (4.0 for 4.9 kg): 3.0. Automatic with a selector for single shots (the lever ahead
    # of the trigger), about 900 rounds a minute (PPSH41.lua). The plain round does not pierce. Sound from the main
    # mod's model (sound_model.py's formula: 8 grains from a 10.6" barrel against the pistol's 4.6": 97 / 28), GoM's
    # 9mm shot (its MP5's) and its Thompson's handling sounds and gain.
    items = [f"module {MODULE} {{\n", f"""
    item PPSH41 {{
        MinDamage                    = 0.9,
        MaxDamage                    = 1.45,
        CriticalChance               = 18.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = 50,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 40,
        RecoilDelay                  = 14,
        MaxRange                     = 30.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['PPSH41'][0]},
        MaxSightRange                = {SIGHT['PPSH41'][1]},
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
        Weight                       = 3.0,
        MetalValue                   = 45.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_762x25,
        AmmoBox                      = {Q762x25['box']},
        MagazineType                 = {MODULE}.{PPSH41_DRUM},
        MaxAmmo                      = 71,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_PPSH41,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.PPSH41,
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
        SoundGain                    = 2.0,
        SoundRadius                  = 97,
        SoundVolume                  = 28,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
    }}
"""]
    for mag, rounds, weight, _, _ in PPSH41_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = gunsoftien:bullet_762x25,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {MODULE}.PPSH41,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{mag},
        WorldStaticModel = {MODULE}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    items.append("}\n")
    write('scripts/GunsOfTien/items_ppsh41.txt', ''.join(items))
    # GoM repairs its Thompson with RepairPack, Aiming 3
    write('scripts/GunsOfTien/fixing_ppsh41.txt', f"""module Base {{
    fixing Fix PPSH41 {{
        Require = {MODULE}.PPSH41,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.PPSH41'] = 'PPSh-41 Submachine Gun'                       # GoM's "... Submachine Gun"
    for mag, _, _, name, _ in PPSH41_MAGS:
        names[f'{MODULE}.{mag}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# GoM's MP5 family as GoM draws it (user, 2026-11-23: drop our MP5 resize). From 2026-10-27 to 2026-11-23 this mod
# declared GoM's MP5 / MP5SD / MP5A2 / MP5K and magazine models again (zz_GunsOfTien/models_mp5.txt) with GoM's meshes
# scaled to the Uzis' proportion (scripts/build_mp5.py, GunsOfTien_MP5.fbx). GoM's November 2026 update rescaled its MP5
# meshes itself (0.779 of their size before: GOM_MP5_K), moved their points and added a jungle-taped 60, so the
# override, its meshes and its build script were removed and GoM's own models apply unchanged. Only the name stays:
# GoM's MP5 is shown as the MP5A3 it is (retractable stock; the MP5A1 has none), next to GoM's own "MP5A2 Submachine
# Gun".
# No maker names on guns (user, 2026-11-26): GoM's branded guns and the parts named after one gun lose the brand;
# a bare model number takes GoM's own "Model 70 Bolt Rifle" form. Kept: cartridge names (.308 Winchester), names
# that are the gun itself (Glock, Desert Eagle, Mosin-Nagant, Browning Automatic Rifle) and GoM's rail families
# (Beretta / Colt Mounting Rail, Beretta Stock: shared by several pistols). Pistols end in "Pistol" as the long guns
# end in their type (user, 2026-11-26).
GOM_NAMES = {
    'MarzGuns.MP5': 'MP5A3 Submachine Gun',
    'MarzGuns.FNC': 'FNC Assault Rifle',
    'MarzGuns.FNC_Integrated_Stock_Deployed': 'FNC Integrated Stock (Deployed)',
    'MarzGuns.FNC_Integrated_Stock_Folded': 'FNC Integrated Stock (Folded)',
    'MarzGuns.FAL': 'FAL Battle Rifle',
    'MarzGuns.W1894': 'Model 1894 Rifle',
    'MarzGuns.M1895': 'Model 1895 Rifle',
    'MarzGuns.W1887': 'Model 1887 Shotgun',
    'MarzGuns.W1873': 'Model 1873 Rifle',
    'MarzGuns.W1873_CARBINE': 'Model 1873 Short Carbine',
    'MarzGuns.M92FS': 'M92FS Pistol',
    'MarzGuns.M93R': 'M93R Pistol',
    'MarzGuns.HIPOWER': 'Hi-Power Pistol',
    'MarzGuns.P226': 'P226 Pistol',
    'MarzGuns.USP': 'USP Pistol',
    'MarzGuns.M1911': 'M1911 Pistol',
    'MarzGuns.VP70M': 'VP70M Pistol',
    'MarzGuns.GLOCK17': 'Glock-17 Pistol',
    'MarzGuns.DEAGLE': '.50 Desert Eagle Pistol',
    'MarzGuns.Rem700_Sling': 'Model 700 Sling',
    'MarzGuns.SW629': 'Model 629 Revolver',
    'MarzGuns.COLT_SINGLE': 'Single Action Revolver',
    'MarzGuns.PYTHON': 'Python Revolver',
    'MarzGuns.MAC10': 'MAC-10 Machine Pistol',
    'MarzGuns.MOSSBERG_590': 'Model 590 Shotgun',
    'MarzGuns.BENELLI_M4': 'M4 Super 90 Semi-Shotgun',
    'MarzGuns.STEVENS_555': 'Model 555 Double Barrel Shotgun',
    'MarzGuns.STEVENS_555_Barrel_Close': 'Model 555 Barrel',
    'MarzGuns.STEVENS_555_Barrel_Open': 'Model 555 Barrel',
    'MarzGuns.STEVENS_555_Barrel_Sawnoff_Close': 'Model 555 Barrel Sawnoff',
    'MarzGuns.STEVENS_555_Barrel_Sawnoff_Open': 'Model 555 Barrel Sawnoff',
    'MarzGuns.REMINGTON_870': 'Model 870 Shotgun',
    'MarzGuns.DOUBLE_DEUCE': '2-Bore Rifle',
    'MarzGuns.M1903': 'M1903 Bolt Rifle',
    'MarzGuns.REMINGTON_700': 'Model 700 Bolt Rifle',
    'MarzGuns.CAMP_CARBINE': 'Camp Carbine',
}
# game units per real mm of GoM's MP5 family since its November 2026 update: its MP5, MP5A2, MP5SD and MP5K meshes
# measured in Blender at 0.779 of the size before (body length, width and height alike), which GoM drew at 0.72
GOM_MP5_K = 0.00072 * 0.779
# our 9mm muzzle parts and GoM's 9mm cans, built at 0.72, drawn on GoM's MP5 and MP5A2 through `<part>_MP5` models at
# its size (smg_suppressor(); Suppressors.lua names them)
MP5_PART_SCALE = round(GOM_MP5_K / 0.00072, 4)


def gom_name_overrides():
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names.update(GOM_NAMES)
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# GoM's MP5K in our module, models only guns saved by older versions still name: MP5K_1H (a one-hand swap until
# 2026-10-28) and MP5K_2H (a both-hands swap for our own hold, until 2026-10-29). SavedModels.lua copies the live
# MarzGuns.MP5K mesh, texture and points over both at game start, so their blocks only have to load: GoM's MP5K mesh
# and texture, read from GoM.
def one_hand():
    m = gom_data.model('MP5K')
    blocks = [f"""    model {name} {{
        mesh     = {m['mesh']},
        texture  = {m['texture']},
        cullFace = None,
    }}
""" for name in ('MP5K_1H', 'MP5K_2H')]
    write('scripts/GunsOfTien/models_onehand.txt', "module GunsOfTien {\n\n" + '\n'.join(blocks) + "}\n")


# ==================================================================================================
# 5.7x28mm SS190 and the P90's magazine (moved from Post-93 on 2026-11-03 for the P90 with its ring sight, user: the
# main mod, keeping the released IDs; SB193 and SS197SR stay in Post-93, and so do the SP90 and its mount device, user:
# "move mounting device and suppressor to post 93", the SP90 being later than July 1993)
# ==================================================================================================

M93 = 'GunsOfTienPost93'
# the moved round's items, under Post-93's module so saves keep them (the script module need not be the mod's)
Q57 = {k: f"{M93}.57x28_{v}" for k, v in (('round', 'Bullet'), ('box', 'Box'), ('carton', 'Carton'),
                                          ('crate', 'Crate'))}
# GoM's packing bonus as Post-93's gen_post93_ammo.py works it out for 5.7x28mm (6.0 g a round, 50 a box)
W57 = dict(round='0.0042', box='0.189', carton='1.814', crate='5.805')
# the guns the P90's magazine fits
P90_FAMILY = f"GunsOfTien.P90;{M93}.P90TR;{M93}.PS90;{M93}.AR57;{M93}.AR57ULTC;{M93}.P50"   # and the AR-57s (2026-12-20)
# the .22 LR's items (ammo_22lr())
Q22 = {k: f"{MODULE}.22LR_{v}" for k, v in (('round', 'Bullet'), ('box', 'Box'), ('carton', 'Carton'),
                                            ('crate', 'Crate'))}
# the .22 LR's special loads (user, 2026-11-13): item suffix, art suffix, English label, ammo id (registries.lua)
LOADS_22LR = [('Subsonic', 'SS', 'Subsonic', 'bullet_22lr_subsonic'),
              ('HollowPoint', 'HP', 'Hollow Point', 'bullet_22lr_hollow_point'),
              ('HyperVelocity', 'HV', 'Hyper Velocity', 'bullet_22lr_hyper_velocity')]
Q22_LOADS = [{k: f"{q}_{var}" for k, q in Q22.items()} for var, _, _, _ in LOADS_22LR]
# 7.62x25mm Tokarev and 9x18mm Makarov (user, 2026-11-25; ammo_762x25_9x18()): the plain round, then the loads
Q762x25 = {k: f"{MODULE}.762x25_{v}" for k, v in (('round', 'Bullet'), ('box', 'Box'), ('carton', 'Carton'),
                                                  ('crate', 'Crate'))}
Q9x18 = {k: f"{MODULE}.9x18_{v}" for k, v in (('round', 'Bullet'), ('box', 'Box'), ('carton', 'Carton'),
                                              ('crate', 'Crate'))}
# item suffix, art suffix, English label, ammo id (registries.lua): Soviet Pst steel core (57-N-134s), China's heavy
# pointed subsonic for the suppressed Type 64; no pre-1993 special load of the 9x18 could be dated (PMM 1994, the
# rest later): Post-93 material
LOADS_762x25 = [('SteelCore', 'SC', 'Steel Core', 'bullet_762x25_steel_core'),
                ('Subsonic', 'SS', 'Subsonic', 'bullet_762x25_subsonic')]
Q762x25_LOADS = [{k: f"{q}_{var}" for k, q in Q762x25.items()} for var, _, _, _ in LOADS_762x25]
# 50-round boxes outside ROUNDS that share this mod's open / pack recipes (recipes()): 5.7x28mm SS190, .22 LR,
# 7.62x25mm, 9x18mm
EXTRA_50 = [Q57, Q22] + Q22_LOADS + [Q762x25] + Q762x25_LOADS + [Q9x18]
# the magazine in the off hand of the PS90's FAMAS reload (Post-93 build_ps90.py magazine_prop2: GoM's STANAG 30
# point after the magazine is stood on its feed end); the P90 and the TR reload with GoM's MP5K one, which shows none
P90_MAG_PROP2 = {'offset': [0.0200, 0.0538, -0.0146], 'rotate': [85.4927, 66.5693, -90.4154]}


def ammo_57x28():
    """items_57x28.txt / models_57x28.txt (module GunsOfTienPost93) and their names: the main mod's open / pack
    recipes and tags; the meshes and textures keep their Post-93 names and paths (moved with them). The SP90 and its
    mount device are Post-93's: the P90's lines name them, and they fit it when Post-93 is on."""
    art_round, art_box = f"{M93}_57x28_Round_SS190", f"{M93}_57x28_Box_SS190"
    items = [f"""module {M93} {{
    imports {{ Base }}

    item 57x28_Bullet {{
        DisplayCategory  = Ammo,
        ItemType         = base:normal,
        Weight           = {W57['round']},
        Icon             = {art_round},
        count            = 5,
        MetalValue       = 1.0,
        WorldStaticModel = {M93}.{art_round},
        Tags             = base:ammo,
        AmmoType         = gunsoftienpost93:bullet_57x28,
    }}

    item 57x28_Box {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {W57['box']},
        Icon               = {art_box},
        MetalValue         = 30.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        StaticModel        = {M93}.{art_box},
        WorldStaticModel   = {M93}.{art_box},
        DoubleClickRecipe  = GunsOfTien_OpenBoxOf50Bullets,
        Tags               = base:hasmetal;base:ignorezombiedensity;base:ammo;gunsoftien:ammobox50;gunsoftien:ammobox,
    }}

    item 57x28_Carton {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {W57['carton']},
        Icon               = Parcel_Medium_Ammo,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = Parcel_Ammo_Medium,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocarton,
        DoubleClickRecipe  = GunsOfTien_OpenCartonOfBoxesOfAmmo,
    }}

    item 57x28_Crate {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {W57['crate']},
        Icon               = Ammo_Crate,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = MarzGuns.Ammo_Crate,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocrate,
        DoubleClickRecipe  = GunsOfTien_OpenCrateOfBoxesOfAmmo,
    }}

    item 57x28Magazine50_P90 {{
        AmmoType         = gunsoftienpost93:bullet_57x28,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = {M93}_57x28Magazine50_P90,
        ItemType         = base:weaponpart,
        MaxAmmo          = 50,
        MountOn          = {P90_FAMILY},
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = 0.25,
        WeightModifier   = 0.25,
        StaticModel      = {M93}.57x28Magazine50_P90,
        WorldStaticModel = {M93}.57x28Magazine50_P90,
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""]
    items.append("}\n")
    write('scripts/GunsOfTien/items_57x28.txt', ''.join(items))
    o, r = P90_MAG_PROP2['offset'], P90_MAG_PROP2['rotate']
    models = [f"""module {M93} {{

    model {art_round} {{
        mesh    = Worlditems/Ammunition/Rounds|57x28_Round,
        texture = worlditems/{M93}/Rounds/{art_round},
        scale   = 0.015,
    }}

    model {art_box} {{
        mesh    = WorldItems/HandGunAmmoBox,
        texture = worlditems/{M93}/Boxes/{art_box},
        scale   = 0.4,
    }}

    model 57x28Magazine50_P90 {{
        mesh     = weapons/magazines/{M93}_P90_magazines|57x28Magazine50_P90,
        texture  = weapons/{M93}/57x28Magazine50_P90,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
"""]
    models.append("}\n")
    write('scripts/GunsOfTien/models_57x28.txt', ''.join(models))
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names.update({
        Q57['round']: '5.7x28mm SS190 Round',
        Q57['box']: '5.7x28mm SS190 Box',
        Q57['carton']: 'Carton of 5.7x28mm SS190 Boxes',
        Q57['crate']: 'Crate of 5.7x28mm SS190 Boxes',
        f'{M93}.57x28Magazine50_P90': 'P90 50Rds 5.7x28mm Magazine',
    })
    for moved in ('P90_Suppressor', 'P90_Muzzle_Mount_Device'):      # Post-93's (back there 2026-11-03)
        names.pop(f'{M93}.{moved}', None)
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


def nato762_mount():
    """The 7.62x51mm mount device, moved from Post-93 on 2026-12-06 (players: the M14 / G3 showed muzzle device slots
    but nothing installed without Post-93, the only mod that had the mount). Kept under module GunsOfTienPost93 and its
    name so saved guns and loose mounts keep loading, as the 5.7x28mm items. MountOn lists Post-93's guns (strings
    without it); the main mod's and GoM's 7.62x51mm guns are added by MuzzleFamilies.lua (NATO762). Its mesh sits in
    Post-93's GunsOfTienPost93_SCAR_parts.fbx (build_scar.py), so that file, the texture and the icon are copied here
    at the same paths: with both mods on, Post-93's identical copy overrides."""
    import shutil
    part = 'SCARH_Muzzle_Mount_Device'
    items = f"""module {M93} {{
    imports {{ Base }}

    item {part} {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = {M93}_{part},
        Weight           = 0.5,
        WeightModifier   = 0.5,
        MountOn          = {M93}.SCARH;{M93}.MDR308;{M93}.MK11;{M93}.HK417;{M93}.HK417S;{M93}.MK14,
        PartType         = CanonMount,
        WorldStaticModel = {M93}.{part},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
}}
"""
    write('scripts/GunsOfTien/items_762x51_mount.txt', items)
    write('scripts/GunsOfTien/models_762x51_mount.txt', f"""module {M93} {{

    model {part} {{
        mesh     = weapons/parts/{M93}_SCAR_parts|{part},
        texture  = weapons/{M93}/{part},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
}}
""")
    post93 = os.path.join(ROOT, '..', '..', '..', 'GoMExtensionGunsOfTienPost93', '42', 'media')
    for rel in (f'models_X/weapons/parts/{M93}_SCAR_parts.fbx', f'textures/weapons/{M93}/{part}.png',
                f'textures/item_{M93}_{part}.png'):
        os.makedirs(os.path.dirname(os.path.join(ROOT, rel)), exist_ok=True)
        shutil.copyfile(os.path.join(post93, rel), os.path.join(ROOT, rel))
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{M93}.{part}'] = '7.62x51mm Family Muzzle Mounting Device'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# ==================================================================================================
# .22 LR (user, 2026-11-13: the round first, for the HK416 .22 LR Pistol and later .22 guns). Neither vanilla, Gunworks
# nor GoM has one (GoM ships only the 22_Round / 22_Casing meshes), so it is a calibre of its own in the main mod:
# the round existed long before 1993 and later .22 guns (Walther PPK/S .22, Ruger SP101 .22, S&W J-frames) are
# pre-1993. The plain round is the common 40 gr lead round nose; special loads (LOADS_22LR, user 2026-11-13):
# subsonic, hollow point, hyper velocity. Boxes of 50 as sold, then GoM's carton (12 boxes) and crate (4 cartons). Weight on GoM's scale (~0.0007 per real gram of the cartridge, CLAUDE.md "How a round works"):
# a loaded round weighs about 3.3 g (bullet 2.59 g = 40 gr; brass rimfire case, priming and powder about 0.7 g).
# Art: scripts/make_22lr_art.py.
# ==================================================================================================

ROUND_22LR_GRAMS = 3.3


def packed_weights(round_w, per_box):
    """GoM's packing bonus (Post-93's gen_post93_ammo.py packed_weights): box 0.9 of its rounds, carton 0.8 of 12
    boxes, crate 0.8 of 4 cartons, each rounded to 3 decimals from the rounded step before."""
    box = round(round_w * per_box * 0.9, 3)
    carton = round(box * 12 * 0.8, 3)
    crate = round(carton * 4 * 0.8, 3)
    return dict(round=f"{round_w:g}", box=f"{box:g}", carton=f"{carton:g}", crate=f"{crate:g}")


W22 = packed_weights(round(ROUND_22LR_GRAMS * 0.0007, 4), 50)       # 0.0023 / 0.103 / 0.989 / 3.165


def ammo_22lr():
    """items_22lr.txt / models_22lr.txt and their names, the plain round and its special loads (LOADS_22LR); the open
    / pack recipes are recipes()'s (50 a box, EXTRA_50). Every load weighs the plain round's, as GoM's 5.56 loads
    and our 9x19 ones all weigh their plain round's."""
    def items_of(sfx, art_round, art_box, ammo_id):
        return f"""
    item 22LR_Bullet{sfx} {{
        DisplayCategory  = Ammo,
        ItemType         = base:normal,
        Weight           = {W22['round']},
        Icon             = {art_round},
        count            = 5,
        MetalValue       = 1.0,
        WorldStaticModel = {MODULE}.{art_round},
        Tags             = base:ammo,
        AmmoType         = gunsoftien:{ammo_id},
    }}

    item 22LR_Box{sfx} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {W22['box']},
        Icon               = {art_box},
        MetalValue         = 30.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        StaticModel        = {MODULE}.{art_box},
        WorldStaticModel   = {MODULE}.{art_box},
        DoubleClickRecipe  = GunsOfTien_OpenBoxOf50Bullets,
        Tags               = base:hasmetal;base:ignorezombiedensity;base:ammo;gunsoftien:ammobox50;gunsoftien:ammobox,
    }}

    item 22LR_Carton{sfx} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {W22['carton']},
        Icon               = Parcel_Medium_Ammo,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = Parcel_Ammo_Medium,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocarton,
        DoubleClickRecipe  = GunsOfTien_OpenCartonOfBoxesOfAmmo,
    }}

    item 22LR_Crate{sfx} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {W22['crate']},
        Icon               = Ammo_Crate,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = MarzGuns.Ammo_Crate,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocrate,
        DoubleClickRecipe  = GunsOfTien_OpenCrateOfBoxesOfAmmo,
    }}
"""

    def models_of(art_round, art_box):
        return f"""
    model {art_round} {{
        mesh    = Worlditems/Ammunition/Rounds|22_Round,
        texture = worlditems/GunsOfTien/Rounds/{art_round},
        scale   = 0.015,
    }}

    model {art_box} {{
        mesh    = WorldItems/HandGunAmmoBox,
        texture = worlditems/GunsOfTien/Boxes/{art_box},
        scale   = 0.4,
    }}
"""

    # (item suffix, art suffix, English label, ammo id): the plain round first
    loads = [('', '', None, 'bullet_22lr')] + [(f"_{var}", f"_{art}", label, ammo_id)
                                               for var, art, label, ammo_id in LOADS_22LR]
    items = [f"module {MODULE} {{\n    imports {{ Base }}\n"]
    models = [f"module {MODULE} {{\n"]
    for sfx, art, _, ammo_id in loads:
        art_round, art_box = f"{MODULE}_22LR_Round{art}", f"{MODULE}_22LR_Box{art}"
        items.append(items_of(sfx, art_round, art_box, ammo_id))
        models.append(models_of(art_round, art_box))
    items.append("}\n")
    models.append("}\n")
    write('scripts/GunsOfTien/items_22lr.txt', ''.join(items))
    write('scripts/GunsOfTien/models_22lr.txt', ''.join(models))
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for q, (_, _, label, _) in zip([Q22] + Q22_LOADS, loads):
        cal = f".22 LR {label}" if label else ".22 LR"
        names.update({
            q['round']: f'{cal} Round',
            q['box']: f'{cal} Box',
            q['carton']: f'Carton of {cal} Boxes',
            q['crate']: f'Crate of {cal} Boxes',
        })
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# ==================================================================================================
# 7.62x25mm Tokarev and 9x18mm Makarov (user, 2026-11-25: "implement the Tokarev and Makarov ammunition. Be sure to
# design the ammo boxes and bullets properly"), ahead of their guns (TODO.md: the TT-30 / PPSh-41 release, the Bizons,
# Kedr, Klin, Skorpion vz. 82, CZ-83). Both rounds are Soviet service rounds older than 1993 (1930, 1951), so the main
# mod. Neither vanilla, Gunworks nor GoM has them; Ammo Maker has 762x25Tok and 9x18Mak. Boxes of 50, GoM's carton and
# crate, the main mod's open / pack recipes (EXTRA_50). World models on GoM's round meshes: the Tokarev on 57x28_Round
# (the nearest bottlenecked round) drawn 0.86 for its 34.9 mm against the 5.7's 40.5, the Makarov on 9x19_Round at
# 0.9 (25 mm against 29.7, the bore about the same). Weights on GoM's scale (~0.0007 a gram): a Tokarev cartridge
# weighs about 10.6 g (5.5 g bullet), a Makarov about 10 g (6.1 g bullet). Art: scripts/make_762x25_9x18_art.py.
# ==================================================================================================

W762x25 = packed_weights(round(10.6 * 0.0007, 4), 50)
W9x18 = packed_weights(round(10.0 * 0.0007, 4), 50)


def ammo_762x25_9x18():
    """items / models of both calibres and their names; every load weighs its plain round's (GoM's way)."""
    def items_of(prefix, sfx, art_round, art_box, ammo_id, w):
        return f"""
    item {prefix}_Bullet{sfx} {{
        DisplayCategory  = Ammo,
        ItemType         = base:normal,
        Weight           = {w['round']},
        Icon             = {art_round},
        count            = 5,
        MetalValue       = 1.0,
        WorldStaticModel = {MODULE}.{art_round},
        Tags             = base:ammo,
        AmmoType         = gunsoftien:{ammo_id},
    }}

    item {prefix}_Box{sfx} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {w['box']},
        Icon               = {art_box},
        MetalValue         = 30.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        StaticModel        = {MODULE}.{art_box},
        WorldStaticModel   = {MODULE}.{art_box},
        DoubleClickRecipe  = GunsOfTien_OpenBoxOf50Bullets,
        Tags               = base:hasmetal;base:ignorezombiedensity;base:ammo;gunsoftien:ammobox50;gunsoftien:ammobox,
    }}

    item {prefix}_Carton{sfx} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {w['carton']},
        Icon               = Parcel_Medium_Ammo,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = Parcel_Ammo_Medium,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocarton,
        DoubleClickRecipe  = GunsOfTien_OpenCartonOfBoxesOfAmmo,
    }}

    item {prefix}_Crate{sfx} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {w['crate']},
        Icon               = Ammo_Crate,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = MarzGuns.Ammo_Crate,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftien:ammocrate,
        DoubleClickRecipe  = GunsOfTien_OpenCrateOfBoxesOfAmmo,
    }}
"""

    def models_of(art_round, art_box, mesh, scale):
        return f"""
    model {art_round} {{
        mesh    = Worlditems/Ammunition/Rounds|{mesh},
        texture = worlditems/GunsOfTien/Rounds/{art_round},
        scale   = {scale},
    }}

    model {art_box} {{
        mesh    = WorldItems/HandGunAmmoBox,
        texture = worlditems/GunsOfTien/Boxes/{art_box},
        scale   = 0.4,
    }}
"""

    items = [f"module {MODULE} {{\n    imports {{ Base }}\n"]
    models = [f"module {MODULE} {{\n"]
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    for prefix, calname, mesh, scale, w, qs, loads in (
            ('762x25', '7.62x25mm Tokarev', '57x28_Round', 0.0129, W762x25, [Q762x25] + Q762x25_LOADS,
             [('', '', None, 'bullet_762x25')] + [(f"_{v}", f"_{a}", l, i) for v, a, l, i in LOADS_762x25]),
            ('9x18', '9x18mm Makarov', '9x19_Round', 0.0135, W9x18, [Q9x18], [('', '', None, 'bullet_9x18')])):
        for q, (sfx, art, label, ammo_id) in zip(qs, loads):
            art_round, art_box = f"{MODULE}_{prefix}_Round{art}", f"{MODULE}_{prefix}_Box{art}"
            items.append(items_of(prefix, sfx, art_round, art_box, ammo_id, w))
            models.append(models_of(art_round, art_box, mesh, scale))
            cal = f"{calname} {label}" if label else calname
            names.update({q['round']: f'{cal} Round', q['box']: f'{cal} Box', q['carton']: f'Carton of {cal} Boxes',
                          q['crate']: f'Crate of {cal} Boxes'})
        # the calibre's spent casing (items_casings.txt, hand-written)
        names[f'{MODULE}.{prefix}_Casing'] = f'{calname} Casing'
    items.append("}\n")
    models.append("}\n")
    write('scripts/GunsOfTien/items_762x25_9x18.txt', ''.join(items))
    write('scripts/GunsOfTien/models_762x25_9x18.txt', ''.join(models))
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# ==================================================================================================
# FN P90 with its ring sight (1990), user 2026-11-03 (scripts/build_p90std.py; shared/GunsOfTien/P90.lua)
# ==================================================================================================

P90_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p90std_points.json')
# GoM's optional side rails only: no top rail (user, 2026-11-03: "there should be no optional top rail for p90"), so
# no optics; the ring sight is its sight
P90_RAILS = {s: f"{MODULE}.P90_RAIL_{s.upper()}" for s in ('Left', 'Right')}


def p90():
    """models_p90.txt, items_p90.txt, fixing_p90.txt and its name. The P90 TR's item (Post-93's gen_post93_guns.py,
    the same gun mechanically: 900 rpm, 50-round magazine on top, held like a pistol, SS190 piercing 2) with the ring
    sight's upper, GoM's optional side rails drawn as ours (P90_RAIL_LEFT / _RIGHT, no top rail), the P90 family's
    magazine, mount device and SP90."""
    pts = json.load(open(P90_POINTS))
    out = [f"module {MODULE} {{\n", f"""
    model P90 {{
        mesh     = weapons/firearms/GunsOfTien_P90|P90_BODY,
        texture  = weapons/GunsOfTien/P90,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'rail_left', 'rail_right', 'laser_right',
                 'light_left', 'canon', 'bolt_fired', 'handle_back', 'rifle_back', 'rifle_back_bag'):
        o = pts[name]['offset']
        r = pts[name].get('rotate')
        line = f"        attachment {name} {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f},"
        if r is not None:
            line += f" rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f},"
        out.append(line + " }\n")
    out.append("    }\n")
    for node in ('BOLT', 'HANDLE', 'RAIL_LEFT', 'RAIL_RIGHT'):
        out.append(f"""
    model P90_{node} {{
        mesh     = weapons/firearms/GunsOfTien_P90|P90_{node},
        texture  = weapons/GunsOfTien/P90,
        cullFace = None,
    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTien/models_p90.txt', ''.join(out))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.P90_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.P90_BOLT bolt_fired bolt_fired,",
             f"{w}{MODULE}.ChargingHandle_Forward {MODULE}.P90_HANDLE handle handle,",
             f"{w}{MODULE}.ChargingHandle_Back {MODULE}.P90_HANDLE handle_back handle_back,",
             f"{w}{M93}.57x28Magazine50_P90 {M93}.57x28Magazine50_P90 magazine magazine,",
             f"{w}{M93}.P90_Muzzle_Mount_Device {M93}.P90_Muzzle_Mount_Device canon canon,",
             f"{w}{M93}.P90_Suppressor {M93}.P90_Suppressor canon canon,"]
    parts += rail_parts(P90_RAILS, lights=True, lasers=True)
    item = f"""module {MODULE} {{
    imports {{ Base }}

    item P90 {{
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
        MinSightRange                = {SIGHT['P90'][0]},
        MaxSightRange                = {SIGHT['P90'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        ConditionLowerChanceOneIn    = 220,
        StopPower                    = 2.0,
        Weight                       = 2.0,
        MetalValue                   = 25.0,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        WeaponReloadType             = handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Handgun,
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
        MuzzleFlashModelKey          = muzzle_flash_handgun,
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
        AmmoType                     = gunsoftienpost93:bullet_57x28,
        AmmoBox                      = {M93}.57x28_Box,
        MagazineType                 = {M93}.57x28Magazine50_P90,
        MaxAmmo                      = 50,
        Reloadtime                   = 28,
        Icon                         = GunsOfTien_P90,
        WeaponSprite                 = {MODULE}.P90,
        SoundGain                    = 1.7,
        SoundRadius                  = 118,
        SoundVolume                  = 34,
{chr(10).join(parts)}
    }}
}}
"""
    write('scripts/GunsOfTien/items_p90.txt', item)
    write('scripts/GunsOfTien/fixing_p90.txt', f"""module Base {{
    fixing Fix P90 {{
        Require = {MODULE}.P90,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path))
    names[f'{MODULE}.P90'] = 'P90 Submachine Gun'        # the 1990 gun; Post-93's is the P90 TR (user, 2026-11-03)
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')

# Every gun Guns of Marz fits a bayonet to (Registries/Bayonets.lua RegisterMountableWeapon, plus the SKS's folding
# one, RegisterIntegratedBayonet): each gets a melee item it turns into while its bayonet is fixed
# (shared/GunsOfTien/FixedBayonet.lua).
FIXED_BAYONET_GUNS = ['M16A1', 'M16A2', 'M16A3', 'AR15', 'FAMAS', 'M14', 'XM177', 'M4A1', 'M1_GARAND', 'G3', 'MOSIN',
                      'M1903', 'MOSSBERG_590', 'BENELLI_M4', 'TRENCHGUN', 'REMINGTON_870', 'SKS']

# Gunworks' bayonet stab weapon, Guns of Marz's MarzGuns.Attack_Bayonet (weapons/melee.txt): its combat stats, kept
# as they were (user, 2026-11-19). Not copied: its Sharpness and HeadCondition (a fixed bayonet wears its own
# condition, the knife's), its spear tags (fishing, glue and tape repairs) and OnBreak (spear parts).
FIXED_BAYONET_STATS = """\
        DisplayCategory           = Weapon,
        ItemType                  = base:weapon,
        Categories                = base:improvised;base:spear,
        SubCategory               = Spear,
        TwoHandWeapon             = true,
        RequiresEquippedBothHands = true,
        BreakSound                = SpearHuntingKnifeBreak,
        CritDmgMultiplier         = 5.0,
        CriticalChance            = 20.0,
        DamageCategory            = Slash,
        DamageMakeHole            = true,
        DoorDamage                = 7,
        DoorHitSound              = SpearHuntingKnifeHit,
        HitFloorSound             = SpearHuntingKnifeHit,
        HitSound                  = SpearHuntingKnifeHit,
        IdleAnim                  = Idle_Weapon2,
        ImpactSound               = SpearHuntingKnifeHit,
        KnockBackOnNoDeath        = false,
        KnockdownMod              = 0.0,
        MaxDamage                 = 1.7,
        MaxHitcount               = 2,
        MaxRange                  = 1.48,
        MinAngle                  = 0.8,
        MinDamage                 = 1.2,
        MinRange                  = 0.98,
        MinimumSwingtime          = 2.0,
        PushBackMod               = 0.3,
        RunAnim                   = Run_Weapon2,
        SoundMap                  = SpearStab SpearHuntingKnifeStab,
        SplatBloodOnNoDeath       = false,
        SplatNumber               = 1,
        SwingAmountBeforeImpact   = 0.02,
        SwingAnim                 = Spear,
        SwingSound                = SpearHuntingKnifeSwing,
        Swingtime                 = 2.0,
        TreeDamage                = 0,
        OnBreak                   = GunsOfTien_FixedBayonet.OnBreak,
"""


def fixed_bayonets():
    """A gun with its bayonet fixed is swapped for one of these, the way Gunworks swaps a rifle for its underbarrel
    launcher (shared/GunsOfTien/FixedBayonet.lua). Each carries its gun's weight, icon, model, attachment type and
    ModelWeaponPart lines, read from Guns of Marz's scripts here and copied again from the live gun scripts at
    OnLoadedMapZones (so a Guns of Marz update needs no new build). Condition: the gun's own maximum for the SKS (its
    bayonet is part of the gun), else 10, every Guns of Marz bayonet knife's; the chance to lose a point is set per
    item from the knife (or the SKS). FixedBayonet is the fallback for a gun another mod registers later."""
    import check_refs
    gom = [r for r in check_refs.OTHERS if '3722134990' in r.replace(os.sep, '/')]
    if not gom:
        raise SystemExit('Guns of Marz not found')
    guns = {}
    for root in gom:
        for kind, name, kv, _ in check_refs.parse_scripts(root):
            if kind == 'item':
                guns[name] = kv
    # every item a ModelWeaponPart line may name: Guns of Marz's own M16A3 lists a MarzGuns.M203 no mod defines
    known = {name.lower() for root in check_refs.ROOTS for kind, name, _, _ in check_refs.parse_scripts(root)
             if kind == 'item'}
    gom_names = {}
    for root in gom:
        p = os.path.join(root, 'lua/shared/Translate/EN/ItemName.json')
        if os.path.isfile(p):
            gom_names.update(json.load(open(p, encoding='utf-8')))
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path, encoding='utf-8'))
    out = [f"module {MODULE} {{\n"]

    def block(item, weight, icon, sprite, attachment, condition, parts):
        lines = [f"\n    item {item} {{\n", f"        Weight                    = {weight},\n",
                 f"        Icon                      = {icon},\n", f"        WeaponSprite              = {sprite},\n",
                 f"        AttachmentType            = {attachment},\n",
                 f"        ConditionMax              = {condition},\n",
                 "        ConditionLowerChanceOneIn = 75,\n", FIXED_BAYONET_STATS]
        lines += [f"        ModelWeaponPart           = {p},\n" for p in parts]
        lines.append("    }\n")
        return ''.join(lines)

    for gun in FIXED_BAYONET_GUNS:
        kv = guns[f'MarzGuns.{gun}']
        first = lambda k: kv[k][-1]
        condition = first('conditionmax') if gun == 'SKS' else '10'
        parts = [p for p in kv.get('modelweaponpart', []) if p.split()[0].lower() in known]
        out.append(block(f'FixedBayonet_{gun}', first('weight'), first('icon'), first('weaponsprite'),
                         first('attachmenttype'), condition, parts))
        gun_name = names.get(f'MarzGuns.{gun}') or gom_names[f'MarzGuns.{gun}']
        names[f'{MODULE}.FixedBayonet_{gun}'] = f'{gun_name} (Bayonet Fixed)'
    kv = guns['MarzGuns.M16A1']
    out.append(block('FixedBayonet', kv['weight'][-1], kv['icon'][-1], kv['weaponsprite'][-1],
                     kv['attachmenttype'][-1], '10', []))
    names[f'{MODULE}.FixedBayonet'] = 'Rifle (Bayonet Fixed)'
    out.append("}\n")
    write('scripts/GunsOfTien/items_fixedbayonet.txt', ''.join(out))
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# A drum for GoM's Mini-14 (2026-12-02, the drum audit; meshes: scripts/build_mini14_drums.py, registries:
# shared/GunsOfTien/Mini14.lua): Beta's 100-round C-Mag (Beta's list includes the Mini-14; the C-Mag dates from
# 1987). Drawn at the gun's `magazine` point with GoM's 30's floor pose
# and hand point (its longer magazines share the short one's). Weight GoM's: its C-Mag 0.55.
MINI14_PROP2 = {'offset': [0.0259, 0.0852, -0.0075], 'rotate': [-87.6135, 14.7051, -90.4939]}   # GoM's 30's


def mini14_drum():
    name, mag = '223Magazine100_Mini14', MODULE
    o, r = MINI14_PROP2['offset'], MINI14_PROP2['rotate']
    write('scripts/GunsOfTien/models_mini14.txt', f"""module {mag} {{
    model {name} {{
        mesh     = weapons/magazines/GunsOfTien_MINI14_drum|{name},
        texture  = weapons/GunsOfTien/{name},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
}}
""")
    write('scripts/GunsOfTien/items_mini14.txt', f"""module {mag} {{
    item {name} {{
        AmmoType         = swmg:bullet_556x45,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{name},
        ItemType         = base:weaponpart,
        MaxAmmo          = 100,
        MountOn          = MarzGuns.MINI_14;GunsOfTien.AC556,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = 0.55,
        WeightModifier   = 0.55,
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
    names[f'{mag}.{name}'] = 'Mini-14 BETA CMAG 100Rds 5.56x45mm Magazine'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Colt 9mm SMG, Model 635 (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635"; meshes and points:
# scripts/build_colt635.py on GoM's XM177, icons: scripts/make_2026_12_guns_art.py, registries:
# shared/GunsOfTien/Colt635.lua). GoM's XM177 item copied from GoM's own script at every run (its bolt, AR15 charging
# handle, sliding stock, rails, optics, foregrips, lights and lasers, sounds), with the 635's body, 9x19mm, the main mod's
# Uzi magazines (Colt's 9mm magazines are modified Uzi magazines: the "9x19mm Uzi" profile, Beta's 9mm C-Mag included),
# no bayonet (the 635's front sight base has no lug), the 9x19mm muzzle parts (muzzle_devices.py NINE_GUNS).
# Stats: GoM's MP5 (8.9": 1.0-1.6, crit 20, hit 50, aim 40, recoil 15, range 30) with a 10.5" barrel and the AR's
# straight-line stock and sights: hit 52, aim 36, recoil 12, range 32; 2.6 kg x GoM's SMG ratio (~0.8) = 2.1; Auto /
# Single at 900 rpm (Colt); sound from sound_model.py's 9mm from 10.5" as the Uzi's (89 / 25), GoM's MP5 shot (M9Shoot)
# and its M16 handling sounds.
COLT635_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'colt635_points.json')


def colt635():
    import re
    pts = json.load(open(COLT635_POINTS))
    rel = 'scripts/MarzWeapons/items/weapons/assault_rifles.txt'
    path = next(os.path.join(r, rel) for r in gom_data.GOM if os.path.isfile(os.path.join(r, rel)))
    gom = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    a = gom.index('    item XM177 {')
    b = gom.index('\n    }\n', a) + 7
    item = gom[a:b]
    rep = {
        'MinDamage': '1.0', 'MaxDamage': '1.6', 'CriticalChance': '20.0', 'CritDmgMultiplier': '4.0',
        'HitChance': '52', 'Aimingtime': '36', 'RecoilDelay': '12', 'MaxRange': '32.0',
        'MinSightRange': str(SIGHT['COLT635'][0]), 'MaxSightRange': str(SIGHT['COLT635'][1]),
        'StopPower': '2.0', 'Weight': '2.1', 'AmmoType': 'swmg:bullet_9x19', 'AmmoBox': 'MarzGuns.9x19_Box',
        'MagazineType': f'{MODULE}.9x19Magazine32_UZI', 'MaxAmmo': '32', 'Icon': f'{MODULE}_COLT635',
        'WeaponSprite': f'{MODULE}.COLT635', 'SwingSound': 'M9Shoot', 'SoundRadius': '89', 'SoundVolume': '25',
        'SoundGain': '2.0',
    }
    for k, v in rep.items():
        item, n = re.subn(r'(\n        %s\s*=\s*)[^,\n]+,' % re.escape(k), r'\g<1>%s,' % v, item)
        assert n == 1, k
    item = item.replace('    item XM177 {', '    item COLT635 {')
    keep = []
    for line in item.split('\n'):
        if 'ModelWeaponPart' in line and ('Magazine' in line or 'Bayonet' in line or 'BAYONET' in line):
            continue
        keep.append(line)
    item = '\n'.join(keep)
    w = "        ModelWeaponPart             = "
    mags = [f"{w}{MODULE}.{uzi_mag(r)} {MODULE}.{uzi_mag(r)} magazine magazine," for r, _ in UZI_MAGS]
    item = item.replace('        KnockBackOnNoDeath', '\n'.join(mags) + '\n        KnockBackOnNoDeath')
    write('scripts/GunsOfTien/items_colt635.txt', f"module {MODULE} {{\n\n{item}}}\n")
    att = ''.join(m249_attachment(name, pt) for name, pt in pts.items() if not name.startswith('_'))
    write('scripts/GunsOfTien/models_colt635.txt', f"""module {MODULE} {{

    model COLT635 {{
        mesh     = weapons/firearms/GunsOfTien_COLT635|COLT635_BODY,
        texture  = weapons/firearms/assault_rifles/XM177,
        cullFace = None,
{att}    }}
}}
""")
    # GoM repairs its SMGs with Aiming=3
    write('scripts/GunsOfTien/fixing_colt635.txt', f"""module Base {{
    fixing Fix COLT635 {{
        Require = {MODULE}.COLT635,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.COLT635'] = 'Model 635 Submachine Gun'      # no maker names: GoM's "Model 870 Shotgun"
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Ruger AC-556 (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635"; meshes and points:
# scripts/build_ac556.py on GoM's Mini-14, icons: scripts/make_2026_12_guns_art.py, registries:
# shared/GunsOfTien/AC556.lua). Ruger's select-fire Mini-14 for police and government buyers (1979): GoM's MINI_14 item
# copied from GoM's own script at every run (its bolt, magazines, top rail and optics, AR mount and cans, sounds), with
# the AC-556's body, select fire, the main mod's Beta C-Mag for the Mini-14 (Post-93's ProMag 65 adds its own line).
# Stats: GoM's Mini-14 (18.5": 1.1-1.7, crit 25, hit 40, aim 45, recoil 15, range 50) unchanged but for the fire control:
# Auto / Burst / Single as the real selector (Gunworks' RealBurst, three rounds; GoM's M4A1 has the same
# Auto/Burst/Single line), a heavier action (3.0 kg: 2.9 against GoM's 2.8).
AC556_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ac556_points.json')


def ac556():
    import re
    pts = json.load(open(AC556_POINTS))
    rel = 'scripts/MarzWeapons/items/weapons/semi_rifles.txt'
    path = next(os.path.join(r, rel) for r in gom_data.GOM if os.path.isfile(os.path.join(r, rel)))
    gom = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    a = gom.index('    item MINI_14 {')
    b = gom.index('\n    }\n', a) + 7
    item = gom[a:b]
    rep = {'Weight': '2.9', 'FireMode': 'Auto', 'FireModePossibilities': 'Auto/Burst/Single',
           'Icon': f'{MODULE}_AC556', 'WeaponSprite': f'{MODULE}.AC556',
           'MinSightRange': str(SIGHT['AC556'][0]), 'MaxSightRange': str(SIGHT['AC556'][1])}
    for k, v in rep.items():
        item, n = re.subn(r'(\n        %s\s*=\s*)[^,\n]+,' % re.escape(k), r'\g<1>%s,' % v, item)
        assert n == 1, k
    item = item.replace('    item MINI_14 {', '    item AC556 {')
    w = "        ModelWeaponPart             = "
    cmag = f"{w}{MODULE}.223Magazine100_Mini14 {MODULE}.223Magazine100_Mini14 magazine magazine,"
    # GoM's optional rails on the forend (user, 2026-12-02: the select-fire "upgraded" Mini-14), with the foregrips,
    # lights and lasers GoM draws on its XM177's rails, at the points build_ac556.py puts on the forend
    xm_rel = 'scripts/MarzWeapons/items/weapons/assault_rifles.txt'
    xm_path = next(os.path.join(r, xm_rel) for r in gom_data.GOM if os.path.isfile(os.path.join(r, xm_rel)))
    xm = open(xm_path, encoding='utf-8').read().replace('\r\n', '\n')
    xa = xm.index('    item XM177 {')
    xm = xm[xa:xm.index('\n    }\n', xa)]
    rails = [l for l in xm.split('\n') if 'ModelWeaponPart' in l and l.split()[-1].rstrip(',') in
             ('rail_down', 'rail_left', 'rail_right', 'foregrip', 'light_left', 'laser_right')]
    assert len(rails) >= 10, len(rails)
    cmag = cmag + '\n' + '\n'.join(rails)
    item = item.replace('        KnockBackOnNoDeath', cmag + '\n        KnockBackOnNoDeath', 1)
    write('scripts/GunsOfTien/items_ac556.txt', f"module {MODULE} {{\n\n{item}}}\n")
    att = ''.join(m249_attachment(name, pt) for name, pt in pts.items() if not name.startswith('_'))
    write('scripts/GunsOfTien/models_ac556.txt', f"""module {MODULE} {{

    model AC556 {{
        mesh     = weapons/firearms/GunsOfTien_AC556|AC556_BODY,
        texture  = weapons/firearms/semi_rifles/MINI_14,
        cullFace = None,
{att}    }}
}}
""")
    write('scripts/GunsOfTien/fixing_ac556.txt', f"""module Base {{
    fixing Fix AC556 {{
        Require = {MODULE}.AC556,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.AC556'] = 'AC-556 Rifle'                     # no maker names; GoM's "Mini-14 Rifle"
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# M3 / M3A1 submachine gun, the "grease gun" (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635";
# meshes and points: scripts/build_m3.py from a photo, icons: scripts/make_2026_12_guns_art.py, registries:
# shared/GunsOfTien/M3.lua). The US Army's .45 SMG of 1943, in National Guard and police armouries into the 1990s.
# Its magazine is the one the .45 MAC-10 was built round, so GoM's MAC-10 30 and 40 fit it (drawn at the M3's size
# as 45Magazine30_M3 / 45Magazine40_M3), beside its own 30 (the hand's magazine in GoM's Thompson reload: its
# Bip01_Prop2 from GoM's Thompson box). GoM's MAC-10 sliding wire stock parts (folded / deployed) for its wire stock.
# Stats between GoM's MAC-10 (5.75": 0.7-1.1) and Thompson (10.5": 1.0-1.6, hit 50, aim 40, recoil 15, range 30) for
# its 8" barrel: 0.9-1.4, crit 20, hit 50 (450 rpm holds on target), aim 38, recoil 14, range 28; 3.7 kg drawn as GoM's
# Thompson is (4.0 for 4.9 kg): 3.0. Sound from sound_model.py's formula (.45 from 8"): 70 / 20; GoM's Thompson's
# shot and handling sounds. Its own 30 fits GoM's MAC-10 too (its MountOn; M3.lua adds it to GoM's "45 MAC10" profile
# and GoM's MAC-10 a model line for {M3_MAG}_GoM, built in GoM's MAC-10 space by build_m3.py).
M3_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm3_points.json')
M3_MAG = '45Magazine30_M3'
M3_MODELS = {'MarzGuns.45Magazine30_MAC10': '45Magazine30_M3', 'MarzGuns.45Magazine40_MAC10': '45Magazine40_M3',
             f'{MODULE}.{M3_MAG}': '45Magazine30_M3'}


def m3():
    import re
    pts = json.load(open(M3_POINTS))
    tex = 'weapons/GunsOfTien'
    att = ''.join(m249_attachment(n, pts[n]) for n in ('muzzle', 'canon', 'magazine', 'stock', 'stock_folded', 'world'))
    prop2 = prop2_moved(GOM_THOMPSON_MAG_PROP2, GOM_THOMPSON_BOX_BOUNDS,
                        (pts['_bounds'][M3_MAG]['min'], pts['_bounds'][M3_MAG]['max']))
    mags = ''.join(f"""
    model {m} {{
        mesh     = weapons/magazines/GunsOfTien_M3_magazines|{m},
        texture  = {tex}/{m},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', prop2)}    }}
""" for m in ('45Magazine30_M3', '45Magazine40_M3'))
    write('scripts/GunsOfTien/models_m3.txt', f"""module {MODULE} {{

    model M3 {{
        mesh     = weapons/firearms/GunsOfTien_M3|M3_BODY,
        texture  = {tex}/M3,
        cullFace = None,
{att}    }}

    model M3_STOCK {{
        mesh     = weapons/firearms/GunsOfTien_M3|M3_STOCK,
        texture  = {tex}/M3,
        cullFace = None,
    }}
{mags}
    model {M3_MAG}_GoM {{
        mesh     = weapons/magazines/GunsOfTien_M3_magazines|{M3_MAG}_GoM,
        texture  = {tex}/{M3_MAG},
        cullFace = None,
    }}
}}
""")
    rel = 'scripts/MarzWeapons/items/weapons/smgs.txt'
    path = next(os.path.join(r, rel) for r in gom_data.GOM if os.path.isfile(os.path.join(r, rel)))
    gom = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    a = gom.index('    item THOMPSON {')
    b = gom.index('\n    }\n', a) + 7
    item = gom[a:b]
    rep = {'MinDamage': '0.9', 'MaxDamage': '1.4', 'Aimingtime': '38', 'RecoilDelay': '14', 'MaxRange': '28.0',
           'MinSightRange': str(SIGHT['M3'][0]), 'MaxSightRange': str(SIGHT['M3'][1]), 'MaxHitcount': '1',
           'Weight': '3.0', 'MagazineType': f'{MODULE}.{M3_MAG}', 'Icon': f'{MODULE}_M3',
           'WeaponSprite': f'{MODULE}.M3', 'SoundRadius': '70', 'SoundVolume': '20',
           'FireModePossibilities': 'Auto'}     # automatic only, as the real gun (and our M249 / RPD)
    for k, v in rep.items():
        item, n = re.subn(r'(\n        %s\s*=\s*)[^,\n]+,' % re.escape(k), r'\g<1>%s,' % v, item)
        assert n == 1, k
    item = item.replace('    item THOMPSON {', '    item M3 {')
    # no bolt part (nothing of it shows: the ejection port cover is shut but for the shot) and GoM's Thompson
    # magazines out; the M3's magazines and the MAC-10's wire stock in
    item = '\n'.join(l for l in item.split('\n') if 'ModelWeaponPart' not in l)
    w = "        ModelWeaponPart             = "
    parts = [f"{w}MarzGuns.MAC10_Integrated_Stock_Folded {MODULE}.M3_STOCK stock_folded stock_folded,",
             f"{w}MarzGuns.MAC10_Integrated_Stock_Deployed {MODULE}.M3_STOCK stock stock,"]
    parts += [f"{w}{part} {MODULE}.{model} magazine magazine," for part, model in M3_MODELS.items()]
    item = item.replace('        KnockBackOnNoDeath', '\n'.join(parts) + '\n        KnockBackOnNoDeath')
    write('scripts/GunsOfTien/items_m3.txt', f"""module {MODULE} {{

{item}
    item {M3_MAG} {{
        AmmoType         = swmg:bullet_45,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{M3_MAG},
        ItemType         = base:weaponpart,
        MaxAmmo          = 30,
        MountOn          = {MODULE}.M3;MarzGuns.MAC10,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = 0.1,
        WeightModifier   = 0.1,
        StaticModel      = {MODULE}.{M3_MAG},
        WorldStaticModel = {MODULE}.{M3_MAG},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
}}
""")
    write('scripts/GunsOfTien/fixing_m3.txt', f"""module Base {{
    fixing Fix M3 {{
        Require = {MODULE}.M3,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.M3'] = 'M3 Submachine Gun'
    names[f'{MODULE}.{M3_MAG}'] = 'M3 30Rds .45 ACP Magazine'     # GoM's "MAC-10 30Rds .45 ACP Magazine"
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Galil ARM and SAR (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?"; meshes and points:
# scripts/build_galil.py from Rock Island's photo of an Action Arms Model 392 and Armemuseum's FFV 890, icons:
# scripts/make_2026_12_guns_art.py, registries: shared/GunsOfTien/Galil.lua). IMI's 5.56mm rifle of 1972, imported as
# semi-automatics by Action Arms until 1989: GoM's FNC item copied from GoM's own script at every run (the 5.56 rifle
# with a side-folding tubular stock: its sounds, handling, AR mount and cans, top rail optics), every GoM model line but
# the muzzle's and the scopes' dropped. Stats: the ARM GoM's FNC's (449 mm barrel against 460) with its real weight
# (4.35 kg: 4.4 against the FNC's 3.8 for 3.8) and the bipod's steadiness left to its parts (aim 46, recoil 14); the
# SAR (332 mm) a carbine between GoM's FNC and XM177: 1.0-1.6, hit 42, aim 40, range 40, 3.75 kg. Sound from
# sound_model.py's formula: 5.56 from 18.1" 180 / 52, from 13.1" 199 / 57. Auto / Single as the real S / A / R.
GALIL_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'galil_points.json')
GALIL_MAGS = [('556x45Magazine35_GALIL', 35, '0.25', 'Galil 35Rds 5.56x45mm Magazine'),
              ('556x45Magazine50_GALIL', 50, '0.35', 'Galil 50Rds 5.56x45mm Magazine')]
GOM_AK_MAG30_BOUNDS = ([-0.0096, -0.0222, -0.1307], [0.0088, 0.0770, 0.0044])   # GoM's 7.62x39 30, game frame
GALIL_GUNS = {
    'GALIL_ARM': {'name': 'Galil ARM Rifle', 'MinDamage': '1.1', 'MaxDamage': '1.7', 'HitChance': '40',
                  'Aimingtime': '46', 'RecoilDelay': '14', 'MaxRange': '50.0', 'Weight': '4.4',
                  'SoundRadius': '180', 'SoundVolume': '52'},
    'GALIL_SAR': {'name': 'Galil SAR Rifle', 'MinDamage': '1.0', 'MaxDamage': '1.6', 'HitChance': '42',
                  'Aimingtime': '40', 'RecoilDelay': '15', 'MaxRange': '40.0', 'Weight': '3.8',
                  'SoundRadius': '199', 'SoundVolume': '57'},
}
GALIL_PARTS = [('GALIL_Integrated_Bipod_Folded', 'Galil Integrated Bipod (Folded)'),
               ('GALIL_Integrated_Bipod_Deployed', 'Galil Integrated Bipod (Deployed)')]


def galil():
    import re
    pts = json.load(open(GALIL_POINTS))
    tex = 'weapons/GunsOfTien/GALIL'
    models = [f"module {MODULE} {{\n"]
    for gun in GALIL_GUNS:
        models.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTien_GALIL|{gun}_BODY,
        texture  = {tex},
        cullFace = None,
""")
        for name in ('muzzle', 'canon', 'magazine', 'bolt_fired', 'stock', 'stock_folded', 'rail_up', 'scope',
                     'world'):
            models.append(m249_attachment(name, pts[gun][name]))
        models.append("    }\n")
    for node in ('GALIL_BOLT', 'GALIL_STOCK', 'GALIL_BIPOD_FOLDED', 'GALIL_BIPOD_DEPLOYED'):
        models.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTien_GALIL|{node},
        texture  = {tex},
        cullFace = None,
    }}
""")
    for mag, *_ in GALIL_MAGS:
        bd = pts['_bounds'][mag]
        models.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTien_GALIL_magazines|{mag},
        texture  = weapons/GunsOfTien/556x45Magazine35_GALIL,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', prop2_moved(GOM_AK_MAG_PROP2, GOM_AK_MAG30_BOUNDS, (bd['min'], bd['max'])))}    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_galil.txt', ''.join(models))

    rel = 'scripts/MarzWeapons/items/weapons/assault_rifles.txt'
    path = next(os.path.join(r, rel) for r in gom_data.GOM if os.path.isfile(os.path.join(r, rel)))
    gom = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    a = gom.index('    item FNC {')
    b = gom.index('\n    }\n', a) + 7
    fnc = gom[a:b]
    w = "        ModelWeaponPart             = "
    items = [f"module {MODULE} {{\n"]
    for gun, st in GALIL_GUNS.items():
        rep = {k: v for k, v in st.items() if k != 'name'}
        rep.update({'MinSightRange': str(SIGHT[gun][0]), 'MaxSightRange': str(SIGHT[gun][1]),
                    'MagazineType': f'{MODULE}.{GALIL_MAGS[0][0]}', 'MaxAmmo': '35', 'Icon': f'{MODULE}_{gun}',
                    'WeaponSprite': f'{MODULE}.{gun}'})
        item = fnc
        for k, v in rep.items():
            item, n = re.subn(r'(\n        %s\s*=\s*)[^,\n]+,' % re.escape(k), r'\g<1>%s,' % v, item)
            assert n == 1, (gun, k)
        item = item.replace('    item FNC {', f'    item {gun} {{')
        # GoM's FNC lines: keep the muzzle's (AR mount, cans) and the optics', and the top rail; ours for the rest
        keep = []
        for line in item.split('\n'):
            if 'ModelWeaponPart' in line and not re.search(r' (canon|scope|rail_up),$', line):
                continue
            keep.append(line)
        item = '\n'.join(keep)
        parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.GALIL_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {MODULE}.GALIL_BOLT bolt_fired bolt_fired,",
                 f"{w}MarzGuns.FNC_Integrated_Stock_Folded {MODULE}.GALIL_STOCK stock_folded stock_folded,",
                 f"{w}MarzGuns.FNC_Integrated_Stock_Deployed {MODULE}.GALIL_STOCK stock stock,"]
        parts += [f"{w}{MODULE}.{mag} {MODULE}.{mag} magazine magazine," for mag, *_ in GALIL_MAGS]
        if gun == 'GALIL_ARM':
            parts += [f"{w}{MODULE}.{GALIL_PARTS[0][0]} {MODULE}.GALIL_BIPOD_FOLDED integrated_bipod integrated_bipod,",
                      f"{w}{MODULE}.{GALIL_PARTS[1][0]} {MODULE}.GALIL_BIPOD_DEPLOYED integrated_bipod "
                      f"integrated_bipod,"]
        item = item.replace('        KnockBackOnNoDeath', '\n'.join(parts) + '\n        KnockBackOnNoDeath')
        items.append('\n' + item)
    for mag, rounds, weight, _ in GALIL_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = swmg:bullet_556x45,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {MODULE}.GALIL_ARM;{MODULE}.GALIL_SAR,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{mag},
        WorldStaticModel = {MODULE}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    # the bipod's two states, integrated parts exactly as the RPK's (GoM's rail bipod's spread when deployed)
    for part, _ in GALIL_PARTS:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = BipodIntegrated,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write('scripts/GunsOfTien/items_galil.txt', ''.join(items))
    write('scripts/GunsOfTien/fixing_galil.txt', "module Base {\n" + ''.join(f"""    fixing Fix {gun} {{
        Require = {MODULE}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for gun in GALIL_GUNS) + "}\n")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for gun, st in GALIL_GUNS.items():
        names[f'{MODULE}.{gun}'] = st['name']
    for mag, _, _, name in GALIL_MAGS:
        names[f'{MODULE}.{mag}'] = name
    for part, name in GALIL_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# PKM (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?"; meshes and points: scripts/build_pkm.py
# from Rock Island's photo of a Wise Lite Arms PKM, icons: scripts/make_2026_12_guns_art.py, registries:
# shared/GunsOfTien/PKM.lua). Kalashnikov's 1969 general-purpose machine gun on GoM's M60 pattern, as our RPD: the
# body, two bipod parts drawn in the gun's space, the 100-round box as the Clip (its non-disintegrating belt inside: no
# links). Stats: GoM's M60's (7.62x54mmR against 7.62x51: the same 1.6-2.0), its 658 mm barrel a little more range (62
# against 60), a little steadier (Hit 22, the M60 20) and quicker up (Aim 68, the M60 70) for 7.5 kg against the M60's
# 10.5 (drawn as GoM draws its M60, 7.5 for 10.5 kg: 5.4); famously reliable (jam 0.7, the M60 0.9; wear 1 in 260);
# automatic only, 650 rpm. Sound from sound_model.py's model: 7.62x54R from 25.9": 220 / 63; GoM's 7.62x54R shot (its
# SVD's MSR700Shoot at 2.0, the user's rule of 2026-11-02: the sounds of the round they fire).
PKM_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pkm_points.json')
PKM_BOX = '762x54Box100_PKM'
PKM_PARTS = [('PKM_Integrated_Bipod_Folded', 'PKM Integrated Bipod (Folded)'),
             ('PKM_Integrated_Bipod_Deployed', 'PKM Integrated Bipod (Deployed)')]


def pkm():
    pts = json.load(open(PKM_POINTS))
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model PKM {{
        mesh     = weapons/firearms/GunsOfTien_PKM|PKM_BODY,
        texture  = {tex}/PKM,
        cullFace = None,
"""]
    for name in ('muzzle', 'canon', 'magazine', 'belt', 'rail_up', 'scope', 'world'):
        models.append(m249_attachment(name, pts[name]))
    models.append("    }\n")
    for node in ('BIPOD_FOLDED', 'BIPOD_DEPLOYED', 'MOUNT'):
        models.append(f"""
    model PKM_{node} {{
        mesh     = weapons/firearms/GunsOfTien_PKM|PKM_{node},
        texture  = {tex}/PKM,
        cullFace = None,
    }}
""")
    bd = pts['_bounds'][PKM_BOX]
    models.append(f"""
    model {PKM_BOX} {{
        mesh     = weapons/magazines/GunsOfTien_PKM_box|{PKM_BOX},
        texture  = {tex}/{PKM_BOX},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', prop2_moved(GOM_M60_BOX_PROP2, GOM_M60_BOX_BOUNDS, (bd['min'], bd['max'])))}    }}
""")
    for i in range(1, 10):                  # the belt's nine visible rounds, in the gun's space (the M249's way)
        models.append(f"""
    model 762x54_PKM_{i} {{
        mesh     = weapons/magazines/GunsOfTien_PKM_box|762x54_PKM_{i},
        texture  = {tex}/{PKM_BOX},
        cullFace = None,
    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_pkm.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}{MODULE}.PKM_Integrated_Bipod_Folded {MODULE}.PKM_BIPOD_FOLDED integrated_bipod integrated_bipod,",
             f"{w}{MODULE}.PKM_Integrated_Bipod_Deployed {MODULE}.PKM_BIPOD_DEPLOYED integrated_bipod integrated_bipod,",
             f"{w}{MODULE}.{PKM_BOX} {MODULE}.{PKM_BOX} magazine magazine,"]
    parts += [f"{w}MarzGuns.Bullet_{i} {MODULE}.762x54_PKM_{i} belt belt," for i in range(1, 10)]
    # GoM's AK side mount drawn as the PKM's own (its clamp on the left rail), and GoM's AK optics on its seat
    parts.append(f"{w}MarzGuns.AK_Mount {MODULE}.PKM_MOUNT rail_up rail_up,")
    parts += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in GOM_AK_OPTICS]
    items = [f"module {MODULE} {{\n", f"""
    item PKM {{
        MinDamage                    = 1.6,
        MaxDamage                    = 2.0,
        CriticalChance               = 25.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 5.0,
        HitChance                    = 22,
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = 68,
        RecoilDelay                  = 15,
        MaxRange                     = 62.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {SIGHT['PKM'][0]},
        MaxSightRange                = {SIGHT['PKM'][1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.7,
        ConditionLowerChanceOneIn    = 260,
        ConditionMax                 = 10,
        PushBackMod                  = 0.3,
        StopPower                    = 2.0,
        DoorDamage                   = 7,
        Projectilecount              = 1,
        MaxHitCount                  = 1,
        PiercingBullets              = false,
        DisplayCategory              = Weapon,
        ItemType                     = base:weapon,
        SubCategory                  = Firearm,
        AttachmentType               = Rifle,
        Tags                         = base:hasmetal;base:firearm,
        Weight                       = 5.4,
        MetalValue                   = 80.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_762x54,
        AmmoBox                      = MarzGuns.762x54_Box,
        MagazineType                 = {MODULE}.{PKM_BOX},
        MaxAmmo                      = 100,
        Reloadtime                   = 25,
        WeaponReloadType             = boltaction,
        TwoHandWeapon                = true,
        RequiresEquippedBothHands    = true,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_PKM,
        IdleAnim                     = Idle_Weapon2,
        RunAnim                      = Run_Weapon2,
        SwingAnim                    = Rifle,
        WeaponSprite                 = {MODULE}.PKM,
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
        SwingSound                   = MSR700Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 2.0,
        SoundRadius                  = 220,
        SoundVolume                  = 63,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath           = true,
    }}

    item {PKM_BOX} {{
        AmmoType         = swmg:bullet_762x54,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{PKM_BOX},
        ItemType         = base:weaponpart,
        MaxAmmo          = 100,
        MountOn          = {MODULE}.PKM,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = 0.9,
        WeightModifier   = 0.9,
        StaticModel      = {MODULE}.{PKM_BOX},
        WorldStaticModel = {MODULE}.{PKM_BOX},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""]
    for part, _ in PKM_PARTS:
        items.append(f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = BipodIntegrated,
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""")
    items.append("}\n")
    write('scripts/GunsOfTien/items_pkm.txt', ''.join(items))
    # GoM repairs both its machine guns with Aiming=6
    write('scripts/GunsOfTien/fixing_pkm.txt', f"""module Base {{
    fixing Fix PKM {{
        Require = {MODULE}.PKM,
        Fixer   = MarzGuns.RepairPack; Aiming=6,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.PKM'] = 'PKM Machine Gun'
    names[f'{MODULE}.{PKM_BOX}'] = 'PKM 100Rds 7.62x54mm Belt Box'
    for part, name in PKM_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# OTs-02 Kiparis (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?"; meshes and points:
# scripts/build_kiparis.py, icons: scripts/make_2026_12_guns_art.py, registries: shared/GunsOfTien/Kiparis.lua). Tula's
# 9x18mm Makarov submachine gun, made and issued to the MVD from 1991: our Skorpion's pattern (held like a pistol and
# holstered, the model turned, GoM's MP5K reload, its wire stock two hidden parts drawn in place on GoM's MAC-10
# stock stats, the cocking knob on GoM's Bolt swap). Real: 156 mm barrel, 1.57 kg, 850 rpm, 20 and 30-round
# magazines. Stats a little over the Skorpion's (0.5-0.85, 113 mm): its longer barrel a little more damage and range,
# the stock steadier (hit 48); 1.57 kg drawn as the Skorpion's 1.44 is (1.1): 1.2. Sound: the Skorpion's model from
# 156 mm (-1.4 dB): 61 / 17. Its threaded barrel takes the main mod's 9x18 mount and devices (muzzle_devices.py).
KIPARIS_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kiparis_points.json')
KIPARIS_MAGS = [(20, 0.09), (30, 0.13)]
KIPARIS_STATS = dict(min=0.55, max=0.9, crit=25.0, hit=48, aim=24, recoil=10, range=24.0, stop=3.5, weight=1.2,
                     radius=61, volume=17, sight=SIGHT['KIPARIS'], angle=(0.95, 0.05), knock=2.0, mag=20)
KIPARIS_PARTS = [  # hidden integrated stocks: (item, part type, weight, English name); GoM's MAC-10 stock weighs 0.2
    ('KIPARIS_Integrated_Stock_Folded', 'StockIntegrated', None, 'Kiparis Integrated Stock (Folded)'),
    ('KIPARIS_Integrated_Stock_Deployed', 'StockIntegrated', 0.2, 'Kiparis Integrated Stock (Deployed)'),
]


def kiparis_mag(rounds):
    return f'9x18Magazine{rounds}_KIPARIS'


def kiparis():
    pts = json.load(open(KIPARIS_POINTS))
    s = KIPARIS_STATS
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model KIPARIS {{
        mesh     = weapons/firearms/GunsOfTien_KIPARIS|KIPARIS_BODY,
        texture  = {tex}/KIPARIS,
        cullFace = None,
"""]
    for name in ('muzzle', 'world', 'magazine', 'bolt_fired'):
        models.append(m249_attachment(name, pts[name]))
    models.append("    }\n")
    # KIPARIS_BOLT = the cocking knob on the top's front left; the two stocks are drawn in place
    for node in ('BOLT', 'STOCK_FOLDED', 'STOCK_DEPLOYED'):
        models.append(f"""
    model KIPARIS_{node} {{
        mesh     = weapons/firearms/GunsOfTien_KIPARIS|KIPARIS_{node},
        texture  = {tex}/KIPARIS,
        cullFace = None,
    }}
""")
    for r, _ in KIPARIS_MAGS:
        models.append(f"""
    model {kiparis_mag(r)} {{
        mesh     = weapons/magazines/GunsOfTien_KIPARIS_magazines|{kiparis_mag(r)},
        texture  = {tex}/{kiparis_mag(20)},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    models.append("}\n")
    write('scripts/GunsOfTien/models_kiparis.txt', ''.join(models))

    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.KIPARIS_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {MODULE}.KIPARIS_BOLT bolt_fired bolt_fired,",
             f"{w}{MODULE}.KIPARIS_Integrated_Stock_Folded {MODULE}.KIPARIS_STOCK_FOLDED stock stock,",
             f"{w}{MODULE}.KIPARIS_Integrated_Stock_Deployed {MODULE}.KIPARIS_STOCK_DEPLOYED stock stock,"]
    parts += [f"{w}{MODULE}.{kiparis_mag(r)} {MODULE}.{kiparis_mag(r)} magazine magazine," for r, _ in KIPARIS_MAGS]
    items = [f"module {MODULE} {{\n", f"""
    item KIPARIS {{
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
        AmmoBox                      = {MODULE}.9x18_Box,
        ClipSize                     = {s['mag']},
        MagazineType                 = {MODULE}.{kiparis_mag(s['mag'])},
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
        Icon                         = GunsOfTien_KIPARIS,
        RunAnim                      = Run_Weapon2,
        WeaponSprite                 = {MODULE}.KIPARIS,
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
    for r, weight in KIPARIS_MAGS:
        items.append(f"""
    item {kiparis_mag(r)} {{
        AmmoType         = gunsoftien:bullet_9x18,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{kiparis_mag(r)},
        ItemType         = base:weaponpart,
        MaxAmmo          = {r},
        MountOn          = {MODULE}.KIPARIS,
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{kiparis_mag(r)},
        WorldStaticModel = {MODULE}.{kiparis_mag(r)},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
    for part, ptype, weight, _ in KIPARIS_PARTS:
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
    write('scripts/GunsOfTien/items_kiparis.txt', ''.join(items))
    # GoM repairs its SMGs with Aiming=3
    write('scripts/GunsOfTien/fixing_kiparis.txt', f"""module Base {{
    fixing Fix KIPARIS {{
        Require = {MODULE}.KIPARIS,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    names[f'{MODULE}.KIPARIS'] = 'Kiparis Submachine Gun'
    for r, _ in KIPARIS_MAGS:      # GoM's names ("MP5 30Rds 9x19mm Magazine")
        names[f'{MODULE}.{kiparis_mag(r)}'] = f"Kiparis {r}Rds 9x18mm Magazine"
    for part, _, _, name in KIPARIS_PARTS:
        names[f'{MODULE}.{part}'] = name
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


# Sa vz. 26 / vz. 24, PM-63 RAK, APS Stechkin (user, 2026-12-07: "let's add more tokarev and makarov chambered
# guns"; wired 2026-12-08; meshes and points: scripts/build_sa26.py, build_pm63.py, build_aps.py; registries:
# shared/GunsOfTien/SaVz.lua, PM63.lua, APS.lua). The three submachine guns on the Kiparis's pattern (its item block
# with their own numbers): held like a pistol on GoM's MP5K reload, the model turned, the bolt on GoM's Bolt swap,
# hidden integrated parts for what folds.
# - Sa vz. 26 / vz. 24 (7.62x25mm, 284 mm barrel, 650 rpm, 3.27 / 3.5 kg, one 32-round magazine; "Both Sa held like
#   Uzi", user 2026-12-08: the Uzi's back slot, M16 handling sounds and Reloadtime 25). Damage the PPSh-41's
#   (0.9-1.45, crit 18, RecoilDelay 14: the same round from a 269 mm barrel), the Uzi's handling (Hit 50, Aimingtime
#   40, range 30, knock 4), weights by the Uzi's ratio (2.7 for 3.5 kg): 2.5 and 2.7; sound a little under the
#   PPSh-41's 97 / 28 for the longer barrel: 96 / 28. The vz. 26's stock folds (GoM's MAC-10 stock stats while open);
#   the vz. 24's wooden stock is fixed, so its numbers are the vz. 26's with the stock open (Hit 54, Aimingtime 37).
# - PM-63 RAK (9x18mm, 152 mm barrel, 650 rpm, 1.6 kg, 15 and 25 rounds): the Kiparis's numbers (156 mm barrel,
#   1.57 kg) with Hit 47 (it fires from an open slide that carries the sights). One toggle opens the stock and
#   swings the foregrip down together (PM63_FOLDED / PM63_DEPLOYED, one hidden part each; the real ones move
#   separately).
# - APS Stechkin (9x18mm, 140 mm barrel, 20 rounds, 1.02 kg, single shots or 750 rpm): the Makarov's pattern (body
#   + slide on GoM's Slide swap, the magazine in the gun's space). Over the Makarov (0.7-1.0, Hit 44, Aimingtime 26,
#   RecoilDelay 13, range 18): the longer barrel and sight radius and the weight give 0.75-1.05, Hit 46, RecoilDelay
#   12, range 20, a big gun slower to raise (Aimingtime 28); 1.02 drawn as GoM's M1911 is (1.1 for 1105 g); sound
#   from the Makarov's 106 / 30 by sound_model.py's barrel term (5.5" against 3.7": -1.7 dB): 87 / 25. Its bakelite
#   holster-stock is a part (PartType Stock, at the gun's `stock` point) on GoM's Beretta stock's numbers.
NEW_SMGS = {
    'SA26': dict(name='Sa vz. 26 Submachine Gun', file='SA26', tex='SA26', bolt='SA26_BOLT', points='sa26_points.json',
                 cal='762x25', attach='Rifle', snd='M16', reload=25, mode='Auto', wear=200,
                 mags=[('762x25Magazine32_SA26', 32, 0.15, 'Sa vz. 26 32Rds 7.62x25mm Magazine')], mag_file='SA26',
                 mag_mount='SA26;SA24', stocks=('SA26_STOCK_FOLDED', 'SA26_STOCK_DEPLOYED'), stock_name='Sa vz. 26',
                 stats=dict(min=0.9, max=1.45, crit=18.0, hit=50, aim=40, recoil=14, range=30.0, stop=2.0, weight=2.5,
                            radius=96, volume=28, sight=SIGHT['SA26'], angle=(0.965, 0.01), knock=4.0, mag=32)),
    'SA24': dict(name='Sa vz. 24 Submachine Gun', file='SA24', tex='SA24', bolt='SA26_BOLT', points='sa26_points.json',
                 cal='762x25', attach='Rifle', snd='M16', reload=25, mode='Auto', wear=200,
                 mags=[('762x25Magazine32_SA26', 32, 0.15, None)], mag_file=None, mag_mount=None, stocks=None,
                 stats=dict(min=0.9, max=1.45, crit=18.0, hit=54, aim=37, recoil=14, range=30.0, stop=2.0, weight=2.7,
                            radius=96, volume=28, sight=SIGHT['SA24'], angle=(0.965, 0.01), knock=4.0, mag=32)),
    'PM63': dict(name='PM-63 RAK Submachine Gun', file='PM63', tex='PM63', bolt='PM63_SLIDE', points='pm63_points.json',
                 cal='9x18', attach='Holster', snd='M9', reload=30, mode='Auto', wear=220,
                 mags=[('9x18Magazine15_PM63', 15, 0.07, 'PM-63 RAK 15Rds 9x18mm Magazine'),
                       ('9x18Magazine25_PM63', 25, 0.11, 'PM-63 RAK 25Rds 9x18mm Magazine')], mag_file='PM63',
                 mag_mount='PM63', stocks=('PM63_FOLDED', 'PM63_DEPLOYED'), stock_name='PM-63 RAK',
                 stats=dict(min=0.55, max=0.9, crit=25.0, hit=47, aim=24, recoil=10, range=24.0, stop=3.5, weight=1.2,
                            radius=61, volume=17, sight=SIGHT['PM63'], angle=(0.95, 0.05), knock=2.0, mag=15)),
}
APS_MAG, APS_STOCK = '9x18Magazine20_APS', 'APS_Holster_Stock'


def new_smgs():
    here = os.path.dirname(os.path.abspath(__file__))
    tex = 'weapons/GunsOfTien'
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for gun, g in NEW_SMGS.items():
        pts = json.load(open(os.path.join(here, g['points'])))
        s = g['stats']
        low = gun.lower()
        models = [f"module {MODULE} {{\n", f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTien_{g['file']}|{gun}_BODY,
        texture  = {tex}/{g['tex']},
        cullFace = None,
"""]
        for name in ('muzzle', 'world', 'magazine', 'bolt_fired', 'rifle_back', 'rifle_back_bag'):
            if name in pts:
                models.append(m249_attachment(name, pts[name]))
        models.append("    }\n")
        own = [g['bolt']] if g['bolt'].startswith(gun) else []
        for node in own + list(g['stocks'] or ()):
            models.append(f"""
    model {node} {{
        mesh     = weapons/firearms/GunsOfTien_{g['file']}|{node},
        texture  = {tex}/{g['tex']},
        cullFace = None,
    }}
""")
        if g['mag_file']:
            for mag, _, _, _ in g['mags']:
                models.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTien_{g['mag_file']}_magazines|{mag},
        texture  = {tex}/{g['mags'][0][0]},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
        models.append("}\n")
        write(f'scripts/GunsOfTien/models_{low}.txt', ''.join(models))

        w = "        ModelWeaponPart              = "
        parts = [f"{w}MarzGuns.Bolt_Lock {MODULE}.{g['bolt']} bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {MODULE}.{g['bolt']} bolt_fired bolt_fired,"]
        hidden = []
        if g['stocks']:
            hidden = [(f'{gun}_Integrated_Stock_Folded', None, f"{g['stock_name']} Integrated Stock (Folded)"),
                      (f'{gun}_Integrated_Stock_Deployed', 0.2, f"{g['stock_name']} Integrated Stock (Deployed)")]
            parts += [f"{w}{MODULE}.{hidden[0][0]} {MODULE}.{g['stocks'][0]} stock stock,",
                      f"{w}{MODULE}.{hidden[1][0]} {MODULE}.{g['stocks'][1]} stock stock,"]
        parts += [f"{w}{MODULE}.{mag} {MODULE}.{mag} magazine magazine," for mag, _, _, _ in g['mags']]
        items = [f"module {MODULE} {{\n", f"""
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
        MinSightRange                = {s['sight'][0]},
        MaxSightRange                = {s['sight'][1]},
        MinRange                     = 0.61,
        MinAngle                     = {s['angle'][0]},
        AimingPerkMinAngleModifier   = {s['angle'][1]},
        JamGunChance                 = 1,
        ConditionLowerChanceOneIn    = {g['wear']},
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
        FireMode                     = {g['mode']},
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = gunsoftien:bullet_{g['cal']},
        AmmoBox                      = {MODULE}.{g['cal']}_Box,
        ClipSize                     = {s['mag']},
        MagazineType                 = {MODULE}.{g['mags'][0][0]},
        MaxAmmo                      = {s['mag']},
        Reloadtime                   = {g['reload']},
        AttachmentType               = {g['attach']},
        WeaponReloadType             = handgun,
        SwingAnim                    = Handgun,
        MuzzleFlashModelKey          = muzzle_flash_handgun,
        UseEndurance                 = false,
        MinimumSwingtime             = 0.5,
        Swingtime                    = 0.5,
        SwingAmountBeforeImpact      = 0.0,
        Icon                         = GunsOfTien_{gun},
        RunAnim                      = Run_Weapon2,
        WeaponSprite                 = {MODULE}.{gun},
        AimReleaseSound              = {g['snd']}AimRelease,
        BreakSound                   = {g['snd']}Break,
        BringToBearSound             = {g['snd']}BringToBear,
        ClickSound                   = {g['snd']}Jam,
        DropSound                    = M9Drop,
        EjectAmmoStartSound          = M9EjectAmmoStart,
        EjectAmmoSound               = M9EjectAmmo,
        EjectAmmoStopSound           = M9EjectAmmoStop,
        EquipSound                   = {g['snd']}Equip,
        HitSound                     = BulletImpact,
        ImpactSound                  = null,
        InsertAmmoStartSound         = M9InsertAmmoStart,
        InsertAmmoSound              = M9InsertAmmo,
        InsertAmmoStopSound          = M9InsertAmmoStop,
        RackSound                    = {g['snd']}Rack,
        ShellFallSound               = M9CartridgeFall,
        SwingSound                   = M9Shoot,
        UnequipSound                 = {g['snd']}UnEquip,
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

        if g['mag_mount']:
            mount = ';'.join(f'{MODULE}.{m}' for m in g['mag_mount'].split(';'))
            for mag, r, weight, _ in g['mags']:
                items.append(f"""
    item {mag} {{
        AmmoType         = gunsoftien:bullet_{g['cal']},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTien_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {r},
        MountOn          = {mount},
        PartType         = Clip,
        Tags             = base:hasmetal;base:riflemagazine,
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {MODULE}.{mag},
        WorldStaticModel = {MODULE}.{mag},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
""")
        for part, weight, _ in hidden:
            wl = f"        Weight          = {weight},\n        WeightModifier  = {weight},\n" if weight else ''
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
        write(f'scripts/GunsOfTien/items_{low}.txt', ''.join(items))
        write(f'scripts/GunsOfTien/fixing_{low}.txt', f"""module Base {{
    fixing Fix {gun} {{
        Require = {MODULE}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")
        names[f'{MODULE}.{gun}'] = g['name']
        for mag, _, _, name in g['mags']:
            if name:
                names[f'{MODULE}.{mag}'] = name
        for part, _, name in hidden:
            names[f'{MODULE}.{part}'] = name
    names[f'{MODULE}.APS'] = 'APS Stechkin Automatic Pistol'
    names[f'{MODULE}.{APS_MAG}'] = 'APS Stechkin 20Rds 9x18mm Magazine'
    names[f'{MODULE}.{APS_STOCK}'] = 'APS Stechkin Holster-Stock'
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


def aps():
    pts = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aps_points.json')))
    prop2 = pts['_extras']['mag_prop2']
    p2o = ' '.join('%.4f' % v for v in prop2['offset'])
    p2r = ' '.join('%.4f' % v for v in prop2['rotate'])
    tex = 'weapons/GunsOfTien'
    models = [f"module {MODULE} {{\n", f"""
    model APS {{
        mesh     = weapons/firearms/GunsOfTien_APS|APS_BODY,
        texture  = {tex}/APS,
        cullFace = None,
"""]
    for name in ('muzzle', 'slide_fired', 'stock', 'world'):
        models.append(m249_attachment(name, pts[name]))
    models.append(f"""    }}

    model APS_SLIDE {{
        mesh     = weapons/firearms/GunsOfTien_APS|APS_SLIDE,
        texture  = {tex}/APS,
        cullFace = None,
    }}

    model {APS_MAG} {{
        mesh     = weapons/magazines/GunsOfTien_APS_magazines|{APS_MAG},
        texture  = {tex}/{APS_MAG},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {p2o}, rotate = {p2r}, }}
    }}

    model {APS_STOCK} {{
        mesh     = weapons/parts/GunsOfTien_APS_Stock|APS_STOCK,
        texture  = {tex}/APS_Stock,
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0600 0.0000, rotate = 0.0000 90.0000 0.0000, }}
    }}
}}
""")
    write('scripts/GunsOfTien/models_aps.txt', ''.join(models))
    w = "        ModelWeaponPart              = "
    parts = [f"{w}MarzGuns.Slide_Lock {MODULE}.APS_SLIDE slide_Lock slide_Lock,",
             f"{w}MarzGuns.Slide_Fired {MODULE}.APS_SLIDE slide_fired slide_fired,",
             f"{w}{MODULE}.{APS_MAG} {MODULE}.{APS_MAG} magazine magazine,",
             f"{w}{MODULE}.{APS_STOCK} {MODULE}.{APS_STOCK} stock stock,"]
    mk = makarov_item_text()
    for a, c in (("item MAKAROV {{", "item APS {{"), ("MinDamage                    = 0.7,", "MinDamage                    = 0.75,"),
                 ("MaxDamage                    = 1.0,", "MaxDamage                    = 1.05,"),
                 ("HitChance                    = 44,", "HitChance                    = 46,"),
                 ("Aimingtime                   = 26,", "Aimingtime                   = 28,"),
                 ("RecoilDelay                  = 13,", "RecoilDelay                  = 12,"),
                 ("MaxRange                     = 18.0,", "MaxRange                     = 20.0,"),
                 ("SIGHT['MAKAROV']", "SIGHT['APS']"),
                 ("FireMode                     = Single,\n        FireModePossibilities        = Single,",
                  "FireMode                     = Single,\n        FireModePossibilities        = Auto/Single,\n        CyclicRateMultiplier         = 1.0,"),
                 ("AttachmentType               = HolsterSmall,", "AttachmentType               = Holster,"),
                 ("Weight                       = 0.73,", "Weight                       = 1.02,"),
                 ("{MAKAROV_MAG}", "{APS_MAG}"), ("MaxAmmo          = 8,", "MaxAmmo          = 20,"),
                 ("MountOn          = {MODULE}.MAKAROV,", "MountOn          = {MODULE}.APS,"),
                 ("Weight           = 0.05,\n        WeightModifier   = 0.05,", "Weight           = 0.1,\n        WeightModifier   = 0.1,")):
        assert a in mk, a
        mk = mk.replace(a, c)
    mk = mk.replace("MAKAROV", "APS").replace("ClipSize                     = 8,", "ClipSize                     = 20,")
    mk = mk.replace("MaxAmmo                      = 8,", "MaxAmmo                      = 20,")
    mk = mk.replace("SoundRadius                  = 106,", "SoundRadius                  = 87,").replace("SoundVolume                  = 30,", "SoundVolume                  = 25,")
    item = eval('f"""' + mk + '"""', dict(globals(), parts=parts, APS_MAG=APS_MAG))
    item = item.rstrip().rstrip('}') + f"""
    item {APS_STOCK} {{
        DisplayCategory  = WeaponPart,
        ItemType         = base:weaponpart,
        Icon             = GunsOfTien_{APS_STOCK},
        Weight           = 0.5,
        WeightModifier   = 0.5,
        MountOn          = {MODULE}.APS,
        PartType         = Stock,
        WorldStaticModel = {MODULE}.{APS_STOCK},
        CanAttach        = MarzGuns_AttachAndDetach.requiredTools,
        CanDetach        = MarzGuns_AttachAndDetach.requiredTools,
    }}
}}
"""
    write('scripts/GunsOfTien/items_aps.txt', item)
    write('scripts/GunsOfTien/fixing_aps.txt', f"""module Base {{
    fixing Fix APS {{
        Require = {MODULE}.APS,
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
}}
""")


def makarov_item_text():
    """The Makarov's item template (makarov()'s f-string source, unformatted), for the APS to be written from."""
    src = open(os.path.abspath(__file__), encoding='utf-8').read()
    a = src.index('    item = f"""module {MODULE} {{\n\n    item MAKAROV {{')
    z = src.index('"""\n    write(\'scripts/GunsOfTien/items_makarov.txt\', item)', a)
    return src[a + len('    item = f"""'):z]


# SP101 (user, 2026-12-22: "let's add Ruger 10/22 and Sp101 in GoT"; which three was their pick; meshes and points:
# scripts/build_sp101.py, icons: scripts/make_2026_12_22_art.py, registries: shared/GunsOfTien/SP101.lua, coverage:
# docs/sp101_coverage.md). The small-frame revolver of 1989, registered as GoM registers its own: hammer and cylinder as
# parts, a speedloader of its own. Stats beside GoM's Python (6": 1.0-1.6, hit 50, aim 30, recoil 17), Rhino (4":
# 0.95-1.4, aim 25, recoil 16) and Detective .38 (0.7-0.9, aim 25, recoil 10):
# - SP101_2, .357 from 2.25": 0.85-1.35, the light gun's kick (recoil 19, aim 32, hit 44, range 16) and the loudest of
#   them (sound_model.py's formula: 193 / 55), HolsterSmall as the Detective, so an ankle holster takes it;
# - SP101_3, .357 from 3": 0.9-1.45, hit 48, aim 28, recoil 18, range 18, 177 / 51, a full holster;
# - SP101_22, .22 LR from 4": six shots, the PPK's 0.25-0.5 a little up for the barrel (0.27-0.53), adjustable sight
#   (hit 52), hardly a kick (recoil 8), 91 / 26, and no jams: a revolver.
# Weights 26 / 27 / 33 oz at GoM's Python's ratio (1.2 for 1.25 kg). No optics, as the Detective: a fixed-sight frame.
SP101_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sp101_points.json')
SP101_357_LOADER, SP101_22_LOADER = '38357SpeedLoader5_SP101', '22LRSpeedLoader6_SP101'
SP101_GUNS = {
    'SP101_2': dict(name='SP101 2.25-inch .357 Magnum Revolver', min=0.85, max=1.35, crit=20.0, critmult=4.0, hit=44,
                    aim=32, recoil=19, range=16.0, push=0.3, stop=8.0, door=5, holster='HolsterSmall', weight=0.7,
                    ammo='swmg:bullet_357', box='MarzGuns.357_Box', shots=5, snd='M625', shot='M625Shoot', radius=193,
                    volume=55, flash='muzzle_flash_revolver_short', splat=3),
    'SP101_3': dict(name='SP101 3-inch .357 Magnum Revolver', min=0.9, max=1.45, crit=20.0, critmult=4.0, hit=48,
                    aim=28, recoil=18, range=18.0, push=0.3, stop=8.5, door=5, holster='Holster', weight=0.73,
                    ammo='swmg:bullet_357', box='MarzGuns.357_Box', shots=5, snd='M625', shot='M625Shoot', radius=177,
                    volume=51, flash='muzzle_flash_revolver', splat=3),
    'SP101_22': dict(name='SP101 4-inch .22 LR Revolver', min=0.27, max=0.53, crit=22.0, critmult=3.0, hit=52,
                     aim=28, recoil=8, range=18.0, push=0.15, stop=0.6, door=2, holster='Holster', weight=0.89,
                     ammo='gunsoftien:bullet_22lr', box=Q22['box'], shots=6, snd='M625', shot='GunsOfTien_22LRShoot',
                     radius=91, volume=26, flash='muzzle_flash_handgun02', splat=2),
}


def sp101():
    allpts = json.load(open(SP101_POINTS))
    tex = 'weapons/GunsOfTien'
    nodes = ('CYLINDER_READY', 'CYLINDER_FIRED', 'CYLINDER_OPEN', 'HAMMER_READY', 'HAMMER_FIRED')
    models, items, fixing = [f"module {MODULE} {{\n"], [f"module {MODULE} {{\n"], ["module Base {\n"]
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for gun, g in SP101_GUNS.items():
        att = ''.join(m249_attachment(n, pt) for n, pt in allpts[gun].items())
        models.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTien_{gun}|{gun}_BODY,
        texture  = {tex}/{gun},
        cullFace = None,
{att}    }}
""")
        models += [f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTien_{gun}|{gun}_{node},
        texture  = {tex}/{gun},
        cullFace = None,
    }}
""" for node in nodes]
        w = "        ModelWeaponPart             = "
        lines = '\n'.join(f"{w}MarzGuns.{part} {MODULE}.{gun}_{node} {point} {point}," for part, node, point in (
            ('Hammer_Close', 'HAMMER_READY', 'hammer'), ('Hammer_Open', 'HAMMER_FIRED', 'hammer'),
            ('Cylinder_Close', 'CYLINDER_READY', 'cylinder'), ('Cylinder_Open', 'CYLINDER_FIRED', 'cylinder'),
            ('Cylinder_Reload', 'CYLINDER_OPEN', 'cylinder')))
        items.append(f"""
    item {gun} {{
        MinDamage                   = {g['min']},
        MaxDamage                   = {g['max']},
        CriticalChance              = {g['crit']},
        AimingPerkCritModifier      = 6,
        CritDmgMultiplier           = {g['critmult']},
        HitChance                   = {g['hit']},
        AimingPerkHitChanceModifier = 4,
        Aimingtime                  = {g['aim']},
        RecoilDelay                 = {g['recoil']},
        MaxRange                    = {g['range']},
        AimingPerkRangeModifier     = 0,
        MinSightRange               = {SIGHT[gun][0]},
        MaxSightRange               = {SIGHT[gun][1]},
        MinRange                    = 0.61,
        MinAngle                    = 0.95,
        AimingPerkMinAngleModifier  = 0.05,
        JamGunChance                = 0,
        ConditionLowerChanceOneIn   = 200,
        ConditionMax                = 10,
        PushBackMod                 = {g['push']},
        StopPower                   = {g['stop']},
        DoorDamage                  = {g['door']},
        Projectilecount             = 1,
        MaxHitcount                 = 1,
        DisplayCategory             = Weapon,
        ItemType                    = base:weapon,
        SubCategory                 = Firearm,
        AttachmentType              = {g['holster']},
        Tags                        = base:hasmetal;base:firearm,
        Weight                      = {g['weight']},
        MetalValue                  = 25.0,
        FireMode                    = Single,
        FireModePossibilities       = Single,
        IsAimedFirearm              = true,
        Ranged                      = true,
        AmmoType                    = {g['ammo']},
        AmmoBox                     = {g['box']},
        ClipSize                    = {g['shots']},
        MaxAmmo                     = {g['shots']},
        Reloadtime                  = 30,
        WeaponReloadType            = revolver,
        HaveChamber                 = false,
        ManuallyRemoveSpentRounds   = true,
        UseEndurance                = false,
        MinimumSwingtime            = 0.5,
        Swingtime                   = 0.5,
        SwingAmountBeforeImpact     = 0.0,
        Icon                        = GunsOfTien_{gun},
        RunAnim                     = Run_Weapon2,
        SwingAnim                   = Handgun,
        WeaponSprite                = {MODULE}.{gun},
        AimReleaseSound             = {g['snd']}AimRelease,
        BreakSound                  = {g['snd']}Break,
        BringToBearSound            = {g['snd']}BringToBear,
        ClickSound                  = {g['snd']}Jam,
        DropSound                   = {g['snd']}Drop,
        EjectAmmoStartSound         = {g['snd']}EjectAmmoStart,
        EjectAmmoSound              = {g['snd']}EjectAmmo,
        EjectAmmoStopSound          = {g['snd']}EjectAmmoStop,
        EquipSound                  = {g['snd']}Equip,
        HitSound                    = BulletImpact,
        ImpactSound                 = null,
        InsertAmmoStartSound        = {g['snd']}InsertAmmoStart,
        InsertAmmoSound             = {g['snd']}InsertAmmo,
        InsertAmmoStopSound         = {g['snd']}InsertAmmoStop,
        ShellFallSound              = {g['snd']}CartridgeFall,
        SwingSound                  = {g['shot']},
        UnequipSound                = {g['snd']}UnEquip,
        SoundGain                   = 1.5,
        SoundRadius                 = {g['radius']},
        SoundVolume                 = {g['volume']},
        NPCSoundBoost               = 1.5,
        MuzzleFlashModelKey         = {g['flash']},
        SplatBloodOnNoDeath         = true,
        SplatNumber                 = {g['splat']},
        SplatSize                   = {g['splat']},
        KnockBackOnNoDeath          = true,
        OnCreate                    = MarzGuns_OnCreate.AttachParts,
{lines}
    }}
""")
        fixing.append(f"""    fixing Fix {gun} {{
        Require = {MODULE}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""")
        names[f'{MODULE}.{gun}'] = g['name']
    # HKS's two loaders for the gun, as GoM's 38357SpeedLoader6 (its item, weight and floor pose)
    for loader, ammo, shots, guns, label in (
            (SP101_357_LOADER, 'swmg:bullet_357', 5, ('SP101_2', 'SP101_3'), '5Rds .38 Special/.357 Magnum Speedloader'),
            (SP101_22_LOADER, 'gunsoftien:bullet_22lr', 6, ('SP101_22',), '6Rds .22 LR Speedloader')):
        models.append(f"""
    model {loader} {{
        mesh     = weapons/magazines/GunsOfTien_SP101_loaders|{loader},
        texture  = {tex}/{loader},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
        items.append(magazine_item(loader, ammo, shots, [f'{MODULE}.{g}' for g in guns], 'pistolmagazine', '0.05'))
        names[f'{MODULE}.{loader}'] = label
    for part, name in ((models, 'models'), (items, 'items'), (fixing, 'fixing')):
        write(f'scripts/GunsOfTien/{name}_sp101.txt', ''.join(part) + "}\n")
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


def magazine_item(name, ammo, rounds, guns, tag, weight, module=MODULE):
    """A magazine or speedloader item as GoM writes its own."""
    return f"""
    item {name} {{
        AmmoType         = {ammo},
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = {module}_{name},
        ItemType         = base:weaponpart,
        MaxAmmo          = {rounds},
        MountOn          = {';'.join(guns)},
        PartType         = Clip,
        Tags             = base:hasmetal;base:{tag},
        Weight           = {weight},
        WeightModifier   = {weight},
        StaticModel      = {module}.{name},
        WorldStaticModel = {module}.{name},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""


# 10/22 Carbine and International (user, 2026-12-22, with the SP101; meshes and points: scripts/build_ruger1022.py, icons:
# scripts/make_2026_12_22_art.py, registries: shared/GunsOfTien/R1022.lua, coverage: docs/ruger1022_coverage.md). The .22
# rifle of 1964: GoM's Mini-14 item copied from GoM's own script at every run (the same maker's semi-automatic layout:
# its handling sounds, reload type, top rail and optics) with a .22's numbers, between Post-93's HK416 .22 (9": 0.3-0.6,
# crit 25) and SV-99 (bolt action: 0.35-0.65, crit 30, hit 60): 0.33-0.63, crit 27 x3.0, hit 57, aim 28, recoil 6,
# range 28; 2.2 for 5 lb; sound 57 / 16 (sound_model.py's formula, .22 LR from 18.5"). The International (1966-69) is
# the same rifle in a full-length stock and plays the same (the user picked it knowing that).
# Magazines: the 10-round rotary, a 25 and a 30 of the 1980s; Ruger's own BX-25 (2011) is Post-93's
# (gen_post93_guns.py bx25()). `rail_up` and `scope`: GoM's rail on the tip-off base both photographed rifles wear, the
# scope over it as on GoM's Mini-14.
R1022_POINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ruger1022_points.json')
R1022_GUNS = {'R1022': '10/22 Carbine', 'R1022INTL': '10/22 International Rifle'}
R1022_MAGS = [('22LRMagazine10_R1022', 10, '0.05', '10/22 10Rds .22 LR Magazine'),
              ('22LRMagazine25_R1022', 25, '0.1', '10/22 25Rds .22 LR Magazine'),
              ('22LRMagazine30_R1022', 30, '0.1', '10/22 30Rds .22 LR Magazine')]
GOM_MINI14_MAG_PROP2 = {'offset': [0.0259, 0.0852, -0.0075], 'rotate': [-87.6135, 14.7051, -90.4939]}
GOM_MINI14_MAG10_BOUNDS = ([-0.0058, -0.0209, -0.0344], [0.0059, 0.0184, -0.0004])      # GoM's 10, game frame


def r1022_mag_model(name, mesh, texture, bounds):
    """A 10/22 magazine: its top held where GoM's Mini-14 10-round one is (the longer ones hang lower, as GoM's do)."""
    top = ([bounds['min'][0], -0.0124, -0.0186], [bounds['max'][0], 0.0124, bounds['max'][2]])  # the rotary's block
    return f"""
    model {name} {{
        mesh     = weapons/magazines/{mesh}|{name},
        texture  = weapons/{texture},
        cullFace = None,
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
{m249_attachment('Bip01_Prop2', prop2_moved(GOM_MINI14_MAG_PROP2, GOM_MINI14_MAG10_BOUNDS, top))}    }}
"""


def ruger1022():
    import re
    allpts = json.load(open(R1022_POINTS))
    rel = 'scripts/MarzWeapons/items/weapons/semi_rifles.txt'
    path = next(os.path.join(r, rel) for r in gom_data.GOM if os.path.isfile(os.path.join(r, rel)))
    gom = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    a = gom.index('    item MINI_14 {')
    mini = gom[a:gom.index('\n    }\n', a) + 7]
    w = "        ModelWeaponPart             = "
    models, items, fixing = [f"module {MODULE} {{\n"], [f"module {MODULE} {{\n"], ["module Base {\n"]
    names_path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(names_path))
    for gun, label in R1022_GUNS.items():
        pts = {k: v for k, v in allpts[gun].items() if k != 'scope_base_top'}
        x, y, z = allpts[gun]['scope_base_top']['offset']
        pts['rail_up'] = dict(offset=[x, y, z], rotate=[0.0, 0.0, 0.0])
        pts['scope'] = dict(offset=[x, y + 0.0024, z + 0.0034], rotate=[0.0, 0.0, 0.0])
        att = ''.join(m249_attachment(n, pt) for n, pt in pts.items())
        models.append(f"""
    model {gun} {{
        mesh     = weapons/firearms/GunsOfTien_{gun}|{gun}_BODY,
        texture  = weapons/GunsOfTien/{gun},
        cullFace = None,
{att}    }}

    model {gun}_BOLT {{
        mesh     = weapons/firearms/GunsOfTien_{gun}|{gun}_BOLT,
        texture  = weapons/GunsOfTien/{gun},
        cullFace = None,
    }}
""")
        rep = {'MinDamage': '0.33', 'MaxDamage': '0.63', 'CriticalChance': '27.0', 'CritDmgMultiplier': '3.0',
               'HitChance': '57', 'Aimingtime': '28', 'RecoilDelay': '6', 'MaxRange': '28.0',
               'MinSightRange': str(SIGHT['R1022'][0]), 'MaxSightRange': str(SIGHT['R1022'][1]), 'JamGunChance': '0.8',
               'PushBackMod': '0.15', 'StopPower': '0.6', 'DoorDamage': '2', 'Weight': '2.2', 'MetalValue': '30.0',
               'AmmoType': 'gunsoftien:bullet_22lr', 'AmmoBox': Q22['box'],
               'MagazineType': f'{MODULE}.{R1022_MAGS[0][0]}', 'MaxAmmo': '10', 'Icon': f'{MODULE}_{gun}',
               'WeaponSprite': f'{MODULE}.{gun}', 'SwingSound': 'GunsOfTien_22LRShoot', 'SoundGain': '1.5',
               'SoundRadius': '57', 'SoundVolume': '16', 'MuzzleFlashModelKey': 'muzzle_flash_handgun02',
               'SplatNumber': '2', 'SplatSize': '2'}
        item = mini
        for k, v in rep.items():
            item, n = re.subn(r'(\n        %s\s*=\s*)[^,\n]+,' % re.escape(k), lambda m: m.group(1) + v + ',', item)
            assert n == 1, k
        item = item.replace('    item MINI_14 {', f'    item {gun} {{')
        keep = [l for l in item.split('\n') if 'ModelWeaponPart' in l and l.split()[-1] in ('rail_up,', 'scope,')]
        assert len(keep) == 15, len(keep)
        lines = [f"{w}MarzGuns.Bolt_Lock {MODULE}.{gun}_BOLT bolt_lock bolt_lock,",
                 f"{w}MarzGuns.Bolt_Fired {MODULE}.{gun}_BOLT bolt_fired bolt_fired,"]
        lines += [f"{w}{MODULE}.{m[0]} {MODULE}.{m[0]} magazine magazine," for m in R1022_MAGS] + keep
        item = '\n'.join(l for l in item.split('\n') if 'ModelWeaponPart' not in l)
        item = item.replace('        KnockBackOnNoDeath', '\n'.join(lines) + '\n        KnockBackOnNoDeath', 1)
        assert item.count('ModelWeaponPart') == len(lines), 'KnockBackOnNoDeath'
        items.append('\n' + re.sub(r'\n(\s*\n)+', '\n', item))
        fixing.append(f"""    fixing Fix {gun} {{
        Require = {MODULE}.{gun},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""")
        names[f'{MODULE}.{gun}'] = label
    for mag, rounds, weight, label in R1022_MAGS:
        models.append(r1022_mag_model(mag, 'GunsOfTien_R1022_magazines', 'GunsOfTien/22LRMagazines_R1022',
                                      allpts['_bounds'][mag]))
        items.append(magazine_item(mag, 'gunsoftien:bullet_22lr', rounds, [f'{MODULE}.{g}' for g in R1022_GUNS],
                                   'riflemagazine', weight))
        names[f'{MODULE}.{mag}'] = label
    for part, name in ((models, 'models'), (items, 'items'), (fixing, 'fixing')):
        write(f'scripts/GunsOfTien/{name}_ruger1022.txt', ''.join(part) + "}\n")
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    items()
    models()
    recipes()
    translations()
    ammo_57x28()
    nato762_mount()
    ammo_22lr()
    ammo_762x25_9x18()
    p90()
    ammomaker()
    ammomaker_part_cartons()
    hot_brass_ammo_crafting()
    lasers()
    sawn_stocks()
    smg_suppressor()
    muzzle_devices()
    cheekpads()
    round_holders()
    butt_pads()
    stanag_got()
    m249()
    belt_links()
    uzi()
    tmp()
    skorpion()
    sr25()
    aug()
    glock21()
    ppk()
    tt33()
    makarov()
    colt635()
    ac556()
    m3()
    galil()
    pkm()
    kiparis()
    new_smgs()
    aps()
    sp101()
    ruger1022()
    ppsh41()
    rpk()
    rpd()
    svu()
    charging_handles()
    gom_name_overrides()
    one_hand()
    fixed_bayonets()
    mini14_drum()
    print('written under', os.path.normpath(ROOT))
