--[[
    GunsOfTienPost93 -- a drum for GoM's Mini-14 (2026-12-02, the drum audit: GoM's Mini-14 had only its own 10 / 20 / 30,
    which fit no other gun): ProMag's 65-round drum (modern, so Post-93; KCI's 100-round twin drum is a clone of the main mod's Beta C-Mag, not made again).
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
local DRUM = "GunsOfTienPost93.223Magazine65_Mini14"

Magazine.RegisterMagazineProfile("Mini14", { DRUM })               -- appended to GoM's
Ammo.RegisterMultipleItemsWithFamilies({ ["5.56x45mm"] = { DRUM } })
PreventRemoval.Register({ DRUM })

local done = {}
local function gomModel()
    -- GoM's Mini-14 and the main mod's AC-556 (its select-fire Mini-14, 2026-12-02)
    for _, gun in ipairs({ MINI14, "GunsOfTien.AC556" }) do
        local script = ScriptManager.instance:getItem(gun)
        if script and not done[script] then
            done[script] = true
            script:DoParam("ModelWeaponPart = " .. DRUM .. " " .. DRUM .. " magazine magazine")
        end
    end
end
Events.OnGameBoot.Add(gomModel)
Events.OnInitGlobalModData.Add(gomModel)

local ok, points = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(points) == "table" and points.weaponAttachmentTablesAndChances
local entry = spawnTable and spawnTable[MINI14]
if entry and entry.optionals then
    table.insert(entry.optionals, DRUM .. ":2")
end
