# GoM Extension: Guns of Tien - Post-93 — design (approved 2026-10-14, building)

Sub-mod `GoMExtensionGunsOfTienPost93` in the same Workshop item; requires the main mod, GoM and Gunworks (Ammo Maker optional, as in the main mod).
Module `GunsOfTienPost93`, ammo type namespace `gunsoftienpost93:`. Everything is built here: models (Blender,
headless Python), textures, icons, scripts, registries. How GoM builds a gun: CLAUDE.md, "Gun assets in GoM" and
"Gun data and registries in GoM".

## Guns

| | H&K MP7A1 | FN P90 |
|---|---|---|
| Real | 2001 (A1 2005), 4.6x30, 180 mm barrel, 415 / 638 mm, 1.9 kg, 950 rpm | 1990, 5.7x28, 263 mm barrel, 500 mm, 2.6 kg, 900 rpm |
| Model length (×0.72, GoM's MP5 ratio) | 0.30 stock in / 0.46 stock out | 0.36 |
| Hold | two-handed (Rifle anims), like the MP5 | two-handed bullpup, like the FAMAS (grip at the origin, body behind) |
| Carried | back (Rifle slot), as GoM's SMGs | back |
| Fire modes | Auto / Single | Auto / Single |
| Magazines | 20, 30, 40 (in the pistol grip) | 50 (on top, along the receiver) |
| Stock | collapsible (folded / deployed parts, as the MP5) | fixed |
| Front grip | integral, folds under the receiver (folded / deployed parts, own toggle); the MP7A2 has a rail handguard instead (3 / 6 / 9 o'clock) that takes GoM's foregrips | none |
| Rails | top (integral on the real gun), left, right: GoM optics, lights, lasers | see question 1 |
| Damage (GoM MP5 1.0-1.6) | 0.9-1.4, pierces 2 | 1.0-1.5, pierces 2 |
| Sound (realistic model) | about 114 / 33 | about 118 / 34 |
| Reload animation | GoM's MP5 clips | its own top-loading clips (question 3) |
| Spawns | GoM's post-1993 spawner (with G36, AA-12...), SWAT zombies; rare | same |

The armour-piercing small-calibre rounds are the point of both guns: low recoil, high capacity, they pierce.

## Ammo (own module, Ammo Maker types `46x30` / `57x28` already exist)

| Round | Profile |
|---|---|
| 4.6x30mm DM11 (standard; solid copper-plated steel bullet) | base stats, pierces 2 |
| 4.6x30mm Subsonic | ×0.6 damage, sound ×0.7, no pierce |
| 5.7x28mm SS190 (standard, steel / aluminium penetrator) | base stats, pierces 2 |
| 5.7x28mm SB193 Subsonic (made for the suppressed P90) | ×0.7 damage, sound ×0.7, no pierce |
| 5.7x28mm SS197SR (polymer tip, expands) | ×1.15 damage, no pierce |

Boxes / cartons / crates, recipes, loot, Hot Brass casings (`HBVCEF.46x30_Casing`, `57x28_Casing`), Ammo Maker
mapping, tooltips, icons — as in the main mod.

## Decisions (2026-10-14)

1. P90: the **P90 TR** only (1999; top and two side rails, integral to the receiver). No integrated ring sight.
2. **One suppressor each** (new models), each needing its own muzzle mount device, like GoM's; GoM's suppressor stats.
3. P90 gets **its own top-loading reload clips** (load / unload / rack), made with TienInspectWeapon's Blender
   animation pipeline. The MP7 uses GoM's MP5 clips.

Integrated rails (MP7A1 top / left / right, P90 TR top / left / right) are hidden required parts
(`<GUN>_Integrated_Rail_Up/Left/Right`, CannotBeRemoved), added as parents in `RequiredAttachment.RegisterRequired`
for GoM's optics / lights / lasers (as GoM does for the G36C), so no separate rail meshes.

## Names (module GunsOfTienPost93)

Guns `MP7A1`, `MP7A2` (user, 2026-10-18: its own body `MP7A2_BODY` and texture, the A1's bolt, stock, magazines and parts, bottom-rail part `MP7A2_Integrated_Rail_Down`), `P90TR`; models `MP7A1` (+ `MP7A1_BOLT`, `MP7A1_STOCK`, `MP7A1_FOREGRIP`), `P90TR` (+ `P90TR_BOLT`); stock parts
`MP7A1_Integrated_Stock_Folded / _Deployed`, front grip parts `MP7A1_Integrated_Foregrip_Folded / _Deployed`; magazines `46x30Magazine20_MP7`, `46x30Magazine30_MP7`,
`46x30Magazine40_MP7`, `57x28Magazine50_P90`; suppressors `MP7_Suppressor`, `P90_Suppressor`; mounts
`MP7_Muzzle_Mount_Device`, `P90_Muzzle_Mount_Device`; rounds `46x30_Bullet` (DM11), `46x30_Bullet_Subsonic`,
`57x28_Bullet` (SS190), `57x28_Bullet_SB193`, `57x28_Bullet_SS197SR`. Files (one set per gun): models_X/weapons/firearms/
GunsOfTienPost93_MP7A1.fbx and _P90TR.fbx, models_X/weapons/magazines/GunsOfTienPost93_MP7_magazines.fbx and
_P90_magazines.fbx, models_X/weapons/parts/GunsOfTienPost93_MP7_parts.fbx and _P90_parts.fbx; textures under
textures/weapons/GunsOfTienPost93/. The charging handles do not reciprocate on either gun: they move only with the rack, while the bolt in the
ejection port takes GoM's Bolt_Lock / Bolt_Fired swap (built 2026-10-30, CLAUDE.md "The charging handle and the bolt
are not always the same part").

## FN Five-seveN (user, 2026-10-16)

Reuses Guns of Marz's own name: GoM's ItemName.json has `"MarzGuns.FIVESEVEN": "5.7x28mm Five-SeveN"` and nothing
else (no item, model, magazine, icon), so the gun is the item `MarzGuns.FIVESEVEN` (block in GoM's module, our
`items_fiveseven.txt`), named by GoM's translation; everything it uses is ours (module GunsOfTienPost93).

| | FN Five-seveN |
|---|---|
| Real | 1998 (FNH USA models 2000s), 5.7x28, 122 mm barrel, 208 mm long, 0.61 kg, semi-automatic |
| Model | built from a side photo of an FNH USA Five-seveN (docs/fiveseven_atf.jpg, U.S. ATF, public domain), 0.72 scale, GoM's pistol conventions (upside down, body + slide, magazines in gun space); silhouette overlap 96.0% |
| Features | "match what GoM has" (user): GoM's Glock 17 / M92FS set: animated slide, Beretta mount + pistol sights (PL4, PM2, PS1), GoM's two pistol lights on the underbarrel rail (LP; TL, a flashlight in a clamp as pistols carried them before rails) and its three pistol lasers (none from 2026-10-16 until 2026-11-13, user: all our pistols take a laser), muzzle mount device + suppressor |
| Magazines | 20 (standard) and 30 (extended, sticks out of the grip) |
| Suppressor | its own "SFN-57 Suppressor" (Gemtech's can for the Five-seveN; about 33 x 170 mm, approximate; weight 0.8 like GoM's P45, the pistol can of the same size: GoM's pistol cans weigh 0.8-1.2), on the 5.7x28mm mount device it shares with the P90 (drawn on the pistol as a threaded-barrel adapter of its own, not the P90's flash hider clamp) (user, 2026-10-16: one suppressor per gun, the mount can be shared; the P90's is now just "SP90 Suppressor", no calibre in either name; the MP7's name unchanged) |
| Damage | 0.6-1.0 (GoM: Glock 0.4-0.9, M92FS 0.5-1.0), pierces 2 with SS190, light recoil (HitChance 57, RecoilDelay 9) |
| Sound (realistic model) | 148 / 42 |
| Reload | Gunworks' default handgun reload, as GoM's pistols |
| Carried | holster |
| Spawns | GoM's police and SWAT handgun spawners; in survivor and bandit zombies' late bags (with a magazine and a box); never in civilian homes (user, 2026-10-17: GoM's Anachronistic spawner goes into vanilla's late survivor safehouses in homes, so it is not used); the 30-round magazine 5% on found guns |

Names: gun `MarzGuns.FIVESEVEN`; models `FIVESEVEN`, `FIVESEVEN_SLIDE`; magazines `57x28Magazine20_FIVESEVEN`,
`57x28Magazine30_FIVESEVEN` ("Five-SeveN 20Rds 5.7x28mm Magazine", "Five-SeveN 30Rds 5.7x28mm Extended Magazine");
files models_X/weapons/firearms/GunsOfTienPost93_FIVESEVEN.fbx, models_X/weapons/magazines/
GunsOfTienPost93_FIVESEVEN_magazines.fbx, suppressor `FIVESEVEN_Suppressor` and the mount device's
pistol look `FIVESEVEN_Muzzle_Mount_Device` (a model only) in models_X/weapons/parts/GunsOfTienPost93_FIVESEVEN_parts.fbx; textures FIVESEVEN.png (256) and one per magazine and the
suppressor (128).

## H&K UCP Prototype (user, 2026-10-17)

H&K's 4.6x30mm companion pistol to the MP7 (also called P46; "Universal" or "Ultimate Combat Pistol"): prototypes from
about 2004, cancelled July 2009, never sold. The only other real 4.6x30mm design besides the MP7 (a 4.6 B&T MP9 was
only mentioned as planned). Item `GunsOfTienPost93.UCP`, shown as **"UCP Prototype"** (user).

| | H&K UCP |
|---|---|
| Real (published, prototype) | 200 mm, 130 mm barrel, 850 g, 20 rounds, 695 m/s |
| Model | traced from a side photo of the about-2004 prototype (guns.fandom.com, 550 px, rights unclear: a reference only, not in the repo), 0.72 scale, GoM's pistol conventions like the Five-seveN; silhouette overlap 97.3%; the right side (not in the photo) gets the ejection port and mirrored ambidextrous controls |
| Optics | none built in: GoM's Beretta Mounting Rail first, then its pistol sights (PL-4, PM-2, PS1), as on the Five-seveN (user: "it needs mounting for optics") |
| Lights | GoM's two pistol lights (LP, TL) and three pistol lasers, as the Five-seveN |
| Suppressor | the MP7's Rotex-II on the MP7's mount device (user: "use the MP7 suppressor"); the mount is drawn on the UCP as a threaded-barrel adapter (`UCP_Muzzle_Mount_Device`) |
| Magazines | `46x30Magazine20_UCP`, "UCP 20Rds 4.6x30mm Magazine", and a small drum `46x30Magazine40_UCP`, "UCP 40Rds Drum 4.6x30mm Magazine" (user, 2026-10-17: the UCP keeps its own magazines, since nothing shows it took the MP7's; a straight and then a curved long 40 were tried first): built like the MP7's 60 drum, facing front and back under the grip, 68 mm across and 50 mm deep, weight 0.2 (GoM's pistol drums: M92FS 50 0.25, M93R 60 0.2), 5% on found UCPs and not in the spawner's magazines (as the Five-seveN's 30); both in the 4.6x30mm family (DM11, Subsonic) |
| Damage | 0.55-0.95 (a little below the Five-seveN: DM11 1.6 g at 695 m/s against SS190 2.0 g at about 650), pierces 2 with DM11 like the MP7 |
| Sound (realistic model) | 125 / 36 |
| Weight | 0.85 (GoM's USP and M92FS weigh about their real kilograms; the Five-seveN 0.6) |
| Spawns | as the Five-seveN (user, 2026-10-17: "treat it like any other gun", not rare): GoM's police and SWAT handgun spawners (4 magazines, 4 boxes; the 20-round on 50% of found guns, the drum on 5%), the drum in GoM's high-capacity magazine spawner, and survivor and bandit zombies' late bags (with a magazine and a box); never in civilian homes |

Files: models_X/weapons/firearms/GunsOfTienPost93_UCP.fbx (`UCP_BODY`, `UCP_SLIDE`), magazines/GunsOfTienPost93_UCP_magazines.fbx,
parts/GunsOfTienPost93_UCP_parts.fbx (`UCP_Muzzle_Mount_Device`); textures UCP.png (256), 46x30Magazine20/40_UCP.png
and UCP_Muzzle_Mount_Device.png (128). Rebuild: `build_ucp.py` → `render_ucp.py` → `make_ucp_art.py --renders DIR [--photo
REFERENCE]` → `gen_post93_guns.py`; outline: `trace_outline.py` into ucp_reference_outline.json.

## Weights (user, 2026-10-17: GoM's standard for our items too)

Suppressors 0.8-1.2 whatever their size (GoM), matched by size: Rotex-II 0.8, SFN-57 0.8 (GoM's P45), SP90 0.9 (GoM's
NDR); every mount device 0.5. Magazines: MP7 20 / 30 / 40 / 60 drum 0.08 / 0.18 / 0.2 / 0.22 (GoM's MP5 20 / 30 / 60),
P90 50 0.25, pistol standard 0.05, the Five-seveN's 30 and the UCP's drum 0.2. Guns by GoM's weight-to-real ratios:
MP7 1.5, P90 2.0 (its SMGs ~0.78 of their kilograms), Five-seveN 0.6, UCP 0.85 (its USP / M92FS ~1.0).

## Loot, matched to GoM (user, 2026-10-17)

Every item spawns the way GoM's own item of the same kind does: guns through GoM's spawners (with magazines and boxes),
high-capacity magazines also loose in GoM's tactical high-cap spawner, suppressors and mount devices in its suppressor
and muzzle device spawners (mount devices also among GoM's replacements for vanilla's Improved Choke Tube), boxes and
cartons beside vanilla's boxes and cartons, Ammo Maker parts and their boxes
through Ammo Maker's own loot (every active part). Not spawning, as GoM's own: crates (packed from 4 cartons), and the
cartons of calibres vanilla lacks (GoM's 7.62x39 / 9x39 cartons never spawn, so ours of those don't either); loose
rounds come from boxes; and every special load (4.6x30mm Subsonic, 5.7x28mm SB193 and SS197SR, and all of the main
mod's rounds), since GoM never spawns its own special loads: only the standard 4.6x30mm DM11 and 5.7x28mm SS190 boxes
and cartons are loot. The Five-seveN, the UCP and their ammunition never spawn in civilian homes.

### Into GoM's spawners, new places only where GoM has none (user, 2026-11-21)

GoM's spawner picks one alternative **evenly**, so an alternative added to a GoM spawner adds no guns, it shares
that spawner's spawns. By 2026-11-20 most Post-93 guns sat in GoM's `World_Anachronistic_Spawner` (21
alternatives, placed only in `FirearmWeapons_Late`, `SafehouseBin_Late`, `SurvivorBag_Late`, `BanditBag_Late`, on no
zombie), so they were rare and only found late. The 3.18.0 build first gave them five spawners of their own placed
where GoM's spawner of the same kind is, which only doubled the gun rolls in those places (user: "why duplicate a
spawner when a GoM spawner is in the same place already"; then "add spawners to places where we think it can be
applicable, AND if GoM doesn't add a spawner to"). So each gun joins the GoM spawner of its kind, packed as that
spawner packs its own guns (`Loot.lua` `GUNS`):

| GoM spawner | Post-93 guns | Packing |
|---|---|---|
| `Zombie_Police_SMG_Spawner` | MP7s, P90 TR, UMP45, UMP9, Vector .45, Vector 9mm, AUG Para | 4 magazines, 4 boxes |
| `Zombie_Police_Rifle_Spawner` (SWAT zombies' back slot) | HK416, SCAR-L | 4, 4 |
| `World_` / `Zombie_Army_Rifle_Spawner` | SCAR-L, SCAR-H, HK416, HK417s, Mk 11 | 6, 6 / 4, 4 |
| `World_Import_Rifle_Spawner` | MDRx .223 / .308, AUG A3, AUG HBAR (beside the main mod's AUG A1: user, "in line with AUG family"), PS90, Vector CRB, HK416 .22 | 3-6, 3-6 |
| `World_Import_Pistol_Spawner` | Five-seveN, Vector SDP | 3-6, 3-6 |
| `Zombie_Police_` / `Zombie_SWAT_Handgun_Spawner` | Five-seveN, UCP | 4, 4 |
| `World_Russian_Rifle_Spawner` | Groza-1 / GL, Groza-2, Groza-4, SV-98, SV-99 | 6, 6 |
| `Zombie_Mercenary_Rifles_Spawner` (Undead Survivors) | the Grozas | 2-4, 4-8 |
| `Zombie_Mercenary_Sniper_Spawner` (Undead Survivors) | SV-98, SV-99 | 3-6, 6-10 |

New placements put GoM's own spawners where GoM has none of that kind and the guns belong (`Loot.lua` `PLACES`):
`SWATStorageGuns` (GoM puts only part spawners there; its guns there come from vanilla's replaced pistols, M16s,
SPAS-12 and M24) gets the police SMG spawner (10, GoM's police shotgun weight in `PoliceStorageGuns`) and the police
rifle spawner (6, GoM's police SMG weight on a SWAT van's rear seat). Vanilla has `SWATStorageGuns` only in
`policeswat` rooms, so police stations' `PoliceStorageGuns` (`policegunstorage`, `policestorage`, the captain's
office; `security` rooms share the list) get the police rifle spawner (6) too (user: "make the area wider"),
under GoM's police shotgun there (10).

More places where reality puts these guns (user, 2026-11-21: "for lore accuracy, implement them"):

| Where | What | Why |
|---|---|---|
| Police car trunks (`PoliceTruckBed` 6) and rear seats (`PoliceSeatRear` 4) | GoM's police rifle spawner | Patrol rifles in the trunk became standard after 1997; GoM only puts shotguns there (10 / 6) |
| Police zombies' back slot `shotgunPolice` (Police, PoliceState, PoliceRiot, Sheriff_Deputy, PrivateMilitia) | GoM's police rifle spawner | The same, on the officers |
| GoM's army sniper spawner (`Zombie_Army_SemiRifle_Spawner`, Ghillie zombies) | Mk 11, HK417 Marksman (4 magazines, 4 boxes) | The Mk 11 was the US Army's and SOCOM's marksman rifle |
| Survivalist zombies' `meleeInBackBag`, `_Mid`, `_Late` slots (the only gun slots their outfits use; vanilla commented `gunOnBackBagSurvivalist` out) | GoM's import rifle spawner | Preppers buy these rifles |
| Ordinary pawn shops (`PawnShopGuns` 3) | GoM's import rifle spawner | As GoM's `PawnShopGunsSpecial` |

Sandbox **Extend Loot Areas** (`GunsOfTien.ExtendLootAreas`, main mod's page, off by default; user: "lore
inaccuracies but still viable"; the zombie outfits and GoM's spawners in new places moved to the main mod's
`server/GunsOfTien/ExtendLootAreas.lua` when the user asked to "expose ALL guns", GoM's included): armed officers (user: "we do notice officers don't have guns on them"; the Police,
PoliceState, PoliceRiot, Police_SWAT and Sheriff_Deputy custom weapon lists' `chance` 40 / 50 / 60 / 60 / 50 set to
100, so a Police zombie carries a handgun about 65% of the time and some gun about 88%, vanilla about 19% / 28%; riot
police and SWAT always), armed soldiers (vanilla has no custom list for the army outfits, so they take the
generic path: one roll at Chance of Attached Weapon, 6% in the presets, then one slot among every generic one and
theirs, about 1 soldier in 55 with a gun; custom lists that always roll are made for ArmyCamoGreen / ArmyCamoDesert
with two of rifle / holster / belt / bedroll, some gun about 88%, the rifle about 55%, and Ghillie with all three of
rifle / belt / bedroll; the generic knives no longer come with them; a list another mod made is left alone), armed bandits (vanilla commented the holster out of the plain
Bandit's list: Bandit / Early / Mid / Late carry a gun about 6 / 20 / 39 / 48% of the time; their lists always roll
and get both handgun holsters and the criminals' back rifle slot `gunOnBackCrime`, whose outfit list gets the bandits
while the option is on: about 45 / 74 / 93 / 98%), armed hunters and park rangers (generic in vanilla, about 2%:
custom lists rolling at 90, hunters two of back rifle / ranger holster / shoulder holster, rangers one of ranger
holster / police long gun; about 90%), survivalists and private militia (lists always roll; vanilla's holster outfit
lists name only the early survivalists, so the mid / late names are added while the option is on: early about 77%,
mid and late always, militia about 94%; vanilla 25 / 8 / 6 / 34%), regular police with SMGs (GoM's police SMG spawner in `PoliceStorageGuns` 3,
`PoliceTruckBed` 4, `PoliceSeatRear` 3 and the `shotgunPolice` slot), criminals with the Grozas, UMP45 and Vector 9mm
(GoM's crime rifle spawner: bank robbers, bandit bags, stashes, special pawn shops), survivalists with the SCAR-L,
HK416 and Groza-1 (its survivalist rifle spawner: survivor bags, survivalists' vehicles), civilians with the
Five-seveN and Vector SDP (its civilian handgun spawner: civilian holsters, homes, pawn shops, stashes, pistol cases),
and the civilian rifles among GoM's replacements for vanilla's `Base.JS14_Rifle` (wherever vanilla spawns it, homes
included; only with GoM's VanillaWeaponReplacement). Rare guns (user: "some guns are still rare and hard to find. Like Vector
.45"): scripts/loot/audit.py scores every gun (containers: rolls x weight x share summed over lists; zombies: chance
per outfit); under the option the main mod splits GoM alternatives that share a slot among several guns, raises
the weights of spawners whose guns sat below the median (RARE_WEIGHTS, up to 3.8x for the police SMGs) and gives
the zombie-rare families more back slots, so no gun is below the old median in containers (the Vector .45 went
from 11 to 42) and every gun reaches zombies. Considered and left out even there: garages (GoM's hunting and
surplus rifles cover them), prison armouries, security guards, officers' personal lockers.

Reality: the UCP was never sold, so it is police and SWAT only. GoM's Anachronistic spawner gets nothing: its G36 /
G36C, Benelli M4, AA-12, Rhino and MP-412 REX are alone in it again. The main mod's guns (1993 and older) were
already in GoM's spawners.

## FN SCAR-L and SCAR-H (user, 2026-10-20; built)

FN's SOCOM rifles (SCAR program 2004, Mk 16 / Mk 17 fielded about 2009), both in **FDE** (tan): the SCAR-L in its
standard version (Mk 16 STD, 13.8"), the SCAR-H with the **long barrel** (Mk 17 LB, 20"; user, 2026-10-20), select fire
with the standard side-folding stock (the user chose the LB over the TPRS of their photo). No new rounds: both use GoM's
existing families. Modelled from the user's two left-side photos (a SCAR-H TPRS, a licensed SCAR-L CQC replica; neither
kept in the repo), see CLAUDE.md "FN SCAR-L and SCAR-H".

| | `GunsOfTienPost93.SCARL` "FN SCAR-L Assault Rifle" | `GunsOfTienPost93.SCARH` "FN SCAR-H Battle Rifle" |
|---|---|---|
| Real | 5.56x45, 351 mm (13.8") barrel, 3.3 kg | 7.62x51, 508 mm (20") barrel, about 3.9 kg |
| Family | `5.56x45mm`: GoM's 5.56 (and its AP / HP / [+P] / Subsonic), .223, `Base.556Bullets` | `7.62x51mm`: GoM's 7.62x51, .308, our .308 Soft Point, `Base.308Bullets` |
| Magazines | GoM's STANAG magazines (20 to 150), its "STANAG" profile | FN's `762x51Magazine20_SCARH` / `10_SCARH` (0.2 / 0.12) and ProMag's 50-round drum `762x51Magazine50_SCARH` (0.5; user, 2026-10-20) |
| Muzzle | GoM's AR mount device, MKI / NDR suppressors, LR2 compensator, LX flash hider, Trix42 muzzle brake | `SCARH_Muzzle_Mount_Device` + `SCARH_Suppressor` "SOCOM762-RC Suppressor (7.62x51mm Weapons)" (SureFire's 1.5" can USSOCOM adopted in 2017; FN made none for the SCAR-H and none is documented on the Mk 17; user, 2026-10-20; GoM's rifle suppressor stats, weight 1.2) |
| Stats | GoM's M4A1 (1.0-1.4), HitChance 52, RecoilDelay 12, condition 1 in 250, 625 rpm | GoM's FAL (1.3-1.8, range 60), Aimingtime 50 (FAL 65), condition 1 in 240, 600 rpm, default Single |
| Sound (realistic model) | 196 / 56 (M16 events) | 216 / 62 (FAL's M14 events) |
| Reload | Gunworks' default, as GoM's M4A1 | GoM's FAL clips (animId "fal_rifle", "FAL" before GoM's 2026-10-23 update) |
| Weight | 3.3 | 3.9 |

Both: held as rifles (two hands, back slot), Auto / Single, the charging handle on the left reciprocates (GoM's
Bolt_Fired swap), one shared side-folding stock (`SCAR_Integrated_Stock_Folded / _Deployed`, GoM's G36 stock stats:
HitChance x1.15, AimingTime x0.85), folding to the right; four integral rails (`SCAR_Integrated_Rail_Up / Down / Left /
Right`) for GoM's optics, foregrips, bipods, lights and lasers; no bayonet (no lug); ejection to the right (Hot Brass:
GoM's M4A1 / FAL values). Loot (user, 2026-10-20: military, the MP7's way): an alternative each in GoM's army rifle
spawners, packed as GoM's own there: `World_Army_Rifle_Spawner` (M16 family, M14, M24 + the two SCARs, so a SCAR is 2
in 5 of its kits; army storage, army truck beds, army ALICE packs, the old bunker's storage, `RifleCase3`, late civilian
gun finds; up to 6 magazines and 6 boxes) and `Zombie_Army_Rifle_Spawner` (M16 family, M14, M60 + the SCARs: the rifle
on army zombies' backs; up to 4 and 4). Not in GoM's Anachronistic spawner (civilian late safehouses and bags). A
spawner of our own (`World_SCAR_Spawner`, inserted GoM's way in army storage, truck beds and ALICE packs at a quarter
of the army rifle's weight) was built and dropped the same day for this. The suppressor and mount device in GoM's
suppressor and muzzle device spawners.

**SCAR-H 50-round drum** (user, 2026-10-20): FN never made more than 20 (10 and 20, steel then polymer); the only real
larger one found is ProMag's DRM-A41, a 50-round polymer drum for the civilian SCAR 17S (black or FDE; retailer
listings, not ProMag's own page; no 30 or 40 exists outside airsoft). Built in FDE like the gun: a feed tower like
the 20-round body into one round drum facing front and back (its axis along the barrel, as the MP7's drum; the
first build faced the sides, corrected by the user), winding knob on the front face, ~144 mm across and 84 mm
thick (approximate: no published drawing), "50" moulded under the hub. Named "SCAR-H 50Rds Drum 7.62x51mm
Magazine" (as the MP7's 60 drum). Spawns on 2 % of found SCAR-Hs (the MP7 drum's chance) and with up to two boxes
in GoM's high-capacity tactical magazine spawner, as our other drums.

## H&K UMP45 and UMP9 (user, 2026-10-22; built)

H&K's polymer SMG (1999), the MP5's cheaper successor. One body for every calibre: changing calibre means a new
barrel, bolt and magazine, and the magazine is the only outside difference (the UMP9's is curved). Two separate guns
on one model, no conversion recipe (user, 2026-10-22: "different guns would suffice"; Gunworks could do it with a
part-registered magazine profile, `Magazine.RegisterWeaponPartWithProfile`, but stats, sound and name would have to
follow the part in our own code). No UMP40: neither GoM nor Gunworks has a .40 S&W round (Ammo Maker's `40SW` type
waits unused), and the user chose not to add one (2026-10-22). No new rounds: GoM's 9mm and .45 families (with the
main mod's 9mm 147gr / Hollow Point / [+P+] and .45 Hollow Point / [+P]).

| | `GunsOfTienPost93.UMP45` "UMP45 Submachine Gun" | `GunsOfTienPost93.UMP9` "UMP9 Submachine Gun" |
|---|---|---|
| Real | .45 ACP, 200 mm barrel, about 2.5 kg empty | 9x19, 200 mm barrel, about 2.3 kg empty |
| Magazines | H&K's 10, 20 and 25-round straight (user, 2026-10-22) | 30-round curved |
| Rate of fire (real 600-700 / 600-750) | 600 rpm, more spread than GoM's MP5 (0.1 / 1.5), e.g. 0.18 / 2.2 | 700 rpm, close to the MP5's, e.g. 0.11 / 1.6 |
| Damage | a step above GoM's MP5, about 1.1-1.8 (user, 2026-10-22: the .45 hits harder, for its slower fire, recoil and smaller magazine) | GoM's MP5, 1.0-1.6 |
| Sound | the realistic model (`sound_model.py`), .45 quieter than 9mm | same |

Both: held as rifles (two hands, back slot), **Auto / 2-round burst / Single** (user, 2026-10-22; Gunworks
`burstCount = 2`, `FireModePossibilities = Auto/Burst/Single` as one GoM gun already has), the **UMP45 takes GoM's .45
Muzzle Mounting Device and P45 Suppressor** as GoM's MAC-10, M1911 and USP do (user, 2026-10-22, replacing a first
"no suppressor, like GoM's MP5"; the real UMP's barrel is threaded for one), the **UMP9 none** (GoM's 9mm suppressors,
M&P and Shh9 on its Pistol mount, fit its pistols only; it takes the main mod's AWC Mk9 on its 9x19mm SMG mount
device instead, added the same day), no other muzzle device, black, one shared stock folding to the right
(`UMP_Integrated_Stock_Folded / _Deployed`, GoM's G36C stock stats and spread modifier), four integral rails
(`UMP_Integrated_Rail_Up / Down / Left / Right`: receiver top, handguard sides and bottom) for GoM's optics,
foregrips, lights and lasers, ejection to the right, Hot Brass as GoM's MP5. Model at GoM's SMG ratio (0.72).

Reload (user, 2026-10-22): GoM's MP5 clips (animId "MP5", its durations). Loot (user, 2026-10-22: the MP7 / P90
route): an alternative each in GoM's `World_Anachronistic_Spawner` and `Zombie_Police_SMG_Spawner`, packed as the MP7's
(gun + the standard magazine + its box: UMP45 25, UMP9 30, GoM's MP5 kit carries its standard 30 likewise).
Magazines on a found gun (user: "base your decisions on how GoM handles it"): GoM's MP5 rolls 20:30, 25:20, 30:5
(shortest likeliest), its single-magazine guns 50 (AS VAL, M14, Glock), so the UMP45 10:30, 20:20, 25:5 and the UMP9
30:50. Reference photos (user, 2026-10-22, kept out of the repo like the SCAR's): H&K's product photo of a UMP9,
left side, stock deployed, 30-round magazine (marked 9x19); a third-party 3D render of a UMP .45, right side
(muzzle right), stock deployed, 25-round magazine (for the right side: stock hinge, ejection port, selector).
Built 2026-10-22: build notes in CLAUDE.md "H&K UMP45 and UMP9". Stats as GoM's MP5 for the UMP9 (1.0-1.6, HitChance 50,
RecoilDelay 15, range 30), the UMP45 1.1-1.8, HitChance 48, RecoilDelay 17, range 28, crit 25; weights 1.8 / 1.9 (GoM's
SMG ratio ~0.78 of 2.3 / 2.5 kg); magazines 0.18 (UMP9 30), 0.15 / 0.1 / 0.05 (UMP45 25 / 20 / 10); sound 96 / 28 and
70 / 20 (the realistic model, 200 mm barrel). The .45 magazines are named in GoM's style for its G36's: "UMP45 25Rds .45
ACP Translucent Magazine".

## Steyr AUG A3, AUG Para and AUG HBAR (user, 2026-10-28; built, not played in game yet)

Three more AUGs beside the main mod's A1 (docs/design.md 4g), all on the **A3 receiver** (2005: the A1's cast scope
and carry handle replaced by a Picatinny rail), so all in Post-93. The user's reasons: the A3 is post-1993 by itself;
the Para "should be the same as the A3 era" (the 1988 Para on the A1 receiver would belong in the main mod); the HBAR
is "the AK-AUG" (spartanat's name for Steyr's 7.62x39 AUG, shown at Enforce Tac 2025 as a rifle and a stock + barrel
conversion) with the heavy barrel and its integrated bipod. No 7.62x39 HBAR was found in any source (the 621 mm HBAR
barrel is sold in 5.56 only); the user: "it's not a prototype but a possible setup" (the AUG changes calibre by its
barrel and stock), so no "Prototype" in the name.

| | `GunsOfTienPost93.AUGA3` "Steyr AUG A3 Assault Rifle" | `GunsOfTienPost93.AUGPARA` "Steyr AUG Para Submachine Gun" | `GunsOfTienPost93.AUGHBAR` "Steyr AUG HBAR Light Machine Gun" |
|---|---|---|---|
| Real | 5.56x45, 508 mm barrel, 790 mm, 3.6 kg, 680-750 rpm | 9x19, 420 mm barrel, about 665 mm, 3.3 kg, 650-720 rpm, fires from a closed bolt | 7.62x39 on the 621 mm heavy barrel (a possible setup), about 900 mm, about 4.9 kg (the 5.56 HBAR's), 680 rpm (the HBAR's; no figure is published for the 7.62x39 AUG) |
| Family | GoM's 5.56x45mm (its loads, .223), as the A1 | GoM's 9x19mm (its loads, the main mod's 147gr / Hollow Point / [+P+]) | GoM's 7.62x39mm |
| Magazines | the A1's `GunsOfTien.556x45Magazine30_AUG` / `42_AUG` (main mod), profile "5.56x45mm AUG": the standard stock (user, 2026-10-28; the A3 NATO stock's STANAG well was the other choice) | Steyr's 25 and 32-round 9mm (MPi 69 pattern, straight) in the AUG well through an adapter drawn as part of the body: `9x19Magazine25_AUG` / `9x19Magazine32_AUG` (user, 2026-10-28) | Steyr's own: `762x39Magazine30_AUG`, translucent smoke polymer with the AUG's waffle, curved like an AK magazine (TFB's Enforce Tac 2025 video; a retailer lists "Steyr Arms AUG 7.62x39mm 30 Round Magazine"; no longer 7.62x39mm AUG magazine exists). GoM's AK magazines do not fit (user, 2026-10-28). And `762x39Magazine50_AUG` (user, 2026-10-28), the LMG's long box: the 30's curve carried on to 251 mm, wide as a coffin (50 mm across against the 30's 34, the rounds four abreast as in SureFire's high-capacity magazines) from the well to the base plate ("thick all the way"); its base hangs about 5 cm under the deployed bipod's feet, as an RPK's long magazines do. C-Mag style drums (a 150 twin and a one-sided 75; Beta sold a 100-round C-Mag for the AUG / A3 in 5.56) were built and dropped for it |
| Muzzle | GoM's AR muzzle family as the SCAR-L and M16s (user, 2026-10-28): AR Muzzle Mount Device, MKI / NDR suppressors, LR2 compensator, LX flash hider, Trix42 muzzle brake; a `canon` point at the muzzle | the main mod's 9x19mm SMG mount device + AWC Mk9, as the UMP9 (user, 2026-10-28) | none (no 7.62x39 can or device in GoM; user, 2026-10-28); its muzzle brake is part of the barrel mesh |
| Under the barrel | the folding grip (on every AUG the grip belongs to the barrel) | the folding grip (seen in the Para photo) | the folding grip **and** a folding bipod (sold as "AUG barrel, green grip, with bipod") |

All three:
- **Rails** (user, 2026-10-28): the A3's short top rail on the receiver (user: "standard short one", not the A3 M1
  Long Rail) and the A3 SF's right-side rail, both integral: hidden required parts `AUG_Integrated_Rail_Up` (GoM's
  optics) and `AUG_Integrated_Rail_Right` (GoM's lasers), one pair shared by the three guns. **No left rail from the
  factory** (the charging handle runs in a slot along the receiver's left), so the left side takes **GoM's own
  `MarzGuns.Picatinny_Rail_Left` as a removable upgrade** (GoM's lights; Corvus Defensio sells such a rail for either
  side), the guns appended to its MountOn and drawn with **our own short model** `GunsOfTien.AUG_RAIL_LEFT` (in the main
  mod since 2026-10-30, scripts/build_rails.py, when the A1 took it with a right one; the item's
  `ModelWeaponPart` names the model, as the UCP draws the MP7's mount device): 4 crossbars, 41 mm, on the receiver's
  front-left at L 256-297, centred H 129.5, under the charging handle's path (H 140 up, L 255-382) and ahead of the
  stock's shell and the trigger frame (L 298). GoM's own model (125 mm long, 25 mm across) ran into the handle there
  (A3 review renders, 2026-10-28; user: "can't we shorten the rail?"); a barrel clamp was tried in between.
  **No bottom rail** (user,
  2026-10-28: the folding grip is underneath, and an optional `Picatinny_Rail_Down` was dropped). GoM ties each rail
  side to a kind of part: Up optics, Down foregrips and bipods, Left lights, Right lasers.
- **Folding grip**: the A1's (`GunsOfTien.AUG_Integrated_Foregrip_Folded / _Deployed`, its fold code in the main mod's
  Foregrip.lua), drawn at each gun's own `foregrip_*` points. Its display name says "AUG A1"; drop the A1 for all four.
- **Held and reloaded** as the A1: the bullpup stance (grip animId `GunsOfTien_CompactBullpup`) and the AUG's bullpup
  reload (`GunsOfTienCompactBullpupAUG`), no new animation (CLAUDE.md "Animations are generic"); each gun's magazine
  point at the A1's lips, so the Para's straight 9mm and the HBAR's curved 7.62 sit in the same place. Charging handle
  on the left, non-reciprocating as the A1's: forward when firing, back only with the rack; the bolt carrier in the
  ejection port takes GoM's Bolt_Lock / Bolt_Fired swap (every AUG draws the A1's `AUG_BOLT`). Back slot, Auto / Single.
- **HBAR bipod**: integrated, folded on a found gun, through Gunworks' `FoldingBipod` registry as GoM's M60 / BAR / M24
  and the main mod's M249 (`AUGHBAR_Integrated_Bipod_Folded / _Deployed`), beside the grip's own fold.
- **Finish**: the A3 Steyr green with the black receiver and rail (the Interpolitex photo's green gun, the A3 SF), the
  HBAR the same (the green 7.62x39 gun of TFB's video), the **Para sand** (user, 2026-10-28), receiver black.
- **Stats** (user, 2026-10-28: "check reviews if they are better or not, and balance it around the real rate of
  fire"). The rate sets the Gunworks `RateOfFire` entry and the spread growth (this mod's and GoM's guns: slower guns
  spread less per shot fired), the reviews move accuracy, handling and jams against the gun each is measured from.
  | | AUG A3 | AUG Para | AUG HBAR |
  |---|---|---|---|
  | Measured from | the A1 (same barrel, round and rate) | GoM's MP5 (800 rpm, 0.1 / 1.5, 1.0-1.6, HitChance 50, Aimingtime 40, RecoilDelay 15, range 30) and Post-93's UMP9 (700, 0.11 / 1.6) | GoM's AK-47 (650 rpm, 0.3 / 3.5, 1.5-1.8, HitChance 50, Aimingtime 60, RecoilDelay 15, range 50, jam 0.5) |
  | Reviews | A3 M1 reviews: reliable (2 stoppages in 600 rounds, none in 500 over five loads), 2-3 MOA held back by a heavy factory trigger (~9.5 lb); nothing better or worse than the A1 | no independent range test found; Steyr's and reference sheets credit the long barrel (higher velocity than usual for 9mm) and the closed bolt (nothing moves before the shot) with accuracy above other 9mm SMGs; heavy for a 9mm | no review of the 7.62x39 AUG exists yet; the HBAR was made for sustained automatic fire "without loss of accuracy" (its heavy barrel); the conversion's gas system is new |
  | Rate, spread | 700, 0.12 / 2.5 (the A1's) | 685 (650-720), 0.09 / 1.4: slower than the MP5 and steadier (3.3 kg, closed bolt) | 680, 0.2 / 2.8: a little faster than the AK-47 but the heavy barrel and 1.4 kg more hold it far tighter; looser than the 5.56 A1 for the bigger round |
  | Damage | 1.0-1.8 (the A1's) | 1.0-1.7 (the MP5's, + 0.1 for the 420 mm barrel's velocity) | 1.6-1.9 (the AK-47's + 0.1 for 621 mm against its 415) |
  | HitChance, aim, recoil | 45, 45, 15 (the A1's; no gain: same trigger) | 52, 40, 13 (closed bolt, heavy gun, mild 9mm) | 55, 65, 13 (heavier and longer: more accurate, slower to raise; recoil soaked by the weight) |
  | Range, crit | 50, 25 | 35, 20 | 60 (GoM's M60), 25 |
  | Jam, wear | 0.8, 1 in 200 (the A1's; the reviews agree) | 0.8, 1 in 200 | 0.8 (the AUG's, not the AK's 0.5: a new gas system), 1 in 220 (heavy barrel) |
  | Weight | 3.6 | 3.3 (the AUG family keeps real weights, as GoM's FAMAS) | 4.9 |
  Sounds from `sound_model.py`: the A3 175 / 50 (the A1's), the Para 77 / 22 (9mm from 16.5"), the HBAR 155 / 44
  (7.62x39 from 24.4"); the A1's M16 handling sounds, the shot of the round (GoM's MP5 `M9Shoot`, its AK-47's
  `JS14Shoot`). The HBAR's bipod: GoM's rail bipod (deployed Aiming Time x1.1, Hit and Crit x1.15, auto spread
  x0.65), not the M249's M60 numbers (a 7.5 kg belt-fed gun).
- **Loot** (user's "go", 2026-10-28): GoM's routes as the other Post-93 guns: the A3 in GoM's Anachronistic
  spawner (the US A3 M1 is a civilian rifle; the A1's 30s and .223 boxes), the Para there and in its police SMG
  spawner (the UMPs' route), the HBAR in its two army rifle spawners (the SCARs' route); the HBAR's 50 also loose
  in GoM's World_HighCap_Russian_Magazine_Spawner beside its 7.62x39 75. On a found gun: the A3 the A1's 30 at 30%
  and 42 at 5%, the Para 25 / 32 at 30 / 20%, the HBAR 30 / 50 at 50 / 5%, GoM's optics and lasers at its rifles'
  chances, lights with GoM's left rail.
- Built: models scripts/post93/build_aug3.py, review renders render_aug3.py, icons and the preview
  (docs/aug3_preview.png) make_aug3_art.py, scripts gen_post93_guns.py `augs()`, registries
  shared/GunsOfTienPost93/AUG.lua (CLAUDE.md "Steyr AUG A3, Para and HBAR").

References (kept out of the repo in `references/aug_variants`): Commons "Interpolitex 2011 (405-9)" (Vitaly V. Kuzmin,
CC BY-SA 4.0, 2250 px: two A3s, right side, one green with the short top rail, one black with the right-side rail);
Commons "Steyr-AUG-A3-SF" (CC BY-SA 4.0, 650 px, left side, muzzle left); Commons "AUG 9mm 03" (Steyr Mannlicher,
CC BY 2.0, 550 px: the 1988 Para, left side: barrel, straight magazine, magazine-well adapter, grip); TFB's video
thumbnail of the 7.62x39 AUG (1280 px, right side; rights unclear, a reference only, as the UCP's photo). No usable
HBAR photo: its barrel and bipod are built from the published numbers on the A3's receiver.

## KRISS Vector .45 and 9mm (user, 2026-10-30; built, not played in game yet)

KRISS's Super V submachine gun, Gen II SMG with the 5.5" barrel: the .45 ACP gun (2006) and the 9mm (2011), two guns on
one model as the UMPs. Finish (user, 2026-10-30: "Let's not use black ... flat earth and sand. 9mm takes sand"): the
**.45 flat dark earth, the 9mm sand**; rails, handle, magazines and the butt pad black.

| | `GunsOfTienPost93.VECTOR45` "Vector .45 Submachine Gun" | `GunsOfTienPost93.VECTOR9` "Vector 9mm Submachine Gun" |
|---|---|---|
| Magazines | the main mod's Glock 21 13 (standard) and KRISS's MagEx2 30 (`45Magazine30_GLOCK21`, ours, "Glock-21 30Rds .45 ACP Extended Magazine") | GoM's Glock 17 17 (standard), Glock's 33 (`9x19Magazine33_GLOCK`) and KRISS's MagEx2 40 (`9x19Magazine40_GLOCK`), ours, "Glock-17 33Rds / 40Rds 9x19mm Extended Magazine" |
| Rate of fire (real ~1200) | 1200 rpm, two-round burst, spread 0.10 / 1.3 | 1200 rpm, two-round burst, spread 0.08 / 1.1 |
| Damage | 1.0-1.6 (a little under the UMP45's 1.1-1.8: 5.5" against 7.9"), crit 22, stop 2.5 | 0.9-1.4 (under the UMP9's 1.0-1.6), crit 20, stop 2.0 |
| Handling | HitChance 52, Aimingtime 35, RecoilDelay 12 (UMP45 48 / 40 / 17) | 52 / 35 / 11 (UMP9 50 / 40 / 15) |
| Sound (sound_model.py, 5.5") | 78 / 22, GoM's M1911 shot | 107 / 31, GoM's MP5 9mm shot |
| Muzzle | GoM's .45 mount device and P45 (the UMP45's) | the main mod's 9x19mm SMG mount device and Mk9 (the UMP9's) |

Names without the maker (user, 2026-11-01: "drop KRISS in the name"), as GoM's "MP5 Submachine Gun". **The .45 is
held as a rifle** (two hands, GoM's MP5 reload: the well ahead of the trigger and the handle on the front left, as on
the MP5); **the 9mm like a pistol** (user, 2026-11-01), as the MP7s and the P90: one hand when not aiming, Handgun
swing, GoM's MP5K reload ("handgun2"), its model turned upside down, still on the back slot (never a holster).

Both: weight 2.1 / 2.0 (2.7 kg x GoM's SMG ratio), the back slot, **Auto / 2-round burst / Single**, the bolt
in the ejection port (right) through GoM's Bolt_Lock / Bolt_Fired swap and the main mod's non-reciprocating charging
handle (back only while racked); the side-folding stock (`VECTOR_Integrated_Stock_Folded / _Deployed`, GoM's G36C
stats and spread modifier as the UMPs'); the integral top rail (`VECTOR_Integrated_Rail_Up`: every GoM optic) and the
short bottom rail (`_Rail_Down`: GoM's three foregrips); **GoM's optional Picatinny_Rail_Left / _Right** for its lights
and lasers (KRISS's bolt-on side rail kit; the main mod's `Rails.Register`, drawn as our short `VECTOR_RAIL_LEFT /
_RIGHT`; found guns carry them with their accessory, ":PRL" / ":PRR"). Hot Brass: the UMPs' values.

**Magazines shared with the pistols** (user, 2026-10-30: the .45 the Glock 21's 13 plus KRISS's extended one, "fits
the Glock 21 too"; the 9mm "add 33 and 40", fitting GoM's Glock 17 too): the .45 joins the main mod's ".45 ACP Glock
21" profile with the 30; GoM's Glock 17 had no profile (its item MagazineType only), so Vector.lua makes "9x19mm Glock"
(GoM's 17 + our 33 and 40) for the Glock 17 and the Vector 9mm. On a Vector every magazine is drawn by a Vector model
(origin at the feed lips, raked as the well); on the pistols ours are drawn by copies of the pistol's own magazine
mesh stretched below its middle (the 30 the Glock 21's, the 33 / 40 GoM's), added to the pistols' item scripts at run
time (`DoParam("ModelWeaponPart = ...")`, once per script object). Those copies are the items' StaticModel, with the
pistols' textures and a `Bip01_Prop2` point for the reload's off hand.

Loot (the UMPs' route): an alternative each in GoM's `World_Anachronistic_Spawner` (4 boxes) and
`Zombie_Police_SMG_Spawner` (2), the gun with three standard magazines (Glock 21 13 / GoM's Glock 17 17) and GoM's
boxes; the 30, 33 and 40 also on their own in GoM's `World_HighCap_Tactical_Magazine_Spawner`. Found guns: the
standard magazine at 50, the 30 / 33 at 5, the 40 at 2; GoM's MP5 accessories at its chances.

### Vector CRB and Vector SDP (user, 2026-11-03)

KRISS's civilian Vectors: "2 guns. .45 ACP gets the longer barrel. 9x19 gets the shorter one", select fire as the
SMGs (Auto / two-round burst / Single, the user's choice; the real ones are semi-automatic only).

| | `GunsOfTienPost93.VECTORCRB` "Vector .45 Carbine" (built) | `GunsOfTienPost93.VECTORSDP` "Vector 9mm Pistol" (built) |
|---|---|---|
| What | KRISS's CRB Enhanced in the Vector .45's flat dark earth (user, 2026-11-03: "use this version of CRB. keep the same color"): an M-LOK handguard to L -120.5 (top rail carried on, a bottom rail for GoM's foregrips), the 16" barrel in a 48 mm shroud to L -300, an M4-type stock on KRISS's folding adapter | the Vector 9mm without its stock (the user's photo of a Gen II SDP): the upper and top rail run on to L 361, a black end cap with a QD sling swivel, the SMG's 5.5" barrel with a knurled thread protector to L -26.5; sand |
| Held | as a rifle, two hands, back slot, GoM's MP5 reload (the .45's) | like a pistol (one hand), back slot, never a holster, GoM's MP5K reload |
| Magazines, muzzle | the .45's: Glock 21 13, KRISS's 30, GoM's .45 mount device and P45 on the shroud's face; foregrips under the handguard, lights / lasers on KRISS's side rails as the SMG | the 9mm's: GoM's Glock 17 17, Glock's 33, KRISS's 40; the Mk9's mount device and can at the receiver's face (the mount covers the protector) |
| Damage | 1.1-1.8 (the .45 SMG 1.0-1.6; .45 ACP ~1000 ft/s from 16" against ~850), crit 22, stop 2.5 | 0.9-1.4 (the Vector 9mm's barrel), crit 20, stop 2.0 |
| Handling | HitChance 57, Aimingtime 40, RecoilDelay 11, range 32, sight 5-16 (the PS90's step from the TR) | HitChance 50, Aimingtime 33, RecoilDelay 12, range 22, sight 4-12 (the SMG with its stock folded: 52 / 35 / 11 / 25) |
| Spread | 0.08 / 1.1 (the .45 SMG 0.10 / 1.3) | 0.10 / 1.4 (the 9mm SMG 0.08 / 1.1, its stock x 0.75 / 0.85) |
| Weight, sound | 2.7 (7.8 lb x GoM's SMG ratio); 57 / 16 (sound_model.py, .45 from 16") | 1.9 (5.9 lb); 107 / 31 (the Vector 9mm's) |
| Loot | shares the Vector .45's alternative: one of the two guns, as the PS90 shares the P90 TR's | shares the Vector 9mm's alternative the same way |

## Desert Tech MDRx .223 and .308 (user, 2026-11-04: approved and built, not played in game yet)

Desert Tech's bullpup (MDR shown 2014, sold 2017-2019; MDRx 2020-2024), modelled as the **MDRx**: one chassis, the
calibre set by a barrel / bolt / magazine-adapter kit. Two guns, both **semi-automatic only** (the production gun;
the select-fire MDR-A stayed a prototype), each in a configuration Desert Tech sold: the .223 with the **16" barrel
and side ejection**, the .308 with the **20" barrel and forward ejection** (every .308 Desert Tech lists ejects
forward; the user, 2026-11-04: "use the correct ones so long as one of them should side eject or forward eject").
No new rounds. References: `references/mdr/` (git-ignored, SOURCES.txt), see CLAUDE.md "Decisions (Post-93)".

| | `GunsOfTienPost93.MDR223` "MDRx .223 Semi-Automatic Rifle" | `GunsOfTienPost93.MDR308` "MDRx .308 Semi-Automatic Rifle" |
|---|---|---|
| Real | .223 Wylde, 16" (406 mm), side eject, 3.72 kg, 698 mm | 7.62 NATO / .308, 20" (508 mm), forward eject, about 4.1 kg, about 800 mm |
| Family | `5.56x45mm` (GoM's 5.56 and its loads, .223, `Base.556Bullets`) | `7.62x51mm` (GoM's 7.62x51, .308, the main mod's .308 Soft Point, `Base.308Bullets`) |
| Magazines | GoM's STANAG magazines (20 to 150), its "STANAG" profile (Desert Tech ships a 30-round PMAG) | new SR-25-pattern family, one profile like GoM's STANAG: "PMAG 10Rds / 20Rds / 25Rds 7.62x51mm Magazine" (Magpul PMAG LR/SR) + "PMAG 50Rds Drum 7.62x51mm Magazine" (Magpul D-50); fits nothing else yet (GoM has no SR-25-pattern gun, the SCAR-H's are FN's own) |
| Muzzle | GoM's AR mount device and its suppressors / brakes, as the SCAR-L | the SCAR-H's mount device + SOCOM762-RC (both 5/8x24) |
| Stats | GoM's AR-15 (0.8-1.6, crit 20, range 50), HitChance 52, Aimingtime 35, RecoilDelay 13, condition 1 in 220 | GoM's M14 (1.2-2.2 -> 1.2-2.1 for 20" vs 22", crit 40, range 60), HitChance 52, Aimingtime 50, RecoilDelay 16, condition 1 in 240 |
| Sound (sound_model.py) | 187 / 53 (5.56 from 16") | 216 / 62 (7.62x51 from 20", as the SCAR-H) |
| Weight | 3.7 | 4.1 |
| Ejection (Hot Brass) | to the right, from the port behind the grip | forward along the right-side chute, out by the handguard's rear |

Both: held as rifles (two hands, back slot), GoM's FAMAS reload ("famas_rifle", as the AUGs and the PS90), the
ambidextrous charging handle at the front of the chassis drawn as our non-reciprocating `<gun>_HANDLE` with the bolt
carrier plate in the port (section "The charging handle and the bolt are not always the same part"); the full-length
top rail (receiver + handguard, ~14") for GoM's optics, GoM's optional Picatinny_Rail_Left / _Right drawn as
our short M-LOK rail sections for its lights and lasers (user, 2026-11-04, the Vectors' way; they replaced two
hidden integral side rails), no GoM bipod (user, 2026-11-04: the MDRx has its own handguard bipod); no bayonet,
no folding stock. Loot: civilian and post-1993, in GoM's `World_Anachronistic_Spawner`; proposed as one alternative
giving one of the two guns (the PS90 / P90 TR way), built as one alternative each (the UMPs' rule: GoM rolls each
group of an alternative on its own, so a shared one could pack the .223 with PMAGs and .308 boxes), each with three
magazines and GoM's civilian boxes as its AR-15 kit (.223 / .308); the D-50 on 2 % of found .308s and in the
high-capacity magazine spawner, as the SCAR-H drum. Colours (approved with the design): the .223 black, the .308 flat
dark earth (the colour of the reference photos). Build notes: CLAUDE.md "Desert Tech MDRx".

Handguards (user, 2026-11-04): the .223 keeps Desert Tech's polymer handguard, GoM's foregrips under it (a hidden
integral bottom rail). Every .308 has **BLK LBL's 20" ALX bipod handguard** built in (the user chose "built in" over
an optional part): FDE aluminium, M-LOK rows on its sides, its own top rail, two legs hinged at the nose that fold
back flush into its underside. As the AUG HBAR's integrated bipod: `MDR308_Integrated_Bipod_Folded / _Deployed`
(BipodIntegrated, Gunworks' FoldingBipod, found folded), GoM's rail bipod stats deployed (Aiming Time x1.1, Hit and
Crit x1.15; no spread modifier, the gun is semi-automatic), Gunworks' bipod stance. The .308 takes no foregrip: the
folded legs fill the front of the underside (their grooved sides are the real ALX's grip surface), and behind them
the 20" handguard's underside is closed. The legs are the 16"'s (Desert Tech lists one leg height, 6 1/4" to
9 1/8", for every length): aluminium housing, carbon inner leg (drawn out 55 mm deployed), rubber foot, splayed
to a 45 degree V (user: "nearly 45 degrees"), detailed from the user's photos.

## OTs-14 Groza family (user, 2026-11-11: designed; all four built 2026-11-12)

User: "the Groza family that uses 7.62x39, 9x39 and 5.45x39". TsKIB SOO's bullpup on the AKS-74U's mechanism (about
three quarters of its parts), by Telesh and Lebedev: work began in December 1992, prototypes within a year, shown at
MILIPOL Moscow in April 1994, made 1994-1999 (Wikipedia "OTs-14 Groza"). Nothing of it existed in July 1993, so
**Post-93**. Gas piston, rotating bolt, closed bolt; the AK's charging handle on the right, which moves with the
carrier.

| | `GunsOfTienPost93.GROZA1` "Groza-1 Assault Rifle" | `GROZA4` "Groza-4 Assault Rifle" | `GROZA2` "Groza-2 Prototype Assault Rifle" |
|---|---|---|---|
| Real | OTs-14-1A, 7.62x39; the Army adopted it in 1998, production stopped for lack of money | OTs-14-4A, 9x39 subsonic, 240 mm barrel, 610 mm, the main model (MVD 1994, then Spetsnaz) | OTs-14-2A, 5.45x39, a prototype only (never adopted) |
| Magazines | GoM's "762x39" profile: its AK-47 30 and 75 box, the main mod's RPK 40 and 75 drum | GoM's AS VAL 10 / 20 / 30 (the real Groza took the OTs-12's 20, the VSS / AS pattern) | GoM's "545x39" profile: Bakelite 30, 45, 60 and the 100 drum |
| Rounds | GoM's 7.62x39 and ours (US Subsonic, Soft Point, Steel Core) | GoM's SP-5 and our SP-6 | GoM's 7N6 |
| Stats (set while building) | GoM's AKS-74U pattern with the 7.62 round | GoM's AS VAL | GoM's AKS-74U |

All three (proposed): one shared model with a barrel and magazine well per calibre (the UMPs' and Vectors' way), held
as a rifle, GoM's "famas_rifle" reload (the bullpup's magazine behind the grip, as the AUGs and MDRx), the carrier
and handle as one part on GoM's swap (as the RPKs: the AK handle reciprocates, no ChargingHandle part), Auto /
Single at 700 rpm (the real 700-750), loot as an alternative in GoM's `World_Anachronistic_Spawner` with up to 3
magazines and the calibre's GoM box.

Decided (user, 2026-11-11):
- **Muzzle**: the Groza-4 gets its own detachable suppressor, modelled. The Groza-1 takes GoM's PBS-1, so US
  Subsonic cycles it without racking while the PBS-1 is fitted ("PBS-1 groza can benefit from subsonic ammo without
  racking"), the AKs' and RPK's rule.
- **GP-25 grenade launcher** (user, 2026-11-11: "we can add a Groza-2 with GP-25"): a fourth gun, the 5.45x39
  Groza-2 with the GP-25 fitted in place of its trigger group's front, built as GoM's `M16A2_M203`: the rifle with
  the launcher as a permanent part plus a launcher-mode weapon item (GoM's `M203_Weapon`) that Gunworks swaps to,
  firing GoM's 40 mm rounds (the VOG-25 is 40 mm too, GoM has no caseless round). The swap is to be traced in
  GoM / Gunworks before building. The other three stay without a launcher. Read as the 5.45 Groza-2; the user to
  confirm it is not meant for the 9x39 Groza-4, the main real model with the GP-25.

Barrels and the GP-25 (user's photo, 2026-11-11, a Groza-1 with the GP-25, right side): the 7.62x39 Groza-1 (and the
5.45x39 Groza-2) have the long barrel, standing 159 mm out of the front housing past the short gun's muzzle with a
slotted compensator (about 770 mm overall; Wikipedia's 420 mm barrel), the Groza-4 the short one inside its forend
(610 mm). The GP-25 version (rebuilt 2026-11-11 after the user's "looks horrible", from more photos:
wikireading.ru's OTs-14-4A left / right, weaponland.ru's OTs-14-4A and Groza-1 with the launcher, armedman.ru's text;
references/groza, not in the repo): the launcher's casing is the whole gun's handguard (a GP-25-like 40 mm unit
without its own grip or quadrant sight); its front hangs from a coupling clamped round the barrel, which also carries
the folding frame sight; the rifle's trigger base is removed and the launcher's takes its place, one trigger for both
in its round opening, the AV / GR selector on its left above it. Modelled: the tube 72 mm across in a sleeve with four
grooves, the chunky frame (as wide as 30 mm) whose underside sweeps up from the tube's rear to the pistol grip, the
frame sight standing up, perpendicular to the barrel (user, 2026-11-11); the barrel 18 mm across, its muzzle about 148 mm past the
short gun's. The OTs-14-4A (9x39) is the base model with the launcher in every source. The long Groza without the launcher (forend and front grip, the barrel out of it) has no photo
of its own. Three bodies on one texture: scripts/post93/build_groza.py, preview docs/post93_groza_preview.png.

Line-up (user, 2026-11-11: "Groza-1 with GP-25 and the other 3 groza regulars"): Groza-1 (long barrel, forend and
front grip), Groza-1 with the GP-25, Groza-2 (the compact OTs-14-4A of the user's photo: no forend or front grip, the
barrel's collar and threaded tip out of the front housing), Groza-4 (short barrel in the forend, front grip, its own
suppressor).

Built (2026-11-12; `gen_post93_guns.py grozas()`, `shared/GunsOfTienPost93/Groza.lua`, `make_groza_art.py`): the
optics on GoM's Picatinny Rail (Up) over the carrying handle (below), the barrels as the photos show them (above).
- Stats: Groza-1 from GoM's AK-47 (1.5-1.8, HitChance 52, the bullpup's steadier hold), Groza-2 its AKS-74U (1.0-1.6),
  Groza-4 its AS VAL (0.7-1.4, HitChance 52); sounds by sound_model.py (175 / 50, 205 / 59). 700 rpm, spread a
  little under GoM's AK-47 / AKS-74U / AS VAL.
- The Groza-2 is held like a pistol (user, 2026-11-12: "hold Groza-2 using handgun stance"), as GoM's MP5K and the
  MP7: the body turned about the bore (GROZA2_HELD), its parts turned by their points, GoM's MP5K reload.
- The Groza-4's suppressor is built in (user, 2026-11-12: "9x39 default ammo is treated as subsonic... but the gun took
  the stats into its own. groza-4 needs to do the same"), as GoM's AS VAL: the quiet sound in the gun's own stats
  (CapGunRevolverShoot, gain 0.8, no muzzle flash), the can a hidden part that cannot come off. A bit louder than the
  AS VAL (user, 2026-11-12: "louder in real life", "just a bit", "like maybe a 24 / 6"): 24 / 6 against the AS VAL's 22 / 6, whose can wraps
  a ported barrel.
- GoM's AK bolt swap closing on an empty chamber (the RPKs' wrapper, `GunsOfTien_RPK.CLOSES_ON_EMPTY`), GoM's
  "famas_rifle" reload with GoM's magazines in the off hand at our size (the main mod's AK / AK-74 `_Hand` items,
  Post-93's own `9x39Magazine10/20/30_Hand` on `_GoT` models at 0.603 / 0.645).
- Found gun: the bolt, GoM's standard magazine of the calibre mostly, a red dot or low scope now and then with its
  rail (":PRU"). Loot: an alternative each in `World_Anachronistic_Spawner` (up to 3 magazines, up to 3 boxes).
- The Groza-1 with the GP-25 (user, 2026-11-12: "Make the Groza-1 with GP-25 now"), `GROZAGL` "Groza-1 Assault
  Rifle with GP-25", built as GoM's M16A2_M203: the Groza-1 on GROZAGL_BODY, 4.2 kg (GoM's M203 adds 1.3 to its
  M16A2; the GP-25's 1.5 kg replaces the forend), a hidden `GROZAGL_GP25_Integrated` part (PartType Underbarrel) that
  Gunworks' Underbarrel swaps for `GROZAGL_GP25` "GP-25 Grenade Launcher", drawn as the same body with its muzzle at
  the GP-25's bore (`muzzle_gl`); GoM's M203 stats, sounds and reload ("m203_reload", the double-barrel archetype),
  its 40mm family standing in for the VOG-25 (the same bore; GoM has no other grenade round), caseless (no spent case
  to unload). No tube-opening parts (GoM's Underbarrel_Open / _Close slide the M203's tube; the GP-25 is muzzle-loaded).
  Loot: the Groza-1's alternative picks one of the two, as GoM's M16 alternative its M16A2_M203.


## Knight's Mk 11 Mod 0 (user, 2026-11-12: designed and built)

The SR-25 as SOCOM adopted it in May 2000 (Wikipedia "SR-25"), so Post-93: `GunsOfTienPost93.MK11` "Mk 11 Mod 0
Semi-Automatic Rifle" (GoM's naming: its semi-automatic sniper rifles are "PSG-1 / SVD Semi-Automatic Rifle"; the
user: "let's do Mk 11 Mod 0"). The difference with the 1990 SR-25: **moddable** (user: "The Mk 11 will be moddable.
Like no integrated parts. I will have integrated picatinny rails though"): no integrated scope, bipod or suppressor;
integrated Picatinny rails as hidden required parts, modelled in the body (KAC's rail handguard with rails on all
four sides, the receiver's flat top), for GoM's optics on top, foregrips and bipods under, lights left, lasers right.
The muzzle takes the SCAR-H's mount device (renamed "7.62x51mm Family Muzzle Mounting Device", user, 2026-11-12) and
SOCOM762-RC, as the MDRx .308; magazines the main mod's KAC 20 and Post-93's PMAGs. Built on the SR-25's receiver and
stock (scripts/post93/build_mk11.py) from Commons "SR-25 pic02.jpg" (CC BY 2.0, a Mk 11 with its kit), scaled by the
SR-25's stock: the handguard to 545 mm ahead of the grip, the 20" barrel's muzzle at 700, the folded flip-up front
sight on the top rail (GoM's AR15 receiver keeps its fixed rear sight block). Preview docs/post93_mk11_preview.png.

Decided (user, 2026-11-12, the model approved): a found Mk 11 comes mostly with the KAC 20 (what SOCOM issued), the
PMAGs and the D-50 rarer; loot as the SCAR-H (GoM's army rifle spawners, `World_Army_Rifle_Spawner` /
`Zombie_Army_Rifle_Spawner`). The integrated top rail is registered as the parent GoM's optics need (as the MDRx's):
no Sniper Mounting Rail (GoM's `Sniper_Mount` only adds a rail to its bolt-action rifles); GoM's LR10X / LRX12X / TR06X
and every other optic fit straight on it.

Groza optics (user asked "what is realistic?", 2026-11-12; then "that's not how the scope works on groza" to an AK
side mount): the standard kit's optical sight is "mounted directly on the carrying handle" (wikireading.ru: "оптический
прицел, устанавливаемый непосредственно на рукоятку для переноски"); its drawing of a commercial scope shows the mount
block clamped on the handle's top bar just behind the front post, the scope above the handle. The PSO-1 on the
receiver's side rail was only an early 7.62 model or prototype. So GoM's optional `Picatinny_Rail_Up` (user,
2026-11-12: "let's use GoM's Up", over a Groza-only item), drawn on the Groza as `GROZA_RAIL_UP`: a clamp on the
handle's top bar with a short Picatinny rail (the main mod's `Rails.Register`, as the Uzis' top rails), GoM's optics
on it; without it the handle is bare, as on the real gun. Up only: no rails under or beside the forend.

## H&K HK416 D14.5RS (user, 2026-11-13: model built for review, the rest proposed)

The first of the HK416 / HK417 set (TODO.md): H&K's 14.5" carbine in its original pattern (2004-05, Wikipedia
"Heckler & Koch HK416"; not the A5): an M4-type AR with H&K's G36-derived short-stroke piston, a cold hammer-forged
368 mm barrel, the free-floating rail system ("RS": rails on all four sides), rail-mounted flip-up sights and the
six-position telescopic stock with storage. Infobox: 850 rpm, STANAG magazines; the D14.5RS weighs 3.49 kg and is
about 800-900 mm long (stock in / out; sources differ).

**Model** (scripts/post93/build_hk416.py, render_hk416.py, make_hk416_preview.py; preview
docs/post93_hk416_preview.png), rebuilt 2026-11-13 from 28 reference images gathered first (references/hk416/,
SOURCES.txt, contact_sheet.png: IMFDB side views, H&K's 2007 operator's manual, licensed VFC D14.5RS / HK416D replicas
from both ends with close-ups, the user's photo). Measured on IMFDB's clean D14.5RS left side (1.69 px a mm, read
off GoM's receiver; its muzzle lands within 8 mm of GoM's M4A1's, the same barrel): GoM's AR15 receiver, buffer tube,
bolt and handle kept, its flat-top rail carried to the rear; the Free Floating Rail System to 447.6 mm, rails at 12 /
3 / 6 / 9 o'clock, four oval slots over and under each side rail, QD cup at the front, lock boss under the rear; the
gas block with the MP5-type front sight up; the stepped barrel and H&K's flash hider (GoM's birdcage stretched to
54 mm); H&K's diopter rear sight up (as in every photo); H&K's ergonomic grip (traced, replaces GoM's A2 grip); H&K's
telescopic stock (housing, ribbed lower body, butt block with ribbed pad and sling loop), its own node `HK416_STOCK`,
deployed at `stock`, all the way in at `stock_folded` (75 mm). The earliest production guns (2004-05: IMFDB's first
14.5", the 2007 manual's photos) had the M4 six-position stock and an A2-type grip; the H&K stock and grip are what
every later D14.5RS photo and the licensed replica show. On GoM's AR15 texture.

Decided (user, 2026-11-13: "I approve of this HK416"; built the same day, not played):

| | `GunsOfTienPost93.HK416` "HK416 Assault Rifle" (GoM: "M4A1 Assault Rifle") |
|---|---|
| Family / magazines | GoM's 5.56 family and STANAG magazines (20 to 150, profile "STANAG") on GoM's own models (the gun is at GoM's AR15 size), MountOn appended as for the SCAR-L / MDRx .223 |
| Muzzle | GoM's AR mount device and its parts (MKI / NDR, LR2, LX, Trix42), as the SCAR-L |
| Stock | `HK416_Integrated_Stock_Folded / _Deployed` (Gunworks' FoldingStock, as GoM's M4A1) drawing `HK416_STOCK`; out: GoM's CAR-15 / our SCARs' stats (HitChance x1.15, AimingTime x0.85; GoM's M4A1 stock has none) |
| Rails | four integrated rails as hidden required parts (the Mk 11's way): optics, foregrips + bipods, lights left, lasers right |
| Iron sights | follow the optic (user, 2026-11-13, three states): Gunworks' `ConditionalModel` on the Scope slot: none = both up (`HK416`), a red dot / holographic sight (EXPS1, EXPS3, Aimpoint, OKP-7, Reflex S2, JS14, Kobra) = rear folded (`HK416_RD`), a magnified scope (Elcan, LR4X, LR10X, LRX12X, TA28, TR06X, PSO-1) = both folded (`HK416_FD`); other mods' optics leave them up |
| Stats | GoM's M4A1 (1.0-1.4, range 40) with the SCAR-L's HitChance 52 (free-floating barrel), jam 0.75 and condition 1 in 250 (piston guns), 850 rpm (GoM's M4A1's spread), Auto / Single |
| Sound | 193 / 55 (the main mod's realistic model for GoM's M4A1, 5.56 from 14.5"), GoM's M16 sound events |
| Reload | GoM's "ar15_rifle" with "boltCatchAfterEmptyInsert" (as the SR-25 / Mk 11) |
| Weight | 3.5 |
| Loot | the SCAR-L's: an alternative in GoM's `World_Army_Rifle_Spawner` (up to 6 STANAG 30s and boxes) and `Zombie_Army_Rifle_Spawner` (4); a found gun rolls GoM's M4A1 magazines and optics |

No bayonet (no lug on the rail system), ejection to the right (Hot Brass: GoM's M4A1 / the SCAR-L's values), the bolt
and handle GoM's AR15 table. Optics sit 150 mm ahead of the grip, clear of the diopter: on the body each optic picks,
every GoM optic sinks at most 1.4 (fit_audit's units) and red dots float up to 1.2 (fit_audit itself reads the
sights-up body, where the Elcan's rear meets the standing diopter).

## H&K HK417 16" Recce and 20" Sniper (user, 2026-11-13: "start on the HK417 until finished"; built, not played; model approved)

The HK416's 7.62x51mm big brother in its original pattern (2006-; Wikipedia "Heckler & Koch HK417", modernfirearms.net:
short-stroke piston as the G36, seven-lug rotating bolt, cold hammer-forged barrels, the HK416's four-sided free-floating
rail system, H&K's six-position stock, translucent 10 and 20-round polymer magazines, 600 rpm; the 16" 985 / 905 mm
stock out / in). Both from the TODO: the 16" Recce and the 20" Sniper, one receiver, stock and magazines, the Sniper
with a longer barrel and handguard. References: references/hk417/ (SOURCES.txt, contact_sheet.png; about 370 photos,
H&K's own press photo of a 16" the measuring one). Model: scripts/post93/build_hk417.py (see CLAUDE.md "HK417 Recce and
Sniper"); review renders render_hk417.py; icons and the magazine texture make_hk417_art.py.

| | `GunsOfTienPost93.HK417` "HK417 Battle Rifle" (16" Recce) | `GunsOfTienPost93.HK417S` "HK417 Marksman Rifle" (20" Sniper; renamed from "Sniper Rifle" 2026-11-14) |
|---|---|---|
| Names | GoM's "G3 Battle Rifle" | GoM's "M24 Sniper Rifle" |
| Magazines | H&K's 20 (standard) and 10, `762x51Magazine20_HK417` / `10` (0.15 / 0.1), profile "7.62x51mm HK417" (real HK417 magazines fit neither the SR-25 nor the SCAR-H), GoM's 7.62x51mm family | the same |
| Stats | our SCAR-H's (the same 16" 7.62x51): 1.3-1.8, crit 30 x5, HitChance 53 (free-floating), aim 50, recoil 15, range 60, jam 0.5 and condition 1 in 250 (piston, as the HK416), weight 4.1 | our Mk 11's role, select fire: 1.3-2.1, crit 40 x5, HitChance 56 (accurized), aim 55, range 65, sight 10 / 20, condition 1 in 260, weight 4.3 |
| Fire | Auto / Single at 600 rpm, spread 0.2 / 3.2 | 600 rpm, 0.18 / 3.0 |
| Sound | sound_model.py's 7.62x51 from 16": 231 / 66, MSR788Shoot at 2.5 (the SCAR-H's) | from 20": 216 / 62 |
| Stock | `HK417_Integrated_Stock_Folded / _Deployed` drawing `HK417_STOCK`; out: HitChance x1.15, AimingTime x0.85 (the HK416's), automatic spread x0.75 / 0.85 | the same |
| Rails | four integrated rails as hidden required parts: optics, foregrips + bipods, lights left, lasers right | the same, longer |
| Muzzle | the SCAR-H's 7.62x51mm mount device and SOCOM762-RC (5/8x24 as the SCAR-H) | the same |
| Iron sights | the HK416's flip-ups and states: rear folded under a red dot, both under a scope; no rear-off states (fit_audit: every optic clears the folded rear) | the same |
| Reload | GoM's "ar15_rifle" with "boltCatchAfterEmptyInsert" (as the Mk 11) | the same |
| Loot | one alternative in GoM's `World_Army_Rifle_Spawner` (6) and `Zombie_Army_Rifle_Spawner` (4) giving one of the two, with up to n of H&K's 20s and 7.62x51mm boxes (the SCAR-H's / Mk 11's way) | |
| Hot Brass | the Mk 11's values | the same |

## SV-98 and SV-99 (user, 2026-11-20: researched, then "let's implement the new guns"; built, not played)

Research: docs/sv98_sv99_svu_research.md (photos in references/sv98, references/sv99). Both Post-93 (shown 1999-2000,
adopted 2003-2005). GoM's animations only (user, 2026-11-20): GoM's unused magazine bolt-action nodes (vanilla's
hunting rifle clips, keyed on WeaponReloadType boltaction; the main mod's GoMReloads.lua "boltaction"), the rack after
every shot from the script's RackAfterShoot. Built from scratch on the kit (post93/build_mp7.py), measured off flat
studio side views column by column and checked by overlaying the render's outline on the photo.

| | SV-98 | SV-99 |
|---|---|---|
| Items | `GunsOfTienPost93.SV98`, "SV-98 Sniper Rifle" (GoM's "M24 Sniper Rifle") | `SV99`, "SV-99 Sniper Rifle": one gun (user, 2026-11-20: "choose only one SV-99"), the 2009 polymer stock's shape in the green plywood of 2007-2009 (a black item and the plywood stock's own shape were built and dropped the same day); the early lacquered wooden stock (1999-2006) not built (small photos only) |
| Magazine | its own 10-round polymer magazine, `762x54Magazine10_SV98`, flush in the stock, GoM's "7.62x54mm" family, profile "7.62x54mm SV-98" | its own 5-round plastic magazine, `22LRMagazine5_SV99`, the main mod's ".22 LR" family, profile ".22 LR SV-99" |
| Stats | GoM's M24 with the 7N1 a little harder: damage 1.75-2.05, Hit 57, Aiming Time 70, RecoilDelay 17, range 62, sights 20-28, weight 5.8 (Kalashnikov, bare), sound 220 / 63 (sound_model.py: 7.62x54R from 25.6"), GoM's M24 sounds | the HK416 .22's from 350 mm: damage 0.35-0.65, crit 30 (x3), Hit 60, Aiming Time 35, RecoilDelay 8, range 30, weight 4.0 / 3.8; built-in suppressor: GoM's AS VAL shot and gain, 20 / 5 (sound_model.py's formula, subsonic at 345 m/s, -17 dB) |
| Optics | the receiver's rail (modelled) as a hidden `SV98_Integrated_Rail_Up`, the parent of every GoM optic (the Mk 11's way) | the same, `SV99_Integrated_Rail_Up`; no iron sights (the real rifle has none) |
| Bipod | mount plugged into the forend's nose, hinge yoke ahead of it, legs folding back under the forend (traced off ru_003.jpg, 2026-11-21): `SV98_Integrated_Bipod_Folded / _Deployed`, GoM's M24 way (Gunworks' folding bipod and bipod stance, no stat changes) | the same, `SV99_Integrated_Bipod_*` |
| Action | GoM's Bolt part: the shroud, bolt body and ball-knobbed handle back 92 mm | GoM's Bolt part: the toggle lever, modelled about its pivot, drawn at `bolt_lock` and swung back 62 degrees at `bolt_fired` |
| Loot | GoM's `Zombie_Mercenary_Sniper_Spawner` (gun, up to 6 magazines, up to 8 boxes) and `World_Anachronistic_Spawner` (3 and 5) | `World_Anachronistic_Spawner`, up to 3 magazines, up to 4 .22 LR boxes |
| Casings | GoM's M24's (a case pulled out by hand) | the same, lighter |
| Repair | RepairPack, Aiming 3 | RepairPack, Aiming 3 |

Not built: the SV-98's carrying handle, mirage strap, rear monopod and factory suppressor; the aluminium-chassis
SV-98 (2016 army rifles) and the SV-98M (2023-24 prototype, no usable side view); the SV-99's wooden stock.

## H&K HK416 .22 LR pistols (user, 2026-11-13: both decided, then only Walther's built; not played)

User: "Let's start with HK416 pistol", then, shown the two that were sold, "WHY NOT BOTH??? MP5 series has a lot of
variations itself"; held like a pistol (confirmed). References gathered first (references/hk416_22/, SOURCES.txt,
four contact sheets: about 30 photos of the first generation, 80 of the second, 34 of the magazines, the H&K USA
sheet and H&K GmbH's card; no straight top or front view exists among them). Both are civilian .22 trainers made
in Germany under H&K's licence, blowback, semi-automatic, no stock and **no buffer tube** (the receiver ends in a
round cap with a sling point), H&K's ergonomic grip, the HK416's receiver markings, the same polymer magazines.

| | Gen 1: Walther HK416 .22 Tactical Pistol | Gen 2: H&K USA HK416 .22 LR Pistol |
|---|---|---|
| Real | Carl Walther for Walther Arms / Umarex USA, about 2009/10 to 2018 (5780303 = 20 rds, 578030310 = 10) | Umarex for H&K USA, from 2019 (81000403 = 20 rds, 81000404 = 10; grey, FDE, two-tone, bronze variants) |
| Size | 9" barrel, 17.2" (437 mm), 5.0 lb (2.27 kg) without magazine | 8.5" (217 mm) barrel, 425 mm, 63.8 mm wide, 272 mm tall, 2050 g without magazine (H&K USA sheet) |
| Front | short quad rail (RIS, four rails, the HK416 D10RS look), the barrel inside a long round shroud that looks like a can (thread M8x0.75 under it) | HK416 A5-style M-LOK handguard, Mil-STD-1913 top, 4-prong flash hider on a 1/2x28 thread |
| Sights | H&K style: hooded post on the rail's front, rotary diopter rear; clamped on the rail, taken off for an optic | polymer flip-ups (rear fully adjustable, aperture 33 mm high), sight radius 304.6 mm |
| Colour | black only | **HK bronze** (user, 2026-11-13; H&K's brown, the A5's colour) |

Decided (user, 2026-11-13, asked with the colours and the proposal below): gen 2 in **HK bronze**; **named by
their rails**, "HK416 .22 Quad Rail Pistol" (gen 1) and "HK416 .22 M-LOK Pistol" (gen 2); **Auto and Single**
(select fire like the Vector SDP, though both real ones are semi-automatic; changed 2026-11-14 to **semi-automatic
only**, user: "make HK416 pistol semi automatic"); **no suppressor part**: "The other
pistol seems integrated suppressor. we won't have a lootable part of it. only integrated for now", so gen 1's
can-like shroud counts as an integral suppressor (sound_model.py's integral rule: 71 / 20 becomes 22 / 6, the AS
VAL's) and gen 2 takes no can. (Flagged to the user: the real gen-1 shroud is a barrel shroud over a .22 liner, not
a suppressor.) Item ids `HK416QR22` / `HK416ML22` replace the proposal's.

Then, while the two were wired (user, 2026-11-13: "let's use walther's"): **only Walther's gen 1 ships**; H&K USA's
M-LOK pistol is shelved (docs/shelved_hk416ml22.md). Built the same day (not played):

| | `GunsOfTienPost93.HK416QR22` "HK416 .22 Quad Rail Pistol" |
|---|---|
| Hold | like a pistol (the Vector SDP's way: turned model, GoM's handgun item lines), back slot, GoM's MP5K reload ("handgun2"; GoM's AR bolt catch rule left out: its close step needs a clip the MP5K reload has not got) |
| Magazines | H&K's 10 / 20 / 30 (`22LRMagazine10/20/30_HK416`, 0.06 / 0.08 / 0.12), profile ".22 LR HK416", the main mod's ".22 LR" family; the 20 as standard (Walther sold it with one) |
| Fire | semi-automatic only (2026-11-14; was Auto / Single at 900 rpm, spread 0.06 / 0.9): FireMode Single; pace RecoilDelay 6 until GoM's November 2026 update, since then registered for Gunworks' RealSingle (one shot a click, RecoilDelay Set to 1) |
| Stats | the proposal's: 0.3-0.6, crit 25 (x3.0), HitChance 55, aiming 20, recoil 6, range 22, jam 1.0, condition 1 in 180, weight 2.2, stop power 0.8 |
| Sound | a plain shroud after all (user, 2026-11-13: "Plain shroud, loud", over the integral suppressor decided above): .22 LR from 9", 71 / 20, its shot the main mod's .22 LR sound `GunsOfTien_22LRShoot` (every .22 LR gun's; vanilla's Trapper carbine event since 2026-11-14) at GoM's pistol gain 1.5, handgun muzzle flash; GoM's M16 handling sounds; no muzzle parts |
| Rails | all four as hidden integrated parts: optics on top, GoM's foregrips underneath (user, 2026-11-13: "let it take a foregrip", as the pistol-held MP7A2 and Vector SDP; at 330 mm, about 60 mm ahead of the curved 30), lights left, lasers right |
| Iron sights | IronSights.Register: the rear taken off under a red dot (`HK416QR22_RD`), both under a scope (`_FD`); every GoM optic clears the body it draws (fit_audit against each state) |
| Bolt, handle | GoM's AR15 table (HK416.lua's) |
| Loot | an alternative in GoM's `World_Anachronistic_Spawner` (the gun, up to 3 of its 20, up to 4 .22 LR boxes); the .22 LR box (0.1) and carton (0.05) beside vanilla's 9mm box / carton in **every** list, homes included (.22 LR was America's commonest round; Post-93's Loot.lua until 2026-11-19, the main mod's since, with its Walther PPK) |
| Hot Brass | the SDP's place, lighter (force 0.45); the main mod maps the .22 rounds to HBVCEF.22_Casing |

The proposal (superseded where the decisions above say otherwise):
- **Items** `GunsOfTienPost93.HK416T22` "HK416 .22 Tactical Pistol" (Walther's own product name) and
  `GunsOfTienPost93.HK41622` "HK416 .22 Pistol"; Post-93 (both after 1993).
- **Held like a pistol** (confirmed): the Vector SDP's way, a turned model, SwingAnim Handgun, GoM's MP5K reload
  ("handgun2"), back slot, never a holster. **Semi-automatic only**, as sold (the user took select fire for the SDP;
  say so if wanted here too).
- **Magazines**: H&K's own polymer .22 magazines fit both (same part numbers under Walther, Umarex and H&K USA:
  51000199 / 51000200 / 51000208), charcoal grey as shipped: "HK416 10Rds .22 LR Magazine" (short, straight),
  "HK416 20Rds .22 LR Magazine" (curved), "HK416 30Rds .22 LR Extended Magazine" (long, curved), weights 0.06 / 0.08
  / 0.12, joining the main mod's ".22 LR" family (plain, Subsonic, Hollow Point, Hyper Velocity). Aftermarket 50-round
  drums exist but are not H&K's: left out.
- **Stats** (.22 LR from 8.5-9": about 137 J against a 9 mm pistol's 500): damage 0.3-0.6, crit 25, HitChance 55,
  Aimingtime 20, RecoilDelay 6 (almost no recoil), range 22, condition 1 in 180 (dirty rimfire blowback), weight
  2.0 (gen 2) / 2.2 (gen 1). Sound from sound_model.py (.22 LR, 2 grains, subsonic from these barrels: 326 m/s): 72 /
  21 (8.5") and 71 / 20 (9"), GoM's quietest pistol shot events.
- **Rails**: gen 1 its four integral rails (optics on top; lights left, lasers right; no foregrip: a vertical grip
  makes a US pistol an NFA "AOW", and the pistol hold has no support hand), gen 2 its top rail and GoM's optional
  side rails on the M-LOK handguard for lights and lasers (the Vector SDP's way).
- **Iron sights follow the optic** (IronSights.lua): gen 2 folds like the HK416 (rear folded under a red dot, both
  under a scope); gen 1 has the rear taken off under any optic, the front kept under a red dot and taken off under a
  scope.
- **Muzzle**: gen 2's thread takes a .22 suppressor once the flash hider is off; gen 1's thread is under the shroud
  (an adaptor in real life). GoM has no .22 can: either a .22 suppressor of our own (one per gun family, the
  established rule: a real 1990s-2010s model) or none; to decide.
- **Loot** (civilian guns, the first in Post-93): GoM's `World_Anachronistic_Spawner` (civilian homes and survivor
  stashes, as GoM's other late guns) and the gun store lists; the .22 LR box (still unspawned) beside vanilla's
  9 mm pistol boxes in civilian ammo lists. Details with the build.
- **Hot Brass**: the .22 casing, ejection to the right.
- **Model**: from GoM's AR15 receiver like the HK416 (receiver, bolt, charging handle; buffer tube off, the round
  end cap added), the HK416's traced H&K grip and selector labels; gen 1 the HK416's front sight and diopter on a
  short quad rail and the shroud; gen 2 a new A5-style handguard, polymer flip-ups and flash hider. Exported turned
  (pistol-held) like the Vector SDP.

## KBP 9A-91 and VSK-94 (TODO "9x39 release", built overnight 2026-11-24 while the user slept; not played, model for review)

User, 2026-11-24: "Can we do these in guns of tien and implement new guns? ... make sure to have a working gun end to
end ... bring in lots of references and have a review sheet prepared ... use the new rules and new standards GoM has
set in their latest update." Both are Post-93 (9A-91 made from 1994, VSK-94 designed 1995).

| | `GunsOfTienPost93.9A91` "9A-91 Assault Rifle" | `GunsOfTienPost93.VSK94` "VSK-94 Sniper Rifle" |
|---|---|---|
| Real | KBP's compact assault rifle for the MVD police, 594 / 373 mm (stock out / folded), 1.8 kg empty, 600-800 rpm, 200 mm barrel | KBP's DMR on the 9A-91's receiver, 932 mm with the can, 2.8 kg, 700 rpm, 230 mm barrel |
| Variant built | the current production gun (Wikipedia: selector on the right, a sight rail on the left, the charging handle folding up on the carrier); ribbed handguard as IMFDB's measuring photo | its polymer skeleton stock with the pistol grip, the diamond-pattern handguard, as IMFDB's photo |
| Magazine | its own 20-round steel box `9x39Magazine20_9A91` "9A-91 20Rds 9x39mm Magazine": sources agree the 9A-91's are not interchangeable with the AS / VSS / SR-3 family, so GoM's AS VAL magazines do not fit | the 9A-91's (Wikipedia) |
| Fire | Auto / Single, 700 rpm, spread 0.18 / 3.3 (livelier than GoM's AS VAL 0.12 / 3.0) | Auto / Single, 700 rpm, 0.12 / 2.8 |
| Stats | 0.78-1.56 (with the can x0.9 = GoM's AS VAL's 0.7-1.4; user, 2026-11-24), crit 20 x4.5, Hit 45, Aiming Time 30, range 38, 1.9 kg; sight window GoM's AS VAL's (short carbines) | 0.83-1.61 (0.75-1.45 with the can), crit 30 x5, Hit 55, Aiming Time 45, range 45, 2.8 kg; GoM's SVD's window (marksman) |
| Stock | folds over the receiver: Gunworks' folding stock, GoM's AKS-74U stock (+8 Hit, -4 Aiming Time, spread x0.75 / 0.85) | fixed skeleton stock (the body) |
| Sound | sound_model.py's formula, 9x39 subsonic: 106 / 30 bare (7.9"), GoM's AKS-74U shot | 102 / 29 (9.1") |

Both: GoM's AK reload ("ak_rifle", as its AKS-74U and AS VAL), GoM's AK bolt swap with the RPKs' close-on-empty wrapper,
our magazine in the off hand (its own model and Bip01_Prop2: GoM's AS VAL 20's point moved by the meshes' centres);
GoM's AK side mount (`MarzGuns.AK_Mount`) on the left dovetail rail and every GoM optic on it (MountOn appended, the
SVU's way; found guns ":AM"), **drawn on these two guns as our own low bracket** (`9A91_AK_Mount`: a clamp on the
dovetail, two posts, a short Picatinny strip 10 mm over the cover; user, 2026-11-24: GoM's truss, made for the AK's
deep receiver, stood 33 mm over this one, "that looks horrible", while the real Kobra and PSO-1 clamp straight on
the rail just over the cover); the detachable can **"9A-91 Suppressor (9x39mm Weapons)"** on the new **"9x39mm Family
Muzzle Mounting Device"** (GoM's way: a can needs its mount; no flash, CapGunRevolverShoot; wear 75 / 1 in 10 and
repairs as the PBS-1). Its sound is **the AS VAL's 22 / 6**, not GoM's PBS-1 x0.3 (user, 2026-11-24: "our 9x39
rounds are subsonic by default so these stats need to reflect that": a can made for a subsonic round leaves no
crack, so it is as quiet as the VAL's built-in one); GoM's x0.9 damage stays "for balance" (user, the same day, after
it was dropped for a moment). Tooltip "Sound Radius reduced by 85 and Volume by 24", "Min Damage reduced by 0.1 and
Max Damage by 0.15" (the 9A-91's 106 / 30, 0.78-1.56). Both guns' damage was raised by 1 / 0.9 the same day (user:
"having a can makes it the same as AS VAL"), so a canned 9A-91 hits 0.7-1.4 as the VAL. The x0.3 gave 32 / 9, louder than the VAL. No muzzle devices (none exist
for 9x39), no Picatinny rails, no foregrips, no grip stance (GoM's AKs have none). Loot: GoM's Russian rifle spawner
(6 / 6), Undead Survivors' mercenary rifles (9A-91) and snipers (VSK-94), with Extend Loot Areas the crime rifle spawner
(9A-91); the can and mount as one alternative in GoM's suppressor spawner, the mount in GoM's choke tube replacement.
Hot Brass: GoM's AKS-74U / AS VAL values.

**Decisions taken without the user (asleep), to confirm**:
- The TODO asked "own can or none, ask" for the 9A-91: built **its own can**, shared with the VSK-94.
- The TODO said the VSK-94 has a **built-in** suppressor; the sources say it does not ("unlike the VSS, the suppressor
  of the VSK-94 is not an integrated design", Wikipedia; Modern Firearms' photos show it fitted and off). Built as the
  real one: the same detachable can. Making it integral instead (the Groza-4's way: quiet stats on the gun, a hidden
  CannotBeRemoved part) is small.
- Current-production 9A-91 (left rail, which GoM's optics need), not the 1994 first model (no rail, selector on the
  left, a different muzzle and front sight).
- The 9A-91's ribbed handguard (the measuring photo's); Kuzmin's 45 photos show the diamond-pattern one the VSK-94
  wears. Swapping is a paint and outline change in build_9a91.py.
- One magazine (20). Some sources give the VSK-94 a 10-round one too; not built.


## KBP A-91M (user, 2026-11-25: "Can we actually make A-91 with the grenade launcher? be sure to follow protocol of designing the gun. Do this while I sleep"; built overnight, rebuilt the same day, not played, model for review)

**Names in the game** (user, 2026-11-25): "A-91M 39 Assault Rifle" and "A-91M 54 Prototype Battle Rifle"; this page keeps "A-91M" and "A-91M Prototype".

**Built 2026-11-25:** the A-91M Prototype (`A91MPROTO`), a second item beside the A-91M on the body of the first
A-91M, the one with the launcher over the barrel (user: "GoT A-91 7.62 version with the launcher on top"). Built
first as that 7.62x39 gun from Modern Firearms' photo and liked ("I like it now"); then, as the two guns were the
same in play, the user made it the longer-barrelled one in another calibre: "can we use a different calibre for the
longer barrel too? Like 7.62x51 or 7.62x54. We can call this prototype", picked 7.62x54R, and "work on this without
references. Just know the calibre and make some parts longer. take note of Scar-L and Scar-H differences". So it
is an invented gun on a real body:

| | A-91M | A-91M Prototype |
|---|---|---|
| round, magazine | 7.62x39, GoM's AK-47 30 / 75, our RPK 40 / drum | 7.62x54R, the SV-98's 10 and a 20 made for it (`762x54Magazine20_SV98`, which the SV-98 takes too: user, "introduce a 20-round mag which is also compatible with SV-98") |
| class (sight window) | assault rifle (GoM's AK-47's) | battle rifle (GoM's FAL's) |
| rate | 700 rpm, spread 0.27 / 3.3 | 600 rpm, spread 0.33 / 3.8 |
| damage, hit, aim, recoil | 1.5-1.8, 52, 50, 15 | 1.3-1.9, 50, 56, 18 |
| range, jam, weight | 50, 0.5, 4.0 kg | 60, 1.0, 4.8 kg |
| sound | 175 / 50 | 231 / 66 |
| muzzle | AK mount and devices | fixed flash hider, none |
| body | 660 mm, launcher under | about 820 mm, launcher over, leaf raised in launcher mode |

Loot places, optics, reload, launcher and Hot Brass are shared. CLAUDE.md "A-91M Prototype"; sheet
docs/post93_a91m_proto_preview.png. The 1998 leaflet's shorter gun with two separate grips is a third real
version, not built (drawings only).

**Changed 2026-11-25 (user):** the 5.56A-91 below was built and then removed ("No remove 5.56 version. let's add the
7.62 version instead with the launcher on top"); only the 7.62 mm A-91M ships, the over-barrel first 7.62-A91M is
next (TODO). The first model was rejected and rebuilt in three remodel passes (CLAUDE.md "A-91M"). The 5.56
column and notes are kept as the record of what was tried.

What the name covers (Wikipedia "A-91", Modern Firearms "A-91M", GunRF "A-91M (7.62 mm) firearm grenade launcher
complex"; references/a91, SOURCES.txt there): KBP's first "A-91" (about 1990) was a compact conventional rifle grown
from the 9A-91. The **bullpup with the 40 mm launcher is the A-91M**, introduced in 1998 (Modern Firearms), so
**Post-93**. Three real versions:
- the first 7.62-A91M: the launcher **over** the barrel, a long frame handguard with its own front grip
  (references/a91/762-a91m.jpg, the left side). A different body; not built tonight;
- the **7.62 mm A-91M** of KBP's catalogue (GunRF A91M2.jpg, studio right side): the launcher under the barrel, its
  casing the gun's lower receiver and handguard (GunRF's field strip a91m_raz.jpg: the launcher, grip and trigger
  group are one lower), GoM-style AK magazines, a slotted muzzle brake, a carrying handle with a diopter sight;
- the **5.56A-91** for export (KBP_A_91_noBG.png, Commons; Interpolitex 2011 / 2012): the same layout with a
  flash hider, a taller front sight block, a flat-topped handle and its own straight polymer 30-round magazine ("the
  export 5.56 barrel, bolt and magazine heavily modified", GunRF; "proprietary 30-round magazines", Modern Firearms);
  its launcher can be swapped for a railed forearm with a front grip (556-a91m-1.jpg, the late version): not built
  tonight, a choice for the user.

Common to the real guns: 660 mm (7.62) / 670 mm (5.56), 415 mm barrel, 3.97 kg (7.62, GunRF) / 4.4 kg (5.56 with its
launcher, Wikipedia), 600-800 rpm (700 for the 5.56), gas piston, rotating bolt, **cases ejected forward** through a
port on the right (GunRF), the charging handle on the gas piston rod under the carrying handle (either side), two
triggers in one enlarged guard: the launcher's ring in front, the rifle's blade behind it (both photos); the
launcher muzzle-loaded, 40 mm VOG-25 / VOG-25P, 400 m; the launcher's sight a folding leaf on the front block.

| | `GunsOfTienPost93.A91M` "A-91M Assault Rifle" | `GunsOfTienPost93.A91M556` "5.56A-91 Assault Rifle" |
|---|---|---|
| Measured on | GunRF A91M2.jpg (880 px, right side) at 1.294 px a mm (660 mm muzzle brake to butt) | Commons KBP_A_91_noBG.png (1300 px, right side, transparent background) at 1.693 px a mm (670 mm) |
| Magazines | GoM's "762x39" profile, as the Groza-1: its AK-47 30 and 75 box, the main mod's RPK 40 and 75 drum | its own `556x45Magazine30_A91M` "5.56A-91 30Rds 5.56x45mm Magazine" (modelled from the photo) |
| Muzzle | GoM's AK mount and the AK 7.62 muzzle devices (GoM's and the main mod's AKM slant compensator), as GoM's AK-47, and **GoM's PBS-1** (user, 2026-11-26: "let's allow A-91M 34 to be used with PBS please"; first left off because no source shows a suppressor on the 7.62 gun) | GoM's AR mount and its AR muzzle parts (LR2, LX, Trix42, MKI / NDR suppressors), as the SCAR-L: the late 5.56 gun was shown with a suppressor |
| Stats (GoM's balance) | the Groza-1's (GoM's AK-47 numbers with the bullpup's steadier hold: 1.5-1.8, Hit 52), 4.0 kg | GoM's FAMAS's (1.1-1.7, crit 25 x4.2, Hit 40, Aiming Time 45) with Max 1.65 for its 415 mm barrel (the FAMAS's 488), range 48, 4.1 kg |
| Sound | sound_model.py: 7.62x39 from 16.3" = 175 / 50 (GoM's AK-47's shot) | 5.56 from 16.3" = 186 / 53 (GoM's M16 shot) |
| Fire | Auto / Single, 700 rpm (as the Grozas) | Auto / Single, 700 rpm |
| Sight window | GoM's AK-47's (assault rifles) | GoM's FAMAS's |

Both (proposed and built, to confirm):
- **The launcher**: the Groza-1 GP-25's path (GoM's M16A2_M203): a hidden `<gun>_GL_Integrated` part (PartType
  Underbarrel) that Gunworks' Underbarrel swaps for a launcher weapon `<gun>_GL` "A-91M Grenade Launcher" /
  "5.56A-91 Grenade Launcher" drawn as the same body with its muzzle at the tube's bore; GoM's 40 mm family standing
  in for the VOG-25 (the same bore, GoM has no other grenade), GoM's M203 reload, caseless (no spent case), its
  numbers GoM's M203_Weapon's. The 5.56A-91's real launcher is detachable, but GoM's way has no detachable launcher
  part that a rifle could be fired without, so it is built integral as the 7.62's.
- Held as a rifle, GoM's "famas_rifle" reload (the magazine behind the grip), GoM's SMG stance and foregrip stance as
  the other bullpups (GripStances.lua), GoM's AK bolt swap with the handle on the right, closing on an empty chamber
  (the RPKs' wrapper).
- Optics: GoM's Picatinny Rail (Up) on the carrying handle, drawn as our clamp with GoM's rail on it (the Grozas'
  way), and every GoM optic on it.
- Origin: the grip's back meets the receiver (the Grozas' and MDRx's), so the hands sit as on GoM's FAMAS.
- Loot: the A-91M as an alternative beside the Groza-1 in GoM's Russian rifle spawner, the mercenary rifles and the
  crime rifles; the 5.56A-91 as an export rifle in the mercenary rifle spawner only. Hot Brass: cases forward and to
  the right from the port behind the grip.

Not built tonight (choices for the user): the first over-barrel 7.62-A91M, the late 5.56 version with a railed
forearm and front grip instead of the launcher, a 5.45 version (a 2012 prototype only).

## PP-91 Kedr (user, 2026-11-26: "For makarov guns, let's add Skorpion and Kedr"; built, not played, model for review)

Dragunov's PP-71 of 1970, put into production at Zlatoust as the PP-91 Kedr for the Russian Ministry of the Interior:
Wikipedia gives production and service from 1994, and every photographed gun is stamped "1994", so it is Post-93's
(modernfirearms.net has limited manufacture "in the early 1990s"; nothing found puts a gun in anyone's hands before
July 1993). The plain Kedr only: the Kedr-B (integral can), the Klin (9x18 PMM, 1996) and the 9x19 guns are other
guns.

| | |
|---|---|
| Item | `GunsOfTienPost93.KEDR`, "PP-91 Kedr Submachine Gun"; magazines `GunsOfTienPost93.9x18Magazine20 / 30_KEDR`, "Kedr 20Rds 9x18mm Magazine" / "Kedr 30Rds ...", 0.09 / 0.13, profile "9x18mm Kedr" in the main mod's "9x18mm" family (the plain round, this mod's PMM and RG028); a found gun's default is the 20. Not shared with the Skorpion: the two guns' magazines do not interchange |
| Stats | a step over the main mod's Skorpion vz. 82 (0.5-0.85 from 113 mm): damage 0.5-0.9, StopPower 3.5, crit 25 (x4.0), HitChance 46, Aimingtime 25, RecoilDelay 11, range 23, sights 2-10 (GoM's MAC-10), weight 1.2 (1.57 kg); sound 66 / 19 (sound_model.py's formula: 9x18 from 120 mm, subsonic), GoM's 9mm shot and M9 handling sounds |
| Fire | Auto / Single; 1000 rpm (the factory's 800-1000) with no rate reducer: spread 0.2 / 2.3, wilder than the Skorpion |
| Hold, reload | held like a pistol and holstered (AttachmentType Holster), GoM's MP5K reload ("handgun2"), as the MP7 |
| Stock | folded over the top (two struts, one along each edge of the cover with the front sight between them, the slotted butt plate hanging in front of the receiver with the barrel through its slot) or open; two hidden parts drawn in place, GoM's MAC-10 stock stats, folded on a found gun |
| Bolt | the bolt's side in the ejection port on the right and the cocking handle on the left (fixed to the bolt): one Bolt part on GoM's swap, back 23.5 mm; no ChargingHandle part |
| Parts | none: no rail, no thread, no muzzle family in 9x18mm |
| Loot | by Extend Loot Areas, as the main mod's Skorpion: off, with the Russian guns (`World_Russian_Rifle_Spawner`, `LORE_GUNS`); on, with GoM's holstered machine pistols instead (`World_Short_SMG_Spawner`, `EXTENDED_GUNS`), since the Russian spawner then goes onto zombies' backs. The gun, up to 6 magazines, up to 6 of the main mod's `GunsOfTien.9x18_Box`. Never on a zombie's back |
| Casings | out to the right, the MP7's throw a little lighter; Hot Brass's .380 casing, as the round's |
| Repair | RepairPack, Aiming 3 |

Model: scripts/post93/build_kedr.py (references/kedr, CLAUDE.md "PP-91 Kedr").

## PP-19 Bizon family (user, 2026-11-27: designed; built 2026-11-28 for 3.26.0)

**Superseded the same day**: four guns (PP-19 Bizon 9x18, Bizon-2-01 9x19, Bizon-2-07 7.62x25, Vityaz 9x19), all
two-handed; the guns as built (and the later calls: the -2-07's optics on the AK mount, its top rail taken off)
are in CLAUDE.md "PP-19 Bizon family". The table below is the first draft.

Shelved 2026-11-26, back 2026-11-27 (user: "let's make it into a family. Like each bizon uses a different ammunition
and uses a different barrel length or some aftermarket handguard"). One gun per calibre (user: "no need for 2 guns for
1 calibre"), so no Bizon-2-03 (integral suppressor) or -04 / -06 carbines. Izhmash's Bizon of 1993, adopted 1996:
Post-93. Mostly AKS-74 parts: GoM's AKS-74U is the pattern (receiver, top cover, AK charging handle on the right
moving with the carrier: one Bolt part on GoM's swap, as the RPKs).

| | Bizon Makarov | Bizon Parabellum | Bizon Tokarev |
|---|---|---|---|
| Real | Bizon / Bizon-2, 9x18 | Bizon-2-01, 9x19 | Bizon-2-07, 7.62x25 (1997) |
| Round | the main mod's 9x18 Makarov (+ Post-93's PMM, RG028) | GoM's 9x19 (+ ours) | the main mod's 7.62x25 Tokarev |
| Barrel, furniture | shortest (195 mm, the 1993 gun's), **no stock** (user, 2026-11-27: "the smallest round takes the stockless bizon"), end cap on the receiver, factory handguard | factory 225 mm, AK-type folding stock, factory handguard | longer than the -01's, out past an aftermarket rail handguard (Picatinny all round: GoM optics, foregrips, lights, lasers) |
| Hold | one-handed, holstered, GoM's MP5K reload (as the Kedr) | rifle, GoM's AK reload | rifle, GoM's AK reload |
| Magazine | own helical, 64 | own helical, 53 | own helical (capacity from the hunt) |

**9x19 becomes the PP-19-01 Vityaz** (user, 2026-11-27: "I kinda want the 9x19 to be vityaz"), the Bizon's
2004 successor on the AK-74, box-fed; the Bizon Parabellum column above is replaced.
Magazines never cross between the three (each calibre its own barrel, bolt and helical magazine). Loot: with the
Russian guns, as the Kedr (the Makarov with Extend Loot Areas also with the short SMGs). Stats, sounds, rpm, Tokarev
barrel length and handguard pattern: from the reference hunt, set while building.

Hunt so far (2026-11-27): references/bizon/ (41 Commons photos: Kuzmin's studio set of a Bizon-2 9x18, both sides,
stock folded and open, muzzle, magazine and close-ups; `commons_039` a flat right side view, 950 px; `commons_000` a
later gun with the ribbed polymer magazine and top-folding stock; `stinc_000` STINC USA's stockless US-made Bizon
pistol with an end-cap adapter, the stockless gun's look). **The real Bizon-2-07 (Tokarev) has no helical
magazine**: a box magazine, 32 rounds (armoury-online.ru, modernweapon.ru) or 35 (oruzhie.info, lemur59.ru), and it
came with a fore-end (no magazine under the barrel); barrel 225 mm (one fan wiki only). No photo of a -07 found yet.

Hunt, second pass (2026-11-27): **the -07 found**: `references/bizon/raw/vpk_000.jpg` (928 px, vpk.name's "7.62-mm
PP-19-07 «Bizon-2-07» with the stock folded", a scanned print, left side): ribbed fore-end round the barrel (upper and
lower halves), AK front sight, slotted muzzle device, curved steel 35 box ahead of the trigger guard, the stock folded
along the left side. The same article (vpk.name/news/440723) also calls it PP-27, PP-19-03 or PP-19-07 by source.
`vpk_001 / 002` vpk.name's Bizon-2 / -2-01 drawings (496 px), `gunrf_000` a -03 with its can, `gunrf_005` the parts
laid out (handguard, top cover, bolt, helical). `gom_aks74u/` GoM's AKS-74U (scratch Blender render, both sides,
stock folded / deployed, top; 822.5 mm long deployed at 0.603). references/vityaz/: Commons' Category:PP-19-01
(45 of 71 files), Kuzmin's studio set of the plain Vityaz (`commons_005` left, `commons_014` right on white, flat,
stock folded: the measuring photos; `commons_016-023` close-ups; `commons_024 / 025` the clipped 2x30 pair), the
Zenitco-kitted guns (`commons_000-004`: B-12 "Klassika" rail handguard, PT-1 stock; the -07's railed handguard
pattern), `vpk_000` a plain PP-19-01 SB-10 with its pair, `vpk_001` the SN kit, `gunrf_000`.

Third pass (2026-11-27, user: "are you not going to look for more pictures? if we can't find anymore, we can make
smart guesses based on the description and how the guns work"): references/bizon/ `cca_000-036` (Chester County
Armory's NFA Bizon on Russian factory parts, studio white: both sides, stock open and folded, close-ups of top cover,
rear sight, front sight block and muzzle, receiver markings, bolt, two helicals from every side: **the best Bizon
set**), `hexagon_000-014` (Hexagon's tuned Bizon-2 on a dummy: honeycomb handguard, a **box magazine** ahead of the
trigger guard, its own can; how a Bizon looks box-fed with a handguard), `bnb_*`, `misc_*` (assorted web: two Bizons
side by side `misc_011` / `misc_014`, helical winding key `misc_008`, parts laid out `misc_013`; `misc_000` is
IMFDB's game render, ignore). references/vityaz/ `ria_000-005` (RIA 2081/665, Kalashnikov USA KP-9, the US copy of
the Vityaz: flat sides, 4800 px), `ria_006-011` (RIA 2037/431, KR-9 carbine: a long barrel out past an AK handguard,
the look the -07's lengthened barrel takes), `mfn_*` (modernfirearms.net Vityaz / SN sides), `a4s_*` (Vityaz
carbine). The -07: still the one photo (vpk_000); no second source shows one. ModDB's L.U.R.K. notes (not read,
403) say the 7.62 version could take helicals at about 45 rounds, matching our invented helical; NamuWiki claims
PPSh-41 magazines fit it, unconfirmed by any Russian source. So its box magazine, magazine well and fore-end are
modelled from the photo plus how the Bizon works: the helical's latch at the front of the trigger guard and the
box's well in the same place (Hexagon's conversion shows it). Commons (paced at 9 s a file; 2.5 s gets 429 after a
burst): the whole of Category:PP-19 (its Vityaz subcategory's 71 copies removed from bizon/, they are in vityaz/),
new Bizon files `commons_041-` (`commons_040` "PP-19 Bizon left view", flat on white, stock folded: the measuring
photo; `commons_078` right view; `commons_041 / 042` magazine off and its front), the rest of Category:PP-19-01 and
Category:Saiga-9 (`saiga_*`, Kuzmin's show photos, the long-barrel carbine).

### Research (2026-11-26, web; not checked against a Russian spec sheet)

No Bizon has a rifle-length barrel; all are SMG length.

| Version | Round | Barrel |
|---|---|---|
| Bizon (1993) | 9x18 | 195 mm |
| Bizon-2 | 9x18 Makarov | 230 mm |
| Bizon-2-01 | 9x19 | 225 mm |
| Bizon-2-03 | 9x18, integral suppressor (expansion chamber over the barrel, longer front) | not found |
| Bizon-2-04 | 9x18, semi-auto carbine | not found |
| Bizon-2-06 (some list -02) | .380 ACP, semi-auto carbine | not found |
| Bizon-2-07 | 7.62x25 Tokarev, developed 1997 | not found |

The Tokarev Bizon was real. Sources disagree on the -02 / -06 / -07 numbering; one Russian page calls the -07 a
semi-auto line in 9x17, 9x18 and 9x19. Whether the civilian carbines (-04, -06) had longer barrels was not found.

Sources: en.wikipedia.org/wiki/PP-19_Bizon, gunrf.ru/rg_pistol-pulemet_bizon_eng.html,
imfdb.org/wiki/PP-19_Bizon-2, en.valka.cz/topic/view/8991.
