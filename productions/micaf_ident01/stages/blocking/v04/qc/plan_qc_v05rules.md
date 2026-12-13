# MICAF blocking: plan metrics

Subject: `stages/blocking/v04`  
Created: 2026-12-01T19:51:08  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.073 | <= 0.6 | PASS | worst frame f140 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 0.13 | <= 15 | PASS | mean luma f180 4.8 -> f181 4.9 |
| PLAN-READABLE | 56 | >= 31 | PASS | longest run f73-f128 (2.33 s) |
| PLAN-NEARCLIP | 0.0977 | > 0.005 | PASS | closest at f147 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 0 | <= 2 | PASS | flat colour-card frames []; near-black flat frames (one bar or black, not counted) [175, 176, 177, 178, 179, 180, 181, 182] |
| PLAN-TEAR-MAXSTEP | 0.426 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-31 [182, 181, 493, 712, 828, 846, 884, 914] |
| PLAN-ENTRY-STEP | 8.56 | <= 8 | FAIL | largest step f138->f139: 81.0 -> 89.6 (PROPOSAL limit) |
| PLAN-SPECTRUM-COVER | 0.558 | >= 0.5 | PASS | lit share (luma > 40) f148-158: min 0.35, max 0.76 (PROPOSAL limit) |
| PLAN-JOIN-BAR | 0.023 | <= 0.35 | PASS | lit share at f180 (must also be > 0: yes) (PROPOSAL limit) |
| PLAN-JOIN-MATCH | 0.971 | >= 0.6 | PASS | IoU of the lit masks f180/f181 (PROPOSAL limit) |
| PLAN-NOTCH-CENTROID | 0.00018 | <= 0.002 | PASS | screen drift of the notch centroid f1-146, frame widths (centroid x -0.0149, z 1.3452 m) |
| PLAN-FILL-GAP | 14 | >= 8 | PASS | 95 % filled: {'RedPillar': 229, 'OrangePillar': 233, 'Bridge': 247} (keystone last) |
| PLAN-KEY-CAM | 0.98 | >= 0.97 | PASS | camera B progress at f240, when the keystone's sweep starts |
| PLAN-SEAL | 0 | <= 0.5 | PASS | keystone light f244 1.30 -> seat f247 0.00 |
| PLAN-SAFE-B | 0 | == 0 | PASS | frames f220-f250 with part of the mark outside the 2.39:1 picture: [] |
| PLAN-STRIKE-GAP | 7 | <= 8 | PASS | HIT 1 f25, HIT 2 f32 (rule 6..8 f) |
| PLAN-SHRED-INSIDE | 1 | >= 0.99 | PASS | 340 strands; corners inside the mark's outline |
| PLAN-BARS-BEHIND | 0.0146 | > 0.0 | PASS | nearest bar y 0.0746 m, back face y 0.060 m (600 bars) |
| PLAN-CUT-LEAD | 0 | == 0 | PASS | frames f100-146 (of 46 with the cut's edge in frame) whose edge band median luma < the 95th percentile outside the cut: [] |
| PLAN-BAR-GREY | 0.028 | <= 0.05 | PASS | largest dim-grey share of lit px f156-178 (sat < 0.25, luma 40-170) at f167 |
| PLAN-BAR-ONEBYONE | 18 | <= 1 | FAIL | largest one-frame drop of lit components f167-179 at f172->f173; counts [9, 10, 9, 9, 9, 9, 25, 7, 7, 6, 12, 5, 10, 2] |
| PLAN-CUT-ORDER | 2 | >= 0 | PASS | shot B's cut first lit f249; keystone seated (95 %) f247 |
| PLAN-CUT-GREY-B | 0 | <= 2 | PASS | frames f236-256 where the cut reads as a grey plane: [] |
| PLAN-EXIT-ONE | 1 | <= 1 | PASS | lit components (luma > 60) f347-360: [(347, 1), (348, 1), (349, 1), (350, 1), (351, 1)] |
| PLAN-EXIT-T1 | 0.3 | <= 3.0 | PASS | last lit frame f351: lit centroid (141.5, 88.0) px vs T1 (141.8, 88.1) |
| PLAN-EXIT-BLACK | 9 | >= 8 | PASS | black frames (max code <= 2) at the end: f352-f360 |
| PLAN-CAMB-START | 0.114 | >= 0.1 | PASS | camera B progress at f193 (12 f after the cut) |
| PLAN-FACE-SAT | 6 | == 0 | FAIL | frames f44-80 / f337-350 whose block pixels (value >= 40) have median saturation < 0.6: [(44, 0.35), (45, 0.42), (46, 0.59), (344, 0.47), (348, 0.18), (349, 0.2)] |
| PLAN-GLINT-SEEN | 41 | >= 12 | PASS | frames f290-334 with >= 60 px changed by > 20 levels vs f286: [290, 291, 292, 293, 294, 295]... |
| PLAN-WINDOW-TEXTURE | 0.82 | >= 2.0 | FAIL | smallest ratio (luma spread inside the cut / on the faces) f128-144 at f144; [(128, 1.29), (129, 1.18), (130, 1.15), (131, 1.11), (132, 1.08), (133, 1.04), (134, 0.97), (135, 0.97), (136, 0.95), (137, 0.94), (138, 0.92), (139, 0.91), (140, 0.92), (141, 0.9), (142, 0.88), (143, 0.88), (144, 0.82)] |
| PLAN-CUT-GREY-A | 3 | <= 1 | FAIL | frames f116-130 whose cut interior has >= 100 neutral px (sat < 0.25) at median luma 40-200: [(123, 191, 563), (124, 139, 454), (125, 88, 428)] |
| PLAN-EXIT-EVENTS | 3 | >= 4 | FAIL | shortest exit event: hairline back; all (frames): {'Bridge wipe': 4, 'pillar wipe': 6, 'type out': 10, 'lower cut out': 5, 'upper cut closes': 5, 'hairline back': 3, 'last spark': 3} |
| PLAN-EXIT-SPARK | 0 | >= 2 | FAIL | frames from f351 (hairline gone) with the last spark >= 6 px at luma >= 200: [] |
| PLAN-LONE-BAR | 1 | >= 4 | FAIL | frames f170-180 with exactly one bar (components after a 1 px dilation): [180] |
| PLAN-GLINT-SPILL | 742 | <= 30 | FAIL | largest count of px changed by > 20 outside the block's box, f290-334, at f294; frames over 30: [(290, 124), (291, 533), (292, 723), (293, 696), (294, 742), (295, 677), (296, 543), (297, 474)] |
| PLAN-BAR-RED-SAT | 0.729 | >= 0.8 | FAIL | median saturation of red-hued lit px (hue < 20 deg), f146-150: [(146, 0.729), (147, 0.737), (148, 0.752), (149, 0.765), (150, 0.773)] |
| PLAN-HOLD | 2.22 | >= 2.2 | PASS | complete lock-up f283.6 -> exit f337 |

## Notes

- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
