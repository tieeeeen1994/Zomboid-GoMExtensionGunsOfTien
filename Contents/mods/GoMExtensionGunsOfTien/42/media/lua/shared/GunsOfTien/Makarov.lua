--[[
    Guns of Tien -- the Makarov PM in 9x18mm (user, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635") in
    Gunworks' and Guns of Marz's registries.

    Nikolay Makarov's service pistol of 1951, as the Soviet / East German gun (scripts/build_makarov.py), registered as
    the TT-33 is (items_makarov.txt):
    - its 8-round magazine, a profile of its own in the main mod's "9x18mm" family (the plain round; Post-93 adds the
      PMM and RG028 loads, which the Makarov takes as the Kedr and Bizon do);
    - the slide swapped on each shot (GoM's Slide_Fired / Slide_Lock), no rate of fire (semi-automatic only);
    - reload: GoM's own pistol animation (GoMReloads.lua);
    - no GoM parts: it has no rail; the main mod's 9x18mm muzzle mount and parts (muzzle_devices.py), as the TT-33
      takes its calibre's;
    - holstered as GoM's pistols (AttachmentType Holster);
    - a found gun comes with its magazine at 50 %, as GoM's pistols.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local Animations = require("WeaponSystems/Utils/Animations")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")

for _, file in ipairs({ "Ammunition", "Magazines", "ReloadsAndAnims/AnimationsFiring", "ReloadsAndAnims/ReloadAnims", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local MAKAROV = M .. "MAKAROV"
local MAGS = { M .. "9x18Magazine8_MAKAROV" }

-------------------------------------------------
-- Magazine: its own profile, in the main mod's 9x18mm family
-------------------------------------------------
Magazine.RegisterMagazineProfile("9x18mm Makarov PM", MAGS)
Magazine.RegisterWeaponWithProfile("9x18mm Makarov PM", MAKAROV)
Ammo.RegisterMultipleItemsWithFamilies({ ["9x18mm"] = MAGS })

-------------------------------------------------
-- The slide (GoM's pistol slide swap, as its Glock 17) and GoM's pistol reload
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(MAKAROV, {
    SingleAttachment = { open = "MarzGuns.Slide_Fired", locked = "MarzGuns.Slide_Lock" },
    cycleTicks = 5,
})
require("WeaponSystems/ReloadAnim/HandlerFactory").RegisterWeapon(MAKAROV,
    require("GunsOfTien/GoMReloads").profile("pistol_reload"))

-------------------------------------------------
-- The magazine cannot be taken off through the vanilla upgrade menu (it goes with the reload)
-------------------------------------------------
PreventRemoval.Register(MAGS)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table), as GoM's pistols come
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    spawnTable[MAKAROV] = {
        required = { "MarzGuns.Slide_Lock" },
        optionals = { MAGS[1] .. ":50" },
    }
end

GunsOfTien_Makarov = { GUN = MAKAROV, MAGS = MAGS }
