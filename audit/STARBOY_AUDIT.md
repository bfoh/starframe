# STARBOY MOVIES ident "The Five Legacies": production audit

Audit date: 20 Nov 2026. This audit was read-only: nothing under `~/Desktop/starboy` or `~/Desktop/homemade` was created, changed, moved or renamed. No Blender or render job was run, and no paid service was called. Frames were extracted with `nice -n 19 ~/.local/bin/ffmpeg` from the delivered MP4s.

> **Errata after the independent citation check (20 Nov 2026, `audit/CITATION_CHECK.md`).** 13 of 16 checked claims confirmed, 3 differ, none unsupported. Corrections are made inline below and marked *[corrected]*:
> 1. §6(d) cause 5 was wrong: the `rear` material is defined but never assigned; the film rear is polished gold (`field` = 0 on every rear vertex, `S/proc_rear.py:117`; the ring hangs with `gold`, `S/proc_scene.py:279`). Re-checked by the lead auditor (read-only grep).
> 2. Render totals: an independent log parse gives 11,228 frames and 52.1 h (this audit: 11,146 frames, 55.1 h). The order of magnitude stands; both figures are shown.
> 3. Some critic line numbers are one line off (`ROUNDS_R02.md` :75/:284/:76 → :74/:283/:75; `FORMATION_PROOF_REPORT.md` O1–O3, O7 one line later). The quoted text is correct.
> 4. "Pale, featureless sky" in B12 is imprecise: cloud shapes are visible behind the symbols from frame 652.
> 5. The neck "column" in the approved iteration 6 comes from the blend between poses (head passes straight up at λ ≈ 0.35), not from curvature 0 (which describes iterations 1–5).
> 6. §6(a) omitted a candidate cause for the tan sea: a tan haze emission (0.50, 0.38, 0.26) at density 0.010 wraps the sea shots. Which dominates is untested.

**Evidence rule.** Every finding cites a file and line, a frame number, or a transcript timestamp. Each technical cause is marked **VERIFIED** (proven by a file, a line of code or a measurement) or **HYPOTHESIS** (not proven). Where nothing was found, the report says "no evidence found".

**Path shorthand**

| Short | Full path |
|---|---|
| `P/` | `~/Desktop/starboy/STARBOY_THE_FIVE_LEGACIES/` |
| `S/` | `P/scripts/` |
| `FP/` | `P/06_FILM_PRODUCTION/` |
| `PV2/` | `FP/PROCESSION_V2/` |
| `R02/` | `PV2/R02/` |
| `DIR/` | `FP/00_DIRECTOR/` |
| `PACK/` | `~/Desktop/starboy/STARBOY_FIVE_LEGACIES_PROCESSION_V2/` (the Director's pack) |
| `MEM/` | `~/.claude/projects/-Users-ebenezerbarning-Desktop-starboy/memory/` |
| `E/` | `/Users/ebenezerbarning/Desktop/STARFRAME/audit/evidence/starboy/` (16 JPEGs, 1.2 MB, all cited below) |

**Frame numbers.** Unless stated otherwise, frame numbers refer to `R02/02_ANIMATIC/PROCESSION_ANIMATIC_r02_t42_r12d_review.mp4`: 640×360, 24 fps, 1008 frames, 42.00 s. Its burn-in frame counter was checked against the decoder position at frame 540.

**Shot map used throughout**, taken from the burn-in captions:

| Shots | Frames |
|---|---|
| B01–B04A (the act) | 1–372 |
| B05 | 373–396 |
| B06 | 397–468 |
| B07 | 469–504 |
| B08 | 505–528 |
| B09 skim | 529–564 |
| B10 strike | 565–600 |
| B11 glide | 601–636 |
| B12 ascent | 637–690 |
| B13 night | 691–726 |
| B14 | 727–780 |
| B15 | 781–828 |
| B16 turn | 829–912 |
| B17 name | 913–1008 |

---

## 1. Sources read

**The Director's directives** (`DIR/`)
- `DIRECTOR_PRODUCTION_AUTHORIZATION_2026-11-14.md`
- `DIRECTOR_PREPRODUCTION_INTEGRATION_2026-11-14.md`
- `DIRECTOR_CORONATION_TURN_2026-11-15.md`
- `DIRECTOR_R02_GEOMETRY_QC_ADDENDUM_2026-11-15.md`
- `DIRECTOR_R02_FORMATION_ADDENDUM_2026-11-16.md`
- `DIRECTOR_R02_CONNECTED_AWAKENING_2026-11-16.md`
- `DIRECTOR_R02_HOLLYWOOD_POLISH_2026-11-19.md`
- The Director's pack `PACK/`: `01_DIRECTOR/CONCEPT_AND_SCREENPLAY.md`, `03_STORYBOARD/SHOT_DESIGN.md`, `05_LOOK/CINEMATOGRAPHY_VISUAL_BIBLE.md`, `07_WORKFLOW/ASSET_REUSE_AND_TECHNOLOGY.md`, and the folder listing.

**Transcripts**
- Director's messages from the Claude Code transcripts for sessions `b5829649-1dcc-45ff-a8d1-f77bce3364d2` (13–20 Nov) and `52db233c-4fcb-4cee-8fab-15474c77d054` (13 Nov).
- Both typed and queued (mid-turn) messages were extracted. Pasted directives were matched to the `DIR/` files.

**COOK ledgers and reports**
- `PV2/R02/06_COOK/ROUNDS_R02.md`: rounds 0–12d, read in full.
- `R02/06_COOK/ROUND12_POLISH_DESIGN.md`
- `R02/09_DIRECTOR_REVIEW/DIRECTOR_R02_PRODUCTION_REPORT.md`
- `R02/09_DIRECTOR_REVIEW/DIRECTOR_R02_ROUND12_REPORT.md`
- `R02/07_FORMATION_PROOF/FORMATION_PROOF_REPORT.md`
- `PV2/06_COOK/COOK_LEDGER.csv` and `PV2/06_COOK/ISSUES.md`
- `PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md`
- `PV2/09_DIRECTOR_REVIEW/DIRECTOR_REVIEW_PACKAGE.md`
- `FP/05_COOK/ROUNDS.md` (the first film version: hero, animatic and turn gates)
- `FP/09_CORONATION_TURN_PROOF/REAR_GEOMETRY_AND_RIBBON_ISSUES.md`
- `P/01_LOGO/V3_REFINEMENT/09_CRAFT_WORKSTREAMS/05_COOK_QC/ROUNDS.md`
- `P/01_LOGO/STARBOY_LOGO_V3_PRODUCTION_BASELINE/README.md`

**Critic reports, verbatim**
- `PV2/06_COOK/critics/RUBRIC.md` and `CRITIC_1..5_*.md` (r01, with dual scores)
- `R02/06_COOK/critics/`: `RUBRIC_R02.md`, `RUBRIC_FORMATION.md`, `RUBRIC_ANIMATIC_t42.md`, `RUBRIC_POLISH_r12.md`, `CRITIC_r1_*`, `CRITIC_r2_*`, `CRITIC_animatic_F_t42.md`, `CRITIC_polish_G_r12.md`

**Code** (`S/`)
- Read: `proc_scene.py`, `r02_make_scene.py`, `r02_plan.py`, `proc_plan.py`, `r02_awaken.py`, `proc_rear.py` docstring, `proc_post.py`
- Grepped: `film_scene.py`, `fl_sculpt_scene.py`, `r02_scene.py`
- A read-only inventory pass covered all 117 .py files for Q7. It was delegated, and its results are summarised and spot-checked in section 7.

**Render logs and runners**
- 127 Blender logs under `P/`, parsed for per-frame `Time:`/`Saved:` lines.
- Previous-session runner scripts (`render_film_t42.sh`, `render_r12.sh`, `render_r12d.sh`, `render_guarded.sh`) in that session's scratchpad.

**Memory**
- `MEM/MEMORY.md`, `MEM/starboy-five-legacies-film-production.md`, `MEM/blender-background-cpu-only.md`

**Frames**
- The r12d review MP4.
- `R02/07_FORMATION_PROOF/AWAKENING_t42.mp4` (the round 9 proof the Director reacted to on 17 Nov, 480×306).
- `FP/02_ANIMATIC/GOLD_ACT_V_r03_views` (15 Nov gold turn).
- The Director's Image #22 (948×558).

**Measurements made for this audit**
- Per-frame mean luma (`signalstats` YAVG) and saturation (SATAVG) over all 1008 frames of `PROCESSION_ANIMATIC_r02_t42_r12d_clean.mp4`.
- Per-log render statistics.

**Git (read-only)**
- `git log` on `P/`: 72 commits, from 14 Nov 22:56 ("Freeze STARBOY_LOGO_V3_PRODUCTION_BASELINE") to 20 Nov 13:39 ("round 12d").

**Hardware**
- `sysctl`: Intel i7-4770HQ @ 2.20 GHz, 4 physical / 8 logical cores, 16 GB RAM.

---

## 2. The Director's verbatim feedback timeline

Times are UTC from the transcripts. "Queued" means the message was typed while the agent was working.

| When | Context | Verbatim (excerpt) |
|---|---|---|
| 13 Nov 20:55 (queued) | logo rejection | "Technical geometry validation does not constitute creative approval." |
| 13 Nov 22:45 | greybox review (older project, *The Boy Who Woke the Stars*) | "technical QC is not equivalent to cinematic approval." / "Conduct a proper normal-speed motion review" / "Report any actual visual defects separately from numerical QC results." |
| 13 Nov 23:06 | same | "V001 IS ACCEPTED AS A TECHNICAL AND LOOK-DEVELOPMENT BASELINE, NOT AS AN APPROVED CINEMATIC LOOK." |
| 14 Nov 06:35 | older project | "[Image #6]this is looking so amatuerish and it's giving cause for worry. what could be the problem, is bcause blender is not working well on my mac ? if it is , what's the alternative i can use. i need very professional productions and rendering. what's going on?" (Image #6 is not on disk.) |
| 14 Nov 11:25 (queued) | logo | "[Image #10] this is how i want the logo to look and feel like" |
| 14 Nov 16:13 | logo r03 | accepted as a technical milestone, not as a brand master |
| 14 Nov 21:49 | production authorisation (`DIR/…AUTHORIZATION…md`) | L86 "Avoid generic spinning logos." L224 "Do not confuse a successful render with a successful film shot." L290 "Do not substitute simplistic procedural motion for compelling filmmaking." |
| 15 Nov 06:28 | Coronation Turn (`DIR/…CORONATION_TURN…md`) | L32 "The rear of the emblem must be professionally modeled. Do not show unfinished geometry, exposed construction artifacts or hollow surfaces…" L48 "Do not suddenly stop, snap back, dissolve or reverse the rotation to conceal unfinished geometry." L125 "Document any rear-geometry or ribbon-modeling issues that prevent a convincing rotation." |
| 15 Nov 10:07 | Procession V2 master directive (`PACK/`) | `CONCEPT_AND_SCREENPLAY.md:22` asks for "a short coherent V-shaped splash, droplets, wake and sound". `ASSET_REUSE_AND_TECHNOLOGY.md:13`: "This Mac can previsualize, not economically final-render full fi[lm]". |
| 15 Nov 18:44 | r02 geometry QC addendum, with Image #18 (`DIR/…GEOMETRY_QC_ADDENDUM…md`) | L16 "Three separate, physically convincing water-skimming interactions." L17 "A clearly visible ascent from the ocean, through the clouds and beyond the horizon before the ring appears." L19 "A complete 360-degree coronation rotation with all five symbols represented on the reverse of the emblem." L98 "…the fully sculpted 360-degree coronation turn." L114 "Protect the geometry. Perfect the movement. Elevate the filmmaking." |
| 16 Nov 05:34 | formation addendum (`DIR/…FORMATION_ADDENDUM…md`) | L10 "The gradual emergence from the earth is improving, but we have lost the individual formation animations of four Adinkra symbols. Only Sankofa receives a sufficiently recognizable transformation." L40 "Do not simply reveal completed sculptures through opacity, scale changes or sudden mesh substitutions." |
| 16 Nov 05:38 (queued) | | "take all decisions because i will be away for 13hours" |
| 16 Nov 07:00 | connected awakening (`DIR/…CONNECTED_AWAKENING…md:24`) | "…five legacies awakening as one, not five unrelated symbol animations." |
| 17 Nov 00:06 | after the Formation Proof (round 9) | "42 s approved, go ahead with the next round" |
| 17 Nov 00:36 (queued) | same proof | "two quick things: 1 let the sankofa neck turning look natural. let it appear as a bird which turns it's neckwards. let it just extend the neck backwards instead of the current mechanical shift we see. also the next symbol afterwards does not animate from the soil. it just emerges already formed. let the rings emerge from the soil to form the symbol" |
| 17 Nov 04:45 (queued) | | "and take control of all decisions till you finish" |
| 17 Nov 17:51 | round 10, iteration 5 | "[Image #22] for the sankofa, the bird must emerge like a normal bird whose head points forwards before bending the neck backwards. i like the neckbending though. maintain every other parts" (`E/c0_director_image22.jpg`) |
| 18 Nov 20:01 | round 10, iteration 6 (the act) | "approved" |
| 19 Nov 17:51 | after the 42-s animatic, round 11 (`DIR/…HOLLYWOOD_POLISH…md:5-15`) | "use the /cinematic-ident and the /cinematic-web-motion to polish this ident and make it hollywood standard … the procession of the adinkra symbols, make them more cordinated and cinematic.the friction of the 3 symbols, let it be natural, let the hovering over the water start from a lower level, the symbols touch the surface of the water before to increase their height and ascend into the sky. let the ascencion of the symbols into the sky be natural and cinematic.once they enter the clouds, let them emerge into a dark night sky with stars, here make sure the lighting and camera works is perfect. the ring emerges, the symbols encircles the ring in a cordinated manner before they fall into their places on the ring … i want to see them in action such that the output will be a hollywood grade ident" |
| 20 Nov 13:13 | after round 12d | "But the name is HomeMade Entertainment. And also if the name can come right after after the logo reveals than it showing up before it joins with the logo. feedback from the ceo of homemade entertainment. please effect these changes and keep all other parts not mentioned" |

No evidence was found of a written Director verdict on the artistic quality of the r12d journey (frames 373–1008). The only message after it is the 20 Nov name note.

---

## 3. Answers to Q1–Q7

### Q1. Why the animation fails to communicate the Director's intended movement

1. **The "formation" can only move finished, rigid parts, so assembly reads as parts lifting into place.**
   - **VERIFIED.** `R02/06_COOK/ROUNDS_R02.md:407`: "Every part is baseline geometry moved rigidly: no opacity, no scaling, no mesh swap."
   - This obeys the Director's ban at `DIR/…FORMATION_ADDENDUM…md:40`. But with neither rule-breaking options (opacity, scaling, mesh swap) nor real deformation available, a symbol can "form" only by translating and rotating pieces that are already finished.
   - The AI's own proof report records the result. `R02/07_FORMATION_PROOF/FORMATION_PROOF_REPORT.md:235` (O5): "Adinkrahene, Gye Nyame and Dwennimmen read partly as lifts: much of their assembly is in depth, or a turn of a spiral about its own eye."
   - The project memory records the lesson. `MEM/starboy-five-legacies-film-production.md:51`: "A spiral turning about its own eye barely changes on screen".
   - In frames, `E/q1_r09_adinkrahene_174-223.jpg` is from the round 9 proof the Director saw on 17 Nov. Adinkrahene's three rings come up already nested and concentric at 195–223. That is the "it just emerges already formed" the Director described (17 Nov 00:36).
   - The proof caption at those frames reads "B03" for what the plan calls B04. This is a labelling slip, recorded as H17 in `PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md`.
2. **The symbols hover instead of meeting the ground or the water.**
   - **VERIFIED.** `FORMATION_PROOF_REPORT.md:232` (O3): "The formed symbols hover just above the soil, with no contact, crater or settle". O7 (`:236`): "The soil barely reacts at the breach; the metal comes up clean".
   - The Director had to ask again on 19 Nov for the symbols to "touch the surface of the water" (polish directive L8-9).
3. **The movement is often too fast to read at 24 fps, and the film has no motion blur.**
   - **VERIFIED.**
     - B04 crane at "about 41 m/s at the plan's scale, frame 325" (`FORMATION_PROOF_REPORT.md:231`, O2). The AI's own camera check did not catch it (`ROUNDS_R02.md:614-616`).
     - Head of Sankofa: "at most 10.0° a frame" (`ROUNDS_R02.md:760`).
     - Ring orbit: "about 10° per frame of rotation … with no motion blur. Risk of strobing" (`CRITIC_polish_G_r12.md:52`).
     - The B06 hairpin camera panned 29.2° a frame before round 5 (`ROUNDS_R02.md:213-254`).
   - Motion blur is off throughout the film: decision I2 (`DECISIONS_AND_CONFLICTS.md:162`) and J11 (`:188`).
   - The Formation Proof R10 report had told the Director "motion blur on". I2 records that this "was wrong" (`:162`; `MEM/starboy-five-legacies-film-production.md:100`).
4. **All motion is written as mathematical functions of the frame number. No animator ever poses or scrubs it.**
   - **VERIFIED.** Blender runs only headless. `MEM/blender-background-cpu-only.md:11-13`: "No interactive window, no Metal/GPU"; the GUI "crashes during Metal initialisation".
   - The choreography is `plan(F)`, a pure function baked to keys. This is from the inventory pass, citing `S/proc_plan.py:776-797` and `S/r02_plan.py:1645`. Easing comes from generic smoothstep and quintic curves (`S/film_plan.py:47-58`).
   - The Director warned against exactly this (`DIR/…AUTHORIZATION…md:290`).
   - **HYPOTHESIS:** this way of working is why the motion reads as "mechanical" (Director, 17 Nov 00:36) rather than performed. Anticipation, overlap and weight exist only where someone wrote them into code.
5. **The causal "pulse" that should link the five awakenings is not visible.**
   - **VERIFIED.** O1 (`FORMATION_PROOF_REPORT.md:230`): "The pulse cannot be followed in daylight." Round 8 C2 spent three iterations on it (`ROUNDS_R02.md:538-556`).
   - The Director's "awakening as one" (`DIR/…CONNECTED_AWAKENING…md:24`) therefore has no visible carrier.
6. **The orbit around the ring is staged in the screen plane.**
   - **AI CRITIC G (round 12)** `CRITIC_polish_G_r12.md:93`: "The orbit is a flat carousel in the screen plane".
   - In frames, `E/q1_B14-B15_orbit_745-773.jpg` shows the five as small, equal-sized discs placed around the ring, with no pass in front of or behind it.
   - **VERIFIED** as a deliberate rule: `MEM/starboy-five-legacies-film-production.md:51` says "assembly moves should be in the picture plane".

### Q2. Why some scenes look like flat motion graphics rather than 3D cinema

1. **Depth of field is switched off for the whole Procession.**
   - **VERIFIED.** `S/proc_scene.py:737` and `S/r02_scene.py:976` set `cd.dof.use_dof = False`.
   - The earlier film scene had it on (`S/film_scene.py:357` `use_dof = True`, with keyed focus at `:446`). The Procession dropped it.
   - The post pass adds only bloom, a flash, vignette, grain and burn-in (`S/proc_post.py:42-60`). It adds no defocus.
2. **There is no motion blur** (I2 and J11, as in Q1.3). Fast moves render as crisp, stepped CG.
3. **There is no volumetric atmosphere.**
   - **VERIFIED.** No volume shader exists in `proc_scene.py` or `r02_make_scene.py`. The only match for "volume" is a ray-visibility flag at `r02_make_scene.py:536`.
   - The cloud is ten flat horizontal quads, 800×800 units each (`r02_make_scene.py:269-277`). The production report confirms: "slices of 3D noise, not volumetric cloud" (`DIRECTOR_R02_PRODUCTION_REPORT.md:318`).
4. **The middle third is bleached, which removes the cues for depth.** Measured for this audit with `signalstats` on the clean r12d MP4:

   | Shots | Mean Y (8-bit) | Mean saturation |
   |---|---|---|
   | Act | 99 | 24.0 |
   | B05–B07 forest | 92–117 | 16.6–20.0 |
   | B08–B11 sea | 180–198 | 10.3–12.3 |
   | B12 ascent | 205.2 | 7.4 (lowest in the film) |
   | B13–B17 night | 55–77 | 10.8–17.2 |

   - **AI CRITIC F** (`CRITIC_animatic_F_t42.md:97`): "The middle third is a different film … gold symbols on a cream sky have little figure-ground separation".
   - **AI CRITIC G** (`CRITIC_polish_G_r12.md:83`): "It plays like three different days."
5. **The world is code-built proxy, and the sculptures are flat extrusions.**
   - **VERIFIED.** `DIRECTOR_R02_PRODUCTION_REPORT.md:313`: "the whole world (soil, forest, beach, sea, cloud deck, sky): proxies".
   - The gold is one flat Principled metal, (1.0, 0.56, 0.16), roughness 0.20–0.30. It has no texture, wear or micro-detail (`S/proc_scene.py:119-136`).
   - **AI CRITIC C2 (r01)** `PV2/06_COOK/critics/CRITIC_2_G2_NECK.md:13`: "the sculpture is a plain extrusion with no relief".
6. **The staging is parallel to the screen.**
   - In frames, `E/q2_B06-B07_forest_400-491.jpg` shows the five in a single straight row, parallel to the image plane and at near-equal size, from 400 to 491. Trees wipe past them, but the symbols themselves never change depth relative to each other.
   - **HYPOTHESIS:** this row-like staging, together with picture-plane assembly (Q1.6), is the main "motion graphics" signature.

### Q3. Why camera movement and transitions lack continuity

1. **The cuts break screen geography and exposure.** Critic F listed the breaks (`CRITIC_animatic_F_t42.md`), and Critic G repeated several. `E/q3_cut_pairs.jpg` shows the outgoing and incoming frame at six cuts.

   | Cut | Problem | Source |
   |---|---|---|
   | 372→373 (act into journey) | near jump cut; "same screen x positions" | `CRITIC_polish_G_r12.md:35` |
   | 480→481 | "near-jump cut" | F, `:40` |
   | 528→529 | exposure jump, L 150.8→203.7; saturation 124→34 | F, `:41` |
   | 564→565 | scale jump; Dwennimmen cut by the top edge at 565 | seen in `E/q3_cut_pairs.jpg` |
   | 624→625 | "the line is crossed" | F, `:50` |
   | 690→691 | "the hidden join is not hidden" | G, `:44` |
   | 696–700 | the night arrives in four frames | G, `:48` |
   | 780→781 | "the camera flips from below to above" | F, `:65` |
   | 840→841 | "axial jump cut" | F, `:73` |

2. **Keys are baked linearly across cuts**, so motion is not continuous through an edit and blur cannot be switched on.
   - **VERIFIED.** `R02/06_COOK/ROUND12_POLISH_DESIGN.md:130-132`: "`--blur 1` would centre a 180° shutter on keys baked linear across every cut … Blur needs cut-aware keys … an engineering task for the final."
3. **The cameras are solved per shot, and some of them hunt or whip.**
   - **VERIFIED.** `MEM/starboy-five-legacies-film-production.md:78`: "Weighted 'follow what's alive' cameras hunt when events overlap".
   - B10 tilted 3.5–4° a frame and B13 whipped 4–6° a frame (`ROUNDS_R02.md:294-300`).
   - Frame 300 went black because the camera passed through a trunk (`ROUNDS_R02.md:213-254`).
   - B03's push-in overlaps the neck turn (`ROUNDS_R02.md:729-731`).
4. **The film was built as separately frozen blocks.**
   - **VERIFIED.** The act (1–372) is frozen by fingerprint (`S/r02_freeze_r11.py`, `--check` expects 372/0). The journey was rebuilt behind it in rounds 11–12d.
   - Each problem was capped at three iterations, for example "Round 3c (third and last iteration on the passage)" (`ROUNDS_R02.md:162`).
   - **HYPOTHESIS:** fixing one block at a time with a hard cap produces local fixes and leaves the joins between blocks as the weak points. This matches where the defects cluster: 372/373, 528/529 and 690/691.
5. **There is no single continuous light and colour script.** See the measurements in Q2.4.

### Q4. Why the materials, water, atmosphere and interactions look weak

The details are in case studies (a) and (b). The summary:

- **The sea** is a height grid of 361×435 vertices at about 0.05-unit spacing (`S/proc_scene.py:571-577`). At the plan's scale of 1 unit = 10 m (decision B1), that is about 0.5 m.
  - The waves are six sine waves (`S/proc_plan.py:105-115`). The wake is a closed-form ring-wave formula (`S/r02_plan.py:1011-1040`).
  - The production report calls it "a proxy model, not a fluid simulation" (`DIRECTOR_R02_PRODUCTION_REPORT.md:317`). **VERIFIED.**
- **The spray** is glass spheres: transmission 1.0, roughness 0.03, IOR 1.33 (`S/proc_scene.py:615`).
  - **AI CRITIC C3 (r01)**: "The droplets look like glass marbles, and the wake bulge looks matte, like sand" (`PV2/06_COOK/critics/CRITIC_3_G3_WATER.md:12`). **VERIFIED** as the material.
- **The foam** is a diffuse colour mixed in by a vertex attribute (`S/proc_scene.py:581-597`). It shows as flat white strokes (`E/a1`, `E/a3`). **VERIFIED.**
- **The symbols are never wet after contact.**
  - `metal()` has no wetness term (`S/proc_scene.py:121-133`).
  - A "wet" attribute exists only on the terrain (`:304-313`). **VERIFIED.**
- **The gold** is one untextured material for all the sculptures (`S/proc_scene.py:135-136`).
  - In the night shots it falls to "brown blobs": "mean luma of symbol pixels ≈49–60" (`CRITIC_polish_G_r12.md:49`).
  - The ring starts "pale ivory" (`:51`).
- **The soil** has a deterministic heave, trench and clod simulation on a 1 cm lattice (`S/r02_awaken.py:710-712, 836-961`).
  - Critics still found "the soil barely reacts" (O7).
  - The production report lists "soil that reacts" as missing (`DIRECTOR_R02_PRODUCTION_REPORT.md:324`).

### Q5. Why full rendering takes so long

The per-log table is in section 5. The causes:

1. **The render runs on the CPU of a 2014 laptop, and the GPU cannot be used.**
   - **VERIFIED.** `sysctl` reports an i7-4770HQ with 4 cores / 8 threads and 16 GB. `MEM/blender-background-cpu-only.md:13` records that the Blender GUI and GPU crash on this Mac.
   - The Director's own pack says the Mac "can previsualize, not economically final-render" (`PACK/07_WORKFLOW/ASSET_REUSE_AND_TECHNOLOGY.md:13`).
2. **The whole world is rebuilt on every frame.**
   - **VERIFIED.** Each frame rewrites:
     - the 157,035-vertex sea (`S/proc_scene.py:859`);
     - the soil lattice of 401×97 nodes (`S/r02_awaken.py:710`);
     - the spray points.
   - Measured from the logs: the scene-sync phase takes 24% (r11) and 21% (r12) of frame time, with medians of 6.0 s and 9.8 s a frame. The one-off world build took 336 s in r12 against 227 s in r11.
3. **The light paths are expensive.**
   - **VERIFIED.** The transparent bounce limit was raised to 32 for the ten cloud slices; at 8, "a ray through all of them returned black" (`S/r02_make_scene.py:262`).
   - B10 spray frames use 12 transmission and 14 total bounces (`:548`).
4. **Every round re-renders whole blocks.**
   - **VERIFIED.** Logged render time on the 42-s film animatic family alone is 21.5 h for 2,192 frames. That is r11 6.0 h + 0.76 h resume, r12 9.8 h, r12d 3.0 h, plus samples and dock.
   - Across all 127 logs: 11,146 frames, 55.1 h of rendering plus about 7.1 h of build overhead. *[corrected]* An independent parse gives 11,228 frames and 52.1 h (`CITATION_CHECK.md`); the long runs differ by 3–6 %.
5. **The disk filled during the r11 render** on 19 Nov at 03:38, at frame 806. The run had to be resumed: there is a traceback in `render_t42.log`, and the ledger records it in round 11 (`ROUNDS_R02.md:805-856`). **VERIFIED.**
6. **The r12 render ran about 2.3× slower per frame than r11 at the same settings** (640×360, 16 spp).

   | | r11 | r12 / r12d |
   |---|---|---|
   | Median per frame | 21.9 s | 50.7 s |
   | B16 median | 9.2 s | 57.4 s (r12d) |

   - **The cause is not established.**
   - **HYPOTHESIS:** CPU contention. During this audit the load average was 64–130 while another render was running; it was not measured during r12.
   - **HYPOTHESIS:** round-12 scene changes, such as the new night deck and studio environment.
7. **Estimate for a final render (HYPOTHESIS: assumes linear scaling with pixels × samples; adaptive sampling would change it).**
   - 1920×1080 has 9× the pixels of 640×360, and 64 spp is 4× the samples of 16.
   - From r12's median path-trace time of 35.3 s, that is about 1,270 s (21 minutes) a frame.
   - For 1008 frames, that is about 356 h, roughly 15 days of CPU time.
   - The production report already says "1080p or above needs a GPU workstation or a studio" (`DIRECTOR_R02_PRODUCTION_REPORT.md:332`).
   - Memory's "1080p/64spp ≈ 2 min/frame" (`MEM/blender-background-cpu-only.md:13`) was measured on a different, simpler scene from the older project. It does not apply to this one.

### Q6. Why COOK reviews report acceptable quality while the Director finds the film artistically inadequate

**Scores and Director messages in the same window:**

| Date | AI critic (file) | Scores | Director, same window |
|---|---|---|---|
| 15 Nov | r01 critics C1–C5 (`PV2/06_COOK/critics/CRITIC_1..5`) | previs 5–8, **final imagery 2–5** (e.g. C5 turn 7/3, 6/3, 6/3, 7/4, 6/3, 8/5) | 18:44: "Protect the geometry. Perfect the movement. Elevate the filmmaking." (`GEOMETRY_QC_ADDENDUM:114`) |
| 15 Nov | first film, hero proof critic A (`FP/05_COOK/ROUNDS.md`) | 4/4/3/5/3/4, "competent previs, not cinema-quality craft" | 06:28: the rear "must be professionally modeled" (`CORONATION_TURN:32`) |
| 15–16 Nov | r02 r1 and r2 critics (`ROUNDS_R02.md:69-78, 278-287`) | emergence 5→5, neck 6→6, forest 4→4, water 5→4, ascent 3→3, turn 5→7 | 16 Nov 05:34: "we have lost the individual formation animations of four Adinkra symbols" |
| 16 Nov | round 9 formation critics A/B/C (`ROUNDS_R02.md:592-597`) | movement 5/6/7, connected 4/5/6 | 17 Nov 00:36: "it just emerges already formed" / "the current mechanical shift we see" |
| 17–18 Nov | round 10 critics C, D, E (`ROUNDS_R02.md:724-726, 782-784`) | 7/7/6/6/6/7; E 7/8/7/6/6/7 | 17:51: "i like the neckbending though"; 18 Nov 20:01: "approved" |
| 19 Nov | Critic F, r11 (`CRITIC_animatic_F_t42.md:19-22`) | forest 6, water 7, ascent 5, dock 6, turn 8, name 6 (as previs) | 17:51: "make it hollywood standard … i want to see them in action such that the output will be a hollywood grade ident" |
| 20 Nov | Critic G, r12 (`CRITIC_polish_G_r12.md:21-29`) | 6, 6, 5, **4**, 6, 6, 7, 6, 5 | 13:13: name change only. No artistic verdict found |

**Mechanisms (all VERIFIED unless marked):**

1. **The rubric stopped measuring the Director's target.**
   - In r01, critics gave two scores. `PV2/06_COOK/critics/RUBRIC.md:13-15`: "as previs" and "as final imagery: how far is it from a finished cinematic film?" The final-imagery scores were 2–5.
   - From r02 on, only "as previs" is asked (`RUBRIC_R02.md:25`).
   - The round 12 rubric adds three restrictions (`RUBRIC_POLISH_r12.md`):
     - L9 "Do not mark down noise or softness";
     - L69-71 do not ask for shapes to change;
     - L74 "Do not call the result 'Hollywood' or 'Netflix' standard, or final; it is previs".
   - Yet the Director's request that same day was "make it hollywood standard".
   - The critics were therefore structurally unable to report the gap the Director cares about.
2. **Nobody judged the film at speed.**
   - `FP/05_COOK/ROUNDS.md:136`: "The movie has not been watched at normal speed by anyone; I can only read frames." Also: "Nobody has listened to it" (`:134`).
   - `CRITIC_5_G5_TURN.md:6`: "I saw stills, not playback."
   - The rubric itself defers: "The Director's viewing at normal speed, with sound, decides" (`RUBRIC_POLISH_r12.md:13`).
   - The Director had asked for exactly a normal-speed motion review on 13 Nov 22:45.
3. **Critics are told the limitations in advance.**
   - `RUBRIC_POLISH_r12.md:6-9`: "The world is code-built proxies; the water and cloud are simple proxy models."
   - **HYPOTHESIS:** this primes the critics to score against a lowered bar.
4. **Measured QC checks the plan, not the experience.**
   - Examples: "Silhouette IoU 0.9934–0.9971" (`ROUNDS_R02.md:648-650`); "every droplet (2,192) is born at a contact sub-frame" (`DIRECTOR_R02_PRODUCTION_REPORT.md:287`).
   - These prove the plan was carried out. They say nothing about whether the result looks natural.
   - The Director said so on 13 Nov: "technical QC is not equivalent to cinematic approval."
5. **Iteration caps stop the work below the bar.**
   - The COOK rule allows three iterations per problem. The cloud passage was stopped "below the bar" after three (`DIRECTOR_R02_PRODUCTION_REPORT.md:191`; `ROUNDS_R02.md:162`).
   - Larger fixes were "kept for the Director, not fixed": a forest rebuild, a neck curl rig, and soil that reacts (`ROUNDS_R02.md:310-316`).
6. **There were reporting errors.**
   - "motion blur on" was reported for R10 and was false (`DECISIONS_AND_CONFLICTS.md:162`).
   - The asset inventory was out of date. It placed the neck rig in `proc_plan.set_neck`, but it is in `proc_scene.py:850`, and it still described the r01 swivel. (This is from the inventory pass, citing `PV2/01_DOCS/ASSET_REUSE_INVENTORY.md:30-31`.)
7. **The critics and the Director use different words.**
   - The critics say "readable", "met as previs", "largely met", "partly met".
   - The Director says "natural", "cinematic", "physically convincing", "hollywood grade".
   - The reports to the Director also carry disclaimers, for example: "not final imagery … I make no claim" (`DIRECTOR_R02_ROUND12_REPORT.md:6-8`).
   - **HYPOTHESIS:** "partly met" is read as progress by the loop, while the Director reads the same frames as failure.

### Q7. Reusable assets

See section 7 for the table. The key structural findings:

- **Importing any planning module loads the client's brand files and the pack's storyboard JSON.**
  - `S/film_plan.py:16, 29-35, 94, 122-123` loads `shots_v1.json`, `CW_curves.json` and `CW_spec.json`.
  - `S/proc_plan.py:27, 36-50` loads `SHOTS_864.json`.
  - The generic easing and quaternion maths (`S/film_plan.py:46-90`) must be pulled into its own module first.
- **Some scene builders cannot be reused as they are.** `proc_scene.py` and `r02_scene.py` run at import. `r02_scene.py` is generated (L2) and must never be edited or extracted from.
- **Brand geometry stays in the client project.** This covers the ring, ribbon, star, letters, the five symbol contours, `proc_rear.py` output, `NECK_BEND` constants, `GYE_CHORDS` and `AKOMA_TIP`. A shared library may reference it only by path.

---

## 4. Revision and score history

**Gates, rounds and critics**

| Workstream | Gates / rounds | Critics (fresh-context subagents) | Source |
|---|---|---|---|
| Logo V3 craft | r01, r02 (lettering only), r03 ("third and last round allowed") | 4 per round; verdicts "Not yet" / "show with stated reservations" | `P/01_LOGO/V3_REFINEMENT/09_CRAFT_WORKSTREAMS/05_COOK_QC/ROUNDS.md:29, 74-101, 130, 177-209` |
| Film v1, hero proof | 3 rounds (14–15 Nov) | A, B, C | `FP/05_COOK/ROUNDS.md:15-111` |
| Film v1, animatic (720 frames) | 2 rounds | D, E, F | `FP/05_COOK/ROUNDS.md:112-223` |
| Film v1, Coronation Turn | 3 rounds | G, H, I | `FP/05_COOK/ROUNDS.md:224-324` |
| Procession r01 | G1 world: 3 rounds + 1. G2 neck: 3 + critic. G3 contact: 3. G4 assembly: 1 + critic + 2 + clearance. G5 coronation: 2 + light 2 | C1–C5, plus a sixth critic | `PV2/06_COOK/COOK_LEDGER.csv` |
| Procession r02 | Rounds 0, 1, 2, 3 (3b, 3c), 4, 5, 6, 7, 8, 9, 10 (iterations 1–6), 11, 12, 12d: 21 build/render cycles | r1 A–C, r2 A–C, formation A–C, it1 A–B, it3 C, it4 D, it6 E, F, G: 17 reports | `ROUNDS_R02.md:10-973` |
| Git | 72 commits, 14 Nov 22:56 → 20 Nov 13:39 | | `git log` on `P/` |

**Scores over time**

These are previs scores (1–10) unless marked "final".

| Date | Critic | Main scores |
|---|---|---|
| 15 Nov | r01 C1 world | 6/4 comp., 5/3 light, 5/3 colour, 6/3 materials, 5/2 detail, 5/3 motion (previs/final) |
| 15 Nov | r01 C2 neck | materials 5/2, detail 5/2, motion 6/3 |
| 15 Nov | r01 C3 water | 6/4, 5/3, 5/3, 5/3, 5/3–3/2, motion 6/3 |
| 15 Nov | r01 C5 turn | 7/3, 6/3, 6/3, 7/4, 6/3, 8/5 |
| 15 Nov | film v1 turn G / H / I | 6/5/8/9/7; 7/5/8/9/8; 6/5/8/9/9 (gold 5) |
| 15 Nov | r02 r1 | emergence 5, neck 6, forest 4, water 5 (6/3/7), ascent 3, dock 4, turn 5, letters 5 |
| 16 Nov | r02 r2 | 5, 6, 4, 4 (5/3/4), 3, 5, 7, 6 |
| 16 Nov | round 9 A / B / C42 | movement 5/6/7, silhouette 7/7/7, continuity 5/6/6, timing 5/5/7, realism 5/6/6, connected 4/5/6 |
| 17 Nov | round 10 it1 A / B | 6/7/6/7/6/5; 6/7/7/6/6/6 |
| 17 Nov | round 10 it3 C, it4 D | 7/7/6/6/6/7 (both) |
| 18 Nov | round 10 it6 E | 7/8/7/6/6/7 |
| 19 Nov | r11 F | forest 6, water 7, ascent 5, dock 6, turn 8, name 6, hand-off 6, connected 6 |
| 20 Nov | r12 G | forest 6, water 6, ascension 5, night 4, ring 6, places 6, turn 7, name 6, journey 5 |

**Pattern.** Previs scores rose from 3–5 to 6–7 and then plateaued. The ascent and cloud stayed at 3–5 in every round from r1 to G. The water fell from 5 to 4 and recovered to 6–7. The only final-imagery scores ever given (r01) were 2–5.

---

## 5. Render-time table

All entries are Cycles on the CPU, i7-4770HQ. Times are seconds per frame, from Blender's per-frame `Time:` lines. Overhead is the one-off scene build at the start of a run.

| Run (log) | Resolution | spp | Blur | Frames | Median / mean / max (s) | Render h | Overhead |
|---|---|---|---|---|---|---|---|
| Film v1 hero proof r03 (`FP/03_HERO_PROOF/render_r03.log`) | 1280×720 | 40 | on | 109 (300–408) | 48.5 / 63.9 / 150.1 | 1.94 | 1 s |
| Film v1 animatic r03 (`FP/02_ANIMATIC/render_r03_a.log`) | 960×540 | 16 | | 420 | 14.3 / 13.8 / 37.2 | 1.61 | 3 s |
| Coronation clay r01 / r02 / r03 | 960×540 | 16 | off / on / on | 144 each | 9.1 / 18.2 / 16.7 | 0.37 / 0.72 / 0.65 | 1–7 s |
| Procession r01 animatic (`PV2/02_ANIMATIC/render_r01.log`) | 640×360 | 16 | off | 828 | 6.5 / 10.3 / 33.4 | 2.38 | 74 s |
| r02 motion proof r1 / r2 (`R02/04_PROOFS/motion_r1.log`, `motion_r2.log`) | 320×180 | 8 | off | 864 / 864 | 6.6 / 6.8 | 1.63 / 1.70 | 472 / 224 s |
| r02 formation act, t42 | 480×270 | 16 | off | 372 | 14.7 | 1.54 | — |
| r02 36-s animatic, stopped (`animatic_render.log`) | 640×360 | 16 | off | 268 | 16.3 / 16.8 / 29.1 | 1.25 | 308 s |
| **r11 42-s film** (`R02/02_ANIMATIC/render_t42.log`) | 640×360 | 16 | off | 788 (1–805) | 21.9 / 27.4 / 124.9 | 5.99 | 346 s |
| r11 resume after disk full (`render_t42_resume.log`) | 640×360 | 16 | off | 198 (806–1008) | 9.6 / 13.8 / 94.7 | 0.76 | 273 s |
| r11 docking fix (`render_t42_dock.log`) | 640×360 | 16 | off | 33 | 45.0 / 41.4 / 64.3 | 0.38 | 269 s |
| **r12 journey** (`render_t42_r12.log`) | 640×360 | 16 | off | 636 (373–1008) | 50.7 / 55.5 / 162.9 | 9.80 | 748 s |
| **r12d fixes** (`render_t42_r12d.log`) | 640×360 | 16 | off | 231 (417–928) | 48.6 / 46.8 / 97.1 | 3.00 | 240 s |

**Per-shot medians** (s/frame):

| Shot | r11 | r12 | r12d |
|---|---|---|---|
| B15 | 79.6 | | |
| B13 | 52.0 | | |
| B12 | 42.6 | 96.4 | |
| B08–B11 | 35–40 | B08 98.7, B10 84.5, B11 76.3 | |
| B06 | | 59.9 | |
| B16 | 9.2 | 33.4 | 57.4 |

**Totals by family** (all 127 logs):

| Family | Frames | Render hours |
|---|---|---|
| 42-s film animatic | 2,192 | 21.5 |
| Formation proofs | 2,284 | 11.0 (+3.4 h setup) |
| Procession r01 | 1,764 | 7.1 |
| Film v1 animatics | 1,754 | 5.7 |
| r02 motion proofs | 2,388 | 4.8 |
| Hero proof | 115 | 2.1 |
| Coronation | 437 | 1.8 |
| Tests | 212 | 1.1 |
| **Total** | **11,146** (independent parse: 11,228) | **55.1** (independent parse: 52.1; plus about 7.1 h of build overhead) |

Nothing has been rendered at or above 1080p for this film. The Gold Act V at 1280×720 was never rendered.

---

## 6. Case studies

### (a) The three-symbol water crossing (B09 skim 529–564, B10 strike 565–600, B11 glide 601–636)

**Observed evidence**
- `E/a1_B09_skim_537-551.jpg`:
  - the sea is bleached beige and reads like wet sand;
  - Sankofa appears to walk on the surface, with a thin white foam streak behind it;
  - a dark brown blob appears in the water at 545–547.
- `E/a2_B10_strike_574-588.jpg`:
  - droplets cling like beads around Dwennimmen's lower spirals (582–586);
  - a dark brown bulge appears in the water at 586–588;
  - Gye Nyame is at the left edge.
- `E/a3_B11_glide_603-624.jpg`:
  - Akoma's trail is a flat white stroke;
  - brown, mud-like patches sit on the sea;
  - the other four symbols are small.
- `E/q3_cut_pairs.jpg`:
  - at the 564→565 cut, Dwennimmen is cut by the top edge;
  - at 600→601, the scale and height jump.
- Measured: mean Y 197.7 (B09), 195.5 (B10), 179.7 (B11); saturation 10.3–12.3. Compare forest saturation of 17–20.

**Creative criticism**
- DIRECTOR (15 Nov, `GEOMETRY_QC_ADDENDUM:16`): "Three separate, physically convincing water-skimming interactions." The choices are at `:124`: "Sankofa skims (sleek wake), Dwennimmen strikes harder (spray), Akoma glides level (sweeping wake)".
- DIRECTOR (pack, `PACK/01_DIRECTOR/CONCEPT_AND_SCREENPLAY.md:22`): "a short coherent V-shaped splash, droplets, wake".
- DIRECTOR (19 Nov, polish L7-9): "the friction of the 3 symbols, let it be natural, let the hovering over the water start from a lower level, the symbols touch the surface of the water before to increase their height".
- AI CRITIC C3, r01 (`PV2/06_COOK/critics/CRITIC_3_G3_WATER.md:12`): "The droplets look like glass marbles, and the wake bulge looks matte, like sand." Materials 5 previs / 3 final.
- AI CRITIC B, r02 r1 (`ROUNDS_R02.md:75`): skim 6, **strike 3**, glide 7. r2 (`:284`): 5 / 3 / 4.
- AI CRITIC F, r11 (`CRITIC_animatic_F_t42.md:20`): 7, "Three distinct contacts in the right order".
- AI CRITIC G, r12 (`CRITIC_polish_G_r12.md:22`): 6, "Sankofa running on its feet with a wake (f0538–0556) is the best moment of the journey".
- AI self-report (`DIRECTOR_R02_PRODUCTION_REPORT.md:175-177`): "The sea reads cream and sand-coloured", "The strike's crown is a proxy, not a simulated splash."

**Likely technical causes**
1. **VERIFIED.** The sea is a height field and cannot fold, break or throw sheets.
   - The grid is 361×435 over SEA_BOX (−9, 9, −20.2, 1.5), about 0.05 units per cell (about 0.5 m at 1 unit = 10 m) (`S/proc_scene.py:571-577`).
   - A crown, V-splash or curl can exist only as particles.
2. **VERIFIED.** The reaction is a closed-form ring-wave formula, not a simulation.
   - `WAKE` amp 0.16, crater 0.025; `STRIKE_WATER` (1.0, 0.08, 0.18, 1.6); `CROWN` n = 110 (`S/r02_plan.py:1011-1040`).
3. **VERIFIED.** Droplets are clear glass spheres: transmission 1.0, roughness 0.03, IOR 1.33 (`S/proc_scene.py:610-629`, `:615`).
   - In r1 they were also below a pixel: "radius 0.0007–0.0024 units on a sculpture about 20 px wide" (`ROUNDS_R02.md:82-83`).
   - Without motion blur (I2/J11) they read as beads, not spray.
4. **VERIFIED.** Foam is flat diffuse white mixed in by a vertex attribute (`S/proc_scene.py:581-597`).
5. **VERIFIED.** Nothing gets wet. `metal()` has no wetness term (`S/proc_scene.py:121-133`); "wet" exists only on the terrain (`:304-313`).
6. **HYPOTHESIS.** The sea reads cream because its material is almost a black mirror: base colour (0.004, 0.012, 0.020), roughness 0.045 (`S/proc_scene.py:583`). It therefore shows the pale, unsaturated sky. The measured saturation of 10–12 matches that.
7. **HYPOTHESIS.** The brown blobs and bulges at 545–547 and 586–588 are wave faces that tilt towards the camera and reflect the dark lower environment or terrain. Critic C3's "matte, like sand" bulge is the same effect.
8. **VERIFIED.** The contact model was capped by the COOK iteration limit and listed as missing: "a simulated splash and wake" (`DIRECTOR_R02_PRODUCTION_REPORT.md:326`).
9. *[added after the citation check]* **HYPOTHESIS.** The sea shots are also wrapped in a tan haze emission (0.50, 0.38, 0.26) at density 0.010 (`CITATION_CHECK.md`, `case_studies/starboy-water-crossing.md`). It competes with cause 6 as the source of the cream/tan sea; which dominates is untested (render one frame with the haze off).

**Proposed tests (measurable)**
1. **Sea colour.** Mask the lower 45% of frames 529–636 and measure mean hue and saturation with `signalstats`. Pass: mean saturation of at least 25 (now 10–12) and hue in the cyan–blue band asked for by `PACK/05_LOOK/CINEMATOGRAPHY_VISUAL_BIBLE.md:7` ("steel-navy, restrained deep cyan").
2. **Brown-blob source.** For frames 546 and 587, render AOVs (normal, reflection-only, environment-only) at 320×180. Pass: identify which reflected object gives the brown, and get its pixel count to 0 after the fix.
3. **Spray legibility.** At contact frames 582–586, count droplet blobs at least 2 px across, and render one frame with cut-aware motion blur. Pass: streak length of at least 3 px for the fastest droplets, and no droplet "beading" on the symbol (droplet pixels within 2 px of the gold mask = 0 after 2 frames).
4. **A physics reference.** Run one low-resolution FLIP simulation (Mantaflow, resolution about 64) of the strike only, and compare its crown height and timing with the analytic crown. Report the difference in peak height and frame.
5. **Director A/B at speed.** Show three 2-second variants with sound and record the verbatim verdict.

### (b) The sky and cloud ascension (B12 637–690, the join 690/691, B13 691–726)

**Observed evidence**
- `E/b1_B12_ascent_640-682.jpg`:
  - the five are flat gold cut-outs on a pale sky (*[corrected]*: cloud shapes are visible behind them from 652), arranged parallel to the screen;
  - no cloud forms pass the lens or the symbols.
- `E/b2_B12-B13_join_688-702.jpg`:
  - 688–690: a cream void with the five;
  - 692: a single large Sankofa and a horizon;
  - 696: Sankofa half-buried in a grey floor;
  - 698: only a speck;
  - 700–702: Sankofa a dark brown silhouette.
- `E/b3_B13_night_704-725.jpg`:
  - the symbols are dark brown specks about 15 px across;
  - the ring is an ivory band cut by the top edge from 716 to 725;
  - the floor is flat lavender.
- Measured:
  - B12 has the highest mean Y (205.2) and the lowest saturation (7.4) of any shot.
  - B13's mean Y spans 37–206 within 36 frames.

**Creative criticism**
- DIRECTOR (15 Nov, `GEOMETRY_QC_ADDENDUM:17`): "A clearly visible ascent from the ocean, through the clouds and beyond the horizon before the ring appears." `:98`: "unmistakable sky ascension".
- DIRECTOR (19 Nov, polish L9-11): "let the ascencion of the symbols into the sky be natural and cinematic.once they enter the clouds, let them emerge into a dark night sky with stars, here make sure the lighting and camera works is perfect."
- AI CRITIC (r02 r1, `ROUNDS_R02.md:76`): 3, "The passage *through* is cut out (563→565) … the deck reads as snow". r2: 3.
- AI CRITIC F (`CRITIC_animatic_F_t42.md:21, 55, 99`): 5. "The cloud itself is only a 3-frame fade (699→702) and 7 frames of empty cream"; "The cloud is a fade, not a passage. Nothing passes the lens or wraps the symbols."
- AI CRITIC G (`CRITIC_polish_G_r12.md:23-24, 43-49, 87`): ascension 5, night **4**.
  - "a featureless cream fog (5th–95th percentile luma ≈205–244). There is nothing to say 'cloud'";
  - "the hidden join is not hidden";
  - "luma goes 196→145→100→81→65 in four frames";
  - "The cloud has no volume, so there is nothing to break through."
- AI self-report (`DIRECTOR_R02_PRODUCTION_REPORT.md:191`): "About six frames inside the cloud … are close to flat cream: the passage itself does not read. Three iterations were spent on it."

**Likely technical causes**
1. **VERIFIED.** The cloud is ten flat 800×800-unit quads at fixed heights. The material mixes emission, diffuse and translucent shading, cut by noise (`S/r02_make_scene.py:269-277`). There is no volume shader anywhere (Q2.3).
   - A camera moving through stacked planes sees each plane as a full-frame wash, not as forms with depth. That matches "fog" and "fade".
2. **VERIFIED.** The planes were stacked so deep that rays turned black at the default limit. The fix raised transparent bounces to 32 (`S/r02_make_scene.py:262`; `ROUNDS_R02.md:33`). This also costs render time (Q5.3).
3. **VERIFIED.** The cloud-to-night change is a cut join (690/691) inside a white-out, with no continuous camera or light move. The night ramps in four frames (`CRITIC_polish_G_r12.md:44-48`).
4. **VERIFIED.** Iteration capped: "Round 3c (third and last iteration on the passage)" (`ROUNDS_R02.md:162`). Volumetric cloud is listed as missing (`DIRECTOR_R02_PRODUCTION_REPORT.md:327`).
5. **VERIFIED.** There is no depth of field (`S/r02_scene.py:976`) and no motion blur (J11), so nothing softens or streaks.
6. **HYPOTHESIS.** The follow camera climbs with the five, so there is almost no parallax between the symbols and the cloud. Critic F's "nothing passes the lens" supports this. Not measured.
7. **VERIFIED, measured:** the symbols are underlit in B13, "mean luma of symbol pixels ≈49–60, sky ≈18–23" (`CRITIC_polish_G_r12.md:49`). **HYPOTHESIS:** the gold has no rim or key light designed for the night deck.

**Proposed tests (measurable)**
1. **Parallax.** Run dense optical flow (for example OpenCV Farneback on the clean MP4) over 640–690. Pass: the median background flow differs from the symbol flow by at least 4 px a frame for at least 24 frames.
2. **Cloud definition.** On frames 657–690, the 5th–95th percentile luma spread should be at least 80 levels (now about 39), and a dark-to-light cloud edge should cross the frame at least twice.
3. **Volume cost probe.** Render three frames at 320×180 and 16 spp of a bounded Principled Volume cloud in place of the slices. Report seconds per frame against the slice deck. This decides whether volumes fit the CPU budget.
4. **Night arrival.** Over 686–720, no adjacent-frame change in mean luma should exceed 15 levels, and the ramp should last at least 12 frames.
5. **Symbol exposure in the night.** Mean luma of the gold pixels should be at least 110, with contrast against the sky of at least 4:1 at 704–726.

### (c) Sankofa's neck transformation (B03, the turn at 112–146)

**Observed evidence**
- `E/c1_B03_neck_104-146.jpg`:
  - 104–110: the neck is an S with the head forward;
  - 116–128: the neck straightens into a tall, near-vertical column and the head reaches the top of the frame;
  - 134–146: the curl closes into the verified C pose.
- `E/c2_B03_neck_crop_121-128.jpg`:
  - the neck is a flat band of constant width and thickness;
  - its side wall is a uniform gold strip with no anatomical form;
  - the edges ripple slightly (121–127).
- `E/c0_director_image22.jpg`: the Director's Image #22 (17 Nov) of an earlier iteration, with the neck upright and the head pointing up.

**Creative criticism**
- DIRECTOR (16 Nov, `FORMATION_ADDENDUM:10`): "Only Sankofa receives a sufficiently recognizable transformation."
- DIRECTOR (17 Nov 00:36): "let the sankofa neck turning look natural. let it appear as a bird which turns it's neckwards. let it just extend the neck backwards instead of the current mechanical shift we see."
- DIRECTOR (17 Nov 17:51): "the bird must emerge like a normal bird whose head points forwards before bending the neck backwards. i like the neckbending though."
- DIRECTOR (18 Nov 20:01): "approved" (the act).
- AI CRITIC C2, r01 (`PV2/06_COOK/critics/CRITIC_2_G2_NECK.md:13, 66`): "the sculpture is a plain extrusion with no relief"; "The gold doesn't yet read as gold. It reads as dark bronze with bright edges." Detail 5 / final 2.
- AI CRITIC A, r02 r1 (`ROUNDS_R02.md:72`): 6, "a rigid yaw packed into 199–208, edge-on at 205".
- AI CRITIC D, round 10 (`ROUNDS_R02.md:728-729`): "It reads like a swan or goose curling its neck back, not like a hinge" in the proof camera, but in the act the head "flattens into a thin wedge or blade".
- AI CRITIC E, iteration 6 (`ROUNDS_R02.md:787`): "largely met, close to met"; "The 'normal bird' is never held as a pose".

**Likely technical causes**
1. **VERIFIED.** From r01 round 2 to r02 round 9 the neck was a 180° swivel about a vertical axis (`S/r02_plan.py:164-165`). Mid-turn it showed the neck and head edge-on, "a vertical line half way, then mirrored" (`:169`). That was the "mechanical shift".
2. **VERIFIED.** Since round 10 the neck bends only in the picture plane. It is "an arc about the centre of the verified pose's C, and only its curvature changes (its length is kept); the head rides rigidly on its end" (`S/r02_plan.py:168-174`; `neck_deform` at `:230-237`).
   - It does not move in depth and the head never turns on its own.
   - At curvature 0 the neck is "stretched up from the chest, the head raised" (`:172-173`). *[corrected]* That explains the column in iterations 1–5; in the approved iteration 6 the column at 116–128 comes from the blend between poses, where the head passes straight up at λ ≈ 0.35 (`CITATION_CHECK.md`, read from code).
3. **VERIFIED.** The sculpture is a constant-thickness extrusion (`THICK` at `S/r02_plan.py:239`). The neck therefore has the same section from chest to head.
4. **VERIFIED.** The headroom in B03 is 12.3 px half way through the turn, and under 19 px for frames 123–127. B03's camera was not changed (`ROUNDS_R02.md:762-764`).
5. **VERIFIED.** The head turns 210° in 34 frames, at most 10.0° a frame, with no motion blur (`ROUNDS_R02.md:760`; I2).
6. **VERIFIED.** A proper curl rig was deferred as "a geometry decision" (`ROUNDS_R02.md:314-315`). "a neck rig a modeller has built" is listed as missing (`DIRECTOR_R02_PRODUCTION_REPORT.md:325`).
7. **HYPOTHESIS.** The straighten-then-curl path (an S, then a column, then a C) reads as stretching rather than a bird's continuous S-curve with the head leading. Critic E's "the normal bird is never held" fits this.

**Proposed tests (measurable)**
1. **Headroom.** Track the head's top point over 104–146. Pass: at least 30 px from the top edge at 640×360 in every frame (now 12.3 px).
2. **Angular speed.** Track the head's screen angle. Pass: at most 6° a frame, or render with cut-aware blur so that streak length is at least 2 px at the fastest frame.
3. **Shape guard.** Silhouette IoU of the end pose against the verified contour must stay at least 0.995 (the current gate, `ROUNDS_R02.md:648-650`).
4. **Depth rig A/B.** Build a variant whose neck also curls 15–25° out of the picture plane and whose head can tilt independently. Show both versions at speed with sound and record the Director's verbatim choice.
5. **Pose hold.** The "normal bird" pose (head forward) should be held for at least 12 frames before the bend begins, measured on the plan.

### (d) The ring's rear surface in the Coronation Turn (B16, 829–912)

**Observed evidence**
- `E/d1_B16_turn_832-902.jpg`:
  - edge-on at 852 and 882, the emblem is a thin disc;
  - 862–872 shows the rear: the F7 reliefs (four on the right, Dwennimmen on the left) sit in dark brown cells;
  - the ribbon tail is a thin blade.
- `E/d2_B16_rear_870.jpg`: the full-size rear at 870.
- `E/d0_GOLD_ACT_V_r03_views_640.jpg`: the 15 Nov gold proof (film v1). At frame 591 the rear is a broad, plain, bright gold plate.

**Creative criticism**
- DIRECTOR (15 Nov, `CORONATION_TURN:32`): "The rear of the emblem must be professionally modeled. Do not show unfinished geometry, exposed construction artifacts or hollow surfaces…" `:48`: "Do not … reverse the rotation to conceal unfinished geometry." `:125`: "Document any rear-geometry or ribbon-modeling issues that prevent a convincing rotation."
- DIRECTOR (15 Nov, `GEOMETRY_QC_ADDENDUM:19, 98`): "all five symbols represented on the reverse"; "the fully sculpted 360-degree coronation turn".
- AI CRITIC, logo r01 (`P/01_LOGO/V3_REFINEMENT/09_CRAFT_WORKSTREAMS/05_COOK_QC/ROUNDS.md:101, 112`): the ribbon "lies on the ring like a laminate". Measured: "78 % of the ribbon's length lies flat, facing straight to the front (51 %) or straight to the back (27 %)".
- AI CRITICS G, H, I (film v1, `REAR_GEOMETRY_AND_RIBBON_ISSUES.md:50-90`):
  - "big flat mirror will flash to white or drop to black as it passes 180 degrees" (`:61`);
  - critic I: "the plain back goes flat and very bright at 591" (`:90`).
- AI CRITIC C5, Procession r01 (`PV2/06_COOK/critics/CRITIC_5_G5_TURN.md:23, 68, 71, 81`):
  - "The back is plainer: 11–12 blank panels";
  - "The back is modelled but under-designed";
  - "the ring with its tail at lower-right reads as a Q";
  - the properly modelled back is "only partly met".
- AI CRITIC C, r02 r2 (`R02/06_COOK/critics/CRITIC_r2_C.md:10`): 7/10.
- AI CRITIC G, r12 (`CRITIC_polish_G_r12.md:27, 51`): turn 7, "the cleanest section"; "the ring starts pale ivory".

**Likely technical causes**
1. **VERIFIED.** The baseline ring was built as a front relief, and "Its back was never designed" (`REAR_GEOMETRY_AND_RIBBON_ISSUES.md:26-29`).
   - It is 40 units deep on a width of about 500, or 8% (`:17, :40`). Edge-on it is therefore a thin disc (Issue 3).
2. **VERIFIED.** The film rear is a code-built, provisional class B reverse (`S/proc_rear.py:1-24`). The docstring says it "does not replace a modeller's rebuild of the ribbon as one swept band (option C). Both remain open."
   - Options C (a modeller's ribbon) and D (a deeper ring) were never ordered (`REAR_GEOMETRY_AND_RIBBON_ISSUES.md:100-111`).
   - The baseline README says the hand-over to a 3D modeller "is proposed and not ordered" (`P/01_LOGO/STARBOY_LOGO_V3_PRODUCTION_BASELINE/README.md:41`).
3. **VERIFIED.** The rear braid is real geometry but only 0.9 design units deep on a 600-unit ring. That is 0.44 px at 640×360 and 0.89 px at 1280×720 (`PV2/06_COOK/ISSUES.md:38`). It cannot read at any resolution the project has rendered.
4. **VERIFIED.** 33 ribbon self-overlaps remain (`PV2/06_COOK/COOK_LEDGER.csv`, G5 round 2; `ISSUES.md:22`).
5. *[corrected]* **CONTRADICTED** (the original claim was a hypothesis and is now refuted). The `rear` material `metal('rear_gold', …, 0.30, True)` exists (`S/proc_scene.py:136`) but is never assigned: the ring is hung with `gold` (`S/proc_scene.py:279`), and every rear vertex has `field` = 0, i.e. polished metal, not the darker field (`S/proc_rear.py:117`, "the reverse is polished metal, not the darker field of the front"; 81,759 vertices in `FILM_REAR_r01.npz` per `CITATION_CHECK.md`).
   - New **HYPOTHESIS**, untested: the polished gold rear mirrors the dark night sky, so its cells read dark brown at 862–872.
   - C5 saw the same at three-quarter back views: "the bore and panels sink to a dull brown" (`CRITIC_5_G5_TURN.md:20`).
6. **VERIFIED.** The reverse symbols are mirrored contours scaled 0.876 (decisions F6/F7, `PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md`). They are shallow reliefs on cells, not sculpted forms.

**Proposed tests (measurable)**
1. **Profile.** Measure the silhouette width at 90° and 270° as a fraction of the diameter (now 8%). Show D variants at 12% and 16% to the Director.
2. **Rear relief legibility.** Every designed rear feature should be at least 3 px deep in projection at the delivery resolution (now 0.44 px at 640×360). Compute it from the mesh, as `ISSUES.md:38` did.
3. **Mesh integrity.** Run `S/proc_rear_check.py` (BVH overlap) on any rebuilt ribbon. Pass: self-overlaps 0 (now 33) and unmatched open edges 0 (now 364 in `adinkra_dwennimmen_09`, `REAR_GEOMETRY_AND_RIBBON_ISSUES.md:45`).
4. **Rear tone.** At 180° ±20°, the ring pixels' mean saturation should be at least 0.6 and their mean luma within ±15% of the front view (Critic G measured 0.34–0.37 at the ivory start, `CRITIC_polish_G_r12.md:51`).
5. **Order option C (the modeller's swept ribbon) through the client.** The ring and ribbon are client brand geometry, so they must be rebuilt in the client project, not in a shared library.

---

## 7. Reusable asset inventory

Source: a read-only inventory pass over all 117 .py files, 79 of them in `S/`. Line numbers are from that pass. Rows I re-checked myself for this audit are marked \*:

- \* neck: `r02_plan.py:164-237`
- \* sea and spray: `proc_scene.py:571-629`
- \* soil: `r02_awaken.py:710-961`
- \* metal: `proc_scene.py:119-136`
- \* bounce patches: `r02_make_scene.py:262, 548`

The rule for the Brand column: if YES, the item stays in the client project and the shared library may only reference it by path.

| Path | What it does | Coupling | Brand | Verdict |
|---|---|---|---|---|
| `S/fl_paths.py` (289 lines) | Vector path classes; SVG `d` parser (L218); stroke outline (L156) | Low: math, re, numpy only | NO | reuse as is |
| `S/fl_raster.py` (68) | mask, IoU, overlay | Low | NO | reuse as is |
| `S/cw_fit.py` (334) | Schneider Bézier fitting; `fit_closed` L190; union of overlapping pieces L290 | Low (uses the two above) | NO | reuse as is |
| `S/sb_mesh_ops.py` (178) | Contour → solid with a guarded chamfer (L41-46); `split_half` L122 | Low-Med: the chamfer table is keyed by brand object names (L30-33) | names only | extract; make the table a parameter |
| `S/r02_mesh.py` (149) | front outline, ear clipping, prism, mesh area/volume | Low | NO | reuse as is |
| `S/film_plan.py` L46-90 | easing (`u/ss/s5/eo/ei/mix`), quaternions, orbit/polar/Bézier | **High as a module**: importing loads brand JSON and the pack (L16, 29-35, 94, 122-123) | PARTIAL (`destinations()` L101-122 is brand layout) | extract L46-90 only |
| `P/06_FILM_PRODUCTION/PROCESSION_V2/R02/90_TESTS/r10_it4/relay_path.py` (52), `relay_tube.py` (65) | Camera path solved by least squares through a framing corridor; monotone and smooth | Med / High (hard-coded LOCK frames; imports r02_plan) | NO | extract; make frames, fps and scale parameters |
| `S/r02_awaken.py` L606-628 | `_monotone_cubic` (Fritsch-Carlson) for camera keys | High module | NO | extract the function |
| `S/r02_plan.py` camera helpers (L811, 832, 847, 1147-1153, 1406-1414) | heading smoothing, lagged tilt, face-angle cheat, reframe | High: keyed by shot id | NO | extract the six functions |
| \* `S/r02_plan.py` L164-237 (+ `proc_plan.py` L163-188) | Sankofa neck: a constant-length arc bend, head rigid, lead term; old swivel kept | High: weights in absolute design coordinates | **PARTIAL**: the `NECK_BEND` constants are measured from the client's Sankofa | extract the algorithm; the constants stay with the client |
| \* `S/r02_awaken.py` L710-961 | Soil: heave, trench, lips, glow, ballistic clods; deterministic per frame | High: symbols, brand DEST, frozen RNG states | NO | extract; inputs become metal points + a ground function |
| `S/r02_awaken.py` L48-64, 198-245, 368-431 | Scheduler for the awakening chain reaction | High: timing tables | PARTIAL (`GYE_CHORDS`, `GYE_PIVOT`, `AKOMA_TIP` are client contour coordinates) | document the pattern only |
| \* `S/r02_plan.py` L425-1104 + `proc_plan.py` L107-117 | waves, wake/crater/foam, spray simulation with crown, skim/strike/glide profiles | High: contact frames and brand outlines | NO | extract the four functions |
| \* `S/proc_scene.py` L570-629 | sea height-field mesh, `water_mat`, Geometry Nodes spray points | Med (SEA_BOX) | NO | extract `water_mat` and the spray node group |
| `S/proc_scene.py` L330-566 | Procedural forest: trunks, leaves, GN instancer, keep-clear of lens and sight lines | Med-High: frames, seeds, frozen npz | NO | extract |
| \* `S/proc_scene.py` generic blocks (L31-48 Cycles setup, L60-75 haze, L78-118 env, L119-136 metal, L153 glow, L173/182 grid mesh, L743 bake) | shaders and helpers | High as a file (runs at import) | PARTIAL: L221-297 build every brand object | extract the listed blocks |
| `S/r02_scene.py` (1227) | **Generated** (L2): reveal, imprint cracks, starfield, the 10-slice cloud, clods | High | PARTIAL | never reuse the file; take the shaders from `r02_make_scene.py` / `proc_scene.py` |
| `S/r02_make_scene.py` (560) | Patch-based generator with an exact-once check (L16-17, 548-556) | the pattern is Low | NO | reuse the pattern |
| `S/r02_plan.py` L1219-1330 | Docking: Hermite climb, even deceleration, smootherstep braking, staggered stream into seats | High | NO (seats read in) | extract |
| `S/r02_plan.py` L724-760; `S/film_rev2.py` L89-160 | 360° turn from an integrated speed profile; anticipation solved by bisection | Med | NO | extract both curve generators |
| `S/r02_plan.py` L765-808 | Letter landing curves (weight-dependent ease and dip) | High: positions from brand DEST | NO (positions read in) | extract the curves |
| `S/fl_sculpt.py` (150) | Flat shape → relief mesh via a signed distance field | Med | NO (code) | extract, with the shape as input |
| `S/cw_scene.py`, `rl_scene.py`, `v3_scene.py`, `fl_sculpt_scene.py` | Look-development stage, lights, gold/satin/clay materials, orbit cameras | Med | NO (brand data passed in as arguments) | extract stage, lights and materials |
| `S/r02_formation_proof_render.py` (61) | Resumable render queue that scans logs for tracebacks | High (paths) | NO | extract `run()` |
| QC: `S/proc_clearance.py`, `r02_clearance.py`, `r02_formation_qc.py`, `r02_whip.py`, `r02_freeze_r11.py`, `film_turn_check.py`, `cw_check.py`, `film_qc.py` (probe without ffprobe), `adinkra_qc.py`, `proc_rear_check.py`, `proc_docs.py` | clearance, formation, camera-whip detection, SHA-256 freeze, turn, ribbon, IoU/Hausdorff, BVH overlap, manifest | Med-High | NO | extract the named functions |
| `S/cw_letter_check.py` L28-72 | glyph thickness/box helpers | Med | PARTIAL (L75+ are STARBOY-specific checks) | extract L28-72 |
| `S/proc_post.py` (+ `film_post.py`, `r02_post.py`) | bloom, flash, vignette, dissolve, grain, burn-in, two x264 encodes | High: STARBOY burn-in text (L74) | PARTIAL (`film_post.py:18` composites `CW_primary_flat.png`) | extract finishing and encoding; drop the end card |
| `S/film_audio.py`, `S/proc_audio.py` | synthesised voices, reverb; BS.1770 K-weighting and LUFS / true peak | High: import loads `film_plan` / pack | NO (the MOTIF at L24 is the project's own) | extract the voices, `k_weight`, `loudness` |
| `S/v3_geom.py` (342) | generic line/circle maths and font loading; plus star/ring builders | Med | PARTIAL | extract the generic functions only |
| **Brand builders** in `S/`: `cw_type`, `cw_model`, `cw_mesh`, `cw_logo`, `cw_line`, `rl_logo`, `rl_sculpt`, `fl_symbols`, `fl_logo`, `v3_concepts`, `v3_sculpt`, `build_logo`, `build_symbols`, `build_v3`, `proc_rear` | the STARBOY letters, ring/ribbon/star models, the five symbols as built for the client, the film rear | High | **YES** | stays in the client project; reference by path only |
| **Brand data**: `P/01_LOGO/STARBOY_LOGO_V3_PRODUCTION_BASELINE/` (`CW_scene.blend` 66 MB, `CW_meshes.npz`, `spec/CW_*.json/csv`, `svg/`, `symbols/*_PROPOSED_v2.svg`); `PV2/03_ASSETS/FILM_REAR_r01.npz`; `02_symbols/`, `03_logo/svg/` | client geometry and specification | — | **YES** | stays; reference by path |

**Other findings from the inventory pass:**
- No hand-made .blend files exist. Every .blend is generated by a script.
- There are no .obj, .glb, .fbx, .abc or .usd files anywhere.
- The 17 scripts in the baseline's `scripts/` folder are byte-identical copies of the same files in `S/`.
- The previous self-inventory, `PV2/01_DOCS/ASSET_REUSE_INVENTORY.md`, is from 15 Nov and does not cover r02. Its neck location at L30 is wrong.

**Fonts:**
- Cinzel, Marcellus and DM Serif Display are under the SIL OFL 1.1 (`OFL.txt` files present).
- The baseline wordmark uses no font file (`S/cw_type.py:4`).
- The register says the reference-lock wordmark uses Cinzel Black, while the code uses Bold (`REFERENCE_SOURCE_REGISTER.md:58` against `rl_logo.py` L98/359).
- Burn-ins and boards use macOS system fonts by absolute path (for example `film_post.py:90`) with no licence file in the project. A shared library should use an OFL font instead.

**`~/Desktop/homemade`:** I listed it read-only and grepped it. No file there references `starboy`, `r02_plan`, `proc_scene`, `film_plan` or Adinkra code. The only matches are two documents stating that Adinkra is not used (`first_light/docs/REVIEW_CHILD_SAFETY_AND_CULTURE.md:18, 52`; `first_light/scene/kids.py:610`).

---

## 8. Open questions I could not resolve

1. **The earlier "r02 Director's Revision Directive" and the "corrected five-symbol reference package".** `DIR/…GEOMETRY_QC_ADDENDUM…md:1-3` says they "were not received in this session and are not on disk". The 16 Nov addendum calls itself an "ADDITION TO DIRECTOR'S r02 REWORK DIRECTIVE". I found no copy, so I cannot check whether r02 met it.
2. **Image #6** (14 Nov 06:35, "amatuerish") is not on disk. That message concerns the older project, *The Boy Who Woke the Stars*.
3. **How the Director watched.** I found no record of his viewing conditions: player, speed, or whether sound was on. Nothing on disk shows whether he watched each delivery at normal speed.
4. **Why r12 rendered about 2.3× slower than r11 at the same settings.** Load during r12 was not logged.
5. **A written verdict on the r12d journey's artistry.** No evidence found. The 20 Nov message addresses only the name and the timing of its reveal.
6. **"HomeMade Entertainment".** The 20 Nov message says "the name is HomeMade Entertainment" as "feedback from the ceo of homemade entertainment". It is unclear whether the STARBOY brand, its ring, its ribbon and the five symbol builds now belong to a different client. That decides where the brand geometry must live. `~/Desktop/homemade` holds separate ident projects with no shared code.
7. **Strobing at speed** (orbit about 10° a frame, head 10° a frame). This is marked "needs playback" by Critic G and was not judged from stills here.
8. **Whether `S/r02_scene.py` still matches its generator.** Checking requires running the generator, which was not allowed.
9. **Cultural review** (U1–U7) and trademark clearance remain open (`DIRECTOR_R02_PRODUCTION_REPORT.md:323, 331`). They are outside this audit.

**Evidence images** (all in `E/`):
- water: `a1_B09_skim_537-551.jpg`, `a2_B10_strike_574-588.jpg`, `a3_B11_glide_603-624.jpg`
- ascent: `b1_B12_ascent_640-682.jpg`, `b2_B12-B13_join_688-702.jpg`, `b3_B13_night_704-725.jpg`
- neck: `c0_director_image22.jpg`, `c1_B03_neck_104-146.jpg`, `c2_B03_neck_crop_121-128.jpg`
- rear: `d0_GOLD_ACT_V_r03_views_640.jpg`, `d1_B16_turn_832-902.jpg`, `d2_B16_rear_870.jpg`
- Q1–Q3: `q1_B14-B15_orbit_745-773.jpg`, `q1_r09_adinkrahene_174-223.jpg`, `q2_B06-B07_forest_400-491.jpg`, `q3_cut_pairs.jpg`
