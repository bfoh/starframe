# Tracking alongside a moving subject (truck with parallax)

The camera travels WITH the subject, rigidly attached to its direction of travel, so the subject keeps an exact screen position while the world passes behind it in layers.
Depth is carried by parallax between layers, not by the subject's motion on screen.

> **Measured in this library** (STARFRAME suite demo, 20 Nov 2026; `--opt rig=truck_alongside`, 120 frames, 35 mm, runner 7 m in 5 s)
> - camera_qc PASS: kicks none, CAM-EASE-ENDS 5.7e-5 / 5.4e-5, view rotation 0.00 deg/s (CAM-CROSSING not applicable), path 7.0 m, peak 2.02 m/s.
> - PARALLAX-CROSSING **WARN 1.77 s**: near stubs (3 m from the camera) 56.6 %W/s. Other layers: Monolith (9 m) 4.94 s, mid posts (14 m) 7.16 s, far posts (23 m) 11.5 s. The rule is 14.3 %W/s = 7 s per width.
> - Blender test: the runner stays at screen (0.40, 0.50) within 0.002 on every frame, on a straight path and on a curved path with `heading="path"`.

## Principle
- Lock the subject's screen position: constant offset in the subject's travel frame (along, across), so the subject's camera-space coordinates never change.
- The background speed on screen is v / D for a layer at distance D. With the camera speed fixed by the subject, choose layer distances (or the speed) so that the layer that fills most of the frame stays under 14.3 %W/s, the RED 7 s rule applied to screen motion (SOURCES C1).
- Vocabulary (SOURCES C4): tracking "follows backward, forward or moves alongside the subject"; a truck moves left or right.

## When to use
Travelling with a character or object (arrival, procession, chase) when its own pose is the point; or to show a world passing.

## Steps
1. Give the subject a path and timing; the rig can bake it (`subject=` animates the object with the same timing).
2. Choose the offset: `(0, 5)` is a pure side truck (5 m on the subject's right); `(3, 3)` is a 3/4 front tracking angle; `(-6, 0)` follows from behind.
3. Place the subject with lead room: moving right → `screen_xy=(0.40, 0.50)`.
4. Build:
   ```python
   S.truck_alongside(cam, [(-10, -4, 0.45), (-3, -4, 0.45)], range(1, 121), subject=runner,
                     offset=(0.0, 5.0), height=1.2, screen_xy=(0.4, 0.5), timing="cruise", ramp=(0.3, 0.3))
   ```
5. Export the depth layers with the track and measure them:
   `camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --subject Runner --static Monolith NearStub03 MidPost04 FarPost06`.

## Script and parameters
`shot_rigs.truck_alongside(cam, path_pts, frames, subject=None, offset=(0.0, 5.0), height=1.2, screen_xy=(0.4, 0.5), timing="cruise", ramp=(0.3, 0.3), heading="path", aim_height=None, lens=None, orient_subject=True)`
- `offset=(along, across)`: along > 0 is ahead of the subject, across > 0 is on its RIGHT. A subject moving +X seen from its right travels left-to-right on screen.
- `heading="path"`: the rig turns with the path tangent (geometric, defined even when the subject is at rest); `"fixed"` keeps the start → end direction.
- `height` is absolute camera z; `aim_height` is the z of the point held on screen.
- Layer speed estimate: %W/s ≈ v / D ÷ (sensor/lens) × 100. At 35 mm and v = 2.0 m/s: 3 m → 56 %W/s, 14 m → 14 %W/s, 23 m → 8.7 %W/s (matches the measured layers).

## Common mistakes
- Judging judder from CAM-CROSSING alone: a truck with a fixed view direction rotates 0 deg/s, so CAM-CROSSING says nothing. Use `--static` layers (PARALLAX-CROSSING).
- Foreground elements close to the lens strobe at 24 fps (the demo's near stubs cross the frame in 1.8 s). Keep them low in frame, out of the subject's silhouette, and review at the motion stage with 180° blur. OBSERVED in the demo: stubs pass in front of the runner's lower-left corner (about f37–48 and f61–72), and in `cut_match` one sits there on the cut frame. Move the stub row, or raise the camera so the foreground falls below the subject, before a real shot.
- A follow camera with lag (`smooth_follow`) no longer holds the screen position exactly. That is an operator look, chosen on purpose.
- Crossing the subject's line between setups: see `handoff-and-connected-cuts.md` (CUT-LINE-SIDE).

## How to test
- camera_qc as above: kicks empty, ease ends ≤ 0.02, SUBJ-IN-SAFE empty. PARALLAX-CROSSING is a WARN: every WARN needs a written reason in the shot notes, for example "near stubs: deliberate foreground parallax".
- `blender_test_shot_rigs.py`: screen position constant within ± 0.002.
- The layer speed curves are in `camera_speed.png`, with a dashed line at 14.3 %W/s.

## Needs the Director
Whether the foreground parallax reads as depth or as strobing (at speed, with blur); the side and the screen direction for the sequence; lead room.
