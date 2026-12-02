--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the PKM and its box (GoM's tooltipsPergun
    table, worded as its SVD's; shared/GunsOfTien/PKM.lua). The other lines are written by GunLines.lua.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

lines["GunsOfTien.PKM"] = { "Uses 7.62x54mmR rounds." }
lines["GunsOfTien.762x54Box100_PKM"] = { "Uses 7.62x54mmR rounds." }
