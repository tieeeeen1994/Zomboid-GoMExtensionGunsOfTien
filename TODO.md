# TODO

Open work on GoM Extension: Guns of Tien and its Post-93 sub-mod. Finished features are not listed: they are taken as
working once played. Design: `docs/design.md` (main mod), `docs/post93_design.md` (Post-93). Findings: `CLAUDE.md`.
Shelved: resizing Guns of Marz's guns, `docs/gom_gun_scale.md`.

## Next guns (locked 2026-11-23, in this order)

Picked by the user from their wish list. Releases ship two or more guns each.

### 1. Tokarev release (main mod: round and guns all predate 1993)

- [ ] **Tokarev TT-33**: built and wired 2026-11-25 (docs/tt_preview.png, docs/design.md 4q, CLAUDE.md "Tokarev
      TT-33"). Play it: held and reloaded as GoM's pistols, the slide back with its tube in the dust cover, the
      magazine in the off hand, Steel Core and Subsonic loads, Hot Brass, its kits in World_Oldies_Spawner and the
      import pistols, its numbers against GoM's Hi-Power and M1911. Model passed (user, 2026-11-26).
- [ ] **PPSh-41**: built and wired 2026-11-25 (docs/ppsh41_preview.png, docs/design.md 4r, CLAUDE.md "PPSh-41").
      Play it: GoM's Thompson reload and SMG stance on a straight stock (the hand's place: the origin follows
      GoM's M24 rule), the drum and the box in the off hand, the handle running back, Auto / Single, cases up out
      of the top, its kits in the Oldies spawners. Model passed (user, 2026-11-26).

### 1b. Makarov release (user, 2026-11-26: "For makarov guns, let's add Skorpion and Kedr")

Built and wired 2026-11-26 in one sitting; both models passed (user, the same day: "mdoels pass"). They do not
share magazines (asked 2026-11-26): each gun its own, both the 9x18mm round.

- [ ] **Skorpion vz. 82** (main mod): docs/skorpion_preview.png, docs/design.md 4s, CLAUDE.md "Skorpion vz. 82". Play
      it: held and holstered as the TMP, GoM's MP5K reload with the straight 12 / 24 / 30
      magazines, the wire stock folded and open (Gunworks' stock key), both cocking knobs running with the bolt,
      cases up out of the top, Auto / Single at 850 rpm; its kit with the Russian guns (drug labs, stashes), and
      with Extend Loot Areas on with the short SMGs instead; 9x18mm boxes in gun stores.
- [ ] **PP-91 Kedr** (Post-93): docs/post93_kedr_preview.png, docs/post93_design.md "PP-91 Kedr", CLAUDE.md "PP-91
      Kedr". Play it: held and holstered as the
      MP7, the stock folded (its butt plate round the barrel) and open, the bolt in the right port and the handle on
      the left, 1000 rpm, the PMM and RG028 loads in it, its kit with the Russian guns (with Extend Loot Areas on
      with the short SMGs instead).

### 2. Bizon / Vityaz release, 3.26.0 (Post-93; wired 2026-11-28, not played)

The four guns (PP-19 Bizon 9x18, Bizon-2-01 9x19, Bizon-2-07 7.62x25, Vityaz 9x19) are built and wired: items,
models, Gunworks registries, rails, muzzles, stats, Hot Brass, tooltips, loot, icons, preview49, README / forum /
mod.info, changenotes.txt (3.26.0; both mod.info bumped). Everything as decided in docs/post93_design.md "PP-19
Bizon family" and CLAUDE.md "PP-19 Bizon family", except the two points below.

- [ ] Play it on a server: holding (rifle clips, all four upright), GoM's AK reload with each magazine in the off
      hand (the helicals are long; `_mag_prop2` puts their middle where GoM's AS VAL 20's is), the -2-07's box at
      `magazine_box` and helical at `magazine`, the Vityaz pair flipping sides (GoM's jungle animation; side 2 drawn
      at `magazine_2`, one magazine over) and the tape / part recipes, the -2-01 / Vityaz stock folding, the AK mount
      and optics, GoM's side / bottom rails and their lights, lasers and foregrip (the Vityaz's side rails are at
      its lower handguard's sides, read off the builder, never rendered), the 9mm cans, Hot Brass, loot.
- [ ] Upload with preview49 (the four guns) and the regenerated preview34 / 35 / 36 (loot) and preview41
      (suppressors: 42 of 87, 82 of 127) on the Steam page.
- Weak still (models, not blocking): the -2-07's AK-74 stock reads as a plank, the Vityaz's lower handguard is boxy,
  textures are plain (few markings), the selector / ejection side details are flat.

### 4. Galil ARM and SAR, PKM, Kiparis, 3.29.0 (main mod; models passed and merged into main 2026-12-04, not played)

User, 2026-12-02: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?". CLAUDE.md "Galil ARM and SAR, PKM, Kiparis";
pages preview57 / preview58.

- [ ] **Galils**: AK reload with the 35 and 50, the charging knob moving, the stock folding to the right, the ARM's
      bipod down and resting, the top rail and optics, AR muzzle parts, cases to the right; import-spawner kits.
- [ ] **PKM**: M60 reload with the box in the off hand, the bipod, automatic only, cases to the left, no link
      prompts, the belt's rounds going as it fires (9, 5, 1), GoM's AK mount and an optic on the side rail;
      Russian-spawner kit.
- [ ] **M249**: a reload with the remade 200-round box in the off hand.
- [ ] **Kiparis**: held and holstered as the Skorpion, MP5K reload with the 20 / 30, the stock folding over, the
      9x18 mount and parts on its barrel; Russian / short-SMG kits by Extend Loot Areas.

### 5. AN-94 (Post-93; model approved 2026-12-04, wired the same day for 3.29.0, not played)

CLAUDE.md "AN-94"; preview59; sheets docs/post93_an94_passes.png and docs/post93_an94_preview.png.

- [ ] Play it: Single / Burst / Auto (the pair at 1800 rpm then 600, the pair's second round with no spread), the
      charging handle running back on each shot and closing on the empty chamber, GoM's AK reload with the AK-74
      magazines in the off hand, the stock folding to the right side, GoM's AK mount on the left rail with the
      optics, Hot Brass, its kit with the Russian guns.

### 6. ASh-12.7 and its 12.7x55mm (Post-93; round built 2026-12-05, gun modelled and wired the same day for 3.29.0, not played)

User, 2026-12-05: "why not ash 12? Let's build the round as well and the special ammunition and then ash 12
itself". CLAUDE.md "12.7x55mm for the ASh-12.7"; preview60.

- [ ] **Upload 3.30.0** (3.29.0 went up 2026-12-04 with the Galils, PKM, Kiparis, AN-94 and M249 box; 3.30.0 =
      the ASh-12 and 12.7x55mm, the 7.62x51mm mount in the main mod, the AN-94 tooltip line; both mod.info at 3.30.0,
      changenotes.txt ready): add preview60 and replace preview34 / 36 (loot), preview41 (suppressors) and preview54
      (attachments) on the Steam page (it has preview2-59).

- [ ] **Play the ASh-12** (model approved 2026-12-05, wired: items_ash12.txt, ASH12.lua): an optic swapping the
      body to ASH12_SC (handle off) and back on removal, the FAMAS reload with our magazines in the off hand (their
      Bip01_Prop2 is GoM's FAMAS 25's moved by the meshes' centres: check the hand), the charging handle's travel, the
      cans' and brake's stats and the mount rule, foregrips on the bottom rail, the found-gun table, Hot Brass, loot.
      Guesses to confirm in play: sound 131 / 37 (30 grains), the compact can 30 / 8, magazine and part weights.
- [ ] Play the rounds with the gun: the four loads' numbers, the PD-12's two projectiles, Hot Brass, the boxes'
      open / pack recipes (10s), Ammo Maker's four recipes; the new box model (build_127x55_box.py) on the floor
      (standing upright, resting on its base, its size beside the gun) and in the hand.

### 3. Four guns of 1993 (main mod; uploaded in 3.28.0 on 2026-12-02, remodel in 3.28.1 on 2026-12-03, not played)

User, 2026-12-02: "m3 grease gun, ac-556, Makarov PM and Colt 635". CLAUDE.md "Makarov PM, M3, Colt 635 and AC-556";
pages preview55 / preview56.

- [ ] **Makarov PM**: GoM's pistol reload, the slide back on each shot, the 8 in the off hand, Hot Brass, the ankle holster; its kits
      with the civilian and import pistols.
- [ ] **M3**: Thompson reload and SMG stance, its 30 and GoM's MAC-10 30 / 40 on the gun and in the off hand, its 30 on GoM's MAC-10
      (placed in GoM's MAC-10 space, in the off hand there with its Thompson prop point), automatic only, the
      wire stock in and out (Gunworks' stock key), 450 rpm, cases to the right; kits in army storage and the Oldies.
- [ ] **Colt 635**: AR reload with the Uzi magazines in its well (all six), the XM177 stock, rails and parts, the brass deflector;
      police SMG kits.
- [ ] **AC-556**: Mini-14 reload, Auto / Burst / Single (three rounds, Gunworks' 500 ms burst cooldown), the C-Mag and ProMag 65, the selector and lug seen in game, the forend rails with a
      foregrip, light and laser; police
      rifle kits.

### 7. More Tokarev and Makarov guns (main mod; picked 2026-12-07; references swept, the vz. 26 modelled, nothing wired)

User, 2026-12-07: "let's add more tokarev and makarov chambered guns", picked from a list: **Sa vz. 24 and vz. 26**
(7.62x25mm; both, as two guns on one receiver), **APS Stechkin** and **PM-63 RAK** (9x18mm). All four predate 1993.
Decisions and findings: CLAUDE.md "Sa vz. 24 / 26, APS Stechkin, PM-63 RAK"; photo ids, part x angle tables and gaps:
docs/tok_mak_coverage.md. Nothing of 2026-12-07 was committed by Claude: commit and push before switching computers
(`references/sa26`, `aps`, `pm63` are about 370 MB of photos; `tmp/` is ignored and does not travel: the vz. 26's reading grids and one
sheet a pass were copied to `references/sa26/grids/` and `passes/`, only its render folders stay behind).

Waiting on the user:
- [ ] **Look at the vz. 26** (docs/sa26_passes.png: model beside the photos, six passes) and say what is wrong.
- [ ] **The hold of both Sa guns**: rifle-held as the M3 and PPSh-41 (built that way, recommended: the vz. 24's
      fixed wooden stock only makes sense shouldered), or the vz. 26 pistol-held as our full-size Uzi.
- [ ] **The APS holster-stock in wood (early guns) or brown bakelite** (the common one; recommended, one is
      photographed from every side).
- [ ] On the Mac only: Steam listed the Workshop items as installed with the content folder empty (CLAUDE.md, "GoM
      on the Mac"): Properties > Installed Files > Verify integrity, or resubscribe GoM, Gunworks, Ammo Maker and
      Hot Brass. The Windows PC has them, so the wiring can be done there.

Then, in this order:
- [ ] **vz. 26, after the user's answer**: fix what they name; its known weak spots are the faceted front sight
      hoop, the stock arm without its groove, the faint knurling on the rear cap, the butt plate's peaked top.
      Rebuild: `blender -b --factory-startup -P scripts/build_sa26.py` (add `-- --samples 8` while iterating),
      `... -P scripts/render_sa26.py -- DIR`, `python -I scripts/sa26_photo_compare.py DIR [x0 y0 x1 y1 zoom]`,
      `python -I scripts/sa26_review_sheets.py DIR`, `python -I scripts/make_sa26_passes.py DIR`.
- [ ] **Sa vz. 24**: the same receiver without the hinge block, with the wooden stock and its steel socket.
      Measure the Prague museum photo (`references/sa26/search/samopal_vz_24_wooden_stock/02.jpg`, left side) with
      `scripts/photo_grid.py` at its own scale (445 mm from the muzzle to the rear cap; 686 mm overall). The
      stock's right side, top and rear were found in no photo: built as the left mirrored, named as a guess.
      One builder for both guns (build_sa26.py, a second FBX), one magazine.
- [ ] **PM-63 RAK**: coverage table first against the four search sets not gone through yet
      (`references/pm63/search/pistolet_maszynowy_wz_63_rak`, `..._slide_compensator_closeup`,
      `..._rear_view_stock_folded`, `..._holster_kabura`); measuring photos `raw/sally_000 / 001 / 004`
      (2560 px, both sides, stock open and in), top `raw/sally_005 / 007`, rear `raw/fw_008`. Scale from 333 mm
      (stock in) and check it on 583 mm (open). Its slide is the Bolt part (open bolt, the slide runs back);
      stock and foregrip fold.
- [ ] **APS Stechkin** and its holster-stock as a separate part: left measuring photo
      `search/stechkin_aps_pistol_left_side/25.jpg`, stock fitted flat in
      `search/апс_стечкин_с_пристегнутой_кобурой_прикладом/01.jpg`. Gaps still open: the bare stock slot in the
      grip's back, a straight top view of the slide's front half, a large right-side photo (docs/tok_mak_coverage.md).
- [ ] **Wiring, all four** (needs GoM on disk): items and models (`gen_scripts.py`), magazines and their hand
      points, Gunworks registrations (profiles "7.62x25mm Sa 26", "9x18mm APS", "9x18mm PM-63" in the two families
      that exist; rpm 650 / 750 / 650; Auto / Single on all four: the Sa guns and the PM-63 by trigger pull, the
      APS by its selector), the folding stocks, the APS stock part and its stats, loot (the PM-63 with the Russian
      guns by Extend Loot Areas; the Sa guns and the APS to decide: Oldies or import spawners), Hot Brass,
      tooltips, sounds from sound_model.py, design tables in docs/design.md (4t onward).
- [ ] Icons, preview pages, README / forum / mod.info, changenotes, version bump in both mod.info. The Dragon's
      Breath rework (10 s burn, each hit restarts it; committed, unreleased, not played) goes out with them.
- [ ] Wikimedia Commons answered 429 during the sweep (1 file for the Sa guns, 10 for the PM-63):
      `ref_hunt.py search sa26 commons "Sa vz. 26 samopal"` and the PM-63's again another day.

## Release 3.25.0 (uploaded 2026-11-26, not played)

- [ ] Play the new rounds: box and carton icons, open / pack recipes, Ammo Maker's Tokarev loads, Hot Brass casings.

## The A-91M (Post-93, rebuilt 2026-11-25 in eight remodel passes; model accepted 2026-11-25: "good enough")

- The A-91M Prototype's model (`A91MPROTO`, CLAUDE.md "A-91M Prototype") is accepted with its openings as they
  are (user, 2026-11-25: "looks like it's correct for the proto").
- [ ] Play it: the launcher swap and its raised sight leaf, the 20-round magazine in the well and in the off hand
      on the FAMAS reload (our own magazine, no hand copy: as the 9A-91's), the SV-98 with the 20 in (it hangs
      55 mm under the stock; not rendered), the charging hook riding back, optics on the handle, Hot Brass forward, loot, its numbers
      against the SVU and HK417.
- The decisions in docs/post93_design.md "KBP A-91M" were reviewed 2026-11-26: launcher integral and loot kept,
  the A-91M 39 takes GoM's PBS-1 (user: "let's allow A-91M 34 to be used with PBS please"; read as the 39, the
  PBS-1 being a 7.62x39 can). The shotgun loads' numbers (birdshot, flechette, Dragon's Breath) were approved
  the same day (user: "12g ammo stats are good to go too").
- [ ] Play it: the launcher swap (Gunworks radial), GoM's FAMAS reload with the AK magazines in the off hand, the
      charging hook riding back, optics on the handle rail, muzzle parts, Hot Brass forward, loot.

## Special rounds audit (2026-11-25: all built the same day; CLAUDE.md "Special rounds audit")

- [ ] Play them: each load's box, icon and Ammo Maker recipe; the flechette part recipe; the B-32 and Dragon's
      Breath fire in single player and on a server (a zombie run by another client), that no ground fire starts
      and corpses do not burn.

## Muzzle devices for every calibre (user, 2026-12-01)

User: "We need to add suppressor, muzzle brakes, compensators and flash hiders for each ... Base this on reality, only
after do we make it game-y", then "keep [duplicates] ... Let's start with real existing ones that don't exist yet. Add
in todo the ones that we need to invent." Post-93 items are fine where the real one is post-1993. Duplicates stay
(cosmetic choice for players). Revolvers: no real can (cylinder gap) and porting is cut into the barrel.

Built 2026-12-01 (not played): KRISS Vector flash hider (Post-93, every Vector); merged across calibres: the AK-74
brake on every AK, the SF3P on the MP7s too, one Clark Compensator for 9mm and .45 (old ones swapped under sandbox
option MigrateSavedParts2, a new key: test the swap on a saved world with old Clarks fitted and loose). Preview pages 39-41
redone 2026-12-01 with new pages 50-53 (CLAUDE.md "Muzzle pages redone"); add 50-53 on the Steam page by hand. Same day: mounts drawn slim under our devices and the Grozas' / A-91M's AK canon moved to the barrel's
end (CLAUDE.md "Muzzle parts must show"; scripts/muzzle_fit_audit.py: 0 reported). To see in game: a device on a slim
mount (AK-47 + slant, M1911 + Clark, Vector .45 + hider, SCAR-H + SF3P), the mount alone, and the PBS-1 on a Groza-1.
Every new muzzle part or mount below: run the fit audit before calling it done.

### Real devices: built 2026-12-01 (CLAUDE.md "Real parts for the calibres that had none"; not played)

Ten parts and six family mounts (7.62x54mmR, .30-06, 12 gauge, 9x18mm, .50 AE, .22 LR): PBS-4, Bramit, Maxim Model
15, M2 flash hider, Lyman Cutts (main); TGP-V, Salvo 12, Kedr-B, Sparrow 22, Desert Eagle brake (Post-93). To see in
game: each on its gun (the M2's arm under the Garand's gas cylinder, the Maxim's coupling round the M1903's front
sight, the Kedr-B can over the barrel, the Desert Eagle brake's outline against the barrel), the mount alone, a
suppressor wearing out and being repaired, both spawners. Left out, and why:

- SV-98 muzzle brake: the rifle's conical muzzle sleeve is its thread protector and is part of our model (built-in
  devices stay cosmetic); no separate brake is documented for the plywood rifle.
- SV-99: its factory suppressor is part of the model (never seen without it), so the Sparrow 22 is the HK416 .22's only.
- Sawn Mosin models: moved 0.0344 back to GoM's Mosin of 2026-10-30 and given its current points the same day
  (scripts/move_nodes.py, gen_scripts.py MOSIN_*). To see in game: a Mosin does not jump in the hands when its
  stock or barrel is sawn, and a scope sits on a sawn one as on the whole rifle.

### Invented parts: built 2026-12-01 (CLAUDE.md "Invented parts"; not played)

19 items in one made-up line, merged by bore class (user: "We can merge stuff"): TS / TB / TC / TF -6, -9, -30, -45
and TB / TC / TF -12, each drawn on a gun at its calibre family's size; five more mounts (7.62x25mm, .30-30, .45-70,
.38 / .357, .44). Every calibre has all four kinds now.
- Icons made 2026-12-01 after the user approved the shapes (docs/muzzle_invented_icons.png).
- To see in game: one of each kind on a rifle and on a pistol (the compensator's ports up on both), a revolver
  with its mount and can, the slim mounts on the 9mm and .45 guns that had GoM's or our adapter until now (Uzi,
  TEC-9, Glock 17). Also fixed there: parts with a top were upside down on pistol-held guns (the Clark compensator
  since 3.20.0, the Desert Eagle brake's ports and the Kedr-B can's lug of the same day).

Left-out guns handled the same day (user's answers, 2026-12-01): built-in suppressors (MP5SD, Groza-4, AS VAL,
SV-99) and the double barrels (Double Barrel, Model 555, TOZ-34, sawn or not) stay without parts; the LMGs got their
own line (TS / TB / TC / TF-LMG: M249, AUG HBAR, RPD, RPK, RPK-74, M60, BAR) on their usual mounts; SVD, SVU, A-91M
Prototype, AA-12, SPAS-12, Trench Gun, Model 1887 got their calibre's mount and parts (docs/muzzle_leftout_review.jpg).
- Revolvers take no suppressor (user, 2026-12-01); the Colt Single Action Army has GoM's .45 mount and the
  TB / TC / TF-45. The MP5K takes the MP5s' parts (user: "mp5k should get from the mp5 family").
- Shotgun chokes (2026-12-01; CLAUDE.md "Shotgun chokes"): Full, Improved Cylinder, Spreader on the 12 gauge
  mount, one slot with the other parts. To see in game: the pattern tighter / wider at 5-15 tiles, the range change.
- [ ] **Durability for muzzle devices, only when GoM does it** (user, 2026-12-01: "Durability for other canon
      attachments will rely on GoM if theirs start to have condition"): today only suppressors wear (GoM's
      AttachmentsDurability). On each GoM update, check whether its LR2 / LX / Trix42 gained condition; if so, give
      our brakes, compensators, flash hiders and chokes the same (follow GoM's numbers and repairs).
- [ ] GoM's muzzle device spawner picks one family at a time, and there are many more families now, so each part
      is rarer than before. With Extend Loot Areas on, it (and every other attachment spawner) is in more places
      since 2026-12-01; off stays GoM's six places. Weigh it further only if parts are still too hard to find.

## Gun ideas not picked yet (talked through 2026-12-07; none decided)

Asked "what can we make more with GoT?". Check each against GoM's own list before starting (two guns a release).
- Main mod (before 1993): **M1 Carbine** (needs .30 Carbine; common US surplus), **Ruger 10/22 and Mk II** (the
  .22 LR has only two guns), **VSS Vintorez** (9x39, beside GoM's AS VAL), vz. 58, SIG SG 550, HK21, Sten, MP40,
  **KS-23** (a 23x75mmR round: buckshot, slug, the "Zvezda" flash-bang).
- Offered with the 7.62x25 / 9x18 picks and not taken: PPS-43, CZ 52, PPD-40; PB silenced pistol, CZ 82, P-64, PA-63.
- **9x21mm Gyurza** (Post-93; dropped "for now"): SR-1 Vektor and SR-2 Veresk as the release pair; the SR-2M
  (folding foregrip, suppressor mount) differs in play, the SR-1M does not; the Udav (2019) later. Loads SP-10
  (armour piercing), SP-11 (lead core), SP-12 (expanding), SP-13 (tracer). Not the Italian 9x21 IMI.
- Other Russian rounds with no gun here yet: 7.62x38R (Nagant M1895, main mod), 5.45x18 (PSM), 12.7x108 (KSVK /
  OSV-96, Post-93), 7.62x41 SP-4 (PSS), 9.3x64 (SVDK, Post-93), the underwater 4.5x40R / 5.66x39. Dates and
  figures here are from memory: check them before deciding the mod.
- Post-93 ideas: PP-2000, Saiga-12 / Vepr-12, AK-12, CZ Scorpion Evo 3, Tavor / X95.
- The bigger debt is play-testing: nearly everything since 3.25.0 above is "built, not played".

## Smaller open items

- [ ] Boxy cross-sections (user, 2026-11-27: "we can make them polygonal ... HK416, HK417 and Scars have this
      problem too. Note them for now."; parked again 2026-12-01: not in the muzzle-devices release): parts built as a side outline pushed out to a width read square in section in
      3/4 views. Make them polygonal (rounded or stepped sections, lofted like build_bizon.py ak_stock): the Bizons and
      the Vityaz (receiver, Bizon handguard, Vityaz lower handguard, grips), the HK416, HK417s and SCARs.

