# MICAF blocking: plan metrics

Subject: `stages/blocking/v09`  
Created: 2026-12-02T21:32:10  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.04 | <= 0.6 | PASS | worst frame f204 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 2.5 | <= 15 | PASS | mean luma f198 2.4 -> f199 4.9 |
| PLAN-READABLE | 56 | >= 31 | PASS | longest run f73-f128 (2.33 s) |
| PLAN-NEARCLIP | 0.0977 | > 0.005 | PASS | closest at f147 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 0 | <= 2 | PASS | flat colour-card frames []; near-black flat frames (one bar or black, not counted) [194, 195, 196] |
| PLAN-TEAR-MAXSTEP | 0.41 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-31 [181, 181, 488, 712, 831, 844, 886, 929] |
| PLAN-ENTRY-STEP | 6.3 | <= 8 | PASS | largest step f153->f154: 68.5 -> 62.2 (PROPOSAL limit) |
| PLAN-SPECTRUM-COVER | 0.59 | >= 0.5 | PASS | lit share (luma > 40) f148-158: min 0.47, max 0.68 (PROPOSAL limit) |
| PLAN-JOIN-BAR | 0.013 | <= 0.35 | PASS | lit share at f198 (must also be > 0: yes) (PROPOSAL limit) |
| PLAN-JOIN-MATCH | 0.792 | >= 0.6 | PASS | IoU of the lit masks f198/f199 (PROPOSAL limit) |
| PLAN-NOTCH-CENTROID | 0.00018 | <= 0.002 | PASS | screen drift of the notch centroid f1-146, frame widths (centroid x -0.0149, z 1.3452 m) |
| PLAN-FILL-GAP | 12 | >= 8 | PASS | 95 % filled: {'RedPillar': 233, 'OrangePillar': 235, 'Bridge': 247} (keystone last) |
| PLAN-KEY-CAM | 0.98 | >= 0.97 | PASS | camera B progress at f240, when the keystone's sweep starts |
| PLAN-SEAL | 0 | <= 0.5 | PASS | keystone light f244 1.30 -> seat f247 0.00 |
| PLAN-SAFE-B | 0 | == 0 | PASS | frames f226-f247 with part of the mark outside the 2.39:1 picture: [] |
| PLAN-STRIKE-GAP | 7 | <= 8 | PASS | HIT 1 f25, HIT 2 f32 (rule 6..8 f) |
| PLAN-SHRED-INSIDE | 1 | >= 0.99 | PASS | 340 strands; corners inside the mark's outline |
| PLAN-CUT-LEAD | 8 | == 0 | FAIL | frames f100-146 (of 46 with the cut's edge in frame) whose edge band median luma < the 95th percentile outside the cut: [(138, 147, 159), (139, 131, 169), (140, 119, 178), (141, 108, 186), (142, 102, 195), (143, 104, 204), (144, 104, 207), (145, 83, 205)] |
| PLAN-BAR-GREY | 0 | <= 0.05 | PASS | largest dim-grey share of lit px f148-197 (sat < 0.25, luma 40-170) at fNone |
| PLAN-BAR-ONEBYONE | 146 | <= 1 | FAIL | largest one-frame drop of lit components f184-198 at f189->f190; counts [30, 32, 91, 180, 142, 30, 158, 12, 115, 5, 3, 1, 2, 1, 1, 1] |
| PLAN-CUT-ORDER | 2 | >= 0 | PASS | shot B's cut first lit f249; keystone seated (95 %) f247 |
| PLAN-CUT-GREY-B | 0 | <= 2 | PASS | frames f236-256 where the cut reads as a grey plane: [] |
| PLAN-EXIT-ONE | 1 | <= 1 | PASS | lit components (luma > 60) f343-360: [(343, 1), (344, 1), (345, 1), (346, 1), (347, 1), (348, 1), (349, 1), (350, 1), (351, 1), (352, 1)] |
| PLAN-EXIT-T1 | 0.6 | <= 3.0 | PASS | last lit frame f352: lit centroid (141.4, 87.7) px vs T1 (141.8, 88.1) |
| PLAN-EXIT-BLACK | 8 | >= 8 | PASS | black frames (max code <= 2) at the end: f353-f360 |
| PLAN-CAMB-START | 0.196 | >= 0.1 | PASS | camera B progress at f211 (12 f after the cut) |
| PLAN-FACE-SAT | 4 | == 0 | FAIL | frames f44-80 / f330-343 whose block pixels (value >= 40) have median saturation < 0.6: [(44, 0.35), (45, 0.42), (46, 0.59), (338, 0.12)] |
| PLAN-GLINT-SEEN | 24 | >= 12 | PASS | frames f283-318 with >= 60 px changed by > 20 levels vs f279: [286, 287, 288, 289, 290, 291]... |
| PLAN-WINDOW-TEXTURE | 1.15 | >= 2.0 | FAIL | smallest ratio (luma spread inside the cut / on the faces) f128-144 at f144; [(128, 1.68), (129, 1.23), (130, 1.38), (131, 1.37), (132, 1.41), (133, 1.62), (134, 1.24), (135, 1.58), (136, 1.79), (137, 1.74), (138, 1.61), (139, 1.48), (140, 1.37), (141, 1.29), (142, 1.22), (143, 1.18), (144, 1.15)] |
| PLAN-CUT-GREY-A | 0 | <= 1 | PASS | frames f98-112 whose cut interior has >= 100 neutral px (sat < 0.25) at median luma 40-200: [] |
| PLAN-EXIT-EVENTS | 4 | >= 4 | PASS | shortest exit event: hairline back; all (frames): {'Bridge wipe': 5, 'pillar wipe': 7, 'type out': 10, 'lower cut out': 5, 'upper cut closes': 5, 'hairline back': 4, 'last spark': 4} |
| PLAN-EXIT-SPARK | 3 | >= 2 | PASS | frames from f350 (hairline gone) with the last spark >= 6 px at luma >= 200: [(350, 24), (351, 22), (352, 12)] |
| PLAN-LONE-BAR | 5 | >= 4 | PASS | frames f188-198 with exactly one bar (components after a 1 px dilation): [194, 195, 196, 197, 198] |
| PLAN-GLINT-SPILL | 195 | <= 30 | FAIL | largest count of px changed by > 20 outside the block's box, f283-318, at f290; frames over 30: [(287, 76), (288, 117), (289, 163), (290, 195), (291, 182), (292, 107), (293, 47), (314, 37)] |
| PLAN-BAR-RED-SAT | 0.808 | >= 0.8 | PASS | median saturation of red-hued lit px (hue < 20 deg), f180-184: [(180, 0.808), (181, 0.808), (182, 0.808), (183, 0.809), (184, 0.822)] |
| PLAN-STRAND-VP | 18 | >= 10 | PASS | frames f146-172 with the measured VP inside the picture: f146-163 (0.75 s; plan 63 f f100-162; NF_01 1.12 s). Measured minus planned VP: median 1.5 px, max 18.7 px |
| PLAN-STRAND-TURN | 0.58 | <= 3.0 | PASS | rms of measured minus planned strand angle f173-184 (deg, measured/plan): f173 24.4/25.4, f177 35.6/36.2, f181 44.3/44.3 |
| PLAN-STRAND-ORDER | 0.875 | >= 0.6 | PASS | |Spearman| of hue against the across position, lit saturated px, f180-188: min 0.88, median 0.92 (NF_01 0.67-0.84) |
| PLAN-STRAND-CONT | 1 | >= 0.85 | PASS | share of lit px (luma > 40) in shapes running border to border, median over f180-188: range 0.962-1.000 (same metric on NF_01's wall: 0.93-0.998, median 0.985) |
| PLAN-STRAND-WHITE | 0.0211 | <= 0.03 | PASS | largest near-white share of lit px (saturation < 0.25 and max channel > 200; NF_01's definition, NF_01 wall <= 0.008), f146-198, at f195 |
| PLAN-WINDOW-DARK | 0.72 | >= 0.4 | PASS | median share of px with luma < 20 inside the upper cut (eroded 2 px), f108-127: [(108, 0.65), (111, 0.68), (114, 0.72), (117, 0.69), (120, 0.72), (123, 0.73), (126, 0.78)] (v05 report: 0.00 on every frame f104-144) |
| PLAN-EMANATE-OUT | 0.3176 | >= 0.005 | PASS | median share of the frame lit (luma > 40, sat > 0.3) OUTSIDE the M's silhouette (outline + cut, dilated 2 px), f118-127: [(118, 0.2357), (121, 0.2939), (124, 0.3352), (127, 0.3318)] (PROPOSAL limit) |
| PLAN-EMANATE-ROOT | 0.976 | >= 0.9 | PASS | smallest share of that outside light in shapes that touch the M (8-connected, luma > 40), frames with >= 30 outside px: [(118, 0.987), (121, 0.976), (124, 0.999), (127, 1.0)] |
| PLAN-EMANATE-HUE | -25.6 | <= -5.0 | PASS | median hue (deg, red 0, orange ~25) of the outside light left of the vanishing point minus right of it: [(118, -25.2), (121, -25.5), (124, -25.7), (127, -25.8)] (negative = redder on the left, like the faces) |
| PLAN-LAST-THIN | 1 | <= 1.5 | PASS | widest median width of the last strand f195-198 [(195, 2.75), (196, 3.5), (197, 3.5), (198, 3.5)] px over the wall's median 3.50 px (f180-188, 1393 runs; perpendicular profiles, luma > 40) |
| PLAN-LAST-EDGE | 2 | >= 2 | PASS | picture borders touched by the largest lit shape, f195-198: [(195, 2), (196, 2), (197, 2), (198, 2)] |
| PLAN-GOLD-SAT | 0.694 | >= 0.6 | PASS | median saturation of gold-hued lit px (hue 30-55 deg), f150-158 (frame, sat, px): [(150, 0.667, 6087), (152, 0.682, 4879), (154, 0.694, 2470), (156, 0.706, 1225), (158, 0.698, 362)] (PROPOSAL limit) |
| PLAN-FLOW | 8.9 | >= 5.0 | PASS | smallest mean |dY| (luma, whole frame) f138-165 at f143; every 3rd frame: [(138, 11.9), (141, 10.0), (144, 11.1), (147, 33.6), (150, 52.3), (153, 52.9), (156, 46.5), (159, 36.5), (162, 32.3), (165, 43.5)] (PROPOSAL limit) |
| PLAN-ROLL-CONT | 1 | >= 0.5 | PASS | smallest angular speed between the turn's peak (f166, 6.96 deg/f) and the next peak (f167, 5.57 deg/f) over the smaller peak; 1.0 = no dip. Speeds (deg/f): f163 1.95, f164 0.58, f165 3.53, f166 6.96, f167 5.57, f168 5.18, f169 4.9, f170 4.54, f171 4.28, f172 3.81, f173 3.35, f174 2.98, f175 2.96, f176 2.71, f177 2.55, f178 2.44, f179 2.26 |
| PLAN-GATHER-STEP | 0.47 | <= 0.5 | PASS | largest one-frame drop of the lit px (luma > 40) f184-198, at f194 -> f195; lit px: [28401, 24657, 19177, 15755, 12413, 9117, 7150, 5363, 4270, 3140, 1953, 1044, 688, 719, 732] (PROPOSAL limit) |
| PLAN-LONE-MOVE | 2.22 | >= 1.0 | PASS | smallest mean |dY| f195-198 (at f197): [(195, 3.46), (196, 2.97), (197, 2.22), (198, 2.42)]; the lit line's luma-weighted offset along its normal (px) [(194, -10.37), (195, -13.23), (196, -15.16), (197, -16.32), (198, -17.6)], moves [-2.86, -1.93, -1.16, -1.28] px/f (PROPOSAL limit) |
| PLAN-EXIT-LEN | 1 | <= 2 | PASS | largest one-frame growth (px) of the longest bright shape (luma > 200, principal extent), f338-352, at f350; lengths [(338, 50), (339, 48), (340, 48), (341, 45), (342, 43), (343, 41), (344, 31), (345, 29), (346, 24), (347, 16), (348, 14), (349, 6), (350, 7), (351, 7), (352, 4)] |
| PLAN-EXIT-HUE | 1 | <= 2.0 | PASS | largest per-frame median of G - R over the glow px (luma 20-100, frames with >= 50), f340-352, at f340: [(340, 1.0), (341, 0.0), (342, 1.0), (343, 0.0), (344, -0.5), (345, -6.0), (346, -4.0), (349, -4.0), (350, -9.0), (351, -10.0)] (> 0: greener than red; a neutral white's edges round to +-1; PROPOSAL limit) |
| PLAN-SEAL-HALO | 2 | <= 100 | PASS | largest count of px with luma > 20 outside the lock-up (lit at f325, dilated 2 px), f246-254, at f248: [(246, 0), (247, 0), (248, 2), (249, 0), (250, 0), (251, 0), (252, 0), (253, 0), (254, 0)] (PROPOSAL limit) |
| PLAN-FACE-OUT | 0.048 | <= 0.04 | FAIL | largest one-frame drop of the solid-face share (px with 7x7 luma variance < 30, sat > 0.4, luma > 60), f128-146, at f132 -> f133; shares [(128, 0.14), (129, 0.145), (130, 0.149), (131, 0.141), (132, 0.158), (133, 0.11), (134, 0.063), (135, 0.017), (136, 0.005), (137, 0.006), (138, 0.006), (139, 0.007), (140, 0.007), (141, 0.007), (142, 0.006), (143, 0.005), (144, 0.002), (145, 0.003), (146, 0.003)] (PROPOSAL limit) |
| PLAN-VP-MONO | 3 | <= 2.0 | FAIL | largest rise (px) of the strands' meeting point above the lowest it has been so far (least-squares intersection; gradients within 3 px of near-white px left out; image y grows downward), f136-162, at f141; y: [(136, 74.4), (137, 75.1), (138, 74.4), (139, 73.0), (140, 72.6), (141, 72.1), (142, 72.1), (143, 72.3), (144, 72.8), (145, 73.8), (146, 74.9), (147, 75.8), (148, 78.1), (149, 80.7), (150, 83.1), (151, 86.5), (152, 89.5), (153, 93.4), (154, 98.4), (155, 103.8), (156, 110.2), (157, 117.4), (158, 124.7), (159, 132.4), (160, 138.9), (161, 145.1), (162, 149.9)] (PROPOSAL limit) |
| PLAN-GATHER-SPREAD | 0.38 | <= 0.3 | FAIL | largest one-frame drop of the lit px (luma > 40) f180-198 while more than 3x the lone strand's (732 px at f198) is lit, at f194; lit px: [28220, 28422, 28550, 28638, 28401, 24657, 19177, 15755, 12413, 9117, 7150, 5363, 4270, 3140, 1953, 1044, 688, 719, 732] (PROPOSAL limit; PLAN-GATHER-STEP keeps its 0.5 until the Director decides D-16) |
| PLAN-SPARK-FADE | 0.54 | <= 0.6 | PASS | largest one-frame drop of the last spark's lit px (luma > 20, within 15 px of its last lit position) after its peak, as a share of the peak (706 px at f350), at f351; px [(347, 34), (348, 59), (349, 223), (350, 706), (351, 322), (352, 44), (353, 0)] (PROPOSAL limit) |
| PLAN-LETTER-ORDER | -1 | <= -0.9 | PASS | Spearman of each letter's arrival (start frame) against the frame its keyed level falls to <= 0.05 (the plan's keys; MICAF then STUDIOS): starts [251.0, 253.9, 256.8, 259.6, 262.5, 253.9, 256.8, 259.6, 262.5, 265.4, 268.3, 271.2], out [340, 339, 338, 337, 336, 339, 338, 337, 336, 335, 334, 333]; spread 7 f (-1 = exactly the reverse of arrival) |
| PLAN-BURST-OVERFACE | 0 | <= 0.02 | PASS | largest share of the M's face (eroded 3 px, 5 px clear of the cuts' edges) where strand light lies over it (luma > its column's 25th percentile + 15), f110-127, worst f110: [(110, 0.0), (112, 0.0), (114, 0.0), (116, 0.0), (118, 0.0), (120, 0.0), (122, 0.0), (124, 0.0), (126, 0.0)] (PROPOSAL limit) |
| PLAN-BURST-CONT | 1 | >= 0.85 | PASS | median, over f116-127 (the burst before the depth fill), of each frame's median share of a ray lit (luma > 40) from the M's outline (+2 px) to the frame's edge, rays lit just beyond the outline (frame, median, rays): [(116, 1.0, 464), (117, 1.0, 516), (118, 1.0, 554), (119, 1.0, 596), (120, 1.0, 622), (121, 1.0, 666), (122, 1.0, 686), (123, 1.0, 711), (124, 1.0, 725), (125, 1.0, 737), (126, 1.0, 737), (127, 1.0, 736)] (PROPOSAL limit) |
| PLAN-BURST-HUE-ORDER | 2.4 | <= 3.0 | PASS | median over f116-131 of the largest step back (deg) of the outside light's median hue per 2-degree bin about the vanishing point, bins ordered by cosine (red on the left -> orange on the right; 0 = in order), the gold first strand's angle -118.5 +-3 deg left out. (frame, step back, Spearman as first defined): [(116, 1.6, 0.876), (118, 2.2, 0.884), (120, 3.9, 0.865), (122, 3.5, 0.857), (124, 2.5, 0.867), (126, 2.7, 0.866), (128, 2.4, 0.873), (130, 2.2, 0.879)] (AMENDED before the v09 render, see diag/hue_order_test.txt; PROPOSAL limit) |
| PLAN-BURST-RISE | 0.099 | <= 0.15 | PASS | largest rise of the outside light (luma > 40, sat > 0.3, outside the M) from one frame to the next as a share of its peak 19521 px, f104-131: at f117 over 1 f (px per frame: [(104, 0), (106, 153), (108, 217), (110, 417), (112, 3048), (114, 6385), (116, 10007), (118, 13547), (120, 15870), (122, 17811), (124, 19259), (126, 19412), (128, 18314), (130, 16209)]) (PROPOSAL limit) |
| PLAN-RIM-OUT | 3 | <= 100 | PASS | largest count of near-white px (luma > 150, sat < 0.3) within 4 px of the cuts' edges, f139-146, at f143: [(139, 0), (140, 0), (141, 0), (142, 0), (143, 3), (144, 0), (145, 3), (146, 0)] (the white rims crossing the full fan; PROPOSAL limit) |
| PLAN-HOLD | 2.2 | >= 2.2 | PASS | complete lock-up f277.2 -> exit f330 |

## Notes

- PLAN-BARS-BEHIND not run: v05 (V13) builds no bars. The strands are 300 m long and pass through the mark's depth; a depth clip in their shader hides every strand nearer than the mark's back face until the camera crosses it.
- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
