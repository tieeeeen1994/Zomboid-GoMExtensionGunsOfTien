--[[
    Guns of Tien - Post-93 -- the KelTec P50, the CMMG Banshee Mk57s and ProMag's 55-round Five-seveN drum (user,
    2026-12-20: "Let's do P50 and Banshee Mk57", "let's also add extended five-seven mags") in Gunworks' and Guns of
    Marz's registries (scripts/post93/build_p50_mk57.py, build_fiveseven_drum.py, gen_p50_mk57.py).
    - P50 (2021): a pistol on the P90's 50-round magazine, held as one (GoM's MP5K reload, "handgun2", as the P90
      TR), semi-automatic (RealSingleFire.lua), its charging handle back only while racked, GoM's optics on its top
      rail, on its bottom one GoM's foregrips or its pistol lights and lasers (no parent needed), one keeping the
      other off as on the Desert Eagle Auto (both rails hidden integral parts); the 5.7x28mm mount device, SP90 and the main mod's 5.7 muzzle parts.
    - Banshee Mk57, 5 in and 8 in (2018): an AR on the Five-seveN's magazines (the 20, the 30 and the drum),
      semi-automatic, GoM's AR bolt and its AR15 reload, CMMG's RipStock (Gunworks' FoldingStock, the HK416's numbers
      when out), an M-LOK handguard (four hidden integral rail parts: optics, lights, lasers, foregrips; no bipod),
      flip-up sights that fold under any optic (IronSights.lua).
    - The drum joins the "5.7x28mm Five-seveN" magazine profile, so the Five-seveN takes it too.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")
local UpgradeExclusives = require("WeaponSystems/Utils/UpgradeExclusives")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local ChargingHandle = require("GunsOfTien/ChargingHandle")
local GoMReloads = require("GunsOfTien/GoMReloads")
local IronSights = require("GunsOfTienPost93/IronSights")
require("GunsOfTienPost93/Guns")             -- the "5.7x28mm P90" and "5.7x28mm Five-seveN" profiles first

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "AttachmentCustomStats", "AttachmentsRequiredParts",
    "PermanentAttachments", "UpgradeExclusives" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local P50 = M .. "P50"
local BANSHEES = { M .. "BANSHEE5", M .. "BANSHEE8" }
local P90_MAG = M .. "57x28Magazine50_P90"
local DRUM = M .. "57x28Magazine55_FIVESEVEN"
local FS_MAGS = { M .. "57x28Magazine20_FIVESEVEN", M .. "57x28Magazine30_FIVESEVEN", DRUM }

local OPTICS = {
    "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
    "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
    "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
    "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope",
}
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }
local LIGHTS = { "MarzGuns.BrightPoint-5_Light", "MarzGuns.SR7_Light" }
local LASERS = { "MarzGuns.AimRight_Laser", "MarzGuns.LRX-7_Laser" }
local POINTERS = { "MarzGuns.PJ-3_Laser", "MarzGuns.PX1_Laser", "MarzGuns.TR-1_Laser", "MarzGuns.LP_Light",
    "MarzGuns.TL_Light" }

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances

-------------------------------------------------
-- The drum: one more magazine of the Five-seveN's profile and of the 5.7x28mm family
-------------------------------------------------
Magazine.RegisterMagazineProfile("5.7x28mm Five-seveN", { DRUM })           -- appended to Guns.lua's
Ammo.RegisterMultipleItemsWithFamilies({ ["5.7x28mm"] = { DRUM } })

-------------------------------------------------
-- P50
-------------------------------------------------
local P50_UP, P50_DOWN = P50 .. "_Integrated_Rail_Up", P50 .. "_Integrated_Rail_Down"
Magazine.RegisterWeaponWithProfile("5.7x28mm P90", P50)
Animations.RegisterWeaponWithAnimatedParts(P50, ChargingHandle.ANIMATED_PARTS)
ReloadAnim.RegisterWeapon(P50, GoMReloads.profile("handgun2"))
RequiredAttachment.RegisterRequired(OPTICS, { P50_UP })
RequiredAttachment.RegisterRequired(FOREGRIPS, { P50_DOWN })
CSA.RegisterMultipleParts({ [P50_UP] = {}, [P50_DOWN] = {} })
PreventRemoval.Register({ P50_UP, P50_DOWN })
for _, pointer in ipairs(POINTERS) do UpgradeExclusives.SetExclusives(pointer, FOREGRIPS) end
if spawnTable then
    spawnTable[P50] = {
        required = { "MarzGuns.Bolt_Lock", ChargingHandle.FORWARD, P50_UP, P50_DOWN },
        optionals = {
            P90_MAG .. ":60",
            "MarzGuns.EXPS1_Sight:5", "MarzGuns.Aimpoint_Sight:10", "MarzGuns.ReflexS2_Sight:10",
            -- GoM's pistols' chances; no foregrip, GoM's spawner does not ask UpgradeExclusives
            "MarzGuns.PJ-3_Laser:5", "MarzGuns.PX1_Laser:5", "MarzGuns.TR-1_Laser:5",
            "MarzGuns.LP_Light:5", "MarzGuns.TL_Light:5",
        },
    }
end

-------------------------------------------------
-- Banshee Mk57s
-------------------------------------------------
for _, gun in ipairs(BANSHEES) do
    local up, down = gun .. "_Integrated_Rail_Up", gun .. "_Integrated_Rail_Down"
    local left, right = gun .. "_Integrated_Rail_Left", gun .. "_Integrated_Rail_Right"
    local stockIn, stockOut = gun .. "_Integrated_Stock_Folded", gun .. "_Integrated_Stock_Deployed"

    Magazine.RegisterWeaponWithProfile("5.7x28mm Five-seveN", gun)
    -- GoM's AR bolt (its M4A1's body has the charging handle), GoM's AR15 reload with its bolt catch rule
    Animations.RegisterWeaponWithAnimatedParts(gun, {
        SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
        cycleTicks = 3,
    })
    ReloadAnim.RegisterWeapon(gun, GoMReloads.profile("ar15_rifle", { rules = "boltCatchAfterEmptyInsert" }))
    require("GunsOfTien/HoldOpen").register(gun)
    IronSights.Register(gun)

    FoldingStock.RegisterWeapon(gun, {
        attachments = { partType = "StockIntegrated", folded = stockIn, deployed = stockOut },
        initialState = "folded",
    })
    CSA.RegisterMultipleParts({
        [stockIn] = {},
        [stockOut] = { SF.Adjust("HitChance", 8), SF.Adjust("AimingTime", -3) },
        [up] = {}, [down] = {}, [left] = {}, [right] = {},
    })
    RequiredAttachment.RegisterRequired(OPTICS, { up })
    RequiredAttachment.RegisterRequired(FOREGRIPS, { down })
    RequiredAttachment.RegisterRequired(LIGHTS, { left })
    RequiredAttachment.RegisterRequired(LASERS, { right })
    PreventRemoval.Register({ up, down, left, right })

    if spawnTable then
        spawnTable[gun] = {
            required = { "MarzGuns.Bolt_Lock", stockIn, up, down, left, right },
            optionals = {
                FS_MAGS[1] .. ":60", FS_MAGS[2] .. ":8", DRUM .. ":2",
                "MarzGuns.EXPS1_Sight:10", "MarzGuns.EXPS3_Sight:5", "MarzGuns.Aimpoint_Sight:10",
                "MarzGuns.ReflexS2_Sight:5",
                "MarzGuns.Stub_Foregrip:10", "MarzGuns.MKC_Foregrip:10", "MarzGuns.MK2_Foregrip:5",
                "MarzGuns.AimRight_Laser:5", "MarzGuns.LRX-7_Laser:5",
                "MarzGuns.BrightPoint-5_Light:10", "MarzGuns.SR7_Light:10",
            },
        }
    end
end

-------------------------------------------------
-- MountOn appended (DoParam replaces the list, so it is read and written back whole, as PS90.lua does)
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
    for _, part in ipairs(OPTICS) do appendMountOn(part, { P50, BANSHEES[1], BANSHEES[2] }) end
    for _, part in ipairs(FOREGRIPS) do appendMountOn(part, { P50, BANSHEES[1], BANSHEES[2] }) end
    for _, part in ipairs(POINTERS) do appendMountOn(part, { P50 }) end
    for _, list in ipairs({ LIGHTS, LASERS }) do
        for _, part in ipairs(list) do appendMountOn(part, BANSHEES) end
    end
    for i = 1, 2 do appendMountOn(FS_MAGS[i], BANSHEES) end      -- the drum lists them in its script
end

Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

GunsOfTienPost93_P50Mk57 = { P50 = P50, BANSHEES = BANSHEES, DRUM = DRUM }
