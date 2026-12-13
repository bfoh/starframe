# PROOF 01 V2: QC report (OFFICIAL TIPSY TV, Impossible Perspective, path v8)

- **Date:** 21 Nov 2026.
- **Status:** awaiting the Director. Nothing here is approved.
- **Gate state** (`gates.json`, stage blocking): qc = **FAIL**, because CAM-EASE-ENDS-START fails by design (see 2.2). Five critic notes are recorded. Director: none.
- **Evidence labels:**
  - **MEASURED** = computed by a script, with its check ID.
  - **OBSERVED** = a critic saw it in the frames.
  - **INFERRED** = an explanation.
  - **VERIFIED** = a test reproduced it.
- AI critic notes are evidence. They are not approval.

## 1. What was delivered

| File | What |
|---|---|
| `PROOF_01_V2_7S_CLAY_24FPS.mp4` | Version A, neutral clay, 960x540, 168 frames (global 144–311), H.264 yuv420p |
| `PROOF_01_V2_7S_LIT_24FPS.mp4` | Version B, restrained lit (warm-white satin, navy world, red-left / gold-right grazing suns) |
| `PROOF_01_V2_CAMERA_PATH.png` | Top and side views over the real letter footprints; speed, acceleration, turn rate, pitch, heading, clearance, height, lens/FOV/focus, legibility proxy |
| `PROOF_01_V2_camera_log.csv/.json` | Every frame: location, rotation, pitch, heading, lens, FOV, focus, nearest letter, clearance, inside-solid test, speed, acceleration, turn rate |
| `PROOF_01_V2_LEGIBILITY_CONTACT_SHEET.png` | Spec frames (local 0, 36, 72, 95, 108, 120, 132, 144, 167), clay and lit rows, labels outside the picture; plus every 2nd frame from global 228 to 296 |
| `PROOF_01_V2_legibility_frames.md` | Per-frame legibility proxy table, global 228–296 |
| `PROOF_01_V2_LETTER_GEOMETRY_INSPECTION.png` | Front, high oblique, side, top, back, wireframe and silhouette views, plus the mesh-integrity table |
| `PROOF_01_V2_LOGO_COMPARISON.png` | Reference, trace overlays, front ortho vs crop, end frames vs crop, ambiguities A1–A5 |
| `PROOF_01_V2_PATH_TRADEOFF_STUDY.png` | v8 (delivered) vs the v9 and v9c studies (not delivered) |
| `PROOF_01_V2_scene.blend` / `_scene_clay.blend` | Lit and clay scenes as rendered (Blender 3.6.23) |
| `PROOF_01_V2_unresolved_defects.md` | Defects list |
| `PROOF_01_V2_director_review.md` | Director checkpoint |

- **Review packs** (normal speed):
  - `review/proof01_v8_clay/` and `review/proof01_v8_lit/`, each with review.mp4, every-frame strips, onion, motion, contact and CRITIC_BRIEF;
  - the lit pack also has compare.mp4 (clay | lit side by side).
- **Reproduce:** run `scripts/render_proof01_v8.sh`. It runs the renders, QC, sheets and review packs.

## 2. MEASURED

### 2.1 Legibility proxy

`word_legibility.py` ran on an object-ID pass rendered for every frame (320x180). Per letter, the score is in-frame share × unoccluded front-face share × foreshortening × size. The word score is the minimum over the five letters. Thresholds are practice values, so readability is INFERRED until people confirm it.

| Check | Value | Result |
|---|---|---|
| LEG-EARLY-WORD (max word score before global 240) | 0.00 | PASS |
| LEG-EARLY-PARTIAL (frames before 240 with ≥ 2 adjacent readable letters) | 0 | PASS |
| LEG-EARLY-MIRROR (back faces readable as a mirrored word) | 0.00 | PASS |
| LEG-FIRST (first run of 12 frames with word ≥ 0.5; target window 252–276) | **268 (11.17 s)** | PASS |
| LEG-LATE (minimum word score from 288) | 1.00 | PASS |

Readable letters by frame: 0 up to f246, 1 at f246–251, 3 at f252, 4 at f260–267, 5 from f268. The T resolves last: score 0.53 at f268 and 1.00 at f272.

### 2.2 Camera

`camera_qc.py --ease-ends --horizon up` on the v8 track. Camera-log values are per frame.

| Check | Value | Result |
|---|---|---|
| CAM-ACCEL-KICK / STEP-JUMP / JERK-KICK / ANG-KICK | no events | PASS |
| CAM-ROLL | 0.0° | PASS |
| CAM-EASE-ENDS-START | 0.10 | **FAIL, by design**: the excerpt starts mid-move, because the camera is already travelling at 6 s in the 21 s film. A start ease would put a stop into the middle of the film. |
| CAM-EASE-ENDS-END | 0.0001 | PASS |
| CAM-CROSSING (7-second pan rule) | 1.39 s | WARN: the peak turn crosses the frame in 1.4 s |
| HORIZON-MONO (up) | no events | PASS |
| HORIZON-VISIBLE | 0.42 | WARN: no horizon in the first 58% of frames (the camera looks up into the letters) |

| Camera-log value | Measured |
|---|---|
| Lens | 24 mm fixed, HFOV 73.74° |
| Focus | 14.5–65.2 m |
| Roll | 0 |
| Speed | 2.7 m/s at f144 → 10.7 at f235 → **27.3 max at f265** → 0.0 at f311 |
| Acceleration (magnitude) | two peaks: 27.1 m/s² at f238 (speed-up) and 27.2 at f288 (slow-down) |
| Turn rate (pan + tilt) | > 20°/s over f229–267; **peak 53.0°/s at f241** |
| Pitch | 56.6° up at f144 → 22° at f241 → 2.1° at f311 |
| Heading | 95° → 25° |
| Clearance to the letters | min **3.60 m** at f235; never inside a solid (parity ray test, all 168 frames) |
| Front-plane crossing (y = 0) | f235 (9.79 s) |
| Height | 0.8 m → 7.6 m |

### 2.3 Geometry and brand

- **Trace** (`logo_reconstruct`): TRACE-IOU 0.9981, boundary P95 0.25 px. **Clean outline**: IoU 0.9958, max move 0.436 px. All PASS.
- **3D front silhouette vs logo crop** (`silhouette_compare --align bbox`): SIL-IOU 0.9895, SIL-BOUNDARY-P95 0.485%, SIL-PRECISION 0.9949, SIL-RECALL 0.9946. All PASS.
- **Mesh integrity**, 50 checks, all PASS. For T, I, P, S and Y: 0 non-manifold, 0 boundary, 0 loose, 0 degenerate, 0 duplicate, 0 winding conflicts, 0 self-intersections, positive volume, scale applied.
- **Vertex/face counts:** T 62/62, I 32/32, P 792/891, S 1552/1742, Y 72/77.
- **Follow-ups the critics asked for** (`stages/motion/v8_lit_960/qc_brand_followups.json`):
  - **Letter tone.** T front-face median sRGB at f311:
    - clay (157, 158, 159), L\* 65.1;
    - lit (162, 157, 152), L\* 65.0, b\* 3.3;
    - logo fill (254, 250, 244), L\* 98.4, b\* 3.3.
    - **ΔE2000 lit vs logo = 22.7.** The letters render as light warm grey, not warm white. VERIFIED by this measurement; the critics' "putty / greige" note is confirmed.
  - **End-frame proportions (perspective).** Front-face heights: T 91 px, I 75, P 73, S 63, Y 56 at 320x180. **T:Y = 1.63.** The word spans 5.3–86.9% of the frame width, so it sits left of centre.
  - **Floor contact.** The S's bottom overshoot reaches **z = −0.236 m** (1.2% of cap height) below the floor plane, and the P reaches −0.006 m. These are the logo's optical overshoots, now sunk into the floor. VERIFIED from `letters_world.json`. This is probably the "dark mark under the S" a critic saw.
  - **Clipping (lit, all 168 frames).** Share of pixels with luma ≥ 254: **0.0** in every frame.
  - **Brightness swing (lit).** Mean luma 52.7 at f144 → **95.4 at f248** → 56.7 at f311. The largest frame-to-frame change is 3.22 levels, so it is gradual and not a one-frame flash. Whether it reads as a pump needs normal-speed viewing.

### 2.4 Media and cost

- **media_inspect, clay and lit MP4s:** PASS. 168 frames, 24 fps, 960x540, yuv420p, decodes cleanly, no black frames, no frozen frames.
- **Render cost** (Cycles CPU, 12 spp, denoise, motion blur, nice 19 on a shared Mac):

  | Pass | Median per frame | Range per frame | Total for 168 frames |
  |---|---|---|---|
  | Clay | 8.9 s | 4.8–24.6 s | 28.8 min |
  | Lit | 9.8 s | 6.7–19.2 s | 30.0 min |
  | ID pass (320x180) | | | a few minutes |

- **Stage note.** The 960x540 passes used the *motion* stage presets (12 spp, blur) at the pack's 960x540 size before any stage approval. `gate.py` reserves motion for after blocking approval; `bl.set_stage` only blocks final renders and sizes ≥ 1920/1080. This is reported, not hidden.

## 3. Critic notes (COOK review; evidence only, not approval)

Five zero-context critic reports are saved in `review/` and recorded with `gate.py record-critic`.

### 3.1 Reveal-timing test: too early or too late?

**Method.**
- **Blind critics A and B** saw every clay frame and were **not told the word**. They reported the first frame at which they could read it.
- **Specialist critics** (cinematography/story, modelling/brand, animation/lighting) were told the beat map and the hard limits, and saw both versions and the camera sheet.

| Source | First letter or fragment | Full word TIPSY |
|---|---|---|
| Proxy (MEASURED) | 1 letter at f246, 3 letters at f252 | 268 |
| Blind A and B (OBSERVED) | P at about f243; "PSY" at about f252 | first guess f261–264; **confident f267–270** |
| Cinematography critic (OBSERVED) | P bowl f243–246; "PSY" f248–250; "IPSY" from f252 | f264 with the T cut by the frame edge; complete f270 |
| Animation critic (OBSERVED) | "PSY"/"IPSY" from about f246 (10.3 s) | about f264–268 |

**Synthesis.**
- No source reads the word or any fragment before **240 (10 s)**, so the hard limit holds.
- Every source has the full word clearly readable by about f270 (11.25 s), well before 13 s. This is **on time** for "first sustained recognition near 11 s".
- The weakness all critics agree on is that the right-hand fragment "PSY"/"IPSY" reads from about **10.1–10.5 s**, 0.5–0.9 s before the T. The word is completed rather than discovered in one alignment, so it is "partially early", not "too early".

### 3.2 Defects reported by the critics

The table shows which critics reported each issue (B = blind, C = cinematography, M = modelling/brand, A = animation/lighting) and the measured status. Full details are in `PROOF_01_V2_unresolved_defects.md`.

| ID | Frames (global) | Issue | Critics | Measured status |
|---|---|---|---|---|
| D1 | 144–235 | 3.8 s of one lit slab and an overhead block, about half the frame empty sky; beats 1 and 2 look alike; reads as a drift, not travel | B, C, A | Speed 2.7–10.7 m/s, but clearance stays at 3.6–5.2 m with the T nearest in every frame (camera log) |
| D2 | 229–267 | All the change happens in about 1.2 s: turn, tilt, plane crossing and speed-up stacked; possible "whip" or "abrupt orbit" at recognition | C, A, B | Turn > 20°/s over f229–267, peak 53°/s at f241; accel 27 m/s² at f238; crossing at f235. VERIFIED that the peaks coincide |
| D3 | 246–267 | "PSY"/"IPSY" readable before the T; T resolves last | all | Proxy: 3–4 letters readable f252–267 |
| D4 | 246–281 | I reads as "1" (f246–263); T cropped into "Γ"/"7" at the left edge (f261–269); the T arm touches the edge until about f281 | B, M | Not measured (needs a viewer test) |
| D5 | 264–288 | The "authority" beat plays during a 27 m/s retreat; the word shrinks instead of holding | C | Speed 27 m/s over f255–270 (log) |
| D6 | 276–311 | Hero: T dominant, P/S/Y overlap, "TIPSy", word left of centre, horizon through the letters | M, C, B | T:Y 1.63; span 5.3–86.9% |
| D7 | all, lit | Letters read greige, not warm white | M, A | L\* 65 vs 98, ΔE2000 22.7. VERIFIED |
| D8 | all, lit | Red accent reads as a pink fringe on the bevels; gold not visible on the letters in the hero, only as an orange floor pool around f243–261 | M, A | Not measured yet (test: f311 with the red/gold suns off, difference image) |
| D9 | 236–260, lit | Brightness rises 81% and the hero is darker than the reveal | C, A | 52.7 → 95.4 → 56.7 mean luma; ≤ 3.2 levels per frame |
| D10 | 311 (geometry) | S sinks 0.236 m into the floor | M | VERIFIED (z min) |
| D11 | 173–233, lit | Possible render noise on the large smooth face (jagged pan-speed trace) | A | Not measured (test: high-pass difference f183 vs f184) |

**Corrections and limits.**
- No critic saw a cut, mesh swap, roll or zoom. The geometry stays constant: the modelling critic saw "no swap, morph or missing face".
- The clay "notch" in the near wall at f144–200 is the crossbar's cast shadow (OBSERVED by the lighting critic and consistent with the scene: the scene holds only the five letters and the floor).
- No critic watched video. Judgements of speed feel, whip, pump and noise crawl are left to the Director at normal speed.

## 4. Path study (not delivered)

`PROOF_01_V2_PATH_TRADEOFF_STUDY.png` compares three paths:

| Path | LEG-FIRST | Early-fragment check | Peak turn | Other | Opening |
|---|---|---|---|---|---|
| v8 (delivered) | 268 | PASS | 53°/s | | |
| v9 | 264 | **FAIL** ("IP" before 10 s) | 85°/s | | |
| v9c | 272 | PASS | 31°/s | clean frontal end; peak accel 38.8 m/s² | mostly empty sky from 6 to 9.5 s |

- v9c fixes the "1", the "Γ" and the S/P overlap, but costs the opening and adds acceleration.
- v9b probes, which turn inside the room, measured 55–134°/s.

The trade-off is a decision for the Director (director_review D-1).
