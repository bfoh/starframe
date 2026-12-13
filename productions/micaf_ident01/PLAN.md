# PLAN: MICAF STUDIOS ident 01

Written 30 Nov 2026 by the planning lead (`cinematic-director` agent).
- **Status:** PROPOSAL. Nothing in it is approved. Nothing has been rendered for it, and no money has been spent.
- **Wording:** the studio name is always exactly **MICAF STUDIOS**. On screen the type comes from the traced artwork and is
  never retyped.
- **Labels used below:**
  - MEASURED: a script or a pixel count produced the number.
  - DERIVED: computed from measured values plus a stated assumption.
  - NORM: from the `cinematic-ident` study of 14 idents. It describes a sample, not a law.
  - HYPOTHESIS: not yet tested.
- **Read before planning:**
  - `BRIEF.md` and `research/NETFLIX_IDENT_RESEARCH.md`;
  - `brand/trace/micaf_full.json` and its overlay (TRACE-IOU 0.9988);
  - `~/.claude/skills/cinematic-ident/references/{archetypes,techniques,timing-norms}.md`;
  - `lessons/INDEX.md`, searched for cut, slit, glow, emission, push, gradient, white, Filmic, type, letters, wipe, join,
    pull-back, seam and butt joint;
  - case studies `homemade-projector-transition`, `starboy-sky-ascension` and `homemade-letter-assembly`;
  - every recipe cited below.

**Recipe path legend** (all relative to the STARFRAME root):

| Prefix | Folder |
|---|---|
| `cam/` | `.claude/skills/cinematography/references/` |
| `anim/` | `.claude/skills/animation-motion/references/` |
| `id/` | `.claude/skills/studio-identity-typography/references/` |
| `lvfx/` | `.claude/skills/cinematic-lighting-vfx/references/` |
| `mod/` | `.claude/skills/3d-modeling-materials/references/` |
| `fqp/` | `.claude/skills/film-quality-production/references/` |
| `hyb/` | `.claude/skills/blender-seedance-cinematic-pipeline/references/` |
| `T-…` | technique IDs in `~/.claude/skills/cinematic-ident/references/techniques.md`; their curves are in `~/.claude/skills/cinematic-ident/scripts/ident_curves.py` |

---

## 1. The one idea (Direction A, "LIGHT IN THE CUT", working title THE STRIKE)

> Two strikes of light cut the dark into an M. We fly into the cut, find it full of warm light (the stories), and come
> back out to MICAF STUDIOS.

| Netflix grammar we take | MICAF's own version | Trademark we avoid |
|---|---|---|
| The logo's construction drives the film (the N is a folded ribbon) | The M is one block carved by a V and two slashes. The film is the two strikes that carve it, then a flight into the carve. | the N, a ribbon fold |
| One colour hides a spectrum (T-GRADE-10) | The spectrum lives **in the cut**: on black, the paper-white cuts become light. Warm only, extending the brand ramp from crimson through #E62226 and #FE8F40 to white-gold. | the spectrum in the ink; blues and pinks; Netflix red #E50914 as a field |
| Push through the mark (Archetype B, T-CAM-08) | Push into the upper cut. Its light opens into blades at the mark's own angles (≈45° and ≈54°). | wall-to-wall **vertical** multicolour bars |
| A dark field | Black field. The lock-up keeps the artwork's colours, with the cuts at display white. | n/a |
| A sonic logo on picture events | strike, strike … resolve (three events) | the "ta-dum" rhythm and timbre (R-14) |
| A system, not one film | 15 s theatrical, 4.5 s sting, 2 s bumper. Variants could change the interior palette (D-13). | per-title rebuilds of the N |

**Why A is recommended (a proposal; the direction is D-3):**
- The end frame needs no recolouring. The faces carry the artwork's gradient, which is MEASURED as horizontal only. The cuts,
  15.2 % of the mark's box (MEASURED, §2), become light.
- It turns the brand's most distinctive feature, the cut, into the story.
- Its structure (B, then a J-style return) is grammar, not image.
- **B** ("the gradient opens") is the closest to Netflix's spectrum-in-the-ink, so it carries the highest derivative risk.
- **C** ("the Bridge slides home") is the most monumental and the least like Netflix. It is also the most expensive, and the
  most lessons predict trouble for it (§11).

## 2. Measured mark geometry that shapes the plan

Source: glyph 0 of `brand/trace/micaf_full.json`, simplified (RDP, 1.5 px) to 12 straight edges. Units are JPEG px in a
mark-local frame (origin top-left of the 504 × 333 mark box).

| Feature | Value | Label |
|---|---|---|
| Upper cut | V-notch 283 px wide on the top edge (56 % of mark width); V left edge 45.3° | MEASURED |
| Upper cut, throat | throat at (228, 124): this is where the V meets the slash | MEASURED |
| Upper cut, slash | runs at 54.2° to T1 (146, 237); its right side is the "/" edge at 44.1° | MEASURED |
| Upper slash width | 35 px horizontal, **24 px perpendicular** at the throat; 0 at T1 | MEASURED |
| Lower cut | opening x 207–260 on the bottom edge (36 px perpendicular); "/" side 43.3°; slash 56.6° up to T2 (344, 203) | MEASURED |
| T1 / T2 in JPEG px | (248, 254) / (445, 220). BRIEF: ≈ (248, 252) / (441, 223) | MEASURED |
| Cut share of the mark's box | 15.2 % | MEASURED |
| Bridge thickness (between the two "/" edges) | 111 px = 22 % of mark width | MEASURED |
| Seam 1 (upper slash extended past T1) | T1 to the bottom edge at x ≈ 78. It lies inside the flat-red zone, so its colour matches trivially. | DERIVED |
| Seam 2 (lower slash extended past T2) | T2 to the top edge at x ≈ 477. It crosses the ramp and the flat orange, so it needs rest-pose gradient coordinates. The ORANGE PILLAR is left only 27 px wide at the top (an acute corner of ≈ 33°). | DERIVED |
| Seams 1 and 2 relative to each other | they open by 2.5° downward: the gap is 160 px at the top and 182 px at the bottom | DERIVED |

**Derived framing.** Assumes the mark at 27 % of frame width, a 2.39:1 picture inside 16:9, and 50 mm on a 36 mm
sensor. All three are Director questions (D-5, D-7).

| Quantity | Value |
|---|---|
| Mark height / whole lock-up height | 42.6 / 63.5 % of the scope picture height. In 16:9: 31.7 / 47.2 % |
| Mark width at 1920 / 480 / 320 px | 518 / 130 / 86 px |
| MICAF cap height at 1920 / 480 / 320 px | 44 / 11 / 7 px |
| Lock-up camera distance (0.908 m mark) | 4.67 m at 50 mm; 7.94 m at 85 mm |
| Scale at which the **whole upper cut** spans the picture height | **×3.3** (16:9: ×4.5) |
| Scale at which the upper slash alone spans the picture height | ×6.9 |
| Scale at which the slash's light covers the **whole** picture (a true fly-through) | **≈ ×80**. The band needs ≥ 1.03 frame widths perpendicular; the camera is then ≈ 6 cm from a 0.9 m mark. |
| Netflix push (NORM, `push_through_scale`) | ×1.87 at 2.4 s; ≈ ×3.2 at 3.05 s, where it is "through" |

**C-1, the main challenge to the concept.**
- Flying physically through the slit needs ≈ 25 times the push Netflix uses (×80 against ×3.2).
- The camera would then sit within centimetres of the faces: near-clip and precision trouble (R-3), and trace noise magnified
  about ×20 (R-4).
- **This plan therefore hands over through the light:**
  - by f139 the cut's light has extended toward the lens as stacked blades;
  - the blades cover the picture at ≈ ×3.3–4.4, before the camera reaches the mark plane;
  - Netflix does the same when its strokes "shred into streaks".
- The 24 px slit is never flown through.

## 3. Beat sheet: A theatrical, 15.0 s (360 frames at 24 fps)

**Director's words so far:** only "the inspiration for this project is the Netflix current movie ident" (BRIEF). That sentence
is the source of the push-through grammar in beats 4–6. Every other entry in the movement column is a PROPOSAL.

| # | Frames (s) | Intended movement | Camera | Verb | Governing recipe | Proving checks |
|---|---|---|---|---|---|---|
| 1 | f1–24 (0.00–1.00) | Void, true black f1–12. A spark ignites at T1 at f13 and the tear starts to run. | Locked. Opening framing has the mark centred, no type space (PROPOSAL, D-7). | rise | T-LIGHT-08; `lvfx/controlled-bloom.md` (only what is hotter than white glows) | MEDIA-BLACK (allowed 0–0.5 s); spark on T1's projected pixel ≤ 0.002 W (plan, PIVOT-DRIFT NEW) |
| 2 | f25–48 (1.00–2.00) | **Strike one.** The tear (≈ 0.4 s at 36 %W/s, NORM) reaches the top edge, ignites ×8 wider in 0.12 s at **f25 (HIT 1)** and brightens over 0.45 s. Spill rims the red mass (rims before faces). | Locked | strike | T-LIGHT-11, T-LIGHT-05 (`hairline`, `ignition`, `rim_fill_param`) | Flags at f25 are designed (E-2); EDGE-CONTRAST on the cut edge; LIGHT-CLIP; blocking-size lit probe of f40 (R-6) |
| 3 | f49–72 (2.00–3.00) | **Strike two.** The lower slash (tear ≈ 0.25 s, f43–48) ignites at **f49 (HIT 2)**. Both faces fill, about 1 s behind the rims (NORM). | Locked | strike | as beat 2 | as beat 2; **faces ≥ 50 % of lock-up level by f72** (C-3) |
| 4 | f73–103 (3.00–4.30) | **Readable.** The whole M lit, then a slow push at 9 %/s (+12 % by f103) toward the throat. | Moves on the line camera→throat with fixed orientation, so the throat is the focus of expansion | glide | T-CAM-08; `cam/closeup-reveal.md` (`direction="push"`, log pacing); `cam/dolly-in-to-framing.md` | CAM-ACCEL-KICK, CAM-JERK-KICK, CAM-ANG-KICK, CAM-ROLL, CAM-EASE-ENDS-START; throat drift ≤ 0.002 W (NEW); PLAN-READABLE ≥ 31 f (NEW); recognition by a zero-context critic (R-18) |
| 5 | f104–139 (4.30–5.80) | **Push accelerates** on `push_through_scale` to ×3.3–4.4 at f139. From ≈ f128 the cut's light extends toward the lens as thin blades at ≈45° and ≈54°, and the masses shred at the cut edges. | Same line, exponential | glide | T-CAM-08, T-GRADE-10; `cam/camera-moves.md` (pan-speed rule) | kick checks none; PARALLAX-CROSSING WARN designed (E-1); picture covered by blades ≥ 95 % at f139 (ID pass, NEW); nearest geometry > clip_start every frame (PLAN-NEARCLIP NEW) |
| 6 | f140–168 (5.80–7.00) | **Inside the light.** A corridor of warm light-blades running crimson → #E62226 → vermilion → #FE8F40 → amber → white-gold. The lit-width burst is the widest, fastest event of the film. | Forward through blades stacked at several depths, so there is parallax and blades cross the lens | skim | T-ANIM-07, T-GRADE-10, T-GRADE-06; `case_studies/starboy-sky-ascension.md` §7 (a passage needs volume, parallax and something crossing the lens) | SEQ-CLIP; no frame with > 60 % of pixels above 240 (HOME MADE f-T1 rule from `cam/continuity-and-transitions.md` §3; not scripted); DERIV-DISTANCE (NEW); VID-JITTER |
| 7 | f169–180 (7.00–7.50) | **Hidden join.** The BRIDGE piece (red→orange) wipes the lens, or a blade does (D-17). Cut on the most covered frame, f180\|181. | The camera keeps its speed into the cut | skim | T-EDIT-05; `cam/continuity-and-transitions.md` §3; `cam/handoff-and-connected-cuts.md` | cut_qc SHOT-SUBJ-IN-FRAME, with the join declared `break` (the travel reverses); wipe coverage ≥ 95 % on f180; VID-CUT-LUMA and VID-POPS at f180–181; luma step ≤ 15 levels (rule from the STARBOY sky case study) |
| 8 | f181–250 (7.54–10.42) | **Pull-back and assembly.** The blades fold into the three pieces: light becomes object, with no flash. The pieces settle critically damped (zeta 1) and the gradient settles exactly. **RESOLVE at f250.** | Pulls back on the line T1→lock-up camera with fixed orientation and a sine ease on distance; lands exactly on the lock-up camera | assemble | T-CAM-01, T-CAM-02, T-LIGHT-08; `id/light-to-object.md`; `anim/coordinated-motion.md`; `id/final-frame-lockup.md` | CAM-EASE-ENDS-END ≤ 2 %; kick checks none; T1 drift ≤ 0.002 W; MOT-FINAL-POS ≤ 1e-5 m; MOT-FINAL-ROT ≤ 0.01°; MOT-CLEARANCE, LAYOUT-CLEARANCE, MOT-ACCEL-KICK, MOT-ORDER; TX-FLASH-SUBJECT, TX-WHITEOUT, TX-SOLID-MONOTONIC; at f250 SIL-IOU ≥ 0.98, SIL-BOUNDARY-P95 ≤ 0.5 %, SIL-PRECISION and SIL-RECALL ≥ 0.98 (1600×900 RGBA mask) |
| 9 | f251–286 (10.42–11.92) | **Type lights up in place as the camera lands.** MICAF (red) one letter every 0.12 s; STUDIOS (orange) starts with MICAF's 3rd letter; each letter 0.4 s from black to full. Complete by f283 (C-4). | Locked on the lock-up camera | rise | T-EDIT-01; `id/premium-letter-arrival.md` (judge the emergence in pixels); `anim/timing-and-spacing.md` (stagger) | LA-EMERGE-PX, LA-EMERGE-PX-PEAK, LA-ARRIVAL-FLASH; reading order MICAF = glyphs 2,3,5,7,8 then STUDIOS = 1,4,6,9,10,11,12; SIL-* on the type at 1600×900 |
| 10 | f287–341 (11.96–14.21) | **Living hold, one thing alive.** One glint runs down the upper cut and then the lower cut. It has emission > 1, so it shows only through glare above white (C-6). Swell ≤ 15 %. | Dead still | glide | T-HOLD-01, T-LIGHT-06; `lvfx/controlled-bloom.md` | Whole lock-up readable f283→f341 = 2.42 s (≥ 2.2 s NORM); GLOW-HALO ≤ 0.25 and LEGIBILITY ≥ 0.80 (`light_qc --glow --ref`); BRAND-DE at f300 (NEW) |
| 11 | f342–360 (14.25–15.00) | **Exit.** Type and faces go first, cuts last, to black. The last frame is black. | Locked | rise (reversed) | T-EDIT-04, T-LIGHT-05 | MEDIA-BLACK (allowed on the last 3 frames); VID-POPS empty |

**Sync points for the temporary sound and the composer:**

| Frame | Event |
|---|---|
| f13 | spark |
| f25 | HIT 1 |
| f49 | HIT 2 |
| f139/140 | into the light |
| f180\|181 | join |
| f250 | RESOLVE |
| f251–283 | type |
| f360 | last frame |

**What the planning lead changed, against the main session's proposal.** The frame ranges are unchanged.

| ID | Change | Reason |
|---|---|---|
| C-1 | Hand over through the light, not through the slit | §2 |
| C-3 | Faces ≥ 50 % lit by f72 | The light in the cuts alone draws a zigzag, not the M. Archetype B fails when the readable phase is under ≈ 1.3 s, and the T-LIGHT-05 proof needs a rims-only frame to be recognisable. (HYPOTHESIS until a blind critic sees blocking.) |
| C-4 | Overlap the two type lines | Twelve letters in strict sequence at a 0.12–0.18 s stagger, plus a 0.4 s light-up each, finish at 12.1–12.8 s. That leaves 1.4–2.1 s of complete lock-up, below the 2.2 s NORM. |
| C-5 | Wipe with the Bridge | A dark, brand-coloured element wipes without a flash (`case_studies/homemade-projector-transition.md` §7: "If a transition needs a flash to hide the join, the join is the problem") |
| C-6 | Show the hold's glint as glare above white | A glint cannot read on cuts already at display white (R-1) |

## 4. Sting 4.5 s (108 frames, archetype B, mark-first) and bumper 2.0 s (48 frames)

| # | Frames (s) | Movement (PROPOSAL) | Camera | Verb | Recipe | Proving checks |
|---|---|---|---|---|---|---|
| S1 | f1–2 (0–0.08) | Black | locked | n/a | cinematic-ident checklist ("first and last frames are true black") | MEDIA-BLACK (allowed 0–0.1 s) |
| S2 | f3–11 (0.08–0.46) | Both cuts strike: **HIT 1 f3** (upper), **HIT 2 f8** (lower); ignition ×8 in 0.12 s; faces rise | locked, mark centred | strike | T-LIGHT-11, T-LIGHT-05 | flags at f3 and f8 designed (E-2) |
| S3 | f12–38 (0.46–1.58) | Readable; slow push at 9 %/s toward the throat | line to the throat, fixed orientation | glide | T-CAM-08; `cam/closeup-reveal.md` | PLAN-READABLE (see the note below); kick checks none |
| S4 | f39–65 (1.58–2.71) | Push accelerates; blades emerge from the cut's light | exponential | glide | T-CAM-08 (`push_through_scale`) | as beat 5 |
| S5 | f66–84 (2.71–3.50) | Through: the blades fill the picture | forward | skim | T-GRADE-10, T-ANIM-07 | blade coverage ≥ 95 %; DERIV-DISTANCE |
| S6 | f85–108 (3.50–4.50) | The blades thin out to black, or end on a mini lock-up (D-18) | slowing | glide | T-EDIT-03 | last frame black, or SIL-* if it ends on a lock-up |

**Sting notes:**
- **HIT timing changed.** The proposal had HIT 1 on f1, which puts light on the first frame. It moves to f3, and HIT 2 moves
  from f6 to f8, keeping the same 0.21 s gap.
- **Readable window (DERIVED).** With the push centred on the throat, the whole mark stays in the scope picture up to ×2.07;
  the bottom edge leaves first. `push_through_scale` reaches ×2.07 at about f63. The readable window is therefore ≈ f14–f63
  ≈ 2.0 s, which passes B's ≥ 1.3 s rule **only if the faces are lit by about f14**.

**Bumper 2.0 s:**
- f1–2 black.
- HIT 1 f3 / HIT 2 f8.
- Faces and type rise together f8–20, MICAF then STUDIOS by word.
- Still from f20 to f48: 1.17 s of complete lock-up. That is below the 2.2 s NORM, which is acceptable for an end card only if
  the Director agrees (D-4).

## 5. Build order mapped to the STARFRAME stages

Before any work: `export SF_GATES=productions/micaf_ident01/gates.json`.
Run one Blender job at a time, under `nice -n 19`, Cycles CPU, headless.

| Step | Stage and size | Work | Folder | Proves | Who decides |
|---|---|---|---|---|---|
| 0 | **Identity** (masks ≤ 1600×900) | See the list below | `brand/clean/`, `identity/` | TRACE-IOU, TRACE-BOUNDARY-P95-PX; SIL-*; GEO-MANIFOLD, GEO-DEGENERATE, GEO-DOUBLES, GEO-SELF-INTERSECT, GEO-WINDING, GEO-VOLUME-SIGN, GEO-LOOSE; SEAM-DIFF (NEW) | QC goes in with `gate.py record-qc micaf_ident01 blocking …`; the Director sees the lock-up still |
| 1 | **Blocking** 320×180 clay plus ID pass; every 4th frame first | Camera plans (`track.json`) for push, pull-back and sting; the three pieces; blades as flat emissive cards; type as cards | `stages/blocking/vNN/` | camera_qc, cut_qc, motion_qc; the NEW plan metrics (PLAN-READABLE, PLAN-NEARCLIP, PIVOT-DRIFT, coverage); `review_pack.py` at 24 fps; zero-context critics | The Director approves blocking in their own words |
| 1b | Lit probes at blocking size (2–4 stills, not a sequence) | f40, f72, f139, f250 under Standard and under Filmic | `stages/blocking/probes/` | R-1, R-2, R-6 | n/a (evidence only) |
| 2 | **Motion** 480×270, 12 spp, motion blur | Full 360 f and 108 f | `stages/motion/vNN/` | video_motion (VID-*), media_inspect (MEDIA-*), sequence_light_qc (SEQ-*), letter_emergence_px (LA-*-PX), review pack with `compare.mp4`, critics | Director |
| 3 | **Temporary sound**, for timing only | `soundtrack` skill: a code-synth score built on the sync list, muxed into the review | `sound/temp/` | AUDIO-PRESENT, AUDIO-LOUDNESS (−23 LUFS unless the Director specifies otherwise), AUDIO-TRUEPEAK, AUDIO-SILENCE | Director, on the route (D-11) |
| 4 | **Look-dev stills** 960×540, 96 spp | Lock-up f300, strike f40, corridor f155, join f180, assembly f220; materials; glare dose with a reference branch | `stages/lookdev/` | light_qc (GLOW-HALO, EDGE-CONTRAST, LEGIBILITY, LIGHT-CLIP, LIGHT-HIGHLIGHTS), BRAND-DE (NEW), seams at 200 % | Director |
| 5 | **Optional hybrid**, corridor only (no identity pixels in it) | `build_kit.py` builds the reference kit and `seedance_task.py` a costed plan; one paid task, only after D-15 is recorded with `tools/authorize_paid.py` | `hybrid/` | HQ-CAMERA, HQ-FLICKER, HQ-LIGHT-CONT, HQ-LENGTH; COMP-IDENTITY-EXACT if any frame touches the mark | Director, in their own words |
| 6 | **Final** | Only after `gate.py can-start micaf_ident01 final`; delivery size per D-5 | `stages/final/` | Everything above, plus media_inspect at the delivery size | Director |

**Step 0 (identity) work, in order:**
1. `outline_clean.py` straightens the edges. TRACE-IOU is re-measured and must stay ≥ 0.99.
2. A split script builds the three pieces and a one-piece M. The pieces share the exact seam vertices.
3. `logo_to_3d.build`: depth is a D-8 question; no bevel on the seam faces; build at ×10 scale for clip margin.
4. `ray_align` for the lock-up lens, then a lens sweep (D-7), with one wrong lens kept as a negative control.
5. `trace_ref.py` builds the reference at 1600×900, then `silhouette_compare.py` and `mesh_integrity`.

The gradient (red #E62226 flat to 34 %, a ramp to #FE8F40 at 82 %, flat after) is stored as a **rest-pose UV/attribute**. It
is never computed from the world or object coordinates of a moving piece, so seam 2 stays continuous.

**Designed exemptions to put to the Director** (D-16). Each is recorded with `gate.py approve … --despite-qc` and the
Director's words, if it fails:

| ID | Exemption | Where |
|---|---|---|
| E-1 | PARALLAX-CROSSING / CAM-CROSSING WARN | beats 5–7 (designed fast). The cinematography skill's rule: "listed as an exemption, never left as a WARN". |
| E-2 | VID-POPS / VID-CUT-LUMA | strike frames f25 and f49 (sting f3 and f8), and the join at f180\|181 |
| E-3 | CAM-EASE-ENDS-END | the push shot, which ends at speed into the join |
| E-4 | SURROUND-CRUSH (`light_qc --studio`) | if the field stays pure black. `lvfx/dark-studio.md` asks for "dark, not black". |
| E-5 | MEDIA-BLACK; MEDIA-FREEZE | MEDIA-BLACK on the head ≤ 0.5 s and tail ≤ 3 f; MEDIA-FREEZE if the hold is dead still between glints |
| E-6 | MOT-DEPTH-SHARE WARN | the assembly, where the pieces travel along the lens axis by design |
| E-7 | CAM-ROLL | only if the push rolls to align with the cut. Not planned. |

**NEW measurements this plan needs.**
- None of these exists in a script yet. A grep on 30 Nov 2026 found no colour-difference check among the QC scripts.
- They will be written in this production folder, labelled NEW, each with its own negative control. The thresholds below are
  proposals.

| Name | What it measures | Proposed pass |
|---|---|---|
| BRAND-DE | CIEDE2000 against the artwork at the lock-up: red flat (u 0.05–0.30), ramp (u 0.50, 0.66), orange flat (u 0.85–0.97), rows at 10/50/90 % of the mark; MICAF; STUDIOS; cuts | tolerance from D-1 |
| PLAN-READABLE | frames with the whole mark inside the scope picture and faces ≥ 50 % of lock-up level | ≥ 31 f per version |
| PLAN-NEARCLIP | per frame, the nearest mark distance against clip_start | always greater |
| Coverage | share of the picture covered by blades or the wipe (ID pass) | ≥ 95 % where stated |
| PIVOT-DRIFT | projected throat (push) and T1 (pull-back) | ≤ 0.002 W |
| DERIV-DISTANCE | interior blade angles and hues | ≤ 5 % of blade area within ±10° of vertical; lit hues within 340°–55° |
| SEAM-DIFF | lock-up rendered from three pieces against the one-piece M, pixel difference | equal within render noise |

## 6. Risks and the lessons that predict them (Lessons applied)

Paths: `L/` = `lessons/entries/2026-`.

| R | Risk | Predicted by | Mitigation in this plan | Cheapest proof |
|---|---|---|---|---|
| R-1 | Cuts near white sit in Filmic's shoulder: lighting changes and the glint vanish, and the warm white-gold reads flat or grey | `L/11-22-white-fronts-in-filmic-s-shoulder-hide-every-lighting-change.md`; `L/11-21-warm-white-letters-rendered-greige-albedo-0-80-key-2-0-gives.md` | The lock-up cuts sit at display white under Standard. The glint shows as glare above white. | Lit probes, Standard against Filmic |
| R-2 | The exact brand colour drifts. `bl.set_stage` defaults to Filmic Medium High Contrast on 3.6, and HOME MADE's whites came out 204/198/186. | `id/brand-integrity.md` §1 step 5 | Emission-calibrated faces under Standard for the identity, or the identity composited from a Standard pass | One still, then BRAND-DE |
| R-3 | A true slit fly-through needs ≈ ×80 and brings the camera within centimetres of the faces (near clip, precision) | §2 DERIVED; `cam/closeup-reveal.md` (clip_start 0.1 m fails macro) | Hand over through the light at ×3.3–4.4; build at ×10 scale | PLAN-NEARCLIP from the plan alone |
| R-4 | A macro push magnifies the trace's ripple: 0.25 source px becomes ≈ 1 px on screen at ×4 and ≈ 20 px at ×80 (DERIVED) | `L/11-22-resampled-trace-outlines-wobble-in-gold-bevel-reflections-at.md`; `L/11-22-at-macro-scale-the-traced-outline-s-uneven-vertex-turning-sh.md` | `outline_clean.py`; the vector (D-1) before final | Identity step |
| R-5 | Seams through solid colour show as lines at the lock-up | `L/11-22-butt-joint-between-depth-split-fragments-reads-as-a-line-fro.md` (cause suspected) | Unbevelled seam faces, shared vertices, rest-pose gradient. Swap to the one-piece M at f250 **only** if SEAM-DIFF ≈ 0. | Look-dev still at 200 % |
| R-6 | With a frontal, ray-aligned camera the cut walls lie on view rays and are invisible, so "spill rims the masses" cannot come from the walls (DERIVED from `id/final-frame-lockup.md` §4; the look is a HYPOTHESIS) | as stated | In beats 2–4 the cut's light stands proud of the face plane and grazes the faces, or the opening sits slightly off-axis | 2 lit probes |
| R-7 | Dark masses with lit cuts may not read as the M | `~/.claude/skills/cinematic-ident/references/archetypes.md` B ("fails when the readable phase is under ≈ 1.3 s"); T-LIGHT-05 proof | C-3 | Blind critic on the blocking strips; EDGE-CONTRAST on the outer edge |
| R-8 | The hidden join reads as a cut or a flash | `case_studies/homemade-projector-transition.md` §7; `case_studies/starboy-sky-ascension.md` ("the hidden join is not hidden"); `L/11-20-cross-fading-two-camera-legs-that-meet-at-a-join-swerves-and.md` | A brand-coloured wipe (C-5), a cut on the most covered frame, no white-out, no cross-fade of camera legs | Motion stage at 24 fps |
| R-9 | Type slides or pops: a light-up keyed over 7 frames still popped in HOME MADE c1 v5 | `L/11-20-rays-from-the-lock-up-camera-still-slide-while-the-camera-is.md`; `L/11-20-a-30-degree-yaw-turn-on-small-gold-letters-flashes-the-key-p.md` | Type only after the camera has landed (f250); measured on pixels | letter_emergence_px at the motion stage |
| R-10 | An animated emitter ignores its keys because the socket is linked | `L/11-20-keying-a-linked-socket-does-nothing-the-face-card-ignored-it.md` | `looks.keyable_input` on every animated emission | f1 probe: every emitter at 0 |
| R-11 | Glare veils the lock-up, and an "over-glow" control can pass | `L/11-20-first-over-glow-negative-control-measured-pass-and-looked-le.md`; `lvfx/controlled-bloom.md` | Threshold 1.0, +20 %; an overglow branch that must FAIL | Look-dev still with `--ref` |
| R-12 | Haze near emitters veils the frame; haze boxes crease the image | `L/11-22-near-lights-scatter-in-a-haze-volume-and-veil-the-whole-fram.md`; `L/11-22-hard-edged-homogeneous-haze-boxes-crease-the-image-along-the.md` | A uses no haze volume. C must use one smooth-density field. | (C only) |
| R-13 | Pixel QC misfires on strikes, joins and a static logo | `L/11-22-pixel-cut-and-stall-detectors-misfire-on-clay-reveals-check-.md`; `L/11-22-pixel-pan-estimators-report-kicks-and-stalls-that-are-not-in.md`; `L/11-22-whole-frame-phase-correlation-follows-a-static-logo-not-the-.md` | Read `track.json` before acting on any pixel flag | Every stage |
| R-14 | Two hits 0.2 s apart in the sting may echo "ta-dum" (HYPOTHESIS: no audio has been analysed, research §8) | research §6 ("do not take the rhythm") | A three-event sonic logo; the spacing is a sound decision (D-11) | NF_01 audio study (D-14) |
| R-15 | Storyboard stills hide motion failures. The main session's `storyboard/` frames illustrate the beats; they are not evidence. | `L/11-22-three-developed-stills-hid-a-known-motion-failure-the-h03-a.md`; `L/11-22-a-plan-s-description-of-a-shot-is-not-evidence-v5-shot-02-ai.md` | Blocking at 24 fps before any look-dev round; every beat's success condition is a number | Blocking |
| R-16 | A forced exact landing re-accelerates the pull-back | `L/11-22-forced-exact-landing-re-accelerates-a-slow-critically-damped.md` | Sine ease on distance with an exact end, no `exact_end_frames` spring | CAM-ANG-KICK over f240–250 |
| R-17 | Silhouette QC fails for false reasons | `L/11-20-thin-lettering-fails-silhouette-at-960x540-but-passes-at-160.md`; `L/11-21-silhouette-compare-on-an-rgb-render-gives-iou-0-40-render-th.md`; `L/11-20-render-masks-carry-the-subject-in-alpha-read-as-luminance-th.md` | Masks at 1600×900 RGBA, read through alpha | Identity step |
| R-18 | "Blind" AI critics are not blind | `L/11-22-ai-blind-reviewers-in-this-project-are-not-blind-they-inheri.md` | The readability CRITIC_BRIEF names neither the M nor MICAF | Blocking review |
| R-19 | Concurrent jobs fill swap and disk | `L/11-22-concurrent-blender-jobs-grow-macos-swap-which-eats-the-same-.md`; `L/11-20-a-long-render-filled-the-disk.md` | One job at a time, `nice -n 19` | Always |
| R-20 | The interior drifts toward Netflix's signature image | research §6; cinematic-ident rule 1 | Warm-only blades at the mark's angles | DERIV-DISTANCE |

## 7. Open questions and the cheapest stage that answers each

| Q | Question | Cheapest stage | Output |
|---|---|---|---|
| Q-a | Does the M read with dark faces, or do the faces need ≥ 50 % by f72 (C-3)? | blocking | strips to a zero-context critic; PLAN-READABLE |
| Q-b | Does a handover through the light at ×3.3–4.4 feel like flying "into the cut"? | plan numbers (no render), then blocking at 24 fps | `camera_speed.png`, review.mp4 |
| Q-c | Which blade geometry: cards facing the lens at stacked depths, or sheets parallel to the travel? | blocking A/B, two 29-frame clips | compare.mp4 |
| Q-d | Which tear direction: from the tip outward (spark at T1, as proposed) or from the edge to the tip, like a blade entering? | blocking A/B of f13–72 | compare.mp4 |
| Q-e | Which join: Bridge wipe, blade wipe or no join? | motion (blur decides a wipe) | review.mp4 + VID-* |
| Q-f | Does the spill read as a rim with a frontal camera (R-6)? | 2 lit probes at blocking size | stills + EDGE-CONTRAST |
| Q-g | Standard or Filmic for exact colour (R-1, R-2)? | 1 probe still (colour does not need resolution) | BRAND-DE |
| Q-h | Are there seam lines at the lock-up (R-5)? | 1 look-dev still at 200 % | crop + SEAM-DIFF |
| Q-i | Does the type read at the delivery size, and does it emerge without a pop? | motion (letter_emergence_px); silhouette at 1600×900 | LA-*-PX, SIL-* |
| Q-j | Is the hold's glint visible above white without veiling? | 1 look-dev still with `--ref` | GLOW-HALO, LEGIBILITY |
| Q-k | What does a corridor frame cost to render (emission + glare on CPU)? | first motion pass | `render_bench.py summarize` |
| Q-l | Is generation needed for corridor richness at all? | look-dev stills of the Blender corridor first | stills for D-15 |

## 8. Decisions that belong to the Director (QUESTIONS: nothing here is decided)

BRIEF.md cites these by the same numbers: Q-1 in the brief = **D-1**, Q-2 = **D-2**, Q-12 = **D-12**.

| # | Question |
|---|---|
| D-1 | Is the received JPEG (sha256 `41a2295a…`) the approved master? Is there a vector file, and are there licensed font files for MICAF and STUDIOS? The JPEG serves blocking but not a final. Are the colours intended, including STUDIOS being paler (#F79A59) than the mark's orange (#FE8F40)? What colour tolerance should BRAND-DE use? |
| D-2 | What does MICAF stand for or mean? What three tone words, and what must the audience feel? |
| D-3 | Direction: A "Light in the cut" (recommended), B "The gradient opens", C "The Bridge slides home", or a mix? |
| D-4 | Which versions, at which exact lengths? Proposed: theatrical 15.0 s, sting 4.5 s, bumper 2.0 s. Where does each play? Is a bumper with only 1.2 s of complete lock-up acceptable? |
| D-5 | 2.39:1 scope inside 16:9, or full 16:9? The plan renders 16:9 and composes for a centred scope extraction, so both stay open. What delivery size and frame rate? |
| D-6 | Lock-up treatment: a dark field with the cuts as light (display white at rest, white-gold only in motion), cuts knocked out to black, or a white end card as on paper? Is "the cuts glow on black" acceptable as a brand reading? |
| D-7 | Lock-up framing and lens. Proposed mark width 24–27 %W: at 30 %W the lock-up fills 70.6 %H of the scope picture. Which lens? Ray alignment is exact for one lens only. Is the ending front-on? Is the opening framing mark-centred? |
| D-8 | Materials and mood: flat emissive brand colour (artwork-exact) or a lit 3D material? What extrusion depth? |
| D-9 | May the M split into RED PILLAR, BRIDGE and ORANGE PILLAR along the extended slashes during the motion (seam 2 leaves a 27 px orange tip)? The M is exact at the lock-up. |
| D-10 | Is the interior palette (warm only: crimson to white-gold, blades at ≈45° and ≈54°) an approved extension of the brand? Is any cool accent allowed? |
| D-11 | Sound route: a composer, a code-synth temp (timing only), or paid AI music? Is "strike, strike … resolve" the sonic logo? What loudness spec (default EBU R128 −23 LUFS)? |
| D-12 | "toggleops" MCP: it is not connected in this session. What is it, and is it needed? |
| D-13 | Do you want a per-film variant system, like Netflix's per-title N? If so, the interior is built with parameters. |
| D-14 | Will you supply Netflix screen recordings for a private frame-level study (NF_01, picture and audio)? Study only, never in a deliverable or a model input. |
| D-15 | Paid generation: **none is authorised.** Do you want a costed Seedance (or Higgsfield) plan for corridor richness after blocking? Every call needs your recorded words. Identity pixels always come from Blender. |
| D-16 | Exemptions E-1 to E-7 (§5): each one, in your words, if its check fails. |
| D-17 | Join (beat 7): Bridge wipe, blade wipe, or a continuous move with no join? |
| D-18 | Sting ending: to black (content follows) or a mini lock-up? |
| D-19 | Stage approvals (identity still, blocking, motion, look-dev, final): each only in your own message, recorded with `gate.py approve`. |

## 9. Alternatives (storyboarded by the main session for D-3)

**B, "THE GRADIENT OPENS"** (archetype B + T-GRADE-10).
- The flat M arrives piece by piece; it is readable; the camera pushes into the Bridge where red meets orange; the gradient
  opens into broad translucent warm sheets at 45°.
- Recipes and checks are as A without the strikes.
- Extra risks: the highest derivative distance (it is Netflix's own idea, the spectrum in the ink); stacked translucent sheets
  are noisy and slow on a CPU (HYPOTHESIS, Q-k).

**C, "THE BRIDGE SLIDES HOME"** (archetype G/E).
- Three monoliths in a dark haze world, seen low at three-quarter; the pillars stand and the Bridge seats between them; light
  blazes through the narrowing gaps; the camera arcs to the frontal lock-up.
- Recipes:
  - `id/emblem-reveal.md`;
  - `anim/contact-and-settle.md` (the seating is a contact: accelerate in, react after);
  - `anim/coordinated-motion.md`;
  - `lvfx/motivated-volumetric-light.md`;
  - `cam/camera-moves.md` (orbit; pan budget HFOV/7 s, ≈ 5.7°/s at 50 mm).
- Checks: MOT-PENETRATION, MOT-HOVER, MOT-CLEARANCE, VIEW-*, CAM-CROSSING, light_qc.
- **DERIVED challenge:** the two seams open by 2.5° downward (§2). In the plane, the Bridge can only reach home without
  intersecting the pillars by sliding **up** along the seams, where it wedges home like a keystone. "Slides down its diagonal"
  intersects the pillars, unless it arrives from in front, in depth.
- Lessons that weigh against C:
  - `L/11-22-hard-edged-homogeneous-haze-boxes-crease-the-image-along-the.md`;
  - `L/11-22-near-lights-scatter-in-a-haze-volume-and-veil-the-whole-fram.md`;
  - `L/11-22-dark-fronts-are-not-light-gating-a-back-panel-and-a-low-graz.md`;
  - `L/11-21-exiting-the-letter-room-forces-a-big-turn-it-lands-at-the-re.md`;
  - `L/11-22-blending-the-aim-toward-the-final-camera-direction-adds-rota.md`;
  - `L/11-22-a-camera-turning-fast-across-large-uniform-surfaces-reads-as.md`: monolith faces are exactly such surfaces.
- It is the most expensive of the three (CPU volumetrics).

## 10. Not verified by the planning lead
- **The sting's readable window, the pass-through scales and the seam lines** are DERIVED from the trace. They assume 27 %W,
  2.39:1 and 50 mm. None has been rendered.
- **`push_through_scale`** was measured only up to ×1.76. Values above that are its own extrapolation, and the measurement
  came from a Netflix thumbnail tile.
- **The ×3.3–4.4 handover** is not yet known to *feel* like entering the cut (Q-b).
- **No audio of any ident** has been analysed (R-14).
- **The brief's "16 vertices" for the mark polygon:** my RDP pass gives 12 straight edges. The difference is in the method,
  not in the shape.
