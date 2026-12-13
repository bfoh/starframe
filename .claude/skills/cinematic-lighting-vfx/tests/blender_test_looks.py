"""Blender test: looks.py materials/rigs and title_comp compositing (3.6).

    blender36 -b --factory-startup --python-exit-code 1 --python .claude/skills/cinematic-lighting-vfx/tests/blender_test_looks.py

Checks (one 64x36 Cycles render at 4 spp; everything else is compositor-only
or scene inspection):
  - brushed_gold: anisotropy driven, tangent = object-space vector -> world,
    bump on Normal, Multiscatter GGX; polished_gold isotropic
  - Glare types in this Blender (FOG_GLOW present; BLOOM absent in 3.x)
  - build_comp survives bl.set_stage (use_nodes / use_compositing on, params set)
  - bevel_ring strips tangent to the ring, hidden from camera/diffuse, key brighter
  - face_glint is placed so a frontal face mirrors it at the requested point
  - face_card faces the subject with its bright end screen-left
  - practical_beam: parts follow the pivot, lens emits, density falls off
  - recomposite (no Render Layers, no Cycles): bloom off < controlled < overglow
    beside a hot dot; vignette darkens corners only; grain reproducible;
    overlay lands where asked
  - render_mask bypasses the compositor: File Output branches are not written
    by mask renders and use_compositing is restored
Exits 1 if any expectation fails.
"""
import math
import os
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import bpy  # noqa: E402
import mathutils  # noqa: E402
import numpy as np  # noqa: E402

import lighting_rigs as LR  # noqa: E402
import looks as LK  # noqa: E402
import title_comp as TC  # noqa: E402
from starframe import bl  # noqa: E402

fails = []
TMP = tempfile.mkdtemp(prefix="sf_looks_")


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  {detail}"))
    if not cond:
        fails.append(name)


def linked_from(sock):
    return sock.links[0].from_node if sock.is_linked else None


def load_png(path):
    im = bpy.data.images.load(path, check_existing=False)
    a = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], 4)[::-1]
    bpy.data.images.remove(im)
    return a


def write_exr(path, arr):
    h, w = arr.shape[:2]
    im = bpy.data.images.new("tmp_exr", w, h, alpha=True, float_buffer=True)
    px = np.ones((h, w, 4), np.float32)
    px[..., :3] = arr[..., None] if arr.ndim == 2 else arr
    im.pixels.foreach_set(px[::-1].ravel())
    im.filepath_raw = path
    im.file_format = "OPEN_EXR"
    im.save()
    bpy.data.images.remove(im)
    return path


bl.reset(frame_end=3)
sc = bpy.context.scene

# ------------------------------------------------------------ materials
m = LK.brushed_gold("BG")
p = m.node_tree.nodes["Principled BSDF"]
expect("brushed: Multiscatter GGX", p.distribution == "MULTI_GGX", p.distribution)
expect("brushed: anisotropy driven by the face mask", p.inputs["Anisotropic"].is_linked)
vt = linked_from(p.inputs["Tangent"])
expect("brushed: tangent from Vector Transform object->world",
       vt is not None and vt.type == "VECT_TRANSFORM" and vt.convert_from == "OBJECT" and vt.convert_to == "WORLD",
       vt and (vt.type, vt.convert_from, vt.convert_to))
comb = linked_from(vt.inputs[0]) if vt else None
tan = [comb.inputs[i].default_value for i in range(3)] if comb else None
expect("brushed: X grooves -> tangent across them (Y) + 0.35 along the normal",
       tan is not None and np.allclose(tan, [0.0, 1.0, 0.35], atol=1e-6), tan)
expect("brushed: bump on Normal", getattr(linked_from(p.inputs["Normal"]), "type", None) == "BUMP")
m2 = LK.brushed_gold("BG2", edge_polish=False, anisotropy=0.6)
p2 = m2.node_tree.nodes["Principled BSDF"]
expect("brushed (no edge polish): anisotropy value", abs(p2.inputs["Anisotropic"].default_value - 0.6) < 1e-6)
try:
    LK.brushed_gold("BG3", brush_axis="Z")
    expect("brushed: refuses brush_axis Z", False)
except ValueError:
    expect("brushed: refuses brush_axis Z", True)
pg = LK.polished_gold("PG").node_tree.nodes["Principled BSDF"]
expect("polished: isotropic, roughness 0.12",
       pg.inputs["Anisotropic"].default_value == 0 and abs(pg.inputs["Roughness"].default_value - 0.12) < 1e-6)

# ------------------------------------------------------------ glare types
types = [e.identifier for e in bpy.types.CompositorNodeGlare.bl_rna.properties["glare_type"].enum_items]
print("INFO glare types:", types, bpy.app.version_string)
expect("FOG_GLOW available", "FOG_GLOW" in types)
if bpy.app.version < (4, 2, 0):
    expect("no BLOOM glare type before 4.2 (TC.validate refuses it)", "BLOOM" not in types)

# ------------------------------------------------------------ rigs
target, cam = (0, 0, 1.2), (0, -4.6, 1.32)
ring = LK.bevel_ring(target, cam, 1.0, n=8, power=100, key_deg=90, key_bias=0.6)
bpy.context.view_layer.update()
t, a, u, v = LK._basis(target, cam)
ok_tan = all(abs((o.matrix_world.to_3x3() @ mathutils.Vector((1, 0, 0))).dot(o.location - t)) < 1e-4 for o in ring)
expect("bevel_ring: strips tangent to the ring", ok_tan)
expect("bevel_ring: hidden from camera and diffuse", all(not o.visible_camera and not o.visible_diffuse for o in ring))
top = max(ring, key=lambda o: o.location.z)
bot = min(ring, key=lambda o: o.location.z)
expect("bevel_ring: key (top) brighter than the opposite strip", top.data.energy > 2 * bot.data.energy,
       (top.data.energy, bot.data.energy))
aim_ok = all((o.matrix_world.to_3x3() @ mathutils.Vector((0, 0, -1))).normalized().dot((t - o.location).normalized())
             > 0.999 for o in ring)
expect("bevel_ring: every strip faces the target", aim_ok)
gl = LK.face_glint(target, cam, 1.0, at=(-0.2, 0.15), distance_k=3.0)
P = t + u * -0.2 + v * 0.15
mir = gl.location - 2 * (gl.location - t).dot(a) * a            # mirror of the light in the face plane
c_v = mathutils.Vector(cam)
dist = ((P - c_v).cross(mir - c_v)).length / (mir - c_v).length
expect("face_glint: camera, mirrored light and target point are collinear", dist < 1e-6, dist)
card = LK.face_card(target, cam, 1.0)
bpy.context.view_layer.update()
nrm = (card.matrix_world.to_3x3() @ mathutils.Vector((0, 0, 1))).normalized()
lx = (card.matrix_world.to_3x3() @ mathutils.Vector((1, 0, 0))).normalized()
expect("face_card: faces the subject", nrm.dot((t - card.location).normalized()) > 0.999)
expect("face_card: local +X (Generated X = 1, bright for 'left') is screen-left", lx.dot(u) < -0.999)
expect("face_card: reflection only", not card.visible_camera and not card.visible_diffuse)
beam = LK.practical_beam((-2, -0.5, 2.6), target, angle_deg=12, falloff_end=0.1, falloff_dist=2.0, length=6.0)
bpy.context.view_layer.update()
expect("practical_beam: parts parented to the pivot",
       all(beam[k].parent == beam["pivot"] for k in ("spot", "cone", "lens", "housing")))
axis = (beam["pivot"].matrix_world.to_3x3() @ mathutils.Vector((0, 0, -1))).normalized()
want = (mathutils.Vector(target) - mathutils.Vector((-2, -0.5, 2.6))).normalized()
expect("practical_beam: pivot aims at the target", axis.dot(want) > 0.9999, axis.dot(want))
zs = [vv.co.z for vv in beam["cone"].data.vertices]
expect("practical_beam: cone runs 6 m along local -Z from the lens", abs(min(zs) + 6.0) < 1e-3 and max(zs) <= 1e-6,
       (min(zs), max(zs)))
dn = [n for n in beam["cone"].active_material.node_tree.nodes if n.type == "MAP_RANGE"]
expect("practical_beam: density falloff node present", any(abs(n.inputs["To Max"].default_value - 0.1) < 1e-6
                                                            for n in dn))
expect("practical_beam: lens is emissive, casts no shadow",
       beam["lens"].active_material.node_tree.nodes.get("Emission") is not None and not beam["lens"].visible_shadow)

# ------------------------------------------------------------ comp vs set_stage
TC.build_comp(preset="controlled")
bl.set_stage("blocking", res=(64, 36))
g = [n for n in sc.node_tree.nodes if n.type == "GLARE"]
expect("set_stage leaves the compositor on", sc.use_nodes and sc.render.use_compositing)
expect("bloom node keeps its parameters", len(g) == 1 and g[0].glare_type == "FOG_GLOW" and
       abs(g[0].mix + 0.8) < 1e-6 and abs(g[0].threshold - 1.0) < 1e-6, [(x.glare_type, x.mix) for x in g])
try:
    TC.build_comp(params={"bloom": {"mix": 0.5}})
    expect("build_comp refuses mix > 0 (dims the picture)", False)
except ValueError:
    expect("build_comp refuses mix > 0 (dims the picture)", True)

# ------------------------------------------------------------ recomposite (no Cycles)
Wd, Hd = 160, 90
img = np.full((Hd, Wd), 0.05, np.float32)
img[40:50, 75:85] = 8.0
exr = write_exr(os.path.join(TMP, "dot.exr"), img)
ring_px = (slice(44, 46), slice(92, 96))                       # 7-11 px right of the dot
lv = {}
for name in ("off", "controlled", "overglow"):
    out = TC.recomposite(exr, os.path.join(TMP, f"r_{name}.png"), params={"vignette": {"amount": 0.0}}, preset=name,
                         allow_dimming=True)
    lv[name] = float(load_png(out)[ring_px][..., 0].mean())
print("INFO ring level off/controlled/overglow:", lv)
expect("recomposite: off < controlled < overglow beside a hot dot", lv["off"] < lv["controlled"] < lv["overglow"], lv)
flat = write_exr(os.path.join(TMP, "flat.exr"), np.full((Hd, Wd), 0.18, np.float32))
a0 = load_png(TC.recomposite(flat, os.path.join(TMP, "v0.png"), preset="off", params={"vignette": {"amount": 0.0}}))
a1 = load_png(TC.recomposite(flat, os.path.join(TMP, "v1.png"), preset="off",
                             params={"vignette": {"amount": 0.4, "start": 0.5}}))
expect("vignette: centre unchanged", abs(a1[45, 80, 0] - a0[45, 80, 0]) < 2 / 255, (a1[45, 80, 0], a0[45, 80, 0]))
expect("vignette: corners darker", a1[1, 1, 0] < a0[1, 1, 0] - 0.05, (a1[1, 1, 0], a0[1, 1, 0]))
gp = {"vignette": {"amount": 0.0}, "grain": {"amount": 0.06, "seed": 3}}
g1 = load_png(TC.recomposite(flat, os.path.join(TMP, "g1.png"), preset="off", params=gp))
g2 = load_png(TC.recomposite(flat, os.path.join(TMP, "g2.png"), preset="off", params=gp))
expect("grain: visible", float(g1[..., 0].std()) > 0.01, float(g1[..., 0].std()))
expect("grain: reproducible", np.array_equal(g1, g2))
ov = np.zeros((40, 40, 4), np.float32)
ov[10:30, 10:30] = 1.0
oim = bpy.data.images.new("ov", 40, 40, alpha=True)
oim.pixels.foreach_set(ov.ravel())
oim.filepath_raw = os.path.join(TMP, "ov.png")
oim.file_format = "PNG"
oim.save()
blackexr = write_exr(os.path.join(TMP, "black.exr"), np.zeros((Hd, Wd), np.float32))
o = load_png(TC.recomposite(blackexr, os.path.join(TMP, "ov_out.png"), preset="off",
                            params={"vignette": {"amount": 0.0},
                                    "overlay": {"path": os.path.join(TMP, "ov.png"), "x": 0.25, "y": 0.75,
                                                "scale": 0.5}}))
ys, xs = np.where(o[..., 0] > 0.5)
cx, cy = (xs.mean() / Wd, 1 - ys.mean() / Hd) if len(xs) else (None, None)
expect("overlay: lands at x 0.25, y 0.75 (from the bottom)", cx is not None and abs(cx - 0.25) < 0.05 and
       abs(cy - 0.75) < 0.05, (cx, cy))

# ------------------------------------------------------------ render_mask bypasses the compositor
bl.reset(frame_end=1)
sc = bpy.context.scene
bl.add_camera("Camera", lens=50, location=(0, -4, 0), target=(0, 0, 0))
pl = bl.plane("Card", 1.0, (0, 0, 0))
pl.rotation_euler = (math.radians(90), 0, 0)
bl.set_stage("blocking", res=(64, 36), samples=4)
outd = os.path.join(TMP, "comp")
TC.build_comp(preset="controlled", out_dir=outd, reference=True)
LR.render_mask(["Card"], os.path.join(TMP, "mask.png"))
expect("render_mask: reference branch not written by the mask render",
       not os.path.exists(os.path.join(outd, "reference")) or not os.listdir(os.path.join(outd, "reference")))
expect("render_mask: use_compositing restored", sc.render.use_compositing)
ma = load_png(os.path.join(TMP, "mask.png"))
expect("render_mask: mask has the card and a clear surround", ma[18, 32, 3] > 0.99 and ma[1, 1, 3] < 0.01,
       (ma[18, 32, 3], ma[1, 1, 3]))

print(f"SUMMARY {'FAIL' if fails else 'PASS'} failures={len(fails)} tmp={TMP}")
sys.exit(1 if fails else 0)
