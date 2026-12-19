--[[
    Guns of Tien - Post-93 -- the FN F2000, F2000 Tactical and F2000 with the LG1 launcher (user, 2026-12-19: "Let's do
    FN2000, M17 and M18"; "F2000 can have a bayonet attached") in Gunworks' and Guns of Marz's registries.
    FIRST PASS, not played yet (TODO.md). Items and models: scripts/post93/gen_f2000_m17.py, build_f2000.py.

    FN's 5.56x45mm bullpup (in production from 2001), registered as Post-93 registers its other STANAG bullpup, the
    MDRx .223, and the AUG A3:
    - magazines: GoM's own "STANAG" profile, drawn at our size (the main mod's _GoT models; a STANAG in the off hand
      is its scaled _Hand item, HandMagazines.lua);
    - rate of fire 850 (FN's figure), spread a step over the AUG A3's 700;
    - the forward ejection chute's door moves on each shot (GoM's Bolt_Fired / Bolt_Lock swap: the F2000 shows no
      bolt); the cocking handle on the left moves only while racked (the main mod's ChargingHandle.lua);
    - held with GoM's SMG grip stance and reloaded with its FAMAS reload, as the AUGs (GripStances.lua);
    - F2000: the 1.6x sight under its cover is a hidden part with no model (the main mod's AUG A1's way, GoM's
      Aimpoint numbers); no top rail, so no other optic;
    - F2000TAC: an integral top rail (GoM's optics) and flip-up sights that fold under any optic (IronSights.lua);
      GoM's optional Picatinny_Rail_Left / _Right (user, 2026-12-19: "the tactical then takes picatinny rails as a
      part"), drawn as short sections on the handguard, its lights and lasers on them (Rails.Register, as the MDRx);
    - F2000GL: the standard gun with FN's LG1 in place of the handguard, GoM's M16A2_M203 way as the Groza-1 with
      GP-25: a hidden Underbarrel part that Gunworks swaps for the launcher weapon F2000GL_LG1 (GoM's 40mm family
      stands for the 40x46mm rounds, its M203 reload);
    - muzzle: GoM's AR family (mount device first, GoM's rule);
    - bayonet: GoM's bayonet knives on the F2000 and the Tactical (Gunworks' registry, as GoM registers its M4A1), not
      on the launcher gun; the main mod's Fixed Bayonet mode finds GunsOfTien.FixedBayonet_F2000 / _F2000TAC.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local Animations = require("WeaponSystems/Utils/Animations")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local Underbarrel = require("WeaponSystems/Utils/Underbarrel")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local ChargingHandle = require("GunsOfTien/ChargingHandle")
local GoMReloads = require("GunsOfTien/GoMReloads")
local HandMagazines = require("GunsOfTien/HandMagazines")
local IronSights = require("GunsOfTienPost93/IronSights")
local Rails = require("GunsOfTien/Rails")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims", "AttachmentCustomStats",
    "AttachmentsRequiredParts", "PermanentAttachments", "Underbarrel", "Bayonets" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local STD = M .. "F2000"
local TAC = M .. "F2000TAC"
local GL = M .. "F2000GL"
local GUNS = { STD, TAC, GL }
local LG1 = M .. "F2000GL_LG1"                       -- the launcher weapon
local LG1_PART = M .. "F2000GL_LG1_Integrated"       -- the rifle's hidden underbarrel part
local SCOPE = M .. "F2000_Integrated_Scope"
local RAIL_UP = M .. "F2000TAC_Integrated_Rail_Up"
local STANAGS = HandMagazines.gomProfile("STANAG")
local OPTICS = {
    "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
    "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
    "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
    "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope",
}
local AR_MUZZLE = { "MarzGuns.AR_Muzzle_Mount_Device", "MarzGuns.MKI_Suppressor", "MarzGuns.NDR_Suppressor",
    "MarzGuns.LR2_Compensator", "MarzGuns.LX_Flashhider", "MarzGuns.Trix42_Muzzlebreak" }
local BAYONETS = { "MarzGuns.M5_Bayonet_Attachment", "MarzGuns.M9_Bayonet_Attachment",
    "MarzGuns.M1905_Bayonet_Attachment", "MarzGuns.M1_Bayonet_Attachment" }
local BAYONET_GUNS = { STD, TAC }

-------------------------------------------------
-- Magazines, rate of fire, the chute door and the cocking handle, GoM's FAMAS reload
-------------------------------------------------
local HAND = HandMagazines.mapOf(STANAGS)
for _, gun in ipairs(GUNS) do
    Magazine.RegisterWeaponWithProfile("STANAG", gun)
    HandMagazines.register(gun, HAND)
    RateOfFire.RegisterWeapon(gun, { rpm = 850, enableSpread = true, sustainedSpread = 0.14, maxSpread = 2.7 })
    Animations.RegisterWeaponWithAnimatedParts(gun, ChargingHandle.ANIMATED_PARTS)
    ReloadAnim.RegisterWeapon(gun, GoMReloads.profile("famas_rifle", { partState = { props = HandMagazines.props(HAND) } }))
end

-------------------------------------------------
-- Integrated parts: the standard gun's 1.6x sight (GoM's Aimpoint numbers, as the AUG A1's 1.5x), the Tactical's rail
-------------------------------------------------
CSA.RegisterMultipleParts({
    [SCOPE] = {
        SF.Adjust("CriticalChance", 1),
        SF.Adjust("HitChance", 2),
        SF.Adjust("MaxSightRange", 2),
        SF.Adjust("MinSightRange", 1),
    },
    [RAIL_UP] = {},
    [LG1_PART] = {},
})
RequiredAttachment.RegisterRequired(OPTICS, { RAIL_UP })
Rails.Register(TAC, { sides = { "Left", "Right" }, lights = true, lasers = true })
IronSights.Register(TAC)

-------------------------------------------------
-- The LG1: GoM's M16A2_M203 way (its Underbarrel.lua, Ammunition.lua "40mm", ReloadAnims.lua "m203_reload")
-------------------------------------------------
Underbarrel.Register({ attachment = LG1_PART, weapon = LG1, model = "self" })
Ammo.RegisterMultipleItemsWithFamilies({ ["40mm"] = { LG1 } })
ReloadAnim.RegisterWeapon(LG1, GoMReloads.nonMagazineProfile("m203_reload", "doublebarrel", true))
PreventRemoval.Register({ SCOPE, RAIL_UP, LG1_PART })

-------------------------------------------------
-- Bayonet: GoM's knives' attachments, as on its M4A1
-------------------------------------------------
local okBayonet, Bayonet = pcall(require, "WeaponSystems/Utils/Bayonet")
if okBayonet and type(Bayonet) == "table" and Bayonet.RegisterMountableWeapon then
    Bayonet.RegisterMountableWeapon(BAYONETS, BAYONET_GUNS)
end

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table): GoM's M4A1 magazines (20 / 25 / 30 at
-- 30 / 20 / 50); the standard gun its sight, the Tactical its rail, GoM's optics, lasers and lights (with their side
-- rail, ":PRR" / ":PRL") at the MDRx's chances, the
-- launcher gun its LG1
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local MAGS = { "MarzGuns.556x45Magazine20_STANAG:30", "MarzGuns.556x45Magazine25_STANAG:20",
        "MarzGuns.556x45Magazine30_STANAG:50" }
    local function entry(required, extra)
        local req = { "MarzGuns.Bolt_Lock", ChargingHandle.FORWARD }
        for _, e in ipairs(required) do req[#req + 1] = e end
        local optionals = {}
        for _, list in ipairs({ MAGS, extra or {} }) do
            for _, e in ipairs(list) do optionals[#optionals + 1] = e end
        end
        return { required = req, optionals = optionals }
    end
    spawnTable[STD] = entry({ SCOPE })
    spawnTable[TAC] = entry({ RAIL_UP }, {
        "MarzGuns.ReflexS2_Sight:5", "MarzGuns.EXPS3_Sight:5", "MarzGuns.EXPS1_Sight:5", "MarzGuns.Aimpoint_Sight:5",
        "MarzGuns.LR4X_Scope:3", "MarzGuns.TA28_Scope:3", "MarzGuns.ElcanX2_Scope:3",
        "MarzGuns.AimRight_Laser:3:PRR", "MarzGuns.LRX-7_Laser:3:PRR",
        "MarzGuns.BrightPoint-5_Light:5:PRL", "MarzGuns.SR7_Light:5:PRL",
    })
    spawnTable[GL] = entry({ SCOPE, LG1_PART })
end

-------------------------------------------------
-- MountOn appended (DoParam replaces the list, so it is read and written back whole, as Guns.lua does)
-------------------------------------------------
local function appendMountOn(partType, guns)
    local script = ScriptManager.instance:getItem(partType)
    if not script then return end
    local item = instanceItem(partType)
    local current = item and item.getMountOn and item:getMountOn()
    local list, seen = {}, {}
    if current then
        for i = 0, current:size() - 1 do
            local e = tostring(current:get(i))
            if not seen[e] then
                seen[e] = true
                list[#list + 1] = e
            end
        end
    end
    local changed = false
    for _, gun in ipairs(guns) do
        if not seen[gun] then
            seen[gun] = true
            list[#list + 1] = gun
            changed = true
        end
    end
    if changed then script:DoParam("MountOn = " .. table.concat(list, ";")) end
end

local function appendAll()
    for _, part in ipairs(OPTICS) do appendMountOn(part, { TAC }) end
    for _, list in ipairs({ STANAGS, AR_MUZZLE }) do
        for _, part in ipairs(list) do appendMountOn(part, GUNS) end
    end
    for _, part in ipairs(BAYONETS) do appendMountOn(part, BAYONET_GUNS) end
end

-- Item scripts exist from game boot; re-run at every world load because scripts are reloaded on leaving a game.
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

GunsOfTienPost93_F2000 = { GUNS = GUNS, STD = STD, TAC = TAC, GL = GL, LG1 = LG1, LG1_PART = LG1_PART, SCOPE = SCOPE,
    RAIL_UP = RAIL_UP }
