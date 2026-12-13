# MC-B: The Monumental Camera (WB_01 masterclass), v2

**Status: submitted for the Director's review. NOT approved.**

Original geometry only: a 12 × 3 × 36 m stone monolith on a 12-riser podium, a 1.72 m figure (primitive), paving, and an
avenue of 20 repeats receding into mist.
- Built by `../scripts/academy_mc.py --mc B`.
- 8.0 s, 192 frames, 24 fps.

## 1. Reference principle
| Card | Evidence |
|---|---|
| TC-01 one unbroken journey | WB: no hard cut in 14.08 s (MEASURED) |
| TC-05 an ease-out approach with no visible stop | WB: screen-size approach exponential, τ 0.68 s, R² 0.977 (MEASURED) |
| TC-10 scale from detail at many sizes, plus atmosphere | DOCUMENTED lot detail; OBSERVED haze layers |
| TC-11 (optional bank) | WB: +2.6° roll over 3 s in the aerial (MEASURED). **Off** in this proof |

Not taken: aerial over a studio lot, magic-hour backlight with the sun in frame, water tower, clouds.

## 2. Shot plan (DESIGN)
| Frames | Beat |
|---|---|
| 1–30 | eye height (1.6 m) beside the figure 12 m away; the monolith's top is out of frame |
| 30–120 | crane up and drift left past the monolith's corner |
| 120–192 | the avenue opens beyond it into mist; the giant stays as a frame-right foreground; exponential arrival |

- **Camera:**
  - 24 mm constant.
  - Bézier path (4, −34, 1.6) → (−14, −30, 28); yaw −6.7° → +0.9°, pitch +10.6° → −1.8°.
  - Progress: a min-jerk guide over 5 s, then a critically damped follow (ω 2.2), scaled to land exactly.
- **Light:** a warm sun behind-left at about 15° (left faces lit, fronts in shade); a sky gradient; quadratic mist from
  30 m.
- **Comparison:** the same path at constant speed (`--timing linear`).

## 3. Editable Blender scene
- `scene/MC_B.blend`.
- Tracks: `scene/track_v2.json` (eased), `scene/track_linear.json`.

## 4. Normal-speed motion proof
| File | What |
|---|---|
| `review/v2/review.mp4` | eased, EEVEE 480x270 |
| `review/v2/compare.mp4` | **eased \| linear** side by side: the acceleration lesson |
| `renders/lookdev_v1/f0001, f0192.png` | Cycles 960x540; first and last poses are identical in v1 and v2 |

## 5. Camera-path evidence (MEASURED; `qc/track_v2_camera_qc.md`, `qc/measure_v2/curves.png`)
| | Eased v2 | Linear |
|---|---|---|
| Peak acceleration | 8.96 m/s² | 54.1 m/s² |
| Start speed | 0 | 33 % of peak (FAIL CAM-EASE-ENDS) |
| Kicks | none | accel/step/jerk/angular kicks at frames 119–123 (the abrupt stop) |
| End speed | 0.13 % of peak | 0 |

- **Eased v2:** all camera_qc checks PASS, including HORIZON-MONO (the horizon rises monotonically, screen y 0.72 → 0.46),
  CAM-CROSSING 15.1 s and PARALLAX-CROSSING 43.7 s.
- **v1 → v2 fix (VERIFIED):** v1 had CAM-ANG-KICK at frame 186, from a forced 8-frame landing that re-accelerated the
  camera (0.033 → 0.076 m/s). v2 scales the damped curve instead; the kick is gone.
- **Pixel pan:** peak 3.05 %W/s, pass. VID-PAN-KICK estimates at frames 62 and 81 are not matched by the camera track
  (no kicks there), so they are probably estimator noise on a crane move; judge at normal speed.
- **Scale numbers (projected from the track):**
  - the figure is 17.9 % of the frame height at the start;
  - the monolith is 1.19 frame heights (top out of frame) at the start;
  - the monolith's top sits 4 % below the top edge at the end.

## 6. Lighting analysis (MEASURED; `qc/light_lookdev_v1_*.md`)
- **Monolith:**
  - separation from the sky passes (0.28 start, 0.33 end);
  - **form range FAILS: 0.02 at the start, 0.29 at the end.** The front face is in shade and reads flat.
- The highlight check is metal-specific and does not apply to stone.

## 7. Critique
- **My own visual read (OBSERVED):**
  - The scale idea reads: a person, a giant whose top is cut by the frame, a crane up, then repeats fading into haze,
    with long sun shadows.
  - The monolith is a flat dark box with a grid; at preview resolution its stone courses barely read.
  - The figure is a bollard-like primitive.
  - The sky and ground are flat colour fields.
- **Independent critic:** `review/v2/CRITIC_NOTES.md`.
- **REA-Video (merged):** 3D render, 0.94. Its pixel read of the move was "push-in"; the actual move is a crane up and
  left.

## 8. Honest limitations
- The front face is unmodelled by light (form range FAIL). The obvious next test is a sun with more side angle or a
  raking light on the face; not done.
- No surface weathering, no terrain variation, no human detail.
- The figure is a placeholder.
- The mist is a 2D mist-pass composite (Blender compositor), not volumetric light.
- **Director decision:** pending.
