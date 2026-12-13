# Connected shots: handoff / chain, and the connected-cut QC

Two ways shots connect:
1. **The camera move continues**: one move hands off to the next with continuous position, direction and speed. It plays as a one-take, or is cut on the motion.
2. **A cut between setups**: the subject lands where the eye was, keeps its screen direction, and both cameras stay on the same side of the line.

`shot_rigs.chain` / `handoff` build the first; `cut_qc.py` measures both.

> **Measured in this library** (STARFRAME suite demo, 20 Nov 2026)
> - `--opt rig=handoff`: 192 frames, 28 mm. Leg A is a 3.0 m truck with a fixed view (72 frames); leg B is a 30° orbit, r 7.0 → 6.2 m (120 frames); join at f73.
>   - Solved cruise speeds 1.222 → 0.854 m/s.
>   - camera_qc PASS: no ACCEL/JERK/ANG kicks, no CAM-STEP-JUMP; CAM-CROSSING 8.47 s; PARALLAX-CROSSING 12.6 s.
>   - cut_qc at the join (connected): CUT-CAM-VEL 0.0018, CUT-CAM-ROT 0.009 deg/s, CUT-POS-JUMP 0.0024 W.
> - `--opt variant=naive` (known-bad): the same two moves timed separately and keyed back to back. Leg B's first frame repeats leg A's last position.
>   - camera_qc FAIL: CAM-ANG-KICK [72, 73] and CAM-STEP-JUMP [72, 73].
>   - cut_qc FAIL: CUT-CAM-VEL 0.32, CUT-CAM-ROT 7.31 deg/s.
>   - CAM-ACCEL-KICK did NOT fire: the frozen frame spreads its acceleration over 4 frames (7.4, 9.3, 4.6, 5.7 m/s²), which the gap-2 detector cannot isolate. That is why CAM-STEP-JUMP exists.
> - `--opt rig=cut_match`: side truck (CamA, 35 mm) cut at f73 to a 3/4 front tracking angle on the same side (CamB, 50 mm).
>   - cut_qc PASS: CUT-POS-JUMP 1.7e-7 W, CUT-SCREEN-DIR same, CUT-LINE-SIDE same.
>   - `--opt variant=crossed` puts CamB across the runner's line: CUT-SCREEN-DIR and CUT-LINE-SIDE FAIL. See the suite outputs for its values.
> - Development note (measured): a plain cross-fade of two legs that cross at the join swerved. The pan first ran the wrong way (view rate 1.7 deg/s, down to 0.3, then up to 10.6), and CAM-JERK-KICK fired 12 frames each side of the join. The rate blend below removed both.

## Principle
- **Continuity through a join is about derivatives.** Position, direction (tangent) and speed must be continuous, and the change of speed and of view rotation must also be smooth. Otherwise the join reads as a bump.
- **Blend rates, not values.** Two curves that meet at the join with different slopes, cross-faded as (1−h)·A + h·B, produce a slope that first turns the WRONG way. `chain` blends their rates: f = (1−h)·fA + h·fB − I(s) + I_tot·h, where I(s) = ∫h′·(fB − fA). The turn is then monotonic, and C2 at both window edges.
- **One speed profile for the whole chain.** Each leg cruises at its own speed, with min-jerk speed changes centred on the joins and eased outer ends. The cruise speeds are solved (a linear system) so every leg ends exactly on its planned frame, and the cut can go there.
- **Across a cut between setups** (film grammar, unsourced here: *Grammar of the Shot* is listed as not fetched):
  - keep both cameras on one side of the axis of action (180° rule);
  - keep the subject's screen direction of travel;
  - for a match cut, put the subject where the eye already is.

## When to use
- `chain` / `handoff`: a continuous move made of different gestures (truck → orbit, rise → push). It also fits a cut on motion where the camera must keep its momentum: edit at `info["join_frames"]`.
- `cut_qc.py`: every cut list, before review. Declare intended breaks as `"cut_in": "break"`; do not leave them to fail.

## Steps
1. Design the legs so they roughly meet. Tangent legs need the smallest blend: a straight line tangent to the orbit circle at its start angle.
   ```python
   legA = S.leg_path([(-3, -7, 1.5), (0, -7, 1.5)], 72, aim_dir=(0, 1, 0), aim_dist=7.0)
   legB = S.leg_orbit((0, 0, 1.45), 7.0, -90, -60, 120, height=(0.05, 0.6), radius_end=6.2)
   plan, info = S.handoff(cam, legA, legB, ease_in_s=1.0, ease_out_s=1.5, speed_blend_s=1.0)
   ```
2. Budget rotation for the slowest leg: an orbit rotates the view at v/R. 0.85 m/s at R ≈ 6.6 m gives 7.4 deg/s, against 9.35 deg/s allowed at 28 mm. A 96-frame leg B measured 6.53 s crossing (WARN); 120 frames measured 8.47 s.
3. Write the cut list. One track can hold both shots (frame ranges); each shot may name its own camera and track:
   ```json
   {"track": "track.json", "subject": "Monolith", "line": [[-10, 0], [10, 0]],
    "shots": [{"name": "A", "camera": "Camera", "start": 1, "end": 72},
              {"name": "B", "camera": "Camera", "start": 73, "end": 192, "cut_in": "connected"}]}
   ```
4. Measure:
   - `camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --subject Monolith`;
   - `cut_qc.py OUT/cutlist.json --out OUT/qc_cuts`;
   - `camera_plot.py OUT/track.json --out OUT/camera` (joins are drawn red).
5. For a multi-camera edit, bind cameras with timeline markers (one per shot, including frame 1: with a single marker at the cut, frame 1 also resolved to the second camera, measured). `bl.export_track` and the render then follow the edit.

## Scripts and parameters
- `shot_rigs.chain(cam, legs, start_frame=1, ease_in_s=1.0, ease_out_s=1.0, blend_m=None, aim_blend_m=None, speed_blend_s=1.0, lens=None, samples=8000)` returns `(plan, info)`. `handoff(cam, leg_a, leg_b, **kw)` is the same with two legs.
  - `blend_m`: geometric blend half-width (default 20 % of the shorter neighbouring leg; the demo's is 0.6 m).
  - `aim_blend_m`: the aim's blend half-width (default 1.5 × blend_m).
  - `ease_in_s` / `ease_out_s = 0`: the move carries through that end (into another shot).
  - Raises when the blend windows exceed a leg, or when no positive speeds can time the legs.
- `leg_path(points, frames, aim=|aim_path=|aim_dir=, aim_dist=10)`.
- `leg_orbit(center, radius, start_deg, end_deg, frames, height=(h0, h1), radius_end=None, aim_offset=(0, 0, 0))`. Radius and height change with a min-jerk shape, so the leg's ends are tangent to the circle.
- `cut_qc.py CUTLIST --out BASE [--max-jump 0.10] [--max-vel-diff 0.10] [--max-rot-diff 1.0] [--min-subject-speed 0.05]`. The thresholds are practice notes (unsourced): the Director sets them per film.

  | Check | Measures |
  |---|---|
  | CUT-POS-JUMP@F | subject screen jump in frame widths (match / connected) |
  | CUT-SCREEN-DIR@F | sign of the subject's world velocity on each camera's right axis |
  | CUT-LINE-SIDE@F | cameras on one side of the declared line, or of the subject's travel direction; within 3° of the line = neutral |
  | CUT-CAM-VEL@F, CUT-CAM-ROT@F | connected only: each side's velocity / view angular-velocity VECTOR extrapolated from its own 3 frames to the cut instant |
  | SHOT-SUBJ-IN-FRAME:NAME | subject in frame through each shot, projected through that shot's own camera |

## Common mistakes
- Keying two separately designed moves back to back. Measured above: duplicate join frame, speed step 1.22 → 0.94 m/s, rotation step 0 → 7.5 deg/s.
- Easing both shots to rest at a cut on motion: the camera stops at the cut. Use `ease_out_s=0` / `ease_in_s=0` on the carried ends.
- Cross-fading aims that sweep past each other (a fixed view handing over to a look-at): the pan reverses first. Use `chain`, which blends rates.
- Single camera marker at the cut (see Steps 5).
- Motion blur across a cut on one camera object: "Blur needs cut-aware keys" (`continuity-and-transitions.md` §2). Give each setup its own camera for the motion stage.

## How to test
- `test_cut_qc.py` (unit, synthetic):
  - must FAIL: crossed line, position jump, speed kick, pan reversal, subject out of frame;
  - must PASS: the clean cut, a camera on the line, a declared break.
- `blender_test_shot_rigs.py`:
  - the handoff has no kicks, and the speed's 2nd difference at the join stays ≤ 0.5 % of speed;
  - cut_qc passes at the join, and leg B lies on its orbit;
  - the naive version IS caught.

## Needs the Director
Whether the join is felt as one move, where to cut on it, and every intended break of screen direction or the line (declared in the cut list with the Director's words).
