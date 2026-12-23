# GoM Extension: Guns of Tien — working notes

Everything needed to continue this project on another machine (written 2026-10-14). Engine notes for B42 in general
live in `~/Zomboid/Workshop/ZomboidFixesB42/CLAUDE.md` (read it too: load order, Kahlua pitfalls, networking, tooling);
GoM conversion research in `~/Zomboid/Workshop/VWP2GoM/docs/`. Open work: `TODO.md`. Designs: `docs/design.md` (main
mod), `docs/post93_design.md` (Post-93). Nothing in this repo has been run in game yet. It is a git repo (branch
master) and is listed in `~/Zomboid/Workshop/TienMods.code-workspace`. Work happens on the Mac and on a Windows PC
(Blender 5.2 at `C:/Program Files/Blender Foundation/Blender 5.2/blender.exe`, Python `py`, GoM under
`C:/Program Files (x86)/Steam/steamapps/workshop/content/108600`); `make_art.py` finds either install.

## Working rules (the user's; kept here because Claude's memory stays on one computer)

- **Reports dropped as other mods' incompatibilities** (user, 2026-12-22: "Drop these. they're mod incompatibilities
  that aren't this mod's responsibility."), don't re-open: automatic guns firing no bullets, no hits in Project
  Viewpoint, a null weapon with The Crossed Mod, the HK416 taking no attachments. None was reproduced here.

- **No animal names on box art, ever** (2026-12-16, user: "for box art, remove the animal name. never add animal
  names ever again"; "Yes" to taking them off the older boxes too): no made-up maker named after an animal.
  ROSOMAKHA (PS-12, STs-130), IRON WASP (5.7x28), SAKER (7.62x25) and TUSKER (9x18) came off the same day. An
  animal emblem drawn on a box is not a name; the rule is about the words.

- **A photo the user sends settles the question** (2026-12-03, after the PKM box was turned the wrong way twice:
  "Why do you keep messing this up?"): build what it shows. Read each face of a 3/4 photo by where its edges run
  against the gun's axis and the bipod's spread, never re-read it to agree with another reference; when other
  photos seem to disagree, say so and ask before building either.

- **Flip-up iron sights fold down under ANY optic, on every gun** (user, 2026-12-15, on the M7 / M250 Workshop page
  showing a front sight standing behind a red dot: "for M7 and M250 AND ALL GUNS. iron sights need to be flipped
  down if there's a sight or a scope"): red dot, holographic or scope, both sights go down (`_FD`); a new gun
  with flip-ups registers with `IronSights.Register` and gets that. Pictures too: any render with an optic
  draws the `_FD` body. Fixed sights (AK, Uzi, UMP...) cannot fold and stay. See "Iron sights under optics".
- **Assume only as last resort** (user, 2026-12-04, on the AN-94: "Be sure to collect a lot of angles for accuracy! Assume only as last resort."): every shape and number comes from a photo, a measurement or a source; when none can be found after looking, the guess is named as one in the gun's section and to the user.
- **A clear photo per angle before building a part** (user, 2026-12-04, after the AN-94's charging handle and stock:
  "No reference on an angle, then you're terrible at the modeling"): before modelling, make a coverage table (each
  part x side, top, front / rear, 3/4) naming the photo that shows it clearly. A side photo gives the outline only,
  never depth or which way a part points: every part needs a second angle. A gap is searched for, then asked for
  (name the part and angle), before building; a part built on a gap is listed as a guess. Each part's render is
  checked beside every photo that shows it, from that photo's angle, and big shapes are settled before details.
  Published data counts as a reference too (user, 2026-12-04: "You can also use existing world data like
  dimensions"): overall / folded length, height, width, barrel length, magazine and part sizes from manuals, makers
  and spec sites fill a missing angle (a width fixes a top view) and check the photo scale; cite the source.
  The sweep runs before pass 0 with `py -I scripts/image_search.py <gun> "query" ...` (Bing through hidden Edge,
  Commons API when Bing gives nothing; never past a captcha): one numbered contact sheet per query in
  `references/<gun>/search/`. Expect noise (other guns' stocks, AI images, game renders, CGI scenes): only real
  photos are references; game models and CGI are not, however clean they look.
- **What worked on the Mk 14: do it this way again** (user, 2026-12-10, after one review and one correction: "I am
  pleased with the result of this. only a few back and forths from us and only 1 review and the gun looks good
  already"; asked to note the strengths). Which of these earned it is my reading, not the user's words:
  1. **Scale from something certain in the photo** (19 Picatinny pitches of 10.0 mm), not from a published length
     whose stock setting is unknown; then one known part (the magazine's depth) as the cross-check.
  2. **Numbers before eyes**: a per-gun `*_edges.py` that prints the photo's outline and the render's in the
     builder's mm by column AND by row, with `--diff MM`. It found every big error of pass 0 in one run and caught
     three grid crops read 5-10 mm off. Grid crops are for finding parts, not for measuring them.
  3. **One named weakness class a pass**, listed before touching the builder: reference matching (outline), then
     trigger / guard / safety at 6x on the photo, then the stock, then receiver and muzzle, then slits. Big shapes
     were settled before details, so no pass undid another.
  4. **Thin curved parts from fitted curves**: the trigger as an arc through three read points with an even
     width (`arc3`, `ribbon`), the guard's centre line smoothed (`smooth`), instead of hand-typed polygons.
  5. **A second angle for every assembly before its pass** (Sage's stock module from the front), and the user's
     correction built at once, with the reason written into the builder.
  6. **`gap_scan.py` and `openings.py` before showing**, every spot closed or named as a real opening.
  7. **Fast loop**: `--samples 8` builds (45 s) and one `run.sh` that builds and renders a pass; 48 samples only
     for the last one. Six builds cost less than one careful look.
  8. **Reuse GoM for what is the same gun** (magazine item, bolt swap, reload, sounds, sight window) and write the
     wiring from the nearest gun's generator function; then check_refs, the tests, attachment_audit and fit_audit
     before saying it is wired.
  9. **Show once**: only the last pass, beside the sheet of all passes, with the guesses and the weak spots named.
  Added on the Saiga-12K the same day (my reading again):
  10. **A skin over sections for anything that tapers or bulges across the gun** (handguard, stock, cover): `loft`
      / `loft3` with `arch` / `round_rect` rings. A slab narrowed by moving its vertices shades as wedges and loses
      its paint, and a slab with a bevel near its half width folds its outline (the cover's port was then added
      inside out instead of cut: `cut()` now checks volume and open edges, and smooths again after the solver).
  11. **Compare at the part's own zoom**: `saiga12_compare.py` (photo over render, same window, a 10 mm grid on
      both) at 5 px a mm for an assembly, 9 for the receiver, 14 for the trigger group, 18 for a wire fitting. The
      outline tool cannot see inside a black gun: lift the photo (`** 0.42 * 1.25`) and read the inside there.
  12. **Cross-check the scale three ways** when the maker gives several sizes (open and folded length, barrel
      length, a thread): one gives the scale, the rest must land on the photo's hinge, breech and barrel.
- **A fitting has to read as what it is for** (user, 2026-12-10, on the Saiga's first sling swivel, a thin wire
  drawn flat in the stock's side: "fix the clip. that's supposed to be where a sling can be attached"): a sling
  swivel is a loop a sling goes through, hinged in its eye and standing off the surface; a latch has a hook; a
  catch has a lever. Read such parts at 15-20 px a mm before building them, and look at them in a 3/4 view.
- **Optics forward on side mounts** (user, 2026-12-10: "can we move the AN-94 sight positions a little bit forward?
  ... Maybe saiga 12 will also have to"): the seat's middle is 126 mm ahead of the origin on the AN-94 (was 98)
  and the Saiga-12K; GoM's own AK-74 has it at about 150. One `scope` point carries every optic, so they all move.
  A new gun with GoM's AK mount starts there.
- **A gun's well-known magazines come with it** (user, 2026-12-10, the day the Saiga-12K was reported with its
  two factory boxes only: "where's the saiga 12 drum mag?"). My reading, not a stated rule: list a new gun's
  famous magazines (drums, extended ones, aftermarket too) before wiring and build them, or say at hand-over
  which were left out and why.
- **A side photo stacks the left and the right part** (user, 2026-12-10, on the Mk 14's stock after pass 0: "Don't be
  fooled from the reference. The stock uses a bar on each side (so two bars) for retractability"): two like parts
  that read one above the other in a side photo (rods, rails, struts) may be a left and a right one at ONE height,
  seen from a little above. Find the 3/4 or end-on photo before giving them two heights; the side photo's stacked
  outline is then not matched on purpose, and the builder says so.
- **No gaps between parts that meet** (user, 2026-12-08, after pointing out four on the Sa guns one by one: "can
  you make it a rule in modeling that parts need to be enclosed as such and not have stupid gaps?"): a model is
  closed. Where two parts touch on the real gun (stock and receiver, guard and frame, housing and frame, block
  and housing, slide and frame, foregrip and frame), one runs **2 mm or more into the other**; a part never ends
  at the other part's drawn edge, since bevels and reading errors then leave daylight. Nothing ends in mid-air: a
  guard's leg, a strap or a lever runs into what holds it. No part's lighter inside (a magazine's top) shows
  through a joint. Before any render goes to the user: `py -I scripts/gap_scan.py SIDE_RENDER.png PX_PER_MM` on
  the side render of every state (stock in and out, slide back, each magazine), every spot it lists either
  closed or named as a real opening that a photo shows (a trigger's pocket, a sling slot); and the 3/4 renders
  looked over for the same, since the scan only sees through-holes from the side. Holds for every gun, old ones
  when they are next touched.
- **One entry per key in a Lua table** (found 2026-12-01, a player: "birdshot no longer works"): a key written
  twice in one table constructor is set twice, the later value replacing the earlier with no error. 3.25.0 added
  the special rounds as second `["12Gauge"]`, `[".30-06"]`, `["7.62x51mm"]` entries in the main mod's
  `Ammunition.lua` families table and a second `["4.6x30mm"]` in Post-93's, so from 3.25.0 to 3.26.1 the
  birdshot, both rifle soft points, and the 4.6x30mm DM11 and subsonic were in no Gunworks family: no gun or
  magazine took them. Add a round to its family's existing entry. `py tests/duplicate_keys_test.py` scans every
  Lua table of both mods; run it with the other tests before a release.
- **Muzzle device wear follows GoM** (2026-12-01: "Durability for other canon attachments will rely on GoM if theirs
  start to have condition"): our brakes, compensators, flash hiders and chokes get condition only once GoM's own
  devices do, then with GoM's numbers and repairs. Suppressors already wear as GoM's.
- **Clipping = arms through the body only** (2026-10-28: "I'm generally fine with guns clipping. I just hate unnatural
  movement in the body"). Fix arms with elbow / shoulder, smoothly; never move the gun or hands off the clip's place.
  Done only when every frame measures no deeper than vanilla's own clip (TienInspectWeapon's clearance), the idle /
  aim it starts from included, no frame-to-frame pops; show GIFs and get a yes before packing over a shipped set.
- **Stance reviews**: one GIF per movement with the new stance, vanilla and the approved bullpup (AUG) side by side
  (`scripts/anim/stance_compare.py` + `stance_compare_gif.py`; masked emote copies through `shown_compare.py`).
- **Before modelling a part**: render GoM's equivalent and find a real photo (search Commons / the web before calling a
  part unbuildable or asking for photos). Drums face forward, round faces along the barrel: copy the axis of GoM's
  drums (PCA of the vertices). Triggers: see "Decisions taken with the user".
- **Photos**: don't spoof a browser user agent to get past refusals (auto mode refused it for IMFDB); Commons' API works
  with a generic one but answers 429 after a handful of downloads, so fetch the measuring photo first. Measure small
  photos by per-column foreground runs.
- **Preview captions**: only what plays (calibre, hold, magazines, attachments, fire rate); no barrel lengths, rails,
  variant trivia or visual details.
- **No `Co-Authored-By: Claude` line in commits**, no "Generated with" line in PRs (user, 2026-12-22: "remove the
  co-authored crap").
- **Follow GoM's balance** on every GoM / Gunworks update without asking. Custom carry stances (short SMG) stay dropped.
- **Ammo Maker** (2788256295) forbids extending it or AI use without STIMP's permission; the user has it (2026-11-21).
  If they say it ended, stop.

## What this is

One Workshop item, two mods in `Contents/mods/`:
- **`GoMExtensionGunsOfTien`** (folder `42/`, empty `common/`): an extension of Guns of Marz (GoM, workshop 3722134990,
  id `GunsOfMarz`) on the Gunworks gang framework (workshop 3722064198, id `SWMG`). `mod.info`:
  `require=SWMG,GunsOfMarz`, `loadModAfter=HBVCEFb42,SWMG,GunsOfMarz,ammomaker` (Ammo Maker optional, see "Ammo
  Maker" below). Item module `GunsOfTien`,
  ammo type namespace `gunsoftien:`, sandbox page `GunsOfTien`.
- **`GoMExtensionGunsOfTienPost93`**: add-on for things that did not exist in July 1993 (the MP7A1, the P90 TR, their
  4.6x30 / 5.7x28 ammo). Requires the main mod too. Module `GunsOfTienPost93`, namespace `gunsoftienpost93:`.
  (The user typed "GoMExtensionGunsOfTIenPost93"; the id was written with a lowercase i, flagged to the user.)

The user (Tien, author of the other `~/Zomboid/Workshop/Tien*` mods) wants **realism, set in Kentucky, July 1993**,
and rich, consistent designs; decisions are taken with them, step by step. Hard dependencies on GoM and Gunworks
are fine; Ammo Maker became optional on 2026-10-24 (user: "Marz specifically requested to make Ammo Maker
optional... follow GoM's footsteps"), so treat it as GoM does: used when present, nothing breaks without it. Follow
the vision of GoM. Before building a feature, check
`~/Zomboid/Workshop/*` for one of the user's own mods that already does it (e.g. `RakeFeathersToo` already rakes
feathers and eggs; a duplicate was built into Zomboid Fixes by mistake and removed).

## GoM's animations only (rule, user, 2026-10-29; branch gom-anims)

User: "drop all animations that we have for this branch and then let's use EXISTING GOM ANIMATIONS please for our
guns". Neither mod ships an AnimSet node or a clip (`media/AnimSets` and `media/anims_X` deleted in both): every gun is
held with vanilla's rifle or pistol clips, as GoM's guns are, and reloads with one of GoM's reload animIds through
Gunworks' registry (`shared/GunsOfTien/GoMReloads.lua`: `profile(animId)`, Gunworks' "none" style, GoM's durations
copied from the local table in its `Registries/ReloadsAndAnims/ReloadAnims.lua`, re-synced 2026-11-04: the clips'
real lengths now, aimed pistol variants added, M60 load 6.75). No grip registrations (`GunworksGripAnim`) either,
except GoM's own SMG / foregrip stances since its November 2026 update (section "Guns of Marz's November 2026
update, followed").

- Per gun, the closest GoM gun: Uzi, Mini Uzi, Micro Uzi, MP7A1 / A2, P90 TR, Vector 9mm (one-handed, pistol clips)
  "handgun2" (GoM's MP5K / TEC-9; the full Uzi was rifle-held on "MP5" until 2026-10-30, user: "the rifle stance
  doesn't look good on it"; the unused two-handed UZI_2H keeps "MP5"); Glock 21, Five-seveN, UCP "pistol_reload"; AUG A1 / A3 / Para / HBAR
  and the PS90 Carbine "famas_rifle" (the MDRx .223 / .308 too); SCAR-L and SCAR-H "left_handle_load" (GoM's BAR / AA-12: magazine pushed straight in, racked on the
  left; GoM's M4A1 has "ar15_rifle", the rear T-handle; the FAL's "fal_rifle" rocks its magazine in); UMP45 / UMP9 / Vector .45 "MP5"; M249 "m60_lmg" (its feed cover stays
  shut; `partState.ensure` shuts one an older reload left open). GoM's MP5s, MP5K and FAMAS are left to GoM's own
  registrations again.
- **Which side GoM's racks reach** (measured 2026-10-30: the left hand's knuckles in the Prop1 bone's frame, imported
  from GoM's `anims_X/Bob/*.glb` in Blender; each file stashes many actions, sample the one named after the file;
  gun axes from the aimed clips, where the gun is upright: right = Prop1 -x, up = +y, muzzle = +z): left side =
  `Ithaca_Reload_Rifle_Rack` + `Ithaca_IdleAimRifle_RackFAL` ("fal_rifle"), `Bob_Reload_FAL_Rack` / `_RackAim`
  ("left_handle_load"); right side, the hand over the top = `Ithaca_Reload_AK_Rack` + `Ithaca_IdleAimRifle_RackLeft`
  ("fnc_rifle", "ak_rifle"; the name means the left hand). Both SCARs have their handle on the left (`*_BOLT` at +X,
  the game's left), so the SCAR-L moved off "fnc_rifle" and the SCAR-H off "fal_rifle" (user, 2026-10-30). Only
  GoM's animIds, never our own nodes. Marz Mods Animsets for Linux has no `*rifleleft*` copies, so this reload is
  GoM's current one whatever the load order.
- Model orientation decides the hold: a gun modelled for the pistol clips (GoM's MP5K / MAC-10 way: the Mini and Micro
  Uzi, MP7s, P90, pistols) must be one-handed (no `TwoHandWeapon`: `WeaponType.getWeaponType` gives "firearm", the rifle
  clips, to a two-handed gun in both hands, which would draw it upside down); a rifle-held one must be modelled upright.
  So the Mini Uzi and MP7s lost `TwoHandWeapon` (gen_scripts.py, gen_post93_guns.py), and the full Uzi went back to its
  upright model of before 2026-10-28 (`GunsOfTien_UZI.fbx`, `UZI.png`, `scripts/uzi_points.json`,
  `scripts/build_uzi.py` restored from 75b3d8c^). Since 2026-10-30 (3.6.1) the full Uzi is pistol-held too:
  build_uzi.py turns it at export like the Mini (its texture is baked upright, so `UZI.png` is unchanged), no
  `TwoHandWeapon` / `RequiresEquippedBothHands` (both read from the script, so saved Uzis follow), Handgun swing and
  reload type, but AttachmentType Rifle with `rifle_back` / `rifle_back_bag` turns (the MP7's way: GoM's SWAT zombies
  and the police SMG loot hang it on the back); Hot Brass took the Mini's numbers. On 2026-11-01 the user first had
  it made two-handed again, then kept it pistol-held and asked for the two-handed one to stay "unused but existing"
  ("Marz has a plan"): the hidden item `GunsOfTien.UZI_2H` "Uzi Submachine Gun (Two-Handed)". build_uzi.py exports
  the Uzi's nodes upright as `GunsOfTien_UZI_2H.fbx` (UZI_2H_BODY / _BOLT / _HANDLE / _STOCK_FOLDED / _DEPLOYED, on
  UZI.png) and writes `uzi_points.json` "UZI_2H" (points(upright=True): rotates 0, GoM's rifle `world`, no
  `rifle_back`); gen_scripts.py makes it a fourth Uzi in `UZIS` (two-handed, Rifle swing, boltaction, the Uzi's
  rails, stock parts, icon and stats; in the magazines' and Mk9 parts' MountOn); Uzi.lua registers it as the Uzi
  but with GoM's MP5 reload; UziTooltips.lua and Hot Brass (the MP5's numbers) list it. Loot.lua never names it, so
  it only comes from an admin's item list. fit_audit.py: every part on it as on the rifle-held Uzi of before.
- Gone with the animations: CompactStance.lua (both mods), Bullpup.lua, OneHand.lua (one- / two-hand swaps, the
  MP5K's both-hands model), and the reload wrappers keyed on our animIds (magazine in the left hand, part spec pointed
  at the magazine, the M249's cover steps and STANAG hand models). `SavedModels.lua` copies GoM's live MP5K model over
  `GunsOfTien.MP5K_1H` / `MP5K_2H` for guns saved with them; the `MINIUZI_1H` / `MP7A*_1H` models stay (the guns' own).
  Items only those reloads used stay defined for old saves (the M249's part way open covers). The STANAG `_Hand`
  items are in use again since 2026-11-02 (HandMagazines.lua, section "RPK and RPK-74").
- **Charging handles move as GoM's do** (user, 2026-10-29: "I want us to use GoM's way"): GoM registers every one
  of its guns with `Animations.RegisterWeaponWithAnimatedParts` (`Bolt` = Bolt_Fired / Bolt_Lock, cycleTicks 3), the
  MP5s and MAC-10 too, whose real handles stay put when firing. Gunworks then draws the gun's `*_BOLT` model at
  `bolt_fired` for a moment after each shot, while the gun is empty (no round chambered) and during the rack, and
  attaches the part on every such call (so a gun saved without one gets it then). Ours now all are: Uzis, MP7s, P90,
  UMPs, M249, as the AUGs and SCARs already were. Travels (builders, real mm): Uzi 80, Mini 65, Micro 50 along a slot
  painted on the top cover; MP7 50 (out of the receiver's rear above the stock); P90 60 along new raised steel tracks
  (L 101-184); UMP 70 along its slot; M249 110 along its slot, the handle split off the body into `M249_BOLT` (M249s
  saved before get Bolt_Lock at their first shot or rack; the equip hook that fitted it was dropped 2026-11-04,
  GoM's way). Reworked from Commons photos (left / right sides) and renders of
  ours from six angles: the MP7's T-handle (stem under the rail end, crossbar, ribbed wing tabs; was one 40 mm
  block), the P90's tab behind its ring and the tracks. The Uzi knobs were already where IMI's are (measured: 75 /
  66 / 81 % from rear to front sight), the UMP's at the front of its slot high on the left.
- **The charging handle and the bolt are not always the same part** (user, 2026-10-30): on the **MP7** and the
  **AUG** (then, user: "update all guns ... in GoT", **every gun of both mods but the SCARs**) the handle stays forward
  while the gun fires; only the bolt carrier inside moves (seen through the ejection
  port) and locks back after the last round. So drawing their handle at `bolt_fired` on every shot and while empty is
  wrong for them; the handle should move only when racked. AUG (Wikipedia "Steyr AUG", read 2026-10-30): a
  non-reciprocating plastic cocking handle in a slot on the left of the receiver, joined to the carrier's left guide
  rod (with a forward assist); the right guide rod is the action rod that carries the gas piston's push; a hold-open
  locks the carrier back after the last round (A3: a bolt release button; earlier AUGs were racked to release it). MP7
  (Wikipedia: short-stroke gas piston as the G36 / HK416, rotating bolt, ambidextrous bolt catch lever; the rest from
  general knowledge, no H&K manual found): an AR-15 style T-handle at the rear top, squeezed to unlatch, pulled back to
  charge, non-reciprocating; ejection port on the right. The others (searched 2026-10-30): the **Uzi**'s top-cover
  knob is non-reciprocating (Wikipedia "Uzi": the cover and handle spring forward once the bolt is caught; open
  bolt); the **UMP** is closed bolt and locks open after the last round, release catch on the left (Wikipedia; its
  H&K-style left handle as non-reciprocating from general knowledge); the **P90** is straight blowback, closed bolt,
  handles on both sides, cases down a chute behind the grip (Wikipedia; non-reciprocating handles from general
  knowledge); the **M249** fires from an open bolt (Wikipedia), FN's civilian M249S lists a non-reciprocating
  handle. The SCAR's handle reciprocates (left as GoM's swap). GoM's own MP5 family (our models, GoM's guns and
  registrations) stays as GoM animates it (user, 2026-10-30: "GoM does it correctly"). Open-bolt guns (Uzis, M249) keep Gunworks' states
  (bolt back after each shot and on an empty gun), not the real rest-open bolt.
  **Built 2026-10-30** (user: "i want them fixed"): GoM's Bolt part now draws the **bolt / carrier** (`<gun>_BOLT`:
  a thin plate over the ejection port's front half, flush with the receiver / stock; `bolt_fired` = half the port,
  real mm: MP7 24.5, AUG 17, Uzi 25.5, Mini 28, Micro 19.5, UMP 28.5, P90 16.5 (port under the gun, L 262-296), M249
  19.5 (port moved onto the receiver's flat underside, L 540-580)), and the handle is a part of its own,
  `GunsOfTien.ChargingHandle_Forward` / `_Back` (PartType ChargingHandle, `items_handles.txt` from gen_scripts.py
  `charging_handles()`), drawn as `<gun>_HANDLE` (MP7A1, AUG, AUGPARA, UZI, MINIUZI, MICROUZI, UMP, P90TR, M249) at
  the origin or `handle_back` (the old bolt travels: MP7 50, AUG 92, Uzi 80 / 65 / 50, UMP 70, P90 60, M249 110). The port's
  front half is painted as the open chamber, its rear half as the carrier's grooved steel side, so the plate sliding
  back shows the chamber and never stands outside the port (no cut in the meshes). Every AUG draws the A1's
  `AUG_BOLT` (the A3 / Para / HBAR share the A1's stock and its `paint_body`). `shared/GunsOfTien/ChargingHandle.lua`
  holds `ChargingHandle.ANIMATED_PARTS`, which each gun file registers with Gunworks' own
  `Animations.RegisterWeaponWithAnimatedParts(gun, ChargingHandle.ANIMATED_PARTS)` (one shared entry, as GoM shares
  `Bolt_AR15`): GoM's `Bolt` swap when firing, and a `reload` table `MultipleAttachment = { Bolt, ChargingHandle =
  { open = _Back, locked = _Forward } }`.
  Since Gunworks' 2026-10 update, `Animations.CallAnimationFunction(weapon, open, route)` uses an entry's `reload`
  table instead of the entry for route "reload" (rack `rackStart` / `rackEnd`, `openWeapon` / `closeWeapon`, the
  server's split-rack stroke record), while firing keeps the entry: exactly a part that moves only while racked. GoM
  does its AR-15s' `Charging_Handle` and its revolvers' swing-out cylinder that way (`AnimationsFiring.lua`). Until
  2026-11-04 the file wrapped ISRackFirearm animEvent / complete / stop and `CallAnimationFunction(weapon, open)`,
  which dropped `route` for **every** gun, so with Guns of Tien loaded GoM's AR-15 handles and revolver cylinders
  never moved (Marz, 2026-11-03: "your charging handle code is overwriting it"). Never wrap Gunworks' animation
  functions; when one must be wrapped, pass `...` through. A gun saved before the part existed shows no handle until
  its first rack fits one, and an interrupted rack leaves the handle back until the next one, both as GoM's AR-15s
  (user, 2026-11-04: GoM's way, so the equip hook that fitted it was dropped); found guns get it from their required
  parts. Checked with lupa against Gunworks' real `Animations.lua`. A separate part
  is needed because the back slot (`AttachedModelNames`) and the floor (`ItemModelRenderer`) draw only the **first**
  ModelWeaponPart line matching a part (`break`); in hand (`ModelManager.addWeaponPartModels`) every match is drawn.
  Gunworks moves all registered parts together (one open / locked state for shots, empty and rack), so it cannot
  move a part only while racked by itself. Review renders: render_mp7.py `port_*` / `*_q34`, render_aug.py
  `AUG_port_*` / `AUG_handle_*`.
- Kept for reference only, nothing of them ships on this branch: the sections below on the short SMG / compact SMG
  stance, the bullpup set and stance, "No clipping", the P90 and MP7A1 reloads. The build tooling they name
  (`scripts/anim/`, `scripts/post93/anim/`) and the `tmp/` build output were deleted from this branch (2026-10-29);
  the scripts are on `main` and in git history.
- Reference photos and traced outlines live in `references/` (was `tmp/ref`; git-ignored, kept out of the repo as
  before): `make_aug_art.py`, `aug_photo_grid.py` and `make_uzi_art.py` read them.
- Remote players' hand items (42.21 `EquipPacket.parse` on a client): rebuilt from the item bytes on every Equip
  packet (a new object each time) with `setContainer(remote player's inventory)`, so `gun:getContainer():getCharacter()`
  finds the holder there too; the bytes are the server's copy, so a client-side `setWeaponSprite` never travels
  (`SyncHandWeaponFields` carries no sprite either).
- Reload nodes live in `AnimSets/player/actions` (a sub-state layer over idle / aim, blended in over the node's
  `m_BlendTime`), so hands and gun cross-fade separately (the gun bone hangs from Bip01). A transition clip cannot
  cover it: the engine (42.21 `AdvancedAnimator.FindTransitionsFromProxy`) only plays one from a node going out to a
  node coming in, and the root idle node stays active under the reload layer.

## Guns of Marz's November 2026 update, followed (2026-11-23; built, not played)

User: "Let's match balance with GoM. Our changes should be consistent with GoM. We follow their changes. Fix everything
in our mods. Adopt all changes from GoM." GoM's ChangeLog.txt (common/) November block; what changed here:
- **STANAG magazines read from GoM** (`scripts/gom_data.py`): GoM dropped the model blocks `556x45Magazine50/75/150_STANAG`
  (the 50 is now drawn as `556x45Magazine60_STANAG`, a 60-round extended STANAG; the 75 as `556x45Magazine60_PMAG`, a
  60-round drum; the 150 as `556x45Magazine100_CMAG`, 100 rounds) and added the jungle-taped pair's second side
  `556x45Magazine60_STANAG_2` (both sides drawn as `556x45Magazine30_STANAG_STACKED_1 / _2`; Gunworks'
  StackedMagazines flips them, GoM's Registries/StackedMagazines.lua). `gom_data.stanags()` reads GoM's "STANAG"
  profile (Registries/Magazines.lua), each item's StaticModel and that model's mesh, texture and Bip01_Prop2, its icon
  and name; gen_scripts.py `stanag_got()` writes `<item>_GoT` / `<item>_Hand` from it (names by item, so saved hand
  items keep working), M249 and post93 SCAR-L / MDRx .223 lines draw them, the HK416 GoM's own model per item
  (`STANAG_MODEL`). The Lua lists are GoM's live profile (`HandMagazines.gomProfile("STANAG")`: M249.lua, Post-93
  Guns.lua, HK416.lua, MDR.lua); a magazine GoM adds later without a `_Hand` item falls back to GoM's own in the hand.
  Fixed bayonets copy GoM's gun lines at build time (re-run gen_scripts.py after a GoM update).
- **MP5 resize dropped** (user decision): GoM rescaled its MP5 family itself to 0.779 of its former meshes (Blender,
  body length / width / height alike: GoM's MP5s are now ~0.561 of real), moved their points and added
  `9x19Magazine60_MP5_2`. `zz_GunsOfTien/models_mp5.txt`, `GunsOfTien_MP5.fbx`, `GunsOfTien_MP5_magazines.fbx`,
  `scripts/build_mp5.py` and `mp5_points.json` are deleted; GoM's own models apply. Kept: the "MP5A3 Submachine Gun"
  name (`mp5_names()`), the old `MP5K_1H / _2H` model blocks (now GoM's MP5K mesh; SavedModels.lua copies the points).
  The `canon` point our models carried is now put on GoM's MP5 / MP5A2 at run time (GoMAttachments.lua POINTS:
  0.2178 / 0.2190, bore z 0.0301 / 0.0325, measured on GoM's new meshes with build_mk9.py's rule); the 9mm parts are
  drawn there through `<part>_MP5` models (`MP5_PART_SCALE` 0.779 of the 0.72-built Mk9, our adapter, GoM's M&P / Shh9)
  and the H&K flash hider's own model at `drawn / scale` (muzzle_devices.py `drawn`). MuzzlePoints.lua moves GoM's
  MP5SD muzzle point to its can's front (5.4 cm inside, GoM gave it the MP5's point). smg9_points.json (render art only)
  holds the same values (build_mk9.py re-run 2026-11-25: points, textures and meshes unchanged; the FBX differs only
  in its export timestamp, so it was not committed).
- **Flat attachment stats**: GoM's AttachmentCustomStats.lua uses `SF.Adjust` now (and clamps Aiming Time >= 5 after
  every reapply with a restore handler, which runs for every gun, ours included). Ours follow, each by its GoM
  equivalent: Uzi / MP7A1 stocks = GoM's MP5 stock (+8 Hit, -10 Aiming Time), Mini / Micro Uzi = MAC-10 (+4 / -3),
  SCAR = G36 (+8 / -2), UMP / Vector = G36C (+8 / -4), HK416 / HK417 = CAR-15 (+8 / -3); the AUG and MP7A1 grips =
  Stub (-10 / +4 crit / +7 hit); the AUG A1's 1.5x scope = Aimpoint (+1 crit, +2 hit, range +1 / +2 tiles); the
  SR-25's scope = LR10X (+15 aim, +10 crit, +15 hit, +5 / +9 tiles). GoM's bipods (M60 / BAR / M24 integrated and the
  rail bipod) carry no stats any more, so ours have none either (M249, RPD, RPK, SR-25, AUG HBAR, MDRx .308); the
  spread modifiers stay where GoM keeps them (rail bipod). Muzzle devices: GoM's LR2 -15 radius / -4 volume, LX and
  Trix42 -10 / -2 (`muzzle_devices.py KINDS`, MuzzleFamilies.lua `SF.Adjust`). Suppressors stay `SF.Multiply` 0.3 as
  GoM's. Tooltips say it in GoM's wording ("Aiming Time reduced by 10", "Hit Chance increased by 8%", "Optimal Range
  starts 1 tile and ends 2 tiles further"); gen_handling_tooltips.py reads `SF.Adjust` the same way.
  **Re-audit 2026-11-24** (user: "let's also do flat rather than percents"): GoM's update also rewrote its cans'
  tooltips from "reduced by 70%" to flat numbers for the calibre's usual gun (stats still x0.3 / x0.9): about 70% of
  its sound radius (to 5) and volume, 10% of its damage (to 0.05), e.g. the PBS-1's "Sound Radius reduced by 140 and
  Volume by 28" / "Min Damage reduced by 0.15 and Max Damage by 0.2" = the AK-47's 200 / 40, 1.5-1.8. Ours now use
  GoM's lines for PBS-1, P45, M&P, Shh9 and the Mk9 (the M&P's), and the same rule on their own gun for Post-93's
  Rotex-II (MP7A1: 80 / 23, 0.1 / 0.15), SP90 (P90: 85 / 24, 0.1 / 0.15), SFN-57 (Five-seveN: 105 / 29, 0.05 /
  0.1) and SOCOM762-RC (SCAR-H: 150 / 43, 0.15 / 0.2). The sawn-off parts went flat the same day (`SawnStock.lua`:
  stock Aiming Time -10, Hit -8, Recoil Delay +9, set to 30 since 3.32.0: Gunworks' RealSingle had left the
  sawn-off guns at 1 + 9, "still shoots very fast", user, 2026-12-10; Mosin barrel damage -0.3 / -0.35, Hit -10, Aiming -25, Recoil +4,
  range -30, sound +75 / +90), and their lines (GoM's sawn-off barrels: Aiming -10, Hit +5%, spread +1.4, range -5
  tiles). attachment_audit.py: 0 ISSUE lines; GoM's update moved the AR-15 and P226 muzzle points onto the bore
  itself, so MuzzlePoints.lua no longer sets them; no GoM gun gained a `canon` point.
  **Muzzle device bonuses** (same day; user: "can we also buff these?", real roles, GoM's three included): each kind
  adds to its GoM sound cut and flash removal (`muzzle_devices.py BONUS` -> generated `MuzzleDeviceKinds.lua`,
  applied in MuzzleFamilies.lua, lines in Tooltips.lua): compensator Aiming Time -3 and automatic fire spread x0.9,
  brake Aiming Time -5 and spread x0.95, flash hider Hit Chance +2% (first -1 / -2, raised the same day: user,
  "correct the values so that the values matter"; sized like GoM's lasers and foregrips). GoM's LR2 / LX / Trix42 keep GoM's own entry
  (copied from `CSA.RegisteredParts`, GoM's shared files load first) with the bonus appended; spread goes through
  Gunworks' `RateOfFire.RegisterSpreadPartModifier` (by part full type, multiplied with a foregrip's, automatic fire
  only). **Recoil Delay is no stat to give or take** (traced 2026-11-24): `HandWeapon.recoilDelay` is an `int`
  (`setRecoilDelay(I)V`), and Gunworks' RateOfFire layer `Set`s it to 1 on every registered gun (all GoM's and ours)
  in RealSingle / RealAuto / RealBurst, and `getRecoilDelay(owner)` = int(value x (1 - Aiming / 40) x (1 - (2 x
  Strength - 10) / 40) x 1.3 with something else in the off hand), so that 1 is already 0 from Aiming 1: nothing to
  cut, and fractions round away. What it drives when it is above 0: the shooter's recoil timer (set at each shot,
  drained 0.625 x multiplier an update; IsoPlayer fires only at 0, aiming delay recovers only once it is under
  value x Aiming / 30) and the per-shot aiming delay (`CombatConfigKey` POST_SHOT_AIMING_DELAY_RECOIL_MODIFIER 0.25
  x it + AIMING_MODIFIER 0.05 x Aiming Time, capped at Aiming Time). A layer registered after Gunworks' does add to
  the 1: the sawn-off stock's flat +9 made it 10 (8 at Aiming 5; the old x1.3 left it 1, i.e. 0); too fast
  (user, 2026-12-10), so since 3.32.0 it `Set`s 30. Layer order (load order + requires, checked 2026-12-10):
  Ammo, RateOfFire, CustomStatsAttachments, ConditionalModel, FoldingStock, FoldingBipod, then ours
  (RealisticPiercing, M249MagazineFeed, SawnStock): any part / stock / bipod Recoil Delay change lands on the 1.
  None exists (no GoM or Gunworks Lua and no part script touches Recoil Delay; checked 2026-12-10), and every gun
  of both mods is registered, so a gun script's RecoilDelay sets no pace (the launchers' too: GoM's M203 style).
  CSA restores only `RegisterRestoreStats` names (GoM's list has no RecoilDelay), so an Adjust of an unlisted stat
  would pile up on every reapply.
- **Sight windows by class**: each gun takes the Min/MaxSightRange of its closest GoM gun, read from GoM's script at
  every run (`gom_data.sight`, `GOM_EQUIVALENT` in gen_scripts.py and gen_post93_guns.py; the table there is the
  record). The SV-99 (.22 LR, range 30) has no GoM equal and takes the carbines' 5-14; the SV-98 GoM's M24 14-28; the
  Mosin's sawn-off barrel 4-13 (a short carbine's).
- **Real single fire**: Gunworks turns Single into RealSingle (one shot per click) only for RateOfFire-registered
  guns; GoM registers all its semi, bolt and launcher guns at 600 rpm. `RealSingleFire.lua` (both mods) does the same
  for ours with Single fire only, whose scripts now say `FireMode` and `FireModePossibilities = Single` as GoM's.
- **Suppressors wear** (GoM: ConditionMax 50-100, 1 in 10-15 per shot, Gunworks AttachmentsDurability, repairs with
  MarzGuns.RepairPack or a second can by welding): the Mk9 as GoM's M&P (100 / 15, `fixing_suppressors.txt`),
  Post-93's MP7 / P90 / Five-seveN cans 100 / 15 and the SOCOM762-RC as the MKI 60 / 15 (`CAN_DURABILITY`,
  fixing_guns.txt); registered in Suppressors.lua / Guns.lua. The Groza-4's integral can is part of the gun.
  A can only reaches the inventory broken (Gunworks detaches it at 0; mounted parts get no Repair) and vanilla's menu
  repairs only unbroken items, so a worn-out can was never repairable (only one taken off by hand while worn).
  `client/GunsOfTien/SuppressorWear.lua` (2026-11-25) adds vanilla's Repair submenu for broken registered parts
  (Java `fixItem` clears the flag) and a condition bar per mounted registered part to the gun tooltip (HandWeapon
  `DoTooltip` / `DoTooltipEmbedded` metatable wrappers). Muzzle devices are not registered: they never wear.
- **Loot**: GoM's suppressor and muzzle device spawners are alternatives of {cans or devices} + {their mount} now.
  The Mk9 joins GoM's 9mm alternative; our devices and Post-93's cans and SureFire devices are one alternative per
  mount (Loot.lua `DEVICE_ALTERNATIVES`, Post-93 `PART_ALTERNATIVES`).
- **Tools**: GoM's AttachAndDetach.lua leaves only CanonMount, rails, Barrel, Stock and Pistol_Underbarrel needing a
  tool; our parts use GoM's part types and `requiredTools`, so they follow by themselves. "Needs Wrench" stays only
  on mount devices.
- **Folding grips are Gunworks' swap pair** (`DynamicAttachment.RegisterPair`, "Swap to ..." in the menu and radial,
  `ISSwapAttachment`), as GoM's rail bipod, Beretta stock and SPAS selector: Foregrip.lua is now that registration;
  ISFoldForegripGoT, ForegripMenu.lua, the radial icons, make_foregrip_radial.py and the IGUI fold strings are gone.
  Gunworks swaps the first paired part it finds, so a gun must not carry two pairs (none of ours does).
- **GoM's grip stances** (exception to "No grip registrations" below, GoM's own nodes): GoM registers its MP5s,
  Thompson and FAMAS as `{ animId = "SMG", variants = { Foregrip = "ForegripSMG" } }`; GripStances.lua (both mods)
  registers every two-handed gun of ours that reloads with GoM's MP5 or FAMAS reload the same way (AUG A1 / A3 /
  Para / HBAR, SVU, UZI_2H, MDRx .223 / .308, PS90, Groza-1 / GL / 4, UMP45 / 9, Vector .45 / CRB); since 2026-12-24
  by where the front end is instead ("Stance audit" below). The nodes need
  Weapon = firearm, so one-handed guns are left alone; the AUG's deployed grip is a GripAnim foregrip (two-handed),
  the MP7A1's is not. GoM's own foregrips give any other two-handed gun GoM's rifle foregrip stance by themselves.
- **Stance audit** (user, 2026-12-24: "our AR-57 ULT carbine doesn't match the hands"; not played). GoM's three sets
  change only the left arm: the hand is pinned to one spot on the gun, so a gun's hold is chosen by where its handguard
  and foregrip are. Middle of the left hand along the barrel, aimed (game units, y of the gun): vanilla rifle 0.226,
  `SMG` 0.180, `Foregrip` (any foregrip part on an unlisted gun) 0.218, `ForegripSMG` 0.172. A foregrip point within
  about 0.02 of the hold's looks right (GoM's own: -0.005 to +0.020). **New gun: put `foregrip` at y 0.21-0.23, or list
  the gun in GripStances.lua and put it at 0.16-0.19.**
  - Off the SMG list: AR57, AR57ULTC, VECTORCRB. On it: SCARL, M8, BANSHEE5, BANSHEE8, 9A91, VSK94 and the launcher
    weapons A91M_GL, A91MPROTO_GL, F2000GL_LG1, GROZAGL_GP25.
  - `foregrip` moved back: AC556 0.277 to 0.225 (its `rail_down` 0.264 to 0.245), MK11 0.2744 to 0.2262, HK417S 0.2738
    to 0.2256, SCARH 0.2569 to 0.2268, AR57ULTC 0.272 to 0.219 with its bottom rail (below).
  - Left: AUGs (folding grip 0.045 behind the hand, bare hand on the barrel), Groza-1 / 4 (bare hand on the barrel),
    UZI_2H (hidden); no GoM hold fits, they would need left-arm clips of our own ("GoM's animations only"). M249, ASH12,
    MDR223, M250 are 0.024-0.038 off but touch the grip.
- Hot Brass's `addCasingToVehicle` gained a 4th argument (`ignoreDespawn`); BeltLinks.lua passes `...` through.
- GoM's own data left alone: its PSG-1 and SVD spawn tables list foregrips their MountOn refuses
  (attachment_audit.py ISSUE lines, 2026-11-23).

## Decisions taken with the user (main mod)

- **Writing in game texts** (user, 2026-10-19, both mods): tooltips, Information lines, sandbox and UI strings never
  join sentences with a semicolon (a full stop and a new sentence instead), and a colon only introduces a list
  ("Takes: ..."; "Does not pierce", not "Expands: never pierces"). A "Subject: Detail" line never ends with a full
  stop ("Compatible Muzzle Device: AR Muzzle Mount"; user, 2026-10-19), while a text that is a sentence always
  does, recipe tooltips included ("Assemble ... with reloading press.", "File the jacket off ... so the lead
  shows."; Ammo Maker writes its own without one); labels (recipe and menu names, part names, sandbox names and
  choices) and Information stat lines never do; GoM's own such lines lose theirs at run time (`dropAllSubjectStops` in client
  `GunsOfTien/Tooltips.lua`, at file load and on the first tick, so Post-93's count too). **Gun lines in GoM's attachment style** (user:
  "the way GoM lists the buffs and debuffs is better"): a heading per state ("Folding stock deployed:", "Folded:",
  "Pump action:", "Sawn-off stock:") and one effect per line ("Aiming Time reduced by 15%"), never one packed
  sentence; gen_handling_tooltips.py `line()` writes the stock / bipod / selector lines that way. **Compact, in
  GoM's own form** (user: "do not overexplain... stay true to GoM's format. we just needed to put the numbers there
  and fix some spellings and grammar"): one fact per line, stat lines without a full stop, GoM's own lines kept but
  spelt right; no explanations ("Does not pierce", not "Expands, so it never pierces"; "Needs racking every shot";
  bayonets "Attachable on compatible guns.", guns "Can attach a bayonet.", no stat lists where the game shows them).
  The break-action barrels' item tooltips (Tooltip.json) are one sentence ("Sawn-off barrels for the TOZ-34."); the
  sawn-off barrels' stats are Information lines in the attachment format, one effect per line (client
  `GunsOfTien/Tooltips.lua` `SAWN_BARRELS`; user, 2026-10-19, replacing the earlier one-sentence stat list). Long Information
  lines are wrapped by ZomboidFixesB42's GoM tooltip fix (`*_GoMTooltips.lua`), not by breaking them up here.

- **Balance on GoM's numbers** (user, 2026-11-25: "let's balance our ammunition according to GoM's balance";
  GoM's 5.56 profiles, Registries/Ammunition.lua): best penetrator of a calibre = GoM AP (x0.85, crit dmg
  x0.95, crit chance x0.9, 5 targets), lesser penetrators a target fewer and a step more damage; hollow / soft
  points = GoM HP (x1.2, x1.15, x1.05, wear x0.85); +P+, hyper velocity, PMM = GoM Overpressured (x1.5, x1.5,
  x1.05, wear x0.5, 2 targets; user kept GoM's pierce); +P half way (x1.25, wear x0.75); rifle subsonics
  (7.62x39 US, 7U1) = GoM Subsonic (x0.4, sound x0.5, wear x2); .44 Special = GoM civilian (x0.7) + sound
  x0.75. Kept: pistol subsonics (heavy pistol bullets lose little; Post-93's sound x0.7 was the user's),
  shotgun loads, DM21; the user confirmed the pistol subsonics and +P's half step the same day. Asked "keep, or
  rebalance to GoM's x0.4?", the user said "rebalance GoM's subsonic then" and meant the other way round: GoM's
  5.56 subsonic onto our balance, ours untouched (I first cut ours to x0.4 and took it back).
  **Basis of our subsonic damage** (asked 2026-11-25; none was ever written down, the numbers were judged per
  round): fitted afterwards against real loads, they follow the square root of the muzzle energy ratio
  (subsonic / standard), mean error 0.08, better than energy (0.22) or momentum (0.16): 9x19 147 gr 0.95 (ours
  0.85), .22 LR 0.85 (0.85), SB193 0.57 (0.7), 4.6x30 0.68 (0.6), 7U1 0.42 (0.55 before GoM's 0.4), 7.62x39 US
  0.53 (0.5 before GoM's 0.4). 5.56 by the same rule (M855 62 gr at 3020 fps against 55-77 gr at 1050 fps):
  0.33-0.39, so GoM's x0.4 already is our balance; its sound x0.5 and wear x2 are our rifle subsonics' too.
  Numbers in the section text below are from before this.
  The released 7.62x39 Steel Core and 9x39 SP-6 went from 3 targets to 5 with it; asked, the user kept 5
  (2026-11-25, "let's do A"). The plain rounds' RealisticPiercing layer is unchanged.
- **Rounds** (12, all real 1993 loads; profiles in `shared/GunsOfTien/Ammunition.lua`, numbers in docs/design.md):
  7.62x39 **US Subsonic** (×0.5 dmg, sound ×0.5; must rack after every shot **unless a PBS-1 is fitted**: low powder
  short-strokes the AK's gas system, the PBS-1's back pressure pushes enough gas into the port — the user wanted this
  behaviour), 7.62x39 **Soft Point**, 7.62x39 **Steel Core** (Norinco, pierces 3), 9mm **147gr Subsonic**, 9mm
  **Hollow Point**, 9mm **+P+**, .45 **Hollow Point**, .45 **+P**, 9x39 **SP-6** (pierces 3), .30-06 and .308 **Soft
  Point** (×1.2 dmg, never pierce), 12 ga **Birdshot** (9 pellets = the engine's cap, ×0.3 dmg per pellet, spread ×2,
  range ×0.5, crits cut). Dropped by the user: PBS-1 wipe wear, extra wear when suppressed, an MP5SD subsonic rule,
  hollow points jamming M1911s, a separate .30-30 soft point. Left alone: GoM's .223 as a weaker "civilian" 5.56.
- **GoM's plain rounds renamed** (translation override only): `SWMG.9x39_Bullet` → 9x39mm SP-5, `SWMG.545x39_Bullet`
  → 5.45x39mm 7N6 (and its boxes). 7N6 also pierces 3 and tumbles (crit chance ×1.1).
- **Realistic piercing** (sandbox `RealisticPiercing`, default on): plain .30-06 / 7.62x51 / .308 pierce 2; plain
  .30-30 is what real .30-30 almost always is, a flat-nosed soft point (keeps the name ".30-30 Round", never pierces).
  Done as a StatsFactory layer keyed by the gun's current round (Gunworks never profiles a gun's own script round).
- **Realistic gun sounds, always on** (the user removed the sandbox option): every GoM gun except the M79 / M203 gets
  SoundRadius / SoundVolume = M16 (175 / 50) × f, f = 2^(ΔdB/10), ΔdB from powder burnt (10·log10(grains/25)),
  barrel (+3 dB per halving vs the calibre's usual barrel), no supersonic crack −5 dB, integral suppressor −17 dB
  (= GoM's ×0.3), and for the MP5SD no crack either (its ported barrel slows standard rounds below the speed of
  sound; added 2026-10-22 so it beats a plain MP5 with the Mk9, user). AS VAL 22 / 6 and MP5SD 25 / 6 (user, 2026-10-24, set over the model's 33 / 9 and 23 / 7: `OVERRIDE` in
  sound_model.py; the SD's so that the 147gr's ×0.7 gives 17 / 4); .45 guns quiet; short carbines louder; bolt / lever / shotgun volume
  180-250 → ~50-60. `scripts/sound_model.py` writes `shared/GunsOfTien/SoundTable.lua`; `Sounds.lua` applies it with
  the script setters at every `OnInitGlobalModData`. **Changed from Lua, not by redefining items**: a mod's `item X`
  block replaces GoM's whole item (user's correction), and Lua stays flexible with GoM updates. Call them "realistic",
  not "corrected". SoundGain (what players hear) is untouched.
- **Ammo Maker** (optional since 2026-10-24, as in GoM; the rounds then come from nowhere, like GoM's own special
  loads, see "Ammo Maker" below): every round craftable. Steel Core → Ammo Maker's `762x39AP`, SP-6 → `9x39AP`; the others
  get new types (copies of the calibre's base type) with Make / Produce placeholder recipes. New parts in Ammo Maker
  style: **soft point bullets** `GunsOfTien.BulletRifleSSP` / `BulletRifleMSP` ("Make Soft Point Bullet": standard
  Ammo Maker rifle bullet + Small File Set kept — the dum-dum method of filing the jacket off the nose) and
  **Birdshot Pellets** `GunsOfTien.Birdshot` (a 100-use pouch like Balls 00, 10 per shell; "Pour Birdshot Pellets" /
  "(Furnace)": same metal / crucible / tongs / charcoal as Ammo Maker's buckshot plus the unused vanilla
  `Base.Strainer` (kept) and 0.5 water — the shot-pan method; the user chose this over a mold). Each part has a box.
  Item display names follow Ammo Maker ("Bullet Rifle S SP", "Box Birdshot Pellets").
- **AWC Mk9 SMG suppressor** (user, 2026-10-22): GoM's 9mm cans (M&P, Shh9 on its Pistol mount) fit its pistols only,
  so 9mm SMGs got one: SMG cans only (user: "no pistol"), one 9x19mm SMG mount device for every gun, and only guns whose
  real barrel takes a can: GoM's MP5 and MP5A2 (three lugs) and Post-93's UMP9 (threaded); not the plain MP5K (flush end
  cap, only the MP5K-N had lugs / threads), the MP5SD (integral) or the TEC-9 (its pre-1994 threaded barrel would
  take one; the user left it out). The can is AWC's Mk9, 12" x 2", kept after the user found it huge (no shorter SMG
  can fitting both mounts is both documented and from before July 1993). Build notes: "AWC Mk9 SMG suppressor" below.
  The separate SMG mount was merged on 2026-11-23: see "Muzzle parts audit" below.
- **Muzzle parts audit** (2026-11-23; user: "MAKE IT CONSISTENT!", "follow the GoM way", "let's merge mounting device
  of 9mm ... rename indeed like how others would do it"). Before, 9mm was the only calibre with two mounts, split by
  gun type (GoM's Pistol mount for M&P / Shh9, our 9x19mm SMG mount for the Mk9) while .45 (GoM's own, pistols and
  SMGs), 4.6x30, 5.7x28 (one mount, a can per gun type), 7.62x51, AR and AK each have one. Now:
  - **One 9mm mount**: GoM's `MarzGuns.Pistol_Muzzle_Mount_Device`, renamed "9x19mm Family Muzzle Mounting Device"
    (gen_scripts.py `NINE_MOUNT_NAME`, ItemName.json; translations merge by key), its MountOn appended with every 9mm
    SMG (Suppressors.lua: the main mod's and GoM's MP5s; Post-93's Guns.lua / AUG.lua / Vector.lua: UMP9, AUG Para,
    Vector 9mm and SDP), drawn on the SMGs with our adapter (`SMG9_Muzzle_Mount_Device_GoT`: the guns' scripts, the
    MP5s' lines in Suppressors.lua). Cans: every 9mm can on every 9mm gun since the same day ("Every gun takes..." below).
  - **Migration**: an item type cannot be renamed in a save (`InventoryItem.loadItem`: an unknown registry ID gives a
    null item, dropped, fitted parts too), so `GunsOfTien.SMG9_Muzzle_Mount_Device` stays defined, looking and
    working as GoM's (same name, GoM's icon and floor model, every 9mm gun in its MountOn, drawn as GoM's mount on the
    pistols, accepted by all three cans, never spawned), and `server/GunsOfTien/RemovedParts.lua` swaps each one for
    GoM's (`GunsOfTien_ReplacedParts` old -> new, set in Suppressors.lua): fitted on any gun its MountOn names
    (detach + attach + `ReapplyAllModifiers`) or loose (container `DoRemoveItem` + `AddItem`, floor
    `removeWorldObject` + `AddWorldInventoryItem`), at chunk load (nothing sent), players 10 s after joining
    (`syncHandWeaponFields`, `sendRemoveItemFromContainer` + `sendAddItemToContainer`) and vehicles once loaded.
    `tests/removed_parts_test.py` covers it. `Obsolete = true` was not used: `IsoGridSquare` drops world items of an
    obsolete type on load (traced 42.22.2), which would lose the mounts lying on floors.
  - **Groza-2** takes GoM's AK mount and PBS-1 as the Groza-1 (user: "Can't Groza-2 take this too?"): canon on the
    held model at the Groza-1's distance behind the muzzle (`GROZA_AK_CANON_BACK`), turned like its other parts.
  - **Found guns come with no mount device** (GoM's way: its spawn tables never give one); removed from every table.
  - **Tooltips** of every can and mount in GoM's wording: "Requires <family> Muzzle Mount", effects, "Can be mounted
    on ...", the wrench line; mounts "Enables <family> Muzzle Attachments". The main mod's Tooltips.lua sets the 9mm
    ones and PBS-1 (with the RPKs), Post-93's Tooltips.lua (which requires the main one first) its own cans, PBS-1
    (Grozas, SKS and AUG HBAR added); the main one also P45 ("pistols, SMGs and carbines"). GunLines' `joinNames`
    lists a name once (two items share it). GoM's AR mount lists a nonexistent `MarzGuns.M4` (harmless, may be Marz's).
- **Every gun takes its calibre family's muzzle parts** (2026-11-23, after the audit; user: "I want every gun to have a
  muzzle device so that they can attach stuff here so long as our current muzzle device family supports it in that
  calibre. The suppressors on the other hand need real life checking"). `shared/GunsOfTien/MuzzleFamilies.lua` (feeds
  GoMAttachments.lua's POINTS / LINES / MOUNT_ADD, so GoM's guns get `canon` and their model lines at run time; our
  guns' points and lines are in gen_scripts.py `CANON` / `canon_lines` and gen_post93_guns.py). The mount, and in the
  AR family the LR2 / LX / Trix42, go on every gun of the family; a can only where the real gun takes one: factory
  threads, a known adapter, or routine gunsmith threading of a rifle or carbine (sources in the file's header,
  researched 2026-11-23). New: AUG A1, Model 70, XM177 (moderator screwed on 1/2-28) all AR parts; M249 the AR mount
  and devices but no rifle can (real M249 cans are machine-gun cans); FNC and Mini-14 the devices GoM left off; SKS
  the AK mount and PBS-1 (its kits cut the AK's 14x1 LH thread); Thompson and Camp Carbine the .45 mount and P45; TEC-9 the 9x19mm mount (drawn
  as our adapter at the shroud's front), every 9mm can (the Mk9 on the MAC's 3/4x10 thread); SR-25, FAL, G3, M14,
  M24, PSG-1 and Remington 700 the 7.62x51mm mount and Post-93's SOCOM762-RC (the can's lines and MountOn are no-ops
  without Post-93). **The 7.62x51mm mount moved to the main mod** (2026-12-06, player reports: without Post-93, the
  only mod that had it, the M14 / G3 / SR-25... showed muzzle slots but nothing could go on): still
  `GunsOfTienPost93.SCARH_Muzzle_Mount_Device` (saves keep it), written by gen_scripts.py `nato762_mount()`
  (items / models_762x51_mount.txt under `module GunsOfTienPost93`, as the 5.7x28mm items), which also copies
  Post-93's `GunsOfTienPost93_SCAR_parts.fbx`, the texture and the icon to the same paths in the main mod (rerun it
  after build_scar.py / make_scar_art.py); its tooltip lines are the main Tooltips.lua's. Same day: MuzzleFamilies.lua
  ends with `GoMAttachments.apply()` again, since its file-load apply ran before the muzzle entries were in its tables. **No mount where nothing of the family fits** (a mount that enables nothing): RPD and M60 (belt fed, no
  machine-gun can in either family; since 2026-12-01 they have their own LMG line, see "Invented parts"), AUG HBAR
  (Steyr's 7.62x39mm AUG, an AUG and never an AK part, user 2026-12-01: "AUG HBAR is part of the AUG family which is
  not russian"; it takes the AUGs' AR mount since then), MP5SD (integral); no revolver takes a can (cylinder gap; user 2026-12-01), the Colt SAA has GoM's .45 mount for
  TB / TC / TF-45 since then; the MP5K (flush barrel, only the K-N had lugs) takes the MP5s' parts
  since 2026-12-01 (user: "mp5k should get from the mp5 family": mount, three-lug hider, 9mm cans, -9 parts; `canon`
  on its front face from GoMAttachments.lua, GoM's own sits 48 mm ahead). **9mm cans unified** (user: "opening the pistol suppressors to SMGs can introduce a bad balance", then "change the
  9mm suppressor to also take into pistols and SMGs... make the Mk9 the same as the others", then "make it the
  same"): every GoM can has the same stats (sound and volume x0.3, damage x0.9, no flash; only the
  shot sound and weight differ); the Mk9 lost its Aiming Time x1.1 and has them too; the MP5SD (25 / 6) stays
  quieter than the MP5 with any can (28 / 8). All three fit every 9mm gun with
  the mount (the Mk9 on tilting-barrel pistols too, by the user's choice), named "(9mm Weapons)"; GoM's two are
  drawn on our Uzi-proportion guns through `M&P_Suppressor_GoT` / `Shh9_Suppressor_GoT` (gen_scripts.py). `canon` = where the real device screws on:
  the rear of the gun's own flash hider (G3, M14 ahead of its front sight, XM177 moderator, M249), else
  the bore's front, on the bore axis, from muzzle_audit.py's bore front and the barrel's vertex rings. The FAL's 9 cm
  hider is the exception: from its rear a 4 cm SureFire device left 5 cm of it sticking out ahead, so its `canon` is
  the SF3P's length behind the bore's front (the devices cover the hider's front). Tooltips: SOCOM762-RC "7.62x51mm
  rifles", 9mm cans "9x19mm pistols and SMGs". attachment_audit.py: 0 ISSUE lines.
- **Real muzzle devices** (2026-11-23; user: "Option A" = real devices built from scratch, over GoM's three AR devices
  rescaled per calibre; "Real fit only"; built-in devices "Cosmetic, GoM's way"). Ten, one table for every tool in
  `scripts/muzzle_devices.py` (names, kinds, mounts, fit lists, the "Can be mounted on" text, each one's scale):
  AKM slant compensator (7.62x39 AKs, 14x1 LH: AK-47, RPK, SKS, Groza-1), AK-74 muzzle brake and AKS-74U muzzle
  booster (5.45 AKs, 24x1.5 RH: AK-74, AKS-74U, RPK-74, Groza-2), H&K three-lug flash hider (MP5A3, MP5A2), Clark
  race compensator in 9mm (92FS, Hi-Power, P226) and .45 (M1911), Cutts compensator (Thompson), and in Post-93
  SureFire's SF3P flash hider (every 7.62x51 gun with the mount), SFMB brake and WarComp (the same but the FAL and
  M14, whose SureFire versions are the SF3P's only). Research by a subagent from manufacturer, retailer and
  collector pages (threads, years: the AKM slant 1959, AK-74 brake 1974, booster ~1979, Cutts 1927, Clark 1980s,
  SureFire 2011-2016); the RPK-74's own flash hider, the 93R's comp (integral), Glock / VP70 / TEC-9 / Uzi devices
  and anything for 5.7x28 / 4.6x30 were left out (undocumented, post-1993, or built into the guns). Stats GoM's by
  kind (hider / brake sound x0.95, compensator x0.90, all remove the flash; weights LX 0.9 / LR2 1.0 / Trix42 1.2);
  each needs its family's mount. A device built into a gun's mesh (AK-74 brake, AKS-74U booster, AR birdcage) stays
  cosmetic: GoM gives those guns the bare barrel's stats and lets a fitted device act in full (its LX on the AR-15).
  Files: `scripts/build_muzzle_devices.py` (Blender, ~80 s: lathes plus Boolean cuts in real mm, origin at the rear
  face on the bore axis, then x `scale`: AKs 0.00064, MP5s and SureFire 0.000603, 9mm pistols 0.00072, M1911 0.0007,
  Thompson 0.00066; `GunsOfTien_muzzle_devices.fbx` / `GunsOfTienPost93_muzzle_devices.fbx`, 128 px textures),
  `scripts/make_muzzle_device_art.py` (icons on the MP7 mount camera), gen_scripts.py `muzzle_devices()` (main items,
  models, names and the generated `lua/shared/GunsOfTien/MuzzleDevicesTable.lua`), gen_post93_guns.py
  `muzzle_devices()` (SureFire items), `MD.model_lines` in every generator for our guns' lines, MuzzleFamilies.lua
  (stats, mount rule, GoM's guns' lines from the table), Tooltips.lua (lines from the table, and GoM's LR2 / LX /
  Trix42 given the same "Requires AR Muzzle Mount" / "Can be mounted on 5.56mm rifles and the M249" lines), Loot.lua
  of both mods (GoM's World_Muzzle_Device_Spawner). References: `references/muzzle/<device>/` (SOURCES.txt, sheet);
  the booster from one Commons photo (Wikimedia rate-limited the rest) and GoM's AKS-74U mesh, the Clark comps from
  Clark's own photo, dimensions not published for the Soviet, H&K and Cutts parts, so measured on photos against one
  assumed size (AK-74 brake OD 26.5 mm, HK collar 30 mm, Cutts body 24 mm). attachment_audit.py classifies every
  Canon / CanonMount part as muzzle now (it missed "Flash_Hider"). Not seen in game yet.
  2026-12-01, filling calibre gaps with real devices (user: "Let's start with real existing ones that don't exist
  yet"; the rest, and the ones to invent, in TODO.md): Post-93 KRISS Vector flash hider, one item for all four
  Vectors on the .45 or 9mm mount (user: "merge ... compatible with the 2 vectors"; KRISS makes one design per
  calibre; Gen 3 photo, OD assumed 22.2 mm). KRISS's "muzzle brake" listing (KVA-FH) is its older closed-front flash
  hider, not a brake. **Merged across calibres** the same day (user: "merge some devices across calibres"; a device's
  `mounts` list is any-of in Gunworks' RequiredAttachment): the AK-74 brake also fits every 7.62x39 AK (AK-74 pattern
  brakes are sold for 7.62x39 / 14x1 LH, Century's "Modern 74"); the SF3P also fits the MP7s on the MP7 mount
  (SureFire makes one for the MP7; drawn there as `SF3P_Flash_Hider_MP7`, the same mesh at 0.75, through
  `drawn_as`; H&K's own grooved muzzle is part of our gun model, cosmetic); the two Clarks became
  `Clark_Compensator` (9mm or .45 mount, the .45's bore, scale 0.00071). The old Clarks (shipped in 3.20.0) stay
  defined with `replaced_by`, looking and working as the new one the way the old 9mm SMG mount was kept (same name,
  icon and floor model through `looks_as`, same mounts, guns and per-gun models; not `Obsolete`): out of loot,
  swapped on guns and loose by RemovedParts.lua (tests/removed_parts_test.py "merged") under the sandbox option
  MigrateSavedParts2 (MuzzleFamilies.lua fills `GunsOfTien_ReplacedParts`).
  Each gun draws its own calibre's real part (user: "keep it merged ... like the optional picatinny rails being
  different sizes per gun"): `drawn_as` (gun -> model) and `MODELS` in muzzle_devices.py: the Vector hider at 0.856
  on the 9mm Vectors, the old 9mm Clark's model on the 9mm pistols, an own `AK74_Muzzle_Brake_762` mesh (7.62 bore,
  build_muzzle_devices.py MESHES) on the 7.62x39 AKs; GoM's guns get it through the table's `models`
  (MuzzleFamilies.lua). The SF3P is full size on the MP7s (at 0.75 it sat inside the MP7's mount sleeve).
- **Muzzle parts must show: `scripts/muzzle_fit_audit.py`** (2026-12-01, from a check render; user: "Correctness is
  important"). A mount device and the part fitted on it both hang at `canon` along +Y, so a part shows only where it
  is wider than the mount (or the gun's own muzzle end) or reaches past it. Real-size devices on sleeve-size mounts
  did not: the AKM slant compensator (3.20.0) and the new Vector hider were wholly inside GoM's mount, SureFire's
  three 79% inside our 7.62x51mm sleeve, the Vector hider 70% inside the 9mm adapter, and GoM's mount stuck out of
  the front of the Clark and Cutts. Findings:
  - **GoM's `Muzzle_Mount_Device` is drawn at half its raw mesh size**: its FBX node has scaling 0.5 (the only
    weapon node of GoM's or ours with a transform of its own; Blender imports it at 0.005 against 0.01), and the
    engine draws a mesh through its node's transform (42.22 `ProcessedAiScene.initMeshTransform`: node x parents).
    So r 0.0079 x 0.0412 game units, not the 0.0157 x 0.0824 these notes gave; GoM's LX (r 0.0117 x 0.068) covers
    it. `scale_audit.py mesh_of` (used by muzzle_audit.py and the fit audit) and `render_ad_guns.py load` apply node
    transforms since; the older UMP45 / P45 review renders drew the mount twice too big.
  - **A `ModelWeaponPart` line for a part type the gun already lists replaces that line's model** (42.22
    `Item.DoParam`: finds the entry by part type, overwrites model and points, then adds the same object to the
    list again, so the part is drawn twice with the same model: harmless). This is how a mount's model is changed
    on GoM's guns.
  - **Slim mount**: `GunsOfTien.Muzzle_Mount_Device_Slim` = GoM's mount mesh at `scale = 0.55` (r 0.0043 x 0.0227,
    thinner and shorter than every device). On every gun that takes one of our devices, the mounts those devices
    need (`SLIM_MOUNTS`: AK, .45, both 9mm, 7.62x51mm; not the MP7's sleeve, which covers the gun's own flash
    hider and is covered by the SF3P) are drawn with it: `MD.model_lines` writes the line after our guns' own
    mount lines, MuzzleFamilies.lua (`KINDS.slimMount` / `slimMounts`) gives it to GoM's guns. Guns that take only
    cans keep GoM's mount or our adapters; floor models and icons are unchanged.
  - **AK canon on the Grozas and A-91M** was 0.0282 behind the muzzle, taken from GoM's AK-47 muzzle *point*, which
    sits 0.02 ahead of its barrel; GoM's AK-47 barrel ends 0.0096 past its canon (14.9 mm, the thread). Now 0.0090
    (`GROZA_AK_CANON_BACK`, build_a91m.py `AK_CANON_BACK`, a91m_points.json edited by hand, FBX not rebuilt): the
    PBS-1 and the AK devices sit 0.019 further forward, at the barrel's end.
  - The audit: `py scripts/attachment_audit.py --muzzle-lines <lines.json>` (per gun, the model each muzzle part is
    drawn with after every mod's Lua, and the points our Lua adds), then `blender -b --factory-startup -P
    scripts/muzzle_fit_audit.py -- <lines.json> [<out.json>] [--render <dir> GUN:PART ...]`: HIDDEN / TIP / POKES per
    gun, part and mount, exit 1 on any; `--render` draws the muzzle end in flat colours (gun grey, mount red, part
    green). 344 cases, 0 reported; left on purpose (`ACCEPTED`): GoM's AK-74 models its own brake, which covers a
    fitted AK-74 brake or booster (built-in devices stay cosmetic), and parts 60% clear of a collar or the barrel's
    threaded end pass. Run it for every new muzzle part or mount.
  Main Loot.lua pairs a device with each of its mounts but a merged-away mount; Post-93 Loot.lua PART_ALTERNATIVES.
- **Real parts for the calibres that had none** (2026-12-01; user: "Let's start with the real devices to build";
  built, audited, played; sheet `docs/muzzle_real_parts_review.jpg`: photo, model, icon). Ten parts and six
  family mounts, all in `scripts/muzzle_devices.py`:
  - **Mounts** (`MOUNTS`, main mod items so either mod's parts can name them; GoM's mount as icon and floor model):
    `762x54R_` (Mosin, SV-98), `3006_` (M1903, M1 Garand), `12G_` (Remington 870, Mossberg 590, Benelli M4),
    `9x18_` (Kedr), `50AE_` (Desert Eagle), `22LR_Muzzle_Mount_Device` (HK416 .22). Only guns a real part of the
    family fits. Drawn as `Muzzle_Mount_Device_Short` (GoM's mount mesh at 0.45: r 0.0036 x 0.0185, shorter than
    the Desert Eagle brake). The 9x18mm, .50 AE and .22 LR mounts fit only Post-93's parts today, so only Post-93's
    Loot.lua spawns them.
  - **`canon`** on GoM's Mosin, M1903, M1 Garand, 870, 590, M4 and Desert Eagle: the bore's front (muzzle_audit.py),
    `CANON`, written into MuzzleDeviceKinds.lua and added by MuzzleFamilies.lua. Our guns: SV-98 at the front sight
    band's front (30 mm behind the muzzle: the thread protector sleeve's rear), Kedr at the muzzle, HK416 .22 at
    the shroud's front (its points file's own `canon` is the rail's end, unused), our three sawn Mosin models at
    their bore fronts (gen_scripts.py `mosin_scripts`).
  - **Suppressors are table entries now** (`kind='can'`, `cls`, `weight`, `cut`): GoM's can stats on every one
    (sound and volume x0.3, damage x0.9, no flash), wear and shot sound by class (`CAN_CLASS`: `ak` 75 / 10 as its
    PBS-1, `rifle` 60 / 15 as its MKI, `pistol` 100 / 15 as its M&P, `wipe` 40 / 8 for the Bramit's rubber wipes),
    repairs in each mod's `fixing_muzzle_devices.txt`, tooltip numbers (`cut`) GoM's way from the can's own gun.
    MuzzleFamilies.lua registers stats and durability; Tooltips.lua writes the lines; the main Loot.lua puts table
    cans in GoM's suppressor spawner. The older cans (Mk9, MP7, P90, SCAR-H, 9A-91) stay where they were.
  - **Parts** (sources and measures in each builder's docstring, build_muzzle_devices.py; photos in
    `references/muzzle/<part>/`): PBS-4 (5.45 AKs on the AK mount; 243 x 47.6 mm off modernfirearms' AKS-74UB),
    Bramit (Mosin; 5.0 lengths to a diameter on a museum rifle, 32 mm), Maxim Model 15 (M1903; tube 176 x 24 mm
    and the coupling round the front sight off a Rock Island rifle), M2 flash hider (Garand; cone 94 x 58 mm with
    the arm to the bayonet lug), Lyman Cutts (870, 590; 30 x 150 mm, four rows of slanted slots); Post-93: TGP-V
    (SV-98; 250 x 40 mm), Salvo 12 (870, 590, M4, and since 2026-12-10 the Saiga-12K: SilencerCo's Echo M22x.75
    adapter AC865 is made for the Saiga / Vepr thread; SilencerCo's 310 x 56 x 75 mm, bore near the top, twelve
    sections), Kedr-B (Kedr; the expansion chamber and the detachable can as one model reaching 61 mm back over
    the barrel), Sparrow 22 (HK416 .22; SilencerCo's 129 x 27 mm), Desert Eagle brake (GoM's barrel section carried
    on 32 mm, `DEAGLE_SECTION`, three ports a flank). Scales per gun: model length over real length (Mosin 0.612,
    M1903 0.634, Garand 0.607, Desert Eagle 0.636; shotguns 0.64, the Salvo 0.62 for the M4's 0.577).
  - **Left out**: an SV-98 brake (its muzzle sleeve is the thread protector, part of our model), a can for the
    SV-99 (its factory can is part of the model). The PBS-4 hangs on GoM's AK-74 / AKS-74U `canon`, behind their
    modelled brake / booster, which shows as a collar at its rear.
  - **Tools**: `ref_hunt.py ria` (Rock Island's CDN) gave the US parts; Commons had only the Bramit; the Russian
    ones came from modernfirearms and gunrf image URLs found through the web-fetch agent. `muzzle_fit_audit.py
    --wide` frames a long can. Fit audit 360 cases, 0 reported; attachment audit 0 issues; check_refs 0 errors.
  - **Found on the way**: GoM moved its Mosin back in the hands after our Obrez was made (3.5.0, 2026-10-29): its
    MOSIN.fbx is dated 2026-10-30, the same mesh (length 0.7544 both) 0.0344 further back (y -0.1815 .. 0.5729; our
    sawn copies keep the old place: stock end -0.1471, full barrel to 0.6073), and its `scope` point went from
    (0.1611, 0.0521) to (0.0762, 0.0395). So a Mosin jumps 0.0344 forward when its stock or barrel is sawn, and the
    sawn models keep the old scope point. Not resized (first noted here as "shortened": wrong). **Fixed the same
    day**: `scripts/move_nodes.py -- <fbx> <dy> <ref node> <ref front y> NODE...` moved the three MOSIN_BODY_*
    nodes of GunsOfTien_SawnStocks.fbx by -0.0344 (the other twelve nodes compared equal before and after: counts,
    UVs, bounds), and gen_scripts.py MOSIN_* now holds GoM's current muzzle, scope, rail_up and bayonet points.
    The file's meshes are in game units (node scale 0.01, as every FBX of ours).
  - **After every GoM update: `blender -b --factory-startup -P scripts/gom_drift.py`** (user, 2026-12-01: "Can we
    not add a script to adjust it instead?"). It compares every GoM weapon model (213: bounds, vertex count, GoM's
    own points) with `scripts/gom_snapshot.json` and our mesh copies (`COPIES`) with the guns they were cut from;
    a model that only moved is reported with its shift (what our points on it need), a reshaped one needs
    measuring again, our files naming it are listed; `-- --update` rewrites the snapshot once followed. Not a
    run-time adjustment: Lua cannot read a mesh, and GoM's own points are no guide (in November 2026 it moved four
    `muzzle` points to the bore without touching the meshes, and the Mosin's mesh with its points). Checked the
    same day against muzzle_audit.py: all 16 `muzzle` points of MuzzlePoints.lua and all 21 `canon` points we add
    to GoM's guns sit where they were measured (to 0.0001); only the sawn Mosin copies are behind.
- **Invented parts: every calibre has all four kinds** (2026-12-01; user: "At least each calibre gets a suppressor,
  muzzle break, compensator and a flash hider", then "We can merge stuff"; built, audited, played; the user approved
  the shapes and the names from docs/muzzle_invented_review.jpg before the icons were made). `muzzle_devices.py FAMILIES` (one row per calibre family:
  mounts, guns, bore, scale, sizes) and `CLASSES` (bore classes) expand into DEVICES: **19 items, one per kind and
  class**, all in the main mod: `TS / TB / TC / TF` + `6` (.22, 4.6, 5.45, 5.7), `9` (9x19, 9x18, 9x39, .38 / .357),
  `30` (7.62x39, 7.62x25, 7.62x54R, .30-06, .30-30, 7.62x51), `45` (.45 ACP, .44, .45-70, .50 AE), and
  `TB / TC / TF12` (no 12 gauge can: the Salvo 12 covers it); "TB-9 Muzzle Brake (9mm, .38 and .357 Weapons)".
  Each fits every gun of its families on that family's mount (any-of) and is drawn there at the family's size:
  the item's own mesh is its first family's, the others are `<node>_<family tag>` meshes through `drawn_as`
  (`INVENTED_MODELS`, `MESH_SPECS`; 66 extra meshes, turned twins included). Per calibre it was 52 items first.
  Five more mounts (7.62x25mm, .30-30, .45-70, .38 / .357 as one family, .44); the .22 LR mount also on the PPK,
  the 9x18mm one on the Skorpion and Bizon. The invented suppressors fit every gun of their class with a mount,
  so most guns have all four kinds; real cans keep the user's older rule (only where the real gun takes one).
  - **Shapes** (build_muzzle_devices.py `inv_brake / inv_comp / inv_hider / inv_can`, picked by `shape`): brake =
    two windows a side, compensator = three ports on top, hider = six slots, can = plain tube. Diameter bore +
    13 mm, at least 21 (wider than the MP7's mount sleeve), 27 on 5.7x28mm (the P90's sleeve); the PDW lengths are
    longer than those sleeves. Our 9x39mm adapter joined `SLIM_MOUNTS`.
  - **Pistol-held guns are modelled upside down, and so is any part at their `canon`** (found here): a part with a
    top showed bottom up on them. `TURNED` (36 guns, SwingAnim = Handgun less the Groza-2, whose `canon` point is
    turned itself; `py scripts/muzzle_devices.py` checks the list against the scripts). A compensator mesh gets a
    `_Turned` twin, drawn on those guns through `drawn_as`; a part that fits only such guns is built turned
    (`turned=True`). muzzle_fit_audit.py reports UPSIDE DOWN for a top-ported part facing a gun's underside.
    **Fixed with it**: the Clark compensator's ports faced down on every pistol since 3.20.0; the Desert Eagle
    brake's ports were on the underside and the Kedr-B can's lug on top (both of the same day).
  - **Every gun's muzzle lines come from the table now**: both generators pass each `items_*.txt` through
    `MD.patch_items` (adds the `model_lines` a gun's block lacks: devices, cans, slim and short mounts) and each
    `models_*.txt` through `MD.patch_models` (`canon` at `muzzle` for `CANON_AT_MUZZLE`: PPK, Skorpion, PPSh-41,
    TT-33, Bizon, Bizon-2-07). Listing a gun in the table is enough; the explicit `MD.model_lines` calls stay
    harmless. So every 9mm and .45 gun draws the slim mount now (the Uzi's and TEC-9's adapters, GoM's mount on the
    Glock 17 until then).
  - `canon` on GoM's Model 1894, 1895, both 1873s, Python, Rhino, Detective .38, MP-412, Model 629: bore front and
    barrel centre (GoM's `muzzle` z on the lever guns; the Detective's GoM point is the Python's, 6 mm off).
  - Loot: main Loot.lua from the table (one alternative per mount and kind group; a mount of the other mod only
    while its item exists). Post-93 has no invented items of its own.
  - Gaps left on purpose, per gun: TODO.md. The spawner is thinner per part with this many families.
  - **Left-out guns** (user's answers, 2026-12-01): built-in suppressors and double barrels stay without parts;
    **LMGs have their own line** (user: "LMGs get their own more durable suppressors ... also their own muzzle
    devices, but the mount should be the same"): class `LMG`, families `LA` (M249, AUG HBAR: AR mount), `LK` (RPD:
    AK), `LR` (RPK, RPK-74: AK), `LM` (M60: 7.62x51mm), `LB` (BAR: .30-06); D 30 mm, lengths 70-80, can 50 x 250;
    can wear class `lmg` 150 / 1 in 30 (GoM's MKI 60 / 15). The AR mount joined `SLIM_MOUNTS` (only the M249 and
    HBAR draw it slim: no other gun takes our parts on it). `canon`: M60 at its own hider's rear (43 mm, it screws
    off), HBAR at its brake's rear (`CANON_AT_MUZZLE` takes a distance back now), the A-91M Prototype at its own
    device's rear (as built; family `54P` at 34 mm so the parts cover it), the rest at the bore's front. SVD / SVU /
    A-91M Prototype on the 7.62x54mmR mount, AA-12 / SPAS-12 / Trench Gun / Model 1887 on the 12 gauge one.
  - **The AUG HBAR is an AUG** (user: "AUG HBAR is part of the AUG family which is not russian"): never AK parts or
    the AK mount; it takes the AUGs' AR mount.
  - **Shotgun chokes** (user, 2026-12-01: "shotgun chokes, one that make pellets tighter and spreadier"; "chokes
    and compensator etc on canon. U only get to choose one"; built, played): `muzzle_devices.py CHOKES`, kind
    `choke`, PartType Canon on the 12 gauge mount, every 12G gun: Full (spread -0.4, range +2) and Improved Cylinder
    (-0.2, +1) as vanilla's tubes, Spreader (+0.4, -2). Script `ProjectileSpreadModifier` / `MaxRangeModifier` do the
    work: `HandWeapon.attachWeaponPart` adds both, Gunworks' `GetBaseStatsWithAttachments` attaches parts on its base
    copy so a restore keeps them, and GoM's shotguns have RateOfFire spread off (a gun with `enableSpread` would have
    its spread overwritten per shot). No sound or flash change (MuzzleFamilies.lua skips them). Mesh `inv_choke`:
    knurled band, Briley notches (full 1, IC 4), spreader flared; 25 x 34 mm.
  - **GoMAttachments.lua's model lines are kept per line, not per gun** (found the same day): its `apply()` also runs
    at file load, before MuzzleFamilies.lua adds lines, and the AA-12 (rail lines there) was marked done then and
    never got its muzzle lines (attachment_audit: "fittable but no ModelWeaponPart line").
- **M249 Light Machine Gun** (user, 2026-10-22; building): the main mod's first gun (adopted 1982, so it is 1993
  material). The PIP gun ("M249E2", the user's word for it), its own 200-round box plus every GoM STANAG in one
  profile (STANAG jam x2), two Auto rates 750 / 1000 (the original gas regulator, the user's choice over the PIP's one
  rate), custom belt reload clips, no links, loot where GoM's M60 spawns, named "M249 Light Machine Gun". Design:
  docs/design.md 4d; build notes: "M249 Light Machine Gun" below.
- **Uzi, Mini Uzi, Micro Uzi** (user, 2026-10-23; building): IMI's 9mm family, main mod (1954 / 1980 / 1986). The Uzi
  held as a rifle, the Mini and Micro **like a pistol and holstered** (GoM's MP5K / MAC-10 way, the user's choice
  over a rifle-held Mini), the Micro also in an ankle holster (user, 2026-10-23: AttachmentType HolsterSmall as GoM's
  Detective .38; every vanilla slot that takes Holster takes HolsterSmall too); a Micro Uzi, not the Uzi Pistol of the user's sixth photo (that photo serves its
  receiver); 20 / 25 / 32 plus 40 / 50 magazines shared by all three; the AWC Mk9 on its SMG mount device on all three.
  Design: docs/design.md 4f; build notes: "Uzi family" below.
- **Steyr AUG A1** (user, 2026-10-27; built): main mod (1977; the AUG/SA was imported to the US until 1989). Steyr
  green, held as a rifle like GoM's FAMAS, its own 30 / 42 magazines (no STANAG), the integral 1.5x scope as a hidden
  required part, the folding front grip as Post-93's MP7A1's (the fold code moved to the main mod for both), no
  rails or bayonet (user's choice; GoM's AR muzzle parts since 2026-11-23, "Every gun takes..."), GoM's FAMAS reload on vanilla's rifle hold (its own bullpup set until
  2026-10-29, section "Bullpup set"), loot in GoM's import rifle spawner.
  Design: docs/design.md 4g; build notes: "Steyr AUG A1" below.
- **RPK, RPK-74 and RPD** (user, 2026-11-02; the RPKs built the same day, "Yes do it" for both; the RPD planned):
  main mod. RPK-74: 5.45x39, GoM's AK-74 with its magazines. RPK and RPD: 7.62x39 (GoM's calibre, Hot Brass
  casing, our US / Soft Point / Steel Core loads). RPK: GoM's AK-47 styling, its 30 box and GoM's
  `762x39Magazine75` (a long curved **box**, not the RPK's drum: rendered 2026-11-02; GoM mounts it on the AK-47
  only) plus the RPK's real 40 box and 75-round drum (both built, both fit GoM's AK-47 too), "ak_rifle" reload; add
  it to the PBS-1's MountOn (the RPK has the AK's threaded muzzle), so the subsonic rule works as on the AKs.
  RPD (long-stroke piston, flap locking, open bolt, belt moved by the carrier, three-position gas regulator; built
  2026-11-02 as the first model, user: "Older RPD pls."): GoM's "m60_lmg" reload as the M249, its 100-round belt
  drum facing forward, no link rule (its belt does not disintegrate); section "RPD". **US Subsonic racks after every shot in the RPD** (user: "let just RPD rack every shot"): the
  rule in `Ammunition.lua` already does it, since the PBS-1 never mounts on it; no regulator modelling. RPK-74 or
  not still open. Dropped by the user the same day: PPSh-41 and PP-19 Bizon (both would have needed a new calibre); both back
  on 2026-11-23 with the 7.62x25 round and a Bizon per calibre; the PPSh-41 was built, the Bizon shelved again on
  2026-11-26 and back on 2026-11-27 as a family of four, three Bizons and the Vityaz (as built: "PP-19 Bizon family" below).
- **Steyr TMP** (user, 2026-11-11; built, not played): main mod, held like a pistol and holstered, its own 15 and
  30-round magazines only, the Mk9 on the SMG mount device; section "Steyr TMP". **SR-25** (main mod) and the **OTs-14 Groza
  family** (Post-93) are built (docs/design.md 4l, docs/post93_design.md; scripts and Lua below). SR-25: `scripts/build_sr25.py`
  builds it on GoM's AR15 (piecewise along the bore onto the photo's landmarks, the barrel group swapped for the
  photo's ring, tube, gas block and slim barrel), the integrated Leupold scope in the body, a Harris bipod as two
  nodes, KAC's 20 from GoM's STANAG 20 (66 mm deep: 76 was "too large"); `render_sr25.py`, `make_sr25_preview.py`.
  Groza: `scripts/post93/build_groza.py` (three bodies: GROZA4 short, GROZA long, GROZAGL with the GP-25, on one 512
  texture; the drawing traced in `scripts/groza_reference_outline.json`), `render_groza.py`, `make_groza_preview.py`.
  GoM's magazine meshes have different origins, so the Groza has a magazine point per calibre (`magazine` = AS VAL,
  `magazine_762x39`, `magazine_545x39`), each seated as on GoM's own rifle: measured on GoM's AK-47 / AK-74 / AS VAL
  by cutting the magazine with the receiver's bottom plane (insertion 22.7 / 27.7 / 31.9 mm), the back edge against
  the magazine release, where an AK magazine locks (user, 2026-11-11: one shared point "doesn't fit", then "make the
  mag release closer to the mag"; the back edges from the cut, halfway down the release, and for the AK-47 30 and
  AS VAL 20 from the renders: a lug at their very top reaches further back than the edge seen below).
  Four Grozas (user, 2026-11-11): Groza-1 (7.62x39, long barrel, forend and front grip), Groza-1 with the GP-25,
  Groza-2 (5.45x39) the compact OTs-14-4A of the user's photo (references/groza/user_compact_4a.png: no forend, the
  barrel's collar and threaded tip out of the front housing), Groza-4 (9x39, short barrel in the forend, front grip,
  its suppressor). Trigger, guard and magazine release from the 4360 px Commons photo at full size (6.8 px a mm at
  the guard): see build_groza.py's comments; the drawing's guard was 11 mm too shallow. The paint follows GoM's
  AKS74U.png / ASVAL.png (user: "make the texture similar-ish"): darker steel with worn edges, deep crevices, baked
  top light, rivets, seams and the front housing's panel painted, the gas tube's cover as GoM's AKS wood.
  **GoM's optics only grip GoM's own rail** at GoM's spacing (M4A1 / M16A3: `scope` = `rail_up` + (0, -0.0066,
  +0.0039); its `Picatinny_Rail_Up` mesh in parts/rails.fbx is 0.0756 long, 0.0152 wide, origin 0.0011 over its
  bottom). A rail of our own with other dimensions left the rings floating (user, 2026-11-12: "the sniper wasn't even
  holding"), so the Groza's `GROZA_RAIL_UP` (GoM's Picatinny_Rail_Up item, drawn as a base clamped on the carrying
  handle) carries GoM's rail mesh itself, joined into our node and baked on our atlas, its scope point at GoM's
  spacing. Do the same wherever GoM's optics must sit on a rail we model.
  The user's pasted photos are not on disk (chat images are not saved): their landmarks were read by eye.
  **SR-25 and Mk 11** (built 2026-11-12, not played): `gen_scripts.py sr25()` (items / models / fixing_sr25.txt,
  KAC's 20 `GunsOfTien.762x51Magazine20_SR25` on GoM's STANAG 20 texture with its Bip01_Prop2, the hidden
  `SR25_Integrated_Scope` (GoM's LR10X stats) and `_Bipod_Folded / _Deployed`), `shared/GunsOfTien/SR25.lua`,
  `client/GunsOfTien/SR25Tooltips.lua`, `scripts/make_sr25_art.py` (icons); Post-93 `gen_post93_guns.py mk11()`,
  `shared/GunsOfTienPost93/MK11.lua` (four hidden `MK11_Integrated_Rail_*` parents, KAC's 20 MountOn appended for
  the Mk 11 and MDRx .308), `scripts/post93/make_mk11_art.py`. One magazine profile "7.62x51mm SR-25": the main mod
  registers KAC's 20, Post-93 the PMAGs (Gunworks merges profiles of one name), the PMAGs' MountOn lists
  `GunsOfTien.SR25` (the main mod is always there with Post-93), and every gun of the profile lists every one of its
  magazines as a `ModelWeaponPart` (the SR-25 lacked the PMAGs until 2026-11-16: a PMAG in it had no model, reported
  as "doesn't take PMAGs"; a line naming a Post-93 item is only a string until such a part attaches). GoM's AR bolt / charging-handle table (local in its
  AnimationsFiring.lua) is repeated in both Lua files; reload GoM's "ar15_rifle" with its rule
  "boltCatchAfterEmptyInsert" (GoMReloads.lua). Loot: the SR-25 beside GoM's PSG-1 kits, the Mk 11 the SCAR-H's.
  fit_audit 2026-11-12: nothing flagged.
  **Grozas** (built 2026-11-12, not played): `gen_post93_guns.py grozas()` (items / models / fixing_groza.txt: GROZA1,
  GROZA2, GROZA4 on one atlas with their own magazine / muzzle / canon points; the Groza-2 held like a pistol on
  `GROZA2_HELD`, the upright body turned at export, with groza_points.json's "held" points (the shared bolt, rail,
  magazines and optics turned by their points: fit_audit reads the same as upright); the Groza-4's can built in as
  GoM's AS VAL, quiet stats on the gun and `GROZA4_Integrated_Suppressor` drawing `GROZA_Suppressor`; the AS VAL's
  `9x39Magazine10/20/30_GoT` + `_Hand`), `shared/GunsOfTienPost93/Groza.lua` (GoM's "762x39" / "545x39" / "AS Val"
  profiles, the RPKs' AK bolt that closes on empty, now exported as `GunsOfTien_RPK.CLOSES_ON_EMPTY`, "famas_rifle"
  reload (the Groza-2 "handgun2") with HandMagazines, `Rails.Register(gun, { sides = { "Up" }, optics })`, MountOn appended for GoM's
  magazines, AK muzzle mount and PBS-1), `scripts/post93/make_groza_art.py`. The GP-25 Groza is GoM's M16A2_M203
  pattern (traced 2026-11-12): GoM's `Underbarrel.lua` = Gunworks' `Underbarrel.Register({ attachment = <hidden
  PartType Underbarrel part on the rifle>, weapon = <launcher item>, model = "self" })`; the toggle is Gunworks' radial
  menu (`Underbarrel.ToggleUnderbarrel`), which snapshots the rifle into the launcher's modData and clones every rifle
  part onto the launcher (so the launcher item lists the rifle's ModelWeaponPart lines); "self" draws the launcher's own
  model, GoM's being the rifle's body with `muzzle` moved to the launcher's bore. GoM's Underbarrel_Open / _Close
  (PartType UnderbarrelChamber) only animate the M203's tube; Gunworks needs neither. Ours: `GROZAGL`,
  `GROZAGL_GP25_Integrated`, `GROZAGL_GP25` (model on GROZAGL_BODY at `muzzle_gl`), the launcher in GoM's "40mm" ammo
  family, reload `GoMReloads.nonMagazineProfile("m203_reload", "doublebarrel", true)`. The Groza-1's canon point sits 28 mm
  behind its muzzle, as GoM's AK-47's. fit_audit 2026-11-12: nothing flagged.
  **Mk 11 Mod 0** (Post-93, user 2026-11-12, model previewed): `scripts/post93/build_mk11.py` (imports build_sr25.py,
  now guarded by `__main__`), `render_mk11.py`, `make_mk11_preview.py`. GoM's AR15 takes no optics: its model's
  `scope` point is the M16A3's (a rail on the carry handle, 46 mm over the flat top), so our scope point follows our
  guns' relation (0.0032 under the top crossbars; the AR15's flat-top crossbars at 71.5 mm over the grip origin, the
  handguard's top rail flush with them). The SCAR-H mount device is shown as "7.62x51mm Family Muzzle Mounting
  Device" (id kept). More
  Groza photos (2026-11-11, references/groza): tech.wikireading.ru/3850's images (storage.yandexcloud.net/wr4img/
  259427_5_pic_10..23.jpg) and weaponland.ru's (images/automat_4/rossiya/OC-14*.jpg) download with a plain fetch;
  Commons has only the drawing, the light assault version and a firing photo; namu.wiki, guns.fandom, imfdb refuse.
- **HK416 D14.5RS** (Post-93, user, 2026-11-13; played 2026-11-14): section "HK416 D14.5RS". Its iron sights fold
  under optics; every other gun was audited for the same (section "Iron sights under optics": the MP7s, SCARs and
  Vectors got the same states).
- **HK417 Recce and Sniper** (Post-93, user, 2026-11-13: "start on the HK417 until finished"; played 2026-11-14):
  the 16" "HK417 Battle Rifle" and 20" "HK417 Marksman Rifle", section "HK417 Recce and Sniper".
- **HK416 .22 Quad Rail Pistol** (Post-93, user, 2026-11-13; played 2026-11-14): Walther's .22 LR HK416, held like
  a pistol, its round shroud a plain barrel shroud (user, 2026-11-13: "Plain shroud, loud"; it was an integral
  suppressor at first); the M-LOK .22 pistol shelved. Section "HK416 .22 Quad Rail Pistol".
- **Walther PPK** (main mod, user, 2026-11-19: "a pistol that uses .22 LR", "use several references so that the gun
  is modeled properly", "We can use 1 mag for it only", "this one should fit an ankle holster"; built, not played):
  the post-war Ulm PPK .22, its 8-round finger-rest magazine only, HolsterSmall, no GoM parts (they swamp it; chosen
  after review renders, offered back to the user). Section "Walther PPK".
- **SVU** (main mod, user, 2026-11-20: the pre-1993 model; "let's implement the new guns"; built, not played): the
  1991 semi-automatic OTs-03 on GoM's SVD, GoM's SVD magazine, folding sights in two bodies, GoM's FAMAS reload.
  Section "SVU". The SV-98 and SV-99 are Post-93's (section "SV-98 and SV-99").
- **A model's first pass is never shown: six remodel-check passes by default** (user, 2026-11-25, on the overnight
  A-91M: "the first pass of modeling you make is always absolutely disgusting. By default, make 3 passes of remodel
  checks to make it more beautiful and accurate"; raised the same day after three were not enough: "it's still
  terrible. think we can increase remodel pass? The triggers still look bad. The circle on trigger guard's front is
  not correct"). After the first build of any gun, variant or rework, six times: render it, then **part by part**
  put the highest-resolution photo of that part next to the model's same part at 5x or more (trigger guard and
  triggers first, then sights, controls, muzzle, grip, stock), and the 3/4, top and front renders beside the 3/4
  photos; list what is wrong (a part taken for something it is not, slab-sided bodies with no cross-section, one
  flat extrusion, missing or misplaced details, proportions, tone), fix, render again. The gun's section says what
  each pass changed, and the review sheet shows the photo over the model part by part. Every pass also checks that
  no part floats (triggers, loops and levers touch what carries them) and that bodies which meet on the real gun
  show no gap. Lessons from the A-91M: read
  small parts off the **largest** photo of the same family, not the small measuring photo (its 880 px turned the
  launcher's loop trigger into a free-floating oval and the selector's steel lever into painted white lines); a
  3/4 photo decides what a shape is (the cheek "recess" was a raised pad on a chamfer); lay the render on the photo
  by the model's own frame, not by best overlap (a larger magazine pulls it 4 px off); the outline overlap score
  (IoU) is no measure of looks (the rejected model and the rebuilt one both score 0.82-0.83). From the A-91M
  Prototype's body
  (2026-11-25, three passes asked for that gun, then three corrections from the user's own crops): a bright area
  bounded by a part's edges is shine on that part, not an opening ("it's just shine and NOT transparent"); bodies
  that meet must overlap, not touch ("I don't know why your models have holes"); a part the photo shows dark
  down to its support sits on it ("the launcher is floating"). Run `make_a91m_art.openings` (or its like) on
  every gun before showing it: it lists each see-through region of the side view against the photo.
- **Triggers must sit where the photo has them** (user, 2026-11-13: "the trigger is not aligned though.... i've told
  you this many times. the triggers you make are not good"): check every new gun's trigger blade against its
  measuring photo by laying the photo-scale render's outline over it, row by row, before showing the gun. GoM's AR15
  carries its trigger island (thin, |x| < 4 mm, hanging into the guard) 7-12 mm behind where H&K's and Walther's
  blades sit, so the guns built on it move it (`build_hk416.align_trigger`: the blade's middle at mid-height, GoM's
  z -25..-15, onto that photo row's dark pixels): HK416 +8.0 mm, HK416 .22 +12.4, HK417 +6.7. Every other gun was
  audited the same day (section "Trigger audit": what was fixed per gun): traced triggers were re-read
  off their photos, GoM's AK trigger moves back in build_rpk.py `move_trigger`. The SR-25 / Mk 11 (2026-11-14):
  landmarks measured from a photo's "grip's rear top" must not be pinned to GoM's origin (the hand): GoM's AR15 grip
  meets the receiver 35 mm ahead of it (`build_sr25.GRIP_TOP`); pinning them there had squeezed the grip, trigger and
  guard to 0.82. `build_sr25.align_trigger` then puts GoM's blade on IMFDB's Mk 11 Mod 0 photo (`TRIGGER_Y`).
- **References before models** (user, 2026-11-13, said before and not recorded: "How many times do I need to tell
  you to gather MANY images of different angles of the gun?"): every new gun starts with an image hunt, not a model:
  both sides, top, front, 3/4 views from both ends and close-ups (rail, sights, stock, grip, receiver) of that exact
  variant, saved in `references/<gun>/` with SOURCES.txt and a contact sheet, landmarks read off them, then the model.
  The photos are committed and kept in git (user, 2026-11-20: "i don't think we should delete them"; `references/`
  was git-ignored until then, and twelve folders that never reached git are lost: aug, aug_variants, glock21,
  groza, hk417, mdr, ppk22, rpd, rpk, steyr_tmp, uzi, vector).
  Sources that worked for the HK416: IMFDB images (`curl` with a browser user agent fetches /images/...), the maker's
  operator's manual PDF (images out with PyMuPDF), licensed airsoft replica listings (airsoft.ch, Redwolf galleries;
  Evike is behind Cloudflare), Commons categories (mostly field photos).
- **Loot: none** (user, 2026-10-17: "GoM doesn't allow you to loot specialized ammunition... do not add them, as well
  as our mod's"): GoM spawns only each calibre's standard box (plus the 12 ga slug beside buckshot and the 40 mm
  grenades); its 5.56 Hollow Point / Armor Piercing / Subsonic / Overpressured never spawn. All 12 of this mod's rounds
  are such special loads, so the main mod has no ammunition loot (its old `server/GunsOfTien/Loot.lua`, boxes beside
  vanilla boxes plus GoM spawner bonus groups, was deleted); they come from Ammo Maker. The Mk9 and its mount device
  are parts, not ammunition, and join GoM's suppressor and muzzle device spawners (a new `server/GunsOfTien/Loot.lua`,
  2026-10-22, as Post-93's parts). GoM also spawns its mount devices in place of vanilla's Improved Choke Tube
  (`VanillaReplacerTable.VanillaAttachmentMap["Base.ChokeTubeImproved"]`, read by `VanillaReplacer.lua` while its
  sandbox `VanillaAttachmentReplacement` is on; "Base.ChokeTubeFull" gives its compensator / flash hider / brake),
  so every mount device of ours joins that list too (main mod's SMG mount until it merged into GoM's 9mm one on
  2026-11-23, Post-93's MP7 / P90 / SCAR-H mounts, the
  latter missed until 2026-10-22). Ammo Maker still spawns this mod's
  bullet / pellet parts itself, as it does every active part. No loot multiplier of our own (removed 2026-10-17,
  user: "if GoM has it, use their option"): the Post-93 loot follows GoM's `MarzGuns.LootMultiplier` ("GoM Loot
  Multiplier"; it scales GoM's spawner placements, and Loot.lua scales our own entries by it). Removing
  `GunsOfTien.AmmoLootMultiplier` only drops that key from servers' saved sandbox files. **Sandbox options left**:
  `RealisticPiercing`, `ModdedSlotsUpright` (default on, `client/GunsOfTien/SlotTurns.lua`, applies from the next
  world load),
  `SubsonicRackRule` (1 always / 2 unless PBS-1 (default) / 3 never), `BeltLinks` (default on, see "Belt links"),
  `FirearmCritRule` (values kept, labels and default moved 2026-12-14: 1 Old = 42.22 per shot / 2 Default = per
  target, 42.21's and 42.23's rule, the default / 3 Enhanced = per target led by the shot),
  `FirearmCritLead` (0-100, default 50), see "Firearm crits per target", `FirearmMinimumDamage2` (0-100 %,
  default 100; `FirearmMinimumDamage`, default 0, until 2026-12-14: renamed so every server resets, translation keys
  kept), see "Minimum firearm damage", `FixedBayonets` ("Toggle Bayonet Usage", default off, read live), see "Fixed bayonets", and `MigrateSavedParts2` ("Update Parts on Saved Guns", default on, read live by `server/GunsOfTien/RemovedParts.lua`: off = no chunk, player or vehicle checks; user, 2026-11-23). **Versioned key** (user, 2026-12-01: "MigrateSavedParts2 ... because this may happen again soon"): every time parts are removed or merged again, bump the number in sandbox-options.txt and `OPTION` in RemovedParts.lua (translation key `GunsOfTien_MigrateSavedParts` stays), so it is on again on every server; tell admins in forum.txt's option line. 1 was `UpdateSavedParts` (until 2026-12-01), 2 the Clark merge, 3 the ASh-12's side rails (2026-12-07: `GunsOfTien_AddedParts`, gun -> built-in parts a saved gun lacks, fitted by RemovedParts.lua). `RescaleGuns` ("[BETA] Resize Guns of Marz",
  `GunScale.lua`) was removed on 2026-10-26 (user: "remove that option for now"); a server that had it keeps no
  value (its data and where the code is kept: `docs/gom_gun_scale.md`).
- **Art** (all generated, deterministic): rounds and boxes recoloured from GoM's renders / textures
  (`scripts/make_art.py`; real markings: US black tip + green band, SP grey lead tip, steel core silver, SS blue,
  HP green, +P / +P+ purple, SP-6 black, birdshot blue hull); Ammo Maker parts from Ammo Maker's art
  (`scripts/make_ammomaker_art.py`; SP silver "SP" code, birdshot heap of small pellets, shot size "8").
  Contact sheets in `docs/`.

## Decisions taken with the user (Post-93)

- **Guns**: H&K **MP7A1** (**held like a pistol** too (user, 2026-10-15), back slot, collapsible stock, integral folding front grip (user, 2026-10-18), integral top
  / left / right rails, 20 / 30 / 40 magazines in the grip, 950 rpm, damage 0.9-1.4, sound 114 / 33, reload = vanilla's
  pistol clips with the P90's magazine behaviour; shown as **"MP7A1 Submachine Gun"** (until the MP7A2, 2026-10-18: "MP7 Submachine Gun"), parts "MP7 ...", GoM's naming
  (user, 2026-10-15; item IDs keep `MP7A1`; the P90 likewise "P90 Submachine Gun", parts "P90 ...", ID `P90TR`)) and FN
  **Every display name follows GoM's conventions (user, 2026-10-15)**: mount devices "4.6x30mm / 5.7x28mm Family Muzzle
  Mounting Device" (GoM: "AR Family ..."), suppressors by their real model "Rotex-II Suppressor (4.6x30mm Weapons)"
  (B&T, made with H&K for the MP7) and "SP90 Suppressor (5.7x28mm Weapons)" (Gemtech, for FN; renamed "SP90
  Suppressor" 2026-10-16 when the Five-seveN got its own "SFN-57 Suppressor": the 5.7x28mm suppressors carry the model
  only, the MP7's keeps its bracket by the user's choice), stocks "(Folded)" /
  "(Deployed)"; ammunition "<calibre> <name> Round / Box", "Carton / Crate of ... Boxes", +P in square brackets, a real
  load name followed by its use in parentheses: "US Round (Subsonic)", "Steel Core / SP-6 Round (Armor Piercing)",
  "147gr / SB193 Round (Subsonic)", "SS197SR Round (Hollow Point)" (USAGE tables in gen_scripts.py /
  gen_post93_ammo.py).
  **P90 TR only** (1999, bullpup like the FAMAS, **held like a pistol** (user, 2026-10-14: SwingAnim Handgun, handgun
  reload mechanics, one hand, as GoM's MP5K / TEC9 / MAC10) but **never fits a holster** (AttachmentType Rifle: back slot; the MP7 the same), 50-round top magazine, integral top / side rails, 900 rpm, damage
  1.0-1.5, sound 118 / 34, downward ejection, **its own top-loading reload clips**). Standard rounds pierce 2 (in the
  gun scripts). **One suppressor each** with its own muzzle mount device (GoM's suppressor stats). Integrated rails
  are hidden required parts registered as parents of GoM's optics / lights / lasers. Spawns: GoM's
  `World_Anachronistic_Spawner` and `Zombie_Police_SMG_Spawner`. "You build everything": models in Blender by script.
- **Ammo**: 4.6x30 **DM11** (standard) and **Subsonic**; 5.7x28 **SS190** (standard), **SB193** subsonic, **SS197SR**
  (polymer tip, ×1.15, no pierce). Subsonic: 4.6x30 ×0.6 dmg, SB193 ×0.7, both sound ×0.7 (the 147gr 9mm's; ×0.5 until
  2026-10-24, user: a suppressed MP7 was quieter than the MP5SD), no pierce. Ammo Maker types `46x30` / `57x28`
  (existing) + `46x30SS`, `57x28SS`, `57x28SR`. 50-round boxes. Art: copper DM11 bullet (GoM's own is khaki; the user
  can switch it in `make_ammo_art.py`), real tip colours (SS190 black, SB193 violet, SS197SR blue).
- **FN Five-seveN** (user, 2026-10-16) as `MarzGuns.FIVESEVEN`, GoM's own unused name: GoM's pistol features, 20 /
  30-round magazines, its own "SFN-57 Suppressor" on the 5.7x28mm mount device it shares with the P90 (user: one
  suppressor per gun, the mount can be shared), under the rail GoM's three pistol lasers and two pistol lights (LP and TL; one at a time, all
  PartType Underbarrel; no lasers from 2026-10-16 until 2026-11-13, user: "all our pistols should be able to be
  attached a laser attachment"; GoM's TL Tactical Light is pistol-only in its scripts though its model is a full-size flashlight in
  a clamp, the pre-rail way police lit pistols), spawns in
  GoM's police and SWAT handgun spawners and survivor / bandit bags, never civilian homes. See "FN Five-seveN" below.
- **H&K UCP Prototype** (user, 2026-10-17): `GunsOfTienPost93.UCP`, H&K's never-sold 4.6x30mm pistol (prototypes
  about 2004, cancelled 2009), shown as "UCP Prototype"; built like the Five-seveN (build_ucp.py, from a 550 px
  fan-wiki photo of the 2004 prototype traced with `trace_outline.py`, which now does the steps the Five-seveN's trace
  did by hand; the photo's rights are unclear, so it is not in the repo and make_ucp_art.py takes it as `--photo`);
  its own 20-round magazine and a small 40-round drum like the MP7's (user: realistically the UCP is only known with its
  own magazine, nothing shows it took the MP7's, so it keeps its own; a long 40, straight and then curved, was
  rejected); takes the
  MP7's mount device (drawn as `UCP_Muzzle_Mount_Device`) and Rotex-II, GoM's Beretta mount + pistol sights
  and its pistol lasers and lights. Spawns (user, 2026-10-17): never in civilian homes, so neither pistol is in
  GoM's `World_Anachronistic_Spawner` (GoM inserts it in vanilla's `FirearmWeapons_Late` / `SafehouseBin_Late`, the
  `SafehouseLoot_Late` survivor-safehouse rooms in houses, and in `SurvivorBag_Late` / `BanditBag_Late`); the
  Five-seveN and the UCP alike in GoM's police and SWAT handgun spawners (user, 2026-10-17: the UCP is not rare,
  "treat it like any other gun"; it had been a very rare direct police entry with a required magazine), both pistols
  (+ magazine + box) by direct entries in the two late zombie bags at the 2/n and 1/n each Anachronistic gun gets there
  (Loot.lua `DIRECT`; n counted at run time, 7 = GoM's 5 + MP7 + P90).
- **SCAR loot** (2026-10-20): military, the MP7's way: an alternative each in GoM's `World_Army_Rifle_Spawner` and
  `Zombie_Army_Rifle_Spawner` (see docs/post93_design.md). GoM spawners resolve through Gunworks' `ItemSpawnCore`: an
  alternative picked evenly, each later group rolls `minAmountChance`..`maxAmountChance` items (both default 1;
  until GoM's update of 2026-11-10 it was 0..`amountChance`, which the item spawner no longer reads: our kits used it
  and spawned one magazine and one box each until renamed to `maxAmountChance` on 2026-11-12; GoM's
  VanillaReplacerTable still uses `amountChance`, 0..n). Since that update GoM also resolves spawner items on zombies
  itself (Hooks/ZombieAttachmentSpawners.lua: attached ones at creation / first update, the inventory's at death), so
  ours ride along. GoM's spawners also arm zombies
  (`AttachedWeaponDefinitions.lua`: police / SWAT holsters, SWAT and army back slots), so a gun inside one reaches
  zombies too; a spawner item of our own (any `item` with `OnCreate = MarzGuns_OnCreate.SelectItem` plus an entry in
  GoM's `ItemSpawnerMap`) would have to be wired into those lists as well.
- **Loot matches GoM's** (user, 2026-10-17: "everything needs to be lootable the same as GoM"; traced in GoM's
  ItemInsertion.lua / VanillaReplacer*.lua / ItemSpawnerTable.lua): GoM spawns guns only through ~45 spawner items
  inserted in vanilla lists (each a gun + magazines + boxes; zombies carry them through AttachedWeaponDefinitions),
  high-capacity magazines loose through four `World_HighCap_*_Magazine_Spawner` (only with its sandbox
  SpawnHighCapMags), attachments through attachment spawners, boxes and cartons by replacing vanilla's
  (VanillaAmmoMap, sandbox VanillaAmmoReplacement) or `Distribution.Insert` beside them; its crates, its cartons of
  calibres vanilla lacks (7.62x39, 9x39, 5.45) and loose rounds never spawn. Ammo Maker spawns every active part and
  part box itself (ammomaker_itemDistribution.lua, at container fill). Ours follow the same routes; the special
  loads (main mod's 12, Post-93's 4.6x30 Subsonic and 5.7x28 SB193 / SS197SR) never spawn, as GoM's own do not. Its icons reuse the Five-seveN's Glock-fitted
  cameras. The Five-seveN and the UCP have no optic rail of their own: GoM's pistol sights need its Beretta mount.
- **Post-93 loot in GoM's spawners** (2026-11-21; design: docs/post93_design.md, "Into GoM's spawners, new places
  only where GoM has none"): GoM's `MarzGuns_OnCreate.SelectItem` resolves any item whose full type is a key of
  `ItemSpawnerMap` (`ItemSpawner.lua` `resolveItem`, and `ZombieAttachmentReplacer.lua` for zombies' attached items
  and their inventory at death), picking an alternative with `r:random(#entry)` (even), then minAmountChance ..
  maxAmountChance of each later group; vanilla `AttachedWeaponDefinitions[slot].weapons` also picks evenly. So an
  alternative added to a GoM spawner shares its spawns, and a spawner of ours placed beside GoM's of the same kind
  only doubles the gun rolls there (the five own spawners of the first 3.18.0 build were dropped for that, user).
  Post-93 `Loot.lua` adds each gun to the GoM spawner of its kind with that spawner's packing (`GUNS`) and places
  GoM's own spawners only where GoM has none of the kind (`PLACES`: police SMG and police rifle spawners in
  `SWATStorageGuns`; police rifle spawner in `PoliceStorageGuns`, whose rooms are `policegunstorage`,
  `policestorage`, `captainoffice` and `security` (`SWATStorageGuns` is only in `policeswat`), and in police cars;
  import rifle spawner in `PawnShopGuns`), adds slot entries (`SLOTS`: police rifle on `shotgunPolice`, import
  rifle on the Survivalist outfits' `meleeInBackBag*`, their only gun slots), and behind sandbox
  `GunsOfTien.ExtendLootAreas` (main mod's page, off by default) the `EXTENDED_*` tables, incl. alternatives in GoM's
  `VanillaReplacerTable.VanillaWeaponMap["Base.JS14_Rifle"]`, whose groups count `amountChance` (0..n, its own
  `rollOptionItems`) instead of min / maxAmountChance. GoM's own `AttachedWeaponDefinitions.lua` loops its
  additions with `pairs` and **returns** at the first slot that does not exist, which is harmless in game: Kahlua
  tables are `LinkedHashMap`s (`J2SEPlatform.newTable`; `KahluaTableImpl.iterator` walks `keySet`), so `pairs`
  follows the constructor's order, and every vanilla slot comes before the mod-only ones (Undead Survivors',
  HECU's), which are last (checked 2026-11-21; lupa's own table order differs and made it look random). Zombie
  weapons (Java `AttachedWeaponDefinitions.addRandomAttachedWeapon`, 42.22): an outfit with a custom list rolls its
  `chance` once (else no weapon at all), picks a slot weighted by the slots' `chance` among those whose `outfit` lists
  the zombie's, then keeps going up to `maxitem` only while each further roll is under `chance` again; the slot's
  `weapons` entry is picked evenly. So a vanilla Police zombie (custom 40, maxitem 2; holster 50, nightstick 30,
  radio 30, shotgunPolice 30) carries any gun about 28% of the time and a handgun about 19%. Java reads the Lua table
  once (`checkDirty`, at the first zombie dressed) and again only after a Lua file loads (`LuaManager.RunLua` sets
  `dirty`), so edits at OnInitGlobalModData land before it. Extend Loot Areas (main mod's `server/GunsOfTien/ExtendLootAreas.lua` since the user asked to "expose ALL
  guns", 2026-11-21: zombie outfits, GoM's spawners in new places and on new slots, GoM's post-1993 kits copied into
  spawners of their kind; since 2026-12-01 GoM's attachment spawners in more places too, user: "In extend loot, can
  we add more places where attachments can be looted?", the muzzle device spawner most, as it was in six places and
  every muzzle family shares it; Post-93's Loot.lua keeps its own guns' extras) sets the five police outfits' chance to
  100 (88% / 65%), putting vanilla's back when off. Rare guns (2026-11-21, `scripts/loot/audit.py`, which runs
  vanilla's loot tables, GoM's ItemInsertion and both mods in lupa): ItemPickerJava rolls each item of a list on its
  own every roll (`Rand.Next(10000) < getActualSpawnChance`, which grows with its weight), so a gun's container
  score is rolls x weight x its share of the entry summed over lists. IsoWorld.init fires OnPreDistributionMerge /
  OnPostDistributionMerge before SandboxOptions.load and ItemPickerJava.Parse, both before GlobalModData.init
  (OnInitGlobalModData): loot lists are fixed before any spawner addition exists, so RARE_WEIGHTS are offline
  factors, and in single player a continued save may still hold the previous session's sandbox values at the
  merge (GoM's LootMultiplier too; a dedicated server has its own loaded). Kit splits run at OnLoadMapZones.
  Several bag lists (BanditBag and its _Early / _Mid, SurvivorBag_Mid...) share one `items` array, so a pass
  over the lists by name must touch each array once (RARE_WEIGHTS and GunLoot.lua do). Gun Loot (%) (sandbox
  `GunsOfTien.GunLootPercent`, main mod `server/GunsOfTien/GunLoot.lua`, 2026-11-21): gun entries = GoM gun spawners
  or items whose script `isRanged()` (not DisplayCategory Memento, the cap guns); containers scaled at
  OnPostDistributionMerge (exact: 0 / 0.5 / 1 / 2x), zombies by the gun slots' chance, gun entries in mixed slots and
  the weapon-list outfits' chance by the square root (about 0.47x at 50, 1.9x at 200 with Extend off; with it on,
  outfits already roll every time and 200 gives about 1.2x); OutfitRNG.Next(0) = 0 (LocationRNG), so all-zero slot
  weights give no weapon; CreateItem of an unknown type logs "Couldn't find item", so no dummy entries. Applied at
  OnLoadMapZones, undone at OnPreDistributionMerge (before every other file's OnInitGlobalModData undo). Army outfits (ArmyCamoGreen / Desert, Ghillie) have no custom
  list: generic path, sandbox `ChanceOfAttachedWeapon` (6 in the presets) then one slot among all generic ones and
  theirs, so about 1 soldier in 55 carries a gun; the option makes custom lists of their own slots (88% / Ghillie's
  rifle always) and removes them when off. Vanilla's `rifleOnBackGhillie` has `id = "huntingRifleOnBack"` (a label
  only: the Java keys generic slots by the Lua key and uses `id` only inside custom lists and for sorting; the
  shoulder holster's is `"handgunHolster"` too). Bandits (custom lists 50 / 50 / 60 / 70; the plain Bandit's holster
  is commented out) carry a gun about 6 / 20 / 39 / 48% (Early / Mid / Late); the option makes their lists roll at
  100 with both holsters and `gunOnBackCrime` (outfit list widened to the bandits): about 45 / 74 / 93 / 98%. Hunters and
  rangers are generic too (about 2%; the option gives them custom lists at 90); survivalists (custom 50 / 50 / 60,
  aliases Survivalist02..05 share the tables) and militia (50) roll at 100, and the mid / late survivalist names join
  the two holsters' outfit lists, which vanilla limits to the early ones. Odds for every outfit: a Python port of
  `addRandomAttachedWeapon` over vanilla's file plus GoM's additions (2026-11-21). GoM places `World_Anachronistic_Spawner` only in `FirearmWeapons_Late` 5, `SafehouseBin_Late`
  5, `SurvivorBag_Late` 2, `BanditBag_Late` 1 (no gun store, no zombie), and puts no gun spawner in
  `SWATStorageGuns`. Checked with lupa against GoM's real ItemSpawnerTable with both mods' Loot.lua (2026-11-21).
- **One Gun Pool** (user, 2026-12-13: "a union of all gun spawns into one big spawner", since the Russian spawner had
  grown from GoM's 4 kits to 32; the old Loot Equalizer idea is dropped, "that one is a fail", don't re-propose):
  sandbox `GunsOfTien.OneGunPool`, off by default, `server/GunsOfTien/OneGunPool.lua` (built, not played). At
  OnLoadMapZones every gun spawner of GoM's `ItemSpawnerMap` and every gun of its `VanillaWeaponMap` (three quarters of
  all gun loot) points at one list, a kit per gun (the kit with most groups, then the smallest), so a new gun added to
  any GoM spawner joins by itself. No spawner item of our own: GoM swaps a zombie's attached item only once, so a
  spawner giving a spawner would stay on it. Zombies draw by slot (AttachmentType: holster / ankle / back); rifle and
  shotgun cases give long guns, bags of capacity 6 or less (pistol cases, purses), pockets and
  the containers where the game only ever puts handguns (`SMALL_PLACES`: glove box, desk, side table, dresser, fridge,
  freezer, stove) holster guns; a gun lying in the world follows the one it replaces. Outside the pool: guns other
  mods place themselves (Guns of Yor, XM-556, Heavy Ordnance, Vanilla Weapons Plus). Container
  score per gun (`scripts/loot/audit.py`, which now runs all four combinations): RPK 11, with Extend Loot Areas 24;
  with the pool long guns 99 and holster guns 137, with both 120 and 159 (Desert Eagle +30: in `PistolCase3` directly).
  **Ammunition too** (user, 2026-12-13, who leaves Normal and Extend Loot Areas' ammunition as it is: GoM's four
  Russian calibres, 12.7x55 and slugs stay with their guns there): GoM's box and carton swaps (`VanillaAmmoMap`) draw
  from the pool's calibres, one entry per gun using it; boxes put straight into loot lists (GoM's .223, .308, .30-06,
  .50, .45-70 and ours) are turned into swapped ones at OnPostDistributionMerge. A new round of ours joins by itself.
  Test: `tests/one_gun_pool_test.py <lupa dir>` on GoM's real spawner code.
  **GoM's high-capacity magazines keep their rate** (bug report, 2026-12-18: "drum magazines in the GoM mod do not
  spawn"; user: "we can raise it"): every magazine both mods add to a `World_HighCap_*_Magazine_Spawner` took rolls
  from GoM's own (MP5 100 drum 1 roll in 8 in plain GoM, 1 in 48 with both mods), with or without Extend Loot Areas.
  Each mod's Loot.lua counts its additions at file load (`GunsOfTien_HighCapAdded[mod][spawner]`: alternatives, and
  items put into GoM's first list) and the main mod's `raiseHighCapWeights` (OnPostDistributionMerge) multiplies
  those spawners' list weights by 1 / GoM's share (tactical x2, x6 with Post-93; Russian x2, x4; AR x2; Oldies x1),
  putting the old weights back first. So there are that many more high-capacity magazines and boxes in those lists.
  Sandbox `GunsOfTien.HighCapMagLootPercent`, "High-Capacity Magazine Loot (%)" (0-200, default 100; user, the same
  day: "turn it into a sandbox option where it is a percentage boost or cut") multiplies all four spawners' weights
  on top: 100 = GoM's own at plain GoM's rate, 0 = none loose; read at the merge like Gun Loot (%). A new high-capacity magazine joins by being in LISTS / UZI_ALTERNATIVES / Post-93's GUNS
  under a spawner named `HighCap`. Test: `tests/highcap_weights_test.py [main]`.
- **FN SCAR-L and SCAR-H** (user, 2026-10-20): Mk 16 STD and Mk 17 LB (20" barrel, chosen over the TPRS of the
  user's photo) in FDE, select fire, standard side-folding stock; the SCAR-L on GoM's 5.56 family and STANAG
  magazines, the SCAR-H on its 7.62x51 family with its own 20 / 10-round magazines and its own SOCOM762-RC suppressor +
  mount device (GoM has no 7.62x51 can). Design: docs/post93_design.md; build notes: "FN SCAR-L and SCAR-H" below.
- **H&K UMP45 and UMP9** (user, 2026-10-22; built): two guns on one shared model, no calibre conversion recipe and no
  UMP40 (no .40 S&W round in GoM / Gunworks, and the user chose not to add one); the .45 hits harder than GoM's MP5,
  UMP45 magazines 10 / 20 / 25, Auto / two-round Burst / Single, GoM's MP5 reload (their own clips from 2026-10-26 to
  2026-10-29, "GoM's animations only"), the UMP45 GoM's .45 mount device
  + P45 suppressor as its MAC-10 (user, same day, replacing "no suppressor"), the UMP9 the main mod's 9x19mm SMG mount
  device + AWC Mk9 (GoM's 9mm cans fit its pistols only),
  loot the MP7 / P90 route, magazines on found guns by GoM's MP5 rule. Design: docs/post93_design.md; build notes:
  "H&K UMP45 and UMP9" below.
- **Steyr AUG A3, AUG Para, AUG HBAR** (user, 2026-10-28; built, not played): all on the A3 receiver, so
  Post-93 (the Para "the same as the A3 era", in sand; the HBAR is Steyr's 7.62x39 "AK-AUG" of Enforce Tac 2025 with
  the 621 mm heavy barrel and integrated bipod: no source shows one, but the user calls it "not a prototype but a
  possible setup", so no "Prototype" in its name). Stats balanced on each gun's real rate of fire (700 / 685 / 680)
  and what reviews say against the A1, GoM's MP5 and AK-47 (table in the design). A3: the A1's AUG 30 / 42 (standard
  stock, not the NATO stock's STANAG), GoM's AR muzzle family as the SCAR-L. Para: Steyr's 25 / 32 9mm, the 9x19mm
  SMG mount + Mk9. HBAR: Steyr's own AK-curved 7.62x39 AUG magazine (GoM's AK magazines do not fit), no muzzle parts,
  folding grip + folding bipod. All: integral short top rail + right rail, GoM's `Picatinny_Rail_Left` as an optional
  upgrade (no factory left rail: the charging handle's slot), no bottom rail, the A1's folding grip, the bullpup stance
  and AUG reload. Design: docs/post93_design.md; references in references/aug_variants.
- **GoM's rail sides** (traced 2026-10-28 in its `AttachmentsRequiredParts.lua` / `rails.txt`): each side takes one
  kind of part: Up optics (also `AK_Mount`, `Sniper_Mount`, G36C rail), Down foregrips and bipods (both at once, e.g.
  M16A2, M4A1, G36), Left lights (BrightPoint-5, SR7), Right lasers (AimRight, LRX-7). `Picatinny_Rail_Up / _Down /
  _Left / _Right` are removable upgrades drawn at `rail_up` / ... points; a gun with only an integral right rail takes
  lasers but no light. Audit done 2026-10-30 (section "Picatinny rail upgrades"): Post-93 has nothing left to add; the
  main mod's AUG A1 (left, right), M249 (all four), Uzi and Mini Uzi (top, bottom, left) take them, the Micro none.
- **KRISS Vector .45 and 9mm** (user, 2026-10-30, from the Community Wishlist): Gen II SMG, two guns on one model
  as the UMPs, the .45 flat dark earth and the 9mm sand ("Let's not use black"), Glock magazines (the .45 the Glock
  21's 13 + KRISS's 30, the 9mm GoM's Glock 17 17 + Glock's 33 + KRISS's 40; ours fit the pistols too), 1200 rpm with
  a two-round burst, the UMPs' muzzle parts, reload, stock stats and loot route, GoM's optional side rails for lights
  and lasers. Design: docs/post93_design.md; build notes: section "KRISS Vector .45 and 9mm".
- **P90 TR naming** (user, 2026-11-03): Post-93's P90 is "P90 TR Submachine Gun" since the main mod's ring-sight P90
  took "P90 Submachine Gun" (section "P90 with its ring sight"); its magazine, mount device, SP90 and SS190 round are
  the main mod's now, under their old ids.
- **PS90 Carbine** (user, 2026-11-03; built, not played): the P90 TR's body with the PS90's barrel, flash hider
  and cheek riser and the M-LOK handguard of the user's photo, rifle-held, GoM's FAMAS reload, the P90's magazine and
  muzzle parts, GoM's lights / lasers / foregrips on the handguard, loot shared with the TR. Build notes: section
  "PS90 Carbine".
- **Vector CRB and Vector SDP** (user, 2026-11-03): "2 guns. .45 ACP gets the longer barrel. 9x19 gets the
  shorter one": the CRB in .45 only (`GunsOfTienPost93.VECTORCRB`, "Vector .45 Carbine", built as KRISS's CRB Enhanced
  in flat dark earth, not played), the SDP
  in 9mm only (`GunsOfTienPost93.VECTORSDP`, "Vector 9mm Pistol", built from the user's photo, not played); both
  select fire as the SMGs (the user chose Auto / burst / single over the real
  guns' semi-automatic); the SDP held like a pistol, back slot, never a holster. Build notes: sections "Vector CRB" and "Vector SDP".
- **Desert Tech MDR .223 and MDR .308** (user, 2026-11-04; built the same day, not played; "approved" covered the
  design in docs/post93_design.md, colours included): bullpup, shown 2014, sold 2017-2019, MDRx
  2020-2024 (Wikipedia). Barrels: 16" in both calibres, 20" (MDRx, 5.56 confirmed), 11.5" Micron (5.56 only, 2021);
  the user chose **16" for the .223** (.308 kits are only listed at 16"). Magazines (searched 2026-11-04): Desert
  Tech's MDRx page says "SR25 and M16 magazines", its 5.56 kits ship a 30-round PMAG (STANAG), and IMFDB / a 2019
  review / SHOT 2014 coverage say the .308 takes AR-10 / SR-25-pattern ones. So the .223 joins the MountOn of GoM's
  STANAGs (20-150, profile "STANAG"; GoM lists M16A1 / A2 / A2_M203 / A3, AR15, FNC, FAMAS, CAR15, XM177, M4A1). GoM
  has **no** SR-25-pattern magazine or gun (its 7.62x51 boxes are FAL / G3 / M14 / PSG1 only, each its own gun) and
  the SCAR-H's are FN's proprietary ones, so the .308's would be new and shared with nothing yet. Production MDRs
  are semi only (MDR-A select-fire prototype 625 rpm); the charging handle is non-reciprocating, both sides.
  User's choices (2026-11-04): **.223 16" side eject, .308 20" forward eject, both semi-automatic only**
  (first asked the other way round; Desert Tech only lists side eject on 5.56 rifles, every .308 rifle and the 20"
  .308 kit are forward eject, so the user took "the correct ones so long as one of them should side eject or
  forward eject"). The .308's SR-25-pattern magazines become a family like GoM's STANAG ("STANAG 30Rds 5.56x45mm
  Magazine"), named after Magpul's PMAG LR/SR ("PMAG 20Rds 7.62x51mm Magazine"), plus Magpul's D-50 drum (the only
  PMAG drum for .308; the user first wrote "no D-50, PMAG drum", then confirmed the D-50). Model the **MDRx** (2020
  shell): reference photos in `references/mdr/` (SOURCES.txt: Desert Tech galleries, CC BY-SA Commons photos of a
  20" .308, retail sides; no straight top / front / rear view, so width from the specs: 57.4 mm SE, 59.2 mm FE).
- **KBP 9A-91 and VSK-94** (user, 2026-11-24, TODO "9x39 release"; built overnight, not played): their own 20-round
  magazine, GoM's AK reload and AK side mount, one detachable can on a 9x39mm mount; section "9A-91 and VSK-94" and
  docs/post93_design.md (the decisions taken while the user slept are listed there to confirm).
- Other post-1993 ideas offered but not chosen: 5.56 Mk 262 / M855A1, 5.45 7N22, 7.62x51 M993, 9x39 PAB-9, modern
  9mm HST, 12 ga Flite Control; .300 Blackout would need a new gun.

## File map

- **No `x_extends` in AnimSets** (2026-10-24, Linux report): the game lower-cases an `x_extends` path and fails to
  open it on a case-sensitive file system (ZomboidFixesB42 CLAUDE.md, "Item and recipe scripts"). Nodes of our own
  (none ship since 2026-10-29) were written out in full, merged as `PZXmlUtil.resolve` does (an empty
  `<m_Conditions />` keeps the parent's n-th, an extra one is appended after the parent's children). "Marz Mods Animsets for Linux" (workshop 3774316897,
  id `Linux_Animsets_Marz_Mods`, no `loadModAfter`) covers only GoM's own `_HB` files, as lowercase copies dated
  2026-08-17, i.e. from before GoM's 2026-10-23 id renames (its `loadfal_hb.xml` answers `"FAL"`, plays
  `Bob_Reload_Rifle_Load`, no InsertMag). The game keys AnimSet files by lowercased path (`resolveFileOrGUID` →
  `activeFileMap`, last mod loaded wins, logged `mod "X" overrides media/animsets/...`), so on a server listing it
  after GunsOfMarz it replaces GoM's current nodes, GoM's own guns included. The SCAR-H had copies of GoM's FAL
  nodes under an id of its own for that (2026-10-27); since 2026-10-30 it uses GoM's "left_handle_load" (BAR / AA-12),
  which that mod has no copy of.
- Descriptions (2026-10-24, as in ZomboidFixesB42): `README.md`, `forum.txt` (the pinned Discussions thread, one
  post: every feature and the sandbox options) and the `mod.info` descriptions list the features; keep them in
  step. `workshop.txt` only has the requirements, a short intro and a pointer to that thread (Steam caps the
  Workshop description at 8000 characters; a longer one fails the in-game upload).
- **Change notes** (user, 2026-10-29): whenever a release is being planned, write the Workshop change note into
  `changenotes.txt` at the repo root, plain text (no BBCode), overwriting whatever was there: what changed since the
  last upload, for subscribers.
- **Release previews** (user, 2026-11-24, after the 9A-91 release nearly shipped without them): preparing any release
  that adds or moves guns means regenerating the "where the guns are found" pages, preview33-37, and the
  attachments page preview54 when a part or an attachment place changes (`py
  scripts/loot/build.py <lupa dir> <out>` then `py scripts/make_loot_previews.py <out>/spawners.json`, and check the
  hand-written place texts in that script), and the suppressor page preview41 **for every new gun** (corrected
  2026-11-26: a gun that takes no can still changes the page, whose heading counts all guns, "42 OF 87 GUNS TAKE
  ONE"; under the old "only when a new gun takes a suppressor" rule the TT-33 and PPSh-41 had left it stale):
  preview41 (`py scripts/attachment_audit.py --suppressors <dir>/suppressors.json`, then `py
  scripts/make_suppressor_preview.py <dir>/suppressors.json`; a new can family also needs its line in that script's
  `FAMILIES`), besides the new guns' own preview. scripts/loot/dump.lua finds the repo from its own path and loads
  our shared tables (the main mod's Loot.lua requires `GunsOfTien/MuzzleDevicesTable`; until 2026-11-24 it had one
  machine's absolute path and stubbed them, so it failed).
- Main mod `Contents/mods/GoMExtensionGunsOfTien/42/media/`: `registries.lua` (ammo types, box tags),
  `sandbox-options.txt`, `scripts/GunsOfTien/` (`items_ammo.txt`, `models_ammo.txt`, `recipes_ammo.txt`,
  `recipes_ammomaker.txt`, `items_ammomaker_parts.txt`, `recipes_ammomaker_parts.txt`, `items_ammomaker_cartons.txt`,
  `recipes_ammomaker_cartons.txt`, `recipes_hbac.txt`), `lua/shared/GunsOfTien/`
  (`GripStances.lua` and `RealSingleFire.lua`, GoM's November 2026 stances and single fire for our guns (Post-93 has
  its own two); `Ammunition.lua`, `Sounds.lua`, `SoundTable.lua`, `AmmoMaker.lua`, `HotBrassAmmoCrafting.lua` + generated `HotBrassAmmoCraftingRounds.lua`, `AmmoPartCartons.lua` +
  `AmmoPartCartonsTable.lua`, `ChargingHandle.lua`: the non-reciprocating
  handles of the AUGs and MP7s, with `scripts/GunsOfTien/items_handles.txt`; `FixedBayonet.lua` with its server and
  client `FixedBayonetMenu.lua` halves and `items_fixedbayonet.txt`, section "Fixed bayonets"), `lua/server/GunsOfTien/HotBrass.lua` (no
  loot: see "Loot: none"), `lua/client/GunsOfTien/Tooltips.lua`, `lua/client/GunsOfTien/SlotTurns.lua` (our guns'
  turns on modded attachment slots, sandbox `ModdedSlotsUpright`), `lua/shared/Translate/EN/` (ItemName, Recipes,
  Tooltip, Sandbox), `textures/`.
- Post-93 `Contents/mods/GoMExtensionGunsOfTienPost93/42/media/`: `registries.lua`, `scripts/GunsOfTienPost93/`
  (ammo items / models / recipes / Ammo Maker placeholders; guns to come from `gen_post93_guns.py`),
  `lua/shared/GunsOfTienPost93/` (`Ammunition.lua`, `AmmoMaker.lua`, `Guns.lua`), `lua/server/GunsOfTienPost93/`
  (`Loot.lua`, `HotBrass.lua`), `lua/client/GunsOfTienPost93/Tooltips.lua`, `AnimSets/player(-vehicle)/actions/`
  (`Load/Unload/Rack/RackAim P90TR_GoT.xml`, `WeaponReloadType = P90TR`, clips `Bob_GunsOfTien_P90_Load / _Unload /
  _Rack / _AimRack` still to make), translations, textures.
- Workshop art: `scripts/render_ad_guns.py` (Blender: `ad_<gun>.png` of the four Post-93 guns fitted out, the MP7 /
  P90 at one scale and the two pistols at another; pistol renders are game-space-as-world, i.e. mirrored, and
  `make_workshop_art.py` flips them back, so their markings read right; the MP7 / P90 ad renders are **not** flipped
  yet) and `scripts/make_workshop_art.py [preview preview2 preview3 preview4 preview5 posters icons]`. preview4
  (2026-10-18) is the MP7A2 alone, from render_ad_guns.py's `mp7a2` (fitted out without a light, so the handguard's side
  rail shows), mirrored to the game's view like the pistols. preview2-5 are added on the Steam page by hand (all four
  there since 2026-10-19); only preview.png goes up with the in-game upload.
  preview5 (2026-10-19, user: "I want the three to be included but the main features would just use the double barrel
  model") is the sawn-off shotguns: GoM's Double Barrel whole and sawn off (render_ad_guns.py `db_full` / `db_sawn`,
  one scale, lined up on the receiver, mirrored back), then one slot row of the six offcuts under the three guns'
  names. Only what this mod adds is shown, and the captions carry no pronouns (user: "remove the pronouns. just add
  the what we add"; GoM's gun and sawn-off barrel icons were dropped). DIN Alternate Bold (the Mac's stand-in for Bahnschrift) has no "·": `text_layer`
  draws a dot by hand where the font lacks the glyph.
  preview6 (2026-10-20) is the SCAR-L and SCAR-H: render_ad_guns.py `scarl` / `scarh` (rifles, upright: spec
  `rifle`, nothing turned; a side-on view so the two stack with their names above them), no big title (user: only
  the add-on line on top, the guns' names carry the page), one scale, lined up on the
  butt, fitted out with GoM's sights, foregrip, bipod and muzzle parts, then one slot row of what the add-on adds
  besides the guns (the SCAR-H's magazines, drum, suppressor, mount device) and two text lines; added on the Steam
  page by hand like preview2-5.
  preview7 (2026-10-22) is the UMP45 and UMP9, laid out like preview6: render_ad_guns.py `ump45` / `ump9` (one body
  file, each gun's texture; the view shows the right side after the mirror, so the UMP45 carries GoM's laser rather
  than a light on the hidden left rail), one scale, staggered, each under its name and calibre, then one slot row (each
  gun and its magazines) and one line (the rails line was removed, user 2026-10-22). Added on the Steam page by hand like the others.
  preview8 (2026-10-22, user: "introduce the two suppressors we added") is "NEW SUPPRESSORS": the AWC Mk9 on GoM's MP5
  and on the UMP9, GoM's P45 on the UMP45 (render_ad_guns.py `mp5_mk9` (spec `gom_smg`: GoM's own MP5 meshes, its
  30-round magazine, our mount and can at the measured `canon`; `mp5a2_mk9` is there too, unused), `ump9_mk9` (spec
  key `main_parts`), `ump45_p45`), one view and scale, staggered, each under its name and its can, then a slot row
  (Mk9, our mount, GoM's P45 and .45 mount); the can is named "P45" alone and the two lines under the row were
  removed (user, 2026-10-22). Added on the Steam page by hand.
  preview9 (2026-10-22) is the M249 and belt links: render_ad_guns.py `m249` (body, closed cover, deployed bipod,
  box and belt, seen from its left after the mirror), title "M249 LIGHT MACHINE GUN", then one slot row (the gun,
  its box, the M27 and M13 links and their boxes), then two lines at the bottom: "LMG BELTS NOW NEED LINKS" and what
  that means (M249 and GoM's M60, one link per round loaded, fired links eject; user 2026-10-22). Not yet on the Steam page.
  preview10 (2026-10-23) is the Uzi, Mini Uzi and Micro Uzi: render_ad_guns.py `uzi` / `miniuzi` / `microuzi` (one
  view and scale, so their real sizes show; the Uzi and Micro stock folded, the Mini deployed; standard magazines;
  the M249's view, the gun's left after the mirror), title "UZI · MINI UZI · MICRO UZI", staggered with name and rate
  of fire, then a slot row (the three guns, the five magazines) and one line (the Mk9 fits all three). Rebuild:
  `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute path>/tmp/ad uzi miniuzi microuzi` (a
  relative OUT_DIR lands under C:\ on Windows), then `py scripts/make_workshop_art.py preview10`. Not yet on the Steam page.
  preview12 (2026-10-29, remade after the Mac's copy was lost) is the main mod's AUG A1 alone, preview14 Post-93's
  A3, Para and HBAR at one scale (user: one preview per mod, the add-on's with "OPTIONAL ADD-ON FOR GUNS OF MARZ
  EXTENSION" under the title): render_ad_guns.py `aug` / `auga3` / `augpara` / `aughbar` (spec `assembled`: nodes at
  their points as the item scripts draw them, A3 and HBAR with the A1's bolt and grip), slot rows of the guns and
  their magazines, two lines each.
  preview13 (same day) is the Mosin-Nagant Obrez, laid out like preview5: `mosin_full` / `mosin_obrez` (`centre_on`:
  the Obrez rendered from the whole rifle's camera, so the two line up on the receiver), what the cuts do, a slot row
  of the three cut states and three offcuts. Rebuild both: `blender -b --factory-startup -P scripts/render_ad_guns.py
  -- <absolute dir> aug auga3 augpara aughbar mosin_full mosin_obrez`, then `py scripts/make_workshop_art.py
  --renders <dir> preview12 preview13 preview14`. preview11 (the short SMG stance) shows what this branch removed.
  preview15 (2026-11-01) is Post-93's KRISS Vector .45 and 9mm, laid out like preview7: render_ad_guns.py `vector45`
  (Aimpoint, AimRight laser on GoM's right rail, 30-round) / `vector9` (EXPS3, MKC foregrip, 33-round), the UMPs'
  view and scale, one scale for both capped at 125 tall (they are taller than the UMPs), then a slot row of each gun
  and the Glock magazines it takes and two lines (Super V / burst, the long magazines fit the Glocks). Rebuild:
  `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> vector45 vector9`, then
  `py scripts/make_workshop_art.py --renders <dir> preview15`. Not yet on the Steam page.
  preview17 (2026-11-02) is the main mod's RPK and RPK-74, laid out like preview15: render_ad_guns.py `rpk` (its
  75-round drum, bipod deployed) / `rpk74` (GoM's Bakelite 45 at our scale, bipod folded), both from the front quarter
  (RPK_VIEW, so the drum shows its round front face, as in the museum photo), one scale, then a slot row (both guns,
  the RPK's 40 and drum, GoM's 30 and 45, the boxes) and two lines. Rebuild: render `rpk rpk74`, then
  `make_workshop_art.py preview17`. Not yet on the Steam page.
  preview18 (2026-11-02) is the main mod's RPD alone, as preview12: render_ad_guns.py `rpd` (its drum, bipod deployed,
  the RPKs' front quarter), what it is under the title, a slot row (gun, belt drum, GoM's 7.62x39 box) and two lines.
  Rebuild: render `rpd`, then `make_workshop_art.py preview18`. Not yet on the Steam page.
  preview19 (2026-11-03) is the main mod's P90 with its ring sight and preview20 Post-93's PS90 Carbine, one per mod
  (user: "separate previews for post93 and main mod"), laid out like preview16 / preview18: the facts in one line under
  the title, the bare gun over it fitted out at one scale from one camera (render_ad_guns.py `p90std` / `p90std_fitted`:
  side rails, SR7, AimRight, SP90; `ps90` / `ps90_fitted`: Aimpoint, MKC grip, SR7, AimRight, SP90; seen from the gun's
  left, mirrored back), a slot row (the P90 family's parts from the main mod's textures) and two lines (preview20:
  one; user, 2026-11-03: text on preview20 / 21 only for what plays, no barrel lengths, M-LOK or stock notes). Rebuild:
  `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> p90std p90std_fitted ps90 ps90_fitted`,
  then `make_workshop_art.py --renders <dir> preview19 preview20`. Not yet on the Steam page.
  preview21 (2026-11-03) is Post-93's Vector .45 Carbine (CRB Enhanced) and Vector 9mm Pistol (SDP), laid out like
  preview15: render_ad_guns.py `vectorcrb` (Aimpoint, MKC under the handguard, AimRight on the right rail, KRISS's 30)
  / `vectorsdp` (its turned nodes turned back upright: EXPS3, AimRight, Glock's 33), one camera scale for both
  (`VECTOR_VARIANT_SCALE`), the CRB across the top, the SDP right-aligned and tucked under the CRB's shroud as close
  as the CRB's lowest pixel over its columns allows, its name to its left; a slot row of both guns and their Glock
  magazines and one line (rate and burst). Rebuild: `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir>
  vectorcrb vectorsdp`, then `make_workshop_art.py --renders <dir> preview21`. Not yet on the Steam page.
  preview22 (2026-11-04) is Post-93's MDRx .223 and .308, laid out like preview6: render_ad_guns.py `mdr223` /
  `mdr308` (the SCARs' view and scale; the .223 with GoM's EXPS3, MKC foregrip, AR mount + MKI and a STANAG 30, the .308
  with GoM's Elcan and Stub foregrip, the SCAR-H's mount + SOCOM762-RC and a PMAG 20), one scale for both, shrunk below the
  width so the two bullpups (tall for their length) clear the slot row, lined up on the muzzle; names "MDRX .223 /
  .308" with "DESERT TECH · calibre · SEMI-AUTOMATIC", a slot row (both guns, the PMAGs and D-50) and two lines.
  Rebuild: `blender -b --factory-startup -P scripts/render_ad_guns.py -- <dir> mdr223 mdr308`, then
  `make_workshop_art.py --renders <dir> preview22`. Not yet on the Steam page.
  preview23-26 (3.13.0, 2026-11-12): the main mod's SR-25 (preview23, `sr25`, one gun as preview18, centred between
  the caption and the slot row: `single_gun(..., bottom=)`) and Steyr TMP (preview24, `tmp` / `tmp_fitted`, bare over
  fitted out on its rails, as preview19), Post-93's Mk 11 (preview25, `mk11`, as preview23 with the add-on header) and
  the four Grozas (preview26, `groza1` / `grozagl` / `groza2` / `groza4`, two by two at one scale). Rebuild:
  `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> sr25 tmp tmp_fitted mk11 groza1 grozagl
  groza2 groza4`, then `make_workshop_art.py --renders <dir> preview23 preview24 preview25 preview26`. Added on the
  Steam page by hand.
  preview27-28 (3.15.0, 2026-11-14): one page per receiver (user: the HK416 rifle and its .22 pistol together, the
  HK417s on their own; short text). preview27 is laid out like preview21 (rifle on top, pistol under its muzzle end,
  the block centred above the slot row), preview28 through `gun_pair` (like preview6). preview27: render_ad_guns.py `hk416` (EXPS3, so the
  `_RD` body, MKC, AimRight, AR mount + MKI, GoM's STANAG 30) and `hk416qr22` (Aimpoint, MKC, AimRight, H&K's 20,
  turned upright); preview28: `hk417` (Aimpoint, MKC, AimRight, H&K's 20) and `hk417s` (LR10X, so `_FD`, bipod, the
  SCAR-H's mount + SOCOM762-RC). All four share one camera (`HK_SCALE`, the ortho width, and `HK_SIZE`): the page
  scales each pair by one factor, so a render made at another ortho width shows at the wrong size (the .22 first came
  out bigger than the rifle). All drawn at GoM's size with GoM's parts at scale 1, as their item scripts do. The lasers go on `laser_right` (game -x, the side
  RIFLE_VIEW shows); AimRight sits flush with the handguard and reads as part of it, a light on `light_left` would be
  hidden. Rebuild: `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> hk416 hk417 hk417s
  hk416qr22`, then `make_workshop_art.py --renders <dir> preview27 preview28`. Not yet on the Steam page. The older
  previews still show the triggers from before the 2026-11-13/14 audit (a few pixels at 1024), and their specs name
  the sights-up bodies of the MP7s, SCARs and Vectors, which now stand up under an optic: re-rendering them needs the
  `_RD` / `_FD` bodies first.
  preview29 (2026-11-14) is the main mod's .22 LR: the four loads two by two (box icon with the round over its
  corner, scaled up crisp; name and what it does in play centred under it), no gun (the main mod had none); the loot
  line names the Post-93 add-on, whose Loot.lua spawned the .22 LR boxes until 3.16.0 moved them to the main mod with
  the PPK (left as it is, user 2026-11-19: no need to update it). Rebuild: `make_workshop_art.py preview29` (no
  renders). Not yet on the Steam page.
  preview30 (3.16.0, 2026-11-19) is the main mod's Walther PPK alone, as preview23: render_ad_guns.py `ppk` (bare with
  its magazine, the Glock 21's view and scale x 155 / 208, turned upright, so the left side's inscriptions and safety
  lever read after the mirror), a slot row (gun, 8-round magazine, .22 LR box) and two lines (ankle holster, loot).
  Rebuild: `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> ppk`, then
  `make_workshop_art.py --renders <dir> preview30`. Not yet on the Steam page.
  preview33-37 (3.18.0, 2026-11-21; user: "list every spawner and their guns in each preview. we can make the image
  big if needed"): "WHERE THE GUNS ARE FOUND", one tall 1024-wide page per family (law enforcement, military,
  civilian, criminal / Russian / collectors', and GoM's replacements for the game's own guns in two columns), no
  renders: each spawner a block with its name, where it turns up (GoM's places and zombies, then Post-93's in teal,
  then Extend Loot Areas' in dark amber) and its guns as inventory slots (the item's icon at 2x, the name with the
  type word the title already says dropped), slot borders by mod (GoM grey, Guns of Tien amber, Post-93 teal; GoM's
  Five-seveN counts as Post-93's, which brings it) and an EXT badge on guns only that option adds; the footnote is
  one line (user). Gun lists come from the live tables: `py scripts/loot/build.py <lupa dir> <out dir>` (both
  mods' Loot.lua and ExtendLootAreas.lua over GoM's tables in lupa, option off and on), then
  `py scripts/make_loot_previews.py <out dir>/spawners.json`; the place texts are written by hand in that script,
  so a loot change means editing them too. Not yet on the Steam page.
  preview39-40 (3.20.0, 2026-11-23): the real muzzle devices, one page per mod (preview39 the main mod's seven, four
  over three; preview40 Post-93's three SureFire devices): render_ad_guns.py `dev_<node>` (each device alone, scaled
  back to real mm, one view, mirrored back so the front is right), laid out by `device_cells` at one scale per page
  (`device_scale`: the longest device a fixed width), each with its name, the guns it fits by name and its effect.
  Rebuild: `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> dev_AKM_Slant_Compensator ...`
  (every `dev_` name), then `make_workshop_art.py --renders <dir> preview39 preview40`. Not yet on the Steam page.
  **Every gun page re-rendered 2026-12-01** (user: "update the preview images with the old models"): all 73
  `render_ad_guns.py` guns from the current models in one run (no errors; only 16 renders were on the Windows PC,
  the rest had been made on the Mac), every page rebuilt with `--renders <dir>`. Pages 2-10 changed most (older
  models, GoM's smaller MP5); the MP7s, SCARs and Vectors now use the sight body their optic picks (`_RD` / `_FD`
  from each gun's `_Sights` file, as the HK416s already did); every page is in Bahnschrift now (the Mac's pages were
  DIN Alternate), which showed one fixed label offset on the SCAR page (now after the name's own width). Not
  redone: preview11 (the removed stance), preview29 (user: leave it).
  **Muzzle pages redone the same day**: preview39 the main mod's eight real devices (the one Clark, the M2 hider and
  the Lyman Cutts added; the Lyman Cutts sets the scale, the M2's arm fills its cell), preview40 Post-93's five
  (SureFire's three, the Vector hider, the Desert Eagle brake; the 7.62x51mm guns named once on top), **preview50**
  the main mod's real suppressors (PBS-4, Bramit, Maxim), **preview51** Post-93's (Salvo 12, TGP-V, Kedr-B,
  Sparrow 22), **preview52** the made-up TS / TB / TC / TF line (three devices over the can at one scale, a line per
  bore class), **preview53** the shotgun chokes. Captions give what plays now (`COMP` / `BRAKE` / `HIDER` / `CAN`
  in make_workshop_art.py: Aiming Time, automatic spread, Hit Chance; sound to 30%, damage to 90%), not the old
  "5% quieter". `device_cells` wraps the effect at its dots. The device render frame is 4000 x 2545 at 10 px per mm
  (`DEVICE_SCALE` 0.40: at 0.11 the Lyman Cutts, the M2 and every can were cut off). preview41 is one block per bore
  class now (`FAMILIES` in make_suppressor_preview.py: the TS line gives every calibre a can; 70 of 87 guns, 111 of
  127 with Post-93), and the audit's `--suppressors` export counts the Maxim "Silencer" too. preview33-37
  regenerated byte for byte the same. **preview54** (user: "Add the new attachment places for both non extend
  loot and extend loot"): "WHERE THE ATTACHMENTS ARE FOUND", GoM's nine attachment spawners as the loot pages'
  blocks, GoM's places in grey and Extend Loot Areas' in amber, every part as a slot (mounts left out). Made by
  `make_loot_previews.py <dir>/spawners.json preview54` from `<dir>/attachments.json`, which
  `scripts/loot/build.py` writes now (dump.lua `SA` lines: every item of every group; its `getItem` answers for
  mounts so the main mod's parts are listed); the place texts are by hand in `ATTACHMENTS`, so a change to
  `EXTENDED_PLACES` means editing them too.
  preview41 (3.20.0, 2026-11-23; user: "a preview of being able to attach suppressors to most guns"): one tall page,
  a block per calibre family (its cans' icons by the title, the mount, what Post-93 adds) and one for the guns with
  one built in, each gun a slot bordered by mod as on the loot pages; the header counts the guns that take one
  (launcher items and the Uzi's two-handed hold left out: 42 of 84, 77 of 113 with Post-93 on 2026-11-23). The lists
  come from the audit harness, which counts a can only where its mount fits too: `py scripts/attachment_audit.py
  --suppressors <dir>/suppressors.json > <dir>/audit.md`, then `py scripts/make_suppressor_preview.py
  <dir>/suppressors.json`; the "POST-93 ADD-ON" lines are written by hand in that script. Not yet on the Steam page.
  preview31-32 (3.17.0, 2026-11-20): the main mod's SVU (preview31, as preview23: render_ad_guns.py `svu`, its
  sights-folded body under GoM's AK mount and PSO-1, GoM's SVD magazine at 0.9102) and Post-93's SV-98 and SV-99
  (preview32, `gun_pair`: `sv98` PSO-1 and bipod deployed, `sv99` LR4X and bipod folded; one view and scale,
  `SV_SCALE`; `gun_pair` takes `bottom`, `slot_y`, `gap` so a line fits under the slot row, and lays out any number of
  guns). Rebuild: `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> svu sv98 sv99`,
  then `make_workshop_art.py --renders <dir> preview31 preview32`. Not yet on the Steam page.
  preview42 (3.23.0, 2026-11-24): Post-93's 9A-91 and VSK-94 through `gun_pair`, as preview32: render_ad_guns.py
  `9a91` (stock deployed, our AK-mount bracket + Kobra, the can on its mount) and `vsk94` (bracket + PSO-1, the can),
  one view and scale (`A91_SCALE`); slots gun, gun, magazine, mount device, can, GoM's 9x39 box. Rebuild:
  `blender -b --factory-startup -P scripts/render_ad_guns.py -- <absolute dir> 9a91 vsk94`, then
  `make_workshop_art.py --renders <dir> preview42`. Not yet on the Steam page.
  preview45-48 (2026-11-26). **The main mod and the Post-93 add-on each get pages of their own** (user, on a first
  preview45 with both Makarov guns: "post 93 addon and main mod gets seaprate previews"; an add-on page opens with
  the "OPTIONAL ADD-ON FOR GUNS OF MARZ EXTENSION" line), and **new rounds get a preview too** ("we need to add a
  preview for the newly added rounds and ammunition"): preview45 the main mod's Skorpion vz. 82 and preview46
  Post-93's PP-91 Kedr, each with its stock folded over its stock open at one scale (`folded_and_open`: the
  numbers and the two state labels stand in the free space beside the guns, none between or over them; user,
  on the first layout: "make use of the empty spaces and put the text there ... you're cramping the texts with
  the models";
  render_ad_guns.py `skorpion_folded` / `skorpion` / `kedr_folded` / `kedr`, the TMP's view), "ONE-HANDED" in the
  line under the name as the TMP's page; preview47 the main mod's ammunition of 3.25.0 (the two new calibres' four
  boxes, then the eleven special loads) and preview48 Post-93's thirteen later loads, every box over its calibre
  and load (`ammo_row`).
  preview43 (3.25.0, 2026-11-25): Post-93's A-91M 39 and A-91M 54 Prototype through `gun_pair`, as preview42:
  render_ad_guns.py `a91m` (GoM's AK-47 30 at our size, the handle's rail + Aimpoint) and `a91mproto` (the
  20-round SV-98 magazine, rail + Elcan), launcher leaves folded, `RIFLE_SCALE`; slots gun, gun, GoM's AK-47 30,
  the 20-round magazine, GoM's 7.62x39, 7.62x54 and 40mm boxes. Rebuild: `blender -b --factory-startup -P
  scripts/render_ad_guns.py -- <absolute dir> a91m a91mproto`, then `make_workshop_art.py --renders <dir>
  preview43`. Loot pages preview34 / 36 and the suppressor page preview41 were regenerated with it (the 39 takes
  the AK cans). Not yet on the Steam page.
  preview16 (2026-11-01) is the main mod's Glock 21, laid out like preview13: render_ad_guns.py `glock21` (bare, as in
  1993) over `glock21_fitted` (GoM's Beretta mount + PS1, TL light, .45 mount + P45), one scale and the bare gun's
  camera so they line up (`centre_on_assembled`; `assembled` specs take `upright` for guns modelled upside down),
  the UCP's view (left side, muzzle left after the mirror: the slide's "21 AUSTRIA" reads right), what sets it apart
  beside the bare gun, a slot row (gun, 13-round magazine, GoM's .45 box and the parts) and a line on Post-93's
  30-round magazine. Rebuild: render `glock21 glock21_fitted`, then `make_workshop_art.py preview16`. Not yet on the
  Steam page.
- Generators (run with python3 from the repo root; never hand-edit their outputs): `scripts/gen_scripts.py` (main mod
  items / models / recipes / names), `scripts/sound_model.py` (→ SoundTable.lua), `scripts/gen_handling_tooltips.py`
  (→ HandlingTooltips.lua: GoM's stock / bipod / selector / part / gun line fixes), `scripts/gen_round_tooltips.py`
  (→ RoundTooltips.lua: every round's lines from the profiles), `scripts/make_art.py`,
  `scripts/make_ammomaker_art.py`, `scripts/post93/gen_post93_ammo.py`, `scripts/post93/make_ammo_art.py`,
  `scripts/post93/gen_post93_guns.py` (needs `scripts/post93/mp7_points.json` / `p90_points.json` /
  `fiveseven_points.json` / `ucp_points.json` / `scarl_points.json` / `scarh_points.json` / `ump_points.json`),
  `scripts/check_refs.py` (every item / model / icon / mesh / texture / AnimSet clip name in both mods resolves
  against them, GoM, Gunworks, Ammo Maker, Hot Brass and vanilla, version and common folders),
  `scripts/scale_audit.py` + `scale_audit_report.py` (every gun's drawn size against its real one, "Gun scale"), and the model
  builders `scripts/post93/build_mp7.py`, `build_p90.py`, `build_fiveseven.py`, `build_ucp.py` (the others import
  build_mp7 as their library), their review renders `render_mp7.py` / `render_p90.py` / `render_fiveseven.py` /
  `render_ucp.py` (Blender) and sheets + icons `make_mp7_art.py` / `make_p90_art.py` / `make_fiveseven_art.py` /
  `make_ucp_art.py` (Pillow), and the same three for the SCARs (`build_scar.py`...) and the UMPs (`build_ump.py`,
  `render_ump.py`, `make_ump_art.py`); `trace_outline.py` traces a reference photo's outline. Main mod meshes:
  `scripts/build_sawn_stocks.py` (Blender: the stockless break-action bodies and the stock / barrel offcuts, from
  GoM's own FBX files; writes `scripts/sawn_offcuts.json`, read by gen_scripts.py), then `scripts/make_offcut_art.py`
  (Pillow: the offcut icons, cameras in `offcut_icon_cameras.json`, sheet `docs/sawn_offcuts_preview.png`);
  `scripts/build_mk9.py` (Blender: the Mk9 and its mount device with the Post-93 kit, and GoM's MP5 / MP5A2 `canon`
  measured into `scripts/smg9_points.json`), then `scripts/make_mk9_art.py` (their icons); `scripts/build_m249.py`,
  `render_m249.py`, `make_m249_art.py` (the M249, section "M249 Light Machine Gun"); `scripts/build_uzi.py`,
  `render_uzi.py`, `make_uzi_art.py` (the Uzis, section "Uzi family"); `scripts/build_aug.py`, `render_aug.py`,
  `make_aug_art.py` (the AUG A1, section "Steyr AUG A1"); Post-93's `scripts/post93/build_aug3.py`, `render_aug3.py`,
  `make_aug3_art.py` (the AUG A3, Para and HBAR, section "Steyr AUG A3, Para and HBAR"); `scripts/gom_data.py` (GoM's STANAG magazines,
  models and sight windows, read by both generators; section "Guns of Marz's November 2026 update, followed"); `scripts/build_rails.py` (our short Picatinny rails for
  the AUGs and Uzis, section "Picatinny rail upgrades": run it after changing build_aug.py `LEFT_RAIL` / `RIGHT_RAIL`
  or build_uzi.py `RAILS`, then the guns' builds for their points, then `gen_scripts.py`); `scripts/build_glock21.py`,
  `render_glock21.py`, `make_glock21_art.py` (the Glock 21, section "Glock 21"); `scripts/build_ppk.py`,
  `render_ppk.py`, `make_ppk_art.py` (the Walther PPK, section "Walther PPK"); `scripts/build_svu.py`, `render_svu.py`,
  `make_svu_art.py` (the SVU, section "SVU"); Post-93's `scripts/post93/build_sv98.py`, `build_sv99.py`, their
  render / art scripts (section "SV-98 and SV-99"); `scripts/build_rpk.py`, `render_rpk.py`, `make_rpk_art.py`
  (the RPK and RPK-74 from GoM's AKs, section "RPK and RPK-74"); `scripts/build_rpd.py`, `render_rpd.py`,
  `make_rpd_art.py` (the RPD, section "RPD"); Post-93's `scripts/post93/build_9a91.py`, `render_9a91.py`,
  `make_9a91_art.py` (the 9A-91 and VSK-94, section "9A-91 and VSK-94"); Post-93's
  `scripts/post93/build_vector.py`, `render_vector.py`, `make_vector_art.py` (the Vectors, section "KRISS Vector .45
  and 9mm"), `scripts/post93/build_vectorcrb.py` / `build_vectorsdp.py` (the Vector CRB and SDP, sections "Vector CRB" and
  "Vector SDP"); `scripts/post93/build_ps90.py`, `render_ps90.py`, `make_ps90_art.py` (section "PS90 Carbine"); `scripts/build_p90std.py`,
  `render_p90std.py`, `make_p90std_art.py` (the main mod's P90, section "P90 with its ring sight").

## Remodel pass (2026-12-22, not played)

Release work for 4.0.0 (user, 2026-12-22: "prep for a major release"; major = 4.0.0 was my reading): see TODO "Release work
for 4.0.0". Attachments had their own pass (below).

User: audit all guns against photos, 80 % like the photo is enough, model again what fails. Table of all 93, with the photo
used: `docs/model_audit.md`. 48 were modelled again with a new tool, `scripts/remodel/`; the other 45 stay (nine with a gap closed).

- `core.py` = the kit (`@gun(...)` specs: plates, rods, lathes, rails, painted lines and areas in real mm: +y muzzle, +z up,
  +x the gun's left), `paint.py` = colours and grain, `specs_*.py` = the guns. `py scripts/remodel/build_all.py [GUN...]`
  builds the ones named (or all) 4 at a time and keeps guns that share a file in one Blender. It starts from the meshes of
  commit `d5c17114` (`BASE`), so that commit must stay in the history.
- **Never rerun the old `build_*.py` / `build_sight_states.py` of a gun that has a spec: it writes the old model back.** The
  generators (`gen_scripts.py`, `gen_post93_guns.py`, `gen_p50_mk57.py`) are in step. HK416, HK417, P50, both Banshees,
  BIZON207 and VITYAZ now have a texture of their own.
- Attachment, hand and magazine points were not moved, but for the Kiparis' `muzzle` / `canon` (onto its real bore).
- Traps: a plate thinner than twice its bevel loses its face; an outline that runs back over itself gives a broken side; a
  node's `clear()` empties its shells in place, so copy one to keep it.
- `scripts/audit/render_guns.py` renders any gun as the game puts it together. `fit_audit.py` measures corners only: the
  AimRight on the P90 TR reads 2.8 off while it does clamp the short rail.
- **Icons: new models at the old icons' angle, pose and darkness** (user, 2026-12-22: "use the same angles as the old
  icons and the same states"; ones made from new side renders "look bad"). `py scripts/remodel/icons.py --write
  [--sheet DIR]` (~20 s) does all of them; never run an old `make_*_art.py` by hand for these, it gives the wrong texture
  and tone. A gun that gets a texture of its own goes into its `OWN_TEXTURE`.
- **A texture shared with a mesh that is not being remodelled must not be repainted**: the M7 and ASh-12 magazines used
  `M7_parts` / `ASH12_parts` and came out garbled (found 2026-12-22 through their icons); they have `M7_magazines` /
  `ASH12_magazines` (the 3.37.2 pictures) since.
- A search photo can be a 3D render sold as a photo (the first AUG one was): check the source.
- **Trigger and guard: a gap only where the real gun has it** (user, 2026-12-22, on the Uzi: "all your models have some gaps
  that I don't want ... Audit all the trigger guards and triggers", "not unless the real one is like that"). Never call a slit
  a real opening without looking at the photo. Both ends of a guard run into the part they are fixed to, the grip meets the
  guard's rear leg, the trigger hangs from the receiver. Before showing any gun: `py scripts/audit/close_ups.py OUT_DIR
  [GUN...]` (both sides, slits in magenta, sheets to look at). 31 modelled guns fixed in their specs; nine kept ones
  (BIZON, BIZON201, AN94, KEDR, PKM, AC556, PPSH41, RPK74, A91M) in `specs_kept.py`, which only moves vertices of the old
  mesh (`raw=True`: normals, UVs and texture stay), so the "no old build script" rule now holds for them too. Real
  spaces left alone: behind the Skorpion's magazine, the 9A-91's and VSK-94's catch.
- `build_all.py` builds every gun that shares a mesh file with a named one: naming only BIZON put the old BIZON207 and VITYAZ back.

### Attachments, the remodel (2026-12-22, not played)

`scripts/remodel/parts.py` (framework) runs `attach_muzzle.py` (every suppressor, muzzle device, mount and choke) and
`attach_other.py` (rails, the 9A-91's side mount, hard pads, butt pads, APS / RSh-12 stocks):
`blender -b --factory-startup -P scripts/remodel/parts.py -- [--out MEDIA_DIR] [REGEX of nodes]` (the `--` is needed; all
muzzle parts take ~3.5 min). These replace the shapes in build_muzzle_devices.py, build_mk9.py, build_rails.py and the
Post-93 can builders: don't run those again.
- **A run starts each FBX file from commit `BASE`** (core.BASE, e4ee8dd7), so a REGEX that takes only some of a file's
  parts puts the file's other parts back to the old models. Partial runs are for looking; end with the full file.
- Each part keeps the old one's box (`BOX` lines name those that leave it), so attachment points and stats stay.
- The TB / TC / TF / TS line starts 1.2 mm behind the muzzle point: flush with it a hairline showed on the M3.
- Pads and stocks keep their shape and get a new texture (`repaint=True`); `like=` nodes take the texture layout of
  their donor. Hard pads (AUG, HK, P90, UP1) use `HARDPADS.png`, leather ones keep `CHEEKPADS.png`.
- `fit_audit.py`'s gap is the distance to the nearest **vertex**: parts on the new rails read 0.1-0.5 because the teeth
  have fewer vertices, not because they float (their height is the old one's).
- Look at them with `scripts/audit/render_parts.py -- ABS_OUT_DIR [REGEX]` and `py scripts/audit/sheet.py`.

## Build 42.23 manual chambering vs Gunworks (parked, 2026-12-11; user: leave the Gunworks problems alone for now)

Traced in 42.23.0-RC4 (Steam build 27293642; decompile in the modding hub, `<hub>/42.23`), code reading only, nothing
played. 42.23 adds vanilla's own "chamber a round" (`shared/TimedActions/ISChamberRound.lua`): it takes one loose round
from the inventory (`RemoveOneOf(gun:getAmmoType():getItemKey())`) and sets `setRoundChambered(true)` without touching the
gun's ammo count, where `ISRackFirearm:rackBullet` takes the chamber round out of the gun's own tube or magazine
(`setCurrentAmmoCount(count - 1)`). So it is a "+1" top-off: a full tube plus one in the chamber. Offered by the
`CHAMBER_ROUND` key (unbound by default), the radial slice `CChamberRound` and the inventory option `onChamberRound`,
all gated by `HandWeapon.canChamberRound()` = has a chamber, none chambered, `getChamberRoundType()` not NONE (script key
`chamberRoundType`, set on seven vanilla guns: Pistol, Pistol2, Pistol3, AssaultRifle, AssaultRifle2, JS14_Rifle,
TrapperCarbine). And with no gate on the type: `ISReloadWeaponAction:perform` (~156, client) and `loadAmmo` (~256)
queue `ISChamberRound` instead of `ISRackFirearm` after a reload at Reloading >= 5 for an `isRackAfterShoot` gun when
its ammo is carried; below 5 the rack as before.

Two problems for Gunworks guns, both left for now (Gunworks / Guns of Marz to fix; a GoT stopgap was offered and not
taken):
- **Guns of Marz bolt, lever and pump guns** (bullet-fed, `RackAfterShoot = true`, no `chamberRoundType`: MOSIN, M24,
  M1903, REMINGTON_700, MODEL_70, W1894, M1895, W1887, W1873 and carbine, MOSSBERG_590, TRENCHGUN, REMINGTON_870) get
  the chamber step after a reload in multiplayer, at Reloading 5+, when that gun's script ammo is carried. Gunworks' `perform` wrapper calls vanilla's
  (ReloadAnimHooks.lua ~621-634); its own `loadAmmo` override queues only `ISRackFirearm` (CustomSystemHooks.lua
  ~568-650), so single player is not hit. The step plays no animation (`setActionAnim("")` for type NONE), adds the
  round without a `modData.AmmoList` entry, and Gunworks' rack rules (`vanillaQueuesRack`, Rules.lua ~465-477;
  `unwantedRacks`, ~596-600 / 645-650) expect the rack that never comes: an `unwantedRacks` mark set for it is never
  used up and later drops a real rack. The bolt-open flag a rack would clear may stay set (not traced to the end).
  Tien's Ammo Bags' Reload All on those guns is hit the same way (its notes, MagazineBag_Core.lua).
  The stopgap offered: wrap vanilla's `ISChamberRound:new` (not Gunworks) to return `ISRackFirearm:new(chr, gun)` for
  a gun with a `ReloadAnim.GetHandlerForGun` profile; those guns would then lose the +1 until Gunworks supports it.
  Not for vanilla's own rack-after-shot guns (shotgun, hunting rifle, MSRs): they lack a chamber animation but gain
  the real +1 round.
- **The seven vanilla guns above that Guns of Marz keeps on Gunworks ammo profiles** (ItemPatcher.lua ~17-24) now offer
  Chamber round in the radial, the inventory menu and on the key. It loads a loose round of the script ammo type with no
  AmmoList entry. A rack is no substitute (it feeds from the magazine). Needs Gunworks support, or Guns of Marz hiding the
  option for its guns.
- 42.23 renamed the vanilla sound `DesertEagleUnequip` to `DesertEagleUnEquip` (2026-12-14). GoM's Desert Eagle,
  Marz Vanilla Guns and our Desert Eagle Auto name the old one; `GoMFixes.lua` renames it in every item script at
  OnLoadMapZones on 42.23 only (`getUnequipSound` reads the script live). Scripts keep the old name for 42.22.
- Don't give GoT guns `chamberRoundType` until Gunworks supports `ISChamberRound` (same AmmoList bypass). The new 42.23
  script keys `AttachSound` / `DetachSound` / `ImpactSound` would give hotbar attach sounds, but an unknown key on 42.22
  lands in every item's `defaultModData` (42.22 Item.java ~2991-3005): only through `DoParam` when running on 42.23.

## Status and how to continue

See `TODO.md` (open work only; built features are taken as working once played). In short: both mods' code is written and syntax-checked; the Workshop item was last uploaded
2026-10-19 (with the sawn-off stocks, offcuts and sawn-off barrel stats), but nothing has been loaded in game. The Post-93
**MP7A1 and P90 TR assets are done**, both rebuilt from the user's photos (previews `docs/post93_mp7_preview.png`, `docs/post93_p90_preview.png` plus the
P90's `post93_p90_magazine.png`, `post93_p90_attachments.png`, `post93_p90_ammo.png`; the P90
was rebuilt from the user's photos and approved 2026-10-14). Each gun has: FBX `models_X/weapons/firearms/
GunsOfTienPost93_<GUN>.fbx` (nodes `<GUN>_BODY`, `<GUN>_BOLT`, MP7 also `MP7A1_STOCK` modelled deployed and `MP7A1_FOREGRIP` modelled folded),
magazines FBX `models_X/weapons/magazines/GunsOfTienPost93_<MP7|P90>_magazines.fbx` (nodes `46x30Magazine20/30/40_MP7`,
`57x28Magazine50_P90`), parts FBX `models_X/weapons/parts/GunsOfTienPost93_<MP7|P90>_parts.fbx` (`<MP7|P90>_Suppressor`,
`<MP7|P90>_Muzzle_Mount_Device`), textures `textures/weapons/GunsOfTienPost93/<node>.png` (gun 256 px atlas, others
128 px, RGB), icons `textures/item_GunsOfTienPost93_<name>.png` (32 px, GoM's icon cameras from
`mp7_icon_cameras.json`), points JSON (`<mp7|p90>_points.json`). Real sizes: MP7A1 415 / 638 mm, barrel 180 mm; P90 500
mm long, 181 mm tall with the TR rail; model = 0.72 × real. Rebuild order (Windows: `blender` = the path above):
`blender -b --factory-startup -P scripts/post93/build_p90.py` (~1 min), `blender -b --factory-startup -P
scripts/post93/render_p90.py -- DIR`, `py scripts/post93/make_p90_art.py --renders DIR`. Next: run `gen_post93_guns.py`,
check every reference resolves, make the P90 clips with TienInspectWeapon's pipeline, test.

## P90 reload animations (2026-10-15, approved from GIFs)

`scripts/post93/anim/p90_reload.py` (Blender; imports `~/Zomboid/Workshop/TienInspectWeapon/scripts/anim`, or
`$TIEN_ANIM`) builds `Bob_GunsOfTien_P90_{Unload,Load,Rack,AimRack}.x` (42 / 54 / 36 / 36 frames at 30 fps = the
Guns.lua durations 1.4 / 1.8 / 1.2 s), shipped in `42/media/anims_X/Bob/` and played by the `*P90TR_GoT.xml` AnimSets
(animId "P90TR"). Rebuild: `blender -b --factory-startup -P scripts/post93/anim/p90_reload.py -- "<game media>/anims_X/Bob"
"$(pwd -W)/tmp/anim/p90" [clips] --preview`, then TienInspectWeapon's `gif.py` / `sheet.py` on `tmp/anim/p90/prev_<clip>`
and its `xanim.py` on the `.x` before copying them in. Base pose vanilla `Bob_IdleHandgun`, second pose
`Bob_IdleAimHandgun`; the left hand's grips are vanilla's (`Bob_Reload_Handgun` frame 48 over the slide, frame 16's hand
orientation at the belt), anchored on contact points (`grip_on`: a template places the **wrist**, ~5 cm from the palm).
Staging: the gun across the chest, muzzle forward-left, top to the eyes, for the magazine (`MAG`); turned further left
so the charging handle faces the body, 5 cm closer, for the rack (`RACK`); hand reach 0.274 from the shoulder.
The unaimed rack (2026-10-26, user: "make it slower, or at least make it go back the same as when the right hand goes
back"): from the let-go (frame 26) the left arm and the gun go back together over frames 26-36, the arm's bones blended
from the let-go pose to the pistol idle's hanging arm with a smoothstep (`settle_left_arm`); the hand peaks at 3.6 cm a
frame (it used to drop to the side in 4 frames, 26-30, up to 10, then the gun came home in 6). It cannot be solved
onto the handle meanwhile: the gun coming home takes the handle out of reach and the rig flips the elbow (the build's
out-of-reach / elbow lines for that clip are about the replaced frames). The aimed rack is unchanged.
**Reloads must end on their idle's whole hold** (found 2026-10-26, the user on the P90 rack GIF's last frame: "the
P90 IS REVERSED"): a rig `Key` with `top=None` carries the previous key's top, so the P90 rack's last key (gun home,
`face` given) kept the racking place's top (up) and ended rolled half a turn about the barrel, top to the back, while
vanilla's pistol idle has it to the front: the node then blended into the idle with a half-turn snap (since
2026-10-15). The M249's reloads had the same `top=None` and ended 11 degrees off vanilla's rifle idle. Both now give
`top=rot_of(r.weapon0) @ Vector((0, 0, r.top_sign))`, as smg_reload.py's `idle` does; every reload of ours now starts
and ends exactly on its idle (0.0 degrees, 0.0 cm; scratch check: the gun against the chest at the clip's first /
last frame and the idle's frame 0).
- Found on the way: a reload with an animId whose clips are missing never ends (the insert waits for `loadFinished`).
  Our unload AnimSet `x_extends` the load one, so its events override in order: `unloadFinished` (Gunworks takes the
  magazine off and the unload ends) inherits `End`. Tried at 0.74, as the hand starts away (`<m_Time>Percentage</m_Time>`
  + `<m_TimePc>` overrides an inherited time); the user preferred `End` (2026-10-15). With `m_EarlyTransitionOut`
  (ours, GoM's and vanilla's reload nodes) `End` events fire when the clip **starts fading out**, the node's blend-out
  time (0.2 s here, x the speed) before its last frame (42.21 `LiveAnimNode.addMainTrack` / `AnimationTrack`: debug
  option `AllowEarlyTransitionOut`, default on without `-debug`), so the magazine leaves ~frame 36 of 42 while the
  hand still moves: what the user saw on GoM's M16 (its unload is vanilla's rifle load clip reversed, `End` with a
  0.2 s blend). A longer blend-out on the unload node alone would take it off earlier and fade longer. The
  load click (`playReloadSound` "load") is at 0.66, the press. AimRack transitions to `IdleHandgun` via
  `Bob_AimToIdle_Handgun`.
- **The magazine leaves the gun with the hand (user, 2026-10-15).** The gun's model only changes when the unload
  action ends (`unloadFinished`, End), so with Gunworks' `style = "none"` the magazine stayed on the gun while the hand
  carried it away. The P90 now uses Gunworks' `"attachments"` style (Guns.lua: `magItem` + `attachments.magPart` =
  the magazine, partType Clip): an AnimSet event `changeWeaponPart` "mag" detaches the magazine **part** for looks only
  and attaches a magazine to the character's reload location (`Bip01_Prop2`, the left hand's prop bone) without ending
  anything (`Visuals.handleWeaponPartAnimEvent`); in the insert the same event puts the part back and removes the prop,
  and the insert's start shows the prop. Ours fire at 0.38 of the unload (frame 16, the hand has the magazine) and 0.66
  of the load (frame 36, pressed home, with the click). `p90_reload.py` keys `Bip01_Prop2` (`key_prop2`): at the swap
  frame exactly where the magazine sits on the gun (the `magazine` point), rigidly in the left hand on the hand's side
  of the swap. The hand-held magazine itself is turned off (user, 2026-10-15: the magazine only leaves the gun and
  comes back): Guns.lua wraps `ReloadAnim.attachReloadMagazine` (shared table, looked up at call time by the handler
  and by `handleWeaponPartAnimEvent`) to skip the P90's handler; the Prop2 keys stay, so dropping the wrapper brings
  it back. Rejected on the way: recutting the clips so the unload ends as the magazine comes off (the action ends
  there and the character snapped out of the reload between the two clips), a mid-clip `unloadFinished`, and held or
  near-still beats in the motion (they read as pauses).
- Preview meshes: an FBX's raw Z is negated from game space (the `.x` weapons and GoM's FBX models agree in game
  space: pistols' top -Z, rifles' +Z), so the gun is drawn with Z flipped back. `pose.from_clip(xa, tick)` takes
  ticks (160 a frame).
- Known and accepted: the left hand stops ~3 cm short of the magazine's rear end, the right wrist is past its natural
  range in some frames, the butt grazes the right hip while the gun is at the chest.

## MP7A1 reference and model (from the user's photos, 2026-10-14)

The first MP7A1 was built from published dimensions only and was off (user: "the handle seems off, the mags seem off
too, the mags of MP7 aren't really straight"); laid over a photo it overlapped 73%. Rebuilt from the user's photos
in `docs/`: `mp7_2.png` (H&K's product photo, left side, muzzle right, stock collapsed, front grip folded, 20-round
magazine; traced into `scripts/post93/mp7_reference_outline.json`, 415 mm = 888 px), `mp7_1.png` (left side, stock
extended, ghosted 40-round magazine), `mp7_3/4.png` (renders of an MP7A1 model, right side). A fifth photo was a Kel-Tec in an
MP7-style chassis, not an MP7, and was deleted. Photo coordinates as for the P90 (L back from the
muzzle tip, H up from the lowest point), 186 mm tall with the sights up:
- Grip almost upright: front edge L 227-234, back L 284-290 with a palm swell, bottom H 3, into the receiver at H 91.6;
  vertical-rib panel L 238-283, H 12-80. Origin = its rear-top, L 289 / H 91.5 (game y = (289 - L) × 0.00072,
  z = (H - 91.5) × 0.00072).
- Trigger guard: a shallow loop L 176-234, bar at H 71-74; trigger blade L 203-228, H 78-101.
- Folded front grip L 74-180, H 71.5-104.5, round nose, three grooves, release button at L 101.5 / H 89.5.
- Lower receiver H 103.5-135 (front) / 91.6-135 (behind the grip), half width 19; upper H 135-166.5, half 15.5;
  slanted metal nose plate from L 58 / H 160 down to a small hand stop at L 41 / H 92; bore H 120; barrel collar and
  flash hider L 0-52 (hider L 0-36.5, r 7). `canon` = L 47.7.
- Picatinny rail L 85-375, crossbars to H 169.6 every 10 mm; flip-up front sight L 89-136, rear drum L 320-370, both
  to H 186; short side rails L 78-140 at H 120 (both sides); T charging handle L 376-394, H 148-165.
- Stock collapsed: butt plate L 385-414, H 36-148 (front face slanting back toward the bottom, two holes at L 397,
  H 46.5 / 55.5), rods at H 140 x ±10; travel 223 mm. The rods run forward to L 360, 25 mm into the receiver
  (its back face is L 385): ending at L 395 left a visible gap with the stock extended (user, 2026-10-15).
- Magazines (`build_mp7.build_magazine`): swept from the feed lips (L 257 / H 104); the 20-round ends at its base
  plate under the grip (H 0.5-5.5), the 30 / 40-round go on 48 / 96 mm. Since 2026-10-17 (the user's photos of H&K's
  30 and 40: "they still look straight on the top", "those are curved") every box magazine curves along its whole
  length on one radius (`BOX_RADIUS` 560 mm: 20 ~10, 30 ~15, 40 ~20 degrees) and is tilted back about its top
  (`BOX_TILT`) so the chord of its part inside the grip lies on the grip's axis (it bows ~2 mm there, the grip has ~13
  to spare); `box_local()` maps texels back to (along, across) for painting. The 30 / 40 carry their lower part
  (`SLEEVE` 50 / 86 mm, a third / 44 % of their length) in a wider polymer sleeve (+1.1 mm a side across, +2 mm front
  to back, a raised rim at its top) with a witness slot, the capacity, "MADE IN GERMANY" / "4.6X30" moulded and, on
  the 40, a round mark; the base plate under it. The drum's tower stays straight (`mag_frame`). The `magazine` point
  has no rotation. Rebuilding on the Mac changes the bytes (not the shapes) of every MP7 asset against the
  Windows-built ones, so after a magazine-only change restore the gun, parts and their textures and part icons from git.
- **60-round drum** `46x30Magazine60_MP7` (user, 2026-10-15; H&K made only 20 / 30 / 40): `build_drum()`, a feed
  tower like the 20-round body up into the grip and a 92 mm drum **facing front and back** (axis along the barrel,
  user: the side-facing Glock-style layout was wrong; 40 mm front to back, centre 4 mm forward of the magazine axis,
  top 1.5 mm under the grip), hub caps, a winding key on the front face, "60" on both faces.
  Weight 0.22 (GoM's MP5 60, since 2026-10-17; was 0.30), "MP7 60Rds Drum 4.6x30mm Magazine", 2% on found MP7s and not in the
  spawner's magazine list. Its icon uses a camera fitted on GoM's `item_9x19Magazine100_MP5` (`make_mp7_art.py
  --fit-drum`, kind "drum"; the other kinds keep their stored cameras).
- **No GoM muzzle devices** (user, 2026-10-15): GoM's `LR2_Compensator`, `LX_Flashhider` and `Trix42_Muzzlebreak`
  are AR rifle parts that neither real gun can take, so they are not allowed on the MP7 or P90 ("if they don't fit
  it, then we shouldn't add them"). Only our own suppressors go on the guns' mount devices.
- `slab()` (the filled-curve profile extrusion) now lives in build_mp7.py and build_p90.py calls it.
- **Held like a pistol since 2026-10-15 (user: "MP7 also needs to be pistol wielded like P90")**: the item block is
  `GUN_HANDGUN` (SwingAnim Handgun, WeaponReloadType handgun, one hand, handgun muzzle flash), AttachmentType stays
  Rifle (back slot, never a holster), and the model is exported upside down exactly as the P90's (body, bolt and stock
  nodes turned; points through `handgun_points()`: upright parts and magazines `rotate -180 0 -180`, canon /
  bolt_fired / stock_folded `0 0 0` because those meshes are turned with the gun, `world` `-0.025 0 0`, `rifle_back` /
  `rifle_back_bag` turning it upright on the back). Textures, magazines, parts and icons came out byte-identical
  (render_mp7.py / make_mp7_art.py turn it back for display, `handgun_hold` in `mp7_points.json`); in vanilla's pistol
  reload the gun sits in the hand muzzle up with the magazine out of the grip's bottom, as it should.

## MP7A1 front grip (2026-10-18)

User: "can't the MP7 take a foregrip? I think it should". The real MP7A1's front grip is integral and folds up
under the receiver; GoM's three foregrips need `Picatinny_Rail_Down`, which the MP7 does not have, so they stay off
it (the "if they don't fit it" rule). `build_mp7.py` builds the grip as its own node `MP7A1_FOREGRIP` (was part of
the body), modelled folded and baked alone (the body is baked without it, so neither the recess nor the grip's top
face carries the other's shadow when it is down). Unfolded = point `foregrip_deployed`: 90 degrees about X through
the hinge (photo L 90.8 / H 88, the centre of the round nose, the release button beside it), its free end at H -1.6,
level with the pistol grip. The engine draws a part at `offset + rotateXYZ . vertex` (42.21
`ModelInstanceRenderData.makeAttachmentTransform`: `translation(offset).rotateXYZ(radians).scale`, JOML, game
space), so offset = hinge - R . hinge; upright the turn is +90, and in the turned (handgun) model -90 (a half turn
about Y flips a turn about X), written that way because `turned()` keeps a given rotate. Which end hinges is from
memory of photos of the unfolded gun (the grip hangs just behind the nose's hand stop), not from a photo in `docs/`.
Parts `MP7A1_Integrated_Foregrip_Folded / _Deployed` (part type `ForegripIntegrated`, `CannotBeRemoved`), folded
required at spawn. (Since 2026-11-23 the fold is Gunworks' swap pair, `DynamicAttachment.RegisterPair`, and
everything below about our own fold action, menu and icons is history: section "Guns of Marz's November 2026 update,
followed". Since 2026-10-27 the fold code below lived in the main mod, `shared/GunsOfTien/Foregrip.lua` with
`Foregrip.Register(gun, { folded, deployed, foldDesc, unfoldDesc })` and `client/GunsOfTien/ForegripMenu.lua`, icons
`ui/GunsOfTien_Radial_*Foregrip.png`, for the AUG A1 too; Post-93's Foregrip.lua only registers the MP7A1: a second
copy would have redefined the global `ISFoldForegripGoT` bound to one mod's gun list.) The fitted part is the state:
`shared/GunsOfTienPost93/Foregrip.lua` swaps them with Gunworks'
`FoldingStock.SwapStockAttachment` (a plain part swap by part type) and `StatsFactory.ReapplyAllModifiers`; Gunworks'
`FoldingStock` itself cannot serve a second fold on one gun (one entry per gun type, state in
`modData.StockFolded`). Its timed action `ISFoldForegripGoT` copies `ISFoldStock` (swap in `complete`,
`CallSyncHandWeaponFields`); `client/GunsOfTienPost93/ForegripMenu.lua` offers "Fold / Unfold Foregrip" in the gun's
context menu and the firearm radial (icons `ui/GunsOfTienPost93_Radial_*Foregrip.png`,
`scripts/post93/make_foregrip_radial.py`, Gunworks' palette). Unfolded stats = GoM's Stub Foregrip (AimingTime x0.8,
Crit and Hit Chance x1.15 through CustomStatsAttachments, spread x0.85 through `RegisterSpreadPartModifier`). The
MP7 is held like a pistol, so the left hand stays at the pistol grip; the grip shows and gives its stats only.
The trigger guard was only its bottom bar, its open front end hidden by the folded grip (user: "it needs to
close"); `GUARD_OUT / GUARD_IN` now start with a front post up into the receiver, leaning forward ~12 degrees along
the grip's rear (user: "close with a slant and not a 90 degree angle"; measured on their muzzle-left side
photo). The trigger blade's top was traced ending at H 101.5, 2 mm under the receiver, so it floated (user: "trigger looks
detached"); `TRIGGER` now runs up to H 106.5, inside the receiver, on both MP7s.
A rebuild on Windows changed only the UV packing of the unchanged magazines and muzzle parts (same shapes and
triangle counts), so their FBX, textures and icons were restored from git, as after a magazine-only change.

## MP7A2 (2026-10-18)

User: "let's add MP7A2 as well". The real A2 (introduced about 2014) is the A1 with a rail handguard in place of the
folding grip: Picatinny rails at 3, 6 and 9 o'clock, the bottom one for a vertical grip or hand stop (Wikipedia,
Army Recognition on Lithuania's 2024 order; IMFDB refused the fetch). Choices (user): names "MP7A1 Submachine Gun" /
"MP7A2 Submachine Gun" (item IDs unchanged, parts and magazines stay "MP7 ..."), GoM's three foregrips on the
bottom rail, spawns as GoM does its MP5 series (one alternative whose gun slot lists `{ MP7A1, MP7A2 }`, picked at
random; same magazines and box). Built from the user's left-side render of an MP7A2 (muzzle left, stock extended;
not a photo, not kept in the repo), scaled 6.81 px/mm by the muzzle tip (L 0) and the receiver's rear face (L 385);
its hand stop (L 44 / H 91), bore and grip bottom land within 2-3 mm of the A1 photo's, so everything else stays the
A1's. `build_mp7.py` `build_body(a2=True)`: `A2_LOWER` (no grip lug), the handguard (`A2_HG_PLATE` side plates L
66.5-173, H 101-128.5, 1.5 mm proud of the receiver; `A2_HG_BOTTOM` under it to H 91.8, sloped front L 66.5 / H 100.5
to L 75 / H 91.8; "metal" material so it reads apart from the receiver, as on the render), side rails L 88-159 at H
118 (seven crossbars), bottom rail L 91-168 (teeth to H 89.5), cap screws painted at L 72.5 / 166.5, H 118; the A1's
short side rails left out; calibre marking moved behind the handguard (L 178.5), "MP7A2" on the right. Own FBX
`GunsOfTienPost93_MP7A2.fbx` (node `MP7A2_BODY`) and texture `MP7A2.png`; bolt and stock are the A1's models
(`MP7A1_BOLT` / `MP7A1_STOCK`, A1 atlas), so the A2 item names them in its ModelWeaponPart lines. Points
`mp7a2_points.json` (`points(bounds, a2=True)`): the A1's, side rails moved, plus `rail_down` (GoM's
Picatinny_Rail_Down spans z -0.0055..0.0011 from it) and `foregrip` (the MP5's sits 0.003 above its rail's bottom;
ours at L 118, the rail's forward third). Parts: it reuses the A1's integrated top / side rail parts, so GoM's optics,
lights and lasers need no new rule; `MP7A2_Integrated_Rail_Down` (PartType RailDown, like GoM's G36C's) is added to
the foregrips' any-of rule (`RequiredAttachment.RegisterRequired` merges into GoM's own) and their MountOn.
Spawn parts: the A1's minus the folding grip, plus GoM's foregrips at its MP5 chances (Stub / MKC 10, MK2 5). Reload
handler registered once per gun (animId "MP7A1" for both: `pointMagPart` rewrites each handler's spec). The two
icons differ only by the handguard at 32 px.

## MP7A1 reload (2026-10-15; removed 2026-10-26)

Removed on 2026-10-26 (the MP7s play the compact stance's reloads; nothing played these): the six `*MP7A1_GoT.xml`,
`Bob_GunsOfTien_MP7_Unload.x` and `scripts/post93/anim/mp7_reload.py` (in git history). What they were: the MP7's
magazine goes up into the pistol grip, so it reloads like vanilla's pistols: AnimSets `*MP7A1_GoT.xml`
(animId "MP7A1", player and player-vehicle) play vanilla `Bob_Reload_Handgun_Load` (46 frames, 1.5 s), for the unload
the same reversed but baked into a forward clip `anims_X/Bob/Bob_GunsOfTien_MP7_Unload.x`
(`scripts/post93/anim/mp7_reload.py`, plain Python: key times mirrored, everything else vanilla's), and vanilla
`Bob_Reload_Handgun_Rack` (40 frames) with GoM's / Hot Brass's rack events (`RackHandgun_HB.xml`: rack sound 0.18,
rackStart 0.37, ejectCasing 0.50, rackEnd 0.57; rackBullet made explicit at 0.50). Durations in Guns.lua = the clip
lengths (1.5 / 1.5 / 1.33).
- Chosen over GoM's `handgun2` clips (its MP5K / TEC9 reload, made for a magazine ahead of the grip): measured with the
  MP7 on Bip01_Prop1, vanilla's left palm gets to 0.047 from the magazine base, GoM's to 0.074. GoM's
  `Bob_Reload_Handgun2*.X` store **matrix keys** (AnimationKey type 4, 16 floats, row-major like FrameTransformMatrix)
  at 5555 ticks/s, which TienInspectWeapon's `xanim.read` skips (the clip reads as one frame); converting them is
  `mat4_to_srt(to_colmajor(m16))` per key, times x 4800 / 5555.
- Magazine behaviour as the P90's (attachments style, no magazine in the hand): `changeWeaponPart` "mag" at 0.15 of
  the unload (the left hand leaves the grip at frame ~7) and 0.85 of the load (it reaches the grip at frame ~38, with
  the load click). Baked forward rather than `m_AnimReverse` so those percentages count along the motion seen.
- Gunworks' magazine part spec has one item type, and `detachWeaponPartSpec` / `attachWeaponPartSpec` only take off
  / put on that type. The MP7 has three magazines, so Guns.lua wraps `ReloadAnim.handleWeaponPartAnimEvent` and
  `setWeaponAttachmentState` (looked up on the shared table at call time) to set the MP7 spec's `itemType` to
  `ReloadAnim.resolveReloadMagItem(action, handler)` first: the magazine being inserted (`action.magazine`), the one
  on the gun when the eject started (`_actualMagType`, Gunworks' AnimationsHooks), or the gun's saved MagazineType.

## P90 TR reference and model (from the user's photos, 2026-10-14)

The first P90 model (smooth, generic, one boxy opening) was rejected: "does not look like a P90 TR". The rebuild is
measured from the user's photos of a P90 TR (right side muzzle left, right side from ahead, left side from behind; a
licensed replica, serial 2509A0126 not reproduced). The right-side outline was traced on its white background (OpenCV,
Douglas-Peucker 1.5 px) into `scripts/post93/p90_reference_outline.json`, real mm with L = back from the muzzle tip and
H = up from the lowest point (500 mm = 1709 px). The gun is **181 mm tall** with the TR rail (an earlier eyeball
estimate said 214). Every profile in `build_p90.py` is written in those (L, H) coordinates:
- Muzzle: flash hider L 0-28.5 (r 10.4), knurled ring L 28.5-38.5 (r 11.7), collar to the receiver face at L 43; bore
  H 99.8. `canon` = L 43.
- Lower frame (polymer, one profile with two holes, half width 23.5, rounded edges): front hand stop L 43-63 down to H
  37, trigger loop to the bottom (H 0) with a finger tab at L 165-171, notch under the grip column at H 37 (L 173-188),
  belly flat at H 1 from L 255 to 300, slanting up to the butt. Thumbhole L 230-298, H 37-82. Seam under the
  receiver at H 93.
- **Trigger and grips** (remodelled 2026-11-03 for every P90 body; user: "they look wrong", with a photo of a real
  lower: "the left side part has that whole trigger thing. it's the trigger"). Read on a 1 mm grid over the Commons
  P90 Standard photo (section "P90 with its ring sight"): the opening is a round loop L 120.7-161.7, H 41-80 with a
  notch at its top front (L 131, H 71); behind it the **trigger**, a wide blade whose rear arc closes the loop and
  whose side fills a recess to L 181, H 51-82.5 (darker in the photo). Under it the rotary fire selector (FN: a dial
  under the trigger, S / 1 / A, worked from either side) shows a ribbed paddle on both sides, L 150.3-177.8, H
  45.6-51.2, ribbed L 153.5-164.5, its front end crossing the loop's lower rear corner. Built in build_p90.py
  (`LOOP_REAR`, `TRIGGER_HOLE` = loop + recess cut through the frame, `TRIGGER` blade 2 mm under the frame faces,
  `SELECTOR` 0.8 mm proud, `build_trigger(b)`, which build_ps90.py and build_p90std.py call too; material `grip`,
  blade painted x 0.66, paddle not). The recess top stays at H 82.5: the frame's 5 mm round-over needs a web over 10
  mm to the seam at H 93. **Stippled grips** (the user's photo; the Commons one is smooth): `STIPPLE` polygons, about 6
  mm in from the edges, on the loop under and ahead of the opening and under the thumbhole with the column's foot,
  both sides, screws keep a smooth 4.6 mm ring (painted: x 0.86 plus 0.9 mm value-noise dots). Workbench's STUDIO
  specular hides the frame's texture in pure side views; check with `show_specular_highlight = False`.
- Butt (half 27.5): L 352/369-500, H 22-140, butt plate seam L 489, mid seam H 93; FN monogram panel L 320-359, H 36-74
  on both sides; receiver band (polymer, half 25) L 205-356, H 84-118 with the raised "FN HERSTAL BELGIUM" panel L
  227-303, H 99-108 (right side only); magazine catch housing L 314-342, H 104-118; release tab L 344-360, H 119-134.
- TR metal upper (half 25.5, chamfered): receiver band L 42.5-205 from H 93, front column to L 78.5, rail block to H 176
  (front face slanting from L 42 at H 142 to L 60 at H 176), hoop arching down behind the magazine L 175-215; magazine
  window L 78.5-176 (H 118.5 up to the block's slanted underside H 142-155); slot L 164-197, H 163-171. Picatinny rail
  on top L 57-198, 14 crossbars from L 60.3 every 9.92 mm (photo; the standard is 10.0), top H 181. Side accessory
  bosses (T-shaped, hex screw) at L 71-95, H 150-172. Charging handles (bolt node, both sides) L 69-86.5, H 94.5-112,
  side tracks L 88-205, H 105.5-110.5.
- Magazine L 79.5-350.5, H 118.5-141.8, half 23: smoky brown body L 88-322 between grey end caps; rounds lie across it
  in two rows (H 124.5 / 135.5, pitch 9.6), tips seen on the right, case heads on the left.
- Origin = rear-top of the grip column, L 237 / H 80: game y = (237 - L) × 0.00072, z = (H - 80) × 0.00072 (bore z
  0.0143, muzzle y 0.1706, butt y -0.1894). The firing hand holds the column, thumb through the thumbhole.
- **Held like a pistol, so exported upside down.** Every GoM gun with `SwingAnim = Handgun` (pistols, MP5K, TEC9,
  MAC10; all `AttachmentType = Holster`, `WeaponReloadType = handgun`, `RunAnim = Run_Weapon2`, no TwoHandWeapon) is
  modelled turned 180° about the bore axis (game x → -x, z → -z: grip up, +X = the gun's right) around the same
  rear-top-of-grip origin; parts modelled upright sit at points with `rotate = -180 0 -180` (MP5K rail_up / scope),
  the muzzle keeps `-90 0 -180`, canon `0 0 0`, `world` = `-0.025 0 0` / `0 0 0` (MP5K, TEC9, MAC10). `build_p90.py`
  models and bakes upright and turns body + bolt at export (`turned()` for the points; `TURN`, `turned()` and
  `handgun_points()` live in build_mp7.py, which does the same for the MP7 since 2026-10-15); the magazine and part meshes
  stay upright. `render_p90.py` / `make_p90_art.py` turn everything back for display (`handgun_hold` in
  `p90_points.json` `_extras`). Its reload clips are made for the pistol stance (below). It stays
  `AttachmentType = Rifle` (vanilla's Back slot: locations "Rifle On Back" / "Rifle On Back with Bag", body points
  `rifle_back` / `rifle_back_bag`, shared/NPCs/AttachedLocations.lua); an attached item's own model attachment of the
  same name is applied too, so the P90's `rifle_back` / `rifle_back_bag` = `rotate -180 0 -180` hang it upright.
  Checked in game 2026-10-15 (MP7 and P90 hang upright and muzzle-down like a rifle). Engine (42.21
  `AnimatedModel$AnimatedModelInstanceRenderData.transformToParent`): parent bone · the body's attachment named by the
  location · the item model's attachment of that **same name** · mesh node transform; the item model is the weapon's
  `StaticModel`, else its `WeaponSprite` (`HandWeapon.getStaticModel`). So modded slots with their own location names
  (Plysken Attachments Reborn's per-bag `<Bag>_rifle` points) got no turn and showed the upside-down model. Since
  2026-10-30 `client/GunsOfTien/SlotTurns.lua` adds them at run time (user: "make it dynamic"; sandbox
  `ModdedSlotsUpright`, default on): points grouped by the
  AttachmentType that reaches them in `ISHotbarAttachDefinition`; one of our model scripts with an attachment for one
  point of a group gets a copy for each other point of it (MP7s / P90 `rifle_back` → every rifle slot, sawn-offs
  `holster_right` → every holster slot; the Mini / Micro Uzi, Five-seveN, UCP have none, holster points being made
  for upside-down pistols). `ModelInstance.getAttachmentById` reads the script live, so added attachments apply at once;
  Tien's Attachment Positions clones them onto its `@ns` points. An upright `StaticModel` would fix every slot but also changes the floor
  model (`WorldItemAtlas` uses it for weapons).
- Ejection port underneath L 262-296. Rails are cosmetic: optics / lights / lasers mount through the hidden
  `P90TR_Integrated_Rail_*` parts (Guns.lua), placed by `scope` / `rail_up` / `rail_*` / `light_left` / `laser_right`.
- GoM look: flat chamfered hard-surface parts (body 2,784 tris; GoM MP5 4,045, FAMAS 3,682), texture with flat
  panels, light AO and bright edges (GoM's black guns: texture median ~40 sRGB); the silhouette overlaps the traced
  outline by 98.7% (the preview's outline panel).
- Blender: a filled 2D curve with `extrude = half - bevel`, `bevel_depth = bevel`, `offset = -bevel` keeps the
  silhouette exactly on the drawn outline and cuts holes cleanly (how every profile with holes is built).
  `bmesh.from_mesh` appends to a non-empty bmesh but **not at the end of the index order**: find the new elements by
  set difference, never by index (doing it by index rotated earlier boxes into the wrong axes).

## FN Five-seveN (2026-10-16)

Guns of Marz names a Five-seveN (`"MarzGuns.FIVESEVEN": "5.7x28mm Five-SeveN"` in its ItemName.json) and ships
nothing else; the user chose to reuse that name ("let's reuse it, enable it in our mod and add missing stuff"), so the
Post-93 mod defines `item FIVESEVEN` in GoM's module (`scripts/GunsOfTienPost93/items_fiveseven.txt`, written by
`gen_post93_guns.py`) and GoM's translation names it; everything it uses is ours. If GoM ever ships its own
`item FIVESEVEN`, ours (loaded after GoM) replaces it whole, but GoM's Lua registrations for it would then meet our
parts. Features follow GoM's pistols ("match the features of what GoM has"); design table in docs/post93_design.md.
- **Reference**: a public-domain U.S. ATF side photo of an FNH USA Five-seveN, right side, muzzle right
  (commons.wikimedia.org/wiki/File:FN_Five_Seven.jpg, kept as docs/fiveseven_atf.jpg). Traced on its white background
  (flood fill from the border, Moore boundary, Douglas-Peucker 1.5 px; the scratch tracer was plain Python + numpy)
  into `scripts/post93/fiveseven_reference_outline.json`, scaled to FN's 208 mm (the photo's height then reads
  141 mm against FN's 137: lens or how FN measures). The trigger opening is cleaned by hand there (the trace ran round
  the trigger). Profiles in `build_fiveseven.py` are in that photo's (L, H) mm; silhouette overlap 96.0%.
- **GoM's pistol conventions** (measured on its Glock 17 / M92FS / USP, 2026-10-16): 0.72 scale (Glock 0.145 units
  = 202 mm), modelled upside down (+Z = bottom, +X = right), origin in the web of the grip under the beavertail
  (Glock: 12 mm behind its frame at that height, bore 47 mm above; ours L 197 / H 87, bore 45 above). Nodes
  `<GUN>_BODY` + `<GUN>_SLIDE`, the slide drawn through `MarzGuns.Slide_Lock` / `Slide_Fired` at points `slide_Lock`
  (absent: origin) / `slide_fired` (offset = slide travel: Glock 32 mm, ours 31) and swapped per shot by
  `Animations.RegisterWeaponWithAnimatedParts(gun, { SingleAttachment = { open = "MarzGuns.Slide_Fired", locked =
  "MarzGuns.Slide_Lock" }, cycleTicks = 5 })`. Magazine meshes sit in the gun's own space (the Glock has no
  `magazine` point, so `magazine magazine` draws them at the origin), floor pose `world` rotate 90 0 -90. Points:
  muzzle (-90 0 -180), world (-0.009 0.062 0, every pistol), rail_up (Beretta_Mount: 61 mm behind the muzzle, 11.4
  under the slide top), scope (pistol sights PL4 / PM2 / PS1: 13 mm behind and 24 mm above rail_up), underbarrel
  (lights / lasers PJ-3, PX1, TR-1, LP, TL: on the rail's underside), canon (= the muzzle, bore height); all rotate
  0 0 0, because GoM's pistol parts are modelled upside down too. Pistol sights need `Beretta_Mount` or `Colt_Mount`
  (GoM's AttachmentsRequiredParts.lua, per part, not per gun); spawn entries "part:chance:BM" fit the mount with the
  sight. No ReloadAnims entry (Gunworks' default handgun reload) and no RPM entry for GoM's semi-automatic pistols.
  Police pistols: `MarzGuns.Zombie_Police_Handgun_Spawner` (M92FS, Glock: gun, 4 magazines, 4 boxes),
  `Zombie_SWAT_Handgun_Spawner`.
- GoM's pistol `Muzzle_Mount_Device` mesh is about as big as its suppressors (r 0.0136 / 0.0157 x 0.082 units raw),
  but its node is scaled 0.5 and the game draws it at half that (found 2026-12-01, "Muzzle parts must show"), so the
  M&P suppressor (r 0.0090) covers it, not the other way round as first noted here. Ours: the P90's mount device (a 0.0089-radius sleeve, MountOn P90 + Five-seveN)
  is drawn at the Five-seveN's `canon` too (`ModelWeaponPart` picks the model per gun), with the Five-seveN's own
  `FIVESEVEN_Suppressor` (built by build_fiveseven.py in the gun's upside-down space, origin at `canon`; its collar,
  r 13.8 mm, covers the mount; CustomStats, RequiredAttachment on the shared mount, tooltip and suppressor spawner as
  the SP90's). Real world, as far as known: the SP90 fastens to the P90's own flash hider; Gemtech's can for the
  Five-seveN was a separate model (SFN-57) on a threaded barrel. Its size here (33 x 170 mm) is approximate.
  "Everything pistol-related" (user, 2026-10-16), matched by relation to GoM's items: on the Five-seveN the shared mount
  device item is drawn with the model `FIVESEVEN_Muzzle_Mount_Device` (the barrel's threaded end 15 mm out of the slide
  with a knurled adapter, inside the SFN-57's collar) instead of the P90's clamp; the SFN-57 weighs 0.8 (GoM's pistol
  cans 0.8-1.2 regardless of size; its P45, the same size, is 0.8) and its icon uses a camera fitted on GoM's
  M&P_Suppressor icon (`pistol_suppressor` in fiveseven_icon_cameras.json).
- **Weights follow GoM's (user, 2026-10-17: "use the GoM standard or values with our stuff too")**: suppressors
  0.8-1.2 whatever their size, matched by size (Rotex-II and SFN-57 0.8 as the P45, SP90 0.9 as the NDR), every mount
  device 0.5; magazines as GoM's (MP7 20 / 30 / 40 / 60 drum = 0.08 / 0.18 / 0.2 / 0.22 after the MP5's 20 / 30 / 60,
  P90 50 = 0.25 as GoM's 50-60 round pistol-calibre ones; pistol 20-round 0.05, the Five-seveN's extended 30 and the
  UCP's drum 0.2 as GoM's extended / drum pistol magazines); guns by GoM's weight against real (its SMGs ~0.78 of
  their kilograms: MP7 1.5, P90 2.0; its USP / M92FS ~1.0: Five-seveN 0.6, UCP 0.85).
- **Icons**: make_mp7_art.py's coarse camera grid fitted GoM's Glock icon to a twisted twin (error 110);
  `make_fiveseven_art.py` seeds the local search with side views (yaw 90 / 270, pitch 0 / 180, every 15 degrees of
  roll): Glock error 52, Glock magazine 29 (was 65). Cameras in `fiveseven_icon_cameras.json`.
- GoM bugs seen on the way (not ours to fix): its Glock magazine's script names icon `9x19Magazine17_GLOCK17` and
  texture `.../9x19Magazine17_GLOCK17`, but the files are `item_9x19Magazine17_GLOCK.png` and
  `9x19Magazine17_Glock.png`. The main mod's `sound_model.py` had no row for GoM's `GLOCK17`; added 2026-10-17 (4.49", 114 / 33).
- **Handedness of the review renders** (found 2026-10-16): the render scripts use game space as Blender world space,
  but game space is left-handed (+X = the gun's left with +Y forward and +Z up; Assimp MAKE_LEFT_HANDED), while
  Blender's own FBX import (world = raw x, -raw z, raw y: a mirror of game-as-world) shows the gun as authored and as
  the game shows it (vanilla text on world items is not mirrored in game). So every render_mp7 / render_p90 view is
  the mirror image of the game: a "right side" render has the muzzle on the left, and text painted to read right in
  those renders reads backwards in game. Seen directly: the P90 suppressor's "5.7X28" reads backwards in the
  Five-seveN sheet, which flips every render to the game's view. render_fiveseven.py / make_fiveseven_art.py do that
  flip; the Five-seveN's markings use the game's orientation (right side = -X upright, reads toward the muzzle,
  u = -L; left side u = +L). The MP7's and P90's painted text (`text_mask` with u = -L on the MP7's left, u = +L on
  the P90's right, the suppressors' calibre) read backwards in game: **fixed 2026-10-17** in build_mp7.py and
  build_p90.py (left side u = +L, right side u = -L, the suppressors' text along -y so it reads from the gun's left,
  the MP7 drum's "60" toward -X on its rear face), MP7 and P90 rebuilt. Which side each one-sided feature belongs on
  (the P90's "FN HERSTAL BELGIUM" panel, the MP7's markings) was not re-checked: the photos they were matched to are
  not in this repo and were labelled by the mirrored renders ("right side, muzzle left"); check in game against a
  photo before moving any. render_mp7 / render_p90 still do not flip their views (their sheets are mirrored).

## FN SCAR-L and SCAR-H (2026-10-20)

- Builder `scripts/post93/build_scar.py` (both guns, the shared stock, the SCAR-H's magazines and muzzle parts; the
  MP7 kit's slab / lathe / picatinny / bake helpers, with `kit.K` and `kit.MATS` replaced), review renders
  `render_scar.py` (Blender, its own copy of render_ucp.py's helpers: importing render_ucp runs its main()), icons
  and sheet `make_scar_art.py --renders DIR` (`docs/post93_scar_preview.png`). Rebuild: `blender -b --factory-startup
  -P scripts/post93/build_scar.py` (~1 min at the default 1024 bake), `render_scar.py -- DIR`, `make_scar_art.py
  --renders DIR`, then `gen_post93_guns.py` and `check_refs.py`.
- **Rifles at 0.65 of real size** (`K = 0.00065`), not the 0.72 of the MP7 / P90 / pistols: GoM draws its rifles at
  0.61-0.67 (M4A1 0.63, G36 0.61, FAL 0.67 of their real overall lengths), its SMGs and pistols at ~0.72. At 0.65
  GoM's own STANAG magazine mesh matches the replica photo's magazine within 2 mm (depth and length), so the SCAR-L
  just hangs GoM's STANAGs at its `magazine` point (feed lips, photo L 363, H 163).
- **Photo scale from the rails**: both photos scaled by their Picatinny crossbar pitch (MIL-STD-1913, 10.0 mm), found
  by autocorrelating the top edge's row profile along the rail (SCAR-H 18.14 px / 10 mm, SCAR-L 14.90). The SCAR-H
  then measures 1031.5 mm (TPR 20": 1040-1085 published), the SCAR-L replica 789 mm (real CQC ~787 extended).
  The replica photo is turned ~0.66 degrees (rails slope 4.6 mm over 400 mm): `fix_l()` straightens every SCAR-L
  point (H += 0.0115 x (L - 300)) and make_scar_art.py does the same to the traced outline. Silhouette IoU against the
  traced outlines (from the receiver's front; the SCAR-H to just behind the grip, as its photo has the TPRS stock):
  SCAR-L 94.1 %, SCAR-H 95.2 %, the rest being the folded rear sights, the untraced trigger opening and the
  SCAR-L's lengthened barrel (+97 mm ahead of the gas block, CQC 10" to STD 13.8").
- **One stock node for two guns, folded by a rotation**: `SCAR_STOCK` (in the parts FBX, its own 128 texture) is
  modelled deployed with its origin at the hinge (its front face on the bore axis); each gun's `stock` point puts it
  there, and `stock_folded` = the same offset + 2 x the hinge pin's x (on the right, -X) with rotate (0, 0, 180): a
  half turn about Z through the pin (the engine draws a part at offset + rotateXYZ . vertex), so the stock lies
  along the right side, butt forward, as FN's does. GoM instead ships two stock meshes (G36_STOCK_FOLDED /
  _DEPLOYED) or slides one (M4A1 `stock_folded` offset only).
- GoM's bipods (`Bipod_Deployed / _Folded`, a `DA.RegisterPair`) mount on its M4A1 / G36 / FAL... through
  `Picatinny_Rail_Down` (or the G36C's rail) at a `bipod` point 0.0006 under the rail's bottom (its FAL); both SCARs
  take them on their integral bottom rail. GoM's M4A1 has no reload animation entry (Gunworks' default rifle reload);
  its FAL uses `animId = "fal_rifle"` ("FAL" before GoM's 2026-10-23 update; the SCAR-H kept the old id until
  2026-10-27, so its insert matched no node, played a hand raise and never seated the magazine), AA12 / BAR
  `"left_handle_load"`, which both SCARs use since 2026-10-30 (see "Which side GoM's racks reach"). GoM's STANAG magazines are one Gunworks magazine profile, "STANAG".
- GoM's FAL magazine icon is blue-grey: the light fitted on it (gains up to 1.9 on blue) washed the tan SCAR-H
  magazines out, so their icons use that camera with the MP7's magazine light (fitted on GoM's MP5 magazine).
- Not in the photos and drawn from FN's layout: the right side (ejection port, ambidextrous selector), the charging
  handle on the left (reversible on the real gun; the SCAR-H photo has it left), the stock's position marks and latch.
- SCAR-H suppressor in real life (searched 2026-10-20): FN made none for the SCAR, and no source ties a can to the
  Mk 17. SureFire's FA762SS (first pick, from memory) is the Marines' M40A5 can; its SOCOM762-RC is the 7.62 can
  USSOCOM adopted (2017 Family of Muzzle Brake Suppressors, sources tie it to the Mk 13): the user chose that one.
- SCAR-H magazines in real life: FN only made 10 and 20 rounds. The 50-round drum (user, 2026-10-20) is ProMag's
  DRM-A41 for the SCAR 17S, modelled as a single drum facing front and back (its axis along the barrel, like the
  MP7's; the user corrected a first build facing the sides), winding knob on the front face; its icon uses the MP7 drum's camera with the MP7 magazine light (the drum light washed it out too).

## H&K UMP45 and UMP9 (2026-10-22)

- Builder `scripts/post93/build_ump.py` (one body and charging handle for both guns, the shared stock, the four
  magazines; the MP7 kit's slab / lathe / picatinny / bake helpers, `kit.K` 0.00072 and `kit.MATS` replaced), review
  renders `render_ump.py`, icons and sheet `make_ump_art.py --renders DIR` (`docs/post93_ump_preview.png`). Rebuild:
  `blender -b --factory-startup -P scripts/post93/build_ump.py` (~2 min at the default 1024 bake), `render_ump.py --
  DIR`, `make_ump_art.py --renders DIR`, then `gen_post93_guns.py` and `check_refs.py`. On the Mac, Python has no numpy:
  `pip3 install --target <scratch>/py numpy` and `PYTHONPATH` it for trace_outline.py / make_*_art.py (`python3 -I`
  ignores PYTHONPATH and user site packages, so run them without it).
- **Both guns are one mesh** (`UMP_BODY`, `UMP_BOLT` in `GunsOfTienPost93_UMP.fbx`, `UMP_STOCK` in the parts file) and
  one `ump_points.json`; the bake is done once and painted twice (`UMP9.png`, `UMP45.png`: only the markings differ),
  and the model scripts `UMP9` / `UMP45` point at the same node with their own texture. `UMP_BOLT`'s model uses
  `UMP9.png` (its texels are the same in both).
- **Photo scale from the rail**: H&K's UMP9 photo (1280 px) measured 18.13 px per 10 mm crossbar on its top rail
  (autocorrelation of the top edge's row profile over L 212-355, as for the SCARs), giving 695 mm with the stock
  deployed against H&K's published 690. The second reference, a third-party render of a UMP .45 (right side), has
  rail crossbars 36 px apart, which would make the gun 501 mm long: its proportions are an artist's and were used only
  for where the right-side features are (stock hinge, ejection port).
- The UMP9's curved 30-round magazine was fitted to the photo's front and rear edges (grid search: top at L 234 /
  H 192, rake 16 degrees under the receiver curving to 36 at its base, 42 mm deep, within 1 mm RMS); the .45
  magazines are straight at 18 degrees, 44 mm deep, with no published drawing. `mag_local()` maps texels back to (along
  the axis, across it) for both shapes.
- Review renders: Workbench's specular highlight lifted the black polymer so that painted dark details (port, slots)
  vanished (body 44 and port 15 sRGB both rendered ~65); `render_ump.py` turns `show_specular_highlight` off. The
  tan SCARs never showed it.
- `canon` (UMP45 only uses it) = the barrel collar's front face, `CANON_L` 21.5 mm behind the muzzle (0.0155 units;
  GoM's MAC-10 has its canon 0.0173 behind its muzzle, its M1911 0.0034). GoM's `Muzzle_Mount_Device` mesh runs from
  its origin to +0.0824 (r up to 0.0157) raw, drawn at half that (its node's scaling 0.5, found 2026-12-01),
  `P45_Suppressor` to +0.1303 (r 0.0137), both along +Y from canon; checked in
  a review render (which drew the mount at its raw size) (render_ad_guns.py specs with GoM's two parts at canon). Added to ump_points.json by hand with the
  value build_ump.py now writes, so the FBX was not rebuilt.
- Since the 2026-10-26 resize (K 0.000603) the UMP45 draws GoM's P45 and `Muzzle_Mount_Device` at GoM's size, ~19%
  large for the gun (the UMP9's Mk9 goes through `_GoT` models); the SCAR-L's MKI is ~3-5% large. Both left as they
  are (user, 2026-10-27: "no change").
- Not in the photo and drawn from H&K's layout: the right side's ejection port over the magazine well, the stock's
  hinge knuckles on the receiver's right rear (the stock folds about them to the right, `stock_folded` as the SCARs'),
  the selector's two-round burst mark, the calibre markings.

## AWC Mk9 SMG suppressor (2026-10-22)

- Files: `scripts/build_mk9.py` (~20 s; `GunsOfTien_SMG9_parts.fbx` with `Mk9_Suppressor` and
  `SMG9_Muzzle_Mount_Device`, 128 px textures in `textures/weapons/GunsOfTien/`, `scripts/smg9_points.json`),
  `scripts/make_mk9_art.py` (icons, the MP7's suppressor / mount cameras), `gen_scripts.py smg_suppressor()`
  (`items_suppressors.txt`, `models_suppressors.txt`, names), `shared/GunsOfTien/Suppressors.lua` (stats, mount rule,
  GoM's guns' point and lines), `server/GunsOfTien/Loot.lua`, the tooltip lines in `client/GunsOfTien/Tooltips.lua`;
  Post-93 adds the UMP9 (`appendMountOn` in Guns.lua, its own ModelWeaponPart lines from gen_post93_guns.py, its
  tooltip line). Display names "Mk9 Suppressor (9mm SMGs)" and "9x19mm SMG Family Muzzle Mounting Device" (GoM's
  pattern; the mount merged into GoM's renamed 9mm one on 2026-11-23, "Muzzle parts audit"); weights 1.2 / 0.5 (GoM's biggest cans / every mount); stats GoM's 9mm cans' (sound ×0.3, damage ×0.9, no
  flash) plus Aiming Time ×1.1 (GoM's deployed bipod / LR4X: 24 oz on a 12" tube at the muzzle); since 2026-11-23
  no aiming penalty (GoM's 9mm cans' stats), on every 9mm gun ("9mm cans unified").
- **The MP5SD stays the better quiet gun** (user, 2026-10-22: "make it so that MP5SD is better than the MP5 with
  silencer option"): before, the MP5 + Mk9 was 28 / 8 against the SD's 33 / 9 and hit harder (0.9-1.44 against
  0.8-1.3), so the SD lost on everything but weight. Now sound_model.py drops the SD's supersonic crack (ported barrel,
  -5 dB: 23 / 7; an add-on can on a plain MP5 keeps the crack), and the Mk9 slows aiming ×1.1. The SD: quieter,
  2.1 against 2.0 + 1.2 + 0.5, quicker to bring up; the suppressed MP5: harder hits, 30 against 25 range (the SD's
  slower bullets, as GoM has them). With the 147gr subsonic round (sound ×0.7 on both) the order stays. The earlier
  "MP5SD subsonic rule" the user dropped (2026-10-14) is another thing: rounds fired from the SD treated as subsonic
  ammo (damage too); only its sound changed here. GoM's SD damage (0.8-1.3, ×0.8 of the MP5) already is the slower
  bullet.
- The 147gr subsonic round works in the SD like in any gun (user, 2026-10-24: "I don't know why we made MP5 SD not
  work with subsonic"): sound ×0.7, damage ×0.85. A layer `GunsOfTien_SubsonicInMP5SD` (2026-10-22) used to put the
  SD's sound back with that round, since its ×0.7 stands for the crack the SD's sound already leaves out; it was
  removed. Result (SD at the user's 25 / 6 since 2026-10-24): SD 25 / 6 plain, 17 / 4 with the 147gr; MP5 + Mk9 28 / 8 plain, 18-19 / 5 with the 147gr (Gunworks
  stores whole numbers, and which of its suppressor and ammo layers runs first is unconfirmed).
- Built at GoM's SMG scale (K 0.00072, 0.72 of real size): the can 304.8 x 50.8 mm (0.2195 x r 0.0183 units) with a
  knurled three-lug coupler at the rear and "AWC MK9" painted along the left; the mount is Tim Bixler's adapter, a
  threaded cap with wrench flats and a sleeve with three lugs, 30 mm long, over the barrel. Both start at `canon`.
- **GoM's MP5 and MP5A2 have no `canon` point**, and a second `model MP5 { ... }` block from our scripts would reset
  GoM's mesh and texture (model scripts carry ResetExisting, ZomboidFixesB42 CLAUDE.md). Suppressors.lua adds the point
  at run time, `ModelAttachment.new("canon")` + `getOffset():set` + `ModelScript:addAttachment` on
  `ScriptManager.instance:getModelScript("MarzGuns.MP5")` (42.21 jar: ModelAttachment and ModelScript are exposed,
  ModelScript has `addAttachment` / `getAttachmentById`), at every OnGameBoot and OnInitGlobalModData, and appends the
  guns' ModelWeaponPart lines with `Item.DoParam` (once per script object, as Lasers.lua). Not yet seen in game.
  build_mk9.py measures the point: the front face of the front sight housing (largest y of the body's vertices more
  than 0.0105 off the bore axis, behind the barrel tip) on GoM's muzzle z: MP5 y 0.2796 (barrel tip 42.5 mm full
  size ahead), MP5A2 y 0.2811 (35.6 mm). GoM's MP5K model has an unused `canon` point of its own.
- Real-gun checks (2026-10-22): H&K's three-lug mount dates from about 1966 and was made for flash hiders and blank
  adapters; the first three-lug suppressor adapter in the US was Tim Bixler's (Knight's / AWC, patented 1988). The
  plain MP5K has a flush end cap; the MP5K-N (Navy) has lugs and a 1/2x32 thread. The Mk9 fits MP5s by three lugs or
  thread (specify when ordering), Uzis in place of the barrel nut, MACs on their threads. The pre-1994 TEC-9 had a
  threaded barrel for a suppressor or barrel extension (one of the 1994 ban's pistol features). Shorter SMG cans
  offered and declined: AWC MK9A (10"), Gemtech MK9K (about 7-9", Gemtech founded 1993), AWC Tac-9 (no size found),
  and the KAC / H&K Navy can (7.75" x 1.375", direct thread only, so not for three-lug barrels).

## M249 Light Machine Gun (2026-10-22)

- Files: `scripts/build_m249.py` (Blender, ~2 min: `GunsOfTien_M249.fbx` M249_BODY / M249_COVER / M249_BIPOD_FOLDED /
  _DEPLOYED, `GunsOfTien_M249_box.fbx` the box + belt rounds 556x45_M249_1..9, textures M249.png 256 and
  556x45Box200_M249.png 128, `scripts/m249_points.json`), `scripts/render_m249.py -- DIR` (Blender review renders),
  `scripts/make_m249_art.py [--fit] [--renders DIR]` (icons, `docs/m249_preview.png`; cameras in
  `m249_icon_cameras.json`, fitted on GoM's M60 icons; the box uses the MP7 magazine's camera and light, the M60 box
  fit laid it on its side and turned it yellow), `gen_scripts.py m249()` (items_m249.txt, models_m249.txt,
  fixing_m249.txt, names; run from gen_scripts.py's main because that rebuilds ItemName / Tooltip.json),
  `shared/GunsOfTien/M249.lua`, `client/GunsOfTien/M249Tooltips.lua`, the loot in `server/GunsOfTien/Loot.lua`, Hot
  Brass in `server/GunsOfTien/HotBrass.lua`, AnimSets `AnimSets/player(-vehicle)/actions/*M249_GoT.xml`.
- **Reference**: the USAF's public-domain "M249 Automatic Rifle" photo (Commons File:M249_Automatic_Rifle.jpg, kept
  as docs/m249_usaf.jpg). It shows the **right** side (the cocking handle; muzzle right), not the left as the research
  first said. Its bore slopes 13.0 degrees: the photo was turned 13 degrees clockwise (barrel top level within 1-2
  px over 400 px), traced with trace_outline.py (threshold 225, eps 2) and scaled to FM 23-14's 1038 mm (3.817 px/mm):
  `scripts/m249_reference_outline.json` (its photo_px refer to the turned crop, not kept). Bore H 321, origin (grip
  meets the trigger housing) L 707 / H 251. The box size: FN's (below); 112 x 88 x 165, then 100 x 88 x 168, had
  been read off the 1985 and 1989 photos against the gun. 2026-12-03 (user: "M249 200 round mag looks like this", the
  1985 photo): the box was a sharp block with the 1989 photo's stencil; now a plain moulded can, corners rounded 14
  mm (`rrect` prism along Z, bevel 5), darker OD (62, 70, 54), a faint moulded panel rim on the sides. Then
  (the same photo again; "it goes from the center and it's just not one side"): the box under the gun (top middle
  10 mm left of centre, was 33) and 20 mm lower (H 250: the photo shows ~95 mm of belt above it), the belt rising
  straight from its left edge (x 50, clear of the STANAG well's corner at x 45 / H 281) into the tray, the mouth
  painted there. Then "That's not how the 200 round box mag looks": FN's own size is 8.9 x 7.4 x 4.3 in
  (Shiner Tactical's listing), and the 1985 photo zoomed shows the near face is the box's left END (narrow, tall,
  corners round), so the box runs ACROSS the gun as the PKM's: 109 along it, 188 tall, 226 across, centred (top
  middle x 0, H 250), its end corners rounded 12 mm (a rounded profile in Y-Z run across X), the dovetail rail under
  the gun's centre, the belt's mouth on the top at x 43-57. Then "The mag locks from the bottom in the center of
  the mag": first its middle under the magazine well (x 25); the user: "That's not the center". Now centred under
  the gun (top middle x 0, H 255), a lock tab in the middle of its top (box x -10..4, 20 tall) up to the receiver's
  bottom (H 274.5) in place of the rail, clear of the well's lowest corner (x 4 / H 274); the mouth at x 43-57. Then
  "Just move the box hole": the painted mouth ran along the box's middle while the rounds lie further forward; now
  it runs under the rounds; then "Make the hole smaller": a slot just round them (x 46-54, L ROUND_HEAD_L - 1 .. - 55). The carrying handle (user's photo, "Our model is wrong"):
  was a flat arm with a pivot tube on the shield and a thin ringed grip. Then "Ours is still wrong" with a right
  side photo and FN's M249S from the right (read against the whole gun, 0.81 px a mm): a round rod (x HANDLE_X -16: the gun's RIGHT; first +14, then 0; the user's top view and m_018 / m_021 / c_013 in references/m249 show its lug beside the barrel on the right at the shield's rear, the handle folding down on that side)
  from its lug at the shield's rear (L 440-462) forward just over the shield to L 405, straight up 35 mm, bent back
  into the ridged grip (four finger ridges, r 12-14, HANDLE_GRIP L 407 / H 396 to L 490 / H 425, rising 19 degrees to
  the rear) ending in a rounded knob (r 15.5); `carry_handle` point on the grip's middle. Checked side by side with
  the FN photo (tmp/review/m249/handle_cmp.png). Belt states: render_m249.py writes
  `M249_belt9/5/4/2/1.png` and render_2026_12_guns.py `pkm_belt9/5/4/2/1.png` (user: "We need to know how it looks
  like when it only has 5 bullets, or 4, or 2 or even 1"): the rounds nearest the feed stay last, so a short belt
  hangs from the feed with its tail clear of the box; with 1-2 left the rounds sit in the tray under the cover.
- Drawn at 0.65 (GoM's rifles; its STANAGs then fit, and GoM's M60 is 0.615 of its real length). The feed cover is one
  node with its origin at its front hinge: points `cover` / `cover_open` (rotate -70 about X lifts the rear). STANAGs
  hang at `magazine` (feed lips L 535 / H 290, 12 mm left of centre) with rotate 0 -45 0, slanting down to the gun's
  left (+X) as the real well does (checked in a front render); a slanted sleeve in the body is the well. The box is
  drawn at `box` (its top middle, 33 mm left of centre) and lies on its side on the floor (floor_point, like the
  offcuts). The belt rounds and both bipods are modelled in the gun's space (points at the origin, GoM's M60 way);
  round 1 sits in the tray under the cover, 9 at the box's mouth.
- Gunworks facts used: one magazine profile per gun but any items in it, insertion checks no type; the nine belt parts
  are GoM's own `MarzGuns.Bullet_1..9` (PartType Animated1..9) drawn with our models through the gun's
  ModelWeaponPart lines, and `Animations.CheckStates` shows them by ammo count whatever the Clip is (M249.lua takes
  them off with a STANAG fitted); `FireModePossibilities = Auto` with `rpm = { 750, 1000 }` should list two Auto
  entries (GoM's BAR does it, untested with Auto alone); gwSetPart markers are read only by Gunworks' "none" style,
  so M249.lua hands the M249's to `ReloadAnim.handleGwSetPartAnimEvent` from the attachments style's
  `handleWeaponPartAnimEvent`, and `partState.ensure = { cover closed }` closes it after a reload; ReapplyAllModifiers
  is not run on a magazine swap, so the STANAG jam layer is refreshed from the per-shot `Ammo.AmmoProfileSetter`
  (only called while the gun has an AmmoList).
- Reload clips: `scripts/anim/m249_reload.py` (TienInspectWeapon's rig, base Bob_IdleRifle, aim Bob_IdleAimRifle;
  left-hand templates: vanilla's handgun reload over the slide turned a half turn about the barrel for a rifle's
  top +Z, its rifle load's magazine hold), 72 / 96 / 45 / 45 frames = M249.lua's durations 2.4 / 3.2 / 1.5. The
  cover events are written by the script (`-- --animsets`: `cover_events` from LIFT / PRESS, both AnimSet folders);
  the other events' percentages (SWAP, the load click at CLOSE) are by hand: change both together. No `x_extends`
  except the aimed rack (P90 lesson: inherited events are overridden by position). The box shows on Bip01_Prop2
  (Gunworks' reload magazine, kept for the M249, unlike the P90), keyed in the hand from / up to the swap; a STANAG
  fed with the same clips sits in the hand at the box's offset.
- They are the belt-fed family's reload, kept for the LMGs still to come rather than GoM's M60 one (user,
  2026-10-29). Reworked the same day (user: the left elbow flips; then "fix these problems" for the rest):
  - Elbow flip: on the cover the left elbow rose level with the shoulder and the rig hopped between that and a low
    one, 11-18 cm in a frame (the wrist cost was flat between them); the rack held it up at the swing limit. The
    hand's turn about the barrel was the cause: over the top it is the slide grip turned a further 60 degrees towards
    the gun's left (`OVER_TURN`), under the receiver the magazine hold as it is, palm up (`RACK_TURN`, was a half
    turn). `steer_elbows` builds a clip twice when an elbow's swing jumps more than 12 degrees between frames, the
    second time with `swivel_hint` along an eased path. Measure with the elbow's **position** per frame, not the swing
    angle: the swing is about a reference that flips when the arm points along the pole, so a -80 to +76 step can be
    a real 18 cm jump or nothing.
  - The cover swings 10 degrees a frame (parts `M249_Feed_Cover_10..60`, M249.lua's gotFeedCover, local to the
    reloading game; open / shut stay gwSetPart): the hand presses the latch, lifts the rear to 30 degrees and lets
    the cover go on alone, and rides it all the way down when shutting. Before, the cover snapped between shut and
    open and the hand lifted 30 degrees of a cover still drawn shut.
  - Wrists, measured on the same rig against vanilla's 17 Bob_Reload_* clips: every frame of all four clips is within
    their range (left twist at most 100 on the cover, vanilla's shotgun loads 142-152). The rig's own limit (80) is
    vanilla's 99th percentile over all clips, so over-the-top work always reads past it; a palm-down-on-top hand
    needs 100-130 on this rig (searched: turn x spin about the palm, gun cant and place; a sideways yaw cleared it
    only by standing the hand on its edge). Unload's elbows reach their own swing in 8 frames (`RAMP`; over the
    whole clip the forearm twisted 130-143 while still near the idle's elbow); the racks and the load bring the gun
    home while the hand returns to the handguard (both at 38 / 84; hand on the handguard with the gun still canted
    bent the wrist 55-63).
  - AimRack: the left hand holds the aim clip's own place on the handguard (`r.support_aux`; the idle's put it 6 cm
    off and bent the wrist 40 more), the right hand's grip blends from the aim clip's to the idle's and back
    (`aim_grip`, AIM_GRIP; the rig's single idle grip turned the hand 67 degrees at the aim, wrist 100-130), and the
    arms blend into the aim clip's at the ends (`aim_ends`), so both ends are vanilla's aim arms exactly (the whole
    body 1.9 cm off it, the rig keeping the idle's hips).
  - Left as it was: the right wrist under the gun in Unload / Load bends 42 (vanilla's reloads 36, its all-clip
    limit 50); Unload's first frames, where the hand comes from the hip (support 0), are not on any mark.
- Sound 180 / 51 is written in the item (sound_model.py's model: 5.56 from 18.3", +0.38 dB on the M16A2's 20"); the
  main mod's SoundTable.lua is for GoM's guns only.

## Belt links (2026-10-22)

- Sandbox `BeltLinks` ("Belt-Fed Guns Need Links", default on; a player asked for an off switch, 2026-11-02): read
  once per world load at OnInitGlobalModData into `BeltLinks.enabled`; off, `linkForBox` answers nil (so filling,
  unloading, firing and racking all act as with any magazine), the six link recipes get `OnAddToMenu = False`, Loot.lua
  adds no link boxes (kits, M60 kits, army storage) and M249Tooltips.lua drops the "Takes one ... Link" lines (set at
  OnGameStart). The link items stay defined, so links in old saves load.
- Design: docs/design.md 4e (user's choices: none lost, found and crafted, M249 and GoM's M60, fired links thrown
  out like Hot Brass casings; 2026-10-31: "copy the behaviour of the casings", so a fired link rides along with each
  casing the casing mods place, no rules of our own). Files: `shared/GunsOfTien/BeltLinks.lua` (fill / unload
  wrappers; at OnInitGlobalModData, server / single player only, wrappers on the casing mods' server-folder
  functions, each looked up at call time and guarded against a second world load: Hot Brass alone = `spawnCasing`
  (fired) and `rackCasing(.., true)` (live round racked out) note the gun's link, and the `addCasing` /
  `addCasingToVehicle` they reach place it right after the casing (own launch values, the casing's `ignoreDespawn`,
  the same seat); Ammo Maker = the link is the shot's `dropExtraData` extra item: our OnClientCommand handler (shared
  folder, so before Ammo Maker's server-folder one) notes the gun of `ammomaker returnCasingsOnAttack`, and the
  wrapped `ammoMakerGetDropExtraDataItemType` answers its link when a belt box is fitted (the table itself is keyed
  by gun type, which would also give links from the M249's STANAGs); `doSpawnCasing` swaps in our launch values for
  a link Ammo Maker throws through Hot Brass; `ammoMakerItemCleanUpAddModData` sends links to our list; a "Link"
  family added to Hot Brass's `CasingImpactSoundParams` + `RegisterItemSound`), `server/GunsOfTien/BeltLinks.lua`
  (Ammo Maker's clean-up for links: its own removal builds `"ammomaker." .. getType()`, so it never removes anything
  else and keeps such entries for good when the square holds other items; ours removes one link of the type after
  `DroppedCasingsLifetime` hours, every ten in-game minutes, and notes nothing while it is 0). The old client shot
  counter and server batch thrower (`GunsOfTien` / `beltLinks`) are gone: both casing mods already send one command
  per shot, so a cheating client can farm links exactly as it can farm their casings. `scripts/make_link_sounds.py` (Blender's
  numpy + `aud` write Ogg Vorbis; 36 synthesised landing sounds (six a surface, noise-driven resonant modes: pure sines stacked in a burst sounded like a chime, user 2026-10-22), events in sounds_links.txt; each link 3 dB under Hot
  Brass's casing on the same surface, user 2026-10-22). Hot Brass 42.15 flies every casing on every nearby client
  (the server's `spawnCasingVisual` goes to all) but plays its landing sound only on the shooter's game, on the
  shooter's emitter (`getPlayer():getEmitter():playSound`, Client.lua ~33-58; a client's character emitter also
  sends a PlaySoundPacket, so others hear it too, at the shooter). Links use that same
  path unchanged (user, 2026-10-22: "use the hot brass way"; a local landing-point emitter,
  `getWorld():getFreeEmitter(x, y, z)`, was tried and removed), `scripts/build_links.py` (after the user's photos of M27 links, 2026-10-22: a wide loop round one round with
  a stamped hole, and round the next a pair of narrow loops, one at each end of the wide loop, so the gap between them
  is the wide loop's length (where the next link's wide loop sits); S-bends join them, small rounded tabs end the
  narrow loops; two earlier guesses were wrong) (links and link boxes, `links_bounds.json`), icons in
  make_m249_art.py, `gen_scripts.py belt_links()` (items_links / models_links / recipes_links, names, tooltips),
  loot in `server/GunsOfTien/Loot.lua` (a link box group added to GoM's own M60 kits, taken out again on reload).
- Engine facts (42.21): `OnWeaponSwingHitPoint` fires on the shooter's game for every shot (vanilla's `onShoot`),
  but on a dedicated server only from the hit packet (`zombie/network/fields/hit/Player`, once per shot ID and only
  for `hitCount` > 0), so a missed shot never reaches the server's event (hence links ride on the casing mods' own
  per-shot commands: Hot Brass's client sends `spawnCasing` at OnWeaponSwing, Ammo Maker's at
  OnPlayerAttackFinished). Gunworks' magazine loading (`ISLoadBulletsInMagazine:animEvent` InsertBullet) and unloading
  (`ISUnloadBulletsFromMagazine:animEvent` RemoveBullet) change the magazine where `not isClient()`; the wrappers
  compare the count before and after there. `isLoadFinished` returning true ends the load cleanly (Gunworks checks it
  before every round), so "no link left" is put there. `ItemContainer.getFirstType` takes a full type (compareType).
  Racking (bug reported 2026-10-22: neither the round nor the link came out): Hot Brass (PermanentCasings) replaces
  `ISRackFirearm:removeBullet` (no round into the inventory, `emptyRack = false`) and throws the live round at the
  rack's `ejectCasing` only when `not emptyRack` (an MP client falls back to `hadRoundChambered`), so `rackBullet`
  must come before `ejectCasing` in the rack AnimSet: Hot Brass's own XMLs list it first; RackM249_GoT.xml had them
  at the same time the other way round, so in single player the round vanished. The link follows the round
  (2026-10-31): Hot Brass (no Ammo Maker) replaces `rackBullet` with a no-op at OnInitGlobalModData, so the old
  `rackBullet` wrapper never ran with Hot Brass alone. Now a `removeBullet` wrapper made at file load (outside
  Gunworks' own, which picks the round from AmmoList) gives the link to the inventory: vanilla calls `removeBullet`
  only for a live round, and Hot Brass's replacement (re-made at every OnInitGlobalModData) calls the earlier one
  only when the round goes to the inventory (Ammo Maker on, Persistent Casings off, `isManuallyRemoveSpentRounds`).
  When Hot Brass throws the round instead, it is `rackCasing(player, gun, true)` from its
  `removeRoundFromChamber`, and the link follows it like a fired casing (also with Persistent Casings off, where the
  round flies for show beside the one put in the inventory: the link does both too). Hot Brass gives
  `ignoreDespawn` priority over Persistent Casings and puts a seated shooter's casing in the seat whatever the
  option. Checked with lupa against mocks with the casing mods' call structure for every mod combination, both
  options, a seated shooter and STANAG magazines (2026-10-31), not yet in game.
  Our shared files load after Gunworks' (mod order), so the wrappers sit on top of its own.

## Uzi family (2026-10-23)

- Files: `scripts/build_uzi.py` (Blender, ~2 min: `GunsOfTien_UZI.fbx` UZI_BODY / UZI_BOLT / UZI_STOCK_FOLDED /
  _DEPLOYED, `GunsOfTien_MINIUZI.fbx` and `GunsOfTien_MICROUZI.fbx` <GUN>_BODY / _BOLT / _STOCK,
  `GunsOfTien_UZI_magazines.fbx` 9x19Magazine20/25/32/40/50_UZI, a 256 atlas per gun, 128 per magazine,
  `scripts/uzi_points.json`), `scripts/render_uzi.py -- DIR` (Blender review renders, the Mini / Micro turned upright),
  `scripts/make_uzi_art.py [--renders DIR]` (icons with Post-93's MP7 gun / magazine cameras, sheet
  `docs/uzi_preview.png`), `gen_scripts.py uzi()` (items_uzi.txt, models_uzi.txt, fixing_uzi.txt, names; the Uzis are
  in `SMG9_GUNS`, the Mk9 parts' MountOn), `shared/GunsOfTien/Uzi.lua`, `client/GunsOfTien/UziTooltips.lua`, loot in
  `server/GunsOfTien/Loot.lua`, Hot Brass in `server/GunsOfTien/HotBrass.lua`, AnimSets
  `AnimSets/player(-vehicle)/actions/*UziGrip_GoT.xml` and `anims_X/Bob/Bob_GunsOfTien_Uzi_Unload.x`. Rebuild: build,
  render, art, then `gen_scripts.py` and `check_refs.py`.
- **References** (none in the repo; kept in `references/uzi`, gitignored): the Uzi from the Commons photo "Uzi of the
  israeli armed forces" (Uziel Galishto, CC BY-SA 3.0; left side, stock folded, Action Arms markings), scaled to IMI's
  470 mm folded; the user's two angled Uzi photos cannot be traced. The Mini from the user's side photo (stock
  deployed) at the published 600 mm (its folded length then comes out at the published 360; scaling it by the
  magazine instead gave 571). The Micro from the user's side photo (stock folded, butt hanging under the barrel) scaled
  by its magazine, the same IMI part as in the Uzi photo (83 px = 32.9 mm there): 257 mm (published 250 to 282). The
  user's sixth photo is an IMI Uzi Pistol (semi-auto, no stock), used only for the receiver's look. Traced with
  `post93/trace_outline.py`; silhouette IoU against the traces 0.92 / 0.92 / 0.91 (the traced outline fills the
  trigger-guard openings).
- The three photos disagree by up to ~15 mm on the height under the receiver (bore to trigger-guard bottom: Uzi 67,
  Mini 56), so each gun keeps its own photo's proportions; only the magazines are shared. Every gun's `magazine` point
  (straight down, no rake: the Uzi grip is upright) puts the 20-round's base 22 mm under its own grip as all three
  photos show; magazines are 118 mm from lips to base for 20, +4.8 mm a round (25 142, 32 175.6, 40 214, 50 262).
- Mini and Micro are pistol-held: built and baked upright, turned at export (`kit.turned`, the magazine `TURN`, world
  -0.025 0 0 as GoM's MP5K / MAC-10). Their stock is one node modelled deployed with its origin at a vertical hinge
  pin on the receiver's right rear; `stock_folded` = the same offset with rotate 0 0 180 (a half turn about Z
  commutes with the turn about Y, so the rotate stays in the turned model). The Micro's deployed shape is its photo's
  folded stock mirrored about the pin (L' = 500 - L). The Uzi's stock folds down and under (not a single rotation),
  so it is two in-place nodes drawn at the origin, GoM's MAC-10 way (its lines name a `stock` point the model lacks).
- `canon` = the barrel nut's front face (Uzi L 64, Mini 40, Micro 38): the 9x19mm SMG mount device and the Mk9 start
  there (the real Mk9 replaced the nut; the mount device stands in for that adapter). The Mk9's own coupler collar
  shows as a short cylinder in front of the nut, as on the MP5.
- Loot: the police SMG spawner gets the Uzi only, because GoM's `gunOnBackSWAT` hangs that spawner's gun on SWAT
  zombies' backs, no place for a holstered Mini; GoM's crime spawner (user, 2026-10-23, "as long as it is the GoM
  way": a kit in GoM's own spawner, no loot insertion of ours) the Uzi only too, for the same reason
  (`gunOnBackCrime`, the bandits' melee-or-gun back lists).
- Not traced: the right side (ejection port painted over the magazine well, as on the left's stamped recess), the
  selector's A / R / S letters (painted, positions read off the photos' grip-top lever), the Uzi's deployed stock
  (from IMI's 640 mm: struts straight back from the hinge to a butt plate at L 612-640).

## Steyr TMP (2026-11-11)

- **What** (user, 2026-11-11; design docs/design.md 4m): `GunsOfTien.TMP` "TMP Machine Pistol", main mod (made
  1992-2001). Held like a pistol and holstered as the Mini Uzi (model turned at export, AttachmentType Holster, GoM's
  "handgun2" reload), Auto / Single at 900 rpm (spread 0.2 / 2.4), its own profile "9x19mm TMP" with
  `9x19Magazine15_TMP` / `30_TMP` only ("TMP 15Rds 9x19mm Magazine"; user: no 20), the main mod's 9x19mm SMG mount
  device + Mk9 at `canon` (in `SMG9_GUNS`), no stock. GoM's optional rails (user, 2026-11-12): `TMP_RAIL_UP` flat on
  the top between the sights (L 80-200, red dots as the Uzi), `TMP_RAIL_LEFT` / `_RIGHT` on the upper's faces ahead
  of the ejection port (L 62-104; build_tmp.py TOP_RAIL / SIDE_RAIL, build_rails.py), lights left, lasers right;
  render_tmp.py's TMP_rails_* views; fit_audit flags nothing. Stats beside the Micro / Mini Uzi (gen_scripts.py
  `TMP_STATS`), sound 110 / 31 from sound_model.py's formula (9mm from 5.1"). Loot: one kit in GoM's
  `World_Short_SMG_Spawner` beside the Uzis' (6 magazines, 6 boxes); found guns the 30 at 30 %, the 15 at 20 %, the
  mount device at 5 %. Hot Brass: the Micro Uzi's numbers.
- **Reference**: Commons "Steyr TMP 9mmPara 001.jpg" (Spectrums, public domain; the left side, muzzle left, a 30-round
  magazine, already cut out on white; references/steyr_tmp), traced with post93/trace_outline.py `--length 282
  --muzzle left --threshold 225` into `scripts/tmp_reference_outline.json` (3.656 px/mm; the height then comes out at
  the published 158 mm from the rear sight to the grip's bottom). Profiles read off 5 mm gridded 3x crops; L back from
  the muzzle, H up from the magazine's base; bore H 204.5, origin (L 207, H 172) where the grip's back meets the
  frame. Silhouette overlap with the trace 92 % (as the Uzis).
- **Not in the photo, drawn from the TMP's layout**: the right side (the ejection port on the upper over the trigger,
  L 112-150, H 211-227), the widths (upper 38 mm, frame 35, grips 31 / 26, magazine 24 x 36). The 15-round magazine
  is the 30 shortened by 82 mm (5.1 mm a round, the MP5's 15 / 30 step), so its base is flush with the grip.
- **Moving parts**: `TMP_BOLT` = the Uzis' plate over the port's front half (`bolt_fired` 18.5 mm); `TMP_HANDLE` =
  the cocking knob in its recess at the upper's rear top on the bolt's tail block (as wide as the knob, filling the
  channel's height, its bottom 1.5 mm inside the upper, its front 35 mm ahead of the knob), so the knob racked
  (`handle_back`, 25 mm straight back) comes out of the upper's rear on a solid block (user, 2026-11-11: "this
  should be connected", then "still disconnected": a first knob floated behind the gun, a round rod and then a 14 mm
  flat slide still read as a thin bar).
- **Files**: `scripts/build_tmp.py` (Blender, ~40 s: `GunsOfTien_TMP.fbx` TMP_BODY / TMP_BOLT / TMP_HANDLE,
  `GunsOfTien_TMP_magazines.fbx`, TMP.png 256, the magazines' 128, `scripts/tmp_points.json`),
  `scripts/render_tmp.py -- DIR`, `scripts/make_tmp_art.py [--renders DIR]` (icons with the MP7 cameras, sheet
  `docs/tmp_preview.png` with the photo's outline and the TMP beside GoM's MP5K / MAC-10 at the same game scale),
  `gen_scripts.py tmp()` (items_tmp.txt, models_tmp.txt, fixing_tmp.txt, names), `shared/GunsOfTien/TMP.lua`,
  `client/GunsOfTien/TMPTooltips.lua`, loot in Loot.lua, Hot Brass in HotBrass.lua. Rebuild: build, render, art,
  gen_scripts, check_refs, fit_audit (2026-11-11: the Mk9 1.2 into the barrel stub it covers, the magazines 5.0 into
  the grip, the knob's rod 5.7 into the upper, all as built).

## Steyr AUG A1 (2026-10-27)

- Files: `scripts/build_aug.py` (Blender, ~1 min: `GunsOfTien_AUG.fbx` AUG_BODY / AUG_BOLT / AUG_FOREGRIP,
  `GunsOfTien_AUG_magazines.fbx` 556x45Magazine30/42_AUG, AUG.png 256, 128 per magazine, `scripts/aug_points.json`),
  `scripts/render_aug.py -- DIR` (Blender review renders, GoM's FAMAS at the same scale), `scripts/make_aug_art.py
  [--renders DIR]` (icons: the SCARs' rifle camera, fitted on GoM's M4A1 icon, for the gun; the magazines from the side
  in the gun's light, the 30 at the 42's scale (the MP7's blue-heavy magazine light ringed them in blue); sheet `docs/aug_preview.png` with the photo's outline over the left side),
  `gen_scripts.py aug()` (items_aug.txt, models_aug.txt, fixing_aug.txt, names), `shared/GunsOfTien/AUG.lua`
  (registries), `client/GunsOfTien/AUGTooltips.lua`, loot in `server/GunsOfTien/Loot.lua`, Hot Brass in
  `server/GunsOfTien/HotBrass.lua`, the fold in `shared/GunsOfTien/Foregrip.lua` (Gunworks' swap pair since 2026-11-23).
  Rebuild: build, render, art, then `gen_scripts.py` and `check_refs.py`.
- **Reference** (not in the repo; references/aug): Commons "Steyr AUG 5,56 mm" (MoserB, public domain, 4475 px) and its
  background-removed copy "Steyr AUG 5,56 mm noBG.png" (CC BY-SA 4.0, 5000 px, used for the edges): an Austrian StG 77,
  left side, muzzle left, front grip down, magazine out and lying beside it, a sling over the butt (so the outline was
  read by hand on a millimetre grid, `scripts/aug_photo_grid.py`, not traced: the sling joins the gun). Scaled to Steyr's
  790 mm (5.629 px/mm in the noBG copy, muzzle tip x 270, heel y 2190); the bore is level (barrel centre within 1 px
  over 1000 px). Dark pixels (luminance < 130) separate the gun from the drop shadow (~150). Silhouette overlap with
  those pixels 0.76-0.81 (the sling counts against it).
- Drawn at K 0.000603 (every Guns of Tien gun). Origin = the grip's back meeting the stock's underside (photo L 455,
  H 100); bore H 143.5. The scope and carrying handle are part of AUG_BODY (the A1's are cast with the receiver); the
  scope's stats come from the hidden part AUG_Integrated_Scope with no ModelWeaponPart line.
- The front grip is one node with its origin at its pin (photo L 249, H 115), modelled down: `foregrip_deployed` =
  the pin, `foregrip_folded` = the pin with rotate (90, 0, 0), a quarter turn forward about X (the engine draws a part
  at offset + rotateXYZ . vertex; +90 about X takes -Z to +Y), so it lies under the barrel 3 mm below it, as the real
  A1's folds forward. Baked alone (its node is not in the gun's space).
- Magazines: curved forward along an arc (`MAG_R` 800 mm, 8 degrees rake at the lips, ~20 at the 30's base;
  `mag_frame` / `mag_local`), 60 mm front to back, 30 across, 165 mm lips to base for the 30 (measured on the loose one
  in the photo), the 42 55 mm longer. GoM's textures have no alpha, so the translucent smoke polymer is painted with the
  rounds inside (brass cases bullets forward, staggered, a dark line between rounds). Lips at photo L 577, H 90, 13 mm
  above the well's mouth.
- `charging handle` = AUG_BOLT on the left, `bolt_fired` 92 mm back. Wrong: the AUG's handle is non-reciprocating and stays forward when firing (see "The charging handle and the bolt are not always the same part").
- Hold and reload: the bullpup set, shared with GoM's FAMAS (section "Bullpup set" below). Before it the AUG borrowed
  GoM's FAMAS reload clips, and vanilla's rifle hold put its left palm (0.218 ahead of the grip) on the bare barrel
  9 cm behind the flash hider, 4 cm under it (hold_preview.py `aug`).

## Steyr AUG A3, Para and HBAR (Post-93, 2026-10-28)

- Files: `scripts/post93/build_aug3.py -- --gun a3|para|hbar|mags` (Blender, ~40 s each; imports the main mod's
  build_aug.py as `a1`: its photo frame, stock, frame, grip, barrel, painting; `mags` needs `augpara_points.json`, so
  after `para`), `render_aug3.py -- DIR --gun ...` (review renders with GoM's ElcanX2, SR7, AimRight, AR mount / MKI or
  SMG mount / Mk9 at their points, the left rail with the handle forward and back, bipod views),
  `make_aug3_art.py --renders DIR` (icons, and docs/aug3_preview.png from DIR/auga3, augpara, aughbar),
  `gen_post93_guns.py augs()` (models_aug.txt, items_aug.txt, fixing_aug.txt, names), registries
  `shared/GunsOfTienPost93/AUG.lua`, loot, Hot Brass and tooltip lines in Post-93's Loot / HotBrass / Tooltips.lua.
  Rebuild: a3, para, hbar, mags, render each, art, `gen_post93_guns.py`, `check_refs.py`.
- A3 upper measured on Commons "Interpolitex 2011 (405-9)" scaled by the receiver (the A1's L 249-402: 2.575 px/mm),
  anchored at the receiver's face and the bore: rail crossbars H 186 from L 264 to 494, rail floor H 177 (kit.picatinny:
  crossbar tops at base_h + tooth_h - 1); the right rail (the A3 SF's) L 282-381, H 143. Its butt does not match that
  photo (taken at an angle, a longer barrel): the A1's stock kept.
- GoM's Picatinny_Rail meshes (rails.fbx, x100 in Blender's import): 125 mm long, 25 mm across, the Left one spanning
  x -0.0011..+0.0055 from its point (base inward). The receiver's left has 14 mm between the stock's shell (H 126)
  and the charging handle's path (H 140+, L 255-382), so GoM's rail ran into the handle; a barrel clamp was tried; the
  answer (user: "can't we shorten the rail?") is our own 41 mm, 4-crossbar AUG_RAIL_LEFT at L 256-297, H 129.5, drawn
  for GoM's item through the gun's ModelWeaponPart line (the line names the model). Since 2026-10-30 it is the main
  mod's `GunsOfTien.AUG_RAIL_LEFT` (scripts/build_rails.py; its place in build_aug.py `LEFT_RAIL`), which the A1 draws
  too, with a right one. Lights sit 0.0007 out from a
  rail's crossbar face (the SCAR's rail_left + 0.0062 with rail_left 0.0055 inside it). The universal Picatinny Rail
  is offered Left only (UniversalAttachment.RegisterWeapons); GoM keeps that item's MountOn at FakeItem.
- Para: muzzle 125 mm behind the A1's (Steyr: 665 mm), barrel stepped, collar at L 147 = `canon` for the SMG mount
  (the UMP9's 22 mm relation); adapter (the `scope` material, unused on the A3 receiver, painted grey) filling the
  well's mouth, its release paddle's top edge run up inside the stock's sloping underside (a gap showed; user). Its
  own sand AUGPARA_BOLT / _FOREGRIP: rename the object **and its mesh data** (the FBX geometry takes the mesh's name;
  make_mp7_art.load_game found none).
- HBAR: muzzle 110 mm ahead of the A1's (900 mm), barrel r 10.5, ported brake, bipod clamp at L -34..-14; legs 245 mm
  (deployed feet H -110: the 30's base is about -100, the 50's about -159, as an RPK's long magazines hang),
  folded back beside the folded grip (x 21, ending at L 221 before the grip's bracket at 228).
- Magazines: the AK-curved 30 is the A1's sweep with build_aug's globals pointed at R 420 mm, rake 6 (its base one
  magazine depth ahead, TFB's photo; R 300 / rake 10 curved too far); the 50 the same curve to 251 mm, 50 mm across
  all the way ("thick all the way", user; a version widening only below the top was refused). Drums were built and
  dropped (user): an RPK-layout drum under the tower, then Beta C-Mag twins / one-sided "musical note" (first with
  the drum axes across the gun: wrong, C-Mag drums' axes run along the bore; then in GoM's STANAG 150 style, its own
  C-Mag: 12-sided black drums, sunken end panels, a straight tower: the curved tower was wrong too).
- GoM's STANAG 75 / 100 / 150 renders: tmp/review/gom_drums (scratch script render_gom_drums.py loads
  magazines/assault_rifles.fbx with each texture).

## Picatinny rail upgrades (2026-10-30)

GoM's optional `Picatinny_Rail_Up / _Down / _Left / _Right` on the main mod's guns (audit and choices with the user,
2026-10-30; real products found: Clawgear's AUG scope shell and side rails, the M249's railed feed cover and Cadex's
tri-rail handguard, Vector Arms / BWE top cover rails, barrelxchange / GG&G handguard rails and GG&G's light mount,
Vector Arms' bayonet lug rails). Post-93's guns all have integral rails on every side that has room.
- AUG A1: left and right (GoM's lights / lasers). No top rail: Clawgear's shell over the 1.5x scope was turned down
  because Gunworks multiplies every part's CustomStatsAttachments in turn (`getModifiers` gathers every fitted
  registered part, each `SF.Multiply` multiplies the last result), so a GoM optic over the integral scope would stack
  (A1 + Elcan: hit x1.176, sight x1.44 against x1.12 / x1.25 on any other gun).
- M249: all four, GoM's own 125 mm models (no short ones needed), on the feed cover (L 518-643, base H 358.5: 2 mm over
  the cover so its raised strip at L 538-566, H 361, stays inside the rail; it reached 1.6 mm into every optic's clamp
  at H 356.5) and round the handguard (L 346-471). The folded bipod lies ahead of the handguard (L 60-255). Optics:
  the red dots, LR4X, TA28 and Elcan; the TR06X, LR10X, LRX-12X and PSO-1 reach the carrying handle (modelled up,
  L 370-470 up to H 424). No rail bipod (its own).
- Uzi and Mini Uzi: top (a saddle clamped over the top cover, jaws down the receiver's sides), bottom and left of the
  handguard, our short models; no right rail (none is made), none on the Micro. Optics: the Uzi GoM's seven red dots
  (the ones its MP5 / MP5K spawn with; its magnified scopes are 150 mm and longer at our scale), the Mini only the
  Reflex S2: from its 45 mm rail between the front sight (L 103) and the cocking knob (L 152) the EXPS3, Aimpoint,
  EXPS1, JS14 and Kobra run into the knob and the OKP3 into the front sight.
- Files: `scripts/build_rails.py` (all our short rails: AUG_RAIL_LEFT / _RIGHT, UZI_ / MINIUZI_RAIL_UP / _DOWN / _LEFT
  in `models_X/weapons/parts/GunsOfTien_rails.fbx`, `Rails.png` 128; modelled upright with their origin at the gun's
  point; places from build_aug.py `LEFT_RAIL` / `RIGHT_RAIL` and build_uzi.py `RAILS`), points in build_aug.py
  `side_rail_points()` (the A3s use its left ones), build_uzi.py `rail_points()` (turned with the gun: no rotate of
  their own, so `kit.turned` gives them TURN), build_m249.py `RAIL_UP` / `RAIL_HG`; gen_scripts.py `rail_parts()` /
  `rail_model()` (and the optic lists); `shared/GunsOfTien/Rails.lua` (`Rails.Register`: MountOn of the rails and the
  allowed parts, the universal Picatinny Rail's sides; GoM's own rule already ties each part to its side); spawn
  entries with GoM's `:PR*` suffixes in AUG.lua / M249.lua / Uzi.lua (GoM's M16A2 chances for the A1 and M249, its MP5
  chances for the Uzis); tooltip lines in GoM's wording ("Available Picatinny Slots: ...").
- Laser beams: Lasers.lua's `patchScripts` used to DoParam beam lines into every gun on a laser's MountOn at OnGameBoot /
  OnInitGlobalModData, but files loading after it (M249.lua) append to that MountOn later in the same event, and
  scripts are reset when a game is left, so a beam could go missing; now it skips every `GunsOfTien*` gun and ours
  write their beam lines in their item scripts (gen_scripts.py, as Post-93's gen_post93_guns.py already did).
- MountOn of GoM's parts, also at file load (2026-11-25): GoM's guns are in its parts' MountOn from the script files on,
  ours were appended only at OnGameBoot / OnInitGlobalModData. A player's slot-listing mod (name not known) showed GoM
  guns' slots always but ours only with the part in the inventory: it reads MountOn when its own Lua loads, before
  OnGameBoot. Every MountOn writer (20 files, both mods) now also runs at file load (`pcall`, idempotent), and
  `Rails.Register` appends for its gun as it registers. Shared Lua loads before client Lua, so any mod reading in its
  client files or later sees ours; one reading in shared files that sort before ours would still miss them.
- Checks: a mesh overlap test in Blender (`mathutils.bvhtree.BVHTree.overlap` between each GoM part placed at its point
  and the gun's nodes, in the gun's real exported meshes) finds clipping a render hides; contact hits remain where
  rails and clamps rest on a surface (rail bases are sunk 0.5 mm, GoM's rails 1.1 mm). Known and left: a light on the
  AUG's left rail reaches the charging handle at rest (as on the A3s since 2026-10-28).
- Rebuilding: build_aug.py, build_uzi.py and build_m249.py reproduce their guns byte for byte, but build_m249.py's
  `556x45Box200_M249.png` and `GunsOfTien_M249_box.fbx` and build_uzi.py's magazine textures (1 level noise in 28
  pixels) come out different from the committed ones (the box texture heavily): they were restored from git after the
  rail rebuilds, so the committed box predates a script change not traced here.

## Glock 21 (2026-10-30)

- Files: `scripts/build_glock21.py` (Blender, ~1 min: `GunsOfTien_GLOCK21.fbx` GLOCK21_BODY / _SLIDE,
  `GunsOfTien_GLOCK21_magazines.fbx` 45Magazine13_GLOCK21, GLOCK21.png 256, the magazine 128, `scripts/glock21_points.json`),
  `scripts/render_glock21.py -- DIR` (review renders, GoM's parts at their points, GoM's Glock 17 and USP at the same
  scale), `scripts/make_glock21_art.py [--renders DIR [--photo references/glock21/Glock_21_Avriette.jpg]]` (icons with
  Post-93's Five-seveN cameras fitted on GoM's Glock 17, sheet `docs/glock21_preview.png`), `gen_scripts.py glock21()`
  (models_glock21.txt, items_glock21.txt, fixing_glock21.txt, names), `shared/GunsOfTien/Glock21.lua` (registries,
  spawn parts, GoM's pistol parts' MountOn), `client/GunsOfTien/Glock21Tooltips.lua`, loot in `server/GunsOfTien/Loot.lua`,
  Hot Brass in `server/GunsOfTien/HotBrass.lua`. Rebuild: build, render, art, then `gen_scripts.py` and `check_refs.py`.
- **Reference**: Commons "Glock 21 Avriette.jpg" (Avriette, CC BY-SA 3.0, 1428 px; not in the repo, references/glock21),
  the gun's **right** side (muzzle right: the ejection port and the US import marking "MADE IN AUSTRIA / GLOCK INC.
  SMYRNA, GA" show), the loose magazine and an AA battery beside it. Traced with post93/trace_outline.py (threshold
  200) into `scripts/glock21_reference_outline.json` at Glock's 209 mm (6.19 px/mm; the battery then reads 48.5 mm
  against 50.5, the height 134 against Glock's 139); the trigger opening is build_glock21.py's OPENING (the trace ran
  round the trigger). Silhouette IoU 95.3% with the photo's outline, which runs outside our grip on purpose.
- The photo is a **Gen 3** (rail on the dust cover) in a Hogue rubber grip sleeve (finger grooves, thicker): the profiles
  keep its slide (levelled: its top falls 3 mm over the length), frame top and trigger guard, and draw the Gen 2's flat
  dust cover underside (H 93.5) and a straight front strap with the back edge 1.5 mm inside the sleeve's; no Gen 2 side
  photo was found on Commons (user, 2026-10-30: "work around from the pics"). The loose magazine gave its size: 118 mm
  from the feed lips to the base, 37 mm front to back.
- GoM's pistol conventions as on the Five-seveN and UCP: modelled upright, turned upside down at export, origin 11 mm
  behind the deepest point under the beavertail (L 188.5, H 86), bore 32.5 mm above it; points muzzle, slide_fired
  (34 mm), world, rail_up (61 mm behind the muzzle, 11.4 under the slide top), scope, underbarrel (the dust cover's
  underside: GoM's lights and lasers sit there with no rail, as GoM's own Glock 17 takes them), canon (the crown: GoM's
  .45 mount device drawn with its `MarzGuns.Muzzle_Mount_Device` model, as its USP). No magazine point. Drawn at 0.603,
  so it looks smaller than GoM's Glock 17 (0.72), although a real Glock 21 is a little bigger.
- The pistol lasers' beams are ModelWeaponPart lines in its item script (gen_scripts.py), as every gun of ours has
  them since 2026-10-30 (Lasers.lua skips `GunsOfTien*` guns, and guns listed in `Lasers.SCRIPTED_BEAMS`: Post-93's
  `MarzGuns.FIVESEVEN`, whose script lists its beams too, would otherwise get them twice on every world load).

## RPK and RPK-74 (2026-11-02)

- Files: `scripts/build_rpk.py` (Blender, seconds: `GunsOfTien_RPK.fbx` RPK_BODY / _BOLT / _BIPOD_FOLDED /
  _BIPOD_DEPLOYED and the same four RPK74_, `GunsOfTien_RPK_magazines.fbx` 762x39Magazine40_RPK, `scripts/rpk_points.json`),
  `scripts/render_rpk.py -- DIR` (review renders with GoM's textures, GoM's AKs at the same drawn scale),
  `scripts/make_rpk_art.py [--renders DIR]` (icons with the AUG's cameras, sheet `docs/rpk_preview.png` beside the
  photos), `gen_scripts.py rpk()` (models_rpk.txt, items_rpk.txt, fixing_rpk.txt, names), `shared/GunsOfTien/RPK.lua`
  (registries, GoM's parts' MountOn, spawn parts), `client/GunsOfTien/RPKTooltips.lua`, loot in
  `server/GunsOfTien/Loot.lua`, Hot Brass in `server/GunsOfTien/HotBrass.lua`, "ak_rifle" durations in
  `GoMReloads.lua`. Rebuild: build, render, art, then `gen_scripts.py` and `check_refs.py`.
- **Reference** (not in the repo; references/rpk): Commons "7.62mm light machine gun RPK.png" (right side, CC BY-SA
  3.0, 1200 px, tilted: `rpk_level.png` is it turned 10.4 degrees so the barrel is level, 1.116 px/mm at 1040 mm) and
  "Soviet RPK-74.JPEG" (left side, public domain, its butt at the frame's edge). The stock outline (build_rpk.py
  STOCK_TOP / STOCK_BOTTOM, mm against the bore over the stock's 217 mm) and the bipod (325 mm legs) were read off
  the levelled photo on a grid.
- **Built from GoM's meshes, not modelled**: GoM's AK bodies are made of separate pieces (barrel from the receiver
  to the muzzle in one, cleaning rod, gas block, front sight block, stock...), so every vertex ahead of 565 mm
  (GoM's mm at its 0.645) moves 175 mm forward and the barrel and rod stretch over the gap; the stock is bisected
  every 4 mm and each slice's heights mapped from GoM's outline onto the club foot, keeping GoM's UVs (GoM's AK-47
  butt is slanted, so slices behind its bottom corner take the outline at that corner). GoM draws both AKs at 0.645
  of real length; everything is scaled by 0.603 / 0.645 = 0.9349.
- The bipod is new geometry in the gun's space (GoM's M60 way, drawn at the missing point `integrated_bipod`, i.e.
  the origin), painted from bare steel patches of GoM's textures (AK-47 u 1-15 px, v rows 4-136 of its barrel strip;
  AK-74 its barrel band, u 95-250, rows 25-42). The clamp sits behind the front sight block (the photo's), the hinge
  under it; folded, the legs lie back under the barrel to the gas block with the feet flat.
- The 40: GoM's 30 is a slab bent in four straight segments round one centre ahead of it (its rear edge on a circle
  of r 0.164 within 0.2 mm); every vertex past -160 degrees about that centre is turned on by 1.42 ((40 - 6) / (30 - 6)
  rounds), so it curls forward like the real RPK 40. GoM's 5.45 magazine geometries in assault_rifles.fbx are named
  after GoM's source files ("mag 545 45 new.smd"), not the nodes.
- The 75-round drum (`drum75`, references in docs/design.md 4j): GoM's 30's header (faces with a vertex below 46 mm
  dropped) on a box feed tower, DRUM_PROFILE revolved about the drum's own axis, which runs along the barrel and
  leans DRUM_TILT 30 degrees (front face up, as GoM's AK-74 drum: **drums face forward**, the SCAR-H's too; three-quarter
  photos show the front face, not a side face), stepped down towards the front face, a loading lever on it. Texture `textures/weapons/GunsOfTien/762x39Drum75_RPK.png` (256, written by
  `drum_texture()` in Blender with numpy): GoM's 30's texture in the top-left quarter for the header's own UVs, the
  face art top right (planar), rim and step walls bottom left, plain steel bottom right.
- **The 40 and the drum on GoM's AK-47**: `Item.DoParam("ModelWeaponPart = A B c d")` (42.21) adds to the script's
  `modelWeaponPart` list, replacing in place an entry of the same part type but appending it again, and
  `HandWeapon.setModelWeaponPart` hands every instance that same list, so AK-47s already in the world draw them too.
  RPK.lua does it once per script object (scripts are rebuilt on leaving a game), with `<magazine>_GoM` models (our
  mesh, `scale` 1 / 0.9349).
- **Bolt and handle**: the AK's handle is part of the carrier (reciprocating, right side), so GoM's AK bolt node and
  swap stay; but AKs have no bolt hold-open, and Gunworks 42.13 holds an empty gun's bolt back (`lockActionOpen` shows
  it back for `cycleTicks`, then `releaseActionLock` closes it only while a round is chambered; the release is looked
  up on the table at each shot). RPK.lua wraps `Animations.releaseActionLock` to call `releaseActionLockForce` for the
  RPKs, so the carrier closes on the empty chamber. GoM's own AKs keep GoM's behaviour. References: docs/design.md 4j.
- **Magazines in the off hand** (`shared/GunsOfTien/HandMagazines.lua`, user 2026-11-02): Gunworks 42.13 resolves
  the off-hand item of an `attachToHand` event in `ReloadAnim.handlePropAnimEvent` (Props.lua) through
  `ReloadAnim.resolveReloadMagItem`, on the reloading client, and the server creates it only if
  `isAllowedPropValue` passes (the gun's magazines, or the profile's `partState.props`). HandMagazines swaps the
  resolver for the call on registered guns (RPK, RPK-74, M249, Post-93's SCAR-L) to answer `<magazine>_Hand` (hidden,
  the `_GoT` model, which carries GoM's `Bip01_Prop2` point), and each gun's profile lists those items in
  `partState.props`. GoM's nodes that fire `attachToHand`: its AK, M60, FAMAS and pistol loads and unloads; not
  "left_handle_load" (the SCARs: no magazine in the hand today, so the SCAR-L's registration waits for GoM). The
  M249's own version (keyed on its old animId "M249") went with the animations on 2026-10-29.

## RPD (2026-11-02)

- Files: `scripts/build_rpd.py` (Blender, ~2 min, the M249's kit: `GunsOfTien_RPD.fbx` RPD_BODY / RPD_BOLT /
  RPD_BIPOD_FOLDED / _DEPLOYED, `GunsOfTien_RPD_drum.fbx` 762x39Drum100_RPD, RPD.png 256, the drum's 128,
  `scripts/rpd_points.json`), `scripts/render_rpd.py -- DIR` (review renders, the handle close up forward / back),
  `scripts/make_rpd_art.py [--renders DIR]` (icons: the M249's lmg camera; the drum a three-quarter view of its front
  face; sheet `docs/rpd_preview.png` over the photo), `gen_scripts.py rpd()`, `shared/GunsOfTien/RPD.lua`,
  `client/GunsOfTien/RPDTooltips.lua`, loot and Hot Brass beside the RPKs'. Rebuild: build, render, art, gen_scripts,
  check_refs.
- **Reference**: the Finnish army museum's "7,62 mm RPD light machine gun.JPG" (Commons, public domain, 5184 px; the
  left side, level within 1 px): green felt turned white and the loose drum and label blanked
  (references/rpd/rpd_finnish_white.png), traced with post93/trace_outline.py (threshold 200, eps 2) at 1037 mm
  (4.420 px/mm) into `scripts/rpd_reference_outline.json`; profiles read off 5 mm gridded crops of it (H 0 = the butt's
  toe, bore H 137, origin L 783 / H 100). That gun is a later model (a dust cover under the feed, the windage knob on
  the left); the first model is drawn (no cover, the knob on the right, the straight handle).
- The drum faces forward (as every drum: the RPD-44 and Nicaraguan side views show a slab; the Batey ha-Osef and Tula
  photos are three-quarter views of its face), hung by its lug on the dovetail at `magazine`; its Bip01_Prop2 is GoM's
  M60 box point moved onto its middle (gen_scripts.py prop2_moved), as the M249's box. No belt rounds are drawn: the
  belt runs inside, straight up from the drum's mouth into the feed.
- The operating handle: no source gives its place along the receiver; drawn in a slot low on the right (L 596-712,
  H 114-121), forward at L 604, `bolt_fired` 100 mm back.

## KRISS Vector .45 and 9mm (Post-93, 2026-10-30)

- Files: `scripts/post93/build_vector.py` (Blender, ~1.5 min: `GunsOfTienPost93_VECTOR.fbx` VECTOR_BODY / _BOLT /
  _HANDLE / _RAIL_LEFT / _RAIL_RIGHT, `_VECTOR_parts.fbx` VECTOR_STOCK, `_VECTOR_magazines.fbx` (five Vector magazines
  + three pistol copies), VECTOR45.png / VECTOR9.png 256, VECTOR45_STOCK / VECTOR9_STOCK 128, one 128 per Vector
  magazine, `vector_points.json`), `render_vector.py -- DIR`, `make_vector_art.py [--renders DIR]` (icons, sheet
  `docs/post93_vector_preview.png`), `gen_post93_guns.py vectors()` (models_vector.txt, items_vector.txt,
  fixing_vector.txt, names), `shared/GunsOfTienPost93/Vector.lua` (registries, spawn parts, MountOn, the pistols'
  ModelWeaponPart lines), its tooltips in `client/GunsOfTienPost93/Tooltips.lua`, loot in `Loot.lua`, Hot Brass in
  `HotBrass.lua`. Rebuild: build, render, art, then `gen_post93_guns.py` and `check_refs.py`; `fit_audit.py` lists both
  guns. The main mod's `gen_scripts.py` writes the Glock 21 magazine's `Bip01_Prop2` (`GLOCK21_MAG_PROP2`), which
  build_vector.py works out (`_extras.pistol_magazines`).
- **Reference**: Commons "Kriss Vector SMG Realistic.png" (Gasteiz, CC BY-SA 3.0; references/vector, not in the
  repo), a straight left-side drawing on a transparent background of a Vector SMG with a suppressor, an EOTech, a
  vertical grip and the 30-round .45 magazine. Scale from its top rail: 1.95 px per mm (10 mm crossbar pitch), giving
  566 mm from the receiver's front face to the butt with the stock out (KRISS: 610 with the threaded barrel and a
  longer stock setting). Frame: L back from the receiver's front face (drawing x 597 px), H up from the frame's lowest
  point (y 440); origin (the rear-top of the grip) L 328, H 132; bore H 115.5. Profiles were read on a millimetre grid
  laid over crops of the drawing (crop the drawing at 4-5x with 5 mm lines: much faster than reading the whole image),
  then checked with a diff of the render against the drawing's alpha (the drawing's drop shadow shows as a 4 mm band
  down-right of every edge). `vector_reference_outline.json` is the drawing's dark pixels (luminance < 150, so no
  shadow) with the suppressor, EOTech / raised sights and vertical grip masked out, traced with trace_outline.py's
  functions: overlap 83.4%, 3.5% of the render outside it (the drawing's raised sights against our folded ones). Second
  photo for checking only: "Kriss Vector left.JPG" (Michael E. Cumpston, CC BY-SA 4.0, a real Gen II CRB).
- First reading errors fixed against the diff: the hand's opening behind the housing is bounded by the housing's
  slanted rear (226.5, 93)-(245, 35), a V-shaped floor down to (271, 20) and the grip's straight front (273, 95)-(299,
  37); the bar under the trigger window sits at H 93-104 (slanted), not 98-104.5; the grip's back has a deep hollow
  for the thumb's web (L 315.5 at H 118); the stock's "window" is really the open gap in front of the butt plate
  (frame members at H 92-119 and 0-44, the plate at L 529.5-565 on two posts).
- **The 9mm is held like a pistol** (user, 2026-11-01; the .45 stays rifle-held): GoM's MP5K way, as the MP7s and the
  P90. build_vector.py exports turned copies of the .45's nodes (`VECTOR9_BODY / _BOLT / _HANDLE / _RAIL_LEFT /
  _RIGHT`, `VECTOR9_STOCK` in the parts file; `turned_copy`: data x and z negated, UVs kept, so `VECTOR9.png` paints
  them) and writes `vector9_points.json` (`handgun_points`: offsets x and z negated, rotates kept for our own nodes
  (the folded stock's half turn about Z commutes with the turn), `TURN` for upright parts: the magazines and GoM's
  optics / foregrips / lights / lasers; GoM's MP5K `world`; `rifle_back` / `rifle_back_bag` turns for the back slot).
  The item drops `TwoHandWeapon` / `RequiresEquippedBothHands` / `IdleAnim`, Handgun swing, handgun reload type,
  `muzzle_flash_handgun` (gen_post93_guns.py `vector_item`); Vector.lua registers GoM's "handgun2" reload for it;
  Hot Brass the MP7's numbers. render_vector.py `V9_pistol_*` assembles it from its own nodes and points, turned back
  upright: the bare gun and the folded stock matched `V9_left` / `V9_folded_top` to the pixel, and fit_audit.py gives
  the same numbers as the upright gun. Icons and the preview still show the upright meshes (the same look).
- **One mesh, two textures** (the UMPs' way): the bake is painted twice (`COLOURS`: FDE (116, 97, 70), sand (192, 176,
  134), polymer and grip), markings differ (".45 ACP" / "9MM" on the right). Bolt, handle and side rails use
  VECTOR45.png (the same texels in both); the stock is one node drawn by `VECTOR45_STOCK` / `VECTOR9_STOCK` models
  with each colour's texture, picked by the gun's own stock part lines.
- **Points**: GoM's rifle set at the UMPs' relations. `magazine` = the .45 magazines' feed lips (L 119.5, H 100; the
  well's front edge runs L = 132 + 0.342 (8 - H), so the magazines are raked 18.9 degrees); the 9mm magazines (32 mm
  deep against 37) are built 2.5 mm forward so their front edge meets the well's. `rail_left` / `rail_right` = the
  front block's faces (VECTOR_RAIL_* origins), lights 0.0007 out from the crossbar faces, lasers 0.0018 out and 0.0008
  lower (the UMP's relations). `stock_folded` = 180 degrees about the hinge pin at x = -(W_HOUSING + 1 + W_STOCK_FRONT)
  / 2: the folded stock lies 1 mm off the housing's right side (the first build, pin at -(W_UPPER + 3), left a 12 mm
  gap). `canon` = the receiver's front face (L -1; the threaded barrel ends at L -13).
- **Pistol copies** (`stretch_copy`): the pistol's magazine mesh (FBX data space, the pistols modelled upside down, so
  data z is real up) split at the middle of its long axis (PCA), the lower half moved down that axis by 17 x 6.0 mm x K
  (the 30, from the Glock 21's 13) or (n - 17) x 6.1 mm x 0.72 (GoM's 17 to 33 / 40); UVs kept, so the texture stretches.
  Their `Bip01_Prop2` is GoM's Glock 17 magazine's (the top half is unchanged). The Glock 21 13's own point
  (`bip01_prop2`, now in build_mp7.py with GoM's path and `import_mesh`): GoM's rotate, offset a + R (c_GoM - c_ours)
  with the mesh centres in game space, so ours sits where GoM's does in the hand (render_vector.py `prop2_*` draws
  both). Before this the Glock 21's magazine had no Bip01_Prop2, so a Glock 21 reload probably drew it off the hand.
- **The off hand's point on magazines** (2026-11-01). Gunworks' `style = "none"` (every GoMReloads profile)
  does not hide the hand's magazine: it only skips the gun-side magazine swap. The hand prop comes from anim events
  in the node (`Props.lua`: `attachToHand` = `gwSetProp` with the magazine being inserted / ejected,
  `detachFromHand`), and GoM's LoadPistol / UnloadPistol (pistol_reload: 0.03 / 0.80), LoadFAMAS / UnloadFAMAS and
  LoadM60 / UnloadM60 fire them; its MP5, handgun2 and left_handle_load nodes do not. Drawn = bone x body point x the magazine's own point x
  mesh (42.21 `ModelInstanceRenderData.invertAttachmentSelfTransform` is false, never inverted). GoM gives all 16 of
  its pistol magazines one point, which puts the Bip01_Prop2 bone on its Glock 17 magazine's base plate (mesh data
  (0.008, 0.015, -0.061)); they are modelled in their own gun's frame, so their tops sit within a few mm of each other
  and the long ones (M92FS 50, M93R 60 drums) run past the base plate through the hand. The Five-seveN's and UCP's
  20s got theirs the Glock 21's way (build_fiveseven.py / build_ucp.py write `_extras.prop2`, gen_post93_guns.py the
  attachment line), the 30 and the drum share it (same top): Five-seveN -0.0108 0.0022 -0.0640 (GoM's own within
  1.6 mm), UCP -0.0077 0.0054 -0.0574. Rebuilding those two on Windows gave the same geometry but different FBX and
  texture bytes, so only the points files were kept.
  Rifle magazines (user, 2026-11-01: "we follow GoM's way"): GoM's are modelled about their feed lips on the gun's
  axes, one rotate per animation, the bone on the magazine's side face 55-65% down (STANAG 30 at data (0.0099,
  0.0034, 0.0583)); it placed them by hand (neither centres nor tops reproduce its AK-family offsets: 4 / 3.4 mm for
  the 7.62x39, 24 / 13 mm for the 9x39), longer ones share their short one's point, and a magazine that seats like
  another takes its point as it is (FAL 20, G36 30 = STANAG). So every AUG magazine (A1's 30 / 42, Post-93's
  9mm 25 / 32 and 7.62x39 30 / 50) has the STANAG's point, the FAMAS's only magazine (gen_scripts.py
  GOM_STANAG_PROP2). GoM's M60 box is modelled in the M60's space (drawn at its origin), ours about its feed opening
  at the M249's `box` point, both unturned: the M60 box's rotate with our box's bounding-box middle where its is
  (`prop2_moved`; vertex means lean to the feed openings, ours by 32 mm): 0.0189 0.0648 0.0068.
- **fit_audit.py**: every GoM optic, foregrip, light and laser on both Vectors sits 0.6-1.6 into the rail (GoM's own
  guns 0.2-1.6), nothing floats; the magazines 14.2 into the well (the UMPs' 13.3). A plain BVH overlap count says
  nothing here (every clamp grips its rail).

## Vector CRB (Post-93, 2026-11-03)

- **What** (user, 2026-11-03): `GunsOfTienPost93.VECTORCRB`, "Vector .45 Carbine": the .45 only (the 9mm gets the
  short-barrelled SDP). First built the same day as the plain Gen II CRB (a 38 mm shroud on the SMG, from "Kriss
  Vector left.JPG"), then rebuilt as the user's photo of KRISS's **CRB Enhanced** ("Can we use this version of CRB?
  keep the same color that we have": an OD gun, ours stays flat dark earth): an M-LOK handguard ahead of the receiver,
  the 16" barrel in a fat shroud, an M4-type collapsible stock on KRISS's folding adapter. The Vector .45's magazines
  (Glock 21 13, KRISS's 30, whose MountOn lists both), bolt, handle, side rails (VECTOR45.png), GoM's MP5 reload,
  rails, muzzle parts (GoM's .45 mount device and P45, at `canon` on the shroud's face), Hot Brass, found-gun table.
  Rifle-held.
- **Reference**: `references/vector/crb_enhanced_left.png` (the user's, 474 x 150, from the left, muzzle left, butt
  cut off; git-ignored), squashed vertically, so two scales from parts shared with our model: the front block's pins
  (L 20 / 68, H 113, 27 px apart) give 0.5625 px per mm across (the adapter then starts at L 345, our receiver ends at
  341), pins and housing bottom 0.52 up: L = (x - 177.75) / 0.5625, H = 113 - (y - 66) / 0.52.
- **Shape** (`scripts/post93/build_vectorcrb.py`, imports build_vector.py, whose `build_body(name, muzzle)` takes
  the front-end builder; the SMG's output is unchanged): the handguard L 0.5 to -120.5, H 86 to 166 (flush with the
  receiver's top, the top front chamfered), half width 23 over the front block's 22: two 2.5 mm walls with eight
  M-LOK slots in three rows round a solid core painted dark where the slots show it (the PS90's way), a slashed band
  at H 86-101 and screws painted, the top rail carried on to the receiver's (L -104 to 4), a bottom rail L -118 to
  -35 (crossbar faces H 79.5) where GoM's foregrips go (`foregrip` L -76; the receiver's own bottom rail stays bare);
  the shroud 48 mm across from inside the handguard to L -300 (photo -296, the plain CRB's -300 to -313), top
  grooves and "KRISS VECTOR" on its left painted, dark grey; the stock (`VECTORCRB_STOCK`, this FBX, origin at the
  hinge as VECTOR_STOCK's): the black adapter L 341-366 and tube, the beam flush with the rail line (underside H 120,
  a window at its front, the lever below to H 100), the butt from a slanted front edge (L 461 / 479) down to H 42,
  its slot, strut, long slot and sling cup painted, the pad at L 525-535 (the rear is just past the photo's frame):
  835 mm overall. Its own materials `shroud` and `hg` (appended to both lists, the PS90's way). The stock is wider
  (half 20, pad 20.8), so its hinge pin is at x -22.65 (the SMG's -20.25): folded, it lies 1 mm off the housing.
- **Stats** (gen_post93_guns.py `VECTOR_STATS`, `VECTOR_BASE`): the .45 SMG stepped as the PS90 from the TR: damage
  1.1-1.8, hit 57, aim 40, recoil 11, range 32, sight 5-16, weight 2.7 (7.8 lb), sound 57 / 16 (sound_model.py, .45
  from 16"); Gunworks spread 0.08 / 1.1 (the SMG 0.10 / 1.3). Loot: one of the two guns in the Vector .45's
  alternative (Loot.lua), as the PS90 shares the TR's.
- **Files**: `build_vectorcrb.py` (Blender, ~30 s: `GunsOfTienPost93_VECTORCRB.fbx` VECTORCRB_BODY / _STOCK,
  `VECTORCRB.png` 256, `VECTORCRB_STOCK.png` 128, `vectorcrb_points.json`), `render_vector.py` (`CRB_*` views, GoM's
  mount device and P45 fitted), `make_vector_art.py` (icon with the SCARs' rifle camera, rows on
  `docs/post93_vector_preview.png`), `gen_post93_guns.py vectors()`, `Vector.lua`, Tooltips, Loot, Hot Brass. Rebuild:
  build_vectorcrb.py, render_vector.py, make_vector_art.py, gen_post93_guns.py, check_refs.py, fit_audit.py
  (2026-11-03: foregrips 0.5-1.5 deep, GoM's 1.3-1.5; the rest as on the Vector .45; muzzle +0.0 from the shroud).

## Vector SDP (Post-93, 2026-11-03)

- **What** (user, 2026-11-03: "9x19 gets the shorter one"): `GunsOfTienPost93.VECTORSDP`, "Vector 9mm Pistol":
  KRISS's stockless Gen II SDP, the Vector 9mm SMG without its stock, sand, select fire as the SMGs (the user's
  choice; the real one is semi-automatic), held like a pistol on the back slot, never a holster (the Vector 9mm's
  way: turned model, Handgun swing, GoM's MP5K reload "handgun2"). The Vector 9mm's magazines (GoM's Glock 17 17,
  Glock's 33, KRISS's 40, whose MountOn list it), turned bolt, handle and side rails (VECTOR9_* on VECTOR9.png), the
  Mk9 and its mount device, rails, Hot Brass; no stock parts, no FoldingStock registration, a found-gun entry
  without the stock.
- **Reference**: `references/vector/sdp_right.png` (the user's, 2048 x 1717, a tan Gen II SDP from the right,
  muzzle right, Glock's 33 and KRISS's side rail fitted; GunsInternational's photo, git-ignored). The receiver's face
  at x 1894, the rail top (H 171.5) at y 285 and the housing bottom (H 5) at y 1081 give 4.78 px per mm both ways;
  the grip's lower rear corner then lands on ours (L 341). L = (1894 - x) / 4.78, H = 5 + (1081 - y) / 4.78.
  render_vector.py `SDP_photo` renders the right side at the photo's scale and framing: laid over the photo
  (scratch only, never in the repo), rail line, rear cap, swivel, protector, grip and housing sit on it; only the
  photo's ejection port is larger than the SMG model's.
- **Shape** (`scripts/post93/build_vectorsdp.py`, imports build_vector.py through `build_body(name, muzzle)`): where
  the SMG's stock hinges, the upper runs on to L 361 (down to H 139, into the grip's web) with the top rail over it
  (to L 360), a black faceted end cap (8 sides, L 360-372.4, about H 155), a QD swivel (knurled button L 372-385,
  r 6.3; its ring a torus round the Y axis, R 12, wire 1.7, built in the bmesh: the lathe would cap a closed profile
  with a disc); the barrel r 7 to L -11 and a knurled thread protector r 8.9 to L -26.5 (`muzzle`); `canon` stays at
  the receiver's face (L -1), where the Mk9's mount device (30 mm, r 11.6) covers the protector. Built upright,
  painted (paint_gun with its thread stripes moved out of the way: vb.MUZZLE_L = 0.5 while painting), exported as
  turned_copy (`VECTORSDP_BODY`), points through handgun_points with `stock` / `stock_folded` dropped. 411 mm long
  (KRISS 16.75" = 425).
- **Stats**: the Vector 9mm's barrel (damage 0.9-1.4, crit 20, sound 107 / 31) without a stock: hit 50, aim 33,
  recoil 12, range 22, weight 1.9; Gunworks spread 0.10 / 1.4 (the SMG 0.08 / 1.1, x 0.75 / 0.85 with its stock out).
  Loot: one of the two guns in the Vector 9mm's alternative.
- **Files**: `build_vectorsdp.py` (Blender, ~30 s: `GunsOfTienPost93_VECTORSDP.fbx`, `VECTORSDP.png` 256,
  `vectorsdp_points.json`), `render_vector.py` (`SDP_*`), `make_vector_art.py` (icon: the MP5 camera, its body turned
  back upright), `gen_post93_guns.py` (`VECTOR_BASE`, `VECTOR_NO_STOCK`), `Vector.lua`, Tooltips, Loot, Hot Brass.
  Rebuild: build, render, art, generator, check_refs.py, fit_audit.py (2026-11-03: every part as on the Vector 9mm).

## P90 with its ring sight (main mod, 2026-11-03) and 5.7x28mm in the main mod

- **What** (user, 2026-11-03): `GunsOfTien.P90`, "P90 Submachine Gun": the P90 as FN made it from 1990 (IMFDB dates
  the original 1990-1993; Weapon Systems: one version, a reflex sight, no accessory rails until the mid-2000s "P90
  Standard"), in the **main mod** because it existed by July 1993. Post-93's gun was renamed "P90 TR Submachine Gun"
  (its id `P90TR` kept; its parts "P90 TR Integrated Rail (...)"). Mechanically the TR: 900 rpm Auto / Single, held
  like a pistol (turned model), GoM's MP5K reload ("handgun2"), bolt in the port, handles back only while racked, the
  TR's stats and sound. Loot: one more kit in GoM's `Zombie_Police_SMG_Spawner` (gun, up to 3 magazines, 2 SS190
  boxes), the TR's kit there.
- **Rails** (user: "optional picatinny rails upgrade instead of integrated", then "there should be no optional top
  rail for p90"): GoM's optional `Picatinny_Rail_Left / _Right` only (`Rails.Register`, the AUG A1's way), drawn as
  our `P90_RAIL_LEFT / _RIGHT` (housing sides L 82-142, H 166, where FN later put its own side rails), nodes of the
  P90's own FBX, turned with the gun (points with rotate 0, GoM's parts with TURN); lights left, lasers right. No top
  rail, so no optics: the ring sight is the gun's sight, without stats as a gun's own sights have none in GoM (a hood
  rail was built and removed the same day). fit_audit.py: lights 0.3 / 0.6 deep, lasers 0.5 gap / 1.2 (light 0.0001
  in, laser 0.0003 out of the crossbar faces, as on the PS90).
- **Shape** (`scripts/build_p90std.py`, imports Post-93's build_p90.py): the TR's lower, butt, magazine, handles, muzzle;
  the original upper = the TR's METAL outline flat-topped at H 181 (no rail block, no T bosses), the HC-14 ring sight's
  hood L 67-155, square across (user: "make it squarish so when you look into the scope, you see a square"): 30 x 30
  mm up to H 211 (the photo's is 17 mm tall, H 198), a 23 mm square window of blue glass at both ends, a knob on each side at (L 66, H 168).
  Measured on Commons "FN P90 Standard Submachine Gun Right Side.jpg" (FN Herstal / Stéphane Moureaux, CC BY-SA 2.0;
  references/p90, not in the repo; a P90 Standard, its side rail aside the 1990 shape), mirrored muzzle-left: 500 mm =
  1857 px, L = (x - 120) / 3.714, H = (970 - y) / 3.714; its trigger loop and belly flats land on the TR's. Silhouette
  overlap 0.937 with the side rails fitted, 0.920 since the hood was made square (taller than the photo's).
- **5.7x28mm moved to the main mod** (user: the P90 in the main mod, keep the released ids, SS190 only; GoM itself
  defines no 5.7x28mm round or box, only names): the ammo type `gunsoftienpost93:bullet_57x28` (registered in the main
  mod's registries.lua; Post-93's `GunsOfTienPost93_AmmoTypes.BULLET_57x28` points at it), the items
  `GunsOfTienPost93.57x28_Bullet / _Box / _Carton / _Crate`, `57x28Magazine50_P90` (gen_scripts.py `ammo_57x28()`: items_57x28.txt / models_57x28.txt under `module
  GunsOfTienPost93`; the main mod's open / pack recipes and `gunsoftien:` tags), their FBX / textures / icons at the
  same relative paths (build_p90.py, make_p90_art.py, make_ammo_art.py and the renderers now write / read them
  there), the "5.7x28mm" Gunworks family with SS190 and the magazine (Post-93 appends SB193 / SS197SR: Gunworks adds
  to a family), the SS190 profile, the "5.7x28mm P90" magazine profile, the SP90's stats and mount rule, Ammo Maker's
  `57x28` map entry, Hot Brass's casing, the SS190 / magazine / SP90 / mount tooltip lines (client
  `GunsOfTien/P90Tooltips.lua`), their loot (the SP90 and mount in GoM's part spawners, the SS190 box and carton beside
  vanilla's 9mm ones in police / SWAT / gun store lists). Post-93 keeps SB193, SS197SR, its recipes and the TR / PS90 /
  Five-seveN. translations() in both generators merge into ItemName.json, so the moved keys are popped from Post-93's.
  `make_ammo_art.py` failed reading GoM's Rounds.fbx in make_art.py's `load_mesh` (not from this move; fixed
  2026-11-13, section ".22 LR").
  The SP90 and its mount device went back to Post-93 the same day (user: "move mounting device and suppressor to
  post 93": the SP90 is later than July 1993): their items, stats, rule, loot and tooltips are Post-93's again, their
  MountOn lists `GunsOfTien.P90`, and the P90's script names them, so they fit it whenever Post-93 is on.
  **Saves keep the moved items** (42.21 `zombie/world/DictionaryData.parseInfoLoadList`, decompiled 2026-11-03): the
  world dictionary is keyed by full type; an item whose type is found in another mod only logs `ModIDChangedItem` and
  keeps its registry id; an item is marked removed only when no script defines its full type. Items save no ammo type
  (the script's), and the ammo type's id string is unchanged. Post-93's registries.lua runs after the main mod's
  (`loadModAfter`), and its alias line is nil-safe so its own registrations never depend on that.
- **Files**: `scripts/build_p90std.py` (Blender, ~1 min: `GunsOfTien_P90.fbx` P90_BODY / _BOLT / _HANDLE / _RAIL_LEFT /
  _RIGHT, `textures/weapons/GunsOfTien/P90.png` 256, `scripts/p90std_points.json`), `render_p90std.py -- DIR`,
  `make_p90std_art.py [--renders DIR]` (icon `item_GunsOfTien_P90.png` with the TR's MP5 icon camera, sheet
  `docs/p90_preview.png`), `gen_scripts.py p90()` (models_p90.txt, items_p90.txt, fixing_p90.txt, name),
  `shared/GunsOfTien/P90.lua`, Loot.lua, HotBrass.lua, `client/GunsOfTien/P90Tooltips.lua`. Rebuild: build, render, art,
  `gen_scripts.py`, `check_refs.py`, `fit_audit.py`.

## .22 LR (main mod, 2026-11-13)

- **What** (user, 2026-11-13: "make the .22 LR round first", for the HK416 .22 LR Pistol of the planned HK416 / HK417
  release; later candidates Walther PPK/S .22, Ruger SP101 .22, S&W J-frame .22s): neither vanilla, Gunworks
  (`registries.lua`: no .22), nor GoM (only the `22_Round` / `22_Casing` meshes and `MarzGuns.22_Round_Base` /
  `22_Casing` models) has a .22 LR round, so it is a calibre of its own in the **main mod** (the round predates 1993,
  and so do the later candidates). Plain load: 40 gr lead round nose (special loads below). Items `GunsOfTien.22LR_Bullet / _Box / _Carton /
  _Crate` (".22 LR Round", ".22 LR Box", "Carton of .22 LR Boxes", "Crate of .22 LR Boxes"), AmmoType
  `gunsoftien:bullet_22lr` (`GunsOfTien_AmmoTypes.BULLET_22LR`), Gunworks family ".22 LR" (the round only, no profile:
  its guns' magazines join where they are defined), Ammo Maker's own `22LR` type (rimfire case, BulletHandgunS), Hot
  Brass `HBVCEF.22_Casing`. Boxes of 50 (as sold; the real brick is 10 boxes, GoM's carton is 12, kept), opened and
  packed by the main mod's 50-round, carton and crate recipes (`EXTRA_50` in gen_scripts.py, with the SS190).
- **Weight**: a loaded 40 gr round weighs about 3.3 g (bullet 2.59 g per Lapua / Fiocchi; brass case, priming and
  powder about 0.7 g; ~51 gr total is the usual figure, no maker lists it), so 0.0023 on GoM's scale (~0.0007 a
  gram); box 0.103, carton 0.989, crate 3.165 (`packed_weights`, GoM's 0.9 / 0.8 / 0.8).
- **Art** (`scripts/make_22lr_art.py`, imports post93/make_ammo_art.py; sheet `docs/22lr_art_sheet.png`): world
  texture = GoM's Pistol_Standard brass with the bullet in lead grey. The 22_Round's bullet and case share one UV
  island (a heeled bullet), so `bullet_fractions` floods the whole texture; the bullet texels are where GoM's own
  Pistol_Light .22 texture is black. The icon is rendered with GoM's 9x19 icon camera and make_ammo_art's renderer
  re-referenced to GoM's 9x19 icon / Pistol_Standard (its 5.56 reference made the brass too orange).
- **Box art, one layout per calibre** (user, 2026-11-13: "is this really the symbol?", then "can we change the art for
  4.6 and 5.7 ammo boxes as well?", then "it looks weird because they look the same format design. change the
  elements around"). GoM's gold eagle is GoM's own mark, on its 9x19 box only: vanilla's 9mm box
  (`textures/WorldItems/BoxOfRounds9MM.png`, the same layout) shows a pistol there, and vanilla's and most of GoM's
  boxes show a gun that fires the round (GoM's .45 / .50 / .357 / .44 are made-up brands with a mascot, its rifle
  boxes a vertical calibre and the rifle). Every box of ours still starts from GoM's 9x19 box (lid flap with sticker
  and barcode, tray of rounds), then `make_box(spec, design)` (post93/make_ammo_art.py; None = GoM's layout with its
  eagle, byte-identical to the old function, checked) redraws the visible sleeve: `FACE` (0, 22, 47, 91), the top,
  texture up = the end away from the tray, and `SIDE` (48, 22, 63, 91), the long side (vertical text reads bottom to
  top); the lid flap faces away in the icon view. Layouts: **4.6x30** (`layout_46x30`) bands across: dark band with
  "4.6x30mm", the gun in a light window (MP7A1 on DM11, the UCP on Subsonic: user, 2026-11-13; a box spec's
  `picture` overrides the calibre's), the load's name large on the load colour (olive DM11, blue Subsonic), dark side;
  **5.7x28** (`layout_57x28`) GoM's rifle box way with a brand box's maker and mascot (user: "for 5.7, can we use an
  animal as well?", then, when vanilla's bird map symbol was tried: "Don't use zomboid stuff... use animals that are
  fierce like how an ammo would brand itself... like how gom does it"): light box, "5.7x28mm" up a strip of the load
  colour, an angry wasp drawn by `draw_wasp()` (PIL primitives, original art; its maker's name "IRON WASP" was
  dropped 2026-12-16 by the no-animal-names rule, the wasp now fills that space), no
  gun (user: "Remove the gun from 5.7 boxes"), the load on a label,
  side in the load colour; **.22 LR** (`layout_22lr` in
  make_22lr_art.py; user: "we can use an animal emblem like the 9mm box... use another emblem. And shuffle the
  elements around") a yellow face framed in green, a snarling gold wolf's head (`draw_wolf()`, original art; vanilla's
  9mm box pistol was there before and went with the "no game art" rule) on a green roundel where GoM's eagle sits, a
  huge green ".22", a green "LONG RIFLE" ribbon, green side. The MP7A1 (stock and grip folded, 30-round
  magazine) and UCP (20-round magazine) are side-on Workbench renders of our own models (`render_ad_guns.py
  box_mp7 / box_ucp`, view
  straight from the side), cropped and kept 300 px wide in `scripts/post93/box_art/` so the art scripts need no
  Blender, mirrored to muzzle left. Box print uses the Windows font (Arial Bold; the Post-93 boxes were first drawn
  with the Mac's Arial Narrow Bold), now on all of them. The 32 px icons keep GoM's shading (transfer_print), so a
  layout reads as colour blocks there.
- `make_art.load_mesh` matches a geometry name with or without Blender's `.NNN` suffix: GoM's updated Rounds.fbx
  names some geometries `556x45_Round.001` (models keep the plain name), which was the "make_ammo_art.py fails in
  load_mesh" of 2026-11-03. The fix regenerates every round byte for byte.
- **Loot** (2026-11-13, with the HK416 .22 Quad Rail Pistol): the plain box and carton beside vanilla's 9mm box /
  carton in every loot list, homes included, from Post-93's Loot.lua until 2026-11-19, from the main mod's since
  (its Walther PPK); also in the HK416 .22's Anachronistic spawner alternative and the PPK's kits. The special loads
  never spawn.
- **Shot sound** (user, 2026-11-14: "let's use trapper carbine then"): every .22 LR gun of both mods fires
  `GunsOfTien_22LRShoot` (sounds_22lr.txt), one clip playing vanilla's `Weapon/Firearm/TrapperCarbine/Shoot` event
  (the .45 Trapper carbine, vanilla's softest real gun report) at volume 1.0: its raw bang is ~1 dB under the M9's and
  its first 300 ms ~5.5 dB under, about where a .22 next to a 9 mm belongs, and as an event it keeps vanilla's bang +
  tail, indoor / outdoor and distant layers. History: a synthesised clip first (2026-11-13, `scripts/make_22lr_sound.py`,
  Blender numpy + aud, deleted with its .ogg on 2026-11-14, in git history). Reworked the same day (no bolt clacks,
  "feel like wood"; one fixed shot, "the random cracks are too annoying instead of satisfying ... keep it minimal"; an
  unpitched noise crack, random-pitch resonators knocked like a woodblock; louder), then dropped: a `file =` clip
  cannot have a vanilla event's layered setup (user: "we need to actually have the same setup as the vanilla one"),
  and an event cannot be pitched. Changed sound files need a full game restart to be heard.
  GoM ships no shot sounds (checked 2026-11-14): its only sound files are the M1 Garand's clip ping and ping drop
  (`media/sound`, plus four MagDrop oggs in GunsOfMarzPreviousVersion), and every gun's `SwingSound` is a vanilla FMOD
  event (M9Shoot and M16Shoot 10 guns each, MSR788Shoot 9, JS2000ShotgunShoot / DoubleBarrelShotgunShoot 7, ...; the
  G36C fires L92Shoot, `firearm_L92_shot_close_01..05` + `shot_close_tail_outdoor_01..05` in ZomboidSound.bank).
  Vanilla has no .22 gun or sound; its light shots with their own samples are M9 (`firearm_M9_*`), TrapperCarbine
  (.45) and the cap guns. M36Shoot, M1911Shoot and M625Shoot have no samples of their own (their events reuse
  others; event data not read). A sound script clip's `pitch` key (42.22, from class constant pools, not a full
  decompile): `GameSoundScript` parses it, `FMODSoundEmitter$FileSound` applies it with `FMOD_Channel_SetPitch`
  (resampling: higher and shorter), but `$EventSound` has no pitch call (only `EventInstance_SetVolume`, parameters,
  timeline), so pitch works for `file =` clips and is presumably ignored for `event =` clips; `volume` reaches both.
  Mod FMOD banks: `FMODManager` loads banks from `media/sound/banks/` through `ZomboidFileSystem.getAbsolutePath`
  and has no folder listing, so (constant pools again) a mod could only replace a vanilla bank of the same name, not
  add one. A vanilla shot event layers bang + tail with indoor (small / medium / large), outdoor and distant samples,
  which a `file =` clip cannot do; using a vanilla event (as GoM does for every gun) keeps all of that.
  Sound radius / volume stay per gun (sound_model.py: .22 LR, 2 grains, against an 18" rifle barrel, no crack).
  Measured against vanilla (2026-11-14, user: "the .22 sound effect is low volume"): `M9Shoot` (Weapon/Firearm/M9/Shoot)
  layers `firearm_M9_transient_close_01..05` (mono, 0.55 s) with `firearm_M9_outdoor_tail_close_01..05` (stereo, 4.8 s;
  indoor_tail_small/medium/large and transient_distant / outdoor_tail_distant also exist) in ZomboidSound.bank's FSB5
  (Vorbis, headerless). Decoded without outside tools: Blender's libvorbis (aud, CONTAINER_OGG / CODEC_VORBIS) at bitrate
  16000 mono / 136000 stereo, 48 kHz, gives setup headers whose CRC32 equals the bank's (732013636 / 4067957314), so
  the FSB packets ([u16 size][packet]..., sample offset = header bits 6-33 × 16) rebuild into Ogg files ffmpeg reads.
  Raw levels (peak / loudest 30 ms / RMS of the first 300 ms, dBFS): M9 transient 0 / -6 / -11, tail -3.5 / -13.7 / -17,
  both at unity -5.5 / -10; the .22 clips before the rework -1 / -9 / -18 over 0.7 s. So the .22's crack is only ~3.5 dB under the M9,
  but its first 300 ms carry ~8 dB less energy and it has no tail, so it sounds well over the intended 6 dB quieter.
  The event's own gain and bus levels were not read (FMOD event metadata), so these are clip levels only.
  In a game recording (2026-11-14, 15 shots) every shot was one of the four clips at the same gain, but 7 of them
  started 50-110 ms into the clip (correlation 0.995 with the clip from that point), so they had no crack: the game
  sometimes starts a loose-file clip late. Cause not traced yet.
- **Special loads** (user, 2026-11-13: "add the special ammo", after a review proposing them; all pre-1993, so the
  main mod): `22LR_Bullet_Subsonic / _HollowPoint / _HyperVelocity` with their `_Box_ / _Carton_ / _Crate_` (gen_scripts
  `LOADS_22LR`, `Q22_LOADS` in `EXTRA_50`), ammo ids `gunsoftien:bullet_22lr_subsonic / _hollow_point /
  _hyper_velocity`, the plain round's weights (GoM's loads all weigh their plain round's), not loot. Profiles
  (Ammunition.lua): Subsonic (40 gr, about 1050 fps) damage x0.85, sound x0.6 (quieter than the 9x19 subsonic's 0.7:
  no crack, the quietest load behind a suppressor), racks self-loading guns only, always (user: "NO OPTION.
  the gun decides it": no sandbox option; the profile function reads the shadow `base` item, so `haveChamber()`
  false = revolver and `isRackAfterShoot()` true = manual action are left alone);
  Hollow Point (36 gr copper-plated,
  CCI Mini-Mag HP, 1963) the 9x19 / .45 hollow points' numbers; Hyper Velocity (32 gr copper-plated hollow point,
  about 1640 fps, CCI Stinger 1976; the brand is not named) damage x1.25, crit damage x1.1, sound x1.1, wear one in N
  x0.8. Hot Brass: the .22 casing, pressure 0.7 / 1.3. Ammo Maker: `22LRSS` (3 grains of 22LR's 4), `22LRHP`
  (`BulletHandgunSHP`), `22LRHV` (6 grains, SHP). Art (make_22lr_art.py `LOADS`): GoM's tip paint from f 0.28 in its
  5.56 colours (SS blue, HP green, OP violet for hyper velocity) over a lead (subsonic) or GoM-copper bullet; the
  bullet's f comes from the mesh position behind each `bullet_texels()` texel (`bullet_fractions_22`), as the case
  shares its UV island. Boxes: `layout_22lr` with the frame, lid flap, ribbon and side in the load colour (SS / HV:
  GoM red hue-swapped to the tip; HP: GoM's 9x19 red, since HP green would read as the plain box), the ribbon naming
  the load, the sticker in GoM's colours for it; the plain box and round are byte-identical to before. Regenerating
  RoundTooltips.lua also added the SS190's lines (piercing, up to 2), which it had lacked since the 11-03 move.

## Special rounds audit (both mods, 2026-11-25; built the same day, played)

- **What** (user, 2026-11-25: "can we audit all calibres? Can we see if we all have missing special rounds for
  each?", then "Why did you list them if you don't know it exists? Confirm pls." and "Can we implement all?"):
  every calibre of GoM, the main mod and Post-93 checked for real loads that play differently (no tracers, match,
  training, smoke or less-lethal); each load confirmed to exist on the web before building (sources in the
  conversation; dates in TODO.md "Special rounds audit"). Dated before 1993 = main mod, later or undated = Post-93
  (memory: later loads go to Post-93, never dropped). Complete before: 5.56x45, .45 ACP, .22 LR, 5.7x28, 40mm.
  Not built: a separate .30-30 soft point (user dropped it). The 9x39 PAB-9 was skipped on my own recommendation
  and the user objected ("i didn't agree to skipping anything"): built the same day. "Implement all" means all.
- **Main mod** (gen_scripts.py ROUNDS; new CALIBRES 762x51, 545x39, 762x54, 38, 357, 44 with GoM's box weights):
  7.62x51 M61 and .30-06 M2 (`GunsOfTien_RifleAP`: the 7.62x39 steel core's numbers, pierce 3), 5.45x39 7U1
  (x0.55, sound x0.5, no racking rule: made for the PBS-4) and 7N10 (pierce 4, no tumbling), .38 +P (as the .45
  +P), .38 / .357 / .44 hollow points (`GunsOfTien_HandgunHollowPoint`, the 9x19 HP's numbers), .44 Special
  (`FULL_NAME`: ".44 Special Round", x0.7, quieter, kinder to the gun), 12 gauge flechette (x0.6 per pellet, range
  x1.3, spread x0.6; Ammo Maker part `GunsOfTien.Flechettes` from 20 nails + pliers + file, its box and carton like
  the birdshot's; art = the birdshot pellets in steel, so it reads as pellets, not darts), 7.62x54R B-32
  (AP numbers + Incendiary.lua). The plain 7.62x54R joins the RealisticPiercing list (pierce 2, as 7.62x51).
  **Spelling follows GoM, place by place** (user, 2026-12-18: "let's follow GoM's way. we use those names in the same
  places as well"): item names say "7.62x54mm" (round, boxes, magazines, mount), "Uses ..." / "Requires ..." tooltip
  lines say "7.62x54mmR". Ammo Maker recipes say mmR as its own do, Hot Brass ones name the item. One round, one family.
- **Post-93** (gen_post93_ammo.py ROUNDS, its CALIBRES now take GoM's calibres with per_box 20 / 25 / 50, box
  meshes and GoM's weights, and open / pack recipes per box size `GunsOfTienPost93_OpenBoxOf<n>Bullets`):
  4.6x30 DM21 (x1.1, no pierce), 9x18 PMM (as +P+) and RG028 (`GunsOfTienPost93_PistolAP`, pierce 2), 9x19 7N21
  (pierce 2, full damage, +P+ wear), 5.45x39 7N22 (pierce 5), 7.62x39 hollow point (x1.15, crit x1.25 / x1.1),
  7.62x54R soft point (the main mod's `GunsOfTien_RifleSoftPoint`) and 7N13 (pierce 3), .30-30 FTX (x1.15, range
  x1.15), .50 AE hollow point, 9x39 PAB-9 (x0.95, pierce 2: a worse penetrator than the SP-6's x0.9 / 3). Rule (user, 2026-11-25:
  "whatever has a higher pierce tech will get more pierces but lower damage of the family"): within a
  calibre, more penetration = more targets and less damage; so 7N13 x0.85 / 5 (the B-32, 4 targets, left this rule 2026-12-18: x0.01, crit chance x0.3, crit damage x0.5 as Dragon's Breath, the fire kills),
  7N21 x0.9 like the pistol AP. GoM's own 5.56 Overpressured (x1.5, 2 targets) breaks it; 12 gauge Dragon's Breath (2026-12-07, matched to reality: x0.01 (user, after play: "Make it 0.01"), range x0.75, spread x2.5, wear x0.7 + Incendiary.lua; sparks + orange light in Post-93's DragonsBreathSparks.lua: vanilla's per-ammo tracers read only the game folder's media/effects, so the sparks are a hidden item drawn with Render3DItem, unlit by the laser shader (the model renderer lights by square otherwise; rotation >= 0 skips the lit world item atlas), tinted per draw to cool from white-yellow to red, turned along the flight by a yaw offset of 90 (the round mesh already lies flat); the lights are vanilla's muzzle flash kind, IsoLightSource with a life = native temp light that fades and removes itself (a muzzle flash, then a glow travelling with each half of the spark cloud every 100 ms, ~10 a shot: every new light relights, so none per spark) (a plain addLamppost + removeLamppost did not show); relayed by the server to other players).
  Post-93 lines are hand-written in its Tooltips.lua; the main mod's come from gen_round_tooltips.py (NOTES for the
  7U1, .44 Special, B-32).
- **Ammo Maker**: every load has its own type (copies; AP loads copy Ammo Maker's AP types, since its own type may
  carry another mod's round and one recipe serves one type), mapped in each mod's AmmoMaker.lua.
- **Incendiary** (`shared/GunsOfTien/Incendiary.lua`, user: "We can add incendiary rounds then"; traced in the 42.22
  jar): a hit (OnHitZombie, the shooter's machine only) with a gun whose AmmoType is the B-32 (100 %, every pierced target, 10 s; user, 2026-12-18: "game-y route", like Dragon's Breath; was 25 %, 3 s) or Dragon's
  Breath (per pellet 80 % at 3 tiles or closer, falling to 50 % at the gun's MaxRange, linear between; 10 s, user 2026-12-07) lights the zombie. `SetOnFire` must run on the zombie's owner: the owner's ZombiePacket
  flag IsOnFire lights or puts out every other copy (NetworkZombieVariables.setBooleanVariables), so a client
  sends `GunsOfTien/ignite {id}`, the server checks the sender's gun and 80 tiles, marks the zombie and
  broadcasts `burn {id, ms}`. The burns are the server's (user: "Can we not make the burns owned by the
  server?"): every machine keeps the same id -> end-time table, and whichever runs the zombie now (client: not
  `isRemoteZombie()`; server: `getOwnerPlayer()` nil; single player: always) lights it, sets the rate and puts it
  out every 100 ms, so a change of owner mid-burn carries on. The damage cannot be the server's: the owner's
  ZombiePacket overwrites the server copy's health. Single player keys the table by the zombie (no online IDs).
  A burning zombie loses health until it dies (`ReduceHealthWhenBurning`, owner only, never goes out). No ground
  fire: the server / single player copy gets `setFireSpreadProbability(0)` (SpreadFireMP / SpreadFire roll it),
  and `OnZombieDead` (fired in `onKilled`, before `die()` makes the corpse, whose constructor starts a fire on
  its square when `isOnFire`) puts it out and gives the spread (6) back. Burns from the last hit (user; a client re-sends `ignite` for a zombie at most once a second)
  at fireKillRate 0.196 on the machine that lit it (0.068 until 2026-12-19, user: "4 burns kill" a normal zombie; raised when tough ones outlived it),
  the round's own time since 2026-12-07 (`ROUNDS[...].ms`: both 10000 since 2026-12-18; every lighting hit sets
  the end to now + ms on every machine). **What the rate is worth** (42.22 `ReduceHealthWhenBurning`, traced
  2026-12-07): a zombie loses fireKillRate / 20 x `GameTime.getMultiplier()` per update on its owner, about rate x
  2.4 health a real second (the multiplier carries 60 / fps x 0.8), so 0.068 = 0.163 a second: 10 s = 1.63 (0.196 since 2026-12-19: 4.7, kills a tough one in ~8 s), which
  kills a fragile zombie (0.5-0.8), not a normal one (1.8-2.1) or a tough one (3.5-3.8; random toughness 0.5-3.8);
  the tooltip's "enough to kill most zombies" was wrong and now reads "each hit restarts it". The chance is no step:
  `chanceAt` is a straight line (a 12-range shotgun x 0.75 = 9 tiles: 80 % to 3, 70 % at 5, 60 % at 7, 50 % at 9).
  Players cannot be lit by it (only `OnHitZombie` starts it; fire passes from no character to another in vanilla),
  so PvP is untouched. The user kept the timer over a burn-until-dead (2026-12-07: "let's keep the timer"). **Spreads by contact** (user, 2026-12-19): a zombie 1 s on a burning one's square or within 0.5 tiles (same level; sprinters side by side count) catches it for 10 s and passes it on; server / single player decide (`spread`, every 100 ms, the 3x3 squares' moving objects), clients get the usual `burn`; tests/incendiary_test.py covers it.
  then `StopBurning` there and vanilla's 0.0038 back; the spread comes back once the server's copy is out (or
  1 s later). **Another fire always wins** (user, 2026-11-26: "another kind of fire source ALWAYS overwrites
  it"): a zombie already burning ignores our hit, and one of ours on a square with `IsoFlagType.burning` (what
  vanilla's `FireCheck` lights zombies from: Molotovs, any ground fire) is handed over on every machine (no end
  time, vanilla rate, spread and corpse fire back, never put out by us). Checked in lupa against mocks (single
  player and dedicated server). **Recycled zombie objects** (42.22 `VirtualZombieManager.reuseZombie` ->
  `IsoZombie.resetForReuse`, on despawn and removal): the reset wipes mod data and the online ID but keeps
  `fireSpreadProbability` and `fireKillRate`, so every machine keeps the objects it changed (`touched`) with the
  mark in their mod data; dead or mark gone = vanilla numbers back and its burn dropped (lupa: single player
  mid-burn, server, owner client).
- **Art**: make_art.py (GoM-template rifle and revolver boxes; the revolver / .50 boxes' own print colour, an
  `accent` hue range, takes the load's hue as GoM's red does on the 9x19 / .45 (user: "why didn't we recolor"),
  the .357's copper tray kept (`keep`, icon pixels mapped to texels by the camera); the .50 AE hollow point
  barely changes, its box already GoM's hollow point green. Also on Windows the labels render in Arial Bold, not
  the Mac's Arial Narrow, so a full make_art.py run changes every released box's label: put those back,
  and compare images with RGB and alpha separately (an RGBA difference's getbbox reads only the alpha),
  new schemes LEAD, API, FTX, the shells by hue: flechette teal, dragon's breath orange; `ROUNDS_POST93` /
  `BOXES_POST93` into Post-93's textures), make_762x25_9x18_art.py (PMM, RG028), post93/make_ammo_art.py (DM21),
  make_ammomaker_art.py (flechette pouch and box; its Ammo Maker path now finds the Windows install).
- **Not done**: playing any of it; the ignite relay under lag. Flechette art redrawn as darts 2026-11-26 (user:
  "let's make the flechette icon properly"): four finned darts in Ammo Maker's arrow-head chrome, box lid without
  the birdshot's shot size.

## 7.62x25mm Tokarev and 9x18mm Makarov (main mod, 2026-11-25; built overnight, played)

- **What** (user, 2026-11-25: "implement the Tokarev and Makarov ammunition. Be sure to design the ammo boxes and
  bullets properly", ahead of the TT-30 / PPSh-41 release and the 9x18 guns): calibres of their own in the main mod
  (Soviet service rounds of 1930 and 1951). Items `GunsOfTien.762x25_Bullet / _Box / _Carton / _Crate` and
  `9x18_...` ("7.62x25mm Tokarev Round" ..., "9x18mm Makarov Round" ...), AmmoTypes `gunsoftien:bullet_762x25`,
  `bullet_9x18` (registries.lua), Gunworks families "7.62x25mm" / "9x18mm" (the rounds only; their guns' magazines
  join where they are defined), Ammo Maker's own `762x25Tok` / `9x18Mak`, Hot Brass casings of our own on its
  5.7x28's and .380's meshes (it has none for these calibres; see "Casings of our own"). Boxes of 50, GoM's carton and crate, the main mod's recipes (`EXTRA_50`).
  `gen_scripts.py ammo_762x25_9x18()` (items_762x25_9x18.txt, models_762x25_9x18.txt, names).
- **Loads, real and pre-1993 only** (Wikipedia's lists, which date none of them; the services' dates): Tokarev
  plain = the Soviet P (85 gr lead-core FMJ), **Steel Core** = the Soviet Pst (57-N-134s; profile as the 7.62x39
  steel core's with piercing 2), **Subsonic** = China's heavy pointed round for the suppressed Type 64 (the 9x19
  subsonic's profile). Not built: the Czech "M48 hot load" (no source found), the Tokarev hollow points (no date).
  Makarov: the plain round only (the standard 57-N-181S); every special load that could be dated is later (PMM
  57-N-181SM 1994, RG028, SP-7, SP-8, 7N25), so Post-93 material, with the PP-9 Klin. Ammo Maker: `762x25TokAP`
  (its BulletHandgunSAP), `762x25TokSS` (8 grains of 12).
- **Tokarev Hollow Point in Post-93** (user, 2026-11-25, on hearing none was built for want of a pre-1993 date:
  "Then include them in post 1993. What stopped you?"; my answer: I read "no date" as "leave it out" instead of
  "Post-93"): `GunsOfTienPost93.762x25_Bullet_HollowPoint / _Box_ / _Carton_ / _Crate_` "7.62x25mm Tokarev Hollow
  Point Round" ..., ammo id `gunsoftienpost93:bullet_762x25_hollow_point`, added to the main mod's "7.62x25mm"
  family by Post-93's Ammunition.lua with the 9x19 / .45 hollow points' numbers and no piercing; written by
  gen_post93_ammo.py (calibre `762x25`, the main mod's weight and mesh scale); Ammo Maker `762x25TokHP` (its small
  handgun hollow point bullet); Hot Brass the 5.7x28 casing; art from make_762x25_9x18_art.py (`POST93_TOKAREV`,
  GoM's hollow point green on the same round and falcon box, written into Post-93's textures). Never loot, as the
  add-on's other special loads. Not played. The rule for later: a load with no date found before 1993 goes to
  Post-93, it is not dropped.
- **Loot by Extend Loot Areas** (user, 2026-11-26, asked where the Skorpion and Kedr had been put: "Extend Loot off
  should be lore accurate while extend loot on should expose the guns to loot distribution regardless of lore",
  and "Don't forget the standard rounds ammo boxes. they should also be lootable"). The rule for every gun and
  round from now on: **option off = where the thing would really have been in Kentucky in 1993; option on = widely
  found**. I had put both guns in GoM's short SMG spawner (gun stores) and the Kedr in the Russian one too, which
  was wrong twice: no gun store sold either, and with the option on the Russian spawner goes onto zombies' backs
  (ExtendLootAreas.lua `EXTENDED_SLOTS`), where a holstered gun must never hang. Now: off, the Skorpion and the
  Kedr are smuggled guns in `World_Russian_Rifle_Spawner` (on no zombie while off); on, they leave it for
  `World_Short_SMG_Spawner`. A kit can carry a third field, "lore" or "extended" (main Loot.lua
  `UZI_ALTERNATIVES`; Post-93 `LORE_GUNS` / `EXTENDED_GUNS`). **A holstered gun goes in no spawner that reaches a
  back slot in either setting.** Loose plain-round boxes and cartons of both calibres (`WORLD`, fifth field): off,
  beside the 9mm ones in gun store lists only (share 0.05: Chinese surplus came in with the pistols); on, in
  every list. The special loads stay Ammo Maker's. Checked in lupa (scripts/loot/dump.lua with the post-merge
  handlers fired): off, gun store lists only; on, police storage and homes too. The loot pages show each gun
  under the Russian guns and, as an Extend Loot Areas extra, under the short SMGs; they cannot show that it
  leaves the Russian spawner when the option is on.
- **Art** (`scripts/make_762x25_9x18_art.py`, sheet `docs/762x25_9x18_art_sheet.png`): rounds on GoM's meshes, the
  Tokarev on 57x28_Round (scale 0.0129, its 34.9 mm against 40.5) with the case in tombac (the Soviet steel case
  clad in copper alloy) so it is no 5.7x28, the Makarov on 9x19_Round (0.0135) with the grey clad-steel case; tips
  in GoM's AP / SS paints. Boxes from GoM's 9x19 box (`make_ammo_art.make_box`, whose tray heads now take a
  calibre's `tray` colour), each calibre its own layout and a fierce animal, approved by the user (2026-11-25:
  "let's go with your recommended"; the made-up makers' names SAKER and TUSKER dropped 2026-12-16 by the
  no-animal-names rule: "TOKAREV" on the band, "PISTOL" up the panel instead): 7.62x25, a falcon's head (`draw_falcon`; a stooping
  falcon was tried and read as a quill at 25 texels) on an olive surplus face with a diagonal band; 9x18, a
  boar's head with tusks (`draw_boar`) on a cream face with a tall red panel. Brown Bear, Silver Bear, Golden Tiger
  and Wolf are real Russian ammo brands: no bear, tiger or named wolf.

## PS90 Carbine (Post-93, 2026-11-03)

- **What** (user, 2026-11-03): `GunsOfTienPost93.PS90`, "PS90 Carbine" (first built the same day as a "P90
  Carbine", item `P90C`, from the user's stylised render `docs/p90c_render.png`; the user found it "horrible", gave a
  photo of a PS90 with an M-LOK handguard and had it renamed: "this handguard was made for PS90"). A gun of its own,
  not a part on the P90 TR (`isTwoHandWeapon` / `getSwingAnim` read the item script, so one item cannot turn
  two-handed). **Rifle-held** (two-handed, Rifle swing), so modelled upright; Auto / Single at 900 rpm (the user's
  choice when it was the P90 Carbine; the real PS90 is semi-automatic), spread 0.05 / 0.9 against the TR's 0.06 /
  1.1; the P90's magazine, mount device and SP90; loot shares the TR's alternative (one of the two, in the
  Anachronistic and police SMG spawners).
- **Reference**: the user's photo, `references/ps90/ps90_right.png` (git-ignored, rights unknown: the preview sheet
  shows only its silhouette): a black PS90 from the right, muzzle left, 1200 px. Scaled into the TR photo's (L, H) by
  the body they share: the trigger loop's and the belly's flat bottoms (L 152 / 277.5, 210 px apart) give 1.672 px
  per mm, the butt's back then lands within 2 px of L 500 and the bore within 1 mm. Read on a 1 mm grid over crops
  (`L = 152 + (x - 570) / 1.672, H = (764 - y) / 1.672`). Silhouette overlap 0.895 (the photo's drop shadow and its
  different receiver top make most of the rest).
- **Shape** (build_ps90.py, its tables): the TR's body, black; the PS90's cheek riser on the butt (L 364-487, up to H
  163.5, its latch slot and screws painted); the long slotted flash hider L -164.9 to the handguard's nose at
  L -114 (665 mm overall, PS90 667); the handguard: 3 mm slabs on both sides (x 25.6-28.6) from L 49.5 (over the
  receiver's front column, ahead of the handles at L 69) to the nose, a hand stop hooking down at the front to H 41, a
  long window with leaning ends (L -98 to -26, H 115.5-129) over three M-LOK slots at the bore (32 x 6.5 mm) in a
  raised panel, a raised strap with four detents and a lower ledge, two clamp screws at L 45, a top cover (H 133-136),
  a solid lower part under the barrel. No rails on the handguard (the photo's has none): GoM's optics stay on the
  receiver's rail (L 100, where the photo's red dot sits), its lights / lasers clamp on the side panels (L -70, H
  100), its foregrips under the handguard (L -60); four hidden integral rail parts stand in for M-LOK rail sections.
  `canon` = L -118, 4 mm ahead of the nose, so the P90's mount device and SP90 fit as on the TR.
- **Reload**: GoM's FAMAS one ("famas_rifle", as the AUGs). The user wanted "just the normal rifle stance" and then
  turned down GoM's MP5 reload; GoM has no top-loading reload, the FAMAS is its other bullpup. That node fires
  attachToHand, so the P90 magazine model now has a `Bip01_Prop2` (shared with the TR, whose MP5K reload never
  shows it): Rz 180 . Rx 90 stands it on its feed end, then GoM's STANAG 30 point (build_ps90.py
  `magazine_prop2`). Not seen in game.
- **Stats**: the TR's for the 16" barrel (SS190 ~850 m/s against 715): damage 1.1-1.7, hit 57, aim 40, recoil 11,
  range 40, sight 5-16, weight 2.6 (3.3 kg x GoM's SMG ratio), sound 104 / 30 (the main mod's model: -1.9 dB for
  263 -> 407 mm).
- **Files**: `scripts/post93/build_ps90.py` (Blender, ~1 min; imports build_p90.py for the body profiles and
  painting, its own `hg` material so the TR's painting leaves the handguard alone; `GunsOfTienPost93_PS90.fbx`
  PS90_BODY / _BOLT / _HANDLE, `PS90.png` 256, `ps90_points.json`), `render_ps90.py -- DIR` (also `right_photo`:
  the right side at the photo's scale and centre), `make_ps90_art.py [--renders DIR] [--photo PATH]` (icon with
  the SCARs' rifle camera, sheet `docs/post93_ps90_preview.png` with the silhouette check), `gen_post93_guns.py
  ps90()` (models_ps90.txt, items_ps90.txt, fixing_ps90.txt, names; the P90 magazine / mount / SP90 MountOn in
  items()), `shared/GunsOfTienPost93/PS90.lua` (registries, spawn parts, MountOn), tooltips, loot, Hot Brass.
  Rebuild: build, render, art, `gen_post93_guns.py`, `check_refs.py`, `fit_audit.py`. translations() merges into the
  existing ItemName.json, so a renamed item's old keys stay until removed by hand.
- **Fit** (fit_audit.py): with no rails, the clamps' depth was set by the audit against GoM's own guns
  (`LIGHT_IN` / `LASER_OUT` / `FOREGRIP_UP`): foregrips 0.6-1.7 deep (GoM 1.3-1.5), lasers 0.2 / 1.3 (0.3 / 1.0),
  lights 1.1 (0.6-0.7; the TR's 1.6-1.9).

## Desert Tech MDRx .223 and .308 (Post-93, 2026-11-04)

- **What**: `GunsOfTienPost93.MDR223` "MDRx .223 Semi-Automatic Rifle" (black, 16", side eject) and `MDR308` "MDRx .308
  Semi-Automatic Rifle" (flat dark earth, 20", forward eject), semi-automatic only (FireMode Single, no
  FireModePossibilities, as GoM's AR-15 / M14), GoM's FAMAS reload. Semi-auto pace was RecoilDelay alone (the next
  shot waits for the player's recoil delay = `getRecoilDelay(owner)` to count down 0.625 x multiplier per update,
  ~30 a second); user, 2026-11-11 "fire faster": .223 13 -> 10, .308 16 -> 12. Since GoM's November 2026 update both
  are registered for Gunworks' RealSingle (Post-93 RealSingleFire.lua, 600 rpm), which Sets RecoilDelay 1: one shot
  a click, the script's 10 / 12 no longer pace them. Kept that way (user, 2026-12-10: "MDRx are good now"). Magazines: the .223
  GoM's STANAGs through the main mod's `_GoT` models and its `_Hand` items (HandMagazines, as the SCAR-L); the .308
  `762x51Magazine10/20/25/50_PMAG` ("PMAG 20Rds 7.62x51mm Magazine", the 50 Magpul's D-50, a drum facing front and back: built first facing the sides as Magpul's real D-60 / D-50 do, and the user corrected it, "again", as for the SCAR-H's drum: **every drum in this mod faces front and back**, its axis along the barrel),
  profile "7.62x51mm SR-25", in GoM's 7.62x51mm ammo family (Ammunition.lua), modelled about the feed lips with GoM's
  STANAG `Bip01_Prop2`. Muzzle: the .223 GoM's AR family at `canon` = muzzle + 28.8 (the SCAR-L's), the .308 the
  SCAR-H's mount + SOCOM762-RC at the compensator's rear (their MountOn in scar_items()). Hidden
  `MDR_Integrated_Rail_Up / _Down` parts (shared; the .308 uses only Up) as on the PS90; the sides take GoM's optional
  rails (below). **No GoM bipod** (user, 2026-11-04: "the MDRx has a different bipod system": Desert Tech's own bipod clamps to the handguard, the store's "BLK LBL ALX Handguard Bipod"): GoM's Bipod_Deployed / _Folded are left out of the MountOn, the rail rule, the model's points and the found-gun parts. First asked as "a foregrip or a bipod, not both" (GoM's bipod with its legs spans L 69-177 under the handguard, over the foregrip at L 150); Gunworks' `UpgradeExclusives` would have done it only for every gun at once (it pairs part types, and GoM's M4A1 / G36 take both), so a wrapper of its `IsBlockedByExclusive` for the MDRs was written and dropped. Lua: `shared/GunsOfTienPost93/MDR.lua`; loot one
  Anachronistic alternative each with GoM's civilian `223_Box` / `308_Box` (GoM packs its AR-15 with `223_Box`), the
  D-50 in the high-capacity tactical spawner; Hot Brass (the .223 the AUG A3's values, the .308 gentle, forward and
  right, forwardOffset 0.36); tooltips.
- **Reference and scale**: Desert Tech's FDE left-side product photo `references/mdr/deserttech/c196b688...jpg`
  (labelled "308Win 20"" on their site but a 16": its top rail's crossbars read 22.0 px apart, 2.2 px/mm, and the gun
  is then 707 mm, the 16" FE's published 698.5), traced with `trace_outline.py --length 698.5 --muzzle right
  --threshold 225` (2.226 px/mm; height 198.5 mm against the published 200.4). L = (1577 - x) / 2.2262, H = (671 - y) /
  2.2262. The 20" .308 is the same chassis with the barrel 101.6 mm longer and the Ratchet compensator moved out. Bore
  H 153.4 (the compensator's axis), origin (L 388, H 104) where the grip's back meets the trigger housing.
  Silhouette overlap with the traced photo 96.5 % (make_mdr_art.py, from the handguard's nose, the magazine left out).
- **Magazine point** from Midwest Gun Works' photo of a black 16" .223 with a PMAG 30 (`references/mdr/retail`,
  2.0845 px/mm, its grip bottom at y 1023): the magazine shows L 458-525 at H 59, its bottom at H -40. GoM's STANAG 30
  mesh (at our size) has its front at y +32 and rear at -30 at that depth, so the lips are at (L 490, H 128) (31 mm
  under the bore; GoM's STANAG is 7 % shorter than a real PMAG 30, so its bottom ends at H -34).
- **Model** (build_mdr.py, slabs on the photo's profiles): the polymer chassis (butt, magazine well, trigger
  housing), the aluminium upper over it (half widths 25.0 / 25.6, so no coplanar faces), the cheek riser and rubber pad,
  the handguard with its upper M-LOK row cut through (the photo shows daylight through them; the lower row painted),
  the grip, the trigger guard and trigger, the black block ahead of the upper's rail, two picatinny runs (upper L
  242-470, handguard L 117-225). The rear side panels (L 473-624, H 140-162.5, black): the forward-eject chute on both
  sides of the .308 (both photos show one), Desert Tech's plain cover on the .223's left; the right side's panel has
  the carrier's window cut through it (the .223's side-eject port L 480-560, the .308's chute viewing window L
  520-600). `<gun>_BOLT` = a plate over the window's front half, `bolt_fired` = half the window (39.5 mm);
  `<gun>_HANDLE` = both knobs at L 278-292, `handle_back` 110 mm (the slot L 275-410). The ejection details are
  Desert Tech's kits (`mdrx-upgrade-kit_*`): the forward-eject chute is a long black assembly with a latch, the
  side-eject kit a plain cover for the other side and a frame with a long open window.
- **Side rails** (user, 2026-11-04: "optional Picatinny rails on the left and right"; our short M-LOK sections chosen
  over GoM's 125 mm models): GoM's `Picatinny_Rail_Left / _Right` through the main mod's `Rails.Register` (the
  Vectors' way), drawn as `MDR223_RAIL_LEFT / _RIGHT`, `MDR308_RAIL_LEFT / _RIGHT` (build_mdr.py
  `build_side_rail`: five crossbars, 48.8 mm so they sit 2 mm from both ends and two M-LOK screws fill the outer gaps;
  base 1.5, crossbars 3 proud: the Vectors'), origin on the handguard's side face. The .223's on the stock
  handguard's lower M-LOK row (L 133.5, H 157.5), the .308's on the ALX's 3 / 9 o'clock row over its third column
  (L 97.65, H 172.4). Lights 0.0007 out from the crossbar faces, lasers 0.0018 out and 0.0008 lower (the Vectors'
  relations); found guns get them with ":PRL" / ":PRR". They replaced the hidden `MDR_Integrated_Rail_Left / _Right`
  (removed with their names: the MDRx was unreleased).
- **BLK LBL's ALX bipod handguard on the .308** (user, 2026-11-04, "built in" chosen over an optional part; the .223
  keeps the polymer one). Desert Tech's store photos of the 16" FDE (`references/mdr/alx`, its page
  `deserttech.com/wlvrn-mdrx-alx-bipod-16-handguard-bipod-blk-lbl-fde.html`, images under `/api/media/<id>/original.png`):
  9" (228.6 mm), 1 7/8" across, legs 6 1/4"-9 1/8", aluminium with carbon fibre inner legs, M-LOK at 2, 3, 9 and 10
  o'clock. Read on a mm grid over 6f9266eb.png (7.826 px/mm, L = 67 + (1856 - x) / 7.826, H = 197 - (y - 210) /
  7.826): it lines up with the stock handguard (nose L 67-70, rear tucked to L 294.5, rail top on RAIL_TOP), its rail
  starts at L 229.5 with a shelf (H 186.4) under the MDRx's black front block, body bottom H 125, leg window H
  128.8-149.7 from L 79.5 to 247.5, leg pivot (88.5, 139). The 20" is that stretched 101.6 mm ahead of L 125
  (`fwd`), two more M-LOK columns (14 mm webs) and a second lower slot; its legs are the 16"'s (Desert Tech lists
  one leg height for every length), so its leg window ends with them (rear edge 101.6 mm earlier, L 142.4-145.9)
  and the underside behind is closed. Its nose (L -31.6) is 4 mm behind the Ratchet
  compensator and 20 mm behind the SOCOM762-RC's rear. Built as part of the body (`build_alx`, material `alx`):
  the outline slab with the slots cut through, the window's notch open across the full width, thin side lips under
  it, a bracket and pin for the legs at the nose, the ribbed release paddle (ribs as geometry) on both sides in the
  nose's cut-out. Legs `MDR308_BIPOD_FOLDED / _DEPLOYED` (gun space at `integrated_bipod`, the HBAR's way, on
  their own `MDR308_BIPOD.png` 512: the gun's 256 gave ~3 mm texels and lost the grooves), detailed from the
  user's photos (Firearmland's FDE ALX deployed, a black MDRx standing on one): per leg a 19 x 20.4 mm extruded
  housing (bevel 3) from the knee to 125.5 mm from the pivot with painted diagonal grooves (2 mm, 7 mm pitch) and
  the grey latch in its recess near its end, a knuckle r 8.5 with a Torx screw head, a carbon inner leg (r 6, 2/2
  twill painted) drawn out 55 mm when deployed (of the 73 the 6 1/4"-9 1/8" range allows), a round rubber foot
  (r 8.5, ringed, chamfered tip); folded the inner leg is home and the foot ends 155 mm from the pivot (the 16"
  photo: housing to L 214, foot to L 243.5). The first build's 257 mm legs filling the 20" channel were a guess and
  put the feet 50 mm too low. Deployed = 93 degrees down (feet a little forward) and a 45 degree V seen from the
  front (user, 2026-11-04: "nearly 45 degrees"; 8 degrees each was too straight): the knuckle and neck stay upright
  inside the nose and the housing splays 22.5 degrees from a knee 19.5 mm below the pivot (`leg_xf(..., knee=True)`;
  splayed from the pivot it cut through the side lips, and from 16 mm its inner top corner, rising 3.6 mm as it
  turns, grazed the nose's bottom edge), feet at H -58, 178 mm across their outer edges (just under the D-50's base at -51, as the
  user's photo stands with the magazine clear of the table). Painted in each leg's own frame (`paint_legs` inverts
  `leg_xf`, the knee frame below the knee). No foregrip on the .308 (the folded legs fill the channel; the closed
  underside behind it has none either). Lua (MDR.lua): Gunworks' FoldingBipod
  (`BipodIntegrated`, found folded), GoM's rail bipod stats (as the HBAR's, without its spread modifier: semi-auto
  only), BipodSystem stance; tooltip state lines as the HBAR's.
- **Slab holes and bevels** (found on the ALX, 2026-11-04; and on the Five-seveN, UCP, MDRx and UMP guards in the
  2026-11-13 trigger audit, where an opening's top within two bevels of the guard's hidden top edge closed the
  opening and buried the trigger: keep a hidden top edge well up inside the frame): `kit.slab` offsets every loop of its 2D curve by the
  bevel into the material, so two holes (or a hole and the outline) closer than twice the bevel make crossing loops,
  and Blender's curve fill flips inside out (the window filled, the wall above it empty). The ALX's rows are 2 mm
  apart: bevel 0.6, not 1.2. Holes must also wind as `stadium()` does (counter-clockwise in L, H).
- **Fit** (fit_audit.py, 2026-11-04): GoM's lights and lasers on the new side rails sit as on the Vectors (lights
  1.0 / 1.3 deep, lasers 0.5 gap / 1.2, GoM's 0.6-0.7 / 0.3-1.0); foregrips on the .223 as before; the bipod at L
  95 of the first build was dropped with GoM's bipods. Overlaps of the legs with the body (BVH, exported FBX) are
  only the pivot pin and bracket inside the knuckles, the knuckles seated against the nose's inner wall (as the
  photo's hinge block) and the barrel inside the channel. No flag left on the MDRs.
- **Files**: `scripts/post93/build_mdr.py` (Blender, ~1.5 min: both FBX (bodies, bolts, handles, side rails, the
  .308's legs), `GunsOfTienPost93_PMAG_magazines.fbx`, textures (the legs on `MDR308_BIPOD.png` 512),
  `mdr223_points.json` / `mdr308_points.json`),
  `render_mdr.py -- DIR` (its own copy of render_scar.py's helpers: render_scar runs its main() on import; `*_rails_*`
  and `MDR308_alx_*` views), `make_mdr_art.py [--renders DIR] [--photo PATH]` (icons with the
  SCARs' cameras, the PMAGs with the MP7 magazine light, the D-50 with the MP7 drum's; `docs/post93_mdr_preview.png`
  with the photo's silhouette: .223 96.5 %, .308 93.1 % since the ALX), `gen_post93_guns.py mdrs()` (models_mdr.txt,
  items_mdr.txt, fixing_mdr.txt, names). Rebuild: build, render, art, gen, `check_refs.py`, `fit_audit.py`. On
  Windows the rebuild rewrites the PMAG FBX, textures and icons with byte noise only: restore them from git. On the Mac the art script needs numpy on
  PYTHONPATH (not `-I`).

## HK416 D14.5RS (Post-93, 2026-11-13; played 2026-11-14)

User, 2026-11-13: the standard HK416 first of the HK416 / HK417 set. The first draft (one drawing, one side photo)
was rejected: "gather MANY images of different angles of the gun" (rule in "Decisions taken with the user"). Rebuilt
from 28 references in `references/hk416/` (SOURCES.txt, contact_sheet.png): IMFDB side views (the clean left side of a
D14.5RS, `imfdb/HK416_14.5_Current.jpg`, is the measuring reference), H&K's August 2007 operator's manual (both sides,
the upper with the rail system off, the rail's line drawing and rear cross-section, the diopter sight exploded; images
out with PyMuPDF installed to the scratchpad), the licensed VFC D14.5RS and HK416D replicas (3/4 views from both ends,
close-ups), the HK416N photo and the user's photo. No straight top or front view exists among them.
- **Model** (`scripts/post93/build_hk416.py`): GoM's AR15 at its own size (an M4-sized AR, nothing grown): its
  receiver, flat top, buffer tube, bolt and charging handle kept; its A2 stock, A2 grip, fixed rear sight block (the
  flat-top rail is carried to the receiver's rear in its place) and everything ahead of the receiver replaced. The
  photo maps at 1.69 px a mm along and across, read off GoM's receiver (end plate x 1040 = 11.4 mm behind the grip,
  upper front x 690 = 218.5, bore y 131.5); its muzzle lands at 618.5 against GoM's M4A1's 611 (the same 14.5"
  barrel). GoM's receiver sits 9 mm lower over the bore than the real one, so the rail system and sights are measured
  from the receiver's flat top (70.9), everything else from the bore (42.78). Rail system to 447.6, its bottom
  crossbars at 11.8, side rails at 38.1; four oval slots over and under each side rail (dark plates on GoM's
  near-black texture patch, `DARK`), QD cup, lock boss; gas block with the MP5-type front sight; the barrel stepped
  8.3 / 6.8 mm; GoM's birdcage stretched to the photo's 54 mm as H&K's flash hider (canon 564.7, muzzle 618.5);
  H&K's grip traced (`loft_z`, horizontal sections); H&K's stock (`HK416_STOCK`: housing, lower body, butt with
  ribbed pad and sling loop; diagonal ribs on the lower body were tried and removed, user: "Remove this weird
  thing"); **selector labels** (user, 2026-11-13: "as an HK ... the red labels ... an important detail"): GoM's AR15
  texture has no red or white, so they are a node of their own, `HK416_MARKINGS`, on our 32x16
  `textures/weapons/GunsOfTienPost93/HK416_MARKINGS.png` (make_hk416_art.py), drawn by a ModelWeaponPart line on the
  always-fitted `HK416_Integrated_Rail_Left`: red single shot above the pivot, white safe ahead, red auto behind,
  read off the photo round H&K's pivot and placed round GoM's (each plate 0.3 mm off the receiver, found by a ray),
  on both sides, with GoM's selector boss and lever mirrored onto the right (H&K's selector is ambidextrous) where the photo has it at `stock_folded` (all the way in) and 75 mm back at `stock`.
  The earliest 2004-05 guns had the M4 stock and an A2-type grip; the H&K stock and grip are what every later D14.5RS
  photo and the replica show. Review: `render_hk416.py`, `make_hk416_preview.py` (docs/post93_hk416_preview.png),
  icon `make_hk416_art.py`.
- **Iron sights follow the optic** (user, 2026-11-13: "is it possible to have different iron sights when a scope or
  sight is installed?", three states): three bodies `HK416_BODY` (both up, as every photo), `_RD` (rear folded: a red
  dot or holographic sight, the front seen through it), `_FD` (both folded: a magnified scope), as models `HK416` /
  `HK416_RD` / `HK416_FD` with the same points. Gunworks' `ConditionalModel` (a StatsFactory layer that sets
  `WeaponSprite` on every ReapplyAllModifiers: equip, attach, detach, load; the sprite is saved per gun) matches the
  Scope slot's full type against `RED_DOTS` / `SCOPES` in `shared/GunsOfTienPost93/IronSights.lua` (was HK416.lua);
  GoM itself never does this. Folded, the rear sight drops to a block 3.5 mm over the rail (7 mm until the audit of
  2026-11-13 found the OKP-3, Elcan, PSO-1, LR4X and LR10X in it), and two more bodies take the rear off for the
  Kobra, Elcan and TR06X, whose mounts sit on its spot (`HK416_RDX` / `HK416_FDX`, section "Iron sights under
  optics"); optics sit at 150 mm; fit_audit reads the sights-up body and flags the Elcan.
- **Wiring**: `gen_post93_guns.py hk416()` (models / items / fixing_hk416.txt, names), `HK416.lua` (STANAG profile,
  850 rpm, GoM's AR bolt / handle table and "ar15_rifle" with `boltCatchAfterEmptyInsert`, FoldingStock + the SCARs'
  stock stats, integrated rails, spawn table, MountOn appends; its sight states in IronSights.lua), Tooltips.lua, HotBrass.lua (the
  SCAR-L's / M4A1's values), Loot.lua (the SCAR-L's spawners). check_refs and the Lua syntax check pass.
- **Foregrip and bipod** (user, 2026-11-18: "they seem to go over each other"; HK417s too): GoM's bipod mesh reaches
  58.5 mm behind its point (clamp -21.5 .. +21.6), its foregrips about ±24 mm, and GoM's AR15 spaces the points 93.5 mm
  (11 mm between them). So the bipod's clamp ends at the rail's front and the foregrip sits 93 mm behind it: HK416
  332 / 425, HK417 355 / 448 (+99 on the Sniper), gap 10.7-10.9 mm (were 370 / 410 and 390 / 435, fully overlapping).

## HK416 .22 Quad Rail Pistol (Post-93, 2026-11-13; played 2026-11-14)

User: both generations ("WHY NOT BOTH??? MP5 series has a lot of variations itself"), then, while they were wired,
"let's use walther's": only Walther's gen 1 (`HK416QR22`) ships; H&K USA's M-LOK gen 2 is shelved
(docs/shelved_hk416ml22.md; its code stays in the builder, `GENS`). As decided: pistol-held, Auto + Single (then
**semi-automatic only**, user 2026-11-14: "make HK416 pistol semi automatic": FireMode Single, no
FireModePossibilities, as the MDRs; pace was RecoilDelay 6, about 5 shots a second, until it was registered for
Gunworks' RealSingle with GoM's November 2026 update: one shot a click, RecoilDelay Set to 1),
named by their rails, gen 2 in HK bronze, gen 1's can-like shroud an integral suppressor (then, the same day, a plain
loud shroud as on the real gun: "Plain shroud, loud"; sound 71 / 20 on GoM's pistol lines), no suppressor part
(docs/post93_design.md "H&K HK416 .22 LR pistols"). References first: `references/hk416_22/` (SOURCES.txt, contact
sheets per group; about 145 photos found through Bing image search, `www.bing.com/images/async?q=...&first=N&count=35`
works with curl where most gun retailers answer 403).
- **Scale**: the measuring photos (gen1/bing_133, gen2/bing_037, right sides mirrored to muzzle-left, 1800 px wide)
  map to GoM's AR15 receiver by the magazine well's front face (206.7 mm, as on the HK416's photo) and the run from it
  to the trigger guard's opening (71 mm): 3.72 / 3.66 px a mm. The trigger opening, the H&K grip's depth, the upper's
  front and both barrels (from the bolt face) agree; H&K's 425 mm and Walther's 17.2" overall lengths are 6-13 %
  under what the photos give (measured without the flash hider / end cap, it seems). Read photo coordinates off 2x
  zoomed crops with a 10 px grid (a whole 1800 px photo shown at once misread the rear by 150-200 px once).
  `render_hk416_22.py` renders each gun at its photo's scale and framing (`<gun>_photo.png`): laid over the photo
  (scratch only) the handguard, slots, flash hider / shroud, grip, trigger guard and magazine land on the photo's.
- **Build** (`scripts/post93/build_hk416_22.py`, ~10 s): GoM's AR15 receiver as the HK416's (its stock, buffer tube,
  end plate, A2 grip and everything ahead of 212 mm removed; the flat top carried to the rear; the selector mirrored;
  the HK416's traced H&K grip and selector labels), a round end cap where the tube would start (both real ones have
  no buffer tube), then per gun: **QR22** Walther's short quad rail (to 372 mm, the HK416's rail code), the shroud
  (r 18.3 to the muzzle at 444), rail bolt heads, the sling ring under the cap, H&K-style hooded front and rotary
  diopter clamped on the rail; **ML22** the A5-style M-LOK handguard (to 405, half width 25, the photo's three slot
  rows), QD socket bosses, rail locks, the barrel and a 4-prong flash hider (`arc_prism`, to 473), polymer flip-ups.
  Sight states: QR22 `_RD` rear off (any red dot), `_FD` both off (scope); ML22 `_RD` rear folded / `_FD` both
  folded / `_RDX` / `_FDX` rear off, the HK416's rule and fold height (rear folded = 3.5 mm block). Exported turned
  (the Vector SDP's way) as `GunsOfTienPost93_HK416QR22.fbx` / `_HK416ML22.fbx` (BODY + states, BOLT,
  CHARGING_HANDLE, MARKINGS), points `hk416_22_points.json` (turned; magazine / scope / light / laser turn upright
  parts with -180 0 -180). The ML22's body texture `HK416ML22.png` (make_hk416_22_art.py): GoM's AR15 texture top
  left, the same in bronze top right; faces carry a `bronze` int layer (GoM's four big receiver islands, the rail
  extension, the handguard) and `remap_bronze` moves their UVs right.
- **Magazines** (`GunsOfTienPost93_HK416_22_magazines.fbx`, upright, in GoM's STANAG frame at the AR15's `magazine`
  point; `HK416_22_MAG.png`): `22LRMagazine10_HK416` (straight, from the gen-1 photo), `_20` (curved, gen-2 photo),
  `_30` (the 20's edges carried on 42 mm along their curve); each a ladder of sections (quads only), a dark feed slot
  and three screws per side.
- **Iron sights redone** (user, 2026-11-13: "not convinced with the iron sights"): read off gen1/bing_133.jpg at full
  size (3000 px, 6.2 px a mm, `q22y()`), checked by overlaying the photo-scale render: the front a low clamp, a stem
  bevelled at its back and H&K's hood, a 24 mm ring along the bore round the post (`tube_y`), its top 40.8 mm over the
  rail; the rear H&K's diopter, a 20 mm chamfered clamp block, a housing with a rounded back, the 22 mm drum (smooth
  below, knurled above, dark) standing on its front leaning a little forward, its top 38.7 mm over the rail, screws in
  the sides. They had been a box with a cylinder across it and a fork of plates.
- **Wiring** (2026-11-13): `gen_post93_guns.py hk416qr22()` (models_hk416_22.txt: the three sight bodies with
  every turned point, BOLT, CHARGING_HANDLE, MARKINGS drawn through the always-fitted `HK416QR22_Integrated_Rail_Left`,
  the magazines upright with GoM's floor pose; items_hk416_22.txt; fixing_hk416_22.txt; names),
  `shared/GunsOfTienPost93/HK416_22.lua` (profile ".22 LR HK416" in the main mod's ".22 LR" family, semi only,
  GoM's AR bolt / handle table, "handgun2" reload, four hidden rails (foregrips on the bottom one, user: "let it take
  a foregrip"; `foregrip` point at 330 mm, the HK416's rail face + 0.003 rule, added to the builder's points()), `IronSights.Register`, spawn table, MountOn
  appends), Tooltips.lua, HotBrass.lua, Loot.lua (Anachronistic spawner alternative; the .22 LR box and carton beside
  vanilla's 9mm ones in every list). Stats and choices: docs/post93_design.md. GoM's AR bolt catch rule
  (`boltCatchAfterEmptyInsert`) is left off: its `close` step plays `rackClose`, which "handgun2" has no duration
  for (GoMReloads.lua).
- **Icons** (`make_hk416_22_art.py icons()`, after the textures): the gun on the MP7 "gun" camera (fitted on GoM's
  MP5), its turned nodes turned back (`-180 0 -180`) and the 20 at the turned point negated in x and z; the
  magazines on the SCARs' rifle magazine camera with the MP7 magazine light. On Windows the run rewrites
  HK416_22_MAG.png with byte noise only (pixels equal): restore it from git.
- **Fit** (fit_audit, 2026-11-13): it reads the sights-up body, where the Elcan and TA28 go 5-6 into the diopter;
  run again with the model pointed at `_FD` and at `_RD` (a scratch edit of models_hk416_22.txt, restored), every GoM
  optic clears (red dots float up to 1.2 as on the HK416, the scopes sink at most 1.4); GoM's foregrips sit as on
  its guns (in 0.2-1.2) and end about 60 mm ahead of the curved 30's front; nothing else flagged.
  `check_refs.py` passes.

## HK417 Recce and Sniper (Post-93, 2026-11-13; played 2026-11-14; model approved: "it looks great")

User: "start on the HK417 until finished" (TODO's 16" Recce and 20" Sniper); design table in docs/post93_design.md
"H&K HK417". References first (rule above): `references/hk417/` (SOURCES.txt, contact_sheet.png; about 370 photos
from Bing image search and IMFDB, most of them VFC / Umarex licensed replicas, H&K's own press photo the measuring one).
- **Scale** (`scripts/post93/build_hk417.py`): H&K's press photo of a 16" from its left (`bing/b_028.jpg`, 2000 px,
  sights folded, 10-round magazine, stock part way out) at 2.08 px a mm, the mean of three reads within 4 % (trigger
  guard opening 56 mm as on the AR-15; the H&K grip's base 157 mm under the bore as on our HK416; the overall length
  between H&K's 905 / 985). Lengths are anchored on the trigger guard opening's centre (107.7 mm on GoM's AR15), so
  GoM's receiver stays as it is behind the trigger group (the HK416's grip and stock fit unchanged) and is stretched
  ahead of it (`KNOTS`: 135.7 -> 135.7, 218.5 -> 240.2, the upper's front) for the 7.62 magazine well; heights and
  widths grow 5 / 6 % as our SR-25's (`build_sr25.GROW_Z / GROW_X`). Laid over the photo (render_hk417.py
  `HK417_photo`, mirrored) barrel, flash hider, rail, slots, well, grip, trigger and magazine land on the photo's; the
  receiver's top sits a few mm low (GoM's receiver, as on the HK416).
- **Build**: GoM's AR15 as in build_hk416.py (its barrel group, A2 stock and grip and fixed rear sight dropped, the
  flat top carried to the rear, the selector mirrored, H&K's grip, H&K's labels `HK417_MARKINGS` on HK416_MARKINGS.png),
  then per gun (`VARIANTS`): the rail system (to 471.6 / 570.6 mm, half width 25, bottom crossbars 30.3 under the bore,
  side rails at the bore, the photo's oval slots, QD cup, two cover screws), the gas block with H&K's front sight just
  ahead of it, the barrel (r 9.0, stepped to 8.0), GoM's birdcage stretched to the photo's 63 mm flash hider (8 %
  fatter), the diopter rear sight at the flat top's rear (25-58 mm, the photo's). The Sniper from IMFDB's
  `HK417_20MOD.jpg` scaled by its receiver: rail and barrel each about 100 mm longer (`SNIPER_EXTRA` 99, the barrel
  101.6), the front slot group moved forward with them. The stock is build_hk416's at this bore (`HK417_STOCK`).
  Sight states `_RD` / `_FD` only: with the rear at the flat top's very rear, folded, every GoM optic clears it
  (fit_audit run with each model pointed at `_RD` and `_FD` by a scratch edit, max sink 1.5, red dots float up to
  1.1), so no `_RDX` / `_FDX`. Points `hk417_points.json` {"HK417", "HK417S"}.
- **Magazines** (`GunsOfTienPost93_HK417_magazines.fbx`, GoM's STANAG frame at the grown `magazine` point):
  H&K's straight, raked translucent magazines from the photo's 10 (86 mm deep, 100 mm out of the well), the 20 40 mm
  longer along its edges (photos of it: 1.9 times as long as deep); a black base plate square to the slanted bottom
  edge, raised window frames (dark) on the sides; `HK417_MAG.png` (make_hk417_art.py: smoke-grey polymer with darker
  bands where the rounds show, and black).
- **Wiring**: `gen_post93_guns.py hk417()` (models_hk417.txt, items_hk417.txt, fixing_hk417.txt, names; the SCAR-H
  mount device's and SOCOM762-RC's MountOn list both guns), `shared/GunsOfTienPost93/HK417.lua`, Tooltips.lua,
  HotBrass.lua (the Mk 11's values), Loot.lua (one alternative in GoM's two army rifle spawners). check_refs and the
  Lua syntax check pass.

## Iron sights under optics (both mods, 2026-11-13; played 2026-11-14)

User (TODO.md): the HK416 folds its sights under an optic, so go through every gun of both mods that takes one.
Measured with a scratch clash test (fit_audit.py's top part exec'd, then a BVH overlap of each optic as placed against
the body, counting only body faces higher than 4.2 x 0.001 over the gun's `scope` point, i.e. above the rail
crossbars at 3.2; optic undersides over each sight's footprint gave the fold heights). Per gun:
- **Flip-up sights, now three states** (Gunworks' ConditionalModel on the Scope slot, all registered in
  `shared/GunsOfTienPost93/IronSights.lua`, which HK416.lua now uses too): no optic = both up (the gun's own model),
  GoM's seven red dots (`IronSights.RED_DOTS`) = `<GUN>_RD` rear folded, front up (seen through the dot), its seven
  magnified optics (`SCOPES`, the Elcan counted as one) = `<GUN>_FD` both folded; `_RDX` / `_FDX` take the rear off
  for optics whose mount sits on its very spot whatever its height (rear ring or base clamp at or under the rail top):
  SCAR-L Elcan + TR06X, HK416 Kobra (RDX) + Elcan + TR06X (FDX). Guns: **MP7A1 / MP7A2** (H&K's flip-ups, modelled
  up; standing, the long scopes went 11-13 into them), **SCAR-L / SCAR-H** (FN's folding front on the gas block and
  rear on the rail; modelled front up, rear folded, so the default model now has the rear raised), the **four
  Vectors** (KRISS's flip-ups, modelled folded; FD = the builder's body, UP / RD raise them), **HK416**. Every state
  clears every optic of its rule (2026-11-13, after: MP7 fold top 5.0, SCAR rear fold 4.3, HK416 folded rear lowered
  from rail + 10 mm to rail + 3.5 mm in build_hk416.py, which went into the OKP-3, Elcan, PSO-1, LR4X and LR10X).
- **Meshes**: `scripts/post93/build_sight_states.py` makes the MP7 / SCAR / Vector states from the exported bodies
  (each builder bakes its texture with the sights in it): every sight is a mesh island (the builder's slab), found by
  its y range; fold = scale about its base along the gun's up axis to a top height, raise = the same upward with the
  top narrowed (taper, a leaf rather than a block), remove = delete; UVs kept, so the paint is the builder's. Writes
  `GunsOfTienPost93_<FILE>_Sights.fbx` (MP7A1, MP7A2, SCARL, SCARH, VECTOR, VECTORCRB, VECTORSDP) with only the
  states the builder's body is not in; the SCARs' own `SCARL_BODY` / `SCARH_BODY` nodes are now unused by the scripts
  (still what render / art scripts draw). Turned (pistol-held) bodies are turned back first. **Rebuild order**: a gun's
  builder, then build_sight_states.py, then gen_post93_guns.py (`SIGHT_STATES` writes one model per state with the
  gun's points and texture; `sight_state_models()`); the HK416's states stay in its builder (`SIGHT_STATES` there,
  rear `None` = taken off).
- **Fixed sights, left as they are and clear of every optic**: Uzi / Mini Uzi / UZI_2H and TMP (optics on the rail
  between their sights), RPK / RPK-74 (AK sights, optics on GoM's AK side mount), the Grozas (the carrying handle's
  sights, GoM's rail on top), the M249 (rear sight behind the feed cover rail). **UMP45 / UMP9**: the rear sight
  housing is fixed and 12.2 tall; the LR10X, LRX12X and PSO-1 went into it, so their UMP copies
  (`UMP_OPTIC_OFFSET` in gen_post93_guns.py, the part model's own `scope` point) sit 27 / 29 / 30 x 0.001 forward
  (the PSO-1 also raised 5.6 as before), the LRX12X's front ring at the rail's last crossbar; the rest clear.
- **No iron sights to move**: AUG A3 / Para / HBAR (A3 rail, no BUIS), MDRx .223 / .308, P90 TR, PS90. **No optic
  slot**: AUG A1 and SR-25 (integral scopes), main P90 (ring sight), RPD, Micro Uzi. **Pistols** (Glock 21,
  Five-seveN, UCP): fixed slide sights, GoM's pistol sights on its Beretta mount clear them.
- **Mk 11** left as built: its KAC front sight is modelled folded and the rear is GoM's AR15 fixed block (7.2, behind
  every optic's footprint); the real Mk 11 is issued with its scope and folded BUIS, and a raised front over that low
  rear block would not line up, so no states (the PSO-1's side bracket touches the receiver at 7.2, as on GoM's guns).
- fit_audit.py and scale_audit.py read each gun's own model (sights up), so fit_audit still flags the Elcan on the
  HK416's sights-up body; that body is never drawn with an optic.
- **Two states since 2026-12-15** (user: both sights down under any optic, all guns; the rule above in "Working
  rules"). `IronSights.Register` now writes: the `removed` optics -> `_FDX` (the HK416's Kobra was `_RDX`), an
  empty Scope slot -> the gun's own model (`parts = { Scope = { false } }`: Gunworks' `slotMatches` compares the
  slot's full type, `false` when empty, with each list entry), default `_FD`. So another mod's optic folds them
  too (before: sights up). `_RD` / `_RDX` models stay in the scripts and FBX files, unused: a gun saves its
  sprite, and removing the models would leave old saves' guns without one until their next part change. `_FD`
  is `_RD` with the front folded as well, so every red dot clears it. `tests/iron_sights_test.py <lupa dir>`
  runs IronSights.lua on Gunworks' real ConditionalModel (16 guns x 15 optics, each model named must exist).
  Pictures redone the same day with `_FD` bodies: render_ad_guns.py's specs (HK416, HK416 .22, HK417, SCAR-L,
  the four Vectors from their own FBX, both MP7s, the 6.8 guns) and pages preview2, 4, 6, 15, 21, 27, 28 (fonts
  and layout came out the same on this PC; the SCAR-H's bipod is GoM's current dark texture: the `gom` loop now
  falls back to `bipods/Bipod.png`). Not redone: docs/post93_m7_preview.png's red dot pictures (no assembler
  for that sheet on this PC) and the other guns' docs sheets.

## Trigger audit (both mods, 2026-11-13 / 14; played 2026-11-14)


Every gun's trigger was laid over its measuring photo (renders at the photo's scale, the blade's middle compared
row by row; overlays and numbers in the session scratch `audit_A..D`, method in CLAUDE.md "Triggers must sit where
the photo has them"). Fixed and rebuilt (models only; icons not regenerated, the triggers barely show at 32 px):
HK416 / HK416 .22 / HK417s (GoM's AR15 trigger moved forward 6.7-12.4 mm), Vectors x4 (re-traced from the SDP photo:
15-18 mm too far back and curving the wrong way), AUG A1 / A3 / Para / HBAR (Steyr's deep block, it was a hook 17-21
mm too far forward; the opening's top-front corner rounded), RPD (trigger, guard loop and grip front re-traced from
the full photo: the white PNG had lost the guard's bar), Glock 21 and M249 (blades leaned the wrong way; the M249's
housing front was a post 8 mm too low), TMP (blade and the opening's rear wall), Mini / Micro Uzi (5.1 / 5.4 mm back),
RPK / RPK-74 (GoM's AK trigger 3 / 3.6 mm back), SCAR-L (tip curls forward), SCAR-H (4.5 mm back, low confidence),
Five-seveN, UCP, MDRx, UMP (the guard's top edge sat within two bevels of the opening, so the fill closed the opening
and buried the trigger; the top edge now reaches up inside the frame).

The 2026-11-14 fixes below (SR-25, Mk 11, Groza-1 GP-25, Mini / Micro Uzi, MP7, UCP, MDRx; UMP left as is) were
reviewed by the user on one sheet of outline overlays and approved ("these are fine").

SR-25 and Mk 11 (2026-11-14, checked on IMFDB's 4798 px Mk 11 Mod 0 side view, `SR25.jpg`, KAC's lower with the A2
grip and stock): the 2026-11-13 reading (opening 9 mm too tall, front wall 7 mm back) came from the small, downward
angled pic02 and did not hold. The real fault: `build_sr25.py` pinned the landmarks read from the grip's rear top to
GoM's origin, 35 mm behind it, squeezing GoM's grip, trigger and guard to 0.82 (opening 45 mm long against 51, grip
20 % thin, the magazine and everything ahead 35 mm too close to the hand). Every landmark now sits `GRIP_TOP` = 35 mm
further forward (KNOTS, ring, tube, gas block, stud, muzzle, scope, the Mk 11's handguard, sights and part points;
the overall length stays 1118 / the Mk 11's as before), and `align_trigger` moves GoM's blade 4.8 mm forward. Grip
edges, guard pins, the opening's front wall and floor now land within 1-2 px, the blade's middle within 0.4 mm on
three rows. Models and points rebuilt, scripts regenerated; icons and Workshop previews not redone.

Groza-1 with GP-25 (2026-11-14): the opening is not empty. One trigger fires rifle and launcher (selector), a crescent
forming the opening's rear edge (both photos), and the "rod" is its trigger bar across a window behind, closed below
by the frame. `build_groza.py` now builds that from wl_groza1_gl.jpg on the L / H grid: the opening 30.5 mm at L 156.5
(was 34 at 148), the crescent, the window and bar, the frame's bottom at H 96 (was 90) and its rear edge 10-15 mm
further back. Laid over the photo, all within about 1 mm but the opening's lower front corner (the photo's is squarer,
3-4 mm). The atlas is repacked (GROZA.png changes with the FBX).

Mini and Micro Uzi (2026-11-14, `build_uzi.py`): both guards were 4-7 mm bands where IMI's is a 2-3 mm stamped strip.
Mini (IMFDB MiniUzi_01.jpg, 1.9475 px a mm): the strip with its floor 2.8 mm lower, the housing's underside over the
opening rising from 111 to 114 (was flat at 110): the opening 32 mm tall (was 23); the blade's tip 3.4 mm further
forward and 2 mm lower. Micro (IMFDB Microuziextendedstock.jpg, 1338 px, the body registered at 2.81 px a mm, IoU 0.89;
the earlier "front wall 4-6 mm behind" came from the two small photos and did not hold): the strip, its underside
4 mm higher; the blade reaching to 1 mm over the floor, its tip forward (it stopped 7 mm higher); the housing's lump
at the opening's rear top. Laid over the photos, within about 1 mm. MINIUZI.png / MICROUZI.png are re-baked with the
FBX; the magazine textures were bake noise and restored.

MP7A1 / A2 (2026-11-14, `build_mp7.py` TRIGGER, GUARD_FILLET): measured on IMFDB's studio MP7A1 ("H&K MP71A1.jpg",
1400 px, the whole model registered at 3.18 px a mm, IoU 0.88, its guard on the photo's). The blade now stands upright
(front edge L 215.3-216.2) to H 92 and sweeps forward to its split tips (L 204.6-208, H 78.6-81); its upper body and
bar fill the opening behind it above H 93.5; the opening's lower rear corner is a 7 mm fillet. It was one
forward-leaning blade, its top 6 mm too far back. The angled Bundeswehr cut-out misplaces the tip by 3 mm (perspective):
use flat studio views. MP7A1.png / MP7A2.png re-baked; the magazine and part textures were bake noise and restored.

UCP (2026-11-14, `build_ucp.py` TRIGGER, TRIGGER_BAR): IMFDB's studio "Hk_ucp_3.jpg" (550 px, the model registered at
2.63 px a mm, IoU 0.94): the blade a 4.5 mm C bulging back to L 115.4 at H 83 and hooking forward to its tip at L 103
just over the floor (it bulged lower and further back and stopped at L 107), plus the trigger bar across the opening
behind it. Within about 0.5 mm. UCP.png re-baked; magazine and mount textures were bake noise and restored.

MDRx .223 / .308 (2026-11-14, `build_mdr.py` TRIGGER, TRIGGER_WINDOWS): Desert Tech's skeletonised trigger from its
studio right side (the model registered at 2.23 px a mm, IoU 0.98): curved front blade, straight rear bar, joined at
the tip and by a brace at H 91-92.5, two narrow windows (was a thin diagonal blade, its face about 3 mm back). Within
about 0.5 mm. MDR223.png / MDR308.png re-baked; the PMAG files were bake noise and restored.

M249 (2026-11-14, user: "the M249 might not be good"; `build_m249.py` GUARD_FRONT, GUARD): with the whole model
registered on the levelled USAF photo (IoU 0.83), the blade matched but the housing's curved front met the receiver at
L 594 where the photo shows background back to L 608; re-traced. The guard bar (user: the trigger "should not be
connected" to it, the bar "should be connected" to the grip): a 2 mm strip (it was 4 mm, touching the trigger's tip;
the photo clears it by about 1 mm), its rear a band curving up into the grip's front (it was a wedge meeting the grip
in a point), its front end at L 594.5 (was 597). Within about 1 mm. Approved by the user ("yes this is correct").

RPK-74: judged "good enough" by the user on the sheet (2026-11-14); left as is.

Steyr TMP (2026-11-14, user: "should be rebuilt"; `build_tmp.py` LOWER, GUARD_IN / GUARD_OUT, TRIGGER): the whole
model registered on the Commons photo (3.67 px a mm, IoU 0.93), the opening flood-filled off it and traced: its top at
H 180 (a pocket in the lower; it was 177), Steyr's large rounded top corners, the front wall out to L 107.3, the rear
at L 153.7, a 1.6 mm floor (it was 3 mm), the guard's rear running into the grip (no sliver gap), the blade re-traced.
Within about 1 mm. TMP.png re-baked. Approved by the user ("ok this is better"). The Grozas and the RPK were looked at on the same kind of sheet and judged good.

Accepted as they are (user, 2026-11-14, on the overlay sheets): SR-25 and Mk 11 (the small leftovers of GoM's AR15
shapes), RPK, RPK-74, UMP45 / UMP9, the Grozas, P90 / P90 TR / PS90. The MDRx docstring's photo side is corrected.

Icons regenerated 2026-11-14 for every gun the audit rebuilt (main mod: AUG, Glock 21, M249, Mini / Micro Uzi, RPD,
RPK, RPK-74, SR-25, TMP; Post-93: AUG A3 / HBAR, Five-seveN, Grozas, HK416, HK416 .22, HK417s, MDRx, Mk 11, MP7s,
SCARs, UCP, UMPs, Vectors) with each gun's make_*_art.py; magazine and part icons that came out identical or within a
few levels (bake noise) were restored from git.

## Bullpup set (2026-10-27)

- User: "that is why we now need a bullpup animation set", for the AUG A1 and GoM's FAMAS, reloads included (design:
  docs/design.md 4h). Choices: one hold set for both (the AUG's unfolded grip gets no hold of its own), GoM-style
  reloads (no magazine in the hand), the gun moved 3-4 cm from the face when aiming. Lua: `shared/GunsOfTien/Bullpup.lua`
  (Gunworks grip animId `GunsOfTien_CompactBullpup` at OnGameBoot; reload handlers `GunsOfTienCompactBullpupAUG` /
  `...FAMAS`, style "none", 1.2 / 1.5 / 1.2 / 1.2 s, registered after GoM's so they replace its FAMAS's).
- Measured (game units, from each gun's grip): magazine lips AUG (0, -0.074, -0.006), FAMAS (0, -0.076, 0.015): 2 mm
  apart front to back but 2 cm in height (FAMAS well bottom z -0.033, AUG's mouth -0.014), so each gun has its own four
  reload clips. Left-hand places: the FAMAS's handguard underside z -0.005 over y 0.10-0.22, the AUG's folded grip
  y 0.12-0.19, its bottom z -0.002; vanilla's palm (0.218 idle, 0.204 aimed) is the FAMAS's handguard tip and the
  AUG's bare barrel. FAMAS cocking lever = the front of FAMAS_BOLT under the carry handle's bar (y 0.08-0.12, z
  0.026-0.060, |x| < 0.004; the bar at z ~0.075), back 0.061 with the bolt.
- Since 2026-10-28 only this set's **aimed** frames ship (the carry is draft B, section "Bullpup stance (built)");
  the rest of this section describes the rifle_hand.py build those aims come from.
- Hold: `scripts/anim/rifle_hand.py` SETS "Bullpup" (scale 0.72: palm 0.157 idle / 0.147 aimed; `push` 0.02: the gun
  moved forward along its own Y every frame, the right arm solved after it and the gun put back from where the hand
  landed). 116 clips (every vanilla firearm clip with a gun in its name). Needs `GUNWORKS_ANIMSETS` on Windows (the
  default is the Mac path) or `firearm_clips` finds nothing and the build silently writes no clips.
- No clipping (user, 2026-10-28, after the reloads: "we wanted to fix the clipping issues"). Measured with
  TienInspectWeapon's clearance (chest / neck / head, arms by their bones a limb's radius out): vanilla's rifle idle
  reads L 0.011, compact_build's CONTACT 0.022 is the forearm's centre line on the skin (half inside), and the set had
  the left forearm 1 cm deeper than vanilla in 67 of 116 clips (0.021-0.028), the right up to 4.1 against 1.6 (bite
  reacts, where the push re-solves the arm), and the guns' butts 2.4 (AUG) / 3.2 (FAMAS) in the shoulder on every aim
  (through the jaw in the side view; vanilla's aim has GoM's M16A2 1.8 in). The grips sit alike on the hand
  (M16A2 / AUG / FAMAS within 1 cm); the bullpups are longer behind it (butts at -0.164 / -0.201 / -0.216). Now
  (`contact` 0.008, `guns`): every frame of every clip, both arms no deeper than vanilla's own in that frame or 0.008
  where vanilla is clearer, and both guns no deeper than 0.008 (checked against vanilla's M16A2 per frame: none over).
  How: (1) the push grows by EXTRA_PUSH 0.063 with `shouldered` (butt-to-right-shoulder distance: 0.02-0.04 in every
  aim, 0.25-0.37 lowered; full below 0.06, none above 0.16), so all aims hold the gun alike (~10 cm off the eye now,
  not the user's 3-4) and aim-to-idle eases down with the gun; searched per frame it crept 2.5 cm a frame in still aims
  (depth is not monotonic in the push), one per clip flipped aim-to-idle's left elbow and left its end off the idle;
  (2) the right arm eased toward vanilla's (push and arm) where it went in; (3) a gun still in (the AUG's scope in the
  face in bite reacts, the FAMAS's carry handle in the chest in a bump; pushing on made those worse) moved straight out
  (mean of nearest-body-point minus vertex over the vertices inside), kept in Bip01_Spine1's frame, spread by
  `spread_vectors`; (4) the right arm eased again for what (3) put in; (5) the left elbow swung (`clip_swing`: one
  direction per clip of SWINGS, out / out-back / back / out-up / up in the idle chest's terms turned with the chest,
  the one clearing most frames with the least swing, up to 0.4; rig.RIGHT is the character's, and in the seated
  stand-up, body turned, an elbow swung that way left the upper arm 2.8 cm in the chest's side; per-frame directions
  handed frames a neighbour's swing that did not clear them); (6) what is left: the gun moved out with both hands
  (`arm_escape`), then the left chain eased toward vanilla's (`release_share`, the hand sliding along the gun); neither
  is needed by any clip now. The right elbow is solved in the plane of vanilla's own (`carry`: swivel off, pole =
  vanilla's elbow): searched by the wrist's cost it flipped 16-22 cm between two frames in the sprint vault and
  FallIdle04 (there since the first build). The left shoulder comes forward (clavicle turned up to 25 degrees,
  `left_solve`) where the arm falls short of a gun pushed out (aim up 75: 1.2 cm). Each per-frame need is `spread`
  over RAMP 5 frames either side: compact_build's Declip.arms chose its swing frame by frame and popped, and its
  release bisects from 0.5 and never reaches vanilla's arm. Result (2026-10-28): every clip clear, the left hand on its
  place in every frame of every clip, no frame-to-frame move more than 1.6 cm over vanilla's (the walk into the aim,
  the gun rising and pushing out at once). RIFLE_HAND_DEBUG prints every frame.
- Reload: `scripts/anim/smg_reload.py` `aug` / `famas` (`bullpup()`: the Uzi spec's rifle hand, rack and hip places, the
  set's idle / aim as base, clip names `GunsOfTien_CompactBullpup<Gun>_Reload<clip>`). The magazine change's work place
  had to change: the Uzi's stood a full-length bullpup almost upright, muzzle by the face; a flatter one further out
  took the well (behind the grip) out of reach (scanned with SMG_WORK / _ALONG / _TOP / _WRIST / _TWIST; `off` turns
  the wrist settle off). First draft ch(0, 0.62, 0.10) / FAMAS ch(0, 0.64, 0.08), its rear against the chest; moved
  out and up (user, 2026-10-28): pos ch(0, 0.70, 0.16) for both, along ch(-0.70, 0.15, 0.70), top ch(0.30, 0.95, 0),
  settle wrist (-45, -35) (option B). Straight out alone lost the well again (2-6 cm short); raised, every frame is in
  reach. The settle wrist decides how upright the gun stands there, not along / top (no settle: tilted across but
  the right wrist at -55 / -39 whatever the orientation or chest twist; the Uzi's (-30, -20): upright, muzzle by the
  face). `[short] f0` entries are `hand_away`'s probe, not frames. The left arm crossed the belly 1.1-1.8 cm on its way
  from the idle to the work place and back (frames 1-6 / 37-44, the same at every place): `declip_left` (spec
  `contact` 0.008) swings its elbow out with rifle_hand's smoothed swing, the clip's ends left as built (the idle's own
  0.9-1.1, the limit easing from that to 0.008 over 5 frames); right arm at most 0.8, guns 0. Racks moved too: the
  Uzi's place had the left arm 1.3 cm in reaching the FAMAS's lever; AUG ch(0.10, 0.62, 0.14), FAMAS ch(0.10, 0.62,
  0.16) (scanned with SMG_RACK). Racks: each hand from
  the left side (the UMP's turn (-60, 30, -45)); the aimed rack stays in the aim (its right wrist reads -91 / -91 every
  frame, the aim clip's own grip; not visible in renders). Out dir must be absolute on Windows (a relative one under
  Blender lands in C:	mp).
- Shipped: `compact_pack.py` (RELOAD_SETS: Bullpup packs both guns' reloads under their own names; 124 clips, 4 files,
  8.8 MB, main mod anims_X/Bob), `compact_animsets.py ... Bullpup` (255 hold nodes) and `write_reload_nodes(...,
  mag_event=False)` for BullpupAUG / BullpupFAMAS (16 nodes, player + player-vehicle; no changeWeaponPart: GoM's FAMAS
  nodes have none either, its `InsertMag` event is read by nothing). Previews: `HOLD_SET=Bullpup hold_preview.py ...
  aug aug_folded famas`, smg_reload.py `--preview`.

## Bullpup stance drafts (2026-10-28; B chosen: "B looks good. implement B")

How bullpups are held (research, 2026-10-28): the support hand near the muzzle on the handguard or the AUG's front
grip folded down; the rearward balance makes a low ready easy and the raise to aim a hinge; the magazine is the part
by the armpit; the length of pull is a rifle's, so shouldered hands sit where a rifle's do with the support hand
10-15 cm nearer. One left-hand place fits both guns (just ahead of the trigger guard).

`scripts/anim/bullpup_stance.py -- <Bob> <out> A B now` (~10 s for all three on Windows; out dir absolute), sheet
`tmp/anim/bullpup_stance/bullpup_drafts.png`. Character space (ch: right, up, forward) from vanilla's rifle idle: the
right shoulder joint (0.10, 0.75, -0.035), the elbow (0.15, 0.63, -0.05), the eye (0, 0.855, 0.01); vanilla's idle
rifle grip (0.064, 0.491, 0.048), muzzle 27 degrees **up**, and a bullpup's butt (0.21 behind the grip) at (0.24,
0.40, 0.00), out at the right hip: the dangle. Vanilla's aim: grip (0.07, 0.741, 0.119), level.
- A, shouldered low ready: the aim's torso and hand relation, the gun at the set's aim place (push + aim_push 0.083)
  swung 30 degrees down about the butt (0.07, 0.74, -0.01). Wrists L (-48, -4, 35), R (-28, -1, 0); arms clear; gun
  0.010 (AUG) / 0.007 (FAMAS) in, the AUG 2 mm over the 0.008 rule. 35-45 degrees cost more (wrists, gun 0.012-0.015
  in). Vanilla's `Bob_IdleAimRifle_Down` as the base hunched over the gun with the head bowed into the FAMAS's carry
  handle (dropped).
- B, tucked carry: the rifle idle's body, the grip held with the **pistol** idle's hand relation (`idle_down.x_rig`;
  with the rifle idle's the right hand fell 10 cm short and the wrist went to (-50, -45)), butt pinned at (0.14,
  0.68, -0.10), behind the upper arm (its bone line 1 cm off), muzzle 25 down and 30 across to the left, twist 15,
  the gun touching the side. Wrists L (-28, 44, 42), R (-10, -11, -25); every depth 0.005 or less. Unconstrained the
  scan drifts to vanilla's butt-behind-the-hip carry or to a 15-degree hip ready; the pin and BS_B_DOWN keep it a
  carry. Its best still sits on the grid's edge (x 0.14, forward -0.10, 30 across), so a build should rescan wider.
- The left hand is the set's place in both (palm x 0.72); the AUG's unfolded grip hangs just behind it.
- B moving (`BS_MOVE=1 ... B`: vanilla's Bob_RunRifle / Bob_Sprint_Rifle, frame by frame as compact_build's carried
  clips; GIFs `tmp/anim/bullpup_stance/B_Bob_<clip>.gif`, FAMAS). Held rigid to the chest, the gun went 4.6-4.9 cm
  into the hips and the right arm 2-3 cm in; with the short SMG stance's approved drift shares (vanilla's gun drift
  against the chest, 0.2 out / 0.4 up) run: gun 0.7, left arm 0.9 cm, butt 3.6-5.4 cm from the upper arm's bone line;
  sprint: gun 1.0, left arm 1.4 cm (vanilla's own arms 0 in both), butt 0.4-3.1 cm. Over the 0.8 rule by up to 0.6
  cm, for a build's de-clip. Worst wrists: run R (-45, -16, -67) at frame 0, sprint L twist 71. The run's forward lean
  turns the hold's 25-degree muzzle near vertical in the side view.

## Bullpup stance (built 2026-10-28; the AUG approved in game after the square-chest rebuild)

Draft B on every clip played with a gun, by `compact_build.py ... Bullpup` (as the short SMG stance), replacing
rifle_hand.py's set in the shipped packs (Bullpup.lua unchanged: grip animId `GunsOfTien_CompactBullpup`).
- **Chest square, no twist (rebuilt 2026-10-28 on the Mac)**: played in game with the chest turned 15, the user:
  "make it look straight to the direction the player is actually facing ... it's so weird when they run and his body
  is tilted. no way somebody runs like that". The hold's twist spreads over the spine, so every carried frame had the
  chest 8-24 degrees and the hips 3-11 off vanilla's (measured: shoulder line's facing, run / walk / sprint / idle).
  Now `compact_build.BULLPUP_TWIST` = 0 (hold and hold_s): the body is vanilla's own in every carried frame (same
  numbers frame for frame), the gun still 25 down and 30 across; the butt at ch(0.14, 0.72, -0.10) (bullpup_stance.py
  `BS_B_TWIST=0 BS_B_ACROSS=30 BS_B_DOWN=25`, 4 cm higher than with the twist). Built in 6 Blender processes (~6 s a
  clip, 267 clips, a few minutes), reloads by `smg_reload.py ... aug` on the new idle / aim (arms 1.0-1.1 cm, gun
  0.7), packed: 271 clips, 7 files, 28.2 MB, same names (nodes unchanged). Over 0.008 the gun in 51 clips (worst the
  crouched pain emotes, 5.1 cm), arms over 3 cm in 5 (EmoteYawn2H on the ground 8.4), as before. On the Mac
  `tmp/anim/bullpup_aims` was extracted from the shipped twisted packs: their aim clips and aimed frames are
  rifle_hand.py's as before (the build copies aimed frames), so the aims are unchanged.
- Set (`compact_build.SETS["Bullpup"]`): `hold` = B (`_bullpup_hold`: butt at ch(0.14, 0.72, -0.10), 25 down, 30
  across, no twist since the rebuild above (first build: ch(0.14, 0.68, -0.10), twist 15), no look / lean), held with the pistol idle's hand relation (`idle_down.x_rig`, as every
  compact set); left palm at the idle template's palm x 0.72 (`palm_scale`); carried frames keep 0.2 / 0.4 of
  vanilla's gun drift (the module default). `aims`: the aimed frames are rifle_hand.py's earlier build, unchanged
  (vanilla's aim, gun pushed off the face, de-clipped), read from `tmp/anim/bullpup_aims` (`extract_aims` copied
  all 120 clips out of the old packs on the first run; it leaves an existing folder alone, so that copy is the only
  source of the old aims now: keep it, or rebuild rifle_hand.py "Bullpup" to get them back). `gun_path`: frames
  between carry and aim (`path_pose`) blend the body bone by bone but move the gun on a straight path between its
  two places on the chest, both hands solved onto it; blending the arm bones (the compact sets' way) swung the gun
  through the right side, 6 cm in mid-raise. `gun_clear`: carried and between frames move the gun straight out of
  chest + pelvis (`Declip.gun`, `clear_gun`) to 0.008. `Declip.gun` turns the escape direction from Blender's world
  into the clip's space through the armature's object matrix (x_import.OBJECT_MATRIX swaps Y and Z); rifle_hand.py's
  `gun_escape` applies it without that turn.
- Build: 244 clips + generic copies = 267 (`tmp/anim/compact/Bullpup`), ~5 s a clip; run as 6 Blender processes
  with `--clips` lists and `--no-pack` (the four UNDERLYING clips first, the generic copies read them from out_dir),
  then manifest.txt = every built clip. Packed with the reloads: 271 clips, 7 packs, 28.2 MB (was 3 packs, 8.8 MB).
  Nodes: `compact_animsets.py ... Bullpup` rewrote the same 255 files; every packed clip referenced, none missing.
- Measured (chest; the build's own report): aim clips (19) as shipped, all within 0.008. Carried / between (81):
  gun over 0.008 in 4 (SprintToAimRifle 2.8 cm, EmotePainLeftArmRifle 2.2), arms over 0.022 in 4 (VaultOver_End 3.1,
  BiteReact_Rifle_L 2.9, EmotePainLeftArmRifle 2.7, RunRifle_BumpL 2.4). Generic copies (151): the gun is the carry's
  under a gesture, not movable per clip: over 0.008 in 50, over 2.5 cm in 6 (crouched pain emotes, StealthEmote
  PainStomach02 6.0 cm), arms up to 8.6 (EmoteYawn2H on the ground, right arm). Not the "No clipping" rule's 0.008
  everywhere: compact_build's own de-clip (CONTACT 0.022), as on the short SMG stance; declip_pass was not used.
- Reloads (`smg_reload.py aug`, base now the new idle and aim, `BULLPUP_CLIPS`): unload, load and aimed rack as
  placed before; the rack's place moved to ch(0.08, 0.60, 0.06) (at ch(0.10, 0.62, 0.14) the right hand fell 4 cm
  short with the arm straight: the carry's pistol relation puts the barrel along the forearm). Arms: unload / load
  1.4-2.1 cm in at the hip end (the magazine in the hand) and the load's frame 10; rack and aimed rack within 0.008.
- Previews: `tmp/anim/bullpup_gifs` (idle, raise, walk, run, sprint, sneak walk; reload sheets).

## No clipping: every set we ship (2026-10-28)

User, after the bullpup reloads: "we wanted to fix the clipping issues"; then "the arms not to pass through the body",
the guns kept out of it too ("a nice extra"). Rule for every animation set: on every frame, each arm no deeper than
vanilla's own in that frame, or 0.008 where vanilla's is clearer; each gun and its parts no deeper than 0.008. Measure
before showing anything (TienInspectWeapon's clearance: chest / neck / head; arms by their bones a limb's radius out,
vanilla's rifle idle reads 0.011; compact_build's old CONTACT 0.022 was half the forearm inside), the clip a clip starts
from too, and frame-to-frame moves against vanilla's and the clips before (a de-clip can pop).

- **Reverted for the short SMG stance (Uzi, UziT, MP7, MP5K), user 2026-10-28: "your current changes are worse".**
  Their packs and compact_build.py are back to the 2026-10-27 commit (no `declip_pass` call), and the stance
  reloads' `compact` spec has no `contact` again (no `match_ends` / `declip_left`). What looked worse was not said;
  ask before trying again, and show it first. The compact_build bullet below records what was tried. The
  de-clipped builds are still in `tmp/anim/compact` and `tmp/anim/full`: rebuild before packing from there.
- **Reverted for the UMP set too (2026-10-28)**, after the merge with `models-resize` (the set now ships in the main
  mod and also holds GoM's MP5A3 / MP5A2 / MP5SD; our fixes were measured on the UMP's shape only). User: the old set
  for everyone. Its three packs are back to the 2026-10-27 build (the UMP's reload clips in them too). The code is
  back too (2026-10-28): rifle_hand.py's "UMP" entry is `scale` only (its no-`contact` path is the 2026-10-26 build
  exactly) and smg_reload.py `ump_spec` has no `contact`; to try again, add the MP5s' meshes to `guns` and ask
  first. `tmp/anim/rifle/UMP` / `tmp/anim/reload` still hold the de-clipped clips: rebuild before packing from
  there. The Bullpup set keeps its fixes.

- Found (shipped before): the bullpup set's left forearm 1 cm deeper than vanilla's in 67 of 116 clips, its butts
  through the jaw on every aim; the UMP set (52 clips), Uzi / UziT (76), MP7 (75), MP5K (67) up to 2.2 cm deeper; the
  UMP's unfolded stock 2.3 in the shoulder on vanilla's aim; the sprint vault's and FallIdle04's right elbows flipping
  16-22 cm in a frame; the stance reloads' ends 1.7-2.5 cm in.
- rifle_hand.py sets (Bullpup, UMP): `contact`, `guns` (bodies and parts at their model points: the AUG's grip both
  ways and 42-round, the FAMAS's STANAG, the UMP's stock unfolded / folded and 25), `aim_push` (Bullpup 0.063, UMP
  0.045). Steps in CLAUDE.md "Bullpup set" (No clipping). Gun moves out of the body come in rounds: the spread hands a
  frame a neighbour's move that can push it in (the UMP's aimed strafe: 1.3 cm), so whatever is still in is moved out
  again from where it is. Results: every frame of both sets clear, the left hand on its place everywhere, nothing
  released.
- (Reverted, see above) compact_build.py (Uzi, MP7, MP5K; UziT packs the Uzi set): the variants and solvers as before, then
  `declip_pass.run` on every clip written: (1) the gun out of the body with the hands on it (`move_gun`), the least
  move of GUN_DIRS (forward, forward-up, forward to either side, up, in the chest's terms) and the buried vertices' way
  out (`gun_escape`'s way alone ran along the chest: the Uzi idle's gun went 7 cm for 0.3 cm in), in rounds;
  (2-3) each elbow swung, one direction per clip (`clip_swing_keep`; SWINGS / SWINGS_R), the hand kept, re-solved in
  its own elbow plane at no swing (`solve_keep`: swivel off, pole = the pose's own elbow) so frames needing nothing are
  unchanged; a frame no swing clears takes the swing that helps most (the maximum taken blindly was a 5 cm pop in the
  pain emote); swings fade in over SWING_RAMP 10 frames; (4) an arm still in: the gun moved out with the hands, the
  least move that clears both arms and the gun, in rounds; (5) a right arm still in: eased toward vanilla's own, the
  gun with the hand (EmotePainLeftArmRifle: the stance carries the gun across the body where vanilla's hangs at the
  side, 2.5 cm -> 0.6); (6) the left arm toward vanilla's own, then per frame from where it is. Masked gesture copies
  (generic clips): their clip bones are not what the game shows (`masked(qu, qc, masks)` over the state underneath,
  bone by bone), so the pass runs on the shown pose and the arm bones go back through `unmask` as
  `generic_masked_pose` does; no gun moves there (the gun bone comes from the state underneath) and bones a mask
  leaves at weight 0 cannot be steered. The raw-bone numbers (4-6.7 cm for the emotes) meant nothing.
- smg_reload.py (spec `contact`: bullpups, UMP; the stance's `compact` specs had it too, reverted): `match_ends` gives a clip end that is
  one of the clips it joins (first frames of `base_clips`; gun within 5 mm and 3 degrees) both arms from it, faded in
  over RAMP frames (the rig solves its own elbows there); `declip_left` swings both elbows with declip_pass's
  per-clip choice and moves the gun out with both hands for what is left; the left shoulder comes forward where the
  arm falls short (`rifle_hand.shoulder_forward`, wrapped around the rig's solve_arm: the UMP's aimed rack was 2 cm
  short with its aim pushed out). Rack places moved for the bullpups (CLAUDE.md "Bullpup set").
- A masked copy keeps the pass only if its shown pose comes out no worse (`over_limits` before / after): through the
  masks the MP5K's sneaking stomach-pain gestures went from 2.5 to 7 cm (kept as solved: clear as shown).
- The short SMG stance as shipped (the committed build) keeps its old clipping: arms up to 2.2 cm deeper than
  vanilla's, its reloads' ends 1.7-2.5 cm in. The de-clipped build had left over: the Uzi / MP7 sneaking stomach-pain
  gestures' right arm 1.7-2.1 as shown, EmotePainLeftArmRifle's right arm 0.6, the MP7 unload 3 mm, run-to-stop
  1-4 mm, frame-to-frame moves up to 1.7 cm (EmoteWipeRightLegRifle).
- Tools: RIFLE_HAND_DEBUG / DECLIP_DEBUG print every frame; `tmp/anim/compact/run.sh <Set>` rebuilds a stance set in
  six Blender processes (its underlying idles first, then five chunks; GUNWORKS_ANIMSETS set inside), `run_gen.sh` the
  gestures only; the stance reloads read their bases from `tmp/anim/full/<Set>` (copy the build there with a
  manifest of the shipped names). Pack with compact_pack.py per set (UziT from the Uzi build).

## Gun tooltips (2026-10-18)

The user's screenshot showed raw keys in a gun's tooltip. 42.21 `HandWeapon.DoTooltip` adds one row per fitted part,
labelled `Tooltip_weapon_<PartType>`, then `WeaponPart.DoBatteryTooltip`: for a part tagged `base:usesbattery` (GoM's
weapon lights) a "Remaining:" row with a charge bar (`IGUI_invpanel_Remaining`, vanilla's): that row is the light's
battery, not a bug. GoM translates most part types; nobody translated `LaserRifle`, `LightRifle`,
`BayonetIntegrated`, `BayonetKnife`, `BoosterScope`, `Shellholder`, `UnderbarrelChamber`, `Animated1-9` (the M60's
visible belt rounds; since 2026-11-02 `client/GunsOfTien/BeltRoundRows.lua` takes those nine parts out of
`getAllWeaponParts()` (the live list) for each `DoTooltip` / `DoTooltipEmbedded` call and puts them back, so they no
longer show; their labels stay as a fallback), so `gen_scripts.py` writes them into the main mod's Tooltip.json, and `gen_post93_guns.py`
writes `ForegripIntegrated` into Post-93's. GoM's own gun lines said only "Has Integrated Stock" / "Has Integrated
Bipod" (eight guns) and nothing for other guns with one; `scripts/gen_handling_tooltips.py` reads GoM's Stocks.lua,
Bipods.lua and AttachmentCustomStats.lua and writes `client/GunsOfTien/HandlingTooltips.lua`, the lines of each gun in
the style of GoM's part tooltips ("Collapsible stock deployed:" then "Aiming Time reduced by 25%", "Hit Chance
increased by 15%"; folding vs collapsible by the real gun), in place of the vague line or after the others; the MP7s'
lines in Post-93's Tooltips.lua use the same style. **Only the current state shows** (user, 2026-10-19: "only
display the proper CURRENT stats if they are active"): each integrated part's lines are kept in the global
`GunsOfTien_TooltipStates` (part full type -> heading + effects; HandlingTooltips.lua for GoM's stocks, bipods and
selectors, Post-93's Tooltips.lua for the MP7 stock and grip, Tooltips.lua for the sawn-off stocks), and GoM's vague
"Has Integrated Stock / Bipod" lines are removed. GoM's table is per item type, so `client/GunsOfTien/Tooltips.lua`
wraps `ISToolTipInv.render` and `ISToolTipItemSlot.render` on the first tick after OnGameStart (outside GoM's
file-load and ZomboidFixesB42's OnGameStart wrappers, which both read `tooltipsPergun[item:getFullType()]` when they
draw) and sets the type's lines from `self.item`: GoM's own lines (kept per type the first time) plus those of the
parts fitted on it (`getAllWeaponParts`), and a sawn-off gun's holster line. A state without effects (most folded
stocks, the M4A1 / XM177 / M24 parts with no stats) shows nothing. Vanilla gives a tooltip its item with
`ISToolTipInv:new(item)` as well as `setItem`, so render is the one sure place. GoM registers no stats for the M4A1 and XM177 stocks or the M24 bipod, so
their lines say "has no effect on handling".
Audit of every part with stats (user: "did we update tooltips that offer stats bonuses... but say nothing about
them?", 2026-10-18): sights, scopes, lasers, suppressors and muzzle devices matched their stats; missing were
Gunworks' spread modifiers (RPM.lua `RegisterSpreadPartModifier`: the AKS-74U / AS VAL / G36C stocks, GoM's three
foregrips, its bipod; our MP7A1 grip), the lights' script `AimingTimeModifier = 5` (vanilla adds a part's value to
the gun's), the foregrips' tool line, and the SPAS-12's pump / semi selector (a DA.RegisterPair of hidden Selector
parts: pump racks after every shot; semi Recoil Delay 15 from 30, Jam Chance 1.6 from 1). gen_handling_tooltips.py
now also writes those: spread in the stock / bipod lines, a "Mode selector" gun line, and PART_LINES added to a part's
own tooltip before its "Needs ..." line (stat lines without a full stop, as GoM's).
`scripts/check_gom_translations.py` (user: "scan all the tooltips GoM uses and add translation keys for EN") lists
every key GoM and Gunworks make the game look up (Lua getText literals, item names, item / recipe ToolTips,
IGUI_ItemCat_<DisplayCategory>, Tooltip_weapon_<PartType>, sandbox options) with no English anywhere (vanilla, GoM,
Gunworks, Ammo Maker, this repo) and exits 1 while any is missing; run it after a GoM / Gunworks update. Filled on
2026-10-18 (gen_scripts.py, main mod IG_UI.json): the break-action shotguns' barrel tooltips (only the
double-barrel's sawn-off barrels have stats), the Masterkey's (`Tooltip_Rail`), names for `Attack_Bayonet` (the
hidden weapon a fitted bayonet stabs with) and `frag_0-15` (explosion debris), `IGUI_ItemCat_Casings`, Gunworks'
`IGUI_ClickToRemove` and `IGUI_SelectAmmunition`. Deliberately left: GoM's ReloadAllMagazines_Compac.lua looks up
`ContextMenu_ReloadAllMagazines_*` only to remove another mod's options by their text. Fire mode labels are built
(`ContextMenu_FireMode_` .. mode) and all covered by vanilla (Auto / Burst / Single) and Gunworks (Real*).
2026-11-17: GoM's charging handle parts (`MarzGuns.Charging_Handle_Close` / `_Open`, PartType `Charging_Handle`,
its 2026-11-04 update) got names worded as ours (gen_scripts.py `translations()`); Gunworks' 2026-11-10
`CanShootMessage.lua` passes the English sentence itself to `getText`, which shows as is (IGNORE).

Second audit (user, 2026-10-19: "let's fix every bad tooltip"), every line of GoM's table against its registries:
- **Wear is "one chance in N"**: `ConditionLowerChanceOneIn` × m changes the chance by 1 / m, so ×1.5 is a third
  *less* wear, ×0.85 is 18% more, ×0.5 doubles it. GoM's round lines (and ours, copied from them) quoted m − 1:
  .223 / .308 civilian "−50%" (really −33%), 5.56 HP "+15%" (+18%), overpressured "+50%" (doubled), subsonic "−100%"
  (halved); ours: steel core +15% (+18%), 9mm +P+ +40% (+67%), .45 +P +30% (+43%), and SP / HP rounds' +11% unsaid.
  GoM's lines also left out critical damage / chance changes, had typos ("Change to degrade", "decrease by",
  "maximun", "One single slug rounds", "Required rack after shoot") and gave the 5.56 subsonic's sound twice; the .38
  Special has a profile and had no line. `scripts/gen_round_tooltips.py` now writes every round's lines from both
  mods' profiles (`client/GunsOfTien/RoundTooltips.lua`, replacing GoM's per round; NOTES for what a number cannot
  say; the plain rounds' RealisticPiercing lines added on OnGameStart, when the option is known). Post-93's hand
  written round lines matched its profiles.
- **Parts and guns** (gen_handling_tooltips.py `info_rows`): shell holder "fire 40% faster" = Recoil Delay ×0.6 (gone from GoM since November 2026: section "Cartridge Holder");
  bayonets: any of the five fits any of 16 guns (`Bayonet.RegisterMountableWeapon` in Bayonets.lua; the M4A1 and XM177
  take them but did not say so), a fixed bayonet stabs with `MarzGuns.Attack_Bayonet`'s stats (1.2-1.7 damage,
  reach 1.48, crit 20%; since 2026-11-19 through our own items, section "Fixed bayonets"), and none fits with a suppressor, muzzle device or M203 (`SetExclusives`); the Picatinny Rail becomes the
  slot picked in the upgrade menu (UniversalAttachments.lua); speedloaders per gun in SpeedLoader.lua (the Mosin's
  5-round stripper clip had no line); the Remington 700 / Model 70 slings are `WeightModifier = -1`, the VP70M stock
  has no stats; the Camp Carbine, Glock 17, VP70M, Double Deuce (2-bore) and four magazines had no lines.
- **Two GoM registrations miss their target**, fixed in `shared/GunsOfTien/GoMFixes.lua`: the Karabiner 98k
  bayonet's attachment is left out of `RegisterMountableWeapon` (its item script mounts on the same 16 guns), so
  `Bayonet.CanAttachBayonet` refused it everywhere; the overpressured 5.56's spread penalty is registered as
  `MarzGuns.556x45_Bullet_Overpressured`, but the round is `SWMG.` and `RateOfFire.getSpreadProfile` looks rounds up
  by their own type, so it never applied (now: automatic fire spread doubled, as GoM meant).
- **Walking while opening boxes** (42.22, 2026-11-10, also `GoMFixes.lua`): `ISHandcraftAction:new` reads only the
  `CanBeDoneWhileWalking` tag now, and `canWalk = true` is left to the crafting window (`isCanWalk()`). Our own
  recipes carry the tag in their scripts (`gen_scripts.py`, `post93/gen_post93_ammo.py`: every recipe with `canWalk`).
  GoM's only say `canWalk`, so at `OnLoadMapZones` every recipe that says `canWalk` without the tag gets it through
  `getModTags()` (the live list behind `getTags()`). Without it, walking stopped the craft and cleared the whole queue
  (Tien's Ammo Bags' reload with box opening).
- **Gunworks rack timed at the wrong speed on a server** (2026-11-11, also `GoMFixes.lua`): Gunworks'
  `ISRackFirearm:serverStart` divides the profile's rack seconds by the character's `ReloadSpeed` before its
  `initVars()` sets the rack's speed (0.8 + 0.04 x Reloading), so it uses the magazine insert's (0.8 + 0.10 x
  Reloading); its other serverStarts set the speed first. The server ends the rack early (77% of the clip at
  Reloading 5, 67% at 10), the client misses the clip's `rackEnd`, and `modData.gunworksBoltOpen` (set at
  `rackStart`) stays on with a round chambered: "Chamber is open, close it before firing." on every shot. Hits
  racks with a late `rackEnd`: GoM's old "MP5" nodes (UMPs, Vector .45 / CRB, UZI_2H: 0.79) and
  `left_handle_load` (SCARs: 0.70, aimed 0.76); the other animIds GoT uses have it at 0.34-0.57. Our wrapper calls
  `setReloadSpeed(chr, true)` and then Gunworks' serverStart (`...` passed through). Checked with lupa against
  a mock of that order (978 ms → 1272 ms for MP5_Rack at Reloading 5); not yet played. Drop it once Gunworks
  moves its `initVars()` up.
- **A rack cut short left the bolt "open"** (3.23.1, 2026-11-24, reported on the AUG HBAR: "the bolt can't be closed
  sometimes"; also `GoMFixes.lua`). Not timings: "famas_rifle" durations equal GoM's `CLIP_SECONDS` (rack 2.2,
  aimed 1.5) and its `rackEnd` is at 0.40 / 0.49, so no server Done can come before it. Not server delay either
  (42.22 Java, decompiled 2026-11-24): the Lua global `syncHandWeaponFields` sends only when `GameServer.server`
  (LuaManager ~9883; `SyncHandWeaponFieldsPacket` is handlingType 2, client only), so Gunworks' client calls of it
  (rackStart / rackEnd, `CallSyncHandWeaponFields`) send nothing and the bolt flag and bolt parts are the owner's
  alone; `processClient` replaces the weapon's parts and, when both copies have mod data, wipes and refills its
  mod data from the server's, where a full rack is always closed. A rack on a client ends on its own clip's
  `rackingFinished` (vanilla `ISRackFirearm:animEvent` calls `forceComplete` there, unlike the eject and insert,
  which wait for the server) or on the server's Done, whichever is first. The flag
  (`gunworksBoltOpen`) is set at `rackStart` and cleared only at `rackEnd`; nothing clears it when the action
  ends between them. **The reported cause: Tien's Skill Mastery's Running Reload** (the rack goes on through
  running; a change of gait restarts the clip, walking and running copies being separate nodes, while the server's
  rack timer runs on, so the Done lands after the second `rackStart`). Also vanilla's `attackHook` runs
  `ISTimedActionQueue.clear` on **every trigger pull** (so do
  sprinting and hits). Then `canShoot` is false, each further pull cancels the rack that would close it, and an
  empty gun cannot rack at all (`canRack` passes an open bolt only for guns with reload rules). Every full rack
  node of GoM / Gunworks has both events (only `gunworksRackPhase` opening strokes have `rackStart` alone), so our
  `ISRackFirearm.perform` wrapper (`...` passed; a `stop` one too until Gunworks took that over, below) calls
  `Animations.rackAction(chr, gun, false)` when a full rack ends with the flag set and the gun in the primary hand. Client / single player only (a server never
  runs stop or perform). Test: `tests/rack_bolt_test.py` (lupa, Gunworks' real Animations.lua; break `noclose`).
  Not yet played. In MP the server chambers at the rack's start, so a pull mid-stroke now fires at once.
  3.23.2 (2026-11-24, report on GoM's 5.56 AR-15s: "the bolt is simultaneously locked and considered an open
  chamber"): GoM's 2026-11-23 `MarzWeapons/Hooks/LockOpenWeapons.lua` sets the flag in `onShoot` when its M16s,
  M4A1, CAR-15, XM177, AR15, SKS or M1 Garand fire the last round, on the server too (42.22
  `PlayerHitPacket.processServer` fires `OnWeaponSwingHitPoint` whenever the packet lists a hit), where
  `Animations.lockActionOpen` returns at once: the server's copy has the flag with a closed bolt part, and its
  weapon sync after that shot gives the owner exactly that (GoM alone, cosmetic). The empty reload's rack becomes
  the bolt catch slap, a closing stroke (rule `boltCatchAfterEmptyInsert`, `RackAR15Slap`: rackStart 0.02, rackEnd
  0.26), and the server clears its flag when any rack but an opening stroke starts (`recordStrokeOnServer`), so
  by the code it heals; no stuck path was found with or without us, and nothing here ever sets the flag. Gunworks'
  2026-11-24 update ("Potential fix to weapons staying open after racking") made `ISRackFirearm:complete` close
  for any phase but "open"; its second update that day (22:55, with GoM's) narrowed that to guns without a
  chamber and added `ISRackFirearm:stop` / `ISReloadWeaponAction:stop` hooks (`AnimationsHooks.lua`) that close
  any animated-parts gun (`recordStroke(gun, "close")` + `CallAnimate` close, which re-equips the gun) unless a
  rule has `keepActionWhenStopped` (`ReloadRules.keepsActionWhenStopped`; GoM's presets pumpAction, leverAction,
  boltAction, revolver, breakAction). Our perform wrapper skips only "open" (`rackAction` gets the phase, so the
  slap closes the bolt alone); **our stop wrapper was removed** (checked 2026-11-24): it ran before Gunworks' and
  closed keep-open guns too. Not yet played.
  Audit of the flag the same day (user: "think of all the possible problems ... harden it"). Set by: rackStart /
  openWeapon events (owner's client), `LockOpenWeapons.lua` (client and server), `recordStrokeOnServer` (opening
  stroke); cleared by rackEnd / closeWeapon, any non-opening rack starting on the server, Gunworks' `complete`; and
  every server weapon sync overwrites the owner's flag and parts. Read by `canShoot` (Gunworks' `isTriggerBlocked`),
  the rules' `ctx.boltOpen`, `canRack`, and the tooltip row, which is the only place "Chamber is open" is ever
  shown: a blocked pull is just vanilla's empty click. Three more fixes in `GoMFixes.lua`, same version:
  - **Server fits the open bolt part** when a shot newly sets the flag (wraps `ISReloadWeaponAction.onShoot` with
    the Remove / Add convention every gun mod uses; `syncHandWeaponFields` swapped for that call so the one sync
    carries it; a second sync could overtake the first). Without it every last round in MP left the owner with the
    bolt drawn closed and the flag on. A miss reaches the server too (`CombatManager` ~1282 always sends PlayerHit).
  - **A trigger pull closes a stale bolt**: `canShoot` wrapper, not on a server; gun with a chamber, flag on,
    none of isRacking / isLoading / isUnloading (Gunworks' and Hot Brass's attack hooks call `canShoot` before
    vanilla's clears the queue), and `ReloadRules.evaluate(handler, "instead", "rack", ctx)` gives nothing (no
    closing stroke exists: guns without rules; GoM's ARs once chambered). Guns without a chamber are left alone.
  - A rack ending with the gun out of the hands sets parts and flag without the redraw.
  Looked at and left: the reload key does nothing on a full magazine with an empty chamber and vanilla's insert
  only queues its rack if the server's sync beat the Done (both vanilla; the rack key closes the bolt); a closing
  stroke cancelled before the server chambers needs the rack key again; other players never see the bolt part;
  Gunworks' `complete` fix calls `CallAnimate` on the server (hand swap there, only when its flag is still on).
  The trigger pull check closes nothing GoM leaves open on purpose: `openWeapon` / `closeWeapon` are only on
  GoM's revolver, break shotgun, M79 and M203 nodes and Gunworks' BreakAction ones, all `HaveChamber = false` (GoM's
  13 chamberless guns), so a gun with a chamber gets the flag only from a rack or the hold-open.
  **Hold-open on our AR-pattern rifles** (user, 2026-11-24: "follow if it's realistic for them"):
  `shared/GunsOfTien/HoldOpen.lua` (`register(fullType)`, own `onShoot` wrapper, same test as GoM's: round
  chambered, none left) lists the SR-25, Mk 11, HK416 and both HK417s, which already had "ar15_rifle" with
  `boltCatchAfterEmptyInsert` and `rackClose`; an empty reload now ends with GoM's bolt catch slap. Real: H&K's
  MR556A1 / MR762A1 manuals (the catch "is also automatically activated when firing the last round in a
  magazine"); SR-25 / Mk 11 by the AR-10 pattern (bolt catch a labelled control in Knight's M110 manual; no direct
  quote found for Knight's, ArmaLite's AR-10 SuperSASS manual has it). Not the HK416 .22 (dummy catch, no slap
  clip). A listed gun must have a closing stroke, or the trigger pull check clears the flag at once. `GoMFixes.lua`
  requires HoldOpen before wrapping `onShoot` on a server: from outside, HoldOpen would set the flag first and the
  bolt part would not be fitted. Test: `tests/rack_bolt_test.py` (31 cases; break `noclose` / `noheal` / `nofit`
  / `nohold`).
- **GoM's muzzle points** (2026-10-26, `shared/GunsOfTien/MuzzlePoints.lua`, measured by `scripts/muzzle_audit.py` +
  `muzzle_audit_sheet.py`, side views in tmp/muzzle): the flash and the bullet / tracer start at the model's `muzzle`
  point; on 21 of GoM's 72 gun models it sat 1-7 (game units x 100) ahead of the barrel's end or inside it (only the
  distance along the barrel was off; height within 0.5). Moved to the bore's front at OnGameBoot and OnInitGlobalModData
  (`getAttachmentById("muzzle"):getOffset():set`). The AR-15 / M16s' point was at the front of GoM's AR muzzle
  mount device (5.4 cm): with GoM's flash hider, compensator or brake (3.5-4.3 cm) the flash now starts inside the
  device; suppressors turn it off (AttachmentCustomStats.lua). Left: guns under 1 cm off, the MP5K (compact stance),
  the `*_M203_Underbarrel` launcher models (CAR-15's point 19 cm ahead of its launcher, M16A2's at the rifle's).

## Gun lines and GoM attachment fixes (2026-11-23; built, not played)

Audit and decisions in `docs/attachments_audit.md`. **Rule (user: "I want the mod to be consistent. I don't want it to
keep inventing new information bloat and formats")**: a gun's Information lines are never hand-written again. Only
facts the game acts on, no flavour (barrel length, ejection, "prototype", iron sights folding: "remove flavor as it
adds bloat"), no full stops.
- `client/GunsOfTien/GunLines.lua` rebuilds, on the first tick (called from Tooltips.lua `install()` before its render
  wrappers and `dropAllSubjectStops`), the tooltipsPergun entry of every ranged gun of MarzGuns / GunsOfTien /
  GunsOfTienPost93, in this order: the gun's own `Uses ... rounds` line (the only line the per-gun files and Post-93's
  Tooltips.lua still write for a gun), `Integrated: <parts>` (GunLines.INTEGRATED for sights and cans, plus Gunworks
  FoldingBipod, an Underbarrel attachment in the spawn table's "required", an integrated bayonet),
  `Integrated Picatinny Rails: <sides>` (rail parts in GoM's spawn table "required"), `Available Picatinny Slots:
  <sides>` (Picatinny_Rail_<side> fittable), `Compatible Optics: ...` (only when the gun refuses some optics its
  rail / mount carries: "Red dots only", "Red dots, <names>", "<name> only"), `Compatible Mounting Device: <item
  names>` (optic parents that are not rails), `Compatible Muzzle Device: <item names>` (`*Muzzle_Mount_Device` in
  MountOn), `Can attach a bayonet` (Gunworks registry), then GunLines.RULES (M249 STANAG jam, PPK holster,
  speedloaders, stripper clip). Sides always Up, Down, Left, Right. `Integrated M-LOK Slots: <sides>` (after the
  Picatinny line) for the integrated rail parts in GunLines.MLOK, which stand in for an M-LOK handguard with no rail on
  the model (PS90 bottom and sides, MDRx .223 bottom; user asked "how about the MLOK?" when it was first folded into
  "Integrated Picatinny Rails"); rail sections bolted onto M-LOK (the MDRx's sides) are GoM's Picatinny Rail upgrades
  and stay "Available Picatinny Slots"; the Vector CRB's handguard carries a real bottom rail. Fittable = in the part's MountOn (Java `WeaponPart.canAttach`) with a required parent (Gunworks
  RequiredAttachment, all of `Dependencies`, one of `AnyDependencies`) integrated or fittable.
- Magazines: every magazine in a Gunworks profile, and the one `MagazineType` of a gun with no profile (read from an
  instance: the Item script has no getter), gets `Fits: <short gun names>` (display name minus its kind, " with ...",
  "(Two-Handed)"); old "Fits the ..." lines are dropped, "Uses" lines lose their full stop, other lines (belt links)
  stay.
- gen_handling_tooltips.py's gun rows in HandlingTooltips.lua (bayonet, speedloader, "Has Integrated ..." lines) are
  now overwritten by GunLines; its part rows and state lines still count.
- `shared/GunsOfTien/GoMAttachments.lua` (no sandbox option, as GoMFixes.lua): points added to GoM's loaded
  ModelScripts (`ModelAttachment.new` + `addAttachment`, MuzzlePoints.lua's way) and model lines appended with
  DoParam once per script object: AA-12 `rail_left` (17.3, 208.4, 20.0) / `rail_right` (-18.0, ...) on the shroud's
  sides at the bottom rail's distance (rail sunk 1.1 as GoM sinks its rails), `light_left` / `laser_right` at the
  M16A2's offsets from its rails (clear of the shroud); G36 `bipod` (0, 288.1, -0.5), as on the M16A2 from the rail's
  front (game units x 1000; `scripts/gom_points.py` measures all of it in Blender with fit_audit.py's code: the AA-12
  shroud is a box with few vertices, so its sides are found by ray casts). MountOn: AimRight laser + M16A2 (its spawn
  table fits one); bipods out of the G36C (too short, user), M4A1, XM177, MP5, MP5A2, MP5SD (overlap the foregrips by
  15 mm placed as on the M16A2: user, "if you find yourself needing to overlap from the foregrip, let's drop the bipod
  support"); foregrips out of the CAR-15 (its integrated M203 is under the barrel: no bottom rail ever). Loads before
  Lasers.lua, so the M16A2 gets the AimRight beam line.
- `GunsOfTien_RemovedParts` (gun -> parts it no longer takes; GoMAttachments.lua fills it) drives
  `server/GunsOfTien/RemovedParts.lua` (user: "force existing guns whose attachment slots are taken away to uninstall
  itself from the gun and place it beside the gun in that container"): on LoadChunk (objects' containers, corpses,
  floor items and bags in them, via `containsTypeRecurse` / `getAllTypeRecurse` per gun type; nothing sent, the chunk
  is on no client yet; a floor gun's part goes on its square at its offsets, `AddWorldInventoryItem(..., false)`),
  players 10 s after first seen (`syncHandWeaponFields` + `sendAddItemToContainer`; SyncHandWeaponFieldsPacket finds
  the gun through its own container's ContainerID and updates it in place, hands included) and vehicles once loaded
  (`sendReplaceItemInContainer` + `sendAddItemToContainer`), then `StatsFactory.ReapplyAllModifiers`. Kahlua has no
  `next()`. Test: `tests/removed_parts_test.py` (lupa, mocks; all pass).
- `scripts/attachment_audit.py` (lupa): loads every Lua file of Gunworks, GoM and both mods in load order (each mod's
  registries.lua first; unknown globals are stubs, globals with "_" nil as in game, missing vanilla modules stubs),
  fires the load events and the first ticks (so GunLines runs), and prints per gun: rails (integrated / rail /
  universal mismatch), mounts, every fittable part by kind, magazines, the final tooltip, and ISSUE lines (rail with
  nothing for it, part in MountOn never fittable, fittable part with no ModelWeaponPart line, spawn entry that cannot
  fit), then every magazine's lines. Run it after any attachment or tooltip change; 0 ISSUE lines on 2026-11-23.
  `list_tooltips.py` (the TODO review list) never read the per-gun tooltip files.

## Walther PPK (main mod, 2026-11-19; built, not played)

- **What**: Carl Walther's PPK in .22 LR as the post-war Ulm gun (serial suffix "LR"), held and reloaded as GoM's
  pistols, its own 8-round magazine with the brown finger rest only, HolsterSmall (vanilla's `HolsterAnkle` slot takes
  HolsterSmall only; every other holster slot takes it too), no GoM parts. Design and stats: docs/design.md 4o. Files:
  `scripts/build_ppk.py` (Blender, ~45 s: `GunsOfTien_PPK.fbx` PPK_BODY / PPK_SLIDE, `GunsOfTien_PPK_magazines.fbx`
  22LRMagazine8_PPK, PPK.png **512**, the magazine 128, `scripts/ppk_points.json` with the magazine's hand point in
  `_extras.mag_prop2`), `render_ppk.py -- DIR`, `make_ppk_art.py [--renders DIR --photo references/ppk22/
  ppk22_right_110860LR.jpg --left-photo references/ppk22/ppk22_left_ulm.jpg]` (icons on the Five-seveN cameras, sheet
  `docs/ppk_preview.png`), `gen_scripts.py ppk()` (models_ppk.txt, items_ppk.txt, fixing_ppk.txt, names),
  `shared/GunsOfTien/PPK.lua`, `client/GunsOfTien/PPKTooltips.lua`, loot and Hot Brass in the main mod's server files.
  Rebuild: build, render, art, then `gen_scripts.py` and `check_refs.py`.
- **References** (`references/ppk22/`, SOURCES.txt, contact sheets `sheet_*.png`; about 460 photos): Bing image search
  (`www.bing.com/images/async?q=...&first=N&count=35&qft=+filterui:imagesize-large`, parse the `m="{...}"` JSON for
  `murl` / `purl` / `t`; titles tell .22 lots from .32 / .380 ones) and Rock Island Auction's CDN, whose lot pages
  are behind Cloudflare but whose images are not: `cdn.rockislandauction.com/dev_cdn/<auction>/<lot>.jpg` and
  `<lot>-1.jpg`, `-2`... for the other views (lot 2079/47 has seven angles, 1042/4584 six). Measuring photo: a 3000 px
  studio right side of Ulm PPK 110860 LR (invaluable.com), traced at Walther's 155 mm (18.34 px a mm); its height
  from the grip's bottom edge to the rear sight then reads 96.4 against Walther's 100 with the flat base plate, so the
  scale holds. A PPK has the wrap-around grip covering the back strap; the PPK/S (and many search hits) the PP's
  frame with a bare steel back strap and a longer grip: check the back strap before using a photo.
- **Left side**: from a left-side Ulm "Modell PPK Cal. 22 l.r." photo (ppk22_left_ulm.jpg, 1100 px square), mirrored and
  fitted onto the right photo's silhouette by IoU with separate x and y scales (0.87; it is stretched 9 % vertically:
  eye readings off it disagreed with the right side by 3 mm until registered), then rescaled on the slide's top and
  bottom edges. The scratch tools (Bing fetch, contact sheet, mm-gridded crops, registration, warped crops, outline
  overlay) were session scratch; trace_outline.py's `flood_background` gives the masks (no scipy on the PC).
- **Model**: the slide is a loft of cross-sections along the bore (`loft()`, `slide_section()`: flat sides to 6 mm
  under the top, a superellipse to a 6.4 mm top flat; the front corners rounded in plan; the rear face is the side
  profile's slant, L 125-141), everything else slabs off the photo: frame with the nose under the slide's curved
  front cut, the hinged trigger guard and its opening and the trigger off the trace, the wrap-around grip (bevel
  3.2), the ring hammer (in its slot: the slide hides it when it runs back), the safety lever on the slide's left
  (boss, ribbed arm over the grip's top, forward tab; down = safe, as both photos), the round magazine button behind
  the guard on the left, the barrel fixed in the frame (out 2.4 mm at the muzzle; bared when the slide runs back).
  Widths: grips 25 mm (Walther), slide 22.6, frame 21.8 (a straight rear view of a true PPK: slide 0.91 of the grip,
  perspective allowed for). Silhouette IoU 98.0 % with the trace (opening less trigger as a hole; the trace's lanyard
  loop is not modelled). Trigger: the render's outline laid on the photo follows the blade's front face, tip
  (L 55.1, H 59.4) and rear face within about 0.5 mm.
- **Paint**: PPK.png is 512 where GoM's pistols are 256: at 256 a texel is about 0.9 mm on this gun and the
  serrations (22 at 1.45 mm) and port vanished. The kit's 3x5 font draws W as H, so the grip banner uses a 5x7 set
  (`FONT57`, `text57`); paint masks for the slide side must exclude the lever standing off it (`|x| < W_SLIDE + 0.1`),
  or the serrations print on the lever.
- **GoM parts left off** (tried in renders): the Beretta mount and sights towered over the slide, the lights and
  lasers hung in front of the guard (dust cover 30 mm), GoM's 9x19 cans stood taller than the slide. Adding them
  back is the Glock 21's pattern (points in build_glock21.py, ModelWeaponPart lines, Glock21.lua's MountOn appends).

## SVU (main mod, 2026-11-20; built, not played)

- **What**: TsKIB SOO's OTs-03 of 1991, semi-automatic, on GoM's SVD (design and stats: docs/design.md 4p). Files:
  `scripts/build_svu.py` (Blender, seconds: `GunsOfTien_SVU.fbx` SVU_BODY / SVU_FD_BODY / SVU_BOLT, `SVU.png` 512,
  `scripts/svu_points.json`), `scripts/render_svu.py -- DIR`, `scripts/make_svu_art.py [--renders DIR]` (icon on the
  SCARs' rifle camera, sheet `docs/svu_preview.png`: each side under its photo at 2 px a mm), `gen_scripts.py svu()`
  (models_svu.txt, items_svu.txt, fixing_svu.txt, names), `shared/GunsOfTien/SVU.lua`,
  `client/GunsOfTien/SVUTooltips.lua`, loot and Hot Brass in the main mod's server files. Rebuild: build, render, art,
  then `gen_scripts.py` and `check_refs.py`.
- **Built from GoM's SVD, not modelled**: GoM's receiver, cover, bolt, magazine catch, safety, handguards and gas
  system stay; its thumbhole stock and tangent rear sight are deleted; its trigger moves to the photo's place and its
  guard is shortened to the photo's 60 mm; the side scope rail (the +X plate and two pins, the gun's left) moves
  forward `RAIL_MOVE` with GoM's `rail_up` / `scope` points; the barrel between the gas block and the front sight
  block is squeezed so the front sight lands on the photo's; GoM's front sight tower and hood are lifted 32.5 (GoM
  units x 0.001) onto a folding post. New: the butt, grip and cheek rest (bevelled slabs of the photo's outlines), the
  trigger housing strip, the folding aperture rear sight on the cover's front, Bondarev's brake (a lathe profile over
  what is left of GoM's flash hider). The whole gun then moves back (`SHIFT`) so the trigger sits where GoM's SVD has
  it.
- **Measuring**: Kuzmin's right side of an SVU-A (references/svu/svu_a/kuzmin2015_svua_01.jpg, 2.026 px a mm) read on
  mm grids, registered on GoM's receiver's two ends (GoM's magazine then sits 15 mm further forward in it than the
  photo's). The photo is taken from above at an angle and GoM draws its SVD deep: rows above the receiver's bottom are
  scaled 1.25 (GoM's handguard 62 against the photo's 48), below 0.9 (the butt's toe level with GoM's short
  magazine's bottom, as on the photo). GoM's PSO-1 reaches further ahead of its AK mount than the real one does, so
  the rail sits 110 mm behind the photo's bracket to put the scope where the photo's is.
- **Island map of GoM's SVD_BODY** (y forward, z up, GoM units): stock y -0.148..0.057 with the grip, butt plate,
  receiver 0.016..0.214 and cover, the side rail plate x +0.008..+0.013 at 0.053..0.148 (the right side's S-shaped
  safety parts are at -x), trigger 0.069..0.079, guard 0.056..0.109, rear sight 0.209..0.253 over z 0.042, barrel
  0.213..0.662 (flash hider included), handguard 0.222..0.398, gas block 0.447..0.468, front sight block 0.585..0.611
  (collar below z 0.032, tower / hood / post above 0.028). GoM's SVD is drawn at 0.6625 of real (811.6 for 1225 mm).
- **Texture**: SVU.png is 512 with GoM's SVD.png in the top-left quarter (every GoM UV moved there); a camouflage patch
  in GoM's stock colours bottom left (brown, black blotches: the 1991 SVU's camouflage paint) for the butt, grip and
  cheek rest; plain steel in GoM's barrel colour top right for the new metal, with a dark band for the brake's bore.
- **Trigger group** (user, 2026-11-20: "the trigger guard is wrong. the trigger guard's top is fully attached to the
  gun"): GoM's SVD guard (a loop, shortened) and trigger are deleted; the guard (a band, `strip()`) and the hook-shaped
  blade are traced off the photo at 4.05 px a mm (`GUARD_OUT` / `GUARD_IN`, `TRIGGER`): the guard leaves the grip's
  front low down, runs forward and curves up into the housing strip, which is the opening's whole top; the blade hangs
  from it, its back bulging rearward, its tip hooked forward. The strip's top follows GoM's handguard underside
  (`HOUSING_TOP`, measured on the export by rays up from the strip: it rises 0.0088 to 0.0122 over the trigger) and the
  strip ends where the guard runs into it (user, 2026-11-20, on preview31: a flat plate standing off the handguard and
  running past the guard, "that gap in the top of the trigger guard"). Their rows use `pz_t` (hung from GoM's handguard bottom
  at the photo's row 88, Z_DOWN below), since pz() puts the photo's handguard higher than GoM drew it. A band built with
  `prism()` (outer + reversed inner as one outline) filled solid: the cap's triangulation closes a concave band.
  Check sheet: docs/sv_triggers_check.png (photo, model in the same mm window, outline on the photo for the SV-98 /
  SV-99s).
- **Not done**: the real SVU's trigger bar along the receiver's right side; the leaf-spring butt plate; the bayonet of
  the MVD poster's delivery kit (GoM's SVD takes none; sources disagree whether the SVU had a lug).

## SV-98 and SV-99 (Post-93, 2026-11-20; built, not played)

- **What**: Izhmash's SV-98 (7.62x54R, plywood stock) and SV-99 (.22 LR), one item `SV99` (user, 2026-11-20: "choose
  only one SV-99", "use the polymer stock style for SV-99 but use the green plywood": the 2009 polymer stock's shape
  in green plywood; the black `SV99P` and the plywood stock's own skeleton shape were built first and dropped the same
  day, commit 97d420f has both); design and stats docs/post93_design.md "SV-98 and SV-99". Files:
  `scripts/post93/build_sv98.py` / `build_sv99.py` (Blender, ~2 min each with the bake: FBX bodies, bolts and bipods,
  their magazines, 512 atlases, `sv98_points.json` / `sv99_points.json`, the SV-99's keyed `SV99`),
  `render_sv98.py` / `render_sv99.py -- DIR`, `make_sv98_art.py` / `make_sv99_art.py [--renders DIR]` (icons on the
  SCARs' rifle camera; sheets `docs/post93_sv98_preview.png`, `post93_sv99_preview.png`, each gun's outline in red on
  its photo), `gen_post93_guns.py sv98()` / `sv99()`, `shared/GunsOfTienPost93/SV98.lua` / `SV99.lua`, loot, Hot Brass
  and tooltip lines in Post-93's files, the "boltaction" durations in the main mod's GoMReloads.lua. Rebuild: build,
  render, art, `gen_post93_guns.py`, `check_refs.py`.
- **Modelled, not built on GoM**: GoM's M24 is too plain to carry the SV-98 (its look is the plywood stock), so both
  are kit models (slabs of the photo's outlines with their holes cut, lathed metal, per-pixel paint from baked maps;
  build_sv99.py imports build_sv98.py's plywood paint and shading). Origin from GoM's M24 (the closest GoM gun): the
  trigger blade 57.5 mm (real) ahead of the origin, the bore 16 mm over it, so the rifles sit in the vanilla clips as
  GoM's bolt rifles do.
- **Measuring**: SV-98 on zonawar's studio right side (references/sv98/sv98/ru_003.jpg, 1.566 px a mm over 1200 mm),
  read per 10 mm column (the stock's green and the metal's dark: tops, bottoms, holes); the outline overlay then
  moved the trigger blade (thin, nearly upright, tip turned back) and the bolt shroud 15 mm forward. The photo frame:
  x = 53 + 1.566 L, y = 281.1 + 1.566 R (281.1 centres the photo's barrel, 8..31 at L 950-1100, on BORE_R 24; 288
  draws every outline 4.4 mm off). Behind the grip the stock was re-traced in that frame off 5-10x crops on 2026-11-21
  (user: the notch above the thumbhole "looks ugly", "make it exactly as the reference"): the comb support is one
  concave curve from the riser block's foot (L 236.5) to the wrist top (it was a sloped wall 8 mm ahead of the block),
  the thumbhole the photo's egg (outer edge of its dark rounded rim), windows 3 mm deeper, comb pad, butt pad,
  crescent adjuster and its bracket over the stock's rear end (`ADJUSTER_BRACKET`). The bipod too, the same day (user: "seems like it's detached": a box hung under the forend's tip with a gap): `BIPOD_BAR` plugged into the forend's nose (which ended 6 mm past the photo's), `BIPOD_YOKE` ahead of it, the legs from `BIPOD_PIN`. SV-99: the stock
  on Kalashnikov's left side (black_polymer/kalash_SV-99_2.jpg mirrored, 1.530 px a mm), the lever, port, magazine and
  plywood off zonawar's right side of the green one (green_plywood/b2_003.jpg, 1.862); the action in "action mm" (A
  forward of the trigger, D down from the bore) from the crisp catalogue photo, registered on the trigger blade and bore. The first read
  of the green photo put the trigger 10 mm too far back and the receiver's front at A 135; the overlay showed the
  receiver runs to A 188 (its step down to the barrel) on both photos.
- **Triggers** (user, 2026-11-20: "SV-98 and SV-99 triggers are completely wrong"): the first blades bulged forward;
  the real ones are thin hooks hanging from the opening's top, the back bulging rearward and the tip curled forward.
  Re-traced off each photo (SV-98 at 6.3 px a mm, its opening too; the SV-99s' blade and steel guard per stock,
  `STOCKS[..]['blade' / 'guard_out' / 'guard_in']`) and checked by rendering the photo crop's exact mm window and laying
  the model's outline on it (docs/sv_triggers_check.png): within about 1 mm. The polymer stock's underside over the
  guard was 4 mm too low and hid the blade's root. Then (user: the SV-99's still "horrendous", "these red things
  should just be removed"; the SVU's and SV-98's approved): the red push-button safeties are gone, the guard's traced
  edges are smoothed by Chaikin corner cutting (`smooth()`, `resample()`: a Catmull-Rom spline overshot into spikes
  where traced points sit close) and the blade is a centre line with a width tapering from 5.6 / 3.8 mm at the root to
  a point (`blade_outline()`), the midpoints and spans of the traced edges: the straight-segment outlines kinked and
  their tips flared into hooks.
- **Rails**: the receiver rail is modelled (the kit's `picatinny`) and a hidden `<GUN>_Integrated_Rail_Up` is the
  parent of GoM's optics through `RequiredAttachment.RegisterRequired` (the Mk 11's way); the `scope` point is 3.2 x
  0.001 under the crossbars' top (the Mk 11's relation). fit_audit 2026-11-20: GoM's optics seat within ~1 of GoM's
  own medians, nothing flagged.
- **SV-99 toggle lever**: GoM's Bolt part, but drawn about its pivot: the lever's node has its origin at the pivot,
  `bolt_lock` and `bolt_fired` are both at the pivot, `bolt_fired` with rotate (-62, 0, 0) (game space, the engine's
  translate then rotateXYZ), so the lever swings back instead of sliding.
- **Handles** (user, 2026-11-20: the SV-98's and SV-99's "seem to be off and terrible"), re-read off the right-side
  photos. SV-98: a flat bar (8.5 mm wide, wider at the root; a unit lathe squashed in a frame whose width runs along
  the gun) hanging almost straight down from the bolt's root lug at the receiver's rear (`ROOT_LUG`, L 397-411) to an
  11 mm black ball; it had been a thin round rod leaning back from a root 15 mm too far forward. SV-99: the lever is a
  narrow dark steel bar with a bright front face (`LEVER`, `LEVER_FACE`, against the stock at x -22), no pivot disc,
  under the bright toggle strip painted from the receiver's rear (`PORTS`); it had been a pale plate with a disc.
- **Not seen in game yet**: GoM's `*Rifle_HB.xml` magazine bolt-action nodes with a Gunworks "boltaction" profile
  (Gunworks' Sync.lua says it supports nodes keyed on WeaponReloadType); the integrated bipods' fold.

## 9A-91 and VSK-94 (Post-93, 2026-11-24; built, not played; model for review)

- **What**: KBP's 9A-91 (current production: left dovetail rail, selector right, folding charging handle) and VSK-94 on
  one receiver, 9x39mm, design and decisions in docs/post93_design.md "KBP 9A-91 and VSK-94". Files:
  `scripts/post93/build_9a91.py` (Blender, ~2 min: `GunsOfTienPost93_9A91.fbx` 9A91_BODY / 9A91_STOCK_DEPLOYED /
  9A91_STOCK_FOLDED / VSK94_BODY / 9A91_BOLT, `_9A91_magazines.fbx` 9x39Magazine20_9A91, `_9A91_parts.fbx`
  9A91_Suppressor / 9A91_Muzzle_Mount_Device / 9A91_AK_Mount, `9A91.png` 512, magazine, can and AK mount 128, `a91_points.json` keyed `9A91` /
  `VSK94` plus `_mag_prop2`), `render_9a91.py -- DIR`, `make_9a91_art.py [--renders DIR]` (icons; review sheet
  `docs/post93_9a91_preview.png`), `gen_post93_guns.py a91()` (models_a91.txt, items_a91.txt, fixing_a91.txt, the
  can in CAN_DURABILITY / fixing_guns.txt, names), `shared/GunsOfTienPost93/9A91.lua`, lines in Post-93's
  Tooltips.lua, Loot.lua, HotBrass.lua. Rebuild: build, render, art, `gen_post93_guns.py`, `check_refs.py`,
  `attachment_audit.py`, `fit_audit.py`.
- **Measuring**: IMFDB's 9A-91silenced.jpg (2500 px studio right side, references/9a91/imfdb) at 2.785 px a mm: butt to
  muzzle 594 and receiver rear to muzzle 373 (Wikipedia) agree within 0.1 % once the muzzle under the can is placed
  0.31 of the handguard's length past it (KardeN's can-off photo); the height reads 192 against 190. Profiles are in
  that photo's pixels (`P(x, y)`), read on 10 px gridded crops; the VSK-94's stock, grip, guard, ears and handguard
  in IMFDB's VSK-94.jpg pixels at 2.56 (`PV`); its receiver is the 9A-91's. **Register a second photo on the part
  the guns share, by correlation, never on a hand-read axis**: the first build took the VSK photo's bore for y 400
  and its receiver for "5 % longer"; edge correlation of the 9A-91 photo's receiver (scaled 2.56 / 2.785) on the VSK
  photo puts 9A-91 (700, 240) on (808, 305) at exactly that scale (both halves within 1 px), so `BOREV` is 381.3
  (the can's axis reads 377-381) and the stock had sat 7.4 mm too high; the receiver's front is at VSK x 1360, not
  1377 (the gun is now 926 mm with the can against 932). Origin as GoM's AKS-74U against trigger and bore (blade
  0.066 ahead, bore 0.0148 up, measured on AKS74U_BODY), so both sit in the rifle clips as GoM's AKs.
- **Check a trace in 2D before Blender** (2026-11-24, after the user refused the first trigger group: "I don't accept
  this kind of detail"): draw every outline polygon on a gridded 6-10x crop of the photo with PIL (seconds) and fix
  it there; the Blender build and sheet take 4 minutes a round. What the first trace had wrong and the crops
  showed: the trigger is a thin crescent concave forward, not a straight sliver; the guard is a band along the
  bottom only, its front closed by the magazine catch's plate (9A-91), or a full loop of its own (VSK-94: `TG_9A91`
  / `TG_VSK`, each traced on its own photo); the receiver's rear outline ran round the stock's ear into the white
  background. The bright strip under the receiver is the side of the trigger frame (an open-bottomed steel box,
  Kuzmin's 12 / 14 / 27), so the receiver's underside steps up over it (`STRIP`, `trigger_frame`). The dark band
  under it ahead of the trigger in the IMFDB photo, and the dark wedge behind the trigger, are **the Kobra's side
  mount** on the far (left) side seen through the guard, not the gun (the user, 2026-11-24; a deep frame end with a
  pin and a grip "web" were modelled from them and dropped the same day): the user's two side photos without an
  optic (a current "14 BM 052" and an early gun) show open air there. A measuring photo with an optic fitted shows
  its mount through every opening; cross-check such oddities against photos without one before modelling them.
- **Stock hinge**: the strut is a stamped U channel as wide as the receiver (Kuzmin's 13, 36), open on top when
  deployed; its side walls run on as two ears on the receiver's sides round the hinge pin (the first build had a
  17 mm bar ending under a boss on the body, a visible gap: the user's "why is this not connected?"). `EAR` is on
  the stock nodes (deployed; folded = the same outline turned -170 degrees about the pin, `rot_px`), the pin, its
  washers and the lug between the ears on the bodies; the VSK-94's plain ear plates are part of its body.
- **Overlay check** (`make_9a91_art.overlay`): the photo's foreground must exclude the studio photos' soft grey drop
  shadow (`max(rgb) < 150`, not `min < 200`): counting it pulled the registration 10 px (3.6 mm) down and made the
  trigger guard look low. With it right: 9A-91 IoU 0.865, VSK-94 0.922 (below the optics; 0.821 before its bore
  was fixed), the trigger blade, guard and magazine catch on the photo's.
- **GoM's AK mount is drawn as our own bracket** (user, 2026-11-24: "is that how the mount really works on these
  guns? That looks horrible"): GoM's `AK_Mount` mesh (parts/rails.fbx, x -18..38, y -73..121, z -36..47 mm real) is a
  truss for the AK's deep receiver, its rail 62 mm over the clamp's middle; clamped on our dovetail it stood 33 mm
  over this receiver's low cover, while the real Kobra and PSO-1 clamp straight on the rail and sit just over the
  cover. So the item stays GoM's (needed for optics, ":AM" on found guns) and the guns' ModelWeaponPart line draws
  it with `GunsOfTienPost93.9A91_AK_Mount` (build_ak_mount, in `_9A91_parts.fbx`, texture 9A91_AK_Mount.png 128), as
  the AUGs draw GoM's side rail: a clamp on the dovetail, two posts, a bridge and an 80 mm Picatinny strip on the
  bore's line, its mounting face 10 mm over the cover (`rail_up`; `scope` the same point). It clears the folded
  stock (web top at cover + 7, the folded butt plate starts ahead of it). GoM's optics' origin is their rail seat
  (clamps to z -2.4, bodies y about -60..50, the PSO-1 -190..126). fit_audit: optics 0.1-2.0 in, none flagged.
- **Not done**: a Workshop preview (render_ad_guns.py / make_workshop_art.py specs); the 9A-91's diamond handguard
  (Kuzmin's gun) as an alternative look; the VSK-94's 10-round magazine; the folded stock is a simple channel on the
  cover with the butt at its front (Kuzmin 01 / 15), not the real stamped strut turned over.

## A-91M (Post-93, 2026-11-25; rebuilt the same day in eight remodel passes; model accepted: "this is good enough"; played)

- **Names in the game** (user, 2026-11-25: "let's name these A-91M 39 and A-91M 54 Prototype"): "A-91M 39 Assault Rifle" (`A91M`)
  and "A-91M 54 Prototype Battle Rifle" (`A91MPROTO`), their launchers "A-91M 39 / A-91M 54 Prototype Grenade
  Launcher"; README, forum, changenotes and mod.info use them. These notes, the comments and the item IDs keep
  "A-91M" and "A-91M Prototype".
- **What**: KBP's 1998 bullpup with the integral 40 mm launcher under the barrel, the 7.62 mm A-91M of KBP's
  catalogue (GoM's AK magazines). Design and decisions in docs/post93_design.md "KBP A-91M"; review sheet
  `docs/post93_a91m_preview.png`. **The 5.56A-91 export gun was built beside it overnight and removed** (user,
  2026-11-25: "No remove 5.56 version"): its body, magazine, launcher, items, names, loot, Hot Brass and tooltip
  lines are gone, `gen_post93_guns.py a91m()` pops its names from ItemName.json. The first 7.62-A91M
  with the launcher **over** the barrel is built beside it as the A-91M Prototype: section "A-91M Prototype". The 1990 "A-91" is a different, conventional
  compact rifle; the late 5.56 gun had a railed forearm instead of the launcher.
- **Files**: `scripts/post93/build_a91m.py` (Blender, ~2 min: `GunsOfTienPost93_A91M.fbx` A91M_BODY 6,152 tris /
  A91M_BOLT / A91M_RAIL_UP, `A91M.png` 512, `a91m_points.json`), `render_a91m.py -- DIR`, `make_a91m_art.py
  [--renders DIR]` (icon, overlay, sheet beside the photos), `gen_post93_guns.py a91m()` (models_a91m.txt,
  items_a91m.txt, fixing_a91m.txt, names), `shared/GunsOfTienPost93/A91M.lua`, lines in Post-93's Tooltips.lua,
  Loot.lua, HotBrass.lua, GripStances.lua, RealSingleFire.lua; the A-91M in the main mod's `muzzle_devices.py`
  AK762 (the AKM slant compensator). **GoM's PBS-1 fits the A-91M 39** (user, 2026-11-26: "let's allow A-91M 34 to
  be used with PBS please"; it had been left off because no source shows a suppressor on the gun): its line in
  `a91m()` (the launcher weapon `A91M_GL` gets it too, as the GP-25 Groza does, so the can stays drawn while the
  launcher is in use) and A91M.lua's `appendMountOn`; render_ad_guns.py `a91m_pbs` shows it on GoM's mount, on the
  bore. preview41 counts it (80 of 123 with Post-93). Not the 54 Prototype: the PBS-1 is a 7.62x39 can.
- **The first model was rejected** (user: "the current A-91M is terrible looking"): every part one flat extrusion
  of its side outline at nearly one width, an almost black texture with nothing on it, and parts named wrong (the
  rifle's tall front sight tower taken for a launcher leaf, the charging hook for a diopter, an invented charging
  knob on the right). Its outline overlap was already 0.83, and the rebuild's is the same: the score says nothing
  about looks. Rebuilt under the new rule "three remodel-check passes" (Decisions):
  - *rebuild*: parts identified from more photos (GunRF's field strip; Commons' A-91.jpg and Kuzmin's Interpolitex
    2011 / 2012 photos of the 5.56 gun from 3/4, saved in references/a91), profiles re-read from 4-5x gridded
    crops, and **depth in steps**: sight housing 18 mm on a 29 mm launcher breech on the 46 mm tube, lower 33 mm with
    raised bars to 37, steel receiver 30 under a rounded 37 mm cheek cover, 42 mm butt pad, the handle's fork and
    rear strut as pairs of plates (the strut's sheared in from the lower's width to the handle's), the tower's
    A-frame with hood ears and a post, a real bore in the tube and the brake, bosses for the dial and pins;
  - *pass 1*: colours pulled together (the real gun is black all over: painted steel 38, polymer 33; the first
    rebuild read as a two-tone gun), the launcher breech's sloped top, the launcher ring round and of steel, the
    lower's ledge and front frame standing proud, dimples lit from one side, the selector's marks redrawn thin
    (lever, white line to a diamond, a dot: left only), the handle's window, the gas block's grooves;
  - *pass 2*: the hump its own crisp part (the cover's 4.5 mm rounding had turned it into a fin), a rounder grip
    (bevel 5 in 3 steps), a sheen band on the round parts (tube, gas tube, brake), the cheek recess shaded under
    its upper lip and lit along the lower one, the catch bracket lighter, a thicker trigger blade, the sling loop;
  - *pass 3*: top light on every part (upper faces lighter, undersides darker), the handguard's bars lit with
    shaded gaps, brighter screws, the launcher ring's height.
  **Rejected again** ("it's still terrible... The triggers still look bad. The circle on trigger guard's front is
  not correct"), and the rule went to six passes. Four more, each from 5-9x crops of the largest photos (Commons
  A-91.jpg at 1200 px for the lower and launcher, Kuzmin's at 2250 px for the upper):
  - *pass 4*: **the trigger guard read again**: the opening is a stadium (end radius 19 px, not a rounded
    rectangle); the launcher's trigger is a **loop as tall as the opening set in its front end** (13 x 19.6 px,
    8 mm deep; it had been a small free oval); the rifle's is a **broad fin** hanging from the opening's top with a
    small block in front (it had been a thin crescent). The selector is a **steel lever** with a knurled knob over
    the rear dimple (the "white line and diamond" of the small photo are its edges and square end), the dimples
    half-moon scoops; the handguard's bars deep and rounded; the brake four ribs and a crown; the launcher sight's
    housing with a notch cutout, a cross pin and the dial as a hole with its lever; the front sight tower two
    stamped side plates with an oval slot and the post between; **the cheek cover a flat top with a broad chamfer
    each side and a lighter pad on it** (the "recess" was that pad); on the right the **AK-style fire selector**
    (called a case deflector plate until 2026-11-25) with its lever, rivets, the white cross and red fire marks (Kuzmin 2011 and GunRF's A91M.jpg, the 5.56 gun: the
    invented ejection port is gone);
  - *pass 5*: charcoal instead of black (steel 60, polymer 52, rubber 66: GoM's AK-47's range; at 38 / 33 nothing
    read in the renders), the loop's wall, the fin's belly, its block against it, a wider lever;
  - *pass 6*: the receiver box no longer pokes through the chamfer (its top under the cover's foot), the lever's
    square end, the bars flush with the lower's bottom line;
  - *pass 7*: the pad's front flange in rubber, the cheek pad's tone; the sheet
    gained the photo-over-model panels (trigger guard 5x, front and rear halves 3x) placed by the model's frame.
  **Rejected a third time** (user, with a crop of the strut: "still wrong. it's not a seprate circle.... it's like
  a C connected to the oval. Also this is wrong why are they separated?"):
  - *pass 8*: **the launcher's trigger is a C-shaped bar, not a ring**: the guard's opening ends at the front in
    half an oval (13.5 x 21 px), and the bar is that oval's rear half, its ends running into the opening's top and
    bottom edges (a full loop inside the opening left a gap all round it). **The upper joins the lower**: the
    receiver box and the cover now start inside the lower's rear end (x 544 / 549), where a 2-4 px see-through slit
    had been left between x 549 and 553. The hump is a ridge as wide as the cover's flat top, the chamfers running
    on under it to the front (as a full-width block it stood on the cover like a box).
  Two checks to make on every gun from this: no part may float (a trigger, loop or lever must touch what carries
  it), and no two bodies that meet on the real gun may show daylight between them at any zoom.
- **Review tools made for it** (scratch, re-creatable): gridded zoom crops of the measuring photo (grid every 10
  px, labels every 50) to read coordinates; the photo and the photo-scale render stacked at 3x, front and rear
  halves, which is what showed the wrong shapes and tones each pass. Looking only at the outline overlay hides them.
- **Renders are no longer mirrored**: render_a91m.py scales its camera x by -1 (game space as Blender world space
  is the mirror image, "Handedness of the review renders"), so `A91M_left` is the true left side with the muzzle
  on the left, as the measuring photo, and left-only details (the launcher sight's dial, the selector's marks,
  painted or built where x > 0) show on the left of the gun.
- **Controls, named by the sources** (2026-11-25, user: "accuracy is a must"): the fire selector is the AK-style
  lever on the RIGHT of the receiver (Modern Firearms: "on the right side of the receiver, well behind the trigger
  guard"; Kuzmin 2011's right-side photo shows the lever and its marks), `selector` in build_a91m.py (it was called
  a case deflector). The steel lever with a knurled knob on the LEFT of the lower, ahead of the trigger guard (the
  measuring photo, the field strip's part 7), is no selector; Modern Firearms, GunRF, Small Arms Review and
  Wikipedia do not say what it is, so it is `left_lever`. **Hunted 2026-11-25** (user: "Hunt it"; no KBP manual
  for the A-91M is on the web, spec-naz.org / bstudy.net / oruzhie.info did not load): most likely the
  **safety-selector flag**. GunRF's Russian A-91M page (and bezpekavip.com, the same text): "Флажок
  предохранителя-переводчика расположен с левой стороны ствольной коробки"; the gun is the 9A-91's mechanism,
  whose first version had its safety-selector on the left above the trigger guard (moved right when the optics
  rail took the left side); a forum gives the A-91M's positions as ПР - 1 - 3. Against it: weaponland.ru and a
  vk article (both on "the A-91") and Modern Firearms put the selector on the right, as our AK-style one,
  which is drawn from the 5.56 gun's photo; Small Arms Review only guesses at a mirrored one. No source names a
  launcher safety, bolt catch or latch there. Not proven, so the part keeps its name and both levers stay.
  Closed 2026-11-26 (user: "I thought we confirmed this already with some of the pictures"): the photos settle its
  shape and place, which the model follows; only its purpose is unproven, which nothing in the game uses.
  **Games** (same day, user: "how do games model it?"): Battlefield 3 / 4 / 2042 / Play4Free, Ghost Recon Future
  Soldier, SOCOM Fireteam Bravo 3 carry the 5.56A-91, none animates a selector, and their wikis (Fandom, IMFDB)
  refuse automated fetches, so their screenshots were not seen. Sketchfab (open API): a game-style A-91
  (migueld1994, 2014; crop docs/a91m_left_lever_game_model.png) draws our lever as a diagonal bar on the launcher
  housing with a half-moon scoop at each end of its swing, i.e. **two positions**; B3RT0's and TastyTony's models
  show the AK-style selector on the right behind the grip, over the magazine (as weaponland.ru and the vk article).
  That turns the reading: with the three-position selector on the right, a two-position lever on the launcher's
  housing beside the launcher's trigger is more likely the **launcher's safety** (the GP-25 has its safety flag
  on the left); GunRF's "left of the receiver" then fits nothing seen. Still an inference. Cases leave forward on the right through a channel along
  the barrel (bstudy.net, zonwar.ru): no deflector plate. Renames only: the FBX and texture rebuild byte-identical. The other render scripts still
  mirror.
- **The measuring photo shows the LEFT side** (muzzle left). The 7.62 gun's right side has no photo: the fire
  selector and its marks are the 5.56 gun's (Kuzmin 2011, GunRF A91M.jpg), placed by the magazine's
  position; the launcher's right side is plain.
- **The charging hook** (`A91M_BOLT`) stands on the piston rod through the gas tube's slot under the carrying
  handle (the field strip's part 3) and rides back 100 mm with GoM's AK bolt swap.
- **The launcher** is the Groza-1 GP-25's path (GoM's M16A2_M203): hidden `A91M_GL_Integrated` (PartType
  Underbarrel) swapped by Gunworks for `A91M_GL`, model "self" = the same body with `muzzle_gl` at the tube's front.
  Two triggers in one opening on the real gun (the launcher's ring in front, the rifle's crescent behind), modelled.
- **Muzzle**: `canon` is the Grozas' AK one (0.0282 behind the muzzle), so GoM's AK devices overlap the built-in
  slotted brake (the AKM slant compensator 7.4 in), as on the Groza-1.
- **Not done**: a Workshop preview; playing it.

Not built, by the user's word (2026-11-25, "no"): the 1998 leaflet's shorter two-grip A-91M as a third gun, and
the aluminium SV-98.

## A-91M Prototype (Post-93, 2026-11-25; three remodel passes, the user's corrections, then rechambered; played)

- **What**: `GunsOfTienPost93.A91MPROTO` "A-91M 54 Prototype Battle Rifle" (names: section "A-91M"): the body of the first A-91M, its 40 mm
  launcher OVER the barrel (user: "GoT A-91 7.62 version with the launcher on top"), which in the game is a
  7.62x54R battle rifle on the SV-98's magazines (its 10, and a 20 made for it). **Two steps the same day.** First the real gun: 7.62x39,
  the A-91M's magazines and numbers, named "7.62-A91M" (id `762A91M`), its body from the photo; the user liked the
  model ("Nah this is fine. I like it now"). Then, seeing that the two guns were the same in play: "Let's both name
  them the same, except one of them has a longer barrel", "can we use a different calibre for the longer barrel
  too? Like 7.62x51 or 7.62x54. We can call this prototype", picked 7.62x54R (told it is an invented chambering),
  and "you'll have to work on this without references. Just know the calibre and make some parts longer. take note
  of Scar-L and Scar-H differences and other guns. this is a prototype after all." Everything below about the
  photo is the first step; **"Rechambered" is the second**. Shared with the A-91M
  (`shared/GunsOfTienPost93/A91M.lua` loops over both): FAMAS reload, handle rail and optics, launcher, loot places,
  Hot Brass values. Sheet `docs/post93_a91m_proto_preview.png`.
- **Rechambered** (design table in docs/post93_design.md "KBP A-91M"): the SV-98's magazine profile (GoM's SVD
  magazine at first, see "The 20-round magazine"), 600 rpm with more spread, the HK417's damage with the SVU's reach, slower to aim, more
  kick, Jam 1.0, 4.8 kg, GoM's FAL's sight window, GoM's SVD's shot at 231 / 66, no muzzle mount or devices
  (`muzzle=False` in `A91M_GUNS`; taken out of muzzle_devices.py's AK762 again). **The body is stretched in
  `stretch(G)`**, not redrawn: everything behind the photo's magazine well front (x 300) moves back 30 px = 23 mm
  (the round is 21 mm longer: well and bolt travel), the barrel is 1 mm thicker a side and 35 mm longer ahead of
  the launcher's front plate, the flash hider bigger; 824 mm long. The texture's fixed places follow through
  `REAR`. The magazine sits with its rear on the catch and its top 15 mm in the receiver, upright (`MAG_FIT`). The
  photo's overlay and the `openings` check no longer fit behind the well (the sling ring is flagged: it sits 30 px
  behind the photo's); render_a91m.py and make_a91m_art.py draw each gun's own magazine (`SPECS`).
- **The 20-round magazine** (user, 2026-11-25, after hearing that the SVD magazine's 10 rounds were thin for
  automatic fire: "yes introduce a 20-round mag which is also compatible with SV-98"):
  `GunsOfTienPost93.762x54Magazine20_SV98` "SV-98 20Rds 7.62x54mm Magazine", an invented magazine of the SV-98's
  pattern. A magazine that fits both wells makes them one pattern, so the prototype takes the SV-98's 10 as well
  and no longer GoM's SVD magazine. `scripts/post93/build_sv98_mag20.py` imports build_sv98.py and calls its
  `build_magazine(extra, name)` (55 mm more body, the same origin at the feed lips' front) into its own
  `GunsOfTienPost93_SV98_magazine20.fbx` and 128 px texture, so the SV-98's files are not rebuilt.
  `gen_post93_guns.py` `SV98_MAGS` writes both magazines' models and items (MountOn = SV98;A91MPROTO in the
  script); SV98.lua's profile "7.62x54mm SV-98" holds both and A91M.lua registers the prototype with it
  (`require "GunsOfTienPost93/SV98"`, `GunsOfTienPost93_SV98.MAGS / PROFILE`). The prototype's receiver is 16.5
  mm a side (`REC_HALF`) over the magazines' 15, which would have lain in its faces. Found: the prototype with
  the 20 (40 %) or the 10 (10 %), its kits with 20s, the 20 also in GoM's high-capacity Russian magazine
  spawner; the SV-98 is found with its 10 as before. make_sv98_art.py draws both magazines' icons at one scale,
  so the 10's icon is smaller than it was. Not rendered: the SV-98 with the 20 in (it hangs 55 mm lower).
- **Files**: `scripts/post93/build_a91m_proto.py` (imports build_a91m.py for the helpers, materials, wear and the
  handle clamp, and sets its photo frame through that module's globals: `base.S / ORIGIN / BORE / P`;
  `GunsOfTienPost93_A91MPROTO.fbx` A91MPROTO_BODY 7,776 tris / A91MPROTO_BODY_GL / A91MPROTO_BOLT /
  A91MPROTO_RAIL_UP, `A91MPROTO.png` 512, `a91m_proto_points.json`). `render_a91m.py -- DIR A91MPROTO` and
  `make_a91m_art.py A91MPROTO
  [--renders DIR]` take the gun as an argument (default: the A-91M, as before). `gen_post93_guns.py a91m()` writes
  both guns into models_a91m.txt / items_a91m.txt / fixing_a91m.txt; a gun's `points` / `file` / `gl_body` /
  `mags` / `muzzle` keys name its points file, FBX, the launcher weapon's mesh, its magazines and whether it
  takes the AK muzzle mount.
- **References** (references/a91, SOURCES.txt): only two photos of this gun exist in reach, both the RIGHT side:
  Modern Firearms' 762-a91m.jpg (1024 px, the measuring photo, leaf raised) and zonwar.ru's (880 px, leaf folded).
  Small Arms Review's 1998 article has drawings of an earlier, shorter gun with two separate grips (KBP's leaflet:
  595 mm): a third real version, not built. No photo shows the left side, top or front: the left is the right
  without the selector plate, the case chute and the wire; the widths are the A-91M's.
- **Which side a photo shows**: muzzle on the right = the gun's RIGHT side. SOURCES.txt had this photo down as the
  left side. So `_photo` is rendered from the right (render_a91m.py `SPECS`).
- **Scale from the magazine**: GoM's AK-47 magazine outline fitted to the photo's magazine (scale, tilt, place;
  scratch tool, a coarse grid then hill climbing on the overlap) gives 1.289 px a mm, a tilt of 4.25 degrees
  (bottom forward) and makes the gun about 760 mm long, against the later A-91M's 660. The same fit on the A-91M's
  photo gives 1.2425 against the 1.294 it was built at (from "660 mm"), which is the "GoM's larger magazine" noted
  there. The barrel, gas tube and flash hider come out at AK sizes at 1.289 (15, 19 and 26 mm), which 660 mm would
  not give. **The fit matches GoM's whole magazine to the photo's seen part** (GoM's is that much shorter than a
  real one), so its origin put the lips at the receiver's bottom edge; as the 7.62x39 gun the magazine was
  seated 22.7 mm in instead (the Grozas' seat), moved up along its own axis, its `magazine` point carrying the
  tilt (`rotate = 4.25 0 0`: a rotation about X reads the same in the game, the render scripts and
  make_mp7_art's `attach`). The game's gun now draws the SV-98's magazines (see "The 20-round magazine").
- **What the parts are** (text sources in SOURCES.txt): the plate with a pointer and red marks on the receiver's
  right is the **AK-style selector** (the A-91M's twin was misnamed a case deflector; renamed 2026-11-25); the bar under
  the beam ending over the grip is the **case chute** (cases leave forward on the right); the hook under the handle
  is the charging handle; the tall blade is the **launcher's folding sight leaf**. Raised it is in the measuring
  photo; folded, zonwar's side view does not show it, and a fin as wide as the photo's cannot lie on top of the
  tube without cutting into it, so it is hung on a cross pin beside the tube's left and folds forward along it.
  The rifle's body has it folded, `A91MPROTO_BODY_GL` (the launcher weapon's model: Gunworks' Underbarrel `model =
  "self"` draws the launcher item's own WeaponSprite) has it raised. Both bodies are one core mesh joined with the
  leaf's mesh, the raised one turned about its pin after unwrapping and baking, so they share every texel.
- **The launcher** sits 4 mm right of the centre (Small Arms Review: "offset slightly to the right"), `muzzle_gl`
  at its mouth.
- **Passes** (each: render, photo over model part by part at 4-14x, list, fix):
  - *first build*: the magazine hung below the receiver (the fit's origin), the guard a thin wire, the launcher a
    plain cone on a box, floating catch and lever, black "dark" parts read as holes;
  - *pass 1*: magazine seated; the launcher's bell, hex nut, breech housing under the axis, the leaf's lug; the
    stock split into a beam and a narrower lower; tones (a 40 "dark" for the tubes); grips' ribs deeper;
  - *pass 2*: the guard's bow as a circle, the hook thicker, the bell's rim, clips;
  - *pass 3*: the guard's front run straight down from the frame, the cover's seam 2.5 px lower, heads that were
    texel blocks (the receiver's pin, the selector plate's rivets) made meshes, parts that only touched made to
    overlap; then grip, strut and fore grip as ONE slab with the opening as its hole (three slabs left a crease).
- **The user's corrections while it was being built** (2026-11-25, each with a crop of a render):
  - "this trigger is bad. in your reference. it's just shine and NOT transparent": behind the trigger the guard's
    two edges part, and the bright wedge between them had been built as a gap between two thin members. It is the
    same polished metal: one solid piece. **White in a studio photo is not always background.**
  - "I don't know why your models have holes": slits of 1-3 px where bodies only met edge to edge (cover / butt /
    receiver, receiver / magazine catch).
  - "the launcher is floating which is not correct": brightness down the photo's columns shows the beam's top at
    row 193, not 199 (behind the launcher the gas tube lies sunk in it and hides the edge), and the photo dark from
    the tube down to it. The beam was raised and a saddle put under the breech and the tube's rear.
  - "this part should be solid" (a 28 px crop, not placed for certain): every remaining enclosed opening where
    the photo is not background was closed (under the tube ahead of the beam, over the sear).
- **The check made from this** (`make_a91m_art.openings`, run by the sheet): flood-fills the photo-scale render's
  see-through regions and prints each enclosed one with the photo's mean brightness there; under 180 it is flagged.
  What remains open here: the handle, the finger opening, the frame's opening, a 12 px gap under the tube's mouth,
  the sling ring. A `slab` whose bar is thinner than two bevels turns inside out (the frame's top bar closed the
  top of the opening until it was made 22 mm): the same check shows it as an opening that shrank.
- **Not done**: playing it; a Workshop preview; the left side is a guess; texture at 512 like the A-91M.

## Tokarev TT-33 (main mod, 2026-11-25; model built in six passes and wired the same day; played)

- **What**: the Tokarev release's pistol (TODO.md "Next guns"), `GunsOfTien.TT33` "Tokarev TT-33" with
  `762x25Magazine8_TT33`; design and numbers: docs/design.md 4q. Files: `scripts/build_tt.py` (Blender, ~2 min:
  `GunsOfTien_TT33.fbx` TT33_BODY / TT33_SLIDE, `GunsOfTien_TT33_magazines.fbx`, `TT33.png` 512, the magazine 128,
  `scripts/tt_points.json`), `render_tt.py -- DIR`, `make_tt_art.py --renders DIR --photo
  references/tt/tt33_left_rama_6553.jpg --right-photo references/tt/raw/commons_001.jpg --views
  references/tt/raw` (icons on the Five-seveN cameras, sheet `docs/tt_preview.png`), `gen_scripts.py tt33()`
  (models_tt33.txt, items_tt33.txt, fixing_tt33.txt, names), `shared/GunsOfTien/TT33.lua` (the PPK's pattern: its
  magazine's own profile in the "7.62x25mm" family, GoM's slide swap and "pistol_reload", magazine at 50 % on a
  found gun), `client/GunsOfTien/TT33Tooltips.lua`, RealSingleFire.lua, loot (Loot.lua: World_Oldies_Spawner and
  World_Import_Pistol_Spawner) and Hot Brass in the server files. Built as the PPK: upside down at export, origin
  11 mm behind the back strap's deepest point (photo L 191.4, H 70), 0.603. check_refs.py clean,
  attachment_audit.py loads it with 0 ISSUE lines. Rebuild: build, render, art, then gen_scripts.py, check_refs.py.
- **TT-30 or TT-33** (the user chose "TT-30"; the wish list said TT-33): they do not differ in play (same round,
  eight-round magazine, barrel), and outside only by the TT-30's removable back strap (a seam down each side of
  the grip's rear), its trigger and a lower rear sight; inside by the barrel's lugs and the lock work. Every photo
  found is a TT-33 (Commons' "TT-30 Tokarev 001 / 002" are Armemuseum's 1940 gun, a TT-33), and about 93,000
  TT-30s were made against well over a million TT-33s. So one gun, modelled as the wartime TT-33 and named so
  (user, 2026-11-25: "We can go with your recommendation"). The 9x19 Norinco Model 213 (the Tokarev sold in the US
  in the 1980s and 1990s, with a safety) was offered as a variant that would differ in play: "do not add new
  guns".
- **References** (`references/tt/`, SOURCES.tsv, `sheet_commons.png`, `sheet_ria.png`; 86 photos, fetched with the
  new `scripts/ref_hunt.py`): Wikimedia Commons (29 picked from Category:TT pistol by title) and Rock Island
  Auction's CDN (nine TT-33 lots, six angles each: 5010/81, 5010/463, 5039/558, 5039/276, 2084/373, 5040/87,
  5018/123, 5019/593, 5004/439, plus group lots). **Bing's image endpoint now answers scripts with unrelated
  pictures** (2026-11-25: books, worse with `adlt=off`), Fandom answers 402 / a Cloudflare page, Commons answers
  429 after about 30 files and also to its API after a few quick calls (ref_hunt.py paces both and stops on a
  429): the PPSh-41's Commons photos are still to fetch (`references/_fetch_commons.py` holds the picked titles).
  Measuring photo: Rama's flat studio left side of a 1944 gun (Commons "Tokarev TT-33-IMG 6553-white.jpg", only
  the 1920 px size could be fetched: 7.70 px a mm at 195 mm; the height reads 127.6 mm, the published 134 with
  the lanyard loop hanging). Right side: Armemuseum's 1940 gun (1200 px, read by fractions of the length).
- **New tools** (kept in the repo: the PPK's were session scratch and lost): `scripts/ref_hunt.py` (commons /
  search / urls / ria / sheet), `scripts/ref_crop.py` (a crop of the measuring photo with a mm grid in the
  builder's (L, H), and `--overlay` = the model's red outline from a render_*.py photo-scale view over it: the
  part-by-part check of the remodel passes). Edges that the eye reads 3-6 mm wrong off a crop (the grip panel
  against the frame) come out of **brightness sampled along rows and columns** of the photo in (L, H): ribs give a
  jumpy row, smooth steel a flat one (the panel's rear edge leans from L 171 under the tang to 2.8 mm inside the
  back strap; I had drawn it parallel to the back strap, 6 mm too far back at the top).
- **Model**: the slide a loft (flat sides, superellipse shoulders over its upper 4.6 mm, the rear rounded down to
  the tang, narrower at the very back), its recoil spring tube under the barrel a slab **narrower than the frame**
  (half 8.4 against 9.6): the tube runs back into the dust cover when the slide recoils, as on the real gun (at
  the slide's width it swallowed the frame). Frame, guard (its opening off the trace), grip panels (one slab a
  side, the left one cut away at the heel for the lanyard loop, a wire ring folded up against the frame), the
  trigger filling the guard's rear (it slides straight back; overlapping frame and guard, no slit), the hammer's
  toothed round spur as real teeth in its outline, the slide stop on the left (round head, arm, thumb shelf) and
  its split clip on the right, the catch's round button left and slotted end right. Painted: the wartime
  serrations (seven wide oval cuts, a narrow one ahead of each, run out of the lower edge), the relief flats at the
  front, the stop's notch, the ejection port (right, over the shoulder; L 82-113), the extractor behind it, the
  ribs and the star in a ring with CCCP, serial and year. kit.slab collapses a hole whose wall to the outline is
  thinner than two bevels (the guard's opening lost its roof until the guard's top went up inside the frame).
- **Passes** (1 build + 5 remodel, each from photo-with-outline crops at 16 px a mm, trigger and guard first):
  1 the guard's roof, the trigger to the rear wall, hammer teeth, the tunnel's facet, the stop's round head,
  contrast; 2 steel raised to GoM's M1911 grey (92; at 50-68 nothing read), ribs at 2.4 mm (the atlas holds
  0.75 mm a texel: the real 1.9 mm pitch washed out), the right side from Armemuseum's photo (port, extractor,
  clip); 3 the spring tube narrower than the frame, the port dark, a slimmer trigger; 4 the grip panel's edges
  from brightness rows; 5 the review sheet. Silhouette IoU 99.4 %; the only see-through region in eleven views
  is the guard's opening.
- **Copper** (user, 2026-11-25, on the first sheet: "can we also change the texture of TT-33 to copper as well like
  the reference?"): the steel's base colour comes off the measuring photo now (its slide reads 138 118 101 lit, its
  frame 99 81 72): 132 104 80, grips 50 35 26, the sheen and edge wear tinted warm; the first try (116 98 84)
  still read grey under the bake's shading.
- **Loot**: GoM's `Zombie_Oldies_Spawner` hangs its guns on zombies' backs (ExtendLootAreas.lua's
  gunOnBackBountyHunter), so a pistol kit does not go there; `World_Oldies_Spawner` and the import pistols do.
- **Not done**: playing it.

## PPSh-41 (main mod, 2026-11-25; built and wired the same day; played)

- **What**: the Tokarev release's submachine gun, `GunsOfTien.PPSH41` "PPSh-41 Submachine Gun" with
  `762x25Drum71_PPSH41` and `762x25Magazine35_PPSH41`; design and numbers: docs/design.md 4r. Files:
  `scripts/build_ppsh41.py` (Blender, ~2 min: `GunsOfTien_PPSH41.fbx` PPSH41_BODY / PPSH41_BOLT,
  `GunsOfTien_PPSH41_magazines.fbx`, `PPSH41.png` 256, the magazines 128, `scripts/ppsh41_points.json`),
  `render_ppsh41.py -- DIR` (the whole gun at 3 px a mm plus four 8 px a mm views, left_a .. left_d, for the
  part crops), `make_ppsh41_art.py --renders DIR --photo references/ppsh41/ppsh41_left_ria84_1677.jpg
  --right-photo references/ppsh41/raw/ria_000.jpg --box-photo references/ppsh41/raw/commons_003.jpg` (icons: the
  SCARs' rifle and rifle magazine cameras, the drum from its front quarter as the RPD's; sheet
  `docs/ppsh41_preview.png`), `gen_scripts.py ppsh41()`, `shared/GunsOfTien/PPSH41.lua` (GoM's Thompson pattern:
  both magazines in one profile in the "7.62x25mm" family, 900 rpm with the Thompson's spread, the cocking handle
  on GoM's Bolt swap, the "thompson_marz" reload now in GoMReloads.lua, GoM's SMG stance in GripStances.lua),
  `client/GunsOfTien/PPSH41Tooltips.lua`, loot and Hot Brass in the server files. check_refs.py clean,
  attachment_audit.py loads it with 0 ISSUE lines.
- **GoM's Thompson first** (memory: render GoM's equivalent before modelling): its drum faces forward (a slab from
  the side), its three magazines share one Bip01_Prop2 with their origins at the top, its `magazine` point is in
  the well; the gun's origin is the rear top of its pistol grip. The PPSh-41 has no pistol grip: the SV-98's rule
  (GoM's M24: the trigger 57.5 mm ahead of the origin, the bore 16 mm over it) puts the origin in the top of the
  stock's wrist (photo L 552.5, H 149). Our magazines have their origins at the middle of their tops and take
  GoM's point with their middles moved onto GoM's drum's and 30-round box's (`prop2_moved`).
- **References** (`references/ppsh41/`, 49 photos; SOURCES.tsv, sheets): Rock Island Auction lots 89/405, 74/1515,
  74/1383, 73/1730, 84/1677 (both sides at 4800-7000 px, top close-ups, drums and pouches) and 27 Commons files
  (three more quarters, the box magazine: commons_003, commons_014). Measuring photo: lot 84/1677's left side
  (7078 px), levelled by 0.29 degrees on the jacket's top edge (a line fitted through its top row, sights thrown
  out), traced at 843 mm (8.25 px a mm, 202.5 mm tall with the drum). The right side (handle, slot) from lot
  89/405 by fractions of the length. Widths from lot 89/405's top view (raw/ria_002.jpg): 7.7 px a mm, the same
  between the rear cap's front (L 470), the rear sight's (L 414) and the handle (L 384).
- **A side photo lies about anything off the gun's middle plane**: the lens was over L 421 and close, so the drum
  (100 mm ahead of it, 68 mm of radius towards the lens) shows its edge **plus its rear face**: 59 mm in the
  outline. Fitted to that outline alone it came out 53 mm thick; the top view gives 39 mm at 105 mm further from
  the lens, about 45 real, and the side photo's two edges solve to 43-49 mm for a lens 0.8-1.2 m away. So the
  outline's IoU (94 %) is not a target for the drum; the body's columns agree within 2 mm. The same top view put
  the ejection port at L 316-365, 14 mm wide (it was 296-366 and ran onto the right shoulder), and the stock at
  48 mm of wood round a 33 mm receiver (it was 38). Check widths and anything round against a second view
  before trusting a silhouette fit.
- **Model**: the barrel jacket a slab with its four slots **cut through** (painted ones were mush at 256: a texel
  is 3.3 mm on an 843 mm gun), the barrel inside thick enough (r 9.6 against the slots' 18 mm) that no light comes
  through them; the compensator its own slab with the port through both sides, where the real gun is see-through
  too; receiver, the rear cap, the hinge lug and pin, the lower receiver with its band against the stock, the
  stock one slab (bevel 5.5), a thin butt plate, the guard a pressed strap (kit strip), the J-shaped trigger, the
  selector's block and lever, the flip rear sight between two guards, the hooded front sight a ring (from the
  side an orthographic view shows it as a block; the photo's arch is perspective), sling loop and plate on the
  left. The drum: a lathe along the barrel, pressed rings on both faces, the hub behind, the neck on top with a
  round in it. The box: a curved slab (R 483, 222 mm, its foot 54 mm forward: off Commons' photo of a gun with the
  box in), two ribs painted down each side. The see-through regions of the side views are the guard's opening and
  the compensator's port only.
- **Passes**: 1 build (slots painted, the barrel ending in the port, a kinked trigger, no hinge lug, the box 20 mm
  short); 2 the slots cut, the lug, the trigger a J, the handle and its slot from the right-side photo, the box
  longer; 3 steel down to GoM's Thompson's tone (56), birch orange as the photo (204 118 46; at 136 76 36 it read
  as walnut), a wider sight hood, a smooth comb; 4 a thin butt plate; 5 by numbers, not by eye (the traced
  outline's top and bottom edge against the render's alpha every 4 mm, scratch `pp_fit.py`): the stock's whole
  profile off the outline (read off gridded crops it was 2-5 mm thin, with an upright butt; the real one slants),
  the sight hood 27 mm long (was 17), the rear sight 4 mm forward with a gap before the cap, the guard's bow 3 mm
  back at the front and forward at the rear, its plate ahead of the bow, the hinge lug 3 mm deeper, the catch,
  the compensator's slant: IoU 92.0 to 94.9 %; 6 the top view (above): the drum 45 mm thick, hanging 5 degrees
  foot forward (its front edge leans in the side photo; turned and moved in the mesh after painting,
  `DRUM_TILT` / `DRUM_BACK`), the port, the wider stock; the box magazine's icon lit with the rifle's light (the
  SCAR magazine camera's own light was fitted to GoM's blue STANAG icon and turned it blue); 7 (user, the same
  day, on the sheet's guard crop: "What honestly is this?") the selector had been a box with a spike: now its
  two-step housing, the stud and the bent-wire lever with its open teardrop eye, and the trigger's blade, all
  off a 16 px a mm crop (`ref_crop.py ... 428 524 76 122 --px 16`). Small parts get that crop **before** the
  sheet is shown, not a guess at 3 px a mm.
- **Not done**: playing it; the right side's plate differs a little from the left's on the real gun and is not
  modelled; the drum's cover catch and the box's lips are plain.

## Skorpion vz. 82 (main mod, 2026-11-26; built and wired in one sitting; played, model passed)

- **What** (user, 2026-11-26: "For makarov guns, let's add Skorpion and Kedr"): `GunsOfTien.SKORPION` "Skorpion vz. 82
  Machine Pistol" with `9x18Magazine12 / 24 / 30_SKORPION`, the first main-mod gun for the 9x18mm round; design and
  numbers: docs/design.md 4s. Only the Czechoslovak army's Sa vz. 82 (1982) is a 9x18 Skorpion (vz. 61 .32 ACP,
  vz. 83 .380), so main mod. Files: `scripts/build_skorpion.py` (Blender, ~45 s: `GunsOfTien_SKORPION.fbx`
  SKORPION_BODY / _BOLT / _STOCK_FOLDED / _STOCK_DEPLOYED, `GunsOfTien_SKORPION_magazines.fbx`, `SKORPION.png` 256,
  the magazines 128, `scripts/skorpion_points.json`), `render_skorpion.py -- DIR`, `make_skorpion_art.py --renders
  DIR --photo references/skorpion/skorpion_left_9mak.jpg --mags-photo references/skorpion/raw/mf_004.jpg
  --open-photo references/skorpion/raw/commons_010.jpg` (icons on the MP7 cameras as the TMP's; sheet
  `docs/skorpion_preview.png`), `gen_scripts.py skorpion()`, `shared/GunsOfTien/Skorpion.lua` (the TMP's pattern:
  pistol-held, Holster, GoM's "handgun2" reload, 850 rpm; the bolt with both cocking knobs is the gun's Bolt part,
  as the PPSh-41's handle; the wire stock on Gunworks' FoldingStock with GoM's MAC-10 stock stats, each state its
  own node drawn in place), `client/GunsOfTien/SkorpionTooltips.lua`, its kit in Loot.lua (`SKORPION_KIT`: the
  Russian spawner, or the short SMG one with Extend Loot Areas, see "Loot by Extend Loot Areas" under the 7.62x25 /
  9x18 section; the 30 in the high-capacity magazine spawner), Hot Brass in HotBrass.lua. check_refs.py
  clean, attachment_audit.py loads it with no ISSUE line.
- **References** (`references/skorpion/`, SOURCES.tsv): Commons "Sa vz 61 Pistol 9 Makarov.jpg" (CC0, 5841 px: a
  current Czech Small Arms 9x18 semi-automatic, left side, stock folded, a translucent polymer magazine) is the
  measuring photo; Rock Island lots 2044/364, 2075/711, 2099/447, 2037/456, 1031/1048 (vz. 61 pistols: rear, top and
  3/4 views for the widths, 31 mm upper, 24 frame, 29 grip); modernfirearms.net's photo of a vz. 82 with its three
  steel magazines (raw/mf_004.jpg: 12 / 24 / 30 rounds, 100 / 158 / 187 mm, 4.8 mm a round, the selector marked
  20 / 0 / 1) and of the stock open; Commons' vz. 61 with the stock open (the arms slope 10 degrees down). The
  Commons category is "Sa vz. 61 Škorpion" (ref_hunt.py now survives titles outside the console's code page).
- **The measuring photo is a phone's from about 450 mm, and that matters**: the far stock arm shows 10 mm inboard
  of the near one (two arms 37 mm apart). So a point z mm nearer the lens than the middle plane is drawn
  1 + z / (D - z) further from the lens axis. build_skorpion.py `rl()` takes a photo point at a known depth back to
  real millimetres and `fix()` does it for a slab's outline (each vertex's depth = half width x the cosine between
  its outward normal and its direction from the axis: a hard near / far switch made outlines cross themselves);
  render_skorpion.py renders `left_persp` **through the same lens** (a perspective camera 450 mm out, on the photo's
  axis), and that view, not an orthographic one, is laid on the photo and scored: IoU 93.8 % with the magazine's
  column left out (the photo's magazine is not the vz. 82's). Against the published figures the middle plane then
  reads 0.7-2 % small (sight radius 147 for 148, folded 264.5 for 270), so the gun's nodes are exported at 1.012.
  Rule for the next close-up photo: find two parts at known different depths first; if they disagree by more than a
  millimetre or two, model the lens.
- **Model**: the upper a stamped box in prisms (two side rails and the top ahead of and behind the top ejection
  port; built as one outline it left a step and a 4 mm slit before the rear cap), pressed ribs round it, the rear
  cap with the hinge lug, the machined frame, the grip in two slabs (the wider block under the frame, the hand's
  part; **orange-brown beech**, user 2026-11-26: "Can we use the brown orange grip for skorpion?", the wooden grip
  the Skorpion is known by, painted with a grain and its four grooves on the measuring photo's plastic grip shape:
  army vz. 82s are mostly seen with black plastic), the guard a strip off the traced opening, the trigger off the trace, the selector a boss and a
  lever with its thumb piece, the wire stock one continuous tube (left eye, leg, arm, down, the butt's U, up, the
  arch over the barrel, and back on the right) with its knurled collars and cross piece; the open stock is the
  folded one's mesh swung 190 degrees about the hinge on the same texels. Texture: islands packed on quarter turns
  only and the stock's shrunk (`repack`): at 256 px a rib on an island lying at an odd angle is a staircase, and
  the wire took a third of the atlas. **Area-weighted normals** (`weighted_normals`, Blender's Weighted Normal
  modifier, sharp edges kept): a rounded edge under the kit's 35 degree sharp angle tilts the normals round a large
  flat face, whose triangles then shade as a fan of wedges (seen on both new guns' grips; the TMP's grips are
  built the same way and have it).
- **Passes**: 1 build; 2 the lens correction smoothed; 3 the upper without seams, the grip in two, the selector's
  lever, steel up to GoM's MP5K tone (it was darker than the Micro Uzi); 4 the grip's ribs and grooves, the
  selector's marks as dabs (3.6 mm digits are noise at 256); 5 the atlas repacked; 6 weighted normals, the slit
  before the rear cap closed; 7 (user, on two crops of the sheet: "Fix these spacings. at the center of each image
  should be enclosed properly") light showed between the trigger's web and the grip, and between the barrel cap,
  the stock's front bend and the receiver's slanted face: the frame's web now runs on into the grip, and the upper
  has a nose over the cap up to the bend (in the photo the far arm's bend fills that wedge; I had called it real).
  Both came from `fix()`: two bodies that meet in the photo are drawn by different faces (one's near, the other's
  far), so corrected they stand 2-4 mm apart. **Bodies that meet get an overlap after the lens correction, and an
  enclosed-region check is not enough: a slit open to the outside is not listed.** Side-view see-through regions
  now: the guard, the butt's U under the barrel, the lanyard loop, and the gap between the folded stock's rear
  bend and the cap.
- **Not done**: playing it; the right side is the left's without the selector (no photo of a vz. 82's right side
  was found; the Rock Island pistols show the same slot and knob); the magazines' catch notch and witness holes are
  plain; the selector's digits are dabs.

## PP-91 Kedr (Post-93, 2026-11-26; built and wired the same sitting; played, model passed)

- **What**: `GunsOfTienPost93.KEDR` "PP-91 Kedr Submachine Gun" with `9x18Magazine20 / 30_KEDR`; design and numbers:
  docs/post93_design.md "PP-91 Kedr". **Post-93 because** Wikipedia gives production and service from 1994 and every
  photographed gun is stamped "ПО ЗМЗ 1994г" (modernfirearms.net says limited manufacture in the early 1990s;
  nothing found dates a gun before July 1993). Files: `scripts/post93/build_kedr.py` (KEDR_BODY / _BOLT /
  _STOCK_FOLDED / _STOCK_DEPLOYED, `GunsOfTienPost93_KEDR_magazines.fbx`, `KEDR.png` 256, `kedr_points.json`),
  `render_kedr.py -- DIR`, `make_kedr_art.py --renders DIR --photo references/kedr/kedr_left_open.jpg --folded-photo
  references/kedr/raw/commons_008.jpg --right-photo references/kedr/raw/commons_003.jpg` (sheet
  `docs/post93_kedr_preview.png`), `gen_post93_guns.py kedr()`, `shared/GunsOfTienPost93/Kedr.lua` (the Skorpion's
  pattern; 1000 rpm; the bolt's side in the right port and the cocking handle on the left are one Bolt part),
  tooltips, loot (`LORE_GUNS`: the Russian spawner; with Extend Loot Areas `EXTENDED_GUNS`: the short SMG one) and
  Hot Brass in Post-93's files. It
  fires the main mod's 9x18mm round and Post-93's PMM and RG028. The two guns' magazines are not shared (user asked,
  2026-11-26: the real ones do not interchange).
- **References** (`references/kedr/`): zonawar.ru's studio photo on gunrf.ru (raw/gunrf_000.jpg, 2000 px: left
  side, stock open, 30-round magazine) is the measuring photo, a true side view: at 3.522 px a mm the muzzle to the
  hinge knob's rear is the published 305 mm folded and the open gun 535 (530 published). Vitaly Kuzmin's 37 photos
  (Commons, CC BY-SA 4.0) are sharper but **every one is taken at a slant**: laid on the studio photo by the muzzle
  and the hinge, their magazine catch sits 11 mm and their trigger 13 mm too far forward (a tilted-plane projection
  fits the pairs to 1-3 mm). They say what a part is, not where it is. The first trace was made from one of them
  and thrown away for that.
- **Model**: the stamped receiver one slab with the magazine housing, the front sight's bracket round the barrel
  with its hood's round window cut through, the hinge bracket, the grip one slab with the chequered panel painted,
  the guard a strip, the trigger off the trace. The stock folded: two struts, one along each edge of the cover's top, and the
  slotted butt plate hanging in front of the receiver with the barrel through its slot (two cheeks, the plate's two
  tines, the solid end with its knurled catch); open: the strut down to the butt, the plate standing up from its
  end. The stock has **two struts**, flat strips on edge (`STRUT_X` = |x| 9.5-12.5 mm), one each side: folded,
  one along each edge of the top with the front sight's hood between them; the side views show them as one.
  Built as a single 9 mm bar on the right until 2026-11-26 (read off Kuzmin's slanted "Kedr 04"); the user, with
  a 3D render of a folded and an open gun: "it needs to be left and right". Superhive's "Russian PP-91" render
  draws one plate as wide as the receiver: wrong, do not follow it.
  Weighted normals and the quarter-turn atlas as the Skorpion.
- **Passes**: 1 build (IoU 96.1 % against the studio outline at once: a true side view needs no lens model); 2 the
  butt plate's top, the cover's catch, the bracket's two holes; 3 the strut moved to the right, the folded plate's
  shape, the selector's broad lever, the bolt's plate down from near white; 4 weighted normals; 5 the strut sunk
  into the cover (a 1 mm slit of light ran under it); 6 (user: "Weird space here for Kedr as well"; the picture
  did not reach the session, so the two found were closed) the grip's top now runs up inside the receiver (a line
  of light followed the receiver's stepped bottom) and the folded butt plate's cheeks reach back over the front
  sight's bracket (a slit stood between them). 7 (user: "it needs to be left and right") two struts, one each side. See-through regions: the guard and the hood's window.
- **Review renders hide textures under a highlight**: Workbench's specular highlight on a flat face seen square on
  is one even sheen, so the grip's chequering and the receiver's rivets vanished in the side views while showing in
  the 3/4 ones. Both render scripts set `show_specular_highlight = False` (render_tmp.py always did).
- **Not done**: playing it; the right side's markings (АВ / ОД / ПР) are three dabs; the cocking handle is a small
  block, the real one a hooked lever; the sling loops are left off.

## PP-19 Bizon family (Post-93, 2026-11-27 models, 2026-11-28 wired; played)

- **What** (docs/post93_design.md "PP-19 Bizon family"): `GunsOfTienPost93.BIZON` "PP-19 Bizon
  Submachine Gun" (9x18, 64 helical `9x18Magazine64_BIZON`, no stock), `BIZON201` (9x19, 53 helical, AKS-74 stock),
  `BIZON207` (7.62x25, box `762x25Magazine35_BIZON` + invented helical `762x25Magazine45_BIZON`, fixed stock,
  integrated left / right rails, optics on the AK mount like the others), `VITYAZ` (9x19, `9x19Magazine30_VITYAZ` and the clipped pair
  `_PAIR` / `_PAIR_2`, AKS-74 stock with its own fold). Files: `scripts/post93/build_bizon.py` (Blender: one FBX for
  the four bodies, BIZON_BOLT, the stocks; one for the magazines; `bizon_points.json`), `make_bizon_art.py` (icons
  on the 9A-91's cameras with the stocks open (user, 2026-11-28), and `_mag_prop2` written into bizon_points.json: run it after every build, it is lost
  when build_bizon.py rewrites the file), `render_bizon.py` / `make_bizon_preview.py` (review sheets),
  `gen_post93_guns.py bizon()` (models_bizon.txt, items_bizon.txt, fixing_bizon.txt, recipes_bizon.txt, names; it
  also writes `bizon_model_points.json`, every gun's resolved points, for render_ad_guns.py), registries
  `shared/GunsOfTienPost93/Bizon.lua`, lines in Post-93's Tooltips.lua, HotBrass.lua, Loot.lua; Workshop page
  preview49 (render_ad_guns.py `bizon` / `bizon201` / `bizon207` / `vityaz`, make_workshop_art.py preview49, a 2x2
  grid: four guns stacked through gun_pair came out too small to read). Rebuild: build, make_bizon_art,
  gen_post93_guns, check_refs, attachment_audit, fit_audit (all clean on 2026-11-28: 0 ISSUE, nothing flagged).
- **Registered as the 9A-91**: rifle-held and two-handed, GoM's "ak_rifle" reload, the AK bolt swap with
  GunsOfTien_RPK.CLOSES_ON_EMPTY, the stocks on Gunworks' FoldingStock with GoM's AKS-74U stats and spread. No
  SMG grip stance (GoM gives its AKS-74U none; the stance list is the MP5 / FAMAS reload guns). One magazine profile
  per gun ("9x18mm Bizon", "9x19mm Bizon", "7.62x25mm Bizon-2-07", "9x19mm Vityaz") in the rounds' families.
- **The Vityaz pair is GoM's MP5 jungle pair**: two items (`_PAIR` side 1, `_PAIR_2` side 2, each MaxAmmo 60, one
  name and icon), Gunworks' StackedMagazines group "9x19mm 2x30 Vityaz Dual Magazines" with GoM's `jungleMagReload`
  numbers, both in the Vityaz profile. Our pair mesh has the second magazine 25 mm to the left and 15 mm lower
  along the 5 degree rake, so side 2 is the same mesh drawn at a gun point `magazine_2` moved by that (no second
  mesh). Taped and parted by `GunsOfTienPost93_MakeVityazDualMag` / `_SeparateVityazDualMag`, GoM's MP5 recipes.
- **Optics**: GoM's AK_Mount on all four (the -2-07 too, user 2026-11-28: "bizon-2-07 should use AK mount for top
  rail instead"; its handguard's top rail then removed from the mesh, side rails kept) is drawn with GoM's own mesh at GoM's AKS-74U
  `rail_up` / `scope` (the same receiver at the same origin and scale; fit_audit puts every optic within GoM's
  margins), not a bracket of ours as on the 9A-91 (whose receiver is lower). **AK mount and the optional top rail
  exclude each other**: both are PartType RailUp, and one `scope` point serves every optic, 12 mm higher on the
  mount than on a cover rail, so the PP-19 and -2-01 got no optional top rail (Q5 listed one; the user confirmed
  the AK mount as built, 2026-12-01). GoM's optional rails come through the main mod's Rails.lua (PP-19, -2-01 Left / Right on the
  handguard's sides; Vityaz Down / Left / Right, its sides at the lower handguard, photo L 120, H 130, half width
  W_HG); the -2-07's left / right are hidden integrated parts with RequiredAttachment, as the PS90's. Accessory points use
  GoM's offsets from the rail point (its M249 / our SCARs): scope +2.3 mm up, light +6.2 mm out, laser +7.3 mm out
  and 0.8 down, foregrip 2.5 mm under.
- **Muzzles**: the -2-01 and Vityaz the 9x19mm family as the UMP9 (MountOn appended in Bizon.lua, `_GoT` models in
  the scripts); the PP-19's compensator is part of its body; the -2-07 none, since no 7.62x25mm muzzle family
  exists (the TODO's "7.62x25 mount" does not; left to the user).
- **Numbers** (bizon() header): PP-19 0.55-0.95, Hit 46, Aimingtime 30, range 25 (a step over the Kedr,
  stockless); -2-01 and Vityaz GoM's MP5 less the stock (Hit 44, Aimingtime 42; open +8 / -4); -2-07 1.0-1.55, Hit
  52, range 35 (over the PPSh-41, 345 mm barrel). Sound by sound_model.py: 57 / 16, 93 / 27, 90 / 26, 92 / 26.
  650 / 680 / 700 / 750 rpm. Sights: MP5K's window on the PP-19, CAMP_CARBINE's on the -2-07, MP5's on the others.
- **Loot**: GoM's Russian rifle spawner and Undead Survivors' mercenary rifle spawner always (rifle-held, so never
  the short SMG spawner the one-handed Kedr takes with Extend Loot Areas), the crime rifle spawner with Extend Loot
  Areas; the 45 helical and the pair in GoM's Russian high-capacity magazine spawner. preview34-36 and preview41
  regenerated.

## Drum audit and drums (both mods, 2026-12-02; built, not played)

- **The audit** (user: "audit each gun if they can take drum mags ... e.g. vector accepts c mag"): every magazine-fed
  gun's final profile read by running GoM's, the main mod's and Post-93's shared Lua in lupa against Gunworks' real
  `Magazine.lua` (scratch script; 85 guns, 46 profiles). Guns with no drum that take a real one got one ("All
  identified"); searched and none exists: UMP45 (only a film prop C-Mag), MAC-10, Vityaz, the AUG HBAR's 7.62x39
  (real kits take AR-pattern 7.62x39 magazines, not AK). Beta's own compatibility list (Wikipedia "Beta C-Mag") adds
  the Uzi and Mini-14 (both built). KCI's 100-round Mini-14 twin drum is a Beta C-Mag clone: not a third Mini-14 item.
- **Items**: main mod `556x45Magazine100_AUG` (AUG A1, and the Post-93 A3 through AUG3_MAGS / A1_MAGS),
  `9x19Magazine100_UZI` (all four Uzis, one mesh), `223Magazine100_Mini14` (GoM's MINI_14); Post-93
  `45Magazine40_DRUM` (ProMag: Glock 21, Vector .45, CRB), `9x19Magazine50_D50` (Magpul D-50 GL9) and
  `9x19Magazine100_CMAG` (Beta) (GoM's Glock 17, Vector 9mm, SDP), `762x51Magazine50_HK417` (H&K's own, 2025: HK417,
  HK417S; the D-50 does not fit an HK417), `223Magazine65_Mini14` (ProMag). Weights GoM's: its C-Mag 0.55, MP5 100
  0.33, M92FS 50 drum 0.25; HK417 0.5 (our D-50 / SCAR-H drum), ProMag 65 0.45 (GoM's PMAG 60). Names in GoM's style
  ("AUG BETA CMAG 100Rds 5.56x45mm Magazine", "Glock-17 PMAG 50Rds 9x19mm Drum Magazine").
- **Shapes** (`scripts/drums.py`, shared by every builder): `cmag` = two 12-sided drums with sunken end panels and a
  hub, either side of a straight feed clip, joined by a bridge (GoM's `556x45Magazine100_CMAG` rendered first, faces
  front/back; Commons "Beta C Mag 001/002.jpg" for the layout); `single` = one 32-sided drum under a feed tower, an
  optional winding lever on the front face. Every drum faces front and back. Sizes: 5.56 C-Mag drums r 52 x 80 deep
  (Beta's 7.62 one is 333 x 142 x 97 mm), 9mm C-Mag r 57 x 44 (Beta's MP5 one 284 x 120 x 44), D-50 GL9 r 50 x 46,
  ProMag G21 r 54 x 52, HK r 64.25 x 90 (H&K: 128.5 across, 206 tall: our feed tower came out 72 against its 77.5),
  ProMag Mini-14 r 56 x 76. Colour: GoM's black (60, 59, 58, its C-Mag / M92FS drum textures' median), not the guns'
  ~34 `magpoly`; no capacity numbers (blurred to smudges at 128 px).
- **Frames**: built in a magazine-local frame (mm, origin at the feed lips' top centre, axis down -z) and mapped by a
  matrix: `drums.raked(rake, shift)` for the Vectors (their well's 0.342 rake) and the AUG (`-MAG_RAKE`: its lips
  lean forward), identity for the Uzi; `drums.fit_to(ref, k_ref, k)` for magazines modelled in another space: GoM's
  Glock 17 and our Glock 21 (pistol space, upside down: lips at game -z), the HK417's 20 and GoM's Mini-14 30 (rifle
  space, lips up). It takes the ref's PCA long axis and the middle of its top 30 mm; the HK417's squat 10 gave PCA its
  depth as the long axis, and its level-cut lips on a raked body put a 2 mm top slice on a corner (half depth 61
  instead of 43) before the 30 mm rule. Drops (lips to the drums' top): Vectors 100 (the housing's foot is 96 down the
  axis), Glock 17 129, Glock 21 119, AUG 24 (well mouth 13 under the lips, the release lever at H 66), Uzi 100 (the
  full Uzi's grip; the Mini's and Micro's show more clip), HK417 72.4 (the 20 shows 140 below the well), Mini-14 41.4
  (GoM's stock underside at the magazine point, read from its body mesh; GoM's scale for the gun 0.000653 / mm from
  its length against Ruger's 946 mm Ranch).
- **Files**: build_vector.py (`DRUM_SPECS`, `VECTOR_DRUMS`, `PISTOL_DRUMS`; Vector and pistol meshes in the Vector
  magazines FBX, each its own texture), build_aug.py (`CMAG`), build_uzi.py (`CMAG`), build_hk417.py (`build_drum`,
  its own `GunsOfTienPost93_HK417_drum.fbx`: the 10 / 20 share an atlas painted elsewhere; `drums.texture_one` bakes
  it), build_mini14_drums.py (both Mini-14 drums, one FBX per mod), make_drum_art.py (all eight icons: front
  three-quarter, pitch 16, the MP7 drum's light; `--sheet` beside GoM's drum icons). Review renders:
  render_vector.py `--drums`, render_aug.py / render_uzi.py / render_hk417.py (their drum views). Registries:
  Vector.lua (profiles, families, PISTOL_PARTS model lines on the Glock 17 / 21, spawn chances), AUG.lua (both
  mods), Uzi.lua, HK417.lua, new Mini14.lua in both mods (RPK.lua's way: GoM's "Mini14" profile appended, a
  ModelWeaponPart line by DoParam, GoM's spawn table entry appended); loot with the high-capacity magazines (main
  mod's C-Mags in GoM's AR high-cap spawner, the Uzi's with its long magazines; Post-93's in the tactical one);
  "Uses ... rounds" lines (AUGTooltips, UziTooltips, Mini14Tooltips.lua, Post-93 Tooltips.lua). Rebuilding
  build_uzi.py rewrites the Uzi magazines' textures off by 1 in a few pixels, and build_hk417.py rewrites its gun and
  magazine FBX bytes: restore them from git when only the drums changed.
- Not yet checked in game: the off-hand prop during reloads (every drum takes its gun's short magazine's Bip01_Prop2,
  as GoM's long magazines do), the drums against the body in the hold animations.

## Makarov PM, M3, Colt 635 and AC-556 (main mod, 2026-12-02; uploaded in 3.28.0, remodelled the same day for 3.28.1; played)

User: "m3 grease gun, ac-556, Makarov PM and Colt 635 ... finish everything and let me review the finished products",
after asking for guns "that ha[ve] existing stuff in our calibres". All four pre-1993, all in the main mod.
- **Makarov PM** (9x18mm; `build_makarov.py` from build_tt.py, photo overlay in `makarov_reference_outline.json`,
  `render_makarov.py`): 161 mm, its own 8 (`9x18Magazine8_MAKAROV`, profile "9x18mm Makarov PM"), modelled upside down
  like every pistol-held gun (TURNED), the slide swapped on firing (`slide_fired`), GoM's pistol reload; stats under
  GoM's 9mm service pistols (0.7-1.0, crit 15, hit 44, aim 26, recoil 13, range 18, 0.73 kg, sound 106 / 30), 600 rpm
  in RealSingleFire; HolsterSmall (user, 2026-12-02: the ankle holster, as GoM's Detective .38 and our PPK). The 9x18 muzzle mount (family 918) at the muzzle (CANON_AT_MUZZLE): its barrel is not threaded,
  as the TT-33's and Skorpion's take the mount the same way. Loot: a legal import from 1991 (East German / Bulgarian
  surplus), so the civilian handgun and imported pistol spawners, as the PPK's kits, with 9x18 boxes.
- **M3A1** (.45 ACP; `build_m3.py`; rebuilt in the remodel below, this bullet's items and loot unchanged): its own
  mesh at our scale (0.000603), receiver tube, the long ejection cover on the right, the wire stock as `M3_STOCK`
  (points `stock` / `stock_folded`, slid in 178 mm), two magazine meshes. Items (`gen_scripts.py m3()`): GoM's THOMPSON item
  copied from GoM's script each run (sounds, handling), every GoM ModelWeaponPart line dropped (no bolt part: the
  bolt is only seen through the covered port), stats between GoM's MAC-10 and Thompson for its 8" barrel (0.9-1.4,
  hit 50, aim 38, recoil 14, range 28, 3.0, sound 70 / 20 from sound_model.py). Feed: its own `45Magazine30_M3` (its
  Bip01_Prop2 from GoM's Thompson box via `prop2_moved`) and GoM's MAC-10 30 / 40, drawn on the M3 as
  `45Magazine30_M3` / `45Magazine40_M3` (GoM's mesh is at GoM's size and in another axis frame), profile ".45 ACP M3",
  the MAC-10 magazines' MountOn appended. Ours fits GoM's MAC-10 too (user, 2026-12-02): its MountOn, GoM's "45 MAC10"
  profile, and a DoParam model line on GoM's MAC-10 (as RPK.lua's on the AK-47) for `45Magazine30_M3_GoM`, our 30
  rebuilt by build_m3.py in GoM's MAC-10 space: GoM draws its MAC-10 magazines in the gun's own space (no `magazine`
  attachment on either model) and the MAC-10 is modelled upside down, GoM's 30 there at x +-0.0106, y 0.0254-0.0567,
  z -0.0433 (top) to 0.1261 in the art scripts' game frame; ours turned 180 degrees about y, scaled 1.1466 (GoM's
  length) and its top's middle on GoM's. Stock: GoM's `MAC10_Integrated_Stock_Folded / _Deployed` parts and stats (FoldingStock, found folded). 450 rpm,
  automatic only (`FireModePossibilities = Auto`, user 2026-12-02; our M249 and RPD the same), Thompson reload and SMG stance, Hot Brass out
  to the right. ACP45_GUNS (the .45 mount and parts at its muzzle). Loot (lore): World_Army_Rifle_Spawner (the M3A1
  was the US tank crews' gun into the 1990s; Fort Knox, the Armor School, is in Knox County) and
  World_Oldies_Spawner beside the Thompson, as GoM's kits (6 magazines, 6 boxes).
- **Colt 635** (9x19mm; `build_colt635.py`): GoM's XM177 body with its barrel and moderator shortened by a y-map and a
  magwell block textured from a dark patch of the same texture; GoM's XM177 item copied (stats 1.0-1.6, hit 52, aim 36,
  recoil 12, range 32, 2.1), XM177 stock parts, AR bolt / handle, `ar15_rifle` reload, 900 rpm; joins the main mod's
  "9x19mm Uzi" profile (Colt's magazines are modified Uzi ones), Rails.Register as the XM177; NINE_GUNS. Kept from
  GoM's XM177: its A1-style upper and teardrop forward assist, with the A2's brass deflector added (user,
  2026-12-02; `DEFLECTOR` in build_colt635.py: a wedge behind the ejection port, the port's height, face forward,
  textured from GoM's upper beside it; GoM's M16A2 and M4A1 share the XM177's receiver mesh, none has one to copy). Loot: the
  police SMG spawner beside the Uzi, its Uzi 20 / 32.
- **AC-556** (5.56; `build_ac556.py`): GoM's Mini-14 body plus a fire selector on the right rear of the receiver and
  a bayonet lug under the barrel (both boxes on a blued-steel texture patch); GoM's MINI_14 item copied, Auto / Burst
  / Single as the real selector (Gunworks' `RealBurst`: `RateOfFire.BURST_DEFAULT_COUNT` 3 rounds at the gun's rpm,
  then `BURST_DELAY_MS` 500 before the next; GoM's M4A1 has the same line; an earlier note here that Gunworks has no
  burst mode was wrong), 2.9 kg; GoM's "Mini14" profile (so the main mod's C-Mag and
  Post-93's ProMag 65, whose DoParam line now names it too), the Mini-14 bolt and `mini14_marz` reload (GoMReloads),
  750 rpm, top rail + optics, AR devices (MuzzleFamilies). Optional rails (user, 2026-12-02: "add optional rails if
  ours was a supposedly upgraded version"): GoM's own 125 mm Picatinny_Rail_Down / _Left / _Right models on the
  forend at points build_ac556.py finds by ray casts (`rail_points`: back from the wood's front, y 0.306, by 4 mm;
  the side rails at z 0.0145, under the op rod handle's slot, toed in 5.5 degrees with the wood, the bottom one
  tilted 2.7), `foregrip` / `light_left` / `laser_right` at GoM's XM177 offsets from its rails; GoM's XM177 part
  lines copied into the item by gen_scripts.py; XM177's `:PRD/PRL/PRR` spawn chances. fit_audit: foregrips and the
  AimRight stand 0.4-1.7 mm off the wood (the rail is between). Review renders `ac556_rails_*`, `ac556_bare_rails_*`. Loot: police rifle spawner only (sold to police and
  government).
- **Hot Brass sign** (found the same night): `sideOffset` positive = the gun's right in Hot Brass (GoM: M16A1 0.10,
  MINI_14 0.10, MP5 0.08). The AC-556 and Colt 635 entries were first written at -0.04 / -0.03 (left) and now copy
  GoM's Mini-14 and XM177 throws.
- **Icons** `make_2026_12_guns_art.py` (all six: the pistols on the Five-seveN's cameras, the long guns on the SCARs'
  rifle camera, the M3 magazine on the SCARs' magazine camera); review renders `render_2026_12_guns.py`.
- **Workshop pages**: preview55 (M3 over the Makarov, preview44's layout, now the shared `long_over_pistol`) and
  preview56 (Colt 635 and AC-556 through `gun_pair`, which takes a `header` now: the main mod's line); renders
  render_ad_guns.py `m3 makarov colt635 ac556`, then `make_workshop_art.py --renders <dir> preview55 preview56`. Loot
  pages preview33-36 and the suppressor page preview41 regenerated. Not yet on the Steam page.
- Not checked in game: everything (hold poses, reload props, the M3's stock states, the Makarov's slide, the
  Colt 635's Uzi magazines in its well, the AC-556 selector seen from the shooter).
- **Remodel, 2026-12-02** (user, after 3.28.0 was uploaded: "for the four new guns can we do more remodel passes
  there? The triggers and some stocks are terrible. Do it."; 3.28.1, changenotes.txt). What was wrong and why:
  - **M3**: the first model was an M3 (crank) under the name M3A1, read off a 1.66 px a mm museum crop: a wire
    outline for a trigger, a 10 mm stub for a butt, a boxy grip, the receiver 30 mm too long (scaled from the 579 mm
    folded length with the butt taken as flush). Rebuilt from Rock Island lot 89/1363 (a Guide Lamp M3A1, right side
    with the stock out, 4800 px: `references/m3/raw/ria_000.jpg`, its left ria_001): muzzle x 4799, bore y 295, 6.318
    px a mm from 757 mm overall, every profile read off `scripts/photo_grid.py` 1 mm grids (tmp/review/m3a1/g_*).
    Now: receiver cap at L 505, front ring, knurled nut, bushing, 19 mm barrel; the M3A1's long cover as a curved
    shell with hinge and safety lug, no crank; lower receiver with the trigger housing's proud panels and ribs; the
    stock's rear bracket, catch knobs and guide tubes; the leaning stamped grip with checkered panels (painted) and
    the oiler cap; the trigger a wide flat blade (L 420.5-441, 10 mm across), the guard a 1.6 mm spring strip
    (`band` + `Builder.strip`); the stock one rod through `tube()` along `stock_path()` (right rod, rear leg, loop
    bottom at H -23, front leg 14 mm ahead, left rod; Catmull-Rom `smooth`). Texture 512. `TRIGGER_L` 424, origin by
    the same rule (trigger + 57.5, bore - 16): the grip then sits on GoM's Thompson grip within 7 mm (overlay
    tmp/review/m3a1/cmp.png), so the hold is unchanged. Magazine 38.5 deep, its top at H 80 (173 mm shows under the
    housing, as the photo). The model sits on the photo part by part (`render_2026_12_guns.py m3` crops +
    `scripts/photo_overlay.py`, tmp/review/m3a1/ov_*).
  - **Makarov**: its first "overlay check" was laid 17 mm off: render_makarov.py wrote cameras.json with the TT's
    centre (98, 64) while rendering at (81, 60), so the guard looked right when it was not. Registered properly:
    the frame closed the guard's opening with a flat roof at H 81 and a square wall at L 89.5 across the frame's
    full width, the guard hung 3 mm low, the trigger was a thin crescent 4 mm back, the front strap too upright
    (0.073 against the photo's 0.136). Now the frame's own outline is the opening's roof (H 85-86) and curved rear
    wall, its underside slants to the muzzle, the guard is a 9 mm band (`GUARD_OUT` / `GUARD_IN` through
    `Builder.strip`, both ends in the frame, a fillet at its root, the pivot pin), the trigger the real blade with
    its tail (26 points), the magazine and its base follow the new strap (`RAKE`, `mag_front`), Bip01_Prop2 moved
    0.7 mm with it. Hammer, safety, sights and slide stop were re-checked on the right registration: on the photo.
    **Lesson: after copying a render script, check its cameras.json centre against the render call's.**
  - **Colt 635**: `scripts/photo_fit.py` (new: fits a GoM-mesh gun's side render on a studio photo by scale and
    offset, FFT correlation of render-on-gun minus render-on-ground) lays it on Rock Island lot 1041/6578 at
    0.9236: GoM's trigger is where Colt's is (within 3 mm), GoM's lower is about 8 mm shallower than a real AR's
    and its blade thinner and shorter (every GoM AR; left as GoM's, as on our HK416s). The photo shows **no
    forward assist** (the docs here said the 635 has a round one): GoM's plunger and housing are two loose shells
    on the upper's right, deleted by `drop_forward_assist` (`shells`: union-find over edges and shared positions,
    the box `FORWARD_ASSIST`; it asserts it found two).
  - **AC-556**: the same fit on Rock Island lot 4094/3430 (a fixed-stock AC-556, 1.2647 -365 -466) puts GoM's
    Mini-14 stock, guard and trigger on the real gun's: nothing to move (the guard is a thin strip on the real gun
    too). Added the safety blade ahead of the guard (`add_plate`, an 8-point paddle from the photo's x 1803-1885,
    y 462-548 through the fit). The first Rock Island lot fetched (4094/395, `ria_000`) is the folding-stock
    AC-556F: not ours.
  - Tools kept: `scripts/photo_grid.py` (gridded crops), `scripts/photo_overlay.py` (photo | render | outline for a
    builder's own frame), `scripts/photo_fit.py` (GoM-mesh guns). Icons, preview55 and preview56 regenerated;
    gen_scripts.py rerun (the M3's muzzle / canon / magazine points, the Makarov's Bip01_Prop2).

## Galil ARM and SAR, PKM, Kiparis (main mod, 2026-12-02; branch more-guns, 3.29.0 with main's 3.28.1 remodel merged in; played)

User: "Can we add Kiparis, PKM, Galil ARM and Galil SAR?" after the Steam "Gun Wishlist" thread was read (Galil asked
four times, PKM three, Kiparis with the Makarov / APS requests). All four in the main mod: the Kiparis was made and
issued to the MVD from 1991 (Wikipedia: designed 1972, "not introduced into service until 1991"), so before July 1993.
- **References** (references/<gun>/, SOURCES.tsv; Commons answered 429 on image downloads for a while, then worked):
  Galil: Rock Island lot 79/794 (an Action Arms Model 392 = ARM, left side, 4798 px; the measuring photo,
  `raw/ria_000.jpg`) and lots 4094/3614, 74/955, 73/1881; the Armemuseum's FFV 890 (the Swedish trial Galil SAR,
  `raw/s_019` right side, `s_021` left, studio white) and FFV 890 C; PKM: Rock Island lot 4098/1513 (a Wise Lite Arms
  PKM, right side, 4800 px, `raw/ria_000.jpg`) and lots 70/3390, 1041/2817; Kiparis: modernfirearms.net's three
  photos (`raw/mf_000` open with its suppressor and laser, right side; `mf_001` folded, left side, 650 px: the
  measuring photo; `mf_002` field-stripped) and Commons' Tula museum shots (angled, behind glass).
- **scripts/photo_grid.py** (new): 5 mm grid crops of any level photo, `X0 Y0 S L_FROM L_TO H_FROM H_TO ZOOM OUT
  [--flip]` in the M3's frame (L back from the muzzle, bore at --bore); every profile here was read off it.
- **Galil** (`build_galil.py`; L from the ARM's brake tip, bore H 100, 4.839 px/mm from 979 mm): one receiver for both
  guns; the SAR = the ARM's front 45 mm further back (`SAR_SHIFT`: sight block, gas block) with the FFV 890's flash
  hider from L 101 and its handguard's lower front rounded; the ARM keeps the import's ported brake. Nodes
  GALIL_ARM_BODY / GALIL_SAR_BODY / GALIL_BOLT (the charging handle's knurled knob above the receiver front, its
  stem down the right; `bolt_fired` 80 mm) / GALIL_STOCK (origin at its hinge pin on the right, x -22; `stock_folded`
  = rotate Z 180, it then lies forward along the right side) / GALIL_BIPOD_FOLDED / _DEPLOYED (in the gun's space,
  drawn at the origin, the RPK's way; its yoke and wire-cutter jaws in the ARM's body). Magazines: the 35 traced off
  the photo, the 50 = the 35's edges continued 52 mm along their curve from the slanted floor's corners; their
  Bip01_Prop2 = GoM's AK 30's moved onto them (`GOM_AK_MAG30_BOUNDS`). Items (`gen_scripts.py galil()`): GoM's FNC
  item copied (its canon / scope / rail_up lines kept, the rest replaced), ARM the FNC's stats at 4.4 kg, SAR a
  carbine (1.0-1.6, hit 42, aim 40, range 40, 3.8), sounds 180 / 52 and 199 / 57 (sound_model.py's formula), Auto /
  Single (the real S / A / R). Galil.lua: profile "5.56x45mm Galil", 650 rpm, GoM's "ak_rifle" reload, the FNC's
  stock parts (FoldingStock), Rails.Register Up with the FNC's optics (the FNC pattern: GoM's optional top rail, here
  on the dust cover L 497-622 between the charging knob and the rear sight), the RPK's bipod registration, joins
  RPK.lua's CLOSES_ON_EMPTY at OnGameBoot / OnInitGlobalModData (no hold-open; RPK.lua sorts after Galil.lua and a
  `require` of it could run it twice), FNC spawn chances. Loot: two kits in GoM's import rifle spawner as the AUG
  A1's (Action Arms' imports), the 50 loose in the high-cap AR magazine spawner. Hot Brass: GoM's FNC's numbers.
- **PKM** (`build_pkm.py`; L from the flash hider's tip, 3.98 px/mm from 1192 mm, `--flip` photo): PKM_BODY (barrel,
  collar, gas regulator and port lug, gas cylinder, bipod yoke, the carrying handle with its grip rising to the rear
  as on the photo, receiver, feed cover, rear sight, trigger group, the orange grip, the skeleton stock (its
  opening empty since 2026-12-15, user: "it has a bar on the middle which shouldn't be there": the tube through
  it on ria_000 is the US semi-automatic conversion's spring tube (MarColMar's manual: striker spring package in
  the buttstock), absent on the military PKMs c_000 / c_003 / c_017; icon and preview58 redone, 3.34.1), the box
  bracket), PKM_BIPOD_FOLDED / _DEPLOYED (legs level at H 33 from L 268 to spade feet at 568,
  hinge at L 290 / H 40), its 100-round box (`762x54Box100_PKM`, origin on the bracket's rail 6 mm right of centre,
  olive). The charging handle is in the body (it does not move with the bolt): no Bolt part, as the M3. Items
  (`pkm()`, the RPD's template): GoM's M60's numbers for 7.62x54R, Auto only, 650 rpm, the SVD's MSR700Shoot (the
  round's sound), 220 / 63; GoM's "m60_lmg" reload with the box at GoM's M60 box's hand point; no belt links (its
  belt is non-disintegrating). The visible belt (user, 2026-12-03: "Where is the belt of bullets in this PKM. The
  m60 from GoM had shows the belt"): nine 7.62x54R rounds with their link loops (`762x54_PKM_1..9` in the box's FBX,
  in the gun's space, point `belt` at the origin; case heads at L 660) from the feed tray (1, H 112) out of the
  receiver's right side, hanging straight down along it and sagging out into the chute on the box's lid over its
  right end (user: "curve the belt downwards rather than upward", and the box stays put). Then "The bullet is
  showing through the mag. That top is the cover ... below that is a hole where the belt goes out": the raised
  block on the lid is the hole's cover, hinged at its outer edge (box x -76) and propped open at 65 degrees; the
  hole (box x -76 .. -33) is painted dark on the one-piece can (a cut split the can and its bevels showed as
  seams); the last rounds sag down into it (9 at x -68 / H 12, inside). GoM's
  Bullet_1..9 parts shown by ammo count (`Animations.RegisterWeaponsWithCustomStates` in PKM.lua, as the M249's);
  BeltRoundRows.lua already keeps them out of tooltips. Loot beside the RPD in the Russian rifle spawner. Hot Brass: GoM's M60's mirrored
  (the PKM ejects to the left). No muzzle parts. Optics (user, 2026-12-03: "PKM should accept AK mount but it can
  be a different shape ... like the reality version"): the real gun's dovetail on the receiver's left (SIDE_RAIL,
  L 812-872, H 112-125, part of the body) and GoM's AK_Mount item drawn as our PKM_MOUNT (in the gun's space,
  point `rail_up` at the origin): its clamp on the rail with the lever swung back, an upright beside the receiver, a
  bridge across the cover's low tail (136.5) and a seat over the middle at H 152 (MOUNT_L 816-868). Placed as on
  the scoped PKPs `references/pkm/raw/n_000.jpg` / `n_007.jpg` (2026-12-04, user: long scopes "look awkward"; it was
  mid-receiver at H 168 before): at the receiver's rear, low, every optic's eyepiece over the stock's front, the
  10x / 12x scopes reaching forward over the cover. GoM's AK optics at `scope` on the seat; PKM.lua appends the
  mount and the 14 optics to their MountOn (RPK.lua's way) and gives a found gun the RPK's optics chances (":AM").
  Renders: pkm_<optic>_left / _q for PSO-1, Kobra, LR4X, TR06X, LR10X, LRX12X, pkm_mount_*;
  tmp/review/pkm/scopes_sheet.png (the two photos over the six).
- **Kiparis** (`build_kiparis.py`; 1.97 px/mm from 317 mm folded): the Skorpion's pattern throughout: built upright,
  turned half a turn about the bore at export, origin in the hollow under the grip's tang (L 309 / H 74), the
  magazine gets TURN. KIPARIS_STOCK_FOLDED is the photo's pose (wire arms along the top, the butt frame hanging in
  front with the barrel through it); _DEPLOYED = that turned 189.8 degrees about the pin at L 310 / H 105 (the open
  arm 16.6 degrees down, mf_000), 593 mm open against 590. Bolt part = the cocking knob on the top's front left
  (55 mm). Items: `kiparis()` is `skorpion()` with names and numbers swapped (0.55-0.9, hit 48, range 24, 1.2 kg,
  61 / 17, its 20 / 30 on one texture); muzzle_devices.py: in TURNED, the 918 family and mount, CANON_AT_MUZZLE.
  Kiparis.lua from Skorpion.lua; loot by the Skorpion's Extend Loot Areas rule (KIPARIS_KIT).
- Renders: render_2026_12_guns.py `galil` / `pkm` / `kiparis` (with `*_photo_*` views framed as the measuring photos;
  overlays checked: they sit on the photos); icons in make_2026_12_guns_art.py (the PKM on the M249's cameras, the
  Kiparis on the Skorpion's MP7 ones); Workshop pages preview57 (Galils, gun_pair) and preview58 (PKM over the
  Kiparis, long_over_pistol); loot pages 33-36 and preview41 rebuilt (scripts/loot/build.py with lupa's site-packages
  as its lupa dir).
- **Remodel passes, 2026-12-03** (user: "Let's do remodel passes here too"; the first builds had been shown with
  overlays only, against the six-pass rule). Each gun rendered in crop windows of its measuring photo's frame
  (render_2026_12_guns.py `crops()`, GALIL_CROPS / PKM_CROPS / KIPARIS_CROPS) and laid over the photo
  (scripts/photo_overlay.py; the Galil's left photo and the Kiparis's left need `--mirror`, the PKM's right photo
  `--flip --mirror`), trigger and guard first, then the other parts and the 3/4 photos; every pass ends with
  **scripts/openings.py** (new: make_a91m_art.openings for any gun, a photo-framed render's enclosed see-through
  regions against the photo's brightness). Sheets: tmp/review/<gun>/remodel_sheet.png (photo | model | outline per
  part) and remodel_views.png (3/4 views).
  - **Galil** (5 passes + check): 1 the trigger's tip curls forward (it curled back); the guard is an open flat bar
    from the magazine catch to the grip's front (`GUARD_LINE` through `band` + `Builder.strip`; it had a front
    upright to the receiver); the catch a plate with a thin front prong and the slanted paddle; the grip rounded
    (bevel 9) with the photo's front and heel; the left thumb selector an arm to a knurled paddle; the carrying
    handle a finger-grooved black grip on its block (it was a wooden rod); the gas block a round collar with a web
    to the sight block; receiver and handguard bevels up. 2 the handle's wire bail on the right (ria_003, Rock
    Island's 4800 px right side: hinge at the receiver's front, forward outside the handguard, down to the grip);
    the handguard's grooves (round-ended, L 289-388, H 115 / 104.5 / 94.5 / 83.5) and screws where the photo has
    them. 3 the rear sight's two ears (a low front one, the tall round rear one with its screw); the bipod's yoke
    and jawed head off a 12.6 px a mm crop; four pressed ribs along the magazines' curve (`MAG_EDGES`); the butt
    rounded. 4 the yoke meets the head (a 2 mm slit); the SAR's flash hider 45 mm long from L 94 (it was 38 from
    101; the FFV 890, s_021) and its handguard's three grooves; the muzzle point moved with it (gen_scripts.py
    rerun). 5 the grip's heel a rounded lip (it ended in a spike). The folded stock stands 6 mm off the receiver,
    as the butt (42 wide) does on the real gun; moving the pin in would put the butt into the charging handle.
    6 (user: "Trigger looks bad") the trigger traced off ria_000's pixels (**scripts/trace_part.py**: a dark
    part's outline inside a photo frame's (L, H) box, 8x upsampled) and the grey trigger plate added under the
    receiver (H 65 from the catch to the trigger, 61.5 behind it): the receiver alone stopped at H 71, so the blade
    hung 6 mm long below an empty slot, leaning forward.
    7 (user: "The galil grip is bad") the grip's outline read off a 5 mm grid crop of ria_000 (the sling crosses
    its middle, so no pixel trace): its back edge had been 4-8 mm too far forward the whole way down (the grip read
    thin) and its base flat where the photo's rises ~15 mm to the rear; bevel 9 -> 6 (flatter sides).
  - **PKM** (5 passes + check): 1 off a 9.15 px a mm crop: the trigger bows back with its tip forward; the guard a
    wire strip from the housing's rear round to its front, with the front spur; the housing's real outline; the grip
    with its finger notch under the housing and its round heel (bevel 8); the charging handle 8 mm lower, in its slot
    (H 66-80); the gap between the trunnion and the feed cover closed; the ribbed cartridge guide under the cover
    (L 605-636); the rear sight's long leaf; the front sight's tall window. 2 the guide on the right only; the left
    side's ejection port cover on its hinge rod and the safety disc and lever (ria_002, the left close-up, 8.3 px a
    mm). 3 the leaf's base 12 mm shorter. 4 (openings) the handle's arm a wide plate from the barrel's collar up to
    the grip (a thin bar left a hole the photo has dark); the box mount a solid web tapering to its rail with a
    spring wire at each end (it was an open frame). 5 the handle grip's underside level to the cover.
    Then the user, on the sheets: "The pkm mag looks like it's floating". The 100-round box had been guessed (145
    long, 120 tall, its rear half 18 mm under the receiver with nothing between); Commons' PKMs with the box on
    (references/pkm/raw/c_003 right 3/4, c_017 right side; `ref_hunt.py search pkm c "PKM machine gun"`) show it
    84 mm along the gun and about 145 tall, centred under the ribbed feed guide, its top up on the bracket's rail.
    Now L 578-662, H 37 to -108, 54 wide; the lid's rim, its hinged seam at H -36, three pressed panels, the latch
    plate and knob on the right face. BOX_TOP (620, 37): the `magazine` point moved and the box's Bip01_Prop2
    follows its bounds (gen_scripts.py rerun).
    Then "PKM mag looks bad" with a front-left photo of a PKM and its box. I turned the box along the gun (207
    long), reading c_020 over the user's photo; the user: "that's not how the orientation of the box is". The box
    is 84 along the gun (c_003's end face, seen from the gun's left), 145 tall and 207 ACROSS it, sticking out on
    both sides: L 578-662, H 37 to -108, x +-110 (BOX_X -6), olive (84, 92, 46), the lid's rim and seam; box
    texture 256. The user then sent a render of a PKM from the front right (cartridges in view, so the gun's right
    side): the ribbed face is the box's FRONT, the strap face beside it its RIGHT end. So, on the faces toward the
    muzzle and the stock, a raised frame over the upper third and two long ribs below it (from x -37 to the left
    end); the lid's latch at its front; the belt's chute on the lid over the right end; the strap hanging in a
    loop between two plates on the right end; the latch plate and knob on the left end (c_003).
    render_2026_12_guns.py writes `pkm_box_front.png` from that angle (mirror it to compare).
  - **Kiparis** (5 passes + check; mf_001 is 650 px, so small parts were read at 7.9-11.8 px a mm and checked on
    Tula's museum shots): 1 the guard a round loop from the receiver's bottom (now down to H 68 between the
    housing and the grip: it stopped at 77 and left a slot) into the grip, with its spur forward-down; the trigger
    a slender concave blade; the selector the long crescent from its knob at L 244; the take-down button; the grip
    rounded. 2 the receiver's narrower upper section on a ledge at H 120 (commons_000 / 001; it was one box), the
    bolt's slot along the top with the bolt showing. 3-5 the folded butt is stamped, not open wire: solid where its
    legs meet (below H 94), a gusset plate in each top corner down to H 122, a bar between the legs at H 107.5
    (g_butt.png at 11.8 px a mm).
    6 (user: "Trigger looks bad") the trigger a forward hook (wide at the receiver, rear convex, front concave,
    tip forward just over the guard; mf_001 traced, the shape off commons_001): it was a straight taper.
    7 (user: "Kiparis also looks terrible"): the grip traced off mf_001's orange pixels (`trace_part.py --warm 60`):
    the finger shelf over the guard, the front slanting back to the little-finger hook, the heel, and the deep web
    under the beavertail (it had been a brick 17 mm too fat there), its eight grooves painted where the photo has
    them; the butt rebuilt off the photo's brightness on a 3 mm grid: each side a stamped plate (front strut, foot,
    brace up to the arm) open only in the window above the barrel (L 37-57, H 109-121), the butt plate across the
    front split for the barrel, the foot bar, open between the sides (pass 3's pad, gussets and middle bar went;
    the deployed butt read as a block); the receiver's rear off the photo (round top corner from L 298, the hinge
    lug to L 318, in to L 304 over the beavertail); the raised marking plate (L 151-229, H 92-108) with its
    stamping, three trigger-group pins, the bent latch lever on the front left; the texture 512 (256 drew the
    grooves as a checker), the grip a brighter amber.
    8 (user: "Kiparis trigger is still bad. Trigger guard is good"): the blade read off a 31.5 px a mm grid of
    mf_001 (`photo_grid`-style crop, scratch): 12 mm wide where it leaves the receiver (L 229-241), the front concave
    (back to L 235.3 at H 50), the rear straight then convex, the tip curled forward to L 230.6; below H 50 lifted
    1.5 mm to clear the guard's bar. The curved lever above it on the receiver is the selector, not the trigger.
  Icons, preview57 and preview58 regenerated.
- Not done / for the user: playing all of it; the Galil's right-side AK lever and the SAR's polymer FFV 890 C
  handguard are simplified; the PKM's feed and the Kiparis's ejection port are painted, not modelled; no 200 / 250
  PKM boxes, no Kiparis 10-round magazine, suppressor or laser.

## AN-94 (Post-93, 2026-12-04; twelve remodel passes, wired the same day for 3.29.0; played)

User, 2026-12-04: "Can we do 1 gun an-94 only? For this, let's iterate how you model. Do 10 passes for this so i can
see if you're doing it correctly. Be sure to collect a lot of angles for accuracy! Assume only as last resort." Post-93
(adopted 1997). Branch `an94`. Files: `scripts/post93/build_an94.py` (AN94_BODY / AN94_BOLT = the charging handle /
AN94_STOCK, `AN94.png` 512, `an94_points.json`), `render_an94.py -- DIR`, `an94_sheets.py DIR` (crop overlays on
c_002, views, openings), `make_an94_art.py PASSES_DIR` (docs/post93_an94_passes.png, docs/post93_an94_preview.png).
- **References** (references/an94/, 44 photos, SOURCES.tsv): Commons' category AN-94 (exhibition and museum shots, the
  2014 Tank Biathlon close-ups c_010-c_021 of a TEST gun: another stock, scope bracket, smooth left lower handguard, so
  only its receiver, front end and controls were used), Modern Firearms (mf_000-003: both sides, the left controls
  close-up, field strip), GunRF (side, field strip). Commons full-text searches return junk for this gun (deleted).
  **Measuring photo** c_002 ("AN-94 Abakan (3)", production gun, RIGHT side, muzzle right, 1920 px): 2.012 px a mm
  from 943 mm, muzzle x 1911, bore row 557 (`photo_grid.py ... --flip`). Its brake chambers and sight ring are round
  in it (no squash). **mf_001 does not agree** (rear-sight drum ~40 mm further back, everything ~13% taller against
  its length, round chambers too): an earlier or different gun, not used for proportions; c_003 (left side) sides
  with c_002 (drum at L 619 against 612). Izhmash-style drawing c_006 follows mf_001.
- **Magazine**: GoM's 545x39Magazine30 family at 0.603 / 0.6457 (the RPK-74's `_GoT` way), lips at (546, 103),
  pitched 2 degrees: fitted by rendering it over c_002's dark pixels below the well (IoU 0.81). **No cant (0 degrees),
  the user's pick** (2026-12-04, from front views at 0 / 3 / 5 / 7 / 10, after "the mag looks ridiculous. Even if
  you have references, you can't really identify the correct angles"). The real gun's cant has no figure anywhere
  (Wikipedia "several degrees", Guns & Ammo "slight, but noticeable"); pass 12 measured 18 on
  search/an_94_airsoft/10 and 12 on airsoft/04 with `an94_camfit.py` (rms 31 and 14 px) and built 15, then 10:
  both rejected. Don't re-propose a cant from photos; a part's angle the eye judges is the user's call.
- **Passes** (each: build, photo-framed crops laid over c_002 with photo_overlay.py, 3/4 views, openings.py):
  0 first build off 5 mm grid crops; 1 magazine fit, sight ring and drum, handguard cap, lower-handguard ribs, rear
  sight guards, curved stock bottom; 2 front sight off a 14 px/mm crop (ring centre L 120.5 / H 134, drum L 111.6 /
  118.5, D boss, base L 114-134), trigger traced (`trace_part.py`, tip L 619 / H 43, leaning forward), guard measured
  column by column (bar H 33.5-38.5, window top H 57.5); 3 the left side off c_003 (selector bar L 592-663 with cam
  disc and knurled tab, "ОД 2 АВ", button L 667, hinge stud L 686, optics rail in a recess L 516-643), rounder
  sections; 4 the brake one figure-8 body (c_021, c_001: keyhole ports on the left faces, recessed discs with a centre
  hole on the right) on a round neck; 5 the receiver's lower front to H 60, the handguard's rear foot (to H 46) and its
  cut-back top corner (12 px/mm crop); 6 stock latch knob, sling loop, the slot along the stock's lower edge; 7 bright
  lower tube (production guns: c_002, mf_001), chequered grip panel, rounded handguard ends, the mag catch with its
  toe; 8 bayonet bracket a plate as wide as the tube (c_021), sight base step and barrel sleeve, drum knurling; 9
  left-side overlay on c_003, the stock's release lever on its left; 10 tones a step lighter (steel 67, polymer 60),
  the brake outline unfolded; 11 the user's review ("The charging handle looks bad. The stock looks bad."): the
  handle is a flat arm out of the slot with a round knob on top pointing straight out (c_002 shows the knob end on,
  the dark oval at L 432-439 / H 131-138; c_001 / c_004 from the front right show it running down-left, which from
  there is outward), the old thin hook was a misreading; the stock re-traced column by column (pass 1's bottom hung
  up to 7 mm low at the wrist, the toe drops to H -5.5 and reaches L 942), a separate 5 mm rubber butt pad, the sling
  slot, a taper from half width 20 at the butt to 16.5 at the hinge (**an estimate**: no top or rear view of the
  production stock was found; c_010-c_021's stock is the test gun's), and area-weighted normals on every part (the
  Kedr's fix: the stock's flat sides shaded as wedges). Review sheet docs/post93_an94_pass11.png. 12 the photo sweep
  (`scripts/image_search.py`, references/an94/search/KEEP.txt): a measured cant of 15 tried and reverted (above); the studio
  photos airsoft/10, 12, 14 are a dummy marked "ММГ АН-94" with ANOTHER stock (open: a thin beam and a tall butt with
  nothing under the beam), a smooth handguard with a cut-out upper and a brown grip, so only parts shared with c_002's
  gun are read off them; the solid stock of c_002 stays (stock_folded/09, 10 and airsoft/04 show it too).
- **Camera fits** (pass 12): `py -I scripts/post93/an94_camfit.py KEY OUT.npy` recovers a photo's camera from
  landmark pairs (pixel <-> lat, L, H mm; PHOTOS in the file) and prints the magazine's well -> floorplate direction
  per cant; `blender -b --factory-startup -P scripts/post93/an94_camrender.py -- OUT.npy PHOTO DIR CANT ...` renders
  the model through it and lays it over the photo, so any part can be checked from that photo's angle. Traps: the
  fit's frame must be right-handed (x right, y forward, z up; a left-handed one fits the mirror camera); landmarks
  all on the centre plane cannot tell the camera's side, so add side-face points and check the printed camera
  centre; the Blender review scene is the mirror of the real gun (+X its left), so renders of it read mirrored
  (render_an94's "right" shows the muzzle on the left).
- **Traps found**: an outline that folds back on itself (the brake's arcs ran to L 70.8, its end points then
  stepped back to L 70) makes `kit.slab` grow the silhouette by the bevel, leave spikes and turn the shell inside out
  (its left paint showed on the right: `n.x` follows the shell). Check a part's size on the photo-framed render, not
  only by eye. Review renders now cull back faces (as the game does), so an inside-out shell shows as a hole.
  Third (pass 11): the stock's mesh has its origin at the hinge pin, so its baked positions in `paint` are relative to
  that pin; every stock mark up to pass 10 sat 20 mm forward and 16 mm low (`paint` now shifts them back).
- **Optic mount** (2026-12-04, after the user asked "What about the dovetail + scopes then"): GoM's AK_Mount item is to be
  drawn as our `AN94_MOUNT` (in the gun's FBX, the gun's space, point `rail_up` at the origin), the PKM's way: clamp
  along the whole left rail (MOUNT_L 552-636, as the real mount on references/an94/search/an_94_stock_folded/10.jpg,
  L 551-645), its lever swung back, an upright, a bridge across the cover clearing the rear sight drum (top H 138),
  the seat on the bore's line at SCOPE_H 152 (`scope`). Every optic's eyepiece then sits over the hinge, as the
  photo's 1P29-type sight. Renders: render_an94.py `an94_mount_*`, `an94_<optic>_left / _q` (PSO-1, Kobra, LR4X,
  TR06X, LR10X, LRX12X).
- **Trigger from the user's photo** (2026-12-04: first "Make it more vertical", an 18 degree tilt; then a crop of
  an_94_stock_folded/10.jpg, "Look at this trigger. Make it like this", kept as references/an94/user_trigger_2026-12-04.jpg):
  `TRIGGER_PHOTO` traced on that crop, front edge straight down for the upper half then sweeping forward, tip at
  L 624 / H 40. One scale both ways off the window's depth: that photo is shot from the front left and shortens
  lengths (window 1.3:1 there, 2.1:1 on c_002), so fitting the trace to our window's length squashed it back into
  the old slant. The trigger's look is the user's call over c_002's trace.
- **Wired** (2026-12-04, user: "script it then. the charging handle, bolts, etc. make it working"):
  `gen_post93_guns.py an94()` (models_an94.txt, items_an94.txt, fixing_an94.txt, names; `SIGHT` from GoM's AK74),
  `shared/GunsOfTienPost93/AN94.lua`, lines in Post-93's Loot.lua (Russian and mercenary rifles; criminals with Extend
  Loot Areas), HotBrass.lua (the 9A-91's port values), Tooltips.lua; icon `scripts/post93/make_an94_icon.py`; Workshop
  page preview59 (`render_ad_guns.py an94`, `make_workshop_art.py preview59`). Stats: GoM's AK-74's (same round,
  405 mm barrel against 415), 3.85 kg, sound_model.py 167 / 48 (5.45 from 15.9"), JS14Shoot. GoM's AK-74 magazines
  (`GROZA_MAGS['GROZA2']`, drawn at our size), GoM's "ak_rifle" reload with the magazines in the off hand
  (HandMagazines), GoM's AK bolt swap with AN94_BOLT = the charging handle at `bolt_fired` (the handle rides on an
  AK-type long-stroke carrier: Wikipedia "gas-operated ... long-stroke piston"), closing on the empty chamber
  (RPK.lua's CLOSES_ON_EMPTY). Stock: one mesh, `stock` / `stock_folded` points, Gunworks' FoldingStock; found guns
  deployed; since the numbers are the fixed-stock AK-74's, the folded state costs GoM's AKS-74U stock stats (Hit -8,
  Aiming +4, spread / 0.75 and / 0.85). GoM's AK_Mount drawn as AN94_MOUNT on `rail_up`, every GoM optic on `scope`,
  all appended to their MountOn at boot. No muzzle parts (the brake is fixed; suppressor page: 116 of 136).
- **Two-round burst at 1800 rpm** (Wikipedia: the first two rounds at 1800, the rest at 600; the selector "ОД 2 АВ"
  = Single / Burst / Auto): Gunworks has one rpm a gun, so AN94.lua wraps `RateOfFire.canFire` (Gunworks' RAF attack
  hook looks it up on the module at each call): the interval returned after the first round of an automatic pull,
  or for a burst's first round, is 60000 / 1800; a pull is new after 300 ms without a round. A burst calls canFire
  only for its first round (the burst tick spaces the second by that interval), but the hook also calls it while a
  burst runs or cools down, so Burst decides by `burstState == nil and canStartBurst`, not by a count. And
  `RateOfFire.applySpreadOnShot` adds nothing for the pair's second round (automatic: flagged by canFire; burst: the
  burst state exists only after the first round). `tests/an94_burst_test.py` runs it on Gunworks' real RateOfFire.lua
  with the hook and burst tick copied in (`nowrap` breaks it). Client side only, where the attack hook runs.
- **Not done**: no bayonet, scope bracket or GP-30.
- **Optics moved forward** (user, 2026-12-10, see the working rule): `MOUNT_SHIFT = 28.0` in build_an94.py. The
  mount's mesh stays where it was built; `rail_up` is (0, 0.0169, 0) and `scope` (0, 0.076, 0.0543), so the clamp
  sits at the front end of its rail (L 524-608, clear of the rear sight drum behind it) and every optic 28 mm
  further forward. an94_points.json was patched with the two values the builder now writes (no rebuild).

## 12.7x55mm for the ASh-12.7 (Post-93, 2026-12-05; built, played; the gun is next)

- **What** (user, 2026-12-05: "why not ash 12? Let's build the round as well and the special ammunition and then
  ash 12 itself"; on the loads: "Let's only do ash 12 for now"): the ASh-12.7 / ShAK-12 (TsKIB SOO of KBP Tula,
  FSB from 2011) fires KBP's **short** 12.7x55mm (PS-12 family, 73 mm long), not the VKS / Vykhlop's 97.3 mm
  STs-130 (STs-130PT / PT2 / VPS / PU, 59-76 g bullets), which no source puts in the ASh; those wait for a VKS.
  Sources: Wikipedia "12.7x55mm STs-130" (its PS-12 table; cites vpk.name's photo of PD-12 / PS-12B rounds) and
  "ShAK-12"; Modern Firearms' ASh-12.7 page (the same four loads without designations). The PS-12 / PS-12A names
  rest on Wikipedia alone (Tarkov uses the same).
- **Loads** (gen_post93_ammo.py `127x55`; family "12.7x55mm" in Post-93's Ammunition.lua): PS-12 heavy subsonic
  33 g = the plain round (`GunsOfTienPost93.127x55_Bullet`, its profile `standard()`, 2 targets; the gun's script
  carries its numbers: user, "Hits like 7.62x51, short range"); PS-12A light supersonic 7 g aluminium core (x0.7,
  range x1.4, sound x1.5, 1 target); PS-12B AP 18 g (the AP numbers: x0.85, 5 targets); PD-12 duplex 2 x 17 g
  (`ProjectileCount` 2, x0.6 each, spread at least 0.15, 1 target; ProjectileSpread is in the main mod's restore
  set). Every load is Post-93 (2011), none loot except with the gun (decided with the gun).
- **Real rounds and boxes** (found after the build, 2026-12-05): a photo of the four rounds beside engraved labels
  (`references/ash12/search/аш_12_магазин_10_патронов/09.jpg`: "с лёгкой пулей", "двухпульный", "с тяжёлой пулей",
  "с бронебойной пулей") settles the paint: heavy plain copper round nose, light a grey steel point over copper,
  AP a small black tip, duplex the whole bullet grey (make_127x55_art.py follows it). The KBP placard beside the
  museum АШ-12 (`аш_12_автомат_выставка/03.jpg`) lists PD-12, PS-12A, PS-12B; the ShAK-12's expo placard
  (`шак_12_армия_2018/19.jpg`) adds STs-177 and STs-178, which no source explains (not built). The real box
  (`аш_12_магазин_10_патронов/24.jpg`) is plain kraft card of 10, stamped "ПД-12 / АШ-12РШ" in blue; ours hold 10
  too (user, 2026-12-06), see "Boxes".
- **Guesses** (named to the user): the round weight 0.037 (about 53 g; no published cartridge weight).
- **Models**: GoM's `4570_Round` mesh at 0.0169 (73 / 64.8 of the .45-70; rimmed and shoulderless, a stand-in) with
  its Pistol_Standard texture, bullets in GoM's copper; Hot Brass `GunsOfTienPost93.127x55_Casing` (its .45-70 mesh). Ammo Maker: the plain
  round is its own `127x55`; `127x55PS12A` (small rifle bullet), `127x55PS12B` (large AP), `127x55PD12` (two medium).
- **Boxes**: 10 rounds (user, 2026-12-06: "boxes only contain 10 rounds", as the real one; was 20), with their own
  `OpenBoxOf10Bullets` / `Place10BulletsInBox` recipes and `gunsoftienpost93:ammobox10` tag; the ASh-12 kits carry
  twice the boxes (12, merc 8-16) so the rounds stay the same. **Our own model** of the real box (user: "let's make
  our own model"; GoM's handgun box with its tray of many heads, and GoM's closed rifle carton (its 5.56 box), were
  the alternatives): `scripts/post93/build_127x55_box.py` (Blender), a kraft carton 36 x 87 x 80 mm opening at the
  top, four flaps standing open at uneven angles, a 2 x 5 card divider (17 mm slots), ten rounds bullet up, tips
  7 mm under the rim (sizes read off 24.jpg against the 73 mm round: guesses within a few mm; case 15.6 mm a guess),
  at Post-93's gun scale (no model scale), resting on the floor by its bounds (`attachment world`, as the main mod's
  link boxes). One FBX node, one 256 px texture per load (the printed outer faces get 3x the texel density). Print
  (`make_127x55_art.py`, canvases in box_art/, "make the boxes good looking though like what we have right now"):
  kraft card, "12.7x55" (until 2026-12-16 the maker's name ROSOMAKHA, Russian for wolverine: dropped by the
  no-animal-names rule) on a printed navy panel with `draw_wolverine`
  (original art; a first draft read as a bear: ears made small and low, the head flat, the pale side band wide;
  Brown Bear is a real brand), the load in a blue stamped frame with "x10", a broad stripe in the load's colour;
  the ends the calibre and load in blue. A single-ink stamped wolverine was tried and read as a blob. The print
  reads mirrored unless each face's u runs as in `paint` (checked on make_mp7_art.py's renderer). Icons: that
  renderer, the model turned upright ((y, z, x)), yaw 330 pitch 60 so the slots and tips show. Run order:
  make_127x55_art.py, the Blender script, make_127x55_art.py --icons. Sheet docs/post93_127x55_art_sheet.png.
- **Fixed on the way**: Post-93's `gunsoftienpost93:ammobox20` / `ammobox25` tags (its GoM-calibre 20 / 25 boxes
  since the special rounds audit) were never registered; registries.lua registers them now.
  `packed_weights` takes the box size (it assumed 50).
- **The gun, decided** (user, 2026-12-05): the **2011 ASh-12** ("ash-12 pls"), not the later ShAK-12 (muzzle brake,
  shorter rails): carrying handle with a top rail, quad-rail handguard, vertical grip, suppressors; magazines **10
  and 20** (the 10 goes with the short suppressor in Modern Firearms); **no** underbarrel grenade launcher for now.
- **Reference sweep** (2026-12-05, `references/ash12/search/`, 9 queries, English and Russian): many hits are game
  renders (Payday 2, Tarkov, CGI on blue / white) and are not references. Real photos so far: expo wall shots at 2048
  px, both sides (`шак_12_армия_2018` 18, 19, 27; `аш_12_автомат_выставка` 21, 22), 3/4 top-down on a table
  (`шак_12_армия_2018` 03, 06; `аш_12_автомат_выставка` 05, 06), KBP's 2011 side shot "Штурмовой автомат АШ-12 обр.
  2011 г." (`аш_12_автомат_выставка` 08 = `шак_12_армия_2018` 12), a parts layout with both suppressors, magazine
  and muzzle pieces (`shak_12_rifle_left_side` 03), Kalashnikov.ru's with both suppressors (`шак_12_армия_2018` 01).
  No straight top or front / rear view yet: the coverage table comes next, before pass 0.
- **Model, passes 0-2** (2026-12-05, user: "Model now. I'm busy"; `scripts/post93/build_ash12.py`, `render_ash12.py
  -- DIR [mag10|mag20] [can|long|brake|none]`, sheet docs/post93_ash12_pass2.png; coverage docs/ash12_coverage.md):
  measured on K1 at 2.305 px a mm (the body's 1556 px against Modern Firearms' 675 mm; the 10-round magazine's
  depth then reads 81 mm against 82 beside a 73 mm round), frame L back from the handguard's front face (x 1578), bore
  H 100 at row 325, origin the grip's rear-top (L 301, H 65). K1 carries the **10-round** magazine and the compact can.
  P1 (the parts layout) gives the long can 389 x 83, the compact 172 x 60, the brake 135 with a 44 x 36 slotted head.
  The user's two pictures (kept in references/ash12/): a real front view of a ShAK-12 at an expo settled the width
  (handguard about 56 mm, rails out to about 80, the underside narrowing, a recessed 35 mm muzzle opening); a CGI
  ShAK-12 render, used only for shared parts. Pass 1: Picatinny ends must be passed in rising game y (`sorted`),
  else the base is inside-out and no teeth are made. Pass 2: `openings.py` flagged the guard window; the grip's
  front edge is L 249 and the window top H 68.5. Outline on K1 fits throughout (`photo_overlay.py ... --flip
  --mirror`: the review scene is the gun's mirror). Open: the handguard front's oval shape and lugs, texture detail
  (the blued handguard panel), wiring.
- **Pass 3** (user: "These look terrible"): the body in layers (core 1.8 mm in; the top cover proud above the seam
  at H 119; the handguard's upper band, its sunk bluish panel H 84-108 and a lower band with seven slanted grooves
  cut to the core; the magazine housing and the butt as raised pieces), low rails on a riser, the handle's three
  windows, tones a step lighter; docs/post93_ash12_pass3.png beside the museum / felt photos (review renders flipped
  left-right: the scene is the gun's mirror). **Pass 4** (user: "What in the world is the fin between the supposed
  iron sight and carry handle?"): that fin is the **charging handle**, not a front sight: it stands at the front of
  the slot along the receiver's upper right (K1's bright strip L 164-342, H 117-122; the user's render), rising past
  the cover's edge, and runs back under the carry handle as a FAMAS's. Now `ASH12_BOLT`, on the right edge,
  `bolt_fired` 120 mm back (a guess). The iron sights are the diopter at the handle's rear and the block at the
  rail's front (the front sight, folded on K1, raised on the museum gun).
- **No foregrip of its own** (user, 2026-12-05: "the foregrip is not actually part of the gun"): the vertical grip on
  K1, G1 and T1 is a rail accessory; the model has none, and the bottom rail takes GoM's foregrips (and bipods) in game.
- **Suppressors are separate parts on a 12.7x55mm mount** (user, 2026-12-05: "the suppressor on Ash 12 should be
  separate ... ash 12 gets a muzzle mount as well (the 12xSomething mount family thing)"): no can is part of the gun
  model; wiring adds a `12.7x55mm Family Muzzle Mounting Device` to `scripts/muzzle_devices.py` `MOUNTS` (drawn as
  `Muzzle_Mount_Device_Short` at the gun's `canon`, the handguard's front face), required by both cans and the brake.
  **The suppressor is optional** (user, 2026-12-05): the gun spawns and is reviewed bare (the handguard's recessed
  muzzle), the cans and the brake are attachments found as parts.
- **Pass 9** (user: "q_left has nearly no details"): the +X side (no housing plate) detailed from the museum
  gun's same side (M1 / M3): the cover's lower edge steps down 9 mm from L 423 to the butt, two slotted pin heads
  at the step, the selector's short lever pointing up (K1's side keeps the long one), two pins over the magazine,
  the butt's big round latch button and a flat latch at its front seam, the serial on the cover, "П" and the
  selector plate's outline (paint); both sides: the handguard's three oblong slots (L 112-188). The real side is
  mostly flat (M3); these are all it shows.
- **Muzzle parts seated** (user, 2026-12-05: "They're not attached. Some of them have spaces in between the muzzle
  and the device"): pass 3 moved the handguard's face to L 3.6 but `canon` stayed at L 0, so every part floated
  3.6 mm ahead. `canon` and `muzzle` are now both at the face (`FACE`), and the brake and both cans carry a plug
  (r 17.5, 25 mm) into the 35 mm opening, as the real parts slide into the handguard onto the barrel (P1). Checked
  with the `mz_*` close-ups in render_ash12.py (both sides, three 3/4 views).
- **Real muzzle parts** (user, 2026-12-05: "Base the real parts on reality"): all three measured on the parts
  layout's large copy (P1L = аш_12_дульный_тормоз/20.jpg, 1097 px, 1.114 px a mm from the gun's 675 mm; a round
  reads 72.4 mm against 73), each with the neck that goes into the handguard over the barrel. Compact can 263 mm: a
  97 mm neck r 15 (inside when fitted: P1L's fitted can and K1 show only the body), the body 170 x 63 with a wider
  27 mm ring at each end; the old model's slimmer rear was a misreading. Long can 474: an 82 mm neck with a
  six-notch crowned collar, the body 392 x 88. Brake 135: collar, 56 mm neck (30 mm shows when fitted, G1), the
  head 49 x 34 a step wider, two see-through windows side to side (which way they face fitted: a guess, sideways).
  render_ash12.py's `part_alone` renders each at 2 px a mm for the side-by-side with the photo.
- **Magazine housing plate on both sides** (user, 2026-12-05, with a crop of it: "This detail should be on the other
  side as well"): pass 8 put it on -X only from M3; mirrored onto +X.
- **The magazines are curved** (user, 2026-12-05: "Is the mag of ash 12 straight?", then "we need our models to be as
  close to realistic.... where did you get the straight one? Did you invent this?"): yes, passes 0-9 drew a straight
  box and nobody checked it. Every real photo shows the ribs fanning down the magazine (P1L's loose 20: 21 to 27.5
  degrees top rib to bottom; M1: about 7 to 11) and P1L's rear edge bows about 4 mm over 147 mm: read as one even bend
  of about 7 degrees over the 20's 240 mm, foot curling forward (`MAG_BEND`, an estimate from photos). The front edge
  leaves the lips at MAG_TILT less half the 10's own turn, so the 10 keeps K1's outline (overlay checked); the ribs sit
  square to the bend. Lesson: check every part's shape on the photos, not only its sizes.
- **Trigger and guard front** (user, 2026-12-05: "Can i see the trigger comparison", "Straighten the curves", "Rework
  it. It's bad. The trigger guard also doesnt touch the gun on the front end", then of the first K1 trace "I like
  this, but make it shorter, and make it more look like a '('"): the blade keeps the first trace's taper (9.6 mm deep
  at the root to 1.6 at the tip) on an even circular arc (`_trigger`), both ends forward and the middle bowed 4 mm
  back, the tip at H 43 (K1: 36). Tried and dropped on the way: half the bow with that taper ("bad"), and an even
  3.5 mm blade on K1's centreline (all photos show an even-width C; the user preferred the taper). The guard's front
  post (L 196.5) used to stand in a gap where the underside sloped up from L 190 to 196.5, H 68.5: the body now comes
  back to L 198.5 at H 58-60 (K1 at 1 mm: the post rises into it), the guard's front corner rounded to the photo.
  Close-ups: render_ash12.py's `tg_*` views; overlay on K1 at the photo's own scale.
- **An optic takes the carry handle off** (user, 2026-12-05: "when you install a scope in Ash 12, the carry handle
  is removed and the iron sights undeployed"): two bodies in GunsOfTienPost93_ASH12.fbx, `ASH12_BODY` (handle, both
  sights up) and `ASH12_BODY_SC` (no handle, so no rear sight; the top rail bare end to end; the front sight folded
  back as K1's block; own texture `ASH12_SC.png`), switched as the HK416's sight states (Gunworks' ConditionalModel
  on the Scope slot, `IronSights.lua`), but one state for **every** optic, red dots included. Points: `ASH12_SC` in
  ash12_points.json = ASH12's with `scope` / `rail_up` on the receiver rail (L 265 / 270, H 141). Review:
  `render_ash12.py -- DIR mag20 none LR4X_Scope` (any GoM parts/scopes name). Wiring still has to run fit_audit for
  every optic against the charging handle (it rises to H 157.5 at L 140-163, ahead of the optics).
- **Pass 8** (user, 2026-12-05: "The carrying handle DOES NOT SIT on top of the rails. By default, iron sights are
  up"; "the mag should fit on the gun's mag hole thing"; every part re-checked on K1 overlays, M1-M3, T1 and the
  user's two pictures):
  - **Handle**: its feet stand on the receiver's top (H 132) and straddle the top rail, which runs on through the
    window (K1, M1, the user's render); 27 mm wide (a guess: half the handguard on the front photo), a screw low on
    each foot. Its own rail is only the bar's front part (L 185-298); behind it the elevation screw and the leaf.
  - **Sights up**: the rear leaf on the handle's rear end to H 199 (M1: about 22 mm over the handle) with a painted
    aperture; the front sight raised at the rail's front (M1: about 17 mm long, its top 48 mm over the rail): base
    with a knob, stem, two ears round the post (the front photo). K1 shows it folded back as the block L 8.6-61.6.
  - **Magazine**: a box **rotated** 11 degrees, foot forward, its floor square to its sides (K1's 10: the floor's
    front corner 19 mm above its rear; M1's 20 ribs slope the same), not the sheared box with a level floor of passes
    0-7. Lips at L 382.5 / H 88; 10 = 123 mm along the front edge (to H -33 on K1), 20 = 240 (P1's loose 239). The
    10 is plain (K1), the 20 has five ribs (M1).
  - **Magazine well**: the receiver's bottom runs straight from behind the grip (L 374, H 65) down to behind the
    magazine (L 468, H 41) and the magazine goes up into it (M3, the other side: no plate). Only K1's side (-X) has
    the cover plate (T1: a separate plate with screws), its front edge sweeping down and back to H 35, reaching in
    to the magazine's side; passes 0-7 had a full-width block on both sides with a thin magazine under it.
- **Wired** (user, 2026-12-05: "script it now"; for 3.29.0, which was not uploaded yet): gen_post93_guns.py `ash12()`
  (models_ash12.txt, items_ash12.txt, fixing_ash12.txt, names), `shared/GunsOfTienPost93/ASH12.lua`, icons
  `scripts/post93/make_ash12_art.py`. Stats "hits like 7.62x51, short range": our HK417's damage (1.3-1.8, crits 30 x5),
  range 40, GoM's AS VAL's sight window, RecoilDelay 18, Hit 48, 5.2 kg, 2 targets (the PS-12 profile's), 650 rpm
  with GoM's AKS-74U spread. Sound by sound_model.py with the PS-12 as 30 grains (a guess: twice the 9x39's energy)
  from its own barrel, no crack = 131 / 37; long can the AS VAL's 22 / 6, compact 30 / 8 (a guess), both x0.9
  damage, GoM's can shot, worn as the 9A-91's (CAN_DURABILITY); the brake the main mod's brake numbers (KINDS /
  BONUS). All three need `ASH12_Muzzle_Mount_Device` ("12.7x55mm Family Muzzle Mounting Device": a 31 mm collar in
  the opening, 0.8 mm proud; each part's neck covers it). Optics: every GoM optic, red dots too, swaps the body to
  ASH12_SC through ConditionalModel (ASH12.lua, IronSights.RED_DOTS + SCOPES), whose own `scope` point is on the
  receiver's rail; fit_audit.py on both bodies (the SC case by a copy with the sprite swapped): every optic within
  0-1.6 x 0.001 of the rail, none into the charging handle. GoM's foregrips at `foregrip` (L 70, 5 mm over the bottom
  rail's teeth). Reload GoM's FAMAS reload (bullpup, as the A-91M) with our magazines' own Bip01_Prop2 (GoM's FAMAS
  25's point moved by the meshes' centres, kit.bip01_prop2). Loot: RUSSIAN_RIFLE 6 / 6 and MERC_RIFLE with its 20 and
  the PS-12 box; cans and brake in GoM's suppressor / muzzle device spawners with the mount. GoM's SMG stance
  (GripStances.lua). Hot Brass: the Groza-4's place, force 1.0.
- **Side rails wired** (user, 2026-12-07: "our model looks like it has rails tho?"): the handguard's short side rails
  (`rail_side`, L 6.6-105.6, H 99.4-120.4, crossbar faces at W + 5.0, both sides since pass 3) had no parts.
  `ASH12_Integrated_Rail_Left / _Right` (hidden, as the HK417's), GoM's BrightPoint-5 / SR7 at `light_left` and
  AimRight / LRX-7 (+ our beams) at `laser_right`, mid-rail (L 56, H 109.9), the HK417's offsets from the crossbar
  face; same points on ASH12_SC. fit_audit: lights 0.1-0.4 in, lasers 0-0.5 gap (GoM's own 0.3-1.0 in), none
  flagged. Not played. Known: a laser beam starts 37 mm off the bore, inside the long can's 44 mm radius, so with
  the long can fitted the beam passes through it.
- **rail_audit.py** (2026-12-07, user: "can we audit each gun for the same error?"): `blender -b --factory-startup -P
  scripts/rail_audit.py -- out.txt` finds tooth rows (4+ equal loose blocks evenly spaced along Y) in every body of
  both mods and flags rows no part's point uses; checked rows sit in its `KNOWN` table. First run: only the ASh-12
  had the error. Bodies whose teeth are welded, or rails that are part models (main mod's build_rails.py, GoM's
  optional rails), show no rows; their wiring was checked by slot lists instead (all fine).
  Until 2026-12-24 any part's point near a row counted, so the P50's magazine point hid its unwired bottom rail; now
  only accessory points do (`RAIL_POINTS`), and side points not for a centre-line row. That also showed the AR-57's
  4-tooth front riser and the Vector CRB's receiver bottom rail (its one foregrip slot is on the handguard): `KNOWN`.

## 6.8x51mm for the M7 and M250 (Post-93, 2026-12-14; built, not played)

- **What** (TODO.md section 8; user, 2026-12-13: "M250 and M7 will be a good duo"; the four loads and a link of its
  own offered as defaults on 2026-12-14 and not objected to): the round of the M7, M8, M250 and M250A1, built before
  the guns. 6.8x51mm (.277 Fury): the 7.62x51's case length and diameter (case 51.2 mm, round 71.8 mm; Wikipedia
  ".277 Fury").
- **Loads** (gen_post93_ammo.py `68x51`; family "6.8x51mm" in Post-93's Ammunition.lua, the FMJ first = the reload
  default): **FMJ** = the plain round `GunsOfTienPost93.68x51_Bullet` (SIG's brass-cased 135 gr ball, 2,750 ft/s;
  profile `GunsOfTienPost93_68x51FMJ` = `standard()`, 2 targets, as the plain 7.62x51 under Realistic Piercing);
  **Hybrid** `_Hybrid` (steel-based case, 113 gr at 3,200 ft/s; `GunsOfTienPost93_68x51Hybrid`: the main mod's +P
  numbers x1.25 / crit x1.25 / x1.05 / wear x0.75, range x1.15 as the FTX, sound x1.15, 2 targets); **AP** `_AP`
  (the main mod's `GunsOfTien_RifleAP`, the M61's x0.85 and 5 targets; names no designation: no reliable source
  calls the Army's Special Purpose XM1184 armour piercing); **Hunting** `_Hunting` (SIG's 150 gr bonded load; the
  main mod's `GunsOfTien_RifleSoftPoint`, x1.2 and no piercing). AmmoTypes `gunsoftienpost93:bullet_68x51`,
  `_hybrid`, `_ap`, `_hunting` (enums `T.BULLET_68x51`, `_Hybrid`, `_AP`, `_Hunting`).
- **The guns must carry** (the plain round gets no Gunworks profile on its own gun): `AmmoType =
  gunsoftienpost93:bullet_68x51`, `AmmoBox = GunsOfTienPost93.68x51_Box`, `PiercingBullets = true`, `MaxHitcount = 2`
  (the ASh-12's way), and their magazines / belt pouches in the "6.8x51mm" family (`RegisterMultipleItemsWithFamilies`
  where the guns are defined). Loot only with the guns: `kit({ gun }, { magazines }, { M .. "68x51_Box" })`; a
  `GunsOfTienPost93.LinkBox_68x51` group in the M250 kits while `GunsOfTien_BeltLinks.isEnabled()` (the main mod's
  `m249Alternative`).
- **Boxes**: 20 (`gunsoftienpost93:ammobox20`, the shared `GunsOfTienPost93_OpenBoxOf20Bullets` /
  `Place20BulletsInBox` recipes), cartons of 12 and crates of 4 on GoM's parcel and crate art, weights by
  `packed_weights`. **Sized between the small rifle rounds and the 7.62x51** (user, 2026-12-14: "for crafting and
  weight and other properties, make it smaller than 7.62 counterpart, but bigger/heavier than the smaller rounds";
  first built as a copy of the 7.62x51 everywhere): round weight 0.015 (7.62x51 0.0165, 7.62x39 0.012; no published
  cartridge weight found), Ammo Maker powder 76 grains (7.62x51 86, small rifle rounds 50-56), the hybrid 91 (the
  7.62x51 +P's 103), the link 0.0025 and 44 from a sheet (M13 0.003 / 40, M27 0.0014 / 50). Left at the 7.62x51's:
  bullet, casing and primer size (Ammo Maker has only small and medium rifle parts, and the case is the .308's),
  Hot Brass's casing, 2 targets. **Gun damage x 10/11** (asked; user: "Yes, by the same percentage you used on
  weight and stuff" = 0.015 / 0.0165): M7 1.18-1.64, M8 1.18-1.55, M250 1.36-1.73, M250A1 1.36-1.64 (the M250s then raised to 1.4-1.9 / 1.4-1.85, user, 2026-12-15: "make M250 stronger than m249", whose 1.0-1.8 topped the M250's) (the barrel
  reasoning's 1.3-1.8 / 1.3-1.7 / 1.5-1.9 / 1.5-1.8 scaled; 5.56mm for comparison: HK416 1.0-1.4, M249 1.0-1.8).
  Range, hit chance, crit and sound unchanged.
- **Art** (`scripts/post93/make_68x51_art.py`, on make_art.py's helpers but run alone: a full make_art.py run on
  Windows redraws every released label in another font; sheet docs/post93_68x51_art_sheet.png): GoM's `762x51_Round`
  mesh and `Nato_Round_Base` texture as a **stand-in** (the real bullet is narrower); Hybrid's case base in stainless
  steel (the rear 15 % of the round, read off SIG's photos), AP a black point (the M61's paint; **no real tip colour
  found**), Hunting a white polymer tip. Boxes: GoM's 7.62x51 rifle box with its prints blanked and redrawn as
  6.8x51mm, the FAL drawing replaced by **the M7** (`box_art/box_m7.png`: `render_m7.py ... m7 fd`, cropped, in
  the FAL drawing's greys) and "NATO" by "20 RDS". **The box's texels are not square** (traced 2026-12-14 after the
  user's "I want the gun to span its length by 3/4 at least", "why does it have two guns???", "it looks like it's
  squeezed"): RifleAmmoBox's top face is texture x 0.5-28.7 (calibre, rule, gun), its long side 29-47 (panel, red
  frame), its ends 48-63; the top is 7.88 x 3.83 on 126.8 x 28.2 texels, so a texel is 2.19 times as wide as long
  and a gun drawn in square texels (GoM's FAL, our first M7) comes out that much too deep on the box and the icon.
  The M7 and the calibre are drawn 1 / 2.19 as deep (`TOP_STRETCH`): 100 texels long (GoM's FAL: 99 of 128), 13
  deep, true on the box, stretched only in the flat sheet. Rule: a box's gun spans 3/4 of the box at least, in true
  proportion on the model. Wrong turns: the gun at 28 square texels (filled the top, a blob in the icon), with the
  calibre moved to the red frame.
  **Icons**: `transfer_icon` only adds the texture's change to GoM's icon, and GoM's icon draws its FAL darker than
  its texture does, so another gun over the FAL's place leaves the FAL in the icon. `top_face()` draws the icon's
  top face straight from the new texture, shaded per pixel as GoM's icon is over its own texture (taken from the
  clean pixels around where GoM's icon shows print), the print darkened; the other faces still go through
  `transfer_icon`. Any box whose gun differs from GoM's needs the same. Two wrong turns first: the 5.7x28's IRON WASP maker (user: "why
  are we reusing the wasp logo too?"), then a maker of its own, BLACK RAM with a ram's head (user: "I don't like
  the box art. can we just remove the animal text and use the GUN like the other rifle boxes?"). Rule: a rifle
  calibre's box shows its rifle, as GoM's; makers with mascots are for the handgun-style boxes, one per calibre,
  never reused. Then then GoM's variant treatment (band and label: FMJ olive, Hybrid
  steel, AP GoM's red, Hunting amber). Cartons and crates keep GoM's art.
- **Ammo Maker** has no 6.8x51mm (checked again in 42.20's ammoData): `68x51`, `68x51Hybrid` (91 grains, x1.2 as
  the +P loads), `68x51AP` (its medium AP bullet), `68x51Hunting` (the main mod's filed soft point
  `GunsOfTien.BulletRifleMSP`), each a copy of its `762x51NATO` with 76 grains for its 86 (medium rifle bullet, medium bottleneck
  casing; the generic casing is shared with 7.62x51mm), with Make / Produce placeholders.
- **Hot Brass**: `GunsOfTienPost93.68x51_Casing` (its 7.62x51 mesh) for all four; pressure 1.3 for the Hybrid profile (the main mod's +P value).
- **Belt link** (`gen_post93_ammo.py belt_link()`, `shared/GunsOfTienPost93/BeltLinks.lua`):
  `GunsOfTienPost93.68x51_Link` "6.8mm Belt Link" and `LinkBox_68x51` (100, one M250 belt), recipes
  `GunsOfTienPost93_OpenLinkBox_68x51` / `_PackLinkBox_68x51` / `_Make68x51_Links` (44 from a small sheet, weight
  0.0025: between the M27 and the M13). The main mod's BeltLinks keeps plain global tables, so the Post-93 file only adds to
  them: `BOXES` (`GunsOfTienPost93.68x51Box100_M250` and `68x51Box50_M250`, items the guns' wiring writes),
  `RECIPES` (hidden with the sandbox option), `EJECT` (the M13 link's launch values), Hot Brass's "Link" sound
  family; the belt pouches' tooltip line is set in Post-93's Tooltips.lua at OnGameStart; without Ammo Maker
  Post-93's AmmoMaker.lua moves the Make recipe to Welding as the main mod's. Model: the main mod's `M13_Link` /
  `LinkBox_M13` mesh nodes (the same case, so the same size of link) with tan textures and icons of its own, the
  box's "LINK M13" stencil taken off. **The real link's designation was not found** (two searches, 2026-12-14), so
  it carries none; nor was the Army card GTA 09-15-002 (tip colours, the Special Purpose round).
- **Checked**: check_refs.py (10836 references), the tests (duplicate keys 0; one_gun_pool_test fails here on
  scripts/loot/audit.lua's fixed path of another PC, unrelated), the six edited Lua files parse, BeltLinks.lua and
  AmmoMaker.lua run against mocks (lupa). **Not done**: a start in game; the guns, their magazines and pouches;
  loot; README / forum / changenotes.

## Desert Eagle Auto Prototype (Post-93, 2026-12-13; built and wired, not played)

User: "is there an automatic desert eagle weapon in reality?" (no: only ever semi-automatic), "Let's add an extra then.
Dessert Eagle Auto Prototype", then a photo of a black and gold Mark XIX ("is it possible that this version already has a
top and bottom rails?") and "should be coated in copper". Post-93 as the other invented gun (A-91M 54 Prototype), named
as the "UCP Prototype Pistol". `GunsOfTienPost93.DEAGLEAUTO`.
- **Model**: `scripts/post93/build_deagle_auto.py` (4 s): GoM's DEAGLE body and slide, with the photo's parts measured off it
  (3.845 px a mm; `Y` / `Z` turn its pixels into game units): 8 slots cut in the barrel's top, a Picatinny rail with
  10 slots (15 with the longer barrel) under the frame, the Mark XIX's 4 brake ports a side (real, on its integral-brake barrels), the L6's finger
  swells. The barrel is 2 in longer, the same shape (user: "increase the barrel by 2 inches only longer"; the real
  10 in gun's thin tube was refused: "I don't want that"), both rails with it, the foregrip near the front end. Invented: the selector. References: `references/deagle/` (the user's photo, `search/` sheets).
- **Texture** (`make_deagle_auto_art.py`, also the icon): GoM's 256 layout twice side by side, copper left, dark right;
  the builder moves the small controls' faces (`DARK_PIECES`, GoM's loose pieces by their lowest corner; the assert
  names one that a GoM update moved) to the dark half.
- **Wiring**: `gen_post93_guns.py` `deagle_auto()` copies GoM's item at every run; `DeagleAuto.lua`. The rails are hidden
  parts; pistol sights stay at `scope`, red dots hang at `scope_rail` (turned), pistol lights / lasers and foregrips
  share the bottom rail (UpgradeExclusives, only this gun takes both). .50 AE muzzle parts through `muzzle_devices.py`.
- **Drum** (user: "let's add a drum mag... should only be available in post93 tho"): `50Magazine30_DEAGLE` ".50 AE 30Rds
  Drum Magazine", `scripts/post93/build_deagle_drum.py` on `scripts/drums.py` (ProMag's G21 shape, r 44 x 46 deep:
  `capacity()` lays real 13.9 x 40.9 mm rounds, 15 + 8 and 8 in the tower; the first, guessed at r 56, would have held
  49: "that looks big"), fitted to GoM's 8, the tower 2.3 mm further back than `fit_to` puts it; the drum
  swings 12 degrees forward round the tower's foot after the bake (`TILT`, the user's ask), about 3 past plumb. Invented, no
  real one found. Also on GoM's DEAGLE (DoParam line and spawn chance in DeagleAuto.lua); loot in GoM's tactical
  high-capacity spawner.
- **Loot**: GoM's `World_Anachronistic_Spawner`, with Extend Loot Areas also its imported pistols; One Gun Pool by itself.
- **Release pages**: preview66 (`render_ad_guns.py deagleauto_fitted deagleauto_drum`: one gun each, top right and bottom left), loot pages 35 / 36, page 41.

## Mk 14 Mod 0 EBR (Post-93, 2026-12-10; five remodel passes, wired the same day; model approved 2026-12-11, played)

User, 2026-12-10: "Let's add a gun today. MK 14 EBR ... the usual pipeline and do 5 remodel passes, each pass noting
on your weaknesses, such as the trigger, stocks, trigger guards and reference matching ... by the end of it, it
needs to become a working gun. I will still review the model." Branch `mk14`. The US Navy's 2004 rifle: an M14 with
an 18 in barrel in Sage International's aluminium chassis, so Post-93. **One gun, no variant** (user, 2026-12-10,
after the Army's 22 in M14 EBR-RI was offered as the release's second gun: "let's do no variation for this"): do
not re-propose the EBR-RI, Mod 1 or Mod 2. The release's second gun, if one is wanted, is another gun.
- **Files**: `scripts/post93/build_mk14.py` (`GunsOfTienPost93_MK14.fbx` MK14_BODY / MK14_BOLT = bolt, operating rod
  and handle / MK14_STOCK, `MK14.png` 512, `mk14_points.json`; 45 s with `-- --samples 8`), `render_mk14.py --
  ABSOLUTE_DIR [n1|out|in] [fired] [OPTIC]`, `mk14_edges.py` (N1's outline against the render's by column or row,
  `--diff MM`), `mk14_sheet.py` (contact sheets), `make_mk14_icon.py`; sheets `docs/post93_mk14_passes.png` (side
  and 3/4 of passes 0-5) and `docs/post93_mk14_preview.png`; coverage `docs/mk14_coverage.md`; overlays on the
  photo `references/mk14/passes/`, grids `references/mk14/grids/`.
- **References** (99 MB, ten Bing sheets and Commons' category): real photos of the 18 in gun are few; most hits are
  the Army's EBR-RI, airsoft replicas and CGI (cgtrader's "Mk14 Mod1" renders fill three sheets: not references).
  **Measuring photo N1** = the Navy's right-side photo (`references/mk14/n1_navy_right.jpg`, 2269 px, halftone,
  suppressor and scope on): **2.111 px a mm from 19 bottom-rail pitches of 10.0 mm**, frame L back from the
  handguard's front (x 1610), bore H 100 at row 256, level. The magazine then reads 76.7 mm deep. The Navy's
  left-side photo (L1) is a 22 in gun in a longer handguard and disagrees with N1 by 5-9 % along the gun: layout
  only. **A Picatinny rail in the photo is the scale** when no length is trustworthy (the published 889 mm is "at
  the shortest stock setting", and N1's stock sits in a middle notch).
- **Read numbers, not grids**: the first grid crops were made at 2.13 px a mm and their labels read 5-10 mm off in
  three places (magazine depth, cheek rest's front, butt). `mk14_edges.py` prints the photo's dark runs in the
  builder's mm; every outline now comes from it. Points still taken off the old grids go through `q()`.
- **Estimates, named**: everything ahead of the gas cylinder's plug (L -33; N1's suppressor hides it): the
  arrangement is F1's (front sight on the barrel, four open prongs), the lengths come from the 457 mm barrel with
  the breech about 35 mm behind the magazine's front (GoM's M14 and the M14's 679 mm sight radius agree on that),
  so the barrel's mouth at L -150 and the hider's tip at L -172 (the gun is then 913 mm in N1's stock notch). Every
  width (an airsoft top view). The stock's travel (70 mm out, 35 in from N1). The selector's knob, the receiver's
  left side.
- **Magazine**: GoM's `762x51Magazine20_M14` mesh drawn at **0.945** (model `GunsOfTienPost93.762x51Magazine20_M14_GoT`),
  not 0.603 / 0.611: GoM's mesh is 85 mm deep at our size, the real magazine 76.7. Pitched 3 degrees, origin at
  (L 309.8, H 70); front and rear edges within 1-2 mm of N1 by row.
- **Passes** (each listed what was weak first):
  0 first build. 1 **reference matching**, by `mk14_edges.py --diff`: bottom rail bars 2.4 mm short, gas cylinder
  r 10.5 against the photo's 13, the upper handguard stopping at L 250 where the photo runs to L 298 and slopes to
  the receiver at L 316 (an open wedge under the rail's bridge behind it), no stripper clip guide ahead of the rear
  sight, the magazine 9-11 mm short and too upright, the butt's top, rear face and front re-read by row, the cheek
  rest's front 8 mm back. 2 **trigger and guard** at 6x (`passes/p1_guard.png` against `p5_guard.jpg`): the trigger
  was a straight wedge 4.4 mm wide at the root, the photo's is an even 2 mm crescent on one arc (`arc3` through
  three read points, `ribbon`); the guard's 15 straight pieces smoothed (Catmull-Rom); the safety a solid block
  from the frame, the photo's a ring round its hole on the guard's front leg with a pointed tab; magazine to 0.945.
  3 **stock**: the user's correction (two rods, one a side at one height, see the working rule; N1's two stacked
  bars are the far and the near rod seen from a little above), sleeves round each rod with a web and a triangular
  plate a side instead of a solid block, the cheek rest a moulded saddle (an arch section along the stock) instead
  of a board with skirts, the grip rounder. 4 **receiver and front**: rounder heel and ring, the hider four open
  prongs (it had four slits in a closed tube; cutting both slot boxes as one cutter emptied the mesh: two cuts, and
  an assert), tones a step lighter, the rod's groove along the frame, screws and cover panel fasteners painted.
  5 **slits** (`gap_scan.py`): the band tying gas cylinder and barrel moved to the cylinder's front (N1's daylight
  between them runs L -8 to -26), clip guide 2 mm into the sight base, bolt into ring and bridge, the rail's leg,
  the bottom rail's rear end, the safety's tab into ring and guard. Left as real openings: the slot between barrel
  and gas cylinder, the gap over the safety's ring, the wedge under the rail bridge, the guard's window.
- **Weak still**: the handguard's sides are flat with painted slots (no cut slots, no rounded front), the chassis'
  side behind the magazine is plain, the butt plate and pad are boxes, the rear sight has no aperture disc worth
  the name, the left side of the receiver is bare, the front sight's wings are straight (F1's curl inward).
- **Wired** (follow-GoM rule, each number derived in gen_post93_guns.py's comment): `gen_post93_guns.py mk14()`
  (models_mk14.txt, items_mk14.txt, fixing_mk14.txt, names; item "Mk 14 EBR Battle Rifle", so lists read "Mk 14
  EBR"), `shared/GunsOfTienPost93/MK14.lua`, Loot.lua (with the Mk 11: army storage and army zombies), HotBrass.lua
  (GoM's M14 values), Tooltips.lua, icon. **As GoM's M14**: its magazine item (no Gunworks magazine profile, the
  script's MagazineType; MountOn appended), its bolt swap, its reload **"fnc_rifle"** (new in GoMReloads.lua's
  DURATIONS: 2.5 / 2.5 / 2.066667 / 1.666667; its load and unload fire `attachToHand`, so the hidden
  `762x51Magazine20_M14_Hand` item shows the scaled magazine in the off hand), its sounds, its sight window.
  **Unlike it**: Auto / Single at 725 rpm (0.25 / 3.6 spread), 1.2-2.0, crit 35, Hit 52, Aimingtime 55, weight
  4.8, sound 223 / 64 (sound_model.py, 18 in); Sage's stock on Gunworks' FoldingStock (found pushed in; out: Hit
  +8, Aiming -3, spread x0.75 / 0.85, the HK417's); four hidden integrated rails for GoM's optics, foregrips,
  bipods, lights and lasers; the 7.62x51mm mount with the SOCOM762-RC and the main mod's 7.62 devices at `canon`
  (the hider's rear, drawn over it as on the HK417; `NATO762_THREADED`). No sight states: the M14's sights are
  fixed. No hold-open (GoM's M14 has none; HoldOpen.lua needs the AR-15 reload's closing stroke).
- **Checked**: check_refs.py (10370 references), the six tests, attachment_audit.py (every part fittable, tooltip
  lines right), fit_audit.py (optics 0-1.0 off the rail, lights and lasers 0-1.3, bipods 2.4 in, none flagged).
- **Not done**: a start in game, the user's model review. Release work done with the Saiga-12K (3.32.0): Workshop
  page preview63 (`render_ad_guns.py mk14`: stock out, M14 20, SOCOM762-RC, LR10X, bipod, laser), loot pages 34 /
  36, suppressor page 41, changenotes, both mod.info.
- **This Windows PC** (2026-12-10): no `py` launcher and no modding hub drive; Python is `python` (3.14, Pillow),
  numpy and lupa went in with `python -I -m pip install numpy lupa` (plain `pip install` put them in the user
  site, which `-I` ignores). `sed -i` on a generator turned its CRLF into LF twice: edit through Python in binary.

## M7 and M8 (Post-93, 2026-12-14; modelled in five passes and wired the same day; models approved by the user that day, not played)

User, 2026-12-14: "For m7 and m250 variants, let's implement the four of them" (M7, M8, M250, M250A1; branch
`m7-m250`). **There is no M7A1**: the shortened M7 is the XM8 / M8 carbine (designation reported March 2026). The
round: "6.8x51mm for the M7 and M250"; the machine guns: "M250 and M250A1".
- **Files**: `scripts/post93/build_m7.py` (both guns: `GunsOfTienPost93_M7.fbx` M7_BODY / M7_BOLT (carrier in the
  port) / M7_STOCK (origin at the hinge pin) / M7_CHARGING_HANDLE (rear T-handle), `GunsOfTienPost93_M8.fbx` M8_BODY
  (stock in the body) / M8_BOLT / M8_CHARGING_HANDLE, `GunsOfTienPost93_M7_magazines.fbx` 68x51Magazine20_M7 /
  25_M7, `GunsOfTienPost93_M7_parts.fbx` 68x51_Muzzle_Mount_Device / SLX68_Suppressor / SLX68_Suppressor_Short,
  `M7.png` / `M8.png` 1024, `M7_parts.png` 512, `m7_points.json`; `-- --samples 8 [--only m7|m8|mags]`),
  `render_m7.py -- ABS_DIR [m7|m8] [folded] [fired] [mag25] [can|shortcan] [quick] [OPTIC]`, `photo_edges.py`
  (mk14_edges for any photo in its PHOTOS table: `m7`, `m7r`, `spear16`, `m8`; `--diff`, `--rows`, `--poly`),
  `make_m7_icon.py`; sheets `docs/post93_m7_passes.png`, `docs/post93_m7_preview.png`; coverage
  `docs/m7_coverage.md`; grids `references/m7/grids/`.
- **Method that held**: scale from the rail's pitch by FFT over 50 teeth (three photos); two guns in one frame (the
  M8 measured in the M7's (L, H), anchored on the grip); the handguard's slots as a **mask taken off the photo**
  (`references/m7/m1_slots.npy`, `m8/x1_slots.npy`, 0.5 mm cells: see-through or dark pixels inside the handguard)
  painted on the side faces: 60 slots would not be modelled. A studio photo taken from above (X1) reads everything
  under the bore 5 % short: check a second span before trusting one scale.
- **Estimates, named**: every width (no straight top view: handguard 42, upper 39, lower 35, grip 29, stock 38,
  magazine 29 mm); the flash hider under the can (S1's); bolt and handle travel; the 25's length; the short can's
  53 mm width (X1 alone); 700 rpm (no published cyclic rate found).
- **Passes**: 0 first build. 1 reference matching by `photo_edges.py --diff` (rail teeth, grip, magazine well lip,
  pad, chin; the upper as body + narrower riser; colours). 2 stock as a frame round a sunk web with its lever, hinge,
  trigger on one arc (S1 at 24 px a mm), pins, 1024 textures. 3 M8 re-scaled (X1: 2.27), rail teeth placed, grip
  sole, pad. 4 M8 chin and rear, slits (`gap_scan.py`: guard into the well, stock into the hinge). 5 the rear
  charging handle as its own node, the mount and both cans, the magazines' off-hand points.
- **Weak still**: the handguard's slots are paint (no depth), its section an eight-sided guess; the upper receiver's
  side is flat with painted lines; the left charging handle is a block; the grip has no finger shapes or texture
  worth the name; the dust cover hangs open as a plain plate; tones are duller than the photos' tan; the M8's left
  side is the M7's (C1 shows the same controls); no bare-muzzle photo of an Army M7.
- **Wired** (`gen_post93_guns.py m7()`: models_m7.txt, items_m7.txt, fixing_m7.txt, names; `shared/GunsOfTienPost93/
  M7.lua`; Loot.lua (army storage and army zombies, with the plain ball box), HotBrass.lua (the Mk 11's values),
  Tooltips.lua; icons): as our HK417 where the guns are alike (GoM's "ar15_rifle" reload with its bolt catch rule
  and HoldOpen, bolt swap, four hidden integrated rails for GoM's optics, foregrips, bipods, lights and lasers, the
  HK417's sounds), their own magazine profile "6.8x51mm M7" (20 and 25), Auto / Single at 650 rpm (the user's figure, 2026-12-15), the M7's stock
  on Gunworks' FoldingStock (folded onto the left side; +8 Hit / -3 Aiming out, the HK417's), the M8 with no stock
  toggle. Stats and their derivation: the comment over `M7_GUNS`. **Muzzle**: `68x51_Muzzle_Mount_Device` ("6.8x51mm
  Family Muzzle Mounting Device") and the two real cans, `SLX68_Suppressor` (sound x0.3, GoM's rifle cans) and
  `SLX68_Suppressor_Short` (x0.35), every 6.8x51mm gun (`M68_GUNS`); worn and repaired as the SOCOM762-RC.
- **Iron sights** (2026-12-14, user on the first sheets: "even the M7 doesn't have iron sights", "M250 should have
  an iron sight too. where is it?"; all four had theirs built folded flat as the photos show them): flip-ups built
  UP in the body by `scripts/post93/flip_sights.py` (`build` = base + leaf, `states` = copies of the painted body
  with the leaf collapsed onto its base or, the M8's front on its gas block, turned about its hinge), exported as
  `<GUN>_BODY`, `_BODY_RD`, `_BODY_FD`; models `<GUN>`, `<GUN>_RD`, `<GUN>_FD` (`FLIP_SIGHT_STATES` in the
  generator, same points) and `IronSights.Register(gun)` in M7.lua / M250.lua. No photo shows any of them up: the
  standing shapes and heights are guesses after SIG's flip-ups. Lesson: a gun photographed with its sights folded
  still gets them up, the "Iron sights under optics" rule says so.
- **Not done**: a start in game; the invented TB / TC / TF line through the 6.8 mount (muzzle_devices.py: the
  calibre has cans only, its flash hider is part of the model); cheek pad review (their stocks have none); Workshop
  page previews, loot pages, changenotes, mod.info (release work).

## M250 and M250A1 (Post-93, 2026-12-14; modelled and wired the same day; models approved by the user that day, not played)

User, 2026-12-14: "For m7 and m250 variants, let's implement the four of them" (M7, M8, M250, M250A1; TODO section 8).
SIG's LMG-6.8: the Army's M250 (type classified May 2025) and the M250A1 shown at AUSA in October 2026 (not adopted
yet). Models, textures, points and sheets only; the wiring is the parent session's.
- **Files**: `scripts/post93/build_m250.py` (`-- --samples 8 --only m250|m250a1|box` while iterating: one gun about
  90 s; writes `GunsOfTienPost93_M250.fbx`, `_M250A1.fbx` (nodes `<GUN>_BODY`, `_BOLT` = the left charging handle,
  `_COVER`, `_BIPOD_FOLDED`, `_BIPOD_DEPLOYED`, `_STOCK`), `_M250_box.fbx` (`68x51Box100_M250`, `68x51Box50_M250`,
  `68x51_M250_1..9`), `M250.png` / `M250A1.png` 1024, `68x51Box_M250.png` 256, `m250_points.json`),
  `render_m250.py -- ABS_DIR [M250|M250A1] [open] [folded] [out|in] [fired] [beltN] [box50|nobox] [sides]`,
  `m250_compare.py` (photo over render, one window, 10 mm grid), `photo_edges.py` keys `m250`, `xm250`, `m250a1`;
  coverage `docs/m250_coverage.md`; sheets `docs/post93_m250_passes.png`, `docs/post93_m250_preview.png`; overlays
  `references/m250/passes/`, grids `references/m250/grids/`.
- **References and scale**: the measuring photo A1 = the Army's right-side photo of the fielded gun (Commons
  "File:M250 Automatic Rifle.jpg", public domain), turned 5.8 degrees level (`references/m250/a1_level.png`):
  **3.42 px a mm from 8 pitches of the forearm's top rail**; the receiver's rivets then stand 40.0 and 30.2 mm apart,
  the same as on the level 2022 photo (1.202 px a mm from its own rail), and the gun reads 935 mm bare and 1068 with
  its can against the published 933 / 1,064. Frame: L back from the forearm's nose at the bore, H up, bore H 100.
  The M250A1 has no level photo: TWZ's show photo was **rectified into A1's frame by a homography through 14
  receiver rivets** (`t1_rectified.png`; the receiver is the same part, so its rivets are control points with known
  L, H). Only the right side's plane is true there; parts on the gun's middle read about 7 mm off at the nose.
  A studio photo can hide a tilt: A1's rails looked to run at three different angles until the rivet rows were
  measured (both 5.7-6.0 degrees): measure a row of like features before calling a photo perspective.
- **What the two differ in** (built): the M250A1's barrel is shorter (hider tip L -157 against -218; the photo gives
  61 mm, the published 406 / 330 mm barrels 76), it has the **barrel handle** (a collar on the barrel in the forearm's
  window, the ribbed grip lying along the top cover's right shoulder; `carry_handle` point), a short rail stub on the
  gas block, a **side rail** on each side of the forearm in place of the slanted cuts and M-LOK row, black **tripod lug
  blocks** under the forearm and the receiver's front, a **longer trigger guard** (window 54 mm against 39), a
  **Magpul carbine stock on a round tube** (photographed 78 mm out) and a bipod with round ribbed legs.
- **The feed cover opens sideways**: hinged on a rod along the gun's RIGHT side (TWZ's "top look" photo shows it
  standing up over the right side). `<GUN>_COVER`'s origin is on that rod; `cover_open` = rotate [0, -100, 0] (about
  the gun's long axis). Checked in `render_m250.py ... open`.
- **Not on the model on purpose**: the riser under A1's XM157 (an optic's spacer: the 2022 photo and the open-cover
  photo have the rail straight on the cover); the sling. (Back-up sights were left off at first, A1 and T1 show
  none: wrong, see "Iron sights" in the M7 section. Only B1 has them, both folded, bases 27 mm long: the rear's
  30-57 mm ahead of the rear rail's rear end, the front's 15-42 behind the forearm rail's front end; B1's own L is
  30 / 67 mm off this frame at the two rails, so they are placed from the rail ends.)
- **Estimates, named**: every width (receiver and forearm 56 mm, trigger housing 34, grip 30, stock 40, pouch 76: by
  eye off two 3/4 photos, no top view exists); the M250's flash hider (under its can on every photo: the M250A1's
  bare one); the charging handle's place (left, L 300-338 at H 72) and its 110 mm pull; the M250 stock's travel
  (60 mm) and tube; the bipod legs' 19 degree splay; the 50-round pouch (the 100's with half the depth: no photo of
  one); the M250A1's left side (mirrored); the M250A1's lengths ahead of the nose (rectified photo, about 8 mm).
- **Suppressor** (not modelled: a part for the wiring): on A1 the SLX can is 183 mm long (L -168 to -351), 43.6 mm
  across, the black collar its rear 50 mm; `canon` is the hider's shoulder 3 mm inside the can's rear face.
- **Passes** (each listed its weakness class first; M250, with the M250A1 built on it from pass 3):
  0 first build. 1 **reference matching**: the grip module's block ahead of the grip and its curved top under the
  housing, the nose by column, the forearm's window as A1 has it, the slanted cuts leaning the wrong way, texture
  512 to 1024 (slots read as blocks). 2 **trigger and guard** at 8 px a mm: the guard was a thin strap; it is part
  of the housing, its front strut a wedge 10 mm thick at the top, the window an oval (superellipse through the rows'
  edges), the blade an even arc. 3 **stock, hanger, pouch**: the stock's sunk frame, the hanger's two depths and
  the latch bar from L 301 to 236, the pouch as a fabric body with the rigid black lid standing out of it. 4
  **slits** (`gap_scan.py` on five states, `openings.py`): stock against the rear plate, bipod head into the
  handguard, hanger against the lid, the regulator's end rebuilt as the flat lug with its hole where the photo has
  it (L -116.5; `openings.py` flagged the first ring as "not background"), the bipod rebuilt as box legs on a yoke.
  5 **slits left over and the left side**: the folded legs up against the handguard, the M250A1's latch lever and
  pad, the feed tray's lip under the mouth. Left as real openings: the hider's prongs, the space behind the hanger
  (belt rounds 8 and 9 show through it), the trigger clear of the guard, the sling slots, the regulator lug's hole,
  the gap between barrel and gas tube, the wedge over the folded legs' root where the handguard's underside rises.
- **Weak still**: the receiver's sides are flat (the real ones have ribs and sunk panels: only the seam, the slot
  band and the rivets are painted); every forearm slot is painted, none cut; the bipod heads are blocks; the
  cover's left side and the whole left of the M250A1 have no level photo; the rounds' links are a band and a tab; no
  maker's marks.
- **Wired** (2026-12-14, `gen_post93_guns.py m250()`: models_m250.txt, items_m250.txt, fixing_m250.txt, names;
  `shared/GunsOfTienPost93/M250.lua`; Loot.lua, HotBrass.lua (the M249's values), Tooltips.lua; `make_m250_icon.py`):
  on GoM's M60 pattern as the main mod's PKM. Pouches `68x51Box100_M250` / `68x51Box50_M250` as the Clip (profile
  "6.8x51mm M250", the 6.8 link through Post-93's BeltLinks.lua), GoM's Bullet_1..9 drawn with `68x51_M250_1..9` at
  `belt`, GoM's "m60_lmg" reload with the pouch in the off hand (GoM's M60 box's hand point moved onto it,
  `prop2_moved`), `<GUN>_BOLT` on GoM's bolt swap, FoldingBipod, the stock on FoldingStock (found pushed in; out:
  the HK417's +8 Hit / -3 Aiming), Auto / Single at 550 rpm (the user's figure, 2026-12-15). **The feed cover is one hidden part, `M250_Feed_Cover`,
  drawn shut**: `cover_open` is not used (GoM's M60 reload has no cover step for it; the M249's clips are that gun's).
  Hidden rails for GoM's optics (top), foregrips (the flat M-LOK underside), lights and lasers; none of GoM's bipods.
  The 6.8x51mm mount and both cans (M7.lua). Stats and their derivation: the comment over `M250_GUNS` (GoM's M60
  scaled: 1.5-1.9 / 1.5-1.8, Hit 24, Aimingtime 62 / 58, weights 4.2 / 3.9, the A1's a guess). Loot: army zombies
  and GoM's heavy weapon storage, with a box of links while Belt-Fed Guns Need Links is on.
- **fit_audit.py after wiring**: the pouch hung 4.6 mm clear (BOX_O raised 5 mm), lights sank 5 mm and lasers 3-5
  (moved out); it flags every optic as floating 12 mm because the top rail is on the cover, which is a part and
  not the body: a false alarm (the scope point is 0.7 mm over the teeth).
- **Trigger redone** (2026-12-14, user: "redo the trigger of M250s"; both guns share it): `TRIGGER` is now both
  edges read off A1 in 1 mm rows (black against the white through the guard's window): a root 5.8 mm deep flared
  forward under the housing, the blade 2.6 then 2.3 mm, upright to H 13 with its back at L 460.2, then swept
  forward to a tip at L 452, 1 mm over the guard's floor. The first was one arc with an even taper (`ribbon`):
  within 1 mm of the photo's middle line, but its root on the wrong side and its tip 3 mm short, so it read as a
  bent wire. Checked by the render's outline over A1 (on it) and over T1 (inside the show photo's blade, which is
  seen from an angle). The sheet's two guard pictures were replaced; its whole-gun pictures still show the old one.
- **Trigger, second redo** (2026-12-15, user: "M250 needs trigger redo indeed"): two faults found beside A1 at
  10 px a mm. (1) The housing's level underside (H 21) hid the top 3 mm of the guard's window, where the
  trigger's flared root shows: `arch(lower, window)` now lifts `LOWER` / `LOWER_A1` along the window's own top
  (A1: light to H 23.0 at L 446, 23.6 at 449-452, 23.9 at 461; the M250A1's from its own oval, not measured).
  (2) The blade was read at the darkest pixels (2.3-2.6 mm); at the half-way level it is 2.8-3.1, retraced.
  Overlay `references/m250/passes/p7_trigger.png` (photo, model, model over photo, M250A1). The whole sheet was
  rendered again with `scripts/post93/m250_sheet.py RENDER_DIR` (new: it had no assembler here; mirrors every
  picture, its docstring lists the runs), so no picture shows an old trigger. Gap scan at the guard: two spots,
  both real openings in the photo (the light behind the tip, the window's top behind the root). Body 5316 /
  6564 triangles. **Approved** (user, 2026-12-16: "m250 trigger good").
- **Release work for 3.34.0** (2026-12-15, user: "we can prepare this for release"): rates 650 (M7, M8) and 550
  (M250s), the user's figures; no 200-round pouch; M250s 1.4-1.9 / 1.4-1.85 ("make M250 stronger than m249").
  **Muzzle parts** (user: "how about muzzle devices?"): muzzle_devices.py families `6851` (M7, M8 on the -30
  line) and `L68` (M250s on the LMG line), both on `M68_MOUNT` and both `like=` another family (`751`, `LA`):
  no meshes of their own, drawn with that family's (same 0.000603 a mm). The item names still say ".30 Calibre
  and 7.62mm Weapons". muzzle_fit_audit.py reports TIP 20-34% on the M7, M8 and M250A1 (their own modelled
  flash hider, r 0.0076, is as wide as the -30 parts; the A1's bipod collar counts as its muzzle), but its
  `--render` pictures show each part whole ahead of the mount; M250 ok (in the audit's ACCEPTED since 2026-12-19).
  Not seen in game. The TURNED check's APS, PM63, SA24, SA26 and RSh-12 were added 2026-12-19. **Pages**: preview68 (new: `render_ad_guns.py m7 m8 m250 m250a1`,
  make_workshop_art.py `four_guns`, which preview49 now calls too), loot preview34 and attachments preview54
  changed, suppressor preview41 (new family line "6.8X51MM" in make_suppressor_preview.py); preview52's "-30"
  row does not name 6.8x51mm. Tests 10 of 10 with lupa (`py tests/X.py <site-packages>` on this PC:
  `C:/Users/Chen/AppData/Local/Programs/Python/Python312/Lib/site-packages`), check_refs clean. The server's
  `~/Zomboid/Workshop` held no staged copy.
- **The preview sheets were the game's mirror** (2026-12-14, user: "wait the M250 belt should be from the left
  not right"): the belt IS on the gun's left (`BELT` x > 0 = game +X = left), but render_m250.py / render_m7.py
  views are mirror images (see "Handedness of the review renders"), so the "left" picture had its muzzle to the
  right and read as a right side. docs/post93_m250_preview.png and post93_m7_preview.png now have every picture
  flipped (`scripts/post93/unmirror_sheet.py SHEET OUT CAPTION_Y:COLUMNS ...`); the passes and pouch sheets are
  still mirrored. Rule: flip a render before showing it to the user.
- **Pouches rebuilt** (2026-12-14, user: "i don't agree with the models of the M250 mags. You'll need to get several
  angles of it"; `build_pouch`, docs/m250_coverage.md "The pouch", sheet docs/post93_m250_pouch.png): hung ACROSS the
  gun, 96 along x 105 deep x 172 across (the 50: 80 x 72 x 158), the belt leaving at the left end between two black
  plates, the sleeve and spring tongue on that end, the X flap, the front strap and snap, a handle down the right
  end, the screwed black top plate and its T block 2 mm up into the hanger (BOX_O H 20). The belt's lower rounds now
  run out to the mouth (`BELT`, x 36.5 to 72.5). The first build (a 76 x 101 brick under a black lid) was a guess
  from A1 alone. Lesson: a soft part needs its own photo sweep, not the gun's.
- **Pouch shut under the hanger, belt plumb, feed 25 mm forward** (2026-12-14, user on the rebuilt pouch: "the
  bullets don't even go in the pouch", then on a SIG sheet of the three guns: "I don't like the M250 alignment with
  its mag and belt feed"). Three misreadings, all from taking A1 alone: (1) A1's pouch is EMPTY and OPEN, its fabric
  folded down to H -20 round a black stiffener standing to H +18; built that way it hung 40 mm under the hanger on
  a black tower. Now `POUCH_TOP` = 18 (the hanger's underside is 19.5), the 100 is 96 along x 143 deep x 172 across
  (bottom at A1's H -125), the 50 is 90 x 72 x 172 (A2 and the sheet's M250A1: about 1.25 along to 1 deep); 172
  across holds 11 rounds a layer, so 100 / 50 fit. (2) `BELT_L` was 285-357; A1's right flank has the links' window
  at L 285-335 and a link sits 14-35 mm from the base, so the tray's rounds lie at L 260-332, over the hanger and
  the pouch (L 240-335). The tray lip and the painted feed mouth moved with it. (3) The belt ran out sideways to the
  pouch's far left end, 21 mm a round. A2 has seven rounds a link apart, plumb beside the left wall, into the
  pouch's top with a black guide plate outboard: `BELT` = one round on the tray and eight down the wall 14.7 mm
  apart (x 36.5-40), the last half in the mouth (`MOUTH_X`, a black frame in the top plate, the guide plate 22 mm
  high). The two end plates, the T block and the rear gusset are gone. fit_audit's "gap 5.3" for the pouch is its
  vertex sampling (the top plate has no vertices under the hanger; they overlap 0.3 mm). Lesson: an accessory on a
  photo may be empty, open or turned round; read it with the photo that shows it in use.
- **Not done**: a start in game (the belt against the pouch, the M60 reload's hands on this gun, the bipod on a
  wall); the cover opening in the reload; the invented muzzle line; release previews and loot pages.

## Saiga-12K (Post-93, 2026-12-10; five remodel passes, wired the same day; model approved 2026-12-11, played)

User, 2026-12-10: "Let's add Saiga-12 in the same branch as mk14 as the companion gun. Also do it end to end with 5
passes with strict rechecks on weaknesses, like how we did it on Mk 14 EBR." Branch `mk14`. Izhmash's 12 gauge
Kalashnikov, made from 1997, so Post-93. **The 12K** (430 mm barrel, AK-74M grip and side-folding stock) was my
pick of the family, not asked: the plain Saiga-12 has a hunting stock and a 580 mm barrel, the 12S the long barrel
with the folding stock. GoM's EN / IT ItemName.json already names a `MarzGuns.SAIGAS12` "Saiga-12 Semi-Shotgun"
with no item behind it: GoM may ship its own one day (ours is `GunsOfTienPost93.SAIGA12`, "Saiga-12K Semi-Shotgun").
- **Files**: `scripts/post93/build_saiga12.py` (`GunsOfTienPost93_SAIGA12.fbx` SAIGA12_BODY / SAIGA12_BOLT = carrier
  and handle / SAIGA12_STOCK / SAIGA12_MOUNT, `SAIGA12.png` 512, `GunsOfTienPost93_SAIGA12_magazines.fbx` with
  12GMagazine5_SAIGA12 / 12GMagazine8_SAIGA12 / 12GMagazine20_SAIGA12, `SAIGA12_parts.png` 256, `SAIGA12_drum.png`
  512, `saiga12_points.json`; 60 s with `-- --samples 8`, 5.5 minutes in full),
  `render_saiga12.py -- ABSOLUTE_DIR [out|folded] [fired] [mag8|drum] [mount] [OPTIC] [quick]`,
  `saiga12_edges.py` (R1's outline against the render's by column or row, `--diff MM`, `--thr`),
  `saiga12_compare.py` (photo over render, any window and zoom), `make_saiga12_icon.py`; sheets
  `docs/post93_saiga12_passes.png` (side and 3/4 of passes 0-5) and `docs/post93_saiga12_preview.png`; coverage
  `docs/saiga12_coverage.md`; comparisons `references/saiga12/passes/`, grids `references/saiga12/grids/`,
  `references/saiga12/run.sh` / `ov.sh` (build + render a pass, overlays).
- **References** (65 MB, ten Bing sheets and Commons' category): the English queries return Tokyo Marui's airsoft
  12K and American conversions; **the Russian query ("Сайга-12К ружье") found the factory gun**. **Measuring photo
  R1** = sayga.kz's right side (`r1_saygakz_right.jpg`, 1800 px, black on white, level): **1.8516 px a mm from the
  maker's 910 mm** (a side-folding stock has one open length, unlike the Mk 14's), frame L back from the muzzle
  (x 1756), bore H 100 at row 591. Three more published sizes land on it: barrel 21.6 mm (thread M22), hinge at
  L 676 (670 folded), breech at L 428 (430 mm barrel). L1 (the same shop's left side) and Commons' c_005 give the
  left; c_016 (Kuzmin, isp. 030) the eight round magazine.
- **R1's magazine is the five** (a straight box with a seam and two ribs, as the factory five on
  `search/saiga_12_factory_magazine_5_round_8_round/04.jpg`; 167 mm along its rake holds five 20 mm shells and a
  follower, not eight). The eight is longer and curved: read off c_016 at 1.874 px a mm (safety pivot to front rivet
  = 186 mm on R1), toe at L 363 / H -95, heel at L 424 / H -136, built as a 74.5 mm band on a curved middle line.
- **The 20-round drum** `12GMagazine20_SAIGA12` (user, 2026-12-10, after the gun was reported: "where's the saiga
  12 drum mag?"; built the same day, one build and two paint rounds, not reviewed): **MD Arms' MD-20** (2009,
  polymer, 2 3/4 inch shells; Izhmash made no drum, MD Arms' was the first; ProMag's and the Russian ones have a
  winding lever on the cover, this one a hole in the front hub), its black cover (it shipped with black, smoke and
  clear). `build_drum()` / `paint_drum()` in build_saiga12.py, its own `SAIGA12_drum.png` (512), 2056 triangles,
  render word `drum`. Photos `references/saiga12/search/md_arms_*`, `saiga_12_drum_*`, `promag_*`,
  `сайга_12_барабанный_магазин`. **Sizes**: 187 mm across from the shells' own 22.5 mm heads on the square-on rear
  face (`md_arms_20_round_drum_saiga_12/16.gif`: twenty in ONE ring, centres 78 mm out, which alone needs 185), the
  six cover screws 101 mm out at 30 / 90 / 150 degrees either side, the lips 35 mm over the rim. **On the gun**
  from `18.jpg` (a right side flat on a cloth; 1.235 px a mm twice over: the three near screws 87.5 mm apart and
  the trunnion's rivets): the faces lean as the five's edges (17 degrees), the rear face's centre L 482 / H -32,
  the front face meets the receiver at L 437. So **the drum is as deep as the five round magazine is long and its
  feed tower is the five's own top**: built on the five's two edges carried down, axis along the shells, nose up
  (drums face forward, as every drum here). The outline lands on the photo's body and all three screws
  (`references/saiga12/passes/drum_on_gun.jpg`). A trap on the way: `12.jpg` (the gun propped against a box, so the
  drum hangs toward the camera) shows it a third too short; only the flat-on-a-cloth photo measures. Guesses: the
  75 mm depth to 5 mm, the ten bars round the side (photos show two mouldings, bars and chevrons), everything
  inside the magazine well, the tower's foot. Hidden faces under the cover are left out (two blank discs took a
  quarter of the texture). Weight 0.3 and the name's order after GoM's "12 Gauge AA-12 Drum 20Rds Magazine"; 2% on
  a found gun and GoM's `World_HighCap_Tactical_Magazine_Spawner` (weight 2), as the add-on's other drums, not in
  the gun kits. Icon: the MP7 drum's camera, the magazines' light (the SCAR-H drum's way). gap_scan adds two
  spots, both outlines of parts at different depths (the top screw boss before the catch, the side boss before the
  cover clip). **Known**: the folded stock's butt passes through the drum.
- **Estimates, named**: every width (no straight top view: receiver 33 as an AK's, handguard 48, magazine 29, grip
  28, stock 27-32), the carrier's travel (100 mm), the eight's lips (hidden in the isp. 030's magazine well), the
  pocket's depth, the rail's profile.
- **The hinge leans back 6 degrees** (L1: its top 15 px behind its foot over 133 px), so `stock_folded` is
  `[12, 0, 180]` (a half turn about a leaning pin = Rx(2 lean) Rz(180)). That is what lays the stock's slanting left
  pocket level over the side rail: with an upright pin the pocket's rear would hang 30 mm under the rail. The rail
  (L 521-630, H 72-89) and the pocket (stock L 704-828) come from two photos and agree to 4 mm once folded.
- **Passes** (each listed what was weak first):
  0 first build off the edges tool and 5 mm grids of the lifted photo: outline within 1.5 mm at once; the cover (a
  slab with a 7 mm bevel) took its port cutter as a cavity, so the cover became a skin over arches. 1 **reference
  matching and big shapes**: handguard as a skin over sections (belly, cove, rims), gas block a cylinder, the tube
  on a web (daylight under it), the cover's lower edge stepped as on R1 (H 101.5 / 111.5), sights by single
  columns, the eight round magazine. 2 **trigger, guard, safety, catches** at 14 px a mm: the guard does not end at
  the grip (its rear leg runs up the grip's front: the rows had counted it as the grip), front leg at L 545.4 with
  a three-cornered flange, the trigger straight to H 50 then sweeping forward (one arc sat 2 mm back), the
  hold-open a button, the catch's paddle a plate seen edge on. 3 **stock**: a skin over rounded sections (the
  slab shaded as wedges: the Bizon's "plank"), the scoop on the right only (7 to 10 mm wide), the left pocket and
  latch, the leaning hinge, the butt plate bowed with a spine, and **the user's correction** (the sling swivel: a
  tube on a boss with a wire loop through it, see the working rule). 4 **receiver and front**: the safety's true
  outline (top to H 110 under the cover's edge), the cover's pressed panels, the raised panels (right to H 103,
  left to H 111), the side rail where L1 has it (pass 0 guessed 55 mm too far forward), the cover's edge on the
  left, rivets and pins, softer cove, magazine marks. 5 **slits** (`gap_scan.py` on four states, `openings.py`):
  guard into the grip, catch and button feet into their parts, swivel boss up to the tube, the butt's rear face
  (a flat cap over a bowed ring stood 3 mm proud); tones a step lighter. Left as real openings: the notch between
  the cover's slope and its button, the dip between rear sight and cover tab, the sling slot, the stock's top dip,
  the guard's window.
- **Weak still**: the handguard's and stock's widths are guesses, the gas tube has no scallop, no markings (a
  texel of the 512 map is 2 mm: the chequered panels are a tone, not a chequer), the charging handle is a straight
  pin (the real one hooks), the rail is a plain bar, the eight's lips are the five's, the folded stock passes
  through the optic mount when both are on (as the AN-94's).
- **Wired** (follow-GoM rule, each number derived in gen_post93_guns.py's comment): `gen_post93_guns.py saiga12()`
  (models_saiga12.txt, items_saiga12.txt, fixing_saiga12.txt, names), `shared/GunsOfTienPost93/SAIGA12.lua`,
  RealSingleFire.lua, Loot.lua (with the AN-94: Russian guns and mercenaries; criminals with Extend Loot Areas),
  HotBrass.lua, Tooltips.lua, icons. **As GoM's Benelli M4** (its other semi-automatic 12 gauge): damage, crits,
  hit, aiming, recoil, range, wear, sight window, real single fire at 600 rpm with no spread; 3.5 kg; sound
  188 / 54 (sound_model.py, 16.9 in). **As GoM's AKs**: the bolt swap closing on empty, the "ak_rifle" reload with
  our magazines in the off hand (`_mag_prop2` from GoM's AK-74 magazine), the AK side mount drawn as
  SAIGA12_MOUNT (clamp on the rail's front, the seat reaching forward) with every GoM optic. Its own 5 and 8
  round magazines in GoM's "12Gauge" family (so every shell, ours included) and their own Gunworks profile. Stock
  on FoldingStock, found deployed; folded costs the AKS-74U's stock stats (Hit -8, Aiming +4), the AN-94's way.
  Muzzle: `scripts/muzzle_devices.py` lists the gun in the 12 gauge family (mount, chokes, TB12 / TC12 / TF12),
  drawn from `canon` = the thread protector's rear, over it.
- **Checked**: check_refs.py (10461 references), the six tests, attachment_audit.py (every part fittable, tooltip
  lines right), fit_audit.py (optics 0-1.0 off the seat, muzzle parts 0-0.8 in, magazines 2.5 in, none flagged).
- **Not done**: a start in game, the user's model review, the Russian market gun's trigger block with the stock
  folded, a 12K-only muzzle part. Release work done with the Mk 14 (3.32.0): Workshop page preview64
  (`render_ad_guns.py saiga12`: stock out, the drum, its mount with GoM's Kobra), loot, suppressor page, changenotes.
  `render_ad_guns.py`'s `gom_part` takes the texture's name when it is not the node's: GoM 42.16 ships one
  `bipods/Bipod.png` for both bipod nodes, so the Mk 11 / Mk 14 specs failed on `Bipod_Deployed.png`.

## RSh-12, RSh-12 (2018), VKS and the STs-130 (Post-93, 2026-12-15; built and wired, branch `rsh12-vks`; models approved 2026-12-16, not played)

- **What** (user, 2026-12-15: "Let's make rsh-12 and VKS or Vykhlop"): the other two 12.7x55mm guns. No light
  machine gun fires the round (Kord / NSV are 12.7x108mm).
- **RSh-12 (2018) dropped** (user, 2026-12-15: "let's keep the old rsh12. drop the new one."): only the early RSH12
  ships. Its items, models, textures, icon, loot, names and tooltip lines are gone; `build_rsh12.py --only late` still
  builds it (code and notes below kept for the record). Trigger rounds 3-4 (user: "thicker on the upper side and
  thinner on the lower", then "it's thicker..." with a crop of the photo's trigger top): an even or tapered band
  could not match; the trigger is now an outline of the photo's own edges (`photo_edges.py rsh12 50 82 1 225 262
  --rows`; the bright front face is a gap in the mask): 4.3-4.8 mm across at H 59-67, ~2.8 at the tip, and above H 67
  the back edge flares to L 251 into the frame, where the photo is dark without a break. **Approved** (user,
  2026-12-15: "this rsh 12 trigger is approved"): an outline traced from the photo's edges is the way for such parts.
- **RSh-12 round = the ASh-12's** (PS-12 family, our existing `127x55` loads): ru.wikipedia "РШ-12": "под тот же
  патрон 12,7×55 мм, что и штурмовой автомат АШ-12"; both came out of the "Выхлоп" programme, their rounds built on
  the STs-130 case. Two spec tables (armoury-online, a TTX table in `рш_12_барабан_патроны/18.jpg`) also list
  "СЦ-130 снайперский"; not built: the cylinder reads about 75-90 mm on the photos and the STs-130 is 97 mm (my
  reading, to be settled by measuring the cylinder). MTs-569 photo (`мц_569_барабан/02.png`) shows 5-round moon
  clips of short copper-tipped rounds.
- **RSh-12 has two real versions** (photos, 2026-12-15):
  - **Early** (KBP, 2000s; serial "РШ-12 №100001"): long vented shroud with Picatinny top and bottom, fixed front
    post / V-notch rear, cylinder in a squared housing, smooth large grip. KBP placard (`рш_12_барабан_патроны/04`):
    357 x 53 x 159 mm, 2.2 kg without stock, foregrip, suppressor; with stock folded 462, open 679, with suppressor
    830. References: KBP studio side (`рш_12_револьвер_выставка/01`), expo on green felt with the placard (`.../07`),
    the cylinder crane close-up (`.../17`).
  - **Late** (Army-2018 / Kalashnikov magazine; serials "РШ №130014", sight "N 17Г011"): short frame, open-top
    cylinder window, fluted cylinder, short barrel housing with side and top Picatinny, a slotted muzzle brake, grooved
    grip, folding foregrip, red dot. References: `рш_12_армия_2018/04` (left side, yellow cloth),
    `рш_12_барабан_патроны/07` (right side in hand, sharp, 1200 px).
  - Both: 5 rounds, fires from the **bottom** chamber, cylinder swings out left (or the frame breaks open), double
    action only, exposed hammer, no safety, 6 right-hand grooves. Variants: RSh-9 (9x39), MTs-569 / MTs-570 hunting
    carbines (2020, long barrel, fixed stock: `мц_569_карабин/02-05`, `мц_569_барабан/02`: top-down views of the same
    frame and grip).
  - **Noise**: most search hits are fan renders made after Resident Evil Requiem, a silver replica on marble
    (`*/04.jpg`, `*/12.jpg` 4000 px), Tokyo Marui kit art, game screenshots. Not references.
  - Gaps: straight top, front / rear, the early version's right side.
- **VKS = VSSK "Выхлоп"**, one rifle (GRAU 6S8; ru.wikipedia "ВССК «Выхлоп»"): TsKIB SOO (Zlobin, Shchedlos),
  2002, shown Interpolitech 2005, FSB and MVD. Bullpup, **rotating bolt** (four lugs) worked by a right-side handle
  that slides straight (not a straight-pull action), 5-round detachable box, integral suppressor that comes off for
  transport, folding diopter rear and front sights, top rail for the scope, a bipod folding into the forend.
  6.5 kg (5 without suppressor and scope), 1125 mm with suppressor, 622 without, 45 x 186 mm (ru.wikipedia);
  290-295 m/s, 600 m. A VSSK table (`всск_выхлоп_интерполитех/28`) says 795 / 600 mm length and 7 kg: conflicts,
  settle on photos. All real photos show one design (IMFDB's "variants" are optics / suppressor off).
  References: Kalashnikov magazine's review, December 2018 (`kalashnikov.ru/wp-content/uploads/2018/12/Vyhlop-127-vintovka_*.jpg`,
  about 40 photos: field strip `вкс_выхлоп_выставка/21`, bolt, sights, butt, bipod, magazine, clips of rounds),
  Army expo 2048 px 3/4 (`вкс_снайперская_винтовка_12_7/06, 09, 18`, livejournal yuripasholok), plain left side on
  cloth (`vks_vykhlop_sniper_rifle/01`).
- **STs-130 loads for the VKS** (new family, 97 mm): STs-130 (standard), PT (sniper, 59 g), PT2 (solid bronze),
  VPS (AP, 76 g; 16 mm steel at 200 m), U / PU (training). Labelled photo of PT, PT2, VPS, PU:
  `всск_выхлоп_магазин/19` = `всск_выхлоп_интерполитех/23`; issued in plastic 5-round trays (`вкс_выхлоп_вид_сверху/18`, `/26`).
- **How it was built** (user: "Make the guns then"): two modelling sessions in parallel (one a gun), models,
  textures, points, sheets only; the STs-130 and all wiring in the main session. Six remodel passes each (some passes
  shared one render on the RSh-12s). Final sheets: `docs/post93_vks_preview.png` / `_passes.png`,
  `docs/post93_rsh12_preview.png` / `_passes.png`, `docs/post93_sts130_art_sheet.png`; coverage `docs/vks_coverage.md`,
  `docs/rsh12_coverage.md`.
- **STs-130** (gen_post93_ammo.py `127x55STs`, family "12.7x55mm STs-130" in Ammunition.lua, its own so neither gun
  loads the other's rounds): items `127x55STs_Bullet` (standard, `standard()`, 2 targets), `_PT` (sniper: Hit x1.15,
  crit chance x1.1), `_PT2` (solid bronze: Hit x1.1, damage x0.95, 3 targets), `_VPS` (the AP numbers: x0.85, 5
  targets); U / PU training rounds left out. Round: GoM's 7.62x51 mesh at 0.0205 (97 mm, 16 mm across; its neck is a
  stand-in, the real case is straight), Nato_Round_Base repainted (`make_sts130_art.py`: red sealant ring at the mouth
  on every round, PT2 bronze, VPS a grey sleeve under a copper point). Weight 0.06 (about 85 g: a guess). **Box of 5**
  (new size: `OpenBoxOf5Bullets` / `Place5BulletsInBox`, tag `gunsoftienpost93:ammobox5` registered in registries.lua):
  our model of the real hinged plastic case, `build_sts130_box.py` (tray of five ribbed slots with the rounds lying,
  the lid raised 25 degrees on its hinge at the tray's rim (user, 2026-12-16: "make the ammo box open just slightly and
  not nearly all the way"; it lay open flat beside the tray until then), its sticker on the lid's outside as the real
  case's (26.jpg), so the icons, which see the lid's top, show the load's stripe; sizes off 18.jpg against the 97 mm
  round, a guess within a few mm). The sticker is mapped in the closed lid's frame (`to_lid`): u along -y, its top
  towards the hinge, checked upright on make_mp7_art's renderer (the icons). Hot Brass casing
  and ammo-crafting rows as the PS-12's; four Ammo Maker types of ours (copies of its 127x55; VPS on its large AP
  bullet).
- **VKS** (`gen_post93_guns.py vks()`, `shared/GunsOfTienPost93/VKS.lua`, the SV-98's pattern): VKS_BODY (can part
  of the body, sights up), VKS_BODY_FD (both folded: `IronSights.Register`, every optic), VKS_BOLT (the right-side
  handle, GoM's bolt swap, back 120 mm: a guess), VKS_BIPOD_FOLDED / _DEPLOYED (modelled in place, Gunworks'
  FoldingBipod, the SV-98's), `127x55Magazine5_VKS` (profile "12.7x55mm VKS"). Measured on M1 = F1 (Kalashnikov's
  field-strip photo) reassembled (`vks_composite.py`), right side, 1.569 px a mm from the published 1125 mm (no rail of
  known pitch: the top rail's crossbars are 13.6 mm apart); every width 45 mm (published), grip 30, magazine 36.
  Reload GoM's FAMAS (bullpup), so the magazine's Bip01_Prop2 is GoM's FAMAS 25's moved by the meshes' centres (the
  modelling session had used the STANAG 30's: changed and rebuilt). Stats (the generator's comment): SV-98's with
  1.8-2.15, crits x4.5, Hit 55, Aiming 75, RecoilDelay 20, range 50, 6.5 kg, sound 40 / 11 (sound_model.py: 30 grains,
  own barrel, no crack, -17 dB integral) with GoM's AS VAL shot. GoM sight window: M24's. Loot: Russian rifles 6 with
  24 boxes of 5 (the same rounds as the others), merc snipers {3, 6} / {24, 40}. Grip stance GoM's SMG (FAMAS reload
  rule), RealSingleFire 600 rpm, GunLines integrated "suppressor", Hot Brass the ASh-12's place with the SV-98's
  bolt-action throw.
- **RSh-12s** (`gen_post93_guns.py rsh12()`, `shared/GunsOfTienPost93/RSh12.lua`, GoM's Rhino's pattern): RSH12 (early,
  "RSh-12 Revolver") and RSH12M ("RSh-12 (2018) Revolver": no published designation, M is ours). Nodes `<GUN>_BODY`,
  `_CYLINDER_READY` / `_FIRED` (a copy) / `_OPEN` (80 degrees out to the left about the crane pin), `_HAMMER_READY` /
  `_FIRED`, all in body space, modelled upside down as GoM's pistols (+Z the gun's bottom, +X its right). GoM's
  revolver parts (`Revolvers_Open`), GoM's revolver reload (`GoMReloads.nonMagazineProfile("revolver_reload",
  "revolver", true)` + rules "revolver"; its durations added to the main mod's GoMReloads.lua), 600 rpm, the guns and
  our `127x55MoonClip5_RSH12` (five PS-12s; Gunworks' SpeedLoader) in the "12.7x55mm" family. Rails hidden integrated
  parts (the Desert Eagle Auto's way): top = GoM's pistol sights, PRL-1 (`scope_large`), red dots; bottom = foregrips
  (exclusive with GoM's pistol lasers and lights); RSH12M's side rails GoM's rifle lights (left) and lasers (right).
  Scales: early on KBP's studio photo 1.887 px a mm from the top rail's pitch (its height squeezed x0.92 to the
  placard's 159); late on the Kalashnikov right-side photo, 3.75 px a mm from the side rail's pitch, 307 mm long and
  about 185 tall (unpublished). **Cylinders 73 (late) and about 75 mm (early): the 97 mm STs-130 cannot fit**, so both
  take the PS-12 family only. Stats on GoM's S&W 629 (the generator's comment): early 1.2-1.85, Hit 46, Aiming 55,
  recoil 22, 2.2 kg, sound 182 / 52; late 1.15-1.8, Hit 44, Aiming 48, recoil 19 (brake), 2.0 kg (a guess), sound
  204 / 58; crits x5, 2 targets. Loot: Russian rifles 6 (with the APS's lore), imported pistols when Extend Loot Areas.
- **Guesses, named**: VKS every width but the published 45, the bipod's size and splay, bolt travel, the lever ahead of
  the guard; RSh-12s every width (no top, front or rear photo, no right side of the early one), the early housing's
  section, crane and hammer pins, the moon clip's size; the RSH12M's barrel (about 100 mm) and weight; both rounds'
  weights (STs-130 0.06).
- **Weak spots fixed** (2026-12-16, user: "fix weak spots"; `build_vks.py` pass 7, sheets redone): the top cover
  is a plate a side 1 mm proud of the lower (its lower edge a real step at H 103.5; on the right only a strip over the
  port, whose plate sits as proud), a raised band along the lower's top (H 99.5, was a painted line), the handle's
  slot cut 3.5 mm (was paint), screw heads with slots (receiver L 272 / 352, cover L 420 left only / 585; M1, expo),
  the pad's rear ribs as ridges (gap_scan.py reports the notches between them on the silhouette: intended), the
  magazine lighter (84) with both side panels sunk 0.8 mm (cut in the body alone: a cut of the joined parts merged
  the floor plate's overlap and failed sg.cut's volume check). The handle was always modelled (small, at the slot's
  front). The VKS icon kept its camera: it is no thinner than GoM's SVD / AS Val icons. The moon clip icon's cases
  rendered dark olive (hue 60-70, value 0.2-0.3): `make_rsh12_icon.py brass()` recolours them in the icon only (the
  approved model's texture untouched).
- **Stock and cans, decided** (user, 2026-12-16: "let's add it then. add the suppressor as well. DO the same for VKS
  if there's any"; then picked from three questions): no photo of KBP's own RSh-12 stock or "tactical suppressor"
  exists (sweeps `рш_12_с_прикладом`, `рш_12_глушитель`, `rsh_12_revolver_stock_suppressor`,
  `рш_12_приклад_глушитель_кбп`: only CGI, Tarkov-style renders and airsoft; IMFDB: only the 2014 placard lists
  them). **Stock = the MTs-569's real skeleton stock** on the grip's base (the carbine built on the same frame family,
  same slotted plate under the grip), sized so the gun reaches the placard's 679 mm, fixed (the MTs stock does not
  fold, so the placard's folded 462 is not modelled). **Cans = both of the ASh-12's** (compact and long, on the
  12.7x55mm mount; my reading: the placard's 830 - 679 = 151 mm past the muzzle fits the compact one). **VKS can
  detachable** ("Detachable, may spawn without"): the approved can model split off as its own part; the gun without
  it ends at the handguard (622 mm), found guns lack it now and then. The VKS has no other accessory (bullpup stock).
  VKS photo sweeps for the gun without its can (`вкс_выхлоп_без_глушителя`, `всск_выхлоп_глушитель_снят`,
  `vks_vykhlop_suppressor_removed`): only field strips (F1, Kalashnikov's 07 / 19), a Silverback airsoft replica
  taken apart at a show (`vks_vykhlop_suppressor_removed/01-03`, not a reference), CGI, car exhausts.
- **Built 2026-12-16** (sheets `docs/post93_rsh12_stock.png`, `docs/post93_vks_can.png`; not reviewed, not played):
  - **RSH12_Stock** (`build_rsh12.py --only stock`: `GunsOfTienPost93_RSh12_stock.fbx`, `RSh12_Stock.png` 512; icon by
    `make_rsh12_icon.py`): measured on `search/mts_569_carbine/02.jpg` (right side, flat) at 1.350 px a mm from the
    handguard's side rail (FFT 13.50 px a pitch), read on 6x grids (`references/rsh12/grids/stock_g_*.png`): arm 16 mm
    tall out of the grip's base, its bend, the lower bar with four slots, the diagonal strut, top bar, inner and rear
    posts, the two windows, butt plate, comb on two posts, the comb's knob and the stud on the right. Against the photo
    at its own scale every bar lands within about 2 mm. Sized to the placard's 679 by lengthening only the arm's
    straight run 28.5 mm (the real stock reaches 298.5 mm behind its grip, the RSh-12 needs 327). Drawn about a new
    `stock` point (the arm's bottom where it leaves the grip's rear edge, L 352 / H -13), upside down as the gun.
    Guesses: every width (arm 22, frame 18, comb 36, plate 40), the 22 mm inside the grip, the lug under the comb
    (the photo's comb underside reads ambiguously), the floor pose (`world`). GoM's commonest shoulder stock numbers
    (Hit +8, Aiming Time -4), 0.6 kg, screwdriver; found guns 5 %, GoM's Russian attachment spawner.
  - **No magnified scopes, stock or not** (user, 2026-12-16: "No. no big scopes on a pistol"): the top rail keeps
    GoM's pistol sights, its PRL-1 and the red dots only.
  - **RSh-12 cans**: the ASh-12's mount and both cans list RSH12 in MountOn (`ash12()`); the gun's `canon` moved from
    the crown to 4 mm ahead of it (9 ahead of the shroud's face) so the compact can's 9 mm shoulder cone stands clear
    of the narrow shroud; the long can's flat rear then shows 8 mm of the mount's collar. The cans keep the ASh-12's
    damage rule; their sound on the RSh-12 is a little louder than on the ASh-12 (user, 2026-12-16: "maybe a little
    bit louder. just a little bit"): 38 / 10 compact, 28 / 8 long (ASh-12 30 / 8, 22 / 6), a per-gun modifier in
    ASH12.lua's `can()`. Brake not offered. The long can's top (r 44) stands about level with the front sight's tip.
  - **VKS_Suppressor** (`build_vks.py`, node in the gun's FBX and texture): the approved can split off, plus its real
    neck (F1: 62 mm, 26 across, a step midway), drawn about the new `canon` (the handguard's face on the bore). The
    body ends at a plate 0.6 mm proud with a 28 mm socket (the handguard's own front wall closes it 1.2 mm in: painted
    dark with the crown's bore): a guess, no photo shows the gun without its can. Gun bare 2.0-2.4, 131 / 37, the
    ASh-12's JS14Shoot at gain 2.0, hunting rifle flash, 5.0 kg; the can 40 / 11 (the integral can's; 34 / 9 tried
    and dropped, user 2026-12-16: "keep the old one we had. it's more accurate"), x0.9, GoM's can shot, no flash,
    1.0 kg (a guess), worn as the ASh-12's long can; found guns 75 %, GoM's Russian attachment spawner. The gun's
    icon keeps the can (most found guns carry it). Tooltips: "Compatible with VKS Suppressor" on the gun (RULES), the
    can's own lines in Post-93's Tooltips.lua.
  - Checked: check_refs (11657), every test (one_gun_pool runs again: `scripts/loot/audit.lua` takes the repo root
    from its own path), attachment_audit, fit_audit (cans 9.4 in on the RSh-12 as their necks, stock 7.0 in, VKS can
    1.6), gap_scan on the stock and VKS side renders (no new spots: the stock's are its slots and the open space under
    the comb).
- **Release work for 3.35.0** (2026-12-16, user: "prepare this for release"; after the review, nothing played): see
  TODO "Release work for 3.35.0". Workshop page preview69 (gun_pair: the VKS with can, PSO-1 and bipod down; the
  RSh-12 with the stock, the compact can, an EXPS3 and a Stub foregrip). Release text: the RSh-12 dated "2000s" (KBP
  shows no year; the 2014 placard is the earliest dated record found).
- **Weak still** (the modelling sessions' own lists): the VKS handle's lip crude; RSh-12 textures plain,
  the early housing shows no chambers, the late frame's right side bare, the early rear sight a block. Not built:
  KBP's stock, foregrip and suppressor for the RSh-12 (the foregrip is any GoM one on the bottom rail).
- **Checked**: check_refs.py (11719 references), the tests (`one_gun_pool_test.py` cannot run on this PC:
  `scripts/loot/audit.lua` opens a hard-coded `C:/Users/Chen/...` path), attachment_audit.py (both RSh-12s and the
  VKS: every part and tooltip line as intended), fit_audit.py. Not played.
- **fit_audit.py findings fixed in the generator** (2026-12-15): the VKS's optics floated 0.6-1.3 x 0.001 over its rail
  (`scope` 1 lower: now 0-0.7 in). On the RSh-12s GoM's **pistol** parts (PL-4, PM-2, PS-1, PRL-1, pistol lasers and
  lights) stood upside down: they are modelled for GoM's upside-down pistols and hang on points with no turn (its
  S&W 629's), while red dots and foregrips (rifle parts) need the half turn the modelling session gave every point.
  Now `scope_pistol`, `scope_large` and `underbarrel` have no turn and sit 5.5 x 0.001 over the top rail's face /
  under the bottom rail's (RSH12_SIGHT_OVER / RSH12_UNDER): 0.1-5.2 in, two parts 3.1-3.6 deeper than on GoM's guns
  (their feet differ), none floating. The 2018 gun's side-rail laser beams start 22-24 x 0.001 off the frame (rifles
  about 10): not looked at in game.
- **Rework after the user's photo-vs-model review** (2026-12-15: "fix the trigger guards and the cylinder housing. VKS
  has some weird bipod going on"; sheets `docs/post93_rsh12_vs_real.png`, `docs/post93_vks_vs_real.png`):
  - **Trigger guards** (both RSh-12s) were thin round wires hanging low: now flat steel bands with a cut opening read
    at 8-16 px a mm (early 6.8 mm wide with a 9.2 mm bottom, front leg into the frame ahead of the trigger, rear into
    the grip; late a slimmer 3.5-4 mm loop, bottom sloping down to the rear as the flat right-side photo shows), the
    frames' bottoms raised to meet them, triggers re-drawn as crescents sitting inside.
  - **Second rework** (user: "trigger and trigger guard of rsh 12 is terrible": the first rework's guards were
    polygonal, with lugs and steps, and broke into pieces in 3/4; the triggers thick hooks): centre lines traced off
    the photos by dark runs per row and column at 4x (brightness / colour tests per photo, `build_rsh12.py` holds
    them), Catmull-Rom smoothed and swept at an even width (`sg.ribbon`, edges bevelled), one connected part each,
    ends 2 mm into frame and grip; iterated with the photo's outline in red over the render until within about
    0.5 mm. Early guard a 2.6 mm band (the "spur" at the frame was the front leg sweeping forward into it),
    trigger a 2.8 -> 1.9 mm blade; late guard a 4.0 mm band with its pin head, trigger a 2.2 mm blade (its tip
    placed by eye: lost in the photo's highlights). Widths across the gun guesses: guard 6, trigger 5 mm. Sheet
    `docs/post93_rsh12_triggers.png` (photo | ours | ours + the photo's outline | 3/4).
  - **Early cylinder housing**: a lofted octagon-like block (top flat 24, bevels to the axis, upright sides, bottom
    chamfer), rib, side screws, front end plate, crane yoke and the axis rod with its knob low on the left, five
    chambers cut in both end faces, the barrel showing between frame bar and ejector rod. **It swings out with the
    cylinder** (a sleeve on the crane, 80 degrees left about x 16, H 88): a guess with a reason (gap lines at both
    ends and a closed left face; no photo of the early gun open). If it should stay on the frame, it moves into
    `_BODY` and the cylinder would pass through the left wall. Kept (user, 2026-12-15, shown
    `docs/post93_rsh12_open.png` and asked "keep it swinging out, or move it onto the frame?": "yes"). That sheet was first shown unflipped (mirrored, cylinder seemingly out to the
    right); the user: "Rsh-12 cyliner goes to the left. just double checked." The model already swings left (+X =
    the gun's left); the sheet was redone flipped. **RSh-12 model approved** (user, 2026-12-16: "this rsh 12 is
    approved", after the smoothing pass, on the flipped preview / vs_real / open sheets).
  - **Smoothing pass** (user, 2026-12-16: "Rsh-12 looks blocky. ... smoothen it out"; sheet
    `docs/post93_rsh12_smooth.png`): the hard look came from 1-step bevels (two 45 degree facets, both past
    build_mp7's 35 degree sharp angle) and square outline corners. Shroud, frame, strap, front post and recoil shield
    now bevel 2-3.5 mm in 4 steps; `fillet()` rounds their exposed outline corners and the housing section's eight
    edges (3 mm); sights and hammer 3 steps. Corners where a part meets another stay sharp (rounding them opened
    hairline notches at the muzzle face, the rear sight and the frame's step behind the bottom rail, which now starts
    at L 10.5 behind the rounded front corner). gap_scan spots identical to before. Guard and trigger untouched.
  - **VKS bipod** (was a long thin column with stubby legs): measured on B1 (`вкс_выхлоп_выставка/30.jpg`, the bipod
    alone from the muzzle, 2.155 px a mm from the 45 mm handguard) and D1 (Lazarev's side photo): clamp wings 56 mm
    overall round the handguard's front with a knob on the gun's left, a 44 mm column of two flat bars (D1's, as
    mounted; B1 shows it extended to 86), a 22 mm hub, two 152 mm holed flat legs (8 holes) splayed 31 degrees each
    side with bent-out feet, the whole leaning 6 degrees back (a guess from /06, /09); folded, the legs lie side by
    side under the handguard, their holes half hidden as F1's scallops. No point moved; fit_audit unchanged.

## FN F2000 family and SIG M17 / M18 (Post-93, 2026-12-19; built and wired, then three remodel passes, branch `f2000-m17`, not reviewed, not played)

User, 2026-12-19: "Let's do FN2000, M17 and M18"; F2000 standard + Tactical + a launcher gun on one body; "F2000 can
have a bayonet attached"; pistols coyote, magazines 17 + 21 + 23; then "model it pls?" and "pls do end to end. script
it if you must. ii will review later." So the working rules' passes (edges script, one weakness class a pass,
gap_scan / openings, trigger overlay, show once) were **skipped on request**: everything here is a first pass, and
TODO.md lists what the review has to settle. Do not read these models as approved.

- **Guns**: `F2000` (1.6x sight under its cover = hidden part `F2000_Integrated_Scope`, GoM's Aimpoint numbers, the
  AUG A1's way; no other optic), `F2000TAC` (integral `F2000TAC_Integrated_Rail_Up`, GoM's optics, flip-up sights:
  `F2000TAC_FD` through `IronSights.Register`; GoM's optional Picatinny_Rail_Left / _Right since 2026-12-19, user:
  "the tactical then takes picatinny rails as a part": drawn as short sections `F2000TAC_RAIL_LEFT / _RIGHT` on the
  handguard at L 165, base sunk 2 mm and as thick as the curve's bulge (`side_rail_fit`), GoM's lights left and
  lasers right at the MDRx's relations, `Rails.Register`; `render_f2000_m17.py ... F2000TAC rails`), `F2000GL` (hidden `F2000GL_LG1_Integrated`, PartType Underbarrel,
  swapped by Gunworks for the weapon `F2000GL_LG1`: the Groza-1 with GP-25's way, GoM's 40mm family and M203
  reload); `M17`, `M18` (GoM's pistol way: body + slide, magazines `9x19Magazine17 / 21 / 23_M17` in the gun's
  space, profile "9x19mm M17" for both).
- **Files**: `scripts/post93/build_f2000.py` (three FBX + 256 atlases + `f2000*_points.json`), `build_m17.py` (two
  FBX, `GunsOfTienPost93_M17_magazines.fbx`, `m17 / m18_points.json`), `gen_f2000_m17.py` (items, models, fixing,
  names; `gen_post93_guns.py` calls `run()` before its `translations()`; also writes
  `items_f2000_fixedbayonet.txt` = `GunsOfTien.FixedBayonet_F2000 / _F2000TAC` from the main mod's fallback item's
  block), `make_f2000_m17_icons.py`, `render_f2000_m17.py OUT GUN [fd] [nomag] [OPTIC | mag21 | mag23]` (its
  `<gun>_photo` view is `photo_overlay.py`'s window). Lua: `shared/GunsOfTienPost93/F2000.lua`, `M17.lua`; lines
  added to GripStances.lua, RealSingleFire.lua, server Loot.lua (kits `f2000` in GoM's army rifle spawners and import
  rifles, `m17` in `Zombie_Army_Handgun_Spawner` and import pistols) and HotBrass.lua, client Tooltips.lua, and the
  main mod's GunLines.lua (`INTEGRATED`: "1.6x sight").
  Rebuild: both builders, `gen_post93_guns.py`, the icon script, `check_refs.py`, the tests.
- **F2000 frame**: L back from the F2000's muzzle tip, H up from the butt's toe, bore H 145, origin (352, 100) = the
  thumbhole's top front corner. Read on `photo_grid.py` tiles of an FS2000 lying flat (docs/f2000_coverage.md "What
  the first pass used"): 5.24 px a mm, scale carried over from the Commons F2000 S cutout (688 mm = 2609 px; body
  604 mm butt to nose; nose 83.6 mm behind the muzzle). Body = slabs (stock 25, upper 21, grip frame 15, handguard
  24, cover 17 half widths: all guesses). `F2000_BOLT` is the forward ejection chute's door (the gun shows no bolt):
  `bolt_fired` moves it 3 mm out of the right side. `F2000_HANDLE` on the left, back 110 mm only while racked.
  `magazine` = GoM's STANAG lips 62 mm up the well. `bayonet` = GoM's knives' pommel point 91 mm behind the muzzle
  and 31.5 under the bore: the grip ends at the handguard's nose, hung from the lug, the guard 10-17 mm ahead of the
  muzzle, as FN's knife sits in both photos (B1). Until 2026-12-22 it was at 136 (ring on the flash hider, as GoM's
  M4A1), with the grips 12-17 mm inside the nose (user on 2026-12-19: "it looks fine for now"; 2026-12-22: "fix the
  found problems"). fit_audit: no bayonet flagged. preview70 re-rendered; rebuild of the FBX not needed (a point only).
- **Release work for 3.37.0** (2026-12-20, user: "prepare for release."; nothing played): the AR-57s, P50, Banshee
  Mk57s and the Five-seveN drum; see TODO "AR-57 family". Workshop pages preview72 (four_guns at the HK416's view and
  scale: `render_ad_guns.py ar57 ar57ultc banshee5 banshee8`, helpers `ar57()` / `banshee()`, GoM's M4A1 texture) and
  preview73 (gun_pair at the P90's view: `p50`, `fiveseven_drum`), then `make_workshop_art.py --renders <dir>
  preview72 preview73`. Not yet on the Steam page. `render_p50_mk57.py` prints PX_PER_MM for gap_scan.py.
- **Release work for 3.36.0** (2026-12-19, user: "prepare for release!"; nothing played): see TODO. Workshop pages
  preview70 (four_guns: the F2000 bare, with GoM's M9, the Tactical with side rails / EXPS3 / SR-7 / LRX-7, the LG1
  gun) and preview71 (gun_pair: the M17 with the slim 9mm mount and GoM's Shh9, the M18 with the 21). The M17 / M18
  take the AWC Mk9 too (M17.lua PARTS, gen_f2000_m17.py line), as GoM's 9mm pistols do.
- **LG1 ladder sight** (2026-12-19, user: "why don't we have that?", then "Both"): Wikipedia gives the LG1 "a basic
  flip-up ladder sight" and an FCS (Noptel's laser rangefinder unit). The leaf, raised, read off FN's own picture of
  the gun (`search/fn_f2000_fcs_fire_control_system_grenade_launcher/13.jpg`, 1.214 px a mm): `GL_LEAF` /
  `build_leaf`, joined into `F2000GL_BODY_LG`, the launcher weapon `F2000GL_LG1`'s body (Gunworks draws the
  launcher item's own model while it is selected), as the A-91M 54's `_BODY_GL`; the rifle's body has none (folded
  state unseen, no room on the bracket). The FCS was not modelled: every photo shows the same cover outside.
  `render_f2000_m17.py F2000GL lg` draws the launcher body.
- **M17 frame**: L back from the M17's muzzle, H up from the 17's base, origin (193.5, 78) = 11 mm behind the back
  strap's deepest point (pass 3: read on the M18's level photo, see below; the pass 1 `T(L)` front squeeze is gone). Magazines' `Bip01_Prop2` from GoM's Glock 17
  magazine (`kit.bip01_prop2`). Both guns are in `muzzle_devices.TURNED` (pistol-held) but in no muzzle family yet.
- **Remodel pass 1, cross-sections** (2026-12-19; user on the first sheets: "those look horrible"): the slab bodies
  were the fault. The F2000's shell is now `build_shell()`: stations along L, each a superellipse between `TOP(L)`
  and `BOT(L)` of half width `WIDTH(L)` and exponent `POWER(L)`, a doubled L = a step; `half_width(gun, L, H)` says
  where a part on its side sits (door, handle, button). `f2000_edges.py` prints photo against render tops (bottoms
  do not read: the table's shadow). Pistols: `build_grip()` lofts the grip up its height, the slide is two `"y"`
  prisms (`Builder.prism("y", ...)` takes (x, z) profiles). Lesson for the next organic gun: start from sections, not
  from `kit.slab`.
- **Remodel passes 2-3** (2026-12-19; "vanilla F2000 needs the hole inside the scope", "continue until you don't find
  anymore what's wrong"): the cover's sight tunnel is an exact boolean (`boolean_into`, `TUNNEL`; MGP photo for the
  front hole, the 3840 px rear shot for the eyepiece); the handguard is its own loft (`HG_*`) and the receiver's
  underside (`BOT_UP`) runs above it; the side rib is geometry (`build_rib`); the LG1 is re-read on G1 at 0.994 px a
  mm (axis H 86, r 26.5, muzzle L -43, `GL_SHROUD`, `GL_BRACKET`, `GL_GUARD`). **Loft caps must face away from their
  neighbouring ring** (`cap()`): the first lofts wound them against the sides, so renders with back-face culling
  showed the F2000's nose and the slides' fronts open (the game draws `cullFace = None`, which hid it). A slab hole
  needs a band of at least twice the bevel round it, or the curve fill closes it (the M17's guard). Pistols:
  `build_m17.py` is now in the M17's frame with one frame / grip / tang for both guns, read on the level M18 photo
  (`references/m17/search/sig_sauer_m18_pistol_left_side/10.jpg`, 9.361 px a mm, muzzle LEFT: `photo_overlay.py ...
  43 1457 9.361 ... --bore 0`, no `--flip`, no `--mirror`); the M18 is that with its slide from L 20.3 (`CUT`, no
  nose). `render_f2000_m17.py` takes `bay:M9` (GoM's knife at `bayonet`) and `mag21` / `mag23`; WINDOW has F2000,
  F2000GL, M17, M18. Tools: `scripts/post93/f2000_edges.py` (photo vs render tops).
- **Pass 4** (2026-12-19; user: Tactical sights bad, sight holes round, trigger needs work): `build_sights()` (the
  Tactical's FN-style sights, returning flip_sights.fold's spec), `TUNNEL_TALL` 1.0, `TRIGGER` + `TRIGGER_SLOT` (the
  military F2000's curved blade; the FS2000's grey block trigger is the civilian one: don't use O1 for it),
  `SELECTOR` ribbed lever. `render_f2000_m17.py` F2000TAC adds `st_*` sight close-ups.
- **Pass 5** (2026-12-19): **the trigger is the user's decision: the broad grey sliding block (P90-like), as on T2 and
  O1, on every F2000**; don't swap in the Slovenian rifles' thin slotted blade again. `TRIGGER` (half `TRIGGER_W`),
  `SELECTOR` = a disc (lathe on z) under it, `GUARD`'s two-lobed top, the eyepiece tube (cut by its own boolean: a
  solid overlapping the cover inside one mesh makes the exact boolean return nothing, the cover vanished).
  The user checks changes on a photo-beside-model sheet at the photo's angle (`docs/f2000_photo_compare.jpg`):
  make one for any area they comment on. `fn_f2000_trigger_guard_grip_close_up/24.jpg` and `/11.jpg` (green turf)
  may be an airsoft replica: don't measure on them.
- **M18 is `HolsterSmall`** (user, 2026-12-19: "M18 can fit ankle holster"), the M17 stays `Holster`; GunLines.RULES
  says so on the M18.
- **M17 / M18 muzzle parts** (user, 2026-12-19: "how about flash hider and compensator and muzzle break?"): both in
  muzzle_devices.py NINE_GUNS, so the TS-9 can, TB-9 brake, TC-9 compensator (turned twin) and TF-9 hider fit on
  GoM's pistol mount, beside GoM's M&P / Shh9 (M17.lua). No Clark (an 1980s race part). The F2000s already had all
  three kinds through GoM's AR parts (LR2, LX, Trix42; F2000.lua). Fit audit: none reported on the five guns.
- **Bayonets block muzzle devices, ours too** (2026-12-19; user: "however GoM does it, we need to do the same"):
  GoM's `Registries/Bayonets.lua` makes its five bayonets exclusive with its five devices, PBS-1 and M203 (Gunworks'
  `Bayonet.SetExclusives`: no bayonet over a device), `UpgradeExclusives.lua` only the M9 / M5 / K98 the other way
  (so the M1905 / M1 blocked one way only; user, 2026-12-19: "Drop the one-way block": every pair only one registry
  holds is dropped, the M1905 / M1 take any device and the M203 either way). By kind, not shape (its LX / Trix42 clear the M9 by 1-1.5 mm on the M4A1
  and are blocked). A mesh check of every bayonet x device on the 18 bayonet guns found ours touching the knife as
  GoM's do, so `MuzzleFamilies.lua` registers every `MuzzleDevicesTable` part but the chokes (25-36 mm clear),
  plus the SOCOM762-RC, both ways for the K98 / M5 / M9.
- **Muzzle audits clean again** (user, 2026-12-19: "for other problems, let's solve these"): 971 fit cases, 0
  reported; attachment audit 0 issues. Fixed: GoM's 9mm pistols drew the old 9mm mount as GoM's full sleeve
  (Suppressors.lua's lines load after MuzzleFamilies.lua's slim ones and won), hiding the 9mm brake, compensator
  and hider whole: now slim there too. The Colt 635 and M3 draw a mount their MountOn never listed, so the table's
  parts could not fit (Colt635.lua / M3.lua append GoM's 9mm / .45 mount); the Colt 635 then hid the parts in its
  own moderator, so it has its own family `635` (26 mm, rifle lengths; meshes `*_635`). ACCEPTED after renders:
  the MP5s' three-lug adapter collar (39-47% clear) and the M7 / M8 / M250A1 (gun parts beside the bore). Not
  played. GoM's FAMAS (FAMAS.fbx of 2026-12-01) is shrunk 0.936 about its origin
  to its AK-47's scale with every point left at the old size; GoMAttachments.lua `RESCALED` moves all ten points to
  0.936 x GoM's (muzzle at the bore's front, so out of MuzzlePoints.lua), the snapshot is updated; drop them when
  gom_drift.py reports GoM's points moved.
- **Pistol renders come out mirrored** (found 2026-12-19): `render_f2000_m17.py`'s `place()` shows a pistol's ejection
  port on its left. GoM's P226 through the same path does too, so the game is right and only the picture is
  flipped: flip pistol renders (`ImageOps.mirror`; a 3/4 view = render with the direction's x negated, then flip)
  before putting them beside a photo (`tmp/cmp_m17.py`, `tmp/cmp_m17_sheet.py` -> `docs/m17_photo_compare.jpg`).
  M17 / M18 atlases are 512 (256 lost the serrations; the PPK's is 512 too). Read a small curved part (the
  beavertail) on a 15 px a mm crop beside the render at the same window, not on the 5 mm grid: two grid reads of it
  were 2-4 mm off.
- **Stats** (first numbers, `gen_f2000_m17.py`'s docstring): F2000 1.0-1.7, Hit 44, Aiming Time 42, RecoilDelay 14,
  range 48, 850 rpm, sound 188 / 54 (sound_model's formula for 15.75 in); M17 0.5-1.0, Hit 53, Aiming 19, 112 / 32;
  M18 0.45-0.95, Hit 52, Aiming 17, range 18, 119 / 34; LG1 = GoM's M203_Weapon.
- **Checks run 2026-12-19**: check_refs 0 errors (12152 references), all 13 tests pass (one_gun_pool lists the five
  guns), attachment_audit no ISSUE on them, fit_audit only the bayonets. Not run: a game start.
- Searching photos: `image_search.py`'s folder names are the query words, not what a photo shows: of the pistols'
  "right side" folders most hits are left sides (ejection port = right). Check by eye before writing a coverage row.

## AR-57 family (Post-93, 2026-12-20; built and wired in one sitting, branch `ar57`; both models approved by the user that day, not played)

**Models approved** (user, 2026-12-20, on `docs/review_ar57.jpg`: "this honestly looks good"): the weak spots listed
below (faint side windows / slots, the plain right side, the ULT's square handguard step, plain brakes) are optional;
don't remodel unasked. **How the user wants a review sheet** (the same day, on a sheet of small dark renders beside
thin photo strips: "what the hell should i review? I'm not seeing the proper pics"): each measuring photo with the
model **directly under it, the same window at the same scale**, the render's shadows lifted (these guns are
near-black: nothing shows otherwise), then large 3/4 views; few panels. `scripts/post93/ar57_review.py` does it
(`model_window`, `lift`): copy it for the next gun.

User, 2026-12-20: "let's make a new gun. AR-57 is an interesting gun but it does add a usage to 5.7 ammunition."
Four questions answered the same day: **both uppers** ("Both, but the ULT M-LOK needs an aftermarket handguard like
our PS90": read as the PS90's way, hidden integral rail parts on an M-LOK handguard with no rails drawn; not
confirmed), **both barrels**, **Auto + Single**, **empty magazine well**. Four guns were built and shown
(`docs/ar57_pass0.jpg`); the user on that sheet: **"Drop AR57C and AR57ULT"** and "why are there no iron sights?".
So **two guns**: `AR57` "AR-57 PDW" (original upper, 12 in) and `AR57ULTC` "AR-57 ULT Carbine" (ULT, 16 in); the
other two's files, items, names and registrations were removed (never uploaded). Don't re-offer them.

- **Flip-up sights** (the user's question, 2026-12-20; the rule "Flip-up iron sights fold down under ANY optic"): the
  upper ships with bare rails, the front riser's short rail being there for a front sight; the LE AR57 PDW's and
  owners' photos show a folding pair. `build_ar57.py` `SIGHTS` / `add_sights`: a generic pair (no named make: a
  guess), front post between two wings on the riser's rail, aperture plate at the rear rail's end, line of sight 30
  mm over the rear rail (clear of the magazine). Two bodies, `<GUN>_BODY` (up) and `<GUN>_BODY_FD` (**folded**: the rear a 3 mm
  block, the front's leaf lying back. User, 2026-12-20: "when there is sight or scope, iron sight should be gone" was
  first built as no sights at all on that body; then "we can do the folding sights on AR-57. if they're foldable, let
  it fold": "gone" = folded out of the way, as on every other flip-up gun. Don't strip sights off an `_FD` body), models `<GUN>` / `<GUN>_FD`, `IronSights.Register(gun)` in AR57.lua,
  both guns in tests/iron_sights_test.py (18 guns). fit_audit with the sights up: every optic within GoM's ranges.
  render_ar57.py draws `_FD` with `fd` or any optic. Sheet `docs/ar57_pass1.jpg`. They read thin at game size: the
  first thing to thicken if the user says so (the F2000 Tactical's first pair got "iron sights ... is bad").

- **What it is**: a 5.7x28mm blowback upper for AR-15 lowers (Rhineland Arms 2008, then AR57 LLC / 57Center; Panzer
  Arms' ULT later), the P90's magazine lying on top, cases out through the magazine well. Post-93.
- **Model** (`scripts/post93/build_ar57.py`, one file for the four): GoM's **M4A1** stripped to its lower (lower
  receiver, A2 grip, trigger, buffer tube; `M4A1_STOCK` kept as `<GUN>_STOCK`), exactly the measuring photo's lower.
  `strip_lower` drops every island over the deck (z >= 22.5 ahead of the buffer tube), the open dust cover and the
  barrel group. Everything else is drawn in the photo's (L, H) frame by `Kit` (L back from the 12 in brake's tip, bore
  H 100) with build_mk11's `prism` / `rail`, build_sr25's lathes and build_hk416's `loft`.
- **GoM's lower is 5.7 % long**: its pins are 171.1 mm apart against the real 161.9. `Y(L)` maps real mm ahead of
  the pivot pin and stretches 1.0568 behind it, so the upper sits on GoM's pins and the magazine (real size, shared
  with the P90s) still fits its tray. Rails keep the true 10 mm pitch (the rear rail has a crossbar more than the
  photo's). `ar57_edges.py` resamples the world render into the photo's frame for photo_edges.py / photo_overlay.py.
- **Frame facts** (photo O1, `photo_edges.py` "ar57": 1.961 px a mm, x0 22, bore row 324): pivot pin L 347.8,
  takedown 509.7, handguard L 75-323, tray floor H 115.6 (our magazine is 24.1 thick against the photo's 19.5: sunk
  4.4 so its top is level with the rail's, H 139.7), magazine front L 133.6, rear rail L 407-548, side rails H
  96-117 with five oval windows, six more ovals on the slanting flank, bottom rail faces H 71.8, the front riser's
  rail 2 mm over the rear one. ULT (photo U1, 3.454 px a mm): rails at H 136, slim
  handguard (ridge at H 104.5, 24 mm flat bottom at H 79), slots H 107-113 and 93-99, a short rail under the nose (ours sits on the front M-LOK slot, L 177-215, since 2026-12-24, for the left hand),
  thin barrel r 7.3, brake tip L -84. (The dropped 16 in original had GoM's birdcage, tip L -96.6 from photo O2.)
- **Paint**: the guns keep GoM's M4A1 texture. `flat_patch` picks the most even, least coloured 8 px block as bright
  as the lower's mean texel (`sr.uv_patch` landed on a shadow of the busy 256 px atlas: the upper came out as dark as
  the window patch); rail spines 0.6 of it (`groove`) so the slots read from the side; `DARK` for windows and holes.
  render_ar57.py sets roughness 1: with Workbench's default shine black patches rendered grey.
- **Nodes**: `<GUN>_BODY`, `_BOLT` (a block over the magazine well, GoM's Bolt swap), `_HANDLE` (right-side knob and
  paddle on the original, a knob on top of the ULT; `handle_back` 50 mm, a guess), `_STOCK`.
- **Points**: `magazine` = the tray's front (the model lies back from its origin), `scope` over the rear rail (L 470),
  `canon` at the step of the original's brake (L 34: at its rear the brake hid our 5.7 muzzle parts whole,
  muzzle_fit_audit) and at the ULT's brake's rear, `foregrip` / `bipod` under the bottom rail (ULT:
  its short rail at L 196, no bipod), `light_left` / `laser_right` 1.2 mm inside the side rails' faces (fit_audit), GoM's
  `bolt_fired` / `world` / `stock_folded`.
- **gap_scan findings fixed**: the upper's underside is at GoM's own upper's depth (`RECV_BOT` H 80.5, not the
  photo's seam at 85-87: slits over both pins), the tail runs on into the buffer ring, the bottom block reaches the
  lower's front. Named real openings: under the rail's rear overhang (photo O1 shows it), rail slots, the magazine
  model's own end caps.
- **Wiring**: `gen_ar57.py` (called by gen_post93_guns.py after gen_f2000_m17; models_ar57.txt, items_ar57.txt,
  fixing_ar57.txt, names), `shared/GunsOfTienPost93/AR57.lua` (the PS90's registrations in a loop over the two +
  the HK416's FoldingStock; bipods on the original only), lines in Tooltips.lua, GripStances.lua (GoM's
  SMG stance until 2026-12-24), HotBrass.lua (the PS90's values: down through the well), Loot.lua (kit `ar57`, one of the two:
  import rifles, the JS-14 replacement list, survivalists), the main mod's GunLines.lua `MLOK` (the ULT's Down / Left
  / Right), `P90_FAMILY` in gen_scripts.py (the magazine's MountOn), the SP90's and mount's MountOn, family "57" in
  muzzle_devices.py. Icons: `make_ar57_icons.py` (the SCARs' rifle camera). Reload: GoM's "famas_rifle" (the PS90's;
  no top-loading reload in GoM).
- **Stats** (first numbers, gen_ar57.py's docstring): the round by barrel as the P90 family's (the ULT's 16 in = the
  PS90's 1.1-1.7 / range 40 / 104-30; the original's 12 in between the TR and that: 1.0-1.6 / 34 / 114-33), handling
  beside the HK416 (Hit 53 / 54, Aiming Time 16 / 17, RecoilDelay 11), weights 3.1 / 3.0 (neither sourced: the
  complete 16 in original rifle is 3.4 kg), 900 rpm
  (the P90's; no published rate found), the PS90's spread.
- **Checks run 2026-12-20** (again after the cut to two guns and the sights): check_refs clean (12446 references),
  13 of 13 tests (one_gun_pool lists 156 guns), attachment_audit as intended, muzzle fit 983 cases 0 hidden,
  fit_audit within GoM's ranges. Not run: a
  game start. Review sheet `docs/ar57_pass0.jpg`, coverage `docs/ar57_coverage.md`.
- **Known weak** (said to the user at hand-over): every width (no top view); the original's right side is plain
  (photo O3's rounded bulge, scallop and logo are not modelled; the left strap is); the 12 in brake's ports and the
  ULT's left side are by eye; the sights are a generic pair; the magazine's feed end is the P90 model's square box where the real one is a round
  tower; side detail is flat paint on one grey.
- Searching: Bing's "left side" / "right side" folders hold both; the original and the ULT come mixed under every
  query. A photo's side is told by the charging handle's slot (right) and the strap with three screws (left).

## KelTec P50, CMMG Banshee Mk57 5in / 8in, ProMag's 55-round Five-seveN drum (Post-93, 2026-12-20; built and wired in one sitting, branch `ar57`; the Banshees' model approved by the user that day, the P50 and the drum not reviewed; not played)

**Banshee Mk57 model approved** (user, 2026-12-20, after the stock was rounded: "the mk57 looks good already"): the
skipped photo passes are not owed on it; don't remodel it unasked.

**P50 bottom rail wired** (user, 2026-12-24, after the rail audit of preview72-75: "yes, add them to the P50 and fix
rail_audit.py"; not played): `P50_Integrated_Rail_Down` (hidden) carries GoM's three foregrips at `foregrip`; its pistol
lights and lasers (+ our beams) sit at `underbarrel`, no parent. One rail, so either kind keeps the other off
(`UpgradeExclusives`, as DEAGLEAUTO and the RSh-12). Found guns: each light / laser 5%, no foregrip (GoM's spawner
ignores the exclusives). Points were trial-fitted: grips 0.4-0.6 / 1000 into the teeth, pointers 0.4-2.8. No grip
stance of its own.

**P50 and drum, pass 1** (user, 2026-12-20, on the photo-beside-model sheet `docs/review_ar57_p50_drum.jpg` (removed as stale the same day; the AR-57s' fresh one is `docs/review_ar57.jpg`): "P50
needs more detail and more curves. that looks terrible. ProMag 65 needs more detail"; the drum is the 55-round one,
"65" read as a slip). Sheet `docs/p50_drum_pass1.jpg`; not yet seen by the user.
- P50: every part a bevelled `slab` of its side outline read from `photo_edges.py` "p50" (by column: the forend's
  underside sloping from H 36 at the rail to 17 at the guard, the guard's bar, the raked grip's straps and toe, the
  rear rising to the charging block), a curved trigger (`ribbon`), KelTec's waffle panels on the grip (4 x 3 a
  side), screws, a swept line on the forend, a bright chamfer ring round each shroud hole (black holes on a black
  shroud did not read). Still weak: the holes are paint-like rings, not cut; the forend's sculpted bulge is a line;
  the rear housing is one block; the right side is the left's mirror (no right-side photo measured).
- **Drum approved, P50 pass 2** (user on the pass 1 sheet, 2026-12-20: "P50 needs more curves. the drum mag is
  already good."): don't touch the drum. P50: outlines' corners rounded (`rounded`: a 3-step curve per corner,
  capped by the edges' lengths), every slab's edge a quarter round in three steps (`slab`: frame 7 of 24, grip 8.5
  of 13.5 = an oval, housing 7), the shroud a rounded tube (`round_rect`), the forend's bulge a raised lens slab on
  each side, the guard one curved round bar. Sheet `docs/p50_pass2.jpg`. Lesson: a single chamfer on a wide slab
  still reads as a flat plate; round the section AND the outline.
- **P50 approved** (user, 2026-12-20, on the trigger overlay after pass 2: "this is good"): model, trigger and drum
  are accepted as they are; the weak spots listed here (ringed holes, mirrored right side) are optional.
- **P50 trigger** (user on pass 2, 2026-12-20: "fix the trigger"; pass 2's was a thin strip bowed the wrong way,
  drawn by eye, against the rule "Triggers match the photo"): `TRIGGER` = its outline row by row from
  `photo_edges.py p50 14 48 2 205 262 --rows` (a straight back at L 235.5 turning forward into the tip, a hollow
  front: L 228.5 at the root, 232.2 at H 29, 228.1 at the tip H 20.2), a 5.2 mm wide steel slab; the same rows gave
  the guard opening, L 205-244 (it was 213-258): the frame's notch moved and a wall added behind the trigger (the
  grip's root). Overlay `docs/p50_trigger.jpg` (the outline on the photo, the render beside it). The photo is only
  2.15 px a mm: the blade's width is good to about half a millimetre.
- **Slab caps must be cut into triangles by `tessellate_polygon`**: left as one many-sided face (hk._skin's caps
  + bmesh.ops.triangulate), a concave outline's notch was filled in: the guard opening rendered closed.
- Drum (`build_fiveseven_drum.py` `build`): sunken end panels, twelve rim lobes, four screw lugs with screws, a hex
  winding knob on the front, an arc window on the back, a wide shoulder and collar under the tower, witness slots.
  From dealer photos in `references/fiveseven_drum/search/` (02, 06, 01, 12). **It faces forward, as the real one**:
  I first told the user it was "turned 90 degrees" from the 3/4 photo; the face-on photo (06: the tower narrow) shows
  the round face is the front. Read a drum's facing on a face-on photo, not a 3/4.

User, 2026-12-20, asked what other 5.7x28mm guns exist ("We should add those"), from the list: "Let's do P50 and
Banshee Mk57", then "let's also add extended five-seven mags." Answers: the mod had the 20 and 30, the only bigger
real one found is **ProMag's 55-round drum** (add it); **both Banshee barrels**; the Banshee **semi-automatic only**
(the P50 too, as the real pistol). The rest of the list is in TODO.md "Gun ideas not picked yet".

- **Items**: `P50` "P50 Pistol"; `BANSHEE5` "Banshee Mk57 5in", `BANSHEE8` "Banshee Mk57 8in" (names mine: GoM has
  no pattern for two barrels of one gun); `57x28Magazine55_FIVESEVEN` "Five-SeveN 55Rds 5.7x28mm Drum Magazine"
  (Five-seveN and both Banshees).
- **Facts used**: P50 (2021): straight blowback, 9.6 in barrel, 15 x 6.7 x 2 in, 1.43 kg, the P90's magazine under a
  hinged upper (Wikipedia; keltecweapons.com refused the fetch). Banshee Mk57 (2018): radial delayed blowback,
  FN-pattern magazines (ships with ProMag 20s), 5 in SBR with the RipStock 18.5 / 21.75 in and 4.7 lb, 8 in 25 in and
  5 lb (CMMG's listings through a search summary; cmmg.com's pages answered 404). The drum: gunmagwarehouse's
  listing; no 40-round stick was found.
- **Builder** `scripts/post93/build_p50_mk57.py` (imports build_ar57.py: `Kit` now maps through `self.Y`, so
  `Frame(y0, sy, z0)` draws in any frame; `grey_patch(level)` picks a paint by brightness alone; `xprism` = a prism
  across the gun; `flip_sights` = the AR-57's pair in any frame).
  - **P50**: all new, in its photo's (L, H) (`references/p50/k1_left.jpg`, KelTec's studio left side, 1086 px, 2.153
    px a mm from the published 15 in; muzzle x 138, bore row 168; the magazine then reads 24 mm thick, ours). Origin
    (L 333, H 42). Upper L 7-354 with nine 12 mm holes a side, rail top H 116, the magazine between H 61 and 85,
    frame deepening to the guard, bottom rail L 31-96, a big raked grip. Held as a pistol: vertices turned (x, z
    negated) at export, points through build_mp7's `handgun_points`. Nodes `P50_BODY`, `_BOLT` (a port plate on the
    right: a guess, no right-side photo measured), `_HANDLE` (the charging handle at the rear, back 40 mm: a guess).
    Sight nubs at the rail's ends as the photo's bumps.
  - **Banshees**: GoM's M4A1 with the carrying handle (islands z >= 50), barrel group, buffer tube and STANAG well
    (the 214-vertex island) dropped; drawn straight in GoM's mm: flat-top rail (spine z 66) on over the handguard,
    a short pistol-magazine well with a slanting brace (GoM's well's width, so its catches still sit on it), the
    RipStock's fixed housing, an octagon M-LOK handguard (116 / 179 mm) with slots, barrel and brake (tip 160 / 222
    mm ahead of the upper), flip-up sights (`_BODY` / `_BODY_FD`). `_STOCK` = the butt on two rods, 82 mm travel (user on the first sheet's slab butt and
    square bars: "make the banshee stock... rounder": now an eight-sided pad with a curved back, round rods with
    collars, the housing eight-sided too; `docs/mk57_stock_pass1.jpg`; `docs/p50_mk57_pass0.jpg` shows the old one).
    `_BOLT` = GoM's. **The 3931 px studio photo (`references/mk57/m1_right.jpg`) is the 8 in gun** (611 mm long at
    6.2 px a mm from the rail and the pins: its 179 mm handguard cannot hold a 5 in barrel); the 5 in's lengths are
    from `search/cmmg_banshee_mk57_5_7x28_left_side/08.jpg` (931 px). The rail's FFT pitch (6.14) and the pins
    (6.30) disagree by 2 %.
  - **Magazine point on the Banshees**: the Five-seveN's magazines are modelled in the pistol's turned space, so
    `magazine` carries rotate (-180, 0, -180) and an offset that puts their feed end (y 21.6-61.6, 13.2 over their
    origin) against the well's front wall.
- **Drum** `build_fiveseven_drum.py` (build_deagle_drum.py's recipe, drums.py `ROUND["57"]`): r 38, fitted to our
  20-round magazine; by geometry it holds 62 of 7.95 x 40.5 mm rounds. **No photo of the real drum was measured**:
  its look is the tool's ProMag Glock drum. Icon through make_drum_art.py.
- **Wiring**: `gen_p50_mk57.py` derives each item from its nearest gun's generated block (P50 = the P90 TR's with
  Single fire and only the top rail; Banshee = the HK416's with the 5.7 round, the Five-seveN's magazines, the 5.7
  muzzle parts, Single fire), so GoM-driven changes there follow. `shared/GunsOfTienPost93/P50Mk57.lua` (profiles
  "5.7x28mm P90" / "5.7x28mm Five-seveN" + the drum appended, reloads "handgun2" / "ar15_rifle", FoldingStock,
  rails, IronSights, spawn tables, MountOn), RealSingleFire.lua, Tooltips.lua, HotBrass.lua (the Banshees = the
  HK416's values, the P50 = the Five-seveN's), Loot.lua (kit `banshee` = one of the two: import rifles, the
  JS-14 list, survivalists; kit `p50` the same without the survivalists. **A gun carried on the back never goes in a
  pistol spawner** (2026-12-20; the P50 was in GoM's import pistol and civilian handgun spawners for an hour): with
  Extend Loot Areas LootAreas.lua puts both in zombies' `handgunHolster` / `handgunHolsterShoulder` slots, and GoM's
  `SyncZombieAttachments` sets the picked gun at the spawner's own slot, so it would hang in a holster. The shipped
  Vector SDP was in both and moved with the P50 (user: "move the vector pistol to imported rifles too"): the import
  rifle spawner and the JS-14 list. (User 2026-12-20: loot places "up to your
  judgment"; vanilla homes do hold guns, 42.23 ProceduralDistributions: handguns in bedroom dressers / side tables
  0.001-0.5, long guns in wardrobes 0.01-0.05 and closets 0.5-1, `GarageFirearms`, plank stashes, hollow books); the drum in GoM's high-capacity magazine spawner), Guns.lua (the drum
  1 in 100 on a found Five-seveN), GunLines.lua `MLOK`, muzzle_devices.py family "57" + `TURNED` (the P50),
  `P90_FAMILY` (the P50), the Five-seveN's own item (its drum line). Icons `make_p50_mk57_icons.py`.
- **Stats** (first numbers, gen_p50_mk57.py's docstring): P50 0.95-1.45, Hit 52, Aiming Time 30, range 30, 120 / 34,
  weight 1.1; Banshee 5in 0.6-1.0 (the Five-seveN's round), Hit 54, range 24, 146 / 42, weight 2.1; 8in 0.8-1.3, Hit
  55, range 28, 131 / 37, weight 2.3; drum 55 rounds, weight 0.25.
- **Checks run 2026-12-20**: check_refs clean (12728 references), 13 of 13 tests (iron sights 20 guns, one_gun_pool
  159 guns), attachment_audit as intended (the drum on the Five-seveN and both Banshees), muzzle fit 998 cases 0
  hidden, fit_audit: lights were 1.9-2.2 deep on the Banshees (side point moved out 1.5 mm), the P50's handle
  floated 1 mm (closed). **Not run**: photo_edges / gap_scan / openings on any of the three, a game start.
  Review sheet `docs/p50_mk57_pass0.jpg`.
- **Known weak** (said at hand-over): no coverage table was written and no second angle was studied for any part
  (the rule's steps were cut short to fit the sitting): the P50 is boxes read off one side photo; the Banshee's
  well, stock and handguard are simplified; every width is by eye; the drum is not from a photo.

## Underbarrel hotbar slot (2026-12-19; built, not played)

User, 2026-12-19: on a server, switching a gun to its underbarrel weapon (or back) took it off the hotbar. Gunworks'
`Underbarrel.PerformSwap` (42.13 `shared/WeaponSystems/Utils/Underbarrel.lua`) replaces the gun with a new item (new
ID) and keeps the slot through `getPlayerHotbar`, a client-only global: nil on a server, where the `underbarrelMode`
command runs the swap. `server/GunsOfTien/UnderbarrelHotbar.lua` wraps `Underbarrel.PerformSwap` (server only) and,
for the call, the global `sendAddItemToContainer`: the first HandWeapon sent into the player's inventory gets the old
gun's attached slot fields before it is sent (they travel in the item's bytes, as for fixed bayonets).
`client/GunsOfTien/UnderbarrelHotbar.lua` refreshes the hotbar once Gunworks' `SWMG syncWeapon` names the local
player and the item has arrived (5 s at most). Sandbox `UnderbarrelHotbar` ("Underbarrel Switch Keeps the Hotbar
Slot", default on, read live). Single player is Gunworks' own path. Checked in lupa with a mock swap only.

## Fixed bayonets (2026-11-19; built, not played)

User, 2026-11-19: bayonet stabs never raised Spear; asked for a rework "using the underbarrel design" (a mode the gun
switches into), its own key, also the radial and context menu, instant, Attack_Bayonet's stats, Spear is fine.
Then a sandbox option, "not all would want this change": `FixedBayonets`, read whenever it is used
(`FixedBayonet.IsEnabled`, no restart). Off = Gunworks' own `BayonetAttack` again (kept as
`FixedBayonet.gunworksAttack`), `CanFix` false everywhere (key, radial, menu, server), but `Unfix` still works so
a gun fixed before stays recoverable. Renamed for players the same day (user): the menu, radial and key say Use
Bayonet / Stop Using Bayonet (key label "Use / Stop Using Bayonet"), the option "Toggle Bayonet Usage", default
**off**; code, key binding id, option id and item ids keep "fix" (the items are named "<gun> (Bayonet Fixed)").

- **Why Gunworks' bayonet gave no XP on a server** (traced in the 42.22.2 jar): `Bayonet.BayonetAttack` (shove with
  a bayonet fitted, or `BayonetCharge.lua` after 1 s of sprinting) puts a client-only `instanceItem` stand-in,
  `MarzGuns.Attack_Bayonet`, in both hands for one swing. `EquipPacket.processServer` resolves hand items with
  `getInventory():getItemWithID`, finds nothing and empties the server's hands; the hit packet's weapon
  (`fields/hit/Weapon.parse`, same lookup) fails `isConsistent`, so the server drops the whole hit: no
  `OnWeaponHitXp` (fired only by the server in MP, `fields/hit/Hit.java` ~201; by `CombatManager` ~1204 in single
  player), no endurance, no maintenance roll. The zombie still took damage from the attacker's client. Single player
  gave Spear XP (damage × 0.9, max 3 a hit). Vanilla melee damage and crit notes (`getWeaponLevel` off by one for
  every non-axe weapon, the long-stab +30 crit only for `base:fakespear` items) are vanilla bugs, left alone.
- **The mode** (`shared/GunsOfTien/FixedBayonet.lua`, `server/GunsOfTien/FixedBayonet.lua`,
  `client/GunsOfTien/FixedBayonetMenu.lua`): built like Gunworks' `Underbarrel.PerformSwap` (snapshot of the gun in
  the new item's modData `GoT_FixedBayonetGun`, real item swapped in on the server with `sendRemove/AddItem...` +
  `sendEquip`, rebuilt on the way back), but our own copy: PerformSwap refuses a weapon that is not ranged, so it
  could not switch back from a melee item, and its helpers are local. `Underbarrel.StatePreservers` are honoured.
  Command `GunsOfTien` / `fixedBayonet { itemId, fix }`, only for the primary hand item. Key: vanilla `keyBinding`
  entry `GunsOfTien_FixBayonet` (section `[GunsOfTien]`, labels in `Translate/EN/UI.json`), default Z: vanilla
  binds every other letter but K, and K is TienInspectWeapon's and Tien's Skill Mastery's; Z only switches seats in
  a vehicle, where the key does nothing. Radial slice both ways: Gunworks' Deploy Bayonet icon to fix, its Fold
  Bayonet icon to unfix. The firearm radial opens only for ranged weapons, so `ISFirearmRadialMenu.checkWeapon`
  (looked up by name by the key and joypad handlers) answers true for a fixed item, and vanilla's `fillMenu` leaves
  it an empty menu to which the one slice is added; a tap of the reload key would run `BeginAutomaticReload` on
  the spear through Gunworks' hooks, so that returns at once for a fixed item (user, 2026-11-19, after the release
  commit). Context menu both ways.
- **Items**: `scripts/GunsOfTien/items_fixedbayonet.txt` from `gen_scripts.py fixed_bayonets()` (reads Guns of
  Marz's scripts and names through check_refs.py; run it alone with `py -c "import gen_scripts;
  gen_scripts.fixed_bayonets()"` from scripts/): `GunsOfTien.FixedBayonet_<GUN>` for GoM's 16 bayonet guns and the
  SKS, plus `GunsOfTien.FixedBayonet` for a gun registered later (wrong weight, parts drawn only on its own client).
  One per gun because `HandWeapon.getActualWeight` = script weight + parts' weight modifiers (no per-item weight).
  Each carries its gun's Weight, Icon, WeaponSprite, AttachmentType and ModelWeaponPart lines (minus GoM's dangling
  `MarzGuns.M203` line on the M16A3) and Attack_Bayonet's combat stats, without its Sharpness, HeadCondition, spear
  tags and OnBreak. At `OnLoadedMapZones` `SyncScripts` copies the live gun script's Weight (`DoParam`) and refills
  the item's ModelWeaponPart list from the gun's: `Item.InstanceItem` hands every instance the script's own
  ArrayList, so `list:clear()` + `addAll(gunList)` reaches items already made (`Item` has no Lua getter for it).
- **Parts** are cloned onto the melee item with `attachWeaponPart(part, false)`: drawn and weighed, no stat change
  (`attachWeaponPart(..., true)` adds MaxRange, damage, etc.; a scope would lengthen the stab). The gun's sprite is
  set per item (saved when it differs), so a sawn Mosin stock shows.
- **Wear** = the bayonet's: condition from the attachment part (Gunworks copies the knife's onto it), the SKS's from
  the gun; `ConditionMax` 10 (all five knives, and GoM's SKS); 1 in N from the knife script (K98 / M1905 40, M5 50,
  M9 / M1 75; SKS 200), set per item in `Fix` and again on `OnEquipPrimary` (`setConditionLowerChance` is not
  saved; the owner's client rolls the wear in MP and syncs it). At 0 the script's `OnBreak =
  GunsOfTien_FixedBayonet.OnBreak` (Java `InventoryItem.setBroken`, server / SP only, user = the player holding it in
  the main inventory) queues it; the next tick unfixes: Gunworks' `RemoveBayonet` gives the knife back at 0 (an SKS
  comes back broken).
- **Gunworks' stab is off**: `Bayonet.BayonetAttack` is replaced (callback = vanilla's attack hook for a shove,
  none for the sprint charge, which then does nothing). Its `bayonetHit` command and `GWAttackAnimation` relay go
  unused.
- **Hotbar**: `Replace` copies `attachedSlot` / `attachedSlotType` / `attachedToModel` onto the new item before it
  is sent (they are in the item bytes); the client sets `needsRefresh` on the answer (single player in `Replace`), and
  `ISHotbar:refresh` finds it by slot index. The gun's item ID changes on every swap, as with Gunworks' underbarrel.
- Checked with lupa (scratch harness, Gunworks' real Bayonet.lua and Underbarrel.lua, mocked items): fix and unfix
  of an M16A1 with an M9 and a scope (ammo, chamber, fire mode, modData, blood, favourite, slot, part conditions),
  break to a broken knife through the OnBreak queue, the SKS deploying its bayonet, the server ignoring a command for
  an item not in the primary hand. Not yet seen in game: the spear animations with a rifle model, remote players.

## Lasers on a battery (2026-10-18)

User: "the laser attachments don't really emit lasers... put a battery in there to turn it on". Choices (user): dot
and a faint beam; the bonus only while on; 3x a weapon light's battery life; batteries changed the same way as GoM's
lights. Engine facts (42.21): GoM's lights are vanilla weapon lights (`ActivatedItem`, `TorchCone`, `UseDelta 0.001`,
tags `base:flashlight;base:usesbattery`); `HandWeapon.update` calls `update()` on every fitted part, and
`WeaponPart.update` spends one charge per 10 game minutes while the part is activated and switches it off at 0;
batteries go in and out only through vanilla's InsertBattery / RemoveBattery craft recipes on a loose part
(`RecipeCodeOnCreate.torchBatteryInsert` handles a WeaponPart), so a mounted light's battery cannot be changed and
neither can a laser's. `InventoryItem.save` writes the charge and the activated flag; `SyncHandWeaponFieldsPacket`
(server -> owner) replaces the client's fitted parts with the server's (full bytes) and its modData and sets aiming
time / hit chance / damage / range but **not** critical chance; client -> server it only carries ammo fields.
Design: `shared/GunsOfTien/Lasers.lua` (laser list, `DoParam` UseDelta 0.00033 + the lights' tags at
OnGameBoot / OnInitGlobalModData, GoM's laser modifiers in Gunworks' CustomStatsAttachments wrapped to apply only
while lit, `ISToggleLaserGoT` with the switch in the gun's modData `GunsOfTien_LaserOn`, set in `complete` and sent
with `CallSyncHandWeaponFields`; a laser still at the default single charge gets a full battery once, marked in its
modData); `server/GunsOfTien/Lasers.lua` drains every lit laser gun a player carries EveryTenMinutes (the part is
never activated, so the engine does not drain it too), switches it off at 0 and syncs it (re-equips a gun in hand
whose beam changed); `client/GunsOfTien/LaserMenu.lua` (Turn Laser On / Off in the gun's context menu and the firearm
radial, greyed with how to change the battery when empty; re-applies stats on the client when the lit state changes,
for the critical chance; a tooltip line on each laser part). Radial icons `media/ui/GunsOfTien_Radial_Laser{On,Off}.png`
(`scripts/make_laser_radial.py`, Gunworks' palette like the foregrip's; they replaced vanilla's vehicle headlight
icons, which the user found ugly, 2026-10-18).
Battery fixes (user, 2026-10-18: "can't be installed with batteries... the remaining bar... empty"; decompiled
42.21): (1) a craftRecipe's `tags[...]` input matches only items in its own `itemScriptCache` (`InputScript.containsItem`),
filled from `ItemTags` at PostWorldDictionaryInit; ItemTags is built when the scripts load, before any Lua, so a
tag given by `DoParam("Tags")` never reaches a recipe. `addToBatteryRecipes` adds the lasers to Remove / Insert
Battery's input lists and `getUsedInRecipes` at OnLoadMapZones (ZomboidFixesB42's `ScriptFixes.addTag` does the same
for every recipe; not used here, the third flashlight-tag recipe dismantles electronics). (2) `InventoryItem.uses`
starts at 1 and `Item.InstanceItem` never fills a WeaponPart's (`WeaponPart.getCurrentUsesFloat` = uses x useDelta),
so a new laser shows 0.03% and Insert Battery (`IsEmpty`: `getCurrentUses() > 0` refuses) cannot take one; GoM's
lights spawn at 1 / 1000 the same way. The server now gives every carried laser without the mark its full battery
every game minute (`chargeNew`, `syncItemFields` for a loose one, `syncHandWeaponFields` on a gun).
(3) Remove Battery deleted the laser: `InheritUsesAndEmpty` sets the kept input to 0 uses, and
`ItemUser.UseItem` then removes any input at 0 uses that is not `KeepOnDeplete` (= `DisappearOnUse = false`, read
from the script every time; default true). GoM's lights set it; patchScripts now does for the lasers.
The inventory right-click lists a craft only when it can be done now (`CraftRecipeManager.getUniqueRecipeItems`:
`canPerformCurrentRecipe` for the clicked item), the crafting window lists it anyway: Insert Battery shows on a
laser only at 0 charge with a charged battery carried. `InitCharge` fills only a laser at exactly its starting 1
charge, so one emptied before the server marked it stays empty.
Dismantling (user, 2026-10-18): GoM's lights are in vanilla's DismantleElectronics through the static flashlight tag,
so their right-click shows an item-name submenu (two crafts; one craft goes straight into the main menu); the lasers
are added to it the same way (`BATTERY_RECIPES`). Its `dismantleFlashlight` returns a battery only from a
DrainableComboItem, so a laser's (and a GoM light's) charge is lost. Seen 2026-10-18: Insert Battery showed on a
laser's right-click in single player but not on the server (not traced; check after the Workshop copy is updated).
Look, second version (user's screenshot, 2026-10-18: "looks terrible. it's not even coming from the attachment
itself... fade into a certain short length... drop the red dot"): the first drew a dot and a beam to the first wall,
starting on the character's centre line; it ran parallel to the gun, so only the start was off. The engine knows
the muzzle (`IsoGameCharacter.getBallisticsController()`, public, returns a `BallisticsController` with public
`getMuzzlePosition()` / `getMuzzleDirection()` / `calculateMuzzlePosition`), but BallisticsController is not in
`LuaManager.Exposer`'s `setExposed` list (`@UsedFromLua` on its members is only a marker), so Lua cannot call it.
Now: a 0.3-tile glint, about the laser unit's own length (user: "really short"; 3 tiles first), in 4 segments
fading from alpha 0.8 to 0, no dot, stopped early by `isBlockedTo` or a character
within 0.3 tiles of the line, starting from `HOLDS[weapon:getSwingAnim()]` (tiles forward, tiles to the character's
right = (-dy, dx) of the facing, floor levels up). Rifle 0.49 / 0.12 / 0.47 was measured on that screenshot (the
beam's offset from the gun projected back with 1 level = 3 tile half-widths and the character ~0.75 level tall);
Handgun 0.58 / 0.05 / 0.5 is an estimate until a screenshot of a pistol-held gun. Then 0.3 tiles ("really short").
Third version (user: "how do you detect where the laser is?... so it can't be exact?"): no screen overlay can be
exact, so the beam became part of the gun. `scripts/make_laser_beam.py` (Blender) builds `GunsOfTien_LaserBeam.fbx`
(two crossed quads, 0.26 game units (~0.4 tiles) since the user saw it unlit and asked for it longer; first
0.065, a laser unit's length; GoM's are 0.055-0.069; narrowing to a point at the tip) and `LaserBeam.png` (solid
red; see the fade notes below). `gen_scripts.py` `lasers()` writes one model per laser (`LaserBeam_<laser>`, its attachment named
like the gun's mount point, offset to the laser's lens: `LASER_LENS`, measured on front renders of GoM's
pointers.fbx with its textures) and one hidden part each (part type `LaserBeam`, FakeItem mount, CannotBeRemoved,
named "On": the gun tooltip shows "Laser Beam: On"). A part model's own attachment of the parent's name is applied
directly (`ModelInstanceRenderData.invertAttachmentSelfTransform` is a static flag, off). Lasers.lua fits / removes
the beam with the lit state (`UpdateBeam`), registers the beams with PreventRemovals, and adds each GoM gun in a
laser's MountOn a `ModelWeaponPart` line for its beam at load (`Item.DoParam("ModelWeaponPart = ...")` appends, even
for a part type already listed, so each script object is patched once); Post-93's guns list theirs in
items_guns.txt. GoM mounts its rifle lasers on `laser_right` (15 lines) and pistol lasers on `underbarrel` (7).
Checked: Blender renders of the M4A1 + AimRight, M92FS + PJ-3, MP7A1 + LRX-7 place the beam at the lens; Lua (lupa)
mocks: one line per GoM gun across two patch passes, beam on when lit, off when off / empty / the laser removed, a
slung gun drains and loses its beam without a re-equip. The overlay (`client/GunsOfTien/LaserDraw.lua`) and the lit
broadcast are gone.
Unlit (user: "our own light to the laser so that it's always [bright] without being affected by the lighting"): every
42.21 model shader is lit (`basicEffect.frag` multiplies by the lights + ambient; the vertex shaders do no lighting).
A model script's `shader = name` is any name (`ShaderManager.getOrCreateShader` creates it; file names are
case-sensitive), and `ShaderProgram` reads `media/shaders/<name>[_static][_instanced].vert` / `<name>[_instanced].frag`
through `ZomboidFileSystem.getString`, which finds mod files. `scripts/make_laser_shader.py` copies vanilla's
basicEffect shaders into the main mod as `gunsoftien_laser*` with the one lighting multiply removed from each
fragment shader (tint and alpha kept), and the beam models name it. Whether the engine finds it in the mod folder is
the first thing to check in game (a missing shader would leave the beam undrawn or logging errors; dropping the
`shader` line in gen_scripts.py goes back to the lit default).
Seen in game (user's screenshots, 2026-10-18): the unlit shader loads from the mod and the beam shows in full
darkness, but a long soft fade ((1 - u)^1.3) read shorter in the dark (the faint tail vanishes on black, still tints a
lit floor). Then solid for 70% and smoothstepped to 0: the tail turned black, because **the engine draws weapon parts
opaque** (texture alpha is not blended, only cut below 0.01 in basicEffect.frag; no model-script key changes that),
so a colour premultiplied by the fade is just a darker red, black at the end. A screen-door fade in the shader
(discard when texture alpha < interleaved gradient noise of `gl_FragCoord`) is real see-through but looked dotted
at game size (Blender previews, no anti-aliasing, of three endings). User's choice (option B): solid plain red,
narrowing to a point, no alpha fade; the shader only drops the lighting.
The first pointed mesh (each quad's two tip corners on one spot) never loaded: `MeshAssetManager.loadCallback >
Failed to load asset: AssetPath{ "weapons/parts/GunsOfTien_LaserBeam|GunsOfTien_LaserBeam" }` in the debug log, no
other error, and no beam. Its export held two zero-area triangles; the earlier full-width quads loaded. Not traced
in Java (Assimp import with JOIN_IDENTICAL_VERTICES etc., see ZomboidFixesB42's CLAUDE.md), but the rule is: never
export degenerate faces; the beam is now one real triangle per plane.

## Mosin-Nagant Obrez (published in 3.5.0, 2026-10-29; recovered here)

Barrel cut broken until 3.6.1 (user, 2026-10-30: "the sawing off runs... nothing happens to the gun... It gives me
the offcuts"): the barrel layer's `bigFlash` passed a string to `HandWeapon.setMuzzleFlashModelKey`, which takes a
Java `ModelKey` (42.21), so every `ReapplyAllModifiers` of a gun with the sawn-off barrel threw, the one in
`SawBarrel`'s `finish` included: offcuts given and part swapped on the server, then nothing sent. It now takes the
key from `Base.DoubleBarrelShotgunSawnoff`'s script. Sawn names on a dedicated server: it never has mod translations
(`GameServer.main` runs `Translator.loadFiles` before `doMinimumInit` loads the mods), so `getText` gave the key and
guns in containers showed "IGUI_GunsOfTien_..."; `SawnStock.NameFor` now falls back to `SawnStock.ENGLISH` (keep it
in step with IG_UI.json) and `client/GunsOfTien/SawnNames.lua` renames our guns in every container a pane lists.

Built on the Mac and uploaded in 3.5.0, then lost there before it was committed: the Windows repo got it back by
copying the Workshop item's `mods/` over `main` (`be5745f`), merged into gom-anims (`c724fb5`). What the feature does
is in `shared/GunsOfTien/SawnStock.lua`'s header (stock and barrel cuts as two recipes, MOSIN_SAWNSTOCK /
_SAWNBARREL / _OBREZ models, three offcuts, the barrel's stats, the bayonet taken off, holster with both cuts, names
and icons per cut state for every sawn gun). What was lost with it, and stands in for it now:
- `gen_scripts.py`: the Obrez's items, models, recipes and names are written from constants (MOSIN_* beside
  SAWN_STOCK_GUNS) holding the published values; its output matched the published files byte for byte (2026-10-29).
- `build_sawn_stocks.py` has no Mosin code, so `GunsOfTien_SawnStocks.fbx` (the Mosin nodes and the shotguns') is a
  kept asset: the script refuses to run without `--drop-mosin`. `sawn_offcuts.json` has no Mosin entry.
- `make_offcut_art.py` has no code for the Mosin's offcut icons or the per-state gun icons
  (`item_GunsOfTien_<GUN>_SawnBarrel / SawnStock / SawnBoth`, `item_GunsOfTien_MOSIN_*Offcut`); it only rewrites the
  shotguns' offcut icons, so the others are kept files too.
- Hand-written and recovered as published: `SawnStock.lua`, client `Tooltips.lua` (the Mosin's barrel lines),
  `IG_UI.json` (the per-state names).

## Sawn-off stocks (2026-10-19)

User: "the barrel can be sawn off. i want it also to be able to saw off the stock so that it's more compact and can
be fitted into a holster"; scope (user): "only the wooden stocks of the older shotguns can be sawn... or rather those
whose barrels can be sawn off" = GoM's Double Barrel, Stevens 555, TOZ-34 (their barrels are `Barrel` parts and
GoM's craftRecipe `SawnOffShotgunBarrels` saws a detached barrel). The pump guns' barrels and every GoM shotgun stock
are modelled into the body mesh. Code: `shared/GunsOfTien/SawnStock.lua` (its header has the design), scripts
from `gen_scripts.py sawn_stocks()`, mesh from `scripts/build_sawn_stocks.py`. Not run in game yet. Engine facts
behind it (42.21):
- `HandWeapon.weaponSprite` is per gun **and saved** (`HandWeapon.save` flag 4194304 when it differs from the
  script), so it is in every item send too; `InventoryItem.attachmentType` is per gun but **not saved** (copied from
  the script at `InstanceItem`), hence the `getAttachmentType` wrapper rather than `setAttachmentType`.
- Gunworks `ConditionalModel.Register(gun, { rules = { { parts = { <partType> = type | {types}, ... }, model } },
  default })` is a StatsFactory layer (after CustomStatsAttachments) that sets WeaponSprite from the fitted parts on
  every ReapplyAllModifiers; a gun no rule matches gets the script's sprite back. Nothing in GoM uses it yet.
- `Item.DoParam("ModelWeaponPart", ...)` reuses an entry of the same part type but adds it to the list again
  (Lasers.lua patches once); `InstanceItem` hands the script's list itself to the gun, so a patch reaches guns that
  already exist. Not needed here: the barrels are drawn at the gun's origin, which the stockless model keeps.
- **`AimingTime` is the aim-in time and the post-shot cap**, higher is worse (42.21, re-traced 2026-10-19 after a
  wrong first reading). Raising the gun sets the character's aiming delay to AimingTime (×0.8 Dextrous, ×1.2 All
  Thumbs, ×1.5 in a vehicle; `IsoGameCharacter.resetAimingDelay`), which drops 0.625 × `GameTime.getMultiplier()` ×
  (1 + 0.05 × Aiming level, + 0.1 Marksman) per update while aiming with the recoil settled (`updateAimingDelay`);
  every shot adds RecoilDelay × 0.25 + AimingTime × 0.05, clamped to 0..AimingTime (`CombatManager.setAimingDelay`
  from `SwipeStatePlayer.doAttack`), and the hit chance loses the remaining delay, scaled by distance
  (`CombatManager` ~2731, `getAimDelayPenalty`). In real time that is 30 delay units a second at Aiming 0 whatever
  the frame rate (fpsMultiplier = 60 / fps, × 0.8), so AimingTime 40 takes 1.33 s to aim in (1.07 s at Aiming 5);
  recoil delay falls at the same rate and must reach RecoilDelay × Aiming / 30 before the aiming delay starts to
  fall. Modelled for a shotgun (sights 2-8 tiles, Aiming 0, standing, no moodles): each 10 units of remaining
  delay cost about 8 points of hit chance at 5 tiles, 10 at 8 tiles, 12 at 10; under 3.5 tiles the point-blank
  rules make it matter little. Gunworks adds AimingTime × (0.15 − 0.01 × Reloading) to the delay
  during its reload (`ReloadAnim/Timing.lua`). **Every GoM gun sets it**: GoM writes `Aimingtime` and `Item.Load`
  matches keys with `equalsIgnoreCase`, so a case-sensitive grep finds none (that was the wrong reading: it claimed
  0 everywhere and GoM's multipliers dead). Shotguns are 40, pistols 18-40, rifles up to 70; GoM's stock, bipod,
  sight and laser multipliers work, as our HandlingTooltips lines say.
- **Gunworks fires through vanilla.** Its `Hook.Attack` wrapper (`CustomSystemHooks.lua` ~720, swapped for
  `RAFattackHook` at `OnInitGlobalModData`) sets the round's ammo profile and, for guns in GoM's `RPM.lua`
  (`RateOfFire.RegisterWeapon`), refuses a shot until 60000 / RPM ms have passed and runs bursts from OnTick; then
  it calls vanilla's `ISReloadWeaponAction.attackHook` → `DoAttack` → SwipeStatePlayer / CombatManager, so recoil
  delay, aiming delay and hit chance are vanilla's. Automatic fire is fast because its StatsFactory layer sets
  RecoilDelay 1 in RealAuto / RealBurst, leaving the RPM timer as the limit (and adds spread per shot). The
  break-action shotguns were not in `RPM.lua` then: single shots limited by RecoilDelay 30 (`Shellholder` ×0.6).
  Since GoM's November 2026 update they are (600 rpm), Gunworks turns their Single into RealSingle and Sets
  RecoilDelay 1 there too, and the Shellholder no longer touches it (no GoM Lua sets RecoilDelay).
- Sawing off barrels gives nothing back, in GoM (`SawnOffShotgunBarrels`, no OnCreate, barrels 3.0 → 1.0 weight
  for all three guns) and in vanilla (`SawOffShotgun`, 4.0 → 3.0; `RecipeCodeOnCreate.shotgunSawnoff` only moves
  modData and weapon parts). Smelting (42.21, `recipes_blacksmith_furnaces_i.txt`) goes by item tag:
  `base:smeltablesteel` small / medium / mediumplus / large add 1 / 2 / 3 / 4 uses to a steel crucible
  (`smeltIronOrSteel`), and a Steel Bar casts from 4 uses (`CastSteelBar`), so vanilla keeps weight (2.0 large item
  → 2.0 bar). Only the large recipe is tagged `Furnace`; small, medium and medium plus need `AdvancedFurnace`.
  `Base.SteelScrap` (0.5, `base:smeltablesteelsmall`) also forges straight into a Steel Chunk or Steel Bar Quarter at
  a primitive forge (`ForgeScrapIntoChunk` / `ForgeScrapIntoBarQuarter`).
- **Offcuts** (user, 2026-10-19: "we should just introduce new items"): `<GUN>_StockOffcut` (0.5, Junk, `isfirefuel`
  + `makewoodcharcoalsmall` like Unusable Wood; vanilla fire fuel burns by weight, `ISCampingMenu.getFuelDuration
  ForItemInHours`) and `<GUN>_BarrelOffcuts` (2.0, Material, `hasmetal` + `smeltablesteellarge`). Meshes from
  build_sawn_stocks.py (the body behind the stock cut; GoM's `<GUN>_BARREL_CLOSE` ahead of its sawn-off barrel's
  front, capped by `bmesh.ops.triangle_fill`, whose scanfill keeps the bore loops open as holes), icons from
  make_offcut_art.py (cameras fitted on GoM's barrel / gun icons). The stock recipe has no outputs (vanilla's gas mask
  filter recipes have none either); `SawnStock.Saw` hands the offcut over with `Actions.addOrDropItem`. GoM's barrel
  recipe gets `OnCreate = GunsOfTien_SawnStock.OnCreateBarrels` by `recipe:Load` at OnLoadMapZones (display name kept
  with `overrideTranslationName`, as ZomboidFixesB42's Barricade fix does).
- **Sawing sounds** (42.21): a craft's sound is its timedAction script's `sound` (`ISHandcraftAction:start` /
  `animEvent`, from `self.actionScript`, set in `new` from `craftRecipe:getTimedActionScript()`). Vanilla's
  `SawOffShotgun` plays `Sawing` (Carpentry, also SawLogs); the only other saw sound is `CraftMetalSawing`
  (SawSmallItemMetal). `CraftRecipe` resolves `timedAction` in `OnScriptsLoaded` (a later `Load` only sets the name)
  and has no setter, so GoM's barrel recipe gets our `GunsOfTien_SawOffShotgunBarrels` (timedactions_sawnstocks.txt,
  SawOffShotgun with the metal sound) through a wrapper of `ISHandcraftAction.new`; the stock cut keeps the wood saw.
  Vanilla's own Saw Off Shotgun (Base.Shotgun / DoubleBarrelShotgun) has the same wood sound on metal: a
  ZomboidFixesB42 candidate, not done.
- **Floor pose of a WorldStaticModel** (42.21 `ItemModelRenderer.init`, derived, not yet seen in game):
  transform = rotationZ(90 + flip) · [HandWeapons only: rotateXYZ(0, π, π/2)] · inverse(translate(world offset) ·
  rotateXYZ(world rotate)) · mesh transform, so a model point p lands at R⁻¹(p − offset): the offset is the model
  point put at the item's floor spot. GoM's part pose rotate 90 0 −90 gives (−(z − oz), x − ox, −(y − oy)), and the
  guns' pose (0.02 0.13 0 / 180 0 180, through the weapon fix) gives (y − 0.13, 0.02 − x, z): the gun lies on its
  side 0.02 up, about its half width, so the second axis is up. On that reading GoM's barrels (offset −0.2 0 0) hang
  0.2 above the floor and its magazines / scopes (offset 0) sink half into it. The offcuts use offset (min x, mid y,
  mid z): on their side, resting on the floor (`floor_point` in gen_scripts.py).
- Only the Double Barrel's sawn-off barrels have stats in GoM (AttachmentCustomStats: AimingTime set to 30 from 40,
  HitChance 70 from 65, ProjectileSpread 2.0 from 0.6, MaxRange 15 from 20; the three guns' base stats are the same);
  the Stevens / TOZ ones changed nothing but weight. SawnStock.lua registers GoM's own modifier list for them too
  (`CustomStatsAttachments.RegisteredParts`, `RegisterPart`; user, 2026-10-19: "give the same stats to the sawn off
  barrels and stocks"; the sawn-off stock's numbers were already the same on all three).
- Decided with the user (2026-10-19): any saw cuts the stock, no sandbox option, holster only with sawn-off barrels
  too, all three holster slots.
- `CraftRecipeData:getAllKeepInputItems()` lists the kept inputs (the gun); a recipe-wide `OnTest` is asked per
  candidate input item (`(item, character)`), so it refuses a gun already sawn. Vanilla's `SawOffShotgun` timed
  action / anim is reused. `HandWeapon.getActualWeight` adds every fitted part's `WeightModifier`, negatives too.
- Vanilla holster slots (ISHotbarAttachDefinition) take `attachments.Holster`: HolsterRight / HolsterLeft (belts) and
  HolsterShoulder; their body points are `holster_right`, `holster_left`, `ShoulderHolster` (AttachedLocations.lua),
  and an attached item's own model attachment of the same name is applied, so the stockless models carry those three
  with `rotate = -180 0 -180` (GoM's pistols, which those points are made for, are modelled upside down). Hang
  position and clipping into the leg (the gun is about twice a pistol's length) are unchecked.
- Cut planes (game y, z; `CUTS` in build_sawn_stocks.py) were read off textured side renders: Double Barrel
  (-0.028, 0.010)-(-0.047, -0.052), Stevens (-0.022, 0.006)-(-0.045, -0.046), TOZ-34 (-0.037, 0.009)-(-0.049,
  -0.044). The cap's UVs copy the middle of the largest walnut-coloured stock face along the cut (taking each corner's
  UV from a neighbour face squeezed it into a strip over dark seams).

## Compact SMG stance (2026-10-23, full coverage built, not loaded in game yet)

Superseded on 2026-10-28 by one short SMG stance ("Animations are generic" above): the per-gun sets below no longer
ship, but how the Uzi set (now ShortSMG) was built still holds.

- User's choice ("Option B"): the full-size Uzi, Mini Uzi and GoM's MP5K share one custom idle / aim stance; the
  Micro Uzi and Post-93's P90 stay pistol-held (the MP7 was not decided). Option A (just make them two-handed and
  use vanilla's rifle stance) was declined. Draft stills: `scripts/anim/compact_stance.py` (sheet in
  tmp/anim/stance/).
- Gunworks has a held-pose registry for this: `WeaponSystems/Utils/GripAnim.lua` (Gunworks_gang_framework 42.13).
  `GripAnim.RegisterWeapon(fullType, { animId = ..., matches = fn|nil })`; while a registered gun is in the primary
  hand Gunworks sets the animation variable `GunworksGripAnim` = animId (local player from OnPlayerUpdate, remote
  players from a 3-tick OnTick sweep in MP, only on change). AnimSet nodes gate on it: Heavy Ordnance (workshop
  3802070967) adds `GunworksGripAnim == "RPG"` + `Weapon == firearm` with `m_ConditionPriority` 100 to ~90 copies of
  vanilla rifle nodes (idle, aim, aim-strafe, strafe, walk, run, sprint, ranged Auto / Burst / Single / Empty, shove,
  bumps, climbfence, falling, getup, sitting, ext, emote) and ships 114 `RPG_*.x` clips (23 MB, ~200 KB each).
- The class decides every state we do not author (TienInspectWeapon CLAUDE.md: `TwoHandWeapon` alone picks
  `firearm` vs `handgun` for guns), so all three must be two-handed: the MP5K and the Mini Uzi get
  `TwoHandWeapon = true` and are drawn upright in the hand by a `Bip01_Prop1` attachment `rotate = 0 180 0` on their
  model scripts (GoM's MP5K model redeclared whole in our scripts: a second block resets it). 394 vanilla player
  nodes are class-conditioned; outside idle / aim / aim-strafe / strafe / ranged they are whole-body clips.
- Bob's arm reaches 0.274 from the shoulder; the MP5K's vertical foregrip is ~0.18 ahead of its grip, the Uzis'
  handguards ~0.07, so a muzzle-down forward low ready leaves the MP5K's foregrip out of the left hand's reach. The
  stance is one body pose with two left-hand places: two clip sets ("Uzi" for the Uzi and Mini Uzi, "MP5K"), two
  Gunworks animIds. The draft places were scanned over both sets (reach, wrists, clearance, a muzzle-down
  preference): low ready across the body (grip ch(0.06, 0.60, 0.08), muzzle (-0.8, -0.3, 0.5), twist 15), aim =
  the rifle aim's torso with the grip at eye + ch(0.08, -0.10, 0.18), twist 15; the MP5K hand is turned (0, 0, -60)
  round its foregrip.
- Aim, chosen 2026-10-23 out of three drafts (square push-pull, compressed square, cheeked): the cheeked one, "more
  like the rifle's, except the hand controlling the recoil should move in closer". So the gun takes the rifle aim's
  place exactly (rig `at_aux`: the right arm and wrist are vanilla's, -99/-93/-67), and the left hand is slid back
  from the rifle's 0.20 ahead of the grip to the gun's support place with vanilla's left-wrist angles kept (3/54/20;
  `lgrip_with_wrist`: solve, set the wrist, re-anchor the palm, a few rounds). The first draft (the gun placed by
  hand, pushed 6 cm out, twist 15) was "terrible". The MP7 joins (user): its own set, support 0.142.
- Then (user: "copy the right hand style in the vanilla one and just adjust the left arm. still looks terrible"):
  `at_aux` still re-solves the right arm (the rig picks its own elbow) on the idle's legs, so the stance is now built
  on vanilla's own clips: every bone and Bip01_Prop1 as the vanilla rifle clip has them, only the left arm solved
  onto the gun's support place (`scripts/anim/stance_vanilla.py`, `left_only`), the hand turned about the gun by a
  scanned amount per set and pose (`TURN`; left wrists then within ~20 degrees of natural). The idle follows the
  same rule (vanilla's rifle idle, left hand pulled in). This is also how the full clip set gets built: per frame
  of each vanilla rifle clip, left arm only. The Uzis then hold forward like the MP7 / MP5K (user: "uzi should use
  the style of mp7 and mp5k"): support (0, 0.130, -0.014), under the front of the receiver, as far forward as the
  Mini Uzi allows (receiver ends ~0.13, its folded stock's butt hangs under the barrel at 0.10-0.11); turns Idle
  (0, -15, 15), Aim (0, 0, 0). The aim is approved (user, 2026-10-23: "the aiming are now correct").
- Idle muzzle down (user: "the guns should be pointing downwards rather than up"): no vanilla rifle idle points down
  (Bob_IdleRifle / NoAim / Ext / Sneak all aim up-left; only Bob_IdleAimRifle_Down(75) do, with the aiming hunch).
  With vanilla's rifle grip a relaxed right wrist puts the barrel ~50 degrees above the forearm, so a down muzzle
  needs the forearm hanging and the right hand at the hip, from where the left hand cannot reach the gun's front:
  a scan (`idle_down.py`, grip places x directions x twist x lean, the left hand anywhere from 0.04 along) found only
  4 reachable two-handed holds 25+ degrees down, all with the left hand against the right (0.04) and both wrists
  1.3-1.6x past their natural range. Tipping the two-handed hold down gives ~5 degrees before the right wrist stops it.
  What fits: one-handed, muzzle 53 degrees down-forward at the right side, the left arm hanging (vanilla's handgun
  idle body, natural wrists): `idle_down.py` O1, shown to the user.
- User then: "keep the gun close to themselves. like the vanilla one except the right hand is on the upper side and
  the left hand on the lower side" (vanilla's diagonal reversed). Vanilla's clips do not keep one hand-to-gun
  relation: Bip01_Prop1 hangs off Bip01 and the hand bones barely move (the right wrist reads (-16, -5, 0) = rest in
  Bob_IdleRifle, Bob_IdleAimRifle, walk, run), so each clip holds the gun at its own angle in the hand. The rig's
  `grip_r` (from its base clip) is only one choice: with the rifle idle's, the reversed diagonal asked a -100 degree
  right wrist; with the pistol idle's (barrel along the forearm, composed with the half turn for an upright gun) it
  is natural (`idle_down.py` X / X2, `x_rig`). X: grip ch(0.02, 0.58, 0.04), muzzle 38 down to the forward-left; X2:
  grip ch(0.02, 0.58, 0.12), muzzle (-0.8, -0.5, 0.3), 30 down, across the belly like vanilla's; twist 15, left hand
  turned per set (scanned), every wrist natural, nothing in the body. User: X2 "terrible and not natural", X "better,
  but keep the gun closer": X3 = X's 38 degrees with the grip at ch(0.06, 0.58, -0.02), the gun's middle 6 cm nearer
  the chest (the closest a scan found with gun and arms out of the body, every wrist natural); left turns Uzi
  (45, 30, -15), MP7 (45, 15, -15), MP5K (30, 15, -30). Not what the user meant: "closer" = "less pointing forward
  and more to the side". S1: grip ch(0.06, 0.56, 0.0), muzzle (-0.77, -0.61, 0.20); S2: grip ch(0.02, 0.56, 0.0),
  muzzle (-0.78, -0.62, 0.12); both 38 degrees down, twist 0, the gun lying across the front of the belly
  (`idle_down.py` ID_S); every wrist natural, the gun touching the body by at most 0.006. Their top faced forward,
  so the magazine pointed into the belly (user: "rotate the held gun so that the mag doesn't hit the body"). ID_M:
  S1's direction rolled so the magazine hangs down and a little forward (top = -(0.25, -1, 0.2)); the gun has to
  sit ~10 cm further out (grip ch(0.02, 0.64, 0.10), twist 15) or the hanging magazine hits the belly; ~40 degrees
  off straight down is the least with the gun on a 38-degree diagonal; right wrist (-43, 5, -35), left turns Uzi
  (30, 0, 0), MP7 (30, -15, 0), MP5K (45, -15, 0), nothing in the body. The rig's soft wrist limit rolls a gun back
  to the wrist's comfort when it can: scan rolls with `limit` off and check the wrist the roll really asks. Approved
  ("alright this is good").
- Built (`scripts/anim/compact_build.py`, ~1 min a set): 33 clips per set from vanilla's rifle clips frame by frame
  (`CLIPS`: idle + heavy breathing, 4 sneak idles, aim at 5 pitches, IdleToAim / AimToIdle, 12 strafe-aim, 6
  attack, 2 shove), named GunsOfTien_Compact<Set>_<vanilla name without Bob_>; ~190 KB each, 5.7 MB a set. Kinds:
  aim = vanilla untouched but the left arm; idle = the approved hold rigid with the chest plus the vanilla gun's
  drift relative to it, both arms solved (rig `grip_r` = the pistol idle's relation, wrist easing off: the hold is
  already a landed pose); transitions = idle-kind and aim-kind poses blended bone by bone by smoothstep progress,
  the gun put back in the right hand with the blended hand relation, the left arm re-solved. A per-frame de-clip
  (`Declip`: elbows swung outward in 0.025 steps, then an idle-kind gun moved forward) keeps arms at contact level;
  left over: the Uzi / MP7 heavy-breathing idle's left arm 3.3 / 3.5 cm in (vanilla 1.0), the shove's first frame
  2.6-3.1 cm; the upward aims sink the gun's rear 2.7 cm into the face exactly as vanilla's rifle does.
- Nodes (`scripts/anim/compact_animsets.py`, system python3): 18 per set, vanilla's rifle nodes (idle, sneak idles,
  aim, aim-strafe, strafe + slow, ranged firearm Default / Auto / Burst / Single / Empty*, shoveAim) flattened with a
  port of PZXmlUtil.resolve (42.21: a child element replaces the parent's of the same tag and x_name, an unnamed one
  the parent's of the same tag at the same index among that tag, the rest is appended), our clips swapped in, the
  GunworksGripAnim condition + m_ConditionPriority 100 added, transitions into replaced nodes copied to ours.
- Shipped into the mods' anims_X/Bob and AnimSets/player (main: Uzi + MP5K sets, 11 MB; Post-93: MP7, 5.7 MB).
  Lua: main `GunsOfTien/CompactStance.lua` (Gunworks.RegisterWeapon(fullType, { grip = { animId } }) at OnGameBoot,
  which only reaches GripAnim; `turnUpright`: the Bip01_Prop1 point (0 180 0) on the model script + DoParam
  TwoHandWeapon = true, at OnGameBoot / OnInitGlobalModData) for the Uzi, Mini Uzi, GoM's MP5K; Post-93's own file
  for the MP7A1 / A2. The turn applies in every hand clip, so the pistol reloads of the Mini Uzi (UziGrip), MP5K
  (GoM's handgun2) and MP7 (MP7A1) draw those guns upside down until their reloads are rebuilt on the stance.
  Not covered (rifle class fallback): walk / run / sprint / sneak-walk, vehicles (player-vehicle AnimSets), fence
  vaults, falls, sitting, emotes, ext fidgets. The MP7's folded foregrip (and the A2) use the unfolded-grip set.
- After the in-game test (user: "move the gun closer to the body without rotating the gun"): the hold slid straight
  back 4 cm (MP5K also 3 cm right; `idle_down.py` ID_MC) is the most before the gun's rear, high on the right chest,
  goes into it; the gun's mean stand-off (clearance.gap against chest + pelvis) drops 8.5 -> 5 cm (MP5K 10 -> 5.5).
  Closer needs the front end turned in (the gun angles slightly forward). The gun / magazine check must include the
  pelvis (`clearance.Body(arm_ob, BODY | {"Bip01_Pelvis"})`): the default body is the chest and up. Built in
  (`SETS[set]["closer"]`, applied to `Stance.hold_rel` in the character's frame); approved ("the closer is good now").
- Walking and running (user: "when walking and running, let's keep the gun closer still"): the hold adds vanilla's
  rifle drift relative to the chest, and vanilla carries its rifle out and up on the move (walk +4.5 cm out / +5 up,
  run +12 / +14, sprint +10 / +18, sneaking +11 / +20). `hold_at` keeps 20 % of the outward part and 40 % of the
  upward part (`DRIFT_OUT_KEEP` / `DRIFT_UP_KEEP`, env overrides for drafts); lowering only the outward part was not
  enough, because with the full rise the crossing left arm meets the chest and the de-clip pushes the gun back out.
  Result (gun's mean distance out from the idle hold): walk 5 -> 1.5 cm, run 12.5 -> 4, sneak 11 -> 2, sprint 11 -> 5
  (the sprint's arm swing still makes the de-clip push it out to 11 cm at times). Not while crouched (user: "The
  crouch Short SMG stance have a bad left arm"): the chest leans 53-85 degrees in the sneak clips (walk 14, run 43,
  sprint 40), and there vanilla's drift is what keeps the gun out in front of the hips; cut back, the gun sat in the
  belly and the left forearm crossed over it. Clips named Sneak / Sgun (`CROUCH_NAME`, 14) keep all of it; a lean
  threshold cannot split them (running 43, the sprint start reaches 64). That alone left the wrists broken (user:
  "the wrists are unnatural"): the hold turns with the chest, so a 53-85 degree lean took the right wrist to 70-85
  degrees of bend and the left to 60-70 (rig limits 50 / 45; the approved idle has the right at 41). Crouched clips
  now (1) turn the gun with vanilla's gun against the chest (`follow_turn`, its rotation change in the chest's frame,
  about our gun's own origin), then (2) `settle_turn`: a local search per frame over a turn about the grip (X, Y, Z,
  steps 8 / 4 / 2, at most 40) for the least `wrist_cost` of both hands, plus a little per degree away and a lot per
  hand falling short, (3) `plan_turns`: run twice (the second pass starting from the first's end), then smoothed
  (kernel 1-2-3-4-3-2-1, twice, circular for loops). Without the smoothing the search hopped between comfortable turns
  (up to 18 degrees a frame, a 16-degree loop seam); with it, at most 5 degrees a frame and no seam. Every crouched
  clip of all three sets: wrists within the limits (right bend 25-44, left 5-29 / twist 32-55, vanilla's own crouched
  shotgun twists 50), arms at most 1 cm in. The gun points down and forward more than the standing hold.
  Then (user: "the sneakrun seems to be snappy at the end of the animation and replaying it to start"): the clips
  loop exactly (pelvis-relative seam 0, no quaternion sign flips, the packs end at 3200 ticks like vanilla), and the
  gun moved smoothly; the arms did not. With all of vanilla's outward drift the hands sat at full reach (shoulder to
  hand 0.27 of the arm's 0.274), where a hand moving 1 cm swings the elbow 2.5-3 cm (upper arm 10-14 degrees in a
  frame, vanilla's at most 5): the elbow snapped twice a cycle, once at the loop. Crouched clips now keep 30 % of
  the outward drift and all of the upward (`CROUCH_KEEP`): reach 0.17-0.24 (vanilla 0.13-0.20; the MP5K's left
  0.23-0.27, its foregrip is 18 cm out, also at 0 %), elbow steps at most 1.4 cm (vanilla 1.5), the gun carried
  more level, muzzle forward. Tried and dropped on the way: a mean / per-frame-free gun turn, riding vanilla's gun
  rigidly, smoother turns and elbow swing hints (the rig's `swivel_hint`, kept: the swings were already smooth).
  Sneaking has two node families, both firearm-gated and covered: in the open (sneakidleRifle, sneakWalkRifle,
  sneakRunRifle) and by a wall (`nearWallCrouching`: sneakIdleLowRifle, sneakWalkLowRifle, sneakRunLowRifle).
- Coverage check (2026-10-23): every node gated on Weapon == firearm (vanilla 248, Gunworks 6) and the one rifle node
  gated only by its state (`shoveWithFirearm/firearm/FirearmShoveNoAim`, the shove without aiming: the game enters
  that state only with a gun; `GUN_STATE_NODES`), 255 nodes a set. Left on vanilla on purpose, as for any weapon:
  states with no rifle node at all (turning in place, 90 / 180 turns, climbing windows / walls / ropes, opening
  windows, hit / shot reactions, knock-downs, falls, death, corpse dragging, animals, fishing, fitness, beds) and
  the actions (looting, crafting, `AttachItem_Back` / `DetachItem_Back` with `Bob_Equip_Rifle_Back`): the gun bone
  follows vanilla's hand there, and the turned guns sit 4-9 cm off it (the bore turn).
- Node names in transitions match ignoring case (AnimNode uses equalsIgnoreCase; vanilla's transitions name
  "walkRifle" / "sneakIdleRifle" for the nodes "walkrifle" / "sneakidleRifle"). The inventory compared exactly and
  missed 4 transition clips (WalkSneakToStop_Sgun, IdleToWalk_Rifle, WalkAimRifleToWalk, ActionToSitIdle_rifle) and
  their copies aimed at our nodes; now lowercased: 244 clips, 248 a set with the reloads. Gun in the body over 2.5 cm after
  it: BiteReact_Rifle_R ~6.5, EmoteWipeRightLegRifle ~4, IdleAimRifle_Up75 2.7 (all the same with the full drift; the
  Up75 aim is vanilla's own), and new with it the failed running vault on the MP7 / MP5K sets (4-5 cm, one moment).
- Tracers off the barrel (user: "the projectiles do not line up from where the bullets are coming out"): the game
  shoots from the gun bone × the model's `muzzle` point without the model's `Bip01_Prop1` point (TienInspectWeapon
  CLAUDE.md), so the turned guns' tracers started 2 × the muzzle's z off the drawn barrel (MP5K 8.9 cm, Mini Uzi 4.8,
  MP7 4.1; the full Uzi is modelled upright and was right). Fix without Java: `turnUpright` turns them about their
  bore (point offset (0, 0, 2 × muzzle z), read from the model's `muzzle`), which also keeps the flash on the muzzle,
  and `compact_pack.py` moves the gun bone of those sets back by as much (`compact_animsets.TURNED_SETS`: set -> muzzle
  z), so the drawn gun stays in the hands. A set's clips only fit guns turned alike, so the Uzi set is packed twice:
  "Uzi" (the full Uzi) and "UziT" (`SOURCE_SET`: the Mini Uzi, the MP7A1 folded, the MP7A2; z -0.0222, the mean of
  -0.0238 and -0.0205, 3 mm either way), with its own reload nodes (GunsOfTienCompactUziT); +18 MB in the main mod.
- One-handed after equipping (user: "MP7 and mini uzi when equipped is using the handgun style. when i unfold stock,
  it corrects itself"): `TwoHandWeapon` alone still lets a gun sit in the right hand only ("Equip Primary", or any
  equip passing twoHands false), and a gun not in both hands is a "handgun" to `WeaponType`, so none of the stance's
  firearm nodes play. Gunworks' stock fold re-equips with `CallSyncHandWeaponFields` (both hands when
  `isTwoHandWeapon`), which is why folding fixed it. Every vanilla rifle and the full Uzi also have
  `RequiresEquippedBothHands = true` (instance field copied from the script at `InstanceItem`, not saved; forces
  twoHands in `ISEquipWeaponAction:new`, hides "Equip Primary"), as do all of GoM's two-handed guns (16 of 16
  assault rifles, 4 of 4 two-handed SMGs); only the guns we made two-handed (Mini Uzi, MP7s, GoM's one-handed MP5K)
  lacked it.
  Our Mini Uzi and MP7A1 / A2 scripts declared both flags for a while (user: "let's require them to be 2-handed").
- One hand allowed again (user, 2026-10-26: "when you hold MP7 and other guns we have in one hand, they were
  reversed ... they can be held in one hand, but they can also be held with 2 hands"): the turn is a Bip01_Prop1 point
  on the model script, so it applied in one hand too, where the pistol clips (which these models are made for) drew
  the gun upside down. Only the turned guns had it (Mini Uzi, MP7A1 / A2, GoM's MP5K); the full Uzi is modelled
  upright, the Micro Uzi, P90 and pistols are never turned, the SCARs, UMPs and M249 need both hands. Fix
  (`lua/shared/GunsOfTien/OneHand.lua`): `TwoHandWeapon` only (no `RequiresEquippedBothHands`: hotbar and Equip Two
  Hands still go to both hands, "Equip Primary" is offered), a second model without the turn per gun (`MINIUZI_1H`,
  `MP7A1_1H`, `MP7A2_1H` from the generators; `GunsOfTien.MP5K_1H` in `models_onehand.txt`, a copy of GoM's block
  that `OneHand.copyModel` refreshes from GoM's live script with `ModelScript:Load` at boot and world load: mesh,
  texture, every point but the turn), and every client swaps `setWeaponSprite` for a gun of its own players and every
  other player it sees while it is in the primary hand alone (back when it leaves that hand and on `OnSave`, so items
  keep the script's model; nothing is sent, the hands sync). Reload in one hand: a Gunworks handler with `matches`
  (tried before the full type index) per gun: the Mini Uzi the Micro's "UziGrip", the MP7s the old "MP7A1" pistol
  clips (restored from git, no hand magazine), the MP5K GoM's "handgun2" (style none, 1.296 / 1.296 / 1.0 s).
  Gunworks' `Animations.CallSyncHandWeaponFields` re-equips both hands for any two-handed gun after every magazine
  insert / eject, fold, part swap and, for guns in GoM's `AnimationsFiring` (the MP5K: `Bolt`), every shot, so it is
  wrapped to put back what the other hand held for these guns in one hand. The engine's one-hand rules for a
  two-handed weapon apply (`CombatManager.applyOneHandedDamagePenalty`: damage x `DAMAGE_PENALTY_ONE_HANDED_
  TWO_HANDED_WEAPON_MULTIPLIER` 0.5, in `IsoGameCharacter.processHitDamage`, ranged included; combat speed x 0.77).
  Renders of the one-hand hold: `HOLD_EVERY=1000 blender ... hold_preview.py -- <Bob> <out> miniuzi mp7 mp5k`
  (pistol clips, no turn: all three upright).
- Shooting and dry firing with Gunworks (in-game test: "shooting will move the left hand like vanilla way", seen
  firing an empty magazine): Gunworks sets the `FireMode` variable to `RealSingle` / `RealAuto` / `RealBurst` for every
  gun it fires, so vanilla's FirearmSingle / Auto / Burst / Empty* (FireMode Single / Auto / Burst / "") never play
  with it; its own six nodes do (F `AnimSets/player/ranged/firearm/Firearm(Empty)Real*.xml`, vanilla rifle clips,
  player only). Dry fire is no separate action: `ISReloadWeaponAction.attackHook` runs `DoAttack(0)` +
  `setRangedWeaponEmpty(true)` and the ranged state picks the Empty node (Java `WeaponEmptyCheck` only plays the
  click). `compact_animsets.MOD_ANIMSETS` adds Gunworks' AnimSets to the inventory (x_extends resolved against
  vanilla; its spear nodes extend nodes we lack and are skipped): 254 nodes, the same 240 clips.
- Then full coverage (user: "in known gaps, let's produce all the animations to match this"). Inventory
  (`compact_animsets.firearm_nodes` / `firearm_clips`): 248 vanilla nodes resolve to Weapon == firearm (player and
  player-vehicle), playing 240 clips (each node's own and 2D-blend clips, and its transitions into firearm nodes or
  with no target). 104 of them are generic (gestures, pains, signals, 2H-melee and 1H clips) played through bone masks
  that take the arms (25-100 %) but never Bip01_Prop1 from the clip: the gun bone comes from the state underneath, so
  those are converted on the plain hold (no drift) with the left hand free. All 240 are converted per set and every
  firearm node gets a copy per set (with Gunworks' six: 762 XML).
- One rule per frame (`compact_build.frame_pose`): aim clips (by name, and the vehicle aim clips) = vanilla but the
  left arm; others by how aimed vanilla's rifle is (its place relative to the chest between the idle and aim places,
  times its muzzle agreeing with the aim's: port arms sits near the aim place muzzle up), carried = the hold, between
  = both poses blended as the transitions; the left hand follows vanilla's on / off its rifle (gestures keep vanilla's
  arm). Declip then swings elbows, moves a carried gun forward along the chest's real forward (a bone's local axes are
  not the character's: measured once on the idle), then eases the left arm toward vanilla's own by the least amount
  that clears.
- Packing: every AnimationSet of a .x file is a clip (TienInspectWeapon CLAUDE.md), so each set ships as 7 files of
  40 clips behind one Bob mesh, every key kept (`compact_pack.py`, ~26 MB a set, main mod 85 MB, Post-93 31 MB). The
  game's importer (a jassimp harness) read 40 animations from a pack. Keys were first reduced (within 2e-4 / 2e-5,
  ~18 MB a set): in game the sneak run then jumped for one frame at every loop point (user: "snappy at the end of
  the animation and replaying it to start"; a 60 fps recording showed the arms and gun wrong on one frame every 43-44
  frames = one 0.725 s cycle; vanilla's M16 sneak run had none; the Uzi set packed with every key ran smooth). The
  clips' data looped exactly and the cause was not found in the game's code, so every key is kept
  (`COMPACT_PACK_LOSSY` = a clip-name regex still reduced, unset).
- MP7 sets by Gunworks `when`: the A1 with GunsOfTienPost93.MP7A1_Integrated_Foregrip_Deployed = "GunsOfTien_CompactMP7",
  otherwise (folded, and the A2) "GunsOfTien_CompactUzi" (the hand under the handguard sits within ~1 cm of the Uzi's).
- Reloads on the stance (`smg_reload.py` specs compact_uzi / compact_mp5k / compact_mp7: rifle rig on the set's own
  idle / aim clips, pistol-modelled guns turned with FLIP, places from scans for the stance's hand relation:
  `COMPACT_PLACES`): Uzi set work ch(0.04, 0.70, 0.08) / rack ch(0.10, 0.68, 0.10); MP5K the approved places, the
  lever taken from the left side (turn (15, 165, -75)); MP7 rack muzzle turned up and right so its rear T handle comes
  to the left hand (muzzle left, the arm crossed the chest 4-5 cm in), and its aimed rack comes off the aim
  (`rack_in_aim=False`; in the aim the handle is by the cheek, the hand went 8 cm into the face). Action nodes
  (`compact_animsets.write_reload_nodes`, player + player-vehicle): WeaponReloadType GunsOfTienCompact<Set>, magazine
  swap 10/36 (unload) and 30/45 (load), rack 12 / 19 (rackBullet before ejectCasing) / 22 of 36, the aimed rack back to
  IdleRifle_GoTCompact<Set> (the MP7's to both its sets) with the set's AimToIdle clip. Lua: Uzi.lua (Uzi, Mini Uzi;
  the Micro keeps UziGrip), CompactStance.lua (GoM's MP5K, replacing its handgun2 entry: Gunworks' registry replaces
  by id = full type), Post-93 Guns.lua (MP7s); all style "attachments" with the magazine shown in the hand (the MP7's
  old "no magazine in the hand" was for the pistol clips); `ReloadAnim.GunsOfTienPointMag` lists the animIds whose
  magazine part spec Uzi.lua's wrapper points at the magazine involved. The rig gives way silently when a key is out of reach (the gun moves to where the arms end):
  print `r.warnings` when drafting places.
- Aim in / aim out (user, 2026-10-23: "aiming in has a twisted wrist on the left hand. aiming out jitters the left
  arm"): a clip's rig takes its natural wrists from **its own file's bind pose** and its elbow directions from its
  first frame, and vanilla's files differ (forearm-to-hand bind: Bob_IdleRifle / Bob_IdleToAim_Rifle 60 degrees (L) /
  76 (R) off Bob_IdleAimRifle / Bob_AimToIdle_Rifle, Bob_WalkRifle a third). So AimToIdle solved its carried half
  against the aim's references: the left elbow flipped to a second solution at frame 8 (19-23 cm in a frame, all
  sets), stayed winged out with the wrist twisted 55-73 degrees and ended 7-9 cm off the idle clip; IdleToAim ended
  1-2 cm off the aim clip on the MP5K / MP7. Now (`Stance.refs`, `joins_idle_and_aim`) the two clips that join the
  idle and the aim solve carried frames with Bob_IdleRifle's references, aimed ones with Bob_IdleAimRifle's, blended
  between, the left elbow's swing steered from the carried solution's to the aimed one's, then smoothed with the ends
  pinned: elbow steps at most 4-5 cm (the raise's own speed), both ends equal to the idle / aim clips, and the game's
  cross-fade (sequence.py's blend, 0.5 s / 1.5x in, 0.3 s / 1.2x out) keeps both hands within 1 cm of the gun.
  Only these two clips changed (a wider rule caught 62, runs and sneaks among them); they were swapped into the
  packs in place (a rebuild of the idle / aim matched the shipped clips to 2e-6). No defect was found in the aim
  in beyond its end on the MP5K / MP7: its left wrist moves steadily into the approved aim, within vanilla's range.
- Encumbered walk (user, 2026-10-23: "the encumbered walk is not yet updated to match with the rest of the 'closer
  gun to the person' feel"): encumbered = WalkSpeed low = the walk blend's `Bob_WalkSlow_Rifle` corner (defaultWalk
  m_Scalar WalkInjury, m_Scalar2 WalkSpeed). Ours held the gun 10.9 cm out (the walk 1.4): the same per-file
  references swung the left elbow 65 degrees (the walk's 25), the forearm went 3.5 cm into the belly, and the
  de-clip pushed the gun forward to its 10-step (10 cm) limit without clearing it. 52 of 60 carried standing clips
  did that with their own references (limps, IdleRifleExt01-03, heavy breathing, IdleNoAim / WalkNoAim / strafe
  NoAim, walking backwards, sitting, bites, emotes; 10-13 cm out). `idle_refs_clear` now gives a carried clip
  (not crouched, not generic) the idle clip's references when they keep the left arm shallower on the plain hold
  (sampled, before de-clip); the walk, run and sprint stay on their own (shallower there; rebuilt identical to
  2e-6). Slow walk 1.3 cm out, the fidget 0.4, heavy breathing 1.0, walking backwards 1.8. Of the 72 carried
  clips 51 (Uzi) / 50 (MP7) / 48 (MP5K) switched, the sprint and sprint-into-aim among them on the Uzi / MP7 (11.6
  -> 5.2 cm at most); none came out further than shipped (compare a turned set's packed clip only after undoing the
  pack's gun-bone move). Still 6-10 cm out: the diagonal unaimed walks (WalkNoAim / WalkBwdNoAim _DiagL) and the
  left heavy limp on the MP7 / MP5K, sitting on the ground (9), vaults (5).
- Audit of every clip (2026-10-24; scratch scripts audit.py / audit_generic.py / eval_generic.py / node_audit.py,
  not in the repo): per clip and set, against vanilla's own clip, arms in the chest, the gun in chest + pelvis, the
  gun out on carried frames, each hand off its grip while vanilla's holds, wrists against the idle's natural range,
  the largest per-frame jerk of elbows, hands and gun, loop seams; nodes for conditions, ids, coverage, transitions.
  Artifacts to ignore: aimed clips keep vanilla's right hand (a butt strike moves the gun in it), a carried frame's
  right hand sits on a grip blended between the idle's and the aim's, reloads let go on purpose, and a **masked**
  node (emotes, pains, signals: `m_SubStateBoneWeights`, Bip01_Prop1 weight 0) takes the gun and the unmasked bones
  from the state underneath, so a generic clip can only be judged blended over it. Vanilla's own sneak walk nodes
  name a node `sprintRifle` that does not exist (it is `sprintFirearm`); our copies inherit it, harmless.
- Fixes from it (same day): (1) `Scorer` + the variant chooser in `build_clip`: each carried clip is built with its
  own and with the idle's references, each with and without elbow smoothing and `filter_poses` (the gun's place on
  the chest, each hand's hold and each elbow's place smoothed, then both arms solved again onto them, elbows steered
  to the smoothed places; smoothing bone rotations let the left hand drift 3-10 cm), scored as the audit does; the
  shipped choice is kept unless another scores better by more than 1. Jitter flags 108 -> 0 (tree walks 38 -> 2 cm
  of jerk, running bump 14 -> 4, sprint 11 -> 3), gun held out 137 -> 47, left hand letting go 58 -> 24, wrists
  40 -> 24; the approved idle, walk, run and every crouched, aimed and transition clip unchanged (1e-6). Traded:
  bite reactions and the shotgun run vault let the left hand go 3-4 cm more (their 11-16 cm jerk gone), the tree
  walks hold the gun 1.5-2 cm further out. (2) Masked generic clips are built once per (context, masks) they play
  with (`compact_animsets.generic_variants`: 126 clips -> 149 copies `<clip>__Stand / __Sneak / __Ground /
  __Chair`), each solved in the blended pose the game draws over the context's idle (`generic_masked_solve`: IK in
  the blended skeleton, each arm bone's local then un-blended through its mask weight, `unmask`); the node writer
  points each masked node at its own copy (604 node files, one line each). Right hand off the gun in the game's
  blend, median: standing 2.9 -> 0.5 cm, sneaking 14.3 -> 1.1, ground 11.8 -> 1.5, chair 7.1 -> 0.7 (vanilla's own
  rifle 7-15); left worst sneaking 24.7 -> 5.1. Left: 7 chair copies (wiping the brow, holding the head) 6-8 cm
  against vanilla's 3-4, whose masks leave the right hand bone to the chair idle. Sets are now 271 clips (28.4 MB).
  Partial rebuilds are assembled from the shipped packs (scratch assemble.py: unchanged clips extracted with the
  pack's gun-bone move undone, compact_pack.main, compact_animsets.build, CRLF kept).
- Sprint arm (user, 2026-10-24: "the full sprint animation ... there are times the left arm go in the body"): on the
  half of the stride where the right arm swings back the gun crosses the belly and the left forearm lay along the
  chest at CONTACT (0.021-0.022: the bone's centre line on the skin, half the forearm inside, more under a jacket),
  and the de-clip's body is the chest only, so the belly took the MP5K's 3.4-3.6 cm unseen; vanilla's sprint arm never
  touches (0.000). `compact_build.SPRINT_NAME` clips (Sprint_Rifle, SprintToStop_Rifle, SprintToAimRifle, standing)
  are de-clipped and scored against chest + pelvis to `SPRINT_CONTACT` 0.008: arm 0.021-0.034 -> 0.008 in every set,
  scores better on all three (gun ~1 cm further out on average). Fully clear (0.002) let the left hand slip 4 cm off
  the gun. IdleToSprint_Rifle keeps CONTACT (still 2.2 cm in, MP5K 3.6 in the belly for a moment): cleared even to
  0.016 its left hand jerked 2.5-3 cm a frame more than the shipped clip. The run (in the sprint node's blend at
  WalkSpeed 0.5) reads 0.015-0.022 too and was left as approved. Swapped into the Pack5 files in place (each clip
  rewritten as compact_pack.main does, gun bone moved for the turned sets; a round trip of the shipped clip was
  byte-identical).
- preview11.png (2026-10-24): four game characters in the stance (survivor + Uzi carried, police + MP5K aimed, a
  woman in a hoodie + MP7 sneaking, a soldier + Uzi running), `scripts/anim/render_stance_ad.py` (Blender: dressed
  from the game's own files, posed from the shipped clips; `OUTFITS` / `SHOTS`) then `make_workshop_art.py
  preview11`. How the game dresses a character (media/clothing/clothingItems): items with `m_BaseTextures` only
  (shirts, T-shirts, boots, shoes) are textures over the skin (`textures/Body/MaleBody01..`), items with
  `m_MaleModel` / `m_FemaleModel` are skinned meshes with a `textureChoices` texture (jackets, trousers, vests,
  hoodies; `TINT` items tinted), `m_Static` items (helmets) are static meshes on `m_AttachBone`, hair is a skinned
  mesh from media/hairStyles with `F_Hair_White` tinted. Body masks (parts hidden under clothes) were left out.
- A sandbox option to turn the stance off was built and dropped (user, 2026-10-26: "there's too much work"), its
  work discarded. The user wanted off to be a look only. What a one-handed (pistol class) gun would
  change in 42.21: the off hand free (flashlight, TienDualwield's dual handguns); vehicles (`CombatManager` ~2681: a
  driver with a two-handed gun hits nothing; `IsoPlayer` ~4389: a driver aiming a FIREARM loses control; passengers'
  angle penalties x1.5); reload times (Gunworks ends a reload on the clip's *Finished event in SP, times the server on
  the profile durations in MP); shot / shove timing (`m_TimePc` events of the node's clips); root motion
  (`doDeferredMovement`, Translation_Data). HANDGUN and FIREARM share attack types, damage, hit and crit rules, and
  Gunworks' reload `style` is visual only. The stash's way: keep the guns two-handed, a grip `GunsOfTien_PistolHeld`
  whose 255 nodes are the stance's again with vanilla's pistol clips (handgun twin node, else the weapon-agnostic one,
  a table for the shooting nodes; `scripts/anim/pistol_animsets.py`), clips differing in length or Translation_Data
  retimed to the rifle clip's span with its Translation_Data (49 of 191, 5.9 MB), reloads played to the stance's
  durations with `m_SpeedScaleRandomMultiplierMin/Max`. Left undone there: 96 masked nodes keep the rifle's bone
  masks where vanilla's pistol node has others (11 none), the 3 PvP `HitRGun*` nodes, an in-game test.
  Engine notes from it: `Anim2DBlend.speedScale` is parsed but never used (every 2D blend track runs at the node's
  speed, so only retimed clips can match per-clip lengths); the speed multiplier applies on top of a variable speed
  scale (`AnimLayer.startLiveNodeTracks`); vanilla's locomotion clips of every weapon class share length and root
  motion (walk 0.667 s / 0.945, run 2.094, sprint 2.756, sneak run 1.496), and the stance's clips keep vanilla's rifle
  Translation_Data exactly; B42 ballistics start at the drawn muzzle along the barrel
  (`BallisticsController.calculateMuzzlePosition`; targets near that line count as well as the reticle's), its
  `1 / (1 + muzzle offset)` spread scale only for RangeFalloff guns; GoM's .glb clips also carry Blender's stashed
  actions (a clip's length is the animation named like it).
- Gunworks grip cache (found 2026-10-26, fixed in ZomboidFixesB42 `*_GunworksGripSync.lua`): `GripAnim.lua`'s `lastGripByOnlineId` remembers the last grip set
  per online ID, not per character, and only writes the variable on a change. A character rebuilt with the same ID
  (a remote player back in range after the 5 s timeout, a relog, a respawn, another world without a Lua reload)
  never gets `GunworksGripAnim` again until its weapon changes: others see the turned guns in vanilla's rifle nodes,
  4-9 cm off the hands.

## Gun scale (2026-10-25; built 2026-10-26 in GunScale.lua, removed the same day: `docs/gom_gun_scale.md`)

- Sizes: vanilla's MaleBody.x is 0.98 units tall (a ~1.78 m man at ~0.55); vanilla's M16_Rifle.x 0.546 long = 0.54
  of 1006 mm (true to the body), M9 0.70, pump shotgun / MSR788 ~0.60-0.65. GoM's rifle-stance guns: median 0.63
  (0.53..0.73), pistols and SMGs ~0.70; the M16A2 0.60, MP5A2 0.73. Measured by `scripts/scale_audit.py` (Blender)
  + `scripts/scale_audit_report.py` (real lengths and variants in its `REAL` table).
- Vanilla's left palm (between `Bip01_L_Hand` and `Bip01_L_Finger1`, in `Bip01_Prop1` = gun space) does not move
  through a clip: Bob_IdleRifle / Bob_WalkRifle y 0.218 z -0.004, Bob_IdleAimRifle y 0.204 z -0.021 (the right hand
  at the grip origin). On vanilla's rifles the gun's underside there is 1.1 cm above it idle, 2.8 aimed; GoM's M16s
  match that exactly, its MP5s sit ~2 cm higher (the hand floats).
- Model `scale` (42.21 jar): `ModelInstance.applyModelScriptScale` copies `ModelScript.scale` into the instance when
  it is created; `AnimatedModelInstanceRenderData.transformToParent` (in-world characters too, via
  `ModelSlotRenderData`) starts a child from the parent's xfrm, which ends with the parent's scale, so weapon parts,
  the muzzle flash (`EffectsManager.initMuzzleFlashModel`, a child at `muzzle`) and their attachment offsets all scale
  with the gun about its origin. Floor items (`ItemModelRenderer`): inverse `world` point, mesh, then the scale, then
  the parts: the `world` offset is not scaled. `BallisticsController.calculateMuzzlePosition` →
  `ModelInstance.getAttachmentWorldPosition` = bone transform x the raw `muzzle` offset, no scale. GoM's muzzle
  devices hang on `canon`, not `muzzle`. `ModelScript.Load` without `reset()` (only a re-declared block resets) keeps
  mesh and points, and its `scale` key sets the scale; `ModelScript` is `@UsedFromLua`, the `scale` field has no
  setter (`scaleAttachmentOffset(f)` multiplies every point). Gunworks' reload magazine is an attached item at a
  location named `Bip01_Prop2` (`ReloadAnim/AttachLocations.lua`), drawn with the magazine's own model.
- Which model a gun draws for a part is in the **gun's** item script (`ModelWeaponPart = <part item> <model> <self
  point> <gun point>`, one line per part), so a gun can be given a part model of its own. GoM puts its `magazine`
  point at the same offset on every gun of a family (all seven ARs 0.1015 / 0.0144, the four MP5s 0.1191, AK-74 /
  AKS-74U 0.1238, G36 / G36C 0.1101): one receiver size per family. FNC, FAMAS and SCAR-L take STANAG magazines
  on receivers of their own. GoM's FAMAS is an F1 (small trigger guard), which really takes only its own 25-round
  magazines (STANAG came with the 1994 G2); GoM gives it STANAG for gameplay. Rule (user, 2026-10-26): guns sharing
  a magazine share one scale (`docs/gom_gun_scale.md`).
- Where the scale sits (42.21): an attached / held model is parent bone x parent point x **the model's own point of
  the same name** x mesh transform x `ModelInstance.scale` (`AnimatedModel$AnimatedModelInstanceRenderData
  .transformToParent`; `invertAttachmentSelfTransform` is false); a floor item is rotation x inverse `world` point x
  mesh x scale (`ItemModelRenderer.init`, HandWeapon floor model = `getStaticModel()` = the WeaponSprite). So a
  gun's own placing points (`world`, holsters, back, `Bip01_Prop1`) are not scaled, while points parts hang from
  are (the child starts from the parent's xfrm, scale included). `GunScale.lua` (removed) scaled the placing points' offsets
  by the same factor (T(s o) R S = S T(o) R), so the gun scales about the body point / floor spot. No GoM or Guns
  of Tien gun mesh node has a translation, so the mesh transform does not shift that centre. ModelScript has no
  `scale` getter and Kahlua does not read its public field; GoM's gun models set none (the `scale = 1.1703` in
  DOUBLEBARREL is its `shellholder` point's).
- Gunworks' reload magazine in the left hand (`ReloadAnim.attachReloadMagazine`) needs the handler's `magItem`;
  GoM's `magazineProfile` handlers have none, so only our compact stance guns show one.
- **Guns of Tien's own guns are drawn at the M16A2's proportion, in their meshes** (user, 2026-10-26: "fix our own
  guns and remodel and resize them from the model itself and not the scale"): every builder's K = 0.000603 game units
  per real mm (was 0.00072 for the SMGs, P90, MP7 and pistols, 0.00065 for the M249 and SCARs), `K_OLD` kept to scale
  the GoM-convention floor points (`world`) with the gun. Everything measured in mm follows K; offsets written in game
  units for GoM's parts (rail standoffs 0.0055, bipod 0.0006) stay. The builders that import `build_mp7.py` as their
  kit set `kit.K` themselves. The loose belt links (`build_links.py`) stay at 0.65: floor items next to GoM's rounds.
  The Mk9 and its mount device stay at GoM's SMG size for GoM's MP5s; our Uzis and the UMP9 draw them through
  `Mk9_Suppressor_GoT` / `SMG9_Muzzle_Mount_Device_GoT`, the same mesh with `scale = 0.8375` (gen_scripts.py
  `GOT_PART_SCALE`; a part model's own `scale` scales it about its origin, here its `canon` point). GoM's STANAG
  magazines (meshes at 0.65) are drawn in the SCAR-L and M249 through `GunsOfTien.<mag>_GoT` (GoM's mesh, scale
  0.9277; gen_scripts.py `stanag_got`, from GoM's current STANAG models since 2026-11-23), and the M249's reload shows the hidden item `<mag>_Hand` with that model in
  the left hand (M249.lua swaps `ReloadAnim.resolveReloadMagItem` for the call of `attachReloadMagazine`, which looks
  it up on the table at call time); GoM's own ARs keep GoM's size. GoM's parts
  on our guns (optics, lights, lasers, foregrips, GoM's suppressors) keep GoM's sizes. Icons are framed to the icon box,
  so they barely change. Animations: hold_preview.py reads the MP7 and Uzi points and their size factor (MP7_S,
  UZI_S) for the stance's support places and parts; compact_animsets.TURNED_SETS takes the muzzle z from the points
  (UziT = the mean of the Mini Uzi's and the MP7's); smg_reload.py, m249_reload.py and p90_reload.py take K from the
  points files and scale offsets measured on the gun, never the hand's own contact offsets (`hold_fix`, CONTACT).
  The guns on vanilla's or GoM's clips (SCARs, UMPs, Five-seveN, UCP) needed no new clips. A HEAD worktree (`git
  worktree add`) runs the old-size pipeline for like-for-like comparisons.
- **GoM's MP5 family at the Uzis' proportion** (REMOVED 2026-11-23, user: GoM rescaled its MP5s itself; everything
  below is history, see "Guns of Marz's November 2026 update, followed") (user, 2026-10-27: the 9x19mm SMGs share the
  Mk9, so they must be one size; "based on Uzi's"): `scripts/build_mp5.py` (Blender, seconds) scales GoM's own MP5 / MP5SD / MP5A2 / MP5K meshes
  and its five MP5 magazines by one factor about the model origin (`GunsOfTien_MP5.fbx`,
  `GunsOfTien_MP5_magazines.fbx`, GoM's node names and UVs) and writes GoM's points times it to `mp5_points.json`;
  `gen_scripts.py mp5_family()` declares GoM's 15 model blocks again (`zz_GunsOfTien/models_mp5.txt`, `module
  MarzGuns`) with our meshes and GoM's textures. **The folder must sort after GoM's `MarzWeapons/`**: 42.21
  `ScriptManager.Load` gathers every mod's script files into one list sorted by lowercase path under media/scripts
  (`template_*` first; vanilla's list before the mods'; mod order plays no part), so under `GunsOfTien/` the file
  loaded before GoM's `marzweapons/models/weapons/smgs.txt` and GoM's blocks reset all of ours: from 2026-10-27 to
  10-28 the whole resize never reached the game (GoM's meshes, muzzles and magazines, no `canon` for the Mk9), which
  showed only when the MP5K's upright model (our own name, so not replaced) carried GoM's full-size bolt sticking out
  ahead of its muzzle (user's video, 2026-10-28). A later block of the same name resets mesh, texture, scale and the name
  (`ModelScript.reset`, decompiled 2026-10-27; `getName()` is then nil, as on Plysken's re-declared body models) but
  keeps the attachment list, so every point is written. GoM's items and their ModelWeaponPart lines are untouched.
  The factor: GoM draws the family consistently at ~0.72 of real size (MP5A2 0.726 of Wikipedia's 680 mm, MP5K 0.721
  of 325 mm), so SCALE = 0.603 / their mean = 0.8332 (MP5A2 then 0.605, MP5K 0.601); the doc's earlier -13% rested
  on an unsourced 700 mm for the MP5 (modernfirearms.net's 660 mm, retractable stock extended, gives GoM's MP5 0.738).
  Our earlier fixes of these models moved into the JSON before scaling: the MP5 / MP5A2 muzzle at the barrel's end (out
  of MuzzlePoints.lua) and their `canon` for the Mk9 (out of Suppressors.lua's run-time point); the Mk9 and its mount
  are drawn on them through the `_GoT` models, one size on every gun. GoM's shared parts (rails, optics, foregrips,
  lights, lasers) keep GoM's size (user, 2026-10-27). GoM's MP5 is named "MP5A3 Submachine Gun" (retractable stock;
  the MP5A1 has none; translation override in gen_scripts.py `MP5_NAMES`). Not redone: the MP5K's compact stance clips
  and reloads are solved for its old size (compact_animsets.TURNED_SETS MP5K -0.0445, now -0.0371: the gun drawn
  ~1.5 cm off the hands, its foregrip 3 cm nearer the grip than the left hand's place; user: "we'll judge later"),
  GoM's Hot Brass ejection offsets for the four (relative to the player), the MP5 reloads (GoM's MP5 clips; the
  magazine well is 2 cm nearer the grip).
- **Fit audit** (`scripts/fit_audit.py`, `--solve` for point shifts): every part placement on our guns against the
  same part on GoM's guns, measured against the body **plus the gun's rail and mount parts** (GoM fits rails and
  mounts as parts, so its optics float 1-3 x 0.001 above its bare bodies; without them our rail-in-body guns all
  looked sunk). Inside test by ray parity in three directions (GoM's meshes are double-sided, face normals do not
  tell). Our points were derived from GoM's own part relations (scope 0.0032 under the rail top, foregrip 0.003
  above the rail bottom, as on GoM's MP5), so they agree; the one exception, the PSO-1 on the UMPs, is drawn through
  `PSO1_Scope_UMP` with its own `scope` point raised. A part model's own point named like the gun's point is applied
  after the gun's (`T(o) R` of the gun's, then the part's), so a per-gun copy of a GoM part can be offset that way.
- **Short guns on vanilla's rifle clips**: vanilla holds the left palm ~0.22 ahead of the grip (an M16's handguard).
  `scripts/anim/rifle_hand.py` rebuilds every rifle clip whose left hand holds the gun with the palm's place scaled
  about the grip (vanilla otherwise; faded off where vanilla's hand leaves the rifle), packed and noded as a compact
  set (`GunsOfTien_Compact<Set>`, Gunworks grip registry): the UMPs ("UMP", 116 clips, 8.3 MB). Since 2026-10-27 the
  set's packs (which also hold the UMP's four reload clips) and its 255 stance nodes (`*_GoTCompactUMP.xml`) ship in
  the main mod, because GoM's MP5 / MP5A2 / MP5SD use it too (user: rifle stance for the full-size MP5s, the MP5K in
  the short SMG stance; CompactStance.lua registers them): at 0.8332 of GoM's size their handguard sits where the
  set's palm (vanilla's x 0.8375) goes, so the hand lands where vanilla's held GoM's own MP5 (stills 2026-10-27,
  hold_preview.py `mp5` on rifle_hand.py's idle / aim). The UMP's reload nodes (`*GunsOfTienCompactUMP_GoT.xml`) stay
  in Post-93; clips are found by name from any mod. Rebuilding the set: pack and write nodes into the main mod's
  media. GoM's own reload clips
  are glTF from a Blender rig whose bone axes differ from the .x files' and whose first frame is no vanilla pose, so
  they cannot be retargeted by our pipeline (no shared pose to take the per-bone axis offsets from).
- compact_build's variant chooser also scores `+filter+declip` (the filter re-solves arms without the de-clip; the
  MP7's diagonal walk had its left arm 3.9 cm in after it).
- Hot Brass offsets are in tiles from the player (`forwardOffset` along the facing): a gun resized about its grip
  moves its port by (1 - s) x the port's distance ahead of the grip x 1.5 tiles a game unit.

## Research reference

Paths below: W = `~/Library/Application Support/Steam/steamapps/workshop/content/108600`,
F = `W/3722064198/mods/Gunworks_gang_framework/42.13/media`, G = `W/3722134990/mods/GunsOfMarz/42.16/media`,
V = `W/3773834525/mods/MarzVanillaGuns/42.18/media` (Vanilla Weapons Plus Gunworks Edition, a worked example of an
outside mod adding ammo), H = `W/3802070967/mods/HeavyOrdnance/42.19/media` (another),
HB = `W/3610677934/mods/Hot_Brass_Visible_Casing_Ejection_Framework/42.15/media` (mod id `HBVCEFb42`). Traced
2026-10-14 from the files, nothing run in game yet.

## How a round works in Gunworks + GoM

- **AmmoType**: `AmmoType.register("ns:name", "Module.Item")` in a mod's own `media/registries.lua` (F, V and H each
  ship one; the namespace need not be the mod id). The second argument is the item key: vanilla reload code finds
  bullets by `getAmmoType():getItemKey()` (`ISLoadBulletsInMagazine` ~14/58/127), so it must equal the round's full
  type. Each round needs its own enum (`Ammo.AmmoProfileSetter` skips when `weapon:getAmmoType() == enum`, Ammo.lua
  ~297). Do not touch `SWMG_AmmoTypes` inside registries.lua (load order); later shared Lua can.
- **The real rounds are `SWMG.*`** (F/scripts/AmmunitionLibrary/ammo.txt, placeholder look); GoM restyles them at load
  with `GunworksUtils/itemAdjustments` `AdjustAmmunitionStats` (G/lua/shared/MarzWeapons/Hooks/AmmoPatch.lua).
  GoM's `MarzGuns.*_Bullet` scripts are orphans. A new mod's rounds can live in its own module, final values written
  in the script (DisplayCategory Ammo, ItemType base:normal, Weight 0.0085 / 0.009 / 0.012, count 5, MetalValue 1,
  Tags base:ammo). **Every round needs `AmmoType = ns:name`** (its own id, never `base:...`): tracer settings are
  loaded only for AmmoTypes some item script names (`Item.resolveItemTypes` ~3147), and
  `IsoBulletTracerEffects.createEffect` (~95) reads them for the gun's current AmmoType with no null check, so a
  round without it most likely throws on every shot. GoM's ItemPatcher adds any item with a vanilla AmmoType to a
  family.
- **Families** (F/lua/shared/WeaponSystems/Utils/Ammo.lua): `RegisterMultipleAmmoFamilies` **appends** to an existing
  family (same `type` replaces in place, ~237-250); family order is the default reload priority
  (`GetOrderedBulletTypesForFamily` ~143-167), so register after GoM. `RegisterAmmoStats` overwrites by profile name
  (use unique names). `RegisterRestoreStats` is a set; GoM's list covers MaxDamage, MinDamage, MaxRange, MinRange,
  CritDmgMultiplier, ProjectileCount, MaxHitCount, CriticalChance, PiercingBullets, SoundRadius, SoundVolume,
  RackAfterShot, ConditionLowerChanceOneIn, MuzzleFlashModelKey.
- GoM profiles `762x39mmAmmo`, `9x19mmAmmo`, `9x39mmAmmo`, `45ACPAmmo`, `545x39mmAmmo` are named in the families but
  **defined nowhere** (no stats = base stats). Defined: the 5.56 set (G/.../Registries/Ammunition.lua 257-299),
  7.62x51 civilian, 12ga slug, 40mm, `38SpecialAmmo`.
- **Family members** (Ammunition.lua 27-156): 7.62x39 = `762x39Magazine30/75`, `SKS` (AK47 feeds from the
  magazines); 9x19 = the M92FS / M93R / HIPOWER / P226 / MP5 (all MP5s) / TEC9 / VP70M magazines; 9x39 =
  `9x39Magazine30` (ASVAL); .45 ACP = `COLT_SINGLE` + M1911 / USP / THOMPSON / MAC10 magazines.
- **Which round loads**: per-player order `GunworksAmmoPref[family]` (AmmoLoaderUI drag), `GetAutomaticReloadAmmoType`
  (R reload, `Magazine.reloadMagazine`); context menu, radial and AmmoLoaderUI list family members by the item's
  display name and texture. `MagazineAmmoProfileSetter` / `AmmoProfileSetter` set the AmmoType (MP: `SWMG`
  `magazineAmmoProfile` / `ammoProfile` commands). modData `AmmoList` (saved) holds one full type per round, last =
  next; the attack hook (CustomSystemHooks.lua ~722-762) applies that round's profile on every shot. A gun's /
  magazine's `ammoType` is not saved (rebuilt from the script).
- **Stat layers** (StatsFactory.lua ~257-309): base = shadow item with all attachments, then each active layer's
  modifiers; `Multiply` multiplies, `Set` overwrites. Ammo and suppressor (`AttachmentCustomStats`, ×0.3 radius and
  volume) multipliers stack (subsonic 5.56 + suppressor = ×0.15). Layer order between Ammo and CustomStatsAttachments
  is UNCONFIRMED (matters only for `Set` conflicts).
- **Boxes / cartons / crates** (G/scripts/MarzWeapons/items/ammunition/ammo_boxes.txt): every calibre and every
  5.56 variant has all three. Box sizes: 7.62x39 and 9x39 = 20 (`OpenBoxOf20Bullets`, tag
  `marzguns:ammobox20`), 9x19 and .45 = 50 (`OpenBoxOf50Bullets`, `marzguns:ammobox50`), 12 gauge = 25
  (`OpenBoxOf25Bullets`, `OpenShellsBox` action; packing = `place25BulletsInBox`); carton = 12 boxes, crate = 4
  cartons. Weights: box = 0.9 × its rounds (GoM's `AmmoPatch.lua` round weights), carton = 0.8 × 12 boxes, crate =
  0.8 × 4 cartons, each rounded to 3 decimals, so every packing step is lighter per round; every one of ours
  follows it (user, 2026-10-25: packing must always pay; Post-93's `packed_weights`, link boxes 0.9 of their links).
  Round weights: GoM's `AmmoPatch.lua` is about 0.0007 per real gram of the cartridge (5.56x45 12 g = 0.0085,
  7.62x51 24.5 g = 0.0165, .50 BMG 114 g = 0.08); ours use the same scale (2026-11-11, 3.11.2: 5.7x28 6.0 g = 0.0042,
  4.6x30 6.6 g = 0.0046, M27 link 2.0 g = 0.0014, M13 link 4.35 g = 0.003; they had been grams / 1000).
  GoM's recipes (G/scripts/MarzWeapons/recipes/ammunition.txt) use closed `itemMapper` lists, so an
  outside mod cannot join them: own tags (`ItemTag.register` in registries.lua) and own recipe names, as V does
  (`OpenBoxOfBullets20_mvgi` etc., V/scripts/MarzVanillaWeapons/items/recipes.txt).
- **Loot**: GoM gives the 5.56 variants **no loot at all**. Its ammo comes from `ItemInsertion.lua`
  (`Distribution.Insert(baseItem, chance, tables, newItem)` relative to vanilla boxes on `OnPostDistributionMerge`,
  F/lua/server/Distribution/Functions.lua), spawner items (`require("MarzWeapons/OnCreate/ItemSpawnerTable")
  .ItemSpawnerMap`, positional bonus groups; adding to an `items` list dilutes the base box) and
  `VanillaReplacerTable.VanillaAmmoMap` (alternatives = random choice). `9x39_Box` is in one spawner only (~1265).
  Sandbox `MarzGuns.LootMultiplier`, `VanillaAmmoReplacement`.
- **Tooltips**: `require("MarzWeapons/ItemTooltipsTable").tooltipsPergun[fullType] = { lines }` (client, hard-coded
  English in GoM; looked up at render time).
- **Hot Brass** (guarded by `getActivatedMods():contains("HBVCEFb42")`, `require("SpentCasingPhysics/Init")`):
  `RegisterCasingToAmmo` keyed by item key (no entry = no casing on fire), `RegisterPressureProfiles` keyed by
  **profile name** (GoM: subsonic 0.25, AP/HP 1.1, +P 1.7, civilian 0.7), `RegisterItemSound` by ejected item type.
  Example: G/lua/server/MarzWeapons/HotBrass/CustomParams.lua.
- **Art**: GoM icons are G/textures/`item_<Name>.png`, 32×32 (`Icon = <Name>`); round models are submeshes of
  `models_X/worlditems/Ammunition/Rounds.fbx` (`mesh = Worlditems/Ammunition/Rounds|762x39_Round`, scale 0.015) with
  128×128 textures in G/textures/worlditems/Ammunition/Rounds/; boxes use vanilla meshes (`WorldItems/RifleAmmoBox`
  0.6, `HandGunAmmoBox` 0.4) with 64×128 textures in .../Ammunition/Boxes/; cartons use vanilla parcel icons.
  Our art: `scripts/make_art.py` (Python 3 + Pillow, reads GoM's PNGs/meshes, writes every icon and texture;
  `--sheet P` contact sheet, `--fit` re-fits icon cameras). Found while making it (2026-10-14): round textures are
  shared per family (762x39 / 9x39 / 7.62x54 = `Russian_Steel_Round_Base`, 9x19 / .38 / .30-30 =
  `Pistol_Standard`, .45 = `Pistol_Medium`, 5.56 / .30-06 / 7.62x51 = `Nato_Round_Base`, .308 / .223 =
  `Nato_Round_CIV`) and every round submesh uses one UV layout: bullet island = texels x 30-100, y 3-30 (point at
  the top). GoM's variant paint covers f >= 0.28 of the bullet (f 0 = case mouth, 1 = point, along the mesh's
  Y axis). Icons are renders: rounds ≈ yaw 269.5 / roll 45 views of the submesh, every rifle box the same
  RifleAmmoBox view, but GoM's .30-30 icon shows Nato colours while its model uses Pistol_Standard. GoM's 5.56
  boxes: accent band (green L in 556x45_Box) → light variant colour, fine-print panel (x 31-46, y 6-73) → label
  ("subsonic rounds", "FULL METAL JACKET" on AP, "HOLLOW POINT", "[P+]"). Shells: buckshot = red hull / green
  box, slug = green hull / red box; the yellow shell texture is only the unused .410 model.
  Post-93 4.6x30 / 5.7x28 art: `scripts/post93/make_ammo_art.py` (imports make_art). GoM has their round meshes
  (`46x30_Round`, `57x28_Round`, same 206-triangle family and UV layout as `556x45_Round`) but no icons, so icons are
  rendered: GoM's 5.56 icon camera, colour/shading learned from item_556x45_Round_Base vs Nato_Round_Base (hue kept,
  saturation ×0.86, value ratio by screen-space normal; GoM icons ≈ texture slightly desaturated, edge pixels alpha =
  coverage and colour × ~coverage). GoM's handgun box icon: only the 9x19_Box panel (eagle, calibre text), the side
  print and the tray show; the lid flap sticker barely does.
- **Other keys by full type**: `RateOfFire.RegisterSpreadAmmoModifier` (item key; GoM's own one uses
  `MarzGuns.556x45_Bullet_Overpressured`, which never matches: a GoM bug), Ammo Maker `ammoMakerAddAmmoTypesMap0..9`
  (GoM and V both write Map0), ItemArrange `IA.arrangables`.

## Ammo Maker (workshop 2788256295, mod id `ammomaker`, optional)

- **Casing clean-up taken over** (2026-11-30, `server/GunsOfTien/CasingCleanUp.lua`): Ammo Maker's EveryTenMinutes
  `itemCleanUp` split and checked every entry of `ammoMakerDroppedCasings` each run (~160 ms on the server, Zomboid
  Fixes' profile) and kept entries whose casing was picked up from a square with other items. At
  `OnInitGlobalModData` Guns of Tien moves that list (and its own old `GunsOfTien_DroppedLinks`) onto one queue in drop
  order, empties it, and wraps `ammoMakerItemCleanUpAddModData` (outside BeltLinks' wrapper, which still takes links);
  a run handles only due entries from the head, unloaded squares wait per chunk until `LoadChunk`. Same lifetime and
  match as Ammo Maker's. Offline check: `tests/cleanup_test.py`.
- **Optional, the way GoM does it** (user, 2026-10-24: Marz asked for it). GoM only ships a Lua table
  (`MarzWeapons/ammomaker_apiTablesGoM.lua`, `ammoMakerAddAmmoTypesMap0`) and uses Ammo Maker's own placeholders, so
  it has no Ammo Maker script at all. Ours keep scripts that must load without it (42.21, traced 2026-10-24):
  an unknown `timedAction` throws in `CraftRecipe.OnScriptsLoaded` and an `itemMapper` naming a missing item throws
  in `OutputMapper.OnPostWorldDictionaryInit`; both are caught by `ScriptManager` around the **whole** pass, so every
  recipe after ours would break. An unknown item in an `inputs` line is only skipped (an error in `-debug`). So the
  placeholders use `GunsOfTien_MakeAmmo` / `GunsOfTien_ProduceAmmo` (copies of its MakeAmmo / ProduceAmmo,
  scripts/GunsOfTien/timedactions_ammomaker.txt; Post-93 uses them too), the soft point recipe is an empty placeholder
  that shared/GunsOfTien/AmmoMaker.lua fills with `recipe:Load` at OnInitGlobalModData only with Ammo Maker (after
  its handler, so a part recipe it hid, `getOnAddToMenu() == "False"`, stays hidden), and without it both
  AmmoMaker.lua files hide every recipe of ours that needs it the way its `updateRecipesInactive` does (inputs and
  outputs cleared, `{ OnAddToMenu = False, NeedToBeLearn = True, }`; the crafting lists call OnAddToMenu through
  `callLuaBool`, a missing function = false = skipped) and move the belt link recipes from its `AmmoMakerParts`
  category to vanilla's `Welding`. A hidden recipe still adds its category: a crafting window's category column is
  every category of its queried recipe list (42.21 `BaseCraftingLogic.getCategoryList`, no OnAddToMenu / learned
  test), and the tag index is built before Lua runs (`CraftRecipeManager.Init` from `ScriptManager`), so an empty,
  untranslated "AmmoMakerAmmo" showed without Ammo Maker (reported 2026-11-05). `GunsOfTien_HideAmmoMakerRecipe`
  (main AmmoMaker.lua, Post-93's uses it) also moves each one to the commonest vanilla category of its tag
  (InHandCraft Miscellaneous, AnySurfaceCraft Weaponry, Furnace / PrimitiveFurnace Blacksmithing). Presence test: its global `ammoMakerAmmoData` / `ammoMakerAmmoParts` (its shared
  files load before ours through `loadModAfter`). The parts' items still name its world models (unreachable
  without it: only its loot code and these recipes make them).

- API (its server/ammomaker_apiFunctions.lua, OnPreDistributionMerge): global tables `ammoMakerAddAmmoTypesMap0..9`
  of `{ modId, itemType, ammoType }` are appended to `ammoMakerAmmoTypes[itemType]` (GoM and Vanilla Weapons Plus both
  write Map0, so one overwrites the other; this mod takes the first free slot from 9 down).
- Recipes (shared/ammomaker_recipeManager.lua, OnInitGlobalModData): for each active item, `Make<ammoType>` /
  `Produce<ammoType>` craftRecipes (placeholders in a script, module Base, empty inputs / outputs) are filled with
  `recipe:Load` from `ammoMakerAmmoData[ammoType]` (`grainsAmount`, `bulletType` / `bulletCount`, `casingType`,
  casing models / icons, `bulkCrafting`, `dropExtraData`). **One recipe per ammo type**: two items on the same type
  overwrite each other (`pairs` order), so every round needs its own type. Unused types' recipes are hidden by
  `updateRecipesInactive`.
- `ammoMakerAmmoData` is a plain global table: new types are copies of a calibre's base type with another bullet part
  (parts in shared/ammomaker_ammoParts.lua: `BulletRifleS/M/L`, `BulletHandgunS/M/L`, each with `AP` / `HP` / `TR`,
  `Balls00`, `Slug12`...). Existing types used here: `762x39AP`, `9x39AP`. Added (shared/GunsOfTien/AmmoMaker.lua):
  762x39SS, 762x39SP, 9x19ParaSS / HP / PPP, 45ACPHP, 45ACPP, 3006SpringSP, 308WinSP, 12Bird.
- Ammo Maker makes projectiles two ways: **cast** in a part mold at a furnace (standard bullets, one mold per size
  class Rifle / Handgun S, M, L; AP bullets from the same mold in steel; Balls 00; slugs), where the casting uses the
  mold up and gives a blank Mold back that `MakeMoldBullets` re-imprints from a kept sample (the recipe is generated
  from every active part's `moldType`); or **converted** from a standard bullet (hollow point = standard bullet +
  Small File Set kept; tracer = + pyro paste). Everything is cast from iron / steel scrap, not lead. `Balls00` is a
  drainable pouch (UseDelta 0.01, 100 uses; a 00 shell takes 10); `MakeBalls00` gives 3 pouches.
- This mod's parts (scripts/GunsOfTien/items_ammomaker_parts.txt, entries in `ammoMakerAmmoParts` from
  shared/GunsOfTien/AmmoMaker.lua): `BulletRifleSSP` / `BulletRifleMSP` (soft points, converted: standard rifle
  bullet + Small File Set, "dum-dum" filing) and `Birdshot` (a pouch like Balls 00, poured with vanilla's unused
  `Base.Strainer` + water at a furnace, no mold), each with a box for Ammo Maker's generated pack / unpack recipes
  (its loot code inserts every "Shotgun" part's `boxType` unchecked). Fluid input at a furnace (entity) recipe is
  written like vanilla's pottery wheel: `item 1 [*] mode:keep flags[ItemIsFluid;HandcraftOnly]` +
  `-fluid 0.5 categories[Water] mode:mixture`.
- **Powder follows Ammo Maker's own pattern, for balance (user, 2026-10-15)**, not real charges (its "grains" are
  not real: 7.62x39 is 50): its 5.56 variants have subsonic `556x45SS` 35 (x0.7 of 50), overpressured `556x45OP` 70
  (x1.4), and HP / AP / TR the standard charge. Ours: subsonic x0.7 (7.62x39 US 35, 9x19 147gr 7, 4.6x30 10, 5.7
  SB193 8), +P+ x1.4 (9x19 14), .45 +P a milder x1.2 (19); hollow / soft points, steel core, SP-6, birdshot, SS197SR
  keep the standard charge.
- **Recipe books (checked 2026-10-15):** Ammo Maker gates only casings (`MakeCasings*` / `MakeHullsShotgun*`,
  `NeedToBeLearn = True`, taught by the "Ammo World" magazines May / April / March / February / January 93, one per
  casing shape, `magazineLearnedRecipes` in its recipeManager) and the reloading press parts (one manual). Round
  assembly (`Make<type>` / `Produce<type>`) and bullets / shot (`MakeBalls00`...) need no book; ours match
  (`NeedToBeLearn = False` everywhere), and each new type keeps its calibre's casing, so the casing gate applies.
- **Permission** (2026-11-21): Ammo Maker's file headers forbid extending it, or sharing its code with AI tools,
  without its author's (STIMP_TM's) permission; the user has it.
- **Part cartons and crates** (user, 2026-11-21; built, not played; 3.19.0): Ammo Maker packs 25 parts into a box
  or bag (its generated `PackAmmoParts` / `UnpackAmmoParts`: `item 25 [<parts>] flags[IsFull;ItemCount;IsExclusive]`
  from every active part's `boxType` / `bagType`) and stops there. Ours: 15 boxes or bags of one kind = a carton,
  5 cartons = a crate (user's numbers), both ways, player-made only, never loot. Every part box and bag of Ammo
  Maker 42.20 (42 boxes + 12 bags of fired casings / hulls) plus our three, 114 items `GunsOfTien.<box type
  without "ammomaker_">_Carton / _Crate`, named in Ammo Maker's style ("Carton Bullets Rifle S", "Crate Bags Casings
  Bottleneck S Old"), weights 0.8 x contents per step (GoM's ammo rule; the heaviest, Balls 00 and birdshot, are 12
  a carton and 48 a crate), vanilla's mail parcels as art (user: carton = `Base.Parcel_Medium`'s icon `Parcel5` /
  model `Parcel4`, crate = `Parcel_ExtraLarge`'s `Parcel1` / `Parcel1`; vanilla crosses the numbers, so never
  guess one from the other), so they never look like ammo cartons or crates (gen_scripts.py `ammomaker_part_cartons()`, which also
  writes `AmmoPartCartonsTable.lua`). The four recipes are empty placeholders `AmmoPartCartons.lua` fills at
  OnInitGlobalModData with the boxes whose scripts exist, only with Ammo Maker (an itemMapper naming a missing item
  breaks every later recipe); without it all four are hidden. Sandbox `GunsOfTien.AmmoPartCartons` (default on,
  read at world load) exists because Ammo Maker's author plans the same feature: off hides only the two packing
  recipes, so packed ones can still be opened. Checked in lupa with mocked recipes (on / off / no Ammo Maker,
  a missing box skipped, a second load adds nothing).

## Casings of our own (Hot Brass, 2026-12-21)

- **Why** (player report on 3.35.0: "Makarov is spiting out 380 shells"): Hot Brass throws the item its
  `AMMO_TO_CASING` names, and for calibres it has no casing of we named its nearest one, so the brass was another
  round's by name: 9x18 ".380 Casing", 7.62x25 "5.7x28mm Casing", 12.7x55 ".45-70 Casing", 6.8x51
  "7.62x51mm Casing" (which Hot Brass - Ammo Crafting then also offered as .308 / 7.62x51 brass).
- **Built**: `GunsOfTien.9x18_Casing` / `762x25_Casing` and `GunsOfTienPost93.127x55_Casing` / `68x51_Casing`
  (`scripts/<module>/items_casings.txt`, hand-written): Hot Brass's item block copied (weight, MetalValue,
  DisplayCategory Casings) with its stand-in's mesh and icon, named for the round; each HotBrass.lua maps the rounds
  to them. No RegisterItemSound needed: a casing missing from Hot Brass's ItemSound lands with the "Bullet" sound
  (`getCasingSoundFamily`; Post-93's 4.6x30 / 5.7x28 entries are redundant). Hot Brass - Ammo Crafting follows by itself (casing read from `AMMO_TO_CASING`). Casings already
  picked up keep their old name. The items reference Hot Brass's models and icons; they only ever spawn with it on.
- **Rule** (user, 2026-12-21, after the second wrong-casing report: "do a hot brass audit so this does not happen
  again"): every round of both mods throws a casing of its own calibre; a calibre Hot Brass has no casing for gets
  one of ours, never a bare `HBVCEF.*` of another calibre. `py tests/casing_test.py` (lupa) runs both HotBrass.lua
  tables and GoM's over every AmmoType registered by both mods, Gunworks and GoM: each of ours has a casing, the
  casing is an item, its calibre is the round's (22LR = 22, 127x55STs = 127x55, .308 = 7.62x51, .223 = 5.56x45),
  and no table key names a missing round; GoM's are notes. `standin` must print FAILED. Run it with the other tests
  before every release, and after adding a round. Audit of 2026-12-21: 61 rounds of ours, all of their own
  calibre after the four above; notes: GoM maps no casing to Gunworks' 5.7x28 and the PG-7V rocket.

## Hot Brass - Ammo Crafting (workshop 3610677934, mod id `HBAmmoCraft`, by Marz, optional; 2026-12-15)

- **Why** (bug report 2026-12-15, 3.34.0: "all new ammunition is turning into 308 Winchester (m7-8 and m250-a1)"):
  it reloads Hot Brass's casings at its Reloading Bench, and its own RecipeControl.lua had recipes for only 16 of our
  rounds (7.62x39 US / SP / Steel Core, 9x19 subsonic / HP / +P+, .45 HP / +P, SP-6, .30-06 SP, .308 SP, birdshot;
  Post-93's 4.6x30 DM11 / subsonic and 5.7x28 SS190 / SB193 / SS197SR, SS190 only while Post-93 is on). The 6.8x51's
  brass is Hot Brass's 7.62x51 casing (our HotBrass.lua), whose only recipes were .308 / 7.62x51. The user: "add
  support ... We didn't add support for this."
- **Built** (3.34.1): the other 41 rounds (20 main incl. SS190 while Post-93 is off, 21 Post-93) get a Make (bench tag
  `AmmoReloadingBench`) and a Disassemble (AnySurfaceCraft, pliers / vise grips kept) recipe written exactly as its
  own (timed action `Making` (vanilla), 20 / 10, Reloading 5 / 2, category `AmmoCrafting`). Tags are free strings in
  42.23 `CraftRecipe.Load`, so the placeholders load without it. Like its own GoT recipes the scripts are
  placeholders (`scripts/<mod>/recipes_hbac.txt`, empty inputs / outputs) and `shared/GunsOfTien/HotBrassAmmoCrafting.lua`
  fills them at OnInitGlobalModData with `recipe:Load` (inputs and outputs cleared first), only with it on; otherwise
  `GunsOfTien_HideAmmoMakerRecipe`. The casing is read then from Hot Brass's `SpentCasingPhysics.AMMO_TO_CASING`
  (each mod's HotBrass.lua fills it, server folder, loaded on clients too), so brass goes back into the round the gun
  threw it for; none = hidden + a log line. Rows (projectile, primer kind, counts) are generated: `scripts/hbac.py`
  (shared writer) from gen_scripts.py `HBAC_ROUNDS` -> `lua/shared/GunsOfTien/HotBrassAmmoCraftingRounds.lua` and
  gen_post93_ammo.py `HBAC_ROUNDS` -> `lua/shared/GunsOfTienPost93/HotBrassAmmoCrafting.lua`, plus the Recipes.json
  names ("Assemble / Disassemble <round name>", its wording). Run only the new function:
  `py -c "import sys; sys.path.insert(0,'scripts'); import gen_scripts; gen_scripts.hot_brass_ammo_crafting()"`
  (and the same for `scripts/post93`, `gen_post93_ammo`).
- **Numbers** follow its own recipes per calibre (9x19 1 primer / 1 powder, 5.56 2 / 2, .308 and 7.62x51 3 / 3,
  .44 3 / 3...) and the patterns it gave our rounds: subsonic one powder less (never under 1), +P / +P+ one more,
  other loads the plain one. Stand-ins where it has no projectile of the calibre (my choice, said so to the user):
  Tokarev the 7.62x39's (.311), 9x18 the 9x19's, 6.8x51 the .308's (6.8x51 powder 3, the 7.62x51's, Hybrid 4),
  12.7x55 the .45-70's (its Hot Brass case; PS-12 / PS-12B a powder less as subsonic, PD-12 two projectiles).
  Flechette shell: 10 uses of our `GunsOfTien.Flechettes` pouch (drainable: counted in uses, given back as single
  uses with HasOneUse like its gunpowder); `GunsOfTien_MakeFlechettes` (vanilla inputs) is no longer hidden with it
  on, moved to `AmmoCrafting` (AmmoMaker.lua). Dragon's Breath: 9 `Base.MagnesiumShavings` for its 9 pellets.
- If it later ships its own recipe for a round we cover, both show; drop ours from the table then.
- Check: `py tests/hbac_test.py` (lupa; both HotBrass.lua tables, its real RecipeControl.lua and scripts): every
  round has exactly one recipe, items exist, casing = the thrown one, flechettes as uses, SS190 by Post-93,
  everything hidden without it. `nocasing` must print FAILED. Not played in game.

## Sa vz. 24 / 26, APS Stechkin, PM-63 RAK (main mod, picked 2026-12-07; the vz. 26, vz. 24 and PM-63 models approved by the user 2026-12-08, the APS 2026-12-10; all four wired as 3.31.0, played)

User, 2026-12-07: "let's add more tokarev and makarov chambered guns", after the 9x21mm Gyurza guns (SR-1 Vektor,
SR-2 Veresk, Udav: all Post-93) were looked at and dropped "for now". Picked from a list (the others offered and not
taken: PPS-43, CZ 52, PPD-40; PB, CZ 82 / P-64 / PA-63). All four predate 1993: main mod.
- **Decisions** (the user's, the same day): **both** Sa guns, two guns on one receiver (vz. 24 fixed wooden stock,
  vz. 26 folding steel stock on Gunworks' stock key; one 32-round magazine; they differ in play by the fold, the
  fixed stock's steadier numbers and the weight, 3.5 against 3.27 kg). The APS's holster-stock is a **separate
  item** found in loot and fitted as a part (offered and not taken: a toggle on the gun as the Skorpion's wire
  stock, or no stock). The PM-63's loot follows the Skorpion and Kiparis (the Russian spawner, or the short SMG one
  with Extend Loot Areas). Still to ask: the holster-stock in wood (early) or brown bakelite (the common one).
- **References** (`references/sa26`, `aps`, `pm63`; about 370 MB): `docs/tok_mak_coverage.md` has the photo ids, the
  part x angle tables, published sizes and the gaps. Measuring photos: the Prague Military History Institute's
  vz. 24 (left, 1201 px), a vz. 26 on orange (right, 2560 px) and a deactivated 1952 vz. 26 in seven 11 MP photos
  with a straight top view (`raw/mz_*`); APS left side at 1556 px, a bakelite holster-stock from every side
  (17 photos); PM-63: a 1971 gun in ten 2560 px photos with top and bottom views (`raw/sally_*`) and Leszek
  Erenfeicht's Forgotten Weapons set (`raw/fw_*`: field strip, rear view, butt plate hinge, slides). **Half the
  "vz. 26" hits are the 9mm vz. 23 / 25**: theirs stand the grip and magazine square, ours lean forward. Rock
  Island Auction has no lot of any of the four (one APS holster in lot 5005/412, `raw/ria5005_*`).
- **Sa vz. 26 model** (2026-12-07, seven remodel passes, not seen by the user yet; sheet `docs/sa26_passes.png`):
  `scripts/build_sa26.py` (Blender, 3 minutes at 48 samples, 45 s with `-- --samples 8` while iterating:
  `GunsOfTien_SA26.fbx` SA26_BODY / _BOLT / _STOCK_DEPLOYED / _STOCK_FOLDED, `GunsOfTien_SA26_magazines.fbx`
  762x25Magazine32_SA26, `SA26.png` 512, the magazine 128, `scripts/sa26_points.json`), `render_sa26.py -- DIR`,
  `sa26_photo_compare.py DIR [crop]`, `sa26_review_sheets.py DIR` (a pass's sheets), `make_sa26_passes.py DIR`;
  the reading grids, the level top view and the 6x trigger crop in `references/sa26/grids/`, each pass's
  comparison sheet in `references/sa26/passes/`. build_m3.py's pattern (the kit's slabs and
  lathes in the photo's (L, H) mm frame).
  - **Scale**: the orange photo's muzzle at x 2355, bore y 634.5, **3.308 px a mm from the 445 mm folded length**
    (muzzle to rear cap). The 686 mm "stock extended" the sources give is the wooden-stocked gun's: at 686 the tube
    came to 39.4 mm and the barrel's breech behind the magazine; at 445 the tube is 38.1 mm (1.5 in) and the Prague
    vz. 24 photo's cap sits at 0.656 of its length (450 of 686). The open vz. 26 is then 664 mm.
  - **What the photos settled**: the stock folds along the **left** side (raw/mz_004), the ejection port is on the
    upper right and the cocking slot on the top left (raw/mz_002, the top view); the right side of the forend is
    the clip loader's steel plate with its bracket, the left side is plain brown plastic with one long groove; the
    red dot behind the trigger in the museum photos is the safety's left face. Folded, the arm lies beside the
    frame's strip (its middle 45 mm over the guard's bottom), 10 mm higher than where it leaves the hinge block
    when open: not one rotation, so the two stock states are two nodes drawn in place (the Uzi's / GoM's MAC-10
    way), the folded one with the butt plate hanging under the muzzle as a foregrip (raw/mz_000).
  - **Passes**: 0 build; 1 the loader plate, the collar and flange ahead of the tube, the hoop as two ears and a
    top, colours off the museum photos (the measuring photo is lit orange); 2 the saddle's skirts round the tube,
    the barrel nut's two rings, the magazine housing's front edge; 3 the left side against the museum's vz. 26
    (brown forend to the front, the bracket on the right only), the folded arm's height; 4 lighter blue-grey steel
    and magazine, the hinge block all grey; 5 **the trigger** (read at 6x: a crescent of even width with its
    middle behind its top and tip; passes 0-4 had a forward-leaning spike), the safety's lump; 6 the butt plate
    (round-ended slots cut through, washers and hex ends, a smaller bevel); 7 (on the Windows PC) the four weak
    spots of pass 6, **measured, not read by eye** (`scripts/sa26_edges.py DIR L0 L1 STEP [H0 H1]` prints the
    photo's and the render's top / bottom edge by column in the builder's mm): the stock arm was up to 3.6 mm too
    high and 3 mm too thin (now 12.7 mm tall all along, two rails and a sunk web on both faces, bending behind
    the cap; within 0.6 mm), the butt plate (flat top with a rear notch and a low tab, 30.5 mm wide, slots
    17.8 x 3.6 by the photo's own holes), the hoop (a strip bent into an upside-down U, 17.8 mm along the barrel,
    square ends: it was two leaning ears and a narrow top), and under it a **collar narrower than the tube**
    (r 14.4, then the nut's flange r 15.6: the old front cap was the tube's size), coarser knurling on the cap.
    A steel underside over the orange backdrop reads as backdrop in that script (the collar's bottom): trust tops.
  - **Weak still**: the hinge end of the arm has no fork, the plate no pressed rim, the hoop's curled front lip
    is not modelled. Widths are guesses named in the builder's header (frame 38, grip 29, magazine 22.5, butt
    plate 12 thick): no photo gives them.
- **Sa vz. 24 model** (2026-12-07, the same builder: `GunsOfTien_SA24.fbx` SA24_BODY, `SA24.png` 512; the bolt
  and magazine are the vz. 26's; sheet `docs/sa24_passes.png` from `scripts/sa24_review.py DIR`, not seen by the
  user yet). The museum photo shows **the grey block under the tube's rear on the wooden-stocked gun too** (the
  stock butts against its back), so the body is the vz. 26's without the hinge pin and its lug, plus the stock:
  top flat under the tube and cap, the comb, a straight belly, the through bolt's slotted head, the steel butt
  plate (9.5 mm, its rear hollow), the sling mortise painted (blind in the photo: a deep pocket, the bar, a
  shallow bed). Read on `references/sa26/grids/v24_stock.png` / `v24_socket.png` (photo frame: 1.704 px a mm from
  686 mm, the bore at y 486, L 0 at x 27.9) and moved 3 mm back to meet our block: that photo's receiver reads
  1.5 % longer than the measuring photo's (cap at 452 against 445.5), so the gun comes to 682 mm. The belly was
  first read 5 mm high at the toe (its shadow hid the edge on the grid): taken from the luminance edge. Guesses,
  named: 34 mm wide, and the right side, top and rear (no photo; the left mirrored).
  - **The wood runs up into the tube** (user, 2026-12-08: "Sa 24 stock is terrible. make it attached to the gun"):
    the first build had the wood's top at H 78.5 under a tube whose underside is H 81, so daylight showed between
    stock and gun and the stock hung from the block's corner. The photo's wood lies tight against tube and cap.
    Top now at H 84 (`references/sa26/passes/v24_p1_stock_joint.jpg`). Check a joint for daylight in the side
    render before showing a model.
  - **Sa guard and housing, pass 8** (user, 2026-12-08: "how about the Sa trigger guard?"; both guns, one body):
  the guard's rear leg ended at H 64 in mid-air, 3.5 mm under the frame and 1-2 mm off the housing; and the
  magazine housing's front was one slanted line (L 281.5 at H 66 to 275.6 at H -8), up to 5 mm behind the photo's.
  The photo (`references/sa26/grids/guard_housing_5x.png`): the housing's front is **upright with a step**
  (L 278.5 above H 44, 274.5 below H 40: the guard's foot sits on the step), and the guard's leg lies on that face
  up into the frame. Both rebuilt (`references/sa26/passes/p8_guard_housing.jpg`). Earlier passes compared top
  and bottom outlines by column, which never looks at an upright edge: **scan rows too** (the backdrop's runs
  along a row, photo against render) for guards, grips and magazine housings. Left: the forend's rear lug is
  square where the photo's is round, the trigger blade a little thin.
    Pass 9 (user, same day, with a screenshot of a lighter strip over the housing: "cover the whole thing with
    the darker one"): the housing's top stopped at H 66 under a frame whose underside is H 67.2-69.5, so the
    magazine's lighter top and a see-through hole showed between them. The housing now runs up to H 72, inside
    the frame (`references/sa26/passes/p9_housing_top.png`). Same fault three times in one day (stock, guard,
    housing): **parts that meet must overlap by a few mm**, never end at the other part's drawn edge.
    Pass 10 (a fourth, by screenshot: "join this together as well"): the grey block and its collar began at
    L 340 behind a housing that ended at 338 (the photo's block front is at 338, touching). Block and collar now
    start at 337, the housing's rear runs 2 mm into them (`references/sa26/passes/p10_block_joint.png`).
    Then every other slit, found by **`scripts/gap_scan.py RENDER.png PX_PER_MM [MAX_MM] [OUT.png]`** (new, any
    gun: thin runs of background with model on both sides, by row and by column, listed as spots and painted
    magenta): the guard's leg off the housing by 0.5-1 mm (leg re-read from the photo's rows, the housing's front
    follows it), slivers either side of the safety block (now from the trigger to the leg), the forend's rear
    chamfer, and the vz. 24's **wood 0.5 mm behind the block** (now 2 mm into it). Left, real openings: the
    trigger's tip over the strap, the pocket at the guard's rear corner (in the photo too), the butt plate's
    slots, the gap under the rear sight's leaf. **Run gap_scan on the side render of every new gun before
    showing it.**
  - **The hold, decided** (user, 2026-12-08: "Both Sa held like Uzi"; the APS holster-stock: "brown bakelite"):
    both guns are pistol-held on GoM's MP5K clips as our Uzi. build_sa26.py now has the origin at the grip's
    rear-top (L 335.6, H 67.5), turns SA26_BODY / _BOLT / _STOCK_* and SA24_BODY at export, turns the points
    (`kit.turned`, the magazine `TURN`), GoM's MP5K floor pose and the `rifle_back` / `rifle_back_bag` points that
    turn it upright on the back; render_sa26.py turns it upright again. Wire them as the Uzi is wired.
  - (Before the decision) The builder exported upright with the rifle rule's origin (GoM's M24
    rule, as the M3 and PPSh-41); our full-size Uzi, the nearest gun (magazine in the grip, 3.5 kg), is
    pistol-held on GoM's MP5K reload. The vz. 24's fixed wooden stock only makes sense rifle-held.
- **PM-63 RAK model, passes 1 and 2** (2026-12-08, user: "Do more passes on PM-63 RAK"; sheet `docs/pm63_passes.png`, one
  sheet a photo in `references/pm63/passes/p1_*.jpg`): `scripts/build_pm63.py` (the Kiparis's export: pistol-held,
  turned at export, origin the hollow under the frame's tail at L 256, H 84; `GunsOfTien_PM63.fbx` PM63_BODY /
  _SLIDE / _STOCK_FOLDED / _STOCK_DEPLOYED / _FOREGRIP_FOLDED / _FOREGRIP_DEPLOYED, `GunsOfTien_PM63_magazines.fbx`
  9x18Magazine15_PM63 / 25, `PM63.png` 512, `scripts/pm63_points.json`), `render_pm63.py -- DIR`,
  `pm63_review.py DIR [crop]` (photo | render | blend for the measuring photo and for each other level photo, the
  other views, the outline by column). **Frame**: `raw/sally_004.jpg` (left, stock in, foregrip up) turned 0.27
  degrees to `references/pm63/grids/sally_004_level.jpg`: the spoon's tip at x 122, the datum row (H 100) at
  y 728, **7.096 px a mm from the 333 mm length**; grids `grids/l_*.png`. The outline is within about 1 mm of it.
  - **More photos in the same frame**: `scripts/photo_level.py PHOTO OUT x,y,L,H ... [--flip]` (new, any gun) fits
    scale, turn and shift to landmarks whose mm are known and writes the photo level. Landmarks read on the
    measuring photo: the foregrip's pivot screw (71.6, 79.6), the stock knob (313.4, 107.5), the grip's round plug
    (259.7, 12.2). `grids/a0_level.jpg` (sally_000: left, stock out, foregrip down; 3.59 px a mm, residual 1.4 mm,
    barrel distortion at its right edge), `a1_level.jpg` (sally_001: right, the same; 0.5 mm), `e10_level.jpg`
    (fw_010: left, **cocked**, stock out, 25-round magazine, studio white; 0.9 mm), `w3_level.jpg` (wz_63/03:
    right, 25-round magazine; two landmarks only and about 7 % off: proportions only). Their frames and what each
    shows are in the builder's `_extras.photos`; render_pm63.py renders each, pm63_review.py lays them side by side.
    These photos disagree with each other by 3-6 mm at the grip's back; the measuring photo decides.
  - **What pass 1 found**: (1) **the tube under the spoon is the recoil spring's guide, not the barrel** (pass 0
    built it as the barrel at "bore" H 100): fw_010's cocked gun has no tube ahead of the frame and shows the real
    barrel lying in the spoon, top at H 119.7; the patent drawing (`raw/commons_000.jpg`) has the barrel in the
    slide with the spring under it. Now: barrel in the body at H 113.3, r 6, mouth at L 61 (the slide's front
    face; the muzzle point is there), the guide tube part of PM63_SLIDE. H 100 stays the grids' datum. (2) **The
    pulled stock hangs down**: 6.5 degrees about the knob in fw_010 (lying flat), 5.1 propped on a stand in
    sally_000, and in every other photo with the stock out; the hinge pin 245 mm back. Built 246 mm back and 6.5
    degrees down, the plate 67 degrees off the rails (65 and 70 in the two photos), 62 mm long. The pulled rails
    show a darker lower band (15 mm in all against 10-13 pushed in): a thin flange on the pulled stock only, a
    guess at what it is. The hinge is two serrated knuckles with a tube between them (`raw/fw_001.jpg`), not a
    block. (3) **Slide travel 55.5 mm** (both sights in fw_010 against sally_004; was a 60 mm guess). (4) **The
    25-round magazine ends at H -67.5** (159.5 mm long, was a 142.5 guess) and both are 30 mm deep (was 24).
    (5) **The slide is round on top**: a flat chequered rib between round shoulders up to the port, a full round
    back behind the rear sight (`raw/sally_005.jpg` from above, `raw/fw_002.jpg`); the spoon is an open trough.
    Built as two arched sections; the side outline is the left shoulder's. (6) **Ejection port**: top and right,
    L 181-211, down to H 122 on the right (sally_005, sally_001), painted; ahead of it the right shoulder stands
    2.5 mm proud for L 137-183 (both right-side photos), a small block. (7) The trigger blade overlaid on the
    photo: within a millimetre (`passes/p1_trigger.jpg`).
  - **Widths** (the top view is oblique: no direct measure): slide and frame 26, across the rails 32, grip 27,
    foregrip 27, magazine 20, spoon 17. The patent's section gives slide 25, across the rails 33, grip 26. Guesses.
  - **Pass 2, slits only** (2026-12-08, after the Sa guns' four gaps; `scripts/gap_scan.py` on the side render):
    a 100 mm hairline of daylight between slide and frame (the slide's underside now 0.7 mm into the frame), one
    along the folded foregrip's top (1 mm into the fore block), the spoon's root against the slide's front face,
    the fore block's rear against the guard's root, the folded plate against the frame's tail. Left, real: the
    trigger's pocket, the sling loop's hole, the wedge between the cocked slide's overhang and the rail
    (`references/pm63/passes/p2_*.jpg`).
  - **Left for pass 3**: the right side's safety lever and catch (the left side's are built), the port as a real
    cut, the plate's dish and grooves, the 15-round magazine's top (H 92 is a guess: only its base shows), a rear
    view (none found: `raw/fw_008.jpg` is the grips from below). Two rear ends exist: the round knob (ours, the
    sally gun) and a ribbed lever (wz_63/03, fw_005's lower gun).
- **APS Stechkin model and its bakelite holster-stock, passes 0-2** (2026-12-08; sheet `docs/aps_passes.png`,
  `references/aps/passes/p2_*.jpg`; approved by the user 2026-12-10: "stechkin passed"): `scripts/build_aps.py` (written from build_makarov.py:
  `GunsOfTien_APS.fbx` APS_BODY / APS_SLIDE, `GunsOfTien_APS_magazines.fbx` 9x18Magazine20_APS in the gun's space,
  `APS.png` 512, `parts/GunsOfTien_APS_Stock.fbx` APS_STOCK upright with its origin at the gun's `stock` point,
  `APS_Stock.png` 256, `scripts/aps_points.json`), `render_aps.py -- ABSOLUTE_DIR`, `aps_review.py DIR [crop]`
  (photo | render | blend, the views, the outline by column **and by row**).
  - **The three "measuring photos" of the coverage table were a game's 3D model** (`search/stechkin_aps_pistol_left_side/
    20, 21, 25.jpg`, all "ПК818 1954": faceted muzzle and hammer, painted wear). Dropped. Measured instead on the
    real studio photo `search/stechkin_aps_field_stripped/20.jpg` (Dockery Armory, left, 1536 px), turned 0.45
    degrees to `references/aps/grids/l3_level.jpg`: muzzle at x 36, magazine base at y 994, 6.289 px a mm from the
    published 225 mm. **Look for facets and painted wear before trusting a clean side view.**
  - Outline within 1 mm of the photo by column and by row after pass 1 (the front strap had been read 3 mm back).
    Widths: grips 34 (published), slide 23 from the muzzle-on `raw/commons_007.jpg`, frame 21 and magazine 21
    guessed. Guesses: slide travel 45 mm, the ejection port on the right (L 150-172, no large right-side photo),
    the magazine's body in the grip (only its base plate shows).
  - **Holster-stock**: measured on `search/stechkin_aps_holster_stock_attached/09.jpg` levelled to
    `grids/hb09_level.jpg` / `hb09_grid.png` in its own (s, t) mm; its length is **set (318.5 mm) so the gun with
    the stock comes to the published 540**. **Its long edge runs almost along the barrel, 3 degrees up to the
    rear** (user, 2026-12-08, with a photo of one on a table, `references/aps/user/stock_on_table.png`: "the angle
    of the stock is wrong"): the first build had it 11.2 degrees up, because the museum photo's stock slope
    (10.6) was read against the picture's level while the pistol in it is itself tilted 7.5. **An angle between
    two parts is the difference of both slopes in the same photo, never one slope against the frame.** Its front
    face stands over the slot (about H 26-66), the steel iron fills the wedge to the leaning back strap. Thickness
    36 / lid 39 and the iron's shape are guesses.
  - gap_scan: closed the pockets at the hammer, the magazine's base and the guard's root; left as real: the wedges
    where the holster's rounded front corners meet the back strap.
- **Wiring of 2026-12-08** (3.31.0, played; user: "Yes do them. APS holster-stock: brown bakelite. Both Sa
  held like Uzi."): `gen_scripts.py` `NEW_SMGS` / `new_smgs()` writes the three submachine guns from the Kiparis's
  item block made generic (it slices `kiparis()`'s source at generation time: keep that function's item text
  intact), `aps()` writes the APS from the Makarov's item template the same way (`makarov_item_text()`).
  - **Numbers** (follow-GoM rule; each derived in gen_scripts.py's comment): Sa vz. 26 0.9-1.45, crit 18, Hit 50,
    Aimingtime 40, RecoilDelay 14, range 30, weight 2.5, sound 96 / 28 (the PPSh-41's round, the Uzi's handling);
    vz. 24 the same with the open stock counted in (Hit 54, Aimingtime 37), weight 2.7. PM-63 = the Kiparis with
    Hit 47, mags 15 / 25 (0.07 / 0.11). APS 0.75-1.05, Hit 46, Aimingtime 28, RecoilDelay 12, range 20, 1.02,
    87 / 25, Auto / Single (starts on Single), Holster. rpm 650 / 650 / 650 / 750; spreads 0.12 / 1.8 (Sa),
    0.2 / 2.4 (PM-63), 0.35 / 4.0 (APS).
  - **PM-63: one toggle.** Gunworks' FoldingStock moves one part, so build_pm63.py also exports PM63_FOLDED (stock
    in + foregrip up) and PM63_DEPLOYED (stock out + foregrip down), joined meshes; the hidden parts are
    PM63_Integrated_Stock_Folded / _Deployed on GoM's MAC-10 stock numbers. Its slide is the Bolt part.
  - **Sa guns**: the Uzi's item fields (AttachmentType Rifle, M16 handling sounds, Reloadtime 25, "handgun2"
    reload), one magazine item mounted on both, SA26_BOLT for both, the vz. 26's stock on FoldingStock.
  - **APS holster-stock**: item `GunsOfTien.APS_Holster_Stock` (PartType Stock, `requiredTools`: Gunworks asks
    for the tool by part type), model at the gun's `stock` point, GoM's Beretta stock numbers (Hit +5, Aimingtime
    -2), weight 0.5, 5 in the found gun's optionals.
  - **Loot** (decided alone, by the Kiparis's rule): all four with GoM's Russian guns (lore); with Extend Loot
    Areas the PM-63 in the short SMG places, the Sa guns beside the wartime guns, the APS with the imported pistols.
  - Icons `scripts/make_tokmak_art.py` (reuses make_2026_12_guns_art.py's renderer); previews 61 (Sa pair) and 62
    (PM-63 with the APS and its stock).
- **The sweep and the builders run on the Mac now**: `scripts/image_search.py`, `ref_hunt.py` and `photo_grid.py`
  find Edge and a font on macOS and Pillow / numpy in the hub (`~/ZomboidHub/tools/py`, `pip install --target`;
  `python3 -I` ignores PYTHONPATH, so the scripts append that folder themselves; the Mac has no `py`: use
  `/usr/bin/python3 -I`). On the Windows PC Blender is `C:/Program Files/Blender Foundation/Blender 5.2/blender.exe`
  (not on PATH) and it resolves a relative output folder at the drive root (`tmp/sa26` became `C:/tmp/sa26`):
  render_sa26.py takes the absolute path now, other render scripts given a relative folder need the same. Blender 5.2.2 is `/opt/homebrew/bin/blender`; the builders need nothing of GoM's, the
  render scripts that load GoM's meshes do. Review renders go to `tmp/` (ignored, per machine); what a gun's
  builder cites is kept under its references (user, 2026-12-07: "some of the needed tmp stuff should be moved to
  references"): the gridded reading crops in `references/<gun>/grids/`, one comparison sheet a pass in
  `references/<gun>/passes/`. The guns before the vz. 26 left theirs in `tmp/review/<gun>` on the Windows PC. A query takes 2-4 minutes there (slow hosts, 20 s timeouts). Commons
  answered 429 after about 25 files.
- **GoM on the Mac** (2026-12-07): Steam listed 211 Workshop items as installed while
  `steamapps/workshop/content/108600` was empty (all 214 had been "disabled locally" at 09:48, which removes the
  files; enabling single items again downloaded nothing, "last update installed nothing"). Until Steam really
  has GoM, Gunworks, Ammo Maker and Hot Brass on disk, `check_refs.py`, `gom_data.py`, `gen_scripts.py`'s GoM
  copies and the loot pages cannot run here.

## SP101 and 10/22 (main mod, BX-25 in Post-93, 2026-12-22; built and wired, models approved by the user that day: "wow these actually look great"; not played)

User, 2026-12-22: "let's add Ruger 10/22 and Sp101 in GoT." Picked from questions: SP101 .357 2.25 in, .357 3 in and
.22 LR 4 in; 10/22 Carbine and International (not the folding stock); magazines 25, 30 and Ruger's BX-25 beside the
10-round rotary. Review sheet `docs/review_ruger.jpg`; coverage `docs/sp101_coverage.md`, `docs/ruger1022_coverage.md`.

- **Items**: `SP101_2`, `SP101_3`, `SP101_22`, `38357SpeedLoader5_SP101`, `22LRSpeedLoader6_SP101`, `R1022`, `R1022INTL`,
  `22LRMagazine10/25/30_R1022`; Post-93 `22LRMagazine25_BX25`. Written by `gen_scripts.py` (`sp101()`, `ruger1022()`)
  and `gen_post93_guns.py` (`bx25()`); Lua `SP101.lua`, `R1022.lua`, `RugerTooltips.lua`, Post-93 `R1022.lua`.
- **Facts**: SP101 1989, 7.2 / 8.0 / 9.12 in, 26 / 27 / 33 oz. 10/22 1964, 37 in, 18.5 in barrel, 5 lb; International
  1966-69, walnut. BX-25 2011. Long 10/22 magazines were sold in the mid-1980s (Wikipedia, Small Arms Review); no dated
  source for Butler Creek's 25 or Ram-Line's 30 themselves, nor for the first year of the .357 and .22 SP101s.
- **Two versions that play alike** (the user picked the International knowing it): same numbers, looks only. The BX-25
  also plays as the 25: no jam difference was invented.
- **Builders** `build_sp101.py`, `build_ruger1022.py` (points in `*_points.json`; never two bakes at once, they share
  it), renders `render_sp101.py`, `render_ruger1022.py`, icons `make_2026_12_22_art.py`. The 3 in SP101 is within 0.8
  mm of its photo, the carbine's top line within about 1.5 mm of the right-side photo and 3 mm of the coarser left one (the rest of the listed differences are the
  scope in the photo, its shadow and the sling swivel). The 10/22's bolt middle sits at y 0.080, GoM's Mini-14's at
  0.163: Hot Brass's forwardOffset is 0.29.
- **Guesses**: SP101 grip, guard, frame and shield widths, crane shape, speedloader sizes (scaled by the cylinder in
  HKS's photo); 10/22 stock and receiver widths, bolt length and travel (38 mm), magazine curves and widths. Every
  stat is ours, set against GoM's Detective, Rhino, Camp Carbine and Mini-14. The scope base is modelled on because
  both photographed rifles have it.
- **Second pass** (user, same day: "Can you still improve the weak spots you identified?"): textures 1024 px (were 512);
  `unwrap_gun` (10/22) lays the wood out by hand in long straight strips, so the grain no longer runs in stairs;
  `weigh_metal` leaves the wood out of the weighted normals, which broke the highlight on the wrist into steps;
  `text_mask` (SP101) draws the marks with Blender's own font (the 2.25 in barrel's calibre mark is smaller and starts
  ahead of the frame joint, or it is cut off); `WINDOW` closed onto the cylinder's outline.
- **Left**: markings are texture only; a 0.4 mm sliver of daylight under the bottom flute of the closed five-shot guns,
  as on the 2.25 in photo.
- **Checked 2026-12-22**: all 15 tests, check_refs, attachment_audit, fit_audit (no part floats or sinks more than on
  GoM's guns), muzzle_fit_audit (0 of 1015 cases hidden).

## Firearm crits per target (42.22.2, built 2026-11-11, not played; 42.23 rework 2026-12-14)

User, 2026-11-11: "Crit rework" with three choices (default: no change from 42.22.2; old: per target; enhanced: per
target, "trigger pull crit will influence the crit per target ... Kind of like DnD"), the enhanced weight as a second
sandbox option. `shared/GunsOfTien/FirearmCrits.lua` (its header has the Java trace).
- **42.23 (traced in 42.23.0-RC4, 2026-12-14; same day the user asked for the crit option to follow the minimum
  damage rework)**: `processHit` (~2928) rolls per target again for a local wielder (client's own player, single
  player), before `resolveHitReaction`, the first target included, without the NoCriticals test; the server never
  calls `processHit`, so MP hits on players and animals stay per shot. So 42.23's rule is 42.21's. Labels moved so
  the default is 42.23's rule: value 2 (per target) is now "Default" and the default, value 1 (per shot) "Old";
  values kept their meaning, so a server keeps its rule under the new name (forum.txt says so). Same result on
  both builds: where the game rolls per target (42.23, not a server), rules 1 and 3 and NoCriticals guns force that
  roll to the trigger pull with the gun's crit chance at +/- 10000 from `OnWeaponSwingHitPoint` to the next tick
  (`IsoPlayer.calculateCritChance` adds `getCriticalChance` and clamps nothing; put back unconditionally, which
  leaves Tien's Skill Mastery's own +crit change undone cleanly: it restores only a value still its own); rule 2
  leaves it alone and skips our step-2 roll there. Rule 3's later targets now take their head reaction from the
  pull on 42.23 (from the previous target's roll on 42.22). `Crits.gameRollsPerTarget` reads the build once
  (`getGameVersion():getInt() >= 42023000`).
- 42.22 dropped 42.21's per-target firearm crit re-roll (`CombatManager.processHit` under hit reaction SHOT, and
  `IsoPlayer.hitConsequences`), leaving the one `pressedAttack` roll per trigger pull, so pellets and pierced targets
  crit all together or not at all. Per target the flag sets the head hit reaction for a target not under the reticle
  (head x3, in `getHitDamage` → `processHit`), crit damage x max(2, CritDmgMultiplier) and a zombie's knockdown.
- Lua can only roll in `OnWeaponHitCharacter` (inside `Hit`, before `processHitDamage`), after that target's hit
  reaction was chosen, so each roll decides its target's damage and knockdown and the **next** target's head
  reaction. The first target keeps the trigger-pull roll: one-target shots are untouched by every choice.
- Enhanced: p + (1 - p) k after a crit pull, p (1 - k) after none (k = lead / 100), average p; k 0 = per target,
  1 = per shot. Checked in lupa with mocks (9-pellet shots, p = 30, lead 50: 64.7% / 14.9%, overall 29.7%).
- Sides: the shooter's client rolls zombie targets (42.22 sends their damage), the server player and animal targets
  (`PlayerHitPacket.processServer` fires `OnWeaponSwingHitPoint` per batch after setting the batch crit, and
  `processWielder` resets the flag to it before each target packet), single player all.
- Choices labelled Default / Old / Enhanced (user, 2026-11-11: "limit the options to Default, Old and Enhanced ...
  explain it in the tooltip"); the tooltip has a line per choice.
- Tien's Skill Mastery's Firearms.Crit (+5 pts at mastery 10, 2026-11-11) needs no code here: it tops up the
  trigger pull in `OnWeaponSwing` (so the first target, which keeps the pull, has it) and raises the gun's
  `getCriticalChance()` for the shot at `OnWeaponSwingHitPoint`, which `calculateCritChance` reads for Old /
  Enhanced's later targets. Its melee crit reroll is per swing; 42.22 did not change melee.

## Minimum firearm damage (42.22.2, built 2026-11-11, not played; 42.23 rework 2026-12-14)

User, 2026-11-11: instead of a minimum hit chance, "the minimum firearm % damage. So when the zombie staggers, it will
still hit the minimum percentage damage ... basically it's like a clamp on the final damage"; tooltip to say that 100
equals 42.21 and that 42.21's behaviour was a bug. Sandbox `FirearmMinimumDamage` (0-100 %, default 0 = vanilla).
`shared/GunsOfTien/FirearmMinimumDamage.lua` (its header has the trace), `tests/firearm_test.py`.
- The 42.21 bug: `attackCollisionCheck` passed `bIgnoreDamage` to `Hit` (~1159) and only afterwards OR-ed in the
  failed roll's `ignoreHitCountDamage` (~1212), so with Firearms Use Damage Chance on Zombies only (default) every hit
  that reached a zombie did full damage (crits too). 42.22 passes the roll's flag in `HitData`: a failed roll is a hit
  whose damage `hitConsequences` skips (a stagger with hit force damage / 2.7, no XP).
- Lua cannot see the roll (no event between `getHitData` and `Hit`; `StatisticsManager`, which counts "Bullets Damage
  Ignored", and `CombatManager` are not exposed), so the file takes it over: MINIMUM_TO_HIT_CHANCE = 100 from the
  shot's `OnWeaponSwingHitPoint` to the next tick (Java's roll always lands), its own roll in `OnWeaponHitCharacter`
  with a Lua copy of `calculateHitChanceData` (checked against the Java worked by hand: 96 cases), and on a failed
  zombie roll BASE_WEAPON_DAMAGE_MULTIPLIER and WEAPON_LEVEL_DAMAGE_MULTIPLIER_INCREMENT x share (/ the crit
  multiplier on a crit) for that hit, put back at the next hit and the next tick. `CombatConfig.set` clamps to the
  key's range; only `processHitDamage` reads those two keys, and a remote hit (`bRemote`) skips it, so the scaled
  window touches nothing else.
- Kept vanilla: the damage `Hit` returns is the packet's `hitDamage`, which the 42.22 server and the zombie's owner
  apply as sent (no re-check of a client's zombie roll, `Hit.getClientRolledHitData`); kills and corpses follow.
  A crit pull still knocks down (vanilla does that on a failed roll too). Cost: such hits give Aiming XP (the
  server awards it for any hit not flagged ignored).
- Players and animals: an MP client never rolls them (server), so they keep 42.22's rule. Single player rolls them
  here: a failed roll misses again (`setAvoidDamage`, consumed by `Hit` after the event; blood and sound already
  played) under Zombies only, or does 0 under All types. Vehicles (drive-by penalties) and Disabled are left alone.
- **42.23 (traced in 42.23.0-RC4, 2026-12-14; reworked the same day, user: "the new defaults would be the same default
  as B42.23 behaviour")**: `getHitData` (~681-693) sets a new `HitData.isMiss` on a failed roll and leaves
  `ignoreDamage` alone, so a failed roll on a zombie does full damage again (crit included); `isMiss` only stops the
  Aiming XP (`attackCollisionCheck` ~1157, server `Hit.process` ~218) and, for players and animals (server-rolled in
  MP), the whole hit (`Hit.process` ~149); in single player a failed roll on them under All types is a full hit. The
  statistic is still "Bullets Damage Ignored" (maybe an RC bug). The option is now one rule on both builds: share x
  the whole landed hit (crit no longer divided out), 100 = 42.23's rule, 0 = 42.22's; default 100. The file does
  nothing where the share is the build's own rule (`Fire.fullDamageBuild`: `getCore():getGameVersion():getInt() >=
  42023000`, 42.23 at 100, 42.22 at 0); otherwise it takes the roll over as above (42.23 at 0 scales failed rolls to
  nothing; 42.22 at 100 never rolls zombies). Single player players and animals get their build's rule back. XP
  differs by build only where vanilla's does: the file's forced landings give XP, 42.23's own failed rolls none.
  The key was renamed `FirearmMinimumDamage2` (user: "rename the option key"), so every server starts at 100 again,
  custom values included (the old key is dropped from `<server>_SandboxVars.lua` on the next start, see Zomboid Fixes'
  CLAUDE.md "Mod conventions"); forum.txt and the change notes tell admins. Translation keys keep the old name.

## Combat mechanics that matter here (42.21 Java, traced 2026-10-14; decompiles in the session scratchpad)

- **Bullet tracers beside the crosshair: Gunworks' spread puts automatic fire on the barrel line** (user,
  2026-10-30: "the bullet flies left of the crosshair", pistol-held guns most, rifles slightly; zombies on the
  crosshair are still hit). Cosmetic, left alone. `CombatManager.fireWeapon` (~3562) has two paths. A gun with
  `isRangeFalloff()` (script `RangeFalloff`, GoM's shotguns) gets its projectiles from the native
  `getSpreadData`, laid along the **barrel** direction (the `muzzle` point's forward through the hand bone), and each
  tracer ends on one of them. Any other gun: a hit draws to the hit point; a miss runs along
  `getLookAngleRadians()` (character centre to the reticle), or, when `LosUtil.getFirstBlockingIsoGridSquare` finds
  something solid within range, ends on the barrel line at the blocking point. Both lines start at
  `BallisticsController.getMuzzlePosition()`: the muzzle point slid back along the barrel to the plane through the
  character, so it keeps the muzzle's sideways place in the stance. Gunworks' `RateOfFire.applySpreadOnShot` calls
  `setRangeFalloff(true)` on the first shot of every gun with a spread profile (its automatic fire), so those
  tracers follow the barrel line. Measured in game (`-debug` + debug option `Character.Debug.Render.AimVector`,
  which draws that line from `BallisticsController.renderlast`): on the Glock 17, M92FS and MP7 the line runs
  **parallel** to the aim, shifted left by the same amount near and far, so it is the stance's sideways muzzle
  offset, not an angle; the Glock's and M92FS's single shots go to the crosshair (look path), the MP7's automatic
  fire follows the line. A turned `muzzle` point cannot fix a parallel shift (and the point's roll changes nothing:
  the forward axis (0, 0, 1) of rotateXYZ(-90, 0, z) is the same for any z; tried in game, no change); moving the
  point sideways would take the flash off the barrel; moving the gun means animations. Ruled out on the way: the
  look angle (logged: within 0.2 degrees of the mouse), Gunworks' per-shot part swap / re-equip, the per-round
  tracer settings (`media/effects/bullet_tracer_effect_<ammo id>.txt`, read only from the game's own media folder:
  rounds without a file, GoM's, Gunworks' and ours, get the engine defaults, a heavier line), the mesh transforms
  (identity, measured with the engine's importer through an ECJ harness; the mesh never enters the muzzle maths),
  JOML's axis-angle extraction (normalises, exact away from 180 degrees).

- **Piercing** (`CombatManager.calculateHitInfoList` ~2296-2396): candidates within MaxRange, within 2.75 tiles of the
  aim line, in line of sight, and listed by the native ballistics code; nearest first; the loop stops at
  `MaxHitCount` (script default 1000). `PiercingBullets` only filters later targets to within 1° of the first (seen
  from the shooter); without it the N nearest candidates are hit with no line test (GoM's Thompson, MaxHitCount 2).
  Vanilla bug: the "no reference yet" marker is −1, but `atan2` is negative for targets south of the shooter, so
  shooting S / SE / SW never filters (hits the MaxHitCount nearest). No damage split for firearms; a ÷5
  `PIERCING_BULLET_DAMAGE_REDUCTION` (~790-809) applies only when a later target sits on exactly the first one's
  offset. **GoM gives every rifle `MaxHitcount = 1`** (lower-case `c`; DoParam is case-insensitive), so its
  `PiercingBullets = true` (bolt rifles, M60, BAR, SKS, PSG-1, lever rifles) does nothing. In MP the server's copy
  must agree (extra hits past its MaxHitCount re-fire `OnWeaponSwingHitPoint`; anticheat allows ProjectileCount ×
  MaxHitCount hits).
- **Pellets** only on `RangeFalloff` guns (every GoM shotgun: `Projectilecount = 9`, `MaxHitcount = 9`): the native
  code returns at most 9 pellet records, each zombie hit by N pellets gets N independent hits (own hit roll, own
  damage); RangeFalloff guns get ×2 damage. Damage chain: head ×3, limbs ×0.05, × (1 − clothing defence), ×1.5 not
  facing, ×1.5 non-player, ×0.3, crit × max(2, CritDmgMultiplier). No distance falloff in Java; MaxRange limits
  candidates and pellet ray length. Zombie health (Normal) 1.8-2.1.
- **StatsFactory layers**: `SF.RegisterModifierLayer(id, getModifiers(w), restoreStats, isApplicable(w))`, run in
  registration order (Gunworks' Ammo first, a later mod's last). A modifier is any `function(weapon, base)`.
  `ReapplyAllModifiers` runs on equip, game start (player 0), attach / detach (`complete`, server in MP), fire-mode /
  stock / bipod changes and round-type changes; the attack hook calls `Ammo.AmmoProfileSetter` per shot, which
  returns early when the round's enum equals the gun's AmmoType, so a gun firing only its script's own round never
  gets an ammo profile (hence a layer for plain-round piercing). Since Gunworks' 2026-11-03 update the client is
  re-applied after a server-side attach / detach: the upgrade, rail and swap actions call
  `StatsSync.SendToClients` (a modData revision + weapon sync + re-equip), and the owner's client re-applies its
  held primary gun when the revision changes (`StatsSync.ApplyServerRevision`, OnPlayerUpdate; the first revision
  it sees is only noted). Ammunition.lua's per-shot re-apply for the US round's PBS-1 rule was dropped for it
  (2026-11-04); M249.lua's feed check stays (a magazine swap is no attach).
- **Item definitions**: an `item X` block in another mod's scripts (same module) replaces GoM's whole item, by mod
  load order (user, 2026-10-14). This mod changes GoM's guns from Lua instead (script setters at
  OnInitGlobalModData), so GoM's other stats and later GoM updates are kept.
- **Item sound**: `Item.DoParam("SoundRadius = n")` / `SoundVolume` (integers) and the script setters
  `setSoundRadius` / `setSoundVolume` work; copied into the gun at creation (`Item.java` ~1657), not saved, so
  loaded guns take the script value. The world sound comes from the shooting client's copy.

## Gun sound stats in GoM (item scripts, G/scripts/MarzWeapons/items/weapons/*.txt)

`SoundRadius` (tiles zombies hear it), `SoundVolume` (how strongly it draws them), `SoundGain` (playback loudness for
players). GoM is inconsistent: bolt rifles 250 volume, shotguns 200, lever rifles 180-230, but assault and battle
rifles 30-50; short-barrel carbines quieter than the M16 (real: louder). Suppressors (`AttachmentCustomStats`) ×0.3
radius and volume, ×0.9 damage, swing sound `CapGunRevolverShoot` (rifles) / `CapGunRifleShoot` (pistols); 5.56
subsonic ×0.5. Integral: MP5SD 50 / 15, ASVAL 50 / 25.

## Gun assets in GoM (for the Post-93 sub-mod's MP7 / P90; traced 2026-10-14 on the MP5 family)

Scratch tools of that trace (inspect_fbx.py, bounds.py, gripzoom.py, rt.py, synth.py) were in the session scratchpad.
- **Model scripts** (G/scripts/MarzWeapons/models/weapons/smgs.txt): `mesh = weapons/firearms/MP5|MP5_BODY` = file
  `models_X/weapons/firearms/MP5.fbx`, node `MP5_BODY` (node world transform = mesh transform); texture relative to
  `media/textures`; no `scale` line (1), `cullFace = None`. Attachment points: `muzzle` (engine: flash, shot origin,
  tracers; rotate -90 0 -180), `world` (floor pose, 0.02 0.13 0 / 180 0 180 on every rifle), `magazine`, `scope`,
  `rail_up/down/left/right`, `foregrip`, `laser_right`, `light_left`, `canon` (suppressors / muzzle devices; MP5 has
  none), `bayonet`, `stock` / `stock_folded`, `bolt_lock` / `bolt_fired` (offset = bolt travel; GoM
  AnimationsFiring.lua swaps Bolt_Fired / Bolt_Lock each shot). No `Bip01_Prop1`: the model origin is the right-hand
  prop bone.
- **ModelWeaponPart** = `partType modelName attachmentSelf attachmentParent`: an installed part whose full type equals
  partType draws modelName at the gun's `attachmentParent` point (gun origin if missing), then its own
  `attachmentSelf` (GoM parts define only `world`, so part meshes are modelled with the origin at their mount point).
  Bolts, integrated stocks and magazines are all parts (hidden part items, `MountOn = MarzGuns.FakeItem`). Guns have
  no StaticModel / WorldStaticModel: `WeaponSprite` is used in hand, on the back / holster and on the floor.
- **Mesh files**: Blender 5.1 binary FBX 7400, Geometry + Model only (no material, bones, deformers), Lcl rotation 0,
  scaling 1, UnitScaleFactor 1, Up Y / Front Z. game = (raw x, raw y, -raw z) (Assimp MAKE_LEFT_HANDED). Game space:
  +Y muzzle, +Z top (rifle-held; handgun-held guns MP5K / TEC9 / MAC10 are modelled upside down), +X the gun's left.
  Origin at the rear-top of the pistol grip (MP5 handle y ~0.02, z -0.025..-0.07; bore z 0.041). Drawn at about 0.72
  of real length (MP5 family; GoM 0.62-0.74). FAMAS (bullpup): grip at the origin, body and magazine behind it.
  One magazine FBX per gun class (`models_X/weapons/magazines/smgs.fbx`), origin at the feed lips, hanging along -Z.
- **Blender**: import with defaults gives objects at rotation (90,0,0), scale 0.01, data = raw FBX coordinates;
  `export_scene.fbx` with defaults (apply_scale_options FBX_SCALE_NONE, object_types MESH) round-trips MP5.fbx
  bit-identically except normal order. To build new: object name = node name, data = (game x, game y, -game z),
  rotation_euler (90°,0,0), scale 0.01, export defaults. (FBX_SCALE_ALL / UNITS write UnitScale 100: wrong.)
- **Textures**: gun 256x256 RGB atlas shared by its nodes (baked / painted detail: AO, wear, engraving); magazines and
  parts 128x128 RGB each. Icons `item_<Icon>.png` 32x32 RGBA: diagonal render, muzzle top right.
- **Reload animations** are chosen by a string: Gunworks sets the `WeaponReloadType` anim variable (and
  `GunworksReloadAnim`) to the `animId` registered per gun full type in GoM's `Registries/ReloadsAndAnims/ReloadAnims.lua`
  (`Registries/ReloadAnims.lua` before 2026-11-03; `ReloadAnim.RegisterMultipleWeapons({ [fullType] = { animId,
  style = "none", durations } })`; MP5 / G3 / PSG1 = "hk_rifle" with rules "rollerDelayed" since 2026-11-03 (two-stroke
  rack, `RackHKOpen` / `RackHK` gated on `GunworksRackPhase`; the old "MP5" nodes still ship and no GoM gun uses
  them: our UMPs, Vector .45 / CRB and UZI_2H stay on them, user 2026-11-04 "only if applicable to reality": the
  UMP and Vector hold their bolt open on the last round and are released after the magazine with one pull, which
  is the old MP5 rack, not hk_rifle's lock-back-first then slap; a GoM update dropping them breaks those reloads), MP5K / TEC9 = "handgun2",
  FAMAS = "famas_rifle", FAL = "fal_rifle"; aimed pistol reloads have their own nodes and durations
  (`GunworksReloadAiming`, `loadAim` / `unloadAim` / `rackAim`); GoM renames ids between versions, so
  re-check a borrowed id after a GoM update: a stale one matches no node; better, copy the nodes under an id of
  our own, since another mod's same-path node file can replace GoM's). AnimSet XMLs (both `AnimSets/player/actions/` and
  `player-vehicle/actions/`): Load / Unload / Rack / RackAim per animId, conditions `PerformingAction=Reload`,
  `WeaponReloadType=<animId>`, `isLoading` / `isUnloading` / `isRacking`, events loadFinished, rackBullet,
  ejectCasing... MP5 load = vanilla `Bob_Reload_Rifle_Load`, unload = the same reversed, rack = `MP5_Rack.X`.
  Bullpup clips are FBX (`Bob_BullpupMagIn/Out/Rack.fbx`; two files carry the stack name `Bob_BullpupRack`). Firing
  and holding: no per-gun clips (Gunworks FirearmReal*/HandgunReal* by `Weapon` = SwingAnim Rifle / Handgun).
- **Sounds**: GoM ships no gun sounds; guns name vanilla FMOD events (MP5: M9Shoot, M16Rack, M1911Equip...). A mod
  file sound: `sound X { category = Item, clip { file = media/sound/X.ogg, volume = ... } }` (GoM's M1Ping).
- **Hot Brass** ejection per gun: `RegisterWeaponParams` in G/lua/server/MarzWeapons/HotBrass/CustomParams.lua (MP5
  forwardOffset 0.36, sideOffset 0.08, heightOffset 0.48, ejectAngle 80; FAMAS forward 0.10).

## Gun data and registries in GoM (MP5 family as the template; traced 2026-10-14)

Full report kept in the session; the essentials, all `require`-able public Gunworks modules (call after GoM's file):
- **Gunworks / GoM updates of 2026-11-24 and 2026-12-01** (checked 2026-12-22; Workshop history: GoM 11-23, 11-24,
  12-01, nothing since; Steam's file dates on this PC are download dates, so "changed since" = files newer than the
  11-23 download). 12-01 changed: GoM `Compatibility/ModularGoMBridge.lua` (adds an unreleased mod `MarzModular`'s
  STANAG / PMAG / CMAG items as ModelWeaponParts to GoM's AR guns at OnInitGlobalModData; not followed: the mod is on
  no Workshop page yet, and our STANAG guns draw GoM's magazines at their own size, so its items would need `_GoT`
  copies), FAMAS.fbx (followed 12-19, `RESCALED`), bipods.fbx / foregrips.fbx and their textures (fit_audit: no
  foregrip or bipod flag; gom_drift 0 reported); Gunworks `ReloadAnim/Rules.lua` (new `flipMag` step for
  ISStackedMagazine, `planReload`; `hasRules` / `buildContext` / `evaluate` unchanged for GoMFixes.lua),
  ISStackedMagazine.lua, API_DOCS. Every borrowed animId is still in GoM's AnimSets, GoMReloads DURATIONS equal GoM's
  RELOAD_DURATIONS, gen_scripts / gen_post93_guns / tooltip generators gave no data change. Followed the 11-24 rules
  where we had missed them: the Colt 635 got GoM's XM177 `boltCatchAfterEmptyInsert` and HoldOpen (the real gun holds
  open; `tests/reload_rules_test.py` now checks every borrowed reload for GoM's rules, run it after a GoM update), the SV-98 / SV-99 `keepActionWhenStopped` (every GoM bolt rifle's preset has it); GoM's
  `Tooltip_weapon_Pistol_Underbarrel` got English (gen_scripts.py).
  gen_scripts.py also writes the 9x18 / 7.62x25 casing names now (they were only in ItemName.json, so a run dropped
  them). fit_audit's 40 other flags are all false alarms, checked 2026-12-22: M250 / M250A1 (rail on the cover, a part),
  SCARs and HK416 / HK416 .22 / HK417 (measured on the sights-up body; on `_FD`, which any optic draws, at most 3.4
  deep, within the limit of GoM's). The 9A-91 / VSK-94 optics "4 deep" were the audit's own mistake: its inside test
  counted ray hits through all overlapping boxes at once, so faces lying on each other were counted once and clamps in
  the open air beside the bracket read as inside. `is_inside` asks each solid on its own now; those optics sit 0.1-0.8
  in the strip (GoM's median 0.2-1.6), renders agree, no gun file changed.
- **Gunworks / GoM update of 2026-11-10** (checked 2026-11-12, files dated after 2026-11-05): GoM's item spawner reads
  `minAmountChance` / `maxAmountChance` now (our kits renamed from `amountChance`, see "SCAR loot"), and it resolves
  spawners on zombies itself (Hooks/ZombieAttachmentSpawners.lua); GoM reworked its own reloads (new `ak47_marz`,
  `ar15_marz`, `bar_marz`... nodes, `*_HB.xml`) but still ships every id ours borrow (MP5, handgun2, pistol_reload,
  famas_rifle, left_handle_load, m60_lmg, ak_rifle, ar15_rifle, m203_reload), with the same clip lengths as
  GoMReloads.lua; Gunworks' Animations.lua keeps releaseActionLock / releaseActionLockForce / lockActionOpen /
  CheckStates as RPK.lua and M249.lua wrap them; RackPhases.lua's new opening / closing path is opt-in;
  ReloadAnimHooks.lua (our rack-speed fix in GoMFixes.lua), Ammo.lua and the ReloadAnim utils HandMagazines.lua
  wraps did not change; RateOfFire / StatsSync keep the calls we make. Still broken in GoM (our GoMFixes.lua still
  needed): the overpressured 5.56's spread key, the K98 bayonet registration, its box recipes' walk tag.
- **Gunworks / GoM update of 2026-11-03 / 04** (checked 2026-11-04): GoM's registries moved to
  `Registries/ReloadsAndAnims/` (ReloadAnims, AnimationsFiring, ReloadRules; our `pcall(require, ...)` lists point
  there now). New in Gunworks: the reload route (above, charging handles); reload rules / split racks
  (`ReloadAnim/Rules.lua`, a profile's `rules`; none of ours use them); aimed reload durations (`loadAim` ...);
  `StatsSync.SendToClients` (used by its upgrade, rail and swap actions; its fold actions and ours do without);
  the **bipod stance** (`WeaponSystems/Utils/BipodSystem`: `RegisterBipod(deployedPartFullType)`; a ranged gun in
  the primary hand with a registered part rests on a low wall, open window or 26-50 high surface ahead while aiming,
  key G switches automatic / toggle, Y places in toggle mode; GoM registers its rail bipod and the M60 / BAR / M24
  ones in `Bipods.lua`). Ours register their integrated deployed bipods next to `FoldingBipod.RegisterWeapon`
  (M249, RPD, RPK / RPK-74, AUG HBAR); GoM's rail bipod on our guns is GoM's registration. GoM also fixed the M14's
  and M16A2 M203's muzzle points (MuzzlePoints.lua no longer sets them) and its hand magazine grips are unchanged
  (our `_GoT` copies compared).
- **Item**: copy `MarzGuns.MP5` (G/scripts/MarzWeapons/items/weapons/smgs.txt 102-233): `AmmoType` = the round's id,
  `MagazineType` (default mag, overwritten at run time), `WeaponReloadType = boltaction` (engine mechanics; the
  animation comes from ReloadAnim), `SwingAnim = Rifle` (= anim `Weapon` = firearm; Handgun for one-handed),
  `AttachmentType` Rifle (back) / Holster, `OnCreate = MarzGuns_OnCreate.AttachParts`, a `ModelWeaponPart` line per
  possible part (bolt states with the gun's own bolt model, stock states, every magazine, rails, each accessory).
  Magazines: `ItemType = base:weaponpart`, `PartType = Clip`, `MountOn = <guns>`, `CanAttach / CanDetach =
  MarzGuns_AttachAndDetach.IsMagazine`, `DisplayCategory = WeaponMagazine`, `AmmoType` = the round. Repair:
  `fixing Fix X { Require = <gun>, Fixer = MarzGuns.RepairPack; Aiming=3, }`.
- **Guns are not in ammo families, their magazines are** (`Ammo.RegisterItemWithFamily(family, mags)`), except guns
  loaded directly (bolt rifles, shotguns, SKS, revolvers).
- **Registries** (GoM file → Gunworks API): Magazines.lua → `Magazine.RegisterMagazineProfile(name, mags)` (appends) +
  `RegisterWeaponWithProfile(name, gun)`; RPM.lua → `RateOfFire.RegisterWeapon(gun, { rpm, burstCount, enableSpread,
  sustainedSpread, maxSpread })` (**required** for RealAuto / RealBurst; RecoilDelay forced to 1 in those);
  AnimationsFiring.lua → `Animations.RegisterWeaponWithAnimatedParts(gun, { SingleAttachment = { open =
  "MarzGuns.Bolt_Fired", locked = "MarzGuns.Bolt_Lock" }, cycleTicks = 3 })` (**not** the API_DOCS `attachments =`
  form, which Animations.lua never reads); ReloadAnims.lua → `require("WeaponSystems/ReloadAnim/HandlerFactory")
  .RegisterWeapon(gun, { animId = "MP5", style = "none", durations = { unload = 1.2, load = 1.5, rack = 1.2 } })`;
  Stocks.lua → `FoldingStock.RegisterWeapon(gun, { attachments = { partType = "StockIntegrated", folded, deployed },
  initialState = "folded" })` + CustomStatsAttachments stats for the deployed part (MP5: HitChance ×1.15,
  AimingTime ×0.75); UniversalAttachments.lua → `UniversalAttachment.RegisterWeapon(gun, { ["MarzGuns.Picatinny_Rail"]
  = { Up, Down, Left, Right } })`; PermanentAttachments.lua → `PreventRemovals.Register({ mags })`;
  `require("MarzWeapons/OnCreate/AttachmentPointsTable").weaponAttachmentTablesAndChances[gun] = { required = {
  "MarzGuns.Bolt_Lock", <folded stock> }, optionals = { "mag:chance", "part:chance:PRU|PRD|PRL|PRR" } }` (spawn parts,
  ammo filled with the gun's script round).
- **Attachments**: MountOn lists are in the part scripts; `DoParam("MountOn = ...")` replaces; Gunworks
  `GSU.AddWeaponsToMountOn(part, guns)` appends (writes `"; "`, untested). Optics need `Picatinny_Rail_Up`, foregrips
  rail down, lights rail left, lasers rail right. Pistol suppressors (M&P, Shh9) need `Pistol_Muzzle_Mount_Device`.
- **Spawns**: `require("MarzWeapons/OnCreate/ItemSpawnerTable").ItemSpawnerMap`: insert a new alternative (gun + its
  magazines + box) into `MarzGuns.Zombie_Police_SMG_Spawner` (SWAT zombies, police bags, prison riot, SWAT trucks),
  `World_Short_SMG_Spawner` (gun stores, bandits) or `World_Anachronistic_Spawner` (post-1993 guns: G36, Benelli M4,
  AA-12...; only in FirearmWeapons_Late, SafehouseBin_Late, SurvivorBag_Late, BanditBag_Late). GoM's `addItem` is
  local. Post-93's guns: see "Post-93 loot in GoM's spawners".
- **Tooltips**: `require("MarzWeapons/ItemTooltipsTable").tooltipsPergun[gun] = { "Uses ...", "Available Picatinny
  Slots: ..." }`. Hot Brass `RegisterWeaponParams` by gun full type; Hot Brass already ships `HBVCEF.46x30_Casing`
  and `57x28_Casing` and P90 (downward: forward 0.35, side 0.10, height 0.50, shellForce 0.10, sideSpread 10,
  ejectAngle 0, verticalForce -0.6) / MP7 (forward 0.40, side 0, height 0.45, shellForce 0.60, sideSpread 30)
  values for another mod's guns. Ammo Maker already has types `46x30` and `57x28`.
  **Ours since 2026-10-15** (user: "MP7 and P90 just drop casings on the ground"): Hot Brass launches a casing from
  a point in front of the shooter (`doSpawnCasing`: forward / side in the facing, height above the feet; velocity
  from shellForce at `ejectAngle` off the facing, `heightSpread` / 200 up, plus `verticalForce`), never from the gun
  model. Pistol-held guns start where GoM's MP5K / TEC9 / MAC10 do (forward 0.55, side 0.06, height 0.53): the MP7
  uses those with shellForce 0.60 / sideSpread 50 / heightSpread {80, 100} / ejectAngle 80; the P90 falls from
  under the gun (forward 0.50, height 0.45, shellForce 0.15 forward, heightSpread {0, 10}, verticalForce -0.05,
  ~0.5 s) because -0.6 landed it almost at once. Flight at 60 fps (`stepCasing`: velZ -= 0.02, z += velZ x 0.05,
  xy += v x 0.1, drag 0.97 / 0.995): MP5K ~1.0 s and 1.8 tiles out.
- **GoM seems to plan 5.7 content** (ItemName keys `MarzGuns.57x28_Bullet/Box/Carton/Crate`, `MarzGuns.FIVESEVEN`;
  round, casing models and items for 4.6x30 and 5.7x28). Gunworks registers `swmg:bullet_57x28` with no item. Use our
  own module and ids, never `MarzGuns.` / `SWMG.` names.

## Cartridge Holder (main mod, 2026-12-13; built, not played; models approved: "let's keep what we have right now")

- **What** (user: "I want the bolt action ones to be the same as shell holder but it's their calibre instead on the
  side"): `GunsOfTien.Cartridge_Holder` on GoM's M24, Remington 700, Model 70, M1903 and Mosin, then its W1894, M1895
  and W1873 with flat-nosed rounds ("carbine gets no pads and no slots": never the W1873 Short Carbine): GoM's Shellholder
  (its part type `Shellholder`, weight 0.7, no tool) with five of the rifle's own cartridges. Not the SV-98 (own cheek
  rest) or SV-99 (thumbhole stock). Excludes the cheek pads (same place) and the Mosin's sawn stock.
- **Model**: `scripts/build_round_holders.py` (seconds): the sleeve is the stock's convex hull per station, pushed out
  where a corner falls between two rays (the corners poked through at first); rounds lathed from CIP / SAAMI sizes at
  the gun's own mm. Review photos: references/round_holder/search/ (about 4 in 5 carry the bullets down; most sit on the
  stock's right side with loops over most of the case: offered, the user kept GoM's left side and the short loops).
- **Effect** (user: "shell holder should just make reloading faster. remove that fire faster crap"): `StockAmmo.lua`
  wraps `ISReloadWeaponAction.setReloadSpeed` (client and server alike): ReloadSpeed x1.15 while loading, as vanilla's
  ammo strap, for both holders. GoM's Shellholder did nothing: no GoM or Gunworks Lua reads it since November 2026
  (searched 2026-12-13), only its tooltip still said "fire 40% faster". Test: `tests/stock_ammo_test.py`.
- **Loot**: 5% fitted on the eight rifles, and GoM's replacement of vanilla's ammo straps, as its Shellholder.
- **Page**: preview67 with the nylon rest (user: a new page, preview65 stays as it is).

## Cheek pads (main mod, 2026-12-11; built, not played; model approved: "it looks good")

- **What** (user, 2026-12-10 / 11; coverage in docs/cheekpad_coverage.md, open work in TODO.md "Cheek pads"): a cheek
  part on every gun whose real stock takes one; guns with a cheek rest built in get the same bonus without a part;
  collapsible stocks take none. First and only one built: the **Leather Cheek Pad** on GoM's Mosin.
- **Model**: the US M1C / M1D Garand's lace-on pad (no source shows a pad issued with the Soviet 91/30 PU, searched
  2026-12-11; references/mosin_cheekpad/). `scripts/build_cheekpads.py` cuts GoM's own stock faces between the pad's
  ends, solidifies them 3 mm outwards (the sleeve: tight on the stock by construction), and adds a molded panel on
  the cheek (+x, left: GoM's bolt handle is at -x) side built as rings of the outline offset along each vertex's
  bisector (bmesh insets spiked on short edges; a lone face's inset_region only moves it). Outline and edges read off
  photo m1d_garand_leather_cheek_pad/01 in px and laid on the gun's comb line, scaled by butt height (no maker gives a
  size). Guesses: panel 10 mm proud, leather 3 mm. Texture drawn by the builder (stitching, grommets, lace).
  `render_cheekpads.py -- OUT` renders the review views (flipped to the game's handedness); gap_scan finds only the
  leather's end step above the comb. Review sheet docs/cheekpad_mosin_review.jpg; icon `make_cheekpad_art.py`.
  GoM's MOSIN texture is greyscale (RGB 12-167), not a transparency in the renders.
- **Wiring**: item `GunsOfTien.Leather_Cheek_Pad`, PartType `Cheekpad` (gen_scripts.py `CHEEKPADS` / `cheekpads()`,
  floor point from scripts/cheekpad_bounds.json, the offcuts' rule); one model per gun in the gun's own space, drawn at
  a `cheekpad` point at the gun's origin, which shared/GunsOfTien/CheekPads.lua adds (with the ModelWeaponPart line)
  through GoMAttachments.lua, also on our MOSIN_SAWNBARREL. Screwdriver via `RegisterPartTools`. Stats only with a
  magnified optic (a fitted Scope whose type ends in "Scope": GoM's *_Scope vs *_Sight, our *_Integrated_Scope):
  Aiming Time -5, Hit Chance +3% (CustomStatsAttachments for the pad, our layer `GunsOfTien_CheekRest` for
  CheekPads.INTEGRATED: guns whose MODEL has a cheek rest: PS90, SV-98, Mk 14, MDRx .223 / .308, PSG-1, SVU; not the
  SCARs or GoM's SVD, whose models show none (user, 2026-12-11)). SawnStock.lua takes the pad off when a stock is
  sawn and UpgradeExclusives hides it on every sawn-off stock. Tooltips: the pad's lines (Tooltips.lua), "Can attach
  a cheek pad", "Integrated: cheek rest" and its bonus line (GunLines.lua). Loot: one more choice in GoM's
  World_Optics_Magnified_Spawner (gun stores, hunting lockers, garages, army storage).
  The P90 riser (main mod item, fits only the P90 TR) is added there by Post-93's Loot.lua (2026-12-13).
- **Nylon Cheek Rest** (rebuilt 2026-12-13, approved: "this is such an improvement I like it"; Mini-14, AC-556, Camp
  Carbine, FAL): `scripts/build_nylon_rest.py`, files of its own (GunsOfTien_NylonRests.fbx, NYLONREST.png,
  scripts/nylon_rests.json) on build_round_holders.py's `Stock`. What made it work where the first failed: read off one
  clear photo part by part; the sleeve as the stock's convex hull; Velcro, webbing and stitching in a texture laid over
  the whole side (u along the stock, v from the lower edge to the comb) instead of geometry in flat colour cells.
- **Universal Cheek Pad** (2026-12-13, from the user's picture references/cheekpad_universal/; "keep MP5 AUG and G3 pads,
  but this universal cheek pad should also fit" them and the M16s, AR-15, SR-25, Mk 11): `scripts/build_universal_pad.py`
  (files of its own, as the nylon rest). Outlines read off the picture; plates at the stock's widest point; the saddle's
  top 21 mm over the comb on every gun (the G3's: "make all use the G3 setting", after a height per scope was shown).
  The AR stocks have their buffer tube inside: `Stock.ring` casts from outside, only the belly from the middle.
- **Stock pads** (2026-12-13, the user's pictures references/buttpads/; "for now only add P90 butt and AUG butt pads"; the
  AK's shelved, TODO.md): P90 Stock Pad (P90, P90 TR, PS90) and AUG Stock Pad (all four), `scripts/build_buttpads.py`
  (lofts and exact booleans in mm; `BUTT_<GUN>` in render_cheekpads.py), `shared/GunsOfTien/StockPads.lua`. The P90s
  share one butt, the AUGs another, so three nodes (the P90 and P90 TR are modelled upside down, the PS90 is not). Part type
  `RecoilPad` (vanilla's), a slot beside the cheek pad's. Bonus: automatic spread x0.9 and Hit Chance +2. **Recoil Delay
  bonuses do nothing on a Gunworks gun**: RateOfFire.lua's layer sets it to 1 in RealAuto, RealBurst and RealSingle.
- **AUG riser's knobs** (2026-12-13, user: "Don't they use these too?"): star knobs like the Universal pad's, on the left,
  bolt heads on the right, as the user's CoD screenshot shows (references/cheekpad_universal/user_aug_riser_cod.png);
  plain discs until then. The HK cheek piece has none: pegs inside it snap into the stock's bushings.
- **One design per family** (user, 2026-12-11: "invent a different [pad] for each gun ... like the muzzle devices ...
  close to the family"; table in docs/cheekpad_coverage.md). The first Mosin model was rejected ("the bottom part ...
  are shoe laces ... our model looks like shit"): the lace-on pad is one piece whose two grommet rows are laced across
  an open gap where the wood shows; rebuilt with the gap, grommets and thongs as geometry. Builder lessons
  (build_cheekpads.py header): read photo heights as fractions of the stock's local comb-to-belly height (absolute
  heights broke on other stocks); measure a stock by BVH rays, the butt as the tallest section within 60 mm of the
  rear (slanted butt plates); lay the leather on fixed angles round the section (columns from a moving edge twisted
  it); a raised panel as a heightfield over a regular grid (rings and filled caps shaded in streaks); rigid parts on a
  plane fitted to the stock's side (conformed steel folded). Designs: LACE_ON (Mosin, Garand, M1903, M14, SKS),
  UP1 (the real Russian УП-1 riser for the AKs, RPKs and RPD, plate on the left side as in every photo), and one
  engine for the rest (DESIGN_SPECS: the first NYLON wrap, replaced (above); the CUFF and
  SHELL wraps with cartridge / shell loops were dropped 2026-12-12 (GoM's Shellholder on the shotguns, nothing on
  the lever guns, Model 70 and Remington 700 for now); the AR saddle with a straight top over the comb (parked); HK,
  P90 and AUG as rigid moulded shells, `hk_shell`, since 2026-12-12: a profile swept along the stock (round or
  flat-and-rounded top, flat sides as wide as the widest point of the stock under it, solid above the comb), options
  for a side profile `top`, a tapered tongue, a window, a straight lower edge, M-LOK slots, panels and knobs; placed
  by `centre` / `span="flat"`, which find the flat of the comb: it ends where the comb rises or drops 3 mm or the belly
  drops 20 mm in a step, measured past a curved butt end; guns modelled upside down (P90 TR, `upside`) are built on
  the turned gun and shown turned in renders and icons). Wrap / saddle sheets join
  stations with a zipper by angle (an edge moving along the stock stepped a column at a time), cords follow the
  section round the belly (a straight cord showed daylight under a rounded belly), a hollow stock (MP5A2's sling
  slot) reuses the last good section. Per gun: mm from model / real length, or GoM's shotgun 0.00064 where the body
  has no barrels (break-actions), k < 1 for a short stock (W1873 Carbine), rear_off past a butt frame (M24). One
  shared texture CHEEKPADS.png (photo-px leather halves plus a strip of solid colour cells). gen_scripts.py writes
  items / models and lua/shared/GunsOfTien/CheekPadsTable.lua (pad -> gun -> model, gun models); CheekPads.lua adds
  points and lines from it. Review sheets: scripts/cheekpad_review.py.
