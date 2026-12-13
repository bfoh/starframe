# MICAF blocking: plan metrics

Subject: `stages/blocking/v11`  
Created: 2026-12-03T06:08:27  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.04 | <= 0.6 | PASS | worst frame f252 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f408 |
| PLAN-JOIN-LUMA | 0.36 | <= 15 | PASS | mean luma f246 5.3 -> f247 4.9 |
| PLAN-READABLE | 72 | >= 31 | PASS | longest run f73-f144 (3.00 s) |
| PLAN-NEARCLIP | 2.538 | > 0.005 | PASS | closest at f246 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 0 | <= 2 | PASS | flat colour-card frames []; near-black flat frames (one bar or black, not counted) [] |
| PLAN-TEAR-MAXSTEP | 0.41 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-31 [181, 181, 488, 712, 831, 844, 886, 929] |
| PLAN-ENTRY-STEP | 2.05 | <= 8 | PASS | largest step f147->f148: 19.0 -> 21.0 (PROPOSAL limit) |
| PLAN-SPECTRUM-COVER | 0.252 | >= 0.5 | FAIL | lit share (luma > 40) f148-158: min 0.21, max 0.26 (PROPOSAL limit) |
| PLAN-JOIN-BAR | 0.017 | <= 0.35 | PASS | lit share at f246 (must also be > 0: yes) (PROPOSAL limit) |
| PLAN-JOIN-MATCH | 0.876 | >= 0.6 | PASS | IoU of the lit masks f246/f247 (PROPOSAL limit) |
| PLAN-NOTCH-CENTROID | 0 | <= 0.002 | PASS | screen drift of the notch centroid f1-146, frame widths (centroid x -0.0149, z 1.3452 m) |
| PLAN-FILL-GAP | 12 | >= 8 | PASS | 95 % filled: {'RedPillar': 281, 'OrangePillar': 283, 'Bridge': 295} (keystone last) |
| PLAN-KEY-CAM | 0.98 | >= 0.97 | PASS | camera B progress at f288, when the keystone's sweep starts |
| PLAN-SEAL | 0 | <= 0.5 | PASS | keystone light f292 1.30 -> seat f295 0.00 |
| PLAN-SAFE-B | 0 | == 0 | PASS | frames f274-f295 with part of the mark outside the 2.39:1 picture: [] |
| PLAN-STRIKE-GAP | 7 | <= 8 | PASS | HIT 1 f25, HIT 2 f32 (rule 6..8 f) |
| PLAN-SHRED-INSIDE | 1 | >= 0.99 | PASS | 340 strands; corners inside the mark's outline |
| PLAN-CUT-LEAD | 0 | == 0 | PASS | frames f100-107 (of 8 with the cut's edge in frame) whose edge band median luma < the 95th percentile outside the cut: [] (v10: window ends at f107; from f108 the rims hand their light to the gold strand, RIM_A, and the M stripes) |
| PLAN-BAR-GREY | 0 | <= 0.05 | PASS | largest dim-grey share of lit px f148-245 (sat < 0.25, luma 40-170) at fNone |
| PLAN-CUT-ORDER | 2 | >= 0 | PASS | shot B's cut first lit f297; keystone seated (95 %) f295 |
| PLAN-CUT-GREY-B | 0 | <= 2 | PASS | frames f284-304 where the cut reads as a grey plane: [] |
| PLAN-EXIT-ONE | 1 | <= 1 | PASS | lit components (luma > 60) f391-408: [(391, 1), (392, 1), (393, 1), (394, 1), (395, 1), (396, 1), (397, 1), (398, 1), (399, 1), (400, 1)] |
| PLAN-EXIT-T1 | 0.6 | <= 3.0 | PASS | last lit frame f400: lit centroid (141.4, 87.7) px vs T1 (141.8, 88.1) |
| PLAN-EXIT-BLACK | 8 | >= 8 | PASS | black frames (max code <= 2) at the end: f401-f408 |
| PLAN-CAMB-START | 0.196 | >= 0.1 | PASS | camera B progress at f259 (12 f after the cut) |
| PLAN-FACE-SAT | 4 | == 0 | FAIL | frames f44-80 / f378-391 whose block pixels (value >= 40) have median saturation < 0.6: [(44, 0.35), (45, 0.42), (46, 0.59), (386, 0.12)] |
| PLAN-GLINT-SEEN | 24 | >= 12 | PASS | frames f331-366 with >= 60 px changed by > 20 levels vs f327: [334, 335, 336, 337, 338, 339]... |
| PLAN-CUT-GREY-A | 2 | <= 1 | FAIL | frames f98-112 whose cut interior has >= 100 neutral px (sat < 0.25) at median luma 40-200: [(105, 196, 165), (106, 170, 109)] |
| PLAN-EXIT-EVENTS | 4 | >= 4 | PASS | shortest exit event: hairline back; all (frames): {'Bridge wipe': 5, 'pillar wipe': 7, 'type out': 10, 'lower cut out': 5, 'upper cut closes': 5, 'hairline back': 4, 'last spark': 4} |
| PLAN-EXIT-SPARK | 3 | >= 2 | PASS | frames from f398 (hairline gone) with the last spark >= 6 px at luma >= 200: [(398, 24), (399, 22), (400, 12)] |
| PLAN-LONE-BAR | 8 | >= 4 | PASS | frames f236-246 with exactly one bar (components after a 1 px dilation): [239, 240, 241, 242, 243, 244, 245, 246] |
| PLAN-GLINT-SPILL | 195 | <= 30 | FAIL | largest count of px changed by > 20 outside the block's box, f331-366, at f338; frames over 30: [(335, 76), (336, 117), (337, 163), (338, 195), (339, 182), (340, 107), (341, 47), (362, 37)] |
| PLAN-BAR-RED-SAT | 0.84 | >= 0.8 | PASS | median saturation of red-hued lit px (hue < 20 deg), f150-221: [(150, 0.857), (151, 0.858), (152, 0.858), (153, 0.857), (154, 0.855), (155, 0.853), (156, 0.851), (157, 0.849), (158, 0.848), (159, 0.846), (160, 0.845), (161, 0.844), (162, 0.844), (163, 0.843), (164, 0.843), (165, 0.842), (166, 0.842), (167, 0.842), (168, 0.842), (169, 0.842), (170, 0.842), (171, 0.842), (172, 0.842), (173, 0.842), (174, 0.842), (175, 0.842), (176, 0.842), (177, 0.842), (178, 0.842), (179, 0.841), (180, 0.841), (181, 0.841), (182, 0.841), (183, 0.841), (184, 0.84), (185, 0.841), (186, 0.84), (187, 0.84), (188, 0.841), (189, 0.841), (190, 0.841), (191, 0.841), (192, 0.841), (193, 0.842), (194, 0.841), (195, 0.841), (196, 0.841), (197, 0.842), (198, 0.841), (199, 0.841), (200, 0.841), (201, 0.841), (202, 0.841), (203, 0.841), (204, 0.841), (205, 0.841), (206, 0.841), (207, 0.841), (208, 0.841), (209, 0.841), (210, 0.84), (211, 0.841), (212, 0.841), (213, 0.84), (214, 0.84), (215, 0.841), (216, 0.84), (217, 0.841), (218, 0.841), (219, 0.841), (220, 0.841), (221, 0.841)] |
| PLAN-COMB-ANGLE | 0.029 | <= 0.5 | PASS | largest |median strand angle - planned angle| (deg; each strand fitted by its principal axis; the plan 54.97 deg plus the v11 roll), wall frames f142-222, at f186; (frame, median angle, strands, planned): [(142, 54.956, 10, 54.965), (148, 54.963, 16, 54.965), (154, 55.323, 21, 55.323), (160, 60.638, 22, 60.636), (166, 68.53, 25, 68.531), (172, 76.43, 25, 76.434), (178, 84.327, 26, 84.329), (184, 89.654, 27, 89.643), (190, 90.0, 28, 89.971), (196, 86.77, 26, 86.769), (202, 79.067, 25, 79.068), (208, 71.161, 24, 71.166), (214, 63.255, 24, 63.263), (220, 56.342, 21, 56.346)]; the structure tensor reads (frame, angle, coherence) [(142, 55.74, 0.993), (148, 55.81, 0.996), (154, 56.11, 0.994), (160, 61.65, 0.995), (166, 69.66, 0.997), (172, 77.34, 0.999), (178, 84.77, 0.999), (184, 89.67, 1.0), (190, 89.97, 1.0), (196, 87.02, 1.0), (202, 79.84, 0.999), (208, 72.25, 0.998), (214, 64.36, 0.996), (220, 57.19, 0.994)], biased by about +1.1 deg at this angle (AMENDED after the v10 run, diag/angle_test.txt; PROPOSAL limit) |
| PLAN-COMB-EVEN | 0.047 | <= 0.08 | PASS | largest coefficient of variation of the spacing between neighbouring strands (peaks of the luma profile across the strands, 0.25-px bins), f142-222, at f186; measured mean spacing vs plan within 0.7 %; (frame, CV, mean px, plan px): [(142, 0.033, 8.75, np.float64(8.72)), (148, 0.023, 9.11, np.float64(9.07)), (154, 0.021, 9.42, np.float64(9.4)), (160, 0.03, 9.72, np.float64(9.7)), (166, 0.023, 9.96, np.float64(9.95)), (172, 0.022, 10.14, np.float64(10.15)), (178, 0.014, 10.27, np.float64(10.29)), (184, 0.019, 10.35, np.float64(10.36)), (190, 0.047, 10.4, np.float64(10.41)), (196, 0.014, 10.46, np.float64(10.46)), (202, 0.014, 10.52, np.float64(10.51)), (208, 0.037, 10.57, np.float64(10.56)), (214, 0.028, 10.62, np.float64(10.62)), (220, 0.015, 10.69, np.float64(10.67))] (PROPOSAL limit) |
| PLAN-COMB-ONLINE | 1 | >= 0.97 | PASS | smallest share of lit px (luma > 40) within half a strand's width + 1.5 px of a planned strand's centre, f142-236 (AMENDED before render 5: from the frame every band has narrowed), at f142: [(142, 1.0), (150, 1.0), (158, 1.0), (166, 1.0), (174, 1.0), (182, 1.0), (190, 1.0), (198, 1.0), (206, 1.0), (214, 1.0), (222, 1.0), (230, 1.0)] (PROPOSAL limit) |
| PLAN-COMB-SEAM | 0.0353 | <= 0.03 | FAIL | largest share of lit px off every planned strand within 2 px of the M's outline, counting only bands already narrowed into their strand, f116-134, at f116; (frame, share, px): [(116, 0.0353, 85), (118, 0.0, 93), (120, 0.0, 344), (122, 0.0, 692), (124, 0.0, 694), (126, 0.0, 857), (128, 0.0, 1035), (130, 0.0, 1220), (132, 0.0, 1413), (134, 0.0, 1444)] (PROPOSAL limit) |
| PLAN-GOLD-TRACE | 0.984 | >= 0.95 | PASS | smallest share of gold px (R >= 230, G >= 175, luma > 120, saturation >= 0.3; AMENDED after the v10 run) within 2.5 px of the planned gold strand (k 0), f110-246, at f110; frames with no gold px []; (frame, share, px): [(110, 0.984, 255), (118, 1.0, 379), (126, 1.0, 379), (134, 1.0, 377), (142, 1.0, 373), (150, 1.0, 286), (158, 1.0, 260), (166, 1.0, 240), (174, 1.0, 234), (182, 1.0, 205), (190, 1.0, 228), (198, 1.0, 227), (206, 1.0, 239), (214, 1.0, 235), (222, 1.0, 305), (230, 1.0, 377), (238, 1.0, 418), (246, 1.0, 262)] (PROPOSAL limit) |
| PLAN-CUT-MATCH | 0.121 | <= 0.5 | PASS | the line across the cut f246/f247: offset 17.36 -> 17.33 px (diff 0.03 px), angle 54.95 -> 54.83 deg (diff 0.12); the larger of the two diffs; also rms width 1.10 -> 1.06 px, core RGB [255, 255, 216] -> [255, 255, 223] (PROPOSAL limit) |
| PLAN-CUT-LOOK | 7 | <= 30 | PASS | largest channel difference of the line's core colour across the cut (width ratio 0.97) (PROPOSAL limit) |
| PLAN-GATHER-ORDER | 0.16 | <= 0 | FAIL | the outermost lit strand's index on each side may only fall (largest rise 0 at f219) and the two sides, each as a share of its own reach to the frame's edge, differ by <= 1 strand where neither is cut by the frame (largest 1.16 at f228; AMENDED after the v10 render 2 critics; by raw index the sides differ by up to 2 at f228); (frame, left, right, frame's left, frame's right; screen sides): [(218, 18, 15, 19, 16), (220, 18, 15, 19, 15), (222, 18, 15, 19, 15), (224, 18, 15, 19, 15), (226, 18, 15, 19, 15), (228, 15, 13, 19, 15), (230, 11, 9, 19, 15), (232, 8, 7, 19, 15), (234, 5, 4, 19, 15), (236, 3, 2, 18, 15), (238, 1, 1, 18, 15), (240, 0, 0, 18, 15), (242, 0, 0, 18, 15), (244, 0, 0, 18, 15), (246, 0, 0, 18, 15)] |
| PLAN-COMB-CLIP | 0.011 | <= 0.02 | PASS | largest share of lit px with R >= 254 and G < 100 (red past its brand R 230), f104-246, at f112: [(104, 0.0), (116, 0.0), (128, 0.0), (140, 0.0), (152, 0.0), (164, 0.0), (176, 0.0), (188, 0.0), (200, 0.0), (212, 0.0), (224, 0.0), (236, 0.001)] (PROPOSAL limit) |
| PLAN-ROLL-COVER | 0.9052 | >= 0.97 | FAIL | smallest lit share (luma > 40) of px within 0.4 px of a planned strand's centre during the roll f150-226, at f150: [(150, 0.9052), (156, 1.0), (162, 1.0), (168, 1.0), (174, 1.0), (180, 1.0), (186, 1.0), (192, 1.0), (198, 1.0), (204, 1.0), (210, 1.0), (216, 1.0), (222, 1.0)] (PROPOSAL limit) |
| PLAN-ROLL-STROBE | 0.367 | <= 0.4 | PASS | largest shift of the strands across themselves at the frame's corners per frame, in strand spacings (computed from camera A's track and the plan's roll, f150-226), at f161; [(151, np.float64(0.001)), (155, np.float64(0.125)), (159, np.float64(0.339)), (163, np.float64(0.357)), (167, np.float64(0.332)), (171, np.float64(0.305)), (175, np.float64(0.278)), (179, np.float64(0.24)), (183, np.float64(0.106)), (187, np.float64(0.004)), (191, np.float64(0.017)), (195, np.float64(0.144)), (199, np.float64(0.251)), (203, np.float64(0.278)), (207, np.float64(0.301)), (211, np.float64(0.321)), (215, np.float64(0.338)), (219, np.float64(0.272)), (223, np.float64(0.062))] (PROPOSAL limit) |
| PLAN-CAM-FLOW | 0 | == 0 | PASS | frames after camera A's peak speed (0.720 m/s at f119) where it speeds up again []; speed f103 0.547, f104 0.570, f246 0.050 m/s; largest change of acceleration 0.0037 m/s per f^2 at f104 |
| PLAN-HOLD | 2.2 | >= 2.2 | PASS | complete lock-up f325.2 -> exit f378 |

## Notes

- PLAN-BARS-BEHIND not run: v05 (V13) builds no bars. The strands are 300 m long and pass through the mark's depth; a depth clip in their shader hides every strand nearer than the mark's back face until the camera crosses it.
- PLAN-BAR-ONEBYONE not run on v10: the comb's strands go out in pairs, one on each side of the gold strand, by design (V36); PLAN-GATHER-ORDER measures the gather instead.
- PLAN-WINDOW-TEXTURE not run on v10: by f128 the M has become its strands (V36); there is no cut window or face left to compare.
- v10 checks: the comb's lines from this version's blocking_log: gold line through (-0.0131, 1.0499) at 54.97 deg, spacing 0.0621 m on the plane y -0.0045.
- PLAN-COMB-SWAP not run: no diag/swap_one/frames/f0104.png beside this version's frames.
- Not applicable to v10 (V36 builds no strand tunnel: STRAND_ON False), so not run: PLAN-STRAND-VP, -TURN, -ORDER, -CONT, -WHITE (v05 V13: the vanishing point, the turn and the settled wall of the tunnel), PLAN-WINDOW-DARK and PLAN-EMANATE-OUT/-ROOT/-HUE, PLAN-LAST-THIN/-EDGE, PLAN-GOLD-SAT (v06), PLAN-FLOW, PLAN-ROLL-CONT, PLAN-GATHER-STEP, PLAN-LONE-MOVE, PLAN-EXIT-LEN/-HUE, PLAN-SEAL-HALO (v07), PLAN-FACE-OUT, PLAN-VP-MONO, PLAN-GATHER-SPREAD, PLAN-SPARK-FADE, PLAN-LETTER-ORDER (v08), PLAN-BURST-OVERFACE/-CONT/-HUE-ORDER/-RISE, PLAN-RIM-OUT (v09). The v10 checks replace those that measured the strands (COMB-ANGLE/-EVEN/-ONLINE/-SEAM, GOLD-TRACE, GATHER-ORDER, CUT-MATCH, CAM-FLOW).
- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
