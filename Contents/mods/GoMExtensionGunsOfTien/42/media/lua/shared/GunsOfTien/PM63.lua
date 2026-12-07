--[[
    Guns of Tien -- the PM-63 RAK (user, 2026-12-07: "let's add more tokarev and makarov chambered guns") in
    Gunworks' and Guns of Marz's registries, on the pattern of our other 9x18mm submachine guns (items_pm63.txt): held like a pistol and
    holstered as GoM's MP5K / MAC-10:
    - its own magazine profile, "9x18mm PM-63", with its 15 and 25, in the main mod's "9x18mm" family;
    - 650 rpm, select fire Auto / Single (the real gun: a short pull for one shot, a full pull for bursts);
    - the whole slide (it carries both sights and the spoon) is the gun's Bolt part on GoM's swap: it fires from
      an open slide;
    - reload: GoM's MP5K's ("handgun2", GoMReloads.lua);
    - one toggle (Gunworks' FoldingStock, each state its own node drawn in place): the stock pushed in with the
      foregrip folded up, or the stock pulled out with the foregrip down (the real ones move separately); GoM's
      MAC-10 stock stats, folded on a found gun;
    - no muzzle parts: the slide's spoon is its compensator.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims", "Stocks", "AttachmentCustomStats",
    "PermanentAttachments", "ReloadsAndAnims/AnimationsFiring" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local PM63 = M .. "PM63"
local MAGS = { M .. "9x18Magazine15_PM63", M .. "9x18Magazine25_PM63" }
local FOLDED, DEPLOYED = M .. "PM63_Integrated_Stock_Folded", M .. "PM63_Integrated_Stock_Deployed"

-------------------------------------------------
-- Magazines: the PM-63's own profile, in the main mod's 9x18mm family
-------------------------------------------------
Magazine.RegisterMagazineProfile("9x18mm PM-63", MAGS)
Magazine.RegisterWeaponWithProfile("9x18mm PM-63", PM63)
Ammo.RegisterMultipleItemsWithFamilies({ ["9x18mm"] = MAGS })

-------------------------------------------------
-- Rate of fire (required for Gunworks' real auto fire)
-------------------------------------------------
RateOfFire.RegisterWeapon(PM63, { rpm = 650, enableSpread = true, sustainedSpread = 0.2, maxSpread = 2.4 })

-------------------------------------------------
-- The slide (GoM's bolt swap)
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(PM63, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})

-------------------------------------------------
-- Reload animation: GoM's (GoMReloads.lua), held like a pistol on its MP5K's
-------------------------------------------------
ReloadAnim.RegisterWeapon(PM63, require("GunsOfTien/GoMReloads").profile("handgun2"))

-------------------------------------------------
-- The stock and foregrip, one toggle: GoM's MAC-10 stock stats (flat values, as GoM's since its November 2026 update)
-------------------------------------------------
FoldingStock.RegisterWeapon(PM63, {
    attachments = { partType = "StockIntegrated", folded = FOLDED, deployed = DEPLOYED },
    initialState = "folded",
})
CSA.RegisterMultipleParts({
    [FOLDED] = {},
    [DEPLOYED] = {
        SF.Adjust("HitChance", 4),
        SF.Adjust("AimingTime", -3),
    },
})

-------------------------------------------------
-- Parts that cannot be taken off through the vanilla upgrade menu (magazines go with the reload)
-------------------------------------------------
PreventRemoval.Register(MAGS)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table): the bolt, the stock folded, one magazine by
-- GoM's MP5 rule, the 15 likeliest
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[PM63] = {
        required = { "MarzGuns.Bolt_Lock", FOLDED },
        optionals = { MAGS[1] .. ":30", MAGS[2] .. ":10" },
    }
end

GunsOfTien_PM63 = { GUN = PM63, MAGS = MAGS }
