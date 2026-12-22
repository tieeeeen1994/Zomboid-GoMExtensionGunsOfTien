--[[
    Guns of Tien - Post-93 -- "Information" lines in Guns of Marz's item tooltips for the MP7A1, the P90 TR, the
    Five-seveN, the UCP, the SCAR-L and SCAR-H, the UMP45 and UMP9, the Steyr AUG A3, Para and HBAR, the KRISS Vector
    .45, 9mm, CRB and SDP, the PS90, the MDRx .223 and .308, the Mk 11, the HK416, the HK416 .22 pistol, the HK417s, the Grozas, their magazines, suppressors and rounds (GoM's tooltipsPergun table, read at render time, hard-coded English like
    GoM's own entries). Every gun's other lines (rails, mounts, built-in parts) and every magazine's "Fits:" line are
    written by the main mod's client/GunsOfTien/GunLines.lua from the registries.
--]]

local ok, tooltips = pcall(require, "MarzWeapons/ItemTooltipsTable")
if not ok or type(tooltips) ~= "table" or type(tooltips.tooltipsPergun) ~= "table" then return end
pcall(require, "GunsOfTien/Tooltips")     -- the main mod's lines first: some below replace them (PBS-1)

local lines = tooltips.tooltipsPergun
local M = "GunsOfTienPost93."

-- The stock's and front grip's lines, shown under an MP7 while that state is fitted (the main mod's
-- client/GunsOfTien/Tooltips.lua; stats in shared/GunsOfTienPost93/Guns.lua). The A2 has the A1's stock. Every
-- stock and grip here is GoM's flat numbers (its November 2026 update), worded as GoM's own part tooltips.
GunsOfTien_TooltipStates = GunsOfTien_TooltipStates or {}
GunsOfTien_TooltipStates[M .. "MP7A1_Integrated_Stock_Deployed"] = {
    "Collapsible stock deployed:",
    "Aiming Time reduced by 10",
    "Hit Chance increased by 8%",
}
GunsOfTien_TooltipStates[M .. "MP7A1_Integrated_Foregrip_Deployed"] = {
    "Folding front grip unfolded:",
    "Aiming Time reduced by 10",
    "Critical Chance increased by 4%",
    "Hit Chance increased by 7%",
    "Automatic fire spread reduced by 15%",
}

-- The SCARs' side-folding stock (GoM's G36 stats, shared/GunsOfTienPost93/Guns.lua)
GunsOfTien_TooltipStates[M .. "SCAR_Integrated_Stock_Deployed"] = {
    "Folding stock deployed:",
    "Aiming Time reduced by 2",
    "Hit Chance increased by 8%",
}

-- The UMPs' side-folding stock (GoM's G36C stats and spread, shared/GunsOfTienPost93/Guns.lua), worded as the main
-- mod words the G36C's
GunsOfTien_TooltipStates[M .. "UMP_Integrated_Stock_Deployed"] = {
    "Folding stock deployed:",
    "Aiming Time reduced by 4",
    "Hit Chance increased by 8%",
    "Automatic fire spread reduced by 25%",
}

lines[M .. "UMP45"] = { "Uses .45 rounds" }
lines[M .. "UMP9"] = { "Uses 9x19mm rounds" }
for _, mag in ipairs({ "45Magazine25_UMP", "45Magazine20_UMP", "45Magazine10_UMP" }) do
    lines[M .. mag] = { "Uses .45 rounds." }
end
lines[M .. "9x19Magazine30_UMP"] = { "Uses 9x19mm rounds." }

-- The KRISS Vectors (shared/GunsOfTienPost93/Vector.lua): integral top and bottom rails, GoM's Picatinny Rail upgrades
-- on both sides (KRISS's side rails), the side-folding stock with the UMPs' stats; Glock's magazines, ours fitting
-- the Glock 21 / GoM's Glock 17 too
GunsOfTien_TooltipStates[M .. "VECTOR_Integrated_Stock_Deployed"] = GunsOfTien_TooltipStates[M .. "UMP_Integrated_Stock_Deployed"]
for gun, uses in pairs({ VECTOR45 = "Uses .45 rounds", VECTORCRB = "Uses .45 rounds", VECTOR9 = "Uses 9x19mm rounds",
    VECTORSDP = "Uses 9x19mm rounds" }) do
    lines[M .. gun] = { uses }
end
lines[M .. "45Magazine30_GLOCK21"] = { "Uses .45 rounds" }
lines[M .. "45Magazine40_DRUM"] = { "Uses .45 rounds" }
lines[M .. "223Magazine65_Mini14"] = { "Uses .223/5.56x45mm NATO rounds." }      -- GoM's Mini-14 magazines' line
lines[M .. "22LRMagazine25_BX25"] = { "Uses .22 LR rounds." }
for _, mag in ipairs({ "9x19Magazine33_GLOCK", "9x19Magazine40_GLOCK", "9x19Magazine50_D50", "9x19Magazine100_CMAG" }) do
    lines[M .. mag] = { "Uses 9x19mm rounds" }
end

-- The Steyr AUGs (shared/GunsOfTienPost93/AUG.lua): the folding grip's state lines are the main mod's (the same
-- parts as its A1); the HBAR's bipod deployed: only GoM's rail bipod spread (GoM's bipods change no stats).
for gun, uses in pairs({ AUGA3 = "Uses .223/5.56x45mm NATO rounds", AUGPARA = "Uses 9x19mm rounds",
    AUGHBAR = "Uses 7.62x39mm rounds" }) do
    lines[M .. gun] = { uses }
end
for _, mag in ipairs({ "9x19Magazine25_AUG", "9x19Magazine32_AUG" }) do
    lines[M .. mag] = { "Uses 9x19mm rounds." }
end
for _, mag in ipairs({ "762x39Magazine30_AUG", "762x39Magazine50_AUG" }) do
    lines[M .. mag] = { "Uses 7.62x39mm rounds." }
end
GunsOfTien_TooltipStates[M .. "AUGHBAR_Integrated_Bipod_Deployed"] = {
    "Folding bipod deployed:",
    "Automatic fire spread reduced by 35%",
}

lines[M .. "SCARL"] = { "Uses .223/5.56x45mm NATO rounds" }
lines[M .. "SCARH"] = { "Uses .308/7.62x51mm NATO rounds" }
lines[M .. "762x51Magazine20_SCARH"] = { "Uses .308/7.62x51mm NATO rounds." }
lines[M .. "MK11"] = { "Uses .308/7.62x51mm NATO rounds" }
lines[M .. "762x51Magazine10_SCARH"] = { "Uses .308/7.62x51mm NATO rounds." }
lines[M .. "SV98"] = { "Uses 7.62x54mmR rounds" }
lines[M .. "762x54Magazine10_SV98"] = { "Uses 7.62x54mmR rounds." }
lines[M .. "762x54Magazine20_SV98"] = { "Uses 7.62x54mmR rounds." }
lines[M .. "SV99"] = { "Uses .22 LR rounds" }
lines[M .. "22LRMagazine5_SV99"] = { "Uses .22 LR rounds." }
-- The HK416 (shared/GunsOfTienPost93/HK416.lua): its stock with GoM's CAR-15 stock stats
lines[M .. "HK416"] = { "Uses .223/5.56x45mm NATO rounds" }
GunsOfTien_TooltipStates[M .. "HK416_Integrated_Stock_Deployed"] = {
    "Collapsible stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 8%",
}
-- The Mk 14 Mod 0 (shared/GunsOfTienPost93/MK14.lua): the HK416's stock stats on Sage's telescoping stock
lines[M .. "MK14"] = { "Uses .308/7.62x51mm NATO rounds" }
GunsOfTien_TooltipStates[M .. "MK14_Integrated_Stock_Deployed"] = {
    "Telescoping stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 8%",
}
-- The M7 and M8 (shared/GunsOfTienPost93/M7.lua): the HK416's stock stats on the M7's folding stock
lines[M .. "M7"] = { "Uses 6.8x51mm rounds" }
lines[M .. "M8"] = { "Uses 6.8x51mm rounds" }
lines[M .. "68x51Magazine20_M7"] = { "Uses 6.8x51mm rounds." }
lines[M .. "68x51Magazine25_M7"] = { "Uses 6.8x51mm rounds." }
GunsOfTien_TooltipStates[M .. "M7_Integrated_Stock_Deployed"] = {
    "Folding stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 8%",
}
-- The M250 and M250A1 (shared/GunsOfTienPost93/M250.lua); the pouches' link line: the 6.8x51mm block below
lines[M .. "M250"] = { "Uses 6.8x51mm rounds" }
lines[M .. "M250A1"] = { "Uses 6.8x51mm rounds" }
GunsOfTien_TooltipStates[M .. "M250_Integrated_Stock_Deployed"] = {
    "Telescoping stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 8%",
}
-- The Saiga-12K (shared/GunsOfTienPost93/SAIGA12.lua): its folded stock costs the AKS-74U stock's stats
lines[M .. "SAIGA12"] = { "Uses 12-gauge shells" }
lines[M .. "12GMagazine5_SAIGA12"] = { "Uses 12-gauge shells." }
lines[M .. "12GMagazine8_SAIGA12"] = { "Uses 12-gauge shells." }
lines[M .. "12GMagazine20_SAIGA12"] = { "Uses 12-gauge shells." }
GunsOfTien_TooltipStates[M .. "SAIGA12_Integrated_Stock_Folded"] = {
    "Folding stock folded:",
    "Aiming Time increased by 4",
    "Hit Chance reduced by 8%",
}
-- The HK417s (shared/GunsOfTienPost93/HK417.lua): the HK416's stock
for _, gun in ipairs({ "HK417", "HK417S" }) do
    lines[M .. gun] = { "Uses .308/7.62x51mm NATO rounds" }
end
for _, n in ipairs({ 10, 20, 50 }) do
    lines[M .. "762x51Magazine" .. n .. "_HK417"] = { "Uses .308/7.62x51mm NATO rounds." }
end
GunsOfTien_TooltipStates[M .. "HK417_Integrated_Stock_Deployed"] = {
    "Collapsible stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 8%",
}
lines[M .. "HK416QR22"] = { "Uses .22 LR rounds" }
for _, n in ipairs({ 10, 20, 30 }) do
    lines[M .. "22LRMagazine" .. n .. "_HK416"] = { "Uses .22 LR rounds." }
end
-- The Grozas (shared/GunsOfTienPost93/Groza.lua); the GP-25 worded as GoM's M79
for gun, uses in pairs({ GROZA1 = "Uses 7.62x39mm rounds", GROZAGL = "Uses 7.62x39mm rounds",
    GROZAGL_GP25 = "Uses 40mm rounds", GROZA2 = "Uses 5.45x39mm rounds", GROZA4 = "Uses 9x39mm rounds" }) do
    lines[M .. gun] = { uses }
end
lines[M .. "762x51Magazine50_SCARH"] = { "Uses .308/7.62x51mm NATO rounds." }
-- The A-91M (shared/GunsOfTienPost93/A91M.lua); its launcher worded as the Groza's GP-25
for gun, uses in pairs({ A91M = "Uses 7.62x39mm rounds", A91M_GL = "Uses 40mm rounds",
    A91MPROTO = "Uses 7.62x54mmR rounds", A91MPROTO_GL = "Uses 40mm rounds" }) do
    lines[M .. gun] = { uses }
end
-- The 9A-91 and VSK-94 (shared/GunsOfTienPost93/9A91.lua): the 9A-91's folding stock with GoM's AKS-74U stock stats
-- (the UMP's lines: the same values and spread)
-- The AN-94 (shared/GunsOfTienPost93/AN94.lua): its folded stock costs the AKS-74U stock's stats
lines[M .. "AN94"] = { "Uses 5.45x39mm rounds" }     -- the 1800 rpm line: the main mod's GunLines.RULES
GunsOfTien_TooltipStates[M .. "AN94_Integrated_Stock_Folded"] = {
    "Folding stock folded:",
    "Aiming Time increased by 4",
    "Hit Chance reduced by 8%",
}
lines[M .. "9A91"] = { "Uses 9x39mm rounds" }
lines[M .. "VSK94"] = { "Uses 9x39mm rounds" }
lines[M .. "9x39Magazine20_9A91"] = { "Uses 9x39mm rounds." }
-- The ASh-12 (shared/GunsOfTienPost93/ASH12.lua); its "Any optic replaces the carrying handle" is the main mod's
-- GunLines.RULES (gun lines are rebuilt from the registries there, keeping only this "Uses" line)
lines[M .. "ASH12"] = { "Uses 12.7x55mm rounds" }
lines[M .. "127x55Magazine20_ASH12"] = { "Uses 12.7x55mm rounds." }
lines[M .. "127x55Magazine10_ASH12"] = { "Uses 12.7x55mm rounds." }
-- The VKS (shared/GunsOfTienPost93/VKS.lua): the long STs-130 rounds only
lines[M .. "VKS"] = { "Uses 12.7x55mm STs-130 rounds" }
lines[M .. "127x55Magazine5_VKS"] = { "Uses 12.7x55mm STs-130 rounds." }
-- The RSh-12 (shared/GunsOfTienPost93/RSh12.lua): the ASh-12's rounds
lines[M .. "RSH12"] = { "Uses 12.7x55mm rounds" }
lines[M .. "127x55MoonClip5_RSH12"] = { "Uses 12.7x55mm rounds." }
-- its brake: the main mod's brake lines (muzzle_devices.py KINDS / BONUS, GoM's wording)
lines[M .. "ASH12_Muzzle_Brake"] = { "Requires 12.7x55mm Muzzle Mount", "Sound Radius reduced by 10 and Volume by 2",
    "Aiming Time reduced by 5", "Automatic fire spread reduced by 5%", "Removes Muzzle Flash", "Can be mounted on" }
GunsOfTien_TooltipStates[M .. "9A91_Integrated_Stock_Deployed"] = GunsOfTien_TooltipStates[M .. "UMP_Integrated_Stock_Deployed"]
-- The PP-91 Kedr (shared/GunsOfTienPost93/Kedr.lua): its folding stock with GoM's MAC-10 stock stats, as the main
-- mod's Mini and Micro Uzi
lines[M .. "KEDR"] = { "Uses 9x18mm Makarov rounds" }
lines[M .. "9x18Magazine20_KEDR"] = { "Uses 9x18mm Makarov rounds." }
lines[M .. "9x18Magazine30_KEDR"] = { "Uses 9x18mm Makarov rounds." }
GunsOfTien_TooltipStates[M .. "KEDR_Integrated_Stock_Deployed"] = {
    "Folding stock deployed:",
    "Aiming Time reduced by 3",
    "Hit Chance increased by 4%",
}
-- The PP-19 Bizon family (shared/GunsOfTienPost93/Bizon.lua): the -2-01's and Vityaz's AKS-74 stock with GoM's AKS-74U
-- stock stats, as the 9A-91's
for gun, uses in pairs({ BIZON = "Uses 9x18mm Makarov rounds", BIZON201 = "Uses 9x19mm rounds",
    BIZON207 = "Uses 7.62x25mm Tokarev rounds", VITYAZ = "Uses 9x19mm rounds" }) do
    lines[M .. gun] = { uses }
end
for mag, uses in pairs({ ["9x18Magazine64_BIZON"] = "Uses 9x18mm Makarov rounds.",
    ["9x19Magazine53_BIZON"] = "Uses 9x19mm rounds.", ["762x25Magazine35_BIZON"] = "Uses 7.62x25mm Tokarev rounds.",
    ["762x25Magazine45_BIZON"] = "Uses 7.62x25mm Tokarev rounds.", ["9x19Magazine30_VITYAZ"] = "Uses 9x19mm rounds.",
    ["9x19Magazine30_VITYAZ_PAIR"] = "Uses 9x19mm rounds.", ["9x19Magazine30_VITYAZ_PAIR_2"] = "Uses 9x19mm rounds." }) do
    lines[M .. mag] = { uses }
end
for _, gun in ipairs({ "BIZON201", "VITYAZ" }) do
    GunsOfTien_TooltipStates[M .. gun .. "_Integrated_Stock_Deployed"] =
        GunsOfTien_TooltipStates[M .. "UMP_Integrated_Stock_Deployed"]
end

for gun, uses in pairs({ MP7A1 = "Uses 4.6x30mm rounds", MP7A2 = "Uses 4.6x30mm rounds", P90TR = "Uses 5.7x28mm rounds",
    PS90 = "Uses 5.7x28mm rounds", AR57 = "Uses 5.7x28mm rounds",
    AR57ULTC = "Uses 5.7x28mm rounds", P50 = "Uses 5.7x28mm rounds", BANSHEE5 = "Uses 5.7x28mm rounds",
    BANSHEE8 = "Uses 5.7x28mm rounds", MDR223 = "Uses .223/5.56x45mm NATO rounds",
    MDR308 = "Uses .308/7.62x51mm NATO rounds" }) do
    lines[M .. gun] = { uses }
end
-- the MDRx .308's ALX bipod handguard: no lines (GoM's bipods change no stats, and it fires semi-automatic only)
for _, mag in ipairs({ "762x51Magazine10_PMAG", "762x51Magazine20_PMAG", "762x51Magazine25_PMAG",
    "762x51Magazine50_PMAG" }) do
    lines[M .. mag] = { "Uses .308/7.62x51mm NATO rounds." }
end

lines["MarzGuns.FIVESEVEN"] = { "Uses 5.7x28mm rounds" }
-- The F2000s and the M17 / M18 (shared/GunsOfTienPost93/F2000.lua, M17.lua); the LG1 worded as GoM's M79
for gun, uses in pairs({ F2000 = "Uses .223/5.56x45mm NATO rounds", F2000TAC = "Uses .223/5.56x45mm NATO rounds",
    F2000GL = "Uses .223/5.56x45mm NATO rounds", F2000GL_LG1 = "Uses 40mm rounds", M17 = "Uses 9x19mm rounds",
    M18 = "Uses 9x19mm rounds" }) do
    lines[M .. gun] = { uses }
end
for _, mag in ipairs({ "9x19Magazine17_M17", "9x19Magazine21_M17", "9x19Magazine23_M17" }) do
    lines[M .. mag] = { "Uses 9x19mm rounds." }
end
lines[M .. "57x28Magazine20_FIVESEVEN"] = { "Uses 5.7x28mm rounds." }
lines[M .. "57x28Magazine30_FIVESEVEN"] = { "Uses 5.7x28mm rounds." }
lines[M .. "UCP"] = { "Uses 4.6x30mm rounds" }
lines[M .. "50Magazine30_DEAGLE"] = { "Uses .50 rounds" }
lines[M .. "57x28Magazine55_FIVESEVEN"] = { "Uses 5.7x28mm rounds" }
lines[M .. "DEAGLEAUTO"] = { "Uses .50 rounds" }          -- GoM's words for its Desert Eagle
lines[M .. "46x30Magazine20_UCP"] = { "Uses 4.6x30mm rounds." }
lines[M .. "46x30Magazine40_UCP"] = { "Uses 4.6x30mm rounds." }
for _, mag in ipairs({ "46x30Magazine20_MP7", "46x30Magazine30_MP7", "46x30Magazine40_MP7", "46x30Magazine60_MP7" }) do
    lines[M .. mag] = { "Uses 4.6x30mm rounds." }
end
-- the P90's magazine, mount device and SP90 and the SS190 round: the main mod's client/GunsOfTien/P90Tooltips.lua

-- suppressors and mount devices in GoM's own wording (its MKI / PBS-1 / P45 and their mounts); the guns each fits are
-- filled into "Can be mounted on" by the main mod's GunLines.lua, from its MountOn. Effects as GoM writes them since
-- its November 2026 update: flat numbers for the can's own gun, ~70% of its sound radius and volume (radius to 5) and
-- 10% of its damage (to 0.05), the way GoM's PBS-1 line is the AK-47's 200 / 40 and 1.5-1.8; the stats stay x0.3
-- sound, x0.9 damage (Guns.lua). MP7A1 114 / 33, 0.9-1.4; P90 118 / 34, 1.0-1.5; Five-seveN 148 / 42, 0.6-1.0;
-- SCAR-H 216 / 62, 1.3-1.8.
for part, can in pairs({
    MP7_Suppressor = { "4.6x30mm",
        "Sound Radius reduced by 80 and Volume by 23",
        "Min Damage reduced by 0.1 and Max Damage by 0.15" },
    P90_Suppressor = { "5.7x28mm",
        "Sound Radius reduced by 85 and Volume by 24",
        "Min Damage reduced by 0.1 and Max Damage by 0.15" },
    FIVESEVEN_Suppressor = { "5.7x28mm",
        "Sound Radius reduced by 105 and Volume by 29",
        "Min Damage reduced by 0.05 and Max Damage by 0.1" },
    SCARH_Suppressor = { "7.62x51mm",
        "Sound Radius reduced by 150 and Volume by 43",
        "Min Damage reduced by 0.15 and Max Damage by 0.2" },
    -- the 9A-91's 106 / 30 down to the AS VAL's 22 / 6 (subsonic 9x39: 9A91.lua; radius to 5 as every can's line),
    -- 0.78-1.56 x0.9 = the AS VAL's 0.7-1.4 (cuts 0.08 / 0.16, to 0.05 as every can's line)
    ["9A91_Suppressor"] = { "9x39mm",
        "Sound Radius reduced by 85 and Volume by 24",
        "Min Damage reduced by 0.1 and Max Damage by 0.15" },
    -- the ASh-12's 131 / 37 down to 30 / 8 (compact) and the AS VAL's 22 / 6 (long; ASH12.lua), 1.3-1.8 x0.9 (cuts
    -- 0.13 / 0.18, to 0.05 as every can's line)
    ASH12_Suppressor = { "12.7x55mm",
        "Sound Radius reduced by 100 and Volume by 29",
        "Min Damage reduced by 0.15 and Max Damage by 0.2" },
    ASH12_Suppressor_Long = { "12.7x55mm",
        "Sound Radius reduced by 110 and Volume by 31",
        "Min Damage reduced by 0.15 and Max Damage by 0.2" },
    -- the M7's 246 / 70 down to 74 / 21 (x0.3, GoM's rifle cans) and 86 / 25 (x0.35, the short one; M7.lua); the
    -- other 6.8x51mm guns start a little louder or quieter. 1.3-1.8 x0.9 (cuts 0.13 / 0.18, to 0.05 as every can's)
    SLX68_Suppressor = { "6.8x51mm",
        "Sound Radius reduced by 70% and Volume by 70%",
        "Min Damage reduced by 0.15 and Max Damage by 0.2" },
    SLX68_Suppressor_Short = { "6.8x51mm",
        "Sound Radius reduced by 65% and Volume by 65%",
        "Min Damage reduced by 0.15 and Max Damage by 0.2" },
}) do
    local t = { "Requires " .. can[1] .. " Muzzle Mount", can[2] }
    if can[3] then t[#t + 1] = can[3] end
    t[#t + 1] = "Removes Muzzle Flash"
    t[#t + 1] = "Can be mounted on"
    lines[M .. part] = t
end
-- the VKS's own can (2026-12-16; VKS.lua): no mount device, it slides into the handguard. The gun bare 131 / 37 and
-- 2.0-2.4, with it 40 / 11 and x0.9 (cuts 0.2 / 0.24, to 0.05 as every can's line)
lines[M .. "VKS_Suppressor"] = {
    "Sound Radius reduced by 90 and Volume by 26",
    "Min Damage reduced by 0.2 and Max Damage by 0.25",
    "Removes Muzzle Flash",
    "Can be mounted on",
}
-- the RSh-12's stock (2026-12-16; RSh12.lua), worded as GoM's stocks and the main mod's APS holster-stock
lines[M .. "RSH12_Stock"] = {
    "Aiming Time reduced by 4",
    "Hit Chance increased by 8%",
    "Needs Screwdriver to install or remove.",
}
-- the mount devices keep the wrench (part type CanonMount); a can fitted on one needs no tool (GoM's November 2026
-- update, its OnCreate/AttachAndDetach.lua)
for part, calibre in pairs({ MP7_Muzzle_Mount_Device = "4.6x30mm", P90_Muzzle_Mount_Device = "5.7x28mm",
    ["9A91_Muzzle_Mount_Device"] = "9x39mm",                  -- the 7.62x51mm one: the main mod's Tooltips.lua
    ASH12_Muzzle_Mount_Device = "12.7x55mm", ["68x51_Muzzle_Mount_Device"] = "6.8x51mm" }) do
    lines[M .. part] = {
        "No Direct Stat Changes",
        "Enables " .. calibre .. " Muzzle Attachments",
        "Needs Wrench to install or remove.",
    }
end
-- GoM's AK can on Post-93's Grozas too (Groza.lua, the main mod's MuzzleFamilies.lua): the main mod's PBS-1 line
-- names them by itself (GunLines.lua reads its MountOn)

lines[M .. "46x30_Bullet"] = { "DM11 solid copper-plated steel bullet", "Piercing targets", "Able to hit up to 2 targets" }
for round, damage in pairs({ ["46x30_Bullet_Subsonic"] = "40%", ["57x28_Bullet_SB193"] = "30%" }) do
    lines[M .. round] = {
        "Damage to targets decreased by " .. damage,
        "Sound radius and volume reduced by 30%",
        "Does not pierce",
        "Stacks with suppressors for maximum effect",
    }
end
lines[M .. "57x28_Bullet_SS197SR"] = {
    "Polymer tip, expands",
    "Damage to targets increased by 20%",
    "Critical Damage increased by 15%",
    "Critical Chance increased by 5%",
    "Chance to degrade weapon condition increased by 18%",
    "Does not pierce",
}
-- worded as the main mod's 9x19 hollow point (its RoundTooltips.lua)
lines[M .. "762x25_Bullet_HollowPoint"] = {
    "Damage to targets increased by 20%",
    "Critical Damage increased by 15%",
    "Critical Chance increased by 5%",
    "Chance to degrade weapon condition increased by 18%",
    "Does not pierce",
}
-- Special rounds audit (2026-11-25): worded as the main mod's generated round lines (RoundTooltips.lua)
lines[M .. "46x30_Bullet_DM21"] = {
    "Soft core, stops in the first target",
    "Damage to targets increased by 10%",
    "Critical Damage increased by 10%",
    "Does not pierce",
}
lines[M .. "9x18_Bullet_PMM"] = {
    "Damage to targets increased by 50%",
    "Critical Damage increased by 50%",
    "Critical Chance increased by 5%",
    "Chance to degrade weapon condition doubled",
    "Piercing targets",
    "Able to hit up to 2 targets",
}
lines[M .. "9x18_Bullet_RG028"] = {
    "Damage to targets decreased by 15%",
    "Critical Damage decreased by 5%",
    "Critical Chance decreased by 10%",
    "Piercing targets",
    "Able to hit up to 5 targets",
}
lines[M .. "762x54_Bullet_SP"] = {
    "Expands on impact",
    "Damage to targets increased by 20%",
    "Critical Damage increased by 15%",
    "Critical Chance increased by 10%",
    "Does not pierce",
}
lines[M .. "762x54_Bullet_7N13"] = {
    "Damage to targets decreased by 15%",
    "Critical Damage decreased by 5%",
    "Critical Chance decreased by 10%",
    "Piercing targets",
    "Able to hit up to 5 targets",
}
lines[M .. "545x39_Bullet_7N22"] = {
    "Damage to targets decreased by 15%",
    "Critical Damage decreased by 5%",
    "Critical Chance decreased by 10%",
    "Piercing targets",
    "Able to hit up to 5 targets",
}
lines[M .. "9x19_Bullet_7N21"] = {
    "Damage to targets decreased by 15%",
    "Critical Damage decreased by 5%",
    "Critical Chance decreased by 10%",
    "Piercing targets",
    "Able to hit up to 5 targets",
}
lines[M .. "762x39_Bullet_HollowPoint"] = {
    "Damage to targets increased by 20%",
    "Critical Damage increased by 15%",
    "Critical Chance increased by 5%",
    "Chance to degrade weapon condition increased by 18%",
    "Does not pierce",
}
lines[M .. "3030_Bullet_FTX"] = {
    "Polymer tip, safe in a tube magazine",
    "Damage to targets increased by 20%",
    "Critical Damage increased by 15%",
    "Critical Chance increased by 5%",
    "Chance to degrade weapon condition increased by 18%",
    "Range increased by 15%",
    "Does not pierce",
}
lines[M .. "50_Bullet_HollowPoint"] = {
    "Damage to targets increased by 20%",
    "Critical Damage increased by 15%",
    "Critical Chance increased by 5%",
    "Chance to degrade weapon condition increased by 18%",
}
lines[M .. "9x39_Bullet_PAB9"] = {
    "Damage to targets decreased by 10%",
    "Piercing targets",
    "Able to hit up to 3 targets",
}
-- 12.7x55mm, the ASh-12.7's (2026-12-05; Ammunition.lua)
lines[M .. "127x55_Bullet"] = { "Heavy subsonic lead bullet", "Piercing targets", "Able to hit up to 2 targets" }
lines[M .. "127x55_Bullet_PS12A"] = {
    "Light supersonic bullet, aluminium core",
    "Damage to targets decreased by 30%",
    "Range increased by 40%",
    "Sound radius and volume increased by 50%",
    "Does not pierce",
}
lines[M .. "127x55_Bullet_PS12B"] = {
    "Damage to targets decreased by 15%",
    "Critical Damage decreased by 5%",
    "Critical Chance decreased by 10%",
    "Piercing targets",
    "Able to hit up to 5 targets",
}
lines[M .. "127x55_Bullet_PD12"] = {
    "Two bullets a shot",
    "Damage of each decreased by 40%",
    "Does not pierce",
}
-- 12.7x55mm STs-130, the VKS's (2026-12-15; Ammunition.lua)
lines[M .. "127x55STs_Bullet"] = { "Heavy subsonic sniper bullet", "Piercing targets", "Able to hit up to 2 targets" }
lines[M .. "127x55STs_Bullet_PT"] = {
    "Sniper load",
    "Hit Chance increased by 15%",
    "Critical Chance increased by 10%",
    "Piercing targets",
    "Able to hit up to 2 targets",
}
lines[M .. "127x55STs_Bullet_PT2"] = {
    "Solid bronze sniper bullet",
    "Hit Chance increased by 10%",
    "Damage to targets decreased by 5%",
    "Piercing targets",
    "Able to hit up to 3 targets",
}
lines[M .. "127x55STs_Bullet_VPS"] = {
    "Damage to targets decreased by 15%",
    "Critical Damage decreased by 5%",
    "Critical Chance decreased by 10%",
    "Piercing targets",
    "Able to hit up to 5 targets",
}
-- 6.8x51mm, the M7's, M8's and M250s' (2026-12-14; Ammunition.lua)
lines[M .. "68x51_Bullet"] = { "Brass-cased full metal jacket", "Piercing targets", "Able to hit up to 2 targets" }
lines[M .. "68x51_Bullet_Hybrid"] = {
    "Steel-based hybrid case, high pressure",
    "Damage to targets increased by 25%",
    "Critical Damage increased by 25%",
    "Critical Chance increased by 5%",
    "Range increased by 15%",
    "Sound radius and volume increased by 15%",
    "Chance to degrade weapon condition increased by 33%",
    "Piercing targets",
    "Able to hit up to 2 targets",
}
lines[M .. "68x51_Bullet_AP"] = {
    "Damage to targets decreased by 15%",
    "Critical Damage decreased by 5%",
    "Critical Chance decreased by 10%",
    "Piercing targets",
    "Able to hit up to 5 targets",
}
lines[M .. "68x51_Bullet_Hunting"] = {
    "Bonded bullet that opens in the target",
    "Damage to targets increased by 20%",
    "Critical Damage increased by 15%",
    "Critical Chance increased by 5%",
    "Chance to degrade weapon condition increased by 18%",
    "Does not pierce",
}
-- The M250's belt pouches take a link per round, only while the main mod's sandbox option BeltLinks is on (its
-- client/GunsOfTien/M249Tooltips.lua does the same for its belt boxes): set at OnGameStart, taken out first so that
-- another world loaded in the same session starts clean. The pouches' other lines are written where the guns are.
local LINK_LINE = "Takes one 6.8mm Belt Link per round"
Events.OnGameStart.Add(function()
    local BeltLinks = GunsOfTien_BeltLinks
    local enabled = BeltLinks ~= nil and BeltLinks.isEnabled()
    for _, box in ipairs({ M .. "68x51Box100_M250", M .. "68x51Box50_M250" }) do
        local list = lines[box] or {}
        for i = #list, 1, -1 do
            if list[i] == LINK_LINE then table.remove(list, i) end
        end
        if enabled then list[#list + 1] = LINK_LINE end
        lines[box] = list
    end
end)
lines[M .. "12Gauge_Shell_DragonsBreath"] = {
    "Damage to targets decreased by 99%",
    "Critical Damage decreased by 50%",
    "Critical Chance decreased by 70%",
    "Range reduced by 25%",
    "Pellet spread wider by 150%",
    "Chance to degrade weapon condition increased by 43%",
    "Each pellet hit sets the target on fire: 80% up close, 50% at max range",
    "Burns for 10 seconds, each hit restarts it",
    "The fire stays on the target",
    "Spreads to zombies touching it for 1 second",
}
