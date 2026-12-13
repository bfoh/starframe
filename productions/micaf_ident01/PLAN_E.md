# PLAN E: MICAF STUDIOS ident 01, Direction E "FIRST LIGHT" (development)

Written 4 Dec 2026, after the Director's answer to "Should Direction E go forward as the new direction?":
**"Yes, develop E"** (recorded in `notes/DIRECTOR_NOTES.md`).

- **Status: PROPOSAL in development.** "Yes, develop E" chooses the direction; it is not a gate approval. Nothing is
  approved, no gate is recorded, no money is spent. The motion stage (480×270, blur), look-dev and the final render
  each wait for the Director's own words.
- **E has its own gates: `direction_e/gates.json`** (run every E job with
  `export SF_GATES=$PWD/direction_e/gates.json`). The production's `gates.json` still carries the 3 Dec approvals
  "Yes, skip to final" on all four stages; they were given for a 1080p render of **v14** and do not apply to E.
  With E's own file, `bl.set_stage` and `bl.guard_resolution` refuse E's motion, look-dev and final stages until
  the Director approves them for E.
- **Wording:** the studio name is exactly **MICAF STUDIOS**, from the traced artwork, never retyped.
- **Labels:** MEASURED (a script or pixel count produced it) · DERIVED (computed from measured values plus a stated
  assumption) · DESIGNED (a chosen value, not physics) · OBSERVED / INFERRED (what a frame shows / what that suggests).
- **Read before planning:** the concept `storyboard/E_FIRST_LIGHT.md` and its two critics (`storyboard/review_e/`);
  `lessons/INDEX.md` for whip, pull-back, Catmull-Rom, parallel travel, flash, clay, frustum; `stages/README.md`; the
  cinematography workflow (`.claude/skills/cinematography/SKILL.md`: plan → `track.json` → `camera_qc` before render).

## 1. The idea (unchanged from the board)
> At first light a field of 1,247 sleeping mirrors turns over, one wave, and gathers the sun onto a dark metal M on a
> black stele; the M heats until its glow is the brand's own red-to-orange, the last mirrors strike its two cuts
> white, and the world stops down to the logo.

## 2. What development changes from the board

| Board (render 2b) | Development (blocking E_v01) | Why |
|---|---|---|
| E02 flash **posed**: the first mirror was rotated to send the sun into a lens off its sweep plane | The lens **ends on the first mirror's real reflected ray** at 4.0 s, solved from the field: (0.193, −210.926, 7.907), 19.6 m from the mirror, 13.29° up (MEASURED, `plan.json`; ψ = 0.012° at 4.0 s) | critic 2 and the physics table: no pose |
| E02 → E03: the camera turns ~180° to follow the light (≈128°/s) | **A hidden cut inside the flash at 4.0 s**: shot 1a ends in white, shot 1b starts in white, looking the other way, along the light | lesson 2026-11-21 (big turns land as a whip); the study's joins hide inside a white-out (T-EDIT-05, T-GRADE-08) |
| E01 an 85 mm still low across the rows | **S1a**: a 35 mm push of 35 m over four sleeping rows toward the sunrise (ease-in sine: drawn toward the light) | the wave and the flash need the first mirror in frame |
| E03/E04 two stills | **S1b**: one move, rising early and swinging left (x 1.8 → −70, z 7.2 → 42) so the beams read as converging, still moving at the cut | critic 2: E04 near frontal |
| E05 POV still | **S2**: dead still, 1.0 s, from the M's face, −3 EV | the study: a hold is dead still or visibly alive |
| E06–E09 four lenses (35, 50, 70, 85 mm) | **S3**: constant 85 mm and the lock-up's own orientation (zero rotation); distance 24 m → 117 m on log distance, landing min-jerk at 12.0 s; a 3 m truck right easing to 0 | lesson 2026-12-04 (an ease softer than cubic does not land); no dolly-zoom, nothing can whip |
| Per-panel switches at −5 EV (cut boost, glare mix) | **Continuous** in exposure (`smooth(−6.5, −3.5, EV)`) | a switch is a pop in a moving picture |
| Type on/off | Type fades in 13.15–14.40 s (display-linear), out 16.70–17.20 s | T-EDIT-01: camera lands → type → hold → exit |
| E12 g 0.84 | The M cools to true black by 17.95 s (right edge reaches 600 K), the cuts last | first and last frames true black |

## 3. Shots (24 fps; frame f is t = (f − 1)/24; every cut on the 120 BPM half-second grid)

| Shot | Frames | Time | Camera (world metres; the stele at the origin, the field on −Y) | Curve | Governing rule |
|---|---|---|---|---|---|
| S1a FIRST LIGHT | 1–96 | 0.0–4.0 | 35 mm, (0.6, −176, 6.6) → the flash point; looking −Y, pitch −1.5° → −7° | position: ease-in sine; pitch: min-jerk | lens on the measured ray; travel over rows (not along them) |
| hidden cut | 96/97 | 4.0 | inside the white veil (0.63 on f96, 1.0 on f97–98; MEASURED from ψ) | — | T-EDIT-05 |
| S1b THE WAVE / THE FAN | 97–168 | 4.0–7.0 | 24 mm, (1.8, −225.5, 7.2) → (−70, −236, 42) at 7.4 (cut at 7.0); target (0, −20, 30) → (0, −70, 18) | x, y, target: min-jerk; z: ease-out (1 − (1−u)^2.2) | ≤ 30°/s turn (MEASURED 14.0°/s) |
| S2 A THOUSAND SUNS | 169–192 | 7.0–8.0 | 20 mm, POV_M (2.5, −2.95, 54.5) → (−2, −120, 20), still | — | dead still |
| S3 KINDLING → LOCK-UP | 193–432 | 8.0–18.0 | 85 mm, the lock-up direction (+Y); distance 24 → 117.2 m; offset (3, 0, 2.1) → 0 | s = 0.85·minjerk + 0.15·ease-out cubic on log distance, landing 12.0 | pull-back lesson; hold dead still from 12.0 |

## 4. The light's schedule (all DESIGNED unless marked)

| Quantity | Schedule |
|---|---|
| Sun elevation | 0.25° → 1.0° by 3.4 s (min-jerk): a **time-lapse liberty** (about 100× the real rate) so the sun clears the ridge in the opening; the aims assume 1.0°, reached before the first mirror rises |
| Mirrors | the board's wave unchanged: first turn 2.1 s, 2.0 s min-jerk each, last lock 11.3 s; worst aim miss 0.159 mm (MEASURED) |
| Flash veil | V = exp(−(ψ/1.6°)²) before the cut, ψ the exact angle between the first mirror's ray and the lens; white for 2 frames after the cut; decay τ = 0.2 s, zero by 4.9 s. Warm white, screen blend. Timing MEASURED, look DESIGNED |
| Heat | g = 0.5 + 0.5·minjerk((t − 7.4)/3.2); T = (850 + 650x)·g; the cuts dark until their mirrors' median lock (upper 10.586 s, lower 10.977 s), then 2,200 K over 0.3 s |
| Emission scale k_bloom | 0.25 (8.0) → 0.55 (9.4) → 1.6 (11.0–12.4) → 1.0 (13.15) |
| Surface variation nz | 0.06 (8.0) → 0.04 (9.4) → 0.015 (11.0) → 0 (12.0) |
| Beams (2D pass, the board's) | gain 1.0 in S1; 0 in S2; S3 0 → 0.6 (9.6–11.0) → 0.96 (12.0), then killed by the stop-down |
| Exposure | 0 EV; −3 EV in S2; **stop-down** 0 → −10 EV linear in stops, 12.0–13.15 s (the M's emission is scaled by 2^−EV, so it stays put while the world goes black; at −10 EV the M is the brand's colours) |
| Type | display-linear fade in 13.15–14.40 s; out 16.70–17.20 s |
| Exit | g × (1 − 0.6·minjerk((t − 17.0)/0.95)); cuts × (1 − 0.75·minjerk(…)); the left edge goes black first, the right last |
| Opening | fade up from black 0–0.6 s |

Name fully readable at 14.4 s = 80 % of 18.0 s (the study's long-ident band 74–80 %); type hold 14.4–16.7 s = 2.3 s
(the study's 2.2–3.9 s); exit 0.5 s type + 0.95 s heat.

## 5. Stages and what each must prove

| Stage | Size | Questions | Checks (IDs) |
|---|---|---|---|
| **Blocking E_v01** (now) | 384×160 (2.4:1), 8 spp + OIDN, Cycles CPU, Standard view; no clay (the light is the concept; lesson 2026-11-20 clay/volumes) | Does the wave read as one gesture? Is the flash real and the join hidden? Does S2 read as the M's point of view? Does the gradient arrive as heat? Does the world go to black with no join? | CAM-* per shot (`camera_qc`), cut list (`cut_qc`), E-FLASH (ψ at the cut, veil on f95–f98), E-JOIN (mean luma f96/f97), E-SIL (last lock-up frame vs the board's E11 lock-up), media (first/last black, frame count), video_motion, E-PSE (approximate flash count, not a certified test), render cost |
| Motion | 480×270, blur | weight of the mirrors' turn; the pull-back at speed | waits for the Director |
| Look-dev | stills ≤ 960×540 | mirror backs that read as machines (not tables/benches); the E05 green blob; ground and sky; beams in shot 3 | waits for the Director |
| Final | 1920×1080 | — | only after `gate.py approve … final` with the Director's words |

## 6. Known risks carried into the proof
1. **The rows read as tables or benches** (critic 2 on E01; OBSERVED again in the blocking frames): flat slabs on single
   posts. A look-dev question (a truss on the bronze backs, a drive head), not a blocking one.
2. **Shot 3's arriving beams read as straw/scribble** near the M (OBSERVED on the board and at 11–12 s here).
3. **The flash is short.** The ray reaches the lens on the mirror's slow last degrees (12°/s), so the real glint is 2–3
   frames; the veil carries the event. A designed dwell (the mirror easing through the angle) is the alternative.
4. **Solar-plant reading.** No tower; a stele, bronze, one sun; the critic is asked again.
5. **S1b crosses the frame in 5.3 s** (camera_qc WARN, rule of thumb ≥ 7 s at full size; MEASURED). Watch for
   judder at the motion stage.

## 7. Open decisions (carried; D-E1 answered)
- **D-E2.** Setting: African desert at dawn (inspiration only) or neutral.
- **D-E3.** Three shots with the reverse from the M (built here) or one take.
- **D-E4.** A dark M for the first ten seconds.
- **D-E5.** The mirrors' stylised 2.0 s turn.
- **D-E6.** Length 18.0 s and the cut-downs.
- **D-E7.** Sound: the kept `micaf_sound` (its README: reuse needs the Director's words for this film) or a fresh
  score. The blocking proof is **silent**; its cuts sit on a 120 BPM grid.
- **D-E8.** On black, the cuts white (built) or black.
- **D-E9 (new).** The flash: a 2–3 frame real glint carried by a designed white veil (built), or a designed dwell.
- **D-E10 (new).** The sun's time-lapse rise in the opening (built), or a sun already up.
