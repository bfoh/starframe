"""MICAF ident 01, Direction A theatrical BLOCKING (360 f @ 24, 320x180, Cycles CPU, headless).

    export SF_GATES=productions/micaf_ident01/gates.json
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python blocking_a.py -- \
        --out stages/blocking/v03 [--frames every4|all|1,25,49] [--no-render]

v03 (30 Nov 2026): back to the Netflix reference, in MICAF form (stages/blocking/v03/V03_DESIGN.md). The Director:
"note that the second is deviating from the netflix reference. let v3 return to the reference with much improvements"
after "Yes, build v03" (the v02 report's P1-P9).
Shot A (CamA, f1-180): locked opening; two strikes 7 f apart (P7); push along the line to the CENTROID of the notch (P2,
fixed orientation, so that point is the focus of expansion); the M shreds into strands of its own colours while its
faces dissolve (no hard hide, P1); through the notch into a wall-to-wall field of slanted bars (lens-facing, the M's
own angles, red near -> gold far); the bars go out one by one until one white-gold bar is left.
Join f180|181: a cut on that bar. It is a scaled copy (about each camera) of shot B's first frame of the Bridge light,
so it lands on the same pixels.
Shot B (CamB, f181-360): pull-back on the line T1 -> lock-up camera (minimum-jerk on distance, T1 holds its pixel); the
bar widens into the Bridge made of light; beams converge along the slash angle to form the pillars, which fill from
light to their gradient; the Bridge turns to its gradient LAST and its light goes out on the seat frame (seal, P5);
type f251-284; glint; exit: faces and type first, then the cut closes back into its hairline, the hairline runs back
into T1 and a last spark goes out (P9). All numbers: micaf_plan.py. Geometry and lock-up camera: micaf_scene.py.

Blocking deviations from the stage preset, logged in blocking_log.json:
- no clay override: in this film the light IS the subject (emissive cuts, bars, strands); clay would render black;
- Standard view transform + Fog Glow above 1.02 (as the storyboard and the identity check), not Filmic;
- transparent_max_bounces 32: the bars are additive light (transparent + emission) and overlap;
- dither 0, so the first and last frames are true black.
v01 and v02 are kept as stages/blocking/v01/blocking_a_v01.py and stages/blocking/v02/blocking_a_v02.py.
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


def lin_col(c):
    return MS.srgb2lin(c) if isinstance(c, str) else tuple(c)


def ramp_lin(u):
    """The brand gradient (MS.RAMP) at u in 0..1, linear light."""
    st = MS.RAMP
    u = max(0.0, min(1.0, u))
    for (p0, h0), (p1, h1) in zip(st, st[1:]):
        if u <= p1:
            return mix_hex(h0, h1, (u - p0) / (p1 - p0) if p1 > p0 else 0.0)
    return MS.srgb2lin(st[-1][1])


def window_material(name, col, strength, r_in, r_out, gain=None):
    """Additive light whose strength = strength * gain(f) * clamp((f - t0) / r_in) * clamp((t1 - f) / r_out), with t0,
    t1 read per face from the UV map "tw" (u = t0, v = t1). One material serves many strips that each switch at their
    own frame (the shred spreads, the bars go out one by one, each beam arrives and fades). gain: (frame, value) keys or
    None (1). The frame number is a Value node keyed f1 = 1 .. f360 = 360 (linear)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    uvn = nt.nodes.new("ShaderNodeUVMap")
    uvn.uv_map = "tw"
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    fr = nt.nodes.new("ShaderNodeValue")
    fr.name = "frame"
    for f in (1, P.F_END):
        fr.outputs[0].default_value = float(f)
        fr.outputs[0].keyframe_insert("default_value", frame=f)
    gn = nt.nodes.new("ShaderNodeValue")
    gn.name = "gain"
    gn.outputs[0].default_value = 1.0

    def m(op, a, b, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        n.use_clamp = clamp
        for i, x in enumerate((a, b)):
            if isinstance(x, (int, float)):
                n.inputs[i].default_value = float(x)
            else:
                nt.links.new(x, n.inputs[i])
        return n.outputs[0]
    nt.links.new(uvn.outputs["UV"], sep.inputs[0])
    a = m("DIVIDE", m("SUBTRACT", fr.outputs[0], sep.outputs["X"]), r_in, True)
    b = m("DIVIDE", m("SUBTRACT", sep.outputs["Y"], fr.outputs[0]), r_out, True)
    s = m("MULTIPLY", m("MULTIPLY", m("MULTIPLY", a, b), gn.outputs[0]), strength)
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = (*lin_col(col), 1)
    nt.links.new(s, e.inputs["Strength"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tr.outputs[0], add.inputs[0])
    nt.links.new(e.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    if gain:
        for f in ALL:
            gn.outputs[0].default_value = P.keys(gain, f)
            gn.outputs[0].keyframe_insert("default_value", frame=f)
    mat["base"] = strength
    return mat


def add_sweep(mat, target, axis, soft, lit_behind):
    """Multiply the socket `target` by a soft mask along `axis` (world position . axis compared with the keyed Value
    node "thr"): lit_behind=True shows the surface where position < thr (the gradient behind the sweep), False where
    position > thr (the light ahead of it). Returns the Value node "lvl" output that replaces the old keyed input."""
    nt = mat.node_tree
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    dot_ = nt.nodes.new("ShaderNodeVectorMath")
    dot_.operation = "DOT_PRODUCT"
    dot_.inputs[1].default_value = tuple(axis)
    nt.links.new(geo.outputs["Position"], dot_.inputs[0])
    thr = nt.nodes.new("ShaderNodeValue")
    thr.name = "thr"
    lv = nt.nodes.new("ShaderNodeValue")
    lv.name = "lvl"
    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    if lit_behind:
        nt.links.new(thr.outputs[0], sub.inputs[0])
        nt.links.new(dot_.outputs["Value"], sub.inputs[1])
    else:
        nt.links.new(dot_.outputs["Value"], sub.inputs[0])
        nt.links.new(thr.outputs[0], sub.inputs[1])
    div = nt.nodes.new("ShaderNodeMath")
    div.operation = "DIVIDE"
    div.inputs[1].default_value = soft
    nt.links.new(sub.outputs[0], div.inputs[0])
    half = nt.nodes.new("ShaderNodeMath")          # +0.5 then clamp: the two masks of one sweep sum to exactly 1
    half.operation = "ADD"                         # (sparse proof: two masks clamped at 0 left a dark seam)
    half.use_clamp = True
    half.inputs[1].default_value = 0.5
    nt.links.new(div.outputs[0], half.inputs[0])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(half.outputs[0], mul.inputs[0])
    nt.links.new(lv.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], target)
    return thr.outputs[0], lv.outputs[0]


def quads_object(name, quads, tws, mat):
    """One mesh of flat quads (4 world points each); every face carries its (t0, t1) in the UV map "tw"."""
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("tw")
    for q, tw in zip(quads, tws):
        f = bm.faces.new([bm.verts.new(p) for p in q])
        for lp in f.loops:
            lp[uv].uv = tw
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    o.data.materials.append(mat)
    return o


def quad(c, ang, length, width):
    """Lens-facing quad (x-z plane) centred on c, long axis at `ang` (radians from +x toward +z)."""
    u = Vector((math.cos(ang), 0, math.sin(ang)))
    v = Vector((-math.sin(ang), 0, math.cos(ang)))
    return [c + u * su * length / 2 + v * sv * width / 2 for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def inside(poly, x, z):
    """Point in polygon (x-z), even-odd rule."""
    c = False
    for (x1, z1), (x2, z2) in zip(poly, poly[1:] + poly[:1]):
        if (z1 > z) != (z2 > z) and x < x1 + (z - z1) * (x2 - x1) / (z2 - z1):
            c = not c
    return c


def poly_centroid(pts):
    a = cx = cz = 0.0
    for (x0, z0), (x1, z1) in zip(pts, pts[1:] + pts[:1]):
        k = x0 * z1 - x1 * z0
        a += k
        cx += (x0 + x1) * k
        cz += (z0 + z1) * k
    return cx / (3 * a), cz / (3 * a)


def seg_dist(px, pz, ax, az, bx, bz):
    dx, dz = bx - ax, bz - az
    t = max(0.0, min(1.0, ((px - ax) * dx + (pz - az) * dz) / (dx * dx + dz * dz)))
    return math.hypot(px - ax - t * dx, pz - az - t * dz)


SLASH = [44, 45, 46, 53, 54, 55, 56, 57]     # the M's own angles (deg): V edges / cut edges 43-45, slashes 53.6-56.4


def shred_field(poly, n, seed, uofx):
    """Beat 5: strands of the M's own colours lying ON its faces (1.5-4 mm in front), every corner inside the outline,
    at the M's angles; each starts at its own frame in SHRED_T0. Returns (objects, share of corners inside)."""
    rnd = random.Random(seed)
    xs, zs = [p[0] for p in poly], [p[1] for p in poly]
    groups = {}
    made = tries = 0
    while made < n and tries < n * 200:
        tries += 1
        x, z = rnd.uniform(min(xs), max(xs)), rnd.uniform(min(zs), max(zs))
        ang = math.radians(rnd.choice(SLASH) + rnd.uniform(-2, 2))
        ln = math.exp(rnd.uniform(math.log(0.04), math.log(0.22)))
        w = math.exp(rnd.uniform(math.log(0.004), math.log(0.016)))
        q = quad(Vector((x, -0.0015 - rnd.uniform(0, 0.0025), z)), ang, ln, w)
        if not all(inside(poly, p.x, p.z) for p in q):
            continue
        ci = min(7, int(uofx(x) * 8))
        groups.setdefault(ci, ([], []))
        groups[ci][0].append(q)
        groups[ci][1].append((rnd.uniform(*P.SHRED_T0), 1e4))
        made += 1
    objs, corners, ins = [], 0, 0
    for ci, (qs, tws) in sorted(groups.items()):
        mat = window_material(f"Shred_mat{ci}", ramp_lin((ci + 0.5) / 8), 2.0, 4.0, 1.0, P.SHRED)
        objs.append(quads_object(f"Shred_{ci}", qs, tws, mat))
        for q in qs:
            corners += 4
            ins += sum(inside(poly, p.x, p.z) for p in q)
    return objs, ins / max(1, corners)


BAR_PAL = MS.WARM                              # crimson, #E62226, vermilion, ..., #FE8F40, amber, gold, white-gold
BAR_STR = [1.6, 1.6, 1.5, 1.4, 1.3, 1.1, 0.95, 0.85]     # lighter colours dimmer, so overlaps do not clip to white


def bar_field(n, seed, aim, d_push, y0, y1, clear):
    """Beats 6-7: lens-facing bars at the M's angles at depths y0..y1 behind the mark, spread about the push axis
    (wider with depth, so the field is wall-to-wall), never nearer than `clear` to the axis (no bar floods the lens),
    coloured by depth (red near -> gold far); each goes out at its own frame in BAR_THIN."""
    rnd = random.Random(seed)
    groups = {}
    for _ in range(n):
        y = y0 + (y1 - y0) * rnd.random() ** 1.4
        ax = aim + d_push * (y / d_push.y)
        X, Z = 0.2 + 0.4 * y, 0.12 + 0.28 * y
        ang = math.radians(rnd.choice(SLASH) + rnd.uniform(-3, 3))
        ln = math.exp(rnd.uniform(math.log(0.3), math.log(1.8)))
        w = math.exp(rnd.uniform(math.log(0.003), math.log(0.045)))
        for _t in range(200):
            x, z = ax.x + rnd.uniform(-X, X), ax.z + rnd.uniform(-Z, Z)
            ux, uz = math.cos(ang) * ln / 2, math.sin(ang) * ln / 2
            if seg_dist(ax.x, ax.z, x - ux, z - uz, x + ux, z + uz) - w / 2 >= clear:
                break
        fy = (y - y0) / 5.0
        ci = max(0, min(7, int(fy * 8 + rnd.uniform(-0.8, 0.8))))
        groups.setdefault(ci, ([], []))
        groups[ci][0].append(quad(Vector((x, y, z)), ang, ln, w))
        groups[ci][1].append((0.0, rnd.uniform(*P.BAR_THIN)))
    objs = []
    for ci, (qs, tws) in sorted(groups.items()):
        mat = window_material(f"Bar_mat{ci}", BAR_PAL[ci], BAR_STR[ci], 1.0, P.BAR_FADE, P.BAR_GAIN)
        objs.append(quads_object(f"Bar_{ci}", qs, tws, mat))
    return objs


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
    ys = [p[1] for p in MS._MARK]
    MC = MS.world(((MS.XL + MS.XR) / 2, (max(ys) + min(ys)) / 2))     # mark centre
    P0 = Vector((MC.x, -MS.D, MC.z))                                   # opening camera: mark centred, lock-up size
    LOCK = Vector((0.0, -MS.D, MS.ZC))
    T1, T2 = W["T1"], W["T2"]
    notch = [(W[k].x, W[k].z) for k in MS.CUTS["CutUpper"]]
    ax_, az_ = poly_centroid(notch)
    AIM = Vector((ax_, 0.0, az_))                                      # P2: the push aims at the notch's centroid
    AIM_B = (T1 + T2) / 2                                              # a point on the Bridge band's centre line
    mark_poly = [(W2.x, W2.z) for W2 in (MS.world(p) for p in MS._MARK)]

    def uofx(x):                                                       # brand gradient coordinate of a world x
        return (x + MS.CX_M - MS.XL) / MS.MARK_W_M
    # keystone axis: bisector of the two slashes (upper slash S1->T1, lower slash T2->S2), pointing up the slot
    u_key = ((W["T1"] - W["S1"]).normalized() + (W["S2"] - W["T2"]).normalized()).normalized()
    nb = Vector((-u_key.z, 0, u_key.x))
    # --- materials ---
    matA = MS.brand_material("MarkA")
    one.data.materials.append(matA)
    matP = {}
    for n, o in pieces.items():
        matP[n] = MS.brand_material("MarkB_" + n)                       # v03: each piece fills on its own clock
        o.data.materials.append(matP[n])
    letters = []
    for o in ids["micaf"]:
        o.data.materials.append(MS.emit_material("Type_" + o.name, MS.MICAF_C, 0.0))
        letters.append(o)
    for o in ids["studios"]:
        o.data.materials.append(MS.emit_material("Type_" + o.name, MS.STUDIOS_C, 0.0))
        letters.append(o)
    cut_u, cut_l = ids["cuts"]
    for o in ids["cuts"]:                       # additive, so the light behind the mark shows through the cut
        o.data.materials.append(additive_material(o.name + "_mat", MS.CUT_STRIKE, 0.0))
    spark = dot("Spark", T1 + Vector((0, -0.004, 0)), 0.0045, "#FFF6E8")
    hair_u = strip("HairU", T1, W["VR"], 0.008, 0.006, -0.003, MS.CUT_STRIKE)
    hair_l = strip("HairL", T2, W["B1"], 0.008, 0.006, -0.003, MS.CUT_STRIKE)
    key_u = add_closed_key(cut_u, T1, W["VR"], 0.006)
    key_l = add_closed_key(cut_l, T2, W["B1"], 0.006)
    for kb, win in ((key_u, P.TEAR_U), (key_l, P.TEAR_L)):
        for f in ALL:
            kb.value = max(P.tear_closed(f, win), P.cut_closed(f))       # the tear opens it; P9: the exit closes it
            kb.keyframe_insert("value", frame=f)
    depth = ids["depth"]
    mte = matte("Matte", [W["TL"], W["TR"], W["BR"], W["BL"]], depth + 0.003)
    glint = dot("Glint", T1, 0.008, "#FFFFFF")
    t_ = (C["VA"][1] - C["T1"][1]) / (C["VR"][1] - C["T1"][1])
    x_edge = C["T1"][0] + t_ * (C["VR"][0] - C["T1"][0])
    PT = MS.world(((C["VA"][0] + x_edge) / 2, C["VA"][1]))           # the throat (v02's aim), for the glint path
    top_mid = MS.world(((C["VL"][0] + C["VR"][0]) / 2, C["VL"][1] - 0.012), -0.003)
    path_u = [top_mid, PT + Vector((0, -0.003, 0)), (PT + (T1 - PT) * 0.85) + Vector((0, -0.003, 0))]
    bot_mid = MS.world(((C["B1"][0] + C["B2"][0]) / 2, C["B1"][1] + 0.012), -0.003)
    path_l = [T2 + (bot_mid - T2) * 0.08 + Vector((0, -0.003, 0)), bot_mid]
    # --- shot A light: the shred (beat 5) and the bar field (beats 6-7) ---
    d_push = (AIM - P0).normalized()                                   # camera A's travel
    shred_objs, shred_in = shred_field(mark_poly, 340, 5, uofx)
    bar_objs = bar_field(420, 13, AIM, d_push, depth + 0.012, 7.0, 0.07)
    # --- cameras ---
    camA = MS.lockup_camera("CamA")
    camB = MS.lockup_camera("CamB")
    lam = P.cam_a_lambda(MS.D)
    posA = {f: AIM + (P0 - AIM) * lam[f] for f in A_FR}
    posB = {f: T1 + (LOCK - T1) * P.cam_b_g(f) for f in B_FR}
    bl.bake(camA, A_FR, lambda f: {"loc": posA[f]})
    bl.bake(camB, B_FR, lambda f: {"loc": posB[f]})
    for name, cam, f in (("A", camA, 1), ("B", camB, P.CUT)):
        m = sc.timeline_markers.new(name, frame=f)
        m.camera = cam
    sc.camera = camA
    # --- the Bridge made of light (shot B) and the last bar (shot A) ---
    bpoly = [C[k] for k in MS.PIECES["Bridge"]]
    blight = MS._flat("BridgeLight", bpoly, y=-0.003)
    blight.data.materials.append(additive_material("BridgeLight_mat", P.BRIDGE_C, 0.0))
    blight.shape_key_add(name="Basis")
    kthin = blight.shape_key_add(name="thin")
    thin_pts = []
    for i, v in enumerate(blight.data.vertices):
        w = (v.co - AIM_B).dot(nb)
        kthin.data[i].co = v.co - nb * w * (1 - P.THIN_K)
        thin_pts.append(kthin.data[i].co.copy())
    for f in range(P.CUT - 1, P.BRIDGE_THIN[1] + 3):
        kthin.value = P.thin(f)
        kthin.keyframe_insert("value", frame=f)
    cA, cB = posA[P.CUT - 1], posB[P.CUT]
    kk = P.LAST_BAR_D / (thin_pts[0].y - cB.y)                         # homothety about each camera: same pixels
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("tw")
    bv = [bm.verts.new(cA + (p - cB) * kk) for p in thin_pts]
    for poly in blight.data.polygons:
        fc = bm.faces.new([bv[i] for i in poly.vertices])
        for lp in fc.loops:
            lp[uv].uv = (P.LAST_BAR_T0, 1e4)
    me = bpy.data.meshes.new("LastBar")
    bm.to_mesh(me)
    bm.free()
    last_bar = bl.link(bpy.data.objects.new("LastBar", me))
    last_bar.data.materials.append(window_material("LastBar_mat", P.BRIDGE_C, P.keys(P.BRIDGE_LIGHT, P.CUT), 6.0, 1.0))
    # --- sweeps: each piece shows its gradient behind a front moving along u_key (pillars trail their beams; the
    # keystone rises last and pushes its light out of the top)
    srange, lvl_p = {}, {}
    for n in pieces:
        sb = [MS.world(C[k]).dot(u_key) for k in MS.PIECES[n]]
        sd, soft = P.SWEEP_DIR[n], P.SWEEP_SOFT[n]
        srange[n] = (min(sb), max(sb))
        a0, a1 = (min(sb) - soft, max(sb) + soft) if sd > 0 else (max(sb) + soft, min(sb) - soft)
        thr_p, lvl_p[n] = add_sweep(matP[n], matP[n].node_tree.nodes["bsdf"].inputs["Emission Strength"], u_key, soft,
                                    sd > 0)
        socks = [thr_p]
        if n == "Bridge":
            thr_l, lvl_l = add_sweep(blight.data.materials[0],
                                     blight.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], u_key, soft,
                                     False)
            socks.append(thr_l)
        for f in B_FR:
            for sk in socks:
                key_input(sk, f, a0 + (a1 - a0) * P.sweep(f, n))
    # --- beams converging on the pillars (beat 8) ---
    beams, beam_log = [], []
    for piece, (n, (l0, l1), sgn) in P.BEAMS.items():
        poly = [(W[k].x, W[k].z) for k in MS.PIECES[piece]]
        rnd = random.Random(23 if piece == "RedPillar" else 29)
        xs, zs = [p[0] for p in poly], [p[1] for p in poly]
        mats = {}
        for i in range(n):
            for _t in range(500):
                x, z = rnd.uniform(min(xs), max(xs)), rnd.uniform(min(zs), max(zs))
                ang = math.radians(rnd.choice([53, 54, 55, 56, 57]) + rnd.uniform(-1.5, 1.5))
                ln = math.exp(rnd.uniform(math.log(0.05), math.log(0.16)))
                wd = math.exp(rnd.uniform(math.log(0.006), math.log(0.018)))
                q = quad(Vector((x, 0, z)), ang, ln, wd)
                if all(inside(poly, p.x, p.z) for p in q):
                    break
            s_lo, s_hi = srange[piece]                                 # land at the sweep's front, 2 f ahead of it
            frac = (x * u_key.x + z * u_key.z - s_lo) / (s_hi - s_lo)
            frac = frac if sgn > 0 else 1.0 - frac
            t_land = min(l1, max(l0, l0 + (l1 - l0) * frac + rnd.uniform(-1.5, 1.5)))
            dur = rnd.uniform(*P.BEAM_DUR)
            t0 = t_land - dur
            dirv = Vector((math.cos(ang), 0, math.sin(ang))) * sgn
            tgt = Vector((x, -0.003 - rnd.uniform(0, 0.0015), z))
            start = tgt - dirv * rnd.uniform(*P.BEAM_DIST) + Vector((0, -rnd.uniform(0, 0.25), 0))
            ci = min(5, int(uofx(x) * 6))
            if ci not in mats:
                mats[ci] = window_material(f"Beam_{piece}_mat{ci}", ramp_lin((ci + 0.5) / 6), P.BEAM_STR, 3.0,
                                           float(P.BEAM_FADE))
            o = quads_object(f"Beam_{piece[0]}_{i:03d}", [quad(Vector((0, 0, 0)), ang, ln, wd)],
                             [(t0, t_land + P.BEAM_FADE)], mats[ci])
            fr = range(int(math.floor(t0)), int(math.ceil(t_land)) + 1)
            bl.bake(o, fr, lambda f, s0=start, s1=tgt, a=t0, d=dur: {"loc": s0 + (s1 - s0) * P._quintic((f - a) / d)})
            key_visible([o], range(int(math.floor(t0)), int(math.ceil(t_land + P.BEAM_FADE)) + 1))
            beams.append(o)
            beam_log.append({"name": o.name, "t0": round(t0, 2), "t_land": round(t_land, 2), "target": list(tgt),
                             "start": list(start)})
    # --- QC markers ---
    far = AIM + (P0 - AIM) * (-9.0 / (P0 - AIM).length)                 # on the push line, 9 m behind the mark
    focus = empty("Focus", far)
    bl.bake(focus, ALL, lambda f: {"loc": far if f < P.CUT else T1})
    empty("Aim", AIM)
    empty("T1", T1)
    # --- light keys ---
    sA = matA.node_tree.nodes["bsdf"].inputs["Emission Strength"]
    eu = cut_u.data.materials[0].node_tree.nodes["emit"]
    el = cut_l.data.materials[0].node_tree.nodes["emit"]
    ms_, ss_ = P.letter_starts()
    for f in ALL:
        if f < P.CUT:
            key_input(sA, f, lvl(P.keys(P.FACE_A, f)))
            key_input(eu.inputs["Strength"], f, P.keys(P.CUT_U, f))
            key_input(el.inputs["Strength"], f, P.keys(P.CUT_L, f))
            col = (*mix_hex(MS.CUT_STRIKE, "#FE8F40", P.keys(P.CUT_WARM, f)), 1)
        else:
            for n in pieces:
                key_input(lvl_p[n], f, lvl(P.piece_on(f, n)))
            cb = P.keys(P.CUT_B, f)
            key_input(eu.inputs["Strength"], f, cb)
            key_input(el.inputs["Strength"], f, cb)
            col = (*mix_hex("#FFD08A", MS.CUT_LOCK, P.keys(P.CUT_WHITE, f)), 1)
            key_input(lvl_l, f, max(0.0, P.keys(P.BRIDGE_LIGHT, f)))
        key_input(eu.inputs["Color"], f, col)
        key_input(el.inputs["Color"], f, col)
        key_input(spark.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.SPARK, f))
        key_input(hair_u.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.HAIR_U_STR, f))
        key_input(hair_l.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.HAIR_L_STR, f))
        key_input(glint.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.GLINT_STR, f))
        for o, st in zip(letters, ms_ + ss_):
            key_input(o.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, lvl(P.letter_level(f, st)))
    for h, lk in ((hair_u, P.HAIR_U_LEN), (hair_l, P.HAIR_L_LEN)):
        L = h["length"]
        bl.bake(h, range(1, 60), lambda f, lk=lk, L=L: {"scale": (max(1e-4, P.keys(lk, f)) * L, 1, 1)})
        bl.bake(h, range(340, P.F_END + 1), lambda f, L=L: {"scale": (max(1e-4, P.keys(P.HAIR_EXIT_LEN, f)) * L, 1, 1)})

    def glint_at(f):
        a0, a1 = P.GLINT_U
        b0, b1 = P.GLINT_L
        if f <= a1:
            return path_point(path_u, P.smooth((f - a0) / (a1 - a0)))
        return path_point(path_l, P.smooth((f - b0) / (b1 - b0)))
    bl.bake(glint, range(285, 340), lambda f: {"loc": glint_at(f)})
    rest = {n: o.matrix_world.copy() for n, o in pieces.items()}
    # --- visibility ---
    key_visible([one], A_FR)
    key_visible(list(pieces.values()), B_FR)
    key_visible([spark], list(range(13, 61)) + list(range(353, 359)))
    key_visible([hair_u], list(range(13, 30)) + list(range(348, 359)))
    key_visible([hair_l], list(range(26, 37)) + list(range(348, 359)))
    key_visible(shred_objs, range(P.SHRED_T0[0], 151))
    key_visible(bar_objs, range(P.BAR_GAIN[1][0], P.CUT))
    key_visible([last_bar], range(P.LAST_BAR_T0, P.CUT))
    key_visible([blight], range(P.CUT, P.FILL["Bridge"][1] + 2))
    key_visible([glint], range(289, 335))
    key_visible(letters, range(P.TYPE_START, P.F_END + 1))
    for mat in bpy.data.materials:
        if mat.node_tree:
            MS.linear_keys(mat.node_tree)
    for o in (cut_u, cut_l, blight):
        for fc in o.data.shape_keys.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    bar_min_y = min((o.matrix_world @ v.co).y for o in bar_objs for v in o.data.vertices)
    notch_c = Vector((ax_, 0.0, az_))
    return {"camA": camA, "camB": camB, "pieces": pieces, "rest": rest, "one": one, "beams": beams,
            "points": {"AIM": list(AIM), "P0": list(P0), "MC": list(MC), "LOCK": list(LOCK), "AIM_B": list(AIM_B),
                       "throat_v02": list(PT), "notch_centroid": list(notch_c), "u_key": list(u_key)},
            "v03": {"depth": depth, "matte_y": depth + 0.003, "bar_min_y": bar_min_y, "d_push": list(d_push),
                    "shred_inside": shred_in, "n_shred": sum(len(o.data.polygons) for o in shred_objs),
                    "n_bars": sum(len(o.data.polygons) for o in bar_objs), "last_bar_scale": kk,
                    "last_bar_cam_a": list(cA), "bridge_cam_b": list(cB), "beams": beam_log},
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
        extra = {13, 25, 32, 49, 72, 103, 120, 130, 139, 140, 146, 147, 148, 150, 156, 166, 172, 176, 178, 179, 180, 181,
                 182, 190, 196, 204, 214, 230, 240, 244, 247, 248, 250, 251, 283, 300, 341, 348, 352, 356, 358, 360}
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
    bl.export_track(str(out / "track_A.json"), ["CamA", "Focus", "Aim", "T1"], frames=list(A_FR))
    sc.camera = S["camB"]
    bl.export_track(str(out / "track_B.json"), ["CamB", "Focus", "T1"], frames=list(B_FR))
    bm = S["v03"]["beams"]
    pick = [b["name"] for b in sorted(bm, key=lambda b: b["t_land"])]
    pick = [pick[0], pick[len(pick) // 3], pick[2 * len(pick) // 3], pick[-1]]
    tg = {b["name"]: [1, 0, 0, b["target"][0], 0, 1, 0, b["target"][1], 0, 0, 1, b["target"][2], 0, 0, 0, 1]
          for b in bm if b["name"] in pick}
    bl.export_track(str(out / "track_beams.json"), pick, frames=list(B_FR), extra={"targets": tg})
    cut = {"track": "track_A.json", "subject": "Focus",
           "shots": [{"name": "A", "camera": "CamA", "start": 1, "end": P.CUT - 1},
                     {"name": "B", "camera": "CamB", "start": P.CUT, "end": P.F_END, "track": "track_B.json",
                      "cut_in": "break"}]}
    (out / "cutlist.json").write_text(json.dumps(cut, indent=1))
    log = {"settings": {k: v for k, v in settings.items() if isinstance(v, (int, float, str, list, tuple, bool, dict))},
           "scene": MS.summary(), "plan": P.summary(), "points": S["points"], "v03": S["v03"],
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
