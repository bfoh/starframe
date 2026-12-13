# MICAF blocking: plan metrics

Subject: `stages/blocking/v02`  
Created: 2026-11-30T21:19:01  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.064 | <= 0.6 | PASS | worst frame f201 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 5.24 | <= 15 | PASS | mean luma f180 58.3 -> f181 53.1 |
| PLAN-JOIN-COVER-F180 | 1 | >= 0.95 | PASS | median colour [133, 39, 21] |
| PLAN-JOIN-COVER-F181 | 1 | >= 0.95 | PASS | median colour [131, 33, 19] |
| PLAN-READABLE | 63 | >= 31 | PASS | longest run f69-f131 (2.62 s) |
| PLAN-NEARCLIP | 0.0215 | > 0.005 | PASS | closest at f148 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 2 | <= 2 | PASS | flat frames [180, 181] |
| PLAN-TEAR-MAXSTEP | 0.489 | <= 0.6 | PASS | largest step at f25->f26; bright px f24-32 [181, 183, 494, 703, 808, 789, 813, 816, 817] |
| PLAN-KEYSTONE-GAP | 25 | >= 8 | PASS | seated (<= 1 mm): {'RedPillar': 216, 'OrangePillar': 220, 'Bridge': 245} |
| PLAN-KEYSTONE-SCREEN | 0.1168 | >= 0.02 | PASS | f220-f245, Bridge centre vs its seated position under camera B |
| PLAN-BLADES-BEHIND | 0.1098 | > 0.0 | PASS | nearest blade vertex y 0.1698 m, back face y 0.060 m, matte y 0.063 m |
| PLAN-HOLD | 2.43 | >= 2.2 | PASS | complete lock-up f283.6 -> exit f342 |

## Notes

- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
