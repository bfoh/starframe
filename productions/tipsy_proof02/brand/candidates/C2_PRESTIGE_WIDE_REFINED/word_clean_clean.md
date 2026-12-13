# Outline clean-up (straight edges straightened, curves smoothed)

Subject: `brand/candidates/C2_PRESTIGE_WIDE_REFINED/word.json`  
Created: 2026-11-21T22:58:30  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9991 | >= 0.99 | PASS | the cleaned outline must still reproduce the source mask |
| TRACE-BOUNDARY-P95-PX | 1 | <= 1.0 | PASS | 95 % within 1 source pixel |
| CLEAN-MAX-MOVE-PX | 0.435 | <= 1.5 | PASS | largest move from the original trace, source px (noise removal, not redesign) |

## Notes

- 25 straight runs, 3 curved runs, 27 corners; vertices 361 -> 413
