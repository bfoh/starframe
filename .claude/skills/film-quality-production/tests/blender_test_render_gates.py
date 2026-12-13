"""Blender test: the render gates in lib/starframe/bl.py hold.

    blender36 -b --factory-startup --python-exit-code 1 --python .claude/skills/film-quality-production/tests/blender_test_render_gates.py

Checks (nothing is rendered at full resolution; the "approved" case only
calls the guard, it never renders):
  - set_stage("final") refuses without a recorded Director approval
  - set_stage("lookdev", res=(1920,1080)) refuses (no full res via a cheaper preset)
  - raising the resolution AFTER set_stage is refused at render time
  - resolution_percentage cannot be used to sneak past it (3840x2160 at 50 %)
  - an approval with an empty quote does not count
  - a real recorded approval (approved + quote) lets the guard pass
  - Workbench (GPU) preview refuses without SF_ALLOW_GPU_PREVIEW=1
  - clay override is switched off when the scene contains a volume
Exits 1 if any expectation fails.
"""
import json
import os
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bpy  # noqa: E402

from starframe import bl  # noqa: E402

fails = []


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  {detail}"))
    if not cond:
        fails.append(name)


def refused(fn):
    try:
        fn()
    except PermissionError as e:
        return True, str(e)
    return False, "no PermissionError"


os.environ.pop("SF_GATES", None)
os.environ.pop("SF_ALLOW_GPU_PREVIEW", None)
bl.reset(frame_end=2)
sc = bpy.context.scene
tmp = tempfile.mkdtemp()

ok, msg = refused(lambda: bl.set_stage("final"))
expect("final refused without approval", ok, msg)
ok, msg = refused(lambda: bl.set_stage("lookdev", res=(1920, 1080)))
expect("full resolution through lookdev refused", ok, msg)
ok, msg = refused(lambda: bl.set_stage("motion", res=(2048, 858)))
expect("2048x858 scope refused (width >= 1920)", ok, msg)

bl.set_stage("blocking")
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
ok, msg = refused(lambda: bl.render_frames(os.path.join(tmp, "r"), frames=[1]))
expect("resolution raised after set_stage refused at render time", ok, msg)
expect("nothing was rendered", not any(pathlib.Path(tmp).rglob("*.png")))

sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 3840, 2160, 50
ok, msg = refused(lambda: bl.guard_resolution(sc))
expect("3840x2160 at 50 % (= 1920x1080) refused", ok, msg)
sc.render.resolution_percentage = 25
expect("3840x2160 at 25 % (= 960x540) allowed", bl.guard_resolution(sc) == (960, 540))
sc.render.resolution_percentage = 100

gates = pathlib.Path(tmp) / "gates.json"
gates.write_text(json.dumps({"stages": {"final": {"director_approval": {"approved": True, "quote": ""}}}}))
os.environ["SF_GATES"] = str(gates)
ok, msg = refused(lambda: bl.guard_resolution(sc))
expect("approval with an empty quote does not count", ok, msg)
gates.write_text(json.dumps({"stages": {"final": {"director_approval": {
    "approved": True, "quote": "TEST FIXTURE ONLY", "source": "blender_test_render_gates"}}}}))
expect("recorded approval lets the guard pass", bl.guard_resolution(sc) == (3840, 2160))
os.environ.pop("SF_GATES")

ok, msg = refused(lambda: bl.set_stage("blocking_wb"))
expect("Workbench (GPU) preview refused without opt-in", ok, msg)

bpy.ops.mesh.primitive_cube_add()
cube = bpy.context.active_object
m = bpy.data.materials.new("Vol")
m.use_nodes = True
nt = m.node_tree
for n in list(nt.nodes):
    if n.type == "BSDF_PRINCIPLED":
        nt.nodes.remove(n)
vol = nt.nodes.new("ShaderNodeVolumePrincipled")
nt.links.new(vol.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
cube.data.materials.append(m)
bl.set_stage("blocking")
expect("clay override disabled with a volume in the scene", bpy.context.view_layer.material_override is None)

print(f"blender_test_render_gates: {len(fails)} failed")
sys.exit(1 if fails else 0)
