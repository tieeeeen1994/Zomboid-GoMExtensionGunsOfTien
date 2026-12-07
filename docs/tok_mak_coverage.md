# Sa vz. 24 / vz. 26, APS Stechkin, PM-63 RAK: reference coverage

Written 2026-12-07 before pass 0, as the working rules ask: each part x angle, the photo that shows it clearly, gaps
named. Search paths are under `references/<gun>/search/` (each folder's `index.txt` has the source URLs), fetched
series under `references/<gun>/raw/` (`SOURCES.tsv`). Only real photos count: the many game renders and 3D-store
models in the sweep (dark or gradient backgrounds, wireframes, "World of Guns") are left out, as are airgun replicas
where they differ from the firearm.

## Sa vz. 24 and vz. 26 (`references/sa26/`)

### Which gun the photos show

- **vz. 24 / vz. 26** (7.62x25mm, ours): the grip and the magazine lean forward, one 32-round magazine. vz. 24 = fixed
  wooden stock, vz. 26 = folding steel stock with a pierced butt plate that doubles as a forward grip when folded.
- **vz. 23 / vz. 25** (9x19mm, not ours): the grip and magazine stand square to the receiver (24 / 40 rounds). Half
  the sweep's "vz. 26" hits are these. They share the receiver tube, sights, forend and stocks, so their photos help
  only for those parts; each such use is marked "9mm".

### Photos used

| id | file | what | side |
|---|---|---|---|
| V24 | search/samopal_vz_24_wooden_stock/02.jpg (1201x1200) | Prague Military History Institute's vz. 24, studio | left, flat |
| C24 | search/samopal_vz_26_pohled_shora_detail/08.jpg (1207x452) | csla.cz vz. 24 | left, flat |
| K24 | search/samopal_vz_24_wooden_stock/05.jpg (700x700) | auction vz. 24, dark stock | left, flat |
| O26 | search/samopal_vz_26_top_view/02.jpg (2560x1707) | vz. 26 on orange, stock open | right, flat |
| H26 | search/samopal_vz_26_pohled_shora_detail/13.jpg (800x456) | the Institute's vz. 26, stock open | left, flat |
| S26 | search/samopal_vz_26_top_view/01.jpg (821x467) | csla.cz vz. 26, stock folded | left, flat |
| MZ0-6 | raw/mz_000..006.jpg (3840x2880) | a 1952 vz. 26 (deactivated): 0 right folded, 1 grip right, 2 **top**, 3 right open, 4 left folded, 5 rear cap and markings, 6 grip left | right, left, top, close-ups |
| SG0-2 | raw/sg_000..002.jpg (2560x1708) | a vz. 26 in the white, stock folded and open, loose magazine | right |
| ST | search/sa_vz_26_submachine_gun_left_side/15, 20, 21, 22, 23, 29 (1024-2000) | one gun with its sling, studio white | 3/4 front and rear, both sides |
| FS | search/sa_vz_26_submachine_gun_left_side/01, 02, 03, 24, 25 (1960-2048) | field-stripped on burlap: bolt, trigger group, magazine in the well, stock hinge, butt plate | parts, close |
| MU | search/sa_vz_26_submachine_gun_muzzle_front_view_barrel_nut/19.jpg (2000x2000) | muzzle, barrel nut and front sight ears | right, close |
| RC | search/samopal_vz_26_pohled_shora_detail/14.jpg (800x600), muzzle.../23.jpg | rear cap, rear sight | 3/4 rear, close |
| MAN | search/samopal_vz_26_top_view/17.jpg (700x497) | the army manual's page: line drawings of both guns | drawing |
| CUT | search/samopal_vz_26_pohled_shora_detail/16.jpg (683x317) | the manual's lengthwise section | drawing |
| WC | search/samopal_vz_24_left_side_museum/03.jpg (600x427) | the army wall chart "7,62mm samopal 24 a 26" | drawing, small |

### Coverage

| part | left | right | top | front / rear | 3/4 | status |
|---|---|---|---|---|---|---|
| receiver tube, rear cap, barrel nut | V24, H26, MZ4 | O26, MZ0, MZ3 | MZ2 | rear: RC | ST | ok |
| ejection port | none (right side only) | O26, MZ0 | MZ2 | none | ST | ok |
| cocking handle and its slot (left) | V24, MZ4 | none | MZ2 | none | ST | ok |
| front sight ears, rear sight | V24, MU | O26, MZ0 | MZ2 | RC | ST | ok |
| barrel and muzzle | V24 | O26, MU | none | none straight | ST | ok (a round barrel) |
| forend (brown plastic), trigger guard, trigger | V24, MZ6 | O26, MZ1 | none | none | ST | ok |
| grip and magazine housing, magazine catch | V24, MZ6 | O26, MZ1 | none | none | ST, FS | ok |
| 32-round magazine | V24 | O26, SG | none | FS (in the well) | SG (loose) | ok |
| wooden stock (vz. 24) | V24, C24, K24 | none | none | none | none | **gap**: no right side, top or rear view; a plain slab, built as the left mirrored at the receiver's width, said so on the sheet |
| folding stock open (vz. 26) | H26 | O26, MZ3 | none | none | ST | ok |
| folding stock folded, butt plate | MZ4, S26 | MZ0, SG | none | none | ST, FS | ok |
| stock hinge | H26, MZ4 | O26, MZ3 | none | FS | FS | ok |
| sling loops | V24 | O26 | none | none | ST | ok |

### Published sizes

- Wikipedia "Sa 23": 686 mm with the stock open or fixed, 445 mm folded; barrel 284 mm; 3.27 kg (vz. 25 / 26) and
  3.5 kg (vz. 23 / 24) empty; 650 rounds a minute; magazine 32 rounds (7.62mm models).
- The army manual page (MAN): vz. 24 without magazine 3.3 kg, vz. 26 3.1 kg; empty magazine 0.23 kg, full 0.52 kg.
- Not found yet: the receiver tube's diameter (the top view MZ2 gives it against the known length).

## APS Stechkin (`references/aps/`)

### Which gun the photos show

- **APS** (1951, ours): plain muzzle, the slide's safety / selector lever on the left, a rear sight drum
  (25 / 50 / 100 / 200), chequered brown grips, a slot in the grip's back for the holster-stock.
- **APB** (1972, not ours): a longer threaded barrel past the slide, a wire stock that carries the suppressor.
- **Gletcher APS** airgun (not a reference for the muzzle, markings or magazine; its outline follows the pistol).
- Holster-stock: **wood** (early guns) and **brown bakelite** (the common one). Both real; which to build is asked.

### Photos used

| id | file | what | side |
|---|---|---|---|
| L1 | search/stechkin_aps_pistol_left_side/25.jpg (1556x1058) | APS, studio white | left, flat |
| L2 | ~~search/stechkin_aps_pistol_left_side/20.jpg~~ | **a game's 3D model, not a photo** (as 25.jpg, first listed as L1, and 21.jpg, Q1): not references | - |
| L3 | search/stechkin_aps_field_stripped/20.jpg (1536x1024) | APS, studio white (Dockery Armory): **the measuring photo**, level as grids/l3_level.jpg | left, flat |
| R1 | search/stechkin_aps_pistol_right_side/02.jpg (840x560), 14.jpg (612x430) | APS | right, flat (small) |
| Q1 | search/stechkin_aps_pistol_left_side/21.jpg (2500x1900) | APS and magazine | left 3/4 front |
| Q2 | raw/commons_006.jpg (1920x1280) | APS lying on cloth | right 3/4 front, from below |
| F1 | raw/commons_007.jpg (1920x1280) | muzzle-on | front |
| B1 | search/stechkin_aps_selector_rear_sight_closeup/01.jpg (360x600) | slide top, hammer, rear sight from behind | rear-top, small |
| B2 | search/stechkin_aps_selector_rear_sight_closeup/05.jpg (1920x1920) | selector, hammer, sight drum, serial | left rear, close |
| B3 | search/stechkin_aps_selector_rear_sight_closeup/06.jpg (800x533) | slide from behind and above | rear 3/4 top |
| T1 | search/stechkin_aps_field_stripped/17.jpg (1200x750) | APS on a log | left 3/4 top |
| FS | search/stechkin_aps_field_stripped/03.jpg (840x560), selector.../10.jpg (760x535) | field-stripped: slide, spring, frame, magazine | parts |
| CUT | search/stechkin_aps_selector_rear_sight_closeup/15.jpg (1000x835) | Soviet sectioned drawing | drawing |
| MG | search/stechkin_aps_20_round_magazine/23-27.jpg (1203x800) | the 20-round magazine alone | both sides, edges |
| WCH | search/stechkin_aps_20_round_magazine/13.jpg (1600x718) | the Soviet wall chart | drawing |
| SA1 | raw/commons_005.jpg (1920x1280) | APS with the wooden holster-stock fitted | left 3/4 |
| SA2 | search/stechkin_aps_field_stripped/15.jpg (800x533), 09.jpg (900x600) | APS with the bakelite holster-stock fitted | left 3/4 |
| SA3 | raw/commons_009.jpg (1920x1440) | museum APS with stock fitted (V. Kuzmin) | left, flat, behind glass |
| SA4 | search/апс_стечкин_с_пристегнутой_кобурой_прикладом/01.jpg (1024x360) | kalashnikov.ru: an early APS (black grips) with the wooden holster-stock fitted | left, flat |
| TR | search/апс_стечкин_вид_сверху_затвор/10.png, 15.png (1128x741, 885x526) | a sectioned training APS: the frame's inside, hammer and spring seats | 3/4, close (cut open, not the outside) |
| HB | search/stechkin_aps_holster_stock_attached/01-04, 06-17 (1599-2560) | one bakelite holster-stock from every side, the lid open, the spring clip, the steel attachment iron | all |
| HW | search/апс_стечкин_кобура_приклад/02, 06, 09, 17, 18, 25 | wooden holster-stocks | sides, 3/4, end |

### Coverage

| part | left | right | top | front / rear | 3/4 | status |
|---|---|---|---|---|---|---|
| slide outline, serrations | L1 | R1 | B1 (rear part) | F1 | Q1, Q2, T1 | top of the slide's front half: T1 only (oblique) |
| frame, dust cover, trigger guard, trigger | L1 | R1 | none | F1 | Q1, Q2 | ok |
| selector lever and its marks | L1, B2 | R1 (the far end) | B1 | none | B3 | ok |
| hammer, rear sight drum | L1, B2 | R1 | B1 | B1 | B3 | ok |
| front sight | L1 | R1 | none | F1 | Q1 | ok |
| muzzle, barrel | L1 | R1 | none | F1 | Q2 | ok |
| grips, lanyard loop, magazine catch (heel) | L1 | R1 | none | none straight | Q2 (from below) | ok |
| stock slot in the grip's back | none | none | none | **none** | SA2 (with the stock in it) | **gap**: no photo of the bare slot; hidden when the stock is on, a plain groove when off |
| 20-round magazine | L2 | none | MG | MG | Q1 | ok |
| holster-stock, bakelite | HB | HB | HB | HB | HB | ok |
| holster-stock, wood | HW | HW | none | HW (end) | HW | ok |
| stock fitted to the gun | SA4, SA3, SA2 | none | none | none | SA1 | angle of stock to bore from SA4 (flat, clear) |

### Published sizes

- Wikipedia / Modern Firearms: 225 mm long, barrel 140 mm, 1.22 kg empty, 20 rounds; 540 mm with the stock;
  holster-stock 0.56 kg; 750 rounds a minute by the book, about 650 seen (Forgotten Weapons), the reducer in the grip.
- Not found yet: width (slide and across the grips), height. To read off F1 against the bore.

## PM-63 RAK (`references/pm63/`)

### Which gun the photos show

- **PM-63** (series production from 1967, ours): the slide's spoon compensator under the muzzle, the folding
  foregrip, the stock's two rails along the frame with a folding butt plate.
- The **1964 prototype** (raw/fw_011) and the suppressed trial gun (raw/fw_009): not ours.

### Photos used

| id | file | what | side |
|---|---|---|---|
| A0, A1 | raw/sally_000.jpg, sally_001.jpg (2560x1244) | a 1971 gun, stock open, foregrip down, holster; level in the builder's frame as grids/a0_level.jpg, a1_level.jpg | left, right, flat |
| A4 | raw/sally_004.jpg (2560x1920) | stock in, foregrip up | left, flat |
| H1 | search/pm_63_rak_submachine_gun_left_side/22.jpg (999x588) | stock in, foregrip up | right, flat |
| A2, A3 | raw/sally_002.jpg, sally_003.jpg | markings and rear sight, trigger and guard | right, close |
| A5, A7 | raw/sally_005.jpg, sally_007.jpg | the slide from above | **top** |
| A6 | raw/sally_006.jpg | breech, ejection port | top, close |
| A8 | raw/sally_008.jpg | from below, magazine out | **bottom** |
| E0 | raw/fw_000.jpg (2098x1445) | field-stripped: slide, barrel, spring, frame, 25-round magazine | right, parts |
| E1 | raw/fw_001.jpg (1312x783) | butt plate and its hinge | close |
| E2, E3 | raw/fw_002.jpg, fw_003.jpg | slides: sights, top, the spoon | 3/4, top / bottom |
| E5 | raw/fw_005.jpg (1417x1263) | front of two guns, slide forward and back | front 3/4 |
| E6 | raw/fw_006.jpg (1976x864) | two slides from below | bottom |
| E8 | raw/fw_008.jpg (1417x1063) | three guns' grips from below: base plates, heel catches, the grip's back (not a rear view of the gun, as first listed) | below, 3/4 |
| E10 | raw/fw_010.jpg (1975x765) | **cocked** (slide 55.5 mm back, the barrel bare in the spoon), stock open, foregrip down, 25-round magazine; grids/e10_level.jpg | left, flat |
| MG | search/pm_63_rak_magazine_15_25_round/02, 04, 06, 12, 15, 16, 17 | 15 and 25-round magazines | sides, edges, lips |
| FR | search/pm_63_rak_field_stripped/17, 20, 22.jpg (1203x800) | the bare frame | both sides, 3/4 |
| PAT | raw/commons_000.jpg (1654x1013) | the patent drawing with cross-sections | drawing |
| R3 | search/pm_63_rak_rear_view_stock_folded/03.jpg (1848x805) | stock in, foregrip up, black and white | right, flat |
| D11 | search/pm_63_rak_rear_view_stock_folded/11.jpg (1000x1000) | one gun twice, stock in, foregrip down | left and right, flat |
| W3 | search/pistolet_maszynowy_wz_63_rak/03.jpg (1417x1417) | stock in, foregrip up, 25-round magazine, a ribbed lever in place of the rear knob; grids/w3_level.jpg (two landmarks, about 7 % off) | right, flat |
| W25, W8 | search/pistolet_maszynowy_wz_63_rak/25.jpg (2048x1070), 08.jpg (1840x868) | stock in, foregrip down; the frame close | left, flat |
| SM | search/pistolet_maszynowy_wz_63_rak/18-21, 27, 28 (800x600, 700x700) | one gun: both sides, frame and markings close | left, right, close |
| Q | search/pistolet_maszynowy_wz_63_rak/06 (2048x1026), 14 (2500x1452), 22 (1386x698), 26 (1256x685) | stock open from the front right and the rear left; foregrip down from above; from above right | 3/4 |
| SL | search/pm_63_rak_slide_compensator_closeup/01 (1535x1152), 02, 03, 05 (1280x960) | two slides close (rear sight, port); a slide alone: 3/4, side, underside | 3/4, side, bottom |
| GB | search/pm_63_rak_slide_compensator_closeup/06.jpg (770x513) | the grip's base and the magazine well | 3/4 from below |

The second pass (2026-12-07) went through the four sets left over: `pistolet_maszynowy_wz_63_rak`,
`pm_63_rak_slide_compensator_closeup`, `pm_63_rak_rear_view_stock_folded` and `pm_63_rak_holster_kabura` (holsters
and a turquoise printed dummy only: nothing for the gun). Left out there: the railed modern rebuild (compensator
13), cutaway drawings and game renders (wz_63 02, 10, 13, 15; compensator 14, 20), the Lugers (wz_63 29, 30).

### Coverage

| part | left | right | top | front / rear | 3/4 | status |
|---|---|---|---|---|---|---|
| slide, sights, spoon compensator | A0, A4, E10, W25 | A1, H1, R3, W3 | A5, A7, E3 | E5, E8 | E2, SL | ok |
| ejection port | none (right / top) | A1, H1, R3 | A6 | none | E2, SL | ok |
| frame, trigger guard, trigger | A0, W8, SM | A1, A3, R3 | none | E8 | FR, Q | ok |
| grip, magazine catch | A0, A4, W8 | A1, H1, W3 | none | E8 | FR, GB | ok |
| folding foregrip, down and up | A0, W25 (down), A4 (up) | A1, D11 (down), H1, R3, W3 (up) | none | E5 | Q | ok |
| stock rails, butt plate, open and in | A0, E10 (open), A4, W25 (in) | A1 (open), H1, R3 (in) | A5 | E8 | E1, Q | ok |
| 15 and 25-round magazines | E10 | A1, E0 | MG | MG | MG | ok |
| underside | n/a | n/a | n/a | A8 | n/a | ok |

### Published sizes

- Wikipedia "FB PM-63": 583 mm stock open, 333 mm in; barrel 152 mm; 1.6 kg empty, 2.0 kg with a loaded 25;
  650 rounds a minute; magazines 15 and 25; in service 1965, made 1967-1977 (about 70,000-80,000).

## Gaps to search for, then ask the user about

1. **vz. 24 wooden stock from the right, the top or behind.** Every photo found shows its left side. Low risk (a flat
   slab with a sling slot), but it is a guess until a second angle turns up.
2. **APS: the bare stock slot in the back of the grip**, a straight top view of the slide's front half, and a large
   flat photo of the right side (the two found are 840 and 612 px wide). A second sweep (three Russian and
   English queries, 2026-12-07) found none of the three; the 3060 px side views it turned up are the Gletcher replica.
3. Sizes not published: the Sa receiver tube's diameter, the APS's width and height. Measured from the top / front
   photos against the known lengths.
4. Wikimedia Commons answered 429 during the sweep (1 file for the Sa guns, 10 for the PM-63): run
   `ref_hunt.py search` again another day.
