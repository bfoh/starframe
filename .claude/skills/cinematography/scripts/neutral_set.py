"""Neutral test set for camera demos (Blender 3.6+, import inside Blender).

Generic shapes only, no client logo or brand material: a ground grid, a
monolith with a generic ring emblem (studs + boss for macro close-ups), rows
of depth markers at known distances so parallax is readable, and an optional
moving 'Runner' block for tracking shots.

Everything is mid/dark grey (a clay look) but uses REAL materials: the global
clay override of the blocking stage would hide the grid lines, so call
`keep_materials()` from the demo's after_stage hook.

Layout (metres; the monolith's front face looks toward -Y):
  Monolith   1.0 x 0.35 x 2.6 on a 2.0 x 1.4 x 0.15 plinth, centre (0, 0, 1.45)
  Emblem     ring r 0.24-0.32 + 8 studs + boss, centre (0, -0.175, 2.05), on the front face
  Markers    near stubs y = -6 (0.5 m), mid posts y = +5 (1.8 m), far posts y = +14 (3 m),
             far slabs y = +30 (5 m)
  Runner     0.9 x 0.6 x 0.9 block travelling along y = -4 (add_runner)
"""
import math
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bpy  # noqa: E402

from starframe import bl, shapes  # noqa: E402

MONO_CENTER = (0.0, 0.0, 1.45)
FACE_Y = -0.175
EMBLEM_CENTER = (0.0, FACE_Y, 2.05)
EMBLEM_FRONT = (0.0, FACE_Y - 0.03, 2.05)   # front of the boss: the macro focus point
RUNNER_Y = -4.0


def grid_material(name="GridGround", cell=2.0, line=0.035, base=(0.30, 0.30, 0.29), ink=(0.12, 0.12, 0.12)):
    """Ground with grid lines every `cell` metres (brick texture, offset 0)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.9
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset = 0.0
    br.squash = 1.0
    br.inputs["Scale"].default_value = 1.0 / cell
    br.inputs["Mortar Size"].default_value = line / cell
    br.inputs["Mortar Smooth"].default_value = 0.2
    br.inputs["Brick Width"].default_value = 1.0
    br.inputs["Row Height"].default_value = 1.0
    br.inputs["Bias"].default_value = 0.0
    for k in ("Color1", "Color2"):
        br.inputs[k].default_value = (*base, 1)
    br.inputs["Mortar"].default_value = (*ink, 1)
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], bsdf.inputs["Base Color"])
    return m


def build(world_strength=1.0, runner=False):
    bl.world(horizon=(0.42, 0.43, 0.45), zenith=(0.12, 0.13, 0.16), strength=world_strength)
    g = bl.plane("Ground", 400)
    bl.assign(g, grid_material())
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 3.0
    sun.angle = math.radians(3)
    so = bl.link(bpy.data.objects.new("Sun", sun))
    so.rotation_euler = (math.radians(52), 0.0, math.radians(-35))
    stone = bl.clay("Stone", 0.50, 0.6)
    dark = bl.clay("Dark", 0.30, 0.6)
    light = bl.clay("Light", 0.70, 0.5)
    plinth = bl.box("Plinth", (2.0, 1.4, 0.15), (0, 0, 0.075))
    bl.assign(plinth, dark)
    mono = bl.box("Monolith", (1.0, 0.35, 2.6), MONO_CENTER)
    bl.assign(mono, stone)
    # generic ring emblem on the front face (no brand shape): ring + 8 studs + boss
    ring = bl.to_mesh(bl.curve_from_polys("RingCurve", shapes.ring(0.32, 0.24, 96), extrude=0.012, bevel=0.004),
                      "EmblemRing")
    ring.rotation_euler = (math.radians(90), 0, 0)
    ring.location = (0.0, FACE_Y - 0.012, EMBLEM_CENTER[2])
    bl.assign(ring, light)
    for i in range(8):
        a = 2 * math.pi * i / 8 + math.pi / 8
        st = bl.cylinder(f"Stud{i}", 0.018, 0.02, (0.28 * math.cos(a), FACE_Y - 0.03, EMBLEM_CENTER[2] + 0.28 * math.sin(a)),
                         segments=16)
        st.rotation_euler = (math.radians(90), 0, 0)
        bl.assign(st, dark)
    boss = bl.cylinder("EmblemBoss", 0.07, 0.03, (0.0, FACE_Y - 0.015, EMBLEM_CENTER[2]), segments=32)
    boss.rotation_euler = (math.radians(90), 0, 0)
    bl.assign(boss, light)
    for k, (w, h) in enumerate(((0.10, 0.012), (0.012, 0.10))):  # raised cross on the boss
        # depths differ so the bars' faces are never coplanar (a shared front face
        # rendered as a black square where they overlap: spot render, 20 Nov 2026)
        bar = bl.box(f"BossBar{k}", (w, 0.006 + 0.002 * k, h), (0.0, FACE_Y - 0.033 - 0.001 * k, EMBLEM_CENTER[2]))
        bl.assign(bar, dark)
    # depth markers: layers at known distances
    for i, x in enumerate(range(-12, 13, 3)):
        bl.assign(bl.cylinder(f"NearStub{i:02d}", 0.10, 0.5, (x + 0.5, -6.0, 0.25), segments=12), light)
    for i, x in enumerate(range(-15, 16, 3)):
        bl.assign(bl.cylinder(f"MidPost{i:02d}", 0.12, 1.8, (x, 5.0, 0.9), segments=12), light)
    for i, x in enumerate(range(-28, 29, 4)):
        bl.assign(bl.cylinder(f"FarPost{i:02d}", 0.20, 3.0, (x, 14.0, 1.5), segments=12), stone)
    for i, x in enumerate(range(-48, 49, 8)):
        bl.assign(bl.box(f"FarSlab{i:02d}", (3.0, 0.5, 5.0), (x, 30.0, 2.5)), dark)
    out = {"monolith": mono, "boss": boss}
    if runner:
        out["runner"] = add_runner()
    return out


def add_runner(location=(-9.0, RUNNER_Y, 0.45)):
    r = bl.box("Runner", (0.9, 0.6, 0.9), location)
    bl.assign(r, bl.clay("RunnerClay", 0.62, 0.5))
    nose = bl.box("RunnerNose", (0.12, 0.4, 0.4), (0.51, 0.0, 0.1))  # marks the front: direction reads in clay
    nose.parent = r
    bl.assign(nose, bl.clay("RunnerNose", 0.22, 0.5))
    return r


def keep_materials(args=None):
    """after_stage hook: disable the blocking clay override (grid must show)."""
    bpy.context.view_layer.material_override = None


def marker_names(layer):
    pre = {"near": "NearStub", "mid": "MidPost", "far": "FarPost", "slab": "FarSlab"}[layer]
    return sorted(o.name for o in bpy.data.objects if o.name.startswith(pre))
