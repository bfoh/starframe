# Logo pipeline summary

Source logo: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`

## 1. Trace fidelity

`PASS 11 glyphs /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/logo.json`

# Logo trace fidelity (trace rasterised back vs source mask)

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/test_logo.png`  
Created: 2026-11-20T18:50:39  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| TRACE-IOU | 0.9905 | >= 0.99 | PASS | the trace must reproduce its own source |
| TRACE-BOUNDARY-P95-PX | 1 | <= 1.0 | PASS | 95 % of the outline within 1 source pixel |

## Notes

- 11 glyph groups, 5 holes, 652 vertices; image 1600x900 (upscale 1)


## 2-3. Final-frame silhouette by lens (front plane matched to the logo)

Plain extrusion vs ray-aligned extrusion (back faces scaled onto the lock-up camera's view rays, aligned for 85 mm).

| Geometry | Camera | IoU | boundary p95 (% height) | precision | recall | result |
|---|---|---|---|---|---|---|
| plain | ortho | 0.99241 | 0.0 | 0.99384 | 0.99856 | PASS |
| plain | 300mm | 0.96675 | 0.588 | 0.96791 | 0.99876 | FAIL |
| plain | 135mm | 0.94 | 0.832 | 0.9411 | 0.99876 | FAIL |
| plain | 85mm | 0.90933 | 1.176 | 0.91035 | 0.99876 | FAIL |
| plain | 50mm | 0.86572 | 2.121 | 0.86681 | 0.99856 | FAIL |
| ray-aligned | ortho | 0.90081 | 1.315 | 0.90119 | 0.99954 | FAIL |
| ray-aligned | 300mm | 0.92569 | 1.176 | 0.92599 | 0.99964 | FAIL |
| ray-aligned | 135mm | 0.95865 | 0.588 | 0.95898 | 0.99964 | FAIL |
| ray-aligned | 85mm | 0.99236 | 0.0 | 0.99379 | 0.99856 | PASS |
| ray-aligned | 50mm | 0.93501 | 0.832 | 0.9361 | 0.99876 | FAIL |

A plain extrusion only matches in orthographic. Ray-aligned geometry matches at the lens it was aligned for; at other lenses it is no better than plain, so re-align whenever the lock-up camera changes.


## 4. Wordmark assembly

Motion QC: `PASS /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/assembly/qc_motion.md`

Final frame of the animation vs logo: `PASS IoU 0.9924 /Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/studio-identity-typography/logo_pipeline/assembly/qc_silhouette.md`
