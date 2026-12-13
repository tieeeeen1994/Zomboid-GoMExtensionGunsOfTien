--[[
    Guns of Tien -- pads on the end of the stock (user, 2026-12-13: "These go at the end of the stocks like pads. should
    have a minor bonus"; P90 and AUG for now, the AK's is in TODO.md).

    - Parts: P90 Stock Pad (P90, P90 TR, PS90) and AUG Stock Pad (A1, A3, Para, HBAR), scripts/GunsOfTien/
      items_butt_pads.txt (gen_scripts.py butt_pads()), models by scripts/build_buttpads.py, drawn at a `recoilpad` point
      at the gun's origin. Part type RecoilPad, as vanilla's Recoil Pad (which GoM replaces in loot and which fits none
      of these guns), and its tool, a screwdriver: a slot of its own, so it goes together with a cheek pad.
    - Bonus: automatic fire spread x0.9 (GoM's MK2 and MKC foregrips) and Hit Chance +2%. Not vanilla's Recoil Delay -2:
      Gunworks sets RecoilDelay to 1 in all its fire modes (RateOfFire.lua getModifiers), so that would do nothing.
--]]

local StatsFactory = require("WeaponSystems/Utils/StatsFactory")
local CustomStatsAttachments = require("WeaponSystems/Utils/CustomStatsAttachments")
local RateOfFire = require("WeaponSystems/Utils/RateOfFire")
require("GunworksUtils/GunworksAttachAndDetach")
local GoMAttachments = require("GunsOfTien/GoMAttachments")

local StockPads = {}

StockPads.PART_TYPE = "RecoilPad"
StockPads.SPREAD = 0.9
StockPads.HIT_CHANCE = 2

-- pad item -> gun item (also its model's name) -> pad model
StockPads.PADS = {
    ["GunsOfTien.P90_Stock_Pad"] = {
        ["GunsOfTien.P90"] = "GunsOfTien.BUTTPAD_P90",
        ["GunsOfTienPost93.P90TR"] = "GunsOfTien.BUTTPAD_P90",
        ["GunsOfTienPost93.PS90"] = "GunsOfTien.BUTTPAD_PS90",           -- modelled the other way up
    },
    ["GunsOfTien.AUG_Stock_Pad"] = {
        ["GunsOfTien.AUG"] = "GunsOfTien.BUTTPAD_AUG",
        ["GunsOfTienPost93.AUGA3"] = "GunsOfTien.BUTTPAD_AUG",
        ["GunsOfTienPost93.AUGPARA"] = "GunsOfTien.BUTTPAD_AUG",
        ["GunsOfTienPost93.AUGHBAR"] = "GunsOfTien.BUTTPAD_AUG",
    },
}

Gunworks_AttachAndDetach.RegisterPartTools({
    [StockPads.PART_TYPE] = { Gunworks_AttachAndDetach.Check.Screwdriver },
})

for pad, guns in pairs(StockPads.PADS) do
    CustomStatsAttachments.RegisterPart(pad, { StatsFactory.Adjust("HitChance", StockPads.HIT_CHANCE) })
    RateOfFire.RegisterSpreadPartModifier(pad,
        { sustainedSpreadMult = StockPads.SPREAD, maxSpreadMult = StockPads.SPREAD })
    for gun, model in pairs(guns) do
        GoMAttachments.POINTS[gun] = GoMAttachments.POINTS[gun] or {}
        GoMAttachments.POINTS[gun].recoilpad = { 0.0, 0.0, 0.0 }
        GoMAttachments.LINES[gun] = GoMAttachments.LINES[gun] or {}
        table.insert(GoMAttachments.LINES[gun], { pad, model, "recoilpad" })
    end
end
pcall(GoMAttachments.apply)                 -- its events run it again at every world load

GunsOfTien_StockPads = StockPads
return StockPads
