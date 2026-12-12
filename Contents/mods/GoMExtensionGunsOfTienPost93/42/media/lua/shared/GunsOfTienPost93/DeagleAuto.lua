--[[
    Guns of Tien - Post-93 -- the Desert Eagle Auto Prototype (user, 2026-12-13) in Gunworks' and Guns of Marz's
    registries. Invented: the real Desert Eagle was only ever semi-automatic. It is GoM's Desert Eagle made into today's Mark
    XIX (the user's photo: rails on top and below, ported barrel, finger grip), copper-plated, with a fire selector
    (items_deagle_auto.txt, scripts/post93/build_deagle_auto.py), registered as GoM registers its own:
    - GoM's ".50 Deagle" magazine profile (its 8 and 12-round magazines, their MountOn appended), and in it our own
      30-round drum (user, 2026-12-13; invented, scripts/post93/build_deagle_drum.py), which GoM's Desert Eagle takes too: a
      ModelWeaponPart line added to its script, a small chance on a found one;
    - single shots, or automatic at 600 rpm by its selector (Auto / Single): GoM's rate for the plain gun. The spread is
      the widest of our automatic pistols (the APS 0.35 / 4.0): .50 AE from a 2 kg pistol;
    - the slide on GoM's pistol slide swap, GoM's pistol reload;
    - its two rails are hidden integrated parts, parents of GoM's parts (any of their parents will do, so GoM's own
      guns still need their mounts): the top one of the pistol sights, the PRL-1 and the red dots, the bottom one of the
      foregrips. GoM's pistol lasers and lights need no parent; they and a foregrip sit on the same spot, so one
      keeps the other off (no other gun takes both kinds);
    - the main mod's .50 AE muzzle mount and parts (MuzzleFamilies.lua, from scripts/muzzle_devices.py);
    - a found gun with the parts and chances of GoM's Desert Eagle, the rails built in, a Reflex S2 now and then.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local Animations = require("WeaponSystems/Utils/Animations")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local UpgradeExclusives = require("WeaponSystems/Utils/UpgradeExclusives")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local RED_DOTS = require("GunsOfTienPost93/IronSights").RED_DOTS

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims", "ReloadsAndAnims/AnimationsFiring",
    "AttachmentCustomStats", "AttachmentsRequiredParts", "PermanentAttachments", "UpgradeExclusives" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local GOM = "MarzGuns.DEAGLE"
local DEAGLEAUTO = "GunsOfTienPost93.DEAGLEAUTO"
local RAIL_UP = DEAGLEAUTO .. "_Integrated_Rail_Up"
local RAIL_DOWN = DEAGLEAUTO .. "_Integrated_Rail_Down"
local MAGS = { "MarzGuns.50Magazine8_DEAGLE", "MarzGuns.50Magazine12_DEAGLE" }
local DRUM = "GunsOfTienPost93.50Magazine30_DEAGLE"
local SIGHTS = { "MarzGuns.PL4_Sight", "MarzGuns.PM2_Sight", "MarzGuns.PS1_Sight", "MarzGuns.PRL1_Scope" }
local POINTERS = { "MarzGuns.PJ-3_Laser", "MarzGuns.PX1_Laser", "MarzGuns.TR-1_Laser", "MarzGuns.LP_Light",
    "MarzGuns.TL_Light" }
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }

Magazine.RegisterMagazineProfile(".50 Deagle", { DRUM })            -- appended to GoM's
Ammo.RegisterMultipleItemsWithFamilies({ [".50 AE"] = { DRUM } })
Magazine.RegisterWeaponWithProfile(".50 Deagle", DEAGLEAUTO)
RateOfFire.RegisterWeapon(DEAGLEAUTO, { rpm = 600, enableSpread = true, sustainedSpread = 0.5, maxSpread = 5.0 })
Animations.RegisterWeaponWithAnimatedParts(DEAGLEAUTO, {
    SingleAttachment = { open = "MarzGuns.Slide_Fired", locked = "MarzGuns.Slide_Lock" },
    cycleTicks = 5,
})
ReloadAnim.RegisterWeapon(DEAGLEAUTO, require("GunsOfTien/GoMReloads").profile("pistol_reload"))

RequiredAttachment.RegisterRequired(SIGHTS, { RAIL_UP })
RequiredAttachment.RegisterRequired(RED_DOTS, { RAIL_UP })
RequiredAttachment.RegisterRequired(FOREGRIPS, { RAIL_DOWN })
CSA.RegisterMultipleParts({ [RAIL_UP] = {}, [RAIL_DOWN] = {} })
PreventRemoval.Register({ RAIL_UP, RAIL_DOWN, DRUM })
for _, pointer in ipairs(POINTERS) do UpgradeExclusives.SetExclusives(pointer, FOREGRIPS) end

-- MountOn appended (DoParam replaces the list: read and written back whole, as Guns.lua does)
local function appendMountOn(part)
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
    if not seen[DEAGLEAUTO] then
        list[#list + 1] = DEAGLEAUTO
        script:DoParam("MountOn = " .. table.concat(list, ";"))
    end
end

local drumOn = {}           -- GoM's gun script -> true (DoParam adds one line per call; scripts are rebuilt on leaving a game)

local function appendAll()
    local gom = ScriptManager.instance:getItem(GOM)
    if gom and not drumOn[gom] then
        drumOn[gom] = true
        gom:DoParam("ModelWeaponPart = " .. DRUM .. " " .. DRUM .. " magazine magazine")
    end
    for _, parts in ipairs({ MAGS, SIGHTS, RED_DOTS, POINTERS, FOREGRIPS }) do
        for _, part in ipairs(parts) do appendMountOn(part) end
    end
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-- a found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable and spawnTable[GOM] then
    local required, optionals = { RAIL_UP, RAIL_DOWN }, {}
    for _, part in ipairs(spawnTable[GOM].required or {}) do required[#required + 1] = part end
    -- GoM's chances, the sights without its Heavy Pistol Rail (":HPR")
    for _, entry in ipairs(spawnTable[GOM].optionals or {}) do
        optionals[#optionals + 1] = (string.gsub(entry, ":HPR$", ""))
    end
    optionals[#optionals + 1] = DRUM .. ":5"
    optionals[#optionals + 1] = "MarzGuns.ReflexS2_Sight:3"
    spawnTable[DEAGLEAUTO] = { required = required, optionals = optionals }
    if spawnTable[GOM].optionals then table.insert(spawnTable[GOM].optionals, DRUM .. ":2") end
end

GunsOfTienPost93_DeagleAuto = { GUN = DEAGLEAUTO, RAIL_UP = RAIL_UP, RAIL_DOWN = RAIL_DOWN }
