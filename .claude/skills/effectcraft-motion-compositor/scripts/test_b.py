#!/usr/bin/env python3
"""EffectCraft Test B, part 1: import the Blender passes, build a passthrough comp and a restrained
treatment comp, save the editable project (render happens with the CLI, see test_b_render.sh).

    python3 .claude/skills/effectcraft-motion-compositor/scripts/test_b.py [--dir sandbox/effectcraft/testB]

Source: DIR/src/beauty/f0001-0048.png (RGBA straight alpha) and DIR/src/mist/mist0001-0048.png (16-bit grey).
Comps: TestB_passthrough (beauty over #080E27, no effects: the gamma/alpha reference) and
TestB_treatment (Curves gentle S, Vignette 15, depth haze = navy solid 25 % through the mist as a luma
matte, one timed title fading in 1.0-1.5 s). Every reply is saved in DIR/test_b_log.json.
"""
import argparse, json, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcp_client import Mcp, text_of, ROOT  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--dir", default=str(ROOT / "sandbox/effectcraft/testB"))
a = ap.parse_args()
D = pathlib.Path(a.dir)
log = []
m = Mcp()


def call(tool, args):
    t0 = time.time()
    res = m.call(tool, args)
    txt = text_of(res)
    err = bool(res.get("isError")) if isinstance(res, dict) else False
    log.append({"tool": tool, "args": args, "seconds": round(time.time() - t0, 3), "is_error": err, "text": txt[:6000]})
    print(f"{tool:16s} {args.get('command', '')[:22]:22s} {time.time() - t0:5.2f}s {'ERROR ' if err else ''}{txt[:150]!r}")
    if err:
        raise SystemExit(f"step failed: {tool} {args}: {txt[:400]}")
    try:
        return json.loads(txt)
    except Exception:
        return txt


def ex(cmd, **params):
    return call("execute_command", {"command": cmd, "params": params})


try:
    call("open_project", {"new": True})
    ex("file.import", paths=[str(D / "src/beauty/f0001.png")], sequence=True, frameRate=24)
    ex("file.import", paths=[str(D / "src/mist/mist0001.png")], sequence=True, frameRate=24)
    proj = call("get_project", {})
    items = {it["name"]: it for it in proj["items"]}
    beauty = next(it for n, it in items.items() if n.startswith("f"))
    mist = next(it for n, it in items.items() if n.startswith("mist"))
    ex("file.interpretFootage", item=beauty["id"], alpha="straight")
    call("get_project", {})
    # passthrough
    ex("comp.new", name="TestB_passthrough", width=960, height=540, frameRate=24, duration=2, background="#080E27", open=True)
    ex("layer.addItem", item=beauty["id"])
    call("get_comp", {})
    # treatment
    ex("comp.new", name="TestB_treatment", width=960, height=540, frameRate=24, duration=2, background="#080E27", open=True)
    ex("layer.addItem", item=beauty["id"])
    call("add_effect", {"layer": "#1", "effect": "ec.color.curves", "values": {"rgb": "0,0 0.25,0.22 0.75,0.79 1,1"}})
    call("add_effect", {"layer": "#1", "effect": "ec.stylize.ccvignette", "values": {"amount": 15}})
    ex("layer.addItem", item=mist["id"])
    ex("layer.newSolid", name="DepthHaze", color="#0B1640", width=960, height=540)
    call("set_property", {"layer": "DepthHaze", "path": "transform/opacity", "value": 25})
    c = call("get_comp", {})
    names = [l["name"] for l in c["layers"]]
    mist_layer = next(l for l in c["layers"] if l["name"].startswith("mist"))
    ex("layer.setTrackMatte", layer="DepthHaze", matte=mist_layer["id"], kind="luma")
    ex("layer.newText", text="TEST B  ·  BLENDER > EFFECTCRAFT", position=[480, 500], size=22, fill="#E7AF55", tracking=200)
    call("add_keyframe", {"layer": "#1", "path": "transform/opacity", "interpolation": "easyEase",
                          "keys": [{"time": 1.0, "value": 0}, {"time": 1.5, "value": 100}]})
    call("get_comp", {})
    call("save_project", {"path": str(D / "testB.ecproj")})
finally:
    m.close()
    json.dump(log, open(D / "test_b_log.json", "w"), indent=1)
