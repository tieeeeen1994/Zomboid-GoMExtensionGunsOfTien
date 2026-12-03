--[[
    Guns of Tien -- the OTs-02 Kiparis (user, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?") in
    Gunworks' and Guns of Marz's registries, on our Skorpion's pattern (items_kiparis.txt): held like a pistol and
    holstered as GoM's MP5K / MAC-10:
    - its own magazine profile, "9x18mm Kiparis", with its 20 and 30, in the main mod's "9x18mm" family;
    - 850 rpm, select fire Auto / Single, the Skorpion's spread;
    - the cocking knob is the gun's Bolt part on GoM's swap;
    - reload: GoM's MP5K's ("handgun2", GoMReloads.lua);
    - the wire stock folded up over the top or swung open (Gunworks' FoldingStock, each state its own node drawn in
      place), GoM's MAC-10 stock stats, folded on a found gun;
    - its threaded barrel takes the main mod's 9x18 mount and devices (MuzzleFamilies.lua, muzzle_devices.py);
      its own suppressor and laser are not modelled.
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
local KIPARIS = M .. "KIPARIS"
local MAGS = { M .. "9x18Magazine20_KIPARIS", M .. "9x18Magazine30_KIPARIS" }
local FOLDED, DEPLOYED = M .. "KIPARIS_Integrated_Stock_Folded", M .. "KIPARIS_Integrated_Stock_Deployed"

-------------------------------------------------
-- Magazines: the Kiparis's own profile, in the main mod's 9x18mm family
-------------------------------------------------
Magazine.RegisterMagazineProfile("9x18mm Kiparis", MAGS)
Magazine.RegisterWeaponWithProfile("9x18mm Kiparis", KIPARIS)
Ammo.RegisterMultipleItemsWithFamilies({ ["9x18mm"] = MAGS })

-------------------------------------------------
-- Rate of fire (required for Gunworks' real auto fire)
-------------------------------------------------
RateOfFire.RegisterWeapon(KIPARIS, { rpm = 850, enableSpread = true, sustainedSpread = 0.15, maxSpread = 1.9 })

-------------------------------------------------
-- The cocking knob on the top's front left (GoM's bolt swap, as our Skorpion's)
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(KIPARIS, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})

-------------------------------------------------
-- Reload animation: GoM's (GoMReloads.lua), held like a pistol on its MP5K's
-------------------------------------------------
ReloadAnim.RegisterWeapon(KIPARIS, require("GunsOfTien/GoMReloads").profile("handgun2"))

-------------------------------------------------
-- The wire stock: GoM's MAC-10 stock stats (flat values, as GoM's since its November 2026 update)
-------------------------------------------------
FoldingStock.RegisterWeapon(KIPARIS, {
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
-- GoM's MP5 rule, the 20 likeliest
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[KIPARIS] = {
        required = { "MarzGuns.Bolt_Lock", FOLDED },
        optionals = { MAGS[1] .. ":30", MAGS[2] .. ":10" },
    }
end

GunsOfTien_Kiparis = { GUN = KIPARIS, MAGS = MAGS }
