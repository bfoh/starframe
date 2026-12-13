# Hybrid QC: generated vs Blender proof

Result: **FAIL** (measured; not an artistic judgement, not approval)

| Check | Result | Value | Rule |
|---|---|---|---|
| HQ-LENGTH | PASS | {'blender': 120, 'generated': 120, 'diff_s': 0.0} | |diff| <= 0.4 s |
| HQ-CAMERA | PASS | {'p95_pctW_per_frame': 0.011, 'max': 0.027, 'worst_frame': 31} | p95 <= 0.30 %W/frame (WARN <= 0.60) |
| HQ-IDENTITY-IOU | PASS | {'min_ratio': np.float64(0.9896), 'median_ratio': 0.9976, 'worst_frame': 39, 'frames_measured': 120} | information only: min Otsu-IoU ratio >= 0.93 (insensitive to < 3 px drift) |
| HQ-IDENTITY | FAIL | {'worst_frame_p95_px': 4.646, 'worst_frame': 62, 'median_frame_p95_px': 2.842, 'frames_measured': 120, 'tiles_median': 139} | identity outline drift, worst per-frame p95 <= 0.5 px (WARN <= 1.0) |
| HQ-IDENTITY-TONE | WARN | 0.084 | mean |luma diff| inside the eroded identity mask <= 0.08 |
| HQ-FLICKER | PASS | {'id': {'blender': 0.00464, 'generated': 0.00465}, 'env': {'blender': 0.00331, 'generated': 0.00333}} | generated p99 |d2 mean luma| <= 3x Blender + 0.004, per region |
| HQ-LIGHT-CONT | PASS | 0.998 | identity-region luma curves correlate >= 0.80 (skipped when either is constant) |

## NOT MEASURED: judge at normal speed (Director, zero-context critics)
- 2 Framing and composition
- 3 Character and object consistency beyond the identity mask
- 8 Physical plausibility
- 9 Storytelling clarity
- 10 Actual aesthetic improvement over the Blender proof
- Reject a result that looks better as stills but is less coherent in motion.
