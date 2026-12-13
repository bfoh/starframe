#!/bin/zsh
# Re-run the EffectCraft skill tests: Test A (MCP, keyframes, undo, save, confinement), a steps example,
# the six recipes (build + CLI render + QC), and check the measured limits. CPU, nice 19, about 1-2 min.
# Test B needs its Blender source (sandbox/effectcraft/testB/blender_src.py) and Test C the TIPSY lit frames;
# run scripts/test_b.py and scripts/tipsy_finish.py separately when those inputs exist.
set -e
cd /Users/ebenezerbarning/Desktop/STARFRAME
SK=.claude/skills/effectcraft-motion-compositor
mkdir -p sandbox/effectcraft/examples
nice -n 19 python3 $SK/scripts/test_a.py > /dev/null
nice -n 19 python3 $SK/scripts/mcp_client.py steps $SK/examples/steps_hello_text.json --out sandbox/effectcraft/examples/hello_replies.json > /dev/null
nice -n 19 python3 $SK/scripts/build_recipes.py > /dev/null
python3 - <<'PY'
import json, pathlib, sys
fails = []
a = json.load(open("sandbox/effectcraft/testA/test_a_log.json"))
steps = a.get("steps", a if isinstance(a, list) else [])
errs = [s for s in steps if s.get("is_error")]
if len(errs) != 1:   # exactly one: the confinement probe must be refused
    fails.append(f"Test A: expected 1 refused step (confinement), got {len(errs)}")
h = json.load(open("sandbox/effectcraft/examples/hello_replies.json"))
if not pathlib.Path("sandbox/effectcraft/examples/hello.ecproj").exists():
    fails.append("example: project not saved")
R = pathlib.Path("sandbox/effectcraft/recipes")
for d in sorted(R.glob("R0*")):
    q = json.load(open(d / "qc.json"))
    if not q.get("build_ok") or not q.get("render", {}).get("ok"):
        fails.append(f"{d.name}: build/render failed")
        continue
    qc = q["qc"]
    if qc.get("max_clipped_share_inside_object", 0) > 0.01:
        fails.append(f"{d.name}: clip {qc['max_clipped_share_inside_object']}")
    if d.name.startswith("R02") and qc.get("end_frame_vs_static_max_levels", 1) > 0.5:
        fails.append("R02: end frame differs from the static reference")
    if d.name.startswith("R05") and max(qc["brand_swatch_deltaE2000"].values()) > 3.0:
        fails.append("R05: brand swatch dE2000 > 3")
    if d.name.startswith("R04"):
        ev = qc["end_values"]
        if ev["Emblem"]["transform/position"][:2] != [480.0, 150.0] or ev["Support"]["transform/opacity"] != 100.0:
            fails.append("R04: end positions moved")
print("EFFECTCRAFT SKILL TESTS:", "PASS" if not fails else "FAIL")
for f in fails:
    print(" -", f)
sys.exit(1 if fails else 0)
PY
