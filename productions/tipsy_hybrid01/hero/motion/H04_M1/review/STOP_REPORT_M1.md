# H04 M1: the H03 route A→B→C in motion: STOP REPORT (Director's H04 order, Part 6)

**Result:** the stop condition is **triggered**. M1 reads as a conventional letter-by-letter pull-back:
- the word builds up S → PS → IPS → TIPS → TIPSY;
- it reads "TIPS" for 0.83 s first;
- the full word arrives at the fastest, most-rotating moment of the shot.

Following the order, I have not disguised this with lighting, atmosphere or Seedance. The minimum meaningful alternative is M2b (`../../H04_M2b/`).

**Proof:**
- Workbench blocking (value-coded clay), 640x360, 168 frames, 7 s, 24 fps.
- One continuous camera at 28 mm, no zoom.
- The route is H03's A→B→C as modelled in `diagrams_h03.route`, retimed by arc length:
  - A at 0 s;
  - B at 2.5 s (5 m/s pass);
  - C at 5.5 s;
  - hold to 7 s.
- Files: `review/review.mp4` (normal speed), `review/moments.png`, `review/strips/`, `qc/motion_curves.png`, `qc/camera_path.png`, `qc/camera_speed.png`.

## Recognition timing (Part 5)

The three sources are kept apart. **No human blind viewer was available**, so that column is still open.

| Event | Proxy (MEASURED, ID pass, `word_legibility`) | AI viewer (stills every 0.25 s, **not blind**: knew "TIPSY" from session context) | Human blind viewer |
|---|---|---|---|
| First recognisable letter | f073, 3.00 s: S | f067, 2.75 s: S (medium) | not run |
| First partial word | f078, 3.21 s: "PS" | f073, 3.00 s: "TIPS" | not run |
| Wrong word read first | "TIPS" from f084 to f103 (3.46–4.25 s, 0.83 s), Y cropped at frame right | "TIPS", f079–f096 | not run |
| First confident TIPSY | f104, 4.29 s (word score 0.82, held for the next 12 f) | f103, 4.25 s | not run |
| Word visually stable | word score 1.00 from f109 (4.50 s); the camera moves until f133, so 1.21 s of the readable word is in motion | all five letters fully in frame from f109 | not run |
| Final hold | f133–f168: **1.50 s** | "borderline" | not run |

**Speed at recognition** (MEASURED): 50 m/s and 40 deg/s at f104. The speed peak is 54.9 m/s at f97. The rotation peak is 45.9 deg/s at f94.

**Discovery:** piece by piece, near to far:
- S, P, I, T read in that order, as the camera swings round the row end;
- the Y is nearest but is cropped, so it comes last.

## B→C: does the monument shrink rapidly? Yes (MEASURED)

| | at B (f061) | at C (f133) |
|---|---|---|
| Letters' share of frame | 0.466 | 0.152 |
| Tallest letter, % of frame height | 75.9 % | 33.7 % |
| Camera to word | 45 m | 82 m |

Largest shrink rate: 0.565/s at 3.25 s. At that rate the linear size halves in 1.23 s. It falls while the camera is accelerating towards its 54.9 m/s peak.

As ordered, I have changed neither the focal length nor added a zoom.

## Measured camera behaviour

| Check | Value | Note |
|---|---|---|
| Path | 126.7 m (A→B 35.4 m, B→C 91.3 m) | |
| Peak speed / rotation | 54.9 m/s (f97) / 45.9 deg/s (f94) | |
| Rotation above HFOV/7 (9.4 deg/s, judder rule of thumb) | 103 of 168 frames (61 %) | |
| CAM-CROSSING | 1.43 s (WARN vs 7 s) | |
| CAM-ANG-KICK | f62 | at B the tilt reverses: pitch −33° → +8° → 0 (the route model gives zero pitch rate at B with opposite curvature) |
| Closest approach | 1.86 m (f36, Y) | no clipping |
| Largest single front in frame | 44.6 % (S, f18); any face 54.3 % (S, f23) | near-wipe passes at f019–f041 (AI viewer, OBSERVED; matches these values) |

## Cinematography critique (mine; OBSERVED = in the frames, INFERRED = interpretation)

1. **Opening.**
   - OBSERVED: f001 is close on the S's curve and gold bevel. The proxy reads nothing until f073.
   - INFERRED: the curve already says "a letter" to anyone, though not which one. The AI viewer found it "murky rather than curious". The darkness is the blocking clay plus the scene's dark sides, not a lighting decision.
2. **Progression.**
   - OBSERVED: f019–f041 brush past the S and Y at 1.9–5.5 m with 29–33 deg/s of rotation. B (f061) is the one composed image: the row standing out of the floor, seen along its length.
   - INFERRED: the camera passes the sculpture rather than discovering it. The B image arrives oblique and leaves within a second.
3. **Scale.**
   - MEASURED: strongest at B (tallest letter 75.9 % of the frame) and lost by C (33.7 %).
   - INFERRED: the end gives back the scale the middle built. The AI viewer: "reads like a slide rather than a monument."
4. **Recognition.**
   - MEASURED: sequential and near-to-far, with a wrong word ("TIPS") first, at peak speed.
   - INFERRED: not a deliberate moment; the word assembles as the camera backs away. For a brand name, the "TIPS" crop is a real risk.
5. **Final hold.**
   - MEASURED: 1.5 s.
   - INFERRED: short for a lock-up that only became stable at 4.5 s.
6. **Continuity.**
   - MEASURED: the tilt reversal at B (ANG-KICK f62).
   - INFERRED: it reads as two moves joined at B, which is also the AI viewer's reading.

**Why retiming cannot fix it** (INFERRED, from the geometry; the measured reading order agrees):
- All five fronts lie in one plane (y = 0).
- A camera that comes round the end of the row sees the fronts foreshortened in order of distance, so they become readable near to far.
- Retiming changes when that happens, not the order.
- A simultaneous discovery needs every front to turn towards the camera at the same rate. That means a change of **elevation** with the whole word already in frame, or a frontal approach.
- M2/M2b tests the elevation version.

## What this report does not claim
- No human blind viewer has seen M1. The AI viewer is not blind and its times are optimistic.
- Workbench clay judges choreography and staging only, not light or material.
- Nothing here is approved.
