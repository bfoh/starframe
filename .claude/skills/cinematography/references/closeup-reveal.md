# Close-up reveal: macro detail to full subject, focus following

Open on a detail the audience cannot place, then pull back until the whole subject stands in frame. Focus stays on the subject the whole way, and the depth of field deepens as the camera retreats.
`shot_rigs.closeup_reveal` paces the distance on a log scale and keys Cycles focus distance and f-stop on every frame.

> **Measured in this library** (STARFRAME suite demo, 20 Nov 2026; `--opt rig=closeup_reveal`, 144 frames, 50 mm)
> - The camera opens 0.60 m from the emblem boss and lands 8.735 m from the Monolith centre (solved), where the Monolith fills 0.750 of the frame height.
> - Focus runs 0.600 → 8.53 m (plane distance to the boss front); f-stop 2.0 → 5.6.
> - Depth of acceptable focus (derived, thin lens, CoC 0.03 mm): 0.592–0.608 m at the start (16 mm deep), 5.43–19.8 m at the end.
> - camera_qc PASS: kicks none, CAM-EASE-ENDS 3.8e-5 / 5.7e-4, view rotation ≤ 0.0002 deg/s (pure translation), path 7.95 m, peak 3.28 m/s (late in the move, where the camera is far).
> - Blender test: opens centred on the detail (± 0.002) at 0.6 m; lands 0.75 ± 0.003; keyed focus equals the plane distance to the focus point on every frame (± 1 mm); DOF keys LINEAR; `direction="push"` is the exact reverse.

## Principle
- **Log pacing.** Image scale is proportional to 1/distance, so a linear dolly from 0.6 m to 8.7 m spends half its time making almost no visible change at the far end and races at the near end. The rig interpolates log(distance) with the timing curve, so the image scale changes by the same RATIO each frame.
- **Focus follows.** Cycles focuses on a plane at `dof.focus_distance` along the view axis (SOURCES C7: Focus Object or Focal Distance; F-Stop, lower = more blur). The rig keys the plane distance to the focus point (default: the detail, which lies on the subject's face), so the face stays sharp from macro to full shot.
- **Iris pull.** At 0.6 m even f/5.6 is shallow; at 8.7 m f/2 would blur a deep subject. Pulling the f-stop with the same progress keeps the subject in focus at the end while the background separates in the middle.

## When to use
- Opening an ident on texture or a mark detail before revealing the object.
- `direction="push"` gives the reverse: from the whole subject into the detail (an ending on the mark).

## Steps
1. Pick the detail point and the outward normal of the face it sits on. Pick the start distance: 0.4–0.8 m at 50 mm (the visible width is distance × 36/50).
2. Pick the end framing (`frac`, `fit`, `screen_xy`) as in `dolly-in-to-framing.md`.
3. Build:
   ```python
   cam.data.clip_start = 0.02
   plan = S.closeup_reveal(cam, (0, -0.205, 2.05), (0, -1, 0), bpy.data.objects["Monolith"], range(1, 145),
                           start_dist=0.6, frac=0.75, fit="height", lens=50.0, fstop=(2.0, 5.6), timing="min_jerk")
   ```
4. Export `extra={"focus_distance": [...], "fstop": [...], "framing_h": [...]}` from the plan for `camera_plot.py`.
5. Measure: `camera_qc.py … --ease-ends --subject EmblemBoss`. The subject is the DETAIL, because the full subject's centre starts out of frame.

## Script and parameters
`shot_rigs.closeup_reveal(cam, detail, normal, subject, frames, start_dist=0.45, frac=0.75, fit="height", screen_xy=(0.5, 0.5), end_height=None, lens=50.0, fstop=(2.0, 5.6), timing="min_jerk", focus_point=None, direction="pull", coc_mm=0.03)`
- Per-frame plan fields: `focus_distance`, `fstop`, `dof_near`, `dof_far` (`shot_rigs.dof_limits`: thin-lens hyperfocal formulas, derived; CoC 0.03 mm is a practice value for a 36 mm sensor), `framing`, `progress`.
- The camera position and aim both move linearly in the same log-paced progress. If the detail and the subject centre are at the camera's height at both ends, the view stays level (no tilt), as in the demo.

## Common mistakes
- Keying focus on the euclidean distance: Cycles focuses on a PLANE. The rig uses the distance along the view axis.
- A linear (not log) pull: almost all of the visible change happens in the first fifth.
- Expecting shallow DOF to show on a flat detail. OBSERVED in the demo: the boss, ring and face are nearly one plane, so the macro frames look sharp all over. Put something at another depth near the detail (a raised edge, a foreground element) when shallow focus must READ.
- A min-jerk timing on log distance makes the first second nearly static (OBSERVED, frames 1–24). Use `timing="cruise"` with a short ramp when the pull should start at once.
- Leaving `clip_start` at 0.1 m for macro starts closer than about 0.3 m.

## How to test
- camera_qc as above.
- `blender_test_shot_rigs.py`: opening on the detail, landing, focus per frame, f-stop range, LINEAR keys, push = reverse.
- `camera_speed.png`: framing and focus / f-stop curves.
- Focus can only be judged on pictures: blocking (4 spp, denoised) shows where the blur is, not its quality. Bokeh quality needs `motion` or `lookdev`.

## Needs the Director
Which detail opens the film, how long the macro holds, the depth of field (f-stop) at both ends, and the pull's pace against music.
