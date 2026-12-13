"""OFFICIAL TIPSY TV, Pilot 001, PROOF 05 (Visual Art Direction Gate): six look-dev keyframes, Cycles CPU stills.

Geometry is Proof 04's (same C2 letters, same homothety about the hero centre C, cone bodies, plane PI, W5v2
chamber), rebuilt by tipsy_proof04/scripts/p04_scene.py from layouts/W6 (W5v2 + human-scale stairs). This script
adds what Proof 04 did not have: materials, motivated light, aerial perspective and six designed cameras.

    blender36 -b --factory-startup --python-exit-code 1 --python p05_keyframes.py -- \
        --out DIR [--res 960x540] [--samples 96] [--shots K1,K2,...] [--look lit|id|clay] [--opt key=value ...]

Light (one rig for every keyframe, so the six frames are one place):
  red    low sun from the front-left  : the portal's red edge (off-frame), rakes every left-facing surface
  gold   low sun from the front-right : the portal's gold edge (off-frame), rakes every right-facing surface
  key    high soft warm-white sun from behind the hero viewpoint (the portal's opening): letter fronts read white
  sky    dim deep-navy dome (brand background), slightly lighter at the horizon
Aerial perspective: mist pass mixed toward the navy sky colour in the compositor (depth cue only; no glow, no bloom).
look=id renders flat emission ID colours (fronts R=40(i+1)) for the silhouette check of the hero keyframe.
"""
import argparse
import json
import math
import os
import pathlib
import sys
import time
import types

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_proof02" / "scripts"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_proof04" / "scripts"))

import bpy  # noqa: E402
import mathutils  # noqa: E402

import p04_scene as P4  # noqa: E402
from starframe import bl  # noqa: E402

PROD = HERE.parents[1]
NAMES = ["T", "I", "P", "S", "Y"]


def srgb(c):
    return tuple(P4.srgb_to_lin(x) for x in c)


# ------------------------------------------------------------------ cameras (metres, world frame of the layout)
# C = (0, -152, -12). Letter fronts: T y 0, P 53.2, Y 106.4, I 167.2, S 228 (bases on PI, z_PI = 0.0789 y).
# Each shot: loc, target, lens, optional shift_x/shift_y, roll.
SHOTS = {}


def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--res", default="960x540")
    ap.add_argument("--samples", type=int, default=96)
    ap.add_argument("--shots", default="K1,K2,K3,K4,K5,K6")
    ap.add_argument("--look", default="lit")
    ap.add_argument("--opt", action="append", default=[])
    a = ap.parse_args(bl.args_after_dashes())
    a.opts = dict(kv.split("=", 1) for kv in a.opt)
    return a


def node_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    return m, nt, out


def letter_material(o):
    """Honed silver-white (dielectric) with a fine vertical brushed grain. Metallic silver was rejected on paper:
    a front face seen head-on mirrors what is behind the camera (dark) and would read grey at the hero (studio
    lesson 'flat polished gold facing the lens mirrors all or nothing'). The grain (0.1 m wide, ~6 m long streaks)
    is invisible at the hero distance and gives the close views a material scale; the edges are crisp arrises
    (layout bevel 0.008 H) instead of Proof 04's soft 0.03 H round-over, which read as a toy."""
    m, nt, out = node_mat("Letter_honed_silver_white")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Specular"].default_value = 0.42
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (9.0, 9.0, 0.16)          # streaks along z: brushed vertically
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    grain = nt.nodes.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 1.0
    grain.inputs["Detail"].default_value = 6
    nt.links.new(mp.outputs["Vector"], grain.inputs["Vector"])
    big = nt.nodes.new("ShaderNodeTexNoise")
    big.inputs["Scale"].default_value = 0.03
    big.inputs["Detail"].default_value = 3
    nt.links.new(tc.outputs["Object"], big.inputs["Vector"])
    rr = nt.nodes.new("ShaderNodeMapRange")
    rr.inputs["To Min"].default_value = float(o.get("letter_rough_min", 0.30))
    rr.inputs["To Max"].default_value = float(o.get("letter_rough_max", 0.50))
    nt.links.new(grain.outputs["Fac"], rr.inputs["Value"])
    nt.links.new(rr.outputs["Result"], b.inputs["Roughness"])
    vv = nt.nodes.new("ShaderNodeMapRange")                       # value: +-3 % grain, +-4 % drift
    vv.inputs["To Min"].default_value = 0.97
    vv.inputs["To Max"].default_value = 1.03
    nt.links.new(grain.outputs["Fac"], vv.inputs["Value"])
    vb = nt.nodes.new("ShaderNodeMapRange")
    vb.inputs["To Min"].default_value = 0.96
    vb.inputs["To Max"].default_value = 1.04
    nt.links.new(big.outputs["Fac"], vb.inputs["Value"])
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    nt.links.new(vv.outputs["Result"], mul.inputs[0]); nt.links.new(vb.outputs["Result"], mul.inputs[1])
    col = nt.nodes.new("ShaderNodeMixRGB"); col.blend_type = "MULTIPLY"; col.inputs["Fac"].default_value = 1.0
    col.inputs["Color1"].default_value = (*srgb(tuple(float(x) for x in o.get("letter_srgb", "0.93,0.925,0.90").split(","))), 1)
    nt.links.new(mul.outputs[0], col.inputs["Color2"])
    colsock = col.outputs["Color"]
    if o.get("panels", "1") == "1":
        # construction joints on the BODIES only (sides, tops, back): courses 1.43 m, panels 4.3 m (the I-stem
        # module). The front faces (normal exactly -y) stay clean, so the wordmark at the hero is untouched.
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        ns = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(geo.outputs["Normal"], ns.inputs["Vector"])

        def line(sock, period, width):
            d = nt.nodes.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = period
            nt.links.new(sock, d.inputs[0])
            f = nt.nodes.new("ShaderNodeMath"); f.operation = "FRACT"
            nt.links.new(d.outputs[0], f.inputs[0])
            lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = width / period
            nt.links.new(f.outputs[0], lt.inputs[0])
            return lt.outputs[0]

        def mx(a_, b_):
            n_ = nt.nodes.new("ShaderNodeMath"); n_.operation = "MAXIMUM"
            nt.links.new(a_, n_.inputs[0]); nt.links.new(b_, n_.inputs[1])
            return n_.outputs[0]
        side = mx(line(sep.outputs["Z"], 1.4333, 0.035), line(sep.outputs["Y"], 4.3, 0.045))
        top = mx(line(sep.outputs["X"], 1.4333, 0.035), line(sep.outputs["Y"], 4.3, 0.045))
        az = nt.nodes.new("ShaderNodeMath"); az.operation = "ABSOLUTE"
        nt.links.new(ns.outputs["Z"], az.inputs[0])
        ist = nt.nodes.new("ShaderNodeMath"); ist.operation = "GREATER_THAN"; ist.inputs[1].default_value = 0.7
        nt.links.new(az.outputs[0], ist.inputs[0])
        pick = nt.nodes.new("ShaderNodeMixRGB")
        nt.links.new(ist.outputs[0], pick.inputs["Fac"])
        nt.links.new(side, pick.inputs["Color1"]); nt.links.new(top, pick.inputs["Color2"])
        notfront = nt.nodes.new("ShaderNodeMath"); notfront.operation = "GREATER_THAN"; notfront.inputs[1].default_value = -0.985
        nt.links.new(ns.outputs["Y"], notfront.inputs[0])
        msk = nt.nodes.new("ShaderNodeMath"); msk.operation = "MULTIPLY"
        nt.links.new(pick.outputs["Color"], msk.inputs[0]); nt.links.new(notfront.outputs[0], msk.inputs[1])
        amt = nt.nodes.new("ShaderNodeMath"); amt.operation = "MULTIPLY"; amt.inputs[1].default_value = float(o.get("panel_dark", 0.3))
        nt.links.new(msk.outputs[0], amt.inputs[0])
        dk = nt.nodes.new("ShaderNodeMixRGB")
        dk.inputs["Color2"].default_value = (0.0, 0.0, 0.0, 1)
        nt.links.new(amt.outputs[0], dk.inputs["Fac"])
        nt.links.new(colsock, dk.inputs["Color1"])
        colsock = dk.outputs["Color"]
    nt.links.new(colsock, b.inputs["Base Color"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def stone_material(name, base_srgb, joints=True, course=1.4333, joint=2.15, o=None, tread_gain=1.0, spec=0.22):
    """Dark navy-graphite stone. Scale comes from geometry (steps) and from fine joints: courses every 1.43 m
    (a third of the 4.3 m I-stem module) on vertical faces, a 2.15 m paving grid on horizontal faces."""
    m, nt, out = node_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Roughness"].default_value = 0.7
    b.inputs["Specular"].default_value = spec
    tc = nt.nodes.new("ShaderNodeTexCoord")
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])
    # large-scale tonal drift (weathering), +-18 %
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.02
    nz.inputs["Detail"].default_value = 4
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    drift = nt.nodes.new("ShaderNodeMapRange")
    drift.inputs["To Min"].default_value = 0.82
    drift.inputs["To Max"].default_value = 1.18
    nt.links.new(nz.outputs["Fac"], drift.inputs["Value"])
    base = nt.nodes.new("ShaderNodeMixRGB")
    base.blend_type = "MULTIPLY"
    base.inputs["Fac"].default_value = 1.0
    base.inputs["Color1"].default_value = (*srgb(base_srgb), 1)
    nt.links.new(drift.outputs["Result"], base.inputs["Color2"])
    col = base.outputs["Color"]
    if joints:
        def frac_line(val_socket, period, width):
            d = nt.nodes.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = period
            nt.links.new(val_socket, d.inputs[0])
            f = nt.nodes.new("ShaderNodeMath"); f.operation = "FRACT"
            nt.links.new(d.outputs[0], f.inputs[0])
            lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = width / period
            nt.links.new(f.outputs[0], lt.inputs[0])
            return lt.outputs[0]
        zl = frac_line(sep.outputs["Z"], course, 0.05)
        xy = nt.nodes.new("ShaderNodeMath"); xy.operation = "ADD"
        nt.links.new(sep.outputs["X"], xy.inputs[0]); nt.links.new(sep.outputs["Y"], xy.inputs[1])
        vl = frac_line(xy.outputs[0], course * 3.0, 0.05)
        xl = frac_line(sep.outputs["X"], joint, 0.04)
        yl = frac_line(sep.outputs["Y"], joint, 0.04)
        vert = nt.nodes.new("ShaderNodeMath"); vert.operation = "MAXIMUM"
        nt.links.new(zl, vert.inputs[0]); nt.links.new(vl, vert.inputs[1])
        hor = nt.nodes.new("ShaderNodeMath"); hor.operation = "MAXIMUM"
        nt.links.new(xl, hor.inputs[0]); nt.links.new(yl, hor.inputs[1])
        # horizontal-ish face?  |n.z| > 0.7
        nsep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(geo.outputs["Normal"], nsep.inputs["Vector"])
        az = nt.nodes.new("ShaderNodeMath"); az.operation = "ABSOLUTE"
        nt.links.new(nsep.outputs["Z"], az.inputs[0])
        ish = nt.nodes.new("ShaderNodeMath"); ish.operation = "GREATER_THAN"; ish.inputs[1].default_value = 0.7
        nt.links.new(az.outputs[0], ish.inputs[0])
        sel = nt.nodes.new("ShaderNodeMixRGB")
        nt.links.new(ish.outputs[0], sel.inputs["Fac"])
        nt.links.new(vert.outputs[0], sel.inputs["Color1"])
        nt.links.new(hor.outputs[0], sel.inputs["Color2"])
        dark = nt.nodes.new("ShaderNodeMixRGB")
        dark.inputs["Color2"].default_value = (0.0, 0.0, 0.0, 1)
        fac = nt.nodes.new("ShaderNodeMath"); fac.operation = "MULTIPLY"; fac.inputs[1].default_value = 0.38
        nt.links.new(sel.outputs["Color"], fac.inputs[0])
        nt.links.new(fac.outputs[0], dark.inputs["Fac"])
        nt.links.new(col, dark.inputs["Color1"])
        col = dark.outputs["Color"]
    if tread_gain != 1.0:
        # worn treads lighter than risers: up-facing faces x tread_gain, so a stair reads as steps, not a wall
        gs = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(geo.outputs["Normal"], gs.inputs["Vector"])
        up = nt.nodes.new("ShaderNodeMath"); up.operation = "GREATER_THAN"; up.inputs[1].default_value = 0.7
        nt.links.new(gs.outputs["Z"], up.inputs[0])
        g = nt.nodes.new("ShaderNodeMapRange")
        g.inputs["To Min"].default_value = 1.0
        g.inputs["To Max"].default_value = tread_gain
        nt.links.new(up.outputs[0], g.inputs["Value"])
        tm = nt.nodes.new("ShaderNodeMixRGB"); tm.blend_type = "MULTIPLY"; tm.inputs["Fac"].default_value = 1.0
        nt.links.new(col, tm.inputs["Color1"])
        cc = nt.nodes.new("ShaderNodeCombineXYZ")
        for k_ in ("X", "Y", "Z"):
            nt.links.new(g.outputs["Result"], cc.inputs[k_])
        nt.links.new(cc.outputs["Vector"], tm.inputs["Color2"])
        col = tm.outputs["Color"]
    nt.links.new(col, b.inputs["Base Color"])
    # fine roughness breakup
    nz2 = nt.nodes.new("ShaderNodeTexNoise")
    nz2.inputs["Scale"].default_value = 1.5
    nt.links.new(tc.outputs["Object"], nz2.inputs["Vector"])
    rr = nt.nodes.new("ShaderNodeMapRange")
    rr.inputs["To Min"].default_value = 0.6
    rr.inputs["To Max"].default_value = 0.85
    nt.links.new(nz2.outputs["Fac"], rr.inputs["Value"])
    nt.links.new(rr.outputs["Result"], b.inputs["Roughness"])
    # micro edge softening so step nosings and the lip catch a line of light (Cycles bevel, 2 cm)
    if o is None or o.get("bevel", "1") == "1":
        bv = nt.nodes.new("ShaderNodeBevel")
        bv.samples = 4
        bv.inputs["Radius"].default_value = 0.03
        nt.links.new(bv.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def emission_id(name, rgb255):
    m, nt, out = node_mat(name)
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*(c / 255.0 for c in rgb255), 1)
    e.inputs["Strength"].default_value = 1.0
    nt.links.new(e.outputs["Emission"], out.inputs["Surface"])
    return m


def sun(name, from_dir, color, strength, angle_deg):
    d = mathutils.Vector(from_dir).normalized()
    ld = bpy.data.lights.new(name, "SUN")
    ld.energy = strength
    ld.color = color
    ld.angle = math.radians(angle_deg)
    ob = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(ob)
    # a sun shines along its local -Z: point -Z at -d
    ob.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    return ob


def world_navy(o):
    w = bpy.data.worlds.new("NavyDome")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    zen = srgb((0.020, 0.030, 0.080))       # deep navy overhead
    hor = srgb((0.055, 0.070, 0.150))       # brand navy, a touch lighter at the horizon
    cr.elements[0].position, cr.elements[0].color = 0.0, (*hor, 1)
    cr.elements[1].position, cr.elements[1].color = 0.55, (*zen, 1)
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = float(o.get("sky", 1.0))
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    return hor


def compositor_haze(haze_rgb_lin, amount, start, depth, falloff="QUADRATIC"):
    sc = bpy.context.scene
    sc.view_layers[0].use_pass_mist = True
    mist = sc.world.mist_settings
    mist.start, mist.depth, mist.falloff = start, depth, falloff
    sc.use_nodes = True
    nt = sc.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl = nt.nodes.new("CompositorNodeRLayers")
    mul = nt.nodes.new("CompositorNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = amount
    nt.links.new(rl.outputs["Mist"], mul.inputs[0])
    mix = nt.nodes.new("CompositorNodeMixRGB")
    mix.inputs[2].default_value = (*haze_rgb_lin, 1)
    nt.links.new(mul.outputs[0], mix.inputs["Fac"])
    nt.links.new(rl.outputs["Image"], mix.inputs[1])
    comp = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(mix.outputs["Image"], comp.inputs["Image"])


def add_nosing(lay):
    """Sculpted lip: a 0.25 m projecting nosing, 0.12 m thick, flush with the forecourt top, so the occluding edge
    has a shadow line under it and reads as a stone ledge, not a cut. From C it sits at tan -0.114 (frame bottom at
    the 40 mm hero is -0.108), so the hero frame is unchanged."""
    fc = lay["env_info"]["forecourt"]
    y, z = fc["lip_y"], fc["lip_z"]
    hw = 42.0
    corners = []
    for x in (-hw, hw):
        for yy in (y - 0.25, y + 0.6):
            for zz in (z - 0.12, z):
                corners.append((x, yy, zz))
    return P4.box_from_corners("LipNosing", corners)


def add_nosings(lay):
    """4 cm projecting nosing on every step (ascent and back stair): a thin shadow line under each tread edge, so a
    stair seen from below reads as stacked steps instead of one grey wall (Proof 04 A3 critic, f80-120)."""
    made = []
    for sd in lay["env"]:
        if sd["role"] not in ("stair", "backstair"):
            continue
        xs = [c[0] for c in sd["corners"]]; ys = [c[1] for c in sd["corners"]]; zs = [c[2] for c in sd["corners"]]
        x0, x1, y0, y1, zt = min(xs), max(xs), min(ys), max(ys), max(zs)
        corners = [(x, y, z) for x in (x0, x1) for y in (y0 - 0.04, min(y1, y0 + 0.3)) for z in (zt - 0.035, zt - 0.0005)]
        made.append(P4.box_from_corners("Nosing_" + sd["name"], corners))
    return made


def add_seams(lay, strength):
    """The portal's red (left) and gold (right) edges brought into the chamber as two thin luminous seams just under
    the inner top edge of the first two wall tiers. Seen from the hero they are lines converging toward the word;
    their light pools red on the left half of the stair and forecourt, gold on the right (as the frame's edges
    reflect in the selected logo). Emissive geometry only: no bloom, no glare."""
    red = srgb((0.91, 0.133, 0.212))     # brand working swatch #E82236
    gold = srgb((0.906, 0.686, 0.333))   # brand working swatch #E7AF55
    mats = {}
    for side, col in ((-1, red), (1, gold)):
        m, nt, out = node_mat("Seam_" + ("red" if side < 0 else "gold"))
        e = nt.nodes.new("ShaderNodeEmission")
        e.inputs["Color"].default_value = (*col, 1)
        e.inputs["Strength"].default_value = strength
        nt.links.new(e.outputs["Emission"], out.inputs["Surface"])
        mats[side] = m
    for t in lay["env_info"]["walls"][:2]:
        x_in = t["x"][0]
        y0, y1 = t["y"]
        z = t["z_top"]
        for side in (-1, 1):
            xa, xb = sorted((side * (x_in - 0.12), side * x_in))
            corners = [(x, y, zz) for x in (xa, xb) for y in (y0, y1 - 0.5) for zz in (z - 0.9, z - 0.55)]
            ob = P4.box_from_corners(f"Seam_{'L' if side < 0 else 'R'}{t['tier']}", corners)
            bl.assign(ob, mats[side])


def main():
    a = parse()
    o = a.opts
    SHOTS.update(json.load(open(o.get("cams", str(PROD / "camera" / "keyframes.json")))))
    layout = o.get("layout", str(PROD / "layouts" / "W6c" / "layout.json"))
    lay = json.load(open(layout))
    P4.build(types.SimpleNamespace(opts={"layout": layout, "look": "wb_id" if a.look == "id" else "wb_clay", "hero": "1"}))
    sc = bpy.context.scene
    letters = [bpy.data.objects[n] for n in NAMES]
    env = [ob for ob in bpy.data.objects if ob.type == "MESH" and ob.name not in NAMES]
    nos = add_nosing(lay)
    env.append(nos)
    if o.get("nosings", "1") == "1":
        env.extend(add_nosings(lay))
    floor = bpy.data.objects.get("Floor")

    if a.look == "id":
        for m in list(bpy.data.materials):
            if m.name.startswith("ID_"):
                col = tuple(m.diffuse_color)[:3]
                m.use_nodes = True
                nt = m.node_tree
                for n in list(nt.nodes):
                    nt.nodes.remove(n)
                e = nt.nodes.new("ShaderNodeEmission")
                e.inputs["Color"].default_value = (*col, 1)
                out = nt.nodes.new("ShaderNodeOutputMaterial")
                nt.links.new(e.outputs["Emission"], out.inputs["Surface"])
        for ob in env:
            if ob.name.startswith(("Nosing_", "LipNosing")):
                bl.assign(ob, bpy.data.materials["ID_env"])
        wb = bpy.data.worlds.new("ID_black_world")      # Cycles ignores world.color when the world uses nodes
        wb.use_nodes = False
        wb.color = (0, 0, 0)
        sc.world = wb
    else:
        lm = letter_material(o)
        for L in letters:
            L.data.materials.clear(); L.data.materials.append(lm)
            for p in L.data.polygons:
                p.material_index = 0
        stone = stone_material("Stone", (0.155, 0.170, 0.215), o=o)
        stair = stone_material("StairStone", (0.14, 0.152, 0.19), joints=False, o=o, tread_gain=float(o.get("tread_gain", 2.2)))
        floorm = stone_material("ChasmFloor", (0.05, 0.06, 0.09), joints=False, o=o)
        paving = stone_material("Paving", (0.13, 0.142, 0.18), o=o, spec=float(o.get("paving_spec", 0.06)))
        for ob in env:
            role = ob.name.split("_")[0]
            if ob is floor:
                bl.assign(ob, floorm)
            elif role in ("Plaza", "Forecourt"):
                bl.assign(ob, paving)
            elif role in ("Ascent", "BackStair", "LipNosing", "Nosing"):
                bl.assign(ob, stair)
            else:
                bl.assign(ob, stone)
        hor = world_navy(o)
        k = float(o.get("light", 1.0))
        if o.get("key_mode", "C") == "C":
            # the white key is a point light AT the hero viewpoint C with constant falloff: rays from C run along the
            # letter bodies (cone construction), so no letter can shadow another letter's front and the bodies stay
            # in their own shadow; every front gets the same light whatever its depth (no 1/r^2). Motivated as the
            # light of the portal opening, i.e. the audience's side. (A sun from behind C at 15 deg put the Y body's
            # shadow on the S front: keyframes_v1 K5/K6, OBSERVED.)
            ld = bpy.data.lights.new("Key_white", "POINT")
            ld.shadow_soft_size = 0.05
            ld.energy = 1.0
            ld.color = (1.0, 0.955, 0.90)
            ld.use_nodes = True
            lnt = ld.node_tree
            em = next(n for n in lnt.nodes if n.type == "EMISSION")
            fo = lnt.nodes.new("ShaderNodeLightFalloff")
            fo.inputs["Strength"].default_value = float(o.get("key_c", 40.0)) * k * float(o.get("key", 1.0))
            lnt.links.new(fo.outputs["Constant"], em.inputs["Strength"])
            kob = bpy.data.objects.new("Key_white", ld)
            kob.location = tuple(lay["hero"]["loc"])
            bpy.context.collection.objects.link(kob)
        else:
            sun("Key_white", (float(o.get("key_x", 0.0)), -1.0, float(o.get("key_z", 0.6))), (1.0, 0.955, 0.90), 3.2 * k * float(o.get("key", 1.0)), 2.5)
        # red and gold arrive from the far left and far right, slightly from behind: they rim the sides of every
        # body and never touch a letter front (so the word stays warm white at the hero)
        sy, sz = float(o.get("side_y", 0.25)), float(o.get("side_z", 0.10))
        sun("Edge_red", (-1.0, sy, sz), (1.0, 0.03, 0.02), 1.4 * k * float(o.get("red", 1.0)), 1.2)
        sun("Edge_gold", (1.0, sy, sz), (1.0, 0.42, 0.08), 1.4 * k * float(o.get("gold", 1.0)), 1.2)
        if o.get("seams", "1") == "1":
            add_seams(lay, float(o.get("seam", 4.0)))
        compositor_haze(hor, float(o.get("haze", 0.8)), float(o.get("haze_start", 60)), float(o.get("haze_depth", 1200)), o.get("haze_falloff", "QUADRATIC"))

    w_, h_ = (int(x) for x in a.res.split("x"))
    settings = bl.set_stage("lookdev", res=(w_, h_), samples=a.samples)
    if a.look == "id":
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        sc.cycles.samples = 1
        sc.cycles.use_denoising = False
        sc.render.filter_size = 0.01
        sc.render.dither_intensity = 0.0
        sc.render.use_motion_blur = False
        sc.use_nodes = False
    else:
        sc.view_settings.exposure = float(o.get("exposure", 0.0))
        sc.render.use_motion_blur = False     # stills
    os.makedirs(a.out, exist_ok=True)
    log = {"settings": {k_: (list(v) if isinstance(v, tuple) else v) for k_, v in settings.items()},
           "look": a.look, "opts": o, "layout": layout, "shots": {}}
    for name in a.shots.split(","):
        s = SHOTS[name]
        cam = bl.add_camera("Cam_" + name, lens=s["lens"], location=tuple(s["loc"]), target=tuple(s["target"]),
                            sensor=36.0, clip_end=20000)
        cam.data.sensor_fit = "HORIZONTAL"
        cam.data.clip_start = 0.05
        cam.data.shift_x = s.get("shift_x", 0.0)
        cam.data.shift_y = s.get("shift_y", 0.0)
        if s.get("rot_deg"):      # explicit pitch/heading (hero frames): overrides target. bl.add_camera leaves the
            p_, h_d = s["rot_deg"]  # camera in QUATERNION mode, so switch to Euler first (a silent no-op otherwise)
            cam.rotation_mode = "XYZ"
            cam.rotation_euler = (math.pi / 2 + math.radians(p_), 0, -math.radians(h_d))
        elif s.get("roll_deg"):
            bl.look_at(cam, tuple(s["target"]), roll_deg=s["roll_deg"])
        sc.camera = cam
        if a.look != "id":
            # per-keyframe light state: the white 'portal opening' key rises along the journey (dim in the mystery
            # beats, full at recognition); red/gold edge light and the sky stay constant -> one place, one rig
            for ln, key in (("Key_white", "key"), ("Edge_red", "red"), ("Edge_gold", "gold")):
                L_ = bpy.data.objects[ln].data
                L_["base"] = L_.get("base", L_.energy)
                L_.energy = L_["base"] * float(s.get(key, 1.0))   # Power multiplies the node emission
            sc.view_settings.exposure = float(o.get("exposure", 0.0)) + float(s.get("exposure", 0.0))
        sc.render.filepath = os.path.join(a.out, f"{name}.png")
        bl.guard_resolution(sc)
        t = time.time()
        bpy.ops.render.render(write_still=True)
        dt = round(time.time() - t, 1)
        log["shots"][name] = {"seconds": dt, **s}
        print(f"SF_SHOT {name} {dt}s", flush=True)
    with open(os.path.join(a.out, "render_log.json"), "w") as fh:
        json.dump(log, fh, indent=1)


if __name__ == "__main__":
    main()
