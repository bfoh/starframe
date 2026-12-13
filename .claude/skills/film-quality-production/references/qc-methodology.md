# QC methodology: measured checks, critic notes and Director decisions, kept apart

**Summary.** STARFRAME keeps three kinds of evidence apart and never converts one into another:
- **MEASURED** checks, which scripts produce;
- **CRITIC** notes, from zero-context reviewers, descriptive and never scored as gates;
- **DIRECTOR** decisions, recorded verbatim.

Only passing measured checks plus the Director's recorded words move a production through the stage gates (`gate.py`). Every failure that cost time becomes a lesson (`lessons.py`), with its evidence, the status of its cause, and the check that now catches it.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - `demo_qc_catches_defects.py` injects four defects and checks that the tools find them. **All 9 expectations pass.** The defects:
>   - a black flash at 2.0 s;
>   - a 0.9 s freeze at 4.46 s;
>   - a 0.8 s audio dropout at 1.0 s;
>   - a 3x pan-speed kick at frame 72.
> - v1 of that test panned over `testsrc2`. Its own moving elements gave false readings of 38-78 %W/s. Lesson: a pan test needs a static texture.
> - From the audits: critic scores on an **identical** sheet moved by up to **0.5** (`audit/HOMEMADE_AUDIT.md:303`). First Light v1 reported every measured check passing while **0 of 48** critic cells were at the bar (`:287-289`).

---

## 1. MEASURED checks (scripts)

**Principle.**
- A measured check is a number that a script produced in this run, together with its threshold and its reason.
- `starframe.report.Report` labels every check `kind: MEASURED`.
  - `severity="fail"` blocks a gate; `"warn"` only reports (`lib/starframe/report.py:1-5, 30-44`).
  - Every report says "measured checks only; this is not artistic approval" (`:62`).
- Never claim a check that was not run. Write "not measured" (COOK `SKILL.md:90, 117`).

**When to use.** After every render or encode, before any critic or Director sees the work.

**Steps**
1. Run the checks that fit the stage:

| Area | Script | Check IDs |
|---|---|---|
| Logo trace | `studio-identity-typography/scripts/logo_reconstruct.py` | `TRACE-IOU`, `TRACE-BOUNDARY-P95-PX` |
| Lock-up | `studio-identity-typography/scripts/silhouette_compare.py` | `SIL-IOU`, `SIL-BOUNDARY-P95`, `SIL-PRECISION`, `SIL-RECALL` |
| Object motion | `animation-motion/scripts/motion_qc.py` | `MOT-FINAL-POS/ROT`, `MOT-ACCEL-KICK`, `MOT-PENETRATION`, `MOT-HOVER`, `MOT-CLEARANCE`, `MOT-ORDER`, `MOT-DEPTH-SHARE` (warn), `LAYOUT-CLEARANCE` (warn) |
| File | `scripts/media_inspect.py` | `MEDIA-DECODE/FRAMES/FPS/SIZE/EVEN/PIXFMT/BLACK/FREEZE`, `AUDIO-PRESENT/LOUDNESS/TRUEPEAK/SILENCE` |
| Pixels | `scripts/video_motion.py` | `VID-PAN-SPEED/PAN-KICK/JITTER/CUT-LUMA/POPS` (all warn) |

2. Record the reports against the stage:
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py record-qc productions/NAME motion qc/media.json qc/motion.json
   ```
3. Give every new check a **positive control**: inject the defect and confirm the check finds it (`examples/demo_qc_catches_defects.py`).

**Scripts.** The table above, plus `lib/starframe/report.py` and `gate.py record-qc`.

**References.** SOURCES **Q1**, FFmpeg filters pinned to 7.1: https://raw.githubusercontent.com/FFmpeg/FFmpeg/n7.1/doc/filters.texi · FFmpeg 7.1. The detectors are described in `media-delivery-checks.md`.

**Common mistakes**
- **Reading a pass as quality.**
  - Measured QC "checks the plan, not the experience" (`audit/STARBOY_AUDIT.md:323-325`).
  - HOME MADE's children passed foot slide 0.00 mm and overlap 0 (`audit/HOMEMADE_AUDIT.md:243`), and the Director called them "cartoonish" (`:89`).
- **Reporting a setting that was never verified.** "motion blur on" was reported for R10 and was false (`audit/STARBOY_AUDIT.md:331`).
- **Treating all-WARN reports as approval.** `video_motion.py` reports only WARNs, so its PASS never certifies motion. Read the values.

**How to test.** `python3 ${CLAUDE_SKILL_DIR}/examples/demo_qc_catches_defects.py --out OUT` must print 9 PASS lines (`OUT/SELFTEST.md`).

**Needs Director approval.** Overruling a failed check: `gate.py approve ... --despite-qc` with their words.

---

## 2. CRITIC notes (zero-context, never a gate)

**Principle.**
- A critic is a fresh subagent. It has no history, no code, no brief discussion and no builder's opinion (COOK `references/loop-and-critics.md:34`).
- It describes what happens on screen, frame-accurately, and keeps OBSERVED separate from INFERRED.
- It gives no score and does not approve or reject (`review_pack.py:161-191`).
- Its notes are recorded as "critic evidence only; never approval" (`gate.py record-critic`).

**When to use.** After the measured checks pass and before Director review, to find the frame ranges worth the Director's attention.

**Steps**
1. Build a review pack (`normal-speed-review.md`). Pass `--intent` in the Director's words, not the builder's narration.
2. Start at least two fresh subagents (COOK `loop-and-critics.md:36`). Give each only the pack path and its `CRITIC_BRIEF.md`.
3. Save their notes to `productions/NAME/review/STAGE/critic_A.md`, then:
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py record-critic productions/NAME motion productions/NAME/review/motion/critic_A.md
   ```
4. Turn each OBSERVED issue into a measurable test or a fix. Keep INFERRED items as hypotheses.

**Scripts.** `review_pack.py` writes `CRITIC_BRIEF.md`. `gate.py record-critic`.

**References.** COOK `references/loop-and-critics.md` § Critics. There is no SOURCES entry.

**Common mistakes (audit evidence)**
- **Scores are noise-level.** On an identical sheet the median moved by up to 0.5 (`audit/HOMEMADE_AUDIT.md:303`). The noise floor is ±0.5 (`:383`).
- **The rubric drifted away from the Director's target.**
  - The final-imagery score was dropped after r01 (`audit/STARBOY_AUDIT.md:306-314`).
  - Critics were told "Do not call the result 'Hollywood'" on the day the Director asked for "hollywood standard" (`:312-313`).
- **Priming.**
  - Critics were told the world was "code-built proxies" (`audit/STARBOY_AUDIT.md:321`).
  - The v2 prompt narrated the story and excused softness (`audit/HOMEMADE_AUDIT.md:301`).
- **Critics push toward spectacle the brief bans** (`audit/HOMEMADE_AUDIT.md:305-309`).
- **Critics missed what the Director cared about.** They never raised letter depth (`:316`) or brand order (`:311`).
- **Critics saw stills.** "I saw stills, not playback." (`audit/STARBOY_AUDIT.md:317`)
- **The vocabularies differ.** Critics say "partly met"; the Director says "hollywood grade" (`:333-337`).

**How to test**
- Each critic file contains no number out of 10 and no approve/reject verdict.
- Every issue has a frame range and an OBSERVED or INFERRED label.

**Needs Director approval.** None to record notes. Critic notes can never be entered as approval.

---

## 3. DIRECTOR decisions (verbatim)

**Principle.**
- Approval is the Director's own words, recorded verbatim with source and time.
- `gate.py approve` refuses:
  - an empty quote;
  - a stage whose previous stage lacks approval;
  - a stage whose recorded QC failed, unless `--despite-qc` is given (`gate.py approve`).
- Claude records an approval only when the Director's own message says so (`gate.py`, rules in its header).

**When to use.** Whenever the Director answers a review.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py approve productions/NAME motion \
    --quote "<exact words, typos included>" --source "chat 20 Nov 14:07; watched review.mp4 full screen, sound on"
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py revoke productions/NAME motion --reason "<why>"
```
- Record the **scope**, meaning which shot, block or version. Record approvals that carry notes as both: the approval, plus the notes as open items in the ledger inbox.
- Put the viewing conditions (player, speed, sound) in `--source`. The audit could not establish how the Director had watched (`audit/STARBOY_AUDIT.md:696`).

**Scripts.** `gate.py approve | revoke | status`.

**References.** No external source. This is studio rule plus audit evidence.

**Common mistakes**
- **An approval with notes.** "42 s approved, go ahead with the next round" (`audit/STARBOY_AUDIT.md:127`) was followed 30 minutes later by two change requests (`:128`).
- **Reading delegation as approval.** "take all decisions because i will be away for 13hours" (`:125`) and "take control of all decisions" (`:129`) hand over **build** decisions, never stage approval.
- **Relayed feedback.** The Director relayed the CEO (`audit/HOMEMADE_AUDIT.md:92`). Record it as the Director relaying the brand owner.
- **Recording a QC pass, a critic note or the model's own opinion as approval.**

**How to test.** `gate.py status productions/NAME` shows `APPROVED: '<quote>'` only for stages the Director approved in their own message.

**Needs Director approval.** This section is that approval.

---

## 4. Stage gates (`gate.py`)

**Principle.**
- The stages run `storyboard -> scene -> blocking -> motion -> lookdev -> final`.
- A production keeps the order stored in its `gates.json`. Those started before 13 Dec 2026 begin at `blocking`.
- A stage may start only when the previous stage has the Director's approval. The first stage needs none.
- `final` needs its own Director approval **and** lookdev's (`gate.py`, `can_start` and `approve`).
- The guard is enforced in code, in three places:
  - `bl.set_stage('final')`, and any preset asked for width >= 1920 or height >= 1080, raise `PermissionError` unless `$SF_GATES` holds a `final` approval with a quote (`lib/starframe/bl.py`, `_director_approved`, `set_stage`).
  - `bl.guard_resolution()` re-checks the effective output size (after `resolution_percentage`) immediately before every render in `bl.render_frames`, `lighting_rigs.render_mask` and `make_test_logo`, so raising the resolution after `set_stage` is refused too.
  - The project hook `.claude/hooks/starframe_guard.py` asks for confirmation before any Blender command-line render (`-a`/`-f`), which would bypass the Python path.
  - `tests/blender_test_render_gates.py` proves all of this (11 expectations, nothing rendered at full resolution).

**When to use.** From the first frame of every production.

**Steps**
```bash
G=${CLAUDE_SKILL_DIR}/scripts/gate.py
python3 $G init productions/NAME --title "NAME"            # writes productions/NAME/gates.json
export SF_GATES=$PWD/productions/NAME/gates.json            # bl.set_stage reads it
python3 $G record-qc productions/NAME blocking qc/*.json
python3 $G record-critic productions/NAME blocking review/blocking/critic_A.md
python3 $G status productions/NAME
python3 $G can-start productions/NAME motion; echo $?       # 0 = may start, 1 = not yet
```

**Scripts.** `gate.py`, `lib/starframe/bl.py` (`set_stage`, `_director_approved`).

**References.** COOK `SKILL.md` § 7 Gate: "Never start the final render ... before the user approves the stills in chat." STARFRAME enforces this per stage in code.

**Common mistakes**
- Rendering "just a few final frames" through a cheaper preset with `--res 1920x1080`. That is refused (`bl.py:464-469`).
- Opening `gates.json` by hand to set `approved: true`.

**How to test.** `gate.py can-start productions/NAME final` exits 1 until both lookdev and final are approved.

**Needs Director approval.** Every stage, including the storyboard direction and the built scene.

---

## 5. Lessons library (`lessons.py`)

**Principle.**
- One lesson records one failure that cost time. It contains:
  - the symptom;
  - the cause, marked `verified` only when a test reproduced it, otherwise `suspected`;
  - the fix;
  - the check that now catches it;
  - the evidence (file:line or render path).
- Entries live in `lessons/entries/*.md`, and `lessons/INDEX.md` is regenerated from them.
- Read the relevant lessons before planning a shot.

**When to use.** Before planning (search), and after any failure that needed more than one try (add).

**Steps**
```bash
L=${CLAUDE_SKILL_DIR}/scripts/lessons.py
python3 $L search pan texture
python3 $L add --discipline qc --title "Pan test over a moving test pattern reads false speeds" \
  --symptom "VID-PAN-SPEED 38-78 %W/s on a 14.1 %W/s pan" \
  --cause "testsrc2 has its own moving elements; phase correlation tracks them" --cause-status verified \
  --fix "pan by cropping a static still (mandelbrot frame)" \
  --test "demo_qc_catches_defects.py expects 12.0-16.5 %W/s" \
  --source "film-quality-production/examples/demo_qc_catches_defects.py:34-36"
python3 $L index
```
- Disciplines: direction, camera, modeling, animation, lighting-vfx, identity, editing-audio, render, qc, process.
- Other ready lessons:
  - clipped logo ring (identity, `make_test_logo.py:44-45`);
  - thresholded trace IoU 0.972 (identity);
  - star raised through its ring, 1.18 mm (animation, `demo_wordmark_assembly.py:14-15`).

**Scripts.** `lessons.py add | search | index`.

**References.** No external source.

**Common mistakes**
- **Marking a cause verified without reproducing it.** STARBOY's r12 slowdown is "not established" (`audit/STARBOY_AUDIT.md:280`); it stays `suspected`.
- **Lessons with no check.** A lesson that changes no test will repeat.

**How to test.** `lessons.py index` lists the entry, and the named check exists and fails on the original defect.

**Needs Director approval.** None. Lessons are internal.
