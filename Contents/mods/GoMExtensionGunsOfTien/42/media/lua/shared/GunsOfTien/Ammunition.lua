--[[
    Guns of Tien -- the new rounds in Gunworks' ammo families, their stat profiles, realistic piercing and the
    7.62x39 US cycling rule.

    How Gunworks uses this (Gunworks_gang_framework WeaponSystems/Utils/Ammo.lua, StatsFactory.lua):
    - A family lists the rounds a magazine or gun can take; RegisterAmmoFamily appends to an existing family, and the
      order is the default reload priority, so ours go after Guns of Marz's (required first below).
    - A profile is an array of modifiers `function(weapon, base)` applied by the "Ammo" StatsFactory layer while
      modData ActiveAmmoProfile names it. Before any layer runs, every stat in an applicable layer's restore set is
      put back to the shadow item's value (script + attachments), so each stat a profile touches must be in a
      restore set, or it compounds or sticks after switching rounds.
    - The attack hook switches the profile when the round about to fire differs from the gun's AmmoType
      (Ammo.AmmoProfileSetter returns early when they are equal), so a gun that only ever fires its script's own
      round never gets an ammo profile. Piercing for those plain rounds is therefore a layer of its own, keyed by
      the gun's current AmmoType, not a profile.

    Sandbox (page GunsOfTien): RealisticPiercing, SubsonicRackRule (1 always rack, 2 unless a PBS-1 is fitted,
    3 never).
--]]

local Ammo = require("WeaponSystems/Utils/Ammo")
local SF = require("WeaponSystems/Utils/StatsFactory")
pcall(require, "MarzWeapons/Registries/Ammunition")

local GunsOfTien = {}

local function vars()
    return SandboxVars and SandboxVars.GunsOfTien
end

local function realisticPiercing()
    local v = vars()
    return v ~= nil and v.RealisticPiercing == true
end

local function subsonicRackRule()
    local v = vars()
    local rule = v and tonumber(v.SubsonicRackRule)
    return rule or 2
end

-- Stats our profiles change that Guns of Marz's restore set does not cover.
Ammo.RegisterRestoreStats({ "ProjectileSpread", "ProjectileWeightCenter", "HitChance" })

-------------------------------------------------
-- Families
-------------------------------------------------
local T = GunsOfTien_AmmoTypes

Ammo.RegisterMultipleAmmoFamilies({
    ["7.62x39mm"] = {
        { type = "GunsOfTien.762x39_Bullet_US", enum = T.BULLET_762x39_US, profile = "GunsOfTien_762x39US" },
        { type = "GunsOfTien.762x39_Bullet_SP", enum = T.BULLET_762x39_SP, profile = "GunsOfTien_762x39SP" },
        { type = "GunsOfTien.762x39_Bullet_SteelCore", enum = T.BULLET_762x39_SteelCore, profile = "GunsOfTien_762x39SteelCore" },
    },
    ["9x19mm"] = {
        { type = "GunsOfTien.9x19_Bullet_Subsonic", enum = T.BULLET_9x19_Subsonic, profile = "GunsOfTien_9x19Subsonic" },
        { type = "GunsOfTien.9x19_Bullet_HollowPoint", enum = T.BULLET_9x19_HollowPoint, profile = "GunsOfTien_9x19HollowPoint" },
        { type = "GunsOfTien.9x19_Bullet_PPP", enum = T.BULLET_9x19_PPP, profile = "GunsOfTien_9x19PPP" },
    },
    [".45 ACP"] = {
        { type = "GunsOfTien.45_Bullet_HollowPoint", enum = T.BULLET_45_HollowPoint, profile = "GunsOfTien_45HollowPoint" },
        { type = "GunsOfTien.45_Bullet_P", enum = T.BULLET_45_P, profile = "GunsOfTien_45P" },
    },
    ["9x39mm"] = {
        { type = "GunsOfTien.9x39_Bullet_SP6", enum = T.BULLET_9x39_SP6, profile = "GunsOfTien_9x39SP6" },
    },
    -- One entry per family in this table: a key written twice is a Lua table key set twice, and the later one
    -- replaces the earlier without a word. 3.25.0 (2026-11-26) added the special rounds audit's loads as second
    -- ".30-06", "7.62x51mm" and "12Gauge" entries, so until 3.27.0 the two soft points and the birdshot were in no
    -- family and no gun or magazine took them (reported 2026-12-01: "birdshot no longer works").
    -- tests/duplicate_keys_test.py checks every Lua table of both mods for it.
    [".30-06"] = {
        { type = "GunsOfTien.3006_Bullet_SP", enum = T.BULLET_3006_SP, profile = "GunsOfTien_RifleSoftPoint" },
        { type = "GunsOfTien.3006_Bullet_M2", enum = T.BULLET_3006_M2, profile = "GunsOfTien_RifleAP" },
    },
    ["7.62x51mm"] = {
        { type = "GunsOfTien.308_Bullet_SP", enum = T.BULLET_308_SP, profile = "GunsOfTien_RifleSoftPoint" },
        { type = "GunsOfTien.762x51_Bullet_M61", enum = T.BULLET_762x51_M61, profile = "GunsOfTien_RifleAP" },
    },
    ["12Gauge"] = {
        { type = "GunsOfTien.12Gauge_Shell_Birdshot", enum = T.SHELL_12G_Birdshot, profile = "GunsOfTien_12GaugeBirdshot" },
        { type = "GunsOfTien.12Gauge_Shell_Flechette", enum = T.SHELL_12G_Flechette, profile = "GunsOfTien_12GaugeFlechette" },
    },
    -- 5.7x28mm (moved from Post-93 on 2026-11-03 for the P90, under its released ids): SS190 here, Post-93 appends
    -- its SB193 and SS197SR to the same family (Gunworks adds to a family, it never replaces one)
    ["5.7x28mm"] = {
        { type = "GunsOfTienPost93.57x28_Bullet", enum = T.BULLET_57x28, profile = "GunsOfTienPost93_57x28SS190" },
    },
    -- .22 LR (2026-11-13): the plain 40 gr lead round nose has no profile (a gun never profiles its own script
    -- round); the special loads follow it. Its guns' magazines join the family where they are defined.
    [".22 LR"] = {
        { type = "GunsOfTien.22LR_Bullet", enum = T.BULLET_22LR },
        { type = "GunsOfTien.22LR_Bullet_Subsonic", enum = T.BULLET_22LR_Subsonic, profile = "GunsOfTien_22LRSubsonic" },
        { type = "GunsOfTien.22LR_Bullet_HollowPoint", enum = T.BULLET_22LR_HollowPoint, profile = "GunsOfTien_22LRHollowPoint" },
        { type = "GunsOfTien.22LR_Bullet_HyperVelocity", enum = T.BULLET_22LR_HyperVelocity, profile = "GunsOfTien_22LRHyperVelocity" },
    },
    -- 7.62x25mm Tokarev and 9x18mm Makarov (2026-11-25), ahead of their guns: the plain rounds have no profile (a gun
    -- never profiles its own script round); their guns' magazines join the family where they are defined
    ["7.62x25mm"] = {
        { type = "GunsOfTien.762x25_Bullet", enum = T.BULLET_762x25 },
        { type = "GunsOfTien.762x25_Bullet_SteelCore", enum = T.BULLET_762x25_SteelCore, profile = "GunsOfTien_762x25SteelCore" },
        { type = "GunsOfTien.762x25_Bullet_Subsonic", enum = T.BULLET_762x25_Subsonic, profile = "GunsOfTien_762x25Subsonic" },
    },
    ["9x18mm"] = {
        { type = "GunsOfTien.9x18_Bullet", enum = T.BULLET_9x18 },
    },
    -- Special rounds audit (2026-11-25): loads before 1993 in Guns of Marz's families (TODO.md); the M61, the M2
    -- and the flechettes are in their families' entries above
    ["5.45x39mm"] = {
        { type = "GunsOfTien.545x39_Bullet_7U1", enum = T.BULLET_545x39_7U1, profile = "GunsOfTien_545x39_7U1" },
        { type = "GunsOfTien.545x39_Bullet_7N10", enum = T.BULLET_545x39_7N10, profile = "GunsOfTien_545x39_7N10" },
    },
    [".38 .357"] = {
        { type = "GunsOfTien.38_Bullet_P", enum = T.BULLET_38_P, profile = "GunsOfTien_38P" },
        { type = "GunsOfTien.38_Bullet_HollowPoint", enum = T.BULLET_38_HollowPoint, profile = "GunsOfTien_HandgunHollowPoint" },
        { type = "GunsOfTien.357_Bullet_HollowPoint", enum = T.BULLET_357_HollowPoint, profile = "GunsOfTien_HandgunHollowPoint" },
    },
    [".44 Magnum"] = {
        { type = "GunsOfTien.44_Bullet_Special", enum = T.BULLET_44_Special, profile = "GunsOfTien_44Special" },
        { type = "GunsOfTien.44_Bullet_HollowPoint", enum = T.BULLET_44_HollowPoint, profile = "GunsOfTien_HandgunHollowPoint" },
    },
    ["7.62x54mm"] = {
        { type = "GunsOfTien.762x54_Bullet_B32", enum = T.BULLET_762x54_B32, profile = "GunsOfTien_762x54B32" },
    },
})
-- the P90's magazine (the P90, Post-93's P90 TR and PS90); Post-93 adds the Five-seveN's
Ammo.RegisterMultipleItemsWithFamilies({ ["5.7x28mm"] = { "GunsOfTienPost93.57x28Magazine50_P90" } })

-------------------------------------------------
-- Profiles
-------------------------------------------------
-- Helpers return a group of modifiers; list() flattens groups and single modifiers into one profile.
local function damage(factor)
    return { SF.Multiply("MaxDamage", factor), SF.Multiply("MinDamage", factor) }
end

local function sound(factor)
    return { SF.Multiply("SoundRadius", factor), SF.Multiply("SoundVolume", factor) }
end

local function pierce(targets)
    return { SF.Set("PiercingBullets", targets > 1), SF.Set("MaxHitCount", targets) }
end

local function list(...)
    local out = {}
    for _, value in ipairs({ ... }) do
        if type(value) == "table" then
            for _, modifier in ipairs(value) do out[#out + 1] = modifier end
        else
            out[#out + 1] = value
        end
    end
    return out
end

-- Does the gun have this part fitted?
local function hasPart(weapon, fullType)
    local parts = weapon:getAllWeaponParts()
    if not parts then return false end
    for i = 0, parts:size() - 1 do
        local part = parts:get(i)
        if part and part:getFullType() == fullType then return true end
    end
    return false
end

local PBS1 = "MarzGuns.PBS-1_Suppressor"

-- The US round burns too little powder to work an AK's gas system; the PBS-1's back pressure pushes enough gas into
-- the gas port to cycle it (the round and the suppressor were made as a pair).
function GunsOfTien.subsonicNeedsRack(weapon)
    local rule = subsonicRackRule()
    if rule == 1 then return true end
    if rule == 3 then return false end
    return not hasPart(weapon, PBS1)
end

-- Balanced on Guns of Marz's own 5.56 numbers (user, 2026-11-25: "let's balance our ammunition according to GoM's
-- balance"; GoM's Registries/Ammunition.lua): armour piercing x0.85, crit damage x0.95, crit chance x0.9, 5 targets
-- for a calibre's best penetrator, lesser ones a target fewer and a step more damage each (user: "whatever has a
-- higher pierce tech will get more pierces but lower damage"); hollow and soft points x1.2, x1.15, x1.05, wear
-- x0.85; overpressure (+P+, hyper velocity) x1.5, x1.5, x1.05, wear x0.5, 2 targets; +P half way (crit chance as the others); rifle subsonics
-- x0.4, sound x0.5, wear x2; a milder commercial round GoM's civilian x0.7, x0.8, x0.9, wear x1.5. Pistol
-- subsonics keep their own numbers (a heavy pistol bullet loses little; GoM has no pistol subsonic), shotgun
-- loads too (no GoM equivalent beyond the slug). The comments below predate this and give the reasons only.
Ammo.RegisterMultipleAmmoStats({
    ["GunsOfTien_762x39US"] = list(
        damage(0.4),
        sound(0.5),
        SF.Multiply("ConditionLowerChanceOneIn", 2.0),
        function(weapon)
            weapon:setRackAfterShoot(GunsOfTien.subsonicNeedsRack(weapon))
        end
    ),
    ["GunsOfTien_762x39SP"] = list(
        damage(1.2),
        SF.Multiply("CritDmgMultiplier", 1.15),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.85),
        pierce(1)
    ),
    ["GunsOfTien_762x39SteelCore"] = list(
        damage(0.85),
        SF.Multiply("CritDmgMultiplier", 0.95),
        SF.Multiply("CriticalChance", 0.9),
        pierce(5)
    ),
    ["GunsOfTien_9x19Subsonic"] = list(
        damage(0.85),
        sound(0.7)
    ),
    ["GunsOfTien_9x19HollowPoint"] = list(
        damage(1.2),
        SF.Multiply("CritDmgMultiplier", 1.15),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.85)
    ),
    ["GunsOfTien_9x19PPP"] = list(
        damage(1.5),
        SF.Multiply("CritDmgMultiplier", 1.5),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.5),
        pierce(2)
    ),
    ["GunsOfTien_45HollowPoint"] = list(
        damage(1.2),
        SF.Multiply("CritDmgMultiplier", 1.15),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.85)
    ),
    ["GunsOfTien_45P"] = list(
        damage(1.25),
        SF.Multiply("CritDmgMultiplier", 1.25),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.75)
    ),
    ["GunsOfTien_9x39SP6"] = list(
        damage(0.85),
        SF.Multiply("CritDmgMultiplier", 0.95),
        SF.Multiply("CriticalChance", 0.9),
        pierce(5)
    ),
    ["GunsOfTien_RifleSoftPoint"] = list(
        damage(1.2),
        SF.Multiply("CritDmgMultiplier", 1.15),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.85),
        pierce(1)
    ),
    -- Pellets only exist on RangeFalloff guns (every GoM shotgun: 9 pellets, 9 hits, and the native code returns at
    -- most 9 pellet records). Each pellet rolls its own hit and damage, so lower damage per pellet, a wider pattern
    -- and a shorter reach make it deadly up close and weak beyond a few tiles. A crit multiplies every pellet hit
    -- (GoM shotguns: 70% chance, ×12), so both are cut too.
    ["GunsOfTien_12GaugeBirdshot"] = list(
        damage(0.3),
        SF.Multiply("CriticalChance", 0.4),
        SF.Multiply("CritDmgMultiplier", 0.5),
        SF.Multiply("MaxRange", 0.5),
        function(weapon)
            weapon:setProjectileSpread(math.max(0.3, weapon:getProjectileSpread() * 2.0))
        end
    ),
    -- 5.7x28mm SS190 (Post-93's profile name kept): the P90s' script round, which Gunworks never profiles on them, so
    -- this only restores the standard piercing when a gun switches back from SB193 / SS197SR (Post-93)
    ["GunsOfTienPost93_57x28SS190"] = list(pierce(2)),
    -- .22 LR special loads (2026-11-13), against the plain 40 gr high-velocity lead round nose. Subsonic (40 gr,
    -- about 1050 fps): no sonic crack, the quietest load there is behind a suppressor, so quieter than the 9x19
    -- subsonic's x0.7. Hollow point (36 gr copper-plated, CCI Mini-Mag HP, 1963): the 9x19 / .45 hollow points'
    -- numbers. Hyper velocity (32 gr copper-plated hollow point at about 1640 fps, CCI Stinger, 1976): hits
    -- hardest, is louder and wears the gun a little more (a longer case, more powder).
    -- A self-loading .22 (blowback, tuned for high-velocity rounds) is not cycled by a subsonic round, so it has to
    -- be racked after every shot. The gun decides, no option: `base` is the gun's own item with its parts
    -- (StatsFactory restores RackAfterShot from it before any layer runs), so a revolver (no chamber) and a manual
    -- action (racks anyway) are left as they are, and the plain round gives the gun its own setting back.
    ["GunsOfTien_22LRSubsonic"] = list(
        damage(0.85),
        sound(0.6),
        function(weapon, base)
            if base and base:haveChamber() and not base:isRackAfterShoot() then
                weapon:setRackAfterShoot(true)
            end
        end
    ),
    ["GunsOfTien_22LRHollowPoint"] = list(
        damage(1.2),
        SF.Multiply("CritDmgMultiplier", 1.15),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.85)
    ),
    ["GunsOfTien_22LRHyperVelocity"] = list(
        damage(1.5),
        SF.Multiply("CritDmgMultiplier", 1.5),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.5),
        pierce(2)
    ),
    -- 7.62x25mm special loads (2026-11-25), against the plain Soviet P (85 gr lead-core FMJ). Steel core (Soviet Pst,
    -- 57-N-134s): the 7.62x39 steel core's numbers with a pistol round's reach through, 2 targets. Subsonic
    -- (China's heavy pointed round for the suppressed Type 64): the 9x19 subsonic's
    ["GunsOfTien_762x25SteelCore"] = list(
        damage(0.85),
        SF.Multiply("CritDmgMultiplier", 0.95),
        SF.Multiply("CriticalChance", 0.9),
        pierce(5)
    ),
    ["GunsOfTien_762x25Subsonic"] = list(
        damage(0.85),
        sound(0.7)
    ),
    -- Special rounds audit (2026-11-25). Armour piercing rifle rounds (7.62x51 M61, .30-06 M2): the 7.62x39 steel
    -- core's numbers, one target more than the plain round's realistic piercing (2)
    ["GunsOfTien_RifleAP"] = list(
        damage(0.85),
        SF.Multiply("CritDmgMultiplier", 0.95),
        SF.Multiply("CriticalChance", 0.9),
        pierce(5)
    ),
    -- 7U1 (1985): the AKS-74UB's subsonic round, made for its PBS-4 suppressor, so no racking rule; a light
    -- round slowed below the speed of sound hits about as weakly as the 7.62x39 US
    ["GunsOfTien_545x39_7U1"] = list(
        damage(0.4),
        sound(0.5),
        SF.Multiply("ConditionLowerChanceOneIn", 2.0),
        pierce(1)
    ),
    -- 7N10 (1992): the 7N6 with a stronger steel core, one target more than the plain 7N6's 3, without its
    -- tumbling (crit chance)
    ["GunsOfTien_545x39_7N10"] = list(
        damage(0.9),
        pierce(4)
    ),
    -- .38 Special +P (1974): as the .45 +P
    ["GunsOfTien_38P"] = list(
        damage(1.25),
        SF.Multiply("CritDmgMultiplier", 1.25),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.75)
    ),
    -- revolver hollow points (.38 Special, .357 Magnum 1963; .44 Magnum): the 9x19 / .45 hollow points' numbers
    ["GunsOfTien_HandgunHollowPoint"] = list(
        damage(1.2),
        SF.Multiply("CritDmgMultiplier", 1.15),
        SF.Multiply("CriticalChance", 1.05),
        SF.Multiply("ConditionLowerChanceOneIn", 0.85)
    ),
    -- .44 Special (1907) in a .44 Magnum gun: a much milder round, quieter, kinder to the gun
    ["GunsOfTien_44Special"] = list(
        damage(0.7),
        SF.Multiply("CritDmgMultiplier", 0.8),
        SF.Multiply("CriticalChance", 0.9),
        SF.Multiply("ConditionLowerChanceOneIn", 1.5),
        sound(0.75)
    ),
    -- 12 gauge flechettes (1960s): darts keep their speed and fly straight, so further and tighter than buckshot,
    -- each hitting lighter
    ["GunsOfTien_12GaugeFlechette"] = list(
        damage(0.6),
        SF.Multiply("CritDmgMultiplier", 0.8),
        SF.Multiply("MaxRange", 1.3),
        function(weapon)
            weapon:setProjectileSpread(weapon:getProjectileSpread() * 0.6)
        end
    ),
    -- 7.62x54R B-32 (1932) armour piercing incendiary: the fire (Incendiary.lua) does the killing, the bullet as
    -- little (user, 2026-12-18; it was x0.9; x0.01 like Post-93's Dragon's Breath until 2026-12-19, now x0.05)
    ["GunsOfTien_762x54B32"] = list(
        damage(0.05),
        SF.Multiply("CriticalChance", 0.3),
        SF.Multiply("CritDmgMultiplier", 0.5),
        pierce(4)
    ),
})

-------------------------------------------------
-- Realistic piercing for the plain rounds (a layer, see the top comment)
-------------------------------------------------
-- AmmoType enum -> modifiers while RealisticPiercing is on. Full metal jacket rifle rounds pass through a zombie
-- into the one behind it; GoM gives every rifle MaxHitCount 1, so its PiercingBullets = true does nothing. Plain
-- .30-30 is what real .30-30 almost always is, a flat-nosed soft point (pointed bullets are unsafe in a tube
-- magazine). GoM's plain 5.45 is the 7N6: steel core, and it tumbles.
local PLAIN_ROUNDS = {}

local function addPlain(enum, modifiers)
    if enum then PLAIN_ROUNDS[enum] = modifiers end
end

local SW = SWMG_AmmoTypes or {}
local fmj = list(pierce(2))
addPlain(SW.BULLET_3006, fmj)
addPlain(SW.BULLET_762x51, fmj)
addPlain(SW.BULLET_308, fmj)
addPlain(AmmoType.BULLETS_308, fmj)
addPlain(SW.BULLET_3030, list(pierce(1)))
addPlain(AmmoType.BULLETS_3030, list(pierce(1)))
addPlain(SW.BULLET_545x39, list(pierce(3), SF.Multiply("CriticalChance", 1.1)))
-- the plain 7.62x54R is the rifle round it is (Soviet LPS steel-cored ball), as the 7.62x51 (2026-11-25)
addPlain(SW.BULLET_762x54, fmj)

local function plainModifiers(weapon)
    if not weapon or not weapon.getAmmoType then return nil end
    local enum = weapon:getAmmoType()
    return enum and PLAIN_ROUNDS[enum] or nil
end

local layerRegistered = false
for _, layer in ipairs(SF.ModifierLayers or {}) do
    if layer.id == "GunsOfTien_RealisticPiercing" then layerRegistered = true end
end
if not layerRegistered then
    SF.RegisterModifierLayer("GunsOfTien_RealisticPiercing",
        function(weapon)
            if not realisticPiercing() then return nil end
            return plainModifiers(weapon)
        end,
        -- Restored whenever the layer applies, so turning the option off puts GoM's values back.
        { PiercingBullets = true, MaxHitCount = true, CriticalChance = true },
        function(weapon)
            return plainModifiers(weapon) ~= nil
        end)
end

-- The US round's cycling follows a PBS-1 fitted or removed through Gunworks alone (2026-11-04): its upgrade and
-- removal hooks re-apply the modifiers on the server and call StatsSync.SendToClients, whose revision makes the
-- owner's client re-apply the held gun's; every equip re-applies too. Until then this file wrapped
-- Ammo.AmmoProfileSetter to notice the change at the next shot.

return GunsOfTien
