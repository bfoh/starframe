# STARFRAME installation report (20 Nov 2026)

Workspace: `~/Desktop/STARFRAME`. Client projects `~/Desktop/starboy` and `~/Desktop/homemade`
are read in place and were not modified, moved or renamed. Nothing was purchased, no paid
generation was used, no final render was started, and nothing was committed to git
(this folder is not a git repository).

## What is installed
| Part | Where | Contents |
|---|---|---|
| Skills (6) | `.claude/skills/` | cinematography (6 scripts, 5 examples, 7 recipes, 5 test files); animation-motion (5/4/5/1); cinematic-lighting-vfx (4/6/10/4); 3d-modeling-materials (3/3/4/1); studio-identity-typography (11/7/7/4); film-quality-production (6/1/5/2) |
| Agents (8) | `.claude/agents/` | cinematic-director, camera-choreographer, modeler, animator, lighting-vfx, editor-audio, film-qc, zero-context-critic |
| Guard hook | `.claude/hooks/starframe_guard.py` via `.claude/settings.json` PreToolUse on `Bash\|Write\|Edit\|NotebookEdit\|mcp__kling__.*\|mcp__byteplus-seedance__.*` | Blocks writes to client folders, denies paid MCP tools without a recorded authorization, asks before Blender final renders, denies killing Blender by name |
| Shared library | `lib/starframe/` | bl (scene, stages, gates, render guard), demo harness, easing, motion, media, plot, report, shapes, testing |
| Tools | `tools/` | run_tests, render_demos, new_production, authorize_paid, catalog |
| Knowledge | `audit/`, `case_studies/` (6), `lessons/` (40 entries), `catalog/` (57 technique entries), `research/` (6 source reports), `references/SOURCES.md` |
| Productions | `productions/_TEMPLATE`, `productions/bench_homemade` (supplement benchmarks, low-res proofs only) |

## Dependencies (MEASURED on this Mac)
- Blender 3.6.23 LTS at `~/.local/bin/blender36`: headless Cycles CPU only (Director, 13 Nov).
- ffmpeg 7.1 at `~/.local/bin/ffmpeg`.
- Python 3.9 with numpy 2.0.2, Pillow 11.3.0, SciPy 1.13.1, scikit-image 0.24.0.
- **Missing:** ffprobe (`media.py` reads streams via ffmpeg instead); `timeout`/`gtimeout` (not used).
- **Adobe After Effects: not installed.** AE 27+ requires Apple silicon (Adobe notice, 27 Jul 2026);
  this Mac has an Intel i7-4770HQ. Integration plan: `research/after_effects_integration.md` §9.
- Disk: 7.4 GB free at the end of this session (96 % used). Renders stop below 5 GB.

## Verification
```
python3 tools/run_tests.py --slow      # 62/62 on 20 Nov (docs/TEST_RESULTS.md); per-skill re-runs since: 46 + 58 + 24 + 10 + 12 pass
python3 tools/render_demos.py          # 20/20 jobs ran (docs/DEMO_INDEX.md)
python3 tools/catalog.py check         # 57 entries, 0 invalid
```
Skill and agent discovery was confirmed in the live session lists. A nested `claude -p` check
could not run: an `ANTHROPIC_API_KEY` in the shell overrides the login ("Invalid API key").

## Known limitations
See each skill's README "Known limitations", `docs/FIRST_DELIVERY.md` §10 and
`docs/SUPPLEMENT_C_REPORT.md` §9.
