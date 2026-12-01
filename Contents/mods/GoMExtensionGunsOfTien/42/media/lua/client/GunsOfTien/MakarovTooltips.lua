--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the Makarov PM and its magazine (GoM's
    tooltipsPergun table, read at render time, hard-coded English like GoM's own entries; shared/GunsOfTien/Makarov.lua).
    The gun's other lines (rails, mounts, built-in parts, magazines) are written by GunLines.lua from the registries.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

lines["GunsOfTien.MAKAROV"] = { "Uses 9x18mm Makarov rounds" }
lines["GunsOfTien.9x18Magazine8_MAKAROV"] = { "Uses 9x18mm Makarov rounds." }
