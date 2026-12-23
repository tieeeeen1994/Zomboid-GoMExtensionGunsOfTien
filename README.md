# Guns of Marz Extension: Guns of Tien

Project Zomboid Build 42 mod.

**Requires:** Gunworks Gang Framework, Guns of Marz
**Optional:** Ammo Maker (making the new rounds), Hot Brass (spent casings), Hot Brass - Ammo Crafting (reloading them from their brass)

Every gun this mod and Post-93 add is drawn true to the character's size, in the proportion of Guns of Marz's M16A2,
and is held and reloaded with Guns of Marz's own animations (the closest Guns of Marz gun's); their charging
handles move as Guns of Marz's do (back on each shot, held back when empty, with the rack).

## New ammunition

Each in boxes, cartons and crates. Like Guns of Marz's own special loads they are not found as loot. With Ammo
Maker they can be made.

- 7.62x39mm US (Subsonic), Soft Point, Steel Core (Armor Piercing)
- 9x19mm 147gr (Subsonic), Hollow Point, [+P+]
- .45 ACP Hollow Point, [+P]
- 9x39mm SP-6 (Armor Piercing)
- .30-06 Springfield Soft Point
- .308 Winchester Soft Point
- 12 Gauge Birdshot, Flechette (reaches further, tighter pattern)
- 7.62x51mm M61 and .30-06 Springfield M2 (Armor Piercing)
- 5.45x39mm 7U1 (Subsonic) and 7N10 (pierces up to 4 targets)
- .38 Special [+P] and Hollow Point, .357 Magnum Hollow Point
- .44 Special (a milder round any .44 Magnum gun fires) and .44 Magnum Hollow Point
- 7.62x54mm B-32 (Incendiary): little hitting power (5% of a plain round), but pierces up to 4 targets and sets every zombie it hits on fire for 10 seconds, each hit starting it again; the fire stays on the zombie, never on the ground, but spreads to any zombie touching a burning one (on its square or right beside it) for 1 second, and on from there; any other fire (a Molotov, burning ground) takes over

## .22 LR

A new calibre, .22 Long Rifle, the small rimfire round of plinkers and small game.

- The plain round (40 grain lead round nose), in boxes of 50, cartons and crates
- Special loads, not found as loot and made with Ammo Maker: Subsonic (quieter and a little weaker; must be racked after each shot in self-loading guns, not in revolvers or bolt, lever and pump actions), Hollow Point, and Hyper Velocity (hits harder, crits harder, louder, and wears the gun a little faster)
- Every .22 LR gun fires a light, sharp report, well under a 9mm's
- With Hot Brass its spent casings fly out like any other
- Fired by the Walther PPK, the .22 LR SP101 and the 10/22s (below) and, with the Post-93 add-on, the HK416 .22 Quad Rail Pistol and the SV-99
- Plain .22 LR boxes and cartons turn up wherever 9mm boxes and cartons do, homes included

## 7.62x25mm Tokarev and 9x18mm Makarov

Two Soviet pistol calibres. The Tokarev TT-33 and the PPSh-41 (below) fire the first, the Makarov PM, the Skorpion
vz. 82, the Kiparis, the PM-63 RAK, the APS Stechkin and Post-93's PP-91 Kedr the second; the Sa vz. 26 and vz. 24 fire the first too; with Post-93 the Bizon-2-07 fires the Tokarev and the PP-19 Bizon the Makarov too.

- 7.62x25mm Tokarev, the fast, hard-hitting round of the Tokarev pistols and Soviet submachine guns, in boxes of 50, cartons and crates; with its Steel Core load (armour piercing, up to 5 targets) and a heavy Subsonic load (quieter, a little weaker)
- 9x18mm Makarov, the Soviet police and army pistol round, in boxes of 50, cartons and crates
- Their own boxes: a falcon on the Tokarev's olive surplus boxes, a boar on the Makarov's
- Boxes and cartons in gun stores beside the 9mm ones (with Extend Loot Areas on, wherever 9mm boxes are) and with their guns; also made with Ammo Maker
- With Hot Brass their spent casings fly out like any other, as 7.62x25mm and 9x18mm casings of their own

## Changes to Guns of Marz

- Realistic sound radius and volume for the guns (not the grenade launchers)
- Plain .30-06, 7.62x51mm and .308 rounds pierce (sandbox option)
- 7.62x39mm US (Subsonic) must be racked after each shot unless a PBS-1 is fitted (sandbox option)
- Gun critical hits when one shot hits several targets (shotgun pellets, rounds that pierce), the same on Build 42.22
  and 42.23: Default rolls for each target (Build 42.23's rule, and the one before 42.22), Old rolls once per shot
  (Build 42.22's rule: a blast crits on every pellet or on none), and Enhanced rolls for each target but led by the
  trigger pull's roll (sandbox option, Default by default since 3.34.0)
- Minimum firearm damage: how much damage a gun's failed hit roll on a zombie still does, as a share of the same hit
  landed (after body part, clothing, range and a critical hit), the same on every build: 100% = Build 42.23's rule (a
  failed roll does full damage), 0% = Build 42.22's (a stagger for no damage) (sandbox option, 100% by default)
- 9x39mm round renamed SP-5, 5.45x39mm round renamed 7N6
- Extend Loot Areas (sandbox option, off by default): zombies carry guns far more often and every gun, Guns of Marz's included, turns up in more places that bend reality but still make sense in game: most police officers, soldiers, bandits, hunters, park rangers, survivalists and militia armed (vanilla arms about one officer in four and one soldier or hunter in fifty), ghillie snipers always with their rifle; Guns of Marz's post-1993 guns (G36, Benelli M4, AA-12, Rhino, MP-412) in gun stores and SWAT armouries and on police and civilian zombies, its short submachine guns in shoulder holsters and drug labs, its imported pistols in holsters, its Russian rifles with criminals and survivalists, its M79 and M60 with more soldiers, its Double Deuce with hunters and its cowboy rifles in gun stores and ranger stations; the guns that were still rare (crowded spawners such as the police submachine guns, guns that shared one slot with their siblings such as the M4A1) are found far more often, in containers and on zombies; Guns of Marz's attachments (muzzle devices, chokes and suppressors, optics, foregrips, lights and lasers, bayonets) in more places: pistol and shotgun counters, police and army armouries, pawn shops, hunting lockers, home gun cabinets, survivalists' and hunters' trucks
- Gun Loot (%) (sandbox option, 100 by default): how often guns turn up, from every mod (Guns of Marz's, Guns of Tien's, the game's own and any other mod's), in containers and on zombies, from 0 (no guns at all) to 200 (about twice as many); magazines, ammunition and parts are not changed
- High-Capacity Magazine Loot (%) (sandbox option, 100 by default): how often the loose high-capacity magazines turn up, Guns of Marz's own (the MP5, M92FS, AA-12, AK-74 and Thompson drums, the long STANAGs...) and the ones this mod and the Post-93 add-on put with them. At 100 Guns of Marz's are found as often as without this mod (ours share their spawners and would make them rarer) and each of ours as often as one of them; 0 = none loose, 200 = twice as many. Magazines that come with a gun are not changed; needs Guns of Marz's Spawn High-Capacity Magazines on
- One Gun Pool (sandbox option, off by default): every gun that fits the place has the same chance wherever guns spawn. Guns of Marz's gun spawners, and the game's own guns it replaces, all draw from one pool of every gun of Guns of Marz, this mod and the Post-93 add-on, each with its own magazines and ammunition; zombies carry pistols and small submachine guns in holsters and long guns on their backs, small places (pistol cases, purses, glove boxes, desks, bedside tables, dressers, kitchens, pockets) hold pistols and small submachine guns, and rifle and shotgun cases long guns. Rare guns such as the RPK, PKM and SVU are found about nine times as often, common ones such as the Python about a tenth as often, and guns no longer match the place. Boxes and cartons of ammunition are drawn the same way, each calibre as often as guns use it, so 7.62x39mm, 5.45x39mm, 9x39mm, 7.62x54mmR and slugs turn up loose too (no special loads, no grenades). Where guns turn up and how many stays with Extend Loot Areas and Gun Loot (%)
- Lasers work: switch them on from the gun's menu or the firearm radial; while on, the laser shows a short red
  beam on the gun, also to other players; they run on a battery (about 3 weeks switched on, changed like a weapon
  light's) and give their aiming bonus only while on
- Bayonet usage: a gun with a bayonet fitted (or the SKS's folding one) becomes a spear with Use Bayonet: its own
  key (Use / Stop Using Bayonet in the controls, Z by default), the firearm radial or the gun's menu; Stop Using
  Bayonet (key, radial or menu) gives the gun back with its ammunition, magazine, parts and hotbar slot. While the bayonet is
  in use the gun cannot fire; it stabs with Gunworks' bayonet stats, trains Spear, Strength and Fitness (also on a
  server, where bayonet hits gave no XP before) and wears the bayonet, which comes off broken at 0. A shove or a
  sprint no longer stabs (sandbox option Toggle Bayonet Usage, off by default)
- Bayonets and muzzle devices: the M9, M5 and K98 bayonets and any muzzle device (suppressor, brake, compensator or
  flash hider: Guns of Marz's, this mod's and Post-93's) or the M203 do not fit together, whichever goes on first
  (the knife ran into them); Guns of Marz did this for its own parts only, and its M1905 and M1 bayonets only one way
  round: those two now fit with any muzzle device
- Clear tooltips: stock and bipod lines state what deploying them does; part rows that showed raw keys are named;
  every round's lines are written from its real stats (Guns of Marz's had wrong wear numbers and left critical changes
  out); bayonets, the shell holder, the Picatinny Rail, speedloaders, slings and guns that had no lines say what they do;
  every gun's lines, Guns of Marz's included, follow one format written from what the gun really takes (calibre,
  built-in parts, integrated rails, rail slots, optic limits, mounting and muzzle devices, bayonet), so none of them
  can promise a rail the gun does not have; every magazine lists the guns it fits
- Guns of Marz's Mini-14 takes Beta's 100-round C-Mag twin drum (it had only its own magazines), found with Guns of
  Marz's high-capacity AR magazines; with the Post-93 add-on also ProMag's 65-round drum
- AWC Mk9 suppressor, with the stats of Guns of Marz's 9mm suppressors, found where Guns of Marz's suppressors are. Every 9mm suppressor fits every 9mm pistol and submachine gun
  that takes the mount. All 9mm guns share one muzzle mount,
  Guns of Marz's pistol mount renamed "9x19mm Family Muzzle Mounting Device"; mounts of the old 9mm SMG kind in a
  world become that one by themselves
- Every gun takes its calibre's muzzle mount wherever something of that family fits it: Guns of Marz's flash hider,
  compensator and muzzle brake on every 5.56mm gun with the AR mount (the FN FNC, Mini-14, Model 70, XM177, AUG A1 and
  M249 too), and suppressors only where the real gun takes one: the 5.56mm suppressors on the Model 70, XM177 and AUG
  A1 (not the M249: real ones are machine-gun suppressors), the PBS-1 on the SKS, the P45 on the Thompson and Camp
  Carbine, every 9mm suppressor on the TEC-9, and with the Post-93 add-on the SOCOM762-RC on
  the SR-25, FN FAL, G3, M14, M24, PSG-1 and Remington 700. No mount on the MP5SD, where nothing would fit; the Colt Single Action Army takes the .45 mount
- Real muzzle devices, each fitting only the guns the real one was made for, on its calibre's muzzle mount: the AKM
  slant compensator (AK-47, RPK, SKS), the AK-74 muzzle brake (every AK: AK-74, AKS-74U, RPK-74, AK-47, RPK, SKS) and
  AKS-74U muzzle booster (AK-74, AKS-74U, RPK-74), H&K's three-lug flash hider (MP5A3, MP5A2), the Clark race
  compensator (Beretta 92FS, Hi-Power, P226, M1911; the two old Clarks are swapped for it, sandbox option Update
  Parts on Saved Guns, on by default), and the Thompson's Cutts compensator; with the Post-93 add-on SureFire's SF3P flash
  hider (FN FAL, FN SCAR-H, G3, HK417, M14, M24, MDRx .308, Mk 11, Mk 14, PSG-1, Remington 700, SR-25, MP7A1, MP7A2), SFMB
  muzzle brake and WarComp (FN SCAR-H, G3, HK417, M24, MDRx .308, Mk 11, Mk 14, PSG-1, Remington 700, SR-25) and KRISS's
  Vector flash hider (every Vector); the Grozas and A-91M take the AK ones. Each removes the muzzle flash
  and lowers the sound a little (compensators Sound Radius by 15 and Volume by 4, hiders and brakes by 10 and 2, as
  Guns of Marz's own), and does its real job: compensators Aiming Time -3 and automatic fire spread -10%, muzzle
  brakes Aiming Time -5 and spread -5%, flash hiders Hit Chance +2%, Guns of Marz's LR2, LX and Trix42 included. Found
  where Guns of Marz's muzzle devices are
- Real parts for the calibres that had no muzzle parts, each on a new muzzle mount for its calibre (7.62x54mmR,
  .30-06, 12 gauge, 9x18mm, .50 AE and .22 LR): the PBS-4 suppressor on the AK
  mount (AK-74, AKS-74U, RPK-74, Groza-2), the Bramit suppressor (Mosin-Nagant; its rubber wipes wear out fastest),
  the Maxim Model 15 silencer (M1903), the M2 flash hider (M1 Garand) and the Lyman Cutts compensator (Remington 870,
  Mossberg 590); with the Post-93 add-on the TGP-V suppressor (SV-98), SilencerCo's Salvo 12 (Remington 870, Mossberg
  590, Benelli M4, Saiga-12K) and Sparrow 22 (HK416 .22), the Kedr-B suppressor (PP-91 Kedr) and the Desert Eagle muzzle brake.
  The suppressors have the stats of Guns of Marz's (Sound Radius and Volume to 30%, damage to 90%, no muzzle flash),
  wear and are repaired the same way; the hider, compensator and brake work as the other real muzzle devices. Found
  where Guns of Marz's suppressors and muzzle devices are
- Every calibre has a suppressor, a muzzle brake, a compensator and a flash hider. Where no real part exists, a plain
  made-up line fills the gap, named by kind and bore so it is told from the real ones (TB = muzzle brake, TC =
  compensator, TF = flash hider, TS = suppressor): one of each for the small bores ("TB-6": .22 LR, 4.6x30mm,
  5.45x39mm, 5.7x28mm), the 9mm class ("TB-9": 9x19mm, 9x18mm, 9x39mm, .38 / .357), the .30 class ("TB-30": 7.62x39mm,
  7.62x25mm, 7.62x54mmR, .30-06, .30-30, 7.62x51mm) and the big bores ("TB-45": .45 ACP, .44, .45-70, .50 AE), and a
  brake, compensator and flash hider for 12 gauge ("TB-12"). Each fits every gun of those calibres that takes a muzzle
  mount, on that calibre's mount (revolvers take no suppressor), is drawn at that gun's size, and works as the real parts of its kind do. New muzzle
  mounts for 7.62x25mm (TT-33, PPSh-41, Bizon-2-07), .30-30 (Model 1894), .45-70 (Model 1895), .38 / .357 (Python,
  Rhino, Detective .38, MP-412, both Model 1873s) and .44 (Model 629); the .22 LR mount also fits the PPK, the 9x18mm
  one the Skorpion and Bizon
- Light machine guns have a line of their own ("TS-LMG", "TB-LMG", "TC-LMG", "TF-LMG"): bigger parts, and a suppressor
  built for sustained fire (it lasts two and a half times as long as Guns of Marz's rifle suppressors and wears half
  as often), on each gun's usual muzzle mount: M249 and AUG HBAR on the AR mount, RPD, RPK and RPK-74 on the AK mount,
  M60 on the 7.62x51mm mount, BAR on the .30-06 mount. The SVD, SVU and A-91M Prototype take the 7.62x54mmR mount and
  the .30 class parts, the AA-12, SPAS-12, Trench Gun, Model 1887 and Saiga-12K the 12 gauge mount and its parts
- Cartridge Holder for the bolt-action rifles (Mosin-Nagant, M1903, M24, Remington 700, Model 70) and the lever guns
  (Winchester 1894 and 1873, Marlin 1895): Guns of Marz's shell holder with five of the rifle's own cartridges on the stock. Reloading is 15% faster with it, and now with the shell
  holder on a shotgun too (its "fire 40% faster" had no effect any more). Goes on without tools; the Mosin and M1903
  take it or the leather cheek pad. Found fitted now and then, and among Guns of Marz's stock accessories.
- Cheek pads and risers, fitted with a screwdriver: with a magnified scope each shortens the aiming time by 5 and
  raises the hit chance by 3%. The lace-on leather pad of the M1D Garand (Mosin-Nagant, M1 Garand, M1903, M14, SKS),
  the Russian UP-1 clamp-on riser (AK-47, AK-74, RPK, RPK-74, RPD), HK's moulded cheek piece (MP5A2, G3), a laced
  nylon rest with a foam roll (Mini-14, AC-556, Camp Carbine, FAL), an adjustable saddle with star knobs (Universal
  Cheek Pad: M16A1, M16A2, M16A3, M16A2 M203, AR-15, SR-25, MP5A2, G3, AUG A1; with the add-on the Mk 11 and the other
  AUGs) and a polymer AUG riser with two star knobs (AUG A1; with the Post-93 add-on also the A3, Para and HBAR, and a cap
  riser for the P90 TR). Guns whose stock has a cheek rest of its own (PSG-1, SVU; with the add-on the PS90, SV-98, Mk 14
  and both MDRx) get the same bonus with a magnified scope. Found beside the scopes (the UP-1 with the Russian
  attachments); sawing off the Mosin's stock hands its pad back
- Pads for the end of the stock, fitted with a screwdriver and together with a cheek pad if you like: a ribbed rubber
  shoe for the P90 (with the add-on the P90 TR and PS90) and a rubber block for the AUG A1 (with the add-on the A3,
  Para and HBAR). Automatic fire spreads 10% less and the hit chance is 2% higher. Found where the game's own recoil
  pads would be
- Shotgun chokes on the 12 gauge muzzle mount, in the same slot as the other muzzle parts (one or the other): a full choke (pellet spread -0.4, range +2, vanilla's numbers), an improved cylinder choke (-0.2, +1) and a spreader choke (+0.4, range -2) for a wider pattern up close, on every shotgun that takes the mount. Found where the muzzle devices are
- Guns of Marz's MP5 is named for what it is, the MP5A3 (retractable stock). In game no gun name carries its maker, Guns of Marz's included, and every pistol's ends in "Pistol": the Remington 870 shows as "Model 870 Shotgun", the Colt M1911 as "M1911 Pistol", the Steyr AUG A1 as "AUG A1 Assault Rifle"; this list gives the full names
- Follows Guns of Marz's November 2026 update on every gun of this mod and the Post-93 add-on: each gun has its
  class's optimal range (submachine guns 3-11 tiles, machine pistols 2-10, carbines 4-13 or 5-14, assault rifles 7-17,
  battle rifles and machine guns 9-20, marksman rifles 11-23, the SV-98 as the M24 14-28, pistols 2-8); stocks,
  foregrips, scopes and the AUG's sight give Guns of Marz's flat bonuses (and Aiming Time never drops below 5), the
  built-in bipods change no stats as Guns of Marz's do; every semi-automatic and bolt gun fires one shot per click;
  suppressors wear (a bar on the gun's tooltip shows how far), break and are repaired with a Repair Pack or a
  second can, broken ones too, and a found suppressor or muzzle device comes with its mount; scopes, lasers, lights, foregrips, bipods, suppressors and muzzle devices need no tool
  once their mount is on; the two-handed guns with a short front end (UMPs, Vector .45, AUGs, MDRx, PS90, SVU, Groza-1 and
  Groza-4, F2000s, A-91Ms, ASh-12, VKS, 9A-91, VSK-94, SCAR-L, M8, Banshees, PPSh-41, M3) are held with Guns of Marz's MP5 / FAMAS stance and its foregrip stance; the AUG's and MP7A1's front
  grips fold with Gunworks' Swap; the M249, SCAR-L, MDRx .223 and HK416 take both sides of Guns of Marz's jungle-taped
  STANAG pair and draw its new long magazines; the HK416, HK417s, SR-25, Mk 11 and Colt 635 hold their bolt open after the last
  round, and the reload that follows ends with a slap on the bolt catch, as on Guns of Marz's M16s and M4A1
- Gunworks fix: on a server, a gun switched to its underbarrel weapon (the M203, GP-25 and other grenade launchers)
  or back stays in its hotbar slot (it fell off the hotbar; sandbox option Underbarrel Switch Keeps the Hotbar Slot,
  on by default)
- Guns of Marz fixes: the Karabiner 98k bayonet fits the guns the other bayonets fit, and the overpressured 5.56's
  automatic fire spread penalty applies; on 22 guns the muzzle flash and the bullet start at the end of the barrel
  (they started a little ahead of it or inside it); opening and packing ammo boxes, cartons and crates can be done
  while walking again (since 42.22 the game ignores the old walking setting Guns of Marz's recipes use); on a server,
  racking after a reload no longer leaves the gun saying "Chamber is open" with a round chambered (a Gunworks timing
  bug that cut racks short for skilled characters, seen most on the UMPs, Vectors and SCARs), and a rack cut short (a
  trigger pull or a sprint while the bolt is back) closes the bolt instead of leaving the gun stuck on that message;
  a gun still left that way with no bolt to close is freed by pulling the trigger, and on a server the M16s, M4A1,
  CAR-15, XM177, AR-15, SKS and M1 Garand show their bolt held open after the last round (it was drawn closed while
  the gun counted as open); the AA-12's side rails,
  lights and lasers and the G36's bipod are drawn (they were fitted invisibly), the M16A2 takes the AimRight laser its
  loot already gave it, and the PSG-1 and SVD the Stub, MKC and MK2 foregrips theirs gave them; the shell holder
  also fits the Remington 870, Mossberg 590 and Trench Gun stocks (sometimes found on them); the bipod no longer fits the G36C, M4A1, XM177 or the MP5s (it overlapped the foregrip or had
  no room), and a bipod already fitted on one comes off and lies beside the gun (sandbox option Update Parts on Saved
  Guns, on by default, which also swaps the old 9mm SMG mount and fits the ASh-12's side rails on one found before 3.30.1; off once a world has been played through saves the
  checks); the FAMAS's scopes, rails, foregrips, muzzle parts, bayonet and magazine sit on the gun again (Guns of
  Marz's December 2026 update made the gun smaller but left them where they were, up to 3 cm off)
- Sawn-off stocks: the break-action shotguns (Double Barrel, Stevens 555, TOZ-34) can have their wooden stock sawn
  off behind the pistol grip with any saw (Saw Off Shotgun Stock); lighter and quicker to aim in, but less accurate
  and slower between shots; with sawn-off barrels too they fit a holster. The sawn-off stock and barrel ends are kept
  as offcuts: wood to burn or make charcoal, steel to smelt. The Stevens 555's and TOZ-34's sawn-off barrels handle
  like the Double Barrel's (GoM gave only those any stats)
- Mosin-Nagant Obrez: Guns of Marz's Mosin-Nagant can have its stock sawn off (Saw Off Rifle Stock, any saw) and its
  barrel and forend sawn off ahead of the rear sight (Saw Off Rifle Barrel, a metal saw), each on its own. The short
  barrel hits less hard, reaches half as far, is louder with a bigger flash and loses the bayonet lug, but aims in
  faster; with both cuts it fits a holster. The stock, barrel and forend are kept as offcuts
- A sawn-off gun is named and drawn for what was cut ("Mosin-Nagant Obrez", "Sawn-Off Double Barrel Pistol"), with its
  own icon
- Guns held like a pistol (Post-93's MP7s and P90) hang the right way up on attachment slots other mods add, such as
  Plysken Attachments Reborn's backpack slots, and sawn-off shotguns in modded holsters (sandbox option)

## FN M249 Light Machine Gun and belt links

- FN M249 Light Machine Gun (the 1993 PIP gun): full auto at 750 or 1000 rounds a minute (its gas regulator), fed from
  its own 200-round box or, in an emergency, any of Guns of Marz's STANAG magazines (which jam twice as often),
  integrated bipod; found where Guns of Marz's M60 is (army zombies, army storage, heavy army trucks), with its boxes
- Guns of Marz's Picatinny rails fit all four sides, on the feed cover and round the handguard: its optics (all but
  the four longest scopes, which would reach the carrying handle), foregrips, lights and lasers
- Guns of Marz's AR muzzle mount with its flash hider, compensator and muzzle brake (no suppressor)
- Belt links: filling the M249's 200-round box or Guns of Marz's M60 100-round box now takes one belt link per round
  (M27 links for the M249, M13 for the M60). Unloading a round gives its link back; a fired round's link comes out with
  its casing and goes wherever the casing goes: with Hot Brass it flies out of the gun and lands like the casing
  (gone after landing if Hot Brass's Persistent Casings is off, in the seat if you shoot from a vehicle), with Ammo
  Maker it ends up with its casing (your brass catcher, the floor, or Hot Brass's throw) and is cleaned up after
  Ammo Maker's Dropped Casings Lifetime like the casings, and with neither (no casings in vanilla) it is gone. A round racked out takes its link with it, into your inventory or
  out of the gun with Hot Brass. A belt box found loaded counts as linked
- Links come in boxes (200 M27, 100 M13) in the M249 and M60 kits and in army ammunition storage, or are made at any
  surface from a small sheet of metal with sheet metal snips, a hammer and a metalworking punch (Make M27 5.56mm or
  M13 7.62mm Belt Links, Metalworking 2: 50 M27 or 40 M13 links)
- Links can be switched off (sandbox option): the belt boxes then load like any magazine, and no link boxes are found

## IMI Uzi, Mini Uzi and Micro Uzi

- IMI's Uzi, Mini Uzi and Micro Uzi, all held one-handed like the MP5K and MAC-10; the Uzi is carried on the back, its
  metal stock folding under the receiver, the Mini and Micro fit a holster (the Micro also an ankle holster), their
  stocks folding along the right side: automatic at 600, 950 and 1200 rounds a minute, or single shots
- One set of IMI magazines fits all three: 20, 25 and 32 rounds, long 40 and 50-round magazines and Beta's 100-round
  C-Mag twin drum
- Every 9mm suppressor (the AWC Mk9, Guns of Marz's M&P and Shh9) fits all three on the 9x19mm muzzle mount
- Guns of Marz's Picatinny rails fit the Uzi and Mini Uzi as short clamp-on rails: on the top cover for red dots (the
  Mini Uzi only the Reflex S2, the others reach its cocking knob), under the handguard for foregrips and on its left
  for lights; none on the Micro Uzi
- Found with Guns of Marz's short SMGs (gun stores, pawn shops, survivalists, bandits); the Uzi also with its police
  SMGs and on SWAT zombies, and with its criminals' guns (criminal zombies, bandit bags, pawn shops, stashes); the long
  magazines and the C-Mag with its high-capacity magazines

## Steyr TMP

- Steyr TMP, the Austrian polymer machine pistol of 1992, held one-handed like the MP5K and MAC-10 and fitting a
  holster, its front grip moulded in: automatic at 900 rounds a minute, or single shots
- Its own 15 and 30-round magazines (the 15 flush with the grip)
- Every 9mm suppressor (the AWC Mk9, Guns of Marz's M&P and Shh9) fits it on the 9x19mm muzzle mount
- Guns of Marz's optional Picatinny rails on top (its red dots), left (lights) and right (lasers), drawn as short rails sized to the gun
- Found with Guns of Marz's short SMGs (gun stores, pawn shops, survivalists, bandits)

## Knight's Armament SR-25

- Knight's SR-25 Match of 1990, Eugene Stoner's 7.62x51mm sniper rifle on the AR-10 pattern: a 24-inch match barrel
  in a free-float tube, semi-automatic, on Guns of Marz's AR-15 receiver
- Its own 3.5-10x scope and a folding bipod built in (deployed, it rests the rifle on low walls and tables, as
  Guns of Marz's bipods do)
- Knight's 20-round magazine; with the Post-93 add-on, Magpul's PMAGs and D-50 drum fit it too, and the SOCOM762-RC
  suppressor. The 7.62x51mm muzzle mount and its brakes, compensators and flash hiders fit it without the add-on
- Found where Guns of Marz's PSG-1 is (mercenary snipers, imported rifles), with its magazines and boxes

## Steyr AUG A1

- Steyr AUG A1, the green Austrian bullpup of 1977 (imported to the US until 1989): automatic at 700 rounds a minute
  or single shots, its integral 1.5x scope, and a front grip that folds forward under the barrel (Gunworks' Swap in
  the gun's menu and the firearm radial; unfolded, it steadies aim and automatic fire)
- Its own translucent 30 and 42-round magazines and Beta's 100-round C-Mag twin drum
- Guns of Marz's Picatinny Rail fits as a short rail on either side of the receiver: lights on the left, lasers on the
  right (no top rail: the integral scope is the optic)
- Guns of Marz's AR muzzle parts: its muzzle mount, flash hider, compensator, muzzle brake and 5.56mm suppressors
- Found with Guns of Marz's imported rifles (gun stores, pawn shops, police evidence, survivalists, rifle cases), with
  .223 boxes; the 42-round magazine and the C-Mag with its high-capacity magazines

## Glock 21

- Glock 21, Glock's .45 of 1990 as it was in 1993 (second generation: no accessory rail, no finger grooves): its own
  13-round magazine, Guns of Marz's pistol sights on its Beretta mount, its pistol lasers and lights under the frame,
  its .45 muzzle mount and P45 suppressor
- Found where Guns of Marz's Glock 17 is (civilian and police handguns) and with its imported pistols in gun stores,
  with .45 boxes

## Walther PPK

- Walther PPK in .22 LR, the post-war West German pistol: its own 8-round magazine with the finger rest, brown
  Walther grips, the safety lever on the slide
- Small enough for an ankle holster
- No attachments: no rail and no threaded barrel
- Carried by civilian zombies and found with Guns of Marz's imported pistols in gun stores, with .22 LR boxes

## Tokarev TT-33

- Tokarev TT-33 in 7.62x25mm, the Soviet service pistol as the wartime Tula gun: its own 8-round magazine, black
  ribbed grips with the star, a lanyard loop at the heel
- Hits like Guns of Marz's 9mm service pistols, a little louder; takes the Steel Core and Subsonic loads
- No attachments: no rail and no threaded barrel
- A war bring-back and a surplus import: found with Guns of Marz's wartime guns and with its imported pistols in gun
  stores, with 7.62x25mm boxes

## PPSh-41

- PPSh-41 submachine gun in 7.62x25mm: the slotted barrel jacket and its muzzle compensator, a wooden stock, the
  cocking handle running with the bolt
- Its 71-round drum and the 35-round curved box magazine
- Automatic at about 900 rounds a minute, with single shots on its selector; reloaded and held as Guns of Marz's
  Thompson
- No attachments: no rail and no thread
- Found with Guns of Marz's wartime guns (Thompson, BAR, Garand, Mosin), with 7.62x25mm boxes

## Skorpion vz. 82

- Skorpion vz. 82 machine pistol in 9x18mm Makarov, the Czechoslovak army's 1982 version of the little Skorpion:
  held one-handed and holstered like the MP5K and MAC-10, its wire stock folded over the top or swung open, the
  orange-brown wooden grip
- Straight steel magazines of 12 and 24 rounds, and a long 30
- Automatic at about 850 rounds a minute, with single shots on its selector; light and easy to hold on target, and
  it hits softer than the 9mm machine pistols
- Both cocking knobs run with the bolt, and the cases fly up out of the top
- No attachments: no rail and no threaded barrel
- A smuggled gun: found with Guns of Marz's Russian guns (drug labs, stashes, police evidence, survivalists' and bandits' vehicles), with 9x18mm boxes; with Extend Loot Areas on, with the short submachine guns instead (gun stores, pawn shops, bandit bags, shoulder holsters); its 30-round magazine with the other long magazines

## RPK and RPK-74

- RPK (7.62x39mm, 1961) and RPK-74 (5.45x39mm, 1974), Kalashnikov's squad machine guns built on Guns of Marz's AK-47
  and AK-74: the long heavy barrel, the club-foot stock and a folding bipod (deployed, it steadies automatic fire as
  Guns of Marz's bipod does), automatic at 600 rounds a minute or single shots
- The RPK takes its own 40-round magazine and 75-round drum (both fit Guns of Marz's AK-47 too) and Guns of Marz's
  AK-47 magazines; the RPK-74 takes Guns of Marz's AK-74 magazines (its Bakelite 45 is the RPK-74's own)
- Guns of Marz's AK mount and its optics, its AK muzzle mount and the PBS-1 suppressor (with it, the US Subsonic round
  cycles the RPK as it does the AKs)
- Found where Guns of Marz's AK-47 and AK-74 are in the world (drug labs, police evidence, survivalists, bandits,
  late gun finds), with their magazines and boxes; the 40 and the drum also with its high-capacity AK magazines

## RPD

- RPD (7.62x39mm), Degtyaryov's belt-fed squad machine gun as first made: its 100-round belt drum under the gun,
  automatic only at 700 rounds a minute, a folding bipod (it rests the gun on low walls and tables, as Guns of Marz's M60's), and the
  first model's operating handle, which moves back and forth with every shot
- The US Subsonic round needs racking after every shot in it (no PBS-1 fits)
- Found with the RPKs, with its drums and boxes

## SVU

- SVU (7.62x54mmR), the bullpup Dragunov of 1991 in its first, semi-automatic form, built on Guns of Marz's SVD: the
  shortened barrel with its three-chamber muzzle brake, the butt behind the magazine, the grip and trigger under the
  handguard, the cheek rest on the receiver cover
- Folding iron sights, raised without an optic and folded down under one
- Guns of Marz's SVD magazine, its AK mount on the SVU's side rail (moved forward, as on the real gun) and its optics
- Found where Guns of Marz's SVD is (Russian rifles, mercenary snipers), with its magazines and boxes

## FN P90

- FN P90 as FN made it from 1990: its ring sight on top, the 50-round magazine lying along the top of the gun, held
  one-handed like the MP5K, automatic at 900 rounds a minute or single shots, 5.7x28mm SS190 rounds that pierce
- Guns of Marz's Picatinny rails fit it as short rails: on its sides for lights (left) and lasers (right); no top
  rail, the ring sight is its sight
- The SP90 suppressor and its 5.7x28mm muzzle mount with the Post-93 add-on
- Found with Guns of Marz's police SMGs and on SWAT zombies, with its magazines and SS190 boxes; SS190 boxes and
  cartons also in police, SWAT and gun store storage

## Makarov PM

- Makarov PM in 9x18mm Makarov, the Soviet army and police pistol: its own 8-round magazine, the brown grip with the
  star, the safety on the slide
- Hits a little softer than Guns of Marz's 9mm service pistols, quieter, light and quick to aim
- No attachments: no rail and no threaded barrel
- Small enough for the ankle holster, as Guns of Marz's Detective .38
- A legal import from 1991 (East German and Bulgarian surplus): carried by civilian zombies and sold in gun stores
  with Guns of Marz's imported pistols, with 9x18mm boxes

## M3 submachine gun

- M3A1 "grease gun" in .45 ACP, the US Army's submachine gun of 1944 and still the tank crews' gun in 1993: a
  stamped steel tube with the long ejection cover it is cocked through (no crank), the checkered steel grip, its
  sliding wire stock with the loop butt (in or out, as Guns of Marz's MAC-10 stock)
- Its own 30-round magazine, and Guns of Marz's MAC-10 30 and 40 fit it (the .45 MAC-10 was built round the M3's
  magazine); its own 30 fits Guns of Marz's MAC-10 too
- Automatic only, as the real gun, at a slow 450 rounds a minute, easy to keep on target; reloaded and held as Guns of Marz's Thompson
- The .45 muzzle mount and the .45 muzzle parts on its barrel; no rail
- Found in army gun storage and army trucks (Fort Knox's tank crews) and with Guns of Marz's wartime guns, with its
  magazines and .45 boxes

## Colt 635

- Colt's Model 635 9mm submachine gun (1982; US police, the DEA, the Marshals), built on Guns of Marz's XM177 with the
  A2 upper's brass deflector behind the ejection port and, as on the real gun, no forward assist: its sliding
  stock, the AR charging handle, the bolt held open on the last round, automatic at 900 rounds a minute or single shots
- Takes the Uzi magazines (Colt's 9mm magazines are made from Uzi ones): 20, 25, 32, 40, 50 and the 9mm C-Mag
- Guns of Marz's rails, optics, foregrips, lights and lasers as on its XM177; the 9mm muzzle mount and parts
- Found with Guns of Marz's police SMGs and on SWAT zombies, with Uzi magazines and 9mm boxes

## AC-556

- Ruger's AC-556, the select-fire Mini-14 sold only to police and government (1979), built on Guns of Marz's Mini-14:
  the fire selector on the right of the receiver, a bayonet lug under the barrel, automatic at 750 rounds a minute,
  three-round bursts or single shots
- Takes the Mini-14's magazines: Guns of Marz's 10, 20 and 30, Beta's 100-round C-Mag, with the Post-93 add-on
  ProMag's 65-round drum
- Guns of Marz's top rail and optics, and its optional bottom, left and right rails on the forend for foregrips,
  lights and lasers (the Mini-14 has only the top one); its AR muzzle mount and cans, and the real AR muzzle devices
- Found with Guns of Marz's police rifles, with Mini-14 magazines and 5.56 boxes

## Galil ARM and SAR

- IMI's Galil of 1972 in 5.56x45mm, both forms: the ARM (the squad rifle: long barrel, wooden handguard, folding bipod
  with its wire cutter, folding carrying handle) and the short SAR
- The milled receiver with the charging handle bent up beside the gas tube, the side-folding tubular stock (Guns of
  Marz's FNC stock), the thumb selector over the grip
- Their own 35-round magazine and the ARM's 50-round one; both fit both guns
- Automatic at 650 rounds a minute or single shots; the ARM's bipod rests on walls and tables
- Guns of Marz's optional top rail with the FNC's optics, its AR muzzle mount and cans, and the real AR muzzle devices
- Action Arms imported both as semi-automatics until 1989: found with Guns of Marz's imported rifles in gun stores,
  with their 35s and .223 boxes; the 50 comes loose beside the long STANAGs

## PKM

- Kalashnikov's general-purpose machine gun of 1969 in 7.62x54mmR: its 100-round belt box hung under the receiver, the
  wooden carrying handle on the barrel, the folding bipod, the skeleton stock
- Automatic only at 650 rounds a minute; hits like Guns of Marz's M60, a little steadier and famously reliable
- Reloaded as Guns of Marz's M60; its belt does not come apart, so it needs no belt links
- The belt's last rounds run from the box into the gun, fewer as it empties
- Its side rail takes Guns of Marz's AK mount and every AK optic, seated at the back of the receiver
- Found with Guns of Marz's Russian guns beside the RPKs and the RPD, with its boxes and 7.62x54mm boxes

## OTs-02 Kiparis

- Tula's 9x18mm Makarov submachine gun, made for the Russian police from 1991: its wire stock folds up and over the
  receiver, its magazine sits ahead of the trigger guard, the early orange grip
- Its own 20 and 30-round magazines; automatic at 850 rounds a minute or single shots
- Held like a pistol and holstered, as the Skorpion; reloaded as Guns of Marz's MP5K
- Its threaded barrel takes the 9x18mm muzzle mount and the 9x18mm muzzle parts
- A smuggled gun in 1993: found with Guns of Marz's Russian guns (with Extend Loot Areas, in the short SMG places
  beside the Skorpion), with 9x18mm boxes

## Sa vz. 26 and vz. 24

- Czechoslovakia's 7.62x25mm Tokarev submachine guns of 1951, the first with the bolt wrapped round the barrel and the magazine in the grip: the vz. 26 with a folding steel stock whose pierced butt plate hangs under the barrel as a foregrip, the vz. 24 with a fixed wooden stock
- One 32-round magazine for both; automatic at 650 rounds a minute or single shots
- Held like a pistol and carried on the back, as the Uzi; reloaded as Guns of Marz's MP5K
- The vz. 26's stock opens for a steadier aim; the vz. 24 has that steadiness always and weighs a little more
- Cold War army guns: found with Guns of Marz's Russian guns (with Extend Loot Areas, beside its wartime guns), with 7.62x25mm boxes

## PM-63 RAK

- Poland's 9x18mm Makarov machine pistol of 1963: it fires from an open slide that carries both sights and ends in a spoon-shaped compensator, the magazine sits in the grip
- Its own 15 and 25-round magazines; automatic at 650 rounds a minute or single shots
- Held like a pistol and holstered, as the Kiparis; reloaded as Guns of Marz's MP5K
- One action pulls the stock out and swings the foregrip down, for a steadier aim; the stock hangs low when out, as the real one does
- A Warsaw Pact service gun: found with Guns of Marz's Russian guns (with Extend Loot Areas, in the short SMG places beside the Skorpion and Kiparis), with 9x18mm boxes

## APS Stechkin

- Igor Stechkin's 9x18mm Makarov automatic pistol of 1951: a big service pistol that fires single shots or bursts at 750 rounds a minute, chequered red-brown grips
- Its own 20-round magazine
- Its brown bakelite holster-stock clips onto the back of the grip (a screwdriver, as Guns of Marz's pistol stocks): steadier and quicker to aim, as Guns of Marz's Beretta stock
- A little more damage and range than the Makarov PM from its longer barrel, slower to raise; automatic fire from a pistol spreads wide
- A Soviet service pistol: found with Guns of Marz's Russian guns (with Extend Loot Areas, beside its imported pistols), with 9x18mm boxes and now and then its holster-stock

## SP101

- Ruger's small stainless revolver of 1989, in three versions, each with its own cylinder and speedloader
- SP101 2.25-inch .357 Magnum: five shots of .357 Magnum or .38 Special, small enough for the ankle holster; loud and hard to aim
- SP101 3-inch .357 Magnum: the same five shots, a little more damage, range and accuracy; too long for the ankle holster
- SP101 4-inch .22 LR: six shots, an adjustable rear sight, light recoil and a quiet report
- The .38 / .357 and .22 LR muzzle mounts with their brakes, compensators and flash hiders; no suppressor, as on every revolver, and no rail
- The .357s turn up with Guns of Marz's civilian and police revolvers (on zombies, in pawn shops, behind bars, in rangers' and police cars), the .22 with the civilian ones only

## 10/22 Carbine and International

- Ruger's .22 LR self-loading rifle of 1964, light, quiet and with next to no recoil, in two versions that shoot alike: the 10/22 Carbine with its barrel band, and the 10/22 International of 1966-69 with its walnut stock to the muzzle
- Its flush 10-round rotary magazine and curved 25 and 30-round ones; with the Post-93 add-on also Ruger's own BX-25 (2011)
- A top rail for Guns of Marz's optics; the .22 LR muzzle mount with the small-bore muzzle parts and the TS-6 suppressor
- Found with Guns of Marz's civilian and hunting rifles (gun stores, hunters' lockers and trucks, ranger stations), with its 10-round magazines and .22 LR boxes; the long magazines turn up loose with Guns of Marz's high-capacity ones

## Ammo Maker (optional)

Used when it is enabled, as in Guns of Marz. Without it the new rounds cannot be made.

- Recipes for every new round
- Soft point bullets: Make Soft Point Bullet
- Birdshot pellets: Pour Birdshot Pellets
- Flechettes: Make Flechettes (20 nails, pliers and a file)
- Ammo part cartons and crates (sandbox option, on by default): 15 boxes or bags of one kind of Ammo Maker part
  (bullets, casings, fired casings and hulls, primers, hulls, slugs, pellets or filler) pack into a carton and 5
  cartons into a crate, and back (Place Ammo Part Boxes in Carton / Crate, Open Carton / Crate of Ammo Part Boxes).
  Made by players only, never found. Off = no packing, those already packed can still be opened

Removing Ammo Maker from an existing save deletes Ammo Maker's own items (gunpowder, casings, bullets, tools) as
players log in and areas load, as for any removed mod. Guns of Tien's rounds stay.

## Hot Brass - Ammo Crafting (optional)

Used when it is enabled. It has recipes of its own for some of this mod's and Post-93's rounds; every other round
gets one here, written like its own:

- Assemble at its Reloading Bench from the brass the gun throws (the casing Hot Brass throws for that round: its own, or one of ours named for the round where it has none), a projectile,
  primers and gunpowder; Disassemble on any surface with pliers or vise grips gives them back
- Each round on its calibre's projectile, primers and powder (a subsonic load a powder less, a +P load one more).
  Where it has no projectile of the calibre, the nearest one: the 7.62x39mm's for the 7.62x25mm Tokarev, the 9x19mm's
  for the 9x18mm Makarov, the .308's for the 6.8x51mm and the .45-70's for the 12.7x55mm (two for the PD-12)
- Flechette shells take 10 uses of a flechette pouch (Make Flechettes: 20 nails, pliers and a file), Dragon's
  Breath shells 9 magnesium shavings

## Optional add-on: Post-93

Enable *GoM Extension: Guns of Tien - Post-93* as well.

- H&K MP7A1 and MP7A2: 20, 30 and 40-round magazines, 60-round drum, collapsible stock, suppressor; the A1 with its folding front grip, the A2 with a rail handguard that takes Guns of Marz's foregrips
- FN P90 TR: 50-round magazine, suppressor
- FN PS90 Carbine: the P90 with the PS90's 16-inch barrel, long flash hider and cheek riser and an M-LOK handguard, held two-handed like a rifle; the P90's magazine and suppressor, Guns of Marz optics on the top rail, its lights and lasers on the handguard's sides and its foregrips under it
- The MP7s and the P90 TR held one-handed like Guns of Marz's MP5K; carried on the back, take Guns of Marz optics,
  lights and lasers
- FN Five-seveN pistol (Guns of Marz's own gun, shown as "Five-SeveN Pistol"): 20 and 30-round magazines and ProMag's 55-round drum (rare), its own SFN-57 suppressor,
  takes Guns of Marz's pistol sights, pistol lasers and pistol lights
- H&K UCP Prototype: the MP7's 4.6x30mm companion pistol that H&K never sold, 20-round magazine and a small 40-round drum, takes the MP7's
  suppressor and Guns of Marz's pistol sights, pistol lasers and pistol lights
- FN SCAR-L (Mk 16) and SCAR-H (Mk 17, long barrel) in flat dark earth: side-folding stock, rails all round for Guns of Marz optics, foregrips, bipods, lights and lasers; the SCAR-L takes Guns of Marz's STANAG magazines and AR muzzle parts, the SCAR-H its own 20 and 10-round magazines, a 50-round drum and an SOCOM762-RC suppressor
- H&K UMP45 and UMP9: one polymer body with each gun's own magazines (UMP45 25, 20 and 10-round translucent .45 ACP magazines; UMP9 30-round 9mm), side-folding stock, two-round burst, rails all round for Guns of Marz optics, foregrips, lights and lasers; the UMP45 takes Guns of Marz's .45 muzzle mount and P45 suppressor, the UMP9 the AWC Mk9
- Steyr AUG A3, AUG Para and AUG HBAR on the A3 receiver: a short top rail and a right-side rail for Guns of Marz optics and lasers, Guns of Marz's Picatinny Rail on the left for its lights, the AUG's folding front grip; the A3 (green) takes the AUG A1's 30 and 42-round magazines and C-Mag and Guns of Marz's AR muzzle parts, the 9mm Para (sand) Steyr's 25 and 32-round magazines and the AWC Mk9, the 7.62x39mm HBAR (green) a heavy barrel, a folding bipod, Steyr's 30-round magazine and a 50-round one
- KRISS Vector .45 (flat dark earth, held two-handed) and 9mm (sand, held one-handed like Guns of Marz's MP5K), the Super V submachine guns: Glock magazines (the .45 the Glock 21's 13 and KRISS's 30-round extended magazine, the 9mm Guns of Marz's Glock 17 17, Glock's 33 and KRISS's 40-round extended magazine; the long ones fit the Glock 21 and Guns of Marz's Glock 17 too; drums for both: ProMag's 40-round drum for the .45s and the Glock 21, Magpul's 50-round D-50 and Beta's 100-round C-Mag twin drum for the 9mms and Guns of Marz's Glock 17), side-folding stock, two-round burst at about 1200 rounds a minute with little recoil, top and bottom rails for Guns of Marz optics and foregrips, Guns of Marz's Picatinny Rails on both sides for its lights and lasers; the .45 takes Guns of Marz's .45 muzzle mount and P45 suppressor, the 9mm the AWC Mk9
- KRISS Vector .45 Carbine (the Vector CRB Enhanced): the Vector .45 with an M-LOK handguard, a 16-inch barrel in a long shroud and an M4-type stock on a folding adapter, held two-handed; the same magazines, rails and muzzle parts, Guns of Marz foregrips under the handguard, harder-hitting, steadier, longer-ranged and quieter
- KRISS Vector 9mm Pistol (the Vector SDP): the Vector 9mm without its stock, with an end cap and sling swivel and a thread protector, held one-handed like Guns of Marz's MP5K; the same magazines, rails and AWC Mk9, less steady and shorter-ranged, quicker to bring up
- Desert Tech MDRx .223 and .308, semi-automatic bullpup rifles: the .223 (black, 16-inch barrel, ejects to the right) takes Guns of Marz's STANAG magazines and AR muzzle parts, the .308 (flat dark earth, 20-inch barrel, ejects forward) Magpul's 10, 20 and 25-round PMAG magazines and its 50-round D-50 drum, and the SCAR-H's SOCOM762-RC suppressor; a top rail for Guns of Marz optics, its optional left and right Picatinny rails (short M-LOK sections) for lights and lasers, foregrips under the .223's handguard, and on the .308 BLK LBL's ALX handguard with a built-in folding bipod (Guns of Marz's bipods do not fit the MDRx); the .308 also takes the SR-25's 20-round magazine
- H&K HK416 D14.5RS, the piston-driven M4 of 2004: a 14.5-inch barrel, H&K's free-floating rail system with rails on all four sides for Guns of Marz optics, foregrips, bipods, lights and lasers, H&K's six-position stock and grip, automatic at 850 rounds a minute; its flip-up iron sights fold away under an optic; takes Guns of Marz's STANAG magazines and AR muzzle parts
- Walther's HK416 .22 Tactical Pistol (about 2009 to 2018), the HK416 as a .22 LR pistol, shown as "HK416 .22 Quad Rail Pistol": held one-handed like Guns of Marz's MP5K, no stock, a short quad rail for Guns of Marz optics, foregrips, lights and lasers, H&K-style sights that come off under an optic, and a long round barrel shroud; semi-automatic with almost no recoil; H&K's 10, 20 and 30-round .22 LR magazines; .22 LR boxes turn up wherever 9mm boxes do
- H&K HK417, the HK416's 7.62x51mm big brother of 2006, as the 16-inch "HK417 Battle Rifle" (Recce) and the 20-inch "HK417 Marksman Rifle" with a longer rail system: H&K's free-floating rails on all four sides for Guns of Marz optics, foregrips, bipods, lights and lasers, H&K's six-position stock and grip, automatic or single shots at 600 rounds a minute; H&K's own translucent 10 and 20-round magazines and its 50-round drum; the SCAR-H's 7.62x51mm muzzle mount and SOCOM762-RC suppressor; flip-up iron sights that fold under an optic
- Flip-up iron sights follow the optic on the MP7s, the SCARs and the Vectors too, as on the HK416: up with no optic, both folded down under any optic (the rear taken off where an optic's mount needs its spot on the rail)
- Knight's Mk 11 Mod 0, the SR-25 as US special forces adopted it in 2000: a 20-inch barrel, Knight's rail handguard with rails on all four sides for Guns of Marz optics (its sniper scopes need no mount), foregrips, bipods, lights and lasers, semi-automatic; takes the SR-25's 20-round magazine, Magpul's PMAGs and D-50 drum and the SOCOM762-RC suppressor
- Mk 14 EBR (2004), the US Navy's M14 with an 18-inch barrel in Sage's aluminium chassis: Guns of Marz's M14 magazine, automatic or single shots, a telescoping stock (steadier pulled out), rails on all four sides for Guns of Marz optics, foregrips, bipods, lights and lasers, the M14's reload; takes the SOCOM762-RC suppressor and the 7.62x51mm muzzle devices
- Saiga-12K (1997), Izhmash's 12 gauge Kalashnikov with the short barrel: semi-automatic, every 12 gauge shell (buckshot, slugs, birdshot, Dragon's Breath) from its own 5 and 8-round box magazines and MD Arms' 20-round MD-20 drum (rare: now and then on a found gun or with Guns of Marz's high-capacity magazines), the AK reload, the charging handle running with the carrier on each shot, a stock that folds onto the left side (folded: Aiming Time +4, Hit Chance -8%), the AK side mount for Guns of Marz optics; takes the 12 gauge muzzle mount with its chokes, brake, compensator and flash hider, and SilencerCo's Salvo 12
- Desert Eagle Auto Prototype, an invented one: the real Desert Eagle was only ever semi-automatic. Today's Mark XIX in copper plating with an 8-inch barrel and a fire selector: automatic or single shots at 600 rounds a minute, Guns of Marz's Desert Eagle magazines (8 and 12 rounds) and reload, and an invented 30-round drum that fits Guns of Marz's Desert Eagle too (found with its high-capacity magazines, now and then on a found gun), a little more damage and range than its gun, slower to aim, jams and wears a little more; top and bottom rails built in (Guns of Marz's pistol sights and scope without its Heavy Pistol Rail, its red dots on top; a foregrip, or a pistol light or laser below); takes the .50 AE muzzle mount and its parts; fits a holster
- M7 (2022), the US Army's new rifle, SIG's MCX-SPEAR in 6.8x51mm with a 13-inch barrel: its own 20 and 25-round magazines, automatic or single shots at 650 rounds a minute, hits between a 5.56mm rifle and a 7.62x51mm battle rifle (about a tenth under the 7.62) from a lighter gun and goes through two targets, the AR reload with the bolt held open on the last round, a stock that folds onto the left side (steadier folded out), flip-up iron sights that fold down under an optic, rails on all four sides for Guns of Marz optics, foregrips, bipods, lights and lasers; takes the 6.8x51mm muzzle mount with SIG's SLX suppressor or the shorter one, or the main mod's TS-30 suppressor, TB-30 brake, TC-30 compensator and TF-30 flash hider
- M8 (2026), its carbine: an 11-inch barrel and a shorter handguard, lighter and quicker to aim, a little less damage and range, louder, with a stock that does not fold; the M7's magazines, rails and muzzle parts
- M250 (2025), the Army's 6.8x51mm automatic rifle (SIG's LMG-6.8), and the M250A1 (2026) with its 13-inch barrel (lighter and handier, a little less range, louder): belt-fed from their own 100 and 50-round pouches (a belt of their own links while Belt-Fed Guns Need Links is on), automatic or single shots at 550 rounds a minute, far lighter and quicker to aim than the M60, a folding bipod, a telescoping stock (steadier pulled out), the M7's flip-up iron sights, the M60's reload, rails for Guns of Marz optics, foregrips, lights and lasers; they take the 6.8x51mm muzzle mount and both suppressors, or the main mod's light machine gun parts (TS-LMG, TB-LMG, TC-LMG, TF-LMG)
- TsKIB SOO's OTs-14 Groza bullpups of 1994, on the AKS-74U's mechanism, automatic: the Groza-1 (7.62x39mm, long barrel; Guns of Marz's AK-47 magazines and the RPK's 40 and drum; its AK muzzle mount and PBS-1, with which 7.62x39 US Subsonic cycles it; also with a GP-25 grenade launcher, switched to from Gunworks' radial menu like Guns of Marz's M16A2 with M203, firing its 40mm grenades), the compact Groza-2 Prototype (5.45x39mm, held like a pistol, Guns of Marz's AK-74 magazines, its AK muzzle mount and PBS-1) and the Groza-4 (9x39mm, Guns of Marz's AS VAL magazines, a built-in suppressor as on Guns of Marz's AS VAL); Guns of Marz's Picatinny rail fits on the carrying handle for its optics
- Izhmash SV-98 (2000), the Russian 7.62x54mmR bolt-action sniper rifle in its green plywood thumbhole stock: its own 10-round magazine (and the 20-round one made for the A-91M 54 Prototype), a rail on the receiver for Guns of Marz optics, a bipod that folds back under the forend, worked by hand after every shot
- Ruger's BX-25 (2011), a 25-round magazine for the main mod's 10/22s: now and then on a found rifle, else with Guns of Marz's high-capacity magazines
- Izhmash SV-99 (1999), the quiet .22 LR sniper rifle with its straight-pull toggle lever and built-in suppressor, in green plywood with the open butt of its 2009 stock; a 5-round magazine, a rail on the receiver for Guns of Marz optics, a folding bipod
- KBP 9A-91 (1994), the compact 9x39mm Russian police carbine: automatic or single shots at 700 rounds a minute, its own 20-round magazine, a stock that folds over the receiver, Guns of Marz's AK side mount on the left rail for its optics, its own suppressor on the 9x39mm muzzle mount (as quiet as Guns of Marz's AS VAL)
- KBP VSK-94 (1995), the 9A-91's sniper version: the same receiver, magazine and suppressor, a skeleton stock, steadier and longer-ranged, automatic or single shots
- PP-91 Kedr (1994), Dragunov's 9x18mm Makarov submachine gun of the Russian police: held one-handed and holstered like the MP7, automatic or single shots at 1000 rounds a minute, 20 and 30-round magazines, a stock that folds over the top; it fires the main mod's 9x18mm round and this add-on's later loads; no rail and no threaded barrel
- PP-19 Bizon family (Izhmash, 1993 on), submachine guns on the AKS-74's receiver, each in its own calibre, all held as rifles with both hands and never holstered, automatic or single shots, the carrier's handle moving on each shot, Guns of Marz's AK side mount on the left rail for optics and Guns of Marz's rails that bolt on: the PP-19 Bizon (9x18mm Makarov, no stock, its 64-round helical magazine under the barrel, 650 rounds a minute), the Bizon-2-01 (9x19mm, a folding stock, a 53-round helical, 680 rounds a minute, the 9mm suppressors), the Bizon-2-07 (7.62x25mm Tokarev, a fixed stock, the barrel lengthened past a railed handguard (lights and lasers on its side rails), the real 35-round box and an invented 45-round helical, 700 rounds a minute) and the Vityaz (the PP-19-01 of 2004, 9x19mm, a folding stock, a 30-round box and the clipped pair of two, taped and parted by hand like Guns of Marz's MP5 dual magazine, 750 rounds a minute, a foregrip on Guns of Marz's bottom rail, the 9mm suppressors)
- KBP A-91M 39 (1998), the 7.62x39mm bullpup assault rifle with its 40mm grenade launcher under the barrel: Guns of Marz's AK magazines, automatic or single shots at 700 rounds a minute, switch to the launcher with Gunworks' underbarrel control (Guns of Marz's 40mm rounds), Guns of Marz's rail on the carrying handle for its optics, its AK muzzle mount, devices and the PBS-1 suppressor
- A-91M 54 Prototype, a battle rifle on the first A-91M's body with the 40mm grenade launcher over the barrel: 7.62x54mmR (a chambering the real gun never had) on the SV-98's magazines, its 10 and a 20-round one made for this rifle, a longer and heavier barrel, automatic or single shots at 600 rounds a minute, two grips joined by a frame, the launcher's own trigger under the muzzle and its sight leaf raised while the launcher is in use; Guns of Marz's rail on the carrying handle for optics, no muzzle parts
- Nikonov AN-94 (1997), the Russian 5.45x39mm assault rifle: Guns of Marz's AK-74 magazines, single shots, a two-round burst or automatic, the first two rounds of every burst and every automatic pull at 1800 rounds a minute and the rest at 600, the second round of the pair leaving before the recoil (it adds no spread), the charging handle running with the carrier on each shot, a stock that folds onto the right side, Guns of Marz's AK side mount on the left rail for its optics; the muzzle brake is fixed (no muzzle parts)
- KBP ASh-12 (2011), the Russian special forces' 12.7x55mm bullpup: its own 10 and 20-round magazines, automatic or single shots at 650 rounds a minute, hits like a 7.62x51mm rifle at shorter range, the charging handle running with the carrier on each shot; the carrying handle carries the top rail and its iron sights, and fitting any optic takes the handle off and folds the front sight (the optic goes on the receiver's own rail); Guns of Marz's foregrips on the bottom rail and its lights (left) and lasers (right) on the handguard's short side rails; it comes bare: its own compact and long suppressors and muzzle brake all need the 12.7x55mm muzzle mount
- TsKIB VKS "Vykhlop" (2002), the FSB's 12.7x55mm bullpup sniper rifle: its own 5-round magazine of the long STs-130 rounds, worked by hand after every shot, a bipod that folds into the handguard, flip-up iron sights that fold down under an optic, a rail for Guns of Marz optics; its suppressor comes off (most are found with it): very quiet with it on, loud without, and it hits a little harder bare
- KBP RSh-12 (2000s), the 12.7x55mm assault revolver that goes with the ASh-12: five of the ASh-12's rounds in a cylinder that swings out to the left, loaded from its own moon clip, double action at up to 600 rounds a minute, hits hard at short range; Guns of Marz's red dots, pistol sights and PRL-1 on its top rail and its foregrips, pistol lasers and lights on the bottom one; an optional skeleton stock (the MTs-569 carbine's: steadier) and the ASh-12's compact and long suppressors on the 12.7x55mm muzzle mount (a little louder than on the rifle)
- FN F2000 (2001), the 5.56x45mm bullpup that ejects forward: Guns of Marz's STANAG magazines, automatic or single shots at 850 rounds a minute, a built-in 1.6x sight under its cover (no other optic), Guns of Marz's AR muzzle parts and its bayonets; also as the F2000 Tactical (the cover replaced by a rail for Guns of Marz optics, with flip-up iron sights that fold down under an optic, and Guns of Marz's Picatinny rails bolted on the handguard's sides for its lights and lasers) and the F2000 with FN's LG1 grenade launcher in place of the handguard (switched to with Gunworks' underbarrel control, which raises the launcher's ladder sight; Guns of Marz's 40mm rounds; no bayonet)
- SIG Sauer M17 and M18 (2017), the US services' 9x19mm pistols in coyote tan, the M18 shorter (fits an ankle holster): SIG's 17, 21 and 23-round magazines (the 21 and 23 now and then on a found gun), Guns of Marz's pistol sights, pistol lasers and pistol lights, the 9mm muzzle mount with every 9mm suppressor and the main mod's 9mm brake, compensator and flash hider
- AR-57 PDW and AR-57 ULT Carbine (2008), the 5.7x28mm upper on an AR lower: fed from the P90's 50-round magazine lying on top, the empty cases dropping out through the magazine well, automatic or single shots at 900 rounds a minute, a telescoping stock, flip-up iron sights that fold down under an optic; the PDW short with rails all round, the ULT Carbine with a longer barrel (more range, quieter) and a slim handguard; Guns of Marz optics, lights, lasers and foregrips, the SP90 on the 5.7x28mm muzzle mount and the main mod's small-bore muzzle parts
- KelTec P50 (2021), a big 5.7x28mm pistol on the P90's 50-round magazine: semi-automatic, held one-handed like Guns of Marz's MP5K and carried on the back, Guns of Marz optics on its top rail, a foregrip or a pistol light or laser on its bottom rail, the SP90 on the 5.7x28mm muzzle mount and the main mod's small-bore muzzle parts
- CMMG Banshee Mk57 5in and 8in, short semi-automatic 5.7x28mm ARs on the Five-seveN's magazines (the 20, the 30 and the 55-round drum): a pull-out stock, flip-up iron sights that fold down under an optic, Guns of Marz optics, lights, lasers and foregrips, the SP90 on the 5.7x28mm muzzle mount and the main mod's small-bore muzzle parts; the 8in reaches further and is quieter
- 4.6x30mm DM11, Subsonic
- 5.7x28mm SS190, SB193 (Subsonic), SS197SR (Hollow Point)
- 4.6x30mm DM21 (a soft-cored ball beside the DM11)
- Later loads for older calibres: 7.62x25mm Tokarev Hollow Point; 9x18mm Makarov PMM (hot) and RG028 (Armor Piercing); 9x19mm 7N21 (Armor Piercing); 5.45x39mm 7N22 (Armor Piercing); 7.62x39mm Hollow Point; 7.62x54mm Soft Point and 7N13 (Armor Piercing); 9x39mm PAB-9 (Armor Piercing, a cheaper and weaker penetrator than the SP-6); .30-30 FTX (Polymer Tip, reaches further); .50 AE Hollow Point
- 12.7x55mm PS-12 (heavy subsonic, the ASh-12's standard round, hits 2 targets), PS-12A (light and supersonic: weaker, reaches further, louder), PS-12B (Armor Piercing, up to 5 targets) and PD-12 (two bullets a shot), found only with the ASh-12; with Hot Brass they throw 12.7x55mm casings of their own
- 12.7x55mm STs-130 for the VKS: STs-130 (the standard round, hits 2 targets), PT (sniper: hits more often), PT2 (solid bronze, up to 3 targets) and VPS (Armor Piercing, up to 5 targets), in plastic cases of five, found only with the VKS; with Hot Brass the same 12.7x55mm casings
- 6.8x51mm (.277 Fury) for the M7, M8 and M250s: full metal jacket (the standard round, hits 2 targets), Hybrid (a steel-based case at high pressure: more damage and range, louder, harder on the gun), Armor Piercing and Hunting, in boxes of 20, cartons and crates, and its belt link; found only with its guns; with Hot Brass they throw 6.8x51mm casings of their own
- 12 Gauge Dragon's Breath (Incendiary): a jet of burning sparks that lights its surroundings orange; almost no hitting power, but each pellet hit can set a zombie on fire (80% up close, 50% at max range) for 10 seconds, each hit starting it again; wears the gun faster; the fire stays on the zombie, never on the ground, but spreads to any zombie touching a burning one (on its square or right beside it) for 1 second, and on from there; any other fire (a Molotov, burning ground) takes over

### Where Post-93's guns are found

Each gun joins the Guns of Marz loot spawner for its kind of gun, packed the same way, so it turns up wherever Guns of Marz's guns of that kind do (scaled by Guns of Marz's loot multiplier):

- SWAT submachine guns (the MP7s, P90 TR, UMPs, Vector .45 and 9mm, AUG Para), with Guns of Marz's MP5s: SWAT vehicles, police bags, prison riot storage, and on SWAT zombies
- Modern military rifles (the SCARs, HK416, HK417s, Mk 11, Mk 14, M7, M8, F2000s; the M250s where Guns of Marz's M60 is: army zombies and heavy weapon storage), with Guns of Marz's M16s and M14: army storage, the bunker, army trucks and packs, military rifle cases, late homes and late bandit bags, and on army zombies; the HK416 and SCAR-L also as SWAT and police patrol rifles, the Mk 11 and HK417 Marksman also with army snipers in ghillie suits
- Civilian rifles (the MDRx .223 and .308, AUG A3 and HBAR, PS90, Vector CRB and SDP, HK416 .22, F2000s, AR-57s, P50, Banshee Mk57s), with Guns of Marz's imported rifles and the AUG A1: gun stores, pawn shops, police evidence, survivalists' vehicles, rifle cases, late homes, and on survivalist zombies
- Pistols (the Five-seveN, M17, M18), with Guns of Marz's imported pistols: gun stores, pawn shops, police evidence, drug labs, stashes, bandits' and luxury cars; the M17 and M18 also on army zombies with Guns of Marz's army handguns; with Extend Loot Areas on also the RSh-12
- Russian guns (the Grozas, SV-98, SV-99, 9A-91, VSK-94, A-91M 39, A-91M 54 Prototype, AN-94, ASh-12, VKS, RSh-12, Saiga-12K, Kedr, the Bizons and Vityaz), with Guns of Marz's AKs and SVD: drug labs, police evidence, stashes, survivalists' and bandits' vehicles, late homes and safehouses; with Extend Loot Areas on the Kedr, a holstered gun, is with the short submachine guns instead (gun stores, pawn shops, bandit bags, shoulder holsters); with Undead Survivors the Grozas, the 9A-91, the A-91Ms, the AN-94, the ASh-12, the Saiga-12K, the Bizons and the Vityaz also with its mercenaries and the SV-98, SV-99, VSK-94 and VKS with its mercenary snipers
- Desert Eagle Auto Prototype, with Guns of Marz's post-1993 guns (G36, Benelli M4, AA-12, Rhino): late homes and safehouses, late survivor and bandit bags; with Extend Loot Areas on also with its imported pistols

SWAT gun storage, where Guns of Marz places no rifles or submachine guns of its own, also holds SWAT submachine guns and carbines, Guns of Marz's MP5s and CAR-15s among them; police stations' gun storage, police cars and police zombies carry patrol rifles (Guns of Marz's CAR-15s, the HK416 and SCAR-L). The Five-seveN and the UCP are also carried by police and SWAT with Guns of Marz's police handguns; long magazines, suppressors and mount devices turn up with Guns of Marz's, the 4.6x30mm boxes beside 9mm boxes in police, SWAT and gun store storage. Special loads only come from Ammo Maker.

With Extend Loot Areas (sandbox option, off by default) they go further still: regular police with submachine guns, criminals with Grozas, 9A-91s, A-91Ms, AN-94s, ASh-12s, Saiga-12Ks, Bizons, Vityazes, UMP45s and Vector 9mms, survivalists with SCAR-Ls, HK416s, Groza-1s, AR-57s and Banshee Mk57s, civilians with Five-seveNs, and the civilian rifles in place of the game's own semi-automatic rifle wherever it spawns, homes included (while Guns of Marz's vanilla weapon replacement is on).

## Where the guns are found

Every loot spawner, the guns it gives (marked by mod: Guns of Marz, Guns of Tien, the Post-93 add-on) and where it turns up, with what the Post-93 add-on and Extend Loot Areas add, one picture per family:

### Law enforcement

Police and SWAT handguns, revolvers, shotguns, rifles, marksman rifles and submachine guns.

![Law enforcement](preview33.png)

### Military

Army rifles, heavy weapons, handguns and sniper rifles, mercenary rifles and sniper rifles.

![Military](preview34.png)

### Civilian

Civilian handguns, revolvers, rifles, hunting rifles and shotguns, hunters' rifles, imported pistols and rifles, short submachine guns.

![Civilian](preview35.png)

### Criminal, Russian and collectors'

Criminals' guns, survivalists' and Russian rifles, post-1993 guns, surplus, World War, big game and cowboy guns.

![Criminal, Russian and collectors'](preview36.png)

### In place of the game's own guns

What Guns of Marz turns each of the game's guns into.

![In place of the game's own guns](preview37.png)
