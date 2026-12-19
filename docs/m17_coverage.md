# SIG M17 and M18: reference coverage (2026-12-19; first-pass models built the same day, see the end)

Photos in `references/m17/` (`search/<query>/NN.*` with `index.txt`, `raw/c_*` from Commons' categories "M17 /
M18 Modular Handgun System", `SOURCES.tsv`). Not references: airsoft M17 / M18 (orange muzzles, "VFC", evike), the
P320-M17 / M17X / M18X commercial guns where they differ (black controls instead of the issue gun's, X-series
straight trigger and grip, optic-ready plates of another cut), and guns with a red dot fitted for the slide's top.

Both guns share one grip module ("carry size": the full-length grip) and all three magazines; the M18 has the
shorter slide, barrel and dust cover.

## Photos used

| id | file | what it is | used for |
|---|---|---|---|
| C1 | `raw/c_SIG_Sauer_P320_M17_vs_M18.jpg` | Commons, an M18 lying over an M17, left sides, tilted close-up (fetched at 3840 px of 8480) | **details only, not for measuring**: markings, serrations, slide stop, safety, takedown lever, trigger, rail slots, grip texture |
| A1 | `search/sig_sauer_m17_pistol_right_side/13.jpg` (1280 px), `23.jpg` (450), `search/sig_m17_p320_muzzle_straight_front_view/17.jpg` (1000) | M17 **left side**, level (the folder names are the search words, not the side shown; sides checked by eye 2026-12-19: ejection port = right) | **the M17's measuring photo is picked from A1 / A2 at pass 0** (scale from SIG's 203 mm, cross-checked on the magazine); left side: slide stop, safety, takedown lever, magazine catch, markings |
| A2 | `search/sig_sauer_m17_pistol_left_side_coyote/07.jpg` (1320 px), `04.jpg` (1000), `search/sig_sauer_m17_pistol_right_side/14.jpg` (600) | M17 **right side**, level | right side: ejection port, extractor, takedown pin's end, safety's right lever |
| B1 | left: `search/sig_sauer_m18_pistol_left_side/05.jpg`, `10.jpg` (1800 px), `13.jpg`, `.../m18_pistol_right_side/07.jpg` (= `05`), `09.jpg` (= `13`); right: `.../m18_pistol_right_side/12.jpg` (1320 px, the only one) | M18 level sides | the M18's measuring photo (183 mm); its slide and dust cover |
| P1 | `search/sig_m17_top_view_slide_optic_plate/17.jpg`, `search/sig_m17_rear_view_sights/13.jpg`, `search/sig_m17_pistol_straight_rear_view_slide_back_plate/10.jpg` | slide from straight above (1350 px), top with the plate off, in a hand | slide's top: plate, sights, port, serrations |
| P2 | `search/sig_m17_top_view_slide_optic_plate/03.jpg`, `07.jpg`, `21.jpg`; `.../straight_rear_view.../02.jpg`, `03.jpg`, `13.jpg`, `17.jpg` | bare slides, top / underside / side | slide alone, plate cut |
| V1 | `search/sig_sauer_m17_pistol_right_side/03.jpg` (= `.../muzzle_straight_front_view/18.jpg`), `raw/c_M17_Front.jpg` | gun seen from behind / below beside its side view (3840 px); Commons front 3/4 at 5255 px | grip's back strap and width, muzzle face |
| V2 | `search/sig_m17_rear_view_sights/03.jpg`, `02.jpg` | from behind over the sights | rear sight, slide's back plate |
| K1 | `search/sig_m17_field_strip_disassembled/18.jpg`, `19.jpg`, `10.jpg`, `11.jpg`, `06.jpg` | SIG's exploded drawing, the manual's parts picture, field strips | separate parts: slide, barrel, FCU, grip module, safety |
| L1 | `search/sig_m17_manual_safety_takedown_lever_close_up/20.jpg` (a gun from above the rear, 1200 px), `13.jpg`, `10.jpg`, `21.jpg` (safety and takedown levers as loose parts), `search/sig_sauer_m18_pistol_right_side/24.jpg`, `13.jpg` | controls close up | safety, slide stop, takedown lever shapes and how far they stand out |
| G17 | `search/sig_p320_m17_21_round_extended_magazine_coyote/09.jpg`, `19.jpg`, `24.jpg` | 17-round magazine, coyote base | 17 |
| G21 | `.../coyote/01.jpg`, `05.jpg`, `06.jpg`, `08.jpg`, `11.jpg`, `15.jpg`, `16.jpg` | 21-round magazine, coyote sleeve base, loose and from below | 21 |
| G23 | `search/sig_p211_p320_23_round_extended_magazine/01.jpg`, `02.jpg`, `03.jpg`, `04.jpg`, `09.jpg`, `16.jpg` | SIG's 23-round P211 / P320 magazine: black, stepped base | 23 (sold black only: stays black) |

## Part by angle

| part | side | second angle | gap |
|---|---|---|---|
| slide (M17, M18) | A1, A2, B1 (C1 for detail) | P1, P2, V1 | |
| optic plate, sights | A1, A2 | P1, V2 | |
| barrel, muzzle face | A1, B1 | V1 | no straight muzzle-on photo: bore and guide rod places from V1's 3/4 |
| grip module, dust cover rail | A1, A2 (C1 for detail) | V1, K1, L1 `20` | no straight underside view: rail slots from the sides and V1 |
| trigger, guard | A2, C1 at zoom | V1 | |
| safety, slide stop, takedown lever, magazine catch | A2, L1 | V1, P1 | |
| magazines 17 / 21 / 23 | G17, G21, G23 | G21 (below), G23 `16` | 17's base from below not found yet |

## Published sizes

M17: 203 mm long, 120 mm barrel, 834 g; M18: 183 mm, 98 mm barrel, 737 g (Wikipedia's table; SIG's AUSA
pamphlet agrees on the 4.7 in barrel). Width and height: not yet sourced.

## What the first pass used (2026-12-19)

The M17 was read on 5 mm grids over **A2 `search/sig_sauer_m17_pistol_left_side_coyote/07.jpg`** (right side, 1320
px) at 6.488 px a mm from SIG's 203 mm (X0 1318, Y0 1138, `--bore 0 --flip`); the gun in it is turned about 1.2
degrees (levelled in the profiles) and stands 147 mm high where SIG says 140 mm (open). The M18 was not measured: it
is the M17 with its front 20.3 mm shorter. Folder names are search words: most "right side" hits show the left side
(the table above was corrected by eye). Profiles and guesses: `scripts/post93/build_m17.py`.

## Pass 4 (2026-12-19)

Photo beside model, same angles: `docs/m17_photo_compare.jpg` (B1 `10.jpg` left, `.../m18_pistol_right_side/12.jpg`
right, A2 `07.jpg`, 3/4 `sig_m17_front_view_muzzle/18.jpg`, C1 for the controls, V1's rear view, P1 from above,
`.../left_side_coyote/02.jpg` with the 21, G23 `02.jpg`). The beavertail was re-read on a 15 px a mm crop of B1.

## Pass 3 (2026-12-19)

Re-read on **B1 `search/sig_sauer_m18_pistol_left_side/10.jpg`** (1800 px, level, muzzle left, 9.361 px a mm from
SIG's 183 mm; X0 43, Y0 1457): A2's M17 photo is turned about 1.2 degrees and put the slide 3.4 mm high. Both guns
share the frame and grip, so the M17 is drawn from the M18's numbers + 20.3 mm of slide (and the nose under it,
the one part still read on A2). Overlays of both on their photos: `docs/m17_pass2.jpg`.
