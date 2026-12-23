--[[
    Guns of Tien - Post-93 -- Guns of Marz's grip stances on Post-93's guns, as the main mod's GunsOfTien/GripStances.lua
    (see there): the two-handed guns with a short front end take GoM's "SMG" stance with its "ForegripSMG" variant, as
    GoM's MP5s and FAMAS. The stance only moves the left hand, 46 mm further back than the rifle clips (y 0.180
    against 0.226 bare, 0.172 against 0.218 on a foregrip), so a gun is listed by where its handguard and foregrip
    are, not by its reload:
    - the bullpups, the UMPs, the Vector .45, the 9A-91 and VSK-94, whose front ends stop short of the rifle hold;
    - the SCAR-L, the M8 and the Banshees, whose foregrips (y 0.166-0.186) are behind the rifle hold's hand;
    - the launcher weapons Gunworks swaps the A-91Ms, the F2000 and the Groza for, or the hand jumps on every switch.
    Not listed (user, 2026-12-24, after the stance audit): the AR-57s and the Vector CRB, whose foregrips (y 0.199,
    0.219, 0.244) are ahead of the SMG hold's hand. The one-handed guns (MP7s, P90 TR, Vector 9mm and SDP, Groza-2,
    pistols) are left as they are.
--]]

local GripAnim = require("WeaponSystems/Utils/GripAnim")
local SMG = require("GunsOfTien/GripStances")

local M = "GunsOfTienPost93."
local entries = {}
for _, gun in ipairs({ "AUGA3", "AUGPARA", "AUGHBAR", "MDR223", "MDR308", "PS90", "GROZA1", "GROZAGL",
    "GROZAGL_GP25", "GROZA4", "UMP45", "UMP9", "VECTOR45", "A91M", "A91M_GL", "A91MPROTO", "A91MPROTO_GL", "ASH12",
    "VKS", "F2000", "F2000TAC", "F2000GL", "F2000GL_LG1", "9A91", "VSK94", "SCARL", "M8", "BANSHEE5", "BANSHEE8" }) do
    entries[M .. gun] = SMG
end
GripAnim.RegisterMultipleWeapons(entries)
