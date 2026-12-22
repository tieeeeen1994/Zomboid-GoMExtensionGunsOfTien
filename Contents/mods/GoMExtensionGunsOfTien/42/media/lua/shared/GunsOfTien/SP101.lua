--[[
    Guns of Tien -- Ruger's SP101 (user, 2026-12-22) in Gunworks' and Guns of Marz's registries: .357 Magnum with a
    2.25-inch and a 3-inch barrel (five shots) and .22 LR with a 4-inch one (six), items_sp101.txt,
    scripts/build_sp101.py. Registered as GoM registers its Rhino and Detective:
    - rounds: the .357s and their speedloader in GoM's ".38 .357" family (.38 Special fits too), the .22 and its own in
      the main mod's ".22 LR";
    - GoM's revolver parts (hammer and cylinder, the cylinder swung out on the reload) and its revolver reload, single
      shots at GoM's 600 rpm;
    - speedloaders of their own on Gunworks' SpeedLoader (GoM's six-round one does not fit a five-shot cylinder);
    - no GoM parts but the muzzle devices of their calibres (muzzle_devices.py: no suppressor on a revolver);
    - a found gun as GoM's Detective: its hammer and cylinder.
--]]

local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local Animations = require("WeaponSystems/Utils/Animations")
local SpeedLoader = require("WeaponSystems/Utils/SpeedLoader")
local GoMReloads = require("GunsOfTien/GoMReloads")
for _, file in ipairs({ "Ammunition", "RPM", "ReloadsAndAnims/ReloadAnims", "ReloadsAndAnims/AnimationsFiring",
    "SpeedLoader" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTien."
local GUNS = { M .. "SP101_2", M .. "SP101_3", M .. "SP101_22" }
local LOADER_357, LOADER_22 = M .. "38357SpeedLoader5_SP101", M .. "22LRSpeedLoader6_SP101"

Ammo.RegisterMultipleItemsWithFamilies({
    [".38 .357"] = { GUNS[1], GUNS[2], LOADER_357 },
    [".22 LR"] = { GUNS[3], LOADER_22 },
})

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
SpeedLoader.RegisterMultipleWeapons({ [GUNS[1]] = LOADER_357, [GUNS[2]] = LOADER_357, [GUNS[3]] = LOADER_22 })

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    for _, gun in ipairs(GUNS) do
        spawnTable[gun] = { required = { "MarzGuns.Hammer_Close", "MarzGuns.Cylinder_Close" } }
    end
end

GunsOfTien_SP101 = { GUNS = GUNS, LOADERS = { LOADER_357, LOADER_22 } }
