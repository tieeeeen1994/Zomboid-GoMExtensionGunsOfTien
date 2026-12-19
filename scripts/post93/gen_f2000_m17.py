"""The FN F2000 family and the SIG M17 / M18 for gen_post93_guns.py (which calls run(G) with itself, before its
translations()): items, models, repairs and names.

User, 2026-12-19: "Let's do FN2000, M17 and M18"; the F2000 with its built-in 1.6x sight and the Tactical with a rail
and flip-up sights, a third with FN's LG1 launcher; "F2000 can have a bayonet attached"; the pistols in coyote with 17,
21 and 23-round magazines. Meshes and points: build_f2000.py, build_m17.py. Registries: shared/GunsOfTienPost93/
F2000.lua, M17.lua. FIRST PASS, not played and not reviewed (TODO.md).

F2000 (FN Herstal, in production from 2001: Post-93): a 5.56x45mm bullpup, 400 mm barrel, 3.6 kg, about 850 rounds a
minute, STANAG magazines, forward ejection. Stats beside GoM's FAMAS (1.1-1.7, Hit 40, Aiming Time 45) and our AUG A3
(1.0-1.8, Hit 45, 508 mm barrel): 1.0-1.7 from the shorter barrel, Hit 44, Aiming Time 42 (short and balanced),
RecoilDelay 14 (850 rpm against the AUG's 700 at 15), range 48. Sound by scripts/sound_model.py's formula (5.56 from
15.75 in against the 20 in reference): 188 / 54.
- F2000: the 1.6x sight under its cover is a hidden part with no model, as the main mod's AUG A1's 1.5x (GoM's
  Aimpoint numbers); no top rail, so no other optic.
- F2000TAC: the cover gone, a Picatinny rail with flip-up sights (they fold under any optic: IronSights.lua), GoM's
  optics; GoM's optional Picatinny_Rail_Left / _Right drawn as short sections on the handguard (F2000TAC_RAIL_LEFT /
  _RIGHT), its lights and lasers on them (user, 2026-12-19).
- F2000GL: the standard gun with the LG1 in place of the handguard, built as the Groza-1 with GP-25 is (GoM's
  M16A2_M203 way): a hidden Underbarrel part Gunworks swaps for the launcher weapon F2000GL_LG1, GoM's 40mm family.
- Bayonet: GoM's bayonet knives on the F2000 and the Tactical (Gunworks' registry; the real knife is not modelled),
  not on the launcher gun (the blade would lie beside the launcher's muzzle); a FixedBayonet_<gun> melee item each for
  the main mod's Fixed Bayonet mode.
- GoM's AR muzzle family on its own parts only (the F2000s are not in scripts/muzzle_devices.py's table; the M17 and
  M18 are, since 2026-12-19: the main mod's TS-9 / TB-9 / TC-9 / TF-9).

M17 / M18 (SIG Sauer, adopted 2017: Post-93): 9x19mm, 120 / 98 mm barrels, 834 / 737 g, striker fired. On GoM's own
9mm pistols (Glock 17 0.4-0.9, Hit 55, Aiming Time 18; M92FS 0.5-1.0, Hit 50, 20): the M17 0.5-1.0, Hit 53, Aiming
Time 19; the M18 0.45-0.95, Hit 52, Aiming Time 17 (shorter), range 18. Sound by the same formula (9mm from 4.7 /
3.9 in): 112 / 32 and 119 / 34. GoM's pistol parts as on its Glock 17, and the main mod's AWC Mk9 as on GoM's 9mm pistols. Magazines: 17 (0.05, GoM's standard pistol
magazine weight), 21 and 23 (0.2, its extended ones'), one profile for both guns.
"""
import json
import os
import re

F2000S = ['F2000', 'F2000TAC', 'F2000GL']
F2000_NAMES = {'F2000': 'F2000 Assault Rifle', 'F2000TAC': 'F2000 Tactical Assault Rifle',
               'F2000GL': 'F2000 Assault Rifle with LG1'}
F2000_WEIGHT = {'F2000': 3.6, 'F2000TAC': 3.5, 'F2000GL': 4.6}
LG1, LG1_PART = 'F2000GL_LG1', 'F2000GL_LG1_Integrated'
BAYONETS = ['K98', 'M5', 'M9', 'M1905', 'M1']               # GoM's knives, as its M4A1's lines
BAYONET_GUNS = ['F2000', 'F2000TAC']
PISTOLS = {
    'M17': dict(name='M17 Pistol', min=0.5, max=1.0, hit=53, aim=19, recoil=11, range=20.0, weight=0.85, radius=112,
                volume=32),
    'M18': dict(name='M18 Pistol', min=0.45, max=0.95, hit=52, aim=17, recoil=12, range=18.0, weight=0.75, radius=119,
                volume=34, attach='HolsterSmall'),      # user, 2026-12-19: "M18 can fit ankle holster" (the Makarov's, PPK's type)
}
PISTOL_MAGS = [('9x19Magazine17_M17', 17, 0.05, 'M17 17Rds 9x19mm Magazine'),
               ('9x19Magazine21_M17', 21, 0.2, 'M17 21Rds 9x19mm Extended Magazine'),
               ('9x19Magazine23_M17', 23, 0.2, 'M17 23Rds 9x19mm Extended Magazine')]


def hidden(part, ptype, weight=None):
    wl = f"        Weight          = {weight},\n" if weight else ""
    return f"""
    item {part} {{
        ItemType        = base:weaponpart,
        DisplayCategory = WeaponPart,
        MountOn         = MarzGuns.FakeItem,
        PartType        = {ptype},
{wl}        CanAttach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
        CanDetach       = MarzGuns_AttachAndDetach.CannotBeRemoved,
    }}
"""


def f2000_parts(G, gun):
    M, w = G.M, "        ModelWeaponPart              = "
    lines = [f"{w}MarzGuns.Bolt_Lock {M}.{gun}_BOLT bolt_lock bolt_lock,",
             f"{w}MarzGuns.Bolt_Fired {M}.{gun}_BOLT bolt_fired bolt_fired,"]
    lines += G.handle_lines(f'{M}.{gun}_HANDLE')
    lines += [f"{w}MarzGuns.{m} GunsOfTien.{m}_GoT magazine magazine," for m in G.STANAGS]
    lines += [f"{w}MarzGuns.AR_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,"]
    lines += [f"{w}MarzGuns.{p} MarzGuns.{p} canon canon," for p in G.AR_MUZZLE]
    if gun == 'F2000TAC':
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} scope scope," for o in G.OPTICS]
        # GoM's optional side rails drawn as our short sections, its lights and lasers on them (the MDRx's way)
        lines += [f"{w}MarzGuns.Picatinny_Rail_Left {M}.{gun}_RAIL_LEFT rail_left rail_left,",
                  f"{w}MarzGuns.Picatinny_Rail_Right {M}.{gun}_RAIL_RIGHT rail_right rail_right,"]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} laser_right laser_right," for o in G.LASERS]
        lines += [f"{w}GunsOfTien.LaserBeam_{o.replace('-', '')} GunsOfTien.LaserBeam_{o.replace('-', '')} "
                  f"laser_right laser_right," for o in G.LASERS]
        lines += [f"{w}MarzGuns.{o} MarzGuns.{o} light_left light_left," for o in G.LIGHTS]
    if gun in BAYONET_GUNS:
        lines += [f"{w}MarzGuns.{b}_Bayonet_Attachment MarzGuns.{b}_BAYONET bayonet bayonet," for b in BAYONETS]
    return lines


def f2000_item(G, gun, sight):
    M = G.M
    return f"""
    item {gun} {{
        MinDamage                    = 1.0,
        MaxDamage                    = 1.7,
        CriticalChance               = 25.0,
        AimingPerkCritModifier       = 5,
        CritDmgMultiplier            = 4.2,
        HitChance                    = 44,
        AimingPerkHitChanceModifier  = 5,
        Aimingtime                   = 42,
        RecoilDelay                  = 14,
        MaxRange                     = 48.0,
        AimingPerkRangeModifier      = 0,
        MinSightRange                = {sight[0]},
        MaxSightRange                = {sight[1]},
        MinRange                     = 0.61,
        MinAngle                     = 0.965,
        AimingPerkMinAngleModifier   = 0.01,
        JamGunChance                 = 0.9,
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
        Weight                       = {F2000_WEIGHT[gun]},
        MetalValue                   = 45.0,
        FireMode                     = Auto,
        FireModePossibilities        = Auto/Single,
        CyclicRateMultiplier         = 1.0,
        IsAimedFirearm               = true,
        Ranged                       = true,
        AmmoType                     = swmg:bullet_556x45,
        AmmoBox                      = MarzGuns.556x45_Box,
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
        SwingSound                   = M16Shoot,
        UnequipSound                 = M16UnEquip,
        SoundGain                    = 2.2,
        SoundRadius                  = 188,
        SoundVolume                  = 54,
        NPCSoundBoost                = 1.5,
        MuzzleFlashModelKey          = muzzle_flash_shotgun,
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 3,
        SplatSize                    = 3,
        OnCreate                     = MarzGuns_OnCreate.AttachParts,
{chr(10).join(f2000_parts(G, gun))}
        KnockBackOnNoDeath           = true,
    }}
"""


def lg1_item(G, sight):
    """The LG1 as a weapon: GoM's M203_Weapon numbers and sounds, as the Groza's GP-25 (gen_post93_guns.grozas()); it
    draws the rifle's parts too (Gunworks clones them onto it). GoM's 40mm family stands for the 40x46mm rounds."""
    M = G.M
    return f"""
    item {LG1} {{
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
        MinSightRange                = {sight[0]},
        MaxSightRange                = {sight[1]},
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
        Weight                       = {F2000_WEIGHT['F2000GL']},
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
        Icon                         = GunsOfTienPost93_F2000GL,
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
        ManuallyRemoveSpentRounds    = true,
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
        WeaponSprite                 = {M}.{LG1},
        SplatBloodOnNoDeath          = true,
        SplatNumber                  = 5,
        AngleFalloff                 = true,
        KnockBackOnNoDeath           = true,
{chr(10).join(f2000_parts(G, 'F2000GL'))}
    }}
"""


def fixed_bayonet_items(G, lines_of):
    """GunsOfTien.FixedBayonet_<gun> (the main mod's Fixed Bayonet mode looks a gun's melee item up by that name):
    the main mod's fallback item's block with this gun's weight, icon, model and part lines."""
    main = os.path.join(G.ROOT, '..', '..', '..', 'GoMExtensionGunsOfTien', '42', 'media', 'scripts', 'GunsOfTien',
                        'items_fixedbayonet.txt')
    text = open(main, encoding='utf-8').read()
    m = re.search(r'(?ms)^    item FixedBayonet \{\n(.*?)^    \}', text)
    assert m, 'the main mod has no FixedBayonet item: run scripts/gen_scripts.py first'
    body = m.group(1)
    out = ["module GunsOfTien {\n    imports { Base }\n"]
    for gun in BAYONET_GUNS:
        b = body
        for key, value in (('Weight', F2000_WEIGHT[gun]), ('Icon', f'GunsOfTienPost93_{gun}'),
                           ('WeaponSprite', f'{G.M}.{gun}')):
            b, n = re.subn(r'(?m)^(\s*%s\s*=\s*)[^,\n]*,' % key, lambda mm: mm.group(1) + str(value) + ',', b, 1)
            assert n == 1, key
        parts = ''.join(l.replace('ModelWeaponPart              =', 'ModelWeaponPart           =') + '\n'
                        for l in lines_of[gun])
        out.append(f"\n    item FixedBayonet_{gun} {{\n{b}{parts}    }}\n")
    out.append("}\n")
    return ''.join(out)


def f2000(G, names):
    M, TEX = G.M, G.TEX
    pts = {g: G.load_points(g.lower() + '_points.json') for g in F2000S}
    out = [f"module {M} {{\n"]
    for gun in F2000S:
        extra = ['bayonet'] if gun in BAYONET_GUNS else []
        out.append(G.gun_model(gun, f'GunsOfTienPost93_{gun}', f'{gun}_BODY', pts[gun], extra))
        for node in ('BOLT', 'HANDLE') + (('RAIL_LEFT', 'RAIL_RIGHT') if gun == 'F2000TAC' else ()):
            out.append(f"""
    model {gun}_{node} {{
        mesh     = weapons/firearms/GunsOfTienPost93_{gun}|{gun}_{node},
        texture  = {TEX}/{gun},
        cullFace = None,
    }}
""")
    # the Tactical with its sights folded (any optic: shared/GunsOfTienPost93/IronSights.lua)
    out.append(G.gun_model('F2000TAC_FD', 'GunsOfTienPost93_F2000TAC', 'F2000TAC_BODY_FD', pts['F2000TAC'],
                           ['bayonet'], texture='F2000TAC'))
    # the launcher weapon: the same body, its muzzle at the LG1's
    gl = dict(pts['F2000GL'], muzzle=pts['F2000GL']['muzzle_gl'])
    # its body has the LG1's ladder sight raised (build_f2000.py GL_LEAF); the rifle's shows it folded away
    out.append(G.gun_model(LG1, 'GunsOfTienPost93_F2000GL', 'F2000GL_BODY_LG', gl, [], texture='F2000GL'))
    out.append("}\n")
    G.write(f'scripts/{M}/models_f2000.txt', ''.join(out))

    sight = G.gom_data.sight('FAMAS')
    items = [f"module {M} {{\n"] + [f2000_item(G, g, sight) for g in F2000S]
    # the launcher gun's hidden Underbarrel part goes on the rifle through its spawn table (F2000.lua)
    items.append(lg1_item(G, G.gom_data.sight('M203_Weapon')))
    items.append(hidden(LG1_PART, 'Underbarrel', 0.2))
    items.append(hidden('F2000_Integrated_Scope', 'Scope'))
    items.append(hidden('F2000TAC_Integrated_Rail_Up', 'RailUp'))
    items.append("}\n")
    G.write(f'scripts/{M}/items_f2000.txt', ''.join(items))
    G.write(f'scripts/{M}/items_f2000_fixedbayonet.txt',
            fixed_bayonet_items(G, {g: f2000_parts(G, g) for g in BAYONET_GUNS}))
    # GoM repairs its FAMAS with Aiming=3, as our AUGs
    G.write(f'scripts/{M}/fixing_f2000.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in F2000S) + "}\n")
    for gun in F2000S:
        names[f'{M}.{gun}'] = F2000_NAMES[gun]
    for gun in BAYONET_GUNS:
        names[f'GunsOfTien.FixedBayonet_{gun}'] = F2000_NAMES[gun] + ' (Bayonet Fixed)'
    names[f'{M}.{LG1}'] = 'LG1 Grenade Launcher'                              # GoM: "M203 Grenade Launcher"
    names[f'{M}.{LG1_PART}'] = 'LG1 Integrated Grenade Launcher'
    names[f'{M}.F2000_Integrated_Scope'] = 'F2000 Integrated Scope'
    names[f'{M}.F2000TAC_Integrated_Rail_Up'] = 'F2000 Tactical Integrated Rail (Up)'


def pistol_item(G, gun, sight):
    M, s = G.M, PISTOLS[gun]
    w = "        ModelWeaponPart             = "
    parts = [f"{w}MarzGuns.Slide_Lock {M}.{gun}_SLIDE slide_Lock slide_Lock,",
             f"{w}MarzGuns.Slide_Fired {M}.{gun}_SLIDE slide_fired slide_fired,"]
    parts += [f"{w}{M}.{mag} {M}.{mag} magazine magazine," for mag, *_ in PISTOL_MAGS]
    parts += [f"{w}MarzGuns.Beretta_Mount MarzGuns.Beretta_Mount rail_up rail_up,"]
    parts += [f"{w}MarzGuns.{p} MarzGuns.{p} scope scope," for p in G.PISTOL_SIGHTS]
    parts += G.pistol_laser_lines()
    parts += [f"{w}MarzGuns.{p} MarzGuns.{p} underbarrel underbarrel," for p in G.PISTOL_POINTERS]
    parts += [f"{w}MarzGuns.Pistol_Muzzle_Mount_Device MarzGuns.Muzzle_Mount_Device canon canon,",
              f"{w}MarzGuns.M&P_Suppressor MarzGuns.M&P_Suppressor canon canon,",
              f"{w}MarzGuns.Shh9_Suppressor MarzGuns.Shh9_Suppressor canon canon,",
              # the main mod's AWC Mk9 at GoM's size, as on GoM's 9mm pistols (every 9mm can on every 9mm gun)
              f"{w}GunsOfTien.Mk9_Suppressor GunsOfTien.Mk9_Suppressor canon canon,"]
    return f"""
    item {gun} {{
        MinDamage                   = {s['min']},
        MaxDamage                   = {s['max']},
        CriticalChance              = 25.0,
        AimingPerkCritModifier      = 6,
        CritDmgMultiplier           = 4.0,
        HitChance                   = {s['hit']},
        AimingPerkHitChanceModifier = 4,
        Aimingtime                  = {s['aim']},
        RecoilDelay                 = {s['recoil']},
        MaxRange                    = {s['range']},
        AimingPerkRangeModifier     = 0,
        MinSightRange               = {sight[0]},
        MaxSightRange               = {sight[1]},
        MinRange                    = 0.61,
        MinAngle                    = 0.95,
        AimingPerkMinAngleModifier  = 0.05,
        FireMode                    = Single,
        FireModePossibilities       = Single,
        JamGunChance                = 1.0,
        ConditionLowerChanceOneIn   = 240,
        ConditionMax                = 10,
        PushBackMod                 = 0.3,
        StopPower                   = 5.0,
        DoorDamage                  = 5,
        Projectilecount             = 1,
        MaxHitcount                 = 1,
        PiercingBullets             = false,
        DisplayCategory             = Weapon,
        ItemType                    = base:weapon,
        SubCategory                 = Firearm,
        AttachmentType              = {s.get('attach', 'Holster')},
        Tags                        = base:hasmetal;base:firearm,
        Weight                      = {s['weight']},
        MetalValue                  = 30.0,
        IsAimedFirearm              = true,
        Ranged                      = true,
        AmmoType                    = swmg:bullet_9x19,
        AmmoBox                     = MarzGuns.9x19_Box,
        ClipSize                    = 17,
        MagazineType                = {M}.{PISTOL_MAGS[0][0]},
        MaxAmmo                     = 17,
        Reloadtime                  = 30,
        WeaponReloadType            = handgun,
        UseEndurance                = false,
        MinimumSwingtime            = 0.5,
        Swingtime                   = 0.5,
        SwingAmountBeforeImpact     = 0.0,
        Icon                        = GunsOfTienPost93_{gun},
        RunAnim                     = Run_Weapon2,
        SwingAnim                   = Handgun,
        WeaponSprite                = {M}.{gun},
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
        SoundRadius                 = {s['radius']},
        SoundVolume                 = {s['volume']},
        NPCSoundBoost               = 1.5,
        MuzzleFlashModelKey         = muzzle_flash_handgun,
        SplatBloodOnNoDeath         = true,
        SplatNumber                 = 3,
        SplatSize                   = 3,
        OnCreate                    = MarzGuns_OnCreate.AttachParts,
{chr(10).join(parts)}
        KnockBackOnNoDeath          = true,
    }}
"""


def m17(G, names):
    M, TEX = G.M, G.TEX
    pts = {g: G.load_points(g.lower() + '_points.json') for g in PISTOLS}
    out = [f"module {M} {{\n"] + [G.pistol_model(g, pts[g]) for g in PISTOLS]
    p2 = pts['M17']['_extras']['prop2']
    o, r = p2['offset'], p2['rotate']
    for mag, *_ in PISTOL_MAGS:
        out.append(f"""
    model {mag} {{
        mesh     = weapons/magazines/GunsOfTienPost93_M17_magazines|{mag},
        texture  = {TEX}/{mag},
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
        attachment Bip01_Prop2 {{ offset = {o[0]:.4f} {o[1]:.4f} {o[2]:.4f}, rotate = {r[0]:.4f} {r[1]:.4f} {r[2]:.4f}, }}
    }}
""")
    out.append("}\n")
    G.write(f'scripts/{M}/models_m17.txt', ''.join(out))

    sight = G.gom_data.sight('M92FS')
    items = [f"module {M} {{\n"] + [pistol_item(G, g, sight) for g in PISTOLS]
    for mag, cap, weight, _ in PISTOL_MAGS:
        items.append(f"""
    item {mag} {{
        AmmoType         = swmg:bullet_9x19,
        CanStack         = false,
        DisplayCategory  = WeaponMagazine,
        Icon             = GunsOfTienPost93_{mag},
        ItemType         = base:weaponpart,
        MaxAmmo          = {cap},
        MountOn          = {M}.M17;{M}.M18,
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
    items.append("}\n")
    G.write(f'scripts/{M}/items_m17.txt', ''.join(items))
    G.write(f'scripts/{M}/fixing_m17.txt', "module Base {\n" + "\n".join(f"""    fixing Fix {g} {{
        Require = {M}.{g},
        Fixer   = MarzGuns.RepairPack; Aiming=3,
    }}
""" for g in PISTOLS) + "}\n")
    for gun, s in PISTOLS.items():
        names[f'{M}.{gun}'] = s['name']
    for mag, _, _, label in PISTOL_MAGS:
        names[f'{M}.{mag}'] = label


def run(G):
    path = os.path.join(G.ROOT, 'lua/shared/Translate/EN/ItemName.json')
    names = json.load(open(path, encoding='utf-8'))
    f2000(G, names)
    m17(G, names)
    G.write('lua/shared/Translate/EN/ItemName.json', json.dumps(names, indent=2, ensure_ascii=False) + '\n')
