---
name: film-quality-production
description: Evidence-based quality control and production gating for cinematic idents and short films — media inspection (decode, frame count, fps, size, black/freeze/silence, EBU R128 loudness and true peak), pixel-based camera-motion and continuity analysis of any video (pan speed vs the RED 7-second rule, bumps, jitter, brightness jumps at cuts, pops), normal-speed review packs (captioned review MP4, before/after compare, every-frame strips, onion-skin trail, motion curves, critic brief, Director review sheet), render-cost measurement and projection, stage gates that only the Director's verbatim words can open, and a lessons-learned library. Extends the COOK loop without modifying it. Use before showing anything to the Director, before any expensive render, when reviewing an old film, or when deciding whether a version is better.
when_to_use: Triggers include "review", "QC", "check the render", "is this better than v2", "compare old and new", "how long will the render take", "can we start the final render", "approve", "lessons", "critic", "watch at normal speed", "/cook", and the end of every production stage.
argument-hint: "[video, frames or production folder to check]"
metadata:
  library: STARFRAME
  extends: "~/.claude/skills/cook (read-only upstream)"
---

# Film quality and production

Three kinds of evidence, never mixed:
1. **MEASURED** — scripts below; numbers with thresholds and reasons.
2. **CRITIC** — zero-context critics describe what the frames do; their notes
   are evidence. Their scores never open a gate.
3. **DIRECTOR** — only the Director's own words approve a stage, recorded verbatim.

## Stage gates (cheapest picture that can answer the question)
`storyboard` stills ≤ 960 px wide, rough scene, the Director chooses a direction → `scene` the
chosen direction's real assets, sets, light and cameras → `blocking` 320x180 4 spp clay → `motion` 480x270 12 spp blur → `lookdev` 960x540 96 spp
→ `final` 1920x1080 256 spp. A stage starts only when the previous one is
approved by the Director. Templates: `productions/_TEMPLATE/storyboard/STORYBOARD.md` and
`scene/SCENE.md`. Productions started before 13 Dec 2026 keep the order in their own
`gates.json` (no storyboard or scene gate). `final` and any render ≥ 1920 px are refused by
`bl.set_stage` and the render-guard hook without a recorded approval.
```
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py init PROD --title "..."
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py record-qc PROD motion OUT/qc_camera.json OUT/qc_motion.json
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py record-critic PROD motion NOTES.md
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py approve PROD motion --quote "<the Director's exact words>" --source "chat, date"
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py status PROD
python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py can-start PROD lookdev
```
Run `approve` ONLY when the Director's own message says so, with their words.
Never paraphrase, never approve on their behalf, never infer approval from
silence, QC results or critic scores.

## Review at normal speed (every stage)
`python3 ${CLAUDE_SKILL_DIR}/scripts/review_pack.py SRC.mp4|'frames/f%04d.png' --out REVIEW --fps 24 --title "..." [--compare OLD.mp4] --intent "..." --qc OUT/*.json`
→ `review.mp4` (caption band above the picture), `compare.mp4`, `strips/` (every
frame, 12 per row), `onion.png`, `motion.png`, `contact.png`, `CRITIC_BRIEF.md`,
`DIRECTOR_REVIEW.md`. Critics read strips (every frame), never 3 stills per shot.

## Measure
```
python3 ${CLAUDE_SKILL_DIR}/scripts/media_inspect.py FILE.mp4 --out OUT/media --fps 24 --frames N --width W --height H [--audio required --lufs -23] [--allow-black 0-0.5] [--allow-freeze A-B]
python3 ${CLAUDE_SKILL_DIR}/scripts/video_motion.py FILE.mp4 --out OUT/motion [--fps 24]
python3 ${CLAUDE_SKILL_DIR}/scripts/render_bench.py summarize OUT/render_log.json --frames 1008 [--to 1920x1080 --to-samples 256]
python3 ${CLAUDE_SKILL_DIR}/scripts/render_bench.py blender-log OLD_RENDER_STDOUT.log
python3 ${CLAUDE_SKILL_DIR}/scripts/render_bench.py machine --out benchmarks/machine
```
Domain checks live with their skills: camera_qc (cinematography),
motion_qc / contact_qc (animation-motion), mesh_integrity (3d-modeling-materials),
light_qc (cinematic-lighting-vfx), silhouette_compare (studio-identity-typography).

## Lessons
`python3 ${CLAUDE_SKILL_DIR}/scripts/lessons.py search WORD` before planning a
shot; `lessons.py add --discipline ... --cause-status verified|suspected ...`
after every failure that cost time. Index: `lessons/INDEX.md`.

## Demo
`python3 ${CLAUDE_SKILL_DIR}/examples/demo_qc_catches_defects.py --out OUT` builds a clip
with injected defects (black flash, freeze, audio dropout, pan kick) and
proves every tool reports each at the right time (9/9 expectations pass),
plus a review pack.

## Recipes
- [references/qc-methodology.md](references/qc-methodology.md)
- [references/normal-speed-review.md](references/normal-speed-review.md)
- [references/media-delivery-checks.md](references/media-delivery-checks.md)
- [references/render-efficiency.md](references/render-efficiency.md)
- [references/cook-extension.md](references/cook-extension.md): how STARFRAME uses COOK (upstream untouched)

## Rules
- No paid generation (Kling, Seedance, ...) without the Director's explicit
  authorization for that specific job; the paid-generation hook blocks it.
- Never call work "Hollywood", "final" or "approved" in reports; say what was
  measured and what the Director decided.
- Report failures as failures, with the output. Label causes VERIFIED only
  when a test reproduced them.
- Machine load contaminates timings: record load with every benchmark.

## Needs the Director
Every stage approval, every exemption from a check, the decision to spend
money or render final.
