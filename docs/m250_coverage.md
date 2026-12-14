# M250 and M250A1: reference coverage (2026-12-14)

Photos in `references/m250/` (`search/<query>/NN.*` with `index.txt` of sources, `raw/a1_*` from the two news
articles, `SOURCES.tsv`). Most search hits are CGI (TurboSquid, Sketchfab, a Call of Duty mod, a Delta Force wiki
render) or an airsoft build: not references. No real top or front view was found, and no left side of the fielded
gun that is level.

## Photos used

| id | file | what it is | used for |
|---|---|---|---|
| A1 | `a1_level.png` (= `c_m250_automatic_rifle_jpg.jpg`, Commons "File:M250 Automatic Rifle.jpg", Todd Mozes, PD, turned 5.8 degrees) | the fielded M250, RIGHT side, suppressor, XM157 on a riser, 100-round pouch, bipod down, sling; 3780 px | the measuring photo: 3.42 px a mm from 8 top-rail pitches; photo_edges key `m250` |
| B1 | `b1_xm250_right.jpg` (ecured.cu's 1400 px copy of the Army's 2022 photo) | the 2022 XM250, RIGHT side, level and orthographic; an earlier stock, bipod folded | the rivets' spacing (40.0 / 30.2 mm at 1.202 px a mm from its rail), the folded bipod, the cover without the riser; key `xm250` |
| A2 | `a2_xm250_left.png` (Commons "File:SIG Sauer XM250.png", DoD, PD, 3840 px) = `c_xm250_automatic_rifle.jpg` | the 2022 gun from the front left, 3/4, belt in | the LEFT side: belt from the pouch up the side into the feed mouth, links, rivet rows, the forearm's QD socket, bipod legs' splay, the charging handle's place |
| L1 | `raw/a1_001.jpg` (TWZ "m250-top-look", US Army) | a fielded M250 from the left with the feed cover OPEN and the forearm's top cover lifted off | **the cover is hinged along the RIGHT side** and stands up over it; the cover's underside; the rail on the cover without a riser; the receiver's chamfered top; widths by eye |
| T1 | `raw/a1_000.jpg` (TWZ, Howard Altman, AUSA 2026) -> `t1_rectified.png` | the **M250A1**, right side from above, no can, no pouch | the M250A1: rectified into A1's frame by a homography through 14 receiver rivets (0.3-1.4 px left over); key `m250a1` |
| R1 | `raw/a1_002.jpg` (Army Recognition, AUSA 2026) | the M250A1 from the right front, can fitted | second angle for the barrel handle (it lies on the cover's right shoulder), the side rail, the lug block, the stock |
| P1 | `search/xm250_100_round_pouch_belt_6_8/01.jpg`, `04.jpg`, `08.jpg` | a pouch from above (black rigid lid, the chute), a belt of ten linked rounds | the pouch's lid and chute, the black links over the cases' middle |

## Part by angle

| part | side | second angle | gap |
|---|---|---|---|
| receiver, lower handguard | A1 (columns and rows) | A2, L1 (3/4) | **width**: no top view; 56 mm by eye off L1 against its 21.2 mm rail |
| rails (rear, cover, forearm) | A1, B1 | L1 | the riser under A1's XM157 is left off (an optic's spacer: B1 and L1 have none) |
| feed cover | A1 (its right flank and window) | L1 (open, underside) | its left side closed: nothing level |
| forearm top cover, nose | A1 | A2 (left), L1 | the slots are painted, not cut |
| barrel, gas block, gas tube, regulator | A1 | A2 | |
| flash hider | T1 (the M250A1's, bare) | R1 (under the can) | the M250's is under its can on every photo: taken as the same part |
| trigger, guard, selector, grip | A1 at 8 px a mm (`passes/p1_guard.jpg`) | A2 (small) | widths across the gun |
| stock (M250) | A1 | A2 shows the 2022 stock only | its travel (60 mm) and its tube are guesses |
| stock (M250A1) | T1 rectified | R1 | a Magpul carbine stock by its shape; model not named by any source |
| bipod | A1 (down), B1 (folded) | A2 (splay) | the splay angle (19 degrees) by eye |
| pouch, 100 rounds | A1 (its belt end) | s10, A2, exh04 / exh07, P1 (rebuilt 2026-12-14, below) | its length across the gun (172 mm) |
| pouch, 50 rounds | the training photo's smaller pouch (80 along, 80 tall) | | which capacity it is; its length across (158) |
| belt and links | A2, P1 | | round sizes are the .277 Fury's published ones |
| charging handle (left) | none level | A2, L1 (3/4, by eye) | its place and travel are guesses |
| M250A1: barrel handle, side rail, lug blocks, guard | T1 | R1 | its LEFT side is mirrored |

## Published sizes (and what the photos give)

- M250: 5.9 kg, 933 mm, 1,064 mm with the suppressor, 406 mm barrel in service, 445 mm expected under NGSW (Army
  Recognition, AUSA 2026 piece; the Army's fact sheet through TWZ). A1 reads 935 mm butt to hider tip (stock in) and
  1068 with the can.
- M250A1: 330 mm tapered barrel, the Army buys both lengths; weight not published (TWZ and Army Recognition, October
  2026). T1 puts its flash hider 59-64 mm further back than the M250's, not the published 76: a rectified show photo,
  good to about 8 mm at the muzzle. Built as the photo reads.
- SLX suppressor on A1: 183 mm long (L -168 to -351), 43.6 mm across, a black collar of 50 mm at its rear; its rear
  face sits 3 mm behind the hider's shoulder (`canon`).
- 6.8x51mm: case 51.2 mm, round 71.8 mm, the .308's head (Wikipedia ".277 Fury").

## Asked for (would replace a guess)

A straight top view (widths), a level left side of the fielded gun (charging handle, feed mouth), a photo of the
50-round pouch, the M250A1's left side, a level M250A1 side photo with its length.

## The pouch (rebuilt 2026-12-14; user: "i don't agree with the models of the M250 mags. You'll need to get several angles of it")

Sweep: `references/m250pouch/search/` (eight queries); crops and the A1 grid in `references/m250pouch/grids/`; sheet
`docs/post93_m250_pouch.png` (photo beside model, six angles).

| id | file | what it shows |
|---|---|---|
| A1 | `a1_level.png` (grid `grids/g_a1.png`, 9 px a mm) | one END, 96 mm along the gun: fabric H -20 to -125, folded bottom, a black stiff plate rising to the hanger (L 248-328, round top corners), a webbing sleeve (L 257-294, H -43 to -96) with a black spring tongue (window at its foot); a gusset at the rear |
| s10 | `search/m250_automatic_rifle_us_army_photo/10.jpg` | the 2022 gun, front right: the long FRONT face with a strap and snap, the same end as A1 |
| A2 | `grids/a2_pouch.jpg` | front left, belt in: the strap's sewn loop, the snap, the X-stitched velcro flap over the corner, and the belt leaving at the gun's LEFT end with the tongue and black plate there |
| exh04 / exh07 | `search/xm250_ammunition_pouch/04.jpg`, `search/xm250_ammo_bag_attached/07.jpg` (defensa.com) | SIG's display: the black top plate screwed round its edge (12), a T block in its middle, the taped rim, a webbing handle down the other end; plan about 1.8 : 1 |
| T7 | `search/xm250_ammunition_pouch/07.jpg` (`grids/soldier07.jpg`) | the Army in training, the gun's left: a smaller pouch, its handle end 80 mm along the gun and 80 tall on the 40 mm rivet pitch |

Read as: a box hung ACROSS the gun (short along it, long across), belt leaving at the left end through two black
plates, the sleeve and tongue on that end, the X flap over its front corner, the strap and snap on the front face, a
handle down the right end. A1 and s10 carry no belt and show the belt end on the right: taken as the pouch hung the
other way round. Guesses: the length across (1.8 x along, SIG's display pouch: the front face is never square on),
which capacity the smaller pouch is (built as the 50), the T block's size (exh07 by eye).

### Shut, plumb, forward (2026-12-14, later; user: "the bullets don't even go in the pouch", "I don't like the M250 alignment with its mag and belt feed")

A1's pouch is empty and open (fabric folded down to H -20 round a black stiffener standing to H +18): not how it
hangs loaded. A2 and SIG's sheet of the three guns show it shut, its top at the hanger, seven rounds a link apart
plumb down the left wall into its top, a black guide plate outboard of them. Built so: top at H +18, the 100-round
96 x 143 x 172, the 50-round 90 x 72 x 172 (across still not measured), the belt one round on the tray and eight
down the wall. The tray's rounds lie at L 260-332 (A1's link window, L 285-335), not 285-357.

## Iron sights (2026-12-14; user: "M250 should have an iron sight too. where is it?")

Only B1 has them, both folded (grid `tmp/pouch/g_b1_sights.png` in the session; A1 and T1 show bare rails). Placed
from the rail ends (the rear 30-57 mm ahead of the rear rail's end, the front 15-42 behind the forearm rail's
front), built up; their standing shapes are guesses after SIG's flip-ups. States `_RD` / `_FD` fold them.
