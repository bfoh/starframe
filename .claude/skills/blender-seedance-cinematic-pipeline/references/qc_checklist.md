# QC checklist: Blender proof vs generated footage (the Director's Phase 8)

Keep the two halves apart: **measured** results go into gates.json with `gate.py record-qc`. **Judged** results are
critic notes (`record-critic`) or the Director's words. A measured PASS never stands in for a judgement.

## Measured (tool, check ID, rule)
| # | Director's item | Tool | Check | Rule |
|---|---|---|---|---|
| 1 | Camera-path consistency | hybrid_qc.py | HQ-CAMERA | p95 per-frame set-shift difference ≤ 0.30 %W (WARN ≤ 0.60) |
| 1 | (the Blender path itself) | camera_qc.py | CAM-* | no kicks, eased ends, roll as planned |
| 4 | Geometry and logo fidelity | hybrid_qc.py | HQ-IDENTITY, HQ-IDENTITY-TONE | outline drift, worst per-frame p95 ≤ 0.5 px (WARN ≤ 1.0); tone ≤ 0.08 |
| 4 | (after composite) | composite_identity.py | COMP-IDENTITY-EXACT | 0 difference in the identity core |
| 4 | (Blender lock-up) | silhouette_compare.py | SIL-IOU | ≥ 0.98 against the authoritative wordmark |
| 5 | Motion continuity | hybrid_qc.py, video_motion.py | HQ-LENGTH, VID-PAN-KICK | ≤ 0.4 s length difference; no pan kicks |
| 6 | Flicker and temporal artefacts | hybrid_qc.py | HQ-FLICKER | ≤ 3x the Blender proof's second difference + 0.004 |
| 7 | Lighting continuity | hybrid_qc.py | HQ-LIGHT-CONT | identity-region luma curves correlate ≥ 0.80 |
| — | Delivery media | media_inspect.py | MEDIA-* | size, fps, frame count, pixel format |

## Judged at normal speed (review_pack, zero-context critics, the Director)
| # | Director's item | Question |
|---|---|---|
| 2 | Framing and composition | Does each frame still compose as the keyframes did? Are the margins and the lock-up centred? |
| 3 | Character and object consistency | Do the non-identity objects (set, props) stay the same objects throughout? |
| 8 | Physical plausibility | Do light, reflections, contact and atmosphere behave physically? Nothing melts, breathes or slides |
| 9 | Storytelling clarity | Is the beat still readable: what is seen first, what is recognised, when? |
| 10 | Actual aesthetic improvement | Side by side with the Blender proof at normal speed: is it better **in motion**? |

**Reject** a result that looks more impressive as stills but is less coherent in motion. Watch `qc/*_sbs.mp4` and
`review.mp4` at 100 % speed before any still.

## Order
1. hybrid_qc
2. composite
3. hybrid_qc on the composite (identity must PASS)
4. review_pack with `--compare` against the Blender proof
5. critics
6. DIRECTOR_REVIEW.md
7. The Director decides.
