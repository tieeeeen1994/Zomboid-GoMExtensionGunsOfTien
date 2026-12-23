"""The KelTec P50, the CMMG Banshee Mk57s and ProMag's 55-round Five-seveN drum for gen_post93_guns.py (which calls
run(G) with itself, after the guns they are derived from): items, models, repairs and names.

User, 2026-12-20: "Let's do P50 and Banshee Mk57", "let's also add extended five-seven mags" (the 20 and 30 existed:
the 55-round drum); the Banshee with both barrels, semi-automatic. Meshes and points: build_p50_mk57.py,
build_fiveseven_drum.py. Registries: shared/GunsOfTienPost93/P50Mk57.lua. FIRST NUMBERS, not played (TODO.md).

Each item is its nearest gun's generated block with the differences written over it, so what GoM's updates change
there follows by itself:
- P50 = the P90 TR's block (held as a pistol, the P90's magazine, the 5.7 muzzle parts): Single only, optics on its
  top rail, foregrips or GoM's pistol lights and lasers on its bottom one (hidden integral parts), no side rails. 244 mm barrel against the TR's 263: its round a shade under
  (0.95-1.45, range 30, 120 / 34); a 1.43 kg pistol with no stock: Hit 52 against 55, quicker up (Aiming Time 30).
- BANSHEE5 / BANSHEE8 = our HK416's block (GoM's AR bolt, stock in / out, four hidden integral rails on an M-LOK
  handguard: optics, lights, lasers, foregrips, no bipod): 5.7x28mm on the Five-seveN's magazines (20, 30, the
  drum), the 5.7 muzzle parts, Single only. The round by barrel between the Five-seveN (122 mm: 0.6-1.0, range 22,
  148 / 42) and the P90 TR (263 mm: 1.0-1.5, 32, 118 / 34): 5 in = the pistol's with a stock behind it (Hit 54,
  range 24, 146 / 42), 8 in 0.8-1.3, range 28, 131 / 37. Weights CMMG's 4.7 and 5 lb.
"""
import json
import os
import re

import gen_ar57

P50 = dict(name='P50 Pistol', MinDamage=0.95, MaxDamage=1.45, HitChance=52, Aimingtime=30, RecoilDelay=12,
           MaxRange=30.0, Weight=1.1, SoundRadius=120, SoundVolume=34)
BANSHEES = {
    'BANSHEE5': dict(name='Banshee Mk57 5in', MinDamage=0.6, MaxDamage=1.0, HitChance=54, Aimingtime=14,
                     RecoilDelay=9, MaxRange=24.0, Weight=2.1, SoundRadius=146, SoundVolume=42, gom='MP5K'),
    'BANSHEE8': dict(name='Banshee Mk57 8in', MinDamage=0.8, MaxDamage=1.3, HitChance=55, Aimingtime=16,
                     RecoilDelay=10, MaxRange=28.0, Weight=2.3, SoundRadius=131, SoundVolume=37, gom='MP5'),
}
DRUM = '57x28Magazine55_FIVESEVEN'
FS_MAGS = ['57x28Magazine20_FIVESEVEN', '57x28Magazine30_FIVESEVEN', DRUM]
FOREGRIPS = ['Stub_Foregrip', 'MKC_Foregrip', 'MK2_Foregrip']
W = "        ModelWeaponPart              = "


def block(G, file, item):
    text = open(os.path.join(G.ROOT, f'scripts/{G.M}/{file}'), encoding='utf-8').read().replace('\r\n', '\n')
    m = re.search(r"\n    item %s \{\n.*?\n    \}\n" % item, text, re.S)
    assert m, item
    return m.group(0)


def setkey(text, key, value):
    out, n = re.subn(r"(\n        %s\s*= )[^,\n]*," % re.escape(key), lambda m: m.group(1) + str(value) + ",", text)
    assert n == 1, (key, n)
    return out


def drop(text, *words):
    return "\n".join(l for l in text.split("\n") if not any(w in l for w in words))


def p50_item(G):
    M = G.M
    t = block(G, 'items_guns.txt', 'P90TR').replace('item P90TR {', 'item P50 {')
    t = t.replace('P90TR_BOLT', 'P50_BOLT').replace('P90TR_HANDLE', 'P50_HANDLE')
    t = drop(t, 'P90TR_Integrated', 'laser_right', 'light_left', 'rail_left', 'rail_right')
    for key, value in P50.items():
        if key != 'name':
            t = setkey(t, key, value)
    t = setkey(setkey(t, 'FireMode', 'Single'), 'FireModePossibilities', 'Single')
    t = setkey(setkey(t, 'Icon', 'GunsOfTienPost93_P50'), 'WeaponSprite', f'{M}.P50')
    assert 'P90TR' not in t, [l for l in t.split("\n") if 'P90TR' in l]
    # the bottom rail: foregrips, or the pistol lights and lasers (one or the other: P50Mk57.lua)
    lines = [f"{W}MarzGuns.{o} MarzGuns.{o} foregrip foregrip," for o in FOREGRIPS]
    lines += [f"{W}MarzGuns.{o} MarzGuns.{o} underbarrel underbarrel," for o in G.PISTOL_POINTERS]
    lines += G.pistol_laser_lines()
    anchor = f"{W}MarzGuns.LRX12X_Scope MarzGuns.LRX12X_Scope scope scope,"
    assert t.count(anchor) == 1
    t = t.replace(anchor, anchor + "\n" + "\n".join(lines))
    return t + "".join(f"""
    item P50_Integrated_Rail_{side} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = Rail{side},
        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
""" for side in ('Up', 'Down'))


def banshee_item(G, gun):
    M, s = G.M, BANSHEES[gun]
    t = block(G, 'items_hk416.txt', 'HK416').replace('HK416', gun)
    t = setkey(t, 'MagazineType', f'{M}.{FS_MAGS[0]}')            # before the STANAG lines go
    t = drop(t, 'CHARGING_HANDLE', '_MARKINGS', '556x45Magazine', 'AR_Muzzle_Mount_Device', 'MKI_Suppressor',
             'NDR_Suppressor', 'LR2_Compensator', 'LX_Flashhider', 'Trix42_Muzzlebreak', 'Bipod_', 'ClipSize')
    lines = [f"{W}{M}.{m} {M}.{m} magazine magazine," for m in FS_MAGS]
    lines += [f"{W}{M}.P90_Muzzle_Mount_Device {M}.P90_Muzzle_Mount_Device canon canon,",
              f"{W}{M}.P90_Suppressor {M}.P90_Suppressor canon canon,"]
    lines += G.MD.model_lines(W, f"{M}.{gun}")
    anchor = f"{W}{M}.{gun}_Integrated_Stock_Deployed {M}.{gun}_STOCK stock stock,"
    assert anchor in t
    t = t.replace(anchor, anchor + "\n" + "\n".join(lines))
    for key, value in s.items():
        if key not in ('name', 'gom'):
            t = setkey(t, key, value)
    lo, hi = G.gom_data.sight(s['gom'])
    for key, value in (('MinSightRange', lo), ('MaxSightRange', hi), ('FireMode', 'Single'),
                       ('FireModePossibilities', 'Single'), ('AmmoType', 'gunsoftienpost93:bullet_57x28'),
                       ('AmmoBox', f'{M}.57x28_Box'), ('MaxAmmo', 20),
                       ('SwingSound', 'M9Shoot'), ('SoundGain', 1.7), ('StopPower', 2.0), ('DoorDamage', 2)):
        t = setkey(t, key, value)
    return t + gen_ar57.part_items(gun)


def run(G):
    M = G.M
    path = os.path.join(G.ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path, encoding='utf-8'))
    out = [f"module {M} {{\n"]
    pts = G.load_points('p50_points.json')
    out.append(G.gun_model('P50', 'GunsOfTienPost93_P50', 'P50_BODY', pts,
                           ['foregrip', 'underbarrel', 'rifle_back', 'rifle_back_bag'], texture='P50'))
    nodes = [('P50', n) for n in ('BOLT', 'HANDLE')]
    for gun in BANSHEES:
        pts = G.load_points(gun.lower() + '_points.json')
        for suffix in ('', '_FD'):          # the sights up; folded under any optic (IronSights.lua)
            out.append(G.gun_model(gun + suffix, f'GunsOfTienPost93_{gun}', f'{gun}_BODY{suffix}', pts,
                                   gen_ar57.POINTS, texture=gun))
        nodes += [(gun, n) for n in ('BOLT', 'STOCK')]
    for gun, node in nodes:
        out.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_{node},
        texture  = {G.TEX}/{gun},
        cullFace = None,
    }}
""")
    out.append(f"""
    model {DRUM} {{
        mesh     = weapons/magazines/GunsOfTienPost93_FIVESEVEN_drum|{DRUM},
        texture  = {G.TEX}/{DRUM},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = -0.0108 0.0022 -0.0640, rotate = 7.4929 -4.9199 -40.7737, }}
    }}
}}
""")
    text = ''.join(out)
    G.write(f'scripts/{M}/models_p50_mk57.txt', text)
    drum = f"""
    item {DRUM} {{
        AmmoType         = gunsoftienpost93:bullet_57x28,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{DRUM},
        ItemType         = base:weaponpart,
        MaxAmmo          = 55,
        MountOn          = MarzGuns.FIVESEVEN;{M}.BANSHEE5;{M}.BANSHEE8,
        PartType         = Clip,
        Tags             = base:hasmetal;base:pistolmagazine,
        Weight           = 0.25,
        WeightModifier   = 0.25,
        StaticModel      = {M}.{DRUM},
        WorldStaticModel = {M}.{DRUM},
        UseDelta         = 1,
        CanAttach        = MarzGuns_AttachAndDetach.IsMagazine,
        CanDetach        = MarzGuns_AttachAndDetach.IsMagazine,
    }}
"""
    G.write(f'scripts/{M}/items_p50_mk57.txt', f"module {M} {{\n    imports {{ Base }}\n" + p50_item(G)
            + ''.join(banshee_item(G, g) for g in BANSHEES) + drum + "}\n")
    G.write(f'scripts/{M}/fixing_p50_mk57.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in ['P50'] + list(BANSHEES)) + "}\n")
    names[f'{M}.P50'] = P50['name']
    for side in ('Up', 'Down'):
        names[f'{M}.P50_Integrated_Rail_{side}'] = f'P50 Integrated Rail ({side})'
    names[f'{M}.{DRUM}'] = 'Five-SeveN 55Rds 5.7x28mm Drum Magazine'
    for gun, s in BANSHEES.items():
        names[f'{M}.{gun}'] = s['name']
        names[f'{M}.{gun}_Integrated_Stock_Folded'] = s['name'] + ' Integrated Stock (Folded)'
        names[f'{M}.{gun}_Integrated_Stock_Deployed'] = s['name'] + ' Integrated Stock (Deployed)'
        for side in ('Up', 'Down', 'Left', 'Right'):
            names[f'{M}.{gun}_Integrated_Rail_{side}'] = s['name'] + f' Integrated Rail ({side})'
    G.write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
