--[[
    Guns of Tien -- "Information" lines in Guns of Marz's item tooltips for the Galil ARM and SAR and their magazines
    (GoM's tooltipsPergun table, read at render time, hard-coded English like GoM's own entries, worded as its FNC's;
    shared/GunsOfTien/Galil.lua). The guns' other lines (mounts, built-in parts, magazines) are written by GunLines.lua
    from the registries.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

local lines = tooltips.tooltipsPergun

for _, item in ipairs({ "GALIL_ARM", "GALIL_SAR", "556x45Magazine35_GALIL", "556x45Magazine50_GALIL" }) do
    lines["GunsOfTien." .. item] = { "Uses .223/5.56x45mm NATO rounds." }
end
