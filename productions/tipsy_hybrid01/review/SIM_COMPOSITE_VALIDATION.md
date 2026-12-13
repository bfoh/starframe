# Simulated-composite validation report: H01 (final for this round, 22 Nov 2026)

**What this does and does not show.** Every result here comes from a **simulated** plate: the Test A Blender frames,
warped by a 2.5 px "breathing" field and regraded cooler and brighter (`scripts/simulate_plate.py`). It shows what our
QC and compositing tools do with letter drift on real pilot frames. **It does not show that actual Seedance footage
will be compatible.** A real plate can differ in camera path, lighting, reflections, occlusion and timing, and none of
those were simulated.

## Results (MEASURED; `hybrid_qc` against the Test A beauty; outline drift in px at 1280x720)
| Version | Method | COMP-IDENTITY-EXACT | HQ-IDENTITY worst-frame p95 | Worst by segment: f1–24 / f25–84 (fast move) / f85–100 / f101–120 (hold) | Frames > 0.5 px | Review video |
|---|---|---|---|---|---|---|
| raw plate | none | — | **4.6 px FAIL** (capped by the ±3.5 px search) | — | — | `qc/hybrid_sim_plate_v2_sbs.mp4` |
| v1 | sharp ID masks, threshold 20/255 (superseded) | PASS (0) | not measured with the new check | — | — | `qc/hybrid_sim_composite_v1_sbs.mp4` |
| **v2** | sharp masks at 50 % coverage + 0.8 px feather, whole letters from Blender, sides gain-matched | **PASS (0)** | **1.86 px FAIL** | 0.53 / **1.86** / 0.29 / **0.13** | 26 / 120 | `qc/hybrid_sim_composite_v2_sbs.mp4` |
| v3 | v2 + 6 px "clean ring" refilled from the plate | PASS (0) | 3.54 px FAIL, **worse** | 0.33 / 3.54 / 0.82 / 0.62 | 60 / 120 | `qc/hybrid_sim_composite_v3_sbs.mp4` |
| v4 | v2 with a soft alpha rendered with the beauty's motion blur (32 spp, not denoised) | PASS (0) | 2.47 px FAIL | 1.76 / 2.47 / 0.32 / 0.13 | 35 / 120 | `qc/hybrid_sim_composite_v4_sbs.mp4` |

In every version, the HQ-CAMERA, HQ-FLICKER and HQ-LIGHT-CONT checks PASS, and HQ-IDENTITY-TONE is 0.0 (the identity
pixels are exact).

**Best of this round: v2.**
- The identity pixels are exact.
- Drift is small in the hold and settle (≤ 0.29 px) and large only during the fast move.
- The "repaired composite" I pointed you to in checkpoint H01 was v3, the version with the clean ring (I cannot tell
  which file you actually watched). v3 measured worse than v2 at the letter edges, although it looked coherent at
  review scale.

## Remaining edge contamination (identified)
1. **The plate's own letters show outside the Blender outline during fast motion.** This is the main issue.
   - OBSERVED at f43 (`qc/hybrid_sim_composite_v4_sbs.mp4`, around frame 43, x≈965 y≈445): the gold bevel band is
     doubled. Blender's edge is in place, and the plate's edge, shifted about 3 px, is still visible below it.
   - MEASURED: in the 4 px ring just outside the soft alpha at f43, mean |composite − Blender| is 0.053 and p99 is
     0.58.
   - The composite only replaces pixels inside the Blender alpha. Whatever the plate draws outside it stays.
2. **Refilling a ring around the letters (v3) removes Blender's own edge light.**
   - The bevel glints and the blur trails that extend past a 50 % mask are wiped too.
   - OBSERVED at f40: a corner highlight disappears and the corner reads as clipped.
   - Status: the tool option stays OFF by default and is marked "experimental, not validated".
3. **The soft motion-blur alpha (v4) adds speckle.**
   - A 32-sample alpha that is not denoised mixes plate and Blender pixels at random at the edges (OBSERVED: a grainy
     bevel band at f43).
   - The opening frames got worse: f1–24, 0.53 → 1.76 px.
   - INFERRED: a denoised or higher-sample alpha would remove the speckle but not item 1.
4. **Cause found but not fixed:** the ID masks are sharp while the beauty has motion blur. That is why drift
   concentrates in f25–84 for every version (MEASURED pattern; the cause is INFERRED from it).

## Tracking limitations
- **Tracking was not tested.**
  - The simulated plate uses exactly the Blender camera by construction (HQ-CAMERA 0.011 %W).
  - A real Seedance plate must be measured for camera agreement first. If it does not agree, the Blender letters will
    slide on it, and no compositing step fixes that.
- **First+last-frame generation (B3) is unlikely to register,** because its in-between camera is the model's own
  (INFERRED, not measured).
- **HQ-CAMERA's limits:**
  - It measures 2D image shift from textured tiles away from the letters.
  - It has not been tested on parallax, lens changes or rolling differences.
  - A plain sky gives it little texture to measure.

## Colour mismatches
- **Environment.**
  - The simulated plate is cooler and brighter than Blender. MEASURED environment mean RGB:
    - f1: Blender (0.029, 0.030, 0.068) against plate (0.037, 0.040, 0.084);
    - f120: Blender (0.160, 0.118, 0.144) against plate (0.164, 0.128, 0.165).
  - The Blender letters were lit for Blender's world, not the plate's, so their light no longer matches the new
    surroundings.
  - This is exactly the risk with a real Seedance sky.
- **Sides.**
  - The gain matching of the creative faces hit its clamp: 1.075–1.15 against a range of 0.85–1.15.
  - So the sides were raised as far as allowed, and the match was still limited.
- **Fronts.** The identity fronts are never altered (tone 0.0). They therefore cannot adapt to a different plate
  light, by design.

## What would likely solve contamination (proposals for Gate B; NOT tested)
1. **A letter-free plate.**
   - Ask Seedance to edit the guide *removing* the letters, so it returns only the environment. Then the Blender
     letters go onto a plate with no competing letter edges.
   - Risk: the model must invent the background and reflections behind the letters.
2. **A guide with neutral letters.**
   - The letters become a flat holdout tone in the guide, so whatever Seedance draws there is easy to key and replace.
3. **A denoised, motion-blurred alpha** at the beauty's sample count.
4. **Lower letter-edge speed** in the camera design. Most contamination is in the fast move. This becomes a choice in
   the new shot plan.

## Tool changes this round (all in `.claude/skills/blender-seedance-cinematic-pipeline/`)
- `hybrid_qc.py`: HQ-IDENTITY is now outline drift in px. The old IoU ratio is kept as information only.
  - The old IoU passed the 2.5 px breathing plate.
  - Tests: a 2 px slide fails at 2.03 px; an exact identity on a noisy plate passes at 0.38 px.
- `composite_identity.py`:
  - `--alpha` for soft motion-blur coverage;
  - `--clean-ring` default OFF (experimental).
- `hybrid_io.py`: frames are read lazily.
  - The QC used to hold 2.8 GB of float frames.
  - On a 99 %-full disk this coincided with free space falling 3.3 → 2.2 GB (swap; INFERRED).
- `build_kit.py`: ID masks at 50 % of each region's own value.
- Lessons recorded:
  - the identity IoU missed the breathing;
  - the bevel-depth silhouette target.
  - One correction: my earlier claim that the clean ring was "VERIFIED" was wrong. It rested on a test that refilled
    the ring with Blender's own pixels, so it was circular. This report replaces that claim.
