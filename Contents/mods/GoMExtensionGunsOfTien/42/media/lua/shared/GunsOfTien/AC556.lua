--[[
    Guns of Tien -- Ruger's AC-556 (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635") in Gunworks'
    and Guns of Marz's registries.

    Ruger's select-fire Mini-14 for police and government buyers (1979), built on GoM's Mini-14 (scripts/build_ac556.py:
    its fire selector and bayonet lug added) and registered as GoM registers its Mini-14 (items_ac556.txt):
    - magazines: GoM's "Mini14" profile (its 10 / 20 / 30, the main mod's Beta C-Mag, Post-93's ProMag 65), the
      magazines' MountOn appended;
    - GoM's Mini-14 bolt (its `Bolt` entry) and reload ("mini14_marz");
    - Auto / Burst / Single at 750 rpm (Ruger's selector; Gunworks' three-round burst), spread as GoM's Mini-14's;
    - GoM's top rail and optics as on its Mini-14, and its bottom, left and right rails on the forend (user,
      2026-12-02: optional rails for the "upgraded" Mini-14; GoM's own rail models at points build_ac556.py finds on
      the wood) with the foregrips, lights and lasers GoM fits its XM177 (Rails.Register); its AR mount and cans
      (MountOn appended) and the main mod's real AR devices (MuzzleFamilies.lua);
    - a found gun as GoM's Mini-14 is found, plus GoM's XM177 chances of a foregrip, light or laser with its rail.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local Animations = require("WeaponSystems/Utils/Animations")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local GoMReloads = require("GunsOfTien/GoMReloads")
local Rails = require("GunsOfTien/Rails")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local AC556 = M .. "AC556"
local MAGS = { "MarzGuns.223Magazine10_Mini14", "MarzGuns.223Magazine20_Mini14", "MarzGuns.223Magazine30_Mini14",
    M .. "223Magazine100_Mini14" }
local MUZZLE = { "MarzGuns.AR_Muzzle_Mount_Device", "MarzGuns.MKI_Suppressor", "MarzGuns.NDR_Suppressor" }

Magazine.RegisterWeaponWithProfile("Mini14", AC556)

Animations.RegisterWeaponWithAnimatedParts(AC556, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})
ReloadAnim.RegisterWeapon(AC556, GoMReloads.profile("mini14_marz"))
RateOfFire.RegisterWeapon(AC556, { rpm = 750, enableSpread = true, sustainedSpread = 0.15, maxSpread = 3.0 })

Rails.Register(AC556, {
    sides = { "Up", "Down", "Left", "Right" },
    optics = { "MarzGuns.EXPS1_Sight", "MarzGuns.EXPS3_Sight", "MarzGuns.ElcanX2_Scope", "MarzGuns.LR10X_Scope",
        "MarzGuns.Aimpoint_Sight", "MarzGuns.TA28_Scope", "MarzGuns.LR4X_Scope", "MarzGuns.OKP3_Sight",
        "MarzGuns.ReflexS2_Sight", "MarzGuns.JS14_Sight", "MarzGuns.Kobra_Sight", "MarzGuns.TR06X_Scope",
        "MarzGuns.PSO1_Scope", "MarzGuns.LRX12X_Scope" },
    foregrips = true, lights = true, lasers = true,
})

-- MountOn appended (DoParam replaces the list: read and written back whole, as Vector.lua does)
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
    for _, list in ipairs({ MAGS, MUZZLE }) do
        for _, part in ipairs(list) do appendMountOn(part, { AC556 }) end
    end
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
local mini = spawnTable and spawnTable["MarzGuns.MINI_14"]
if mini then
    local optionals = {}
    for _, e in ipairs(mini.optionals or {}) do optionals[#optionals + 1] = e end
    optionals[#optionals + 1] = MAGS[4] .. ":1"
    -- GoM's XM177 chances, each with its rail (":PRD" / ":PRL" / ":PRR")
    local xm = spawnTable["MarzGuns.XM177"]
    for _, e in ipairs(xm and xm.optionals or {}) do
        if string.find(e, ":PR[DLR]$") then optionals[#optionals + 1] = e end
    end
    spawnTable[AC556] = { required = { "MarzGuns.Bolt_Lock" }, optionals = optionals }
end

GunsOfTien_AC556 = { GUN = AC556, MAGS = MAGS }
