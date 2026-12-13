# MC-C: The Recognition Moment (WB_01 masterclass), v2

**Status: submitted for the Director's review. NOT approved.**

Original mark designed for this exercise: a ring with two openings, a centre disc and a satellite dot (no brand
geometry).
- The mark is split into four fragments at different depths (homothety about the viewpoint H). It is whole only from H.
- Built by `../scripts/academy_mc.py --mc C`.
- 7.0 s, 168 frames, 24 fps.

## 1. Reference principle
| Card | Evidence |
|---|---|
| TC-03 abstract first, whole later | WB: whole mark at ≤ 8.04 s, 57 % of the running time (MEASURED) |
| TC-05 exponential arrival | WB τ 0.68 s (MEASURED) |
| TC-06 recognise early, then present | WB: about half the film comes after the mark is legible (MEASURED) |
| TC-07 a living hold | WB: mark scale ±0.24 % while the sky's scale changes 3.1 % (MEASURED) |
| TC-09 small, centred, generous | WB: final mark 25.6 % of the width, centred (MEASURED) |

Not taken: the shield, sash, gold, clouds, tagline.

## 2. Shot plan (DESIGN)
| Frames | Beat |
|---|---|
| 1–18 | fragments in cool side light only: abstract |
| 18–54 | a light on the viewpoint axis (0.5 m behind H) comes on and throws the complete mark onto the back wall as a shadow |
| 18–100 | the camera arrives at H, critically damped: the fragments close over their own shadow |
| 100–168 | locked hold; a warm wall wash drifts 6 m |

- **Camera:** 50 mm constant. An orbit 22° → 0° about the mark centre M; distance 30 → 40 m; opening aim offset fading
  out.
- **Fragment albedo** is scaled by (d/d_max)², so inverse-square falloff from the view light does not betray their depth.
  This is a forced-perspective painting trick, declared as such.

## 3. Editable Blender scene
`scene/MC_C.blend`, `scene/track_v2.json`.

## 4. Normal-speed motion proof
| File | What |
|---|---|
| `review/v2/review.mp4` | EEVEE 480x270 |
| `review/v2/compare.mp4` | v1 \| v2 |
| `renders/lookdev_v2/f0040, f0168.png` | Cycles 960x540 |

## 5. Camera-path evidence (MEASURED)
- **camera_qc:** all kick checks PASS; roll 0; starts and ends at rest; the fragments stay in frame the whole shot (v1
  failed frames 1–21).
- **CAM-CROSSING 2.90 s: WARN** (rotation-only estimate). The pixel-measured peak pan is **12.4 %W/s, PASS** (limit
  14.3).
- **Recognition curve** (`qc/measure_v2/curves.png`: bbox-normalised shape IoU of the fragments' mask against the final
  silhouette):

  | Shape IoU | Time | Share of running time |
  |---|---|---|
  | 0.29 | frame 1 | — |
  | ≥ 0.80 | 3.42 s | 49 % |
  | ≥ 0.90 | 3.79 s | 54 % |
  | ≥ 0.95 | 4.79 s | 68 % |
  | ≥ 0.98 | 5.38 s | 77 % |

  WB's full read came at 57 %.
- **Settle and hold:**
  - mark width within 1 % of final from 4.71 s, giving a 2.3 s hold (33 % of the shot; WB about 26 %);
  - final width 28.3 % of the frame, centre (0.50, 0.50).
  - Background change during the hold: mean |ΔL| 0.008 by the last frame (the drifting wash). Small; whether it reads as
    "alive" needs normal-speed viewing.

## 6. Lighting analysis (MEASURED; `qc/light_lookdev_v2_*.md`)
- **Hero (frame 168):** separation 0.50, pass; **form range 0.30, FAIL**. The frontal view light flattens the fragments
  at the moment of recognition.
- REA-Video's independent pixel read agrees: "key light frontal … ratio about 1.3:1".
- The highlight check is metal-specific (not applicable to stone).
- **v1 → v2 light change:** the view light moved from 2 m to 0.5 m behind H. This removed the thin dark line inside the
  ring, whose computed shadow mismatch fell from 0.06 m to 0.015 m (OBSERVED in Cycles).

## 7. Critique
- **My own visual read (OBSERVED):**
  - ~~The shadow arriving on the wall before the fragments align is the strongest moment of the three masterclasses~~
    **Corrected 22 Nov 2026:** that was my intention, not what the frames show. The zero-context critic's first issue
    (`review/v2/CRITIC_NOTES.md`) is that in f22–60 the shadow mark is never seen whole and clean, and my pose-search
    measurement (`scripts/mcc_pose_search.py`) agrees; the QC record is FAIL. The idea (the shadow gives the answer
    before the object) is untested, not proven.
  - The aligned mark is clean (v2 removed the v1 butt joint).
  - The hero is lit flat.
  - The fragments float without support in a dark room.
- **Design note (OBSERVED from REA-Video's OCR):** the open ring was read as the letter "C". An open ring can read as a
  letterform, which matters if a client's mark uses one.
- **Independent critic:** `review/v2/CRITIC_NOTES.md`.

## 8. Honest limitations
- The flat hero light is unresolved. The next test would hold a side key during the hold.
- The fragments float: no rigging or support design.
- The anamorphic alignment is exact only at H, and only because H is the camera's final position.
- **Director decision:** pending.
