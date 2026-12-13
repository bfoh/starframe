"""MICAF ident 01, Direction A theatrical BLOCKING (360 f @ 24, 320x180, Cycles CPU, headless).

    export SF_GATES=productions/micaf_ident01/gates.json
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python blocking_a.py -- \
        --out stages/blocking/v02 [--frames every4|all|1,25,49] [--no-render]

Shot A (CamA, f1-180): locked opening on the mark; two strikes; push along the line to the cut's centre at the throat
(fixed orientation, so that point is the focus of expansion); through the cut's light into a corridor of blades
behind the mark; the Bridge wipes the lens.  Shot B (CamB, f181-360): pull-back on the line T1 -> lock-up camera
(sine ease on distance, T1 holds its pixel); the pieces settle (critically damped, keystone last); type f251-284;
glint; exit.  All numbers: micaf_plan.py.  Geometry and lock-up camera: micaf_scene.py (identity-checked).

Blocking deviations from the stage preset, logged in blocking_log.json:
- no clay override: in this film the light IS the subject (emissive cuts, blades, spark); clay would render black;
- Standard view transform + Fog Glow above 1.02 (as the storyboard and the identity check), not Filmic;
- transparent_max_bounces 32: the blades are additive light (transparent + emission) and overlap;
- dither 0, so the first and last frames are true black.

v02 (30 Nov 2026, after the v01 review: BLOCKING_V01_REPORT.md section 7). v01 is kept as
stages/blocking/v01/blocking_a_v01.py. Changes:
1. the join: BridgeWipe crosses the lens at constant speed and keeps moving across camera B's lens (micaf_plan.WIPE_*);
2. the corridor: blades are sheets running along the push (they converge on its focus of expansion), not lens-facing
   cards;
3. every blade is behind the mark; a black matte with a hole the size of the mark's rectangle hides them except
   through the cut, the gaps and the open keystone slot; the cut cards are additive so the light shows through them;
4. the tear: the cut cards open from the hairline over 3 frames (shape key "closed");
5. the keystone: the Bridge waits below the mark and slides up the slot's bisector into place last (f222-246);
6. weaker strike glare and faces dimmed into the crossing (micaf_plan CUT_U/L, FACE_A).
"""
import json
import math
import pathlib
import random
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import micaf_plan as P  # noqa: E402
import micaf_scene as MS  # noqa: E402
from starframe import bl  # noqa: E402

ALL = range(1, P.F_END + 1)
A_FR = range(1, P.CUT)
B_FR = range(P.CUT, P.F_END + 1)


def lvl(x):
    return max(0.0, x) ** 2.2


def mix_hex(h1, h2, t):
    a, b = MS.srgb2lin(h1), MS.srgb2lin(h2)
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def key_input(sock, f, value):
    sock.default_value = value
    sock.keyframe_insert("default_value", frame=f)


def key_visible(objs, shown_frames):
    shown = set(shown_frames)
    for o in objs:
        prev = None
        for f in ALL:
            h = f not in shown
            if h != prev:
                o.hide_render = h
                o.keyframe_insert("hide_render", frame=f)
                prev = h


# ------------------------------------------------------------------ light objects
def additive_material(name, hexcol, strength):
    """Light-blade: transparent + emission, so a blade ADDS light and never occludes (no dark stripes at low gain)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = (*MS.srgb2lin(hexcol), 1)
    e.inputs["Strength"].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tr.outputs[0], add.inputs[0])
    nt.links.new(e.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    mat["base"] = strength
    return mat


def blade_field(name, n, seed, axis, radius, y0, y1, width, length, angles, palette, strength, clear=0.04, slot=None,
                run=None, s_min=0.0):
    """Storyboard blade field (sb_build.py), additive. Colour follows depth: crimson near the mark, white-gold far.
    slot=deg: two walls either side of a dark channel along that angle (the corridor); None: a filled ring.
    run=Vector (v02): each blade is a SHEET whose long axis runs along `run` (the push), placed at a lateral offset
    from the push line and at a distance s >= s_min + length/2 along it, so every blade lies wholly behind the mark;
    its short axis lies in the slot wall (slot) or is tangential (ring), so it faces the push line."""
    rnd = random.Random(seed)
    rig = bl.link(bpy.data.objects.new(name, None))
    rig.location = axis
    bms = [bmesh.new() for _ in palette]
    th = 0.0
    for _ in range(n):
        if slot is None:
            th = rnd.uniform(0, 2 * math.pi)
            r = clear + (radius - clear) * math.sqrt(rnd.random())
            x, z = r * math.cos(th), r * math.sin(th) * 0.6
        else:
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
        if run is not None:
            if slot is None:
                cross = Vector((-math.sin(th), 0, math.cos(th)))          # tangential: faces the push line
            else:
                ja = math.radians(slot + rnd.uniform(-3, 3))
                cross = Vector((math.cos(ja), 0, math.sin(ja)))           # lies in the slot wall
            u, v = run.normalized(), cross
            c = Vector((x, 0, z)) + u * (s_min + ln / 2 + (y - y0))
        bm = bms[ci]
        vs = [bm.verts.new(c + u * su * ln / 2 + v * sv * w / 2) for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        bm.faces.new(vs)
    objs = []
    for ci, hexcol in enumerate(palette):
        me = bpy.data.meshes.new(f"{name}_{ci}")
        bms[ci].to_mesh(me)
        bms[ci].free()
        o = bl.link(bpy.data.objects.new(f"{name}_{ci}", me))
        o.parent = rig
        s = strength * (0.7 + 0.6 * ci / max(1, len(palette) - 1))
        o.data.materials.append(additive_material(f"{name}_mat{ci}", hexcol, s))
        objs.append(o)
    return rig, objs


def strip(name, start, end, width, inward, y, hexcol):
    """Hairline: unit-length quad from `start` toward `end` (world), offset `inward` m into the cut; its length is
    animated with scale.x (the object's local x runs along the edge)."""
    d = end - start
    L = d.length
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    for vx, vz in ((0, -width / 2), (1, -width / 2), (1, width / 2), (0, width / 2)):
        bm.verts.new((vx, 0, vz))
    bm.faces.new(bm.verts)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    perp = Vector((-d.z, 0, d.x)).normalized()
    o.location = start + perp * inward + Vector((0, y, 0))
    o.rotation_euler = (0, math.atan2(-d.z, d.x), 0)
    o.data.materials.append(MS.emit_material(name + "_mat", hexcol, 0.0))
    o["length"] = L
    return o


def dot(name, loc, radius, hexcol):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=radius)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    o.location = loc
    o.data.materials.append(MS.emit_material(name + "_mat", hexcol, 0.0))
    return o


def path_point(pts, u):
    """Point at arc-length fraction u along a polyline."""
    segs = [(a, b, (b - a).length) for a, b in zip(pts, pts[1:])]
    tot = sum(s[2] for s in segs)
    t = max(0.0, min(1.0, u)) * tot
    for a, b, ln in segs:
        if t <= ln:
            return a + (b - a) * (t / ln if ln else 0)
        t -= ln
    return pts[-1].copy()


def empty(name, loc):
    o = bl.add_empty(name, location=loc, size=0.02)
    return o


def matte(name, corners, y, size=(14.0, 10.0)):
    """Black, opaque plane at depth y with a hole = the mark's rectangle (corners TL, TR, BR, BL in world x/z), so the
    light behind the mark is seen only through the cut, the gaps between pieces and the open keystone slot."""
    cx = sum(c.x for c in corners) / 4
    cz = sum(c.z for c in corners) / 4
    hw, hh = size[0] / 2, size[1] / 2
    outer = [Vector((cx - hw, y, cz + hh)), Vector((cx + hw, y, cz + hh)), Vector((cx + hw, y, cz - hh)),
             Vector((cx - hw, y, cz - hh))]
    inner = [Vector((c.x, y, c.z)) for c in corners]
    bm = bmesh.new()
    vo = [bm.verts.new(p) for p in outer]
    vi = [bm.verts.new(p) for p in inner]
    for k in range(4):
        bm.faces.new([vo[k], vo[(k + 1) % 4], vi[(k + 1) % 4], vi[k]])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    o.data.materials.append(MS.emit_material(name + "_mat", "#000000", 0.0))
    return o


def add_closed_key(obj, a, b, inward):
    """Shape key "closed": every vertex of a cut card moved onto its hairline (the segment a->b, offset `inward` into
    the cut, as strip() places it). Value 1 = closed (a line), 0 = the card's full shape."""
    obj.shape_key_add(name="Basis")
    k = obj.shape_key_add(name="closed")
    d = b - a
    perp = Vector((-d.z, 0, d.x)).normalized()
    M, Mi = obj.matrix_world, obj.matrix_world.inverted()
    for i, v in enumerate(obj.data.vertices):
        p = M @ v.co
        t = max(0.0, min(1.0, (p - a).dot(d) / d.length_squared))
        q = a + d * t + perp * inward
        k.data[i].co = Mi @ Vector((q.x, p.y, q.z))
    return k


# ------------------------------------------------------------------ build
def build():
    bl.reset(fps=P.FPS, frame_start=1, frame_end=P.F_END)
    sc = bpy.context.scene
    ids = MS.build_identity()
    one, pieces = ids["one"], {o.name: o for o in ids["pieces"]}
    C, W = MS.C, MS.W
    # --- key points (world) ---
    t = (C["VA"][1] - C["T1"][1]) / (C["VR"][1] - C["T1"][1])
    x_edge = C["T1"][0] + t * (C["VR"][0] - C["T1"][0])
    PT = MS.world(((C["VA"][0] + x_edge) / 2, C["VA"][1]))           # centre of the cut at the throat's height
    ys = [p[1] for p in MS._MARK]
    MC = MS.world(((MS.XL + MS.XR) / 2, (max(ys) + min(ys)) / 2))     # mark centre
    P0 = Vector((MC.x, -MS.D, MC.z))                                   # opening camera: mark centred, lock-up size
    LOCK = Vector((0.0, -MS.D, MS.ZC))
    T1, T2 = W["T1"], W["T2"]
    AIM_B = (T1 + T2) / 2                                              # a point on the Bridge band's centre line
    nb = Vector((-(W["VR"] - T1).z, 0, (W["VR"] - T1).x)).normalized()  # band normal (up-left)
    if nb.z < 0:
        nb = -nb
    # --- materials ---
    matA = MS.brand_material("MarkA")
    one.data.materials.append(matA)
    matB = MS.brand_material("MarkB")
    for o in pieces.values():
        o.data.materials.append(matB)
    wipe = pieces["Bridge"].copy()                                     # shares mesh + material with the Bridge
    wipe.name = "BridgeWipe"
    wipe.animation_data_clear()
    bl.link(wipe)
    letters = []
    for o in ids["micaf"]:
        o.data.materials.append(MS.emit_material("Type_" + o.name, MS.MICAF_C, 0.0))
        letters.append(o)
    for o in ids["studios"]:
        o.data.materials.append(MS.emit_material("Type_" + o.name, MS.STUDIOS_C, 0.0))
        letters.append(o)
    cut_u, cut_l = ids["cuts"]
    for o in ids["cuts"]:                       # v02: additive, so the light behind the mark shows through the cut
        o.data.materials.append(additive_material(o.name + "_mat", MS.CUT_STRIKE, 0.0))
    spark = dot("Spark", T1 + Vector((0, -0.004, 0)), 0.0045, "#FFF6E8")
    hair_u = strip("HairU", T1, W["VR"], 0.008, 0.006, -0.003, MS.CUT_STRIKE)
    hair_l = strip("HairL", T2, W["B1"], 0.008, 0.006, -0.003, MS.CUT_STRIKE)
    key_u = add_closed_key(cut_u, T1, W["VR"], 0.006)
    key_l = add_closed_key(cut_l, T2, W["B1"], 0.006)
    for kb, win in ((key_u, P.TEAR_U), (key_l, P.TEAR_L)):
        for f in range(1, 70):
            kb.value = P.tear_closed(f, win)
            kb.keyframe_insert("value", frame=f)
    depth = ids["depth"]
    mte = matte("Matte", [W["TL"], W["TR"], W["BR"], W["BL"]], depth + 0.003)
    glint = dot("Glint", T1, 0.008, "#FFFFFF")
    top_mid = MS.world(((C["VL"][0] + C["VR"][0]) / 2, C["VL"][1] - 0.012), -0.003)
    path_u = [top_mid, PT + Vector((0, -0.003, 0)), (PT + (T1 - PT) * 0.85) + Vector((0, -0.003, 0))]
    bot_mid = MS.world(((C["B1"][0] + C["B2"][0]) / 2, C["B1"][1] + 0.012), -0.003)
    path_l = [T2 + (bot_mid - T2) * 0.08 + Vector((0, -0.003, 0)), bot_mid]
    d_push = (PT - P0).normalized()                                    # camera A's travel: the blades run along it
    s_min = (depth + 0.012) / d_push.y                                 # nearest blade end 1.2 cm behind the matte
    out_rig, out_objs = blade_field("BladesOut", 220, 11, PT, 0.9, 0.0, 9.0, (0.002, 0.016), (0.6, 3.0),
                                    [54, 54, 55, 56, 57, 53, 52, 44], MS.WARM, 3.2, clear=0.04, run=d_push,
                                    s_min=s_min)
    cor_rig, cor_objs = blade_field("Corridor", 300, 7, PT, 0.9, 0.0, 9.0, (0.002, 0.016), (0.6, 3.0),
                                    [54, 54, 55, 56, 57, 53, 52, 44], MS.WARM, 3.2, clear=0.05, slot=55,
                                    run=d_push, s_min=s_min)
    # --- cameras ---
    camA = MS.lockup_camera("CamA")
    camB = MS.lockup_camera("CamB")
    lam = P.cam_a_lambda(MS.D)
    posA = {f: PT + (P0 - PT) * lam[f] for f in A_FR}
    posB = {f: T1 + (LOCK - T1) * P.cam_b_g(f) for f in B_FR}
    bl.bake(camA, A_FR, lambda f: {"loc": posA[f]})
    bl.bake(camB, B_FR, lambda f: {"loc": posB[f]})
    for name, cam, f in (("A", camA, 1), ("B", camB, P.CUT)):
        m = sc.timeline_markers.new(name, frame=f)
        m.camera = cam
    sc.camera = camA
    # --- QC markers ---
    far = PT + (P0 - PT) * (-9.0 / MS.D)                               # on the push line, 9 m behind the mark
    focus = empty("Focus", far)
    bl.bake(focus, ALL, lambda f: {"loc": far if f < P.CUT else T1})
    empty("Throat", PT)
    empty("T1", T1)
    # --- shot A: faces, cuts, spark, tears ---
    sA = matA.node_tree.nodes["bsdf"].inputs["Emission Strength"]
    sB = matB.node_tree.nodes["bsdf"].inputs["Emission Strength"]
    eu = cut_u.data.materials[0].node_tree.nodes["emit"]
    el = cut_l.data.materials[0].node_tree.nodes["emit"]
    for f in ALL:
        if f < P.CUT:
            key_input(sA, f, lvl(P.keys(P.FACE_A, f)))
            key_input(eu.inputs["Strength"], f, P.keys(P.CUT_U, f))
            key_input(el.inputs["Strength"], f, P.keys(P.CUT_L, f))
            col = (*mix_hex(MS.CUT_STRIKE, "#FE8F40", P.keys(P.CUT_WARM, f)), 1)
        else:
            key_input(sB, f, lvl(P.keys(P.FACE_B, f)))
            cb = P.keys(P.CUT_B, f)
            key_input(eu.inputs["Strength"], f, cb)
            key_input(el.inputs["Strength"], f, cb)
            col = (*mix_hex(MS.CUT_STRIKE, MS.CUT_LOCK, P.keys(P.CUT_WHITE, f)), 1)
        key_input(eu.inputs["Color"], f, col)
        key_input(el.inputs["Color"], f, col)
        key_input(spark.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.SPARK, f))
        key_input(hair_u.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.HAIR_U_STR, f))
        key_input(hair_l.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.HAIR_L_STR, f))
        key_input(glint.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.GLINT_STR, f))
        go = P.keys(P.BLADE_OUT_GAIN, f)
        for o in out_objs:
            key_input(o.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, o.data.materials[0]["base"] * go)
        gc = P.keys(P.CORRIDOR_GAIN, f)
        for o in cor_objs:
            key_input(o.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, o.data.materials[0]["base"] * gc)
        ms, ss = P.letter_starts()
        for o, st in zip(letters, ms + ss):
            key_input(o.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, lvl(P.letter_level(f, st)))
    for h, lk in ((hair_u, P.HAIR_U_LEN), (hair_l, P.HAIR_L_LEN)):
        L = h["length"]
        bl.bake(h, range(1, 60), lambda f, lk=lk, L=L: {"scale": (max(1e-4, P.keys(lk, f)) * L, 1, 1)})

    def glint_at(f):
        a0, a1 = P.GLINT_U
        b0, b1 = P.GLINT_L
        if f <= a1:
            return path_point(path_u, P.smooth((f - a0) / (a1 - a0)))
        return path_point(path_l, P.smooth((f - b0) / (b1 - b0)))
    bl.bake(glint, range(285, 340), lambda f: {"loc": glint_at(f)})
    # --- the join: BridgeWipe (shot A) and the Bridge (shot B) ---
    rest = {n: o.matrix_world.copy() for n, o in pieces.items()}
    Lr = pieces["Bridge"].location.copy()
    wf0, wf1 = P.WIPE_FRAMES

    def wipe_at(f):
        cam = posA[f] if f < P.CUT else posB[f]                        # proxy rides with whichever camera is live
        return {"loc": Lr + (cam + Vector((0, P.WIPE_DIST, 0)) - AIM_B) + nb * P.wipe_offset(f)}
    bl.bake(wipe, range(wf0, wf1 + 1), wipe_at)
    # keystone axis: bisector of the two slashes (upper slash S1->T1, lower slash T2->S2), pointing up the slot
    u_key = ((W["T1"] - W["S1"]).normalized() + (W["S2"] - W["T2"]).normalized()).normalized()
    for n, o in pieces.items():
        f0, f1, off = P.SETTLE[n]
        curve = P.slide if off == "axis" else P.settle
        off = -u_key * P.KEY_D0 if off == "axis" else Vector(off)
        L0 = o.location.copy()
        bl.bake(o, B_FR, lambda f, L0=L0, off=off, f0=f0, f1=f1, c=curve: {"loc": L0 + off * c(f, f0, f1)})
    # --- visibility ---
    key_visible([one], A_FR)
    key_visible(list(pieces.values()), B_FR)
    key_visible([wipe], range(wf0, wf1 + 1))
    key_visible([spark], range(13, 61))
    key_visible([hair_u], range(13, 30))
    key_visible([hair_l], range(43, 54))
    key_visible(cor_objs, range(P.CORRIDOR_GAIN[1][0], 248))
    h0, h1 = P.CUT_HIDDEN_A
    key_visible(ids["cuts"], [f for f in ALL if not h0 <= f <= h1])
    key_visible(out_objs, range(P.BLADE_OUT_GAIN[1][0], 248))
    key_visible([glint], range(289, 335))
    key_visible(letters, range(P.TYPE_START, P.F_END + 1))
    for mat in bpy.data.materials:
        if mat.node_tree:
            MS.linear_keys(mat.node_tree)
    for o in (cut_u, cut_l):
        for fc in o.data.shape_keys.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    blade_min_y = min((o.matrix_world @ v.co).y for o in out_objs + cor_objs for v in o.data.vertices)
    return {"matte_y": depth + 0.003, "depth": depth, "blade_min_y": blade_min_y, "u_key": list(u_key),
            "d_push": list(d_push), "camA": camA, "camB": camB, "pieces": pieces, "rest": rest, "one": one, "wipe": wipe,
            "points": {"PT": list(PT), "P0": list(P0), "MC": list(MC), "LOCK": list(LOCK), "AIM_B": list(AIM_B),
                       "band_normal": list(nb)},
            "camA_y": {f: posA[f].y for f in A_FR}}


def setup_render(sc):
    st = bl.set_stage("blocking")
    bpy.context.view_layer.material_override = None
    MS.standard_view(sc, glare=True)
    sc.cycles.transparent_max_bounces = 32
    sc.render.dither_intensity = 0.0
    st["overrides"] = {"dither_intensity": "0: dither put 1/255 on 40 % of the black frames (v01 f1, f360)","material_override": "None: the light is the subject (emissive cuts, blades); clay renders black",
                       "view_transform": "Standard + Fog Glow 1.02 (brand-exact emission, as the identity check)",
                       "transparent_max_bounces": 32}
    return st


def frames_from(spec):
    if spec == "all":
        return list(ALL)
    if spec == "every4":
        extra = {13, 25, 49, 72, 103, 139, 148, 149, 150, 168, 176, 180, 181, 200, 250, 251, 283, 300, 341, 352, 360}
        return sorted(set(range(1, P.F_END + 1, 4)) | extra)
    return sorted(int(x) for x in spec.split(","))


def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    spec = a[a.index("--frames") + 1] if "--frames" in a else "every4"
    out.mkdir(parents=True, exist_ok=True)
    S = build()
    sc = bpy.context.scene
    settings = setup_render(sc)
    # ---- plan exports (deterministic QC reads these) ----
    sc.camera = S["camA"]
    bl.export_track(str(out / "track_A.json"), ["CamA", "Focus", "Throat", "T1"], frames=list(A_FR))
    sc.camera = S["camB"]
    targets = {n: [v for row in m for v in row] for n, m in S["rest"].items()}
    bl.export_track(str(out / "track_B.json"), ["CamB", "Focus", "T1", "RedPillar", "OrangePillar", "Bridge"],
                    frames=list(B_FR), extra={"targets": targets})
    bl.export_points(str(out / "points_B.npz"), ["RedPillar", "OrangePillar", "Bridge"], list(range(P.CUT, 261)))
    cut = {"track": "track_A.json", "subject": "Focus",
           "shots": [{"name": "A", "camera": "CamA", "start": 1, "end": P.CUT - 1},
                     {"name": "B", "camera": "CamB", "start": P.CUT, "end": P.F_END, "track": "track_B.json",
                      "cut_in": "break"}]}
    (out / "cutlist.json").write_text(json.dumps(cut, indent=1))
    log = {"settings": {k: v for k, v in settings.items() if isinstance(v, (int, float, str, list, tuple, bool, dict))},
           "scene": MS.summary(), "plan": P.summary(), "points": S["points"],
           "v02": {k: S[k] for k in ("matte_y", "depth", "blade_min_y", "u_key", "d_push")},
           "camA_y": {str(k): round(v, 4) for k, v in S["camA_y"].items()}, "frames": spec}
    bl.save(str(out / "blocking_a.blend"))
    if "--no-render" not in a:
        fr = frames_from(spec)
        fdir = out / "frames"
        for shot, cam, rng in (("A", S["camA"], A_FR), ("B", S["camB"], B_FR)):
            sub = [f for f in fr if f in rng]
            if not sub:
                continue
            sc.camera = cam
            r = bl.render_frames(str(fdir), sub, prefix="f", settings=log["settings"])
            shutil.move(str(fdir / "render_log.json"), str(out / f"render_log_{shot}.json"))
            log[f"render_{shot}"] = {k: r.get(k) for k in ("total_seconds", "median_s_per_frame", "stopped")}
            if r.get("stopped"):
                break
    (out / "blocking_log.json").write_text(json.dumps(log, indent=1, default=str))
    print("SF_DONE", out)


main()
