"""Blender test: mesh_integrity catches injected defects; emblem tiers keep holes
and have a designed back.

    blender36 -b --factory-startup --python-exit-code 1 --python .claude/skills/3d-modeling-materials/tests/blender_test_geometry.py
Exits 1 on the first failed expectation.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import bmesh  # noqa: E402
import bpy  # noqa: E402

import emblem_builder as EB  # noqa: E402
import mesh_integrity as MI  # noqa: E402
from starframe import bl, shapes  # noqa: E402

fails = []


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  {detail}"))
    if not cond:
        fails.append(name)


def rule_ids(obj, closed=True):
    res = MI.check(obj)
    return {r["id"]: r["passed"] for r in MI.evaluate(res, closed=closed).checks}, res


bl.reset()
# 1. bevelled welded solid passes everything
ok_obj = EB.solid("Good", [shapes.star(5, 0.5, 0.2)], 0.1, bevel_width=0.01)
r, res = rule_ids(ok_obj)
expect("bevelled star passes all rules", all(r.values()), r)

# 2. unbevelled solid fails only the highlight rule
flat = EB.solid("Flat", [shapes.star(5, 0.5, 0.2)], 0.1, bevel_width=0.0)
r, _ = rule_ids(flat)
expect("unbevelled star fails GEO-BEVEL-HIGHLIGHT", r.get("GEO-BEVEL-HIGHLIGHT") is False, r)
expect("unbevelled star is otherwise clean", all(v for k, v in r.items() if k != "GEO-BEVEL-HIGHLIGHT"), r)

# 3. duplicate vertices + an open face are caught
bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1.0)
bm.faces.ensure_lookup_table()
bm.verts.ensure_lookup_table()
bm.faces.remove(bm.faces[0])
v = bm.verts[0]
bm.verts.new(v.co)
broken = bl.mesh_obj("Broken", bm)
r, _ = rule_ids(broken)
expect("open cube fails GEO-MANIFOLD", r.get("GEO-MANIFOLD") is False, r)
expect("duplicate vertex fails GEO-DOUBLES or GEO-LOOSE", (r.get("GEO-DOUBLES") is False) or (r.get("GEO-LOOSE") is False), r)

# 4. ring emblem: tiers keep the hole and exist on the back too
root, parts = EB.emblem("Ring", shapes.ring(0.5, 0.35, 96), depth=0.06, bevel_frac=0.01,
                        tiers=((0.9, 0.02),), back_tiers=True)
names = [p.name for p in parts]
expect("back tier built", any("backtier" in n for n in names), names)
tier = next(p for p in parts if p.name.endswith("_tier1"))
dg = bpy.context.evaluated_depsgraph_get()
me = tier.evaluated_get(dg).to_mesh()
radii = [(v.co.x ** 2 + v.co.y ** 2) ** 0.5 for v in me.vertices]
# tier = ring 0.5/0.35 scaled 0.9 -> outer 0.45, hole 0.315; without the hole no vertex lies inside r 0.40
expect("ring tier keeps its hole (vertices at the hole radius)", min(radii) < 0.36, f"min radius {min(radii):.3f}")
expect("ring tier has nothing inside the hole", min(radii) > 0.28, f"min radius {min(radii):.3f}")
tier.evaluated_get(dg).to_mesh_clear()

# 5. woodwork: rafters stop at the ridge (no interpenetration), meet it within 1 cm, tone varies per board
import woodwork as WW  # noqa: E402
import mathutils  # noqa: E402

mat = WW.wood_material("WoodT")
expect("wood material has per-board tone node", any(n.type == "HUE_SAT" for n in mat.node_tree.nodes))
parts = WW.rafters("RoofT", span=4.4, rise=1.3, count=3, spacing=0.55, origin=(0, 0, 2.4), mat=mat)
ridge = next(p for p in parts if p.name.endswith("_ridge"))
bpy.context.view_layer.update()   # matrix_world of new objects is stale until the view layer updates
dg = bpy.context.evaluated_depsgraph_get()
rc = [ridge.matrix_world @ mathutils.Vector(c) for c in ridge.bound_box]
x0, x1 = min(v.x for v in rc), max(v.x for v in rc)
z0, z1 = min(v.z for v in rc), max(v.z for v in rc)
inside, gap = 0, 1e9
for p in parts:
    if p is ridge:
        continue
    me = p.evaluated_get(dg).to_mesh()
    for v in me.vertices:
        w = p.matrix_world @ v.co
        if x0 + 1e-4 < w.x < x1 - 1e-4 and z0 + 1e-4 < w.z < z1 - 1e-4:
            inside += 1
        if z0 < w.z < z1 and abs(w.x) < 0.5:
            gap = min(gap, max(x0 - w.x, w.x - x1))
    p.evaluated_get(dg).to_mesh_clear()
expect("rafters do not enter the ridge beam", inside == 0, f"{inside} rafter vertices inside the ridge")
expect("rafters sit flush on the ridge face (gap <= 3 mm)", gap <= 0.003, f"gap {gap * 1000:.1f} mm")
for p in parts:
    if p is not ridge:
        r = {c["id"]: c["passed"] for c in MI.evaluate(MI.check(p), closed=True).checks}
        if not all(v for k, v in r.items() if k != "GEO-BEVEL-HIGHLIGHT"):
            expect(f"rafter {p.name} is a clean closed solid", False, r)
            break
else:
    expect("plumb-cut rafters are clean closed solids", True)

print(f"blender_test_geometry: {len(fails)} failed")
sys.exit(1 if fails else 0)
