# MC-A: The Sculptural Discovery (WB_01 masterclass), v2

**Status: submitted for the Director's review. NOT approved.** Nothing here is final, and no AI critic note is approval.

Original geometry only: a lathe-turned stepped bronze medallion (generic form, no brand geometry).
- Built by `../scripts/academy_mc.py --mc A`.
- 6.0 s, 144 frames, 24 fps.

## 1. Reference principle
| Card | Evidence |
|---|---|
| TC-03 abstract first, whole later | WB: macro bevels with no complete letterform 4.75–5.75 s; whole mark ≤ 8.04 s (MEASURED/OBSERVED) |
| TC-04 bevels that carry travelling glints | DOCUMENTED: "add subtle bevels … ensure that the shield caught beautiful reflections and glints as it moved" |
| TC-08 a light change as the reveal | WB warm ratio R/B 1.47 → 3.92 → 0.69 (MEASURED) |
| TC-12 look-dev on black first | DOCUMENTED: turntables, bevel studies |

Not taken: gold, the shield, any WB sequence, sky or reflection-of-place device.

## 2. Shot plan (DESIGN, from `renders/motion_eevee_v2/plan.json`)
| Frames | Beat |
|---|---|
| 1–30 | edges only: riser arcs glint, treads dark |
| 30–96 | the light turns in: lathe rings and treads appear, the camera pulls out of the close view |
| 96–132 | the fill opens the whole form; three-quarter view |
| 133–144 | hold |

- **Camera:** 40 mm constant. Min-jerk over frames 1–132 along a Bézier, from 1.8 m off the terraces to 16.3 m at 40° azimuth.
- **Light:**
  - a 0.5 × 8 m strip turning +1.5° → +50° off the rim plane (min-jerk, frames 1–120), so the terraces light from the
    outside in;
  - a cool rim;
  - a 6 × 4 m fill from front-right-above fading in over frames 96–136.

## 3. Editable Blender scene
- `scene/MC_A.blend` (Blender 3.6.23; EEVEE settings saved).
- Rebuild from `../scripts/academy_mc.py --mc A` (all parameters via `--opt`).

## 4. Normal-speed motion proof
| File | What |
|---|---|
| `review/v2/review.mp4` | EEVEE 480x270, every frame, 24 fps |
| `review/v2/compare.mp4` | v1 \| v2 side by side |
| `review/v2/strips/` | every frame |
| `renders/lookdev_v2/f0036, f0072, f0144.png` | Cycles CPU look-dev, 960x540, 96 spp |

## 5. Camera-path evidence (MEASURED; `qc/track_v2_camera_qc.md`, `qc/camera_v2_path.png`, `qc/camera_v2_speed.png`)
- **Kicks:** CAM-ACCEL/STEP/JERK/ANG-KICK none.
- **Roll and ease:** roll 0.00001°; starts and ends at rest (0.015 % and 0 % of peak speed).
- **CAM-CROSSING 5.17 s: WARN** (RED 7 s rule of thumb, rotation only).
- **Pixel pan:** peak 30.2 %W/s, **WARN** (`qc/video_motion_v2.md`), with VID-PAN-KICK estimates at frames 35, 56 and 69.
  The pull-back from 1.8 m is fast relative to the near surface: judge at normal speed.
- **Subject off-frame:** SUBJ-IN-FRAME and SUBJ-IN-SAFE FAIL for frames 1–44. The medallion's centre is outside the frame
  during the planned close opening (TC-03). This is by design, and recorded as measured.

## 6. Lighting analysis (MEASURED; `qc/measure_v2/`, `qc/light_lookdev_v2_*.md`)
- **Outside-in reveal confirmed:**
  - The radius of the innermost lit pixels, back-projected onto the face, falls 3.16 m (frame 1) → 3.12 (12) → 2.29
    (24) → 1.59 (36) → 0.79 (48) → 0.69 m (60).
  - Medallion lit share (luma > 0.10): 21 % at the end; ≥ 90 % of its final value from frame 115.
- **light_qc on the Cycles stills:**

  | Frame | Highlights (3–40 %) | Form range (≥ 0.35) | Separation (≥ 0.12) | Clip |
  |---|---|---|---|---|
  | 36 | 1.1 % FAIL | 0.26 FAIL | 0.08 FAIL | pass |
  | 72 | 3.5 % pass | 0.48 pass | 0.107 FAIL | pass |
  | 144 | 8.2 % pass | 0.61 pass | 0.118 FAIL | pass |

  - Frame 36 is the deliberately dark mid-reveal.
  - The hero's separation from the black surround is just under the floor.
- **EEVEE vs Cycles:** the EEVEE proof shows only 1.7 % highlights on the hero, against Cycles' 8.2 %. The EEVEE preview
  undersells the metal; judge material from the Cycles stills.
- **Warm ratio inside the medallion:** R/B 3.42 → 2.69 (a bronze key cooled by the rim and fill).

## 7. Critique
- **Technical** (MEASURED, above): camera clean; one pixel-pan WARN; hero separation 0.118 against 0.12.
- **My own visual read (OBSERVED):**
  - The edges-first reveal works: glints come before any form.
  - The lathe rings read only in grazing light, as designed.
  - The Cycles hero is a convincing turned bronze.
  - The cradle is a plain block.
  - The black void gives no sense of place or scale.
- **Independent zero-context critic:** see `review/v2/CRITIC_NOTES.md`.
- **REA-Video (offline, merged with my review):** 3D render, 0.92. Its pixel-only verdict was "code render 0.66"
  before review, and its OCR misread two ring arcs as text ("O", "(C").

## 8. Honest limitations
- Preview resolution only (480x270 motion, 960x540 stills). No final render was made or requested.
- The fill and rim were set by eye. The exposure balance between the dark reveal and the hero has not been tested
  against a client brief.
- The void and the cradle are placeholders: no environment design.
- The pixel-pan WARN in the pull-back is unresolved and needs a normal-speed viewing.
- **Director decision:** pending. Record only from the Director's own words: `gate.py approve <this folder> blocking
  --quote "…"`.
