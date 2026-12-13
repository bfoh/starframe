# Render efficiency: cheap stages, measured cost, final only with approval

**Summary.** Render cheaply until the Director approves:
- blocking at 320x180, 4 spp, clay;
- motion at 480x270, 12 spp, with blur;
- lookdev stills at 960x540, 96 spp;
- final at 1920x1080, 256 spp, **only with recorded Director approval**. Any render 1920 px wide (or 1080 px high) or larger is blocked without it.

Measure cost before committing to a render (`render_bench.py`): median and p90 seconds per frame, first-frame overhead, whether the run was contaminated by machine load, and projections marked ESTIMATE. Hardware or service alternatives are written as **proposals** for the Director. Nothing is bought and no external cost is committed.

> **Measured in this library** (audit cost facts)
> - **Machine.** Intel i7-4770HQ @ 2.20 GHz, 4 cores / 8 logical CPUs, 16 GB (`audit/STARBOY_AUDIT.md:104`). Cycles CPU only, by Director instruction of 13 Nov 2026: "Use Cycles CPU rendering for previews when appropriate. Do not depend on an interactive Blender window or GPU acceleration." The quote is abbreviated at `lib/starframe/bl.py:421-423`.
> - **STARBOY render totals.**
>   - **55.1 h** over **11,146 frames**, plus about 7.1 h of build overhead (`audit/STARBOY_AUDIT.md:271`).
>   - The 42 s animatic family alone took **21.5 h** for 2,192 frames (`:270`).
> - **STARBOY round 12** rendered **2.3x slower** per frame than r11 at the same settings: median 50.7 s against 21.9 s. **The cause was not investigated** (`:273-282`).
> - **HOME MADE motion blur** came from re-rendering fast frames 3-6x: **172-213 s per frame per process**, against 61-116 s for frames without blur (`audit/HOMEMADE_AUDIT.md:262`).
> - **HOME MADE v1 shader compile.** **270-577 s** each time a process started (`:268`).
> - **HOME MADE paid generation.**
>   - Seedance used **2,591,825 tokens**, **20.8 %** of them on rejected or unused takes (`:430`).
>   - Kling used **20.0 credits** (`:431`).

---

## 1. Render stages (`bl.set_stage`)

**Principle.** Each stage is the cheapest picture that still answers that stage's question (`lib/starframe/bl.py:408-426, 449-521`).

| Stage | Res | spp | Bounces (max, diffuse, glossy, transmission, volume) | Blur | Clay | Adaptive threshold | Answers |
|---|---|---|---|---|---|---|---|
| `blocking` | 320x180 | 4 | 2,1,1,0,0 | off | on | 0.05 | staging, timing, camera |
| `motion` | 480x270 | 12 | 4,2,2,2,0 | **on** | off | 0.05 | timing, weight, camera read ("blur changes how motion reads") |
| `lookdev` | 960x540 | 96 | 8,3,4,4,1 | on | off | 0.01 | materials and light, **stills only, never a whole sequence** |
| `final` | 1920x1080 | 256 | 12,4,6,8,2 | on | off | 0.01 | delivery, **Director approval required** |

All Cycles stages use:
- device CPU;
- OpenImageDenoise;
- a 0.5-frame shutter (180°);
- persistent data on;
- Filmic Medium High Contrast in 3.6.

The clay override switches itself off when the scene has volumes (`bl.py:499-504`).

`blocking_wb` (Workbench, which uses the GPU) refuses to run unless `SF_ALLOW_GPU_PREVIEW=1`, and that may be set only after the Director agrees (`bl.py:457-459`).

**When to use.** Always. Every example runs through `demo.main` with `--stage`.

**Steps**
```bash
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python SCENE.py -- \
    --out productions/NAME/renders/motion_v3 --stage motion --render 1 [--every 1] [--res WxH] [--samples N] --save-blend 0
```
- `--every N` is for blocking only (`lib/starframe/demo.py:28`). A motion proof renders every frame.
- `--res` and `--samples` override the preset, but cannot reach 1920 wide or 1080 high without final approval.

**Scripts.** `lib/starframe/bl.py` (`set_stage`, `render_frames`), `lib/starframe/demo.py`.

**References**
- SOURCES **Q5**, Cycles Sampling (3.6): adaptive noise threshold, OIDN. https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/sampling.html
- SOURCES **Q6**, Performance (Persistent Data). https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/performance.html
- SOURCES **L3**, Light Paths. https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/light_paths.html
- SOURCES **C2** and **C12**, shutter in frames (180° = 0.5).

**Common mistakes**
- Rendering whole sequences at lookdev.
- Judging motion with blur off. STARBOY ran with blur off throughout (`audit/STARBOY_AUDIT.md:159`).

**How to test**
- `manifest.json` `settings.stage` and `res` match the intended stage.
- `render_log.json` exists next to the frames.

**Needs Director approval.** `final`, any render at full resolution, and `blocking_wb`.

---

## 2. The final-render gate

**Principle.**
- `bl.set_stage('final')` raises `PermissionError` unless the `gates.json` named by `$SF_GATES` holds a `final` approval with a quote.
- The same rule applies to any stage whose resolution is 1920 px wide or 1080 px high or more (`bl.py:438-456, 464-469`).
- COOK holds the final render "before the user approves the stills" (COOK `SKILL.md:96`). STARFRAME enforces this in code and per stage.

**When to use.** Before any final or full-resolution render.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py can-start productions/NAME final || echo "not approved: do not render"
export SF_GATES=$PWD/productions/NAME/gates.json
```
- Before approval, project the final cost from measured lookdev frames (section 3, `--to 1920x1080 --to-samples 256`) and present it, marked ESTIMATE.
- After approval, follow COOK `ship.md:6-8`:
  - test 3-5 s at the final settings;
  - measure seconds per frame;
  - skip existing frames on restart (pass `render_frames` the remaining frame list).

**Scripts.** `gate.py`, `bl.set_stage`, `bl.render_frames`.

**References.** COOK `references/ship.md` § Before the final render.

**Common mistakes.** HOME MADE restarted its 1080p render three times (`audit/HOMEMADE_AUDIT.md:272`) on a CPU it shared with another project's render (`:255`).

**How to test.** `can-start ... final` exits 1 without approval, and a `--res 1920x1080` motion run raises `PermissionError`.

**Needs Director approval.** Yes, recorded as `gate.py approve productions/NAME final --quote "..."`.

---

## 3. Cost measurement (`render_bench.py`)

**Principle.**
- `bl.render_frames` logs, for every run:
  - seconds for each frame;
  - the load average at start and end;
  - free disk space;
  - the settings used.
- It stops cleanly below `SF_MIN_FREE_GB` (default 3 GB), because a STARBOY render filled the disk at frame 806 (`bl.py:524-560`; `audit/STARBOY_AUDIT.md:272`).
- `render_bench summarize` turns that log into numbers:
  - median and p90 seconds per frame;
  - first-frame overhead (the first frame minus the median of the rest: scene build, shader compile, BVH);
  - `contaminated: true` when the load exceeded the core count.
- Projections scale by pixels x samples and are labelled **ESTIMATE** (`render_bench.py:43-66`).

**When to use.** After every render; before proposing any long render; and as a machine baseline when timings look wrong.

**Steps**
```bash
B=${CLAUDE_SKILL_DIR}/scripts/render_bench.py
python3 $B summarize productions/NAME/renders/lookdev_v2/frames/render_log.json --frames 1008 --to 1920x1080 --to-samples 256
python3 $B blender-log old_project_render.log          # per-frame "Time:" lines from older logs
python3 $B machine --out benchmarks/machine            # fixed tiny benchmark -> history.jsonl (a short Cycles render)
```
- (derived) Going from the motion preset to the final preset multiplies pixels by 16 and samples by 21.3, a factor of about 341 by pixels x samples. Adaptive sampling, denoising, BVH and compile time do not scale that way. Measure a few frames at the target settings before trusting a projection.

**Scripts.** `render_bench.py` (`summarize`, `blender-log`, `machine`), `bl.render_frames`.

**References.** SOURCES **Q4**, command-line arguments (3.6), for `-b`, `--python-exit-code` and `--factory-startup`: https://docs.blender.org/manual/en/3.6/advanced/command_line/arguments.html

**Common mistakes**
- **Trusting numbers from a loaded machine.** During the audit the load average was 64-130 while another render ran (`audit/STARBOY_AUDIT.md:281`).
- **Projecting from a different scene.** "1080p/64spp ≈ 2 min/frame" came from a simpler scene and "does not apply" (`:288`).
- **Presenting a projection as a fact.** STARBOY's 356 h final projection is marked HYPOTHESIS (`:283-286`).
- **Ignoring first-frame overhead.** HOME MADE v1 paid 270-577 s per new process (`audit/HOMEMADE_AUDIT.md:268`).

**How to test.** `summarize` shows `contaminated: false` before any number is reported, and the projection says `ESTIMATE`.

**Needs Director approval.** None to measure. Running `machine` is a small render; respect the production's render rules.

---

## 4. Where the time went, and the cheaper path

**Principle.** Fix the cost driver, not the symptom. Every row below is audit evidence. Every remedy is measured with `render_bench` before it is adopted.

| Driver | Evidence | STARFRAME remedy |
|---|---|---|
| Whole blocks re-rendered every round | 21.5 h on the 42 s family (`audit/STARBOY_AUDIT.md:269-271`) | Re-render only the changed shot at the motion stage; one review pack per shot |
| World rebuilt every frame | scene sync took 21-24 % of frame time (`:260-265`) | Build static geometry once; keep persistent data (SOURCES Q6). Rewritten meshes still cost sync time (practice note, unsourced) |
| Stacked cloud quads | transparent bounces raised to 32 (`:267`) | A bounded volume probe at 320x180, 16 spp, against the slice deck (`:537`); volume step rate (SOURCES L1) |
| Motion blur by re-rendering 3-6x | 172-213 s against 61-116 s (`audit/HOMEMADE_AUDIT.md:258-263`); 8-bit averaging after Filmic ghosted (`:524`, `:554`) | Native Cycles blur via the stage preset (0.5-frame shutter). It needs cut-aware keys (`audit/STARBOY_AUDIT.md:221`); it does not blur orthographic cameras or deformation on Auto Smooth meshes (SOURCES C12). Native blur still costs time: 9.1 s off against 18.2/16.7 s on (`audit/STARBOY_AUDIT.md:398`). Measure both |
| Shader compile per process | 270-577 s (`audit/HOMEMADE_AUDIT.md:268`) | Fewer, longer processes; read `first_frame_overhead_s` |
| Samples raised on metal | x1.5 (`audit/HOMEMADE_AUDIT.md:266`) | Raise the adaptive threshold or denoise before raising samples (SOURCES Q5) |
| Paid generation waste | 20.8 % of 2,591,825 tokens (`audit/HOMEMADE_AUDIT.md:430`) | Test prompts on stills first (`:568`). No paid call without explicit Director approval ("Do not spend paid credits without explicit Director approval", `:436`) |

**When to use.** At planning time, and whenever `render_bench` shows a median that is rising.

**Steps.** Change one driver, render the same 3-5 frames, and compare `summarize` outputs. Both runs must be uncontaminated.

**Scripts.** `render_bench.py`, `bl.set_stage`.

**References.** SOURCES **L1** (volume step rate), **Q5**, **Q6**, **C12**: see the URLs above. All Blender 3.6.

**Common mistakes.** Calling a slowdown "contention" without logging the load. r12's cause is still unknown (`audit/STARBOY_AUDIT.md:280`).

**How to test.** Matched before/after `summarize` medians, with the same frames, settings and an uncontaminated machine.

**Needs Director approval.** Any change that alters the look: blur method, sample budget, volume or proxy.

---

## 5. Hardware and render alternatives: PROPOSALS ONLY

**Principle.**
- STARFRAME may **describe** alternatives. It never purchases, subscribes, uploads, creates accounts or commits any external cost.
- Each proposal states the evidence, the open questions and who decides. Prices are **not sourced** in this library and must not be invented.

**Context**
- The Director's own pack says the Mac "can previsualize, not economically final-render full fi[lm]" (`audit/STARBOY_AUDIT.md:122`).
- The STARBOY report said "1080p or above needs a GPU workstation or a studio" (`:287`).
- The Blender GUI and GPU crash on this Mac (`:162`, `:258`).

**Proposals to put to the Director**
- **P1. Stay on this Mac (the default).**
  - Stages as in section 1. Final frames rendered overnight with `nice -n 19` and the disk guard.
  - Present a measured projection first (section 3).
- **P2. Lower the final settings.**
  - For example, fewer samples with OIDN, a looser adaptive threshold, or 1280x720 review masters.
  - SOURCES Q5. It changes the delivery spec, so it is the Director's decision.
- **P3. Workbench GPU previews (`blocking_wb`).**
  - Tested headless on 20 Nov 2026 (`bl.py:421-423`).
  - It is against the 13 Nov instruction unless the Director agrees.
- **P4. A GPU workstation, studio or render service for final frames.**
  - Cycles GPU rendering is opt-in through device preferences (SOURCES Q8).
  - Before any client file leaves the Mac, `brand-integrity` rules on client assets apply.
  - Costs: no sourced figures. Ask, do not estimate (practice note, unsourced).

**When to use.** When a measured projection for the final exceeds the time the Director has given.

**Steps.** Write a short block per proposal (what, evidence, open questions, decision owner) in the production ledger. Change nothing until the Director answers in their own words.

**Scripts.** `render_bench.py` (the evidence for each proposal).

**References.** SOURCES **Q8**, GPU Rendering (3.6): https://docs.blender.org/manual/en/3.6/render/cycles/gpu_rendering.html. SOURCES **Q7**, OIDN (runs on x86-64 SSE4.1 CPUs): https://www.openimagedenoise.org/

**Common mistakes.** Starting a paid or remote service because it seemed implied.

**How to test.** The ledger shows a proposal block and the Director's verbatim decision before any change.

**Needs Director approval.** Every proposal, and any spend.
