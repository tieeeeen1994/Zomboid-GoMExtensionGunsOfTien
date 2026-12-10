# GoM Extension: Guns of Tien — design (approved 2026-10-14, building)

Mod id `GoMExtensionGunsOfTien`, item module `GunsOfTien`, ammo type namespace `gunsoftien:`.
`require=SWMG,GunsOfMarz`, `loadModAfter=HBVCEFb42,SWMG,GunsOfMarz,ammomaker` (Ammo Maker optional since
2026-10-24, as in Guns of Marz). With it every new round can be
assembled with Ammo Maker (own Ammo Maker types, see CLAUDE.md). Build 42 folder `42/`.
Setting: Kentucky, July 1993. Only loads that existed and could plausibly be found there then.

## 1. New rounds

Each round gets a Gunworks AmmoType, a round item, a box, a carton and a crate (like GoM's 5.56 variants), own
open / pack recipes, a stat profile, a GoM tooltip, Hot Brass casing + pressure entries, loot, and its own icons.

| Round | Family (fits) | Damage | Crit | Other | Sound | Wear | 1993 basis |
|---|---|---|---|---|---|---|---|
| 7.62x39mm US Subsonic | 7.62x39 (AK-47, SKS) | ×0.5 | ×0.8 dmg | rack after every shot **unless a PBS-1 is fitted** (option) | ×0.5 | ×2 condition (less wear) | Soviet "US" round made for the AKM + PBS-1; 200 gr at ~300 m/s |
| 7.62x39mm Soft Point | 7.62x39 | ×1.2 | ×1.15 dmg, ×1.05 chance | | | ×0.9 | Winchester / S&B hunting loads sold in the US |
| 7.62x39mm Steel Core | 7.62x39 | ×0.9 | ×0.95 dmg, ×0.9 chance | pierces, hits up to 3 | | ×0.85 | Cheap Norinco steel-core surplus, legal until 1994 |
| 9x19mm 147gr Subsonic | 9x19 (pistols, MP5s, TEC-9) | ×0.85 | | | ×0.7 (no supersonic crack) | | FBI adopted the 147 gr load in 1988; police stock |
| 9x19mm Hollow Point | 9x19 | ×1.2 | ×1.15 dmg, ×1.05 chance | | | ×0.9 | Standard police / defence load |
| .45 ACP Hollow Point | .45 ACP (M1911, USP, Thompson, MAC-10, Camp Carbine, Colt SA) | ×1.2 | ×1.15 dmg, ×1.05 chance | | | ×0.9 | Hydra-Shok, Silvertip... |
| .45 ACP +P | .45 ACP | ×1.15 | ×1.1 dmg | | ×1.1 | ×0.7 | Hotter defence loads |
| 9x39mm SP-6 | 9x39 (AS VAL) | ×0.9 | ×0.95 dmg | pierces, hits up to 3 | | | The AS VAL's AP round (Soviet / Russian issue) |
| 9x19mm +P+ | 9x19 | ×1.2 | ×1.1 dmg | | ×1.1 | ×0.6 | Hot 115 gr police load (Illinois State Police, Border Patrol) |
| .30-06 / .308 Soft Point | .30-06, 7.62x51 | ×1.2 | ×1.15 dmg, ×1.1 chance | **no piercing, one target** | | | Deer hunting loads, the commonest rifle ammo in rural Kentucky |
| 12 ga Birdshot | 12 ga (every shotgun) | ×0.3 per pellet | ×0.4 chance, ×0.5 dmg | 9 pellets as buckshot (the engine's cap), spread ×2, half the range | | | The most common shell in any house |

GoM's plain rounds renamed to what they really are (translation override only): `SWMG.9x39_Bullet` → **9x39mm SP-5**,
`SWMG.545x39_Bullet` → **5.45x39mm 7N6**, which also gets a profile (GoM defines none): steel core, pierces, hits up
to 3, ×1.1 crit chance (tumbles). Its boxes are renamed to match.

**Realistic piercing** (sandbox option, see 4): plain .30-06 and 7.62x51 / .308 rounds pierce, hitting up to 2
targets in a line (GoM sets PiercingBullets on the bolt rifles, BAR, M60 and PSG-1 but gives every rifle MaxHitCount 1,
so nothing actually pierces), so soft points (no piercing, more damage) are always a trade-off. Done as a StatsFactory
layer keyed by the gun's current round, because Gunworks never applies an ammo profile to a gun's own script round. GoM's plain .30-30 keeps its name but is what real .30-30 almost
always is, a flat-nosed soft point (pointed bullets are unsafe in a tube magazine): it stops piercing (the W1894 script
pierces). No separate .30-30 soft point. 7.62x39 keeps GoM's plain round; its
trade-off is soft point against steel core.
Multipliers follow GoM's own 5.56 set (its subsonic is ×0.4 / ×0.5, HP ×1.2, AP ×0.85 + pierce 5).

Decided against (2026-10-14): PBS-1 wipe wear, extra wear when suppressed, MP5SD subsonic rule, hollow points jamming
M1911s. Left as GoM has it: .223 as a weaker "civilian" 5.56.

## 2. Loot (realistic rarity, sandbox multiplier)

**Superseded 2026-10-17: no loot.** Guns of Marz never spawns its own special loads (its 5.56 Hollow Point / Armor
Piercing / Subsonic / Overpressured), only each calibre's standard box, so these rounds are not loot either (user):
they come from Ammo Maker. The plan below was built and then removed.

- Police stations and police zombies: 9mm and .45 hollow points, 9mm subsonic (common), .45 +P (uncommon).
- Gun stores / hunting: 7.62x39 soft point and steel core (common, like GoM's 7.62x39 box), 9mm / .45 hollow point.
- Military / Russian spawners: 7.62x39 US subsonic (rare), 9x39 SP-6 (very rare, alongside the AS VAL's boxes).
- Added next to vanilla and GoM boxes (`Distribution.Insert`, GoM spawner bonus groups), never replacing them.
- Sandbox `GunsOfTien.AmmoLootMultiplier` (0-100, default 1). (Removed 2026-10-17: GoM's `MarzGuns.LootMultiplier` is used.)

## 3. Realistic gun sounds, M16 = reference (always on, no sandbox option)

Every GoM gun's `SoundRadius` and `SoundVolume` set to M16 × f (M16A1-A3 stay 175 / 50), applied to the item scripts
at world load so ammo and suppressor multipliers stack on top as before. Launchers (M79, M203) are left alone
(their loudness is the explosion). `SoundGain` (what players hear) is left alone.

How f is worked out (a model, the inputs are real; `scripts/sound_model.py`):
- **Blast**: propellant burnt per shot, 10·log10(grains / 25) dB (5.56 ≈ 25 gr, .308 ≈ 45, 9mm ≈ 6, 12 ga ≈ 27).
- **Barrel**: +3 dB per halving of the barrel against the calibre's usual barrel (short barrels are louder).
- **Crack**: a subsonic round (.45, .38, 9x39) has no supersonic crack: −5 dB.
- **Integral suppressor** (AS VAL, MP5SD): −17 dB, the same ×0.3 GoM gives a fitted suppressor. The MP5SD's barrel is
  ported to slow standard rounds below the speed of sound, so it has no crack either (−5 dB more; 2026-10-22, so it
  beats a plain MP5 with the Mk9, which keeps the crack).
- dB to game: f = 2^(ΔdB / 10) (perceived loudness doubles every 10 dB), which keeps GoM's scale (pistols ~100,
  rifles ~175-220).

| Gun | GoM radius / volume | Corrected | | Gun | GoM | Corrected |
|---|---|---|---|---|---|---|
| M16A1/A2/A3, M203 | 175 / 50 | 175 / 50 | | M92FS | 100 / 30 | 111 / 32 |
| AR-15 | 150 / 35 | 173 / 49 | | M93R | 100 / 30 | 104 / 30 |
| FNC | 170 / 40 | 182 / 52 | | Hi-Power | 120 / 40 | 112 / 32 |
| CAR-15 | 145 / 32 | 207 / 59 | | P226 | 120 / 40 | 115 / 33 |
| XM177 | 145 / 32 | 215 / 62 | | VP70M | 100 / 30 | 113 / 32 |
| M4A1 | 145 / 32 | 193 / 55 | | M1911 | 120 / 50 | 81 / 23 |
| G36C | 145 / 30 | 222 / 64 | | USP | 120 / 50 | 84 / 24 |
| G36 | 145 / 30 | 178 / 51 | | Desert Eagle | 180 / 100 | 185 / 53 |
| FAMAS | 170 / 40 | 177 / 51 | | SW 629 (.44) | 120 / 75 | 168 / 48 |
| AK-74 | 200 / 40 | 166 / 47 | | Python (.357) | 120 / 75 | 144 / 41 |
| AKS-74U | 200 / 40 | 205 / 59 | | Rhino (.357) | 100 / 65 | 162 / 46 |
| AK-47 | 200 / 40 | 175 / 50 | | MP-412 (.38) | 60 / 25 | 76 / 22 |
| AS VAL | 50 / 25 | **22 / 6** (user; model 33 / 9) | | Detective .38 | 60 / 25 | 94 / 27 |
| SKS | 170 / 30 | 165 / 47 | | Colt SA (.45) | 100 / 65 | 78 / 22 |
| Mini-14 | 170 / 40 | 177 / 51 | | Camp Carbine (.45) | 120 / 50 | 56 / 16 |
| M14 | 200 / 30 | 210 / 60 | | Thompson | 150 / 35 | 64 / 18 |
| M1 Garand | 220 / 50 | 216 / 62 | | MAC-10 | 100 / 30 | 77 / 22 |
| FAL | 190 / 45 | 213 / 61 | | MP5, MP5A2 | 150 / 35 | 93 / 27 |
| G3 | 190 / 40 | 224 / 64 | | MP5K | 100 / 30 | 114 / 33 |
| SVD | 170 / 30 | 224 / 64 | | MP5SD | 50 / 15 | **25 / 6** (user; model 23 / 7) |
| PSG-1 | 170 / 30 | 201 / 57 | | TEC-9 | 100 / 30 | 110 / 32 |
| M60 | 230 / 45 | 210 / 60 | | 12 ga pumps / semis | 200 / 200 | 175-185 / 50-53 |
| BAR | 230 / 45 | 216 / 62 | | 12 ga doubles | 200 / 200 | 162-166 / 46-47 |
| Mosin | 220 / 250 | 213 / 61 | | Masterkey (7" 12 ga) | 200 / 200 | 245 / 70 |
| M24 | 220 / 250 | 205 / 59 | | W1887 | 175 / 250 | 179 / 51 |
| M1903 | 220 / 250 | 216 / 62 | | W1894 (.30-30) | 150 / 180 | 185 / 53 |
| Remington 700 | 220 / 250 | 202 / 58 | | M1895 (.45-70) | 175 / 230 | 209 / 60 |
| Model 70 (.223) | 220 / 250 | 168 / 48 | | W1873 / carbine (.357) | 150 / 180 | 95-100 / 27-29 |

Biggest changes: bolt and lever rifles and shotguns lose GoM's very high volume (180-250 → about 50-60); short
carbines become louder than the M16; .45 guns become quiet (subsonic); the AS VAL and MP5SD become the quietest guns.

## 4. Sandbox options (page GunsOfTien)

- `AmmoLootMultiplier` (double, 1). (Removed 2026-10-17.)
- `RealisticPiercing` (bool, true): FMJ rifle rounds pierce, .30-30 does not (section 1).
- `SubsonicRackRule` (enum: 1 always rack / 2 rack unless a PBS-1 is fitted (default) / 3 never): 7.62x39 US.
  A gas-operated AK short-strokes on the low-powder US round; the PBS-1's back pressure pushes enough gas into the
  gas port to cycle it (the round and the suppressor were designed as a pair). Approved by the user.

## 4b. Sawn-off stocks (2026-10-19)

GoM's break-action shotguns (Double Barrel, Stevens 555, TOZ-34; the ones whose barrels GoM saws off) can also have
their walnut buttstock sawn off behind the pistol grip: craft "Saw Off Shotgun Stock" (Weaponry, in hand, any saw,
the gun kept). Permanent. A shell holder (it sits on the stock) comes off into the inventory.
- Offcuts (user, 2026-10-19): what is sawn away is kept, weighing what the gun loses. The stock gives
  "<gun> Stock Offcut" (0.5, scrap wood: fuel and charcoal like Unusable Wood); GoM's Saw Off Shotgun Barrels gives
  "<gun> Barrel Offcuts" ("Double Barrel Offcuts"; 2.0, GoM's barrels 3.0 -> 1.0; scrap steel tagged large for
  smelting, 4 crucible uses = one Steel Bar). One item per gun: the models are the pieces cut off GoM's own meshes,
  with that gun's texture.
- Handling (flat since 2026-11-24, as GoM's attachments): Aiming Time -10 (quicker to bring up, like the sawn-off
  barrels; both: 40 to 20); Hit Chance -8, Recoil Delay set to 30 (GoM's script value, since 3.32.0; it was +9 on Gunworks' RealSingle 1) (no shoulder to steady it or take the kick, so it also
  settles slower after a shot); 0.5 lighter.
- Carry: with the sawn-off barrels too (or no barrel) the gun fits vanilla's belt and shoulder holsters; a sawn-off
  stock with full barrels stays on the back. Held two-handed as before.
- Shown: the stockless body (GoM's mesh cut behind the grip) while the sawn-off stock is fitted; its muzzle point at
  the sawn-off barrels' end when they are fitted.
- Sawn-off barrels: the Stevens 555's and TOZ-34's get the Double Barrel's (GoM gives stats only to those): Aiming
  Time 30, Hit Chance 70, pellet spread 2.0, range 15, from 40 / 65 / 0.6 / 20 on all three guns.
- No sandbox option, like the lasers (user).

## 4c. AWC Mk9 SMG suppressor (2026-10-22)

GoM's 9mm suppressors (M&P, Shh9) need its Pistol mount and fit its pistols only. A 9mm SMG can of the time, on its
own "9x19mm SMG Family Muzzle Mounting Device" (GoM's rule: every can needs its mount first), for the 9mm SMGs whose
real barrels take one (user: "only if supported", "no pistol"):
- GoM's MP5 and MP5A2 (H&K's three-lug barrel) and Post-93's UMP9 (threaded). Not the MP5K (flush end cap), the
  MP5SD (integral can) or the TEC-9 (user's choice, though its threaded barrel would take one).
- The can: AWC's Mk9 (user), AWC's SMG can for the Uzi, MAC and MP5, made in the 1980s, 12" x 2", fitted to the MP5's
  lugs with Tim Bixler's adapter (1988), which is the mount device. Big; the user kept it over the shorter options.
- (Since 2026-11-23: no aiming penalty (GoM's 9mm cans' stats), every 9mm can on every 9mm gun; CLAUDE.md "9mm cans
  unified".) GoM's 9mm cans' stats (sound and volume ×0.3, damage ×0.9, no muzzle flash) plus Aiming Time ×1.1 (a 24 oz can
  out at the muzzle), weights 1.2 / 0.5 as GoM's.
- The MP5SD stays the better quiet gun (user): 25 / 6 (no crack, see section 3; set by the user over the model's
  23 / 7, so that the 147gr gives 17 / 4) against the suppressed MP5's 28 / 8,
  lighter and quicker to aim; the suppressed MP5 hits harder and reaches further. The 147gr subsonic round (sound
  ×0.7, damage ×0.85) works in both (user, 2026-10-24), so the order stays with it: SD 17 / 4, MP5 + Mk9 18-19 / 5.
- Loot as GoM's parts: one more choice in its suppressor and muzzle device spawners, and the mount among GoM's mounts
  that replace vanilla's Improved Choke Tube. Found guns never come with one.

## 4d. M249 Light Machine Gun (2026-10-22, designed, building)

The main mod's first gun (adopted 1982, issued from the mid-1980s, so it belongs in July 1993; Fort Campbell and Fort
Knox are in Kentucky). The **PIP** version (user: "M249E2", the informal name of a PIP gun): M240-style polymer
stock with buffer, heat shield over the barrel, folding carrying handle, PIP handguard. The January 1994 field
manual still lists guns without the kit, so both looks were in service; the PIP's public-domain USAF side photo
(white background, left side, muzzle right) is the modelling reference. No civilian had one in 1993 (no semi-auto
until FN's M249S in 2015): military loot only.

| | `GunsOfTien.M249` "M249 Light Machine Gun" |
|---|---|
| Real | 5.56x45 (M855), 465 mm barrel, 1038 mm, 7.4 kg empty (PIP), gas operated, open bolt, full auto only |
| Feed | Its own 200-round box, `GunsOfTien.556x45Box200_M249` "M249 200Rds 5.56x45mm Box" (olive drab plastic, clipped under the receiver, the belt rising into the feed tray on the left; stencil "200 CARTRIDGES / 5.56 MM / 4 M855 - 1 M856 / M27 / FOR MG M249"), **plus every GoM STANAG** (20 to 100 rounds, both sides of the jungle-taped pair included; read from GoM's "STANAG" profile since GoM's November 2026 update) in the M249's own magazine profile (user, 2026-10-22). A STANAG sits in the left-side well, tilted about 45 degrees down. |
| Belt | Nine visible belt rounds from the box to the feed tray, shortening one a shot under nine rounds (GoM's M60 way), shown only while the box is fitted |
| STANAG feed | Jam chance x2 while a STANAG is fitted (user, 2026-10-22: the manual's "will increase the chance of stoppages") |
| Family | `5.56x45mm` (the box joins it): GoM's 5.56 and its AP / HP / [+P] / Subsonic, .223, `Base.556Bullets` |
| Fire | Auto only, two Auto rates as two fire modes, **750 and 1000 rpm** (user, 2026-10-22: the original gun's gas regulator, normal / adverse, as GoM's BAR has two), spread 0.2 / 3.5 (M60 0.35 / 5.0) |
| Stats | damage 1.0-1.8 (GoM's M16A2: same round), HitChance 35 (M60 20, M16A2 50), Aimingtime 60, crit 25, range 55, jam 0.9, condition 1 in 210, ConditionMax 10 (M60) |
| Bipod | Integrated (`M249_Integrated_Bipod_Folded / _Deployed`), GoM's M60 bipod stats |
| Weight | 5.3 (GoM's M60 ratio, 0.71 of real), box 0.8 |
| Sound | 180 / 51 (realistic model, 18.3" barrel), M16 events |
| Reload | Custom clips (user, 2026-10-22): unload = open the feed cover, lift the belt, unhook the box; load = hang the box, lay the belt in the tray, close the cover; rack = the right-side cocking handle. STANAGs use the same clips. Gunworks `attachments` style, the box and magazine leaving with the hand. |
| Casings | Down and to the right (Hot Brass). No links (user, 2026-10-22). |
| Repair | RepairPack, Aiming 6 (GoM's LMGs) |

No muzzle devices or bayonet: a 1993 M249 had none. GoM's optional Picatinny rails (user, 2026-10-30; it sells them
for its M16A1, MP5K, FAL and lever actions too), its own 125 mm models: on the feed cover (the railed cover of US issue
from the late 1990s), its base 2 mm over the cover so the cover's raised strip stays inside it, and under and on both
sides of the handguard (Cadex's C9/M249 tri-rail): GoM's red dots and its LR4X / TA28 / Elcan (the TR06X, LR10X,
LRX-12X and PSO-1 reach the carrying handle), foregrips (no rail bipod), lights, lasers; on found guns at GoM's M16A2
chances (shared/GunsOfTien/Rails.lua, M249.lua; points in build_m249.py). Chambered round kept (no
`HaveChamber = false`, as GoM's M60): a box changed mid-belt fires on, a gun run dry is cocked again.
Loot (user, 2026-10-22: where GoM's M60 spawns): one alternative each in GoM's `Zombie_Army_Rifle_Spawner` (army
zombies' backs) and `World_Army_Heavy_Spawner` (army storage, heavy truck beds), packed as the M60's (gun, up to 2
boxes, up to 4 5.56 ammo boxes), and loose 200-round boxes in army ammunition storage as GoM's M60 box. Found guns
carry the box at GoM's M60 chance (50 %).

## 4e. Belt links (2026-10-22, designed, building)

The belt-fed guns' boxes are belts: each round held by a disintegrating link. User's choices (2026-10-22): links are
a supply of their own, consumed when a belt box is filled and given back when it is emptied, none lost, found and
crafted, for the M249 and GoM's M60 alike; a fired round's link is thrown out of the gun as real guns do and is
picked up off the ground (first decided "straight into the inventory", changed the same day to "follow the
realistic rules, treat links like hot brass").
- Items: `GunsOfTien.M27_Link` "M27 5.56mm Belt Link" (the M249's) and `GunsOfTien.M13_Link` "M13 7.62mm Belt Link"
  (GoM's M60), weight 0.0014 and 0.003 (real 2.0 g and 4.35 g on GoM's ammo scale, 2026-11-11; first 0.002 each), and a box of each holding one belt ("Box of M27 Belt Links", 200; "Box of M13 Belt
  Links", 100) with Open / Pack recipes.
- Filling a belt box (the M249's 200-round box, GoM's M60 100-round box) with Gunworks' Load Rounds takes one link
  from the main inventory with each round, any round of the family (belts mix loads freely, as the real 4 ball : 1
  tracer). Without links the action does not start (a "Needs M27 belt links" halo); running out stops it. STANAG
  magazines never need links. Unloading rounds from a belt box gives each round's link back, and racking a
  chambered round out (belt box fitted) takes its link with the round, wherever the round goes (2026-10-22; into the
  inventory or thrown by Hot Brass, 2026-10-31).
- Firing from a fitted belt box: each fired round's empty link comes out with its casing and goes wherever the
  casing goes (user, 2026-10-31: "copy the behaviour of the casings", under Hot Brass, Ammo Maker and their sandbox
  options): it is placed alongside each casing those mods place, not by rules of our own. With Hot Brass it flies
  out of the gun's right side (its own launch values) with its own landing sound per surface (synthesised: a short
  dry steel tick on hard floors, a muffled tap on dirt and grass, a plip in water) and stays as an item only with
  Hot Brass's Persistent Casings; a seated shooter's goes into the seat. With Ammo Maker it is that shot's extra
  item beside the casing: the same brass catcher and roll, the same floor spot or throw, removed after Ammo Maker's
  Dropped Casings Lifetime like the casings. With neither, vanilla makes no casings and the link is gone. A box
  fitted to a found gun counts as linked.
- Getting links: boxes of links in army ammunition storage (beside the 200-round boxes) and in the M249 / M60 kits;
  crafted at any surface from a small sheet of metal with sheet metal snips, a hammer and a metalworking punch
  (Metalworking 2, 50 links a sheet; vanilla's metalworking conventions); recovered by firing or unloading.

## 4f. Uzi, Mini Uzi and Micro Uzi (2026-10-23, designed, building)

IMI's open-bolt 9x19mm family, all of it 1993 material: the Uzi (1954; Action Arms imported the semi-automatic Uzi
carbine to the US 1980-1989, and US police units carried the submachine gun), the Mini Uzi (1980) and the Micro Uzi
(1986). Main mod, module `GunsOfTien`. The user's photos (2026-10-23): two angled views of an Uzi with its stock
folded, an angled Mini Uzi (compensator cuts), a side-on Mini Uzi (left side, stock deployed), a side-on Micro Uzi
(left side, stock folded forward, its butt plate a front grip) and a side-on IMI Uzi **Pistol** (right side; the
1984 semi-automatic, no stock), which the user chose to use for the Micro Uzi's receiver only. The full Uzi is
traced from the Commons photo "Uzi of the israeli armed forces" (Uziel Galishto, CC BY-SA 3.0; left side, side-on,
stock folded, Action Arms markings). No photo is kept in the repo (references/uzi).

| | `GunsOfTien.UZI` "Uzi Submachine Gun" | `GunsOfTien.MINIUZI` "Mini Uzi Submachine Gun" | `GunsOfTien.MICROUZI` "Micro Uzi Submachine Gun" |
|---|---|---|---|
| Real | 260 mm barrel, 3.5 kg, 470 / 640 mm, 600 rpm | 197 mm, about 2.7 kg, 360 / 600 mm, 950 rpm | 117 mm, about 1.95 kg, 282 / 486 mm, 1200 rpm |
| Held | as a rifle: two hands, back slot (GoM's MP5) | **like a pistol, fits a holster** (user, 2026-10-23: GoM's MP5K / MAC-10 way), modelled upside down | the same, and **fits an ankle holster too** (user, 2026-10-23: `HolsterSmall` as GoM's Detective .38; vanilla's belt and shoulder holsters take it as well) |
| Stock | twin-strut metal stock folding down under the receiver; GoM's MP5 stock stats (HitChance ×1.15, AimingTime ×0.75) | single-strut stock folding forward along the right side; GoM's MAC-10 stock stats (×1.1, ×0.9) | the same, shorter |
| Damage | 1.0-1.6 (GoM's MP5) | 0.9-1.4 | 0.6-1.0 (GoM's MP5K, the same barrel) |
| HitChance / Aimingtime / RecoilDelay / range / crit | 50 / 40 / 15 / 30 / 20 | 48 / 30 / 13 / 27 / 20 | 45 / 25 / 12 / 25 / 25 |
| Spread (sustained / max) | 0.08 / 1.3 (slow, heavy) | 0.18 / 2.2 | 0.25 / 2.8 (MAC-10 0.2 / 2.0 at 1000) |
| Weight (GoM's SMG ratio ~0.78) | 2.7 | 2.1 | 1.5 |
| Sound (sound_model.py) | 89 / 25 | 97 / 28 | 113 / 32 |

All three: Auto / Single, one magazine profile "Uzi" for all, every magazine fits every gun (IMI's steel double-stack
magazines): **20, 25 and 32 rounds, plus 40 and 50** (user, 2026-10-23), "Uzi 32Rds 9x19mm Magazine", the 40 / 50
"... Extended Magazine" (GoM's MAC-10 40); weights 0.08 / 0.12 / 0.15 / 0.2 / 0.22. The magazine goes up the pistol
grip. The **AWC Mk9** fits all three (user, 2026-10-23) on the main mod's 9x19mm SMG mount device (the real Mk9 took
the Uzi barrel nut's place; the mount device stands in for that adapter), at a `canon` point on the barrel nut's
front face. No other muzzle devices or bayonet (none on a 1993 Uzi). GoM's optional Picatinny rails on the Uzi and
Mini Uzi (user, 2026-10-30), our short models (scripts/build_rails.py, places in build_uzi.py `RAILS`): a clamp-on rail
over the top cover (Vector Arms / BWE; the Uzi's 100 mm behind the cocking knob's travel, the Mini's 45 mm between the
front sight and the knob), under the handguard (barrelxchange / GG&G) and on its left (GG&G's light mount); no right
rail (none made), none on the Micro (as GoM's MAC-10). GoM's red dots only on the Uzi (its magnified scopes overhang),
only the Reflex S2 on the Mini (the other red dots reach its knob or front sight: mesh overlap check), foregrips,
lights; on found guns at GoM's MP5 chances (shared/GunsOfTien/Rails.lua, Uzi.lua). Ejection to the
right (Hot Brass: GoM's MP5 for the Uzi, its MP5K for the Mini / Micro). Repair: RepairPack, Aiming 3 (GoM's SMGs).
Family `9x19mm` (GoM's 9mm, the main mod's 147gr / Hollow Point / [+P+]). Models built in Blender by script at 0.72
(GoM's SMGs), the Uzi's top cocking knob does not reciprocate (bolt_fired = bolt_lock), the Uzi's grip safety and
the Mini's compensator cuts in the model.

Reload: the Mini / Micro as the MP7 (vanilla's handgun load, its reverse baked forward as the unload, handgun rack;
the main mod's own AnimSets and clip, since Post-93 is optional); the Uzi on GoM's MP5 clips first (its magazine well
is the grip, about 10 cm behind the MP5's; custom clips later if it shows).
Loot (GoM's routes), one alternative per spawner whose gun slot picks one Uzi at random (GoM's MP5 family, Post-93's
MP7s), so GoM's own guns keep most of their share: GoM's `World_Short_SMG_Spawner` (gun stores, pawn shops,
survivalist glove boxes, bandit bags; beside its MP5K, TEC-9, MAC-10) any of the three + up to 6 magazines of 20 / 25
/ 32 + up to 6 9x19mm boxes; `Zombie_Police_SMG_Spawner` (SWAT zombies, police bags, prison riot storage, SWAT
vehicles) the Uzi alone + up to 4 and 4 as GoM's MP5 kit (that spawner also hangs its gun on SWAT zombies' backs,
no place for a holstered Mini Uzi; first proposed with the Mini too); `Zombie_Crime_Rifle_Spawner` (user,
2026-10-23: the drug-trade gun of the 1980s; criminal and bounty hunter zombies' backs, bandit bags, pawn shops'
special guns, plank stashes) the Uzi alone + up to 4 32-round magazines and 4 boxes as GoM's FNC / XM177 kit there,
which leaves the Uzi half of that spawner's kits; the 40 and 50 loose in
`World_HighCap_Tactical_Magazine_Spawner` (GoM's SpawnHighCapMags) only. Magazines on a
found gun (GoM's MP5 rule, shortest likeliest, with each gun's standard first): Uzi 32:30, 25:20, 20:5; Mini and
Micro 20:30, 25:20, 32:5.

## 4g. Steyr AUG A1 (2026-10-27, designed, built)

Steyr's bullpup, adopted by the Austrian Army in 1977 as the StG 77; Gun South imported the semi-automatic AUG/SA
into the US from the 1980s until the 1989 import ban, so a Kentucky gun owner could have one in July 1993 (user,
2026-10-27: "Implement gun AUG A1"; finish Steyr green, a Commons photo as reference, no muzzle parts; GoM's AR muzzle parts since 2026-11-23). Main mod,
module `GunsOfTien`. Reference: the Commons photo "Steyr AUG 5,56 mm" (MoserB, public domain; an Austrian StG 77, left
side, front grip down, magazine out), kept out of the repo in references/aug, traced at Steyr's 790 mm.

| | `GunsOfTien.AUG` "Steyr AUG A1 Assault Rifle" (GoM's "FN FNC Assault Rifle" naming) |
|---|---|
| Real | 5.56x45, 508 mm barrel, 790 mm long, 3.6 kg, 680-750 rpm (Wikipedia; IMFDB says 800-850) |
| Held | as a rifle, back slot, a bullpup as GoM's FAMAS (its swing, M16 handling sounds) |
| Fire | Auto / Single (the A1's two-stage trigger), 700 rpm, spread 0.12 / 2.5 (GoM's FAMAS 0.1 / 2.0 at 1000, FNC 0.15 / 3.0 at 750) |
| Stats | damage 1.0-1.8 (GoM's M16A1: the same round from the same 20" barrel), HitChance 45 (FAMAS / FNC 40, M16A1 50), Aimingtime 45, RecoilDelay 15, range 50, crit 25, jam 0.8 (FNC), wear 1 in 200, weight 3.6 (GoM gives its FAMAS its real weight) |
| Sound | 175 / 50 (sound_model.py's model gives the M16's 20" figure), M16 events |
| Optic | the integral 1.5x Swarovski in the carrying handle, cast with the receiver: part of the body mesh, its stats a hidden required part `AUG_Integrated_Scope` (part type Scope, cannot be removed), below GoM's 2x Elcan: Aiming Time ×1.05, Hit and Crit ×1.05, sight range ×1.15. No top rail, so none of GoM's sights fit (user, 2026-10-30: Clawgear's rail shell over the scope was turned down, a GoM optic's stats would multiply with the scope's) |
| Foregrip | the A1's folding front grip, folding forward under the barrel: parts `AUG_Integrated_Foregrip_Folded / _Deployed` (one mesh drawn at two points), "Fold / Unfold Foregrip" in the gun's menu and the radial as Post-93's MP7A1 (the fold code moved to the main mod for both, shared/GunsOfTien/Foregrip.lua); unfolded GoM's Stub Foregrip stats (Aiming Time ×0.8, Hit and Crit ×1.15, auto spread ×0.85); folded on a found gun |
| Magazines | Steyr's translucent polymer 30 and 42 ("AUG 30Rds 5.56x45mm Magazine", "AUG 42Rds 5.56x45mm Extended Magazine"; 0.2 / 0.25), profile "5.56x45mm AUG", GoM's 5.56x45mm family (its 5.56 loads, .223, the main mod's none). No STANAG: the A1 takes none |
| Hold, reload | the bullpup set shared with GoM's FAMAS (4h): its own hold and reload clips (first GoM's FAMAS reload on vanilla's rifle hold) |
| Bolt | the charging handle on the left is non-reciprocating: it stays forward when firing and moves back 92 mm only with the rack (`GunsOfTien.ChargingHandle_Forward / _Back`); the bolt carrier in the ejection port takes GoM's Bolt_Lock / Bolt_Fired swap (17 mm) on each shot and when empty |
| Casings | right side, GoM's FAMAS Hot Brass values |
| Repair | RepairPack, Aiming 3 (GoM's FAMAS) |

No bayonet or muzzle parts (user: none fit a 1993 A1). GoM's optional left and right Picatinny rails (user,
2026-10-30), both upgrades as the A3's left one: our short `AUG_RAIL_LEFT` (the A3s' rail, moved into the main mod) and
`AUG_RAIL_RIGHT` (where the A3 SF has its factory side rail), GoM's lights on the left and lasers on the right, found
guns with them at GoM's M16A2 chances (shared/GunsOfTien/Rails.lua). Loot (GoM's routes): one more kit in GoM's
`World_Import_Rifle_Spawner` beside its FNC, FAL, G3, PSG-1, FAMAS and M93R (gun stores, pawn shops' special guns,
police evidence, survivalist trucks, RifleCase4, late gun finds), packed as GoM's civilian FNC kit there (the gun, up
to 6 thirties, up to 6 .223 boxes); the 42 loose only, one more choice in `World_HighCap_AR_Magazine_Spawner`'s
list (GoM's SpawnHighCapMags). A found gun carries a 30 at 30 %, a 42 at 5 %.

## 4h. Bullpup animation set (2026-10-27, designed, built)

User, 2026-10-27, after the AUG's hold renders (vanilla's rifle clips put the left hand on its bare barrel): "that is
why we now need a bullpup animation set", for the AUG A1 and GoM's FAMAS, reload included.
- **Hold**: one set for both guns (user: "One set for all"), the UMP set's method (`scripts/anim/rifle_hand.py`:
  vanilla's rifle clips with the left arm solved again): the palm under the FAMAS's handguard and on the AUG's folded
  grip, which lie in the same place (0.12-0.19 ahead of the grip, their undersides 3 mm apart); vanilla's 0.218 is the
  FAMAS's handguard tip and the AUG's bare barrel. The AUG with its grip unfolded keeps the same hold (the hand just
  ahead of the grip's bracket). Aiming, the gun sits 3-4 cm further from the face (user), both arms solved again: the
  AUG's scope eyepiece touched the face. Built (2026-10-28, no clipping): ~10 cm, as far as the bullpups' long butts
  need to come out of the shoulder (at 3-4 cm they went through the jaw in the side view); arms and guns de-clipped
  on every frame (CLAUDE.md "Bullpup set").
- **Reload**: GoM's way (user: no magazine in the hand), clips of our own (GoM's FAMAS clips are glTF from another rig).
  The magazine wells are 2 mm apart (AUG 0.074 behind the grip, FAMAS 0.076), so one unload and one load clip serve
  both. The rack differs (user: "famas and AUG have different racking positions"): one rack and one aimed rack per
  gun, the AUG's left hand to its handle on the left side ahead of the scope (0.10-0.12 ahead, pulled back 0.055), the
  FAMAS's over the top to the lever under its carry handle (pulled back 0.061). One reload id per gun, both playing the
  shared load / unload clips; GoM's FAMAS re-registered from this mod.
- Since 2026-10-28 one bullpup family for both (CLAUDE.md "Animations are generic"): the AUG's four clips, id
  `GunsOfTienCompactBullpup`; the FAMAS's own set was dropped (its well sits 2 cm off, its lever is racked from the
  side). Before that:
- Built: the wells turned out 2 cm apart in height (not 2 mm: that is front to back), so each gun has all four of its
  reload clips. The magazine change holds the gun out in front of the chest, raised, muzzle up and to the left, the
  well facing the left hand (the SMGs' upright place put a full-length bullpup's muzzle by the face; flatter and
  further out took the well out of reach; the first draft, lower and closer, had the gun's rear against the chest;
  user, 2026-10-28: further out and higher, option B, one place for both guns).

## 4i. Glock 21 (2026-10-30, designed, built)

User, 2026-10-30: Glock's .45 ACP pistol of 1990 in the main mod (it predates July 1993), built before Post-93's KRISS
Vector .45, which takes its magazines; the second generation of 1993 (no accessory rail on the dust cover, a straight
checkered front strap, pebbled sides), taking GoM's pistol parts anyway ("Gen 2, GoM's parts anyway", as GoM's own
Glock 17 takes them all).

| | |
|---|---|
| Item | `GunsOfTien.GLOCK21`, "Glock-21" (GoM's "Glock-17"); magazine `GunsOfTien.45Magazine13_GLOCK21`, "Glock-21 13Rds .45 ACP Magazine", 0.05, profile ".45 ACP Glock 21", GoM's ".45 ACP" family |
| Stats | GoM's USP (the same round from a 117 mm barrel against its 112): damage 1.0-1.1, HitChance 50, Aimingtime 30, RecoilDelay 15, StopPower 7; weight 0.8 (825 g; GoM's USP 0.74 for 780 g); durability 1 in 230 (GoM's Glock 17); sound 83 / 24 (sound_model.py, .45 from 4.6"); GoM's M1911 handling sounds and muzzle flash, as its USP |
| Parts | GoM's Beretta mount + PL4 / PM2 / PS1 sights, PJ-3 / PX1 / TR-1 lasers (with our beams) and LP / TL lights under the dust cover (`underbarrel`), GoM's .45 mount device (its `Muzzle_Mount_Device` model) + P45 suppressor at `canon`, as on its USP |
| Hold, reload | held and reloaded as GoM's pistols (its "pistol_reload", GoMReloads.lua); the slide on GoM's Slide_Lock / Slide_Fired swap, 34 mm |
| Loot | as GoM's Glock 17: an alternative in `Zombie_Civilian_Handgun_Spawner` and `Zombie_Police_Handgun_Spawner` (up to 4 magazines and 4 boxes of `MarzGuns.45_Box`) and `World_Import_Pistol_Spawner` (6 and 6); found guns as GoM's Glock 17 comes (the magazine 50, sights with the mount at 5, lasers and lights at 5) |
| Casings | GoM's USP Hot Brass values, forward offset 0.383 (Post-93's Five-seveN at our size) |
| Repair | RepairPack, Aiming 3 (GoM's pistols) |

Model: scripts/build_glock21.py, traced from Commons "Glock 21 Avriette.jpg" (a Gen 3 in a Hogue grip sleeve, right
side) with the Gen 2 dust cover and grip drawn over it; CLAUDE.md "Glock 21".

## 4j. RPK and RPK-74 (2026-11-02, designed, built)

User, 2026-11-02 ("how about RPD and RPK?", then "Yes do it" for both RPKs): Kalashnikov's squad machine guns, both
from before July 1993 (RPK 1961, RPK-74 1974), so main mod; the RPD comes later (its US Subsonic racks every shot:
"let just RPD rack every shot"). The PPSh-41 and PP-19 Bizon were dropped the same day (each needed a new calibre).
Built on GoM's own AK-47 and AK-74 so they look like GoM's guns and take GoM's magazines (scripts/build_rpk.py):
the barrel 175 mm longer (590 against 415 mm), the club-foot stock, a folding bipod, at Guns of Tien's 0.603.

| | `GunsOfTien.RPK` "RPK Light Machine Gun" | `GunsOfTien.RPK74` "RPK-74 Light Machine Gun" |
|---|---|---|
| Real | 7.62x39, 590 mm barrel, 1040 mm, 4.8 kg, 600 rpm | 5.45x39, 590 mm barrel, 1060 mm, 4.7 kg, 600 rpm |
| Drawn | 1044 mm (GoM's AK-47 at 0.935) | 1073 mm (GoM's AK-74 at 0.935, its brake squeezed to the RPK-74's short device) |
| Fire | Auto / Single, 600 rpm, spread 0.2 / 3.0 (GoM's AK-47 0.3 / 3.5 at 650) | Auto / Single, 600 rpm, 0.15 / 2.5 (AK-74 0.2 / 3.0) |
| Stats | damage 1.55-1.9 (AK-47 1.5-1.8: +30 m/s), HitChance 55, Aimingtime 70 | 1.35-1.95 (AK-74 1.3-1.9), HitChance 50, Aimingtime 65 |
| Both | range 55 (AKs 50), wear 1 in 350 (AKs 300), GoM's AK jam 0.5, crit as its AK, the real weights, sound from sound_model.py (23.2" barrels): 157 / 45 and 149 / 43; the shot GoM's AKs' (JS14Shoot, gain 2.0, the PBS-1's CapGunRevolverShoot when fitted) for both rounds (user, 2026-11-02, after playing: "the same sounds as what round they shoot"; the RPK-74 fired M16Shoot before) | |
| Magazines | its own 40 (`762x39Magazine40_RPK`, "RPK 40Rds 7.62x39mm Extended Magazine", 0.3: GoM's 30 bent on along its own arc, GoM's 30's texture) and 75-round drum (`762x39Drum75_RPK`, "RPK 75Rds Drum 7.62x39mm Magazine", 0.6 as GoM's drums), GoM's 30 and 75 (a long box, not the RPK's drum), profile "7.62x39mm RPK", the 40 and drum in GoM's 7.62x39mm family and on GoM's AK-47 too | GoM's whole "545x39" profile: Bakelite 30, 45 (the real RPK-74 magazine), 60, 100 drum |
| Bipod | folded back under the barrel or deployed; hidden parts `RPK_Integrated_Bipod_Folded / _Deployed` (each gun draws its own model), GoM's rail bipod stats deployed (Aiming Time x1.1, Hit and Crit x1.15, auto spread x0.65), nothing folded | the same |
| Parts | GoM's AK mount and its 14 AK-47 optics, AK muzzle mount device, PBS-1 (so US Subsonic cycles it, as on the AKs) | the same |
| Hold, reload | rifle clips, GoM's "ak_rifle" (GoMReloads.lua); GoM's AK bolt (carrier and handle in one, on the right) on GoM's swap: the handle is part of the carrier and reciprocates with it (no ChargingHandle part); no bolt hold-open, so the carrier closes on the empty chamber after the last round (Gunworks would hold it back; RPK.lua) | the same |
| Loot | one kit each in GoM's `World_Russian_Rifle_Spawner` (drug labs and shacks, police evidence, survivalist and bandit vehicles, late safehouse bins and gun finds, plank stashes), packed as GoM's AK kits (gun, up to 6 of the 40 / Bakelite 45, up to 6 boxes); found guns: bipod folded, own magazine 30 %, GoM's other magazines rarer, GoM's AK optics with the mount at its chances | |
| Casings | GoM's AK Hot Brass values | |
| Repair | RepairPack, Aiming 3 (GoM's AKs) | |

Bolt and handle (user, 2026-11-02: "research how these guns handle them like in real life"): Wikipedia's RPK article
says it "functions identically to the AK-47" (gas-operated, rotating bolt, closed bolt), and the AK-47 article that
its "bolt handle was attached to the bolt carrier" (the AK-46 prototype's non-reciprocating left handle was dropped);
AK handle write-ups describe it as a projection of the carrier on the right that moves with it, and patents on AK
hold-open devices state the standard AK has no last-round bolt hold-open (only some Yugoslav magazine followers hold
the bolt; an apparent hold-open is the carrier resting on the hammer and closes at a jar).

The 40 and the drum fit GoM's AK-47 too (user, 2026-11-02: references first; the RPK takes standard AKM magazines and
40-round AK magazines are sold as fitting the AK-47 / AKM, so they share one magazine well): they join GoM's "762x39"
profile and GoM's AK-47 gets their model lines from Lua (DoParam), drawn at GoM's size. In the off hand during the
reload GoM's magazines are drawn at the gun's size (`_Hand` items, shared/GunsOfTien/HandMagazines.lua; the same for
the M249's and SCAR-L's STANAGs). Found RPKs: the 40 at 30 %, the drum at 5 %; both also loose in GoM's
`World_HighCap_Russian_Magazine_Spawner` beside its 75 box and AK-74 drum.

The drum (user, 2026-11-02: "Did you search from the Internet?"; it had not been): references/rpk, Commons "Izhmash
museum 1.jpg" (CC BY-SA 4.0, an RPK with the drum from its right side) and "Operation Charkh Restoration
110405-A-CA126-060.jpg" (public domain, from its left), and Small Arms Review's "AK-74 Drum Magazines": the Soviet drum
is spot-welded steel and tapered, its feed tower is set at an angle so the drum hangs forward on the rifle, a loading
lever on its front; KCI's copy is listed at about 7 x 3 in and 2.1 lb. It faces forward, as GoM's Thompson and AK-74
drums do: its round faces look along the barrel and from the side it shows its ribbed band. Both photos are
three-quarter views, so the round face they show is the front face at an angle (a first build read them as faces to
the gun's sides; the user: "that's the wrong orientation", as on the SCAR-H drum before). Model: build_rpk.py `drum75`,
175 mm across, 81 mm deep with its hub, stepped down towards the front face (tapered), its axis leaning 30 degrees
(front face up, the body's bottom forward) with its middle 32 mm ahead of and 120 below the feed lips, as GoM's AK-74
drum (measured: 30 degrees, 32 / 117 mm); GoM's 30's header on top, the loading lever on the front face.

## 4k. RPD (2026-11-02, designed, built)

User, 2026-11-02: "Older RPD pls." Degtyaryov's squad machine gun as first made (adopted 1948, mass-produced from
1953), main mod; a Vietnam bring-back fits 1993 Kentucky as the RPKs do. Its US Subsonic racks after every shot ("let
just RPD rack every shot": the PBS-1 never fits it, so Ammunition.lua's rule does it). Research: Wikipedia "RPD
machine gun" (1037 mm, 520 mm barrel, 7.4 kg, 650-750 rpm, open bolt, full auto only, a 100-round non-disintegrating
belt fed from the left out of a drum under the gun, a three-position gas regulator, a folding bipod; later models got
a non-reciprocating folding handle), Small Arms Review "RPD: The Last Degtyarev" (the first model: "a straight
reciprocating operating handle (which oscillated somewhat irritatingly back and forth during firing)", no dust covers,
a right-hand windage knob; the ejection port in the bottom of the receiver; the drum slides onto a dovetail beneath
the receiver; the regulator's nut on the left). Photos (references/rpd): the Finnish army museum's RPD (Commons,
public domain, the left side, traced), Batey ha-Osef's (CC BY 3.0, the right side with the drum, from the front), the
Nicaraguan army's and the RPD-44 photo (the drum from the side: a slab, so it faces forward), the belt drum alone, the
Tula museum's (the bipod deployed).

| | `GunsOfTien.RPD` "RPD Light Machine Gun" |
|---|---|
| Real | 7.62x39, 520 mm barrel, 1037 mm, 7.4 kg, 650-750 rpm |
| Drawn | 1041 mm, modelled from the photo (scripts/build_rpd.py), GoM's style |
| Fire | Auto only, 700 rpm, spread 0.2 / 3.5 (GoM's M60, as the M249) |
| Stats | beside the M249 (GoM's M60 pattern): damage 1.55-1.9 (the RPK's), HitChance 40 (M249 35), Aimingtime 65, range 55, jam 1.0 (the drum's dirt trouble; M249 0.9), wear 1 in 230, weight 5.2 (drawn as the M249: 5.3 for 7.5 kg), sound 163 / 47 (sound_model.py, 7.62x39 from 20.5"), the shot GoM's 7.62x39 guns' (JS14Shoot, gain 2.0; was the M249's 2.5 before the user's test) |
| Drum | `762x39Drum100_RPD` "RPD 100Rds 7.62x39mm Belt Drum", 0.8 (the M249's box), 162 mm across and 70 deep, facing forward, slid onto the dovetail under the receiver; its own profile, in GoM's 7.62x39mm family; no belt shows outside it; no belt-link rule |
| Bolt | the first model's straight operating handle on the slide (right side, low, 100 mm travel) moves with it on every shot: the gun's Bolt part on GoM's swap, no ChargingHandle part; open bolt: Gunworks' states (back after each shot and while empty), as the M249 and Uzis |
| Bipod | folds back under the barrel, the feet hanging at the handguard; GoM's M60 bipod stats (as the M249) |
| Reload | GoM's M60 reload ("m60_lmg"), the drum in the off hand |
| Loot | a kit in GoM's `World_Russian_Rifle_Spawner` beside the RPKs (gun, up to 3 drums, up to 6 boxes); found guns: bipod folded, the drum at 50 % |
| Casings | down through the bottom of the receiver: Post-93's P90 values |
| Repair | RepairPack, Aiming 6 (GoM's machine guns) |

The exact place of the first model's handle along the receiver was not found in any source; it is drawn low on the
right, running from over the drum to the grip (the feed-system photo shows the later folding handle there).

## 4l. Knight's SR-25 (2026-11-11, designed, built 2026-11-12)

User, 2026-11-11: "Can we add SR-25 from 1990 that uses PMAG". Knight's Armament / Eugene Stoner's 7.62x51mm AR-10
revival (work from 1989, sold from about 1990-1991; Wikipedia's infobox: in service 1990), so main mod. The first model
is the **Match rifle**: 24" free-floated Remington match barrel (the M24's blanks), round fibreglass handguard,
flat-top upper with a 1913 rail and no iron sights, A2 stock, semi-automatic, 4.88 kg, 1118 mm (Wikipedia "SR-25";
the 20" LW Match, the 16" Carbine and the Mk 11 came later). US special forces tried suppressed 20" SR-25s from
about 1993 (forum and collector accounts only).

**Magazines** (user, 2026-11-11: option (b)). The SR-25 first took AR-10-type 20-round magazines, then KAC's steel 20-round
M16-like ones, which set the "SR-25 pattern" (Wikipedia). Magpul's PMAG 20 LR/SR fits it but dates from about 2009.
Post-93 already has that pattern as `762x51Magazine10/20/25_PMAG` plus the D-50 drum (profile "7.62x51mm SR-25",
the MDRx .308's). Either:
- (a) move the PMAG family and the D-50 into the main mod under the same ids, the way 5.7x28mm moved with the P90
  (section "P90 with its ring sight"). The SR-25 and the MDRx .308 then share them. The PMAGs would be in the main mod
  although they come from after 1993.
- (b) give the SR-25 KAC's own steel 20-round magazine in the main mod, and add it to the same profile so the
  PMAGs fit it too when Post-93 is on. **Chosen.**

| | `GunsOfTien.SR25` "SR-25 Semi-Automatic Rifle" |
|---|---|
| Real | 7.62x51 / .308, 24" (610 mm), 1118 mm, 4.88 kg, semi-automatic |
| Family | GoM's 7.62x51mm family (its 7.62x51, .308, the main mod's .308 Soft Point) |
| Fire | Single only (no FireModePossibilities, as GoM's AR-15 / M14 and the MDRx) |
| Stats | between GoM's M14 and PSG1 (the SR-25 was sold as a 1 MOA rifle), numbers set while building; the integrated 3.5-10x scope has GoM's LR10X stats (user, 2026-11-12) |
| Sound | sound_model.py, 7.62x51 from 24" |
| Parts | **integrated scope and integrated bipod** (user, 2026-11-11: "sr-25 should have integrated scope, integrated bipod", replacing GoM's optics and bipod): the listing's Leupold Vari-X III 3.5-10x with high target knobs on a B-Square base and rings, in the body's mesh (a hidden required part with the scope's stats, the AUG A1's way), and a Harris 1A2-BR on the sling stud, folded forward under the barrel or deployed (BipodIntegrated, Gunworks' FoldingBipod, the AUG HBAR's way); no foregrip, no muzzle parts (the match barrel was plain; since 2026-11-23 Post-93's 7.62x51mm mount and SOCOM762-RC, CLAUDE.md "Every gun takes...") |
| Hold, reload | rifle clips, GoM's "ar15_rifle" (the AR T-handle at the rear); the carrier in the port on GoM's swap, the T-handle only while racked (our ChargingHandle part, as GoM does its AR-15s) |
| Colour | black (parkerized steel, black furniture) |
| Loot | as GoM's PSG-1 (user, 2026-11-12): beside it in its spawners (`Zombie_Mercenary_Sniper_Spawner`, `World_Import_Rifle_Spawner`), gun + up to 3 magazines + GoM's `308_Box` |

Reference (user, 2026-11-11): an auction listing's right and left side photos of S# 22752 and its description: 24"
barrel, low profile gas block ahead of a 12" composite free-floating handguard, flat-top upper without forward assist
or brass deflector, the Leupold Vari-X III 3.5-10x on a B-Square base and rings, left-side controls, an A2 stock
with trapdoor, two steel 20-round magazines. Built on GoM's AR15 (scripts/build_sr25.py, preview
docs/sr25_preview.png).

## 4m. Steyr TMP (2026-11-11, designed, built)

User, 2026-11-11: "then the Steyr TMP". Steyr's 9x19mm machine pistol, designed 1989 by Friedrich Aigner, made
1992-2001 (serial production from November 1992 by a Polish source; modernfirearms.net says it reached the market in
1993), so main mod. Polymer upper and lower, closed bolt, rotating barrel, a fixed front grip moulded into the
frame, no stock (an optional one came later), no rail on the first guns. The semi-automatic SPP (no front grip)
and B&T's MP9 (2001) are not part of this.

| | `GunsOfTien.TMP` "TMP Machine Pistol" |
|---|---|
| Real | 9x19, 130 mm barrel, 282 mm, 1.3 kg, 850-900 rpm |
| Fire | Auto / Single, 900 rpm |
| Stats | beside the Micro Uzi (117 mm, 1200 rpm) and Mini Uzi (197 mm): damage 0.7-1.1, HitChance 46, Aimingtime 25, RecoilDelay 12, range 25, crit 25, spread 0.18 / 2.2 (the front grip and the lower rate), weight 1.0 (GoM's SMG ratio) |
| Sound | sound_model.py, 9x19 from 130 mm |
| Magazines | its own polymer magazines, profile "TMP": 15 and 30 only (user, 2026-11-11; a few sources list a 20) |
| Held | like a pistol, fits a holster (the Mini Uzi's way: GoM's MP5K / MAC-10), modelled turned for the pistol clips |
| Reload | GoM's "handgun2" (MP5K / TEC-9) |
| Muzzle | the main mod's 9x19mm SMG mount device + AWC Mk9 (the TMP's barrel takes a suppressor) |
| Rails | GoM's optional ones (user, 2026-11-12), our short models: top between the sights (red dots, as the Uzi), left (lights) and right ahead of the ejection port (lasers); no bottom (the front grip is moulded in) |
| Bolt | the bolt plate in the port on GoM's swap, the cocking handle only while racked (to check on photos whether it reciprocates) |
| Colour | black |
| Loot | proposed: an alternative in GoM's `World_Short_SMG_Spawner` beside its MP5K, TEC-9 and MAC-10, gun + up to 3 magazines + GoM's 9mm box |

References to find before modelling: side-on photos of both sides (Commons, IMFDB), the magazine.

## 4n. .22 LR (2026-11-13, built)

User: "let's make the .22 LR round first" (for the HK416 .22 LR Pistol; the planned release is HK416 D14.5RS, HK416
.22 LR Pistol, HK417 D16RS "Recce", HK417 D20RS "Sniper"), weight from our current rounds and the real round, own
boxes, cartons and crates.

| | .22 LR (40 gr lead round nose) |
|---|---|
| Items | `GunsOfTien.22LR_Bullet / _Box / _Carton / _Crate`, AmmoType `gunsoftien:bullet_22lr`, family ".22 LR" |
| Real | bullet 2.59 g (40 gr); loaded round about 3.3 g |
| Weight | round 0.0023 (GoM's ~0.0007 a gram), box of 50 0.103, carton of 12 boxes 0.989, crate of 4 cartons 3.165 |
| Ammo Maker | its own `22LR` type |
| Hot Brass | `HBVCEF.22_Casing` |
| Art | brass case, lead-grey bullet (GoM's 22_Round mesh); box layout of its own: yellow face framed in green, a gold wolf's head emblem on a green roundel (our own drawing, no GoM eagle), huge ".22", "LONG RIFLE" ribbon (the 4.6x30 / 5.7x28 boxes got layouts of their own too) |
| Loot | not yet: decided with the first .22 gun |

## 4o. Walther PPK .22 LR (2026-11-19, designed, built, not played)

User, 2026-11-19: "add walther PPK in guns of tien as a pistol that uses .22 LR", "please use several references so
that the gun is modeled properly", "We can use 1 mag for it only", then "this one should fit an ankle holster". Main
mod: the PPK dates from 1931 and the main mod has the .22 LR round. The variant is the post-war Ulm PPK in .22 l.r.
(serial suffix "LR"), what a Kentuckian would own in 1993: German PPKs came in before the 1968 import rules (the
later PPK/S, the PP frame with the PPK slide, took 10 rounds of .22). The PPK .22's magazine is given as 8 or 9
rounds by different sources (Walther's own figure was not found); 8 is used (Wikipedia-derived tables, the PP / PPK
.22 magazine sold as 8 rounds).

| | |
|---|---|
| Item | `GunsOfTien.PPK`, "Walther PPK" (GoM's "Browning Hi-Power" style); magazine `GunsOfTien.22LRMagazine8_PPK`, "Walther PPK 8Rds .22 LR Magazine", 0.05, the only one, profile ".22 LR PPK" in the main mod's ".22 LR" family |
| Stats | the HK416 .22's (0.3-0.6 from 9") from a 3.3" barrel: damage 0.25-0.5, crit 22 (x3.0), HitChance 48, Aimingtime 25, RecoilDelay 9, range 16, jam 1.5 (rimfire), durability 1 in 250, StopPower 0.6, weight 0.55 (about 590 g; GoM's USP 0.74 for 780 g); sound 96 / 27 (sound_model.py's formula: .22 LR, 2 grains, against 18", no crack), the .22 LR shot `GunsOfTien_22LRShoot`, GoM's M9 handling sounds |
| Holster | AttachmentType HolsterSmall (the Micro Uzi's, GoM's Detective .38's): the ankle holster (`HolsterAnkle`, HolsterSmall only) and every holster slot that takes Holster |
| Parts | none. Fitted in review renders, GoM's pistol mount and sights towered over the slide, its lights and lasers hung in front of the trigger guard (the dust cover is 30 mm long) and its 9x19 cans stood taller than the slide; the .22 PPK had no rail and no threaded barrel |
| Hold, reload | held and reloaded as GoM's pistols ("pistol_reload"); the slide on GoM's Slide_Lock / Slide_Fired swap, 22 mm (back over the web of the hand: the PPK's slide bite) |
| Loot | as the Glock 21's kits, civilian only: an alternative in `Zombie_Civilian_Handgun_Spawner` (up to 4 magazines and 4 `GunsOfTien.22LR_Box`) and `World_Import_Pistol_Spawner` (6 and 6); found guns carry the magazine at 50. The .22 LR box and carton world loot (beside vanilla's 9mm, homes too) moved from Post-93's Loot.lua to the main mod's |
| Casings | the Glock 21's throw from a port further forward (0.43), the HK416 .22's lighter force (0.45) |
| Repair | RepairPack, Aiming 3 (GoM's pistols) |

Model: scripts/build_ppk.py (references/ppk22, CLAUDE.md "Walther PPK").

## 4q. Tokarev TT-33 (2026-11-25, built, not played)

User, 2026-11-23: the Tokarev release (a Tokarev pistol and the PPSh-41, both before 1993, so main mod; the wish list
said TT-33, the user "TT-30"); 2026-11-25, asked which name: "We can go with your recommendation and model it now",
and "do not add new guns" (no 9x19 Norinco Model 213). **TT-33**: the two do not differ in play (round, eight-round
magazine, barrel) and outside only by the TT-30's removable back strap, trigger and lower rear sight; every
reference found is a TT-33, and well over a million were made against about 93,000 TT-30s. In 1993 Kentucky it is
a Korea or Vietnam bring-back or a surplus import (Interarms sold wartime Tokarevs in the US).

| | |
|---|---|
| Item | `GunsOfTien.TT33`, "Tokarev TT-33" (GoM's "Browning Hi-Power" style); magazine `GunsOfTien.762x25Magazine8_TT33`, "TT-33 8Rds 7.62x25mm Magazine", 0.05, profile "7.62x25mm TT-33" in the main mod's "7.62x25mm" family (plain, Steel Core, Subsonic; Post-93's Hollow Point) |
| Stats | GoM's 9mm service pistols (Hi-Power, P226), whose energy the round matches with a lighter bullet: damage 0.8-1.1, StopPower 5, crit 18 (x4.0), HitChance 45, Aimingtime 27, RecoilDelay 14 (between the Hi-Power's 40 / 30 / 13 and the M1911's 50 / 25 / 15), range 20, sights 2-8 (GoM's M1911), jam 1, durability 1 in 190, weight 0.85 (854 g; GoM's M1911 1.1 for 1105 g); the plain round does not pierce (Steel Core does); sound 124 / 35 (sound_model.py's formula: 8 grains from 4.6", supersonic; GoM's 9mm pistols come to 114 / 33), GoM's 9mm shot and M9 handling sounds |
| Holster | AttachmentType Holster, as GoM's pistols |
| Parts | none: no rail, no threaded barrel |
| Hold, reload | held and reloaded as GoM's pistols ("pistol_reload"); the slide on GoM's Slide_Lock / Slide_Fired swap, 40 mm, its recoil spring tube running back into the dust cover |
| Loot | as the Glock 21's kits (the gun, up to 6 magazines, up to 6 `GunsOfTien.762x25_Box`): an alternative in `World_Oldies_Spawner` (GoM's Thompson, BAR, Garand, Mosin) and `World_Import_Pistol_Spawner`; not `Zombie_Oldies_Spawner` (guns on zombies' backs); found guns carry the magazine at 50. The round has no loot of its own |
| Casings | the Glock 21's throw from a port further forward (0.45); Hot Brass's 5.7x28 casing, as the round's |
| Repair | RepairPack, Aiming 3 (GoM's pistols) |

Model: scripts/build_tt.py (references/tt, CLAUDE.md "Tokarev TT-33").

## 4r. PPSh-41 (2026-11-25, built, not played)

User, 2026-11-23: the Tokarev release's second gun; 2026-11-25: "finish it please". Shpagin's submachine gun of 1941,
main mod (it predates 1993 by half a century): in Kentucky a Korea or Vietnam bring-back, as GoM's Thompson and BAR
are wartime guns. One gun, the standard production one, with both of its real magazines.

| | |
|---|---|
| Item | `GunsOfTien.PPSH41`, "PPSh-41 Submachine Gun"; `GunsOfTien.762x25Drum71_PPSH41`, "PPSh-41 71Rds 7.62x25mm Drum", 0.3 (GoM's Thompson drum 0.35); `GunsOfTien.762x25Magazine35_PPSH41`, "PPSh-41 35Rds 7.62x25mm Magazine", 0.15 (GoM's 30-round Thompson box); profile "7.62x25mm PPSh-41" in the main mod's "7.62x25mm" family; a found gun's default is the drum |
| Stats | GoM's Thompson is its M1911 from a long barrel (0.9-1.2 to 1.0-1.6); the same step on the TT-33's 0.8-1.1: damage 0.9-1.45, StopPower 2, crit 18 (x4.0), HitChance 50, Aimingtime 40, RecoilDelay 14, range 30, sights 3-11 (GoM's Thompson), jam 1, durability 1 in 200, weight 3.0 (3.63 kg; GoM's Thompson 4.0 for 4.9 kg); the plain round does not pierce; sound 97 / 28 (sound_model.py's formula: 8 grains from 10.6"), GoM's 9mm shot (its MP5's), its Thompson's handling sounds |
| Fire | Auto / Single (the selector lever ahead of the trigger); 900 rpm with GoM's Thompson spread (sustained 0.3, max 4.5); open bolt: the cocking handle is the gun's Bolt part on GoM's swap, back 85 mm on each shot, cocked and empty |
| Hold, reload | rifle-held, GoM's SMG stance and its Thompson reload ("thompson_marz"), the magazine in the off hand at GoM's Thompson magazines' point; AttachmentType Rifle |
| Parts | none: no rail, no thread (the compensator is the jacket's front) |
| Loot | an alternative beside GoM's Thompson in `World_Oldies_Spawner` (the gun, up to 3 drums, up to 3 box magazines, up to 6 `GunsOfTien.762x25_Box`) and `Zombie_Oldies_Spawner` (GoM's layout there: the gun and drums in one group, up to 4 boxes) |
| Casings | GoM's Thompson's throw (straight up) from the top port, on the gun's middle line; Hot Brass's 5.7x28 casing, as the round's |
| Repair | RepairPack, Aiming 3 (GoM's Thompson) |

Model: scripts/build_ppsh41.py (references/ppsh41, CLAUDE.md "PPSh-41").

## 4s. Skorpion vz. 82 (2026-11-26, built, not played)

User, 2026-11-26: "For makarov guns, let's add Skorpion and Kedr" (the first guns for the main mod's 9x18mm Makarov
round; the Kedr is Post-93's, docs/post93_design.md). Of the Skorpions only the Czechoslovak army's Sa vz. 82 of 1982
fires 9x18mm (the vz. 61 is .32 ACP, the vz. 83 .380), so that is the gun: main mod. In 1993 Kentucky it is an import
or a smuggled gun, as GoM's MAC-10 and TEC-9 are criminals' guns.

| | |
|---|---|
| Item | `GunsOfTien.SKORPION`, "Skorpion vz. 82 Machine Pistol" (the TMP's "TMP Machine Pistol" form; no maker name); magazines `GunsOfTien.9x18Magazine12 / 24 / 30_SKORPION`, "Skorpion 12Rds 9x18mm Magazine" ... "30Rds 9x18mm Extended Magazine", 0.06 / 0.1 / 0.13 (steel), profile "9x18mm Skorpion" in the main mod's "9x18mm" family; a found gun's default is the 24 |
| Stats | under the Micro Uzi's (9x19 from 117 mm: 0.6-1.0): the Makarov round has about two thirds of the 9x19's energy: damage 0.5-0.85, StopPower 3.5, crit 25 (x4.0), HitChance 46, Aimingtime 24, RecoilDelay 10, range 22, sights 2-10 (GoM's MAC-10), jam 1, durability 1 in 220, weight 1.1 (1.44 kg; the TMP 1.0 for 1.3); sound 67 / 19 (sound_model.py's formula: 3.9 grains against the PM's 3.7" barrel, subsonic), GoM's 9mm shot and M9 handling sounds |
| Fire | Auto / Single; 850 rpm (the rate reducer in the grip), steadier than the Uzis and the TMP: spread 0.15 / 1.9 |
| Hold, reload | held like a pistol and holstered (AttachmentType Holster), GoM's MP5K reload ("handgun2"), as the Mini Uzi and the TMP |
| Stock | the wire stock folded over the top or open, two hidden parts drawn in place (GoM's MAC-10 way), GoM's MAC-10 stock stats (Hit Chance +4, Aiming Time -3), folded on a found gun |
| Bolt | the bolt under the top ejection port with a cocking knob on each side, all of it the gun's Bolt part on GoM's swap (back 55 mm on each shot and on an empty gun); no ChargingHandle part |
| Parts | none: no rail, no threaded barrel, and no muzzle family in 9x18mm |
| Look | blued steel and the orange-brown wooden grip (user, 2026-11-26), the Skorpion's best-known look |
| Loot | by Extend Loot Areas (user, 2026-11-26: off is lore accurate, on exposes the gun regardless of lore). Off: a smuggled gun, its kit (the gun, up to 6 of its 12 / 24-round magazines, up to 6 `GunsOfTien.9x18_Box`) in GoM's `World_Russian_Rifle_Spawner` (drug labs and shacks, drug money, police evidence, stashes, survivalists' and bandits' vehicles, late homes; on no zombie). On: that spawner goes onto zombies' backs, no place for a holstered gun, so the kit is in `World_Short_SMG_Spawner` instead beside the Uzis' and the TMP's (gun stores, pawn shops, glove boxes, bandit bags, homes, shoulder holsters, drug labs, stashes). The 30-round magazine loose in `World_HighCap_Tactical_Magazine_Spawner`. Loose 9x18mm (and 7.62x25mm) boxes and cartons: beside the 9mm ones in gun store lists (share 0.05), with the option on in every list |
| Casings | straight up out of the top port (the PPSh-41's throw, lighter); Hot Brass's .380 casing, as the round's |
| Repair | RepairPack, Aiming 3 (GoM's SMGs) |

Model: scripts/build_skorpion.py (references/skorpion, CLAUDE.md "Skorpion vz. 82").

## 4p. SVU (OTs-03, 1991) (2026-11-20, built, not played)

User, 2026-11-20: the SV-98 "with partners", the SV-99 and the SVU picked; the SVU "use the pre-1993 model" (research:
docs/sv98_sv99_svu_research.md), then "let's implement the new guns". Main mod: TsKIB SOO's bullpup SVD was in series
production from 1991 (Vympel, the 106th Guards Airborne's troop trials). The semi-automatic first model, not the
select-fire SVU-A (1993-95) or the SVU-AS with its bipod (1995); outwardly the SVU-A is the same gun, so its
walkaround photos serve.

| | |
|---|---|
| Item | `GunsOfTien.SVU`, "SVU Semi-Automatic Rifle" (GoM's "SVD Semi-Automatic Rifle"); GoM's `MarzGuns.762x54Magazine10_SVD`, the SVU's real magazine, profile "7.62x54mm SVU" |
| Stats | against GoM's SVD: damage 1.15-1.9 (1.2-2.0: the 520 mm barrel), HitChance 48 (50: shorter sight radius), Aimingtime 45 (50: a 900 mm bullpup), RecoilDelay 18 (20: the brake takes up to 40 % of the recoil), range 55 (60), weight 4.4 (the MVD poster's, with its PSO-1; GoM's SVD 4.3), the rest GoM's SVD's; sound 236 / 67 (sound_model.py: 7.62x54R from 20.5"; GoM's SVD 223 / 64), GoM's SVD sounds and shot |
| Parts | GoM's AK mount on the SVU's side rail (moved forward onto the receiver's front, as on the real gun) and every optic GoM fits its SVD; no rail under the handguard, no bipod, no muzzle parts (the brake is fixed; the SVU-AS has the bipod) |
| Sights | folding: both raised with no optic, both folded with any of GoM's optics (`SVU_FD`, Gunworks' ConditionalModel, as Post-93's iron sights) |
| Hold, reload | vanilla's rifle hold, the trigger where GoM's SVD has it against the hand; GoM's FAMAS reload ("famas_rifle", the bullpup one, as the AUGs) with GoM's magazine in the off hand at the gun's size (HandMagazines.lua); GoM's SVD bolt swap (carrier and handle, holds open when empty) |
| Loot | as GoM's SVD kits: an alternative in `World_Russian_Rifle_Spawner` (gun, up to 6 magazines, up to 6 boxes) and `Zombie_Mercenary_Sniper_Spawner` (gun, 3-6 magazines, 6-10 boxes); found guns carry the magazine at 50 and GoM's SVD optics at its chances |
| Casings | GoM's SVD's force and spread, started where GoM's FAMAS starts them (the port behind the grip) |
| Repair | RepairPack, Aiming 3 (GoM's SVD) |

Model: scripts/build_svu.py (references/svu, CLAUDE.md "SVU").

## 5. Open checks before building

- Can a mod add its own StatsFactory layer (for the PBS-1 rule), or does it need a hook in the attack path?
- Does `DoParam("SoundRadius = n")` on a gun script reach guns already in a save (HandWeapon copies the value at
  creation; Gunworks re-applies stats from a script-built shadow item)?
- Whether a round script needs an `AmmoType =` line.
- Exact loot table names for police / gun store / military (vanilla `ProceduralDistributions` + GoM spawners).
