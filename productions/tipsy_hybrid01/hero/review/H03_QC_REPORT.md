# H03 QC report: H02 (original) vs H03 v3 (revised)

Every value below is MEASURED by a script (named per section) on the delivered 1280x720 PNGs or on their ID passes. Nothing here is an approval. Masks: the ID pass splits each frame into letter fronts, gold bevels and sidewalls (threshold 30 on the ID codes); the environment is everything not within the dilated letters.

Revised frames: `renders/H03_A_v3/A_0001.png`, `renders/H03_B_v3/B_0001.png`, `renders/H03_C_v3/C_0001.png`. Originals: `renders/A_v2/A_0001.png`, `renders/B_v1/B_0001.png`, `renders/C_v3/C_0001.png`.

## 1. Gold bevels (light_qc on the bevel mask: `qc/light_qc_*_bevel_gold.json`)

| Frame | Version | LIGHT-CLIP | GOLD-HUE | GOLD-SAT | LIGHT-HIGHLIGHTS | bevel median luma |
|---|---|---|---|---|---|---|
| A | H02 | 0.0714 (**FAIL**, <= 0.02) | 39.4 (pass, 25-60) | 0.671 (pass, >= 0.3) | 0.1944 (pass, 0.03-0.4) | 0.240 |
| A | H03 v3 | 0 (pass, <= 0.02) | 42.9 (pass, 25-60) | 0.587 (pass, >= 0.3) | 0.3047 (pass, 0.03-0.4) | 0.339 |
| B | H02 | 0.02 (pass, <= 0.02) | 29.6 (pass, 25-60) | 0.653 (pass, >= 0.3) | 0.1437 (pass, 0.03-0.4) | 0.289 |
| B | H03 v3 | 0 (pass, <= 0.02) | 39.7 (pass, 25-60) | 0.355 (pass, >= 0.3) | 0.1064 (pass, 0.03-0.4) | 0.113 |
| C | H02 | 0.0695 (**FAIL**, <= 0.02) | 37.8 (pass, 25-60) | 0.428 (pass, >= 0.3) | 0.279 (pass, 0.03-0.4) | 0.297 |
| C | H03 v3 | 0 (pass, <= 0.02) | 40 (pass, 25-60) | 0.406 (pass, >= 0.3) | 0.2041 (pass, 0.03-0.4) | 0.238 |

LIGHT-SEPARATION on the thin bevel mask fails in every version (H02 too): a 4-10 px bevel band against its own surroundings is not what that check measures; the letter-level separation is in section 3.

## 2. White fronts (front mask)

| Frame | Version | median luma | p5-p95 | clipped share | median RGB |
|---|---|---|---|---|---|
| A | H02 | 0.934 | 0.906-0.957 | 0.16 % | (0.937, 0.933, 0.925) |
| A | H03 v3 | 0.786 | 0.716-0.797 | 0.00 % | (0.800, 0.784, 0.757) |
| B | H02 | 0.735 | 0.708-0.908 | 0.04 % | (0.788, 0.729, 0.627) |
| B | H03 v3 | 0.729 | 0.590-0.820 | 0.00 % | (0.737, 0.729, 0.714) |
| C | H02 | 0.880 | 0.817-0.923 | 0.00 % | (0.886, 0.878, 0.871) |
| C | H03 v3 | 0.800 | 0.715-0.856 | 0.00 % | (0.812, 0.800, 0.769) |

C front falloff, top 15 % / bottom 15 % of each glyph's front (luma): T 0.85/0.79 -> 0.85/0.72; I 0.87/0.83 -> 0.86/0.74; P 0.89/0.84 -> 0.85/0.74; S 0.92/0.88 -> 0.84/0.72; Y 0.93/0.88 -> 0.83/0.68 (H02 -> H03).

## 3. Sidewalls, environment and separation

| Frame | Version | sidewall median | environment mean RGB | env median luma | blue minus red | front / side | front / env |
|---|---|---|---|---|---|---|---|
| A | H02 | 0.008 | (0.003, 0.004, 0.009) | 0.004 | +0.006 | 111.2 | 222.0 |
| A | H03 v3 | 0.029 | (0.184, 0.188, 0.219) | 0.173 | +0.036 | 27.5 | 4.5 |
| B | H02 | 0.083 | (0.548, 0.454, 0.366) | 0.472 | -0.182 | 8.9 | 1.6 |
| B | H03 v3 | 0.012 | (0.125, 0.145, 0.211) | 0.131 | +0.087 | 60.5 | 5.6 |
| C | H02 | 0.022 | (0.102, 0.094, 0.122) | 0.034 | +0.020 | 39.7 | 25.7 |
| C | H03 v3 | 0.091 | (0.117, 0.139, 0.209) | 0.127 | +0.092 | 8.8 | 6.3 |

Letter-level light_qc (`qc/light_qc_H0x_X.json`, letters mask):

| Frame | Version | LIGHT-CLIP | LIGHT-HIGHLIGHTS | LIGHT-FORM-RANGE | LIGHT-SEPARATION |
|---|---|---|---|---|---|
| A | H02 | 0.0281 (**FAIL**, <= 0.02) | 0.3537 (pass, 0.03-0.4) | 0.9515 (pass, >= 0.35) | 0.3899 (pass, >= 0.12) |
| A | H03 v3 | 0 (pass, <= 0.02) | 0.2864 (pass, 0.03-0.4) | 0.7804 (pass, >= 0.35) | 0.1717 (pass, >= 0.12) |
| B | H02 | 0.0034 (pass, <= 0.02) | 0.2641 (pass, 0.03-0.4) | 0.7719 (pass, >= 0.35) | 0.0406 (**FAIL**, >= 0.12) |
| B | H03 v3 | 0 (pass, <= 0.02) | 0.0748 (pass, 0.03-0.4) | 0.754 (pass, >= 0.35) | 0.0239 (**FAIL**, >= 0.12) |
| C | H02 | 0.0182 (pass, <= 0.02) | 0.5723 (**FAIL**, 0.03-0.4) | 0.9081 (pass, >= 0.35) | 0.4836 (pass, >= 0.12) |
| C | H03 v3 | 0 (pass, <= 0.02) | 0.4858 (**FAIL**, 0.03-0.4) | 0.7803 (pass, >= 0.35) | 0.3318 (pass, >= 0.12) |

## 4. Frame C: reflections, the red streak, the base seam (`qc_h03.py` floor)

| Measure | H02 | H03 v3 |
|---|---|---|
| floor reflection band mean luma / front median | 0.212 | 0.198 |
| floor reflection band p99 luma | 0.424 | 0.245 |
| red excess (R - max(G,B)) under the T, p99.9 | +0.709 | +0.000 |
| base seam: largest row-to-row luma step within +-12 rows of the base (letter-free columns) | 0.0429 (row 435) | 0.0081 (row 436) |
| luma 10 rows above / below the base | 0.012 / 0.089 | 0.103 / 0.175 |

## 5. Identity silhouette and geometry

Frame C identity (fronts + bevels from the ID pass) against the approved C2 outlines projected through the same camera at bevel depth 0.6 m (`silhouette_compare.py`; H02 vs `qc/target_C_d0.6.png`, H03 vs `qc/target_H03_C_v3_d0.6.png`, re-projected because C's camera rose from 1.5 m to 5 m):

| Check | H02 | H03 v3 | threshold |
|---|---|---|---|
| SIL-IOU | 0.99243 | 0.98917 | >= 0.98 |
| SIL-BOUNDARY-P95 | 0.405 | 0.407 | <= 0.5 px |
| SIL-PRECISION | 0.99836 | 0.99837 | >= 0.98 |
| SIL-RECALL | 0.99405 | 0.99077 | >= 0.98 |

The pixels H03 misses lie in 1-px lines along the letters' bottom edges and the T's crossbar underside, where the 5 m camera sees the 0.6 m quarter-round bevel at a different angle (INFERRED from the miss map; boundary p95 unchanged at about 0.4 px).

- Master geometry: `productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json` read in place, sha256 `aae8658bd320bd43...`; every H03 master frame is built from it unchanged (no geometry change in A, B or C).
- A3 proposal C2_smooth_v2, P outline 0: max shift 18.9 mm, p95 9.6 mm on 20 m letters; curvature noise rms 2.37 -> 1.57 deg; bevel inset crossings 0 -> 0
- A3 proposal C2_smooth_v2, P outline 1: max shift 14.0 mm, p95 8.3 mm on 20 m letters; curvature noise rms 2.98 -> 2.15 deg; bevel inset crossings 0 -> 0
- P filled-area IoU vs master 0.99855, area +0.005 %
- A3 proposal C2_smooth_v2, S outline 0: max shift 14.6 mm, p95 9.8 mm on 20 m letters; curvature noise rms 2.69 -> 0.94 deg; bevel inset crossings 0 -> 0
- S filled-area IoU vs master 0.99770, area +0.003 %
- Rendered identity, frame C, master vs proposal: IoU 0.99911, 98 px differ
- Rendered identity, frame A, master vs proposal: IoU 0.99822, 489 px differ
- Proposal in frame C vs the approved C2 target: IoU 0.98915, boundary p95 0.407 px
- The first proposal (C2_smooth_v1) was INVALID: it tightened two S corners below the bevel inset and the S's bays filled (identity IoU 0.889 in C). Its renders are marked `INVALID_README.txt`; lesson recorded.

## 6. Frame B readability (visible front pixels per glyph, ID pass)

| Glyph | T | I | P | S | Y |
|---|---|---|---|---|---|
| H02 B | 1084 | 1099 | 4509 | 16482 | 55144 |
| H03 B v3 | 753 | 781 | 3799 | 15269 | 40282 |

Horizon (largest row step in the background): H02 row 506 step 0.023; H03 row 505 step 0.054.

## 7. Cameras and lights (from each frame's plan.json)

| Frame | H02 camera | H02 lens | H03 camera | H03 lens | H03 exposure |
|---|---|---|---|---|---|
| A | [8.5, -2.5, 5.0] | 50.0 mm | [18.0, -2.0, 23.0] | 28 mm | -1.3 EV |
| B | [48.0, -14.0, 1.2] | 20.0 mm | [44.0, -4.5, 0.5] | 28 mm | -1.3 EV |
| C | [-0.1, -82.2, 1.5] | 28.0 mm | [-0.1, -82.2, 5.0] | 28 mm | -0.6 EV |

Lights: 8 in the scene; positions and powers identical in A, B and C: **True**. World options identical apart from camera, focus and exposure: **True**. Diagrams: `review/H03_lighting.png`, `review/H03_scene_topdown.png`; route: `review/H03_CONTINUITY_REPORT.md`.

## 8. Render cost (render_log.json)

| Frame | H03 seconds | samples |
|---|---|---|
| A | 933 | 128 |
| B | 1095 | 128 |
| C | 1218 | 128 |
