--[[
    Guns of Tien -- the "Information" line of Beta's C-Mag for GoM's Mini-14 (2026-12-02, shared/GunsOfTien/Mini14.lua)
    in Guns of Marz's tooltipsPergun table: GoM's own Mini-14 magazines' line. "Fits:" comes from GunLines.lua.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end

tooltips.tooltipsPergun["GunsOfTien.223Magazine100_Mini14"] = { "Uses .223/5.56x45mm NATO rounds." }
-- the AC-556 (2026-12-02, shared/GunsOfTien/AC556.lua): GoM's Mini-14's line
tooltips.tooltipsPergun["GunsOfTien.AC556"] = { "Uses .223/5.56x45mm NATO rounds" }
