# MICAF blocking: plan metrics

Subject: `stages/blocking/v06`  
Created: 2026-12-02T01:19:20  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.051 | <= 0.6 | PASS | worst frame f147 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 2.5 | <= 15 | PASS | mean luma f198 2.4 -> f199 4.9 |
| PLAN-READABLE | 56 | >= 31 | PASS | longest run f73-f128 (2.33 s) |
| PLAN-NEARCLIP | 0.0977 | > 0.005 | PASS | closest at f147 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 0 | <= 2 | PASS | flat colour-card frames []; near-black flat frames (one bar or black, not counted) [195, 196] |
| PLAN-TEAR-MAXSTEP | 0.412 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-31 [185, 184, 488, 712, 829, 845, 887, 922] |
| PLAN-ENTRY-STEP | 7.8 | <= 8 | PASS | largest step f128->f129: 55.8 -> 63.6 (PROPOSAL limit) |
| PLAN-SPECTRUM-COVER | 0.628 | >= 0.5 | PASS | lit share (luma > 40) f148-158: min 0.50, max 0.71 (PROPOSAL limit) |
| PLAN-JOIN-BAR | 0.013 | <= 0.35 | PASS | lit share at f198 (must also be > 0: yes) (PROPOSAL limit) |
| PLAN-JOIN-MATCH | 0.792 | >= 0.6 | PASS | IoU of the lit masks f198/f199 (PROPOSAL limit) |
| PLAN-NOTCH-CENTROID | 0.00018 | <= 0.002 | PASS | screen drift of the notch centroid f1-146, frame widths (centroid x -0.0149, z 1.3452 m) |
| PLAN-FILL-GAP | 12 | >= 8 | PASS | 95 % filled: {'RedPillar': 233, 'OrangePillar': 235, 'Bridge': 247} (keystone last) |
| PLAN-KEY-CAM | 0.98 | >= 0.97 | PASS | camera B progress at f240, when the keystone's sweep starts |
| PLAN-SEAL | 0 | <= 0.5 | PASS | keystone light f244 1.30 -> seat f247 0.00 |
| PLAN-SAFE-B | 0 | == 0 | PASS | frames f226-f247 with part of the mark outside the 2.39:1 picture: [] |
| PLAN-STRIKE-GAP | 7 | <= 8 | PASS | HIT 1 f25, HIT 2 f32 (rule 6..8 f) |
| PLAN-SHRED-INSIDE | 1 | >= 0.99 | PASS | 340 strands; corners inside the mark's outline |
| PLAN-CUT-LEAD | 2 | == 0 | FAIL | frames f100-146 (of 46 with the cut's edge in frame) whose edge band median luma < the 95th percentile outside the cut: [(144, 180, 206), (145, 116, 209)] |
| PLAN-BAR-GREY | 0.001 | <= 0.05 | PASS | largest dim-grey share of lit px f148-197 (sat < 0.25, luma 40-170) at f194 |
| PLAN-BAR-ONEBYONE | 63 | <= 1 | FAIL | largest one-frame drop of lit components f189-198 at f194->f195; counts [39, 37, 42, 74, 15, 120, 64, 1, 1, 1, 1] |
| PLAN-CUT-ORDER | 2 | >= 0 | PASS | shot B's cut first lit f249; keystone seated (95 %) f247 |
| PLAN-CUT-GREY-B | 0 | <= 2 | PASS | frames f236-256 where the cut reads as a grey plane: [] |
| PLAN-EXIT-ONE | 2 | <= 1 | FAIL | lit components (luma > 60) f343-360: [(343, 1), (344, 2), (345, 1), (346, 1), (347, 1), (348, 1), (349, 1), (350, 1), (351, 1), (352, 1)] |
| PLAN-EXIT-T1 | 0.8 | <= 3.0 | PASS | last lit frame f352: lit centroid (141.5, 87.4) px vs T1 (141.8, 88.1) |
| PLAN-EXIT-BLACK | 8 | >= 8 | PASS | black frames (max code <= 2) at the end: f353-f360 |
| PLAN-CAMB-START | 0.196 | >= 0.1 | PASS | camera B progress at f211 (12 f after the cut) |
| PLAN-FACE-SAT | 3 | == 0 | FAIL | frames f44-80 / f330-343 whose block pixels (value >= 40) have median saturation < 0.6: [(44, 0.35), (45, 0.42), (46, 0.59)] |
| PLAN-GLINT-SEEN | 24 | >= 12 | PASS | frames f283-318 with >= 60 px changed by > 20 levels vs f279: [286, 287, 288, 289, 290, 291]... |
| PLAN-WINDOW-TEXTURE | 0.65 | >= 2.0 | FAIL | smallest ratio (luma spread inside the cut / on the faces) f128-144 at f139; [(128, 1.15), (129, 0.82), (130, 0.9), (131, 0.85), (132, 0.87), (133, 1.02), (134, 0.77), (135, 0.85), (136, 0.81), (137, 0.79), (138, 0.7), (139, 0.65), (140, 0.9), (141, 1.23), (142, 1.63), (143, 1.51), (144, 1.26)] |
| PLAN-CUT-GREY-A | 0 | <= 1 | PASS | frames f98-112 whose cut interior has >= 100 neutral px (sat < 0.25) at median luma 40-200: [] |
| PLAN-EXIT-EVENTS | 4 | >= 4 | PASS | shortest exit event: hairline back; all (frames): {'Bridge wipe': 5, 'pillar wipe': 7, 'type out': 10, 'lower cut out': 5, 'upper cut closes': 5, 'hairline back': 4, 'last spark': 4} |
| PLAN-EXIT-SPARK | 3 | >= 2 | PASS | frames from f350 (hairline gone) with the last spark >= 6 px at luma >= 200: [(350, 22), (351, 22), (352, 22)] |
| PLAN-LONE-BAR | 4 | >= 4 | PASS | frames f188-198 with exactly one bar (components after a 1 px dilation): [195, 196, 197, 198] |
| PLAN-GLINT-SPILL | 195 | <= 30 | FAIL | largest count of px changed by > 20 outside the block's box, f283-318, at f290; frames over 30: [(287, 76), (288, 117), (289, 163), (290, 195), (291, 182), (292, 107), (293, 47), (314, 37)] |
| PLAN-BAR-RED-SAT | 0.807 | >= 0.8 | PASS | median saturation of red-hued lit px (hue < 20 deg), f180-189: [(180, 0.808), (181, 0.808), (182, 0.808), (183, 0.807), (184, 0.808), (185, 0.813), (186, 0.82), (187, 0.824), (188, 0.827), (189, 0.835)] |
| PLAN-STRAND-VP | 18 | >= 10 | PASS | frames f146-172 with the measured VP inside the picture: f146-163 (0.75 s; plan 63 f f100-162; NF_01 1.12 s). Measured minus planned VP: median 0.8 px, max 19.8 px |
| PLAN-STRAND-TURN | 0.6 | <= 3.0 | PASS | rms of measured minus planned strand angle f173-189 (deg, measured/plan): f173 9.0/9.8, f177 25.4/26.2, f181 38.5/38.6, f185 47.8/47.3, f189 53.2/52.5 |
| PLAN-STRAND-ORDER | 0.911 | >= 0.6 | PASS | |Spearman| of hue against the across position, lit saturated px, f180-188: min 0.91, median 0.92 (NF_01 0.67-0.84) |
| PLAN-STRAND-CONT | 1 | >= 0.85 | PASS | share of lit px (luma > 40) in shapes running border to border, median over f180-188: range 1.000-1.000 (same metric on NF_01's wall: 0.93-0.998, median 0.985) |
| PLAN-STRAND-WHITE | 0 | <= 0.03 | PASS | largest near-white share of lit px (saturation < 0.25 and max channel > 200; NF_01's definition, NF_01 wall <= 0.008), f146-198, at f162 |
| PLAN-WINDOW-DARK | 0.74 | >= 0.4 | PASS | median share of px with luma < 20 inside the upper cut (eroded 2 px), f108-135: [(108, 0.65), (111, 0.68), (114, 0.71), (117, 0.69), (120, 0.72), (123, 0.73), (126, 0.78), (129, 0.8), (132, 0.82), (135, 0.84)] (v05 report: 0.00 on every frame f104-144) |
| PLAN-EMANATE-OUT | 0.1311 | >= 0.005 | PASS | median share of the frame lit (luma > 40, sat > 0.3) OUTSIDE the M's silhouette (outline + cut, dilated 2 px), f118-135: [(118, 0.0233), (121, 0.0471), (124, 0.0769), (127, 0.1478), (130, 0.2315), (133, 0.2052)] (PROPOSAL limit) |
| PLAN-EMANATE-ROOT | 1 | >= 0.9 | PASS | smallest share of that outside light in shapes that touch the M (8-connected, luma > 40), frames with >= 30 outside px: [(118, 1.0), (121, 1.0), (124, 1.0), (127, 1.0), (130, 1.0), (133, 1.0)] |
| PLAN-EMANATE-HUE | -28.6 | <= -5.0 | PASS | median hue (deg, red 0, orange ~25) of the outside light left of the vanishing point minus right of it: [(118, -25.6), (121, -26.9), (124, -28.2), (127, -28.5), (130, -29.4), (133, -30.7)] (negative = redder on the left, like the faces) |
| PLAN-LAST-THIN | 1 | <= 1.5 | PASS | widest median width of the last strand f195-198 [(195, 3.75), (196, 3.5), (197, 3.25), (198, 3.5)] px over the wall's median 3.75 px (f180-188, 1423 runs; perpendicular profiles, luma > 40) |
| PLAN-LAST-EDGE | 2 | >= 2 | PASS | picture borders touched by the largest lit shape, f195-198: [(195, 2), (196, 2), (197, 2), (198, 2)] |
| PLAN-GOLD-SAT | 0.678 | >= 0.6 | PASS | median saturation of gold-hued lit px (hue 30-55 deg), f150-158 (frame, sat, px): [(150, 0.651, 7030), (152, 0.668, 6030), (154, 0.678, 3771), (156, 0.69, 2266), (158, 0.684, 903)] (PROPOSAL limit) |
| PLAN-FLOW | 1.4 | >= 5.0 | FAIL | smallest mean |dY| (luma, whole frame) f138-165 at f146; every 3rd frame: [(138, 13.2), (141, 16.4), (144, 15.8), (147, 19.8), (150, 62.5), (153, 55.8), (156, 51.0), (159, 39.8), (162, 35.3), (165, 46.3)] (PROPOSAL limit) |
| PLAN-ROLL-CONT | 0.15 | >= 0.5 | FAIL | smallest angular speed between the turn's peak (f166, 6.47 deg/f) and the next peak (f172, 5.16 deg/f) over the smaller peak; 1.0 = no dip. Speeds (deg/f): f163 1.5, f164 0.67, f165 2.99, f166 6.47, f167 1.9, f168 1.63, f169 1.47, f170 1.0, f171 0.79, f172 5.16, f173 4.75, f174 4.37, f175 4.17, f176 4.02, f177 3.79, f178 3.64, f179 3.37 |
| PLAN-GATHER-STEP | 0.8 | <= 0.5 | FAIL | largest one-frame drop of the lit px (luma > 40) f184-198, at f194 -> f195; lit px: [28481, 27656, 26641, 23751, 22065, 21206, 16265, 13951, 10422, 6883, 3448, 680, 697, 712, 732] (PROPOSAL limit) |
| PLAN-LONE-MOVE | 0.5 | >= 1.0 | FAIL | smallest mean |dY| f195-198 (at f198): [(195, 5.04), (196, 0.64), (197, 0.56), (198, 0.5)]; the lit line's luma-weighted offset along its normal (px) [(194, -6.66), (195, -16.85), (196, -17.11), (197, -17.36), (198, -17.6)], moves [-10.19, -0.26, -0.25, -0.24] px/f (PROPOSAL limit) |
| PLAN-EXIT-LEN | 11 | <= 2 | FAIL | largest one-frame growth (px) of the longest bright shape (luma > 200, principal extent), f338-352, at f346; lengths [(338, 49), (339, 49), (340, 45), (341, 47), (342, 42), (343, 43), (344, 31), (345, 35), (346, 46), (347, 38), (348, 24), (349, 5), (350, 7), (351, 7), (352, 7)] |
| PLAN-EXIT-HUE | 7 | <= 0.0 | FAIL | largest per-frame median of G - R over the glow px (luma 20-100, frames with >= 50), f340-352, at f346: [(340, 0.0), (341, 1.0), (342, 1.0), (343, 1.0), (344, 0.0), (345, 3.5), (346, 7.0), (347, 4.0), (348, 3.0), (349, -4.0), (350, -2.0), (351, -2.0), (352, -2.0)] (> 0: greener than red) |
| PLAN-SEAL-HALO | 877 | <= 100 | FAIL | largest count of px with luma > 20 outside the lock-up (lit at f325, dilated 2 px), f246-254, at f250: [(246, 0), (247, 0), (248, 423), (249, 621), (250, 877), (251, 545), (252, 20), (253, 0), (254, 0)] (PROPOSAL limit) |
| PLAN-HOLD | 2.2 | >= 2.2 | PASS | complete lock-up f277.2 -> exit f330 |

## Notes

- PLAN-BARS-BEHIND not run: v05 (V13) builds no bars. The strands are 300 m long and pass through the mark's depth; a depth clip in their shader hides every strand nearer than the mark's back face until the camera crosses it.
- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
