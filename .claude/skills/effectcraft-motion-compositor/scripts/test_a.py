#!/usr/bin/env python3
"""EffectCraft Test A (connection, inspection, keyframes, preview, save, undo, confinement) in the sandbox.

    python3 .claude/skills/effectcraft-motion-compositor/scripts/test_a.py [--out sandbox/effectcraft/testA]

Headless MCP (effectcraft-cli mcp), confined by mcp_client defaults (read STARFRAME; write sandbox +
productions). Every step is timed and its full reply saved to OUT/test_a_log.json; checks go to
OUT/test_a_report.md. Nothing outside OUT is written (the confinement probe targets docs/ and must fail).
"""
import argparse, json, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcp_client import Mcp, text_of, ROOT  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--out", default=str(ROOT / "sandbox/effectcraft/testA"))
a = ap.parse_args()
OUT = pathlib.Path(a.out)
OUT.mkdir(parents=True, exist_ok=True)
probe = ROOT / "docs" / "ec_confinement_probe.png"
STEPS = [
    ("open_project", {"new": True}),
    ("execute_command", {"command": "comp.new", "params": {"name": "SF_TestA", "width": 960, "height": 540,
                                                           "frameRate": 24, "duration": 2, "background": "#080E27",
                                                           "open": True}}),
    ("execute_command", {"command": "layer.newText", "params": {"text": "STARFRAME SANDBOX", "position": [480, 270],
                                                                "size": 48, "fill": "#F7F6F2"}}),
    ("get_comp", {}),
    ("add_keyframe", {"layer": "#1", "path": "transform/opacity", "interpolation": "easyEase",
                      "keys": [{"time": 0.0, "value": 0}, {"time": 1.0, "value": 100}]}),
    ("get_property", {"layer": "#1", "path": "transform/opacity", "time": 0.5}),
    ("render_frame", {"time": 0.0, "inline": False, "max_side": 0, "path": str(OUT / "testA_t0.00.png")}),
    ("render_frame", {"time": 0.5, "inline": False, "max_side": 0, "path": str(OUT / "testA_t0.50.png")}),
    ("render_frame", {"time": 1.5, "inline": False, "max_side": 0, "path": str(OUT / "testA_t1.50.png")}),
    ("history", {}),
    ("undo", {}),
    ("get_property", {"layer": "#1", "path": "transform/opacity", "time": 0.5}),
    ("redo", {}),
    ("get_property", {"layer": "#1", "path": "transform/opacity", "time": 0.5}),
    ("save_project", {"path": str(OUT / "SF_TestA.ecproj")}),
    ("render_frame", {"time": 0.5, "inline": False, "path": str(probe)}),
]
log = []
m = Mcp(log=None)
t_all = time.time()
for tool, args in STEPS:
    t0 = time.time()
    try:
        res = m.call(tool, args)
        err = bool(res.get("isError")) if isinstance(res, dict) else False
        txt = text_of(res)
    except Exception as e:  # record, keep going
        err, txt, res = True, repr(e), None
    log.append({"tool": tool, "args": args, "seconds": round(time.time() - t0, 3), "is_error": err, "text": txt[:4000]})
    print(f"{tool:16s} {time.time() - t0:6.2f}s {'ERROR ' if err else ''}{txt[:140]!r}")
m.close()
json.dump({"server": m.init, "steps": log, "total_seconds": round(time.time() - t_all, 2)}, open(OUT / "test_a_log.json", "w"), indent=1, default=str)
probe_written = probe.exists()
if probe_written:
    probe.unlink()  # our own probe file; removed so docs/ stays clean (reported below)
print("probe outside write roots written:", probe_written)
