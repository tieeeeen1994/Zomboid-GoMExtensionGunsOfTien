# M7 and M8: reference coverage (2026-12-14)

Photos in `references/m7/` and `references/m8/` (`search/<query>/NN.*` with `index.txt` of sources). Most hits are
real photos; not references: the Spear LT (5.56 / 7.62x39), airsoft, and CGI (cgtrader / game models, e.g. the top
view strip in `sig_mcx_spear_top_view/29`).

## Photos used

| id | file | what it is | used for |
|---|---|---|---|
| M1 | `references/m7/m1_army_left.png` (`search/m7_rifle_sig_mcx_spear_left_side/23`) | the Army's XM5 / M7 photo (PEO Soldier, 2022), left side, level, 1867 px, SLX suppressor fitted | the M7's measuring photo: 2.0126 px a mm from the top rail's pitch (FFT over 50 teeth); 918 mm long against the published 36 in with suppressor |
| S1 | `references/m7/s1_left_4px.png` (`search/sig_mcx_spear_13_inch.../05`, 7702 px) | SIG's 16 in MCX-SPEAR, left side, 8.18 px a mm, levelled, scaled to 4.0 | fine detail of the shared receiver, trigger group, stock (L + 47.7: its handguard is 47.7 mm longer); the flash hider |
| R1 | `references/m7/r1_sig13_right.jpg` (sigsauer.com) | SIG's 13 in MCX-SPEAR, right side, 1.187 px a mm | the right side: port, dust cover, deflector, forward assist, controls |
| X1 | `references/m8/x1_xm8_right.png` (`raw/x1_xm8_right_2048.png`, Task & Purpose / SIG, 2026) | the XM8 carbine, right side, short suppressor fitted | the M8's measuring photo: handguard, gas block, muzzle, short can, the rear without a hinge. 2.27 px a mm (see below) |
| C1 | `references/m8/search/sig_m7_pie_carbine_ausa_2025/05` and `18` (armourersbench.com, DSEI 2025) | the lighter M7 and the carbine side by side on a carpet, both sides, 3106 / 2803 px | the carbine's left side, both guns' rear without the hinge, markings |
| C2 | `.../09`, `.../23` | close-ups of the carbine's stock joint | the black block and the stock's tube |

## Scale checks

- M1: rail pitch 10.0076 mm -> 2.0126 px a mm; the gun 918 mm (published: 36 in = 914 with suppressor); the can 175 x
  43 mm (SLX: 7 in).
- X1: the rail's pitch gives 2.2434, but the magazine-to-grip span then reads 1.6 % long and the handguard 69.5 mm tall
  against M1's 68.5: the rail is nearer the camera. 2.27 fits both. Everything under the bore reads 5 % short on X1
  (taken from above): only the front end and the rear near the bore's height are X1's, the rest is M1's.
- 13 in barrel: breech at the magazine's front (L 303), so the muzzle at about L -27, under the can's collar (L -22).

## Part by angle

| part | side | second angle | gap |
|---|---|---|---|
| handguard outline, slots | M1 (by column and row; slots as a mask off the photo) | R1, C1 | **width** (42 mm) a guess: no straight top or front view |
| top rail | M1 (teeth placed by column) | R1 | |
| upper receiver, riser | M1 | R1, C1 | width 39 a guess; left side relief painted |
| left charging handle, bolt catch, mag lever, safety | M1 at 4.4x | C1 | depths across the gun guessed |
| port, dust cover, deflector, forward assist | R1 at 7x | C1 (cover open and shut) | |
| lower, magazine well | M1 | R1 | width 35 a guess |
| trigger, guard | S1 at 24 px a mm | M1 | |
| grip | M1 (by row and column) | R1 | section a guess |
| hinge, bracket | M1 | R1 | the hinge's depth across the gun a guess |
| stock, lever, pad | M1 at 13 px a mm | R1, X1 | width 38 a guess |
| magazines | M1 (polymer 20) | X1 (steel 20) | the 25's extra length (26 mm) an estimate |
| flash hider | S1 | R1 | hidden under the can on M1 |
| SLX suppressor | M1 | - | |
| M8 handguard, nose, gas block, folded sight | X1 | C1 | |
| M8 rear block, tube | X1 | C2 | |
| short suppressor | X1 | - | its 53 mm width read on X1 alone |

## Published sizes

- M7: 13 in barrel, 8.36-8.38 lb, 36-37 in with suppressor (Wikipedia "M7 rifle"; twz.com 2025-10-13). The Army's fact
  sheet's 15.3 in is not what the photos show (13 in fits the breech and the can).
- M8 (XM8): 11 in barrel (10 in on the 2025 prototype), 7.33 lb, "just over 32 inches", the suppressor 6 in and 1.31 lb
  against 7 in and 1.46, the stock no longer folds (twz.com 2026-03, citing Task & Purpose and SIG's Joshua Shoemaker).
- 2,850 ft/s from the carbine against about 3,000 from the M7 (the same article).

## Asked for (would replace a guess)

A straight top view and a front view of the real rifle (every width), the bare muzzle of an Army M7 (the hider under
the can), a level left-side photo of the XM8.
