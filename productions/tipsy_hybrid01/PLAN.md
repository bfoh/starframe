# PLAN: TIPSY Hybrid Pilot 01, shot H01 (5.0 s, 120 frames, 1280x720, 24 fps)

The Director's brief asks for "one short sculptural scene, approximately 3–5 seconds, containing the exact approved
upright TIPSY geometry". This plan proposes that shot. It approves nothing.

## The shot
Five white sculptural letters stand on a dark polished plaza at blue hour. The camera discovers them from the foot of
the T and settles on the frontal lock-up. **Only the camera moves; the letters never move.**

| Frames | Beat | Camera (min-jerk path frames 1–100, then a hold) | What must read |
|---|---|---|---|
| 1–24 | Discovery | low and close at the T (P0 −52, −16, 2 m), looking up along the word | sculpture: the T's white front, gold bevel, red-lit side |
| 25–84 | Reveal | arcs right and rises (P1 → P2), the word unfolds in perspective | the five letters, in order, as objects |
| 85–100 | Settle | lands frontal at mid-letter height, 135 m back, 35 mm, pitch 0, roll 0 | the exact wordmark (the front faces project as the logo) |
| 101–120 | Hold | still | recognition: TIPSY at about 60 % of the frame width, centred |

- **Motion verb:** *discover → arc → settle*. One continuous move, no cuts.
- **Governing recipes:**
  - cinematography: low hero angle opening, an arc with parallax, eased landing (camera_qc `--ease-ends`);
  - identity: the lock-up camera is frontal and level, so the projected front faces equal the C2 outline.

## Look (Blender Test A, Cycles CPU)
- **Fronts:** warm white #F7F6F2.
- **Sides:** graphite metal.
- **Bevels:** gold #E7AF55.
- **Floor:** dark polished plaza.
- **Sky:** navy gradient.
- **Lights:** key from the front left; red rim from behind left; gold rim from behind right. Filmic, Medium High
  Contrast.
- **Seedance (Tests B and C) may enrich only:** the sky, the plaza surface, distant haze and light quality
  (`seedance/shot_spec_H01.json`).

## Proving checks
| Question | Check | Where |
|---|---|---|
| Is the path clean? | camera_qc (CAM-*), video_motion (VID-*) | `qc/camera_qc_v1.md`, `qc/video_motion_v1.md` |
| Is the lock-up the exact wordmark? | silhouette_compare of the frame-120 ID mask against the C2 outlines projected through the same camera at the bevel depth | `qc/sil_target_35mm_d0.6.md` |
| Is the kit consistent and Seedance-valid? | KIT-* | `kit/H01_v2/KIT_CHECK.md` |
| Would a generated clip be caught if it moved the letters? | hybrid_qc on a SIMULATED plate | `qc/hybrid_sim_plate_v2.md` |
| Does the composite restore the exact letters? | COMP-IDENTITY-EXACT, then hybrid_qc on the composite | `stages/sim_composite_v2/`, `qc/hybrid_sim_composite_v2.md` |
| Does it work at normal speed? | review.mp4, zero-context critic | `review/testA_v1/` |

## Open questions
Decisions H-1 to H-7 for the Director are in `review/DIRECTOR_CHECKPOINT_H01.md`.
