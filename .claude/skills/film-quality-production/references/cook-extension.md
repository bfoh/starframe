# COOK extension: how STARFRAME reuses COOK without modifying it

**Summary.** STARFRAME runs COOK's loop as it stands: intake, build, stills, zero-context critics, fixes against a bar, and the final render held until approval. COOK's files stay untouched, read-only at `~/.claude/skills/cook/`.
STARFRAME adds deterministic QC scripts, normal-speed review packs, every-frame strips, gates that only the Director can open, cheap render stages and a lessons library.
It changes two usages:
- **critic scores never gate**;
- **motion is judged from every-frame strips and by the Director at normal speed**, not from a few stills per shot.

> **Measured in this library and the audits**
> - HOME MADE's `critic_prompt.md` gave critics **3 stills per shot** and they scored motion "inferred" (`audit/HOMEMADE_AUDIT.md:126-127`).
> - Scores on an **identical** sheet moved by **up to 0.5** (`:303`).
> - First Light v1 reported every measured check passing while **0 of 48** critic cells were at the bar (`:287-289`).
> - STARBOY previs scores rose to 6-7 and plateaued (`audit/STARBOY_AUDIT.md:386`) while the Director asked for "hollywood standard" (`:132`).
> - STARFRAME's QC self-test catches all four injected defects: **9 of 9 expectations pass** (measured, STARFRAME demo, 20 Nov 2026).

---

## 1. Read COOK; never modify it

**Principle.**
- COOK is an upstream MIT-licensed skill (`~/.claude/skills/cook/README.md:106-108`), installed under `~/.claude/skills/`, which is read-only for this workspace.
- STARFRAME layers its tools on top and keeps every piece of run state inside the production.

**When to use.** At the start of every production that is run "the COOK way" (`/cook`, "let it cook").

**Steps**
1. Read, without editing:

| COOK file | Sections STARFRAME relies on |
|---|---|
| `SKILL.md` | State files (`:14-24`); The Cook Loop §1 Intake to §8 Ship (`:33-100`); Stop check (`:102-109`); Never (`:111-119`) |
| `README.md` | the loop summary; MIT licence |
| `references/intake.md` | questions and defaults; writing BRIEF.md |
| `references/target-and-bar.md` | shot list; motion references frame by frame (`:31-42`); rubric; calibration (`:63-68`); "Measured and eyeballed" and the colour check (`:70-104`) |
| `references/loop-and-critics.md` | harness (`:3-10`); critics (`:32-65`); user feedback (`:67-73`); long runs (`:103-109`) |
| `references/rules.md` | assets, sound (`:16`, honest "not reviewed by ear"), slop ban list, colour, offline quality on weak hardware (`:55-62`) |
| `references/ship.md` | before the final render (`:5-10`); check the final file (`:23-29`) |
| `templates/ROUNDS.md`, `templates/brief.md` | ledger and brief formats |
| `scripts/side-by-side.mjs` | reference-left / render-right comparison images (Node 18+ and ffmpeg) |

2. Put COOK's state where COOK expects a project root, which here is the production: `productions/NAME/cook/` holds `BRIEF.md`, `SHOTS.md`, `ROUNDS.md` (copied from `templates/ROUNDS.md`), `refs/`, `stills/rNN/` and `compare/rNN/`.
3. Snapshot the upstream files so you can prove they were not touched:
   ```bash
   find ~/.claude/skills/cook -type f -exec shasum -a 256 {} + | sort -k2 > productions/NAME/cook_upstream.sha256
   ```

**Scripts.** None of STARFRAME's. COOK's `scripts/side-by-side.mjs` is run from its installed path.

**References.** COOK files only. No SOURCES.md entry applies.

**Common mistakes**
- Editing COOK to fit a studio rule.
- Copying COOK's text into the library, where it drifts from upstream.

**How to test.** `shasum -a 256 -c productions/NAME/cook_upstream.sha256` reports every line OK at the end of the production.

**Needs Director approval.** None.

---

## 2. COOK's loop mapped onto STARFRAME's tools

**Principle.** Every COOK step stays. STARFRAME supplies the measuring and gating tools that a film ident needs on a CPU-only Mac.

**Mapping**
- **1. Intake** (`SKILL.md:35-41`; `references/intake.md`)
  - STARFRAME tool: `gate.py init productions/NAME`; record the approved master's path and sha256 (`studio-identity-typography/references/brand-integrity.md`).
  - Change: build decisions are made and logged as COOK says. Stage approvals, brand wording and paid spend are never decided by Claude: ask once, log the item as open, keep working.
- **2. Target** (`SKILL.md:43-49`; `references/target-and-bar.md:31-42`)
  - STARFRAME tool: `review_pack.py REF.mp4` (every frame of each reference clip) and `video_motion.py` (measured reference pan speeds and cut luma).
  - Change: a reference's motion is measured, not only described.
- **3. Bar** (`SKILL.md:51-56`)
  - STARFRAME tool: numeric thresholds only on MEASURED checks (`TRACE-*`, `SIL-*`, `MOT-*`, `MEDIA-*`, `AUDIO-*`).
  - Change: the artistic bar is the Director's verbatim approval per stage, and there is no critic-score calibration.
- **4. Rules** (`SKILL.md:58-66`; `references/rules.md`)
  - STARFRAME tool: kept as written. Brand wording overrides the ban list, because "The brief can change any of them" (`rules.md:3`). The wordmark is upper case by brand rule.
  - Change: COOK's sub-frame accumulation for blur (`rules.md:60`) is measured against native Cycles blur first (`render-efficiency.md` §4).
- **5. Time** (`SKILL.md:68-73`)
  - STARFRAME tool: `render_bench.py` projections per stage.
  - Change: render time is budgeted by stage (`bl.STAGES`).
- **6. Loop: harness** (`SKILL.md:77`; `references/loop-and-critics.md:3-10`)
  - STARFRAME tool:
    - camera presets: `logo_to_3d.frame_final` and the camera rigs;
    - still renderer: `demo.main --stage`;
    - `side-by-side.mjs` for stills;
    - COOK's colour check (`target-and-bar.md:79-104`);
    - `review_pack.py` for motion.
  - Change: for motion, every-frame strips and `review.mp4` replace "contact sheets and short clips" (`SKILL.md:82`).
- **6. Loop: measure** (`SKILL.md:84`)
  - STARFRAME tool: `media_inspect.py`, `video_motion.py`, `motion_qc.py`, `silhouette_compare.py`, `render_bench.py`.
  - Change: the reports are labelled MEASURED (`lib/starframe/report.py`).
- **6. Loop: critics** (`SKILL.md:85`; `references/loop-and-critics.md:32-65`)
  - STARFRAME tool: zero-context subagents given `CRITIC_BRIEF.md`; `gate.py record-critic`.
  - Change: **no scores** (§4a).
- **6. Loop: log** (`SKILL.md:86`; `templates/ROUNDS.md`)
  - STARFRAME tool: `cook/ROUNDS.md`, `gates.json` and `lessons.py`.
  - Change: QC report paths go into "Measured"; Director quotes go into the inbox verbatim.
- **7. Gate** (`SKILL.md:92-96`)
  - STARFRAME tool: `gate.py approve --quote`. `bl.set_stage` refuses `final`, and any render 1920 px wide or 1080 px high or more, without a recorded final approval.
  - Change: the hold is enforced in code, per stage.
- **8. Ship** (`SKILL.md:98-100`; `references/ship.md`)
  - STARFRAME tool: `media_inspect.py` (no ffprobe on this Mac) with R 128 loudness (`media-delivery-checks.md`).
  - Change: COOK's video-for-X rules ("No text on screen", 30 fps; `ship.md:12-21`) do not fit a studio ident, which ends on the wordmark at the production's fps. The brief decides.
- **Stop check** (`SKILL.md:102-109`)
  - STARFRAME tool: all measured checks recorded and passing; the Director's approval for every stage including final; the final file passing `media_inspect.py`.
  - Change: the critic median is not a stop condition.

**When to use.** In every round.

**Steps.** Run the round as COOK describes (`SKILL.md:79-88`), using the tools above for each step.

**Scripts.** Listed in the mapping above. Paths: `${CLAUDE_SKILL_DIR}/scripts/` and `${CLAUDE_SKILL_DIR}/../studio-identity-typography/scripts/`.

**References.** COOK files as cited. SOURCES **Q1** and **Q3** for the file checks (see `media-delivery-checks.md`).

**Common mistakes.** Keeping COOK's still-only gate for motion. The STARBOY film "has not been watched at normal speed by anyone" (`audit/STARBOY_AUDIT.md:316`).

**How to test.** Each `ROUNDS.md` entry lists its QC report paths, the review pack path, and either the Director's words or "awaiting Director".

**Needs Director approval.** Every gate (§7) and the stop.

---

## 3. What STARFRAME adds

**Principle.** These are additions only. Each one fills a gap the audits documented.

**Additions**
- **Deterministic QC scripts with thresholds and reasons**, labelled MEASURED (`report.py`):
  - trace and lock-up (`logo_reconstruct.py`, `silhouette_compare.py`);
  - object motion and clearance (`motion_qc.py`);
  - file, picture and sound (`media_inspect.py`, `video_motion.py`);
  - a positive-control self-test (`demo_qc_catches_defects.py`, 9/9).
- **Normal-speed review packs** (`review_pack.py`): `review.mp4` at the true fps with a caption band outside the picture, and `compare.mp4`.
- **Every-frame strips** at 12 per row (0.5 s at 24 fps), plus the onion trail, motion curves and a contact sheet.
- **Gates only the Director can open** (`gate.py`):
  - verbatim quote required;
  - stages in order;
  - a failed QC blocks unless the Director overrules knowingly (`--despite-qc`);
  - a code guard on final and full-resolution renders (`bl.py:438-469`).
- **Cheap render stages** (`bl.STAGES`): blocking, motion, lookdev and final. Also cost measurement with a contamination flag and ESTIMATE labels (`render_bench.py`), and a free-disk guard (`bl.render_frames`).
- **A lessons library** (`lessons.py`): symptom, cause (verified or suspected), fix, the check that now catches it, and evidence.
- **Brand integrity**: sha256 provenance of the master, exact wording (the studio name is always written **STARBOY MOVIES**), and library hygiene.

**When to use.** Always, alongside COOK.

**Steps.** See `qc-methodology.md`, `normal-speed-review.md`, `media-delivery-checks.md` and `render-efficiency.md`.

**Scripts.** As listed above.

**References.** SOURCES **Q1-Q8**, **C1-C12** and **T5-T7**, as cited in those files.

**Common mistakes.** Running the scripts but not recording them (`gate.py record-qc`). Unrecorded evidence does not gate anything.

**How to test.** `gate.py status productions/NAME` lists QC and critic entries for every completed stage.

**Needs Director approval.** None to add tools. Their outputs feed the Director's decisions.

---

## 4. What changes in usage

### a. Critic scores never gate

**Principle.**
- In COOK, critics score each dimension, and the Stop check uses "critic median after calibration" (`SKILL.md:85, 105`; `references/loop-and-critics.md:35-38`). The video prompt asks critics to "Rate it from 1 to 10" (`:57-65`).
- In STARFRAME, critics write notes only. Each note has a frame range, OBSERVED versus INFERRED, a severity and the smallest confirming test. There are **no scores and no verdicts** (`review_pack.py:161-191`), and the notes are recorded as "critic evidence only; never approval" (`gate.py:137-141`).
- COOK's calibration offset from the user's estimate (`target-and-bar.md:63-68`) is replaced by recording the Director's words verbatim.

**Evidence.**
- Scores moved by 0.5 on an identical sheet (`audit/HOMEMADE_AUDIT.md:303`).
- The rubric drifted away from the Director's target (`audit/STARBOY_AUDIT.md:306-314`).
- The critics were primed (`:320-322`; `audit/HOMEMADE_AUDIT.md:301`).

**How to test.** No critic file contains a score, and no gate entry cites one.

### b. Motion is judged from every frame and at normal speed, not from a few stills per shot

**Principle.**
- COOK renders "contact sheets and short clips" for motion (`SKILL.md:82`), and its critics get "contact sheets or the clip, with timecodes" (`references/loop-and-critics.md:35`).
- In practice the HOME MADE project's `critic_prompt.md` scored three stills per shot and marked motion "inferred" (`audit/HOMEMADE_AUDIT.md:126-127`). That came from the project's own critic prompt, not a COOK rule, but it is what a loop drifts to when reviewers cannot play video.
- STARFRAME gives critics every frame (strips) and the Director `review.mp4` at the true fps. Contact sheets are for composition only.

**How to test.**
- Every motion approval's `--source` names `review.mp4`.
- Every critic note cites frame ranges taken from the strips.

### c. Smaller usage rules

**Principle.**
- **Stop rule.** COOK has no iteration cap. The STARBOY project's three-iteration cap (`audit/STARBOY_AUDIT.md:327-329`) stopped work below the bar and is **not** imported. Items still below the bar are reported plainly, as COOK requires (`SKILL.md:109`).
- **Delegation is not approval.** "take all decisions" (`audit/STARBOY_AUDIT.md:125`) covers build choices, never a gate.
- **Asking after intake.** COOK says never ask after intake (`SKILL.md:41, 113`). That still holds for build choices. Gates, wording and spend wait for the Director while other work continues; COOK §7 says "Do not pause".

**When to use.** In every round.

**Steps.** Follow `qc-methodology.md` §2-3 and `normal-speed-review.md`.

**Scripts.** `review_pack.py`, `gate.py`.

**References.** COOK `SKILL.md`, `references/loop-and-critics.md`, `references/target-and-bar.md` (cited above).

**Common mistakes.** Asking a critic "how good is it out of 10" because COOK's template has a score table. Leave those cells empty and use the notes.

**Needs Director approval.** Every stage.

---

## 5. Keeping upstream COOK untouched

**Principle.** The extension lives in STARFRAME's references and scripts, and the run state lives in `productions/NAME/`. Nothing is written under `~/.claude/skills/cook/`.

**When to use.** At the start and end of every production, and after any tool or skill update.

**Steps**
```bash
shasum -a 256 -c productions/NAME/cook_upstream.sha256     # all OK = untouched
ls -la ~/.claude/skills/cook ~/.claude/skills/cook/references ~/.claude/skills/cook/templates   # mtimes unchanged
```
- If COOK is updated upstream, re-read `SKILL.md` and the references, re-check the mapping in §2, and record the new snapshot.

**Scripts.** None; this uses `shasum`.

**References.** COOK `README.md` (install locations, MIT licence).

**Common mistakes.** Writing `cook/` state into the skill folder instead of the production root.

**How to test.** The `shasum -c` above shows no FAILED lines.

**Needs Director approval.** None.
