# MICAF blocking: plan metrics

Subject: `stages/blocking/v05`  
Created: 2026-12-01T21:11:25  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.032 | <= 0.6 | PASS | worst frame f142 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 0.13 | <= 15 | PASS | mean luma f198 4.8 -> f199 4.9 |
| PLAN-READABLE | 56 | >= 31 | PASS | longest run f73-f128 (2.33 s) |
| PLAN-NEARCLIP | 0.0977 | > 0.005 | PASS | closest at f147 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 0 | <= 2 | PASS | flat colour-card frames []; near-black flat frames (one bar or black, not counted) [195, 196] |
| PLAN-TEAR-MAXSTEP | 0.41 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-31 [181, 181, 488, 712, 831, 844, 886, 929] |
| PLAN-ENTRY-STEP | 16.63 | <= 8 | FAIL | largest step f145->f146: 56.0 -> 39.4 (PROPOSAL limit) |
| PLAN-SPECTRUM-COVER | 0.422 | >= 0.5 | FAIL | lit share (luma > 40) f148-158: min 0.38, max 0.45 (PROPOSAL limit) |
| PLAN-JOIN-BAR | 0.023 | <= 0.35 | PASS | lit share at f198 (must also be > 0: yes) (PROPOSAL limit) |
| PLAN-JOIN-MATCH | 0.971 | >= 0.6 | PASS | IoU of the lit masks f198/f199 (PROPOSAL limit) |
| PLAN-NOTCH-CENTROID | 0.00018 | <= 0.002 | PASS | screen drift of the notch centroid f1-146, frame widths (centroid x -0.0149, z 1.3452 m) |
| PLAN-FILL-GAP | 12 | >= 8 | PASS | 95 % filled: {'RedPillar': 233, 'OrangePillar': 235, 'Bridge': 247} (keystone last) |
| PLAN-KEY-CAM | 0.955 | >= 0.97 | FAIL | camera B progress at f240, when the keystone's sweep starts |
| PLAN-SEAL | 0 | <= 0.5 | PASS | keystone light f244 1.30 -> seat f247 0.00 |
| PLAN-SAFE-B | 0 | == 0 | PASS | frames f226-f250 with part of the mark outside the 2.39:1 picture: [] |
| PLAN-STRIKE-GAP | 7 | <= 8 | PASS | HIT 1 f25, HIT 2 f32 (rule 6..8 f) |
| PLAN-SHRED-INSIDE | 1 | >= 0.99 | PASS | 340 strands; corners inside the mark's outline |
| PLAN-CUT-LEAD | 0 | == 0 | PASS | frames f100-146 (of 46 with the cut's edge in frame) whose edge band median luma < the 95th percentile outside the cut: [] |
| PLAN-BAR-GREY | 0.003 | <= 0.05 | PASS | largest dim-grey share of lit px f148-197 (sat < 0.25, luma 40-170) at f153 |
| PLAN-BAR-ONEBYONE | 119 | <= 1 | FAIL | largest one-frame drop of lit components f189-198 at f192->f193; counts [66, 117, 138, 100, 132, 13, 68, 1, 1, 1, 1] |
| PLAN-CUT-ORDER | 2 | >= 0 | PASS | shot B's cut first lit f249; keystone seated (95 %) f247 |
| PLAN-CUT-GREY-B | 0 | <= 2 | PASS | frames f236-256 where the cut reads as a grey plane: [] |
| PLAN-EXIT-ONE | 2 | <= 1 | FAIL | lit components (luma > 60) f343-360: [(343, 1), (344, 2), (345, 1), (346, 1), (347, 1), (348, 1), (349, 1), (350, 1), (351, 1), (352, 1)] |
| PLAN-EXIT-T1 | 0.6 | <= 3.0 | PASS | last lit frame f352: lit centroid (141.3, 87.8) px vs T1 (141.8, 88.1) |
| PLAN-EXIT-BLACK | 8 | >= 8 | PASS | black frames (max code <= 2) at the end: f353-f360 |
| PLAN-CAMB-START | 0.178 | >= 0.1 | PASS | camera B progress at f211 (12 f after the cut) |
| PLAN-FACE-SAT | 3 | == 0 | FAIL | frames f44-80 / f330-343 whose block pixels (value >= 40) have median saturation < 0.6: [(44, 0.35), (45, 0.42), (46, 0.59)] |
| PLAN-GLINT-SEEN | 25 | >= 12 | PASS | frames f283-318 with >= 60 px changed by > 20 levels vs f279: [286, 287, 288, 289, 290, 291]... |
| PLAN-WINDOW-TEXTURE | 1.75 | >= 2.0 | FAIL | smallest ratio (luma spread inside the cut / on the faces) f128-144 at f141; [(128, 2.3), (129, 2.01), (130, 2.06), (131, 2.12), (132, 2.1), (133, 2.17), (134, 1.99), (135, 2.05), (136, 2.06), (137, 1.95), (138, 1.83), (139, 1.78), (140, 1.84), (141, 1.75), (142, 1.88), (143, 1.9), (144, 2.28)] |
| PLAN-CUT-GREY-A | 9 | <= 1 | FAIL | frames f98-112 whose cut interior has >= 100 neutral px (sat < 0.25) at median luma 40-200: [(104, 64, 396), (105, 63, 395), (106, 67, 395), (107, 68, 405), (108, 69, 423), (109, 69, 423), (110, 68, 415), (111, 68, 425), (112, 65, 382)] |
| PLAN-EXIT-EVENTS | 4 | >= 4 | PASS | shortest exit event: hairline back; all (frames): {'Bridge wipe': 5, 'pillar wipe': 7, 'type out': 10, 'lower cut out': 5, 'upper cut closes': 5, 'hairline back': 4, 'last spark': 4} |
| PLAN-EXIT-SPARK | 0 | >= 2 | FAIL | frames from f350 (hairline gone) with the last spark >= 6 px at luma >= 200: [] |
| PLAN-LONE-BAR | 4 | >= 4 | PASS | frames f188-198 with exactly one bar (components after a 1 px dilation): [195, 196, 197, 198] |
| PLAN-GLINT-SPILL | 406 | <= 30 | FAIL | largest count of px changed by > 20 outside the block's box, f283-318, at f290; frames over 30: [(286, 83), (287, 188), (288, 261), (289, 341), (290, 406), (291, 396), (292, 289), (293, 202)] |
| PLAN-BAR-RED-SAT | 0.824 | >= 0.8 | PASS | median saturation of red-hued lit px (hue < 20 deg), f180-189: [(180, 0.824), (181, 0.827), (182, 0.827), (183, 0.831), (184, 0.835), (185, 0.839), (186, 0.83), (187, 0.836), (188, 0.843), (189, 0.85)] |
| PLAN-STRAND-VP | 15 | >= 10 | PASS | frames f146-172 with the measured VP inside the picture: f149-163 (0.62 s; plan 14 f f149-162; NF_01 1.12 s). Measured minus planned VP: median 3.6 px, max 14.5 px |
| PLAN-STRAND-TURN | 0.63 | <= 3.0 | PASS | rms of measured minus planned strand angle f173-189 (deg, measured/plan): f173 8.9/9.6, f177 24.7/25.6, f181 37.2/37.8, f185 46.2/46.2, f189 51.9/51.4 |
| PLAN-STRAND-ORDER | 0.894 | >= 0.6 | PASS | |Spearman| of hue against the across position, lit saturated px, f180-188: min 0.89, median 0.90 (NF_01 0.67-0.84) |
| PLAN-STRAND-CONT | 1 | >= 0.85 | PASS | share of lit px (luma > 40) in shapes running border to border, median over f180-188: range 1.000-1.000 (same metric on NF_01's wall: 0.93-0.998, median 0.985) |
| PLAN-STRAND-WHITE | 0.0091 | <= 0.03 | PASS | largest near-white share of lit px (saturation < 0.25 and max channel > 200; NF_01's definition, NF_01 wall <= 0.008), f146-198, at f185 |
| PLAN-WINDOW-DARK | 0 | >= 0.4 | FAIL | median share of px with luma < 20 inside the upper cut (eroded 2 px), f108-136: [(108, 0.0), (111, 0.0), (114, 0.0), (117, 0.0), (120, 0.0), (123, 0.0), (126, 0.0), (129, 0.0), (132, 0.01), (135, 0.05)] (v05 report: 0.00 on every frame f104-144) |
| PLAN-EMANATE-OUT | 0.0003 | >= 0.005 | FAIL | median share of the frame lit (luma > 40, sat > 0.3) OUTSIDE the M's silhouette (outline + cut, dilated 2 px), f122-136: [(122, 0.0), (125, 0.0003), (128, 0.0002), (131, 0.0005), (134, 0.0005)] (PROPOSAL limit) |
| PLAN-EMANATE-ROOT | 1 | >= 0.9 | PASS | smallest share of that outside light in shapes that touch the M (8-connected, luma > 40), frames with >= 30 outside px: [(130, 1.0)] |
| PLAN-EMANATE-HUE | 0.6 | <= -5.0 | FAIL | median hue (deg, red 0, orange ~25) of the outside light left of the vanishing point minus right of it: [(133, 0.6)] (negative = redder on the left, like the faces) |
| PLAN-LAST-THIN | 2.54 | <= 1.5 | FAIL | widest median width of the last strand f195-198 [(195, 7.75), (196, 8.0), (197, 8.25), (198, 7.75)] px over the wall's median 3.25 px (f180-188, 1803 runs; perpendicular profiles, luma > 40) |
| PLAN-LAST-EDGE | 1 | >= 2 | FAIL | picture borders touched by the largest lit shape, f195-198: [(195, 1), (196, 1), (197, 1), (198, 1)] |
| PLAN-GOLD-SAT | 0.488 | >= 0.6 | FAIL | median saturation of gold-hued lit px (hue 30-55 deg), f150-158 (frame, sat, px): [(150, 0.487, 7962), (152, 0.476, 9808), (154, 0.488, 10688), (156, 0.493, 10587), (158, 0.5, 9118)] (PROPOSAL limit) |
| PLAN-HOLD | 2.2 | >= 2.2 | PASS | complete lock-up f277.2 -> exit f330 |

## Notes

- PLAN-BARS-BEHIND not run: v05 (V13) builds no bars. The strands are 300 m long and pass through the mark's depth; a depth clip in their shader hides every strand nearer than the mark's back face until the camera crosses it.
- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
