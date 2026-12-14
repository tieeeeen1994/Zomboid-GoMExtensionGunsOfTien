--[[
    Guns of Tien - Post-93 -- the US Army's M7 rifle and M8 carbine (SIG's MCX-SPEAR in 6.8x51mm; user, 2026-12-14:
    "let's implement the four of them"; model scripts/post93/build_m7.py, CLAUDE.md "M7 and M8"; items_m7.txt from
    gen_post93_guns.py m7()) in Gunworks' and Guns of Marz's registries.

    One receiver, two guns:
    - the M7 (XM5 / XM7, chosen 2022, fielded 2024): 13 in barrel, SIG's stock on a hinge. Gunworks' FoldingStock:
      M7_Integrated_Stock_Folded = folded onto the left side, _Deployed = out (one mesh at `stock_folded` / `stock`),
      with GoM's CAR-15 stock stats when out, as the HK417's;
    - the M8 (XM8, 2026): 11 in barrel, a shorter handguard, no hinge: its stock is part of the body, no toggle.
    Both:
    - their own 20 and 25-round magazines (SR-25 pattern, profile "6.8x51mm M7"), the 6.8x51mm family (Ammunition.lua);
    - Auto / Single, 650 rpm (the user's figure, 2026-12-15; no published cyclic rate found), spreading as the HK417 (0.2 / 3.2), the
      short M8 a little more;
    - GoM's AR-15 bolt swap and reload ("ar15_rifle": the rear T-handle, <GUN>_CHARGING_HANDLE; the carrier in the
      port, <GUN>_BOLT) with its bolt catch rule and hold-open;
    - four hidden integrated rails (the top rail and the handguard's M-LOK faces, modelled in the body) as parents of
      GoM's optics (top), foregrips and bipods (bottom), lights (left) and lasers (right);
    - flip-up iron sights that follow the optic (IronSights.lua; user, 2026-12-14: "even the M7 doesn't have iron
      sights"): up with no optic, both folded under any optic (IronSights.lua);
    - at canon the 6.8x51mm Family Muzzle Mounting Device, and on it SIG's SLX suppressor (the M7's issue can) or the
      XM8's shorter one, drawn over the flash hider. Both fit every 6.8x51mm gun (the M250s too: M250.lua). GoM's
      rifle can stats (sound x0.3, damage x0.9); the short one cuts a little less (x0.35);
    - a found gun: bolt, handle, the four rails, the M7's stock folded; a 20 mostly, the 25 now and then; the Army's
      guns go out with the can and an optic, so both now and then.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local GoMReloads = require("GunsOfTien/GoMReloads")
local IronSights = require("GunsOfTienPost93/IronSights")
require("GunsOfTienPost93/Guns")

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "Bipods", "AttachmentCustomStats", "AttachmentsRequiredParts",
    "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local M7 = M .. "M7"
local M8 = M .. "M8"
local GUNS = { M7, M8 }
local MAGS = { M .. "68x51Magazine20_M7", M .. "68x51Magazine25_M7" }
local RAIL_UP = M .. "M7_Integrated_Rail_Up"
local RAIL_DOWN = M .. "M7_Integrated_Rail_Down"
local RAIL_LEFT = M .. "M7_Integrated_Rail_Left"
local RAIL_RIGHT = M .. "M7_Integrated_Rail_Right"
local STOCK_FOLDED = M .. "M7_Integrated_Stock_Folded"
local STOCK_DEPLOYED = M .. "M7_Integrated_Stock_Deployed"
local CAN = M .. "SLX68_Suppressor"
local CAN_SHORT = M .. "SLX68_Suppressor_Short"
local MOUNT = M .. "68x51_Muzzle_Mount_Device"

-------------------------------------------------
-- Magazines, rate of fire
-------------------------------------------------
Magazine.RegisterMagazineProfile("6.8x51mm M7", MAGS)
Ammo.RegisterMultipleItemsWithFamilies({ ["6.8x51mm"] = MAGS })
for _, gun in ipairs(GUNS) do Magazine.RegisterWeaponWithProfile("6.8x51mm M7", gun) end
RateOfFire.RegisterWeapon(M7, { rpm = 650, enableSpread = true, sustainedSpread = 0.2, maxSpread = 3.2 })
RateOfFire.RegisterWeapon(M8, { rpm = 650, enableSpread = true, sustainedSpread = 0.22, maxSpread = 3.5 })
RateOfFire.RegisterSpreadPartModifier(STOCK_DEPLOYED, { sustainedSpreadMult = 0.75, maxSpreadMult = 0.85 })

-------------------------------------------------
-- GoM's AR15 bolt and charging handle, GoM's AR15 reload; the M7's stock
-------------------------------------------------
for _, gun in ipairs(GUNS) do
    Animations.RegisterWeaponWithAnimatedParts(gun, {
        SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
        cycleTicks = 3,
        reload = {
            MultipleAttachment = {
                Bolt            = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
                Charging_Handle = { open = "MarzGuns.Charging_Handle_Open", locked = "MarzGuns.Charging_Handle_Close" },
            },
            close = {
                MultipleAttachment = {
                    Bolt = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
                },
            },
        },
    })
    ReloadAnim.RegisterWeapon(gun, GoMReloads.profile("ar15_rifle", { rules = "boltCatchAfterEmptyInsert" }))
    require("GunsOfTien/HoldOpen").register(gun)      -- the bolt stays open after the last round, as GoM's
    IronSights.Register(gun)
end
FoldingStock.RegisterWeapon(M7, {
    attachments = { partType = "StockIntegrated", folded = STOCK_FOLDED, deployed = STOCK_DEPLOYED },
    initialState = "folded",
})
CSA.RegisterMultipleParts({
    [STOCK_FOLDED] = {},
    [STOCK_DEPLOYED] = {
        SF.Adjust("HitChance", 8),
        SF.Adjust("AimingTime", -3),
    },
})

-------------------------------------------------
-- The 6.8x51mm muzzle parts (every 6.8x51mm gun: their scripts' MountOn lists the guns)
-------------------------------------------------
local function can(mult)
    return {
        SF.Multiply("SoundRadius", mult),
        SF.Multiply("SoundVolume", mult),
        SF.Multiply("MaxDamage", 0.9),
        SF.Multiply("MinDamage", 0.9),
        SF.Set("SwingSound", "CapGunRevolverShoot"),
        SF.Set("MuzzleFlashModelKey", nil),
    }
end
CSA.RegisterMultipleParts({ [CAN] = can(0.3), [CAN_SHORT] = can(0.35), [MOUNT] = {} })
RequiredAttachment.RegisterRequired({ CAN, CAN_SHORT }, { MOUNT })
require("WeaponSystems/Utils/AttachmentsDurability").RegisterAttachment({ CAN, CAN_SHORT })

-------------------------------------------------
-- The integrated rails as parents of GoM's parts
-------------------------------------------------
local OPTICS = {}
for _, list in ipairs({ IronSights.RED_DOTS, IronSights.SCOPES }) do
    for _, o in ipairs(list) do OPTICS[#OPTICS + 1] = o end
end
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }
local BIPODS = { "MarzGuns.Bipod_Deployed", "MarzGuns.Bipod_Folded" }
local LIGHTS = { "MarzGuns.BrightPoint-5_Light", "MarzGuns.SR7_Light" }
local LASERS = { "MarzGuns.AimRight_Laser", "MarzGuns.LRX-7_Laser" }
RequiredAttachment.RegisterRequired(OPTICS, { RAIL_UP })
RequiredAttachment.RegisterRequired(FOREGRIPS, { RAIL_DOWN })
RequiredAttachment.RegisterRequired(BIPODS, { RAIL_DOWN })
RequiredAttachment.RegisterRequired(LIGHTS, { RAIL_LEFT })
RequiredAttachment.RegisterRequired(LASERS, { RAIL_RIGHT })
CSA.RegisterMultipleParts({ [RAIL_UP] = {}, [RAIL_DOWN] = {}, [RAIL_LEFT] = {}, [RAIL_RIGHT] = {} })
PreventRemoval.Register({ RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT, MAGS[1], MAGS[2] })

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local optionals = {
        MAGS[1] .. ":50", MAGS[2] .. ":8",
        "MarzGuns.ElcanX2_Scope:5", "MarzGuns.LR4X_Scope:4", "MarzGuns.TA28_Scope:3", "MarzGuns.EXPS3_Sight:3",
        "MarzGuns.Aimpoint_Sight:3",
        "MarzGuns.MKC_Foregrip:3", "MarzGuns.Bipod_Folded:3",
        "MarzGuns.AimRight_Laser:2", "MarzGuns.SR7_Light:2",
    }
    spawnTable[M7] = {
        required = { "MarzGuns.Bolt_Lock", "MarzGuns.Charging_Handle_Close", STOCK_FOLDED,
            RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT },
        optionals = optionals,
    }
    spawnTable[M8] = {
        required = { "MarzGuns.Bolt_Lock", "MarzGuns.Charging_Handle_Close", RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT },
        optionals = optionals,
    }
end

-------------------------------------------------
-- MountOn appended (DoParam replaces the list, so it is read and written back whole, as HK417.lua does): GoM's rail
-- parts (our magazines, the mount device and the cans list the guns in their own scripts)
-------------------------------------------------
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
    for _, list in ipairs({ OPTICS, FOREGRIPS, BIPODS, LIGHTS, LASERS }) do
        for _, part in ipairs(list) do appendMountOn(part, GUNS) end
    end
end

-- Item scripts exist from game boot; re-run at every world load because scripts are reloaded on leaving a game; and
-- at once, for mods that list a gun's slots from MountOn when their own Lua loads (see HK417.lua)
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

GunsOfTienPost93_M7 = { M7 = M7, M8 = M8, GUNS = GUNS, MAGS = MAGS, CAN = CAN, CAN_SHORT = CAN_SHORT, MOUNT = MOUNT,
    appendMountOn = appendMountOn }
