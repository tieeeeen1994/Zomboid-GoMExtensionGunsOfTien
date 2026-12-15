--[[
    Guns of Tien - Post-93 -- KBP's RSh-12 assault revolver (user, 2026-12-15), both real versions, in Gunworks' and
    Guns of Marz's registries: the early RSh-12 (long vented shroud) and the one shown from Army-2018 on, "RSh-12 (2018)"
    (short frame, muzzle brake, side rails; items_rsh12.txt, scripts/post93/build_rsh12.py). Registered as GoM registers
    its Rhino, the other revolver firing from the bottom chamber:
    - the ASh-12's 12.7x55mm (the PS-12 family): the guns and their moon clip in the calibre's family, as GoM lists
      its revolvers and speedloader in ".38 .357";
    - GoM's revolver parts (hammer and cylinder, the cylinder swung out to the left on the reload) and its revolver
      reload, single shots at GoM's 600 rpm;
    - our own 5-round moon clip on Gunworks' speedloader, as GoM's 6-round speedloader on its Python and Rhino;
    - the rails are hidden integrated parts (the Desert Eagle Auto's way), parents of GoM's parts: the top one of its
      pistol sights, the PRL-1 and the red dots, the bottom one of the foregrips; GoM's pistol lasers and lights need
      no parent and keep a foregrip off; the 2018 gun's side rails take GoM's rifle lights (left) and lasers (right),
      the ASh-12's;
    - a found gun with GoM's Rhino's chances, the rails built in.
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
local GoMReloads = require("GunsOfTien/GoMReloads")
local RED_DOTS = require("GunsOfTienPost93/IronSights").RED_DOTS
for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims", "ReloadsAndAnims/AnimationsFiring",
    "AttachmentCustomStats", "AttachmentsRequiredParts", "PermanentAttachments", "UpgradeExclusives", "SpeedLoader" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local GUNS = { M .. "RSH12", M .. "RSH12M" }
local CLIP = M .. "127x55MoonClip5_RSH12"
local SIGHTS = { "MarzGuns.PL4_Sight", "MarzGuns.PM2_Sight", "MarzGuns.PS1_Sight", "MarzGuns.PRL1_Scope" }
local POINTERS = { "MarzGuns.PJ-3_Laser", "MarzGuns.PX1_Laser", "MarzGuns.TR-1_Laser", "MarzGuns.LP_Light",
    "MarzGuns.TL_Light" }
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }
local LIGHTS = { "MarzGuns.BrightPoint-5_Light", "MarzGuns.SR7_Light" }
local LASERS = { "MarzGuns.AimRight_Laser", "MarzGuns.LRX-7_Laser" }

-------------------------------------------------
-- Rounds, moon clip, firing, reload
-------------------------------------------------
Ammo.RegisterMultipleItemsWithFamilies({ ["12.7x55mm"] = { GUNS[1], GUNS[2], CLIP } })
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
SpeedLoader.RegisterMultipleWeapons({ [GUNS[1]] = CLIP, [GUNS[2]] = CLIP })

-------------------------------------------------
-- The integrated rails
-------------------------------------------------
local railParts = {}
local function rail(gun, side)
    local part = gun .. "_Integrated_Rail_" .. side
    railParts[#railParts + 1] = part
    return part
end
local ups, downs = { rail(GUNS[1], "Up"), rail(GUNS[2], "Up") }, { rail(GUNS[1], "Down"), rail(GUNS[2], "Down") }
local left, right = rail(GUNS[2], "Left"), rail(GUNS[2], "Right")
-- any of the listed parents will do (Gunworks' RequiredAttachment), so one list serves both guns
RequiredAttachment.RegisterRequired(SIGHTS, ups)
RequiredAttachment.RegisterRequired(RED_DOTS, ups)
RequiredAttachment.RegisterRequired(FOREGRIPS, downs)
RequiredAttachment.RegisterRequired(LIGHTS, { left })
RequiredAttachment.RegisterRequired(LASERS, { right })
local csa = {}
for _, part in ipairs(railParts) do csa[part] = {} end
CSA.RegisterMultipleParts(csa)
PreventRemoval.Register(railParts)
for _, pointer in ipairs(POINTERS) do UpgradeExclusives.SetExclusives(pointer, FOREGRIPS) end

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
    for _, parts in ipairs({ LIGHTS, LASERS }) do
        for _, part in ipairs(parts) do appendMountOn(part, { GUNS[2] }) end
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
        if i == 2 then
            required[#required + 1] = left
            required[#required + 1] = right
        end
        local optionals = {}
        for _, entry in ipairs(gom.optionals or {}) do
            local part = string.gsub(entry, ":HPR$", "")
            if not string.find(part, "SpeedLoader", 1, true) then optionals[#optionals + 1] = part end
        end
        optionals[#optionals + 1] = "MarzGuns.ReflexS2_Sight:3"
        spawnTable[gun] = { required = required, optionals = optionals }
    end
end

GunsOfTienPost93_RSh12 = { GUNS = GUNS, CLIP = CLIP }
