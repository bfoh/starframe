# Dolly-in to a deliberate end framing

A push-in is designed from where it must LAND: the subject's size on screen at the last frame is the target, and the camera distance is solved from the lens, not guessed.
`shot_rigs.dolly_in` holds the subject centre on one screen point every frame, so the only change the audience reads is the approach.

> **Measured in this library** (STARFRAME suite demo, 20 Nov 2026; `examples/demo_camera_suite.py --opt rig=dolly_in`, 120 frames, 35 mm)
> - Solved end distance 6.722 m (Monolith 1.0 × 0.35 × 2.6 m, 3/4 approach from (−3, −10.5, 1.6)); frame height filled 0.423 → 0.700 (target 0.70).
> - camera_qc PASS: kicks none, CAM-EASE-ENDS 5.9e-5 / 4.9e-5 of peak, CAM-CROSSING 291 s (view rotation ≤ 0.19 deg/s), PARALLAX-CROSSING 26.3 s (mid posts) / 43.4 s (far posts), path 4.20 m, peak 1.21 m/s.
> - Blender test (`blender_test_shot_rigs.py`): last frame 0.70 ± 0.003 of frame height measured with `world_to_camera_view`; subject centre within 0.002 of (0.5, 0.5) on every frame.

## Principle
- The end frame is a composition: fix it first (fraction of frame height or width, screen point), then solve the distance for the lens.
- Hold the subject's screen position: the push reads as intent. A push whose subject drifts reads as an operator correcting.
- Focal length sets the angle of view and distance sets perspective (SOURCES C3: "magnification and compression are created by camera distance"). A push-in changes perspective; a zoom does not.

## When to use
- Approaching a hero object before a reveal or a lock-up; giving a static subject weight.
- Not for a lock-up whose framing is set by the logo itself: that is `studio-identity-typography/references/final-frame-lockup.md`.

## Steps
1. Choose the end framing: `frac` (0.6–0.75 of frame height for a standing subject), `fit="height"` or `"width"`, `screen_xy` (default centre).
2. Choose the start: a point on the line of approach. `keep_height=True` keeps the camera height (a dolly on a level track); the pitch then changes slightly as the camera nears.
3. Build:
   ```python
   plan = S.dolly_in(cam, bpy.data.objects["Monolith"], range(1, 121), start=(-3.0, -10.5, 1.6),
                     frac=0.70, fit="height", screen_xy=(0.5, 0.5), timing="cruise", ramp=(0.3, 0.3))
   plan[-1]["solved_distance"]   # metres from the subject centre
   ```
4. Export `extra={"framing_h": [st["framing"]["h"] for st in plan], "target_frac": 0.70}` so `camera_plot.py` draws the size curve against the target.
5. Measure: `camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --subject Monolith --static MidPost04 FarPost06`.

## Script and parameters
`shot_rigs.dolly_in(cam, subject, frames, start, frac=0.6, fit="height", screen_xy=(0.5, 0.5), keep_height=True, timing="cruise", ramp=(0.3, 0.3), lens=None)`
- `subject`: an object (its world bounding box is projected) or a list of world points.
- The solve is a bisection on the projected bounding box (`shot_rigs.solve_distance`), and `aim_for_screen` gives a roll-free rotation that puts the subject centre exactly on `screen_xy`. It uses the pinhole model of `world_to_camera_view` with a horizontal sensor fit. Only the aspect ratio matters, so a plan solved before `set_stage` holds at 320×180 and 480×270.
- Raises `ValueError` when the subject cannot fill `frac` at that lens (use a longer lens), or when the start is already closer than the solved end distance (that is a dolly-out).
- Speed budget: peak speed ≈ distance ÷ duration × peak factor (cruise 0.3/0.3: 1.43; min_jerk: 1.875). The demo travels 4.2 m in 5 s: 1.21 m/s peak.

## Common mistakes
- Framing the bounding box, not the silhouette: the box includes the subject's depth, so a deep subject seen at 3/4 lands slightly smaller than its silhouette. Use corner points of the silhouette for tight lock-ups.
- Starting so far away that the push is mostly empty frame: the demo starts at 0.42 of the target height, 60 % of the end size.
- Reading a push-in as safe for judder because CAM-CROSSING is huge: the view does not rotate, but the background still streams. Check PARALLAX-CROSSING on the background layers.

## How to test
- Plan: camera_qc as above. Kicks empty, ease ends ≤ 0.02, SUBJ-IN-SAFE empty, PARALLAX-CROSSING ≥ 7 s (WARN).
- Landing: `blender_test_shot_rigs.py` measures the baked last frame with Blender's projection (± 0.003).
- Pictures: blocking render plus a review pack. The framing curve is in `camera_speed.png` (green line, dashed red target).

## Needs the Director
The end size and screen position (composition), the speed of the push against music, and whether a push-in is the right gesture for the beat.
