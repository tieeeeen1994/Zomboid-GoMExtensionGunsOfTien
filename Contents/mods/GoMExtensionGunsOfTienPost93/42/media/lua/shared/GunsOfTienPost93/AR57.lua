--[[
    Guns of Tien - Post-93 -- the AR-57 family (user, 2026-12-20) in Gunworks' and Guns of Marz's registries: a
    5.7x28mm blowback upper on an AR-15 lower, fed by the P90's magazine lying on top, its cases dropping through the
    empty magazine well (scripts/post93/build_ar57.py; GoM's M4A1 lower and stock). Two guns: the original quad rail
    upper with a 12 in barrel (AR57) and Panzer Arms' ULT with its M-LOK handguard and 16 in (AR57ULTC). Registered
    as the PS90 Carbine is (PS90.lua), with these differences:
    - flip-up sights, up with no optic and folded under any (IronSights.lua: <gun>_FD);
    - GoM's M4 stock on the lower: Gunworks' FoldingStock with two integral parts, as our HK416 (GoM's CAR-15 stock
      numbers when out);
    - the original upper has rails on all four sides, so it also takes GoM's bipods below; the ULT's handguard has
      M-LOK slots and no rails (its hidden integral rail parts stand in for M-LOK sections, as the PS90's) and takes
      no bipod;
    - the charging handle (right side on the original, a knob on top of the ULT) is back only while racked;
    - 900 rpm is the P90's: no published rate for the full-auto AR57 was found.
    GoM has no top-loading reload: its FAMAS one ("famas_rifle"), as the PS90.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local ChargingHandle = require("GunsOfTien/ChargingHandle")
local GoMReloads = require("GunsOfTien/GoMReloads")
local IronSights = require("GunsOfTienPost93/IronSights")
require("GunsOfTienPost93/Guns")             -- the "5.7x28mm P90" profile first: the AR-57s join it

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims", "Bipods",
    "AttachmentCustomStats", "AttachmentsRequiredParts", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local P90_MAG = M .. "57x28Magazine50_P90"
-- gun -> does its handguard carry a bottom rail long enough for a bipod (the original upper's)
local GUNS = { AR57 = true, AR57ULTC = false }

local OPTICS = {
    "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
    "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
    "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
    "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope",
}
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }
local BIPODS = { "MarzGuns.Bipod_Deployed", "MarzGuns.Bipod_Folded" }
local LIGHTS = { "MarzGuns.BrightPoint-5_Light", "MarzGuns.SR7_Light" }
local LASERS = { "MarzGuns.AimRight_Laser", "MarzGuns.LRX-7_Laser" }

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances

local ALL, WITH_BIPOD = {}, {}
for name, bipod in pairs(GUNS) do
    local gun = M .. name
    ALL[#ALL + 1] = gun
    if bipod then WITH_BIPOD[#WITH_BIPOD + 1] = gun end
    local up, down = gun .. "_Integrated_Rail_Up", gun .. "_Integrated_Rail_Down"
    local left, right = gun .. "_Integrated_Rail_Left", gun .. "_Integrated_Rail_Right"
    local stockIn, stockOut = gun .. "_Integrated_Stock_Folded", gun .. "_Integrated_Stock_Deployed"

    -- the P90's magazine; the PS90's spread (two hands)
    Magazine.RegisterWeaponWithProfile("5.7x28mm P90", gun)
    RateOfFire.RegisterWeapon(gun, { rpm = 900, enableSpread = true, sustainedSpread = 0.05, maxSpread = 0.9 })

    -- GoM's bolt swap (the block over the magazine well), the handle back only while racked, GoM's FAMAS reload
    Animations.RegisterWeaponWithAnimatedParts(gun, ChargingHandle.ANIMATED_PARTS)
    ReloadAnim.RegisterWeapon(gun, GoMReloads.profile("famas_rifle"))
    IronSights.Register(gun)

    -- GoM's M4 stock
    FoldingStock.RegisterWeapon(gun, {
        attachments = { partType = "StockIntegrated", folded = stockIn, deployed = stockOut },
        initialState = "folded",
    })
    CSA.RegisterMultipleParts({
        [stockIn] = {},
        [stockOut] = { SF.Adjust("HitChance", 8), SF.Adjust("AimingTime", -3) },
        [up] = {}, [down] = {}, [left] = {}, [right] = {},
    })

    -- the rails (each side takes one kind, GoM's rule); a can needs the P90's mount device (Guns.lua)
    RequiredAttachment.RegisterRequired(OPTICS, { up })
    RequiredAttachment.RegisterRequired(FOREGRIPS, { down })
    if bipod then RequiredAttachment.RegisterRequired(BIPODS, { down }) end
    RequiredAttachment.RegisterRequired(LIGHTS, { left })
    RequiredAttachment.RegisterRequired(LASERS, { right })
    PreventRemoval.Register({ up, down, left, right })

    -- a found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table): the PS90's chances
    if spawnTable then
        local optionals = {
            P90_MAG .. ":60",
            "MarzGuns.EXPS1_Sight:10", "MarzGuns.EXPS3_Sight:5", "MarzGuns.Aimpoint_Sight:10",
            "MarzGuns.ReflexS2_Sight:5",
            "MarzGuns.Stub_Foregrip:10", "MarzGuns.MKC_Foregrip:10", "MarzGuns.MK2_Foregrip:5",
            "MarzGuns.AimRight_Laser:5", "MarzGuns.LRX-7_Laser:5",
            "MarzGuns.BrightPoint-5_Light:10", "MarzGuns.SR7_Light:10",
        }
        if bipod then optionals[#optionals + 1] = "MarzGuns.Bipod_Folded:2" end
        spawnTable[gun] = {
            required = { "MarzGuns.Bolt_Lock", ChargingHandle.FORWARD, stockIn, up, down, left, right },
            optionals = optionals,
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
    for _, list in ipairs({ OPTICS, FOREGRIPS, LIGHTS, LASERS }) do
        for _, part in ipairs(list) do appendMountOn(part, ALL) end
    end
    for _, part in ipairs(BIPODS) do appendMountOn(part, WITH_BIPOD) end
end

-- Item scripts exist from game boot; re-run at every world load because scripts are reloaded on leaving a game.
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
-- and at once, as PS90.lua (a mod listing a gun's slots from MountOn when its own Lua loads)
pcall(appendAll)

GunsOfTienPost93_AR57 = { GUNS = ALL }
