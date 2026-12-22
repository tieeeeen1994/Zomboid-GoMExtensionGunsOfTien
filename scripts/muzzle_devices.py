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
    'choke': (0.1, 0, 0, None),     # vanilla's choke tubes' weight; no sound change, the flash stays (CHOKES)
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
AR_MOUNT = 'MarzGuns.AR_Muzzle_Mount_Device'          # slim only where our parts need it: the M249, the AUG HBAR
MP7_MOUNT = 'GunsOfTienPost93.MP7_Muzzle_Mount_Device'
M68_MOUNT = 'GunsOfTienPost93.68x51_Muzzle_Mount_Device'    # Post-93's own item (gen_post93_guns.py M68_MUZZLE)

# Family mounts for the calibres that had none (2026-12-01, TODO.md "Muzzle devices for every calibre"), one per
# calibre as GoM's, all in the main mod so that either mod's parts can name them (a gun of the other mod in `guns`
# is only a string without it). Only guns that take a real part of the family get the mount ("no mount where nothing
# of the family fits"). Drawn as SHORT_MOUNT on every gun; item icon and floor model are GoM's mount.
MOUNTS = [
    dict(node='762x54R_Muzzle_Mount_Device', name='7.62x54mm Family Muzzle Mounting Device', family='7.62x54mmR',
         guns=['MarzGuns.MOSIN', 'GunsOfTienPost93.SV98']),
    dict(node='3006_Muzzle_Mount_Device', name='.30-06 Family Muzzle Mounting Device', family='.30-06',
         guns=['MarzGuns.M1903', 'MarzGuns.M1_GARAND']),
    dict(node='12G_Muzzle_Mount_Device', name='12 Gauge Family Muzzle Mounting Device', family='12 Gauge',
         guns=['MarzGuns.REMINGTON_870', 'MarzGuns.MOSSBERG_590', 'MarzGuns.BENELLI_M4']),
    dict(node='9x18_Muzzle_Mount_Device', name='9x18mm Family Muzzle Mounting Device', family='9x18mm',
         guns=['GunsOfTienPost93.KEDR']),
    dict(node='50AE_Muzzle_Mount_Device', name='.50 AE Family Muzzle Mounting Device', family='.50 AE',
         guns=['MarzGuns.DEAGLE', 'GunsOfTienPost93.DEAGLEAUTO']),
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
    # machine-gun cans are built for sustained fire (user, 2026-12-01: "LMGs get their own more durable
    # suppressors"): two and a half times GoM's MKI's condition, wearing half as often
    'lmg': dict(durability=(150, 30), shot='CapGunRevolverShoot'),
}

AK762 = ['MarzGuns.AK47', 'GunsOfTien.RPK', 'MarzGuns.SKS', 'GunsOfTienPost93.GROZA1', 'GunsOfTienPost93.GROZAGL',
         'GunsOfTienPost93.A91M']
AK545 = ['MarzGuns.AK74', 'MarzGuns.AKS74U', 'GunsOfTien.RPK74', 'GunsOfTienPost93.GROZA2']
NATO762_THREADED = ['GunsOfTien.SR25', 'GunsOfTienPost93.SCARH', 'GunsOfTienPost93.HK417', 'GunsOfTienPost93.HK417S',
                    'GunsOfTienPost93.MK11', 'GunsOfTienPost93.MDR308', 'GunsOfTienPost93.MK14', 'MarzGuns.G3', 'MarzGuns.M24',
                    'MarzGuns.PSG1',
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
    # H&K's three lugs: the MP5s (the MP5K too since 2026-12-01, user: "mp5k should get from the mp5 family"; its
    # plain barrel ends flush, the MP5K-N's had the lugs)
    dict(node='MP5_Flash_Hider', mod='main', kind='hider', name='Three-Lug Flash Hider (MP5s)',
         mounts=[NINE_MOUNT, OLD_NINE_MOUNT], family='9x19mm', guns=['MarzGuns.MP5', 'MarzGuns.MP5A2', 'MarzGuns.MP5K'],
         scale=0.000603,
         drawn=0.00072 * 0.779),  # GoM's MP5s since its November 2026 update (gen_scripts.py GOM_MP5_K)
    # IPSC race compensators on a custom threaded barrel (Clark Custom, 1980s): the 9mm pistols such guns were built
    # on by 1993, and the 1911
    # One Clark item for both calibres since 2026-12-01 (user: "merge some devices across calibres"); the two old ones
    # (3.20.0) stay defined, out of loot, and are swapped for it on saved guns and loose (`replaced_by`,
    # server/GunsOfTien/RemovedParts.lua, sandbox option MigrateSavedParts3)
    dict(node='Clark_Compensator', mod='main', kind='comp', name='Clark Compensator (9mm and .45 Pistols)',
         mounts=[NINE_MOUNT, OLD_NINE_MOUNT, ACP45_MOUNT], family='9x19mm or .45 ACP',
         guns=['MarzGuns.M92FS', 'MarzGuns.HIPOWER', 'MarzGuns.P226', 'MarzGuns.M1911'], scale=0.00071, turned=True,
         drawn_as={g: 'Clark_Compensator_9mm' for g in ('MarzGuns.M92FS', 'MarzGuns.HIPOWER', 'MarzGuns.P226')}),
    dict(node='Clark_Compensator_9mm', mod='main', kind='comp', name='Clark Compensator (9mm Pistols)',
         mounts=[NINE_MOUNT, OLD_NINE_MOUNT], family='9x19mm',
         guns=['MarzGuns.M92FS', 'MarzGuns.HIPOWER', 'MarzGuns.P226'],
         scale=0.00072, replaced_by='Clark_Compensator', turned=True),
    dict(node='Cutts_Compensator', mod='main', kind='comp', name='Cutts Compensator (Thompson)',
         mounts=[ACP45_MOUNT], family='.45', guns=['MarzGuns.THOMPSON'], scale=0.00066),
    dict(node='Clark_Compensator_45', mod='main', kind='comp', name='Clark Compensator (.45 Pistols)',
         mounts=[ACP45_MOUNT], family='.45', guns=['MarzGuns.M1911'], scale=0.00070, replaced_by='Clark_Compensator',
         turned=True),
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
    # Post-93: SilencerCo's choke adapters cover Remington, Mossberg and Benelli threads, and its Echo M22x.75 adapter
    # (AC865) the Saiga-12 / Vepr-12 muzzle thread (user, 2026-12-10: "DO we have a suppressor on our shotguns?")
    dict(node='Salvo12_Suppressor', mod='post93', kind='can', cls='rifle', name='Salvo 12 Suppressor (12 Gauge Shotguns)',
         mounts=[G12_MOUNT], family='12 Gauge',
         guns=['MarzGuns.REMINGTON_870', 'MarzGuns.MOSSBERG_590', 'MarzGuns.BENELLI_M4', 'GunsOfTienPost93.SAIGA12'], scale=0.00062, weight=1.5,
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
         mounts=[AE50_MOUNT], family='.50 AE', guns=['MarzGuns.DEAGLE', 'GunsOfTienPost93.DEAGLEAUTO'], scale=0.000636,
         tex=256),
]

# ---------------------------------------------------------------------------------------------------------------
# Invented parts (user, 2026-12-01: "At least each calibre gets a suppressor, muzzle break, compensator and a flash
# hider", then "We can merge stuff"; TODO.md). No real part fills these gaps, so one plain design per kind
# (build_muzzle_devices.py `inv_*`), named as a line of its own so a player can tell them from the real ones:
# TB = muzzle brake (two windows a side), TC = compensator (three ports on top), TF = flash hider (six slots),
# TS = suppressor. **One item per kind and bore class** (CLASSES: 6 = .22 / 4.6 / 5.45 / 5.7, 9 = 9mm and .38 / .357,
# 30 = .30 and 7.62, 45 = .44 to .50, 12 = 12 gauge), fitting every gun of the class's calibre families on that
# family's mount (a part's mounts are any-of), and drawn on each gun at its own family's size (`drawn_as`), as the
# Clark and the Vector hider are. Stats by kind as every other device, GoM's can stats for the suppressors.
# FAMILIES fields: tag, mounts, family (the mount's name in tooltips), guns, bore mm, game units per mm, (outer
# diameter, brake length, compensator length, hider length) mm, (can diameter, length) mm. Diameters are the bore +
# 13 mm, never under 21 (a part must be wider than the MP7's mount sleeve) and 27 on the 5.7x28mm guns (the P90's
# sleeve), the cans wider still: scripts/muzzle_fit_audit.py.
# ---------------------------------------------------------------------------------------------------------------
# Guns held like a pistol are modelled turned over (half a turn about the bore: GoM's way, CLAUDE.md "Held like a
# pistol, so exported upside down"), and a part at `canon` is drawn in the gun's frame, so a part with a top and a
# bottom shows upside down on them. Such a part is built turned for these guns (`turned=True` when it fits only
# them, else a second `<mesh>_Turned` mesh through `drawn_as`). Not the Groza-2: its `canon` point is turned
# itself. Checked against the scripts by `py scripts/muzzle_devices.py` (SwingAnim = Handgun).
TURNED = {
    'GunsOfTien.GLOCK21', 'GunsOfTien.MICROUZI', 'GunsOfTien.MINIUZI', 'GunsOfTien.P90', 'GunsOfTien.PPK',
    'GunsOfTien.MAKAROV', 'GunsOfTien.SKORPION', 'GunsOfTien.KIPARIS', 'GunsOfTien.TMP', 'GunsOfTien.TT33', 'GunsOfTien.UZI', 'GunsOfTienPost93.HK416QR22',
    'GunsOfTienPost93.DEAGLEAUTO', 'GunsOfTienPost93.KEDR', 'GunsOfTienPost93.M17', 'GunsOfTienPost93.M18', 'GunsOfTienPost93.MP7A1', 'GunsOfTienPost93.MP7A2', 'GunsOfTienPost93.P90TR',
    'GunsOfTienPost93.UCP', 'GunsOfTienPost93.VECTOR9', 'GunsOfTienPost93.VECTORSDP', 'MarzGuns.COLT_SINGLE',
    'MarzGuns.DEAGLE', 'MarzGuns.DETECTIVE_38', 'MarzGuns.FIVESEVEN', 'MarzGuns.GLOCK17', 'MarzGuns.HIPOWER',
    'MarzGuns.M1911', 'MarzGuns.M92FS', 'MarzGuns.M93R', 'MarzGuns.MAC10', 'MarzGuns.MP412', 'MarzGuns.MP5K',
    'MarzGuns.P226', 'MarzGuns.PYTHON', 'MarzGuns.RHINO', 'MarzGuns.SW629', 'MarzGuns.TEC9', 'MarzGuns.USP',
    'MarzGuns.VP70M', 'GunsOfTien.APS', 'GunsOfTien.PM63', 'GunsOfTien.SA24', 'GunsOfTien.SA26',
    'GunsOfTienPost93.RSH12', 'GunsOfTienPost93.P50',
    'GunsOfTien.SP101_2', 'GunsOfTien.SP101_3', 'GunsOfTien.SP101_22',
}
TURNED_CANON = {'GunsOfTienPost93.GROZA2'}          # pistol-held, but its `canon` point turns parts upright itself

P93 = 'GunsOfTienPost93.'
LR22_NEW = ['GunsOfTien.SP101_22', 'GunsOfTien.R1022', 'GunsOfTien.R1022INTL']           # 2026-12-22
SP101_357 = ['GunsOfTien.SP101_2', 'GunsOfTien.SP101_3']
NINE_GUNS = ['GunsOfTien.MICROUZI', 'GunsOfTien.MINIUZI', 'GunsOfTien.TMP', 'GunsOfTien.UZI', 'GunsOfTien.UZI_2H',
             P93 + 'AUGPARA', P93 + 'BIZON201', P93 + 'UMP9', P93 + 'VECTOR9', P93 + 'VECTORSDP', P93 + 'VITYAZ',
             'MarzGuns.GLOCK17', 'MarzGuns.HIPOWER', 'MarzGuns.M92FS', 'MarzGuns.M93R', 'MarzGuns.MP5',
             'MarzGuns.MP5A2', 'MarzGuns.MP5K', 'MarzGuns.P226', 'MarzGuns.TEC9', 'MarzGuns.VP70M',
             P93 + 'M17', P93 + 'M18']   # user, 2026-12-19: brake, compensator, flash hider
ACP45_GUNS = ['GunsOfTien.GLOCK21', 'GunsOfTien.M3', P93 + 'UMP45', P93 + 'VECTOR45', P93 + 'VECTORCRB', 'MarzGuns.CAMP_CARBINE',
              'MarzGuns.M1911', 'MarzGuns.MAC10', 'MarzGuns.THOMPSON', 'MarzGuns.USP']
A91_MOUNT = P93 + '9A91_Muzzle_Mount_Device'
P90_MOUNT = P93 + 'P90_Muzzle_Mount_Device'
SLIM_MOUNTS_MORE = [A91_MOUNT]                      # our 9x39mm adapter (r 0.0094) is wider than a device
PDW = (56, 52, 58)                                  # brake, compensator, hider lengths: longer than the MP7's sleeve
PISTOL = (46, 42, 48)
RIFLE = (60, 55, 62)
FAMILIES = {f['tag']: f for f in [
    dict(tag='22', mounts=[LR22_MOUNT], family='.22 LR', guns=['GunsOfTien.PPK', P93 + 'HK416QR22'] + LR22_NEW, bore=5.9,
         scale=0.000603, size=(21,) + PISTOL, can=(27, 130)),
    dict(tag='46', mounts=[MP7_MOUNT], family='4.6x30mm', guns=[P93 + 'MP7A1', P93 + 'MP7A2', P93 + 'UCP'], bore=4.9,
         scale=0.000603, size=(21,) + PDW, can=(30, 150)),
    dict(tag='57', mounts=[P90_MOUNT], family='5.7x28mm',
         guns=['GunsOfTien.P90', P93 + 'P90TR', P93 + 'PS90', 'MarzGuns.FIVESEVEN', P93 + 'AR57',
               P93 + 'AR57ULTC', P93 + 'P50', P93 + 'BANSHEE5', P93 + 'BANSHEE8'], bore=6.0, scale=0.000603,
         size=(27,) + PDW, can=(32, 160)),
    # 24 mm: wider than the RPK-74's own flash hider (r 0.0070), which a part hangs behind
    dict(tag='545', mounts=[AK_MOUNT], family='AK', guns=AK545, bore=5.9, scale=0.00064, size=(24,) + RIFLE,
         can=(36, 190)),
    dict(tag='919', mounts=[NINE_MOUNT, OLD_NINE_MOUNT], family='9x19mm', guns=NINE_GUNS, bore=9.2, scale=0.00066,
         size=(22,) + PISTOL, can=(35, 180)),
    # the Colt 635 at its own size (2026-12-19): its modelled moderator (r 0.0077 x 0.0344 from `canon`, it screws
    # off) hid the 9x19mm parts whole (muzzle_fit_audit.py HIDDEN), so its parts are wider and longer there
    dict(tag='635', mounts=[NINE_MOUNT, OLD_NINE_MOUNT], family='9x19mm', guns=['GunsOfTien.COLT635'], bore=9.2,
         scale=0.00066, size=(26,) + RIFLE, can=(35, 180)),
    dict(tag='918', mounts=[MAK_MOUNT], family='9x18mm', guns=['GunsOfTien.SKORPION', 'GunsOfTien.MAKAROV', 'GunsOfTien.KIPARIS', P93 + 'BIZON', P93 + 'KEDR'],
         bore=9.5, scale=0.000603, size=(22,) + PISTOL, can=(33, 170)),
    dict(tag='939', mounts=[A91_MOUNT], family='9x39mm', guns=[P93 + '9A91', P93 + 'VSK94'], bore=9.4,
         scale=0.000603, size=(22,) + RIFLE, can=(38, 190)),
    # one family for .38 Special and .357 Magnum (one bore, and a .357 gun fires both), the revolvers and the 1873s
    dict(tag='357', mounts=['GunsOfTien.357_Muzzle_Mount_Device'], family='.38 / .357',
         guns=['MarzGuns.PYTHON', 'MarzGuns.RHINO', 'MarzGuns.DETECTIVE_38', 'MarzGuns.MP412', 'MarzGuns.W1873',
               'MarzGuns.W1873_CARBINE'] + SP101_357, bore=9.3, scale=0.00068, size=(22,) + PISTOL, can=(36, 170)),
    dict(tag='739', mounts=[AK_MOUNT], family='AK', guns=AK762, bore=7.9, scale=0.00064, size=(22,) + RIFLE,
         can=(40, 200)),
    dict(tag='725', mounts=['GunsOfTien.762x25_Muzzle_Mount_Device'], family='7.62x25mm',
         guns=['GunsOfTien.PPSH41', 'GunsOfTien.TT33', P93 + 'BIZON207'], bore=8.0, scale=0.000603,
         size=(21,) + PISTOL, can=(35, 180)),
    dict(tag='54R', mounts=[R54_MOUNT], family='7.62x54mmR', guns=['MarzGuns.MOSIN', 'MarzGuns.SVD'], bore=8.0,
         scale=0.00061, size=(23,) + RIFLE, can=(40, 200)),
    # the SV-98 at its own size: a part there goes over the thread protector sleeve our model carries (r 0.0082)
    # also the SVU (its muzzle unit is part of the model: a part goes on ahead of it)
    dict(tag='54S', mounts=[R54_MOUNT], family='7.62x54mmR',
         guns=[P93 + 'SV98', 'GunsOfTien.SVU'], bore=8.0,
         scale=0.000603, size=(29,) + RIFLE, can=(40, 200)),
    # the A-91M Prototype: its own muzzle device (r 0.0082 x 0.030, it screws off) sits round the part's rear from
    # `canon`, so the parts are wider there (a hider's slotted body showed it through its slots at 29 mm)
    dict(tag='54P', mounts=[R54_MOUNT], family='7.62x54mmR', guns=[P93 + 'A91MPROTO'], bore=8.0,
         scale=0.000603, size=(34,) + RIFLE, can=(42, 200)),
    dict(tag='3006', mounts=[M3006_MOUNT], family='.30-06', guns=['MarzGuns.M1903', 'MarzGuns.M1_GARAND'], bore=8.0,
         scale=0.00062, size=(23,) + RIFLE, can=(40, 200)),
    dict(tag='3030', mounts=['GunsOfTien.3030_Muzzle_Mount_Device'], family='.30-30', guns=['MarzGuns.W1894'],
         bore=8.0, scale=0.00064, size=(23,) + RIFLE, can=(40, 200)),
    # wider and longer than the HK417's own flash hider (r 0.0071 x 0.0380 from `canon`), as SureFire's are
    dict(tag='751', mounts=[NATO762_MOUNT], family='7.62x51mm', guns=NATO762_THREADED + ['MarzGuns.FAL', 'MarzGuns.M14'],
         bore=8.0, scale=0.000603, size=(25, 66, 64, 68), can=(40, 200)),
    # the Colt SAA on GoM's .45 mount (user, 2026-12-01: "give the other devices on colt single"): no can, REVOLVERS
    dict(tag='45A', mounts=[ACP45_MOUNT], family='.45', guns=ACP45_GUNS + ['MarzGuns.COLT_SINGLE'], bore=11.7,
         scale=0.00068,
         size=(25,) + PISTOL, can=(38, 185)),
    dict(tag='44M', mounts=['GunsOfTien.44_Muzzle_Mount_Device'], family='.44', guns=['MarzGuns.SW629'], bore=11.2,
         scale=0.00068, size=(24,) + PISTOL, can=(38, 180)),
    dict(tag='4570', mounts=['GunsOfTien.4570_Muzzle_Mount_Device'], family='.45-70', guns=['MarzGuns.M1895'],
         bore=11.9, scale=0.00064, size=(25,) + RIFLE, can=(44, 210)),
    dict(tag='50AE', mounts=[AE50_MOUNT], family='.50 AE', guns=['MarzGuns.DEAGLE', P93 + 'DEAGLEAUTO'], bore=13.0, scale=0.000636,
         size=(26,) + PISTOL, can=(40, 185)),
    dict(tag='12G', mounts=[G12_MOUNT], family='12 Gauge',
         guns=['MarzGuns.REMINGTON_870', 'MarzGuns.MOSSBERG_590', 'MarzGuns.BENELLI_M4', 'MarzGuns.AA12',
               'MarzGuns.SPAS12', 'MarzGuns.TRENCHGUN', 'MarzGuns.W1887',
               # Post-93's Saiga-12K: its muzzle is threaded under a protector (drawn over it from `canon`)
               'GunsOfTienPost93.SAIGA12'], bore=18.6, scale=0.00063,
         size=(32, 70, 64, 72), can=None),
    # Light machine guns (user, 2026-12-01: "LMGs get their own more durable suppressors ... also their own muzzle
    # devices, but the mount should be the same"): bigger parts on each gun's usual mount, by the gun's proportion.
    # The AUG HBAR is Steyr's (user: "part of the AUG family which is not russian"): the AUGs' AR mount.
    dict(tag='LA', mounts=[AR_MOUNT], family='AR', guns=['GunsOfTien.M249', P93 + 'AUGHBAR'], bore=7.9,
         scale=0.000603, size=(30, 76, 70, 80), can=(50, 250)),
    dict(tag='LK', mounts=[AK_MOUNT], family='AK', guns=['GunsOfTien.RPD'], bore=7.9, scale=0.000603,
         size=(30, 76, 70, 80), can=(50, 250)),
    dict(tag='LR', mounts=[AK_MOUNT], family='AK', guns=['GunsOfTien.RPK', 'GunsOfTien.RPK74'], bore=7.9,
         scale=0.00064, size=(30, 76, 70, 80), can=(50, 250)),
    dict(tag='LM', mounts=[NATO762_MOUNT], family='7.62x51mm', guns=['MarzGuns.M60'], bore=7.9, scale=0.00062,
         size=(30, 76, 70, 80), can=(50, 250)),
    dict(tag='LB', mounts=[M3006_MOUNT], family='.30-06', guns=['MarzGuns.BAR'], bore=7.9, scale=0.00062,
         size=(30, 76, 70, 80), can=(50, 250)),
    # 6.8x51mm (user, 2026-12-15, on the four guns having SIG's two cans only: "how about muzzle devices?"): the M7
    # and M8 take the -30 line, the M250s the LMG line, on their own 6.8 mount. No meshes of their own (`like`): they
    # are drawn with the 7.62x51mm family's and the M249's, built at the same 0.000603 a mm; the bore drawn is
    # 0.9-1.0 mm wider than a 6.8's.
    dict(tag='6851', like='751', mounts=[M68_MOUNT], family='6.8x51mm', guns=[P93 + 'M7', P93 + 'M8'], bore=8.0,
         scale=0.000603, size=(25, 66, 64, 68), can=(40, 200)),
    dict(tag='L68', like='LA', mounts=[M68_MOUNT], family='6.8x51mm', guns=[P93 + 'M250', P93 + 'M250A1'], bore=7.9,
         scale=0.000603, size=(30, 76, 70, 80), can=(50, 250)),
]}
# class: its families (the first is the item's own size: floor model, icon), kinds, label, and for the suppressor
# GoM's wear class, the tooltip's cut (GoM's way, from the class's usual gun: the HK416 .22, GoM's own 9mm and .45
# lines, the Model 1894) and weight. No 12 gauge suppressor: the Salvo 12 fits all three shotguns.
CLASSES = [
    dict(tag='6', families=['22', '46', '57', '545'], kinds='SBCH', label='.22, 4.6mm, 5.45mm and 5.7mm Weapons',
         can=('pistol', (50, 14, 0.05, 0.05), 0.6)),
    dict(tag='9', families=['919', '635', '918', '939', '357'], kinds='SBCH', label='9mm, .38 and .357 Weapons',
         can=('pistol', (70, 20, 0.05, 0.1), 0.8)),
    dict(tag='30', families=['739', '725', '54R', '54S', '54P', '3006', '3030', '751', '6851'],
         kinds='SBCH',
         label='.30 Calibre and 7.62mm Weapons', can=('rifle', (105, 126, 0.1, 0.15), 1.0)),
    dict(tag='45', families=['45A', '44M', '4570', '50AE'], kinds='SBCH', label='.44, .45 and .50 Weapons',
         can=('pistol', (80, 25, 0.1, 0.1), 1.0)),
    dict(tag='12', families=['12G'], kinds='BCH', label='12 Gauge Shotguns', can=None),
    # the tooltip's cut from the M249 (180 / 51, 1.0-1.8)
    dict(tag='LMG', families=['LA', 'LK', 'LR', 'LM', 'LB', 'L68'], kinds='SBCH', label='Light Machine Guns',
         can=('lmg', (125, 36, 0.1, 0.2), 1.4)),
]
MOUNTS += [
    dict(node='762x25_Muzzle_Mount_Device', name='7.62x25mm Family Muzzle Mounting Device', family='7.62x25mm',
         guns=['GunsOfTien.PPSH41', 'GunsOfTien.TT33', P93 + 'BIZON207']),
    dict(node='3030_Muzzle_Mount_Device', name='.30-30 Family Muzzle Mounting Device', family='.30-30',
         guns=['MarzGuns.W1894']),
    dict(node='4570_Muzzle_Mount_Device', name='.45-70 Family Muzzle Mounting Device', family='.45-70',
         guns=['MarzGuns.M1895']),
    dict(node='357_Muzzle_Mount_Device', name='.38 / .357 Family Muzzle Mounting Device', family='.38 / .357',
         guns=['MarzGuns.PYTHON', 'MarzGuns.RHINO', 'MarzGuns.DETECTIVE_38', 'MarzGuns.MP412', 'MarzGuns.W1873',
               'MarzGuns.W1873_CARBINE'] + SP101_357),
    dict(node='44_Muzzle_Mount_Device', name='.44 Family Muzzle Mounting Device', family='.44',
         guns=['MarzGuns.SW629']),
]
# the guns left out until 2026-12-01 join the mounts of their calibres (user: "let's handle the left out guns";
# still out: built-in suppressors and the double barrels, by the user's choice; the MP5K takes the MP5s' parts,
# user: "mp5k should get from the mp5 family"; the Colt SAA the .45 family's, no can)
for _m in MOUNTS:
    _m['guns'] = _m['guns'] + {
        '762x54R_Muzzle_Mount_Device': ['MarzGuns.SVD', 'GunsOfTien.SVU', P93 + 'A91MPROTO'],
        '3006_Muzzle_Mount_Device': ['MarzGuns.BAR'],
        '12G_Muzzle_Mount_Device': ['MarzGuns.AA12', 'MarzGuns.SPAS12', 'MarzGuns.TRENCHGUN', 'MarzGuns.W1887',
                                    P93 + 'SAIGA12'],
    }.get(_m['node'], [])
for _m in MOUNTS:                                   # the guns the invented parts bring to the older new mounts
    if _m['node'] == '22LR_Muzzle_Mount_Device':
        _m['guns'] = ['GunsOfTien.PPK'] + _m['guns'] + LR22_NEW
    if _m['node'] == '9x18_Muzzle_Mount_Device':
        _m['guns'] = ['GunsOfTien.SKORPION', 'GunsOfTien.MAKAROV', 'GunsOfTien.KIPARIS', P93 + 'BIZON'] + _m['guns']
# bore fronts (muzzle_audit.py) and barrel centres (the muzzle slice's top less its half width; GoM's own muzzle
# point where a magazine tube or ejector shroud hangs under the barrel), 2026-12-01
CANON.update({
    'MarzGuns.W1894': (0.0, 0.4815, 0.0295), 'MarzGuns.M1895': (0.0, 0.4821, 0.0313),
    'MarzGuns.W1873': (0.0, 0.5054, 0.0296), 'MarzGuns.W1873_CARBINE': (0.0, 0.3373, 0.0297),
    'MarzGuns.PYTHON': (0.0, 0.2004, -0.0455), 'MarzGuns.RHINO': (0.0, 0.1861, -0.0240),
    'MarzGuns.DETECTIVE_38': (0.0, 0.1491, -0.0385), 'MarzGuns.MP412': (0.0, 0.1924, -0.0385),
    'MarzGuns.SW629': (0.0, 0.2359, -0.0470), 'MarzGuns.COLT_SINGLE': (0.0, 0.2434, -0.0426),
    # the guns left out until then: the bore's front; the M60's at the rear of its own flash hider (43 mm long,
    # r 0.0064; it screws off), which an LMG part covers
    'MarzGuns.SVD': (0.0, 0.6615, 0.0262), 'MarzGuns.BAR': (0.0, 0.5330, 0.0276),
    'MarzGuns.M60': (0.0, 0.4701, 0.0398), 'MarzGuns.AA12': (0.0, 0.4136, 0.0277),
    'MarzGuns.SPAS12': (0.0, 0.4577, 0.0376), 'MarzGuns.TRENCHGUN': (0.0, 0.4216, 0.0249),
    'MarzGuns.W1887': (0.0, 0.5015, 0.0384),
})
# our own models that get `canon` this far (game units) behind their `muzzle` point, where they have none
# (patch_models: the generators' model files): the AUG HBAR's at the rear of its ported brake (30 mm game; it
# screws off, an LMG part covers it)
CANON_AT_MUZZLE = {'GunsOfTien.PPK': 0.0, 'GunsOfTien.SKORPION': 0.0, 'GunsOfTien.KIPARIS': 0.0, 'GunsOfTien.PPSH41': 0.0,
                   'GunsOfTien.TT33': 0.0, 'GunsOfTien.MAKAROV': 0.0, P93 + 'BIZON': 0.0, P93 + 'BIZON207': 0.0, 'GunsOfTien.RPD': 0.0,
                   'GunsOfTien.SVU': 0.0, P93 + 'AUGHBAR': 0.0300, 'GunsOfTien.SP101_2': 0.0, 'GunsOfTien.SP101_3': 0.0,
                   'GunsOfTien.SP101_22': 0.0}
# revolvers take no suppressor (the cylinder gap; user, 2026-12-01: drop the cans from the revolvers, keep the
# brake, compensator and flash hider)
REVOLVERS = {'MarzGuns.PYTHON', 'MarzGuns.RHINO', 'MarzGuns.DETECTIVE_38', 'MarzGuns.MP412', 'MarzGuns.SW629',
             'MarzGuns.COLT_SINGLE', 'GunsOfTien.SP101_2', 'GunsOfTien.SP101_3', 'GunsOfTien.SP101_22'}
_KIND = {'B': ('brake', 'TB', 'Muzzle_Brake', 'Muzzle Brake'), 'C': ('comp', 'TC', 'Compensator', 'Compensator'),
         'H': ('hider', 'TF', 'Flash_Hider', 'Flash Hider'), 'S': ('can', 'TS', 'Suppressor', 'Suppressor')}
INVENTED_MODELS = {}                                # mesh node -> (mod, mesh, scale) for MODELS
MESH_SPECS = {}                                     # mesh node -> (shape kind, bore, D, L, game units per mm, texture px)


def _shape(f, k):
    if k == 'S':
        return ('can', f['bore'], f['can'][0], f['can'][1])
    return (_KIND[k][0], f['bore'], f['size'][0], f['size']['BCH'.index(k) + 1])


def _family_names(fams):
    names = []
    for f in fams:
        if f['family'] not in names:
            names.append(f['family'])
    return ', '.join(names[:-1]) + (' or ' if len(names) > 1 else '') + names[-1]


for _c in CLASSES:
    _fams = [FAMILIES[t] for t in _c['families']]
    for _k in _c['kinds']:
        _kind, _pre, _id, _word = _KIND[_k]
        _node = f"{_pre}{_c['tag']}_{_id}"
        _mounts, _guns, _drawn = [], [], {}
        for _i, _f in enumerate(_fams):
            _mounts += [m for m in _f['mounts'] if m not in _mounts]
            _guns += [g for g in _f['guns'] if not (_k == 'S' and g in REVOLVERS)]
            _base = _f.get('like', _f['tag'])       # `like`: drawn with that family's mesh (same size)
            _mesh = _node if _base == _c['families'][0] else f"{_node}_{_base}"
            _tex = 256 if _k == 'S' else 128
            if _i and 'like' not in _f:             # another family's size: a mesh of its own
                MESH_SPECS[_mesh] = _shape(_f, _k) + (_f['scale'], _tex)
                INVENTED_MODELS[_mesh] = ('main', _mesh, 1.0)
            _up = _k == 'C' and any(g in TURNED for g in _f['guns'])     # the ports face up: a turned twin
            if _up:
                MESH_SPECS[_mesh + '_Turned'] = _shape(_f, _k) + (_f['scale'], _tex)
                INVENTED_MODELS[_mesh + '_Turned'] = ('main', _mesh + '_Turned', 1.0)
            for _g in _f['guns']:
                _m = _mesh + '_Turned' if _up and _g in TURNED else _mesh
                if _m != _node and _g in _guns:
                    _drawn[_g] = _m
        _d = dict(node=_node, mod='main', kind=_kind, name=f"{_pre}-{_c['tag']} {_word} ({_c['label']})",
                  mounts=_mounts, family=_family_names(_fams),
                  guns=_guns, scale=_fams[0]['scale'], invented=True, shape=_shape(_fams[0], _k))
        if _drawn:
            _d['drawn_as'] = _drawn
        if _k == 'S':
            _d.update(cls=_c['can'][0], cut=_c['can'][1], weight=_c['can'][2], tex=256)
        DEVICES.append(_d)

# Shotgun chokes (user, 2026-12-01: "shotgun chokes, one that make pellets tighter and spreadier"; "we have chokes
# and compensator etc on canon. U only get to choose one"): extended choke tubes on the 12 gauge mount, PartType Canon
# as vanilla's ChokeTubeFull / ChokeTubeImproved (which GoM's VanillaReplacerTable swaps for its AR parts), so a
# shotgun takes one choke or one other muzzle part. Stats are the script's ProjectileSpreadModifier and
# MaxRangeModifier: HandWeapon.attachWeaponPart adds both on attach (42.22), Gunworks' base copy attaches the parts
# too (StatsFactory.GetBaseStatsWithAttachments), and every GoM shotgun has its RateOfFire spread off (RPM.lua), so
# nothing overwrites them (GoM's shotguns: spread 1.0, the W1887 1.4, range 20). Full and Improved Cylinder take
# vanilla's numbers, the spreader (Briley's and Carlson's "spreader" tubes) the full choke's turned round. Marked as
# Briley marks its tubes, notches in the front rim (full 1, improved cylinder 4); the spreader's front is flared.
# node, name, spread, range, notches, flared
CHOKES = [('Full_Choke', 'Full Choke', -0.4, 2, 1, False),
          ('Improved_Choke', 'Improved Cylinder Choke', -0.2, 1, 4, False),
          ('Spreader_Choke', 'Spreader Choke', 0.4, -2, 0, True)]
CHOKE_SIZE = (25.0, 34.0)       # mm: an extended tube's knurled part past the muzzle, over the 12 gauge mount
for _node, _word, _spread, _range, _n, _flare in CHOKES:
    _f = FAMILIES['12G']
    DEVICES.append(dict(node=_node, mod='main', kind='choke', name=f"{_word} (12 Gauge Shotguns)",
                        mounts=_f['mounts'], family=_f['family'], guns=list(_f['guns']), scale=_f['scale'],
                        invented=True, shape=('choke', _f['bore']) + CHOKE_SIZE + (_n, _flare),
                        spread=_spread, range=_range))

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
MODELS.update(INVENTED_MODELS)        # the invented parts' meshes at each family's size, and turned twins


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
SLIM_MOUNTS = [AK_MOUNT, ACP45_MOUNT, NINE_MOUNT, OLD_NINE_MOUNT, NATO762_MOUNT] + SLIM_MOUNTS_MORE + [AR_MOUNT]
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
        elif d['kind'] == 'choke':
            radius, volume = 0, 0
            effect = (f"Pellet Spread {'reduced' if d['spread'] < 0 else 'increased'} by {abs(d['spread']):g} and "
                      f"Range {'increased' if d['range'] > 0 else 'reduced'} by {abs(d['range']):g}")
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


def patch_items(text, module):
    """An items file of ours with, in every gun's block, the ModelWeaponPart lines of the muzzle parts it takes
    that the block lacks (`model_lines`: devices, cans, slim and short mounts), after its last such line. Both
    generators pass every `items_*.txt` through here, so a gun joins a family by being listed in the table."""
    import re

    def pair(line):
        return tuple(line.split('=', 1)[1].split()[:2])

    def fix(m):
        body = m.group(2)
        lead = re.search(r'^([ \t]*ModelWeaponPart[ \t]*=[ \t]*)', body, re.M)
        if not lead:
            return m.group(0)
        have = {pair(l) for l in body.split('\n') if 'ModelWeaponPart' in l}
        add = [l for l in model_lines(lead.group(1), f"{module}.{m.group(1)}") if pair(l) not in have]
        if not add:
            return m.group(0)
        last = [x for x in re.finditer(r'^[ \t]*ModelWeaponPart[^\n]*\n', body, re.M)][-1].end()
        body = body[:last] + ''.join(l + '\n' for l in add) + body[last:]
        whole, at = m.group(0), m.start(0)
        return whole[:m.start(2) - at] + body + whole[m.end(2) - at:]

    return re.sub(r'(?ms)^    item (\S+)\s*\{(.*?)^    \}', fix, text)


def patch_models(text, module):
    """A models file of ours with `canon` at the `muzzle` point on the models of CANON_AT_MUZZLE that lack it."""
    import re

    def fix(m):
        if f"{module}.{m.group(1)}" not in CANON_AT_MUZZLE or 'attachment canon' in m.group(2):
            return m.group(0)
        muzzle = re.search(r'([ \t]*)attachment\s+muzzle\s*\{\s*offset\s*=\s*([-\d. ]+),[^}]*\}[ \t]*\n', m.group(2))
        if not muzzle:
            return m.group(0)
        x, y, z = (float(c) for c in muzzle.group(2).split())
        y -= CANON_AT_MUZZLE[f"{module}.{m.group(1)}"]
        line = (f"{muzzle.group(1)}attachment canon {{ offset = {x:.4f} {y:.4f} {z:.4f}, "
                f"rotate = 0.0000 0.0000 0.0000, }}\n")
        at = m.start(2) - m.start(0) + muzzle.end()
        return m.group(0)[:at] + line + m.group(0)[at:]

    return re.sub(r'(?ms)^    model (\S+)\s*\{(.*?)^    \}', fix, text)


if __name__ == '__main__':
    # self-check: TURNED against SwingAnim = Handgun in GoM's and our item scripts
    import glob
    import os
    import re
    here = os.path.dirname(os.path.abspath(__file__))
    steam = next((p for p in (os.path.expanduser("~/Library/Application Support/Steam/steamapps"),
                              r"C:/Program Files (x86)/Steam/steamapps") if os.path.isdir(p)), None)
    files = glob.glob(os.path.join(here, '..', 'Contents', 'mods', '*', '42', 'media', 'scripts', '**', '*.txt'),
                      recursive=True)
    if steam:
        files += glob.glob(os.path.join(steam, 'workshop', 'content', '108600', '3722134990', 'mods', 'GunsOfMarz',
                                        '*', 'media', 'scripts', '**', '*.txt'), recursive=True)
    held = set()
    for f in files:
        s = open(f, encoding='utf-8', errors='ignore').read()
        mod = (re.search(r'module\s+(\S+)', s) or [0, '?'])[1]
        for m in re.finditer(r'\n\s*item\s+(\S+)\s*\{(.*?)\n\s*\}', s, re.S):
            if 'WeaponSprite' in m.group(2) and re.search(r'SwingAnim\s*=\s*Handgun', m.group(2)):
                held.add(f"{mod}.{m.group(1)}")
    want = held - TURNED_CANON
    assert want == TURNED, f"TURNED is off: add {sorted(want - TURNED)}, drop {sorted(TURNED - want)}"
    kinds = {}
    for d in DEVICES:
        for g in d['guns']:
            kinds.setdefault(g, set()).add(d['kind'])
    print(f"TURNED matches the scripts ({len(TURNED)} guns); {len(DEVICES)} parts, {len(MOUNTS)} new mounts")
