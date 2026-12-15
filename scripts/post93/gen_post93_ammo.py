"""Writes the ammunition scripts and their translations of GoM Extension: Guns of Tien - Post-93.

Run: python3 scripts/post93/gen_post93_ammo.py. The table below is the one source of truth; registries.lua and the Lua
profiles use the same full types. Gun items and their names are written elsewhere (gen_post93_guns.py).
"""
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Contents', 'mods',
                    'GoMExtensionGunsOfTienPost93', '42', 'media')
MODULE = 'GunsOfTienPost93'
ART = 'GunsOfTienPost93_'

# Real cartridge weights: 4.6x30 about 6.6 g, 5.7x28 about 6.0 g, on GoM's scale (AmmoPatch.lua: about 0.0007 a
# gram, e.g. 5.56x45 12 g = 0.0085, 7.62x51 24.5 g = 0.0165; user, 2026-11-11, from a player's real-weight table).
# 50-round boxes, as both are sold.
CALIBRES = {
    '46x30': dict(name='4.6x30mm', weight='0.0046', mesh='46x30_Round'),
    '57x28': dict(name='5.7x28mm', weight='0.0042', mesh='57x28_Round'),
    # the main mod's calibre (gen_scripts.py ammo_762x25_9x18: 10.6 g, GoM's 5.7x28 mesh at 0.0129); its hollow
    # point is ours (user, 2026-11-25: "Then include them in post 1993", no date found for one before 1993)
    '762x25': dict(name='7.62x25mm Tokarev', weight='0.0074', mesh='57x28_Round', scale='0.0129'),
    # the main mod's 9x18 (gen_scripts.py: 10.0 g, GoM's 9x19 mesh at 0.0135)
    '9x18': dict(name='9x18mm Makarov', weight='0.007', mesh='9x19_Round', scale='0.0135'),
    # Guns of Marz's calibres, with its boxes, their weights and meshes (the main mod's gen_scripts.py CALIBRES); the
    # special rounds audit's later loads (2026-11-25, TODO.md)
    '762x54': dict(name='7.62x54mmR', weight='0.016', mesh='762x54_Round', per_box=20, box_w='0.288', carton_w='2.765',
                   crate_w='8.848', box_mesh='WorldItems/RifleAmmoBox', box_scale='0.6'),
    '545x39': dict(name='5.45x39mm', weight='0.007', mesh='545x39_Round', per_box=20, box_w='0.126', carton_w='1.21',
                   crate_w='3.872', box_mesh='WorldItems/RifleAmmoBox', box_scale='0.6'),
    '762x39': dict(name='7.62x39mm', weight='0.012', mesh='762x39_Round', per_box=20, box_w='0.216', carton_w='2.074',
                   crate_w='6.637', box_mesh='WorldItems/RifleAmmoBox', box_scale='0.6'),
    '3030': dict(name='.30-30', weight='0.015', mesh='3030_Round', per_box=20, box_w='0.27', carton_w='2.592',
                 crate_w='8.294', box_mesh='WorldItems/RifleAmmoBox', box_scale='0.6'),
    '9x39': dict(name='9x39mm', weight='0.0115', mesh='9x39_Round', per_box=20, box_w='0.207', carton_w='1.987',
                 crate_w='6.358', box_mesh='WorldItems/RifleAmmoBox', box_scale='0.6'),
    '9x19': dict(name='9x19mm', weight='0.009', mesh='9x19_Round', box_w='0.405', carton_w='3.888', crate_w='12.442'),
    '50': dict(name='.50 AE', weight='0.024', mesh='50_Round', per_box=25, box_w='0.54', carton_w='5.184',
               crate_w='16.589'),
    '12Gauge': dict(name='12 Gauge', weight='0.031', mesh='12Gauge_Shell', scale='0.012', per_box=25, box_w='0.698',
                    carton_w='6.701', crate_w='21.443', box_mesh='WorldItems/BoxOfShotGunShells', box_scale='0.6',
                    shell=True),
    # the ASh-12.7's own calibre (2026-12-05): KBP's short 12.7x55mm (PS-12 family, 73 mm long, straight 54.9 mm
    # case), not the VKS's 97 mm STs-130. Weight a guess on GoM's scale: about 53 g (33 g bullet + case and powder;
    # no published cartridge weight found). GoM's .45-70 mesh, the nearest straight rifle case, drawn at 73 / 64.8.
    # 10-round boxes as the real one (user, 2026-12-06: "boxes only contain 10 rounds", "let's make our own model";
    # аш_12_магазин_10_патронов/24.jpg: kraft card opening at the top, ten upright in a 2 x 5 divider), our own model
    # (build_127x55_box.py, at the gun's scale, so no model scale) resting on the floor by its bounds as the main
    # mod's link boxes; prints and icons make_127x55_art.py.
    '127x55': dict(name='12.7x55mm', weight='0.037', mesh='4570_Round', scale='0.0169', per_box=10,
                   box_mesh='weapons/parts/GunsOfTienPost93_127x55_Box|GunsOfTienPost93_127x55_Box',
                   box_bounds='127x55_box_bounds.json'),
    # the M7's / M250's calibre (2026-12-14): 6.8x51mm (.277 Fury), the 7.62x51's case length and diameter (51.2 mm
    # case, 71.8 mm long), so GoM's 7.62x51 mesh and its rifle box of 20. Weight (user, 2026-12-14: "for crafting and
    # weight and other properties, make it smaller than 7.62 counterpart, but bigger/heavier than the smaller
    # rounds"): 0.015, under the 7.62x51's 0.0165 and over the 7.62x39's 0.012 (no published cartridge weight found;
    # a 135 gr bullet in the .308's case comes to about 23.7 g against 24.5). Art: make_68x51_art.py.
    '68x51': dict(name='6.8x51mm', weight='0.015', mesh='762x51_Round', per_box=20,
                  box_mesh='WorldItems/RifleAmmoBox', box_scale='0.6'),
    # the VKS's calibre (2026-12-15): the long 12.7x55mm STs-130 (97 mm; the ASh-12's PS-12 family shares its case
    # but is 73 mm long, so a family of its own: neither gun takes the other's rounds). Weight a guess: about 85 g
    # (a 59-76 g bullet in the PS-12's case; no published cartridge weight found). GoM's 7.62x51 mesh drawn to 97 mm
    # (71.1 mm at 0.015: 16 mm across, the real case about 15.6; its neck is a stand-in, the real case is straight).
    # Boxes of 5 as the real hinged plastic case (вкс_выхлоп_вид_сверху/18, /26: five rounds lying in ribbed slots),
    # our own model (build_sts130_box.py) resting on the floor by its bounds; art make_sts130_art.py.
    '127x55STs': dict(name='12.7x55mm', weight='0.06', mesh='762x51_Round', scale='0.0205', per_box=5,
                      box_mesh='weapons/parts/GunsOfTienPost93_STs130_Box|GunsOfTienPost93_STs130_Box',
                      box_bounds='sts130_box_bounds.json'),
}
ROUNDS_PER_BOX, BOXES_PER_CARTON, CARTONS_PER_CRATE = 50, 12, 4


def packed_weights(round_w, per_box=ROUNDS_PER_BOX):
    """GoM's packing bonus (its ammo_boxes.txt): a box weighs 0.9 of its rounds, a carton 0.8 of its boxes and a
    crate 0.8 of its cartons, each rounded to 3 decimals from the rounded step before, so every step down is lighter
    per round (user, 2026-10-25: packing must always pay)."""
    box = round(float(round_w) * per_box * 0.9, 3)
    carton = round(box * BOXES_PER_CARTON * 0.8, 3)
    crate = round(carton * CARTONS_PER_CRATE * 0.8, 3)
    return dict(box_w=f"{box:g}", carton_w=f"{carton:g}", crate_w=f"{crate:g}")


for _c in CALIBRES.values():
    for _k, _v in packed_weights(_c['weight'], _c.get('per_box', ROUNDS_PER_BOX)).items():
        _c.setdefault(_k, _v)                 # GoM's calibres keep GoM's own box weights

# (calibre, item suffix ('' = the standard round), art suffix, ammo type id, English variant name)
# 5.7x28mm SS190 (GunsOfTienPost93.57x28_Bullet / _Box / _Carton / _Crate) moved to the main mod on 2026-11-03 for its
# P90 with the ring sight, under the same IDs (the main mod's gen_scripts.py ammo_57x28()); its two other loads stay.
ROUNDS = [
    ('46x30', '', 'DM11', 'bullet_46x30', 'DM11'),
    ('46x30', '_Subsonic', 'SS', 'bullet_46x30_subsonic', 'Subsonic'),
    ('57x28', '_SB193', 'SB193', 'bullet_57x28_sb193', 'SB193'),
    ('57x28', '_SS197SR', 'SS197SR', 'bullet_57x28_ss197sr', 'SS197SR'),
    ('762x25', '_HollowPoint', 'HP', 'bullet_762x25_hollow_point', 'Hollow Point'),
    # Special rounds audit (2026-11-25): later or undated loads (TODO.md "Special rounds audit")
    ('46x30', '_DM21', 'DM21', 'bullet_46x30_dm21', 'DM21'),
    ('9x18', '_PMM', 'PMM', 'bullet_9x18_pmm', 'PMM'),
    ('9x18', '_RG028', 'RG028', 'bullet_9x18_rg028', 'RG028'),
    ('762x54', '_SP', 'SP', 'bullet_762x54_sp', 'Soft Point'),
    ('762x54', '_7N13', '7N13', 'bullet_762x54_7n13', '7N13'),
    ('545x39', '_7N22', '7N22', 'bullet_545x39_7n22', '7N22'),
    ('9x19', '_7N21', '7N21', 'bullet_9x19_7n21', '7N21'),
    ('762x39', '_HollowPoint', 'HP', 'bullet_762x39_hollow_point', 'Hollow Point'),
    ('3030', '_FTX', 'FTX', 'bullet_3030_ftx', 'FTX'),
    ('50', '_HollowPoint', 'HP', 'bullet_50_hollow_point', 'Hollow Point'),
    ('12Gauge', '_DragonsBreath', 'DragonsBreath', 'shell_12g_dragons_breath', "Dragon's Breath"),
    ('9x39', '_PAB9', 'PAB9', 'bullet_9x39_pab9', 'PAB-9'),
    # 12.7x55mm for the ASh-12.7 (2026-12-05; user: "only do ash 12 for now"): the PS-12 family (Wikipedia's
    # 12.7x55mm STs-130 page; Modern Firearms' ASh-12.7 page lists the same four loads without names)
    ('127x55', '', 'PS12', 'bullet_127x55', 'PS-12'),
    ('127x55', '_PS12A', 'PS12A', 'bullet_127x55_ps12a', 'PS-12A'),
    ('127x55', '_PS12B', 'PS12B', 'bullet_127x55_ps12b', 'PS-12B'),
    ('127x55', '_PD12', 'PD12', 'bullet_127x55_pd12', 'PD-12'),
    # 6.8x51mm for the M7 / M8 / M250s (2026-12-14): SIG's brass-cased 135 gr ball the plain round, the steel-based
    # hybrid case load, an armour piercing load (no real designation claimed) and SIG's 150 gr bonded hunting load
    ('68x51', '', 'FMJ', 'bullet_68x51', 'FMJ'),
    ('68x51', '_Hybrid', 'Hybrid', 'bullet_68x51_hybrid', 'Hybrid'),
    ('68x51', '_AP', 'AP', 'bullet_68x51_ap', 'Armor Piercing'),
    ('68x51', '_Hunting', 'Hunting', 'bullet_68x51_hunting', 'Hunting'),
    # 12.7x55mm STs-130 for the VKS (2026-12-15): the standard round and the sniper (PT), solid bronze sniper (PT2)
    # and higher-penetration (VPS) loads (ru.wikipedia "ВССК «Выхлоп»", Wikipedia "12.7x55mm STs-130"; labelled
    # photo всск_выхлоп_магазин/19); the U / PU training rounds are left out (nothing to do in game)
    ('127x55STs', '', 'STs130', 'bullet_127x55sts', 'STs-130'),
    ('127x55STs', '_PT', 'PT', 'bullet_127x55sts_pt', 'STs-130PT'),
    ('127x55STs', '_PT2', 'PT2', 'bullet_127x55sts_pt2', 'STs-130PT2'),
    ('127x55STs', '_VPS', 'VPS', 'bullet_127x55sts_vps', 'STs-130VPS'),
]

# GoM's naming, a real load name followed by its use in parentheses (as GoM's 'MKI Suppressor (5.56mm Rifles)').
USAGE = {'_PS12A': 'Light Bullet', '_PS12B': 'Armor Piercing', '_PD12': 'Duplex',
         '_PT': 'Sniper', '_PT2': 'Solid Bronze', '_VPS': 'Armor Piercing',
'_SB193': 'Subsonic', '_SS197SR': 'Hollow Point', '_RG028': 'Armor Piercing', '_7N13': 'Armor Piercing',
         '_7N22': 'Armor Piercing', '_7N21': 'Armor Piercing', '_FTX': 'Polymer Tip', '_DragonsBreath': 'Incendiary', '_PAB9': 'Armor Piercing'}


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w') as f:
        f.write(text)


def names(cal, suffix, art):
    tail = suffix if suffix else ''
    kind = 'Shell' if CALIBRES[cal].get('shell') else 'Bullet'
    return dict(round=f"{cal}_{kind}{tail}", box=f"{cal}_Box{tail}", carton=f"{cal}_Carton{tail}",
                crate=f"{cal}_Crate{tail}", round_art=f"{ART}{cal}_{'Shell' if kind == 'Shell' else 'Round'}_{art}", box_art=f"{ART}{cal}_Box_{art}")


def items():
    out = [f"module {MODULE} {{\n    imports {{ Base }}\n"]
    for cal, suffix, art, ammo_id, _ in ROUNDS:
        c, n = CALIBRES[cal], names(cal, suffix, art)
        per, shell = c.get('per_box', ROUNDS_PER_BOX), c.get('shell')
        sounds = ('BoxOfShellsPlaceAll', 'BoxOfShellsPlaceOne') if shell else ('BoxOfRoundsPlaceAll', 'BoxOfRoundsPlaceOne')
        out.append(f"""
    item {n['round']} {{
        DisplayCategory  = Ammo,
        ItemType         = base:normal,
        Weight           = {c['weight']},
        Icon             = {n['round_art']},
        count            = {6 if shell else 5},
        MetalValue       = 1.0,
        WorldStaticModel = {MODULE}.{n['round_art']},
        Tags             = {'base:ammo;base:shotgunshell' if shell else 'base:ammo'},
        AmmoType         = gunsoftienpost93:{ammo_id},
    }}

    item {n['box']} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {c['box_w']},
        Icon               = {n['box_art']},
        MetalValue         = {dict({5: '10.0', 10: '20.0', 20: '40.0', 25: '24.0'}).get(per, '30.0')},
        PlaceMultipleSound = {sounds[0]},
        PlaceOneSound      = {sounds[1]},
        StaticModel        = {MODULE}.{n['box_art']},
        WorldStaticModel   = {MODULE}.{n['box_art']},
        DoubleClickRecipe  = GunsOfTienPost93_OpenBoxOf{per}Bullets,
        Tags               = base:hasmetal;base:ignorezombiedensity;base:ammo;gunsoftienpost93:ammobox{per};gunsoftienpost93:ammobox,
    }}

    item {n['carton']} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {c['carton_w']},
        Icon               = Parcel_Medium_Ammo,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = Parcel_Ammo_Medium,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftienpost93:ammocarton,
        DoubleClickRecipe  = GunsOfTienPost93_OpenCartonOfBoxesOfAmmo,
    }}

    item {n['crate']} {{
        DisplayCategory    = Ammo,
        ItemType           = base:normal,
        Weight             = {c['crate_w']},
        Icon               = Ammo_Crate,
        AlwaysWelcomeGift  = true,
        MetalValue         = 400.0,
        PlaceMultipleSound = BoxOfRoundsPlaceAll,
        PlaceOneSound      = BoxOfRoundsPlaceOne,
        WorldStaticModel   = MarzGuns.Ammo_Crate,
        Tags               = base:hasmetal;base:ignorezombiedensity;gunsoftienpost93:ammocrate,
        DoubleClickRecipe  = GunsOfTienPost93_OpenCrateOfBoxesOfAmmo,
    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTienPost93/items_ammo.txt', ''.join(out))


def box_placement(c):
    """A vanilla box mesh's scale; our own box model (drawn at scale) rests on the floor by its bounds instead: the
    main mod's floor_point (gen_scripts.py), GoM's floor rotation for parts, which stands it on its +x."""
    if 'box_bounds' not in c:
        return f"        scale   = {c.get('box_scale', '0.4')},\n"
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), c['box_bounds'])
    bounds = next(iter(json.load(open(path)).values()))
    (x0, y0, z0), (x1, y1, z1) = bounds['min'], bounds['max']
    return (f"        attachment world {{ offset = {x0:.4f} {(y0 + y1) / 2:.4f} {(z0 + z1) / 2:.4f}, "
            f"rotate = 90.0000 0.0000 -90.0000, }}\n")


def models():
    out = [f"module {MODULE} {{\n"]
    for cal, suffix, art, _, _ in ROUNDS:
        c, n = CALIBRES[cal], names(cal, suffix, art)
        out.append(f"""
    model {n['round_art']} {{
        mesh    = Worlditems/Ammunition/Rounds|{c['mesh']},
        texture = worlditems/GunsOfTienPost93/Rounds/{n['round_art']},
        scale   = {c.get('scale', '0.015')},
    }}

    model {n['box_art']} {{
        mesh    = {c.get('box_mesh', 'WorldItems/HandGunAmmoBox')},
        texture = worlditems/GunsOfTienPost93/Boxes/{n['box_art']},
{box_placement(c)}    }}
""")
    out.append("}\n")
    write('scripts/GunsOfTienPost93/models_ammo.txt', ''.join(out))


BOX_SIZES = (5, 10, 20, 25, 50)


def box_recipes(per, action, rows, q, mapper):
    return f"""
    craftRecipe GunsOfTienPost93_OpenBoxOf{per}Bullets {{
        timedAction = {action},
        time        = 15,
        category    = Packing,
        recipeGroup = OpenBox,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneInDark;CanBeDoneWhileWalking,
        inputs {{
            item 1 tags[gunsoftienpost93:ammobox{per}] mappers[ammoType] flags[Prop2;AllowFavorite;InheritFavorite],
        }}
        outputs {{
            item {per} mapper:ammoType,
        }}
        itemMapper ammoType {{
{mapper([(q(n['round']), q(n['box'])) for n in rows])}        }}
    }}

    craftRecipe GunsOfTienPost93_Place{per}BulletsInBox {{
        timedAction = PlaceAmmoInBox,
        time        = 15,
        category    = Packing,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneWhileWalking,
        inputs {{
            item {per} [{';'.join(q(n['round']) for n in rows)}] mappers[ammoType] flags[AllowFavorite;InheritFavorite;IsExclusive],
        }}
        outputs {{
            item 1 mapper:ammoType,
        }}
        itemMapper ammoType {{
{mapper([(q(n['box']), q(n['round'])) for n in rows])}        }}
    }}
"""


def recipes():
    def mapper(pairs):
        width = max(len(a) for a, _ in pairs)
        return ''.join(f"            {a.ljust(width)} = {b},\n" for a, b in pairs)

    rows = [names(cal, suffix, art) for cal, suffix, art, _, _ in ROUNDS]
    q = lambda name: f"{MODULE}.{name}"
    out = ["module Base {\n"]
    # one open / pack pair per box size (GoM's boxes: 20 rifle rounds, 25 shells or .50 AE, 50 pistol rounds; 10 the
    # 12.7x55's, 5 the STs-130's)
    for per in BOX_SIZES:
        sized = [names(cal, suffix, art) for cal, suffix, art, _, _ in ROUNDS
                 if CALIBRES[cal].get('per_box', ROUNDS_PER_BOX) == per]
        action = 'OpenShellsBox' if any(CALIBRES[cal].get('shell') for cal, *_ in ROUNDS
                                         if CALIBRES[cal].get('per_box', ROUNDS_PER_BOX) == per) else 'OpenAmmoBox'
        out.append(box_recipes(per, action, sized, q, mapper))
    for name, action, time, tags, tag, count, pairs, opening in (
            ('GunsOfTienPost93_OpenCartonOfBoxesOfAmmo', 'UnPackBox', 50, 'InHandCraft;CanBeDoneInDark',
             'gunsoftienpost93:ammocarton', 12, [(q(n['box']), q(n['carton'])) for n in rows], True),
            ('GunsOfTienPost93_PlaceBoxesOfAmmoInCarton', 'PackingBox', 50, 'InHandCraft', 'gunsoftienpost93:ammobox',
             12, [(q(n['carton']), q(n['box'])) for n in rows], False),
            ('GunsOfTienPost93_OpenCrateOfBoxesOfAmmo', 'UnPackBox', 100, 'InHandCraft;CanBeDoneInDark',
             'gunsoftienpost93:ammocrate', 4, [(q(n['carton']), q(n['crate'])) for n in rows], True),
            ('GunsOfTienPost93_PlaceBoxesOfAmmoInCrates', 'PackingBox', 100, 'InHandCraft',
             'gunsoftienpost93:ammocarton', 4, [(q(n['crate']), q(n['carton'])) for n in rows], False)):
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
    write('scripts/GunsOfTienPost93/recipes_ammo.txt', ''.join(out))


def translations():
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/ItemName.json')
    item_names = json.load(open(path)) if os.path.exists(path) else {}
    for cal, suffix, art, _, label in ROUNDS:
        c, n = CALIBRES[cal], names(cal, suffix, art)
        use = f" ({USAGE[suffix]})" if suffix in USAGE else ""
        item_names[q_full(n['round'])] = f"{c['name']} {label} {'Shell' if c.get('shell') else 'Round'}{use}"
        item_names[q_full(n['box'])] = f"{c['name']} {label} Box{use}"
        item_names[q_full(n['carton'])] = f"Carton of {c['name']} {label} Boxes{use}"
        item_names[q_full(n['crate'])] = f"Crate of {c['name']} {label} Boxes{use}"
    for moved in ('57x28_Bullet', '57x28_Box', '57x28_Carton', '57x28_Crate'):      # named by the main mod now
        item_names.pop(q_full(moved), None)
    write('lua/shared/Translate/EN/ItemName.json', json.dumps(item_names, indent=2, ensure_ascii=False) + '\n')

    path = os.path.join(ROOT, 'lua/shared/Translate/EN/Recipes.json')
    recipe_names = json.load(open(path)) if os.path.exists(path) else {}
    for per in BOX_SIZES:
        recipe_names[f'GunsOfTienPost93_OpenBoxOf{per}Bullets'] = f'Open Box ({per} Bullets)'
        recipe_names[f'GunsOfTienPost93_Place{per}BulletsInBox'] = f'Pack Ammo in Box ({per} Bullets)'
    recipe_names.update({
        'GunsOfTienPost93_OpenCartonOfBoxesOfAmmo': 'Open Carton of Ammo Boxes',
        'GunsOfTienPost93_PlaceBoxesOfAmmoInCarton': 'Place Ammo Boxes in Carton',
        'GunsOfTienPost93_OpenCrateOfBoxesOfAmmo': 'Open Crate of Ammo Boxes',
        'GunsOfTienPost93_PlaceBoxesOfAmmoInCrates': 'Place Ammo Boxes in Crate',
    })
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(recipe_names, indent=2) + '\n')


AMMOMAKER_TYPES = [
    ('46x30SS', '4.6x30mm SS', '4.6x30mm SS sub sonic round - 2001'),
    ('57x28SS', '5.7x28mm SB193', '5.7x28mm SB193 sub sonic round - 1990s'),
    ('57x28SR', '5.7x28mm SS197SR', '5.7x28mm SS197SR polymer tip round - 2000s'),
    ('762x25TokHP', '7.62x25mm Tokarev HP', '7.62x25mm Tokarev hollow point round'),
    # Special rounds audit (2026-11-25): later or undated loads
    ('46x30DM21', '4.6x30mm DM21', '4.6x30mm DM21 soft core round - 2000s'),
    ('9x18MakPMM', '9x18mm Makarov PMM', '9x18mm Makarov PMM high pressure round - 1990s'),
    ('9x18MakRG028', '9x18mm Makarov RG028', '9x18mm Makarov RG028 armour piercing round'),
    ('762x54RSP', '7.62x54mmR SP', '7.62x54mmR SP soft point hunting round'),
    ('762x54R7N13', '7.62x54mmR 7N13', '7.62x54mmR 7N13 steel core round - 1990s'),
    ('545x39_7N22', '5.45x39mm 7N22', '5.45x39mm 7N22 armour piercing round - 1998'),
    ('9x19Para7N21', '9mm Luger 7N21', '9mm Luger 7N21 armour piercing high pressure round'),
    ('762x39HP', '7.62x39mm HP', '7.62x39mm HP hollow point round - 1990s'),
    ('3030WinFTX', '.30-30 Winchester FTX', '.30-30 Winchester FTX polymer tip round - 2005'),
    ('50AEHP', '.50 AE HP', '.50 Action Express HP hollow point round'),
    ('12DragonsBreath', "12 bore dragon's breath", "12 bore dragon's breath (aka. 12-gauge) - 18.5mm"),
    ('9x39PAB9', '9x39mm PAB-9', '9x39mm PAB-9 armour piercing round - 1995'),
    # the plain PS-12 is Ammo Maker's own 127x55 type
    ('127x55PS12A', '12.7x55mm PS-12A', '12.7x55mm PS-12A light supersonic round - 2011'),
    ('127x55PS12B', '12.7x55mm PS-12B', '12.7x55mm PS-12B armour piercing round - 2011'),
    ('127x55PD12', '12.7x55mm PD-12', '12.7x55mm PD-12 two-bullet round - 2011'),
    # Ammo Maker has no 6.8x51mm at all: the plain round is a type of ours too (copies of its 762x51NATO)
    ('68x51', '6.8x51mm', '6.8x51mm full metal jacket round - 2019'),
    ('68x51Hybrid', '6.8x51mm Hybrid', '6.8x51mm hybrid case high pressure round - 2019'),
    ('68x51AP', '6.8x51mm AP', '6.8x51mm armour piercing round'),
    ('68x51Hunting', '6.8x51mm Hunting', '6.8x51mm bonded hunting round - 2020s'),
    # Ammo Maker has no STs-130 (its 127x55 is the short PS-12): every load a type of ours
    ('127x55STs130', '12.7x55mm STs-130', '12.7x55mm STs-130 heavy subsonic sniper round - 2002'),
    ('127x55STs130PT', '12.7x55mm STs-130PT', '12.7x55mm STs-130PT sniper round - 2002'),
    ('127x55STs130PT2', '12.7x55mm STs-130PT2', '12.7x55mm STs-130PT2 solid bronze sniper round'),
    ('127x55STs130VPS', '12.7x55mm STs-130VPS', '12.7x55mm STs-130VPS armour piercing round - 2002'),
]


def ammomaker():
    # Timed actions: the main mod's copies of Ammo Maker's (its scripts/GunsOfTien/timedactions_ammomaker.txt), so
    # these load without Ammo Maker; AmmoMaker.lua hides the recipes then.
    out = ["/* Placeholders Ammo Maker fills from shared/GunsOfTienPost93/AmmoMaker.lua (recipe:Load), hidden without it. */\n\nmodule Base {\n"]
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
    write('scripts/GunsOfTienPost93/recipes_ammomaker.txt', ''.join(out))
    path = os.path.join(ROOT, 'lua/shared/Translate/EN/Recipes.json')
    recipe_names = json.load(open(path))
    tip_path = os.path.join(ROOT, 'lua/shared/Translate/EN/Tooltip.json')
    tooltips = json.load(open(tip_path)) if os.path.exists(tip_path) else {}
    for name, label, desc in AMMOMAKER_TYPES:
        recipe_names[f"Make{name}"] = f"Make {label}"
        recipe_names[f"Produce{name}"] = f"Produce {label}"
        # sentences end with a full stop (user, 2026-10-19), unlike Ammo Maker's own recipe tooltips
        tooltips[f"Tooltip_Recipe_Make{name}"] = f"Assemble {desc}."
        tooltips[f"Tooltip_Recipe_Produce{name}"] = f"Assemble {label} rounds with reloading press."
    write('lua/shared/Translate/EN/Recipes.json', json.dumps(recipe_names, indent=2) + '\n')
    write('lua/shared/Translate/EN/Tooltip.json', json.dumps(tooltips, indent=2) + '\n')


# The M250's belt link (2026-12-14; the main mod's belt links, shared/GunsOfTien/BeltLinks.lua, take it through
# shared/GunsOfTienPost93/BeltLinks.lua). The real link's designation was not found (two searches), so it carries
# none. The 6.8x51 has the 7.62x51's case, so the model is the main mod's M13 link and its box (its mesh nodes and
# floor points, read from its generated models_links.txt), in a tan phosphate of its own (make_68x51_art.py);
# box of 100 (one M250 belt). Weight and the links stamped from a small sheet between the main mod's M27 (5.56mm:
# 0.0014, 50) and M13 (7.62mm: 0.003, 40), nearer the M13 (the user's rule for the round, see CALIBRES).
LINK, LINK_BOX, LINK_PER, LINK_W, LINK_MADE = '68x51_Link', 'LinkBox_68x51', 100, 0.0025, 44
MAIN_LINK_MODELS = os.path.join(ROOT, '..', '..', '..', 'GoMExtensionGunsOfTien', '42', 'media', 'scripts',
                                'GunsOfTien', 'models_links.txt')


def belt_link():
    import re
    main = open(MAIN_LINK_MODELS).read()
    world = {node: re.search(r'model %s \{.*?(attachment world \{[^\n]*\})' % node, main, re.S).group(1)
             for node in ('M13_Link', 'LinkBox_M13')}
    write('scripts/GunsOfTienPost93/models_links.txt', f"""module {MODULE} {{

    model {LINK} {{
        mesh     = weapons/parts/GunsOfTien_Links|M13_Link,
        texture  = weapons/GunsOfTienPost93/{LINK},
        {world['M13_Link']}
    }}

    model {LINK_BOX} {{
        mesh     = weapons/parts/GunsOfTien_Links|LinkBox_M13,
        texture  = weapons/GunsOfTienPost93/{LINK_BOX},
        {world['LinkBox_M13']}
    }}
}}
""")
    write('scripts/GunsOfTienPost93/items_links.txt', f"""module {MODULE} {{

    item {LINK} {{
        DisplayCategory  = AmmoParts,
        ItemType         = base:normal,
        Icon             = {ART}{LINK},
        WorldStaticModel = {MODULE}.{LINK},
        Weight           = {LINK_W},
        Tags             = base:hasmetal,
        ToolTip          = Tooltip_Item_{ART}{LINK},
    }}

    item {LINK_BOX} {{
        DisplayCategory  = AmmoParts,
        ItemType         = base:normal,
        Icon             = {ART}{LINK_BOX},
        WorldStaticModel = {MODULE}.{LINK_BOX},
        Weight           = {round(LINK_PER * LINK_W * 0.9, 3)},
        ToolTip          = Tooltip_Item_{ART}{LINK_BOX},
    }}
}}
""")
    write('scripts/GunsOfTienPost93/recipes_links.txt', f"""/* The M250's belt link: open / pack a box, and stamp links from a small sheet of metal (the main mod's link
   recipes; shared/GunsOfTienPost93/BeltLinks.lua hides them with its sandbox option BeltLinks). */

module Base {{

    craftRecipe {ART}Open{LINK_BOX} {{
        timedAction = OpenAmmoBox,
        time        = 15,
        category    = Packing,
        recipeGroup = OpenBox,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneInDark;CanBeDoneWhileWalking,
        inputs {{
            item 1 [{MODULE}.{LINK_BOX}] flags[Prop2;AllowFavorite;InheritFavorite],
        }}
        outputs {{
            item {LINK_PER} {MODULE}.{LINK},
        }}
    }}

    craftRecipe {ART}Pack{LINK_BOX} {{
        timedAction = PlaceAmmoInBox,
        time        = 15,
        category    = Packing,
        canWalk     = true,
        Tags        = InHandCraft;CanBeDoneWhileWalking,
        inputs {{
            item {LINK_PER} [{MODULE}.{LINK}] flags[AllowFavorite;InheritFavorite],
        }}
        outputs {{
            item 1 {MODULE}.{LINK_BOX},
        }}
    }}

    craftRecipe {ART}Make{LINK}s {{
        timedAction   = MakingHammer_Surface,
        time          = 300,
        Tags          = AnySurfaceCraft,
        SkillRequired = MetalWelding:2,
        xpAward       = MetalWelding:5,
        category      = AmmoMakerParts,
        NeedToBeLearn = False,
        ToolTip       = Tooltip_Recipe_{ART}Make{LINK}s,
        inputs {{
            item 1 [Base.SmallSheetMetal],
            item 1 tags[base:sheetmetalsnips] mode:keep flags[MayDegradeLight],
            item 1 tags[base:hammer] mode:keep flags[MayDegradeVeryLight],
            item 1 tags[base:metalworkingpunch] mode:keep flags[MayDegradeLight],
        }}
        outputs {{
            item {LINK_MADE} {MODULE}.{LINK},
        }}
    }}
}}
""")
    link_name, box_name = '6.8mm Belt Link', 'Box of 6.8mm Belt Links'
    for file, entries in (
            ('ItemName.json', {q_full(LINK): link_name, q_full(LINK_BOX): box_name}),
            ('Recipes.json', {f'{ART}Open{LINK_BOX}': f'Open {box_name}', f'{ART}Pack{LINK_BOX}': f'Pack {link_name}s',
                              f'{ART}Make{LINK}s': f'Make {link_name}s'}),
            ('Tooltip.json', {
                f'Tooltip_Item_{ART}{LINK}': "Holds one round in the M250's belt. Filling its belt pouch takes one link "
                                             "per round. Comes out of the gun with its round's casing when fired.",
                f'Tooltip_Item_{ART}{LINK_BOX}': f"{LINK_PER} links, one M250 belt.",
                f'Tooltip_Recipe_{ART}Make{LINK}s': f"Stamp {LINK_MADE} links out of a small sheet of metal."})):
        path = os.path.join(ROOT, 'lua/shared/Translate/EN', file)
        data = json.load(open(path))
        data.update(entries)
        write('lua/shared/Translate/EN/' + file,
              json.dumps(data, indent=2, ensure_ascii=file != 'ItemName.json') + '\n')


# Hot Brass - Ammo Crafting (scripts/hbac.py has how it works; the main mod's gen_scripts.py HBAC_ROUNDS the
# counts' rules). Its own recipes cover the 4.6x30 DM11 and subsonic, SB193 and SS197SR; every other round here.
M = MODULE + '.'
HBAC_ROUNDS = [
    # (round, projectile, projectiles, primer, primers, powder, unless mod id)
    (M + '762x25_Bullet_HollowPoint', '762x39', 1, 'Pistol', 2, 2, None),       # the main mod's Tokarev rounds
    (M + '46x30_Bullet_DM21', '46x30', 1, 'Pistol', 2, 2, None),
    (M + '9x18_Bullet_PMM', '9x19', 1, 'Pistol', 2, 2, None),                  # the 9x19 +P+'s (its PPP recipe)
    (M + '9x18_Bullet_RG028', '9x19', 1, 'Pistol', 1, 1, None),
    (M + '762x54_Bullet_SP', '762x54', 1, 'Rifle', 3, 3, None),
    (M + '762x54_Bullet_7N13', '762x54', 1, 'Rifle', 3, 3, None),
    (M + '545x39_Bullet_7N22', '545x39', 1, 'Rifle', 2, 2, None),
    (M + '9x19_Bullet_7N21', '9x19', 1, 'Pistol', 2, 2, None),                 # a +P+ load
    (M + '762x39_Bullet_HollowPoint', '762x39', 1, 'Rifle', 2, 2, None),
    (M + '3030_Bullet_FTX', '3030', 1, 'Rifle', 3, 3, None),
    (M + '50_Bullet_HollowPoint', '50', 1, 'Pistol', 3, 3, None),
    # Dragon's Breath: vanilla's magnesium shavings (from its magnesium firestarter) where buckshot has nine pellets
    (M + '12Gauge_Shell_DragonsBreath', 'Base.MagnesiumShavings', 9, 'Shotshell', 1, 3, None),
    (M + '9x39_Bullet_PAB9', '9x39', 1, 'Rifle', 2, 1, None),                  # as its SP-6 (a subsonic calibre)
    # 12.7x55mm: no projectile of its own; the .45-70's, the heavy rifle bullet of the case Hot Brass throws for it,
    # .45-70 counts with the subsonic PS-12 and PS-12B a powder less, the duplex PD-12 two projectiles
    (M + '127x55_Bullet', '4570', 1, 'Rifle', 3, 2, None),
    (M + '127x55_Bullet_PS12A', '4570', 1, 'Rifle', 3, 3, None),
    (M + '127x55_Bullet_PS12B', '4570', 1, 'Rifle', 3, 2, None),
    (M + '127x55_Bullet_PD12', '4570', 2, 'Rifle', 3, 2, None),
    # 6.8x51mm: no projectile of its own (.277); the .308's, as its 7.62x51 case; the 7.62x51's counts, the Hybrid's
    # 80,000 psi one powder more (as GoM's overpressured 5.56)
    (M + '68x51_Bullet', '308', 1, 'Rifle', 3, 3, None),
    (M + '68x51_Bullet_Hybrid', '308', 1, 'Rifle', 3, 4, None),
    (M + '68x51_Bullet_AP', '308', 1, 'Rifle', 3, 3, None),
    (M + '68x51_Bullet_Hunting', '308', 1, 'Rifle', 3, 3, None),
    # 12.7x55mm STs-130: the PS-12's counts (the same case, subsonic), the .45-70's bullet
    (M + '127x55STs_Bullet', '4570', 1, 'Rifle', 3, 2, None),
    (M + '127x55STs_Bullet_PT', '4570', 1, 'Rifle', 3, 2, None),
    (M + '127x55STs_Bullet_PT2', '4570', 1, 'Rifle', 3, 2, None),
    (M + '127x55STs_Bullet_VPS', '4570', 1, 'Rifle', 3, 2, None),
]


def hot_brass_ammo_crafting():
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    import hbac
    hbac.generate(ROOT, HBAC_ROUNDS, 'scripts/post93/gen_post93_ammo.py', 'scripts/GunsOfTienPost93/recipes_hbac.txt',
                  'lua/shared/GunsOfTienPost93/HotBrassAmmoCrafting.lua', write)


def q_full(name):
    return f"{MODULE}.{name}"


if __name__ == '__main__':
    items()
    models()
    recipes()
    translations()
    ammomaker()
    belt_link()
    hot_brass_ammo_crafting()
    print('written under', os.path.normpath(ROOT))
