--[[
    Guns of Tien - Post-93 -- Izhmash's Saiga-12K (made from 1997; user, 2026-12-10: "Saiga-12 ... as the companion
    gun"; model scripts/post93/build_saiga12.py, CLAUDE.md "Saiga-12K"; items_saiga12.txt from gen_post93_guns.py
    saiga12()) in Gunworks' and Guns of Marz's registries.

    The 12 gauge Kalashnikov with the 430 mm barrel, an AK-74M grip and side-folding stock, registered as GoM's
    Benelli M4 where it is a semi-automatic 12 gauge and as GoM's AKs where it is a Kalashnikov:
    - 12 gauge shells (GoM's "12Gauge" family: its buckshot and slugs, the main mod's birdshot and Dragon's Breath)
      from its own five and eight round box magazines and MD Arms' twenty round MD-20 drum (2009; user,
      2026-12-10: "where's the saiga 12 drum mag?"; Izhmash made no drum);
    - semi-automatic only: real single fire at GoM's 600 rpm, no automatic spread (RealSingleFire.lua, as GoM's
      Benelli M4 and SPAS-12);
    - the bolt carrier and its handle run back on each shot (GoM's AK bolt swap, SAIGA12_BOLT at `bolt_fired`) and
      close on the empty chamber: the gun has a hold-open button, no automatic hold-open (the main mod's RPK.lua
      wrapper, as the AN-94);
    - reload: GoM's AK reload ("ak_rifle": the magazine rocked in, the handle on the right racked), our magazines in
      the off hand (their Bip01_Prop2 from GoM's AK-74 magazine: build_saiga12.py);
    - the stock folds onto the left side (Gunworks' folding stock; one mesh at `stock` / `stock_folded`, a half turn
      about the leaning hinge pin). The gun's numbers are GoM's Benelli M4's, which has a fixed stock, so the
      deployed stock changes nothing and the folded one costs what GoM's AKS-74U stock gives (Aiming Time 4, Hit
      Chance 8%), as the AN-94's;
    - GoM's AK side mount on the left rail (drawn as our SAIGA12_MOUNT) and every GoM optic on it, appended to their
      MountOn;
    - at canon the main mod's 12 gauge mount with its chokes, brake, compensator and flash hider (their scripts and
      MuzzleDevicesTable.lua list the gun), drawn over the thread protector;
    - a found gun: the bolt, the stock deployed, its five round magazine (50%), the eight (15%) or the drum (2%, as
      the add-on's other drums), now and then a red dot on the AK mount (":AM").
    Not done: the Russian market gun's catch that blocks the trigger while the stock is folded.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local Animations = require("WeaponSystems/Utils/Animations")
local ReloadAnim = require("WeaponSystems/ReloadAnim/HandlerFactory")
local CSA = require("WeaponSystems/Utils/CustomStatsAttachments")
local SF = require("WeaponSystems/Utils/StatsFactory")
local FoldingStock = require("WeaponSystems/Utils/FoldingStock")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
local GoMReloads = require("GunsOfTien/GoMReloads")
require("GunsOfTien/RPK")                    -- the AK bolt wrapper (GunsOfTien_RPK.CLOSES_ON_EMPTY)

for _, file in ipairs({ "Ammunition", "Magazines", "RPM", "Stocks", "ReloadsAndAnims/ReloadAnims",
    "ReloadsAndAnims/AnimationsFiring", "AttachmentCustomStats", "PermanentAttachments" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local M = "GunsOfTienPost93."
local SAIGA12 = M .. "SAIGA12"
local MAG5 = M .. "12GMagazine5_SAIGA12"
local MAG8 = M .. "12GMagazine8_SAIGA12"
local MAG20 = M .. "12GMagazine20_SAIGA12"
local FOLDED = M .. "SAIGA12_Integrated_Stock_Folded"
local DEPLOYED = M .. "SAIGA12_Integrated_Stock_Deployed"

-------------------------------------------------
-- Magazines: their own profile, in GoM's 12 gauge family (as GoM's AA-12 magazines)
-------------------------------------------------
Magazine.RegisterMagazineProfile("12 Gauge Saiga-12", { MAG5, MAG8, MAG20 })
Magazine.RegisterWeaponWithProfile("12 Gauge Saiga-12", SAIGA12)
Ammo.RegisterMultipleItemsWithFamilies({ ["12Gauge"] = { MAG5, MAG8, MAG20 } })
PreventRemoval.Register({ MAG5, MAG8, MAG20 })

-------------------------------------------------
-- The bolt carrier and its handle (GoM's AK bolt swap, closing on the empty chamber) and GoM's AK reload
-------------------------------------------------
if GunsOfTien_RPK and GunsOfTien_RPK.CLOSES_ON_EMPTY then GunsOfTien_RPK.CLOSES_ON_EMPTY[SAIGA12] = true end
Animations.RegisterWeaponWithAnimatedParts(SAIGA12, {
    SingleAttachment = { open = "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" },
    cycleTicks = 3,
})
ReloadAnim.RegisterWeapon(SAIGA12, GoMReloads.profile("ak_rifle"))

-------------------------------------------------
-- The side-folding stock (the gun's numbers are the fixed-stock Benelli M4's: folding it costs GoM's AKS-74U stock
-- stats)
-------------------------------------------------
FoldingStock.RegisterWeapon(SAIGA12, {
    attachments = { partType = "StockIntegrated", folded = FOLDED, deployed = DEPLOYED },
    initialState = "deployed",
})
CSA.RegisterMultipleParts({
    [DEPLOYED] = {},
    [FOLDED] = {
        SF.Adjust("HitChance", -8),
        SF.Adjust("AimingTime", 4),
    },
})

-------------------------------------------------
-- MountOn appended (DoParam replaces the list, so it is read and written back whole, as 9A91.lua does): GoM's AK
-- side mount and the optics on it (GoM's own rule puts the optics on the mount)
-------------------------------------------------
local OPTICS = { "EXPS1_Sight", "EXPS3_Sight", "ElcanX2_Scope", "LR10X_Scope", "Aimpoint_Sight", "TA28_Scope",
    "LR4X_Scope", "OKP3_Sight", "ReflexS2_Sight", "JS14_Sight", "Kobra_Sight", "TR06X_Scope", "PSO1_Scope",
    "LRX12X_Scope" }
local PARTS = { "MarzGuns.AK_Mount" }
for _, o in ipairs(OPTICS) do PARTS[#PARTS + 1] = "MarzGuns." .. o end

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
    if seen[SAIGA12] then return end
    list[#list + 1] = SAIGA12
    script:DoParam("MountOn = " .. table.concat(list, ";"))
end

local function appendAll()
    for _, part in ipairs(PARTS) do appendMountOn(part) end
end

-- Item scripts exist from game boot; re-run at every world load because scripts are reloaded on leaving a game; and
-- at once, for mods that list a gun's slots from MountOn when their own Lua loads (see 9A91.lua)
Events.OnGameBoot.Add(appendAll)
Events.OnInitGlobalModData.Add(appendAll)
pcall(appendAll)

-------------------------------------------------
-- A found gun (GoM's MarzGuns_OnCreate.AttachParts reads this table)
-------------------------------------------------
local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
if spawnTable then
    local optionals = { MAG5 .. ":50", MAG8 .. ":15", MAG20 .. ":2" }
    for _, o in ipairs({ "Kobra_Sight", "OKP3_Sight", "ReflexS2_Sight", "JS14_Sight", "EXPS3_Sight", "EXPS1_Sight",
        "Aimpoint_Sight" }) do optionals[#optionals + 1] = "MarzGuns." .. o .. ":2:AM" end
    spawnTable[SAIGA12] = { required = { "MarzGuns.Bolt_Lock", DEPLOYED }, optionals = optionals }
end

GunsOfTienPost93_SAIGA12 = { GUN = SAIGA12, MAGS = { MAG5, MAG8, MAG20 }, FOLDED = FOLDED, DEPLOYED = DEPLOYED }
