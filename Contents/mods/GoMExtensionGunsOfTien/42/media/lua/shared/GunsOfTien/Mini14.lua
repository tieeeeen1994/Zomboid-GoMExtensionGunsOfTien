--[[
    GunsOfTien -- a drum for GoM's Mini-14 (2026-12-02, the drum audit: GoM's Mini-14 had only its own 10 / 20 / 30,
    which fit no other gun): Beta's 100-round C-Mag (the main mod: Beta's twin drum dates from 1987, its list includes the Mini-14, and Commons has one fitted: "Beta-C Mini-14 SM.jpg").
    Fitted to GoM's 30 at GoM's scale for the gun (scripts/build_mini14_drums.py), drawn at the gun's `magazine`
    point as GoM's magazines are, with GoM's 30's hand point (Bip01_Prop2: GoM's longer magazines share the short
    one's). Registered as RPK.lua adds the RPK's magazines to GoM's AK-47: GoM's "Mini14" profile and 5.56x45mm
    family appended, a ModelWeaponPart line added to GoM's MINI_14 (Item.DoParam adds one line per call: once per
    script object, the scripts being rebuilt when a game is left), and a small chance on found Mini-14s.
--]]

local Magazine = require("WeaponSystems/Utils/Magazine")
local Ammo = require("WeaponSystems/Utils/Ammo")
local PreventRemoval = require("WeaponSystems/Utils/PreventRemovals")
for _, file in ipairs({ "Ammunition", "Magazines" }) do
    pcall(require, "MarzWeapons/Registries/" .. file)
end

local MINI14 = "MarzGuns.MINI_14"
local DRUM = "GunsOfTien.223Magazine100_Mini14"

Magazine.RegisterMagazineProfile("Mini14", { DRUM })               -- appended to GoM's
Ammo.RegisterMultipleItemsWithFamilies({ ["5.56x45mm"] = { DRUM } })
PreventRemoval.Register({ DRUM })

local done = {}
local function gomModel()
    local script = ScriptManager.instance:getItem(MINI14)
    if not script or done[script] then return end
    done[script] = true
    script:DoParam("ModelWeaponPart = " .. DRUM .. " " .. DRUM .. " magazine magazine")
end
Events.OnGameBoot.Add(gomModel)
Events.OnInitGlobalModData.Add(gomModel)

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
local entry = spawnTable and spawnTable[MINI14]
if entry and entry.optionals then
    table.insert(entry.optionals, DRUM .. ":1")
end
