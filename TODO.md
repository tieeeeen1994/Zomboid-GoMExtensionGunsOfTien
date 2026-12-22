# TODO

Open work on GoM Extension: Guns of Tien and its Post-93 sub-mod. Finished features are not listed: they are taken as
working once played. Design: `docs/design.md` (main mod), `docs/post93_design.md` (Post-93). Findings: `CLAUDE.md`.
Shelved: resizing Guns of Marz's guns, `docs/gom_gun_scale.md`.

**User, 2026-12-14, on the list of what waited on them (the uploads of 3.26.0 / 3.30.0 / 3.32.0, the play checks of
the Mk 14, Saiga-12K with its drum and the Salvo 12, the AN-94's optic place, the cheek pads, stock pads and Cartridge
Holder, the sawn-off pace, and the stats and loot places picked alone for the Tokarev / Makarov guns): "they're
good".** Ticked below; my reading is that all of it is done and accepted (say so if an upload is still owed).

## Bug reports from the Workshop page (2026-12-20; none reproduced, causes not found)

Read from the code only (no log, no repro); the user asked "can we resolve this?".
- [ ] FLCL: "All weapons with burst or full-auto fire modes fail to shoot bullets at the start of the game, even though
      the gunshot sound plays ... only the weapons added by this mod." Ruled out by comparing ours with GoM's: item
      script keys of every automatic gun (FireMode, FireModePossibilities, IsAimedFirearm, ProjectileCount, MaxHitCount,
      reload type), every body model's `muzzle` point (same rotate as GoM's, none missing), Gunworks' RateOfFire
      registration (every gun named), the animated bolt parts (GoM's own entry), our wrappers (AN94.lua's canFire only
      acts on the AN-94; HoldOpen / GoMFixes re-register onShoot after removing it; nothing of ours touches the attack
      hook). Gunworks and GoM have not changed since 2026-12-01. Needs from the reporter: build, single player or
      server, which gun, whether a semi-automatic gun of ours hits, the mod list, console.txt.
- [ ] Зецубо33: no hits in Project Viewpoint (workshop 3809306528, a Java mod on ZombieBuddy), fine in isometric. Its
      `Viewpoint.jar` patches `CombatManager.calculateHitInfoList` (skipped for a ranged weapon while the shooter has
      no ballistics controller) and resolves shots itself (`viewpoint.gunplay.*`: its own gathering, odds and hit
      list); it reads nothing gun-mod specific (aim origin, the ballistics muzzle position, sight ranges, projectile
      count / spread). Not known: whether GoM's own guns hit for them with our mod off. Our shot-path Lua
      (FirearmMinimumDamage, FirearmCrits) does nothing at the defaults on 42.23, but on 42.22 the default 100 % sets
      MINIMUM_TO_HIT_CHANCE to 100 for the shot: ask the build and both options.
- [ ] Chicken Joe: with The Crossed Mod (3836374090, ZombieBuddy too) a zombie "loading in with a null weapon",
      fixed by disabling this mod. Crossed takes a zombie's attached firearm (`takeAttachedFirearm`) and describes
      any gun from its item (`describeGun`: ammo type's item key, magazine type, capacity); it lists only GoM's mod
      ids for its own pool. No item type was removed from our scripts since 2026-11-01 (checked against four
      commits). GoM's resolver leaves the spawner item on the zombie when the picked gun cannot be made. Needs the
      console.txt error and whether Extend Loot Areas / One Gun Pool were on.

## SP101 and 10/22 (picked and built 2026-12-22, not played, not released; CLAUDE.md has the numbers)

Items: `SP101_2`, `SP101_3`, `SP101_22`, `R1022`, `R1022INTL`, two speedloaders, magazines of 10 / 25 / 30, and the BX-25
in Post-93. Last checks 2026-12-22: check_refs 0 errors, muzzle_fit_audit 0 of 1015, fit_audit clean, generated scripts
in step with the generators; all 15 tests passed before the last model pass, which changed no Lua.

- [x] Models approved (user, 2026-12-22, on `docs/review_ruger.jpg`: "wow these actually look great"), then a pass on
      the weak spots they asked for (lettering, wood grain, daylight round the cylinder, the wrist's highlight).
- [ ] **User: a look at that last pass** on the refreshed `docs/review_ruger.jpg` (not seen by them yet).
- [ ] Play, SP101s: GoM's revolver reload with the speedloaders (5 and 6 rounds) and with loose rounds, .38 Special in the
      .357s, the cylinder swinging out left, the hammer; the ankle holster takes the 2.25 in only; the calibre mount with
      brake / compensator / flash hider, and no suppressor on any of them.
- [ ] Play, 10/22s: GoM's Mini-14 reload with the small rotary magazine in the hand, and with the 25, 30 and BX-25; the bolt
      on a shot and a rack; an optic on the base and the iron sights without one; the .22 LR muzzle parts and TS-6 can,
      above all on the International's nose cap; casings out of the port with Hot Brass.
- [ ] Play, all: names, tooltips, icons, the guns on the floor and on the back, finding them and their magazines as loot,
      repairs. BX-25: only with Post-93 on.
- [ ] First numbers, ours: every stat, sound and loot place. No dated source for Butler Creek's 25 and Ram-Line's 30, nor
      for the first year of the .357 and .22 SP101s. Widths and the speedloaders' sizes are guesses (CLAUDE.md lists them).
- [ ] Release (two guns, so enough for one; 3.38.0): both mod.info versions (still 3.37.2, which is live) and gun counts;
      changenotes.txt (empty now, the user clears it after each upload); loot pages 33-37, preview41 (the 10/22 takes the
      TS-6), attachments preview54, a new preview picture of the guns; README / forum lines are written, re-read them; every
      test, check_refs and both audits again; a real start in game; staged copies off the server; commit; upload; the
      Steam page's pictures.
- On another computer: Blender 5.2, GoM subscribed. `iron_sights`, `one_gun_pool`, `stock_ammo` and `stock_pads` tests take
  the folder holding `lupa` as their argument. Never two bakes of the same builder at once. The script that laid out
  `docs/review_ruger.jpg` was throwaway; the renders come from `render_sp101.py` and `render_ruger1022.py`.

## KelTec P50, CMMG Banshee Mk57 and the Five-seveN drum (Post-93; picked 2026-12-20, branch `ar57`)

User, 2026-12-20, from the list of 5.7x28mm guns: "Let's do P50 and Banshee Mk57", then "let's also add extended
five-seven mags." Answers the same day:
- **Five-seveN magazines**: the mod has 20 and 30; the only bigger real one found is **ProMag's 55-round drum**: add
  it (Five-seveN and the Mk57s).
- **Banshee Mk57: both barrels**, 5 in (the SBR with CMMG's RipStock: 18.5 / 21.75 in, 4.7 lb) and 8 in (25 in, 5
  lb), **semi-automatic only** (the real gun; no factory full-auto found). Radial delayed blowback, FN-pattern
  magazines (ships with ProMag 20s), introduced 2018.
- **P50**: semi-automatic, as the real pistol (mine, not asked: held as a pistol like the P90 TR; the P90's
  50-round magazine under its hinged upper). 2021, straight blowback, 9.6 in barrel, 15 in long, 6.7 in high, 2 in
  wide, 1.43 kg (Wikipedia).
- [x] Reference sweeps (7 queries each: `references/p50/`, `references/mk57/`), builders, wiring, icons. check_refs
      clean, 13 of 13 tests, attachment / muzzle / fit audits clean. CLAUDE.md "KelTec P50, CMMG Banshee Mk57" has
      the numbers. First pass shown as `docs/p50_mk57_pass0.jpg`.
- [ ] **Not done, against the modelling rules**: coverage tables, a second angle per part, photo_edges / gap_scan /
      openings on the three models. The P50 is read off one side photo; the Banshee's magazine well, RipStock and
      handguard are simplified; the drum is the drum tool's ProMag shape at the size 55 rounds need, not from a
      photo of the real one. Do these before calling the models reviewed.
- [x] Banshee Mk57 model: approved (user, 2026-12-20, after the rounder stock: "the mk57 looks good already").
- [x] P50 and drum: approved (user, 2026-12-20: the drum "is already good", the P50 after pass 2 and the trigger
      fix "this is good").
- [x] Names "Banshee Mk57 5in" / "8in": kept (user, 2026-12-20: "keep names").
      Photo-beside-model sheet: `docs/review_ar57_p50_drum.jpg` (removed as stale the same day; the AR-57s' fresh one is `docs/review_ar57.jpg`) (2026-12-20). User on it: "P50 needs more detail
      and more curves. that looks terrible. ProMag 65 needs more detail." Pass 1 of both built the same day
      (`docs/p50_drum_pass1.jpg`): the P50 from outline slabs with grip panels, screws, a curved trigger; the drum
      with lobes, lugs, knob, window, shoulder. (My "the drum is turned wrong" was a misread of a 3/4 photo: it
      faces forward, as ours.) User on that sheet: "P50 needs more curves. the drum mag is already good.": **drum
      approved**; P50 pass 2 built (rounded outlines and sections, `docs/p50_pass2.jpg`); trigger traced from the photo after
      "fix the trigger."; user: "this is good." = **P50 approved**.
- [ ] Not sourced, first numbers: every stat, the P50's handle travel and port side. Loot places: see the AR-57
      section (the user left them to me, 2026-12-20).
- [x] gap_scan.py on every side render (P50 with / without magazine, both Banshees with magazine / drum, 2026-12-20,
      after the approvals): two slits closed, 1.6 mm of daylight above the P50's magazine (a flat keel under the
      shroud, the housing's front 2.5 mm forward) and 1.4 mm under the Banshees' top rail (its base down into the
      upper); what is left are rail slots, sight notches, the trigger pockets and concave corners. fit_audit.py
      again after it: no flag on any of the five guns. `render_p50_mk57.py` prints PX_PER_MM for the scan.
- [ ] Play: the Five-seveN magazines and the drum in the Banshee's well (turned magazine point), GoM's AR15 reload
      with a pistol magazine, the P50's MP5K reload with the P90 magazine, the drum on the Five-seveN.

## AR-57 family (Post-93; picked 2026-12-20, branch `ar57`)

User, 2026-12-20: "let's make a new gun. AR-57 is an interesting gun but it does add a usage to 5.7 ammunition."
Decisions the same day (asked as four questions):
- **Upper: both**, "Both, but the ULT M-LOK needs an aftermarket handguard like our PS90": the original Rhineland /
  AR57 LLC upper (2008, Picatinny rails top / sides / bottom) and the Panzer Arms ULT (M-LOK). My reading of the
  second half: the ULT's handguard is done the PS90's way (an M-LOK handguard with no rails of its own, GoM's
  lights / lasers / foregrips on hidden integral rail parts standing in for M-LOK sections). Say so if it meant a
  different, third-party handguard.
- **Barrel: both** (12 in PDW and 16 in carbine), so four guns: two uppers x two barrels.
- **Cut to two** (user, 2026-12-20, on the sheet of four: "Drop AR57C and AR57ULT"): the original upper with 12 in
  (`AR57`) and the ULT with 16 in (`AR57ULTC`). Removed everywhere.
- **Flip-up sights** (user, the same message: "why are there no iron sights?"): the upper ships with bare rails; a
  generic folding pair added, up with no optic, **folded** under any (`IronSights.Register`; user: "if they're
  foldable, let it fold"), as every other flip-up gun.
- **Auto + Single** (a full-auto law enforcement AR57 exists; no published rate found: the P90's 900 rpm, a guess).
- **Empty magazine well** (cases drop through it; no brass-catcher magazine).
Mine, not asked: Post-93 (2008); GoM's AR15 lower at its own size, as the HK416; our `57x28Magazine50_P90` on top;
the 5.7x28mm mount device and SP90.
- [x] Reference sweep (12 queries) and `docs/ar57_coverage.md`.
- [x] Built and wired the same day: `build_ar57.py` (four FBX on GoM's M4A1 lower), `gen_ar57.py`, `AR57.lua`,
      loot, Hot Brass, tooltips, icons. check_refs clean, 13 of 13 tests, attachment / muzzle / fit audits clean on
      the guns. CLAUDE.md "AR-57 family" has the numbers. First pass of four, shown as `docs/ar57_pass0.jpg`; the two
      kept, with sights, `docs/ar57_pass1.jpg`.
- [x] **Models approved** (user, 2026-12-20, on `docs/review_ar57.jpg`: "this honestly looks good").
- [ ] (optional, from the first pass; outline of the original within 2 mm of its photo, the ULT read
      from one side photo). Weak spots named at hand-over: widths (no top view), the original's plain right side,
      the square feed end of the shared P90 magazine, flat one-grey paint, the sights (a generic pair, thin at
      game size).
- [x] "The ULT M-LOK needs an aftermarket handguard like our PS90": as built (the ULT's own M-LOK handguard, GoM's
      lights / lasers / foregrips on hidden integral parts, no bipod) is fine (user, 2026-12-20: "handguard like
      our PS90 is good enough").
- [x] Loot places: left to me (user 2026-12-20: "it's up to your judgment for this case"). Kept as wired for the
      AR-57s and Banshees (GoM's import rifle spawner; with Extend Loot Areas survivalists and the JS-14 replacement
      list = homes' closets and garages). The P50 too: it was moved to the pistols' places for an hour (as the
      Vector SDP), then back, since with Extend Loot Areas both pistol spawners fill zombies' holsters and the P50
      is carried on the back (user: "that means vector pistol and P50 will go to holster in a zombie?").
- [x] The Vector 9mm Pistol (in those two pistol spawners since 2026-11-21) moved with it (user, 2026-12-20: "move
      the vector pistol to imported rifles too"): import rifle spawner and the JS-14 list, no pistol spawner;
      README / forum / sandbox tooltip / changenotes lines, loot pages again.
- [ ] Not sourced, first numbers: 900 rpm, both weights, every stat; the charging handle's
      travel. Loot places picked alone (the PS90's + survivalists).
- [ ] Play it: the magazine on top during GoM's FAMAS reload (the P90 magazine's `Bip01_Prop2`), cases out of the
      well (Hot Brass), the handle on a rack, the stock in and out, optics' height over the magazine.
- [x] Release work for **3.37.0** (2026-12-20, user: "prepare for release."; nothing played), the AR-57s, P50,
      Banshees and drum together: both mod.info 3.37.0 (Post-93's description: fifty-nine guns), changenotes.txt
      3.37.0, README / forum lines (three entries, the Five-seveN's drum, loot places), preview72 (four_guns: the
      AR-57 PDW fitted, the ULT Carbine, the Banshee 5in, the 8in with the drum; render_ad_guns.py `ar57` /
      `ar57ultc` / `banshee5` / `banshee8`) and preview73 (gun_pair: the P50 with an Aimpoint and the SP90, the
      Five-seveN with the drum; `p50` / `fiveseven_drum`), loot pages 35 / 36 / 37 changed against 3.36.0 (33, 34, 54 came out the
      same; `git diff --name-status 8c535610 -- 'preview*.png'`), suppressor page preview41 (138 of 161). Tests 13 of 13, check_refs clean, both muzzle audits clean (998
      cases), fit_audit without a flag on the five, gap scans done. No staged copy on the server (its
      `~/Zomboid/Workshop` is empty). Not done: a real start in game; the Steam page (add preview72 and preview73;
      replace 35, 36, 37, 41).
- [x] Committed and uploaded (by 3.37.2 at the latest). Was: the user committed the guns on `main` (9c0d9ca6, 2026-12-20 17:10). Still to commit: the P50 / Vector 9mm
      Pistol loot move (Loot.lua, ExtendLootAreas.lua's comment, Sandbox.json, README, forum, changenotes, pages 35 /
      37, these notes). Then upload 3.37.0. Re-checked after that move (user again: "prepare for release."): both
      mod.info 3.37.0, tests 13 of 13, check_refs, muzzle fit audit (998, 0), suppressor data unchanged (page 41
      stands), no staged copy on the server.
- [ ] Steam page: check that preview72 / 73 are on it and 35, 36, 37, 41 were replaced.

## FN F2000 family and SIG M17 / M18 (Post-93; picked and built 2026-12-19 in one unreviewed pass, branch `f2000-m17`, not played)

User, 2026-12-19: "we need to create a new modern gun in GoT", "not russian gun pls", then from a list (Tavor X95,
F2000, Mk 48, M17 / M18, Scorpion EVO 3, KSG): "Let's do FN2000, M17 and M18". Decisions the same day:
- **F2000: three guns on one body**: the standard F2000 (2001, its 1.6x sight built in, no GoM optics), the F2000
  Tactical (rail and flip-up sights, GoM's optics; `IronSights.Register`), and a GL variant with FN's GL1 (40x46mm,
  GoM's 40mm grenades, as the Groza GL / A-91M GL). 5.56x45, GoM's STANAG family, Auto + Single, about 850 rpm,
  bullpup stance (the AUG's).
- **F2000 takes a bayonet** (user, 2026-12-19: "F2000 can have a bayonet attached"): FN's optional lug near the
  muzzle is modelled, the guns registered with Gunworks' `Bayonet.RegisterMountableWeapon` as the AC-556 is, plus a
  `FixedBayonet_<GUN>` item each. Which knife: GoM's M9 (US lug pattern) unless a source names another; no source
  found yet that says which bayonet the F2000's lug takes (the FNC took a spike, or an M7 type on an adapter). To
  settle from photos: the lug's place, and whether the GL1 leaves room for a blade.
  Sweep, 2026-12-19: the lug is a clamp-on steel block on the bare barrel between the handguard's nose and the flash
  hider, its rail under the barrel (`references/f2000/search/fn_f2000_bayonet_lug_muzzle/02.mpo`, 6000 px close-up;
  `03.mpo` the whole gun's left at 6000 px: the measuring photo candidate). Fixed, the knife's ring sits on the
  flash hider and the blade hangs under the bore (`.../fn_f2000_with_bayonet_fixed/01.png`, a Tactical with a tanto
  knife; `10.jpg`, FN's own brochure page "With Bayonet"). The knife shown is a tanto with a polymer grip (reads as
  Extrema Ratio's Fulcrum, from memory, no source yet); ring-on-hider + lug-under = the M16's way, so GoM's M9
  stands in. The blade lies in front of where the GL1's barrel opens: GL variant without a bayonet unless told
  otherwise.
- **M17 and M18**: two guns (full size 4.7 in / compact 3.9 in barrel), 9mm, coyote tan only, magazines **17, 21 and
  23** rounds on both (23 = SIG's P211 / P320 extended magazine, sold 2025: checked on sigsauer.com).
- [x] Reference sweep (2026-12-19: 19 + 16 queries, Commons' categories, one auction listing's 6000 px set) and
      coverage tables `docs/f2000_coverage.md`, `docs/m17_coverage.md`.
- [x] **Built end to end in one go, unreviewed** (user, 2026-12-19, to "model it pls?" then "pls do end to end.
      script it if you must. ii will review later."): `build_f2000.py`, `build_m17.py`, `gen_f2000_m17.py` (called by
      `gen_post93_guns.py`), `F2000.lua`, `M17.lua`, loot, Hot Brass, tooltips, icons
      (`make_f2000_m17_icons.py`), review renders (`render_f2000_m17.py`). check_refs 0 errors, every test passes,
      attachment audit no issue on the five guns, fit audit reports only the bayonets (below). CLAUDE.md "FN F2000
      family and SIG M17 / M18" has the numbers.
- [x] **Remodel pass 1: cross-sections** (user, 2026-12-19, on the first sheets: "i think you need a remodal pass.
      those look horrible."). The first pass extruded flat slabs. F2000: one skin lofted from the nose to the butt
      (stations with superellipse sections between `TOP` and `BOT`, a drawn-in roof under the sight cover, the cover a
      domed loft of its own; `build_f2000.py` "the shell"), tops corrected from the new
      `scripts/post93/f2000_edges.py` (cover's front slope, horn, rear face, cheek hump: now within 1.5 mm of the
      photo except the nose and the butt pad's top; photo bottoms are not readable, the table's shadow is as dark as
      the gun). Pistols: the grip lofted up its height into the frame's width (no ledge), the slide a prism with
      chamfered top edges and a round-bottomed nose, the magazine's lean 0.2 instead of the front strap's 0.267 (it
      stood out ahead of the grip), a wider beavertail. Sheets: `docs/f2000_pass1.jpg`, `docs/m17_pass1.jpg`.
      Still open after it: surface detail (panel lines are paint only), the handguard's swoosh and the upper's rib
      as geometry, the beavertail still reads as a fin, widths, everything listed below.
- [x] **Remodel passes 2-3** (user, 2026-12-19: "vanilla F2000 needs the hole inside the scope....", then "please
      continue until you don't find anymore what's wrong."), each fault found on a render or an overlay and fixed:
  - F2000's sight: a see-through tunnel cut through the cover (exact boolean), round opening high on its front slope,
    oval eyepiece low on its rear face (Commons "FN F2000 MGP.jpg": a marine aiming at the camera; the 3840 px rear
    shot `fn_f2000_rear_view_butt_plate/07.jpg`).
  - F2000: sections 28 points round (16 showed facets); the long side rib with its teardrop as geometry; the handguard
    lofted as its own part (one loft through its rear step left a pale band), its top edge the swoosh line; guard
    opening, FN's broad grey trigger block and the ribbed selector read on a 2 mm grid; every loft cap was wound
    against its sides and culled away (the nose and slide fronts showed open): fixed in both builders.
  - LG1: rebuilt from the real 750 px side photo on a pixel grid, scaled by the rifle in it (the first guess was 18 mm
    high and 73 mm short): 53 mm tube on an axis 59 mm under the bore, muzzle 43 mm past the flash hider, grip shroud,
    barrel bracket with its short side rail, the big trigger loop. Overlay now on the photo's outline.
  - M17 / M18: every profile re-read on the LEVEL M18 photo (the M17 photo was turned 1.2 degrees: slide 3.4 mm high,
    dust cover 7 mm short, grip 3-4.5 mm forward); one frame and grip for both, the M18 = the slide 20.3 mm shorter
    with no nose (it is measured now, not derived); rail cross-slots in the outline; slide lofted with its sloped
    rear face; the beavertail lofted, blunt and merging into the back strap; the guard's top band was under twice its
    bevel and filled the opening.
  - Sheets: `docs/f2000_pass2.jpg`, `docs/m17_pass2.jpg` (renders, the sight tunnel, the bayonet, both outlines on their
    photos). Checks after it: check_refs 0 errors, every test passes, attachment audit clean, fit audit only the
    bayonet knives (their grips pass through the lug block and end at the handguard's nose, FN's brochure layout),
    gap_scan only the guards' real openings.
- [x] **Pass 4** (user, 2026-12-19: "iron sights on F2000 tactical is bad. vanilla F2000 sight holes should be round.
      the trigger on these F2000 could use some work."): the Tactical's sights are FN-style blocks (front: a wide
      hood of two ears round a post, side screw; rear: a thick plate with a square peep and a windage knob), still
      folding under any optic; both sight holes round; the trigger is the military F2000's curved, slotted black blade
      (read on a 2201 px close-up of a Slovenian rifle) at the rear of a round-backed opening, the ribbed selector
      lever on its floor (pass 2's grey block was the civilian FS2000's trigger). Sheet: `docs/f2000_pass3.jpg`.
- [x] **Pass 5** (user, 2026-12-19, with a crop of T2: "use this trigger. It's nearly identical to how p90 triggers
      are"; and "i need to check a comparison of the real photo"): the trigger is the broad grey sliding block again,
      on all three F2000s (pass 4's thin slotted blade is gone), re-read on O1: concave face, round back, nearly as
      wide as the guard; the opening's top in two lobes; the selector a flat disc under the trigger standing out of
      both sides; the sight's eyepiece a thick round tube out of the cover's rear. Photo beside model, same angles:
      `docs/f2000_photo_compare.jpg` (made by `tmp/cmp_render.py` + `tmp/cmp_sheet.py`, throwaway).
- [x] **M17 / M18 pass 4** (user, 2026-12-19: "back to review m17 and M18"; found on the first photo-beside-model
      sheet, `docs/m17_photo_compare.jpg`): serrations leaned the wrong way and were lost at 256 px (now 6 broad
      grooves a set, tops toward the muzzle, 512 atlas as the PPK); the beavertail re-read at 15 px a mm (a horn 10 mm
      deep at its root, blunt 3.4 mm tip; pass 3's stood 4 mm high, a first fix made a needle); safety = a wedge tall at
      its pivot, takedown lever = paddle + ribbed tab, levers dark grey with ribs; the slide's nose facet; the guard's
      round top front corner and front serrations; the frame's underside closed behind the guard (a hole showed);
      painted dust cover ledge, thumb groove, back plate, recoil guide hole; lighter tan. Tests, check_refs pass.
      Still off on the sheet: magazine bases of the 21 / 23 (plain boxes), slide top (plate narrower than the photo's),
      no markings, slide catch a plain block. Not played.
      User on that sheet, 2026-12-19: "this looks good." (models approved as they are; the list above is optional).
- [ ] **Left for the user's review** (no photo settles them):
  - every width (no top view of either gun);
  - the Tactical's rail height; its sights' sizes are by eye from 1350 px and 1200 px photos;
  - the LG1's widths and breech, from a 750 px photo (user on the all-views sheet, 2026-12-19: "ok this is fine",
    the spike under the launcher's muzzle included); its ladder sight since then (user: "why don't we have that?",
    then "Both" for it and the fire control unit): raised on the launcher weapon's body `F2000GL_BODY_LG`, read off
    FN's own picture; its folded state is not shown (no photo, no room on the bracket); the fire control unit was
    not modelled: every photo found (FN's brochure pair, the Slovenian soldier, FN's picture) shows the same cover
    outside, so nothing to change; the user on the raised leaf's renders, 2026-12-19: "looks good";
  - the M17's nose depth under its slide (pass 1 photo);
  - surface detail is paint (panel lines, slots, serrations), the stipple coarse at 256 px;
  - the 23-round magazine black, the 17 / 21 with coyote bases (assumed);
  - stats and sounds are first numbers (`gen_f2000_m17.py`'s docstring).
- [x] Release work for **3.36.0** (2026-12-19, user: "prepare for release!"): both mod.info 3.36.0 (Post-93's
      description: fifty-four guns, the F2000s and M17 / M18; the main mod's: the bayonet / muzzle device rule),
      changenotes.txt 3.36.0, README / forum lines (the two entries, loot places, the bayonet rule, the FAMAS fix),
      preview70 (the F2000s: render_ad_guns.py `f2000` / `f2000bay` / `f2000tac` / `f2000gl`, make_workshop_art.py
      `preview70`) and preview71 (`m17` / `m18`), loot pages 33-37 and attachments preview54 regenerated, suppressor
      page preview41 (133 of 156; the 5.56 line names the F2000s). The M17 / M18 also take the AWC Mk9 now (every
      9mm can on every 9mm gun). Tests 13 of 13, check_refs clean, both muzzle audits clean (973 cases). No staged
      copy on the server. Re-checked after the LG1's ladder sight (same day, user: "prepare for release."): texts,
      tests, both audits, no staged copy. Not done: a real start in game; the Steam page (add preview70 and preview71; replace 33-37,
      41, 54).
- [x] Commit the LG1 ladder sight work, upload 3.36.0 (went up by 3.37.2 at the latest).
- [ ] Steam page: check that preview70 / 71 are on it and 33-37, 41, 54 were replaced.
- [ ] **Play it**: the F2000s and the M17 / M18 (built unplayed; no play report noted).

## 3.35.1: B-32 like Dragon's Breath, 7.62x54mm names (2026-12-18, not played)

Release prepared 2026-12-18 (user: "prepare for release"): both mod.info 3.35.1, changenotes.txt, README / forum
lines, every test passing (incendiary_test.py is new), no staged copy on the server. No gun, part or loot place
changed, so no Steam page pictures.

- [x] Commit, upload 3.35.1 (went up by 3.37.2 at the latest).
- [ ] **Play it** on the server: a B-32 belt in the PKM into a crowd (every zombie hit lights, 4 a shot, about 10 s,
      no ground fire, server frame time), one zombie hit once and hit again mid-burn.

## 3.37.2: GoM audit follow-ups (built 2026-12-22, not played)

From the audit of GoM's 2026-11-24 / 12-01 updates (CLAUDE.md "Gunworks / GoM updates of 2026-11-24 and 2026-12-01").
Release prepared 2026-12-22 (user: "prepare this for release"): both mod.info 3.37.2, changenotes.txt, README / forum
lines (Colt 635), preview70 re-rendered (the bayonet), new `tests/reload_rules_test.py`. No gun, part or loot place
changed, so no other Steam page picture. The server's staged copies were not checked (no ZF_SERVER on this PC).
Before / after renders of the four changes approved by the user the same day ("they all look good.").

- [x] Commit (03f60f05), upload 3.37.2 (2026-12-22: Steam's copy on this PC is 3.37.2).
- [ ] Steam page: replace preview70 (the F2000s).
- [ ] **Play it**: a Colt 635 emptied (bolt open, the reload ends with the slap); an F2000 with a bayonet; an SV-98
      bolt stroke cut short by running, then a trigger pull and a full rack; a pistol laser's row in the gun tooltip.

## 3.37.1: casings of our own (built 2026-12-21, not played)

From a player's report ("Makarov is spiting out 380 shells"); CLAUDE.md "Casings of our own". Audit:
`tests/casing_test.py`, run with the others before release. Release prepared 2026-12-21 (user: "prepare for
release"): both mod.info 3.37.1, changenotes.txt, README / forum lines (the Tokarev / Makarov, 12.7x55mm and 6.8x51mm
rounds, the Hot Brass - Ammo Crafting casing line), all 14 tests and check_refs passing. No gun, part or loot place
changed, so no Steam page pictures. The server's staged copies were not checked (no ZF_SERVER on this PC).

- [x] Commit (49635b0b, 2026-12-21).
- [x] Upload 3.37.1 (2026-12-21).
- [x] **Play it** with Hot Brass: a Makarov, a TT-33, an RSh-12 / ASh-12 and an M7 throw casings named for their
      round, with the brass landing sound; with Hot Brass - Ammo Crafting each goes back into its own round only.

## HK416: "can not mod with any possible scope, handles, anything ... can not wear muzzles" (player, 2026-12-21)

Not reproduced: `scripts/attachment_audit.py` (every Lua file of GoM, Gunworks and both mods run in lupa, all events
fired) gives the HK416 the same optics, foregrips, bipods, lights, lasers and muzzle line as the SCAR-L. Missing
integrated rails would not block muzzles (the AR mount device needs no rail), so all of it points at GoM parts'
MountOn without the HK416 (another mod rewriting it after our OnInitGlobalModData) or at a misread (a suppressor needs
GoM's AR mount device first, fitted with a wrench).

- [ ] Ask the player: every Guns of Tien gun or only the HK416; where the gun came from; a fresh one from the item
      list; trying the AR mount device before a suppressor; their mod list.

## 3.34.1: Hot Brass - Ammo Crafting support (built 2026-12-15, not played)

From a player's report on 3.34.0 ("all new ammunition is turning into 308 Winchester (m7-8 and m250-a1)"); CLAUDE.md
"Hot Brass - Ammo Crafting". Release prepared 2026-12-15 (user: "prepare that for release"): both mod.info 3.34.1,
changenotes.txt, README / forum / workshop.txt Optional line and section, tests 10 of 11 (one_gun_pool_test's known
path failure below), check_refs clean. No gun added or moved, so no loot pages. Also in it: the PKM's stock opening
emptied (user: "it has a bar on the middle which shouldn't be there"), its icon and preview58 redone; replace
preview58 on the Steam page.

- [x] Commit and upload 3.34.1 (released with 3.35.0, user 2026-12-16).
- [ ] **Play it** with Hot Brass and Hot Brass - Ammo Crafting: at the Reloading Bench, M7 brass (Hot Brass's
      7.62x51 casing) offers Assemble 6.8x51mm FMJ beside its own .308 / 7.62x51; a Disassemble on the floor; the
      flechette shell from a pouch (Make Flechettes offered without Ammo Maker); without the mod, no empty
      "Ammunition Crafting" category and no stray recipes.

## RSh-12, VKS and the STs-130 (Post-93; built and wired 2026-12-15, branch `rsh12-vks`, not played)

CLAUDE.md "RSh-12, RSh-12 (2018), VKS and the STs-130" has everything learned. **Models and art approved**
(2026-12-16, see the review below); what is left is parked here (user, 2026-12-16: "remaining items will be parked
again in TODO as i need to move computers"). Committed and pushed on branch `rsh12-vks` (3.34.1's PKM and Hot Brass
work went into the branch's first commit).

Review so far (2026-12-15):
- Round 1 (user: "show me the comparison from real and our model"): photo-vs-model sheets made. User: "fix the
  trigger guards and the cylinder housing. VKS has some weird bipod going on". Done: early RSh-12 cylinder housing
  rebuilt as the faceted block, VKS bipod rebuilt from the bipod-alone photo (clamp, short column, long holed legs).
- Round 2 (user: "trigger and trigger guard of rsh 12 is terrible"): both guns' triggers and guards redone from
  traced, smoothed centre lines as even bands.
- Round 3: the RSh-12 (2018) DROPPED (user: "let's keep the old rsh12. drop the new one."): items, models, textures,
  icon, loot, names and tooltip lines removed; `build_rsh12.py --only late` still builds it. Trigger (user: "thicker
  on the upper side and thinner on the lower", "it's thicker..."): now the photo's own front and back edges, 4.3-4.8 mm
  mid-blade, flaring back into the frame at the top, ~2.8 at the tip; sheet
  `docs/post93_rsh12_triggers.png` (photo | round 2 | round 4). **Approved** (user, 2026-12-15: "this rsh 12 trigger
  is approved").
- Round 5: smoothing pass (other session), sheets redone flipped. **RSh-12 model approved** (user, 2026-12-16: "this
  rsh 12 is approved", shown preview / vs_real / open sheets). Left on it: nothing to review.
- Round 6 (2026-12-16, user: "fix weak spots"): VKS pass 7 (cover plates, handle slot cut, screws, pad ribs, magazine
  lighter with sunk panels), moon clip icon brass; iron sights stay automatic (user: "no, keep it automatic"). Box
  art: every animal maker's name removed (ROSOMAKHA, IRON WASP, SAKER, TUSKER; rule in CLAUDE.md), the STs-130
  case's lid only ajar (25 degrees) with its sticker outside. **VKS, STs-130 art and the box changes approved**
  (user, 2026-12-16: "Alright approved").

Sheets to review: `docs/post93_rsh12_triggers.png`, `docs/post93_rsh12_vs_real.png`, `docs/post93_rsh12_preview.png`,
`docs/post93_vks_vs_real.png`, `docs/post93_vks_preview.png`, `docs/post93_sts130_art_sheet.png` (the RSh-12
preview / vs_real / open sheets redone 2026-12-16 after the smoothing pass, early gun only, every render flipped to
the game's view; the old preview was mirrored). Regenerate the
photo-vs-model sheet after any change (the modelling scripts write them: `build_rsh12.py` / `render_rsh12.py`,
`build_vks.py` / `vks_vs_real.py`), then `python -I scripts/post93/gen_post93_guns.py`, `check_refs.py` and
`fit_audit.py` (Blender) before showing.

- [ ] **Review** (built 2026-12-16, user: "add it then. add the suppressor as well. DO the same for VKS"): the RSh-12's
      MTs-569 stock and the ASh-12 cans on it (`docs/post93_rsh12_stock.png`), the VKS can made detachable
      (`docs/post93_vks_can.png`). Open points: the stock's widths and comb lug, its floor pose; the cans' ASh-12
      numbers on a revolver; the VKS front without its can (a guess); can weight 1.0.
- [ ] Not built (say so if asked): the STs-130 U / PU training rounds.
- [ ] Guesses to confirm or replace if a source turns up: VKS widths (but the published 45), bipod lean, bolt travel;
      RSh-12 widths, pins, moon clip size; STs-130 round weight (0.06 = ~85 g).
- [ ] **Play**: VKS (FAMAS reload with the 5, rack after each shot, bipod, sights fold under an optic, quiet shot with
      the can and loud without, the can on / off with a wrench, STs-130 loads switch); the RSh-12 (GoM's revolver
      reload, cylinder swinging out left, moon clip, hammer, PS-12 loads, rails: pistol sights / red dots / PRL-1,
      foregrips, pistol lasers and lights, the stock on and off, the mount and both cans); the STs-130 case of five
      opens and packs; the stock and the VKS can lying on the floor.
- [x] Release work for **3.35.0** (2026-12-16, user: "prepare this for release"): both mod.info 3.35.0 (Post-93's
      description: forty-nine guns, the RSh-12, VKS and STs-130), changenotes.txt 3.35.0 above 3.34.1 (paste both if
      3.34.1 never went up: this PC's Steam copy is 3.34.0), README / forum lines (the two guns, STs-130, loot),
      preview69 (new: render_ad_guns.py `vks` / `rsh12`, make_workshop_art.py `preview69`), loot pages 33-37 and
      attachments preview54 regenerated, suppressor page preview41 (the VKS's can in the .44 / .45 / .50 block, the
      RSh-12 under the ASh-12's cans; "revolvers take none but the RSh-12"; 126 of 150). Tests 11 of 11, check_refs
      clean. Not done here: the server's staged copies (no SSH settings on this PC: delete any staged Guns of Tien
      before the upload), the Steam page (add preview69; replace 33-37, 41, 54).
- [x] Commit, then upload 3.35.0 (released, user 2026-12-16).

## Parked

- [ ] **Build 42.23 manual chambering vs Gunworks** (parked by the user 2026-12-11; CLAUDE.md "Build 42.23 manual
      chambering vs Gunworks"): Guns of Marz bolt, lever and pump guns get vanilla's chamber step instead of the rack
      after a reload in MP at Reloading 5+, and the Gunworks-profiled vanilla guns offer Chamber round; both skip
      Gunworks' AmmoList. Revisit when 42.23 goes stable or Gunworks updates: report upstream, or the GoMFixes stopgap.

## Next guns (locked 2026-11-23, in this order)

Picked by the user from their wish list. Releases ship two or more guns each.

### 2. Bizon / Vityaz release, 3.26.0 (Post-93; played)

The four guns (PP-19 Bizon 9x18, Bizon-2-01 9x19, Bizon-2-07 7.62x25, Vityaz 9x19) are built and wired: items,
models, Gunworks registries, rails, muzzles, stats, Hot Brass, tooltips, loot, icons, preview49, README / forum /
mod.info, changenotes.txt (3.26.0; both mod.info bumped). Everything as decided in docs/post93_design.md "PP-19
Bizon family" and CLAUDE.md "PP-19 Bizon family", except the two points below.

- [x] Upload with preview49 (the four guns) and the regenerated preview34 / 35 / 36 (loot) and preview41
      (suppressors: 42 of 87, 82 of 127) on the Steam page.
- Weak still (models, not blocking): the -2-07's AK-74 stock reads as a plank, the Vityaz's lower handguard is boxy,
  textures are plain (few markings), the selector / ejection side details are flat.

### 6. ASh-12.7 and its 12.7x55mm (Post-93; round built 2026-12-05, gun modelled and wired the same day for 3.29.0; played)

User, 2026-12-05: "why not ash 12? Let's build the round as well and the special ammunition and then ash 12
itself". CLAUDE.md "12.7x55mm for the ASh-12.7"; preview60.

- [x] **Upload 3.30.0** (3.29.0 went up 2026-12-04 with the Galils, PKM, Kiparis, AN-94 and M249 box; 3.30.0 =
      the ASh-12 and 12.7x55mm, the 7.62x51mm mount in the main mod, the AN-94 tooltip line; both mod.info at 3.30.0,
      changenotes.txt ready): add preview60 and replace preview34 / 36 (loot), preview41 (suppressors) and preview54
      (attachments) on the Steam page (it has preview2-59).

### 6b. Mk 14 EBR (Post-93; modelled in five passes and wired 2026-12-10; model approved, played)

CLAUDE.md "Mk 14 Mod 0 EBR"; sheets docs/post93_mk14_preview.png and docs/post93_mk14_passes.png.

- [x] The user's review of the model (approved 2026-12-11: "MK14 looks good").
- [x] Play it: held as a rifle, GoM's FNC / M14 reload with the M14 magazine in the off hand, the handle running
      back on each shot, Auto / Single at 725 rpm, the stock key (in / out), optics on the top rail, foregrip and
      bipod underneath, light left and laser right, the 7.62 mount with the SOCOM762-RC and the 7.62 devices over
      its flash hider, cases up and right, its kit in army storage and on army zombies.
- No variant of it (user, 2026-12-10: "let's do no variation for this"); whether it ships alone or beside another
  gun is the user's call at release time.
- [x] Release work (2026-12-10, 3.32.0 with the Saiga-12K): preview63, loot pages 34 / 36, suppressor page 41,
      changenotes, both mod.info. The Steam page: see 6c.

### 6c. Saiga-12K (Post-93; the Mk 14's companion, modelled in five passes and wired 2026-12-10; model approved, played)

CLAUDE.md "Saiga-12K"; sheets docs/post93_saiga12_preview.png and docs/post93_saiga12_passes.png.

- [x] The user's review of the model (approved 2026-12-11: "good"; the 12K variant kept).
- [x] Play it: held as a rifle, GoM's AK reload with the 5 and 8-round magazines in the off hand, the handle
      running back on each shot, one shot a click, buckshot / slugs / birdshot / Dragon's Breath from the
      magazines, the stock key (folded onto the left side, level over the rail), GoM's AK mount with a red dot and
      a scope (the seat forward over the receiver), the 12 gauge mount with a choke and the TB12 / TC12 / TF12
      over the thread protector, hulls out to the right, its kit with the Russian guns.
- [x] The 20-round drum (MD Arms' MD-20, added 2026-12-10 after "where's the saiga 12 drum mag?"; sheet
      docs/post93_saiga12_drum.png; look approved 2026-12-11: "good"): in game: in the off hand through the AK reload
      (its hand point is GoM's AK-74 magazine's moved by the meshes' centres: the hand sits in the drum's middle),
      on the gun from both sides, its icon, 20 shells loaded, found now and then (2% on a gun, GoM's high-capacity
      magazine spawner). Known: the folded stock's butt passes through the drum (187 mm across).
- [x] The Salvo 12 on it (added 2026-12-10 after "DO we have a suppressor on our shotguns?": SilencerCo's
      AC865 adapter is for the Saiga / Vepr thread): fit audit 1.6 in over the thread protector, render
      tmp/saiga12/salvo (not kept); look in game, and its Sound Radius / Volume on this gun.
- [x] The AN-94 with an optic: its mount and optics are 28 mm further forward (user, 2026-12-10).
- [x] Release work with the Mk 14 (2026-12-10, 3.32.0): preview64 (`render_ad_guns.py mk14 saiga12`,
      `make_workshop_art.py --renders <dir> preview63 preview64`), loot pages rebuilt (only 34 and 36 changed; 33, 35,
      37 and 54 came out pixel for pixel the same), suppressor page 41, changenotes.txt, 3.32.0 in both mod.info.
- [x] **Upload 3.32.0** (branch mk14, to merge into main): add preview63 / 64 and replace preview34 / 36 (loot) and
      preview41 (suppressors) on the Steam page, paste changenotes.txt. Not played and the models not reviewed:
      the user's call whether that waits.
- Not built: the Russian market gun's trigger block with the stock folded; a variant (say what differs first).

### 7. More Tokarev and Makarov guns (main mod; picked 2026-12-07; references swept, both Sa guns modelled, the PM-63 at pass 1, nothing wired)

User, 2026-12-07: "let's add more tokarev and makarov chambered guns", picked from a list: **Sa vz. 24 and vz. 26**
(7.62x25mm; both, as two guns on one receiver), **APS Stechkin** and **PM-63 RAK** (9x18mm). All four predate 1993.
Decisions and findings: CLAUDE.md "Sa vz. 24 / 26, APS Stechkin, PM-63 RAK"; photo ids, part x angle tables and gaps:
docs/tok_mak_coverage.md. Nothing of 2026-12-07 was committed by Claude: commit and push before switching computers
(`references/sa26`, `aps`, `pm63` are about 370 MB of photos; `tmp/` is ignored and does not travel: the vz. 26's reading grids and one
sheet a pass were copied to `references/sa26/grids/` and `passes/`, only its render folders stay behind).

Waiting on the user:
- [x] The three models approved from their sheets (user, 2026-12-08: "Ok i like the three sheets"): vz. 26,
      vz. 24, PM-63 RAK (docs/sa26_passes.png, sa24_passes.png, pm63_passes.png). No more passes unless asked.
- [x] Decided (user, 2026-12-08): **both Sa guns held like the Uzi** (pistol-held; the builder exports upright
      with the rifle origin: to be turned), **the APS holster-stock in brown bakelite**.
- [ ] On the Mac only: Steam listed the Workshop items as installed with the content folder empty (CLAUDE.md, "GoM
      on the Mac"): Properties > Installed Files > Verify integrity, or resubscribe GoM, Gunworks, Ammo Maker and
      Hot Brass. The Windows PC has them, so the wiring can be done there.

Then, in this order:
- [x] **vz. 26 and vz. 24 approved as they are** (user, 2026-12-16: "They're approved"): nothing to fix. Kept for
      the record: fix what they name (pass 7 of 2026-12-07 did the hoop, the
      stock arm, the butt plate and the knurling; left: the arm's fork at the hinge, the plate's pressed rim; the
      vz. 24's stock width and its unseen sides are guesses).
      Rebuild (Windows: `"C:/Program Files/Blender Foundation/Blender 5.2/blender.exe"`, `py -I`): `blender -b --factory-startup -P scripts/build_sa26.py` (add `-- --samples 8` while iterating),
      `... -P scripts/render_sa26.py -- DIR`, `python -I scripts/sa26_photo_compare.py DIR [x0 y0 x1 y1 zoom]`,
      `python -I scripts/sa26_review_sheets.py DIR`, `python -I scripts/make_sa26_passes.py DIR`,
      `python -I scripts/sa24_review.py DIR` (the vz. 24's sheet), `python -I scripts/sa26_edges.py DIR 380 668 12`
      (photo against render, edge by edge).
- [ ] **Every new gun, before showing it**: `py -I scripts/gap_scan.py SIDE_RENDER.png PX_PER_MM` (thin
      see-through slits between parts that should meet; the user found four on the Sa guns by eye on 2026-12-08).
      The guns built before it (the M3, PPSh-41, Uzi and the rest) have not been scanned.
- [x] **APS Stechkin model approved** (user, 2026-12-10: "stechkin passed"; docs/aps_passes.png, pistol and
      bakelite holster-stock, CLAUDE.md "APS Stechkin model").
- [x] Wired, all four (2026-12-08; 3.31.0, both mod.info; CLAUDE.md "Wiring of 2026-12-08"): `gen_scripts.py`
      `new_smgs()` + `aps()`, `shared/GunsOfTien/SaVz.lua`, `PM63.lua`, `APS.lua`, their tooltips, Hot Brass, loot,
      icons (`make_tokmak_art.py`), preview61 / 62 (`render_ad_guns.py` sa26 sa24 pm63 aps, `make_workshop_art.py`),
      README, forum.txt, mod.info, changenotes.txt. `check_refs.py` clean, the Lua parses and runs against stubs.
- [x] **Mine to confirm with the user** (decided alone on 2026-12-08, each said in the report): the stats (CLAUDE.md
      "Wiring of 2026-12-08"), the loot places, the PM-63's one toggle for stock and foregrip, the spreads, the
      APS stock on GoM's Beretta stock numbers and 0.5 weight.
- [ ] Not done: the design tables in docs/design.md for these four; Steam page (the user adds preview61 / 62, replaces
      preview35, 36 and 41, regenerated 2026-12-08 with the four guns, and pastes changenotes.txt).
- [ ] Wikimedia Commons answered 429 during the sweep (1 file for the Sa guns, 10 for the PM-63):
      `ref_hunt.py search sa26 commons "Sa vz. 26 samopal"` and the PM-63's again another day.

### 8. M7, M8, M250 and M250A1 with the 6.8x51mm (Post-93; picked by the user 2026-12-13; started 2026-12-14, branch m7-m250)

User: "M250 and M7 will be a good duo" (over FN MAG + Ruger 10/22). Figures below are from a first web search, not
measured references: settle them in the reference sweep.

**Waiting on the user's review** (2026-12-14, user: "note these in TODO... I need to review these that are not
confirmed yet"; committed by the user unreviewed). Approved so far: the four gun models, with their pouches and
iron sights ("so far the gun models are approved").
- [ ] **Box art** (docs/post93_68x51_art_sheet.png): redrawn 2026-12-14 on the user's "I want the gun to span its
      length by 3/4 at least" and "it looks like it's squeezed": the M7 100 of the box's 128 texels (was 61) and
      drawn thin on the texture, since the box's texels are 2.19 times as wide as long (true on the box and icon,
      stretched in the flat sheet); icons' top face drawn from our texture (GoM's FAL was showing through). Layout
      back to GoM's: calibre up the left, "20 RDS" in the red frame (my pick). **Approved by the user 2026-12-14
      ("i like the box art now")**; not yet seen in game. Band colours FMJ olive, Hybrid steel, AP red, Hunting amber (my picks).
- [ ] **The rounds' look**: GoM's 7.62x51 round mesh as a stand-in (the real bullet is narrower); Hybrid a steel
      case base (read off SIG's photos); AP a black point (**a guess**, no real tip colour found); Hunting a white
      polymer tip. The AP carries no designation in its name.
- [ ] **The round's sizes**, my numbers under the user's rule (under the 7.62x51, over the small rifle rounds):
      weight 0.015 (7.62x51 0.0165, 7.62x39 0.012), box 0.27 / carton 2.592 / crate 8.294; Ammo Maker powder 76
      grains (86 / 50-56), Hybrid 91 (the 7.62 +P's 103); belt link 0.0025 and 44 from a sheet (M13 0.003 / 40, M27
      0.0014 / 50). Left at the 7.62x51's: Ammo Maker's bullet, casing and primer size (it has nothing between small
      and medium), Hot Brass's casing, FMJ through 2 targets.
- [ ] **Gun damage x 10/11** (the user's "same percentage you used on weight"): M7 1.18-1.64, M8 1.18-1.55, M250
      1.36-1.73, M250A1 1.36-1.64. Only damage; range, hit chance, crit and sound unchanged. The M250s raised
      2026-12-15 (user: "make M250 stronger than m249", 1.0-1.8): **1.4-1.9 and 1.4-1.85** (my numbers, under
      GoM's M60's 1.6-2.0).
- [ ] **Other stats never shown to the user**: rpm set by the user 2026-12-15: 650 for the M7 / M8, 550 for the
      M250s; weights 3.8 / 3.3 / 4.2 / 3.9 (the M250A1's real weight is not published); the cans' 0.7 / 0.6; names
      ("M7 Battle Rifle", "M8 Carbine", "M250 Light Machine Gun", "6.8mm Belt Link"); loot (with the modern military
      rifles; the M250s where GoM's M60 is).
- [ ] **Iron sights standing**: no photo shows any of the four with its sights up; shapes and heights follow SIG's
      flip-ups. The M250s' places come from the 2022 photo only.
- [x] **200-round M250 pouch**: no (user, 2026-12-15: "no 200 round mag").
- [ ] **Release text** (README, forum.txt, both mod.info, changenotes.txt for 3.34.0): the M7 "hits between a
      5.56mm rifle and a 7.62x51mm battle rifle", the sights' line.

- [x] Decided (user, 2026-12-14: "For m7 and m250 variants, let's implement the four of them"): **four guns**.
      There is no "M7A1": the shortened M7 is the **XM8 / M8 carbine** (Army designation reported March 2026; 11 in
      barrel, 7.33 lb, just over 32 in, the stock no longer folds, a 6 in suppressor). The M250A1 is real (shown at
      AUSA, October 2026: 13 in tapered barrel with a quick-change handle, captive forearm cover, Magpul stock,
      wider trigger guard; weight not published). So: **M7, M8, M250, M250A1**. What differs in play: barrel
      (range, damage, sound), weight, and the M7's folding stock against the M8's fixed one.
      Sources: twz.com "Sig Sauer's M7 rifle for the Army is now lighter after controversy" (2025-10-13), "New Army
      6.8mm carbine recycles XM8 designation" (2026-03), "Sig Sauer's M250 machine gun gets shorter and lighter"
      (2026-10-13); armyrecognition.com's AUSA 2026 M250A1 piece (406 mm barrel in service, 330 mm on the A1; M250
      5.9 kg, 933 mm, 1,064 suppressed).
      Taken as agreed the same day (offered as defaults, not objected to): all four loads; a 6.8 link of its own
      under Belt-Fed Guns Need Links.
- [x] Round built 2026-12-14 (CLAUDE.md "6.8x51mm for the M7 and M250"): four loads, box / carton / crate, Ammo Maker,
      Hot Brass, the 6.8 belt link. Guesses named there. The mount and SIG's two cans: CLAUDE.md "M7 and M8".
- [x] M7 and M8 modelled (five passes) and wired 2026-12-14 (CLAUDE.md "M7 and M8"; sheets docs/post93_m7_preview.png
      and docs/post93_m7_passes.png). **Not played. Models approved by the user 2026-12-14 ("so far the gun models are approved").**
- [x] M250 and M250A1 modelled (five and three passes) and wired 2026-12-14 (CLAUDE.md "M250 and M250A1"; sheets
      docs/post93_m250_preview.png and docs/post93_m250_passes.png). **Not played. Models approved by the user 2026-12-14, pouches and sights with them.**
- [x] **M250 trigger approved** (user, 2026-12-16: "m250 trigger good"). Redone again 2026-12-15 (user: "M250 needs trigger redo indeed"): blade retraced thicker,
      the housing arched over the window so the root shows, the whole sheet rendered again; awaiting the user's
      look (docs/post93_m250_preview.png, references/m250/passes/p7_trigger.png). First redo, 2026-12-14
      (user: "redo the trigger of M250s"): traced off the Army photo, both guns
      rebuilt; awaiting the user's look (guard pictures in docs/post93_m250_preview.png).
- [ ] **Play the M250 / M250A1**: GoM's M60 reload with the pouch in the off hand, the
      belt's nine rounds shortening as it empties, links taken and thrown (Belt-Fed Guns Need Links), the bipod and
      stock keys, Auto / Single, optics on the cover's rail, the cans, the kit where the M60 is. Known: the feed cover
      stays shut in the reload; every width is a guess; the A1's weight is a guess.
- [x] 3.34.0 release work done 2026-12-15 (CLAUDE.md "Release work for 3.34.0"): text, preview68 (add it on the
      Steam page by hand), loot 34, attachments 54, suppressors 41, tests, check_refs. Approved for release by the user the same day ("ok approved. prepare this for release"). Left: play the guns, the
      commit, the upload; preview52's "-30" row does not name 6.8x51mm.
- [x] Iron sights fold under any optic on every gun with flip-ups (user, 2026-12-15); pages 2, 4, 6, 15, 21, 27,
      28 redone. Not played. docs/post93_m7_preview.png's red dot pictures still show the front sight up.
- [ ] **Play the M7 / M8**: GoM's AR reload with our magazines in the off hand, the bolt
      held open on the last round, the M7's stock key (folded onto the left side), optics / foregrip / bipod / light /
      laser on the hidden rails, the mount and both cans, cases out to the right, the kit in army storage.
- [x] Muzzle parts on the 6.8 mount (user, 2026-12-15: "how about muzzle devices?"): the M7 and M8 take the -30
      line, the M250s the LMG line, with those families' meshes. Not seen in game; the fit audit's TIP verdicts
      are in CLAUDE.md.
- [ ] Open on the 6.8x51mm guns: a cheek pad decision (none on these stocks).
- (was) Round first: 6.8x51mm (.277 Fury), box / carton / crate, Ammo Maker, Hot Brass, muzzle mount. Case 51.2 mm,
      whole round 71.8 mm, the .308's length and diameter (Wikipedia ".277 Fury").
- [ ] Loads (researched 2026-12-13; FMJ / Hybrid / AP from the user's picture of an ammo list, Hunting proposed;
      FMJ the plain round and the only one found, the rest Ammo Maker only, also proposed):
  - **FMJ** (real): SIG's 135 gr Elite Ball, all-brass case, 2,750 ft/s.
  - **Hybrid** (real): stainless steel base, brass body, aluminium washer, so a two-tone casing; SIG's 113 gr solid
    copper, 3,200 ft/s. The Army's general purpose XM1186 is a hybrid too. More damage and range, louder, more wear.
  - **AP** (not confirmed): the nearest is the Army's Special Purpose XM1184, a war reserve combat round; no reliable
    source found calls it armour piercing, so the tooltip must not name it. Pierces more, a little less damage.
  - **Hunting** (real): SIG's 150 gr Hybrid Hunter, bonded Nosler AccuBond. In place of a soft point: more damage, no
    piercing.
  - Real, not planned: 155 gr Sierra MatchKing match, tracer (no number found); training only: reduced range XM1188,
    blank XM1192, marking, drill.
  - Army card GTA 09-15-002 (rdl.train.army.mil) should settle the Special Purpose round, the tip colours and the
    belt link; the site refused the connection on 2026-12-13, try again.
- [ ] Ammo Maker has no 6.8x51mm (checked 2026-12-13), not even the plain round: every load is a type of its own copied
      from its `762x51NATO` (medium rifle bullet, medium bottleneck casing), mapped in Post-93's AmmoMaker.lua with
      Make / Produce placeholders. Its generic casing is shared with 7.62x51mm.
- [ ] M7: 20-round magazine, select fire, SLX suppressor. Barrel length conflicts between sources (13 / 15.3 in).
- [ ] M250: open bolt, belt from a 100-round pouch (50 and 200 exist), auto and single, about 800 rpm, bipod, about
      13 lb. Barrel length conflicts between sources (16 / 17.5 in).
- No pistol in 6.8x51mm (searched 2026-12-14): it is a .308-length rifle round, too long for a grip magazine. Nearest:
  a "pistol" version of the MCX Spear (a short-barrel M7 with no stock) that SIG planned in 2024; no proof it
  shipped. The only other gun found is the SIG Cross bolt-action rifle (16 / 20 in). Sidearm instead: the M17 / M18,
  see "Gun ideas not picked yet".

## Muzzle devices for every calibre (user, 2026-12-01)

User: "We need to add suppressor, muzzle brakes, compensators and flash hiders for each ... Base this on reality, only
after do we make it game-y", then "keep [duplicates] ... Let's start with real existing ones that don't exist yet. Add
in todo the ones that we need to invent." Post-93 items are fine where the real one is post-1993. Duplicates stay
(cosmetic choice for players). Revolvers: no real can (cylinder gap) and porting is cut into the barrel.

Built 2026-12-01 (played): KRISS Vector flash hider (Post-93, every Vector); merged across calibres: the AK-74
brake on every AK, the SF3P on the MP7s too, one Clark Compensator for 9mm and .45 (old ones swapped under sandbox
option MigrateSavedParts2). Preview pages 39-41
redone 2026-12-01 with new pages 50-53 (CLAUDE.md "Muzzle pages redone"); add 50-53 on the Steam page by hand. Same day: mounts drawn slim under our devices and the Grozas' / A-91M's AK canon moved to the barrel's
end (CLAUDE.md "Muzzle parts must show"; scripts/muzzle_fit_audit.py: 0 reported).
Every new muzzle part or mount below: run the fit audit before calling it done.

### Real devices: built 2026-12-01 (CLAUDE.md "Real parts for the calibres that had none"; played)

Ten parts and six family mounts (7.62x54mmR, .30-06, 12 gauge, 9x18mm, .50 AE, .22 LR): PBS-4, Bramit, Maxim Model
15, M2 flash hider, Lyman Cutts (main); TGP-V, Salvo 12, Kedr-B, Sparrow 22, Desert Eagle brake (Post-93). Left out,
and why:

- SV-98 muzzle brake: the rifle's conical muzzle sleeve is its thread protector and is part of our model (built-in
  devices stay cosmetic); no separate brake is documented for the plywood rifle.
- SV-99: its factory suppressor is part of the model (never seen without it), so the Sparrow 22 is the HK416 .22's only.
- Sawn Mosin models: moved 0.0344 back to GoM's Mosin of 2026-10-30 and given its current points the same day
  (scripts/move_nodes.py, gen_scripts.py MOSIN_*).

### Invented parts: built 2026-12-01 (CLAUDE.md "Invented parts"; played)

19 items in one made-up line, merged by bore class (user: "We can merge stuff"): TS / TB / TC / TF -6, -9, -30, -45
and TB / TC / TF -12, each drawn on a gun at its calibre family's size; five more mounts (7.62x25mm, .30-30, .45-70,
.38 / .357, .44). Every calibre has all four kinds now.
- Icons made 2026-12-01 after the user approved the shapes (docs/muzzle_invented_icons.png).
- Also fixed there: parts with a top were upside down on pistol-held guns (the Clark compensator
  since 3.20.0, the Desert Eagle brake's ports and the Kedr-B can's lug of the same day).

Left-out guns handled the same day (user's answers, 2026-12-01): built-in suppressors (MP5SD, Groza-4, AS VAL,
SV-99) and the double barrels (Double Barrel, Model 555, TOZ-34, sawn or not) stay without parts; the LMGs got their
own line (TS / TB / TC / TF-LMG: M249, AUG HBAR, RPD, RPK, RPK-74, M60, BAR) on their usual mounts; SVD, SVU, A-91M
Prototype, AA-12, SPAS-12, Trench Gun, Model 1887 got their calibre's mount and parts (docs/muzzle_leftout_review.jpg).
- Revolvers take no suppressor (user, 2026-12-01); the Colt Single Action Army has GoM's .45 mount and the
  TB / TC / TF-45. The MP5K takes the MP5s' parts (user: "mp5k should get from the mp5 family").
- Shotgun chokes (2026-12-01; CLAUDE.md "Shotgun chokes"): Full, Improved Cylinder, Spreader on the 12 gauge
  mount, one slot with the other parts.
- [ ] **Durability for muzzle devices, only when GoM does it** (user, 2026-12-01: "Durability for other canon
      attachments will rely on GoM if theirs start to have condition"): today only suppressors wear (GoM's
      AttachmentsDurability). On each GoM update, check whether its LR2 / LX / Trix42 gained condition; if so, give
      our brakes, compensators, flash hiders and chokes the same (follow GoM's numbers and repairs).
- [ ] GoM's muzzle device spawner picks one family at a time, and there are many more families now, so each part
      is rarer than before. With Extend Loot Areas on, it (and every other attachment spawner) is in more places
      since 2026-12-01; off stays GoM's six places. Weigh it further only if parts are still too hard to find.

## Cheek pads / cheek risers (user, 2026-12-10 / 11; all built and wired 2026-12-11, awaiting review)

One design per family of guns (user, 2026-12-11: "invent a different [pad] for each gun ... like the muzzle devices
... close to the family"; "continue and don't stop. model everything. i will review them later"; "wire them also if
possible"). Table: docs/cheekpad_coverage.md "One design per family"; how it is built: CLAUDE.md "Cheek pads".
Seven items built, wired (items, models, Lua table, screwdriver, stats, tooltips, icons, loot) for 27 guns (the
shell holder pad (GoM's Shellholder instead) and the cartridge cuff dropped 2026-12-12, the A2 riser 2026-12-13);
review sheets docs/cheekpad_<gun>_review.jpg (one per gun). None played.
- **The user reviews every pad, one sheet per gun** (user, 2026-12-11: "note these in TODO that I need to review
  them all"); docs/cheekpad_<gun>_review.jpg. Tick each off here once reviewed:
  - Lace-On Leather Cheek Pad: [x] mosin, [x] m1_garand, [x] m1903, [x] m14, [x] sks
  - UP-1 Cheek Riser: [x] ak47, [x] ak74, [x] rpk, [x] rpk74, [x] rpd
  - HK Cheek Piece: [x] mp5a2, [x] g3
  - P90 Cheek Riser: [x] p90tr
  - AUG Cheek Rest: [x] aug, [x] auga3, [x] augpara, [x] aughbar
- **Cartridge Holder built 2026-12-13** (user: "I want the bolt action ones to be the same as shell holder but it's their
  calibre instead on the side"): M24, Remington 700, Model 70, M1903, Mosin, W1894, M1895, W1873; CLAUDE.md "Cartridge
  Holder". Not played. The W1873 Short Carbine gets no pad and no holder (user, 2026-12-13).
- **Nylon Cheek Rest back, rebuilt 2026-12-13** (user: "this is such an improvement I like it"): Mini-14, AC-556, Camp
  Carbine, FAL (the M24 has the Cartridge Holder instead). Not played.
- **Universal Cheek Pad built 2026-12-13** (the user's picture; "the G3 one looks good. make all use the G3 setting"):
  M16A1, M16A2 / A3, M16A2 M203, AR-15, SR-25, Mk 11, and a second choice on the MP5A2, G3 and AUGs. It takes the place
  of the parked A2 riser (dropped). Not played. Open: GoM's AR-15 takes no optic, so the pad gives it no bonus.
- **Built-in cheek rests (no part, the bonus only): review too** (user, 2026-12-11: "still add these in TODO for
  those I need to review"). Checked on our models 2026-12-11: [x] PS90, [x] SV-98, [x] Mk 14, [x] MDRx .223,
  [x] MDRx .308, [x] PSG-1 kept (approved 2026-12-12: "they should get a bonus"), [x] SVU (added 2026-12-13) (their models show a rest); [ ] SCAR-L, [ ] SCAR-H, [ ] SVD dropped (none modelled;
  "I don't think the Scars have pads in our models"). Option left open: a real SVD cheek rest part.
- **Cheek pads on moving stocks: shelved, audited 2026-12-13** (user: "note these in TODO"; every moving stock open:
  docs/moving_stocks_audit.jpg). Skipped until now by the user's rule of 2026-12-11 ("let's make all collapsible stocks
  not have pads for now"). One web search per gun, so "nothing found" is no proof:
  - [ ] M4A1: real, CAA's snap-on cheek piece CP1 / CP2 for ribbed M4 stocks (iammo.com; photo
    references/cheekpad_risers/search/ar_15_a2_stock_cheek_riser/15.jpg). A part of its own.
  - [ ] G36C: real, Haga Defense's G36 riser, +20 mm (hkparts.net "hk-g36-cheek-riser-for-folding-stock"), and HK's own
    short G36C stock with a removable riser. Not the plain G36: GoM lets it take no scope, so no bonus.
  - [ ] CAR-15 (with M203 too), XM177, Colt 635: only with the M4 piece on a smooth stock (not confirmed real).
  - Solid enough, nothing real found: AN-94, Saiga-12K, SCAR-L / H and HK417 / HK417S (a whole new stock instead),
    HK416, Vector CRB. The Universal Cheek Pad could clamp on them (undecided).
  - No: every metal frame, bar or wire stock, the pistols' stocks, the UMPs (A3's riser is for B&T's stock).
  - How: the pad must move with the stock. Gunworks' FoldingStock swaps the stock part on a toggle
    (SwapStockAttachment); swap the pad between two parts in the same step (not tried). Check it clears the gun folded.
- **P90 and AUG Stock Pads built 2026-12-13** (user's pictures): not played. Check: fitting together with a cheek pad, the
  pad on the P90 and P90 TR the right way up, on the back and in hand, loot.
- **AK Stock Recoil Pad: shelved** (user's picture references/buttpads/user_KWUM4.png, a hollow rubber shoe over the
  butt; 2026-12-13: "for now only add P90 butt and AUG butt pads"). Stocks: docs/ak_stocks.jpg. Fits the fixed solid ones:
  AK-47, AK-74, RPK, RPK-74, Bizon-2-07; AN-94 and Saiga-12K only if it folds with the stock; not the metal frames.
- **Reminder: go through the gun models themselves** (user, 2026-12-11: "remind me ... that i need to check the
  models if some have pads or not as integrated or if they look bad"): for every gun of both mods and GoM's, whether
  its model already shows a cheek pad / riser (then it belongs in CheekPads.INTEGRATED, not a part list), whether one
  listed as integrated really shows one, and whether any pad looks bad on its gun.
- Known weak spots (named for the review): small teeth along the wraps' slanted front edges; the risers' lower
  edges crease where the stock side has a groove (M16A2's front); the wraps run ~9-11k vertices (fine stations for
  the slanted edge), the risers ~1-4k; the M24's rest starts 48 mm ahead of its butt-spacer frame (guess from the side
  render); invented designs (no real product found): the A2 riser, the wraps' exact layouts on each stock.
- Played and accepted (user, 2026-12-14: "they're good"), the pads, holders and stock pads above included.
- Play check (all, as it was): fit / remove with a screwdriver, the pad in hand and on the floor, the bonus only with a
  magnified scope, sawing a stock hands it back, the integrated cheek rest guns' tooltip and stats.

## Gun ideas not picked yet (talked through 2026-12-07; none decided)

Asked "what can we make more with GoT?". Check each against GoM's own list before starting (two guns a release).
- Main mod (before 1993): **M1 Carbine** (needs .30 Carbine; common US surplus), **Ruger 10/22 and Mk II** (the
  .22 LR has only two guns), **VSS Vintorez** (9x39, beside GoM's AS VAL), vz. 58, SIG SG 550, HK21, Sten, MP40,
  **KS-23** (a 23x75mmR round: buckshot, slug, the "Zvezda" flash-bang).
  Also **FN MAG** (7.62x51mm, M13 links, beside GoM's M60; the user's idea, 2026-12-13, set aside for the M7 / M250).
- Offered with the 7.62x25 / 9x18 picks and not taken: PPS-43, CZ 52, PPD-40; PB silenced pistol, CZ 82, P-64, PA-63.
- **9x21mm Gyurza** (Post-93; dropped "for now"): SR-1 Vektor and SR-2 Veresk as the release pair; the SR-2M
  (folding foregrip, suppressor mount) differs in play, the SR-1M does not; the Udav (2019) later. Loads SP-10
  (armour piercing), SP-11 (lead core), SP-12 (expanding), SP-13 (tracer). Not the Italian 9x21 IMI.
- Other Russian rounds with no gun here yet: 7.62x38R (Nagant M1895, main mod), 5.45x18 (PSM), 12.7x108 (KSVK /
  OSV-96, Post-93), 7.62x41 SP-4 (PSS), 9.3x64 (SVDK, Post-93), the underwater 4.5x40R / 5.66x39. Dates and
  figures here are from memory: check them before deciding the mod.
- Post-93 ideas: PP-2000, Saiga-12 / Vepr-12, AK-12, CZ Scorpion Evo 3, Tavor / X95.
- **More 5.7x28mm guns** (user, 2026-12-20, after the AR-57s: "are there still guns that use 5.7? We should add
  those"; listed, none picked yet; all Post-93; makers' dates and magazine sizes below are from memory: check them
  before building). The mod has the P90, P90 TR, PS90, Five-seveN, AR-57 PDW and AR-57 ULT Carbine.
  No new magazine: **KelTec P50** (2021, a big pistol fed by the P90's 50-round magazine), **CMMG Banshee Mk57**
  (2019, an AR pistol / SBR on the Five-seveN's magazines; our AR-57 lower pipeline), **Diamondback DBX57** (2020,
  a small PDW on the Five-seveN's magazines).
  One new magazine for two guns: **Ruger-57** (2019, 20 rounds) + **Ruger LC Carbine** (2022, the same magazine).
  Pistols with their own magazine: S&W M&P 5.7 (2023, 22), PSA 5.7 Rock (2022, 23), Tisas PX-5.7 (2023), Fort-28
  (Ukraine, 2014), Five-seveN Mk3 MRD (2022). Others: Springfield Kuna (2025 PDW), Excel Arms Accelerator / X-5.7.
  Offered first: the P50 + Banshee Mk57 (no new magazine), or the Ruger pair. **Picked 2026-12-20: the P50 and the
  Banshee Mk57** (built: see the top of this file); the rest stay ideas.
- **M17 / M18** (SIG P320, 9x19mm; Post-93; 2026-12-14): the Army sidearm that goes with the M7 / M250, no new round
  needed. Neither GoM nor our mods have it (GoM has the P226). GoM's `MarzGuns.M18` is the smoke grenade: avoid a
  plain "M18" name for the pistol.

## Smaller open items

- [x] Sawn-off stock pace (3.32.0, 2026-12-10: Recoil Delay Set 30, was 1 + 9 under Gunworks' RealSingle; user:
      "still shoots very fast"): feel it on the sawn-off pistols and the Obrez (about 0.87 s between shots at Aiming 5);
      lower it (20 = about 0.57 s) if it now drags.

- [ ] Boxy cross-sections (user, 2026-11-27: "we can make them polygonal ... HK416, HK417 and Scars have this
      problem too. Note them for now."; parked again 2026-12-01: not in the muzzle-devices release): parts built as a side outline pushed out to a width read square in section in
      3/4 views. Make them polygonal (rounded or stepped sections, lofted like build_bizon.py ak_stock): the Bizons and
      the Vityaz (receiver, Bizon handguard, Vityaz lower handguard, grips), the HK416, HK417s and SCARs.
