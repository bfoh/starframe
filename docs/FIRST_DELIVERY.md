# STARFRAME STUDIO — first delivery

Date: 20 Nov 2026. For the Director of STARBOY MOVIES and HOME MADE PRODUCTIONS.

This answers both directives ("PROJECT STARFRAME", phases 1–6, and "KNOWLEDGE LIBRARY INSTALLATION
AND POPULATION", phases A–G). Nothing in `~/Desktop/starboy` or `~/Desktop/homemade` was changed.
No paid generation was used, no final render was started, and Phase 6 is a proposal waiting for you.
Every number below is measured unless it says otherwise. Your approval is the only approval.

---

## 1. Audit (Phase 1)

Full audits: `audit/STARBOY_AUDIT.md` (717 lines) and `audit/HOMEMADE_AUDIT.md` (633 lines), with
evidence frames in `audit/evidence/`. An independent agent re-opened 32 of the most important citations
(`audit/CITATION_CHECK.md`): 28 confirmed, 4 differ, none unsupported. The errors are corrected
inline and flagged *[corrected]*. One cause was **wrong**: the STARBOY ring's dark rear cells are
**not** caused by the `rear` material, which is never assigned (re-checked by me). The new suspect,
not yet tested, is the polished gold mirroring the night sky.

### The seven questions, short answers (sources in the audits)

**Q1. Why your intended movement doesn't come across.**
- STARBOY: symbols could only "form" by moving finished rigid parts, so they lifted into place
  ("it just emerges already formed"). They hovered instead of touching soil or water. Moves were too
  fast to read at 24 fps (crane about 41 m/s at plan scale, up to 10°/frame) with motion blur off for
  the whole film. All motion was formulas of the frame number that nobody scrubbed.
- HOME MADE: critics only ever saw three stills per shot ("motion inferred"). The strip's peak speed
  is 5.1 picture cells per frame, so it is unreadable. Key hinges happen behind a white-out. The
  letters arrive along the view axis, so they read as a fade ("are the letters still 3D?").

**Q2. Why scenes look like flat motion graphics.**
- STARBOY: depth of field off, no motion blur, no volumetric atmosphere (the cloud is ten flat
  planes), a bleached middle third (B12 saturation 7.4), proxy world and flat extrusions, and staging
  parallel to the screen.
- HOME MADE v2: the CG half has no world (black to camera rays). Atmosphere is camera-facing cards,
  the reel is a flat cap seen face-on, and every version ends front-on.

**Q3. Why camera and transition continuity are weak.**
- STARBOY: blocks were frozen and fixed separately, with a three-iteration cap. Defects cluster at the
  joins (372/373, 528/529, 690/691). Keys are baked linearly across cuts, so blur cannot be switched on.
  Per-shot cameras hunt and whip.
- HOME MADE v2: independent generated clips are bridged by a flash. Clip C2 was prompted
  "locked-off", against the brief. The CG starts with a 56°/s turn.

**Q4. Why materials, water, atmosphere and interactions are weak.**
- STARBOY: the sea is a sine-wave height field with a formula wake. Spray is glass spheres
  ("glass marbles"), foam is flat white, nothing gets wet, and one untextured gold turns to "brown
  blobs" at night.
- HOME MADE: the "light streaming" is a 2D SunBeams pass, haze cards light nothing, and the burn
  is a shader band plus a mesh swap.

**Q5. Why rendering is slow.**
- The machine is a 2014 i7-4770HQ (4 cores / 8 threads), CPU only; its GPU crashes Blender. The whole
  world is rewritten every frame, which costs 21–24 % of frame time in scene sync. There are
  32-bounce transparency stacks and full-block re-renders: 52–55 h logged across 127 STARBOY logs.
  HOME MADE re-renders each fast frame 3–6 times for blur, and it shares the CPU with another render.
- STARBOY's r12 ran 2.3× slower than r11 at the same settings. **The cause is not established.**

**Q6. Why COOK passed work you rejected.**
- The rubric stopped measuring your target. STARBOY dropped the "as final imagery" score after r01
  and then banned "Hollywood" language on the day you asked for "hollywood standard".
- Nobody watched at normal speed.
- Critics were primed with the story and excused for noise.
- Measured QC proves the plan was carried out, not that the result looks natural.
- Iteration caps stopped work below the bar.
- Critic suggestions pointed toward particles your brief bans.

**Q7. What is reusable.** See §4.

### Failure analysis: the common pattern
Both projects measured **conformance** (did the plan execute?) and asked critics to judge **stills**,
while your verdicts were about **motion at speed, physical contact, depth and believability**. So
the loop rewarded what it could see and missed what you were judging. STARFRAME is designed around
closing that gap:
1. Motion is checked at normal speed and on every frame (review packs and strips).
2. Contact, weight and continuity are measured, not inferred.
3. Critics see frames with no priming and give no scores.
4. Only your recorded words open a stage.

---

## 2. Architecture (Phase 2)

```
STARFRAME/
  CLAUDE.md                     central workflow and the non-negotiable rules
  .claude/skills/   (6)         cinematography · animation-motion · 3d-modeling-materials ·
                                cinematic-lighting-vfx · studio-identity-typography · film-quality-production
                                each: SKILL.md, scripts/, examples/, references/ (recipes), tests/, README.md
  .claude/agents/   (8)         cinematic-director · camera-choreographer · modeler · animator ·
                                lighting-vfx · editor-audio · film-qc · zero-context-critic
  .claude/settings.json + hooks/starframe_guard.py
                                paid-generation guard · render guard · client-project guard · Blender kill guard
  lib/starframe/                shared code (scene, stages and gates, render with timing, track export,
                                easing, motion metrics, media, reports, synthetic test tracks)
  audit/  case_studies/  lessons/  references/SOURCES.md
  productions/_TEMPLATE         BRIEF, PLAN, stages, brand, review, notes (+ gates.json on creation)
  demos/renders/  docs/  benchmarks/  tools/
```

- **COOK** (`~/.claude/skills/cook`) is untouched and used as the loop. STARFRAME extends it, as set out
  in `film-quality-production/references/cook-extension.md`:
  - every-frame strips replace three stills;
  - critics are zero-context and give no scores;
  - stage gates are enforced in code;
  - approval requires your verbatim quote.
- **The gates are enforced in code, not just in documents.** A final render, or any render 1920 px
  wide or 1080 px high or more, is refused without your recorded approval. This is checked in three
  places: when the stage is set, again before every render, and by the project hook for Blender
  command-line renders. A test proves it: 11/11 expectations.

## 3. Core skill specification (Phases B, C)

| Skill | What it does | Proof |
|---|---|---|
| cinematography | Planned camera moves, baked exactly. QC: kicks, roll, crossing time (RED 7 s rule), eased ends, safe frame, horizon travel | Unit tests catch injected kicks, roll, fast pans and linear starts. Blender test: bake/export exact to 1e-6 m, follow-camera pre-roll removes the start-up kick |
| animation-motion | Timing, settle, coordinated groups, dimensional lettering, water contact with ripples synced to *measured* contacts | Water demo: touches at 44/72, sync 0 frames, 9.2 % momentum loss. The bad variant fails on hover, missing contacts, ripples 4 frames late and no momentum loss |
| 3d-modeling-materials | Emblems (holes kept, designed back), mesh integrity, woodwork (plumb-cut rafters, per-board tone) | Blender test: 12/12 including injected defects |
| cinematic-lighting-vfx | Metal studio rig, visible projector beam, volumetric cloud deck, frame QC | Beam contrast 0.109 (floor 0.10); clouds read below, inside and above at blocking |
| studio-identity-typography | Trace → 3D → lock-up → silhouette proof; assembly solved backwards | Trace 0.9905. Ray-aligned 85 mm lock-up 0.9924; plain extrusion fails in perspective (0.866–0.967). Assembly clearance 6.7 mm |
| film-quality-production | Media, motion and cut QC; review packs; gates; render cost; lessons | The self-test catches every injected defect (9/9) |

There are 25 recipes, each written as principle, when to use, steps, scripts, references, mistakes,
tests and what needs your approval. Six case studies and 15 lessons are seeded.

## 4. Reusable assets (from the audits; see the inventories)
- **Reusable as is (generic):** HOME MADE's `cams2.py` (Hermite camera), `plot_motion.py`,
  `contact_sheet.py`, `critic_sheets.py`, `assemble_animatic.py`, `analyze_score.py`, `lanterns.py`;
  STARBOY's easing and quaternion maths, once extracted from `film_plan.py`, which loads brand files on
  import.
- **Client brand property, never copied:** the STARBOY ring, ribbon, star, letters and five symbols,
  `proc_rear.py` output and neck constants; everything derived from the HOME MADE logo. Productions
  reference them by path.
- **Paid-generation output stays in the client project:** the Kling and Seedance clips.
- **STARFRAME's own:** all six skills, the gates and the tests above, built generic and free of
  client material.

## 5. Render-efficiency strategy (Phase 4)
1. **Cheapest picture that answers the question.**
   - blocking: 320×180, 4 spp, clay;
   - motion: 480×270, 12 spp, blur;
   - look-dev: stills only;
   - final: only after your approval.
   Render every Nth frame first.
2. **Stop rewriting the world every frame.** That costs STARBOY 21–24 % of frame time. Bake caches
   or use shape keys instead.
3. **Native motion blur on cut-aware keys** instead of 3–6 re-renders per frame.
4. **Volumes only where the camera sees them.** Measure s/frame at blocking before any longer run.
5. **Every render logs s/frame, first-frame overhead and machine load.** Projections are labelled
   ESTIMATE. A run is labelled contaminated when load exceeds the 8 logical CPUs, as it was all day
   today (load 78–216 from the client render).
6. **Hardware and render alternatives.** Proposals only: nothing bought, nothing booked.
   - **(a) Keep this Mac for blocking and motion proofs.** It is adequate at these stages.
   - **(b) Final renders on a GPU machine.**
     - Cycles supports CUDA, OptiX, HIP, oneAPI and Metal (Blender 3.6 manual).
     - Which GPUs each backend supports is **not yet verified** in `SOURCES.md`. Check it before any
       purchase.
     - This Mac's GPU crashes Blender, so it is not an option here.
   - **(c) A render farm or rented GPU.** Uploading client scenes to a third party is a
     confidentiality decision for you. No prices are known, so none are quoted.
   - **(d) Run nothing heavy while a client render is running.**
     - STARBOY's 2.3× r12 slowdown coincided with contention, but the cause is unproven.
     - This first benchmark is contaminated: _see §8_.

## 6. Quality metrics
- **Measured, deterministic, with thresholds and reasons.** The full list of check IDs is in each
  `SKILL.md`. They cover:
  - camera kicks, roll, crossing time and eased ends;
  - contact, penetration, ripple sync, momentum and rebound;
  - clearance and final pose;
  - mesh integrity;
  - clipping, highlights, gold hue, separation and beam contrast;
  - logo trace and silhouette IoU and boundary;
  - media: frames, fps, black, freeze and loudness;
  - pixel motion: pan speed, kicks, cuts and luma jumps.
- **Observed:** zero-context critic notes from every-frame strips.
- **Success metric (what matters):** your verdict at normal speed per stage, recorded in `gates.json`.
  Proposed tracking:
  - rounds to your approval per stage;
  - share of your notes about motion, contact or continuity that the checks had already flagged;
  - your A/B verdicts against the old versions.

## 7. Risks
- **Taste is not measurable.** Every check can pass while the shot fails, so your normal-speed review
  is mandatory at every stage.
- **The analytic water has limits.** It has no breaking, sheets or spray simulation. A low-resolution
  FLIP test is proposed in the STARBOY audit, not run.
- **Ray-aligned lock-ups are exact for one lens only.**
- **This machine is shared with client renders,** so timings are contaminated.
- **Disk:** 13 GB free (94 % used).
- **Version drift:** Blender 3.6 and 4.x differ (AgX look names unverified; Auto Smooth removed in
  4.1). See `blender-version-notes.md`.
- **Hooks act only in sessions started in STARFRAME.** The Bash guard is pattern-based, so it asks
  rather than blocks.
- **Cut detection** can still miss a cut whose background continues, so pass the edit list
  (`--cuts`) for real films.
- **No version control yet.** The folder is a git repository with no commits; I commit only on your
  word.

## 8. Installation report, demos and test results (Phases A, D, F)
_See `docs/INSTALLATION_REPORT.md`, `docs/DEMO_INDEX.md` and `docs/TEST_RESULTS.md`; summary below._

**MEASURED, 20 Nov 2026 (Blender 3.6.23, Cycles CPU, nice 19, machine shared with a client render):**
- `tools/run_tests.py --slow`: **62 expectations passed, 0 failed** (`docs/TEST_RESULTS.md`). The
  per-skill suites have since grown with the supplement (re-run 20 Nov: cinematography 46, lighting 58,
  identity 24, animation 10, all passing).
- `tools/render_demos.py`: **20 of 20 demo jobs ran** (`docs/DEMO_INDEX.md`). Every known-bad variant
  (accel_settle_bad, water_contact_bad, gold_point) FAILS its QC as designed. The two 'fast' camera
  variants are flagged only as WARN (CAM-CROSSING 1.06 s and 0.62 s vs ≥ 7 s), which the index now
  says plainly. Earlier wording called them failures.
- Machine benchmark (`benchmarks/machine/history.jsonl`): demo_metal_emblem look-dev 480x270 32 spp,
  **8.87 s/frame median, flagged contaminated** (load 143–183 on 8 logical CPUs). It is an upper bound,
  not the machine's clean speed.
- Supplement benchmarks on HOME MADE (c1/c2/c4): see `docs/SUPPLEMENT_C_REPORT.md`.

## 9. Sources
`references/SOURCES.md`: every external source with URL, version and fetch status (Blender 3.6 and 4.5
manuals and release notes, FFmpeg 7.1 filter docs, EBU R128 / Tech 3341, the RED panning guide, OIDN,
and more). Facts marked UNVERIFIED there are not relied on. The recipes mark unsourced practice notes
as "(practice note, unsourced)".

## 10. Limitations and incomplete parts
- **Each library's open gaps** are listed in its `README.md` under "Known limitations".
- **Discovery confirmed.** All six skills and all eight agents appeared in this session's live lists (the agents after a reload on 20 Nov). A nested headless `claude -p` test could not run here ("Invalid API key": an `ANTHROPIC_API_KEY` in this shell overrides your login).
- **Untested against your real logos.** The libraries were validated on generic shapes and a generic
  test logo; your logos have not been run through them yet. That is the first benchmark's job.
- **Wood realism and gold "look"** are unjudged; they are your call.

## 11. Implementation proposal and first benchmark (Phase 6, NOT started)
**Proposed order of three short, low-resolution proofs.** Each runs blocking → motion at 480×270, is
compared side by side with the old version (`review_pack.py --compare`), and waits for your verdict
before anything more:
1. **Premium dimensional lettering (HOME MADE)**, recommended first.
   - It answers your live questions ("are the letters still 3D?", swing-in).
   - It is the most fully validated pipeline here (trace → lock-up → assembly → silhouette).
   - It needs no water or volumes, so it is the cheapest to render.
   - It reads the HOME MADE logo in place and never touches the client project.
   - It is compared against the v2 rise and swing endings.
2. **Water-contact choreography (STARBOY B09 skim).** Compared with r12d frames 529–564, with
   contacts, ripples and momentum measured.
3. **Cloud and horizon ascension (STARBOY B12).** Compared with r12d frames 637–690. It uses volumes,
   so it is the most expensive to render.

Estimated time per proof is in §8, measured from the demos; it is an ESTIMATE under today's load.

**Decisions only you can make:**
1. Which benchmark first, and when it may start, given the client render is still running.
2. GPU Workbench preview: yes or no (now off, per your 13 Nov instruction).
3. Lock-up lens per logo.
4. Whether to commit STARFRAME to git.
5. Whether to add a one-line pointer to STARFRAME in your global `~/.claude/CLAUDE.md`.
6. Hardware or render-service direction.
7. A loudness spec, if not EBU R128.
8. Whether "HomeMade Entertainment" wording is intended (it appears in both transcripts).
