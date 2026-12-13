# effectcraft-motion-compositor

STARFRAME's motion-graphics and compositing department: EffectCraft 0.24.1 driven headless through a
confined MCP client, with every result measured. Start with `SKILL.md`.

| Folder | Contents |
|---|---|
| `scripts/` | `mcp_client.py` (confined stdio client), `test_a.py`, `test_b.py`, `build_recipes.py` (six recipes: build, render, QC), `tipsy_finish.py` (Test C) |
| `references/` | `audit_and_capabilities.md`, `command_reference.md`, `recipes.md`, `pipeline_roles_safety.md`, `validation_tests.md` |
| `templates/` | `recipe_params.json` (demo parameters of the six recipes and the Test C grade) |
| `examples/` | `steps_hello_text.json` (runnable with `mcp_client.py steps`) |
| `tests/` | `run_tests.sh` (Test A, example, six recipes + measured limits; about 1 min) |

Outputs live outside the skill, in `~/Desktop/STARFRAME/sandbox/effectcraft/` (audit, testA, testB, recipes,
testC, examples). No client logo or footage is stored in this folder.

Status: Tests A, B, C pass their measured checks; the six recipes are rendered demos. Nothing here is
production-ready or approved until the Director says so.
