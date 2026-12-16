--[[
    Guns of Tien - Post-93 -- KBP's ASh-12 (the 2011 gun; user, 2026-12-05: "ash-12 pls"; model scripts/post93/
    build_ash12.py, CLAUDE.md "12.7x55mm for the ASh-12.7"; items_ash12.txt from gen_post93_guns.py ash12()) in
    Gunworks' and Guns of Marz's registries.
    - 12.7x55mm (Post-93's "12.7x55mm" family: PS-12, PS-12A, PS-12B, PD-12) from its own 10 and 20 round magazines;
    - Auto / Single ("ОД / АВ" on the gun) at 650 rpm (Modern Firearms: 650-700), more spread than a 7.62x39 gun;
    - the charging handle runs back with the carrier on each shot (GoM's bolt swap, ASH12_BOLT at `bolt_fired`);
    - reload: GoM's FAMAS reload, the bullpup's (as the A-91M), our magazines in the off hand (their Bip01_Prop2 from
      GoM's FAMAS 25: build_ash12.py);
    - the optic takes the carrying handle off (user: "when you install a scope in Ash 12, the carry handle is removed
      and the iron sights undeployed"): Gunworks' ConditionalModel draws ASH12_SC (no handle, the front sight folded,
      its own `scope` point on the receiver's rail) while anything is in the Scope slot, ASH12 otherwise. Every GoM
      optic, red dots included (the handle carries the rail, so any optic replaces it). GoM's optics and foregrips are
      appended to their MountOn;
    - muzzle: its own compact and long cans and brake, each needing the 12.7x55mm Family Muzzle Mounting Device (GoM's
      rule); the gun spawns bare (user: "suppressor is optional"). The cans: GoM's x0.9 damage, no flash, GoM's can
      shot; sound the AS VAL's 22 / 6 for the long can (subsonic heavy round, as the 9A-91's can), 30 / 8 for the
      compact (a guess: a shorter can a step louder); worn and repaired as the 9A-91's. On the RSh-12 (2026-12-16,
      its MountOn lists it too) a little louder, 38 / 10 and 28 / 8 (user: "maybe a little bit louder. just a little
      bit": gas leaks at the revolver's cylinder gap); The brake: a brake's numbers
      in the main mod's muzzle device table (muzzle_devices.py KINDS / BONUS: Sound Radius -10, Volume -2, no flash,
      Aiming Time -5, automatic spread x0.95);
    - the rails are hidden integrated parts (ASH12_Integrated_Rail_Up / _Down / _Left / _Right), the parents GoM's
      optics, foregrips, lights (left) and lasers (right, beams in the item script) need, as the HK416's; the side
      ones are the handguard's short rails at the front (the model's since pass 3, wired 2026-12-07);
    - a found gun: the bolt, the rails, its 20 (50%) or 10 (30%), now and then an optic. No
      cans, brake or mount device: GoM's found guns never come with one.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local Animations = require("WeaponSystems/Utils/Animations")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local ConditionalModel = require("WeaponSystems/Utils/ConditionalModel")
local GoMReloads = require("GunsOfTien/GoMReloads")
local IronSights = require("GunsOfTienPost93/IronSights")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "AttachmentCustomStats", "AttachmentsRequiredParts", "PermanentAttachments",
    "AttachmentsDurability" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local ASH12 = M .. "ASH12"
local MAG20 = M .. "127x55Magazine20_ASH12"
local MAG10 = M .. "127x55Magazine10_ASH12"
local CAN = M .. "ASH12_Suppressor"
local CAN_LONG = M .. "ASH12_Suppressor_Long"
local BRAKE = M .. "ASH12_Muzzle_Brake"
local MOUNT = M .. "ASH12_Muzzle_Mount_Device"
local RAIL_UP = M .. "ASH12_Integrated_Rail_Up"
local RAIL_DOWN = M .. "ASH12_Integrated_Rail_Down"
local RAIL_LEFT = M .. "ASH12_Integrated_Rail_Left"
local RAIL_RIGHT = M .. "ASH12_Integrated_Rail_Right"
local LIGHTS = { "MarzGuns.BrightPoint-5_Light", "MarzGuns.SR7_Light" }
local LASERS = { "MarzGuns.AimRight_Laser", "MarzGuns.LRX-7_Laser" }

-------------------------------------------------
-- Magazines
-------------------------------------------------
Magazine.RegisterMagazineProfile("12.7x55mm ASh-12", { MAG20, MAG10 })
Magazine.RegisterWeaponWithProfile("12.7x55mm ASh-12", ASH12)
Ammo.RegisterMultipleItemsWithFamilies({ ["12.7x55mm"] = { MAG20, MAG10 } })
PreventRemoval.Register({ MAG20, MAG10 })

-------------------------------------------------
-- Rate of fire (GoM's AKS-74U 650, 0.25 / 3.5: a heavy round from a short, light-for-its-round gun)
-------------------------------------------------
RateOfFire.RegisterWeapon(ASH12, { rpm = 650, enableSpread = true, sustainedSpread = 0.25, maxSpread = 3.5 })

-------------------------------------------------
-- The bolt and the reload
-------------------------------------------------
Animations.RegisterWeaponWithAnimatedParts(ASH12, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})
ReloadAnim.RegisterWeapon(ASH12, GoMReloads.profile("famas_rifle"))

-------------------------------------------------
-- An optic takes the carrying handle off (see the header)
-------------------------------------------------
local optics = {}
for _, o in ipairs(IronSights.RED_DOTS) do optics[#optics + 1] = o end
for _, o in ipairs(IronSights.SCOPES) do optics[#optics + 1] = o end
ConditionalModel.Register(ASH12, { rules = { { parts = { Scope = optics }, model = M .. "ASH12_SC" } }, default = ASH12 })

-------------------------------------------------
-- Muzzle parts (see the header)
-------------------------------------------------
-- the sound a can sets, by the gun it is on (`default` for the ASh-12)
local function soundOn(stat, values)
    local reg = SF.Registry[stat]
    return function(weapon)
        weapon[reg.set](weapon, values[weapon:getFullType()] or values.default)
    end
end
local RSH12 = M .. "RSH12"
local function can(radius, volume, rshRadius, rshVolume)
    return {
        soundOn("SoundRadius", { default = radius, [RSH12] = rshRadius }),
        soundOn("SoundVolume", { default = volume, [RSH12] = rshVolume }),
        SF.Multiply("MaxDamage", 0.9),
        SF.Multiply("MinDamage", 0.9),
        SF.Set("SwingSound", "CapGunRevolverShoot"),
        SF.Set("MuzzleFlashModelKey", nil),
    }
end
CSA.RegisterMultipleParts({
    [CAN] = can(30, 8, 38, 10),
    [CAN_LONG] = can(22, 6, 28, 8),
    [BRAKE] = {
        SF.Adjust("SoundRadius", -10),
        SF.Adjust("SoundVolume", -2),
        SF.Set("MuzzleFlashModelKey", nil),
        SF.Adjust("AimingTime", -5),
    },
    [MOUNT] = {},
})
RateOfFire.RegisterSpreadPartModifier(BRAKE, { sustainedSpreadMult = 0.95, maxSpreadMult = 0.95 })
RequiredAttachment.RegisterRequired({ CAN, CAN_LONG, BRAKE }, { MOUNT })
require("WeaponSystems/Utils/AttachmentsDurability").RegisterAttachment({ CAN, CAN_LONG })

-------------------------------------------------
-- The rails modelled in the body (the handle's or the receiver's on top, the handguard's underneath) as hidden
-- integrated parts: GoM's optics and foregrips each need a rail part as parent (the HK416's way)
-------------------------------------------------
RequiredAttachment.RegisterRequired(optics, { RAIL_UP })
RequiredAttachment.RegisterRequired({ "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" },
    { RAIL_DOWN })
RequiredAttachment.RegisterRequired(LIGHTS, { RAIL_LEFT })
RequiredAttachment.RegisterRequired(LASERS, { RAIL_RIGHT })
CSA.RegisterMultipleParts({ [RAIL_UP] = {}, [RAIL_DOWN] = {}, [RAIL_LEFT] = {}, [RAIL_RIGHT] = {} })
PreventRemoval.Register({ RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT })
-- guns found under 3.30.0 have no side rail parts: the main mod's RemovedParts.lua (MigrateSavedParts3) fits them
GunsOfTien_AddedParts = GunsOfTien_AddedParts or {}
GunsOfTien_AddedParts[ASH12] = { RAIL_LEFT, RAIL_RIGHT }

-------------------------------------------------
-- GoM's optics, foregrips, lights and lasers: appended to their MountOn (DoParam replaces the list, so it is read and written back
-- whole, as 9A91.lua does)
-------------------------------------------------
local PARTS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }
for _, list in ipairs({ optics, LIGHTS, LASERS }) do
    for _, o in ipairs(list) do PARTS[#PARTS + 1] = o end
end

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
    if seen[ASH12] then return end
    list[#list + 1] = ASH12
    script:DoParam("MountOn = " .. table.concat(list, ";"))
end

local function appendAll()
    for _, part in ipairs(PARTS) do appendMountOn(part) end
end

-- Item scripts exist from game boot; re-run at every world load because scripts are reloaded on leaving a game, and
-- at once (a mod listing a gun's slots from MountOn when its own Lua loads, as 9A91.lua explains)
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local out = { MAG20 .. ":50", MAG10 .. ":30" }
    for _, o in ipairs({ "Kobra_Sight", "OKP3_Sight", "ReflexS2_Sight", "JS14_Sight", "EXPS3_Sight", "EXPS1_Sight",
        "Aimpoint_Sight" }) do out[#out + 1] = "MarzGuns." .. o .. ":2" end
    for _, o in ipairs({ "PSO1_Scope", "LR4X_Scope", "TA28_Scope", "ElcanX2_Scope" }) do
        out[#out + 1] = "MarzGuns." .. o .. ":1"
    end
    spawnTable[ASH12] = { required = { "MarzGuns.Bolt_Lock", RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT },
        optionals = out }
end

GunsOfTienPost93_ASH12 = { GUN = ASH12, MAGS = { MAG20, MAG10 }, CAN = CAN, CAN_LONG = CAN_LONG, BRAKE = BRAKE,
    MOUNT = MOUNT, RAIL_UP = RAIL_UP, RAIL_DOWN = RAIL_DOWN, RAIL_LEFT = RAIL_LEFT, RAIL_RIGHT = RAIL_RIGHT }
