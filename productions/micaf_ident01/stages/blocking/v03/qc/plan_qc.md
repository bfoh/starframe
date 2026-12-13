# MICAF blocking: plan metrics

Subject: `stages/blocking/v03`  
Created: 2026-11-30T22:06:08  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.063 | <= 0.6 | PASS | worst frame f131 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 0.14 | <= 15 | PASS | mean luma f180 4.8 -> f181 4.9 |
| PLAN-READABLE | 60 | >= 31 | PASS | longest run f69-f128 (2.50 s) |
| PLAN-NEARCLIP | 0.0977 | > 0.005 | PASS | closest at f147 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 0 | <= 2 | PASS | flat colour-card frames []; near-black flat frames (one bar or black, not counted) [174, 175, 176, 177, 178, 179, 180, 181, 182] |
| PLAN-TEAR-MAXSTEP | 0.418 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-31 [182, 182, 492, 712, 830, 855, 894, 923] |
| PLAN-ENTRY-STEP | 9.63 | <= 8 | FAIL | largest step f138->f139: 80.8 -> 90.4 (PROPOSAL limit) |
| PLAN-SPECTRUM-COVER | 0.554 | >= 0.5 | PASS | lit share (luma > 40) f148-158: min 0.37, max 0.79 (PROPOSAL limit) |
| PLAN-JOIN-BAR | 0.023 | <= 0.35 | PASS | lit share at f180 (must also be > 0: yes) (PROPOSAL limit) |
| PLAN-JOIN-MATCH | 0.971 | >= 0.6 | PASS | IoU of the lit masks f180/f181 (PROPOSAL limit) |
| PLAN-NOTCH-CENTROID | 0.00018 | <= 0.002 | PASS | screen drift of the notch centroid f1-146, frame widths (centroid x -0.0149, z 1.3452 m) |
| PLAN-FILL-GAP | 14 | >= 8 | PASS | 95 % filled: {'RedPillar': 229, 'OrangePillar': 233, 'Bridge': 247} (keystone last) |
| PLAN-KEY-CAM | 0.976 | >= 0.97 | PASS | camera B progress at f240, when the keystone's sweep starts |
| PLAN-SEAL | 0 | <= 0.5 | PASS | keystone light f244 1.30 -> seat f247 0.00 |
| PLAN-SAFE-B | 0 | == 0 | PASS | frames f220-f250 with part of the mark outside the 2.39:1 picture: [] |
| PLAN-STRIKE-GAP | 7 | <= 8 | PASS | HIT 1 f25, HIT 2 f32 (rule 6..8 f) |
| PLAN-SHRED-INSIDE | 1 | >= 0.99 | PASS | 340 strands; corners inside the mark's outline |
| PLAN-BARS-BEHIND | 0.0149 | > 0.0 | PASS | nearest bar y 0.0749 m, back face y 0.060 m (420 bars) |
| PLAN-HOLD | 2.43 | >= 2.2 | PASS | complete lock-up f283.6 -> exit f342 |

## Notes

- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
