# MICAF blocking: plan metrics

Subject: `stages/blocking/v01`  
Created: 2026-11-30T21:19:04  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| PLAN-WHITE-SHARE | 0.567 | <= 0.6 | PASS | worst frame f141 |
| PLAN-BLACK-FIRST | 0 | == 0 | PASS | largest code value on f1 |
| PLAN-BLACK-LAST | 0 | == 0 | PASS | largest code value on f360 |
| PLAN-JOIN-LUMA | 1.78 | <= 15 | PASS | mean luma f180 57.1 -> f181 55.3 |
| PLAN-JOIN-COVER-F180 | 1 | >= 0.95 | PASS | median colour [135, 37, 21] |
| PLAN-JOIN-COVER-F181 | 1 | >= 0.95 | PASS | median colour [131, 36, 20] |
| PLAN-READABLE | 63 | >= 31 | PASS | longest run f69-f131 (2.62 s) |
| PLAN-NEARCLIP | 0.0215 | > 0.005 | PASS | closest at f148 (clip_start 0.005 m) |
| PLAN-PIVOT-DRIFT-A | 0 | <= 0.002 | PASS | Focus screen drift, frame widths |
| PLAN-PIVOT-DRIFT-B | 0 | <= 0.002 | PASS | T1 screen drift, frame widths |
| PLAN-JOIN-FLAT | 10 | <= 2 | FAIL | flat frames [176, 177, 178, 179, 180, 181, 182, 183, 184, 185] |
| PLAN-TEAR-MAXSTEP | 0.805 | <= 0.6 | FAIL | largest step at f24->f25; bright px f24-32 [188, 752, 782, 818, 825, 824, 846, 865, 889] |
| PLAN-KEYSTONE-GAP | 16 | >= 8 | PASS | seated (<= 1 mm): {'RedPillar': 223, 'OrangePillar': 226, 'Bridge': 242} |
| PLAN-KEYSTONE-SCREEN | 0.0004 | >= 0.02 | FAIL | f226-f242, Bridge centre vs its seated position under camera B |
| PLAN-HOLD | 2.43 | >= 2.2 | PASS | complete lock-up f283.6 -> exit f342 |

## Notes

- PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level (FACE_A), not by pixels; the strike glare also lifts the faces on screen.
- PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that clips a blade, never the mark.
