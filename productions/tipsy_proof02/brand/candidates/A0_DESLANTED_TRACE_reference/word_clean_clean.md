# Outline clean-up (straight edges straightened, curves smoothed)

Subject: `brand/candidates/A0_DESLANTED_TRACE_reference/word.json`  
Created: 2026-11-21T22:57:38  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9982 | >= 0.99 | PASS | the cleaned outline must still reproduce the source mask |
| TRACE-BOUNDARY-P95-PX | 1 | <= 1.0 | PASS | 95 % within 1 source pixel |
| CLEAN-MAX-MOVE-PX | 0.738 | <= 1.5 | PASS | largest move from the original trace, source px (noise removal, not redesign) |

## Notes

- 27 straight runs, 4 curved runs, 31 corners; vertices 376 -> 389
