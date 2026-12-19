--[[
    Guns of Tien -- every gun takes its calibre family's muzzle mount device (user, 2026-11-23: "I want every gun to
    have a muzzle device so that they can attach stuff here so long as our current muzzle device family supports it
    in that calibre. The suppressors on the other hand need real life checking")

    Families: GoM's AR (5.56: mount, LR2 compensator, LX flash hider, Trix42 brake, MKI and NDR cans), AK (5.45 and
    7.62x39: mount, PBS-1), .45 (mount, P45), the 9x19mm mount (GoM's, Suppressors.lua: M&P and Shh9 pistol cans, the
    Mk9, every one on every 9mm gun) and the 7.62x51mm mount (the main mod's since 2026-12-06, under its Post-93 id)
    with Post-93's SOCOM762-RC. The flash hider, compensator and brake go on
    every gun of their family; a can only where the real gun takes one (threaded, a known adapter, or routine
    gunsmith threading), checked on 2026-11-23:
    - AUG A1 (M13x1 LH, Rat Worx / Dead Air mounts), Model 70 (threaded by a gunsmith), XM177 (its moderator screws
      onto 1/2-28 and came off for birdcages): the AR cans. The M249 takes the AR muzzle devices (1/2-28) but no
      rifle can: real M249 cans are machine-gun cans (SureFire SOCOM556-MG, KAC), a rifle can cooks.
    - SKS (Chinese 14x1 LH threading kits and slip-on adapters, the AK's thread): the AK mount and PBS-1.
    - Thompson (Maxim silencers were sold for it in the 1920s) and Camp Carbine (blowback, threaded by a gunsmith):
      the P45.
    - TEC-9 (its 3/4x10 thread is the MAC's, so AWC's Mk9 screws straight on; a blowback pistol, so pistol cans need
      no booster): every 9mm can, drawn with the main mod's adapter at the shroud's front. Every 9mm can fits every
      9mm gun with the mount since 2026-11-23 (Suppressors.lua: the same stats on all three
      apart).
    - SR-25, FAL, G3, M14 (SureFire SF3P-762 / SFMB-762 devices for each), Remington 700, M24 and PSG-1 (threaded by
      a gunsmith, as the Model 70): the mount and the SOCOM762-RC (Post-93; its lines and MountOn are no-ops without it).
    No mount at all where nothing would fit: MP5SD (integral can). Revolvers take no suppressor (the cylinder gap):
    the Colt Single Action Army has GoM's .45 mount for the TB / TC / TF-45 only since 2026-12-01 (user: "give the
    other devices on colt single"), the other revolvers their own mounts and the -9 / -45 parts less the TS cans.
    The MP5K takes the MP5s' parts since 2026-12-01 (user: "mp5k should get from the mp5 family"; as the MP5K-N). The light machine guns (RPD, M60, M249, AUG HBAR,
    RPK, RPK-74, BAR) take no rifle can, but have their own line since 2026-12-01 (scripts/muzzle_devices.py
    FAMILIES 'L*'): the RPD the AK mount, the M60 the 7.62x51mm one, and the AUG HBAR, a Steyr AUG (user: "part of
    the AUG family which is not russian"), the AUGs' AR mount.

    `canon` sits where the real device would screw on: the rear of the gun's own flash hider (G3, M14 ahead of
    its front sight, XM177's moderator, M249, as GoM's AR-15 birdcage and our HK417) or the TEC-9's barrel
    shroud, else the bore's front, on the bore axis;
    measured from muzzle_audit.py's bore front and the barrel's vertex rings (game units). Our own guns (AUG A1,
    M249, SR-25) have the point and the model lines in their scripts (gen_scripts.py,
    gen_post93_guns.py); GoM's get both here, through GoMAttachments.lua's tables (points on GoM's loaded models,
    lines with DoParam once per script object, MountOn read and written back whole).
--]]

local GoMAttachments = require("GunsOfTien/GoMAttachments")

local MOUNT_MODEL = "MarzGuns.Muzzle_Mount_Device"         -- GoM draws every one of its mounts with this
local AR_MOUNT = "MarzGuns.AR_Muzzle_Mount_Device"
local AR_DEVICES = { "MarzGuns.LR2_Compensator", "MarzGuns.LX_Flashhider", "MarzGuns.Trix42_Muzzlebreak" }
local AR_CANS = { "MarzGuns.MKI_Suppressor", "MarzGuns.NDR_Suppressor" }
local AK = { "MarzGuns.AK_Muzzle_Mount_Device", "MarzGuns.PBS-1_Suppressor" }
local ACP45 = { "MarzGuns.45_Muzzle_Mount_Device", "MarzGuns.P45_Suppressor" }
local NINE_MOUNTS = { "MarzGuns.Pistol_Muzzle_Mount_Device", "GunsOfTien.SMG9_Muzzle_Mount_Device" }
local NINE_CANS = { "GunsOfTien.Mk9_Suppressor", "MarzGuns.M&P_Suppressor", "MarzGuns.Shh9_Suppressor" }
local NATO762 = { "GunsOfTienPost93.SCARH_Muzzle_Mount_Device", "GunsOfTienPost93.SCARH_Suppressor" }

local function join(...)
    local out = {}
    for _, list in ipairs({ ... }) do
        for _, part in ipairs(list) do out[#out + 1] = part end
    end
    return out
end
local AR_ALL = join({ AR_MOUNT }, AR_DEVICES, AR_CANS)

-- part -> the model GoM's guns draw it with (others: the part's own name)
local MODELS = {
    [AR_MOUNT] = MOUNT_MODEL,
    [AK[1]] = MOUNT_MODEL,
    [ACP45[1]] = MOUNT_MODEL,
    [NINE_MOUNTS[1]] = "GunsOfTien.SMG9_Muzzle_Mount_Device",  -- the TEC-9's, at GoM's size (the Mk9's adapter)
    [NINE_MOUNTS[2]] = "GunsOfTien.SMG9_Muzzle_Mount_Device",
}

-- gun -> { parts it takes, `canon` on GoM's model (nil: the gun's script has the point and lines) }
local GUNS = {
    ["MarzGuns.FNC"] = { parts = AR_DEVICES, lines = true },          -- GoM gives it the mount and cans, `canon`
    ["MarzGuns.MINI_14"] = { parts = AR_DEVICES, lines = true },
    ["GunsOfTien.AC556"] = { parts = AR_DEVICES, lines = true },     -- GoM's Mini-14 item copied: its mount and cans
    ["GunsOfTien.GALIL_ARM"] = { parts = AR_DEVICES, lines = true },  -- GoM's FNC item copied: its mount and cans
    ["GunsOfTien.GALIL_SAR"] = { parts = AR_DEVICES, lines = true },
    ["MarzGuns.MODEL_70"] = { parts = AR_ALL, canon = { 0.0, 0.4700, 0.0148 } },
    ["MarzGuns.XM177"] = { parts = AR_ALL, canon = { 0.0, 0.3292, 0.0256 } },     -- the moderator's rear
    ["GunsOfTien.AUG"] = { parts = AR_ALL },
    ["GunsOfTien.M249"] = { parts = join({ AR_MOUNT }, AR_DEVICES) },
    ["MarzGuns.SKS"] = { parts = AK, canon = { 0.0, 0.5310, 0.0221 } },
    ["MarzGuns.THOMPSON"] = { parts = ACP45, canon = { 0.0, 0.3140, 0.0451 } },
    ["MarzGuns.CAMP_CARBINE"] = { parts = ACP45, canon = { 0.0, 0.4466, 0.0151 } },
    ["MarzGuns.TEC9"] = { parts = join(NINE_MOUNTS, NINE_CANS), canon = { 0.0, 0.2088, -0.0405 } },  -- shroud's front
    ["GunsOfTien.SR25"] = { parts = NATO762 },
    -- light machine guns: the mount only (their parts are the table's LMG line, muzzle_devices.py)
    ["GunsOfTien.RPD"] = { parts = { AK[1] } },
    ["GunsOfTienPost93.AUGHBAR"] = { parts = { AR_MOUNT } },
    ["MarzGuns.M60"] = { parts = { NATO762[1] } },
    ["MarzGuns.COLT_SINGLE"] = { parts = { ACP45[1] } },
    -- the FAL's own hider is 9 cm long: from its rear a 4 cm SureFire device left 5 cm of it sticking out ahead, so
    -- `canon` sits 3.98 cm (the SF3P's length) behind the bore's front and the devices cover its front instead
    ["MarzGuns.FAL"] = { parts = NATO762, canon = { 0.0, 0.5114, 0.0259 } },
    ["MarzGuns.G3"] = { parts = NATO762, canon = { 0.0, 0.4277, 0.0362 } },       -- the flash hider's rear
    ["MarzGuns.M14"] = { parts = NATO762, canon = { 0.0, 0.4962, 0.0288 } },      -- the flash suppressor's rear
    ["MarzGuns.M24"] = { parts = NATO762, canon = { 0.0, 0.5043, 0.0137 } },
    ["MarzGuns.PSG1"] = { parts = NATO762, canon = { 0.0, 0.5344, 0.0268 } },
    ["MarzGuns.REMINGTON_700"] = { parts = NATO762, canon = { 0.0, 0.5037, 0.0137 } },
}

for gun, entry in pairs(GUNS) do
    for _, part in ipairs(entry.parts) do
        GoMAttachments.MOUNT_ADD[part] = GoMAttachments.MOUNT_ADD[part] or {}
        table.insert(GoMAttachments.MOUNT_ADD[part], gun)
    end
    if entry.canon or entry.lines then
        local lines = {}
        for _, part in ipairs(entry.parts) do
            lines[#lines + 1] = { part, MODELS[part] or part, "canon" }
        end
        GoMAttachments.LINES[gun] = lines
    end
    if entry.canon then
        GoMAttachments.POINTS[gun] = { canon = entry.canon }        -- GoM's gun models are named as their items
    end
end

-- The real muzzle devices (user, 2026-11-23: "Option A", "Real fit only"; scripts/muzzle_devices.py, generated into
-- MuzzleDevicesTable.lua): flash hiders, compensators and brakes per family, each fitting the guns the real one was made
-- for (MountOn in the devices' own scripts, the main mod's and Post-93's). Stats are GoM's by kind (its LX / Trix42
-- Sound Radius -10 and Volume -2, its LR2 -15 and -4, flat as GoM's since its November 2026 update; all remove the flash), each needs its family's mount, and GoM's guns get their
-- model lines here (ours have them in their scripts). A device built into a gun's mesh (the AK-74's brake, the
-- AR-15's birdcage) stays cosmetic, as GoM has it: the bare gun's stats, the fitted device's full effect (user).
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local DEVICES = require("GunsOfTien/MuzzleDevicesTable")
-- Each kind's bonus on top (user, 2026-11-24, scripts/muzzle_devices.py BONUS): compensator Aiming Time -3 and
-- automatic fire spread x0.9, brake Aiming Time -5 and spread x0.95, flash hider Hit Chance +2; on GoM's LR2 / LX /
-- Trix42 too, appended to GoM's own entries (so their sound follows GoM). Not Recoil Delay: Gunworks' RateOfFire layer
-- sets it to 1 on every registered gun in its Real fire modes, which the Aiming skill already brings to an effective 0.
local KINDS = require("GunsOfTien/MuzzleDeviceKinds")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")

local function bonusOf(kind)
    local b, mods = KINDS[kind], {}
    if b.aim then mods[#mods + 1] = SF.Adjust("AimingTime", b.aim) end
    if b.hit then mods[#mods + 1] = SF.Adjust("HitChance", b.hit) end
    return mods
end

local function addBonus(device, kind, mods)
    for _, mod in ipairs(bonusOf(kind)) do mods[#mods + 1] = mod end
    local spread = KINDS[kind].spread
    if spread then
        RateOfFire.RegisterSpreadPartModifier(device, { sustainedSpreadMult = spread, maxSpreadMult = spread })
    end
    return mods
end

-- A mount is a sleeve at `canon`, where the device hangs too, so a real-size device sat inside it (the AKM slant
-- compensator whole; scripts/muzzle_devices.py SLIM_MOUNT, muzzle_fit_audit.py): on GoM's guns that take one of our
-- devices, the mounts it needs are drawn with the slim model (a line for a part type the gun already lists replaces
-- that line's model: Item.DoParam). Our own guns have the line in their scripts.
local slimmed = {}
local function slimMounts(gun, mounts)
    for _, mount in ipairs(mounts) do
        if KINDS.slimMounts[mount] and not slimmed[gun .. mount] then
            slimmed[gun .. mount] = true
            table.insert(GoMAttachments.LINES[gun], { mount, KINDS.slimMount, "canon" })
        end
    end
end

-- The calibres that had no family (2026-12-01; scripts/muzzle_devices.py MOUNTS, CANON): a mount device each
-- (7.62x54mmR, .30-06, 12 gauge, 9x18mm, .50 AE, .22 LR; the main mod's items, their MountOn in their scripts) for
-- the guns a real part of the family fits, drawn as a short thread collar, and `canon` at the bore's front on GoM's
-- models that have none. Our own guns (SV-98, Kedr, HK416 .22) carry the point and the lines in their scripts.
for gun, offset in pairs(KINDS.canon) do
    GoMAttachments.POINTS[gun] = GoMAttachments.POINTS[gun] or {}
    GoMAttachments.POINTS[gun].canon = offset
end
local stats = {}
for mount, m in pairs(KINDS.mounts) do
    stats[mount] = {}
    for _, gun in ipairs(m.guns) do
        if string.sub(gun, 1, 9) == "MarzGuns." then
            GoMAttachments.LINES[gun] = GoMAttachments.LINES[gun] or {}
            table.insert(GoMAttachments.LINES[gun], { mount, KINDS.shortMount, "canon" })
        end
    end
end

-- A suppressor in the table (`can`: PBS-4, Bramit, Maxim, and Post-93's TGP-V, Salvo 12, Kedr-B, Sparrow 22) has
-- GoM's can stats, the same on every one of its cans, and wears as they do (ConditionMax and its chance per shot in
-- the item's script by class, repairs in fixing_muzzle_devices.txt).
local cans = {}
for device, d in pairs(DEVICES) do
    if d.can then
        stats[device] = {
            SF.Multiply("SoundRadius", 0.3),
            SF.Multiply("SoundVolume", 0.3),
            SF.Multiply("MaxDamage", 0.9),
            SF.Multiply("MinDamage", 0.9),
            SF.Set("SwingSound", d.shot),
            SF.Set("MuzzleFlashModelKey", nil),
        }
        cans[#cans + 1] = device
    elseif d.kind == "choke" then
        -- a shotgun choke (2026-12-01): its spread and range are the item script's part modifiers, which the engine
        -- adds on attach; no sound change, the flash stays
    else
        stats[device] = addBonus(device, d.kind, {
            SF.Adjust("SoundRadius", d.radius),
            SF.Adjust("SoundVolume", d.volume),
            SF.Set("MuzzleFlashModelKey", nil),
        })
    end
    RequiredAttachment.RegisterRequired({ device }, d.mounts)
    if d.replacedBy then
        -- merged into one item (2026-12-01): swapped on saved guns and loose by server/GunsOfTien/RemovedParts.lua
        -- while the sandbox option MigrateSavedParts3 is on; until then the old one keeps working as before
        GunsOfTien_ReplacedParts = GunsOfTien_ReplacedParts or {}
        GunsOfTien_ReplacedParts[device] = d.replacedBy
    end
    for _, gun in ipairs(d.guns) do
        if string.sub(gun, 1, 9) == "MarzGuns." then
            GoMAttachments.LINES[gun] = GoMAttachments.LINES[gun] or {}
            -- a merged device draws that calibre's part on the gun (`models`, muzzle_devices.py MODELS)
            table.insert(GoMAttachments.LINES[gun], { device, d.models and d.models[gun] or device, "canon" })
            slimMounts(gun, d.mounts)
        end
    end
end
-- GoM's three: its registration (AttachmentCustomStats.lua, loaded before ours) plus the bonus; GoM's numbers if absent
local GOM_SOUND = { comp = { -15, -4 }, hider = { -10, -2 }, brake = { -10, -2 } }
for device, kind in pairs(KINDS.gom) do
    local entry, mods = CSA.RegisteredParts[device], {}
    if entry and entry.modifiers then
        for _, mod in ipairs(entry.modifiers) do mods[#mods + 1] = mod end
    else
        mods = { SF.Adjust("SoundRadius", GOM_SOUND[kind][1]), SF.Adjust("SoundVolume", GOM_SOUND[kind][2]),
            SF.Set("MuzzleFlashModelKey", nil) }
    end
    stats[device] = addBonus(device, kind, mods)
end
CSA.RegisterMultipleParts(stats)
require("WeaponSystems/Utils/AttachmentsDurability").RegisterAttachment(cans)

-- Bayonets and muzzle devices, GoM's rule for ours (user, 2026-12-19: "however GoM does it, we need to do the same").
-- GoM's Registries/Bayonets.lua makes all five of its bayonets exclusive with its five muzzle devices, the PBS-1 and
-- the M203 (Gunworks' Bayonet.SetExclusives: no bayonet while one is fitted), and UpgradeExclusives.lua the M9, M5
-- and K98 the other way (no device while one of those is fitted). The M1905 and M1 are left out of the second, so
-- they blocked one way only (a device could go on after the bayonet, not before); the user chose the relaxed side
-- (2026-12-19, "Drop the one-way block"): every bayonet / part pair only one registry holds is dropped from the other
-- too, so the M1905 and M1 take any muzzle device and the M203 either way, as their Upgrade side already did. By kind, not by shape: on the M4A1 its LX and Trix42 clear the M9 by 1-1.5 mm, and are
-- blocked all the same. Ours touch the knife as GoM's do (mesh audit 2026-12-19: the 30-cal and 7.62x51 devices on
-- the M14, G3, Garand, Mosin and M1903, the Salvo 12 on the shotguns), so every can, brake, compensator and flash
-- hider of ours gets the same; the screw-in chokes (25-36 mm clear of every knife) do not.
local BayonetUtil = require("WeaponSystems/Utils/Bayonet")
local UpgradeExclusives = require("WeaponSystems/Utils/UpgradeExclusives")
local BAYONETS = { "MarzGuns.K98_Bayonet_Attachment", "MarzGuns.M5_Bayonet_Attachment", "MarzGuns.M9_Bayonet_Attachment",
    "MarzGuns.M1905_Bayonet_Attachment", "MarzGuns.M1_Bayonet_Attachment" }
local blocked = { NATO762[2] }
for device, entry in pairs(DEVICES) do
    if entry.kind ~= "choke" then blocked[#blocked + 1] = device end
end
local TWO_WAY = { BAYONETS[1], BAYONETS[2], BAYONETS[3] }        -- K98, M5, M9: as GoM's UpgradeExclusives
BayonetUtil.SetExclusives(TWO_WAY, blocked)
for _, bayonet in ipairs(TWO_WAY) do UpgradeExclusives.SetExclusives(bayonet, blocked) end   -- one bayonet a call
-- drop one-way bayonet blocks (GoM's M1905 / M1 vs its devices and the M203); pairs in both registries stay (the
-- sawn-off Mosin barrel, SawnStock.lua, registers itself later both ways)
for _, bayonet in ipairs(BAYONETS) do
    local list, upgrade = BayonetUtil.Exclusives[bayonet], UpgradeExclusives.Exclusives[bayonet] or {}
    for part in pairs(list or {}) do
        if not upgrade[part] then
            list[part] = nil
            if BayonetUtil.Exclusives[part] then BayonetUtil.Exclusives[part][bayonet] = nil end
        end
    end
end

-- GoMAttachments' first apply() ran at its file load, before the muzzle entries above were in its tables, so a mod
-- that read MountOn / model lines between then and OnGameBoot missed every muzzle part (player report, 2026-12-06)
pcall(GoMAttachments.apply)
