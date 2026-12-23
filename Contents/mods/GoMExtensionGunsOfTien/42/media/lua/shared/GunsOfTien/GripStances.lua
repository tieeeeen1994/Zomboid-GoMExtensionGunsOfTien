--[[
    Guns of Tien -- Guns of Marz's grip stances on our guns (GoM's November 2026 update: "new stances for MP5,
    Thompson and Famas including foregrip animation").

    GoM registers its MP5s, Thompson and FAMAS with Gunworks' GripAnim as { animId = "SMG", variants = { Foregrip =
    "ForegripSMG" } } (its Registries/GripStances.lua): GoM's own SMG idle / move / aim nodes, and their foregrip
    versions while a registered foregrip is fitted. They only bring the left hand 46 mm further back than the rifle
    clips, so our two-handed guns with a short front end are registered the same way: here the AUG A1, the SVU, the
    unused two-handed Uzi, the PPSh-41 and the M3 (Post-93's GripStances.lua does its own). A gun whose foregrip or
    handguard is further forward stays on the rifle clips, whatever its reload.
    These are GoM's nodes, not ours (CLAUDE.md, "GoM's animations only"); they need Weapon = firearm, a two-handed
    gun in both hands, so our one-handed guns (pistol clips) are left as they are. Other two-handed guns carrying
    GoM's Stub, MKC or MK2 foregrip take GoM's rifle foregrip stance by themselves (Gunworks finds the part).
--]]

local GripAnim = require("WeaponSystems/Utils/GripAnim")
pcall(require, "MarzWeapons/Registries/GripStances")
pcall(require, "MarzWeapons/Registries/Foregrips")

local SMG = { animId = "SMG", variants = { [GripAnim.FOREGRIP] = "ForegripSMG" } }

GripAnim.RegisterMultipleWeapons({
    ["GunsOfTien.AUG"] = SMG,
    ["GunsOfTien.SVU"] = SMG,
    ["GunsOfTien.UZI_2H"] = SMG,
    -- GoM holds its Thompson this way too; the PPSh-41 borrows its reload
    ["GunsOfTien.PPSH41"] = SMG,
    ["GunsOfTien.M3"] = SMG,
})

return SMG
