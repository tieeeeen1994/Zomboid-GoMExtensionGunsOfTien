"""The real muzzle devices both mods add, one table for every tool that needs it (user, 2026-11-23: "Option A", real
devices built from scratch; "Real fit only"; built-in devices on the guns stay cosmetic, as GoM's AR-15 birdcage).

Read by gen_scripts.py (the main mod's items, models, names, our guns' model lines and the generated
lua/shared/GunsOfTien/MuzzleDevicesTable.lua that MuzzleFamilies.lua and Tooltips.lua read), post93/gen_post93_guns.py
(the SureFire items and Post-93's guns' lines), build_muzzle_devices.py (meshes, textures) and
make_muzzle_device_art.py (icons).

Stats are GoM's for its three AR devices by kind, flat since its November 2026 update (AttachmentCustomStats.lua):
flash hider (LX) and muzzle brake (Trix42) Sound Radius -10 and Volume -2, compensator (LR2) -15 and -4, all remove
the muzzle flash; weights LX 0.9, LR2 1.0, Trix42 1.2. Each needs its family's
mount device first (GoM's rule). `guns` is the real fit, by thread or lug pattern (research 2026-11-23, sources in
CLAUDE.md "Real muzzle devices"): an item type in another mod is only a string until that mod is loaded.
`scale` = game units per real mm, the proportion of the guns that wear it (GoM's AKs ~0.64, its pistols ~0.70-0.72,
its Thompson 0.66, our guns 0.603; the MP5 flash hider was built at 0.603 for our MP5 models of before 2026-11-23,
and is drawn on GoM's own MP5s, 0.779 of their old size, through a scaled model: gen_scripts.py MP5_PART_SCALE).
"""

KINDS = {                      # kind: (weight, Sound Radius change, Sound Volume change, tooltip effect line: GoM's)
    'hider': (0.9, -10, -2, "Sound Radius reduced by 10 and Volume by 2"),
    'brake': (1.2, -10, -2, "Sound Radius reduced by 10 and Volume by 2"),
    'comp': (1.0, -15, -4, "Sound Radius reduced by 15 and Volume by 4"),
}
# What each kind does beyond GoM's sound cut and flash removal (user, 2026-11-24: "can we also buff these? Like they
# provide other stats bonuses?", the real roles, on GoM's three AR devices too). Each kind does its real job, and each
# bonus is sized like GoM's other parts so it shows (lasers Aiming Time -2 / -3, Hit +1-3%; foregrips -9 / -10,
# automatic fire spread x0.85-0.9): a compensator holds the muzzle down (spread x0.9, Aiming Time -3), a brake takes
# the kick (Aiming Time -5, spread x0.95), a flash hider keeps the flash out of the shooter's eyes (Hit Chance +2%).
# Aiming Time is the aim-in time after raising the gun (resetAimingDelay) and 5% of it is added to the aiming delay
# after every shot (CombatManager.setAimingDelay), so it is what "less recoil" can move here. Not Recoil Delay
# (traced 2026-11-24): Gunworks' RateOfFire layer sets it to 1 on every registered gun in its Real fire modes (every
# GoM gun and ours), and HandWeapon.getRecoilDelay(owner) scales it by Aiming skill and cuts it to an int, so it is
# already 0 for anyone with Aiming 1 or more: nothing left to take off. Spread acts on automatic fire only (Gunworks'
# RegisterSpreadPartModifier, guns whose rate-of-fire profile has spread). Written into
# lua/shared/GunsOfTien/MuzzleDeviceKinds.lua: MuzzleFamilies.lua applies it, Tooltips.lua shows `lines` (GoM's wording).
BONUS = {
    'comp': dict(aim=-3, spread=0.9, lines=["Aiming Time reduced by 3", "Automatic fire spread reduced by 10%"]),
    'brake': dict(aim=-5, spread=0.95, lines=["Aiming Time reduced by 5", "Automatic fire spread reduced by 5%"]),
    'hider': dict(hit=2, lines=["Hit Chance increased by 2%"]),
}
GOM_KINDS = {'MarzGuns.LR2_Compensator': 'comp', 'MarzGuns.LX_Flashhider': 'hider',
             'MarzGuns.Trix42_Muzzlebreak': 'brake'}
MODULES = {'main': 'GunsOfTien', 'post93': 'GunsOfTienPost93'}

AK_MOUNT = 'MarzGuns.AK_Muzzle_Mount_Device'
NINE_MOUNT = 'MarzGuns.Pistol_Muzzle_Mount_Device'
OLD_NINE_MOUNT = 'GunsOfTien.SMG9_Muzzle_Mount_Device'
ACP45_MOUNT = 'MarzGuns.45_Muzzle_Mount_Device'
NATO762_MOUNT = 'GunsOfTienPost93.SCARH_Muzzle_Mount_Device'
MP7_MOUNT = 'GunsOfTienPost93.MP7_Muzzle_Mount_Device'

# Family mounts for the calibres that had none (2026-12-01, TODO.md "Muzzle devices for every calibre"), one per
# calibre as GoM's, all in the main mod so that either mod's parts can name them (a gun of the other mod in `guns`
# is only a string without it). Only guns that take a real part of the family get the mount ("no mount where nothing
# of the family fits"). Drawn as SHORT_MOUNT on every gun; item icon and floor model are GoM's mount.
MOUNTS = [
    dict(node='762x54R_Muzzle_Mount_Device', name='7.62x54mmR Family Muzzle Mounting Device', family='7.62x54mmR',
         guns=['MarzGuns.MOSIN', 'GunsOfTienPost93.SV98']),
    dict(node='3006_Muzzle_Mount_Device', name='.30-06 Family Muzzle Mounting Device', family='.30-06',
         guns=['MarzGuns.M1903', 'MarzGuns.M1_GARAND']),
    dict(node='12G_Muzzle_Mount_Device', name='12 Gauge Family Muzzle Mounting Device', family='12 Gauge',
         guns=['MarzGuns.REMINGTON_870', 'MarzGuns.MOSSBERG_590', 'MarzGuns.BENELLI_M4']),
    dict(node='9x18_Muzzle_Mount_Device', name='9x18mm Family Muzzle Mounting Device', family='9x18mm',
         guns=['GunsOfTienPost93.KEDR']),
    dict(node='50AE_Muzzle_Mount_Device', name='.50 AE Family Muzzle Mounting Device', family='.50 AE',
         guns=['MarzGuns.DEAGLE']),
    dict(node='22LR_Muzzle_Mount_Device', name='.22 LR Family Muzzle Mounting Device', family='.22 LR',
         guns=['GunsOfTienPost93.HK416QR22']),
]
MOUNT_WEIGHT = 0.5                                   # GoM's mounts
R54_MOUNT, M3006_MOUNT, G12_MOUNT, MAK_MOUNT, AE50_MOUNT, LR22_MOUNT = ('GunsOfTien.' + m['node'] for m in MOUNTS)
# `canon` on GoM's models that have none: the bore's front on its axis (muzzle_audit.py, 2026-12-01), added to the
# loaded model scripts by MuzzleFamilies.lua. Our own guns carry the point in their scripts.
CANON = {
    'MarzGuns.MOSIN': (0.0, 0.5729, 0.0217), 'MarzGuns.M1903': (0.0, 0.5271, 0.0111),
    'MarzGuns.M1_GARAND': (0.0, 0.5255, 0.0278), 'MarzGuns.REMINGTON_870': (0.0, 0.4996, 0.0365),
    'MarzGuns.MOSSBERG_590': (0.0, 0.4824, 0.0379), 'MarzGuns.BENELLI_M4': (0.0, 0.4347, 0.0298),
    'MarzGuns.DEAGLE': (0.0, 0.1573, -0.0342),
}
# Suppressors (kind 'can'): GoM's stats for every can (sound and volume x0.3, damage x0.9, no flash), and by class
# GoM's wear (ConditionMax, 1 in N a shot) and shot sound: its PBS-1, its MKI, its M&P; the Bramit's rubber wipes
# wear out fastest (the real ones lasted a few dozen shots).
CAN_CLASS = {
    'ak': dict(durability=(75, 10), shot='CapGunRevolverShoot'),
    'rifle': dict(durability=(60, 15), shot='CapGunRevolverShoot'),
    'pistol': dict(durability=(100, 15), shot='CapGunRifleShoot'),
    'wipe': dict(durability=(40, 8), shot='CapGunRevolverShoot'),
}

AK762 = ['MarzGuns.AK47', 'GunsOfTien.RPK', 'MarzGuns.SKS', 'GunsOfTienPost93.GROZA1', 'GunsOfTienPost93.GROZAGL',
         'GunsOfTienPost93.A91M']
AK545 = ['MarzGuns.AK74', 'MarzGuns.AKS74U', 'GunsOfTien.RPK74', 'GunsOfTienPost93.GROZA2']
NATO762_THREADED = ['GunsOfTien.SR25', 'GunsOfTienPost93.SCARH', 'GunsOfTienPost93.HK417', 'GunsOfTienPost93.HK417S',
                    'GunsOfTienPost93.MK11', 'GunsOfTienPost93.MDR308', 'MarzGuns.G3', 'MarzGuns.M24', 'MarzGuns.PSG1',
                    'MarzGuns.REMINGTON_700']

DEVICES = [
    # 7.62x39 AKs: M14x1 LH (the SKS through its threading kit, as for the PBS-1)
    dict(node='AKM_Slant_Compensator', mod='main', kind='comp', name='AKM Slant Compensator (7.62x39mm AKs)',
         mounts=[AK_MOUNT], family='AK', guns=AK762, scale=0.00064),
    # 5.45 AKs: M24x1.5 RH; also every 7.62x39 AK since 2026-12-01 (user: merge across calibres; AK-74 pattern
    # brakes are sold cut for 7.62x39 and 14x1 LH, Century's "Modern 74", Arsenal's AK-351)
    dict(node='AK74_Muzzle_Brake', mod='main', kind='brake', name='AK-74 Muzzle Brake (AKs)',
         mounts=[AK_MOUNT], family='AK', guns=AK545 + AK762, scale=0.00064,
         drawn_as={g: 'AK74_Muzzle_Brake_762' for g in AK762}),
    dict(node='AKS74U_Muzzle_Booster', mod='main', kind='hider', name='AKS-74U Muzzle Booster (5.45x39mm AKs)',
         mounts=[AK_MOUNT], family='AK', guns=AK545, scale=0.00064),
    # H&K's three lugs: the MP5 and MP5A2 only (the MP5K's barrel ends flush)
    dict(node='MP5_Flash_Hider', mod='main', kind='hider', name='Three-Lug Flash Hider (MP5s)',
         mounts=[NINE_MOUNT, OLD_NINE_MOUNT], family='9x19mm', guns=['MarzGuns.MP5', 'MarzGuns.MP5A2'], scale=0.000603,
         drawn=0.00072 * 0.779),  # GoM's MP5s since its November 2026 update (gen_scripts.py GOM_MP5_K)
    # IPSC race compensators on a custom threaded barrel (Clark Custom, 1980s): the 9mm pistols such guns were built
    # on by 1993, and the 1911
    # One Clark item for both calibres since 2026-12-01 (user: "merge some devices across calibres"); the two old ones
    # (3.20.0) stay defined, out of loot, and are swapped for it on saved guns and loose (`replaced_by`,
    # server/GunsOfTien/RemovedParts.lua, sandbox option MigrateSavedParts2)
    dict(node='Clark_Compensator', mod='main', kind='comp', name='Clark Compensator (9mm and .45 Pistols)',
         mounts=[NINE_MOUNT, OLD_NINE_MOUNT, ACP45_MOUNT], family='9x19mm or .45 ACP',
         guns=['MarzGuns.M92FS', 'MarzGuns.HIPOWER', 'MarzGuns.P226', 'MarzGuns.M1911'], scale=0.00071,
         drawn_as={g: 'Clark_Compensator_9mm' for g in ('MarzGuns.M92FS', 'MarzGuns.HIPOWER', 'MarzGuns.P226')}),
    dict(node='Clark_Compensator_9mm', mod='main', kind='comp', name='Clark Compensator (9mm Pistols)',
         mounts=[NINE_MOUNT, OLD_NINE_MOUNT], family='9x19mm',
         guns=['MarzGuns.M92FS', 'MarzGuns.HIPOWER', 'MarzGuns.P226'],
         scale=0.00072, replaced_by='Clark_Compensator'),
    dict(node='Cutts_Compensator', mod='main', kind='comp', name='Cutts Compensator (Thompson)',
         mounts=[ACP45_MOUNT], family='.45', guns=['MarzGuns.THOMPSON'], scale=0.00066),
    dict(node='Clark_Compensator_45', mod='main', kind='comp', name='Clark Compensator (.45 Pistols)',
         mounts=[ACP45_MOUNT], family='.45', guns=['MarzGuns.M1911'], scale=0.00070, replaced_by='Clark_Compensator'),
    # SureFire's suppressor mounts (Post-93): 5/8-24, SR25 and M15x1 versions; FAL and M14 versions of the SF3P only
    # also SureFire's 3-prong for the H&K MP7 since 2026-12-01 (merged: one item), at its 7.62 size there too: the
    # MP7's mount is a sleeve over the gun's own flash hider (r 0.0058 x 0.0311 units), which a device must cover
    # (at 0.75, SureFire's MP7 part's likely size, it sat inside the sleeve: muzzle_fit_audit.py)
    dict(node='SF3P_Flash_Hider', mod='post93', kind='hider', name='SF3P Flash Hider (7.62x51mm Weapons and MP7s)',
         mounts=[NATO762_MOUNT, MP7_MOUNT], family='7.62x51mm or MP7',
         guns=NATO762_THREADED + ['MarzGuns.FAL', 'MarzGuns.M14', 'GunsOfTienPost93.MP7A1', 'GunsOfTienPost93.MP7A2'],
         scale=0.000603),
    dict(node='SFMB_Muzzle_Brake', mod='post93', kind='brake', name='SFMB Muzzle Brake (7.62x51mm Weapons)',
         mounts=[NATO762_MOUNT], family='7.62x51mm', guns=NATO762_THREADED, scale=0.000603),
    dict(node='WarComp_Flash_Hider', mod='post93', kind='comp', name='WarComp Flash Hider (7.62x51mm Weapons)',
         mounts=[NATO762_MOUNT], family='7.62x51mm', guns=NATO762_THREADED, scale=0.000603),
    # Calibres with a gap filled by a real device (user, 2026-12-01: "Let's start with real existing ones that don't
    # exist yet"). KRISS's Gen 3 Vector flash hider (.578x28 for .45, 1/2-28 for 9mm; one design, measured on
    # KRISS's own photo, 2.27 lengths to a diameter, OD taken as 22.2 mm): one item for every Vector (user, same day:
    # "merge the vector flash hider so it's compatible with the 2 vectors"), on either calibre's mount (Gunworks'
    # RequiredAttachment takes a list as any-of)
    dict(node='Vector_Flash_Hider', mod='post93', kind='hider', name='Vector Flash Hider (Vectors)',
         mounts=[ACP45_MOUNT, NINE_MOUNT, OLD_NINE_MOUNT], family='.45 ACP or 9x19mm',
         guns=['GunsOfTienPost93.VECTOR45', 'GunsOfTienPost93.VECTORCRB', 'GunsOfTienPost93.VECTOR9',
               'GunsOfTienPost93.VECTORSDP'], scale=0.000603, drawn_as={'GunsOfTienPost93.VECTOR9': 'Vector_Flash_Hider_9mm', 'GunsOfTienPost93.VECTORSDP': 'Vector_Flash_Hider_9mm'}),
    # ---- the real parts still missing per calibre (2026-12-01; build_muzzle_devices.py has each one's source) ----
    # `cut` = the tooltip's numbers, GoM's way: ~70% of its own gun's sound radius (to 5) and volume, 10% of its
    # damage (to 0.05): AKS-74U 200 / 40, 1.0-1.6; Mosin and M1903 220 / 250, 1.9-2.2; Remington 870 200 / 200,
    # 1.5-2.2; SV-98 220 / 63, 1.75-2.05; Kedr 66 / 19, 0.5-0.9; HK416 .22 71 / 20, 0.3-0.6.
    # 5.45 AKs: the AKS-74UB's can, on the booster's 24x1.5 thread (the PBS-1 is the AKM's)
    dict(node='PBS4_Suppressor', mod='main', kind='can', cls='ak', name='PBS-4 Suppressor (5.45x39mm AKs)',
         mounts=[AK_MOUNT], family='AK', guns=AK545, scale=0.00064, weight=1.0, tex=256, cut=(140, 28, 0.1, 0.15)),
    # Mosin 91/30 only: it locks on the front sight like the bayonet
    dict(node='Bramit_Suppressor', mod='main', kind='can', cls='wipe', name='Bramit Suppressor (Mosin-Nagant)',
         mounts=[R54_MOUNT], family='7.62x54mmR', guns=['MarzGuns.MOSIN'], scale=0.000612, weight=0.9, tex=256,
         cut=(155, 175, 0.2, 0.2)),
    dict(node='Maxim_Silencer', mod='main', kind='can', cls='rifle', name='Maxim Model 15 Silencer (M1903)',
         mounts=[M3006_MOUNT], family='.30-06', guns=['MarzGuns.M1903'], scale=0.000634, weight=0.8, tex=256,
         cut=(155, 175, 0.2, 0.2)),
    dict(node='M2_Flash_Hider', mod='main', kind='hider', name='M2 Flash Hider (M1 Garand)',
         mounts=[M3006_MOUNT], family='.30-06', guns=['MarzGuns.M1_GARAND'], scale=0.000607, tex=256),
    # the pump guns a gunsmith fitted one to (single barrel, no heat shield)
    dict(node='Lyman_Cutts_Compensator', mod='main', kind='comp', name='Lyman Cutts Compensator (12 Gauge Pump Shotguns)',
         mounts=[G12_MOUNT], family='12 Gauge', guns=['MarzGuns.REMINGTON_870', 'MarzGuns.MOSSBERG_590'],
         scale=0.00064, tex=256),
    # Post-93: SilencerCo's choke adapters cover Remington, Mossberg and Benelli threads
    dict(node='Salvo12_Suppressor', mod='post93', kind='can', cls='rifle', name='Salvo 12 Suppressor (12 Gauge Shotguns)',
         mounts=[G12_MOUNT], family='12 Gauge',
         guns=['MarzGuns.REMINGTON_870', 'MarzGuns.MOSSBERG_590', 'MarzGuns.BENELLI_M4'], scale=0.00062, weight=1.5,
         tex=256, cut=(140, 140, 0.15, 0.2)),
    dict(node='TGPV_Suppressor', mod='post93', kind='can', cls='rifle', name='TGP-V Suppressor (SV-98)',
         mounts=[R54_MOUNT], family='7.62x54mmR', guns=['GunsOfTienPost93.SV98'], scale=0.000603, weight=1.2, tex=256,
         cut=(155, 44, 0.2, 0.2)),
    dict(node='KedrB_Suppressor', mod='post93', kind='can', cls='pistol', name='Kedr-B Suppressor (PP-91 Kedr)',
         mounts=[MAK_MOUNT], family='9x18mm', guns=['GunsOfTienPost93.KEDR'], scale=0.000603, weight=0.8, tex=256,
         cut=(45, 13, 0.05, 0.1)),
    dict(node='Sparrow22_Suppressor', mod='post93', kind='can', cls='pistol', name='Sparrow 22 Suppressor (HK416 .22)',
         mounts=[LR22_MOUNT], family='.22 LR', guns=['GunsOfTienPost93.HK416QR22'], scale=0.000603, weight=0.5,
         tex=256, cut=(50, 14, 0.05, 0.05)),
    dict(node='Deagle_Muzzle_Brake', mod='post93', kind='brake', name='Desert Eagle Muzzle Brake (.50 AE)',
         mounts=[AE50_MOUNT], family='.50 AE', guns=['MarzGuns.DEAGLE'], scale=0.000636, tex=256),
]

# A device merged into another (`replaced_by`) looks and works as the one it became until
# server/GunsOfTien/RemovedParts.lua swaps it, the way the old 9mm SMG mount was kept (CLAUDE.md "Migration"): same
# name, icon and floor model (`looks_as`), mounts and guns, drawn as it on every gun, never spawned. Not
# `Obsolete = true`: the game drops world items of an obsolete type on load.
_BY_NODE = {d['node']: d for d in DEVICES}
for _d in DEVICES:
    _new = _BY_NODE.get(_d.get('replaced_by'))
    if _new:
        _d.update(name=_new['name'], kind=_new['kind'], mounts=_new['mounts'], family=_new['family'],
                  guns=_new['guns'], looks_as=_new['node'],
                  drawn_as={g: _new.get('drawn_as', {}).get(g, _new['node']) for g in _new['guns']})


def full_type(d):
    return MODULES[d['mod']] + '.' + d['node']


def of_mod(mod):
    return [d for d in DEVICES if d['mod'] == mod]


def weight_of(d):
    return d['weight'] if d['kind'] == 'can' else KINDS[d['kind']][0]


def durability_of(d):
    """The wear lines of a suppressor's item ("" for a device: GoM's devices do not wear)."""
    if d['kind'] != 'can':
        return ''
    cmax, chance = CAN_CLASS[d['cls']]['durability']
    return (f"\n        ConditionMax              = {cmax},"
            f"\n        ConditionLowerChanceOneIn = {chance},")


def fixing_of(mod):
    """GoM's suppressor repairs (its fixing.txt: the Repair Pack, or a second can) for the cans of `mod`."""
    return ''.join(f"""    fixing Fix {d['node']} {{
        Require = {full_type(d)},
        Fixer   = MarzGuns.RepairPack; Aiming=5,
        Fixer   = {full_type(d)}; MetalWelding=2,
    }}
""" for d in of_mod(mod) if d['kind'] == 'can')


# A merged device (one item for several calibres) is drawn on each gun as that calibre's real part (user, 2026-12-01:
# "keep it merged ... like the optional picatinny rails being different sizes per gun"): `drawn_as` = gun -> model
# node. Models that are no item's own: node -> (mod, mesh, scale), `mesh` a device's mesh drawn at `scale`, or the
# model's own mesh (build_muzzle_devices.py MESHES) when it is the node itself. Clark_Compensator_9mm is the old 9mm
# Clark's own model (that item stays defined for saved worlds).
MODELS = {
    'Vector_Flash_Hider_9mm': ('post93', 'Vector_Flash_Hider', 0.856),  # KRISS's 9mm hider, OD assumed 19 mm
    'AK74_Muzzle_Brake_762': ('main', 'AK74_Muzzle_Brake_762', 1.0),    # the 7.62x39 brake: same outside, 7.62 bore
}


# A mount device is a sleeve at `canon` and a muzzle device hangs at `canon` too, so a real-size device sat inside
# its mount: GoM's (r 0.0079 x 0.0412 game units as drawn, its mesh node being scaled 0.5), our 9mm adapter and our
# 7.62x51mm sleeve hid the AKM slant compensator and the Vector hider whole, most of SureFire's three, and stuck out
# of the front of the Clark and Cutts (scripts/muzzle_fit_audit.py, 2026-12-01). On every gun that takes one of these
# devices, the mounts they need are drawn as SLIM_MOUNT instead: GoM's mount mesh at 0.55 (r 0.0043 x 0.0227),
# thinner and shorter than every device, so a fitted device or can covers it and the mount alone is a thread collar.
# A ModelWeaponPart line for a part type a gun already lists replaces that line's model (Item.DoParam, 42.22): our
# guns get the line after their own (model_lines), GoM's from MuzzleFamilies.lua. Not the MP7's sleeve: it covers the
# gun's own flash hider, and the SF3P covers it.
SLIM_MOUNT = 'GunsOfTien.Muzzle_Mount_Device_Slim'
SLIM_MOUNT_SCALE = 0.55
SLIM_MOUNTS = [AK_MOUNT, ACP45_MOUNT, NINE_MOUNT, OLD_NINE_MOUNT, NATO762_MOUNT]
# the new family mounts (MOUNTS): a thread collar shorter than the shortest part on them (the Desert Eagle brake,
# 0.0204 long): r 0.0036 x 0.0185
SHORT_MOUNT = 'GunsOfTien.Muzzle_Mount_Device_Short'
SHORT_MOUNT_SCALE = 0.45


def slim_mounts(gun):
    """The mounts drawn slim on `gun`: those its muzzle devices need."""
    return [m for m in SLIM_MOUNTS if any(gun in d['guns'] and m in d['mounts'] for d in DEVICES)]


def model_of(d, gun):
    """The model a device is drawn with on `gun`: its own, or that calibre's (`drawn_as`)."""
    node = d.get('drawn_as', {}).get(gun)
    if not node:
        return full_type(d)
    return MODULES[MODELS[node][0] if node in MODELS else d['mod']] + '.' + node


def models_of(mod):
    """Model script blocks of MODELS in `mod` (folder: GunsOfTien or GunsOfTienPost93)."""
    out = []
    if mod == 'main':                       # GoM's mount mesh and texture (its `media`), as the `_GoT` can models
        out.append(f"""
    model {SLIM_MOUNT.split('.')[1]} {{
        mesh     = weapons/parts/muzzles|Muzzle_Mount_Device,
        texture  = weapons/parts/muzzles/Muzzle_Mount_Device,
        cullFace = None,
        scale    = {SLIM_MOUNT_SCALE:.4f},
    }}

    model {SHORT_MOUNT.split('.')[1]} {{
        mesh     = weapons/parts/muzzles|Muzzle_Mount_Device,
        texture  = weapons/parts/muzzles/Muzzle_Mount_Device,
        cullFace = None,
        scale    = {SHORT_MOUNT_SCALE:.4f},
    }}
""")
    for node, (m, mesh, scale) in sorted(MODELS.items()):
        if m != mod:
            continue
        line = f"\n        scale    = {scale:.4f}," if mesh != node else ''
        out.append(f"""
    model {node} {{
        mesh     = weapons/parts/{MODULES[mod]}_muzzle_devices|{mesh},
        texture  = weapons/{MODULES[mod]}/{mesh},{line}
        attachment world {{ offset = 0.0000 0.0000 0.0000, rotate = 90.0000 0.0000 -90.0000, }}
    }}
""")
    return out


def model_lines(w, gun):
    """ModelWeaponPart lines of every device the gun takes, drawn at `canon`, and of the mounts drawn slim under
    them (after the gun's own mount lines, whose model they replace)."""
    return ([f"{w}{full_type(d)} {model_of(d, gun)} canon canon," for d in DEVICES if gun in d['guns']]
            + [f"{w}{m} {SLIM_MOUNT} canon canon," for m in slim_mounts(gun)]
            + [f"{w}GunsOfTien.{m['node']} {SHORT_MOUNT} canon canon," for m in MOUNTS if gun in m['guns']])


def lua_table():
    """lua/shared/GunsOfTien/MuzzleDevicesTable.lua: what MuzzleFamilies.lua (stats, mounts, GoM's guns' lines) and
    Tooltips.lua need. The guns a device fits are not written out: GunLines.lua names them in its tooltip from its
    MountOn (`guns`)."""
    out = ["-- Generated by scripts/gen_scripts.py from scripts/muzzle_devices.py: do not edit.\n",
           "return {\n"]
    for d in DEVICES:
        if d['kind'] == 'can':
            r, v, lo, hi = d['cut']
            radius, volume, effect = 0, 0, f"Sound Radius reduced by {r} and Volume by {v}"
            damage = (f"Damage reduced by {lo:g}" if lo == hi
                      else f"Min Damage reduced by {lo:g} and Max Damage by {hi:g}")
        else:
            _, radius, volume, effect = KINDS[d['kind']]
        guns = ", ".join(f'"{g}"' for g in d['guns'])
        mounts = ", ".join(f'"{m}"' for m in d['mounts'])
        merged = (f'\n        replacedBy = "{MODULES[d["mod"]]}.{d["replaced_by"]}",' if d.get('replaced_by') else '')
        if d['kind'] == 'can':
            merged += f'\n        can = true, shot = "{CAN_CLASS[d["cls"]]["shot"]}", damage = "{damage}",'
        if d.get('drawn_as'):
            drawn = ", ".join(f'["{g}"] = "{model_of(d, g)}"' for g in sorted(d['drawn_as']))
            merged += f'\n        models = {{ {drawn} }},'
        out.append(f'    ["{full_type(d)}"] = {{ radius = {radius}, volume = {volume}, family = "{d["family"]}", '
                   f'kind = "{d["kind"]}", effect = "{effect}",{merged}\n'
                   f'        mounts = {{ {mounts} }},\n        guns = {{ {guns} }} }},\n')
    out.append("}\n")
    return ''.join(out)


def lua_kinds():
    """lua/shared/GunsOfTien/MuzzleDeviceKinds.lua: each kind's bonus (BONUS) and GoM's three devices' kinds."""
    out = ["-- Generated by scripts/gen_scripts.py from scripts/muzzle_devices.py: do not edit.\n",
           "return {\n"]
    for kind in ('comp', 'brake', 'hider'):
        b = BONUS[kind]
        fields = [f"{k} = {b[k]:g}" for k in ('aim', 'hit', 'spread') if k in b]
        lines = ", ".join(f'"{l}"' for l in b['lines'])
        out.append(f"    {kind} = {{ {', '.join(fields)}, lines = {{ {lines} }} }},\n")
    gom = ", ".join(f'["{t}"] = "{k}"' for t, k in GOM_KINDS.items())
    out.append(f"    gom = {{ {gom} }},\n")
    slim = ", ".join(f'["{m}"] = true' for m in SLIM_MOUNTS)
    out.append(f'    slimMount = "{SLIM_MOUNT}",\n    slimMounts = {{ {slim} }},\n')
    out.append(f'    shortMount = "{SHORT_MOUNT}",\n    mounts = {{\n')
    for m in MOUNTS:
        guns = ", ".join(f'"{g}"' for g in m['guns'])
        out.append(f'        ["GunsOfTien.{m["node"]}"] = {{ family = "{m["family"]}", guns = {{ {guns} }} }},\n')
    out.append("    },\n    canon = {\n")
    for gun, (x, y, z) in CANON.items():
        out.append(f'        ["{gun}"] = {{ {x:.4f}, {y:.4f}, {z:.4f} }},\n')
    out.append("    },\n")
    out.append("}\n")
    return ''.join(out)
