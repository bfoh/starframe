---
name: cinematography
description: Plan, build and measure camera work for cinematic idents and short films in Blender (3.6 LTS, headless, Cycles CPU) — dolly-in to a solved end framing, dolly/tracking moves, trucking alongside a moving subject with parallax, orbits, crane and horizon-to-cloud ascents, close-up reveals with per-frame focus pulls, connected moves (handoff/chain) and connected cuts (screen position, screen direction, 180-degree line), lens choice. Bakes every camera from a computed plan (eased, arc-length paths, no F-curve surprises), plots the path (top/side views, aim lines, speed and rotation curves) and checks it with deterministic QC (speed kicks, frozen frames, jerk, aim whips, roll, eased ends, RED pan-speed rule incl. parallax layers, subject framing, horizon direction, cut continuity). Use when a shot needs a camera move designed or fixed, when a move "feels wrong", jerky, too fast, floaty or flat, when planning an ascent/reveal or a transition between shots, or before any render that depends on camera motion.
when_to_use: Triggers include "camera move", "dolly", "push in", "tracking shot", "truck", "orbit", "crane", "rise into the clouds", "ascent", "close-up reveal", "pull back from the detail", "focus pull", "the camera feels jerky / too fast / floaty", "transition between shots", "join two moves", "match the camera across the cut", "crossing the line", "which lens", "pan speed", and any STARBOY / HOME MADE / STARFRAME shot whose camera is being planned or reviewed.
argument-hint: "[shot or move to design, e.g. 'slow orbit 28 deg on the emblem']"
metadata:
  library: STARFRAME
  blender: "3.6.23 LTS (4.5 Cycles also runs; Workbench needs Director opt-in)"
---

# Cinematography

Camera motion is planned as numbers first, rendered last. Every move is a
sampled plan baked with LINEAR keys (so Blender cannot add overshoot), its
per-frame world matrices are exported to `track.json`, and `camera_qc.py`
measures it before anything expensive is rendered.

## Workflow
1. **State the intent** in one line (what the audience must feel/see) and the
   shot length in frames at 24 fps. Read the recipe for the move type below.
2. **Build** in a Blender script (examples show the full pattern via `lib/starframe/demo.py`).
   `scripts/camera_rigs.py` moves the camera on a path:
   - `dolly_track(cam, path_pts, frames, aim_point=|aim_path=|aim_fn=, timing="cruise", ramp=(0.25,0.25), aim_lag_s=0.0, lens=None, roll_deg=0.0)`
   - `orbit(cam, center, radius, start_deg, end_deg, frames, height=(h0,h1), timing="min_jerk", aim_offset, radius_end, lens)`
   - `crane_ascent(cam, frames, start, end, pitch_deg=(p0,p1), yaw_deg=0, rise=("min_jerk",s,e), tilt=("min_jerk",s,e), via=None, lens=None)`
   - `smooth_follow(points, fps, lag_s, preroll=None)`: operator-style follow with
     pre-roll (a subject already moving at frame 1 is already being followed).

   `scripts/shot_rigs.py` solves the camera from what must be SEEN (returns the plan):
   - `dolly_in(cam, subject, frames, start, frac=0.6, fit="height", screen_xy=(0.5,0.5), keep_height=True, timing="cruise", ramp=(0.3,0.3), lens=None)`:
     the end distance is solved from the lens, so the subject fills `frac` of the frame on the last frame, centre held on `screen_xy`.
   - `truck_alongside(cam, path_pts, frames, subject=None, offset=(along, across), height=1.2, screen_xy=(0.4,0.5), timing="cruise", heading="path")`:
     the subject keeps an exact screen position while the layers pass.
   - `closeup_reveal(cam, detail, normal, subject, frames, start_dist=0.45, frac=0.75, lens=50, fstop=(2.0,5.6), timing="min_jerk", direction="pull"|"push")`:
     log-paced pull from a macro detail; Cycles focus distance and f-stop are keyed per frame.
   - `chain(cam, legs, ease_in_s=1, ease_out_s=1, blend_m=None, speed_blend_s=1)` / `handoff(cam, leg_a, leg_b, ...)` with
     `leg_path(points, frames, aim=|aim_path=|aim_dir=)` / `leg_orbit(center, radius, a0, a1, frames, height, radius_end)`:
     one move with continuous position, direction and speed; returns `(plan, info)` with `info["join_frames"]`.
   - Helpers: `aim_for_screen(loc, target, screen_xy, lens)` (roll-free), `framing(...)`, `solve_distance(...)`, `dof_limits(...)`.
3. **Export and measure** (the demo framework writes `track.json` automatically):
   `python3 ${CLAUDE_SKILL_DIR}/scripts/camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends [--subject NAME] [--horizon up|down|still] [--camera NAME] [--static LAYER ...]`
   Cuts: `python3 ${CLAUDE_SKILL_DIR}/scripts/cut_qc.py OUT/cutlist.json --out OUT/qc_cuts`.
   Fix every FAIL before rendering; every WARN needs a written reason (read the recipe).
4. **Plot the path**: `python3 ${CLAUDE_SKILL_DIR}/scripts/camera_plot.py OUT/track.json --out OUT/camera [--static LAYER ...]` writes
   - `camera_path.png`: top and side views at equal scale, aim lines every 12 frames, joins and cuts in red;
   - `camera_speed.png`: speed, view rotation against HFOV/7, framing, focus and f-stop, and layer speeds.
5. **Render cheaply**: `--render 1 --stage blocking` (320x180, 4 spp) to judge
   the move at normal speed; `motion` (480x270, 12 spp, motion blur) only after.
6. **Review at normal speed**: build a review pack with the film-quality-production
   skill (`review_pack.py`) and give it to the Director. QC passing is not approval.

## Demos (run in the installed Blender; each has a deliberate failure variant)
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_dolly_track.py -- --out OUT [--opt variant=fast] [--render 1 --stage blocking]
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_orbit.py -- --out OUT [--opt variant=fast] [--render 1]
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_horizon_ascent.py -- --out OUT [--render 1]
```
Measured: dolly good 7.48 s image-width crossing (PASS), fast 1.06 s (fails the 7 s
rule); orbit good 7.59 s, fast 0.62 s; horizon ascent 9.52 s, horizon moves
monotonically up the frame. Rendered results: `docs/DEMO_INDEX.md`.

**Rig suite on a neutral set** (`scripts/neutral_set.py`: grid, generic monolith with a ring
emblem, depth-marker rows, a runner block; no client material):
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_camera_suite.py -- --out OUT --opt rig=RIG [--opt variant=V] [--render 1 --stage blocking]
python3 ${CLAUDE_SKILL_DIR}/examples/run_camera_suite.py --out DIR [--rigs RIG ...] [--render 1] [--variant handoff=naive cut_match=crossed]
```
The runner does build, render, camera_qc, cut_qc, plots and a review pack, all under `nice -n 19`.

RIG values: `dolly_in`, `truck_alongside`, `crane_ascent`, `orbit_controlled`, `closeup_reveal`, `handoff` (variant `naive`), `cut_match` (variant `crossed`).

Rendered at blocking 320x180 into `demos/renders/cinematography/<rig>/`. Status: demonstrated, awaiting Director review.

| Rig | Key measured values |
|---|---|
| dolly_in | lands 0.700 of frame height |
| orbit_controlled | crossing 8.49 s |
| crane_ascent | crossing 7.63 s |
| truck_alongside | runner held within 0.002 of its screen point; near-layer PARALLAX WARN 1.77 s |
| closeup_reveal | focus 0.60 → 8.53 m |
| handoff | crossing 8.47 s; join CUT-CAM-VEL 0.0018 |
| handoff naive | FAILS CAM-STEP-JUMP / CAM-ANG-KICK |

## Checks
camera_qc.py:
| ID | Rule | Why |
|---|---|---|
| CAM-ACCEL-KICK / CAM-JERK-KICK | no isolated spikes (local detector, gap 2) | a velocity or acceleration jump reads as a bump |
| CAM-STEP-JUMP | per-frame move never changes > 2x frame to frame while moving (≥ 25 % of max step) | frozen/duplicated frame or teleport, e.g. a naive join (the gap-2 detector missed one) |
| CAM-ANG-KICK | no aim whips (skipped below 0.05 deg/s peak: float noise of fixed-direction moves) | the view direction must not change speed abruptly |
| CAM-ROLL | ≤ 0.5° unless designed | unintended Dutch tilt |
| CAM-EASE-ENDS | start/end speed ≤ 2 % of peak (`--ease-ends`) | moves start and stop like a real rig |
| CAM-CROSSING (warn) | ≥ 7.0 s per image width (rotation) | RED: pan no faster than one image width per 7 s at 24 fps / 180° shutter, or it judders |
| PARALLAX-CROSSING (warn) | `--static` layers ≥ 7 s per width (14.3 %W/s) while in frame | trucks and dollies judder through layer speed, not rotation |
| SUBJ-IN-FRAME / SUBJ-IN-SAFE | subject centre in frame / 90 % safe box | framing holds all shot |
| HORIZON-MONO / HORIZON-VISIBLE | horizon moves one way only (`--horizon`) | an ascent must read as continuous rising |

cut_qc.py (cut list JSON: shots with camera, frame range, `cut_in` match | connected | break):
| ID | Rule |
|---|---|
| CUT-POS-JUMP@F | subject screen jump ≤ 0.10 frame width on match/connected cuts (practice threshold) |
| CUT-SCREEN-DIR@F | subject keeps its screen direction of travel |
| CUT-LINE-SIDE@F | 180° rule: both cameras on one side of the line (declared, or subject travel) |
| CUT-CAM-VEL@F / CUT-CAM-ROT@F | connected cuts: velocity and view rotation continuous at the cut instant |
| SHOT-SUBJ-IN-FRAME:NAME | subject in frame through each shot (its own camera) |

## Recipes (read the one you need)
- [references/camera-moves.md](references/camera-moves.md): dolly, orbit, crane, follow, lens, pan-speed rule
- [references/dolly-in-to-framing.md](references/dolly-in-to-framing.md): push-in that lands a solved framing
- [references/truck-alongside.md](references/truck-alongside.md): tracking a moving subject, parallax layers
- [references/closeup-reveal.md](references/closeup-reveal.md): macro detail to full subject, log pacing, focus pull
- [references/handoff-and-connected-cuts.md](references/handoff-and-connected-cuts.md): chain/handoff, cut_qc, 180° line
- [references/continuity-and-transitions.md](references/continuity-and-transitions.md): matching moves, light and screen direction across cuts
- [references/horizon-cloud-ascension.md](references/horizon-cloud-ascension.md): **priority benchmark**, horizon-to-cloud ascent (look: cinematic-lighting-vfx `clouds-and-atmosphere.md`)
Sources: `references/SOURCES.md` at the STARFRAME root.

## Rules
- Never hand-key a camera with Bezier handles; bake from a plan (`bl.bake`).
- A move that has to be fast for story reasons (whip, strike) is designed as
  such and listed as an exemption in the shot notes, never left as a WARN.
- Do not judge camera motion from stills or contact sheets: normal speed only.
- Multi-camera edits: one timeline marker per shot, including frame 1. A single
  marker at the cut also takes frame 1 (measured).
- Nothing ≥ 1920 px and no `final` stage without the Director's recorded
  approval (`bl.set_stage` and the render-guard hook refuse it).
- Cycles CPU in background mode only (Director, 13 Nov 2026). Workbench
  previews need `SF_ALLOW_GPU_PREVIEW=1`, set only after the Director agrees.

## Needs the Director
Whether the move expresses the intent; pacing against music; lens character;
end framings and depth of field; any exemption from the 7 s rule or the 180° line.
Record decisions with `gate.py approve`.
