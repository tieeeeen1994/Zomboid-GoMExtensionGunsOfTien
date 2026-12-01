--[[
    Guns of Tien -- the Steyr AUG A1 (docs/design.md 4g; user, 2026-10-27) in Gunworks' and Guns of Marz's registries.

    Steyr's bullpup of 1977 (the Austrian Army's StG 77), imported to the US as the semi-automatic AUG/SA until the
    1989 import ban; registered as GoM registers its FAMAS (items_aug.txt):
    - its own magazine profile "5.56x45mm AUG" (Steyr's translucent 30 and 42; the A1 takes no STANAG), in GoM's
      5.56x45mm family (its 5.56 loads and .223);
    - 700 rpm (Steyr gives 680-750), steadier than GoM's FAMAS (1000) and FNC (750) between them, select fire Auto /
      Single (the A1's two-stage trigger);
    - the bolt carrier in the ejection port moves on each shot and stays back when empty (GoM's Bolt_Lock /
      Bolt_Fired swap); the charging handle on the left does not reciprocate and moves only while racked
      (ChargingHandle.lua);
    - held with vanilla's rifle clips and reloaded with GoM's FAMAS reload, as its FAMAS (GoMReloads.lua);
    - the integral 1.5x scope, a hidden part with no model, below GoM's 2x Elcan: GoM's Aimpoint numbers (flat, as
      GoM's attachments are since its November 2026 update): Critical Chance +1, Hit Chance +2, sight range 1 / 2
      tiles further;
    - the folding front grip (shared/GunsOfTien/Foregrip.lua: Gunworks' swap pair, as GoM's rail bipod), unfolded
      with GoM's Stub Foregrip stats and spread and GoM's foregrip stance, as Post-93's MP7A1;
    - GoM's SMG grip stance, as its FAMAS (GripStances.lua);
    - no optics, bayonet or muzzle parts (user, 2026-10-27: none fit a 1993 A1); GoM's optional left and right
      Picatinny rails (user, 2026-10-30; Rails.lua) for its lights and lasers, drawn as our short AUG_RAIL_LEFT /
      _RIGHT (the left one Post-93's A3s draw too). No top rail: an optic over the integral scope would add its stats
      to the scope's (Gunworks applies every part's).
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local Animations = require("WeaponSystems/Utils/Animations")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Foregrip = require("GunsOfTien/Foregrip")
local ChargingHandle = require("GunsOfTien/ChargingHandle")
local Rails = require("GunsOfTien/Rails")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/AnimationsFiring", "AttachmentCustomStats",
    "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local AUG = M .. "AUG"
-- Steyr's 30 and 42 and Beta's 100-round C-Mag (2026-12-02, the drum audit: Beta's list includes the AUG)
local MAGS = { M .. "556x45Magazine30_AUG", M .. "556x45Magazine42_AUG", M .. "556x45Magazine100_AUG" }
local FOLDED = M .. "AUG_Integrated_Foregrip_Folded"
local DEPLOYED = M .. "AUG_Integrated_Foregrip_Deployed"
local SCOPE = M .. "AUG_Integrated_Scope"

-------------------------------------------------
-- Magazines: Steyr's own, in GoM's 5.56x45mm family
-------------------------------------------------
Magazine.RegisterMagazineProfile("5.56x45mm AUG", MAGS)
Magazine.RegisterWeaponWithProfile("5.56x45mm AUG", AUG)
Ammo.RegisterMultipleItemsWithFamilies({ ["5.56x45mm"] = MAGS })

-------------------------------------------------
-- Rate of fire (required for Gunworks' real auto fire); the unfolded grip steadies it as GoM's Stub Foregrip does
-------------------------------------------------
RateOfFire.RegisterWeapon(AUG, { rpm = 700, enableSpread = true, sustainedSpread = 0.12, maxSpread = 2.5 })
RateOfFire.RegisterSpreadPartModifier(DEPLOYED, { sustainedSpreadMult = 0.85, maxSpreadMult = 0.85 })

-------------------------------------------------
-- The bolt carrier (GoM's rifles' bolt swap) and the charging handle, which moves only while racked
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(AUG, ChargingHandle.ANIMATED_PARTS)

-------------------------------------------------
-- Reload: GoM's FAMAS reload
-------------------------------------------------
require("WeaponSystems/ReloadAnim/HandlerFactory").RegisterWeapon(AUG,
    require("GunsOfTien/GoMReloads").profile("famas_rifle"))

-------------------------------------------------
-- Integrated parts: the 1.5x scope (GoM's Aimpoint numbers), the folding grip (GoM's Stub Foregrip numbers unfolded)
-------------------------------------------------
CSA.RegisterMultipleParts({
    [SCOPE] = {
        SF.Adjust("CriticalChance", 1),
        SF.Adjust("HitChance", 2),
        SF.Adjust("MaxSightRange", 2),
        SF.Adjust("MinSightRange", 1),
    },
    [FOLDED] = {},
    [DEPLOYED] = {
        SF.Adjust("AimingTime", -10),
        SF.Adjust("CriticalChance", 4),
        SF.Adjust("HitChance", 7),
    },
})
-- folded / unfolded through Gunworks' swap pair; unfolded, a foregrip for GoM's grip stances (GripStances.lua)
Foregrip.Register(FOLDED, DEPLOYED, true)

-------------------------------------------------
-- Parts that cannot be taken off through the vanilla upgrade menu (magazines go with the reload)
-------------------------------------------------
PreventRemoval.Register(MAGS)

-------------------------------------------------
-- GoM's optional side rails: lights on the left, lasers on the right
-------------------------------------------------
Rails.Register(AUG, { sides = { "Left", "Right" }, lights = true, lasers = true })

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table): the bolt, the scope, the grip folded, its 30 at
-- GoM's FAMAS chance for a 30, the 42 rarely (it comes loose in GoM's high-capacity AR spawner, Loot.lua); a light or
-- laser with its rail (":PRL" / ":PRR") at GoM's M16A2 chances.
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[AUG] = {
        required = { "MarzGuns.Bolt_Lock", ChargingHandle.FORWARD, SCOPE, FOLDED },
        optionals = { MAGS[1] .. ":30", MAGS[2] .. ":5", MAGS[3] .. ":1",
            "MarzGuns.AimRight_Laser:2:PRR", "MarzGuns.LRX-7_Laser:2:PRR",
            "MarzGuns.BrightPoint-5_Light:2:PRL", "MarzGuns.SR7_Light:2:PRL" },
    }
end

GunsOfTien_AUG = { AUG = AUG, MAGS = MAGS, SCOPE = SCOPE, FOLDED = FOLDED, DEPLOYED = DEPLOYED }
