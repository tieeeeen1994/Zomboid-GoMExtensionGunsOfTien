--[[
    Guns of Tien - Post-93 -- the US Army's M250 automatic rifle and the M250A1 (SIG's LMG-6.8; user, 2026-12-14:
    "let's implement the four of them"; model scripts/post93/build_m250.py, CLAUDE.md "M250 and M250A1";
    items_m250.txt from gen_post93_guns.py m250()) in Gunworks' and Guns of Marz's registries, on GoM's M60 pattern
    as the main mod's PKM:

    - feed: its 100-round pouch (and the 50), one profile "6.8x51mm M250", the 6.8x51mm family (Ammunition.lua); a
      belt of its own links (Post-93's BeltLinks.lua, the main mod's Belt-Fed Guns Need Links);
    - Auto / Single (the M250 has a semi-automatic setting), 550 rpm (the user's figure, 2026-12-15; published ones say 700-950), GoM's M60 spread;
    - GoM's M60 reload ("m60_lmg") with the pouch in the off hand (GoM's M60 box's hand point moved onto it); the
      feed cover is a hidden integrated part and stays shut (no cover clips: the M249's are the 5.56 gun's);
    - the belt: nine rounds from the pouch up into the tray, GoM's Bullet_1..9 parts drawn with our round models
      while that many rounds are left (Animations.RegisterWeaponsWithCustomStates), as the M249's and PKM's;
    - the bolt handle (<GUN>_BOLT) on GoM's bolt swap;
    - the folding bipod as GoM's M60's (FoldingBipod, rests on walls and tables), no stat changes;
    - the telescoping stock on Gunworks' FoldingStock (M250_Integrated_Stock_Folded = pushed in, _Deployed = out;
      one mesh at `stock_folded` / `stock`), the HK417's stock stats when out;
    - flip-up iron sights that follow the optic (IronSights.lua; user, 2026-12-14: "M250 should have an iron sight
      too"): up with no optic, both folded under any optic (IronSights.lua);
    - hidden integrated rails: GoM's optics on the top rail, foregrips under the handguard, lights (left) and lasers
      (right) on its sides; none of GoM's bipods (it has its own);
    - at canon the 6.8x51mm mount and SIG's two cans (their scripts list the guns; registered in M7.lua);
    - a found gun: cover, bipod folded, stock in, the rails; a 100-round pouch mostly, the 50 now and then; now and
      then an optic and the can.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local FoldingBipod = require("WeaponSystems/Utils/FoldingBipod")
local BipodSystem = require("WeaponSystems/Utils/BipodSystem")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local RequiredAttachment = require("WeaponSystems/Utils/RequiredAttachment")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local Animations = require("WeaponSystems/Utils/Animations")
local IronSights = require("GunsOfTienPost93/IronSights")
require("GunsOfTienPost93/M7")               -- the 6.8x51mm mount and cans, appendMountOn

for _, file in ipairs({ "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims", "ReloadsAndAnims/AnimationsFiring",
    "Bipods", "AttachmentCustomStats", "AttachmentsRequiredParts", "PermanentAttachments", "Ammunition" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local GUNS = { M .. "M250", M .. "M250A1" }
local BOXES = { M .. "68x51Box100_M250", M .. "68x51Box50_M250" }
local COVER = M .. "M250_Feed_Cover"
local BIPOD_FOLDED = M .. "M250_Integrated_Bipod_Folded"
local BIPOD_DEPLOYED = M .. "M250_Integrated_Bipod_Deployed"
local STOCK_FOLDED = M .. "M250_Integrated_Stock_Folded"
local STOCK_DEPLOYED = M .. "M250_Integrated_Stock_Deployed"
local RAIL_UP = M .. "M250_Integrated_Rail_Up"
local RAIL_DOWN = M .. "M250_Integrated_Rail_Down"
local RAIL_LEFT = M .. "M250_Integrated_Rail_Left"
local RAIL_RIGHT = M .. "M250_Integrated_Rail_Right"

Magazine.RegisterMagazineProfile("6.8x51mm M250", BOXES)
Ammo.RegisterMultipleItemsWithFamilies({ ["6.8x51mm"] = BOXES })

local belt = {}
for i = 1, 9 do
    belt[i] = { threshold = i, part = "MarzGuns.Bullet_" .. i, slot = "Animated" .. i }
end

for _, gun in ipairs(GUNS) do
    Magazine.RegisterWeaponWithProfile("6.8x51mm M250", gun)
    RateOfFire.RegisterWeapon(gun, { rpm = 550, enableSpread = true, sustainedSpread = 0.2, maxSpread = 3.5 })
    Animations.RegisterWeaponWithAnimatedParts(gun, {
        SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
        cycleTicks = 3,
    })
    Animations.RegisterWeaponsWithCustomStates(gun, belt)
    ReloadAnim.RegisterWeapon(gun, require("GunsOfTien/GoMReloads").profile("m60_lmg"))
    FoldingBipod.RegisterWeapon(gun, {
        attachments = { partType = "BipodIntegrated", folded = BIPOD_FOLDED, deployed = BIPOD_DEPLOYED },
        initialState = "folded",
    })
    FoldingStock.RegisterWeapon(gun, {
        attachments = { partType = "StockIntegrated", folded = STOCK_FOLDED, deployed = STOCK_DEPLOYED },
        initialState = "folded",
    })
    IronSights.Register(gun)
end
BipodSystem.RegisterBipod(BIPOD_DEPLOYED)
RateOfFire.RegisterSpreadPartModifier(STOCK_DEPLOYED, { sustainedSpreadMult = 0.75, maxSpreadMult = 0.85 })
CSA.RegisterMultipleParts({
    [COVER] = {}, [BIPOD_DEPLOYED] = {}, [BIPOD_FOLDED] = {}, [STOCK_FOLDED] = {},
    [STOCK_DEPLOYED] = {
        SF.Adjust("HitChance", 8),
        SF.Adjust("AimingTime", -3),
    },
    [RAIL_UP] = {}, [RAIL_DOWN] = {}, [RAIL_LEFT] = {}, [RAIL_RIGHT] = {},
})

-------------------------------------------------
-- The integrated rails as parents of GoM's parts
-------------------------------------------------
local OPTICS = {}
for _, list in ipairs({ IronSights.RED_DOTS, IronSights.SCOPES }) do
    for _, o in ipairs(list) do OPTICS[#OPTICS + 1] = o end
end
local FOREGRIPS = { "MarzGuns.Stub_Foregrip", "MarzGuns.MKC_Foregrip", "MarzGuns.MK2_Foregrip" }
local LIGHTS = { "MarzGuns.BrightPoint-5_Light", "MarzGuns.SR7_Light" }
local LASERS = { "MarzGuns.AimRight_Laser", "MarzGuns.LRX-7_Laser" }
RequiredAttachment.RegisterRequired(OPTICS, { RAIL_UP })
RequiredAttachment.RegisterRequired(FOREGRIPS, { RAIL_DOWN })
RequiredAttachment.RegisterRequired(LIGHTS, { RAIL_LEFT })
RequiredAttachment.RegisterRequired(LASERS, { RAIL_RIGHT })
PreventRemoval.Register({ COVER, RAIL_UP, RAIL_DOWN, RAIL_LEFT, RAIL_RIGHT, BOXES[1], BOXES[2] })

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    for _, gun in ipairs(GUNS) do
        spawnTable[gun] = {
            required = { "MarzGuns.Bolt_Lock", COVER, BIPOD_FOLDED, STOCK_FOLDED, RAIL_UP, RAIL_DOWN, RAIL_LEFT,
                RAIL_RIGHT },
            optionals = {
                BOXES[1] .. ":50", BOXES[2] .. ":10",
                "MarzGuns.ElcanX2_Scope:5", "MarzGuns.LR4X_Scope:4", "MarzGuns.TA28_Scope:3",
                "MarzGuns.EXPS3_Sight:3", "MarzGuns.Aimpoint_Sight:3",
                "MarzGuns.AimRight_Laser:2", "MarzGuns.SR7_Light:2",
            },
        }
    end
end

-------------------------------------------------
-- MountOn appended to GoM's rail parts (M7.lua's helper; our pouches, mount and cans list the guns in their scripts)
-------------------------------------------------
local appendMountOn = GunsOfTienPost93_M7.appendMountOn
local function appendAll()
    for _, list in ipairs({ OPTICS, FOREGRIPS, LIGHTS, LASERS }) do
        for _, part in ipairs(list) do appendMountOn(part, GUNS) end
    end
end
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

GunsOfTienPost93_M250 = { GUNS = GUNS, BOXES = BOXES }
