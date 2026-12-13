# MICAF blocking: plan metrics

Subject: `stages/blocking/v09`  
Created: 2026-12-03T00:31:08  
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
| PLAN-CUT-GREY-A | 0 | <= 1 | PASS | frames f98-112 whose cut interior has >= 100 neutral px (sat < 0.25) at median luma 40-200: [] |
| PLAN-EXIT-EVENTS | 4 | >= 4 | PASS | shortest exit event: hairline back; all (frames): {'Bridge wipe': 5, 'pillar wipe': 7, 'type out': 10, 'lower cut out': 5, 'upper cut closes': 5, 'hairline back': 4, 'last spark': 4} |
| PLAN-EXIT-SPARK | 3 | >= 2 | PASS | frames from f350 (hairline gone) with the last spark >= 6 px at luma >= 200: [(350, 24), (351, 22), (352, 12)] |
| PLAN-LONE-BAR | 5 | >= 4 | PASS | frames f188-198 with exactly one bar (components after a 1 px dilation): [194, 195, 196, 197, 198] |
| PLAN-GLINT-SPILL | 195 | <= 30 | FAIL | largest count of px changed by > 20 outside the block's box, f283-318, at f290; frames over 30: [(287, 76), (288, 117), (289, 163), (290, 195), (291, 182), (292, 107), (293, 47), (314, 37)] |
| PLAN-BAR-RED-SAT | 0.806 | >= 0.8 | PASS | median saturation of red-hued lit px (hue < 20 deg), f150-175: [(150, 0.816), (151, 0.825), (152, 0.825), (153, 0.831), (154, 0.841), (155, 0.846), (156, 0.852), (157, 0.855), (158, 0.858), (159, 0.862), (160, 0.863), (161, 0.862), (162, 0.86), (163, 0.857), (164, 0.852), (165, 0.842), (166, 0.833), (167, 0.824), (168, 0.82), (169, 0.812), (170, 0.808), (171, 0.806), (172, 0.806), (173, 0.807), (174, 0.808), (175, 0.808)] |
| PLAN-COMB-ANGLE | 73.83 | <= 0.5 | FAIL | largest |median strand angle - 54.97| (deg; each strand fitted by its principal axis), wall frames f130-176, at f156; (frame, median angle, strands): [(130, 33.683, 5), (136, 14.752, 11), (158, 4.63, 12), (164, -14.788, 18), (170, 12.855, 20), (176, 33.719, 27)]; the structure tensor reads (frame, angle, coherence) [(130, 171.96, 0.323), (136, 174.66, 0.421), (142, 158.11, 0.5), (148, 169.48, 0.54), (154, 177.89, 0.498), (160, 171.48, 0.708), (166, 172.8, 0.964), (172, 21.07, 0.991)], biased by about +1.1 deg at this angle (AMENDED after the v10 run, diag/angle_test.txt; PROPOSAL limit) |
| PLAN-COMB-EVEN | 1.03 | <= 0.08 | FAIL | largest coefficient of variation of the spacing between neighbouring strands (peaks of the luma profile across the strands, 0.25-px bins), f130-176, at f170; measured mean spacing vs plan within 196.0 %; (frame, CV, mean px, plan px): [(130, 0.532, 5.12, np.float64(11.37)), (136, 0.464, 4.78, np.float64(16.97)), (142, 0.571, 6.39, np.float64(35.09)), (148, 0.554, 6.45, np.float64(-647.03)), (154, 0.524, 5.59, np.float64(-33.8)), (160, 0.444, 6.92, np.float64(-18.62)), (166, 0.487, 8.54, np.float64(-13.74)), (172, 0.807, 9.67, np.float64(-11.54))] (PROPOSAL limit) |
| PLAN-COMB-ONLINE | 0.0391 | >= 0.97 | FAIL | smallest share of lit px (luma > 40) within half a strand's width + 1.5 px of a planned strand's centre, f126-190, at f146: [(126, 0.4749), (134, 0.3126), (142, 0.1321), (150, 1.0), (158, 1.0), (166, 1.0), (174, 1.0), (182, 1.0), (190, 1.0)] (PROPOSAL limit) |
| PLAN-COMB-SEAM | 0.5718 | <= 0.03 | FAIL | largest share of lit px off every planned strand within 2 px of the M's outline, counting only bands already narrowed into their strand, f116-134, at f134; (frame, share, px): [(116, 0.2768, 1279), (118, 0.2907, 1720), (120, 0.3058, 1815), (122, 0.3478, 1909), (124, 0.3697, 2037), (126, 0.3958, 2203), (128, 0.4216, 2393), (130, 0.5002, 2645), (132, 0.5233, 2962), (134, 0.5718, 2896)] (PROPOSAL limit) |
| PLAN-GOLD-TRACE | 0 | >= 0.95 | FAIL | smallest share of gold px (R >= 230, G >= 175, luma > 120, saturation >= 0.3; AMENDED after the v10 run) within 2.5 px of the planned gold strand (k 0), f110-198, at f118; frames with no gold px [166, 188, 190]; (frame, share, px): [(110, 0.007, 134), (118, 0.0, 129), (126, 0.0, 104), (134, 0.0, 38), (142, 0.042, 5268), (150, 0.0, 5448), (158, 0.02, 407), (168, 0.0, 184), (176, 0.0, 888), (184, 0.0, 538), (196, 0.0, 383)] (PROPOSAL limit) |
| PLAN-CUT-MATCH | 0.128 | <= 0.5 | PASS | the line across the cut f198/f199: offset 17.40 -> 17.33 px (diff 0.07 px), angle 54.96 -> 54.83 deg (diff 0.13); the larger of the two diffs; also rms width 0.80 -> 1.06 px, core RGB [255, 255, 157] -> [255, 255, 223] (PROPOSAL limit) |
| PLAN-CUT-LOOK | 66 | <= 30 | FAIL | largest channel difference of the line's core colour across the cut (width ratio 1.34) (PROPOSAL limit) |
| PLAN-GATHER-ORDER | 13 | <= 0 | FAIL | the outermost lit strand's index on each side may only fall (largest rise 1 at f173) and the two sides differ by <= 1 strand where neither is cut by the frame (largest 14 at f192); (frame, left, right, frame's left, frame's right): [(172, 12, 19, 12, 20), (174, 13, 20, 13, 20), (176, 13, 21, 13, 21), (178, 14, 21, 14, 21), (180, 14, 22, 14, 22), (182, 14, 22, 14, 22), (184, 15, 23, 15, 23), (186, 14, 22, 15, 23), (188, 7, 18, 15, 23), (190, 3, 15, 16, 24), (192, 0, 14, 16, 24), (194, 0, 6, 16, 24), (196, 0, 6, 17, 25), (198, 0, 6, 17, 25)] |
| PLAN-COMB-CLIP | 0.388 | <= 0.02 | FAIL | largest share of lit px with R >= 254 and G < 100 (red past its brand R 230), f104-198, at f144: [(104, 0.0), (116, 0.07), (128, 0.071), (140, 0.3), (152, 0.319), (164, 0.319), (176, 0.337), (188, 0.202)] (PROPOSAL limit) |
| PLAN-CAM-FLOW | 0 | == 0 | PASS | frames after camera A's peak speed (3.372 m/s at f141) where it speeds up again []; speed f103 0.547, f104 0.570, f198 0.601 m/s; largest change of acceleration 0.0093 m/s per f^2 at f132 |
| PLAN-HOLD | 2.2 | >= 2.2 | PASS | complete lock-up f277.2 -> exit f330 |

## Notes

- PLAN-BARS-BEHIND not run: v05 (V13) builds no bars. The strands are 300 m long and pass through the mark's depth; a depth clip in their shader hides every strand nearer than the mark's back face until the camera crosses it.
- PLAN-BAR-ONEBYONE not run on v10: the comb's strands go out in pairs, one on each side of the gold strand, by design (V36); PLAN-GATHER-ORDER measures the gather instead.
- PLAN-WINDOW-TEXTURE not run on v10: by f128 the M has become its strands (V36); there is no cut window or face left to compare.
- v10 checks: the comb's lines from v10/diag/p2's blocking_log (this version has no comb): gold line through (-0.0131, 1.0499) at 54.97 deg, spacing 0.0621 m on the plane y -0.0045.
- PLAN-COMB-SWAP not run: no diag/swap_one/frames/f0104.png beside this version's frames.
- Not applicable to v10 (V36 builds no strand tunnel: STRAND_ON False), so not run: PLAN-STRAND-VP, -TURN, -ORDER, -CONT, -WHITE (v05 V13: the vanishing point, the turn and the settled wall of the tunnel), PLAN-WINDOW-DARK and PLAN-EMANATE-OUT/-ROOT/-HUE, PLAN-LAST-THIN/-EDGE, PLAN-GOLD-SAT (v06), PLAN-FLOW, PLAN-ROLL-CONT, PLAN-GATHER-STEP, PLAN-LONE-MOVE, PLAN-EXIT-LEN/-HUE, PLAN-SEAL-HALO (v07), PLAN-FACE-OUT, PLAN-VP-MONO, PLAN-GATHER-SPREAD, PLAN-SPARK-FADE, PLAN-LETTER-ORDER (v08), PLAN-BURST-OVERFACE/-CONT/-HUE-ORDER/-RISE, PLAN-RIM-OUT (v09). The v10 checks replace those that measured the strands (COMB-ANGLE/-EVEN/-ONLINE/-SEAM, GOLD-TRACE, GATHER-ORDER, CUT-MATCH, CAM-FLOW).
- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
