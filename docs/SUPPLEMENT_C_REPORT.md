# Cinematic Excellence Library: supplement report (Part F), 20–21 Nov 2026

**Bottom line.** All five production skills are built and tested (185 tests pass, 1 skipped). Three of them
were benchmarked on the real HOME MADE logo, traced from the approved image, and revised round by round
against zero-context critics and new measurements:

| Benchmark | Current proof | Rounds |
|---|---|---|
| Letter arrival | c1 v6 | 6 |
| Emblem reveal | c2 v6 | 6 |
| Light-to-object | c4 v4 | 4 |

Every round fixed what the previous critic saw and the measurements confirmed. Every round's critic still
found something. **Nobody has watched any proof at normal speed**, so nothing is "demonstrated", approved
or production-ready.

I did none of the following: a full film, a final render, paid generation, purchases, or downloads of
third-party archives. After Effects is not installed and cannot run on this Mac.

Evidence words:
- **MEASURED**: a script produced the number.
- **OBSERVED**: frames were looked at (strips, contact sheets, single frames; never normal-speed playback).
- **VERIFIED**: an A/B or a reproduction confirmed the cause.
- **INTERPRETATION**: artistic judgement, the Director's to accept or reject.

## 1. Research findings (Part A)
Full reports with line-level citations are in `research/`.

| Source | What was actually read | Key verified findings |
|---|---|---|
| MA Editz: [maeditz.com](https://maeditz.com) + 3 listing pages | The 4 pages and 11 linked Videohive item pages (10 OK, 1 HTTP 410). **No .aep, timeline, keyframe or preview video was opened.** | 46 intros listed (only 1 named). The 11 singles are paid Videohive items ($10–$26) re-hosted as `<VideohiveID>-…-ShareAE.com.zip` (INFERRED: unlicensed copies; nothing downloaded). Envato's Regular licence forbids redistribution "with source files". "No Plugins Required" is boilerplate; one item needs Element 3D + Optical Flares (paid). Usable as ideas only: specular sweep over a bevelled 3D logo, line-trace-then-fill, slow push-in into a held lock-up. Avoid: RGB glitch, flare spam, over-glow, particle gather. Studying the official Videohive previews frame by frame needs your go-ahead. |
| [claude-animation-skill](https://github.com/DisturbedMediaGroup/claude-animation-skill) | All 16 files, commit f7db48f | MIT, bpy only, Blender 4.2. Five bugs found (focus drift, Damped Track roll (computed, not reproduced), dolly zoom assumes subject at origin, turntable drops rotation, 9 % assembly overshoot). Worth re-implementing: log lens ramp, true dolly zoom, crane aim follow, rack focus with holds, framing/pacing checks. |
| [blender-skills](https://github.com/kevinbadi/blender-skills) | All 24 files, commit b2f0f81 | **No licence** (ideas only). Blender 5.x, forces GPU and 1920x1080, deletes the scene, executes unescaped arguments, uses paid Meshy AI. High risk. Adopted idea only: the loop-seam rule. |
| [escapement](https://github.com/Leonxlnx/escapement) | Shot code, notes, shot list, EDL, commit 02cf7a4 | MIT. Blender 5.2 EEVEE on Windows. Worth adapting: shot list + EDL as data, a resumable render queue that renders only frames the edit uses, handoff contracts checked on both sides of a cut, mesh bevel instead of curve bevel at acute corners. Its own AI director scored acts 3.5–5/10. |
| [blend-logo-anim-creator](https://github.com/plastdrake/blend-logo-anim-creator) | Code + docs, commit cc93323 | MIT. Blender ≥ 4.2. Adapt: settings registry, beats as fractions + guaranteed hold, regression tests. Rejected: spacing by ink width (destroys kerning, brand rule 6), elastic overshoot, a style that never holds. |
| [aftereffects-mcp](https://github.com/solomondivyananth/aftereffects-mcp) (A), [cc-mcp-public](https://github.com/epol1/cc-mcp-public) (B) | Code and docs, commits 2ed4265 / cc7ec2b | A: MIT, HIGH risk as shipped (arbitrary ExtendScript eval on by default, an off-switch bypass, an unrestricted output path). B: no licence, HIGH risk (model-written code runs unsandboxed in Node, Windows only). |

**Contradictions recorded by the catalog pass.** Several "gaps" the reports named already exist
here (shot_rigs, cut_qc, title_comp, loop_turntable). The escapement notes disagree with its code.
And our own `motion_plan.arrival` defaulted to an overshooting ζ 0.5 while the docs require critical
damping for lock-up neighbours. **Fixed:** the default is now ζ 1.0; every caller already set ζ explicitly.

## 2. Security and licensing
| Repo | Licence | Risk | Decision |
|---|---|---|---|
| claude-animation-skill | MIT | low | ideas re-implemented, no code imported |
| blender-skills | none (all rights reserved) | high | ideas only; nothing copied or run |
| escapement | MIT | low | ideas re-implemented; not run (Blender 5 / Windows) |
| blend-logo-anim-creator | MIT | low | ideas re-implemented; not run |
| aftereffects-mcp (A) | MIT | HIGH as shipped, MEDIUM after patches | **not installed** (AE absent; gates G1–G6 in `research/after_effects_integration.md` §9) |
| cc-mcp-public (B) | none | HIGH | not installed; two ideas only (write-then-read-back, half-frame curve sampling) |
| MA Editz files | unclear; likely unlicensed re-hosts of paid items | n/a | **nothing downloaded**; no legitimate free route found |

No third-party code was copied into STARFRAME. Every new script is original, written in this
workspace, with the inspiration cited.

## 3. Techniques worth adopting
The catalog (`catalog/CATALOG.md`, 57 entries) holds 28 researched candidates, 10 rejected techniques and
19 STARFRAME techniques. `tools/catalog.py` enforces the evidence ladder: "demonstrated" needs a recorded
normal-speed review, and there is none yet. Highest value first:

1. **SF-LETTER-ARRIVAL.** It answers the HOME MADE "are the letters 3D?" finding.
   - Each letter approaches along the render camera's ray at every frame, so there is no slide (LA-SLIDE 0.007 W).
   - It lights up from black against a black curtain.
   - It is judged in the pixels as well as the keys.
2. **SF-LIGHT-TO-OBJECT** with the subject-region flash check: a transformation that is seen, never hidden in a flash.
   - v4: the beam is spent into the gold.
   - The rig is split into haze-only and surface-only copies, so the gold is lit as it forms without
     swelling the haze.
3. **SF-EMBLEM-TURNTABLE-REVEAL** with SF-GEOMETRY-INSPECTION-VIEWS: front, three-quarter, side and rear
   proven by numbers.
   - The turn is lit throughout by a light seen only by glossy rays (no clipping, no dark turn).
   - v6 shows the back first and rises from black.
4. **Sequence-wide light QC** (`sequence_light_qc --mask`). The emblem's last frame passed every gold check in
   every version while the turn clipped (v2/v3) or went dark (v4). Judge light across the move.
5. **SF-CAM-HANDOFF / SF-CAM-CUT-MATCH** with cut_qc: connected shots without velocity jumps.
6. Still to build: ESC-SHOTLIST-EDL with a render queue, CAE-DOLLY-ZOOM, CAE-RACK-FOCUS, BLA-FRACTIONAL-BEATS-HOLD.

## 4. Installed and tested skills
| Supplement skill | Built in | New code | Tests (21 Nov) |
|---|---|---|---|
| 1 Premium 3D letter arrival | studio-identity-typography | letter_arrival.py (ray approach with per-frame camera, light_up, stops keying), letter_qc.py (15 checks), letter_emergence_px.py (4 pixel checks), demo_letter_arrival.py | 37/37 |
| 2 Monumental emblem reveal | studio-identity-typography | emblem_reveal.py, view_qc.py, demo_emblem_reveal.py (turn light, ring ramp, rise from black, back-first) | (same) |
| 3 Cinematic camera direction | cinematography | shot_rigs.py, cut_qc.py, camera_plot.py, neutral_set.py, camera_qc additions | 46/46 |
| 4 Light-to-object | studio-identity-typography | light_to_object.py, transform_qc.py, trace_ref.py, demo_light_to_object.py (spent timing, rig split, studio follow) | (same) |
| 5 Lighting and compositing | cinematic-lighting-vfx | looks.py (+ keyable_input), title_comp.py, light_qc additions, sequence_light_qc.py | 64/64 |

All skills together: 185 pass, 0 fail, 1 skipped (`docs/TEST_RESULTS.md`). The lessons library has 40 entries.

## 5. Proof videos (normal speed, 24 fps; each compare.mp4 sets the previous version beside the current one)
| Benchmark | Current review | Compare |
|---|---|---|
| Letters | `productions/bench_homemade/stages/motion/c1_letter_arrival_v6/review/review.mp4` | `compare.mp4` (v5 \| v6) |
| Emblem | `productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/review/review.mp4` | `compare.mp4` (v5 \| v6) |
| Light-to-object | `productions/bench_homemade/stages/motion/c4_light_to_object_v4/review/review.mp4` | `compare.mp4` (v3 \| v4) |

Every review folder also holds `DIRECTOR_REVIEW.md`, every-frame strips and the critic's notes (`CRITIC_A.md`).

Other renders:
- Camera rigs (generic set, blocking clay):
  `demos/renders/cinematography/{dolly_in,truck_alongside,crane_ascent,orbit_controlled,closeup_reveal,handoff,cut_match}/review/review.mp4`
- Lighting (generic mark): `demos/renders/cinematic-lighting-vfx/`

## 6. Compatibility
- **Blender 3.6.23, Cycles CPU, headless**: every technique runs here. Nothing needs a GPU or an
  interactive window. The researched repos target Blender 4.2–5.2. Their code was not run; the ideas were re-implemented for 3.6.
- **After Effects: not installed** (no Adobe app in /Applications). AE 27+ requires Apple silicon
  (Adobe notice, 27 Jul 2026, confirmed). AE 26.x reportedly needs a 6th-gen Intel CPU (unverified);
  this Mac is a 4th-gen i7-4770HQ. A future integration needs: Apple-silicon hardware, an AE licence,
  your decision on opening client projects in AE, and security gates G1–G6 passed (ExtendScript eval
  off, output paths confined, renders nice'd, no client writes). The plan is in `research/after_effects_integration.md` §9.

## 7. Prioritized roadmap
1. **You watch c1 v6, c2 v6 and c4 v4 (and each compare.mp4) at normal speed** and say what works. That is
   the only route to "demonstrated".
2. Fix the open blocks the critics and the measurements agree on:
   - **Letters:** spread the bright part of each white letter's light-up. Exposure-stop keying is built
     but untested on HOME MADE, and the white satin itself is on the Filmic shoulder.
   - **Emblem:** light the roof and walls edge-on (VERIFIED unlit, not missing).
   - **Light-to-object:** the 2-frame negative-to-positive flip at f31–33.
3. Fix the mesh defects: 7 letter glyphs and the reel's cap/bevel self-intersections.
4. Run the same benchmarks on STARBOY: the ring reverse with view_qc, water contact on the real symbols,
   and the ascension.
5. KENYA ONE: needs the approved logo, brief and wording first.
6. Build ESC-SHOTLIST-EDL with a render queue.
7. Only then, at your request and with gates, plan a full HOME MADE film.

## 8. Benchmark results (MEASURED, 480x270 motion stage, 12 spp, blur)
Render costs were measured on a shared 8-CPU machine, often with two or three renders at once, so they
are upper bounds and are not comparable between versions.

| Proof | Cost (s, median s/frame) | Key QC | Critic's main point (OBSERVED) |
|---|---|---|---|
| c1 v2 | 1304.6 (8.51) | letter_qc 12/12; silhouette IoU 0.984 | "a sideways type-on": the depth was hidden behind the gate (VERIFIED, growth 0.02–0.06) |
| c1 v3 | 1118.5 (7.68) | letter_qc PASS; later LA-SLIDE 0.207 | "a sideways slide-in": offset starts converge on one screen point (VERIFIED) |
| c1 v4 | 1175.7 (7.92) | all PASS; specks gone; LA-SLIDE 0.054 | "parallel slide; pops on": rays from the settling lock-up camera; gate pop 0–1 frames (both VERIFIED) |
| c1 v5 | 912.8 (5.95) | LA-SLIDE 0.007, keyed EMERGE 7, growth 0.193 | "PRODUCTIONS specks; HOME MADE snaps": flash 4.58 (VERIFIED by yaw A/B) |
| **c1 v6** | 462.0 (3.06) | letter_qc, camera, motion, silhouette 0.984 PASS; pixels: HOME MADE pass (emergence 7–12 frames, growth 0.24–0.57); PRODUCTIONS flash 0.64 FAIL, emergence 4 FAIL; bright part 3–4 frames WARN | "each letter snaps to full size and white at landing": the bright part crosses the Filmic shoulder (open) |
| c2 v2/v3 | 621.7 (3.50) / — (10.3) | view_qc 6/6; clipped 2,739 / 2,430 px mid-turn | — / ring mirrored in the fronts (VERIFIED, ring off 0 px) |
| c2 v4 | 1579.8 (8.75) | max 1 clipped px; SEQ-LEGIBLE 0.065 FAIL | "a dark smudge then a fade-up" |
| c2 v5 | 2021.3 (11.15) | all PASS (SEQ-LEGIBLE 0.494) | "floating glints for 2.75 s; the back never shown": yaw −110° kept it near edge-on f1–61 (track) |
| **c2 v6** | 714.6 (3.22) | view_qc 6/6, silhouette 0.9914, gold f180, SEQ-CLIP 2e-5, SEQ-LEGIBLE 0.498, camera, motion all PASS; mesh: reel self-intersection | "breaks apart edge-on f61–83": VERIFIED unlit, silhouette whole, 33–48 % lit |
| c4 v1 | 1869.1 (10.10) | transform 7/7; gold FAIL | — |
| c4 v2 | 4436 (24.2) | gold PASS; silhouette p95 0.513 FAIL | "the beam swells": studio lit the haze (VERIFIED, halo 0.215 vs 0.085) |
| c4 v3 | 4501.5 (21.9) | transform 7/7; no swell | "light draining off the reel": the visible beam was the rig in the haze (VERIFIED, f30 halo 0.060 → 0.003) |
| **c4 v4** | 867.6 (3.79) | transform 7/7, gold f208, SEQ-CLIP 0.0007, camera PASS; silhouette p95 0.513 FAIL (geometry) | "the studio never comes up": by design it now rises with the gold (a choice for you) |

The negative controls still fail as designed:
- letters `variant=bad`: letter_qc fails 8 checks;
- light-to-object `variant=flash`: fails duration, white-out, flash-subject and hold;
- emblem v1's empty inspection views: fail VIEW-COVERAGE.

**Improvement, measured** (the condition you set before any new film):

| Benchmark | Earlier | Now |
|---|---|---|
| Letters, slide while visible | 0.207 W (v3) | 0.007 W |
| Letters, gate pop | 0–1 frames | 7 frames keyed, 7–12 on screen for HOME MADE |
| Letters, PRODUCTIONS flash | 4.58 | 0.64 |
| Emblem, mid-turn clipping | 2,739 px | 3 px in the worst frame (v6) |
| Emblem, darkest turn frame (p99.9) | 0.065 | 0.498 |
| Emblem, frames near edge-on | 61 | 18 |
| Light-to-object, haze swell (halo) | 0.215 | 0.062 |
| Light-to-object, reel minimum after f100 | 0.320 (v3) | 0.524 |

Whether any of this looks better is for you to judge at normal speed.

### 8a. Critic-driven revisions and new checks
Each round's critic got only the frames and the intent. Every claim was then tested before it changed
anything. Two critic inferences turned out wrong when measured:
- c4: "the lower third sinks into black": it is a 25 % falloff, and no pixel is below 0.08.
- c4: "the lighting causes the silhouette FAIL": the mask is an alpha render, independent of light.

One of my own conclusions was wrong and is corrected in place: I first called the HOME MADE "snap" not
confirmed; the bright-part measure and a second critic confirm it.

New checks:
- `letter_qc` LA-EMERGE and LA-SLIDE;
- `letter_emergence_px` (LA-EMERGE-PX, LA-EMERGE-PX-PEAK, LA-VISIBLE-GROWTH-PX, LA-ARRIVAL-FLASH);
- `sequence_light_qc` (SEQ-CLIP, SEQ-LEGIBLE, SEQ-SETTLE, SEQ-MASK-AREA);
- `looks.keyable_input`.

Two measurement errors of my own were caught and corrected:
- **The alpha-channel mask.** A day of halo numbers had been taken on a 15-pixel mask. They are
  re-measured, and the lesson is corrected in place.
- **The face card's linked emission.** Keyframes on it did nothing; this is now fixed for new scenes.

## 9. Known limitations
- **Nobody has watched any proof at normal speed.** Critics and I used every-frame strips, contact sheets
  and single frames.
- **Every current proof still has an open critic block:**
  - letters: the bright-part snap;
  - emblem: the unlit edge-on pass;
  - light-to-object: the f31–33 flip and the studio beat.
- Benchmarked on HOME MADE only. STARBOY is untested with these techniques; KENYA ONE has no material on
  this machine.
- mesh_integrity still fails on 7 of 26 HOME MADE glyphs and on the reel. The cause of the remaining pairs
  is not verified.
- Many thresholds are practice values from one benchmark (LA-EMERGE, LA-SLIDE, LA-ARRIVAL-FLASH, SEQ-*,
  TX-FLASH-SUBJECT, the cut and lighting limits).
- Pixel checks on 5–6 px PRODUCTIONS glyphs at 480x270 are noisy (the thin I).
- The proofs are 480x270. Look-dev at higher resolution needs the gates.
- Render costs are upper bounds on a loaded machine.
- Disk: 10 GB free.

## 10. Decisions that are yours
1. Watch c1 v6, c2 v6 and c4 v4 at normal speed. Approve, reject or redirect each; I record approvals only
   from your own words.
2. **Emblem:** should HOME MADE show its finished back face-on first? That means a mirrored mark for about
   1.5 s, with the play triangle pointing left. Or should it return to a three-quarter start?
3. **Light-to-object:** should the studio "come up after" the gold is finished (the brief's words), or should
   the gold be lit as it forms (v4, which a critic read as "the light only falls")?
4. **Letters:** the white satin over gold (its brightness is what makes the letters snap on the Filmic tone
   curve), and the HOME MADE wording question (cg2.py "ENTERTAINMENT").
5. Whether to study the official Videohive previews frame by frame (ideas only).
6. KENYA ONE logo, brief and wording.
7. After Effects: hardware and licence, if ever wanted.
