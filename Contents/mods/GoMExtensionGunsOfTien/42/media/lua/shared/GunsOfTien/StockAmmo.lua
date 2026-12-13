--[[
    Guns of Tien -- ammunition on the stock (user, 2026-12-13: "I want the bolt action ones to be the same as shell
    holder but it's their calibre instead on the side"; "shell holder should just make reloading faster").

    - Cartridge Holder (scripts/GunsOfTien/items_round_holders.txt, gen_scripts.py round_holders()): GoM's Shellholder for
      its five bolt-action rifles and its lever guns (not the 1873 Short Carbine: user), each with a model of its own showing five of its cartridges
      (scripts/build_round_holders.py), drawn at a `shellholder` point at the gun's origin. GoM's part type, so it goes on
      without tools and SawnStock.lua gives it back when a stock is sawn. It sits where the cheek pads do: one of the two.
    - Faster reload, for it and for GoM's Shellholder. GoM's promises "fire 40% faster" but has had no effect since GoM's
      November 2026 update (no Lua of GoM or Gunworks reads the part; its Recoil Delay x0.6 is gone). Vanilla's
      ISReloadWeaponAction.setReloadSpeed(character, rack) sets the ReloadSpeed variable for every reload action, on the
      client (the clips play at it) and on the server (it times the rounds), and Gunworks reads the same variable; an ammo
      strap multiplies it by 1.15 there. So does a holder, on top of the strap, for loading only (rack is false).
--]]

require("TimedActions/ISReloadWeaponAction")
local GoMAttachments = require("GunsOfTien/GoMAttachments")
local UpgradeExclusives = require("WeaponSystems/Utils/UpgradeExclusives")
local CheekPads = require("GunsOfTien/CheekPads")

local StockAmmo = {}

StockAmmo.HOLDER = "GunsOfTien.Cartridge_Holder"
StockAmmo.PART_TYPE = "Shellholder"
StockAmmo.RELOAD_SPEED = 1.15

local GUNS = { "M24", "REMINGTON_700", "MODEL_70", "M1903", "MOSIN", "W1894", "M1895", "W1873" }

-- found fitted as GoM fits its shell holder on the break-actions (5%)
local ok, spawnPoints = pcall(require, "MarzWeapons/OnCreate/AttachmentPointsTable")
local spawnTable = ok and type(spawnPoints) == "table" and spawnPoints.weaponAttachmentTablesAndChances
for _, name in ipairs(GUNS) do
    local gun = "MarzGuns." .. name
    local models = { gun }
    if name == "MOSIN" then models[2] = "GunsOfTien.MOSIN_SAWNBARREL" end      -- its sawn-barrel model, same stock
    for _, model in ipairs(models) do
        GoMAttachments.POINTS[model] = GoMAttachments.POINTS[model] or {}
        GoMAttachments.POINTS[model].shellholder = { 0.0, 0.0, 0.0 }
    end
    GoMAttachments.LINES[gun] = GoMAttachments.LINES[gun] or {}
    table.insert(GoMAttachments.LINES[gun], { StockAmmo.HOLDER, "GunsOfTien.ROUNDHOLDER_" .. name, "shellholder" })
    local entry = spawnTable and spawnTable[gun]
    if entry and entry.optionals then table.insert(entry.optionals, StockAmmo.HOLDER .. ":5") end
end
pcall(GoMAttachments.apply)                 -- its events run it again at every world load

for pad in pairs(CheekPads.PADS) do UpgradeExclusives.SetExclusives(StockAmmo.HOLDER, pad) end

--- The gun in hand carries ammunition on its stock.
function StockAmmo.IsFitted(character)
    local gun = character and character:getPrimaryHandItem()
    return gun ~= nil and instanceof(gun, "HandWeapon") and gun:getWeaponPart(StockAmmo.PART_TYPE) ~= nil
end

if not ISReloadWeaponAction.__gotStockAmmo then
    ISReloadWeaponAction.__gotStockAmmo = true
    local original = ISReloadWeaponAction.setReloadSpeed
    ISReloadWeaponAction.setReloadSpeed = function(character, rack, ...)
        original(character, rack, ...)
        if not rack and StockAmmo.IsFitted(character) then
            character:setVariable("ReloadSpeed",
                character:getVariableFloat("ReloadSpeed", 1.0) * StockAmmo.RELOAD_SPEED)
        end
    end
end

GunsOfTien_StockAmmo = StockAmmo
return StockAmmo
