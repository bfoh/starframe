# Outline clean-up (straight edges straightened, curves smoothed)

Subject: `brand/trace/micaf_full.json`  
Created: 2026-11-30T20:01:04  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9967 | >= 0.99 | PASS | the cleaned outline must still reproduce the source mask |
| TRACE-BOUNDARY-P95-PX | 0.5 | <= 1.0 | PASS | 95 % within 1 source pixel |
| CLEAN-MAX-MOVE-PX | 0.931 | <= 1.5 | PASS | largest move from the original trace, source px (noise removal, not redesign) |

## Notes

- 73 straight runs, 19 curved runs, 90 corners; vertices 1409 -> 811
