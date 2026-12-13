"""MICAF STUDIOS ident 01: storyboard stills, built from the traced logo (Blender 3.6, Cycles CPU, headless).

    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python sb_build.py -- \
        --out ../panels [--only A1,A2] [--samples 64]

Every panel is one still at 480x200 (2.40:1 scope). These are storyboard frames, not a gated stage:
- no animation;
- the timing lives in PLAN.md and STORYBOARD.md.

The brand geometry comes from brand/trace/micaf_full.json (TRACE-IOU 0.9988). The three animation pieces and the
two cut-light shapes are cut from the measured 16-vertex outline (within 1.5 px of the trace).

Colour: view transform Standard, so an emission of 1.0 shows the brand sRGB value as-is in the lock-up panels.
Look-dev will decide Standard vs Filmic/AgX (see PLAN.md risks).
"""
import json
import math
import os
import pathlib
import random
import sys
import time

import bpy
import bmesh
from mathutils import Vector

ROOT = pathlib.Path("/Users/ebenezerbarning/Desktop/STARFRAME")
PROD = ROOT / "productions" / "micaf_ident01"
sys.path.insert(0, str(ROOT / "lib"))
from starframe import bl  # noqa: E402

TRACE = json.load(open(PROD / "brand" / "trace" / "micaf_full.json"))
MPP = TRACE["metres_per_px"]          # metres per UPSCALED px
UP = TRACE["upscale"]
W_UP, H_UP = TRACE["image_size"]


def px(x, y):
    """Original 706x555 JPEG pixel -> logo metres (x right, z up, centred on the image centre)."""
    return ((x * UP + 0.5 - W_UP / 2) * MPP, (H_UP / 2 - (y * UP + 0.5)) * MPP)


def srgb2lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)


# ---- measured brand values (BRIEF.md) ----
RED, ORANGE = "#E62226", "#FE8F40"
RAMP = [(0.0, RED), (0.34, RED), (0.50, "#EE4A2D"), (0.66, "#F77635"), (0.82, ORANGE), (1.0, ORANGE)]
MICAF_C, STUDIOS_C = "#E92525", "#F79A59"
WARM = ["#8E0F1A", "#E62226", "#EE4A2D", "#F25F30", "#FE8F40", "#FFB35C", "#FFD08A", "#FFF0D6"]

# ---- measured outline (px), cleaned to the rectangle edges ----
L_, R_, T_, B_ = 101.0, 605.5, 15.5, 349.5
VL, VA, T1, VR = (206, T_), (328.5, 141), (248, 252.5), (491, T_)
B1, T2, B2 = (307, B_), (441, 223.5), (361, B_)
S1 = (T1[0] + (T1[0] - VA[0]) / (T1[1] - VA[1]) * (B_ - T1[1]), B_)  # upper slash extended to the bottom
S2 = (T2[0] + (T2[0] - B2[0]) / (T2[1] - B2[1]) * (T_ - T2[1]), T_)  # lower slash extended to the top
MARK = [(L_, T_), VL, VA, T1, VR, (R_, T_), (R_, B_), B2, T2, B1, (L_, B_)]
PIECES = {
    "RedPillar": [(L_, T_), VL, VA, T1, S1, (L_, B_)],
    "Bridge": [S1, T1, VR, S2, T2, B1],
    "OrangePillar": [S2, (R_, T_), (R_, B_), B2, T2],
}
CUT_UPPER = [VL, VA, T1, VR]
CUT_LOWER = [B1, T2, B2]
DEPTH = 0.06  # half-depth e is DEPTH/2; front face on y = 0


def m(poly):
    return [px(*p) for p in poly]


XMIN, XMAX = px(L_, 0)[0], px(R_, 0)[0]
ZMARK = (px(0, T_)[1] + px(0, B_)[1]) / 2
T1W = Vector((px(*T1)[0], 0, px(*T1)[1]))
# a point inside the upper slash, half way along it, used as the push-through axis
_mid = (VA[0] + T1[0]) / 2, (VA[1] + T1[1]) / 2
_cd = T1[0] + (T1[1] - _mid[1]) / (T1[1] - VR[1]) * (VR[0] - T1[0])
PSLIT = Vector((px((_mid[0] + _cd) / 2, _mid[1])[0], 0, px(0, _mid[1])[1]))
THROAT = Vector((px(*VA)[0], 0, px(*VA)[1]))  # where the V meets the slash (PLAN.md section 2)


def solid(name, polys, e, mat):
    o = bl.curve_from_polys(name, polys, extrude=e, bevel=0.0)
    o.rotation_euler = (math.pi / 2, 0, 0)
    o.location = (0, e, 0)
    bl.assign(o, mat)
    return o


# ------------------------------------------------------------------ materials
def brand_material(name, stops):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = XMIN
    mr.inputs["From Max"].default_value = XMAX
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = stops[0][0], (*srgb2lin(stops[0][1]), 1)
    els[1].position, els[1].color = stops[-1][0], (*srgb2lin(stops[-1][1]), 1)
    for pos, h in stops[1:-1]:
        el = els.new(pos)
        el.color = (*srgb2lin(h), 1)
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.name = "albedo"
    mix.inputs[1].default_value = (0, 0, 0, 1)
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    p.name = "bsdf"
    p.inputs["Roughness"].default_value = 0.38
    p.inputs["Specular"].default_value = 0.35
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(tc.outputs["Object"], sep.inputs[0])
    L(sep.outputs["X"], mr.inputs["Value"])
    L(mr.outputs["Result"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], mix.inputs[2])
    L(mix.outputs["Color"], p.inputs["Base Color"])
    L(ramp.outputs["Color"], p.inputs["Emission"])
    L(p.outputs[0], out.inputs["Surface"])
    return mat


def set_brand(mat, emit, albedo):
    nt = mat.node_tree
    nt.nodes["bsdf"].inputs["Emission Strength"].default_value = emit
    nt.nodes["albedo"].inputs["Fac"].default_value = albedo


def glow_material(name, hexcol, strength, alpha=None):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = (*srgb2lin(hexcol), 1)
    e.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    if alpha is None:
        nt.links.new(e.outputs[0], out.inputs["Surface"])
    else:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mx = nt.nodes.new("ShaderNodeMixShader")
        mx.inputs["Fac"].default_value = alpha
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(e.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs["Surface"])
        mat.blend_method = "BLEND"
    return mat


def set_glow(mat, strength=None, hexcol=None):
    e = mat.node_tree.nodes["emit"]
    if strength is not None:
        e.inputs["Strength"].default_value = strength
    if hexcol is not None:
        e.inputs["Color"].default_value = (*srgb2lin(hexcol), 1)


# ------------------------------------------------------------------ blades / sheets
def blade_field(name, n, seed, axis, radius, y0, y1, width, length, angles, palette, strength, alpha=None,
                clear=0.04, slot=None):
    """n thin emissive quads facing the camera axis (+Y), long axis at the mark's own angles.
    One object per palette colour, parented to an empty at `axis` so the whole field can be folded."""
    # Tunnel, not a lattice: blades sit in an elliptical ring around the travel axis (dark core = vanishing point),
    # and their colour follows depth: deep crimson near the camera, white-gold at the far end (the corridor gets
    # hotter towards where it leads). First test (uniform fill, 1/3 "\" blades) read as a cross-hatched net.
    rnd = random.Random(seed)
    rig = bpy.data.objects.new(name, None)
    bl.link(rig)
    rig.location = axis
    objs = []
    bms = [bmesh.new() for _ in palette]
    for _ in range(n):
        if slot is None:
            th = rnd.uniform(0, 2 * math.pi)
            r = clear + (radius - clear) * math.sqrt(rnd.random())
            x, z = r * math.cos(th), r * math.sin(th) * 0.6
        else:
            # "inside the cut": two walls of blades either side of a dark channel along the slash direction
            sa = math.radians(slot)
            us, vs_ = (math.cos(sa), math.sin(sa)), (-math.sin(sa), math.cos(sa))
            off = (clear + (radius - clear) * rnd.random() ** 1.6) * rnd.choice((-1, 1))
            along = rnd.uniform(-1.6, 1.6) * radius
            x, z = us[0] * along + vs_[0] * off, us[1] * along + vs_[1] * off
        fy = rnd.random() ** 0.8
        y = y0 + (y1 - y0) * fy
        ci = min(len(palette) - 1, max(0, int(fy * len(palette) + rnd.uniform(-0.8, 0.8))))
        ang = math.radians(rnd.choice(angles) + rnd.uniform(-3, 3))
        w = math.exp(rnd.uniform(math.log(width[0]), math.log(width[1])))
        ln = rnd.uniform(*length)
        u = Vector((math.cos(ang), 0, math.sin(ang)))
        v = Vector((-math.sin(ang), 0, math.cos(ang)))
        c = Vector((x, y, z))
        bm = bms[ci]
        vs = [bm.verts.new(c + u * su * ln / 2 + v * sv * w / 2) for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        bm.faces.new(vs)
    for ci, hexcol in enumerate(palette):
        bm = bms[ci]
        me = bpy.data.meshes.new(f"{name}_{ci}")
        bm.to_mesh(me)
        bm.free()
        o = bl.link(bpy.data.objects.new(f"{name}_{ci}", me))
        o.parent = rig
        s = strength * (0.7 + 0.6 * ci / max(1, len(palette) - 1))
        bl.assign(o, glow_material(f"{name}_mat{ci}", hexcol, s, alpha))
        objs.append(o)
    return rig, objs


# ------------------------------------------------------------------ scene
def build():
    bl.reset(fps=24, frame_start=1, frame_end=1)
    sc = bpy.context.scene
    S = {}
    S["mat_mark"] = brand_material("M_Brand", RAMP)
    S["mark"] = solid("Mark", [m(MARK)], DEPTH / 2, S["mat_mark"])
    S["pieces"] = {k: solid(k, [m(v)], DEPTH / 2, S["mat_mark"]) for k, v in PIECES.items()}
    S["mat_cut_u"] = glow_material("Cut_Upper", "#FFF4E2", 10)
    S["mat_cut_l"] = glow_material("Cut_Lower", "#FFF4E2", 10)
    S["cut_u"] = solid("CutUpper", [m(CUT_UPPER)], 0.0, S["mat_cut_u"])
    S["cut_l"] = solid("CutLower", [m(CUT_LOWER)], 0.0, S["mat_cut_l"])
    for o in (S["cut_u"], S["cut_l"]):
        o.location.y = DEPTH / 2  # mid-depth inside the cut
    # back card (Direction C): light seen through every gap
    S["mat_card"] = glow_material("BackCard", "#FFF4E2", 6)
    x0, z0 = px(L_, T_)
    x1, z1 = px(R_, B_)
    bpy.ops.mesh.primitive_plane_add(size=1, location=((x0 + x1) / 2, 0.2, (z0 + z1) / 2), rotation=(math.pi / 2, 0, 0))
    S["card"] = bpy.context.active_object
    S["card"].scale = (x1 - x0, z0 - z1, 1)
    bl.assign(S["card"], S["mat_card"])
    # type: glyphs 2,3,5,7,8 = MICAF, 1,4,6,9,10,11,12 = STUDIOS (trace order)
    S["mat_micaf"] = brand_material("M_MICAF", [(0.0, MICAF_C), (1.0, MICAF_C)])
    S["mat_studios"] = brand_material("M_STUDIOS", [(0.0, STUDIOS_C), (1.0, STUDIOS_C)])
    S["type"] = []
    for i, g in enumerate(TRACE["glyphs"]):
        if i == 0:
            continue
        mat = S["mat_micaf"] if i in (2, 3, 5, 7, 8) else S["mat_studios"]
        S["type"].append(solid(f"Type{i:02d}", g["polys"], 0.006, mat))
    # spark at T1 (the focal point: the light lands where the eye must end)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0045, location=(T1W.x, -0.004, T1W.z))
    S["spark"] = bpy.context.active_object
    S["mat_spark"] = glow_material("Spark", "#FFF6E8", 60)
    bl.assign(S["spark"], S["mat_spark"])
    # Direction A corridor: blades at the mark's own angles (45 deg and ~55 deg "/" plus the -46 deg "\")
    S["blades"], S["blade_objs"] = blade_field(
        "Blades", 300, 7, (PSLIT.x, 0, PSLIT.z), 0.9, 0.12, 9.0, (0.002, 0.016), (0.6, 3.0),
        [54, 54, 55, 56, 57, 53, 52, 44], WARM, 3.2, clear=0.05, slot=55)
    # Direction B: broad translucent sheets at 45 deg in the gradient's own hues
    S["sheets"], S["sheet_objs"] = blade_field(
        "Sheets", 176, 11, (0.0, 0, ZMARK), 1.6, 0.12, 8.0, (0.06, 0.32), (1.0, 3.2),
        [45, 45, 45, 44], WARM[:6], 1.6, alpha=0.32, clear=0.06)
    # wipe blade for the hidden join (A7)
    S["mat_wipe"] = glow_material("Wipe", "#FFD08A", 9)
    bpy.ops.mesh.primitive_plane_add(size=1, rotation=(math.pi / 2, 0, 0))
    S["wipe"] = bpy.context.active_object
    bl.assign(S["wipe"], S["mat_wipe"])
    # ground and world for Direction C
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, px(0, B_)[1]))
    S["ground"] = bpy.context.active_object
    bl.assign(S["ground"], bl.principled("Ground", base=(0.012, 0.008, 0.007), roughness=0.22))
    S["fill"] = bl.area_light("Fill", 0, (0, -3, 2.5), target=(0, 0, ZMARK), size=4, color=(1, 0.95, 0.9))
    S["rim"] = bl.area_light("Rim", 0, (0.6, 3.5, 2.2), target=(0, 0, ZMARK), size=3, color=(1, 0.72, 0.45))
    S["key"] = bl.area_light("Key", 0, (-3.5, -1.5, 0.4), target=(0, 0, ZMARK), size=2, color=(1, 0.8, 0.6))
    S["cam"] = bl.add_camera("Cam", 50, (0, -10, 0), (0, 0, 0))
    S["cam"].data.clip_start = 0.005
    # render settings: storyboard stills at 480x200, Cycles CPU
    settings = bl.set_stage("lookdev", res=(480, 200), samples=64)
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.use_nodes = True
    nt = sc.node_tree
    nt.nodes.clear()
    rl = nt.nodes.new("CompositorNodeRLayers")
    gl = nt.nodes.new("CompositorNodeGlare")
    gl.glare_type, gl.quality, gl.threshold, gl.size, gl.mix = "FOG_GLOW", "HIGH", 1.02, 8, 0.0
    co = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
    nt.links.new(gl.outputs["Image"], co.inputs["Image"])
    S["settings"] = settings
    return S


# ------------------------------------------------------------------ cameras
def lockup_cam(lens=135.0, mark_only=False, scale=1.0):
    """Frontal lock-up camera.

    Full lock-up (mark + type): the lock-up is 62 % of the picture height, so the mark is ~26 % of the frame width.
    Mark only: the mark is 38 % of the picture height, as the measured N at rest.
    """
    if mark_only:
        h_pic = (px(0, T_)[1] - px(0, B_)[1]) / 0.38
        cz = ZMARK
    else:
        h_pic = (px(0, T_)[1] - px(0, 513)[1]) / 0.62
        cz = (px(0, T_)[1] + px(0, 513)[1]) / 2
    fw = h_pic * 2.4 / scale
    d = fw * lens / 36.0
    return dict(loc=(0.0, -d, cz), tgt=(0.0, 0.0, cz), lens=lens)


# ------------------------------------------------------------------ panel states
BASE = dict(objs="mark", face_emit=0.0, albedo=1.0, cut_u=0.0, cut_l=0.0, cut_col="#FFF4E2", spark=0.0,
            blades=None, blade_scale=(1, 1, 1), blade_keep=8, blade_only=None, blade_gain=1.0, sheets=None, sheet_keep=6,
            type=False, type_emit=1.0, card=0.0, card_col="#FFF4E2", ground=False, world="#000000",
            fill=0.0, rim=0.0, key=0.0, offsets=None, thick=1.0, wipe=None, pieces_visible=None)

LK = lockup_cam()
LKM = lockup_cam(85, mark_only=True)

PANELS = [
    # ---------------- Direction A, theatrical 15.0 s
    dict(id="A1", dir="A", t="0.50 s", f="f13", beat="Void. A spark ignites at the upper slash tip, where the eye must end",
         cam=LK, spark=40),
    dict(id="A2", dir="A", t="1.40 s", f="f34", beat="STRIKE ONE (hit 1 @ f25): the upper cut tears open as light; its spill rims the red mass",
         cam=dict(loc=(-1.1, -6.6, -0.55), tgt=(0, 0, ZMARK), lens=85), cut_u=14, fill=6, spark=8),
    dict(id="A3", dir="A", t="2.40 s", f="f58", beat="STRIKE TWO (hit 2 @ f49): the lower slash ignites; the faces begin to fill behind the rims",
         cam=dict(loc=(-0.8, -6.7, -0.4), tgt=(0, 0, ZMARK), lens=85), cut_u=10, cut_l=14, fill=8, face_emit=0.22,
         albedo=0.7),
    dict(id="A4", dir="A", t="3.60 s", f="f87", beat="Readable: the whole M lit (faces ≥ 50 % by f72, plan C-3); slow push 9 %/s toward the throat",
         cam=dict(loc=(0, -6.2, ZMARK), tgt=(0, 0, ZMARK), lens=85), face_emit=0.6, albedo=0.3, cut_u=6, cut_l=6,
         fill=4),
    dict(id="A5", dir="A", t="5.20 s", f="f125", beat="Push accelerates to ×3.5 on the throat; the cut's light reaches out toward the lens as blades (C-1)",
         cam=dict(loc=(THROAT.x, -1.30, THROAT.z), tgt=(THROAT.x, 0, THROAT.z), lens=50),
         face_emit=0.75, albedo=0.25, cut_u=10, cut_l=6, fill=3, blades="A", blade_scale=(0.3, -0.1, 0.3),
         blade_gain=0.9),
    dict(id="A6", dir="A", t="6.40 s", f="f154", beat="Inside the cut: a corridor of warm light-blades (the stories) at the mark's own angles",
         cam=dict(loc=(PSLIT.x, 1.6, PSLIT.z), tgt=(PSLIT.x + 0.05, 9, PSLIT.z + 0.1), lens=24), blades="A",
         objs="none"),
    dict(id="A7", dir="A", t="7.45 s", f="f179", beat="Hidden join (plan C-5): the BRIDGE crosses the lens, dark brand colour, no flash; cut at f180|181",
         cam=dict(loc=(PSLIT.x, 3.0, PSLIT.z), tgt=(PSLIT.x, 9, PSLIT.z), lens=24), blades="A", objs="pieces",
         pieces_visible=("Bridge",), offsets={"Bridge": "WIPE"}, face_emit=0.55, albedo=0.3, blade_gain=0.7, fill=0),
    dict(id="A7b", dir="A", t="7.45 s", f="f179", beat="Alternative join (D-17): one bright blade crosses the lens instead",
         cam=dict(loc=(PSLIT.x, 3.0, PSLIT.z), tgt=(PSLIT.x, 9, PSLIT.z), lens=24), blades="A", objs="none",
         wipe=dict(y=3.09, w=0.05, ang=54), blade_gain=0.7),
    dict(id="A8", dir="A", t="8.80 s", f="f211", beat="Pull-back pivoting on the slash tip: blades fold back into the faces",
         cam=dict(loc=(T1W.x * 0.4, -1.55, T1W.z + 0.02), tgt=(T1W.x * 0.55, 0, T1W.z), lens=40), face_emit=0.55,
         albedo=0.5, cut_u=4, cut_l=4, blades="A", blade_scale=(0.42, 0.06, 0.42), blade_keep=8, blade_gain=0.55,
         fill=3),
    dict(id="A9", dir="A", t="10.40 s", f="f250", beat="Lands (RESOLVE @ f250): exact front lock-up; white cuts are light, the gradient exact",
         cam=LK, face_emit=1.0, albedo=0.0, cut_u=1.0, cut_l=1.0, cut_col="#FFFFFF"),
    dict(id="A10", dir="A", t="12.80 s", f="f307", beat="MICAF from f251, STUDIOS joins at its 3rd letter, complete f283 (C-4); hold 2.42 s with one glint",
         cam=LK, face_emit=1.0, albedo=0.0, cut_u=1.0, cut_l=1.0, cut_col="#FFFFFF", type=True),
    dict(id="A11", dir="A", t="14.60 s", f="f350", beat="Exit: faces and type go first, the cuts last, to black",
         cam=LK, face_emit=0.12, albedo=0.0, cut_u=1.4, cut_l=1.4, cut_col="#FFE6C4", type=True, type_emit=0.1),
    # ---------------- Direction A, sting 4.5 s (S3 and S4 re-use A5 / A6)
    dict(id="S1", dir="S", t="0.38 s", f="f9", beat="Black f1–2; both cuts strike (hit f3, hit f8) and the M is there: mark-first",
         cam=LKM, face_emit=1.0, albedo=0.0, cut_u=7, cut_l=7),
    dict(id="S2", dir="S", t="1.20 s", f="f29", beat="Readable, slow push (≈ 9 %/s); the cuts settle to white",
         cam=lockup_cam(85, mark_only=True, scale=1.1), face_emit=1.0, albedo=0.0, cut_u=1.6, cut_l=1.6),
    dict(id="S5", dir="S", t="4.00 s", f="f96", beat="The light recedes into the cut and ends as the spark it began as; the film begins",
         cam=dict(loc=(PSLIT.x, 1.0, PSLIT.z), tgt=(PSLIT.x + 0.05, 9, PSLIT.z + 0.1), lens=24), blades="A",
         blade_only=[7], blade_gain=0.9, objs="none"),
    # ---------------- Direction B, the gradient opens
    dict(id="B1", dir="B", t="0.25 s", f="f6", beat="The flat M arrives piece by piece: red pillar, then the bridge slides in",
         cam=LKM, objs="pieces", pieces_visible=("RedPillar", "Bridge"), offsets={"Bridge": (-0.05, 0, -0.05)},
         face_emit=1.0, albedo=0.0),
    dict(id="B2", dir="B", t="1.00 s", f="f24", beat="Readable flat mark on black; cuts stay dark",
         cam=LKM, objs="pieces", face_emit=1.0, albedo=0.0),
    dict(id="B3", dir="B", t="2.30 s", f="f55", beat="Accelerating push into the bridge, where red turns orange",
         cam=dict(loc=(0.02, -0.26, ZMARK + 0.02), tgt=(0.02, 0, ZMARK + 0.02), lens=35), objs="pieces",
         face_emit=1.0, albedo=0.0),
    dict(id="B4", dir="B", t="2.90 s", f="f70", beat="The gradient opens into broad translucent sheets at 45°, its own hues",
         cam=dict(loc=(0.0, 1.2, ZMARK), tgt=(0.1, 9, ZMARK + 0.2), lens=24), sheets="B", objs="none"),
    dict(id="B5", dir="B", t="3.80 s", f="f91", beat="Sheets thin out to black (sting) or pull back to the lock-up (theatrical)",
         cam=dict(loc=(0.0, 2.6, ZMARK), tgt=(0.1, 9, ZMARK + 0.2), lens=24), sheets="B", sheet_keep=2, objs="none"),
    dict(id="B6", dir="B", t="end", f="hold", beat="Lock-up on black: flat M and type; the cuts are simply dark",
         cam=LK, objs="pieces", face_emit=1.0, albedo=0.0, type=True),
    # ---------------- Direction C, the bridge slides home
    dict(id="C1", dir="C", t="1.50 s", f="f36", beat="A dark haze world; three monoliths apart, seen low and three-quarter",
         cam=dict(loc=(-0.95, -2.5, px(0, B_)[1] + 0.05), tgt=(0.08, 0, ZMARK + 0.22), lens=30), objs="pieces",
         offsets={"RedPillar": (-0.42, 0, 0), "OrangePillar": (0.42, 0, 0), "Bridge": (-0.26, 0, -0.26)},
         thick=4.0, ground=True, world="#060302", rim=900, key=160, face_emit=0.0, albedo=0.8),
    dict(id="C2", dir="C", t="4.00 s", f="f96", beat="The pillars close in; the Bridge rises out of the floor up its own diagonal, like a keystone",
         cam=dict(loc=(-1.6, -2.6, px(0, B_)[1] + 0.12), tgt=(0.05, 0, ZMARK + 0.12), lens=28), objs="pieces",
         offsets={"RedPillar": (-0.22, 0, 0), "OrangePillar": (0.22, 0, 0), "Bridge": (-0.12, 0, -0.12)},
         thick=4.0, ground=True, world="#060302", rim=900, key=50, card=2.5, albedo=0.8),
    dict(id="C3", dir="C", t="6.50 s", f="f156", beat="Near contact: light blazes through every narrowing gap",
         cam=dict(loc=(-1.1, -2.4, px(0, B_)[1] + 0.2), tgt=(0.0, 0, ZMARK + 0.05), lens=35), objs="pieces",
         offsets={"RedPillar": (-0.035, 0, 0), "OrangePillar": (0.035, 0, 0), "Bridge": (-0.025, 0, -0.025)},
         thick=4.0, ground=True, world="#060302", rim=600, key=30, card=9, albedo=0.8),
    dict(id="C4", dir="C", t="8.00 s", f="f192", beat="Seated: seams vanish, only the true cuts keep the light; arc toward frontal",
         cam=dict(loc=(-0.7, -2.6, px(0, B_)[1] + 0.25), tgt=(0.0, 0, ZMARK), lens=50), objs="pieces",
         thick=4.0, ground=True, world="#060302", rim=500, key=20, card=6, albedo=0.8, face_emit=0.1),
    dict(id="C5", dir="C", t="10.40 s", f="f250", beat="Frontal lock-up: the faces rise to the exact gradient, the cuts to white",
         cam=LK, objs="pieces", thick=4.0, face_emit=1.0, albedo=0.0, card=1.0, card_col="#FFFFFF"),
    dict(id="C6", dir="C", t="12.80 s", f="f307", beat="Type lands; hold; exit",
         cam=LK, objs="pieces", thick=4.0, face_emit=1.0, albedo=0.0, card=1.0, card_col="#FFFFFF", type=True),
]


def apply(S, P):
    p = dict(BASE)
    p.update(P)
    sc = bpy.context.scene
    showmark = p["objs"] == "mark"
    showpieces = p["objs"] == "pieces"
    S["mark"].hide_render = not showmark
    for k, o in S["pieces"].items():
        vis = showpieces and (p["pieces_visible"] is None or k in p["pieces_visible"])
        o.hide_render = not vis
        off = (p["offsets"] or {}).get(k, (0, 0, 0))
        if off == "WIPE":  # put the Bridge's centre 9 cm in front of the camera, on the travel axis
            c = Vector((sum(q[0] for q in m(PIECES[k])) / 6, 0, sum(q[1] for q in m(PIECES[k])) / 6))
            # shifted along the band's normal so its upper-left edge is mid-crossing (a fully covered frame says nothing)
            off = (PSLIT.x - c.x + 0.02 + 0.06, p["cam"]["loc"][1] + 0.09 - DEPTH / 2, PSLIT.z - c.z - 0.06)
        o.location = (off[0], DEPTH / 2 * p["thick"] + off[1], off[2])
        o.scale = (1, 1, p["thick"])  # curve local z is the depth axis
    S["mark"].location = (0, DEPTH / 2, 0)
    set_brand(S["mat_mark"], p["face_emit"], p["albedo"])
    for mat in (S["mat_micaf"], S["mat_studios"]):
        set_brand(mat, p["type_emit"], 0.0)
    for o in S["type"]:
        o.hide_render = not p["type"]
    set_glow(S["mat_cut_u"], p["cut_u"], p["cut_col"])
    set_glow(S["mat_cut_l"], p["cut_l"], p["cut_col"])
    S["cut_u"].hide_render = p["cut_u"] <= 0 or not (showmark)
    S["cut_l"].hide_render = p["cut_l"] <= 0 or not (showmark)
    S["card"].hide_render = p["card"] <= 0
    set_glow(S["mat_card"], p["card"], p["card_col"])
    S["card"].location.y = DEPTH * p["thick"] + 0.02
    S["spark"].hide_render = p["spark"] <= 0
    set_glow(S["mat_spark"], p["spark"])
    S["blades"].scale = p["blade_scale"]
    for i, o in enumerate(S["blade_objs"]):
        o.hide_render = p["blades"] is None or i >= p["blade_keep"] or (p["blade_only"] is not None and i not in p["blade_only"])
        base = o.active_material.get("base", None)
        if base is None:
            o.active_material["base"] = o.active_material.node_tree.nodes["emit"].inputs["Strength"].default_value
        set_glow(o.active_material, o.active_material["base"] * p["blade_gain"])
    for i, o in enumerate(S["sheet_objs"]):
        o.hide_render = p["sheets"] is None or i >= p["sheet_keep"]
    S["wipe"].hide_render = p["wipe"] is None
    if p["wipe"]:
        w = p["wipe"]
        S["wipe"].location = (PSLIT.x + 0.004, w["y"], PSLIT.z)
        S["wipe"].rotation_euler = (math.pi / 2, math.radians(-w["ang"]), 0)
        S["wipe"].scale = (0.6, w["w"], 1)
    S["ground"].hide_render = not p["ground"]
    bl.world(color=srgb2lin(p["world"]))
    S["fill"].data.energy = p["fill"]
    S["rim"].data.energy = p["rim"]
    S["key"].data.energy = p["key"]
    cam = S["cam"]
    cam.location = p["cam"]["loc"]
    cam.data.lens = p["cam"]["lens"]
    bpy.context.view_layer.update()
    bl.look_at(cam, p["cam"]["tgt"])
    sc.camera = cam


def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    out.mkdir(parents=True, exist_ok=True)
    S = build()
    if "--samples" in a:
        bpy.context.scene.cycles.samples = int(a[a.index("--samples") + 1])
    log = {"settings": {k: v for k, v in S["settings"].items() if isinstance(v, (int, float, str, list, tuple, bool))},
           "view_transform": "Standard", "panels": []}
    for P in PANELS:
        if only and P["id"] not in only:
            continue
        apply(S, P)
        bl.guard_resolution()
        bpy.context.scene.render.filepath = str(out / f"{P['id']}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        dt = round(time.time() - t, 2)
        print(f"SF_PANEL {P['id']} {dt}s", flush=True)
        log["panels"].append({k: P[k] for k in ("id", "dir", "t", "f", "beat")} | {"seconds": dt})
    old = out / "panels.json"
    if only and old.exists():
        prev = {q["id"]: q for q in json.load(open(old))["panels"]}
        prev.update({q["id"]: q for q in log["panels"]})
        order = [q["id"] for q in PANELS]
        log["panels"] = [prev[i] for i in order if i in prev]
    with open(out / "panels.json", "w") as fh:
        json.dump(log, fh, indent=1)
    bl.save(str(out.parent / "scenes" / "storyboard_scene.blend"))


if __name__ == "__main__":  # importable by sb_c_full.py (4 Dec 2026) without rendering the original board
    main()
