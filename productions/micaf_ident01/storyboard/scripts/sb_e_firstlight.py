"""MICAF STUDIOS ident 01, Direction E "FIRST LIGHT": storyboard stills (Blender 3.6, Cycles CPU, headless), 4 Dec 2026.

    cd productions/micaf_ident01/storyboard
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/sb_e_firstlight.py -- \
        --out panels_e [--only E03,E05] [--samples 64] [--res 960x400]

The idea (E_FIRST_LIGHT.md): before dawn, a field of mirrors (heliostats) lies face-up in a dark desert around a black
stele. The sun's first edge clears the ridge; the mirrors rise in one wave, catch it and aim it at the stele's crown,
where the traced MICAF M is set in dark metal. The gathered light heats the M: it kindles from its hottest edge and
settles into the logo's own gradient, which is (MEASURED) the hue sequence of metal heating from ~850 K to ~1500 K. The
two cuts, cavities, glow brightest: white. The camera stops down for the white-hot M; the world falls to black and the
M stands alone: MICAF STUDIOS. One take, no join: the world-to-plate is the exposure.

Stills only (storyboard frames, not a gated stage): 960x400 (2.40:1), under the 1920/1080 gate.
- Brand geometry: the one-piece M, its two cut shapes and the type come from brand/trace/micaf_full.json via sb_build
  (TRACE-IOU 0.9988), scaled by K onto the stele. Only scale and placement are new.
- Colour: the heat ramp's stops at full heat ARE the brand ramp's stops (sb_build.RAMP), so at g = 1 and emission
  1 x 2^-exposure the M shows the brand sRGB values (view transform Standard).
- Optics: every mirror's normal is the bisector of the sun and its target (law of reflection); the log records the
  aim error. The beams are not rendered here: each panel writes its beauty, a depth PNG and every mirror's reflected
  ray to raw/, and sb_e_beams.py draws them in 2D (designed brightness, not simulated scattering). The heat is designed.
"""
import json
import math
import pathlib
import random
import sys
import time

import bpy
import bmesh
import numpy as np
from mathutils import Vector

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sb_build as SB  # noqa: E402  (also puts STARFRAME/lib on sys.path)
from starframe import bl  # noqa: E402

# ------------------------------------------------------------------ the world (metres; the stele at the origin)
SUN_EL, SUN_AZ = 1.0, -90.0            # deg: just over the ridge, behind the field as seen from the stele
W_M = SB.XMAX - SB.XMIN                # the traced M's width in logo metres
XC, ZC = (SB.XMIN + SB.XMAX) / 2, SB.ZMARK
M_W = 13.0                             # the M on the stele (m)
K = M_W / W_M                          # logo metres -> world metres
FACE_Y = -1.6                          # the stele's front face
M_PROTRUDE = 0.45                      # the metal M stands proud of the face (its cuts are cavities)
M_Z = 54.0                             # the M's centre height
M_FRONT = FACE_Y - M_PROTRUDE
STELE_H, STELE_T = 64.0, 3.2
GABLE = 11.0                           # the stele's pointed crown above STELE_H
STELE_W0, STELE_W1 = 19.0, 16.6        # base and top width (a slight taper)
R_IN, R_OUT = 60.0, 230.0              # the field's rings
SECTOR = 75.0                          # +- deg around the axis toward the sun (-Y)
ARC_SP = 6.3                           # mirror spacing along a ring
MW, MH, MT = 4.8, 3.2, 0.09            # mirror 3:2 (the M's own block, about), thickness
PIVOT = 3.4                            # mirror centre height
T0 = 2.1                               # the first mirror (the hero, outer ring on the axis) starts to turn over
T_END = 11.3                           # the last mirror locks (the lower cut)
D_ROT = 2.0                            # each mirror's turn (face-down to aimed, about 173 deg), min-jerk
SEAM_SHARE = 0.06                      # the last mirrors to lock aim at the two cuts
HEAT = (7.4, 10.6)                     # the heat rises over this window (designed lag behind the locked share)


def sunvec(el=SUN_EL, az=SUN_AZ):
    e, a = math.radians(el), math.radians(az)
    return Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)))


S_VEC = sunvec()


def mj(u):
    u = min(1.0, max(0.0, u))
    return u * u * u * (10 - 15 * u + 6 * u * u)


def smooth(a, b, x):
    return mj((x - a) / (b - a)) if b > a else float(x >= a)


def to_world(p):
    """logo metres (x right, y depth, z up; the mark's front face at y = 0) -> world on the stele."""
    return Vector((K * (p[0] - XC), M_FRONT + K * p[1], M_Z + K * (p[2] - ZC)))


# ------------------------------------------------------------------ the field
def build_field(seed=11):
    rnd = random.Random(seed)
    rings, r, k = [], R_OUT, 0
    while r >= R_IN:
        rings.append((k, r))
        r -= 6.2 + 0.014 * r
        k += 1
    mirrors = []
    for k, r in rings:
        n = int(2 * math.radians(SECTOR) * r / ARC_SP)
        dth = 2 * math.radians(SECTOR) / n
        off = 0.0 if k % 2 == 0 else 0.5
        for j in range(-(n // 2), n // 2 + 1):
            th = math.radians(-90.0) + (j + off) * dth
            if abs(th - math.radians(-90.0)) > math.radians(SECTOR) + 1e-6:
                continue
            mirrors.append(dict(ring=k, r=r, th=th, c=Vector((r * math.cos(th), r * math.sin(th), PIVOT)),
                                jit=(rnd.gauss(0, 0.45), rnd.gauss(0, 0.45))))
    # the wave: a V-shaped front that starts at the hero (outer ring, on the axis) and runs in toward the stele,
    # slower along the rings than across them
    for m in mirrors:
        m["raw"] = (R_OUT - m["r"]) + m["r"] * abs(m["th"] - math.radians(-90.0)) / 3.0
    raw_max = max(m["raw"] for m in mirrors)
    for m in mirrors:
        m["tau"] = T0 + (T_END - D_ROT - T0) * m["raw"] / raw_max
        m["lock"] = m["tau"] + D_ROT
    order = sorted(range(len(mirrors)), key=lambda i: mirrors[i]["raw"])
    n_seam = int(round(SEAM_SHARE * len(mirrors)))
    seam = order[-n_seam:]
    for i in range(len(mirrors)):
        mirrors[i]["role"] = "face"
    for q, i in enumerate(seam):
        mirrors[i]["role"] = "cut_u" if q < n_seam * 0.55 else "cut_l"
    # targets: points inside the one-piece M (more of them toward the orange side), or inside the cuts
    mark = SB.m(SB.MARK)
    cut_u, cut_l = SB.m(SB.CUT_UPPER), SB.m(SB.CUT_LOWER)

    def inside(pt, poly):
        x, y = pt
        c = False
        for a in range(len(poly)):
            x1, y1 = poly[a]
            x2, y2 = poly[(a + 1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                c = not c
        return c

    def sample(poly, weight):
        xs, zs = [p[0] for p in poly], [p[1] for p in poly]
        while True:
            q = (rnd.uniform(min(xs), max(xs)), rnd.uniform(min(zs), max(zs)))
            if inside(q, poly) and rnd.random() < weight(q):
                return q

    wf = lambda q: 0.45 + 0.55 * (q[0] - SB.XMIN) / W_M
    for m in mirrors:
        poly, wt, dy = ((mark, wf, 0.0) if m["role"] == "face" else
                        ((cut_u if m["role"] == "cut_u" else cut_l), (lambda q: 1.0), M_PROTRUDE * 0.9 / K))
        q = sample(poly, wt)
        m["target"] = to_world((q[0], dy, q[1]))
        t = (m["target"] - m["c"]).normalized()
        n = (S_VEC + t).normalized()
        m["n_aim"] = n
        m["az"] = math.atan2(n.y, n.x)
        m["el"] = math.asin(max(-1.0, min(1.0, n.z)))
    return mirrors, rings


def mirror_normal(m, w):
    """Az-el mount, stylised: the mirrors sleep FACE-DOWN (el -90, bronze backs up) and turn over about a horizontal
    hinge toward their aim azimuth, through facing the sun (el 0), to the aim. (Aimed, a mirror here is only ~7 deg
    off face-up, because the sun is behind the field and the crown ahead; a face-up stow would barely move.)
    A small mount slack (jitter) while stowed, none once locked."""
    el = math.radians(-90.0) + w * (m["el"] + math.radians(90.0))
    jx, jy = (math.radians(v) * (1.0 - w) for v in m["jit"])
    n = Vector((math.cos(el) * math.cos(m["az"]), math.cos(el) * math.sin(m["az"]), math.sin(el)))
    n = (n + Vector((jx, jy, 0.0))).normalized()
    return n


def progress(m, t):
    return mj((t - m["tau"]) / D_ROT)


def mirror_coords(mirrors, t, override=None):
    """8 corners per mirror slab at time t (numpy, flat)."""
    out = np.zeros((len(mirrors) * 8, 3), dtype=np.float32)
    normals = []
    for i, m in enumerate(mirrors):
        n = override[i] if override and i in override else mirror_normal(m, progress(m, t))
        normals.append(n)
        u = Vector((-math.sin(m["az"]), math.cos(m["az"]), 0.0))
        v = n.cross(u).normalized()
        u = v.cross(n).normalized()
        c = m["c"]
        k = 0
        for sn in (1, -1):
            for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = c + su * 0.5 * MW * u + sv * 0.5 * MH * v + sn * 0.5 * MT * n
                out[i * 8 + k] = (p.x, p.y, p.z)
                k += 1
    return out.ravel(), normals


def field_objects(mirrors, mats):
    verts, faces, mi = [], [], []
    for i in range(len(mirrors)):
        b = i * 8
        verts += [(0, 0, 0)] * 8
        F = [((0, 1, 2, 3), 0), ((7, 6, 5, 4), 1), ((0, 4, 5, 1), 1), ((1, 5, 6, 2), 1), ((2, 6, 7, 3), 1),
             ((3, 7, 4, 0), 1)]
        for f, mat in F:
            faces.append(tuple(b + x for x in f))
            mi.append(mat)
    me = bpy.data.meshes.new("Mirrors")
    me.from_pydata(verts, [], faces)
    me.materials.append(mats["glass"])
    me.materials.append(mats["frame"])
    me.polygons.foreach_set("material_index", mi)
    ob = bl.link(bpy.data.objects.new("Mirrors", me))
    # posts (static)
    bm = bmesh.new()
    for m in mirrors:
        c = m["c"]
        res = bmesh.ops.create_cube(bm, size=1.0)
        for v in res["verts"]:
            v.co = Vector((c.x + v.co.x * 0.16, c.y + v.co.y * 0.16, (v.co.z + 0.5) * (PIVOT - 0.12)))
        res = bmesh.ops.create_cube(bm, size=1.0)             # the pivot head
        for v in res["verts"]:
            v.co = Vector((c.x + v.co.x * 0.34, c.y + v.co.y * 0.34, PIVOT - 0.2 + v.co.z * 0.2))
    pm = bpy.data.meshes.new("Posts")
    bm.to_mesh(pm)
    bm.free()
    pm.materials.append(mats["frame"])
    po = bl.link(bpy.data.objects.new("Posts", pm))
    return ob, po


BEAM_MIN_EL = 6.0                      # deg: lower reflected rays are blocked by the next mirrors (not drawn)


def beam_segments(mirrors, normals, t, reach=None):
    """Each mirror's reflected sun ray at time t, for the 2D beam pass (sb_e_beams.py): start, end, strength.
    Drawn to BEAM_REACH of the way to the crown; a beam appears as the mirror rises and its ray clears the field."""
    d_in = -S_VEC
    out = []
    for i, (m, n) in enumerate(zip(mirrors, normals)):
        w = progress(m, t)
        if w <= 0.0 or d_in.dot(n) >= 0.0:                  # still face-down, or the glass not yet facing the sun
            continue
        r = (d_in - 2 * d_in.dot(n) * n).normalized()
        el = math.degrees(math.asin(max(-1.0, min(1.0, r.z))))
        a = smooth(BEAM_MIN_EL, BEAM_MIN_EL + 6.0, el)
        if a <= 0.01:
            continue
        L = (m["target"] - m["c"]).length
        p0 = m["c"] + r * 0.6
        p1 = m["c"] + r * (L * (reach or BEAM_REACH))
        out.append([round(v, 3) for v in (*p0, *p1)] + [round(a, 3), m["role"] != "face", i])
    return out


def beams_object(mirrors, normals, t, gain, mat, name="Beams"):
    """Camera-only ribbons along each mirror's reflected sun ray (to its target once locked)."""
    old = bpy.data.objects.get(name)
    if old:
        me_old = old.data
        bpy.data.objects.remove(old, do_unlink=True)
        bpy.data.meshes.remove(me_old)
    verts, faces, uvs, acr = [], [], [], []
    d_in = -S_VEC
    for m, n in zip(mirrors, normals):
        w = progress(m, t)
        a = smooth(0.12, 0.55, w)
        if a <= 0.01 or gain <= 0:
            continue
        r = (d_in - 2 * d_in.dot(n) * n).normalized()
        L = (m["target"] - m["c"]).length
        p0 = m["c"] + r * 1.2
        p1 = m["c"] + r * (L * BEAM_REACH)
        ax = (p1 - p0).normalized()
        s1 = ax.cross(Vector((0, 0, 1)))
        if s1.length < 1e-4:
            s1 = Vector((1, 0, 0))
        s1.normalize()
        s2 = ax.cross(s1).normalized()
        for s in (s1, s2):
            b = len(verts)
            w0, w1 = 1.6, 0.7
            verts += [p0 - s * w0 / 2, p0 + s * w0 / 2, p1 + s * w1 / 2, p1 - s * w1 / 2]
            faces.append((b, b + 1, b + 2, b + 3))
            uvs += [(0, a), (0, a), (1, a), (1, a)]
            acr += [(0, 0), (0, 1), (0, 1), (0, 0)]
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    if faces:
        uv = me.uv_layers.new(name="UVMap")
        ua = me.uv_layers.new(name="Across")
        for lp in me.loops:
            uv.data[lp.index].uv = uvs[lp.vertex_index]
            ua.data[lp.index].uv = acr[lp.vertex_index]
    me.materials.append(mat)
    ob = bl.link(bpy.data.objects.new(name, me))
    ob.visible_diffuse = ob.visible_glossy = ob.visible_transmission = False
    ob.visible_volume_scatter = ob.visible_shadow = False
    mat.node_tree.nodes["gain"].outputs[0].default_value = gain
    return ob, len(faces) // 2


# ------------------------------------------------------------------ materials
def hexlin(h):
    return (*SB.srgb2lin(h), 1.0)


T_LO, T_HI = 600.0, 2200.0
HEAT_STOPS = [(600, "#000000"), (700, "#2A0303"), (790, "#8E0F1A")] + \
             [(850 + 650 * p, h) for p, h in SB.RAMP] + [(1800, "#FFD08A"), (2200, "#FFF4E2")]


def heat_ramp(nt):
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    st = [((T - T_LO) / (T_HI - T_LO), h) for T, h in HEAT_STOPS]
    els[0].position, els[0].color = st[0][0], hexlin(st[0][1])
    els[1].position, els[1].color = st[-1][0], hexlin(st[-1][1])
    for pos, h in st[1:-1]:
        els.new(pos).color = hexlin(h)
    return ramp


def heat_material(name):
    """The metal M: dark metal + emission coloured by temperature T = (850 + 650 xn) * g (xn: 0 left, 1 right)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = K * (SB.XMIN - XC)
    mr.inputs["From Max"].default_value = K * (SB.XMAX - XC)
    t0 = nt.nodes.new("ShaderNodeMath")
    t0.operation = "MULTIPLY_ADD"
    t0.inputs[1].default_value = 650.0
    t0.inputs[2].default_value = 850.0
    g = nt.nodes.new("ShaderNodeValue")
    g.name = "g"
    g.outputs[0].default_value = 1.0
    tt = nt.nodes.new("ShaderNodeMath")
    tt.operation = "MULTIPLY"
    mu = nt.nodes.new("ShaderNodeMapRange")
    mu.inputs["From Min"].default_value = T_LO
    mu.inputs["From Max"].default_value = T_HI
    ramp = heat_ramp(nt)
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    p.name = "bsdf"
    p.inputs["Base Color"].default_value = (0.010, 0.009, 0.008, 1)     # dark metal: it must read dark before it glows
    p.inputs["Metallic"].default_value = 0.6
    p.inputs["Roughness"].default_value = 0.5
    kk = nt.nodes.new("ShaderNodeValue")
    kk.name = "k"
    kk.outputs[0].default_value = 1.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(tc.outputs["Object"], sep.inputs[0])
    L(sep.outputs["X"], mr.inputs["Value"])
    L(mr.outputs["Result"], t0.inputs[0])
    L(t0.outputs[0], tt.inputs[0])
    L(g.outputs[0], tt.inputs[1])
    # the metal heats unevenly at first (a temperature texture, amplitude "nz"); it evens out into the exact brand
    # gradient: nz is 0 from the lock-up on
    nz = nt.nodes.new("ShaderNodeValue")
    nz.name = "nz"
    nz.outputs[0].default_value = 0.0
    tex = nt.nodes.new("ShaderNodeTexNoise")
    tex.inputs["Scale"].default_value = 0.42
    tex.inputs["Detail"].default_value = 9.0
    tex.inputs["Roughness"].default_value = 0.62
    L(tc.outputs["Object"], tex.inputs["Vector"])
    f1 = math_node(nt, "SUBTRACT", math_node(nt, "MULTIPLY", tex.outputs["Fac"], 2.0), 1.0)
    f2 = math_node(nt, "ADD", math_node(nt, "MULTIPLY", f1, nz.outputs[0]), 1.0)
    t_n = math_node(nt, "MULTIPLY", tt.outputs[0], f2)
    L(t_n, mu.inputs["Value"])
    L(mu.outputs["Result"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], p.inputs["Emission"])
    L(kk.outputs[0], p.inputs["Emission Strength"])
    L(p.outputs[0], out.inputs["Surface"])
    return mat


def cut_material(name):
    """A cut's cavity: pure emission at one temperature."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    T = nt.nodes.new("ShaderNodeValue")
    T.name = "T"
    mu = nt.nodes.new("ShaderNodeMapRange")
    mu.inputs["From Min"].default_value = T_LO
    mu.inputs["From Max"].default_value = T_HI
    ramp = heat_ramp(nt)
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(T.outputs[0], mu.inputs["Value"])
    L(mu.outputs["Result"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], e.inputs["Color"])
    L(e.outputs[0], out.inputs["Surface"])
    return mat


def beam_material():
    mat = bpy.data.materials.new("Beam")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = 1.2
    ma = nt.nodes.new("ShaderNodeMath")
    ma.operation = "MULTIPLY_ADD"
    ma.inputs[1].default_value = 0.75
    ma.inputs[2].default_value = 0.25
    m1 = nt.nodes.new("ShaderNodeMath")
    m1.operation = "MULTIPLY"
    gain = nt.nodes.new("ShaderNodeValue")
    gain.name = "gain"
    m2 = nt.nodes.new("ShaderNodeMath")
    m2.operation = "MULTIPLY"
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = hexlin("#FFCF94")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(uv.outputs["UV"], sep.inputs[0])
    L(sep.outputs["X"], pw.inputs[0])
    L(pw.outputs[0], ma.inputs[0])
    L(ma.outputs[0], m1.inputs[0])
    fade = nt.nodes.new("ShaderNodeMapRange")          # the last part of each beam fades: the M stays visible
    fade.interpolation_type = "SMOOTHSTEP"
    fade.inputs["From Min"].default_value = 0.62
    fade.inputs["From Max"].default_value = 1.0
    fade.inputs["To Min"].default_value = 1.0
    fade.inputs["To Max"].default_value = 0.0
    L(sep.outputs["X"], fade.inputs["Value"])
    m0 = nt.nodes.new("ShaderNodeMath")
    m0.operation = "MULTIPLY"
    L(sep.outputs["Y"], m0.inputs[0])
    L(fade.outputs["Result"], m0.inputs[1])
    L(m0.outputs[0], m1.inputs[1])
    uva = nt.nodes.new("ShaderNodeUVMap")
    uva.uv_map = "Across"
    sea = nt.nodes.new("ShaderNodeSeparateXYZ")
    L(uva.outputs["UV"], sea.inputs[0])
    prof = math_node(nt, "SUBTRACT", math_node(nt, "MULTIPLY", sea.outputs["Y"], 2.0), 1.0)
    prof = math_node(nt, "SUBTRACT", 1.0, math_node(nt, "MULTIPLY", prof, prof))
    prof = math_node(nt, "POWER", math_node(nt, "MAXIMUM", prof, 0.0), 2.0)   # soft across the width
    start = nt.nodes.new("ShaderNodeMapRange")                                  # and soft at the mirror
    start.interpolation_type = "SMOOTHSTEP"
    start.inputs["From Min"].default_value = 0.0
    start.inputs["From Max"].default_value = 0.10
    L(sep.outputs["X"], start.inputs["Value"])
    m3 = math_node(nt, "MULTIPLY", math_node(nt, "MULTIPLY", m1.outputs[0], prof), start.outputs["Result"])
    L(m3, m2.inputs[0])
    L(gain.outputs[0], m2.inputs[1])
    L(m2.outputs[0], e.inputs["Strength"])
    L(e.outputs[0], add.inputs[0])
    L(tr.outputs[0], add.inputs[1])
    L(add.outputs[0], out.inputs["Surface"])
    return mat


def emit_mat(name, hexcol, strength):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = hexlin(hexcol)
    e.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], out.inputs["Surface"])
    return mat


def math_node(nt, op, a=None, b=None):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    for k, v in ((0, a), (1, b)):
        if isinstance(v, (int, float)):
            n.inputs[k].default_value = v
        elif v is not None:
            nt.links.new(v, n.inputs[k])
    return n.outputs[0]


def sky_world(strength=1.0):
    """Pre-dawn sky: dark zenith; warm glow toward the sun; Earth's shadow and the pink Belt of Venus opposite."""
    w = bpy.data.worlds.new("Dawn")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    e = sep.outputs["Z"]
    dot = nt.nodes.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = tuple(S_VEC)
    nt.links.new(tc.outputs["Generated"], dot.inputs[0])
    c = dot.outputs["Value"]
    # base by height
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -0.05
    mr.inputs["From Max"].default_value = 0.7
    nt.links.new(e, mr.inputs["Value"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.0, (0.0016, 0.0016, 0.0022, 1)
    els[1].position, els[1].color = 1.0, (0.0004, 0.0007, 0.0030, 1)
    els.new(0.066).color = (0.0060, 0.0050, 0.0105, 1)
    els.new(0.14).color = (0.0030, 0.0036, 0.0100, 1)
    els.new(0.40).color = (0.0011, 0.0017, 0.0060, 1)
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    # sun glow: max(c,0)^6 * (1 - smooth(e)) warm, plus a tight core
    cp = math_node(nt, "MAXIMUM", c, 0.0)
    lobe = math_node(nt, "POWER", cp, 10.0)
    core = math_node(nt, "POWER", cp, 900.0)
    lowr = nt.nodes.new("ShaderNodeMapRange")
    lowr.inputs["From Min"].default_value = 0.0
    lowr.inputs["From Max"].default_value = 0.22
    lowr.inputs["To Min"].default_value = 1.0
    lowr.inputs["To Max"].default_value = 0.0
    nt.links.new(e, lowr.inputs["Value"])
    lobe_l = math_node(nt, "MULTIPLY", lobe, lowr.outputs["Result"])
    glow = nt.nodes.new("ShaderNodeMixRGB")
    glow.blend_type = "ADD"
    glow.inputs["Fac"].default_value = 1.0
    nt.links.new(ramp.outputs["Color"], glow.inputs[1])
    gcol = nt.nodes.new("ShaderNodeMixRGB")
    gcol.blend_type = "MULTIPLY"
    gcol.inputs["Fac"].default_value = 1.0
    gcol.inputs[1].default_value = (0.050, 0.0105, 0.0018, 1)
    gs = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(lobe_l, gs.inputs[0])
    nt.links.new(lobe_l, gs.inputs[1])
    nt.links.new(lobe_l, gs.inputs[2])
    nt.links.new(gs.outputs[0], gcol.inputs[2])
    nt.links.new(gcol.outputs[0], glow.inputs[2])
    glow2 = nt.nodes.new("ShaderNodeMixRGB")
    glow2.blend_type = "ADD"
    glow2.inputs["Fac"].default_value = 1.0
    nt.links.new(glow.outputs[0], glow2.inputs[1])
    ccol = nt.nodes.new("ShaderNodeMixRGB")
    ccol.blend_type = "MULTIPLY"
    ccol.inputs["Fac"].default_value = 1.0
    ccol.inputs[1].default_value = (0.9, 0.36, 0.10, 1)
    cs = nt.nodes.new("ShaderNodeCombineXYZ")
    for i in range(3):
        nt.links.new(core, cs.inputs[i])
    nt.links.new(cs.outputs[0], ccol.inputs[2])
    nt.links.new(ccol.outputs[0], glow2.inputs[2])
    # Belt of Venus: pink band at e ~ 0.03..0.12 opposite the sun
    cn = math_node(nt, "MAXIMUM", math_node(nt, "MULTIPLY", c, -1.0), 0.0)
    cnp = math_node(nt, "POWER", cn, 1.5)
    band = nt.nodes.new("ShaderNodeMapRange")
    band.interpolation_type = "SMOOTHSTEP"
    band.inputs["From Min"].default_value = 0.025
    band.inputs["From Max"].default_value = 0.07
    nt.links.new(e, band.inputs["Value"])
    band2 = nt.nodes.new("ShaderNodeMapRange")
    band2.interpolation_type = "SMOOTHSTEP"
    band2.inputs["From Min"].default_value = 0.20
    band2.inputs["From Max"].default_value = 0.08
    nt.links.new(e, band2.inputs["Value"])
    bv = math_node(nt, "MULTIPLY", math_node(nt, "MULTIPLY", band.outputs["Result"], band2.outputs["Result"]), cnp)
    vcol = nt.nodes.new("ShaderNodeMixRGB")
    vcol.blend_type = "MULTIPLY"
    vcol.inputs["Fac"].default_value = 1.0
    vcol.inputs[1].default_value = (0.022, 0.0075, 0.012, 1)
    vs = nt.nodes.new("ShaderNodeCombineXYZ")
    for i in range(3):
        nt.links.new(bv, vs.inputs[i])
    nt.links.new(vs.outputs[0], vcol.inputs[2])
    glow3 = nt.nodes.new("ShaderNodeMixRGB")
    glow3.blend_type = "ADD"
    glow3.inputs["Fac"].default_value = 1.0
    nt.links.new(glow2.outputs[0], glow3.inputs[1])
    nt.links.new(vcol.outputs[0], glow3.inputs[2])
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.name = "bg"
    bg.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(glow3.outputs[0], bg.inputs["Color"])
    nt.links.new(bg.outputs[0], out.inputs["Surface"])
    return w


# ------------------------------------------------------------------ build
def logo_mesh(name, polys, half_depth_world, mat, y_front):
    """A traced polygon as a solid on the stele: front face at y_front, depth 2*half_depth_world (world metres)."""
    e = half_depth_world / K
    o = SB.solid("tmp_" + name, polys, e, mat)
    o = bl.to_mesh(o, name=name)
    mw = o.matrix_world.copy()
    for v in o.data.vertices:
        p = mw @ v.co                                   # logo metres, front face y = 0
        w = to_world((p.x, p.y, p.z))
        v.co = Vector((w.x, w.y - M_FRONT + y_front, w.z))
    o.matrix_world.identity()
    o.data.update()
    return o


def build():
    bl.reset(fps=24, frame_start=1, frame_end=2)
    sc = bpy.context.scene
    S = {}
    S["mirrors"], S["rings"] = build_field()
    mats = dict(glass=bl.principled("MirrorGlass", base=(0.92, 0.92, 0.94), metallic=1.0, roughness=0.02),
                frame=bl.principled("Bronze", base=(0.09, 0.062, 0.04), metallic=1.0, roughness=0.42))
    S["field"], S["posts"] = field_objects(S["mirrors"], mats)
    print(f"SF_FIELD mirrors {len(S['mirrors'])} rings {len(S['rings'])} r {R_IN}-{R_OUT} m", flush=True)
    S["mat_beam"] = beam_material()

    # ground: a black desert (dark gravel), and far ridges / mesas
    gr = bl.plane("Ground", 9000.0, (0, 0, 0))
    gm = bl.principled("BlackDesert", base=(0.020, 0.017, 0.015), roughness=0.85)
    nt = gm.node_tree
    bs = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.9
    nz.inputs["Detail"].default_value = 8.0
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.010, 0.009, 0.008, 1)
    cr.color_ramp.elements[1].color = (0.040, 0.030, 0.022, 1)
    tcg = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tcg.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], cr.inputs["Fac"])
    nt.links.new(cr.outputs["Color"], bs.inputs["Base Color"])
    bl.assign(gr, gm)
    bm = bmesh.new()
    R, N = 3500.0, 900
    ring_lo, ring_hi = [], []
    for k in range(N):
        a = 2 * math.pi * k / N
        da = math.atan2(math.sin(a - math.radians(90)), math.cos(a - math.radians(90)))   # 0 = behind the stele
        el = 0.30 + 0.22 * (0.5 + 0.5 * math.sin(5 * a + 1.3)) * (0.6 + 0.4 * math.sin(17 * a))
        if abs(da) < math.radians(70):                     # mesas behind the stele (anti-solar side)
            mesa = max(0.0, math.cos(da * 1.3)) ** 0.5
            el += 1.25 * mesa * (1.0 if (math.sin(9 * a) > -0.35) else 0.55)
        h = R * math.tan(math.radians(el))
        ring_lo.append(bm.verts.new((R * math.cos(a), R * math.sin(a), -10)))
        ring_hi.append(bm.verts.new((R * math.cos(a), R * math.sin(a), h)))
    for k in range(N):
        j = (k + 1) % N
        bm.faces.new((ring_lo[k], ring_lo[j], ring_hi[j], ring_hi[k]))
    me = bpy.data.meshes.new("Ridges")
    bm.to_mesh(me)
    bm.free()
    rg = bl.link(bpy.data.objects.new("Ridges", me))
    bl.assign(rg, bl.principled("RidgeMat", base=(0.006, 0.006, 0.007), roughness=0.9))

    # the stele (dark basalt) on a plinth, and the M in dark metal with its two cut cavities
    bm = bmesh.new()
    y0, y1 = FACE_Y, FACE_Y + STELE_T
    q = [(-STELE_W0 / 2, 0), (STELE_W0 / 2, 0), (STELE_W1 / 2, STELE_H), (0.0, STELE_H + GABLE),
         (-STELE_W1 / 2, STELE_H)]                          # a gabled crown: a stone monument, not a tower
    n = len(q)
    vs = [bm.verts.new((x, y, z)) for y in (y0, y1) for x, z in q]
    bm.faces.new([vs[i] for i in range(n)])
    bm.faces.new([vs[n + i] for i in reversed(range(n))])
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([vs[i], vs[n + i], vs[n + j], vs[j]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("Stele")
    bm.to_mesh(me)
    bm.free()
    st = bl.link(bpy.data.objects.new("Stele", me))
    basalt = bl.principled("Basalt", base=(0.018, 0.0165, 0.016), roughness=0.82, Specular=0.18)
    bl.assign(st, basalt)
    pl = bl.box("Plinth", size=(30.0, 12.0, 2.2), location=(0, FACE_Y + STELE_T / 2, 1.1))
    bl.assign(pl, basalt)
    S["mat_heat"] = heat_material("M_Heat")
    S["mark"] = logo_mesh("MarkM", [SB.m(SB.MARK)], M_PROTRUDE / 2, S["mat_heat"], M_FRONT)
    S["mat_cut_u"], S["mat_cut_l"] = cut_material("Cut_U"), cut_material("Cut_L")
    S["cut_u"] = logo_mesh("CutU", [SB.m(SB.CUT_UPPER)], 0.01, S["mat_cut_u"], FACE_Y - 0.03)
    S["cut_l"] = logo_mesh("CutL", [SB.m(SB.CUT_LOWER)], 0.01, S["mat_cut_l"], FACE_Y - 0.03)
    # the type, on the stele under the M at the same scale (seen only once the world has gone to black)
    S["mat_micaf"] = SB.brand_material("M_MICAF", [(0.0, SB.MICAF_C), (1.0, SB.MICAF_C)])
    S["mat_studios"] = SB.brand_material("M_STUDIOS", [(0.0, SB.STUDIOS_C), (1.0, SB.STUDIOS_C)])
    S["type"] = []
    for i, gph in enumerate(SB.TRACE["glyphs"]):
        if i == 0:
            continue
        mat = S["mat_micaf"] if i in (2, 3, 5, 7, 8) else S["mat_studios"]
        S["type"].append(logo_mesh(f"Type{i:02d}", gph["polys"], 0.02, mat, M_FRONT))

    # the sun: a lamp for light and glints, and a visible disc beyond the ridge
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 1.8
    sun.angle = math.radians(0.53)
    sun.color = (1.0, 0.60, 0.33)
    S["sun"] = bl.link(bpy.data.objects.new("Sun", sun))
    S["mat_disc"] = emit_mat("SunDisc", "#FF7A2E", 60.0)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=3800 * math.tan(math.radians(0.265)), segments=48, ring_count=24)
    S["disc"] = bpy.context.active_object
    bl.assign(S["disc"], S["mat_disc"])
    d = S["disc"]
    d.visible_diffuse = d.visible_glossy = d.visible_transmission = d.visible_volume_scatter = d.visible_shadow = False
    S["haze"] = bl.box("Haze", size=(1000, 720, 150), location=(0, -60, 75))
    hm = bpy.data.materials.new("HazeMat")
    hm.use_nodes = True
    hn = hm.node_tree
    hn.nodes.clear()
    v = hn.nodes.new("ShaderNodeVolumePrincipled")
    v.name = "vol"
    v.inputs["Density"].default_value = 0.0005
    v.inputs["Anisotropy"].default_value = 0.45
    v.inputs["Color"].default_value = (1.0, 0.92, 0.84, 1)
    o = hn.nodes.new("ShaderNodeOutputMaterial")
    hn.links.new(v.outputs[0], o.inputs["Volume"])
    bl.assign(S["haze"], hm)
    S["mat_haze"] = hm
    sky_world(1.0)

    S["cam"] = bl.add_camera("Cam", 35, (0, -200, 3), (0, 0, 50), clip_end=12000)
    S["cam"].data.clip_start = 0.02
    S["settings"] = bl.set_stage("lookdev", res=(960, 400), samples=64)
    sc.render.use_motion_blur = False
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.cycles.transparent_max_bounces = 256
    sc.cycles.volume_step_rate = 4.0
    sc.use_nodes = True
    nt = sc.node_tree
    nt.nodes.clear()
    rl = nt.nodes.new("CompositorNodeRLayers")
    gl = nt.nodes.new("CompositorNodeGlare")
    gl.name = "glare"
    gl.glare_type, gl.quality, gl.threshold, gl.size, gl.mix = "FOG_GLOW", "HIGH", 1.0, 8, -0.55
    co = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
    nt.links.new(gl.outputs["Image"], co.inputs["Image"])
    # depth for the 2D beam pass: planar camera depth 0..DEPTH_MAX m -> 16-bit grey
    bpy.context.view_layer.use_pass_z = True
    mr = nt.nodes.new("CompositorNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = 0.0, DEPTH_MAX
    mr.inputs[3].default_value, mr.inputs[4].default_value = 0.0, 1.0
    mr.use_clamp = True
    nt.links.new(rl.outputs["Depth"], mr.inputs[0])
    fo = nt.nodes.new("CompositorNodeOutputFile")
    fo.name = "depth_out"
    fo.format.file_format = "PNG"
    fo.format.color_mode = "BW"
    fo.format.color_depth = "16"
    fo.format.color_management = "OVERRIDE"
    fo.format.view_settings.view_transform = "Raw"          # linear: the PNG holds depth/DEPTH_MAX
    fo.format.view_settings.exposure = 0.0
    fo.format.display_settings.display_device = "sRGB"
    nt.links.new(mr.outputs[0], fo.inputs[0])
    return S


# ------------------------------------------------------------------ time functions
def locked_share(mirrors, t, roles=("face",)):
    ms = [m for m in mirrors if m["role"] in roles]
    return sum(1 for m in ms if t >= m["lock"]) / len(ms)


def heat_g(t):
    return 0.5 + 0.5 * mj((t - HEAT[0]) / (HEAT[1] - HEAT[0]))


def heat_g_film(t):
    """The heat over the whole film, with the exit's cooling (E12 holds g = 0.84 at 17.5 s)."""
    return heat_g(t) * (1.0 - 0.32 * mj((t - 17.0) / 1.0))


def cut_T(mirrors, t, role):
    """A cut's cavity stays dark (no mirror feeds it) until its own mirrors lock, then flares white."""
    locks = sorted(m["lock"] for m in mirrors if m["role"] == role)
    t_half = locks[len(locks) // 2]
    base = 700.0 * heat_g(t)
    return base + (2200.0 - base) * mj((t - (t_half - 0.15)) / 0.3), t_half


# ------------------------------------------------------------------ panels (18.0 s; times in E_FIRST_LIGHT.md)
LKC = SB.lockup_cam(lens=85.0)
LOCK = dict(loc=tuple(to_world(LKC["loc"])), tgt=tuple(to_world(LKC["tgt"])), lens=85.0)
MC = (0.0, M_FRONT, M_Z - 1.0)
POV = dict(loc=(9.2, -0.6, 54.5), tgt=(-6.0, -120.0, 27.0), lens=20.0)   # render 2: from the stele's edge, beside the M
POV_M = dict(loc=(2.5, M_FRONT - 0.9, 54.5), tgt=(-2.0, -120.0, 20.0), lens=20.0)   # render 3: on the M's face, where the mirrors aim
SHOT3 = dict(reach=0.985, fade0=0.80, spread=12.0, view_cap=1.2, tail_m=30.0, end_m=1.0, wscale=0.25)   # shot 3: thin threads, only the last 30 m of each beam, in the air running into the M
PANELS = [
    dict(id="E01", t=1.2, beat="BEFORE DAWN. Rows of mirrors sleep face-down, bronze backs to the sky; at the end of the "
                               "field the sun's first edge clears the horizon.",
         cam=dict(loc=(0.6, -182.0, 4.05), tgt=(0.0, -300.0, 3.2), lens=85), fstop=2.8, focus=22.0, sun_el=0.25,
         haze=0.00004),
    dict(id="E02", t=3.5, beat="THE FIRST FLASH. The first mirror turns over and, as it turns, throws the sun into the "
                               "lens.",
         cam=dict(loc=(2.5, -214.0, 8.5), tgt=(0.0, -232.0, 3.4), lens=24), flash=True, haze=0.00004),
    dict(id="E03", t=4.9, beat="THE WAVE. The camera turns to follow the light and rises over the field toward a black "
                               "stele: the mirrors turn over in one wave that runs away from us.",
         cam=dict(loc=(0.0, -212.0, 16.0), tgt=(0.0, -30.0, 14.0), lens=24), haze=0.00006),
    dict(id="E04", t=6.6, beat="THE FAN. Rising and drifting aside: from every mirror a beam converges on the dark M at "
                               "the stele's crown.",
         cam=dict(loc=(-40.0, -185.0, 26.0), tgt=(0.0, -20.0, 40.0), lens=24), haze=0.00006),
    dict(id="E05", t=7.6, beat="A THOUSAND SUNS (cut: from the M's own face, looking out). The field has turned to face "
                               "the M; every mirror aimed near it holds the sun.",
         cam=POV_M, haze=0.00006, beam_gain=0.0, exposure=-3.0, glare=-0.6),
    dict(id="E06", t=8.2, beat="KINDLING (cut). Close on the dark metal M, face on, in the gathered light: it kindles "
                               "at its right edge, where twice as many mirrors aim.",
         cam=dict(loc=(1.5, -17.0, 54.6), tgt=(1.2, M_FRONT, 54.0), lens=35), fstop=2.8, focus=15.0, haze=0.00006,
         nz=0.06, k_bloom=0.3, beam_gain=0.0, near=(2.0, 8.0), **SHOT3),
    dict(id="E07", t=9.4, beat="THE GRADIENT. Pulling back along the axis: the glow spreads left and climbs to orange "
                                "behind it; the left edge is still dark metal.",
         cam=dict(loc=(1.3, -38.0, 54.2), tgt=(0.9, M_FRONT, 54.0), lens=50), haze=0.00006, nz=0.04, k_bloom=0.55,
         beam_gain=0.0, near=(2.0, 8.0), **SHOT3),
    dict(id="E08", t=11.0, beat="THE STRIKE. The last mirrors find the two cuts: they flare white, one, two.",
         cam=dict(loc=(0.2, -82.0, 52.0), tgt=(0.1, M_FRONT, 51.95), lens=70), k_bloom=1.6, nz=0.015, beam_gain=0.6, **SHOT3),
    dict(id="E09", t=12.4, beat="STOP DOWN. The camera lands on the lock-up and stops down for the white-hot metal: the "
                                "valley, the stele and the light fall to black.",
         cam=LOCK, exposure=-3.5, beam_gain=0.96, k_bloom=1.6, **SHOT3),
    dict(id="E10", t=13.2, beat="THE M ALONE. Only the burning M is left, already the logo, at its size and place.",
         cam=LOCK, exposure=-10.0, beam_gain=0.0),
    dict(id="E11", t=14.3, beat="MICAF STUDIOS. The name fades in beneath it.",
         cam=LOCK, exposure=-10.0, beam_gain=0.0, type=True),
    dict(id="E12", t=17.5, beat="EXIT. The name leaves first; then the M cools from its cooler left edge to the right, to black.",
         cam=LOCK, exposure=-10.0, beam_gain=0.0, g=0.84, cut_g=0.80),
]
BASE = dict(fstop=None, focus=None, exposure=0.0, sun_el=SUN_EL, haze=0.00006, beam_gain=1.0, type=False, flash=False,
            g=None, cut_g=None, k_bloom=1.0, nz=0.0, reach=None, fade0=0.62, glare=None, spread=2.4, view_cap=3.0, fade_in=0.0, tail_m=None, end_m=3.0, wscale=1.0, near=None)
BEAM_K = 0.12
DEPTH_MAX = 2000.0                     # m, the depth PNG's range
BEAM_REACH = 0.86                      # beams are drawn to 86 % of the way to the crown


def apply(S, P):
    q = dict(BASE)
    q.update(P)
    sc = bpy.context.scene
    t = q["t"]
    # sun
    s = sunvec(q["sun_el"])
    S["sun"].rotation_euler = (-s).to_track_quat("-Z", "Y").to_euler()
    S["disc"].location = s * 3800.0
    # mirrors (E02: the hero mirror is caught at the angle that sends the sun into the lens)
    override = None
    if q["flash"]:
        hero = min(range(len(S["mirrors"])), key=lambda i: S["mirrors"][i]["raw"])
        c = S["mirrors"][hero]["c"]
        n = (S_VEC + (Vector(q["cam"]["loc"]) - c).normalized()).normalized()
        override = {hero: n}
    co, normals = mirror_coords(S["mirrors"], t, override)
    S["field"].data.vertices.foreach_set("co", co)
    S["field"].data.update()
    exp_k = 2.0 ** (-q["exposure"])
    beams = beam_segments(S["mirrors"], normals, t, q["reach"])
    nb = len(beams)
    # heat
    g = q["g"] if q["g"] is not None else heat_g(t)
    S["mat_heat"].node_tree.nodes["g"].outputs[0].default_value = g
    S["mat_heat"].node_tree.nodes["k"].outputs[0].default_value = exp_k * q["k_bloom"]
    S["mat_heat"].node_tree.nodes["nz"].outputs[0].default_value = q["nz"]
    cuts = {}
    for role, mat in (("cut_u", S["mat_cut_u"]), ("cut_l", S["mat_cut_l"])):
        T, t_half = cut_T(S["mirrors"], t, role)
        if q["cut_g"] is not None:                          # cooling: the cavities lose heat with the faces
            T = T * q["cut_g"]
        mat.node_tree.nodes["T"].outputs[0].default_value = T
        hot = (T - 1500.0) / 700.0
        mat.node_tree.nodes["emit"].inputs["Strength"].default_value = exp_k * (1.0 + 1.8 * max(0.0, hot)
                                                                                if q["exposure"] > -5 else 1.0)
        cuts[role] = dict(T=round(T, 1), lock_median=round(t_half, 3))
    for o in S["type"]:
        o.hide_render = not q["type"]
    for mm in (S["mat_micaf"], S["mat_studios"]):
        SB.set_brand(mm, exp_k, 0.0)
    sc.view_settings.exposure = q["exposure"]
    S["mat_haze"].node_tree.nodes["vol"].inputs["Density"].default_value = q["haze"]
    gl = sc.node_tree.nodes["glare"]
    gl.threshold = 1.0 * exp_k
    gl.mix = -0.55 if q["exposure"] > -5 else -1.0
    # camera
    cam = S["cam"]
    cam.location = q["cam"]["loc"]
    cam.data.lens = q["cam"]["lens"]
    bpy.context.view_layer.update()
    bl.look_at(cam, Vector(q["cam"]["tgt"]))
    dd = cam.data.dof
    dd.use_dof = q["fstop"] is not None
    if dd.use_dof:
        dd.aperture_fstop = q["fstop"]
        dd.focus_distance = q["focus"] or (Vector(q["cam"]["tgt"]) - Vector(q["cam"]["loc"])).length
    sc.camera = cam
    st = dict(L_face=round(locked_share(S["mirrors"], t), 3), L_all=round(locked_share(S["mirrors"], t,
              ("face", "cut_u", "cut_l")), 3), g=round(g, 3), T_left=round((850.0) * g, 1),
              T_right=round(1500.0 * g, 1), cuts=cuts, beams=nb, exposure=q["exposure"])
    st["beam_gain"] = q["beam_gain"]
    st["reach"], st["fade0"] = q["reach"] or BEAM_REACH, q["fade0"]
    st["spread"], st["view_cap"], st["fade_in"] = q["spread"], q["view_cap"], q["fade_in"]
    st["tail_m"], st["end_m"], st["wscale"], st["near"] = q["tail_m"], q["end_m"], q["wscale"], q["near"]
    if q["glare"] is not None:
        gl.mix = q["glare"]
    st["beam_list"] = beams
    return {k: (list(v) if isinstance(v, (tuple, list)) else v) for k, v in q["cam"].items()}, st


def aim_check(mirrors):
    """Law of reflection: the sun's ray reflected by each aimed mirror must pass through its target."""
    d_in = -S_VEC
    worst = 0.0
    for m in mirrors:
        n = m["n_aim"]
        r = (d_in - 2 * d_in.dot(n) * n).normalized()
        v = m["target"] - m["c"]
        miss = (v - r * v.dot(r)).length
        worst = max(worst, miss)
    return worst


def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    out.mkdir(parents=True, exist_ok=True)
    t_build = time.time()
    S = build()
    sc = bpy.context.scene
    if "--samples" in a:
        sc.cycles.samples = int(a[a.index("--samples") + 1])
    if "--res" in a:
        rx, ry = (int(v) for v in a[a.index("--res") + 1].split("x"))
        sc.render.resolution_x, sc.render.resolution_y = rx, ry
    ms = S["mirrors"]
    worst = aim_check(ms)
    print(f"SF_AIM worst miss {worst * 1000:.3f} mm over {len(ms)} mirrors; build {time.time() - t_build:.1f}s",
          flush=True)
    log = {"settings": {k: v for k, v in S["settings"].items() if isinstance(v, (int, float, str, list, tuple, bool))},
           "samples": sc.cycles.samples, "res": [sc.render.resolution_x, sc.render.resolution_y],
           "view_transform": "Standard",
           "world": dict(sun_el=SUN_EL, sun_az=SUN_AZ, K=round(K, 4), M_W=M_W, M_Z=M_Z, M_FRONT=M_FRONT,
                         FACE_Y=FACE_Y, stele=[STELE_W0, STELE_W1, STELE_H, STELE_T], R_IN=R_IN, R_OUT=R_OUT,
                         sector=SECTOR, mirror=[MW, MH], pivot=PIVOT, T0=T0, T_END=T_END, D_ROT=D_ROT,
                         seam_share=SEAM_SHARE, heat=list(HEAT), heat_stops=HEAT_STOPS, lock_cam=LOCK,
                         n_mirrors=len(ms), n_rings=len(S["rings"]), aim_worst_miss_m=worst),
           "panels": []}
    for P in PANELS:
        if only and P["id"] not in only:
            continue
        rc, st = apply(S, P)
        bl.guard_resolution()
        raw = out / "raw"
        raw.mkdir(exist_ok=True)
        sc.render.filepath = str(raw / f"{P['id']}.png")
        fo = sc.node_tree.nodes["depth_out"]
        fo.base_path = str(raw)
        fo.file_slots[0].path = f"{P['id']}_depth"
        t = time.time()
        bpy.ops.render.render(write_still=True)
        dt = round(time.time() - t, 2)
        dp = raw / f"{P['id']}_depth0001.png"
        if dp.exists():
            dp.replace(raw / f"{P['id']}_depth.png")
        cam = S["cam"]
        beams = st.pop("beam_list")
        json.dump(dict(id=P["id"], res=[sc.render.resolution_x, sc.render.resolution_y], lens=cam.data.lens,
                       sensor=cam.data.sensor_width, matrix_world=[list(r) for r in cam.matrix_world],
                       depth_max=DEPTH_MAX, exposure=st["exposure"], gain=st["beam_gain"], fade0=st["fade0"],
                       spread=st["spread"], view_cap=st["view_cap"], fade_in=st["fade_in"], tail_m=st["tail_m"], end_m=st["end_m"], wscale=st["wscale"], near=st["near"],
                       fstop=cam.data.dof.aperture_fstop if cam.data.dof.use_dof else None,
                       focus=cam.data.dof.focus_distance, pct=sc.render.resolution_percentage, beams=beams),
                  open(raw / f"{P['id']}_beams.json", "w"))
        print(f"SF_PANEL {P['id']} {dt}s {st}", flush=True)
        log["panels"].append({"id": P["id"], "t": P["t"], "beat": P["beat"], "seconds": dt, "cam": rc, "state": st})
    # the field for the plan sheet: position, wave start, lock time, role
    field = [dict(x=round(m["c"].x, 2), y=round(m["c"].y, 2), r=round(m["r"], 2), tau=round(m["tau"], 3),
                  lock=round(m["lock"], 3), role=m["role"]) for m in ms]
    json.dump(field, open(out / "field.json", "w"))
    heat_curve = [dict(t=round(tt / 10, 1), L_face=round(locked_share(ms, tt / 10), 3), g=round(heat_g_film(tt / 10), 3))
                  for tt in range(0, 181)]
    log["heat_curve"] = heat_curve
    old = out / "panels.json"
    if old.exists() and only is not None:
        prev = json.load(open(old))
        have = {q["id"]: q for q in prev.get("panels", [])}
        have.update({q["id"]: q for q in log["panels"]})
        log["panels"] = [have[q["id"]] for q in PANELS if q["id"] in have]
        if prev.get("res") and (log["res"] != prev["res"]):
            log["aux_render"] = {"res": log["res"], "samples": log["samples"]}
            log["res"], log["samples"] = prev["res"], prev["samples"]
    with open(out / "panels.json", "w") as fh:
        json.dump(log, fh, indent=1)
    (out.parent / "scenes").mkdir(exist_ok=True)
    bl.save(str(out.parent / "scenes" / "storyboard_e_firstlight.blend"))


if __name__ == "__main__":
    main()
