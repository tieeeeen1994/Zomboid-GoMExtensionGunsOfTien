--[[
    Guns of Tien - Post-93 -- the SIG Sauer M17 and M18 (user, 2026-12-19: "Let's do FN2000, M17 and M18"; coyote,
    magazines 17 + 21 + 23) in Gunworks' and Guns of Marz's registries. FIRST PASS, not played yet (TODO.md). Items and
    models: scripts/post93/gen_f2000_m17.py, build_m17.py.

    The US services' 9x19mm pistols of 2017, registered as GoM registers its Glock 17 and as the main mod registers
    its Glock 21:
    - one magazine profile for both guns (17, SIG's 21 and its 23-round extended magazine), in GoM's "9x19mm" family;
    - the slide swapped on each shot (GoM's Slide_Fired / Slide_Lock), GoM's pistol reload;
    - GoM's pistol parts as on its Glock 17: the Beretta mount and its sights, the PJ-3 / PX1 / TR-1 lasers (each with
      its beam: the item scripts carry the lines, Lasers.lua) and the LP / TL lights on the dust cover's rail, GoM's
      9mm pistol mount device with its M&P and Shh9 suppressors and the main mod's AWC Mk9;
    - a found gun as GoM's Glock 17 comes: the 17 at 50, the 21 at 10 and the 23 at 3, a sight with the mount (":BM"),
      lasers and lights at 5.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local Animations = require("WeaponSystems/Utils/Animations")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")

for _, file in ipairs({ "Ammunition", "Magazines", "ReloadsAndAnims/AnimationsFiring", "ReloadsAndAnims/ReloadAnims",
    "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local GUNS = { M .. "M17", M .. "M18" }
local MAGS = { M .. "9x19Magazine17_M17", M .. "9x19Magazine21_M17", M .. "9x19Magazine23_M17" }

Magazine.RegisterMagazineProfile("9x19mm M17", MAGS)
Ammo.RegisterMultipleItemsWithFamilies({ ["9x19mm"] = MAGS })
for _, gun in ipairs(GUNS) do
    Magazine.RegisterWeaponWithProfile("9x19mm M17", gun)
    Animations.RegisterWeaponWithAnimatedParts(gun, {
        SingleAttachment = { open = "MarzGuns.Slide_Fired", locked = "MarzGuns.Slide_Lock" },
        cycleTicks = 5,
    })
    require("WeaponSystems/ReloadAnim/HandlerFactory").RegisterWeapon(gun,
        require("GunsOfTien/GoMReloads").profile("pistol_reload"))
    -- the laser beams are in the item scripts (gen_f2000_m17.py pistol_item)
    require("GunsOfTien/Lasers").SCRIPTED_BEAMS[gun] = true
end
PreventRemoval.Register(MAGS)

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    for _, gun in ipairs(GUNS) do
        spawnTable[gun] = {
            required = { "MarzGuns.Slide_Lock" },
            optionals = {
                MAGS[1] .. ":50", MAGS[2] .. ":10", MAGS[3] .. ":3",
                "MarzGuns.PL4_Sight:5:BM", "MarzGuns.PM2_Sight:5:BM", "MarzGuns.PS1_Sight:5:BM",
                "MarzGuns.PJ-3_Laser:5", "MarzGuns.PX1_Laser:5", "MarzGuns.TR-1_Laser:5",
                "MarzGuns.LP_Light:5", "MarzGuns.TL_Light:5",
            },
        }
    end
end

-- MountOn appended (DoParam replaces the list: read and written back whole)
local PARTS = {
    "MarzGuns.Beretta_Mount", "MarzGuns.PL4_Sight", "MarzGuns.PM2_Sight", "MarzGuns.PS1_Sight",
    "MarzGuns.PJ-3_Laser", "MarzGuns.PX1_Laser", "MarzGuns.TR-1_Laser", "MarzGuns.LP_Light", "MarzGuns.TL_Light",
    "MarzGuns.Pistol_Muzzle_Mount_Device", "MarzGuns.M&P_Suppressor", "MarzGuns.Shh9_Suppressor",
    "GunsOfTien.Mk9_Suppressor",          -- every 9mm can on every 9mm gun (the main mod's Suppressors.lua)
}

local function appendMountOn(partType)
    local script = ScriptManager.instance:getItem(partType)
    if not script then return end
    local item = instanceItem(partType)
    local current = item and item.getMountOn and item:getMountOn()
    local list, seen = {}, {}
    if current then
        for i = 0, current:size() - 1 do
            local entry = tostring(current:get(i))
            if not seen[entry] then
                seen[entry] = true
                list[#list + 1] = entry
            end
        end
    end
    local changed = false
    for _, gun in ipairs(GUNS) do
        if not seen[gun] then
            seen[gun] = true
            list[#list + 1] = gun
            changed = true
        end
    end
    if changed then script:DoParam("MountOn = " .. table.concat(list, ";")) end
end

local function appendAll()
    for _, part in ipairs(PARTS) do appendMountOn(part) end
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

GunsOfTienPost93_M17 = { GUNS = GUNS, MAGS = MAGS }
