--[[
    Guns of Tien - Post-93 -- KBP's RSh-12 assault revolver (user, 2026-12-15), the early version (long vented shroud;
    items_rsh12.txt, scripts/post93/build_rsh12.py), in Gunworks' and Guns of Marz's registries. The later Army-2018
    gun was built too and dropped (user: "let's keep the old rsh12. drop the new one."). Registered as GoM registers
    its Rhino, the other revolver firing from the bottom chamber:
    - the ASh-12's 12.7x55mm (the PS-12 family): the guns and their moon clip in the calibre's family, as GoM lists
      its revolvers and speedloader in ".38 .357";
    - GoM's revolver parts (hammer and cylinder, the cylinder swung out to the left on the reload) and its revolver
      reload, single shots at GoM's 600 rpm;
    - our own 5-round moon clip on Gunworks' speedloader, as GoM's 6-round speedloader on its Python and Rhino;
    - the rails are hidden integrated parts (the Desert Eagle Auto's way), parents of GoM's parts: the top one of its
      pistol sights, the PRL-1 and the red dots, the bottom one of the foregrips; GoM's pistol lasers and lights need
      no parent and keep a foregrip off;
    - a found gun with GoM's Rhino's chances, the rails built in;
    - KBP's placard lists a stock and a "tactical suppressor", never photographed (user, 2026-12-16): the stock is the
      MTs-569 carbine's skeleton stock (GunsOfTienPost93.RSH12_Stock, PartType Stock, a screwdriver by Gunworks'
      rule), on GoM's commonest shoulder stock numbers (its AKS-74U / AS VAL / G36C deployed: Hit +8, Aiming Time -4),
      on a found gun now and then as the APS's holster-stock; the cans are the ASh-12's compact and long ones on its
      12.7x55mm mount (their MountOn lists the gun; ASH12.lua holds their numbers and the mount rule).
--]]

local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local Animations = require("WeaponSystems/Utils/Animations")
local SpeedLoader = require("WeaponSystems/Utils/SpeedLoader")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local UpgradeExclusives = require("WeaponSystems/Utils/UpgradeExclusives")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local GoMReloads = require("GunsOfTien/GoMReloads")
local RED_DOTS = require("GunsOfTienPost93/IronSights").RED_DOTS
for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims", "ReloadsAndAnims/AnimationsFiring",
    "AttachmentCustomStats", "AttachmentsRequiredParts", "PermanentAttachments", "UpgradeExclusives", "SpeedLoader" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local GUNS = { M .. "RSH12" }
local CLIP = M .. "127x55MoonClip5_RSH12"
local STOCK = M .. "RSH12_Stock"
local SIGHTS = { "MarzGuns.PL4_Sight", "MarzGuns.PM2_Sight", "MarzGuns.PS1_Sight", "MarzGuns.PRL1_Scope" }
local POINTERS = { "MarzGuns.PJ-3_Laser", "MarzGuns.PX1_Laser", "MarzGuns.TR-1_Laser", "MarzGuns.LP_Light",
    "MarzGuns.TL_Light" }
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }

-------------------------------------------------
-- Rounds, moon clip, firing, reload
-------------------------------------------------
Ammo.RegisterMultipleItemsWithFamilies({ ["12.7x55mm"] = { GUNS[1], CLIP } })
local REVOLVER = GoMReloads.nonMagazineProfile("revolver_reload", "revolver", true)
REVOLVER.rules = "revolver"
local PARTS = {
    MultipleAttachment = {
        Hammer = { open = "MarzGuns.Hammer_Open", locked = "MarzGuns.Hammer_Close" },
        Cylinder = { open = "MarzGuns.Cylinder_Open", locked = "MarzGuns.Cylinder_Close" },
    },
    cycleTicks = 20,
    force = true,
    reload = {
        MultipleAttachment = {
            Cylinder = { open = "MarzGuns.Cylinder_Reload", locked = "MarzGuns.Cylinder_Close" },
        },
    },
}
for _, gun in ipairs(GUNS) do
    RateOfFire.RegisterWeapon(gun, { rpm = 600, enableSpread = true })
    Animations.RegisterWeaponWithAnimatedParts(gun, PARTS)
    ReloadAnim.RegisterWeapon(gun, REVOLVER)
end
SpeedLoader.RegisterMultipleWeapons({ [GUNS[1]] = CLIP })

-------------------------------------------------
-- The integrated rails
-------------------------------------------------
local railParts = {}
local function rail(gun, side)
    local part = gun .. "_Integrated_Rail_" .. side
    railParts[#railParts + 1] = part
    return part
end
local ups, downs = { rail(GUNS[1], "Up") }, { rail(GUNS[1], "Down") }
RequiredAttachment.RegisterRequired(SIGHTS, ups)
RequiredAttachment.RegisterRequired(RED_DOTS, ups)
RequiredAttachment.RegisterRequired(FOREGRIPS, downs)
local csa = {}
for _, part in ipairs(railParts) do csa[part] = {} end
CSA.RegisterMultipleParts(csa)
PreventRemoval.Register(railParts)
for _, pointer in ipairs(POINTERS) do UpgradeExclusives.SetExclusives(pointer, FOREGRIPS) end

-------------------------------------------------
-- The stock (see the header)
-------------------------------------------------
CSA.RegisterMultipleParts({
    [STOCK] = {
        SF.Adjust("HitChance", 8),
        SF.Adjust("AimingTime", -4),
    },
})

-------------------------------------------------
-- MountOn appended (DoParam replaces the list: read and written back whole, as DeagleAuto.lua does)
-------------------------------------------------
local function appendMountOn(part, guns)
    local script = ScriptManager.instance:getItem(part)
    local item = script and instanceItem(part)
    local current = item and item.getMountOn and item:getMountOn()
    if not current then return end
    local list, seen = {}, {}
    for i = 0, current:size() - 1 do
        local gun = tostring(current:get(i))
        if not seen[gun] then list[#list + 1] = gun end
        seen[gun] = true
    end
    local changed = false
    for _, gun in ipairs(guns) do
        if not seen[gun] then
            list[#list + 1] = gun
            seen[gun] = true
            changed = true
        end
    end
    if changed then script:DoParam("MountOn = " .. table.concat(list, ";")) end
end
local function appendAll()
    for _, parts in ipairs({ SIGHTS, RED_DOTS, POINTERS, FOREGRIPS }) do
        for _, part in ipairs(parts) do appendMountOn(part, GUNS) end
    end
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table): GoM's Rhino's parts and chances, the rails
-- built in, a moon clip now and then
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local gom = spawnTable["MarzGuns.RHINO"] or {}
    for i, gun in ipairs(GUNS) do
        local required = {}
        for _, part in ipairs(gom.required or {}) do required[#required + 1] = part end
        required[#required + 1] = ups[i]
        required[#required + 1] = downs[i]
        local optionals = {}
        for _, entry in ipairs(gom.optionals or {}) do
            local part = string.gsub(entry, ":HPR$", "")
            if not string.find(part, "SpeedLoader", 1, true) then optionals[#optionals + 1] = part end
        end
        optionals[#optionals + 1] = "MarzGuns.ReflexS2_Sight:3"
        optionals[#optionals + 1] = STOCK .. ":5"                -- as the APS's holster-stock
        spawnTable[gun] = { required = required, optionals = optionals }
    end
end

GunsOfTienPost93_RSh12 = { GUNS = GUNS, CLIP = CLIP, STOCK = STOCK }
