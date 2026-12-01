--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the M3 and its magazine (GoM's
    tooltipsPergun table, read at render time, hard-coded English like GoM's own entries, worded as its MAC-10's;
    shared/GunsOfTien/M3.lua). The gun's other lines (mounts, built-in parts, magazines) are written by GunLines.lua
    from the registries.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

lines["GunsOfTien.M3"] = { "Uses .45 rounds." }
lines["GunsOfTien.45Magazine30_M3"] = { "Uses .45 rounds." }
