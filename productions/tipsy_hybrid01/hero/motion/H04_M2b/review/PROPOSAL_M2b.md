# H04 M2b: the minimum meaningful alternative (a proposal; nothing approved)

**Why it exists:** M1, the H03 route A→B→C, triggered the Part 6 stop condition (`../../H04_M1/review/STOP_REPORT_M1.md`).

**What M2b changes** (one structural change, nothing else):
- Instead of travelling past the row and pulling away, the camera **changes elevation round the word's centre with the whole word in frame**.
- Every front then turns towards the camera at the same rate, so the word arrives all at once.

**Unchanged:** the letters (C2 master), the start frame (H03 A), the end frame (H03 C, frontal at 5 m), 28 mm, one continuous camera, no zoom.

**What M2b gives up:**
- **The B low angle.**
- **Duration:** 10 s instead of 7 s. The Director's order allows studying duration; at 7 s this geometry measured 76 m/s and 80 deg/s.

**Proof:** Workbench clay, 640x360, 240 frames, 24 fps.
- Normal speed: `review.mp4`.
- Side by side with M1: `compare.mp4`.
- Moments: `moments.png`.
- Plots: `../H04_compare_M1_M2b.png` (speed, rotation, letter size, legibility, plan and side trajectories).

## The move, beat by beat (Director's Part 4 criteria)
| Time | Beat | Camera |
|---|---|---|
| 0–3.0 s | **Opening:** close on the S's curve (H03 A), then up and over the letters' tops: dark slabs with gold edges | rises 73 m to an apex 88 m above the word's centre; peak 40 m/s, 46 deg/s at f38 |
| 3.0–5.1 s | **Progression and recognition:** at the apex only the plan is visible (fronts edge-on). The camera floats forward and the plan tips, so the fronts swing into view together | steady 15–18 m/s, 11–13 deg/s |
| 4.21–4.50 s | **Recognition** (proxy): "..PS." → ".IPS." → **TIPSY** in 0.29 s | 17–18 m/s, 12–13 deg/s |
| 5.1–8.0 s | **Descent** to the frontal lock-up; the word keeps its size (radius 80 → 82 m) | peak 52.7 m/s, 35 deg/s at f156–157 |
| 8.0–10.0 s | **Final hold** at H03 C | 2.0 s static |

## MEASURED: M1 vs M2b (`qc/motion_metrics.json`, `qc/camera_qc.md`, `qc/legibility.md`)
| | M1 (H03 route) | M2b |
|---|---|---|
| Duration / path | 7 s / 126.7 m | 10 s / 199.1 m |
| First letters → full word (proxy) | 3.00 → 4.29 s (1.29 s) | 4.21 → 4.50 s (0.29 s) |
| Wrong word read first | "TIPS", 0.83 s (Y cropped) | none |
| Camera when the word completes | 50 m/s, 40 deg/s (at the speed peak) | 17 m/s, 12 deg/s (steady float) |
| Word readable while moving | 1.21 s | 3.29 s (float end + descent) |
| Final hold | 1.50 s | 2.00 s |
| Largest shrink rate | 0.565/s (linear size halves in 1.23 s) | 0.252/s (halves in 2.75 s), during the descent |
| Tallest letter, % of frame height | B 75.9 % → C 33.7 % | apex 21.9 % → reveal 30.4 % → C 33.7 % |
| Peak speed / rotation | 54.9 m/s / 45.9 deg/s | 52.7 m/s / 46.4 deg/s (in the rise) |
| Rotation above HFOV/7 (9.4 deg/s) | 103 / 168 frames (61 %) | 157 / 240 frames (65 %); the float runs just above the line (11–13 deg/s) |
| camera_qc | FAIL: CAM-ANG-KICK f62 (tilt reversal −33° → +8° → 0); CROSSING WARN 1.43 s | PASS: no kicks, eased ends, subject in the safe box; CROSSING WARN 1.41 s. Not flagged but MEASURED: a smooth 2° tilt reversal at the apex (pitch −87.2° → −89.0° at f66 → −87.0°), found by the AI viewer |
| Closest approach | 1.86 m (Y, f36) | 4.34 m (S, f1 = the H03 A start) |
| Largest single front in frame | 44.6 % | 24.9 % (S, f1) |
| word_legibility | EARLY-WORD FAIL, EARLY-PARTIAL WARN 5, FIRST f104 FAIL (window 108–132) | EARLY checks PASS; FIRST f109 recorded **FAIL** against a window of f68–92 (see note) |

**Note on the LEG-FIRST window:**
- I ran M2b's legibility check with the target frame left over from M2 v1 (f80). That is my parameter error.
- The design puts the reveal in the float, f73–f123, and f109 lies inside it.
- I have **not** re-run the check with a window chosen after seeing the result. The recorded FAIL stands, with this explanation.

## My critique (OBSERVED = in the frames; INFERRED = interpretation)
1. **Recognition.**
   - MEASURED: simultaneous, slow and with no wrong word.
   - OBSERVED: from f090 (3.7 s) the bottoms of all five letters show under the dark tops. To my eye the word is guessable there, ahead of the proxy.
   - INFERRED: the recognition is a deliberate moment because the camera is floating and the fronts open like a page. This is the structural change the order asked for.
2. **Opening.**
   - OBSERVED: f001 is still the H03 A frame, close on the S's curve and gold bevel.
   - INFERRED: the Director's A note ("avoid showing a clearly recognizable S silhouette too early") applies here unchanged. The rise over the tops (f025–f049) is abstract and could carry the curiosity instead.
3. **Scale: the main weakness.**
   - MEASURED: the tallest letter is 22–36 % of the frame height from the apex to the end.
   - OBSERVED: seen from 80 m above, the row reads as an object on a table.
   - INFERRED: M2b trades M1's low-angle monumentality for a clean reveal; nothing in it says "immense" except the opening's closeness.
4. **Rise.**
   - MEASURED: 46 deg/s peak, with the plan spinning as the camera yaws 78°.
   - INFERRED: likely to judder at 24 fps without motion blur.
5. **Descent.**
   - MEASURED: 52.7 m/s after the reveal.
   - INFERRED: it may read as a swoop that lands, or as a rush. That needs a normal-speed viewing by the Director.
6. **End.**
   - OBSERVED: the same C frame as M1.
   - INFERRED: the AI viewer's M1 note ("reads like a slide rather than a monument") applies equally. C is kept because the Director kept it provisionally.

## What it would take next (not started; each needs the Director)
- **Scale:** end the descent lower than C (camera at about 2 m, slight up-tilt), or let the float pass closer over the tops. Both change C or the reveal geometry.
- **Opening:** start above the S's top instead of on its face, so the S's silhouette is not shown first.
- **Duration:** 10 s now; a 9.5 s timing measured 57 deg/s in the rise (planning calculation, not rendered).

## AI viewer (`AI_VIEWER_M2b.md`; NOT word-blind, not human)
- **Its reading:**
  - "**All at once**… all five faces open together"; no wrong word;
  - first letter f091 (3.75 s), confident TIPSY f103 (4.25 s);
  - it suspected the word from its project context, so these times are optimistic.
- **Its answer to "conventional letter-by-letter pull-back?"** "**No**… But the last third… is a conventional logo landing, and the first third is 'travelling past giant surfaces'."
- **Its main problem:** the scale beat. "A distant, nearly flat overhead view… the sculpture reads small." The reveal is "soft, like a slow dissolve", and "the camera's energy is spent after recognition".
- **Also:**
  - a likely "barrel roll" in the rise (f25–f61);
  - the horizon sweep (f163–f175) "may read as a wipe" (MEASURED: 49 % of frame height in 1 s);
  - "three pieces stitched together".

## The trade-off this proof exposes (a decision for the Director)
MEASURED across M1, M2b and Proof 02 (lesson "Coplanar complete letters cannot all resolve at once while the frame crops the word"):
- **Simultaneous recognition** needs the whole word in frame. With the word 84.6 m wide at 28 mm, that means about 66–80 m away, where the letters are 22–36 % of the frame height.
- **A sense of immense scale** needs the camera close and low, where the frame crops the word, and the reading then builds up piece by piece.
- Retiming moves *when* things happen, not this trade-off. Without a zoom or a focal change (both excluded by the order), the scale beat and the recognition beat cannot be the same image.

**Minimum options** (none built; each needs the Director):
1. **M2b as the structure.** Carry scale in the opening and rise. End lower than C (camera about 2 m, slight up-tilt) for monumentality at the lock-up. This changes C, which the Director kept provisionally.
2. **M2b plus a low pass first.** Fly close and low along the letters' tops (fronts edge-on: scale without legibility), rise to the apex with the fronts still hidden, then tip over. This is the viewer's suggestion, adds about 2 s and has the same distance at the reveal.
3. **Stay with a low, monumental route** (as M1) and accept a sequential reading, but in reading order: T first, whole letters, no wrong word, the last letter on a camera accent. This is the Proof 02 lesson's fix. It is a choreographed build-up, not a simultaneous discovery.
