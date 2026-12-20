"""The AR-57 family for gen_post93_guns.py (which calls run(G) with itself, before its translations()): items, models,
repairs and names.

User, 2026-12-20: "let's make a new gun. AR-57 ... does add a usage to 5.7 ammunition"; both uppers (the original
Rhineland Arms / AR57 LLC quad rail of 2008 and Panzer Arms' ULT with its M-LOK handguard, done the PS90's way: no
rails drawn on it, hidden integral rail parts carry GoM's parts), Auto + Single, the magazine well left empty (the
cases drop through it). Four guns were built (two uppers x two barrels); the user kept two: "Drop AR57C and
AR57ULT", so the original with its 12 in barrel and the ULT with 16 in. Both have flip-up sights that fold under any
optic (IronSights.lua; user: "why are there no iron sights?", "if they're foldable, let it fold"). Meshes and points: build_ar57.py. Registries:
shared/GunsOfTienPost93/AR57.lua. FIRST NUMBERS, not played (TODO.md).

A 5.7x28mm blowback upper on an AR-15 lower, fed by the P90's 50-round magazine lying on top. The round's numbers are
the P90 family's by barrel: the 16 in guns the PS90 Carbine's (1.1-1.7, range 40, sound 104 / 30), the 12 in gun
between the P90 TR's 263 mm (1.0-1.5, range 32, 118 / 34) and that (305 mm: 1.0-1.6, range 34, 114 / 33). Handling is
an M4-sized AR's, beside our HK416 (Hit 52, Aiming Time 15 at 3.5): the 5.7 kicks less (RecoilDelay 11, the PS90's)
and the guns are lighter, the ULT ("Ultra Light Tactical") lightest. 900 rounds a minute is the P90's: no published
rate for the full-auto AR57 was found (a guess). Weights: the complete 16 in rifle is 7.45 lb = 3.4 kg (Wikipedia);
the rest are steps down from it, not sourced.
- Original upper: Picatinny rails top, sides and bottom (four hidden integral rail parts): GoM's optics, lights left,
  lasers right, foregrips and bipods below.
- ULT: its top rail, M-LOK elsewhere: optics, lights, lasers and foregrips on hidden parts; no bipod (the only rail
  under it is the short one under the nose).
- GoM's M4 stock on the lower (Gunworks' FoldingStock, as our HK416), the P90's magazine, 5.7x28mm mount device, SP90
  and the main mod's 5.7 muzzle devices (scripts/muzzle_devices.py family "57").
"""
import json
import os

GUNS = {
    'AR57': dict(name='AR-57 PDW', upper='quad', min=1.0, max=1.6, hit=53, aim=16, range=34.0, weight=3.1,
                 radius=114, volume=33, gom='CAMP_CARBINE'),
    'AR57ULTC': dict(name='AR-57 ULT Carbine', upper='ult', min=1.1, max=1.7, hit=54, aim=17, range=40.0, weight=3.0,
                     radius=104, volume=30, gom='M4A1'),
}
MAG = '57x28Magazine50_P90'
FOREGRIPS = ['Stub_Foregrip', 'MKC_Foregrip', 'MK2_Foregrip']
BIPODS = ['Bipod_Deployed', 'Bipod_Folded']
POINTS = ['stock_folded', 'foregrip', 'bipod']


def part_items(gun):
    out = []
    for part, ptype, weight in ((f'{gun}_Integrated_Stock_Folded', 'StockIntegrated', None),
                                (f'{gun}_Integrated_Stock_Deployed', 'StockIntegrated', 0.2),
                                (f'{gun}_Integrated_Rail_Up', 'RailUp', None),
                                (f'{gun}_Integrated_Rail_Down', 'RailDown', None),
                                (f'{gun}_Integrated_Rail_Left', 'RailLeft', None),
                                (f'{gun}_Integrated_Rail_Right', 'RailRight', None)):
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
    return ''.join(out)


def parts(G, gun):
    M, w = G.M, "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,"]
    lines += G.handle_lines(f'{M}.{gun}_HANDLE')
    lines += [f"{w}{M}.{gun}_Integrated_Stock_Folded {M}.{gun}_STOCK stock_folded stock_folded,",
              f"{w}{M}.{gun}_Integrated_Stock_Deployed {M}.{gun}_STOCK stock stock,",
              f"{w}{M}.{MAG} {M}.{MAG} magazine magazine,",
              f"{w}{M}.P90_Muzzle_Mount_Device {M}.P90_Muzzle_Mount_Device canon canon,",
              f"{w}{M}.P90_Suppressor {M}.P90_Suppressor canon canon,"]
    lines += G.MD.model_lines(w, f"{M}.{gun}")
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in G.OPTICS]
    lines += [f"{w}MarzGuns.{g} MarzGuns.{g} foregrip foregrip," for g in FOREGRIPS]
    if GUNS[gun]['upper'] == 'quad':
        lines += [f"{w}MarzGuns.{b} MarzGuns.{b} bipod bipod," for b in BIPODS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in G.LASERS]
    lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
              f"laser_right laser_right," for o in G.LASERS]
    lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in G.LIGHTS]
    return '\n'.join(lines) + '\n'


def item(G, gun):
    M, s = G.M, GUNS[gun]
    lo, hi = G.gom_data.sight(s['gom'])
    return f"""
    item {gun} {{
        MinDamage                    = {s['min']},
        MaxDamage                    = {s['max']},
        CriticalChance               = 20.0,
        AimingPerkCritModifier       = 6,
        CritDmgMultiplier            = 4.0,
        HitChance                    = {s['hit']},
        AimingPerkHitChanceModifier  = 4,
        Aimingtime                   = {s['aim']},
        RecoilDelay                  = 11,
        MaxRange                     = {s['range']},
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {lo},
        MaxSightRange                = {hi},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        ConditionLowerChanceOneIn    = 220,
        StopPower                    = 2.0,
        Weight                       = {s['weight']},
        MetalValue                   = 30.0,
{G.GUN_COMMON}        AmmoType                     = gunsoftienpost93:bullet_57x28,
        AmmoBox                      = {M}.57x28_Box,
        MagazineType                 = {M}.{MAG},
        MaxAmmo                      = 50,
        Reloadtime                   = 28,
        Icon                         = GunsOfTienPost93_{gun},
        WeaponSprite                 = {M}.{gun},
        SoundGain                    = 1.7,
        SoundRadius                  = {s['radius']},
        SoundVolume                  = {s['volume']},
{parts(G, gun)}    }}
"""


def run(G):
    M = G.M
    path = os.path.join(G.ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path, encoding='utf-8'))
    out = [f"module {M} {{\n"]
    for gun in GUNS:
        pts = G.load_points(gun.lower() + '_points.json')
        out.append(G.gun_model(gun, f'GunsOfTienPost93_{gun}', f'{gun}_BODY', pts, POINTS, texture='AR57'))
        # the sights folded (any optic: shared/GunsOfTienPost93/IronSights.lua)
        out.append(G.gun_model(gun + '_FD', f'GunsOfTienPost93_{gun}', f'{gun}_BODY_FD', pts, POINTS, texture='AR57'))
        for node in ('BOLT', 'HANDLE', 'STOCK'):
            out.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_{node},
        texture  = {G.TEX}/AR57,
        cullFace = None,
    }}
""")
    out.append("}\n")
    # the guns keep GoM's M4A1 texture (build_ar57.py paints with its patches)
    text = ''.join(out).replace(f"texture  = {G.TEX}/AR57,", "texture  = weapons/firearms/assault_rifles/M4A1,")
    G.write(f'scripts/{M}/models_ar57.txt', text)
    G.write(f'scripts/{M}/items_ar57.txt', f"module {M} {{\n    imports {{ Base }}\n"
            + ''.join(item(G, g) + part_items(g) for g in GUNS) + "}\n")
    # GoM repairs its M4A1 with Aiming=3
    G.write(f'scripts/{M}/fixing_ar57.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in GUNS) + "}\n")
    for gun, s in GUNS.items():
        names[f'{M}.{gun}'] = s['name']
        names[f'{M}.{gun}_Integrated_Stock_Folded'] = s['name'] + ' Integrated Stock (Collapsed)'
        names[f'{M}.{gun}_Integrated_Stock_Deployed'] = s['name'] + ' Integrated Stock (Extended)'
        for side in ('Up', 'Down', 'Left', 'Right'):
            names[f'{M}.{gun}_Integrated_Rail_{side}'] = s['name'] + f' Integrated Rail ({side})'
    G.write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
