--[[
    Guns of Tien - Post-93 -- Hot Brass (spent casing ejection) for the MP7A1 / A2, P90 TR, Five-seveN, UCP, SCAR-L and SCAR-H,
    UMP45 and UMP9, Steyr AUG A3, Para and HBAR, KRISS Vector .45 and 9mm, MDRx .223 and .308, the HK416 .22 pistol, the HK417s, the PP-19 Bizon family, the AN-94, the ASh-12, the Mk 14, the Saiga-12K

    Casings by round item key, ejection by gun full type (falls back to a default per reload type), pressure by the
    Gunworks ammo profile name. Hot Brass ships the casings HBVCEF.46x30_Casing / 57x28_Casing. Only with Hot Brass (HBVCEFb42).
    Every round gets a casing of its own calibre: when Hot Brass has none, make one (items_casings.txt), never borrow
    another calibre's. Check: py tests/casing_test.py.
--]]

if not getActivatedMods():contains("HBVCEFb42") then return end

local ok, SpentCasingPhysics = pcall(require, "SpentCasingPhysics/Init")
if not ok or type(SpentCasingPhysics) ~= "table" then return end

SpentCasingPhysics.RegisterCasingToAmmo({
    ["GunsOfTienPost93.46x30_Bullet"] = "HBVCEF.46x30_Casing",
    ["GunsOfTienPost93.46x30_Bullet_Subsonic"] = "HBVCEF.46x30_Casing",
    -- SS190 (GunsOfTienPost93.57x28_Bullet) is the main mod's since 2026-11-03 (its HotBrass.lua)
    ["GunsOfTienPost93.57x28_Bullet_SB193"] = "HBVCEF.57x28_Casing",
    ["GunsOfTienPost93.57x28_Bullet_SS197SR"] = "HBVCEF.57x28_Casing",
    -- the Tokarev hollow point on the main mod's Tokarev casing (Hot Brass has none of its own)
    ["GunsOfTienPost93.762x25_Bullet_HollowPoint"] = "GunsOfTien.762x25_Casing",
    -- Special rounds audit (2026-11-25); the 9x18 on the main mod's 9x18 casing
    ["GunsOfTienPost93.46x30_Bullet_DM21"] = "HBVCEF.46x30_Casing",
    ["GunsOfTienPost93.9x18_Bullet_PMM"] = "GunsOfTien.9x18_Casing",
    ["GunsOfTienPost93.9x18_Bullet_RG028"] = "GunsOfTien.9x18_Casing",
    ["GunsOfTienPost93.762x54_Bullet_SP"] = "HBVCEF.762x54_Casing",
    ["GunsOfTienPost93.762x54_Bullet_7N13"] = "HBVCEF.762x54_Casing",
    ["GunsOfTienPost93.545x39_Bullet_7N22"] = "HBVCEF.545x39_Casing",
    ["GunsOfTienPost93.9x19_Bullet_7N21"] = "HBVCEF.9x19_Casing",
    ["GunsOfTienPost93.762x39_Bullet_HollowPoint"] = "HBVCEF.762x39_Casing",
    ["GunsOfTienPost93.3030_Bullet_FTX"] = "HBVCEF.3030_Casing",
    ["GunsOfTienPost93.50_Bullet_HollowPoint"] = "HBVCEF.50_Casing",
    ["GunsOfTienPost93.12Gauge_Shell_DragonsBreath"] = "HBVCEF.12Gauge_Hull_Red",
    ["GunsOfTienPost93.9x39_Bullet_PAB9"] = "HBVCEF.9x39_Casing",
    -- 12.7x55mm (Hot Brass has none): our own casing (items_casings.txt) on the .45-70's mesh, the nearest long
    -- straight case, as its round mesh (Hot Brass's own until 2026-12-21, so it was named ".45-70 Casing")
    ["GunsOfTienPost93.127x55_Bullet"] = "GunsOfTienPost93.127x55_Casing",
    ["GunsOfTienPost93.127x55_Bullet_PS12A"] = "GunsOfTienPost93.127x55_Casing",
    ["GunsOfTienPost93.127x55_Bullet_PS12B"] = "GunsOfTienPost93.127x55_Casing",
    ["GunsOfTienPost93.127x55_Bullet_PD12"] = "GunsOfTienPost93.127x55_Casing",
    -- 12.7x55mm STs-130: the PS-12's case
    ["GunsOfTienPost93.127x55STs_Bullet"] = "GunsOfTienPost93.127x55_Casing",
    ["GunsOfTienPost93.127x55STs_Bullet_PT"] = "GunsOfTienPost93.127x55_Casing",
    ["GunsOfTienPost93.127x55STs_Bullet_PT2"] = "GunsOfTienPost93.127x55_Casing",
    ["GunsOfTienPost93.127x55STs_Bullet_VPS"] = "GunsOfTienPost93.127x55_Casing",
    -- 6.8x51mm (Hot Brass has none): our own casing on the 7.62x51's mesh, the same case but for the neck
    ["GunsOfTienPost93.68x51_Bullet"] = "GunsOfTienPost93.68x51_Casing",
    ["GunsOfTienPost93.68x51_Bullet_Hybrid"] = "GunsOfTienPost93.68x51_Casing",
    ["GunsOfTienPost93.68x51_Bullet_AP"] = "GunsOfTienPost93.68x51_Casing",
    ["GunsOfTienPost93.68x51_Bullet_Hunting"] = "GunsOfTienPost93.68x51_Casing",
})

-- Hot Brass launches a casing from a point in front of the shooter (forward / side / height, tiles and levels from
-- the feet), not from the gun model. Both guns are held like a pistol, out at arm's length, so they start where GoM
-- starts its handgun-held SMGs (MP5K / TEC9 / MAC10: forward 0.55, side 0.06, height 0.53).
-- forwardOffset: the ejection port moved toward the grip when our guns were resized to the M16A2's proportion
-- (2026-10-26): each value lowered by (1 - size change) x the port's old distance ahead of the grip x 1.5 tiles a unit.
SpentCasingPhysics.RegisterWeaponParams({
    -- Thrown out to the right like GoM's MP5K (about 1 s in the air, 1.7 tiles out).
    ["GunsOfTienPost93.MP7A1"] = {
        forwardOffset = 0.544,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.60,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- the MP7A2 ejects as the A1
    ["GunsOfTienPost93.MP7A2"] = {
        forwardOffset = 0.544,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.60,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The P90 throws its cases straight down through the port under the grip: a short fall from under the gun with a
    -- slight forward drift (about 0.5 s). Hot Brass's own P90 entry (verticalForce -0.6) lands them almost at once.
    ["GunsOfTienPost93.P90TR"] = {
        forwardOffset = 0.50,
        sideOffset    = 0.0,
        heightOffset  = 0.45,
        shellForce    = 0.15,
        sideSpread    = 10,
        heightSpread  = { 0, 10 },
        ejectAngle    = 0,
        verticalForce = -0.05,
        spinForce     = { 24, 34 },
    },
    -- The PS90 Carbine throws them down the same chute, held as a rifle: the port nearer the shoulder.
    ["GunsOfTienPost93.PS90"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.0,
        heightOffset  = 0.45,
        shellForce    = 0.15,
        sideSpread    = 10,
        heightSpread  = { 0, 10 },
        ejectAngle    = 0,
        verticalForce = -0.05,
        spinForce     = { 24, 34 },
    },
    -- The AR-57s drop theirs straight down through the lower's empty magazine well (the PS90's values).
    ["GunsOfTienPost93.AR57"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.0,
        heightOffset  = 0.45,
        shellForce    = 0.15,
        sideSpread    = 10,
        heightSpread  = { 0, 10 },
        ejectAngle    = 0,
        verticalForce = -0.05,
        spinForce     = { 24, 34 },
    },
    ["GunsOfTienPost93.AR57ULTC"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.0,
        heightOffset  = 0.45,
        shellForce    = 0.15,
        sideSpread    = 10,
        heightSpread  = { 0, 10 },
        ejectAngle    = 0,
        verticalForce = -0.05,
        spinForce     = { 24, 34 },
    },
    -- Pistols ejecting to the right: GoM's M92FS values.
    ["GunsOfTienPost93.UCP"] = {
        forwardOffset = 0.384,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.60,
        sideSpread    = 45,
        heightSpread  = 60,
        spinForce     = { 12, 16 },
    },
    -- the Desert Eagle Auto Prototype: GoM's Desert Eagle's values
    ["GunsOfTienPost93.DEAGLEAUTO"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.35,
        sideSpread    = 30,
        heightSpread  = { 100, 130 },
        ejectAngle    = 0,
        spinForce     = { 14, 20 },
    },
    -- The SCARs eject to the right like GoM's M4A1 / FAL (their values; the SCAR-H's casings fly a little further).
    ["GunsOfTienPost93.SCARL"] = {
        forwardOffset = 0.291,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 64, 128 },
    },
    ["GunsOfTienPost93.SCARH"] = {
        forwardOffset = 0.39,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.95,
        sideSpread    = 60,
        heightSpread  = 90,
        ejectAngle    = 80,
        spinForce     = { 86, 124 },
    },
    -- The HK416 ejects from its AR port as GoM's M4A1 (the SCAR-L's values, which are the M4A1's).
    ["GunsOfTienPost93.HK416"] = {
        forwardOffset = 0.291,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 64, 128 },
    },
    -- The Banshee Mk57s eject from their AR port (the HK416's values); the P50 to its right as a pistol (the Five-seveN's).
    ["GunsOfTienPost93.BANSHEE5"] = {
        forwardOffset = 0.291,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 64, 128 },
    },
    ["GunsOfTienPost93.BANSHEE8"] = {
        forwardOffset = 0.291,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 64, 128 },
    },
    ["GunsOfTienPost93.P50"] = {
        forwardOffset = 0.383,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.60,
        sideSpread    = 45,
        heightSpread  = 60,
        spinForce     = { 12, 16 },
    },
    -- The Mk 11 Mod 0 throws its cases out of its AR port as the main mod's SR-25 (GoM's AR15's angles, a 7.62x51's
    -- force).
    -- The SV-98 is worked by hand as GoM's M24 (its values: a bolt-action case is pulled out, not thrown).
    ["GunsOfTienPost93.SV98"] = {
        forwardOffset = 0.40,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.45,
        sideSpread    = 60,
        heightSpread  = 60,
        spinForce     = { 8, 12 },
    },
    -- The SV-99s pull their .22 cases out with the toggle (the SV-98's values, lighter).
    ["GunsOfTienPost93.SV99"] = {
        forwardOffset = 0.40,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.30,
        sideSpread    = 60,
        heightSpread  = 60,
        spinForce     = { 8, 12 },
    },
    -- The Mk 14 Mod 0 is an M14: GoM's M14 values (cases up and to the right out of the open top).
    ["GunsOfTienPost93.MK14"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.55,
        sideSpread    = 90,
        heightSpread  = { 80, 90 },
        ejectAngle    = 25,
        spinForce     = { 86, 124 },
    },
    -- The M7 and M8 throw their 6.8x51mm cases out of an AR-type port: the Mk 11's values (GoM's AR15's angles, a
    -- 7.62x51-size case's force)
    ["GunsOfTienPost93.M7"] = {
        forwardOffset = 0.30, sideOffset = 0.10, heightOffset = 0.45, shellForce = 1.0,
        sideSpread = 60, heightSpread = 30, ejectAngle = 75, spinForce = { 74, 86 },
    },
    ["GunsOfTienPost93.M8"] = {
        forwardOffset = 0.30, sideOffset = 0.10, heightOffset = 0.45, shellForce = 1.0,
        sideSpread = 60, heightSpread = 30, ejectAngle = 75, spinForce = { 74, 86 },
    },
    -- The M250s drop their cases from the receiver's right as the main mod's M249 (its values, a 7.62x51-size case)
    ["GunsOfTienPost93.M250"] = {
        forwardOffset = 0.288, sideOffset = 0.08, heightOffset = 0.44, shellForce = 0.45,
        sideSpread = 30, heightSpread = { 0, 10 }, ejectAngle = 80, verticalForce = -0.05, spinForce = { 46, 64 },
    },
    ["GunsOfTienPost93.M250A1"] = {
        forwardOffset = 0.288, sideOffset = 0.08, heightOffset = 0.44, shellForce = 0.45,
        sideSpread = 30, heightSpread = { 0, 10 }, ejectAngle = 80, verticalForce = -0.05, spinForce = { 46, 64 },
    },
    -- The Saiga-12K throws its hulls to the right from an AK-type port: the AN-94's port place and angle, the throw
    -- and spin GoM gives its AA-12's 12 gauge hulls
    ["GunsOfTienPost93.SAIGA12"] = {
        forwardOffset = 0.35, sideOffset = 0.10, heightOffset = 0.45, shellForce = 0.65,
        sideSpread = 50, heightSpread = 50, ejectAngle = 45, spinForce = { 12, 18 },
    },
    ["GunsOfTienPost93.MK11"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 1.0,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 74, 86 },
    },
    -- The HK417s throw their 7.62x51 cases out of their AR port as the Mk 11 (its values).
    ["GunsOfTienPost93.HK417"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 1.0,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 74, 86 },
    },
    ["GunsOfTienPost93.HK417S"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 1.0,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 74, 86 },
    },
    -- The Grozas eject to the right from the port behind the grip, close to the cheek: GoM's AKS-74U / AS VAL
    -- angles and force from the FAMAS's place (another bullpup). The Groza-2 is held like a pistol: the MP7's place
    -- and angles (another pistol-held gun) with the port's 0.1 further back, the AKS-74U's force (to check in game).
    ["GunsOfTienPost93.GROZA1"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 75,
        ejectAngle    = 45,
        spinForce     = { 164, 164 },
    },
    ["GunsOfTienPost93.GROZAGL"] = {           -- the Groza-1's port; the GP-25 itself is caseless
        forwardOffset = 0.10,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 75,
        ejectAngle    = 45,
        spinForce     = { 164, 164 },
    },
    -- The A-91M throws its cases forward (GunRF: deflected along the breech face, then out of a slot on the right
    -- ahead of the port): the Grozas' place behind the grip, the angle turned forward (25 against 45)
    ["GunsOfTienPost93.A91M"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 40,
        heightSpread  = 60,
        ejectAngle    = 25,
        spinForce     = { 164, 164 },
    },
    -- The A-91M Prototype the same way: its chute ends on the right over the grip
    ["GunsOfTienPost93.A91MPROTO"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 40,
        heightSpread  = 60,
        ejectAngle    = 25,
        spinForce     = { 164, 164 },
    },
    -- The AN-94 throws its cases to the right from its AK-type port over the magazine: the 9A-91's values (GoM's
    -- AKS-74U port place, a rifle case's throw)
    ["GunsOfTienPost93.AN94"] = {
        forwardOffset = 0.35, sideOffset = 0.10, heightOffset = 0.45, shellForce = 0.90,
        sideSpread = 60, heightSpread = 75, ejectAngle = 45, spinForce = { 64, 128 },
    },
    ["GunsOfTienPost93.GROZA2"] = {
        forwardOffset = 0.44,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.90,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 164, 164 },
    },
    ["GunsOfTienPost93.GROZA4"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.09,
        heightOffset  = 0.47,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 75,
        ejectAngle    = 45,
        spinForce     = { 64, 128 },
    },
    -- The Kedr throws its cases out to the right from the port in its cover, held like a pistol: the MP7's throw
    -- (GoM's MP5K's), a little lighter (9x18).
    ["GunsOfTienPost93.KEDR"] = {
        forwardOffset = 0.544,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.55,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The 9A-91 and VSK-94 eject to the right from the AK-type port: GoM's AKS-74U's and AS VAL's values (the same
    -- 9x39 round as the AS VAL; the VSK-94's port as far ahead of the grip)
    ["GunsOfTienPost93.9A91"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 75,
        ejectAngle    = 45,
        spinForce     = { 64, 128 },
    },
    -- The ASh-12 throws its long cases to the right from the port behind the grip (a bullpup's, L 381-450): the
    -- Groza-4's place, a rifle case's throw a little harder (the heavier 12.7x55)
    ["GunsOfTienPost93.ASH12"] = {
        forwardOffset = 0.10, sideOffset = 0.10, heightOffset = 0.47, shellForce = 1.0,
        sideSpread = 60, heightSpread = 75, ejectAngle = 45, spinForce = { 64, 128 },
    },
    -- The VKS pulls its long cases out by hand behind the grip (a bullpup's port, on the right): the ASh-12's place,
    -- the SV-98's bolt-action throw
    ["GunsOfTienPost93.VKS"] = {
        forwardOffset = 0.10, sideOffset = 0.10, heightOffset = 0.47, shellForce = 0.45,
        sideSpread = 60, heightSpread = 60, spinForce = { 8, 12 },
    },
    ["GunsOfTienPost93.VSK94"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.09,
        heightOffset  = 0.47,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 75,
        ejectAngle    = 45,
        spinForce     = { 64, 128 },
    },
    -- The PP-19 Bizon family ejects to the right from the AKS-74 receiver's port: the 9A-91's place (GoM's AKS-74U),
    -- the throw of a pistol case as the Kedr's and GoM's MP5's (the Tokarev a little harder)
    ["GunsOfTienPost93.BIZON"] = {
        forwardOffset = 0.35, sideOffset = 0.10, heightOffset = 0.45, shellForce = 0.55,
        sideSpread = 60, heightSpread = 75, ejectAngle = 45, spinForce = { 24, 34 },
    },
    ["GunsOfTienPost93.BIZON201"] = {
        forwardOffset = 0.35, sideOffset = 0.10, heightOffset = 0.45, shellForce = 0.65,
        sideSpread = 60, heightSpread = 75, ejectAngle = 45, spinForce = { 24, 34 },
    },
    ["GunsOfTienPost93.BIZON207"] = {
        forwardOffset = 0.35, sideOffset = 0.10, heightOffset = 0.45, shellForce = 0.70,
        sideSpread = 60, heightSpread = 75, ejectAngle = 45, spinForce = { 24, 34 },
    },
    ["GunsOfTienPost93.VITYAZ"] = {
        forwardOffset = 0.35, sideOffset = 0.10, heightOffset = 0.45, shellForce = 0.65,
        sideSpread = 60, heightSpread = 75, ejectAngle = 45, spinForce = { 24, 34 },
    },
    -- The UMPs eject to the right like GoM's MP5 (its values).
    ["GunsOfTienPost93.UMP45"] = {
        forwardOffset = 0.332,
        sideOffset    = 0.08,
        heightOffset  = 0.48,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    ["GunsOfTienPost93.UMP9"] = {
        forwardOffset = 0.332,
        sideOffset    = 0.08,
        heightOffset  = 0.48,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The AUGs eject to the right from the main mod's AUG A1 port, behind the grip (its values); the Para's 9mm cases
    -- thrown as gently as the UMPs', the HBAR's 7.62x39 a little further, as the SCAR-H's.
    ["GunsOfTienPost93.AUGA3"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.08,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 64, 128 },
    },
    ["GunsOfTienPost93.AUGPARA"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.08,
        heightOffset  = 0.45,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 55,
        spinForce     = { 24, 34 },
    },
    ["GunsOfTienPost93.AUGHBAR"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.08,
        heightOffset  = 0.45,
        shellForce    = 0.95,
        sideSpread    = 60,
        heightSpread  = 60,
        ejectAngle    = 60,
        spinForce     = { 86, 124 },
    },
    -- The Vectors eject to the right: the rifle-held .45 as the UMPs, the pistol-held 9mm as the MP7 (their values).
    ["GunsOfTienPost93.VECTOR45"] = {
        forwardOffset = 0.332,
        sideOffset    = 0.08,
        heightOffset  = 0.48,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The CRB: the .45's receiver, port and hold
    ["GunsOfTienPost93.VECTORCRB"] = {
        forwardOffset = 0.332,
        sideOffset    = 0.08,
        heightOffset  = 0.48,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    ["GunsOfTienPost93.VECTOR9"] = {
        forwardOffset = 0.544,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.60,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The SDP: the 9mm's receiver, port and hold
    ["GunsOfTienPost93.VECTORSDP"] = {
        forwardOffset = 0.544,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.60,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The HK416 .22 Quad Rail Pistol: held like the SDP, its AR port just ahead of the grip as on the MP7 (the SDP's
    -- place); a .22 LR case is light, so it flies less far (the main mod maps the .22 rounds to HBVCEF.22_Casing).
    ["GunsOfTienPost93.HK416QR22"] = {
        forwardOffset = 0.544,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.45,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 16, 24 },
    },
    -- The MDRx .223 ejects to the right from its side-eject port behind the grip, as the AUG A3 (its values). The .308
    -- ejects forward: its chute carries the case along the right side and drops it out by the handguard's rear, ahead
    -- of the grip, forward and a little right, gently (the chute takes the speed out of it).
    ["GunsOfTienPost93.MDR223"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.08,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 64, 128 },
    },
    ["GunsOfTienPost93.MDR308"] = {
        forwardOffset = 0.36,
        sideOffset    = 0.08,
        heightOffset  = 0.45,
        shellForce    = 0.45,
        sideSpread    = 20,
        heightSpread  = { 10, 30 },
        ejectAngle    = 25,
        spinForce     = { 24, 48 },
    },
    -- The F2000 ejects forward: cases ride a chute over the barrel and drop out of the door at the front right
    -- (first pass, not tuned in game); the launcher gun the same port, the LG1 keeps its case until reloaded.
    ["GunsOfTienPost93.F2000"] = {
        forwardOffset = 0.42,
        sideOffset    = 0.06,
        heightOffset  = 0.48,
        shellForce    = 0.35,
        sideSpread    = 30,
        heightSpread  = 20,
        ejectAngle    = 20,
        spinForce     = { 16, 32 },
    },
    ["GunsOfTienPost93.F2000TAC"] = {
        forwardOffset = 0.42,
        sideOffset    = 0.06,
        heightOffset  = 0.48,
        shellForce    = 0.35,
        sideSpread    = 30,
        heightSpread  = 20,
        ejectAngle    = 20,
        spinForce     = { 16, 32 },
    },
    ["GunsOfTienPost93.F2000GL"] = {
        forwardOffset = 0.42,
        sideOffset    = 0.06,
        heightOffset  = 0.48,
        shellForce    = 0.35,
        sideSpread    = 30,
        heightSpread  = 20,
        ejectAngle    = 20,
        spinForce     = { 16, 32 },
    },
    -- The M17 and M18: the Five-seveN's port, 9mm cases thrown a little harder
    ["GunsOfTienPost93.M17"] = {
        forwardOffset = 0.383,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.70,
        sideSpread    = 45,
        heightSpread  = 60,
        spinForce     = { 12, 16 },
    },
    ["GunsOfTienPost93.M18"] = {
        forwardOffset = 0.36,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.70,
        sideSpread    = 45,
        heightSpread  = 60,
        spinForce     = { 12, 16 },
    },
    ["MarzGuns.FIVESEVEN"] = {
        forwardOffset = 0.383,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.60,
        sideSpread    = 45,
        heightSpread  = 60,
        spinForce     = { 12, 16 },
    },
})

SpentCasingPhysics.RegisterPressureProfiles({
    ["GunsOfTienPost93_46x30Subsonic"] = 0.4,
    ["GunsOfTienPost93_57x28SB193"] = 0.4,
    -- the 6.8x51 hybrid case's high pressure: the main mod's +P value
    ["GunsOfTienPost93_68x51Hybrid"] = 1.3,
})

SpentCasingPhysics.RegisterItemSound({
    ["HBVCEF.46x30_Casing"] = "Bullet",
    ["HBVCEF.57x28_Casing"] = "Bullet",
})
