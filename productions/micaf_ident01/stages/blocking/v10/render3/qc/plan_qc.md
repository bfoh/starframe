# MICAF blocking: plan metrics

Subject: `stages/blocking/v10`  
Created: 2026-12-03T01:15:14  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.04 | <= 0.6 | PASS | worst frame f204 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 0.36 | <= 15 | PASS | mean luma f198 5.3 -> f199 4.9 |
| PLAN-READABLE | 72 | >= 31 | PASS | longest run f73-f144 (3.00 s) |
| PLAN-NEARCLIP | 2.538 | > 0.005 | PASS | closest at f198 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 0 | <= 2 | PASS | flat colour-card frames []; near-black flat frames (one bar or black, not counted) [190, 191, 192, 193, 194, 195, 196] |
| PLAN-TEAR-MAXSTEP | 0.411 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-31 [182, 181, 488, 712, 831, 844, 886, 929] |
| PLAN-ENTRY-STEP | 2.65 | <= 8 | PASS | largest step f122->f123: 18.5 -> 21.2 (PROPOSAL limit) |
| PLAN-SPECTRUM-COVER | 0.264 | >= 0.5 | FAIL | lit share (luma > 40) f148-158: min 0.26, max 0.27 (PROPOSAL limit) |
| PLAN-JOIN-BAR | 0.017 | <= 0.35 | PASS | lit share at f198 (must also be > 0: yes) (PROPOSAL limit) |
| PLAN-JOIN-MATCH | 0.876 | >= 0.6 | PASS | IoU of the lit masks f198/f199 (PROPOSAL limit) |
| PLAN-NOTCH-CENTROID | 0 | <= 0.002 | PASS | screen drift of the notch centroid f1-146, frame widths (centroid x -0.0149, z 1.3452 m) |
| PLAN-FILL-GAP | 12 | >= 8 | PASS | 95 % filled: {'RedPillar': 233, 'OrangePillar': 235, 'Bridge': 247} (keystone last) |
| PLAN-KEY-CAM | 0.98 | >= 0.97 | PASS | camera B progress at f240, when the keystone's sweep starts |
| PLAN-SEAL | 0 | <= 0.5 | PASS | keystone light f244 1.30 -> seat f247 0.00 |
| PLAN-SAFE-B | 0 | == 0 | PASS | frames f226-f247 with part of the mark outside the 2.39:1 picture: [] |
| PLAN-STRIKE-GAP | 7 | <= 8 | PASS | HIT 1 f25, HIT 2 f32 (rule 6..8 f) |
| PLAN-SHRED-INSIDE | 1 | >= 0.99 | PASS | 340 strands; corners inside the mark's outline |
| PLAN-CUT-LEAD | 0 | == 0 | PASS | frames f100-107 (of 8 with the cut's edge in frame) whose edge band median luma < the 95th percentile outside the cut: [] (v10: window ends at f107; from f108 the rims hand their light to the gold strand, RIM_A, and the M stripes) |
| PLAN-BAR-GREY | 0 | <= 0.05 | PASS | largest dim-grey share of lit px f148-197 (sat < 0.25, luma 40-170) at fNone |
| PLAN-CUT-ORDER | 2 | >= 0 | PASS | shot B's cut first lit f249; keystone seated (95 %) f247 |
| PLAN-CUT-GREY-B | 0 | <= 2 | PASS | frames f236-256 where the cut reads as a grey plane: [] |
| PLAN-EXIT-ONE | 1 | <= 1 | PASS | lit components (luma > 60) f343-360: [(343, 1), (344, 1), (345, 1), (346, 1), (347, 1), (348, 1), (349, 1), (350, 1), (351, 1), (352, 1)] |
| PLAN-EXIT-T1 | 0.6 | <= 3.0 | PASS | last lit frame f352: lit centroid (141.4, 87.7) px vs T1 (141.8, 88.1) |
| PLAN-EXIT-BLACK | 8 | >= 8 | PASS | black frames (max code <= 2) at the end: f353-f360 |
| PLAN-CAMB-START | 0.196 | >= 0.1 | PASS | camera B progress at f211 (12 f after the cut) |
| PLAN-FACE-SAT | 4 | == 0 | FAIL | frames f44-80 / f330-343 whose block pixels (value >= 40) have median saturation < 0.6: [(44, 0.35), (45, 0.42), (46, 0.59), (338, 0.12)] |
| PLAN-GLINT-SEEN | 24 | >= 12 | PASS | frames f283-318 with >= 60 px changed by > 20 levels vs f279: [286, 287, 288, 289, 290, 291]... |
| PLAN-CUT-GREY-A | 1 | <= 1 | PASS | frames f98-112 whose cut interior has >= 100 neutral px (sat < 0.25) at median luma 40-200: [(105, 179, 122)] |
| PLAN-EXIT-EVENTS | 4 | >= 4 | PASS | shortest exit event: hairline back; all (frames): {'Bridge wipe': 5, 'pillar wipe': 7, 'type out': 10, 'lower cut out': 5, 'upper cut closes': 5, 'hairline back': 4, 'last spark': 4} |
| PLAN-EXIT-SPARK | 3 | >= 2 | PASS | frames from f350 (hairline gone) with the last spark >= 6 px at luma >= 200: [(350, 24), (351, 22), (352, 12)] |
| PLAN-LONE-BAR | 7 | >= 4 | PASS | frames f188-198 with exactly one bar (components after a 1 px dilation): [192, 193, 194, 195, 196, 197, 198] |
| PLAN-GLINT-SPILL | 195 | <= 30 | FAIL | largest count of px changed by > 20 outside the block's box, f283-318, at f290; frames over 30: [(287, 76), (288, 117), (289, 163), (290, 195), (291, 182), (292, 107), (293, 47), (314, 37)] |
| PLAN-BAR-RED-SAT | 0.863 | >= 0.8 | PASS | median saturation of red-hued lit px (hue < 20 deg), f150-175: [(150, 0.866), (151, 0.865), (152, 0.865), (153, 0.865), (154, 0.865), (155, 0.865), (156, 0.865), (157, 0.865), (158, 0.865), (159, 0.866), (160, 0.865), (161, 0.865), (162, 0.865), (163, 0.865), (164, 0.865), (165, 0.865), (166, 0.865), (167, 0.865), (168, 0.864), (169, 0.865), (170, 0.864), (171, 0.864), (172, 0.864), (173, 0.864), (174, 0.864), (175, 0.863)] |
| PLAN-COMB-SWAP | 0 | <= 20 | PASS | px of f104 that differ by > 2 code values from f104 rendered by the same script with the M kept (SF_PLAN_SET COMB_T0 105, diag/swap_one); largest difference 1 (PROPOSAL limit) |
| PLAN-COMB-ANGLE | 0.007 | <= 0.5 | PASS | largest |median strand angle - 54.97| (deg; each strand fitted by its principal axis), wall frames f130-176, at f162; (frame, median angle, strands): [(130, 54.964, 23), (136, 54.967, 23), (142, 54.963, 21), (148, 54.966, 20), (154, 54.966, 20), (160, 54.965, 19), (166, 54.958, 19), (172, 54.958, 20)]; the structure tensor reads (frame, angle, coherence) [(130, 55.79, 0.995), (136, 55.74, 0.994), (142, 55.76, 0.994), (148, 55.73, 0.994), (154, 55.73, 0.994), (160, 55.74, 0.994), (166, 55.74, 0.994), (172, 55.72, 0.994)], biased by about +1.1 deg at this angle (AMENDED after the v10 run, diag/angle_test.txt; PROPOSAL limit) |
| PLAN-COMB-EVEN | 0.034 | <= 0.08 | PASS | largest coefficient of variation of the spacing between neighbouring strands (peaks of the luma profile across the strands, 0.25-px bins), f130-176, at f132; measured mean spacing vs plan within 0.5 %; (frame, CV, mean px, plan px): [(130, 0.027, 7.97, np.float64(7.96)), (136, 0.029, 8.35, np.float64(8.34)), (142, 0.017, 8.75, np.float64(8.72)), (148, 0.019, 9.1, np.float64(9.07)), (154, 0.017, 9.43, np.float64(9.4)), (160, 0.016, 9.73, np.float64(9.7)), (166, 0.016, 9.98, np.float64(9.95)), (172, 0.025, 10.16, np.float64(10.17))] (PROPOSAL limit) |
| PLAN-COMB-ONLINE | 1 | >= 0.97 | PASS | smallest share of lit px (luma > 40) within half a strand's width + 1.5 px of a planned strand's centre, f126-190, at f126: [(126, 1.0), (134, 1.0), (142, 1.0), (150, 1.0), (158, 1.0), (166, 1.0), (174, 1.0), (182, 1.0), (190, 1.0)] (PROPOSAL limit) |
| PLAN-COMB-SEAM | 0.0113 | <= 0.03 | PASS | largest share of lit px off every planned strand within 2 px of the M's outline, counting only bands already narrowed into their strand, f116-134, at f116; (frame, share, px): [(116, 0.0113, 1237), (118, 0.0, 1635), (120, 0.0, 1669), (122, 0.0, 1710), (124, 0.0, 1724), (126, 0.0, 1753), (128, 0.0, 1788), (130, 0.0, 1813), (132, 0.0, 1846), (134, 0.0, 1883)] (PROPOSAL limit) |
| PLAN-GOLD-TRACE | 0.582 | >= 0.95 | FAIL | smallest share of gold px (R >= 230, G >= 175, luma > 120, saturation >= 0.3; AMENDED after the v10 run) within 2.5 px of the planned gold strand (k 0), f110-198, at f110; frames with no gold px []; (frame, share, px): [(110, 0.582, 644), (118, 1.0, 379), (126, 1.0, 366), (134, 1.0, 269), (142, 1.0, 285), (150, 1.0, 268), (158, 1.0, 274), (166, 1.0, 273), (174, 1.0, 296), (182, 1.0, 380), (190, 1.0, 423), (198, 1.0, 262)] (PROPOSAL limit) |
| PLAN-CUT-MATCH | 0.121 | <= 0.5 | PASS | the line across the cut f198/f199: offset 17.36 -> 17.33 px (diff 0.03 px), angle 54.95 -> 54.83 deg (diff 0.12); the larger of the two diffs; also rms width 1.10 -> 1.06 px, core RGB [255, 255, 216] -> [255, 255, 223] (PROPOSAL limit) |
| PLAN-CUT-LOOK | 7 | <= 30 | PASS | largest channel difference of the line's core colour across the cut (width ratio 0.97) (PROPOSAL limit) |
| PLAN-GATHER-ORDER | 0 | <= 0 | PASS | the outermost lit strand's index on each side may only fall (largest rise 0 at f173) and the two sides, each as a share of its own reach to the frame's edge, differ by <= 1 strand where neither is cut by the frame (largest 0.79 at f182; AMENDED after the v10 render 2 critics; by raw index the sides differ by up to 3 at f181); (frame, left, right, frame's left, frame's right; screen sides): [(172, 19, 16, 19, 16), (174, 19, 16, 19, 16), (176, 19, 16, 19, 16), (178, 19, 16, 19, 16), (180, 18, 15, 19, 16), (182, 14, 11, 19, 16), (184, 10, 8, 19, 16), (186, 6, 5, 19, 16), (188, 4, 3, 19, 15), (190, 1, 1, 19, 15), (192, 0, 0, 19, 15), (194, 0, 0, 19, 15), (196, 0, 0, 18, 15), (198, 0, 0, 18, 15)] |
| PLAN-COMB-CLIP | 0.014 | <= 0.02 | PASS | largest share of lit px with R >= 254 and G < 100 (red past its brand R 230), f104-198, at f112: [(104, 0.0), (116, 0.0), (128, 0.0), (140, 0.0), (152, 0.0), (164, 0.0), (176, 0.0), (188, 0.001)] (PROPOSAL limit) |
| PLAN-CAM-FLOW | 0 | == 0 | PASS | frames after camera A's peak speed (0.720 m/s at f119) where it speeds up again []; speed f103 0.547, f104 0.570, f198 0.144 m/s; largest change of acceleration 0.0037 m/s per f^2 at f104 |
| PLAN-HOLD | 2.2 | >= 2.2 | PASS | complete lock-up f277.2 -> exit f330 |

## Notes

- PLAN-BARS-BEHIND not run: v05 (V13) builds no bars. The strands are 300 m long and pass through the mark's depth; a depth clip in their shader hides every strand nearer than the mark's back face until the camera crosses it.
- PLAN-BAR-ONEBYONE not run on v10: the comb's strands go out in pairs, one on each side of the gold strand, by design (V36); PLAN-GATHER-ORDER measures the gather instead.
- PLAN-WINDOW-TEXTURE not run on v10: by f128 the M has become its strands (V36); there is no cut window or face left to compare.
- v10 checks: the comb's lines from this version's blocking_log: gold line through (-0.0131, 1.0499) at 54.97 deg, spacing 0.0621 m on the plane y -0.0045.
- Not applicable to v10 (V36 builds no strand tunnel: STRAND_ON False), so not run: PLAN-STRAND-VP, -TURN, -ORDER, -CONT, -WHITE (v05 V13: the vanishing point, the turn and the settled wall of the tunnel), PLAN-WINDOW-DARK and PLAN-EMANATE-OUT/-ROOT/-HUE, PLAN-LAST-THIN/-EDGE, PLAN-GOLD-SAT (v06), PLAN-FLOW, PLAN-ROLL-CONT, PLAN-GATHER-STEP, PLAN-LONE-MOVE, PLAN-EXIT-LEN/-HUE, PLAN-SEAL-HALO (v07), PLAN-FACE-OUT, PLAN-VP-MONO, PLAN-GATHER-SPREAD, PLAN-SPARK-FADE, PLAN-LETTER-ORDER (v08), PLAN-BURST-OVERFACE/-CONT/-HUE-ORDER/-RISE, PLAN-RIM-OUT (v09). The v10 checks replace those that measured the strands (COMB-ANGLE/-EVEN/-ONLINE/-SEAM, GOLD-TRACE, GATHER-ORDER, CUT-MATCH, CAM-FLOW).
- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
