--[[
    Guns of Tien -- Hot Brass (spent casing ejection) for the new rounds

    Hot Brass looks a casing up by the gun's round (AmmoType item key); a round with no entry ejects nothing when
    fired. Pressure profiles are keyed by the Gunworks ammo profile name and scale how hard the casing is thrown
    (Guns of Marz: subsonic 0.25, AP / HP 1.1, overpressured 1.7). Only when Hot Brass (mod id HBVCEFb42) is on.
    Every round gets a casing of its own calibre: when Hot Brass has none, make one (items_casings.txt), never borrow
    another calibre's. Check: py tests/casing_test.py.
--]]

if not getActivatedMods():contains("HBVCEFb42") then return end

local ok, SpentCasingPhysics = pcall(require, "SpentCasingPhysics/Init")
if not ok or type(SpentCasingPhysics) ~= "table" then return end

SpentCasingPhysics.RegisterCasingToAmmo({
    ["GunsOfTien.762x39_Bullet_US"] = "HBVCEF.762x39_Casing",
    ["GunsOfTien.762x39_Bullet_SP"] = "HBVCEF.762x39_Casing",
    ["GunsOfTien.762x39_Bullet_SteelCore"] = "HBVCEF.762x39_Casing",
    ["GunsOfTien.9x19_Bullet_Subsonic"] = "HBVCEF.9x19_Casing",
    ["GunsOfTien.9x19_Bullet_HollowPoint"] = "HBVCEF.9x19_Casing",
    ["GunsOfTien.9x19_Bullet_PPP"] = "HBVCEF.9x19_Casing",
    ["GunsOfTien.45_Bullet_HollowPoint"] = "HBVCEF.45_Casing",
    ["GunsOfTien.45_Bullet_P"] = "HBVCEF.45_Casing",
    ["GunsOfTien.9x39_Bullet_SP6"] = "HBVCEF.9x39_Casing",
    ["GunsOfTien.3006_Bullet_SP"] = "HBVCEF.3006_Casing",
    ["GunsOfTien.308_Bullet_SP"] = "HBVCEF.308_Casing",
    -- Hot Brass has only red and green hulls; birdshot hulls are green more often than not.
    ["GunsOfTien.12Gauge_Shell_Birdshot"] = "HBVCEF.12Gauge_Hull_Green",
    -- the P90's SS190 (Post-93's id, moved here with the P90 on 2026-11-03)
    ["GunsOfTienPost93.57x28_Bullet"] = "HBVCEF.57x28_Casing",
    ["GunsOfTien.22LR_Bullet"] = "HBVCEF.22_Casing",
    ["GunsOfTien.22LR_Bullet_Subsonic"] = "HBVCEF.22_Casing",
    ["GunsOfTien.22LR_Bullet_HollowPoint"] = "HBVCEF.22_Casing",
    ["GunsOfTien.22LR_Bullet_HyperVelocity"] = "HBVCEF.22_Casing",
    -- no 7.62x25 or 9x18 casing in Hot Brass: our own (items_casings.txt) on the nearest one's mesh, the 5.7x28's small
    -- bottleneck and the .380's (9x17); until 2026-12-21 Hot Brass's own, so a Makarov threw ".380 Casing"s
    ["GunsOfTien.762x25_Bullet"] = "GunsOfTien.762x25_Casing",
    ["GunsOfTien.762x25_Bullet_SteelCore"] = "GunsOfTien.762x25_Casing",
    ["GunsOfTien.762x25_Bullet_Subsonic"] = "GunsOfTien.762x25_Casing",
    ["GunsOfTien.9x18_Bullet"] = "GunsOfTien.9x18_Casing",
    ["GunsOfTien.762x51_Bullet_M61"] = "HBVCEF.762x51_Casing",
    ["GunsOfTien.3006_Bullet_M2"] = "HBVCEF.3006_Casing",
    ["GunsOfTien.545x39_Bullet_7U1"] = "HBVCEF.545x39_Casing",
    ["GunsOfTien.545x39_Bullet_7N10"] = "HBVCEF.545x39_Casing",
    ["GunsOfTien.38_Bullet_P"] = "HBVCEF.38_Casing",
    ["GunsOfTien.38_Bullet_HollowPoint"] = "HBVCEF.38_Casing",
    ["GunsOfTien.357_Bullet_HollowPoint"] = "HBVCEF.357_Casing",
    ["GunsOfTien.44_Bullet_Special"] = "HBVCEF.44_Casing",
    ["GunsOfTien.44_Bullet_HollowPoint"] = "HBVCEF.44_Casing",
    ["GunsOfTien.12Gauge_Shell_Flechette"] = "HBVCEF.12Gauge_Hull_Green",
    ["GunsOfTien.762x54_Bullet_B32"] = "HBVCEF.762x54_Casing",
})

SpentCasingPhysics.RegisterPressureProfiles({
    ["GunsOfTien_762x39US"] = 0.25,
    ["GunsOfTien_9x19Subsonic"] = 0.7,
    ["GunsOfTien_9x19PPP"] = 1.7,
    ["GunsOfTien_22LRSubsonic"] = 0.7,
    ["GunsOfTien_22LRHyperVelocity"] = 1.7,
    ["GunsOfTien_762x25Subsonic"] = 0.7,
    ["GunsOfTien_545x39_7U1"] = 0.25,
    ["GunsOfTien_38P"] = 1.3,
    ["GunsOfTien_44Special"] = 0.6,
    ["GunsOfTien_45P"] = 1.3,
    ["GunsOfTien_12GaugeBirdshot"] = 0.9,
})

-- The M249 throws its cases (no links: user, 2026-10-22) down and to the right through the port at the bottom of the
-- receiver's right side: Post-93's P90 fall (a short drop from under the gun) turned out to the right, at GoM's M60
-- position along the gun.
-- forwardOffset: the ejection port moved toward the grip when our guns were resized to the M16A2's proportion
-- (2026-10-26): each value lowered by (1 - size change) x the port's old distance ahead of the grip x 1.5 tiles a unit.
SpentCasingPhysics.RegisterWeaponParams({
    ["GunsOfTien.M249"] = {
        forwardOffset = 0.288,
        sideOffset    = 0.08,
        heightOffset  = 0.44,
        shellForce    = 0.30,
        sideSpread    = 30,
        heightSpread  = { 0, 10 },
        ejectAngle    = 80,
        verticalForce = -0.05,
        spinForce     = { 46, 64 },
    },
    -- The Uzis throw their cases out to the right as GoM's MP5K does: all three are held like a pistol (the Uzi since
    -- 2026-10-30, so it took the Mini's numbers).
    ["GunsOfTien.UZI"] = {
        forwardOffset = 0.543,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- the unused two-handed Uzi (UZI_2H): GoM's MP5's, as the Uzi had when it was rifle-held
    ["GunsOfTien.UZI_2H"] = {
        forwardOffset = 0.353,
        sideOffset    = 0.08,
        heightOffset  = 0.48,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    ["GunsOfTien.MINIUZI"] = {
        forwardOffset = 0.543,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The RPD throws its cases down through the port in the bottom of its receiver (Small Arms Review): Post-93's P90
    -- values (a short fall from under the gun), from where an AK's cases leave.
    ["GunsOfTien.RPD"] = {
        forwardOffset = 0.40,
        sideOffset    = 0.0,
        heightOffset  = 0.45,
        shellForce    = 0.15,
        sideSpread    = 10,
        heightSpread  = { 0, 10 },
        ejectAngle    = 0,
        verticalForce = -0.05,
        spinForce     = { 24, 34 },
    },
    -- The SVU throws its cases out of the SVD's port on the right with the SVD's force and spread, but from where
    -- GoM's FAMAS starts them (a bullpup: the port behind the grip, beside the shooter's face).
    ["GunsOfTien.SVU"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.08,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 90,
        heightSpread  = { 80, 90 },
        ejectAngle    = 65,
        spinForce     = { 86, 122 }
    },
    -- The RPKs eject as GoM's AKs (the same receiver and port, the grip where it is on the AKs).
    ["GunsOfTien.RPK"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 75,
        ejectAngle    = 45,
        spinForce     = { 164, 164 },
    },
    ["GunsOfTien.RPK74"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 75,
        ejectAngle    = 45,
        spinForce     = { 164, 164 },
    },
    -- The AUG A1 throws its cases out of the right side behind the grip, as GoM's FAMAS (a bullpup as well; the
    -- AUG's port is a little further back, but both sit at about the shooter's cheek, so GoM's numbers are kept).
    ["GunsOfTien.AUG"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.08,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 64, 128 },
    },
    ["GunsOfTien.MICROUZI"] = {
        forwardOffset = 0.543,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The SR-25 throws its cases out of its AR port as GoM's AR15 (the same receiver, grown), as hard as its PSG-1's
    -- 7.62x51 (shellForce 1).
    ["GunsOfTien.SR25"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 1.0,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 74, 86 },
    },
    -- The Steyr TMP throws its cases out to the right from the port over the trigger, held like a pistol as the Micro
    -- Uzi (its numbers: the port sits about as far ahead of the grip).
    ["GunsOfTien.TMP"] = {
        forwardOffset = 0.543,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The P90 throws its cases straight down through the port under the grip, as Post-93's P90 TR (its numbers): a
    -- short fall from under the gun with a slight forward drift.
    ["GunsOfTien.P90"] = {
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
    -- The Glock 21 throws its .45 cases as GoM's USP does (GoM's HotBrass/CustomParams.lua), its port a little nearer
    -- the grip at our size: Post-93's Five-seveN's forward offset for GoM's 0.40.
    ["GunsOfTien.GLOCK21"] = {
        forwardOffset = 0.383,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.60,
        sideSpread    = 45,
        heightSpread  = 90,
        spinForce     = { 14, 20 },
    },
    -- The Walther PPK (.22 LR): the Glock 21's throw from a port further ahead of the hand (its centre 79 mm ahead of
    -- the grip's web against the Glock 21's 70), the HK416 .22's lighter force for the light .22 case.
    ["GunsOfTien.PPK"] = {
        forwardOffset = 0.43,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.45,
        sideSpread    = 45,
        heightSpread  = 90,
        spinForce     = { 16, 24 },
    },
    -- The PPSh-41 throws its cases up out of the port in the top of its receiver: GoM's Thompson's throw (straight
    -- up, ejectAngle 90) from the gun's middle line.
    ["GunsOfTien.PPSH41"] = {
        forwardOffset = 0.34,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.75,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 90,
        spinForce     = { 24, 34 },
    },
    -- The Skorpion vz. 82 throws its cases straight up out of the port in the top of its receiver (the PPSh-41's
    -- throw, lighter) on the gun's middle line, held like a pistol as the Micro Uzi (its place ahead of the shooter).
    ["GunsOfTien.SKORPION"] = {
        forwardOffset = 0.543,
        sideOffset    = 0.0,
        heightOffset  = 0.53,
        shellForce    = 0.55,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 90,
        spinForce     = { 20, 30 },
    },
    -- The Kiparis (2026-12-02): out of the right side ahead of the grip, the Skorpion's light 9x18 throw sideways
    ["GunsOfTien.KIPARIS"] = {
        forwardOffset = 0.50,
        sideOffset    = 0.06,
        heightOffset  = 0.52,
        shellForce    = 0.55,
        sideSpread    = 50,
        heightSpread  = 30,
        ejectAngle    = 60,
        spinForce     = { 20, 30 },
    },
    -- The PM-63 RAK (2026-12-08): the Kiparis's throw (the same round, a port on the right ahead of the rear sight)
    ["GunsOfTien.PM63"] = {
        forwardOffset = 0.50,
        sideOffset    = 0.06,
        heightOffset  = 0.52,
        shellForce    = 0.55,
        sideSpread    = 50,
        heightSpread  = 30,
        ejectAngle    = 60,
        spinForce     = { 20, 30 },
    },
    -- The Sa vz. 26 / vz. 24 (2026-12-08): our Uzi's throw (pistol-held, the port on the upper right)
    ["GunsOfTien.SA26"] = {
        forwardOffset = 0.543,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    ["GunsOfTien.SA24"] = {
        forwardOffset = 0.543,
        sideOffset    = 0.06,
        heightOffset  = 0.53,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = { 80, 100 },
        ejectAngle    = 80,
        spinForce     = { 24, 34 },
    },
    -- The APS Stechkin (2026-12-08): the Makarov's throw
    ["GunsOfTien.APS"] = {
        forwardOffset = 0.40,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.55,
        sideSpread    = 45,
        heightSpread  = 90,
        spinForce     = { 14, 20 },
    },
    -- The AC-556 (2026-12-02): GoM's Mini-14's throw (the same port, the bolt's right side)
    ["GunsOfTien.AC556"] = {
        forwardOffset = 0.37,
        sideOffset    = 0.10,
        heightOffset  = 0.47,
        shellForce    = 0.65,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 56, 70 },
    },
    -- The Colt 635 (2026-12-02): GoM's XM177's throw (the AR port), 9mm cases a little lighter than 5.56 ones
    ["GunsOfTien.COLT635"] = {
        forwardOffset = 0.30,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.75,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 48, 96 },
    },
    -- The M3 (2026-12-02): out to the right from the port under its hinged cover, ahead of the grip and under the
    -- bore; GoM's Thompson's position (a .45 SMG of the same war), thrown sideways instead of up
    ["GunsOfTien.M3"] = {
        forwardOffset = 0.34,
        sideOffset    = 0.08,
        heightOffset  = 0.46,
        shellForce    = 0.65,
        sideSpread    = 50,
        heightSpread  = 30,
        ejectAngle    = 60,
        spinForce     = { 24, 34 },
    },
    -- The PKM (2026-12-02): out of the left side of the receiver (its port is on the left: the belt feeds from the
    -- right), GoM's M60's throw mirrored
    ["GunsOfTien.PKM"] = {
        forwardOffset = 0.28,
        sideOffset    = -0.08,
        heightOffset  = 0.49,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 75,
        spinForce     = { 46, 64 },
    },
    -- The Galil ARM and SAR (2026-12-02): GoM's FNC's throw (a 5.56 rifle ejecting from its right side ahead of the
    -- grip); the SAR's port sits where the ARM's does (the same receiver)
    ["GunsOfTien.GALIL_ARM"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 64, 128 },
    },
    ["GunsOfTien.GALIL_SAR"] = {
        forwardOffset = 0.35,
        sideOffset    = 0.10,
        heightOffset  = 0.45,
        shellForce    = 0.90,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 64, 128 },
    },
    -- The Makarov PM (2026-12-02): a compact blowback pistol, the TT-33's throw a little shorter and lighter.
    ["GunsOfTien.MAKAROV"] = {
        forwardOffset = 0.40,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.55,
        sideSpread    = 45,
        heightSpread  = 90,
        spinForce     = { 14, 20 },
    },
    -- The SP101s (2026-12-22): GoM's revolvers' cases, all of them the same.
    ["GunsOfTien.SP101_2"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.0,
        heightOffset  = 0.30,
        shellForce    = 0.10,
        sideSpread    = 50,
        heightSpread  = { 30, 50 },
        spinForce     = { 3, 6 },
    },
    ["GunsOfTien.SP101_3"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.0,
        heightOffset  = 0.30,
        shellForce    = 0.10,
        sideSpread    = 50,
        heightSpread  = { 30, 50 },
        spinForce     = { 3, 6 },
    },
    ["GunsOfTien.SP101_22"] = {
        forwardOffset = 0.10,
        sideOffset    = 0.0,
        heightOffset  = 0.30,
        shellForce    = 0.10,
        sideSpread    = 50,
        heightSpread  = { 30, 50 },
        spinForce     = { 3, 6 },
    },
    -- The 10/22s (2026-12-22): GoM's Mini-14's throw, the PPK's lighter force for the light .22 case, from a bolt
    -- 0.083 (game units) nearer the hand.
    ["GunsOfTien.R1022"] = {
        forwardOffset = 0.29,
        sideOffset    = 0.10,
        heightOffset  = 0.47,
        shellForce    = 0.45,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 56, 70 },
    },
    ["GunsOfTien.R1022INTL"] = {
        forwardOffset = 0.29,
        sideOffset    = 0.10,
        heightOffset  = 0.47,
        shellForce    = 0.45,
        sideSpread    = 60,
        heightSpread  = 30,
        ejectAngle    = 55,
        spinForce     = { 56, 70 },
    },
    -- The Tokarev TT-33: the Glock 21's throw from a port further ahead of the hand (its centre 83 mm ahead of the
    -- grip's web against the Glock 21's 70).
    ["GunsOfTien.TT33"] = {
        forwardOffset = 0.45,
        sideOffset    = 0.0,
        heightOffset  = 0.50,
        shellForce    = 0.60,
        sideSpread    = 45,
        heightSpread  = 90,
        spinForce     = { 14, 20 },
    },
})
