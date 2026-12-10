--[[
    Guns of Tien - Post-93 -- the US Navy's Mk 14 Mod 0 Enhanced Battle Rifle (2004; user, 2026-12-10: "MK 14 EBR";
    model scripts/post93/build_mk14.py, CLAUDE.md "Mk 14 Mod 0 EBR"; items_mk14.txt from gen_post93_guns.py mk14())
    in Gunworks' and Guns of Marz's registries.

    An M14 with an 18 in barrel in Sage International's aluminium chassis, registered as GoM's own M14 wherever the
    two are the same gun, and as our HK417 for what the chassis adds:
    - GoM's M14 magazine (MarzGuns.762x51Magazine20_M14, the script's MagazineType as on GoM's M14), drawn on the gun at the
      size the photo's magazine has; in the off hand during the reload the same scaled model (HandMagazines);
    - select fire, Auto / Single (the Navy kept the M14's selector), 725 rpm (Wikipedia: 700-750), spreading more than
      the HK417 (0.2 / 3.2): the M14's action in automatic fire, tamed some by 5 kg and a straight-line stock;
    - GoM's M14 bolt swap (MK14_BOLT: bolt, operating rod and handle, at `bolt_fired`) and GoM's M14 reload
      ("fnc_rifle": rifle magazine rocked in, the handle on the right racked with the left hand over the top);
    - Sage's telescoping stock on Gunworks' FoldingStock (MK14_Integrated_Stock_Folded = pushed in, _Deployed = pulled
      out; one mesh at `stock_folded` / `stock`), with GoM's CAR-15 stock stats when out, as the HK417's;
    - four hidden integrated rails (modelled in the chassis) as parents of GoM's optics (top), foregrips and bipods
      (bottom), lights (left) and lasers (right);
    - the M14's iron sights are fixed and stay under every optic (no sight states);
    - at canon the 7.62x51mm mount device and SOCOM762-RC (their scripts list the gun; GoM's rule makes the can need
      the mount, Guns.lua) and the main mod's 7.62x51mm devices (MuzzleDevicesTable), drawn over its flash hider;
    - a found gun: the bolt, the stock in, the four rails; GoM's M14 magazine at GoM's chance; now and then an optic,
      a bipod or a foregrip (the Navy's guns went out with both).
--]]

local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local GoMReloads = require("GunsOfTien/GoMReloads")
local HandMagazines = require("GunsOfTien/HandMagazines")
local IronSights = require("GunsOfTienPost93/IronSights")
require("GunsOfTienPost93/Guns")             -- the 7.62x51mm mount device and suppressor rule first

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "Bipods", "AttachmentCustomStats", "AttachmentsRequiredParts",
    "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local MK14 = M .. "MK14"
local MAG = "MarzGuns.762x51Magazine20_M14"
local MAG_HAND = M .. "762x51Magazine20_M14_Hand"
local RAIL_UP = M .. "MK14_Integrated_Rail_Up"
local RAIL_DOWN = M .. "MK14_Integrated_Rail_Down"
local RAIL_LEFT = M .. "MK14_Integrated_Rail_Left"
local RAIL_RIGHT = M .. "MK14_Integrated_Rail_Right"
local STOCK_FOLDED = M .. "MK14_Integrated_Stock_Folded"
local STOCK_DEPLOYED = M .. "MK14_Integrated_Stock_Deployed"

-------------------------------------------------
-- Magazine: the one of the item script (MagazineType), as GoM's own M14, which is in no Gunworks magazine profile;
-- GoM already has the magazine in its 7.62x51mm family and its permanent attachments
-------------------------------------------------

-------------------------------------------------
-- Rate of fire
-------------------------------------------------
RateOfFire.RegisterWeapon(MK14, { rpm = 725, enableSpread = true, sustainedSpread = 0.25, maxSpread = 3.6 })
RateOfFire.RegisterSpreadPartModifier(STOCK_DEPLOYED, { sustainedSpreadMult = 0.75, maxSpreadMult = 0.85 })

-------------------------------------------------
-- GoM's M14 bolt swap and reload; the stock
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(MK14, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})
local hand = { [MAG] = MAG_HAND }
HandMagazines.register(MK14, hand)
ReloadAnim.RegisterWeapon(MK14, GoMReloads.profile("fnc_rifle", { partState = { props = HandMagazines.props(hand) } }))
FoldingStock.RegisterWeapon(MK14, {
    attachments = { partType = "StockIntegrated", folded = STOCK_FOLDED, deployed = STOCK_DEPLOYED },
    initialState = "folded",
})
CSA.RegisterMultipleParts({
    [STOCK_FOLDED] = {},
    [STOCK_DEPLOYED] = {
        SF.Adjust("HitChance", 8),
        SF.Adjust("AimingTime", -3),
    },
})

-------------------------------------------------
-- The integrated rails as parents of GoM's parts
-------------------------------------------------
local OPTICS = {}
for _, list in ipairs({ IronSights.RED_DOTS, IronSights.SCOPES }) do
    for _, o in ipairs(list) do OPTICS[#OPTICS + 1] = o end
end
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }
local BIPODS = { "MarzGuns.Bipod_Deployed", "MarzGuns.Bipod_Folded" }
local LIGHTS = { "MarzGuns.BrightPoint-5_Light", "MarzGuns.SR7_Light" }
local LASERS = { "MarzGuns.AimRight_Laser", "MarzGuns.LRX-7_Laser" }
RequiredAttachment.RegisterRequired(OPTICS, { RAIL_UP })
RequiredAttachment.RegisterRequired(FOREGRIPS, { RAIL_DOWN })
RequiredAttachment.RegisterRequired(BIPODS, { RAIL_DOWN })
RequiredAttachment.RegisterRequired(LIGHTS, { RAIL_LEFT })
RequiredAttachment.RegisterRequired(LASERS, { RAIL_RIGHT })
CSA.RegisterMultipleParts({ [RAIL_UP] = {}, [RAIL_DOWN] = {}, [RAIL_LEFT] = {}, [RAIL_RIGHT] = {} })
PreventRemoval.Register({ RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT })

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[MK14] = {
        required = { "MarzGuns.Bolt_Lock", STOCK_FOLDED, RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT },
        optionals = {
            MAG .. ":50",
            "MarzGuns.LR4X_Scope:5", "MarzGuns.TA28_Scope:3", "MarzGuns.ElcanX2_Scope:3", "MarzGuns.TR06X_Scope:3",
            "MarzGuns.LR10X_Scope:2", "MarzGuns.EXPS3_Sight:3", "MarzGuns.Aimpoint_Sight:3",
            "MarzGuns.Bipod_Folded:8", "MarzGuns.MKC_Foregrip:5",
            "MarzGuns.AimRight_Laser:2", "MarzGuns.SR7_Light:2",
        },
    }
end

-------------------------------------------------
-- MountOn appended (DoParam replaces the list, so it is read and written back whole, as HK417.lua does): GoM's M14
-- magazine and its rail parts (the mount device and SOCOM762-RC list the gun in their own scripts)
-------------------------------------------------
local function appendMountOn(partType)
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
    if seen[MK14] then return end
    list[#list + 1] = MK14
    script:DoParam("MountOn = " .. table.concat(list, ";"))
end

local function appendAll()
    appendMountOn(MAG)
    for _, list in ipairs({ OPTICS, FOREGRIPS, BIPODS, LIGHTS, LASERS }) do
        for _, part in ipairs(list) do appendMountOn(part) end
    end
end

-- Item scripts exist from game boot; re-run at every world load because scripts are reloaded on leaving a game; and
-- at once, for mods that list a gun's slots from MountOn when their own Lua loads (see HK417.lua)
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

GunsOfTienPost93_MK14 = { GUN = MK14, MAG = MAG, MAG_HAND = MAG_HAND, STOCK_FOLDED = STOCK_FOLDED,
    STOCK_DEPLOYED = STOCK_DEPLOYED }
