"""Procedural architectural woodwork (Blender 3.6+): frame-and-panel walls,
plank cladding, rafters, all built from bevelled boards with per-board grain.

Why it looks hand-built rather than procedural (the HOME MADE "artificial"
critique): every board gets
  - its own grain direction and random texture offset (no repeated pattern),
  - small jitter in width / rotation (<= 0.6 deg) and a 2-4 mm gap,
  - a real bevel (Bevel modifier, 2 segments) so edges catch light,
  - a slight value / hue variation between boards.
All randomness is seeded, so a rebuild is identical.
"""
import math
import pathlib
import random
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bpy  # noqa: E402

from starframe import bl  # noqa: E402


def wood_material(name="Wood", base=(0.32, 0.18, 0.09), dark=(0.13, 0.065, 0.03), ring_scale=3.0,
                  roughness=0.55):
    """Grain from a stretched Wave texture (rings) distorted by Noise, mixed
    between a light and dark tone. Object-space coordinates offset per object
    via the Object Info 'Random' output so no two boards match."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    info = nt.nodes.new("ShaderNodeObjectInfo")
    mapn = nt.nodes.new("ShaderNodeMapping")
    mapn.inputs["Scale"].default_value = (4.0, 4.0, 0.2)  # slow along local Z = long grain streaks
    add = nt.nodes.new("ShaderNodeVectorMath")
    add.operation = "ADD"
    mul = nt.nodes.new("ShaderNodeVectorMath")
    mul.operation = "SCALE"
    mul.inputs["Scale"].default_value = 37.0
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "RINGS"
    wave.rings_direction = "Z"  # rings around Z -> grain lines run along the board
    wave.inputs["Scale"].default_value = ring_scale
    wave.inputs["Distortion"].default_value = 6.0
    wave.inputs["Detail"].default_value = 3.0
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 18.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*dark, 1)
    ramp.color_ramp.elements[1].color = (*base, 1)
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[1].position = 0.75
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs["Fac"].default_value = 0.25
    rough = nt.nodes.new("ShaderNodeMapRange")
    rough.inputs["To Min"].default_value = roughness - 0.1
    rough.inputs["To Max"].default_value = roughness + 0.15
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.08
    bump.inputs["Distance"].default_value = 1.0   # explicit: the default differs between Blender versions
    # per-board tone: value +-12 %, hue +-0.015 from Object Info Random (two decorrelated draws)
    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    v_map = nt.nodes.new("ShaderNodeMapRange")
    v_map.inputs["To Min"].default_value, v_map.inputs["To Max"].default_value = 0.88, 1.12
    h_frac = nt.nodes.new("ShaderNodeMath")
    h_frac.operation = "FRACT"
    h_mul = nt.nodes.new("ShaderNodeMath")
    h_mul.operation = "MULTIPLY"
    h_mul.inputs[1].default_value = 7.31
    h_map = nt.nodes.new("ShaderNodeMapRange")
    h_map.inputs["To Min"].default_value, h_map.inputs["To Max"].default_value = 0.485, 0.515
    L = nt.links.new
    L(info.outputs["Random"], mul.inputs[0])
    L(tc.outputs["Object"], add.inputs[0])
    L(mul.outputs[0], add.inputs[1])
    L(add.outputs[0], mapn.inputs["Vector"])
    L(mapn.outputs[0], wave.inputs["Vector"])
    L(mapn.outputs[0], noise.inputs["Vector"])
    L(wave.outputs["Fac"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], mix.inputs[1])
    L(noise.outputs["Color"], mix.inputs[2])
    L(info.outputs["Random"], v_map.inputs["Value"])
    L(info.outputs["Random"], h_mul.inputs[0])
    L(h_mul.outputs[0], h_frac.inputs[0])
    L(h_frac.outputs[0], h_map.inputs["Value"])
    L(v_map.outputs["Result"], hsv.inputs["Value"])
    L(h_map.outputs["Result"], hsv.inputs["Hue"])
    L(mix.outputs[0], hsv.inputs["Color"])
    L(hsv.outputs["Color"], bl._bsdf_input(bsdf, "Base Color"))
    L(wave.outputs["Fac"], rough.inputs["Value"])
    L(rough.outputs["Result"], bl._bsdf_input(bsdf, "Roughness"))
    L(wave.outputs["Fac"], bump.inputs["Height"])
    L(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m


def board(name, size, location, rot_deg=(0, 0, 0), bevel=0.004, mat=None, coll=None):
    """A single bevelled board. size=(x, y, z) metres. Grain runs along the
    longest axis: the board is built with its long side on local Z and then
    rotated, so the material's stretched Z scale always follows the grain."""
    sx, sy, sz = size
    dims = sorted([(sx, 0), (sy, 1), (sz, 2)])
    longest = dims[-1][1]
    order = {0: (sz, sy, sx), 1: (sx, sz, sy), 2: (sx, sy, sz)}[longest]
    o = bl.box(name, order, (0, 0, 0))
    o.location = location
    base_rot = {0: (0, math.radians(90), 0), 1: (math.radians(90), 0, 0), 2: (0, 0, 0)}[longest]
    o.rotation_euler = tuple(b + math.radians(r) for b, r in zip(base_rot, rot_deg))
    mod = o.modifiers.new("Bevel", "BEVEL")
    mod.width = bevel
    mod.segments = 2
    mod.limit_method = "ANGLE"
    if mat:
        bl.assign(o, mat)
    if coll is not None:
        for c in list(o.users_collection):
            c.objects.unlink(o)
        coll.objects.link(o)
    return o


def plank_wall(prefix, width=3.0, height=2.4, plank_w=0.16, thick=0.025, gap=0.003, origin=(0, 0, 0),
               seed=1, mat=None, coll=None):
    """Vertical plank cladding along +X starting at origin, facing -Y."""
    rnd = random.Random(seed)
    x = 0.0
    out = []
    i = 0
    while x < width - 1e-6:
        w = min(plank_w * rnd.uniform(0.85, 1.15), width - x)
        h = height * rnd.uniform(0.985, 1.0)
        cx = origin[0] + x + w / 2
        o = board(f"{prefix}_plank{i:02d}", (w - gap, thick, h), (cx, origin[1], origin[2] + h / 2),
                  rot_deg=(0, rnd.uniform(-0.6, 0.6), 0), mat=mat, coll=coll)
        out.append(o)
        x += w
        i += 1
    return out


def frame_and_panel(prefix, width=1.0, height=2.0, stile=0.11, rail=0.12, thick=0.04, panel_depth=0.012,
                    cols=2, rows=3, origin=(0, 0, 0), mat=None, seed=3):
    """Door / wainscot: stiles (vertical), rails (horizontal) and raised
    panels set back by panel_depth. Classic joinery proportions: rails a touch
    wider than stiles, bottom rail widest."""
    rnd = random.Random(seed)
    ox, oy, oz = origin
    parts = []
    parts.append(board(f"{prefix}_stileL", (stile, thick, height), (ox + stile / 2, oy, oz + height / 2), mat=mat))
    parts.append(board(f"{prefix}_stileR", (stile, thick, height), (ox + width - stile / 2, oy, oz + height / 2),
                       mat=mat))
    inner_w = width - 2 * stile
    rail_h = [rail * 1.6] + [rail] * (rows - 1) + [rail]
    panel_h = (height - sum(rail_h)) / rows
    z = oz
    for r in range(rows + 1):
        h = rail_h[r]
        parts.append(board(f"{prefix}_rail{r}", (inner_w, thick, h), (ox + width / 2, oy, z + h / 2), mat=mat))
        z += h
        if r < rows:
            mull = rail * 0.8
            pw = (inner_w - (cols - 1) * mull) / cols
            for c in range(cols):
                px = ox + stile + c * (pw + mull) + pw / 2
                p = board(f"{prefix}_panel{r}{c}", (pw - 0.004, thick * 0.6, panel_h - 0.004),
                          (px, oy + panel_depth + rnd.uniform(-0.0015, 0.0), z + panel_h / 2), bevel=0.012,
                          mat=mat)
                parts.append(p)
                if c < cols - 1:
                    parts.append(board(f"{prefix}_mull{r}{c}", (mull, thick, panel_h),
                                       (px + pw / 2 + mull / 2, oy, z + panel_h / 2), mat=mat))
            z += panel_h
    return parts


def rafter(name, eave, ridge_x, rise_per_run, depth, thick, y, bevel=0.004, mat=None, roll_deg=0.0):
    """One rafter with PLUMB cuts: both ends vertical, so the top end sits
    flush against the ridge's side face (a square-cut end leaves a wedge gap of
    ~depth*sin(pitch), measured 71 mm on a 30 deg roof, or runs into the ridge).
    eave: (x, z) of the rafter's top edge at the wall line; ridge_x: x of the
    ridge face it meets. Built in a local frame whose Z runs along the rafter so
    the wood grain follows it."""
    import bmesh
    import mathutils
    ex, ez = eave
    side = 1.0 if ridge_x > ex else -1.0                    # direction toward the ridge
    a = math.atan(rise_per_run)
    u = mathutils.Vector((side * math.cos(a), 0.0, math.sin(a)))   # along the rafter, uphill
    n = mathutils.Vector((-side * math.sin(a), 0.0, math.cos(a)))  # perpendicular, upward
    # top edge passes through the eave point; bottom edge is depth below along -n
    def at_x(x, off):  # point on the edge line (offset along -n) at world x
        p0 = mathutils.Vector((ex, y, ez)) - n * off
        t = (x - p0.x) / u.x
        return p0 + u * t
    pts = [at_x(ex, 0.0), at_x(ridge_x, 0.0), at_x(ridge_x, depth), at_x(ex, depth)]
    c = sum(pts, mathutils.Vector()) / 4.0
    yv = u.cross(n)                                        # right-handed: X=n, Y=u x n, Z=u
    M = mathutils.Matrix((n, yv, u)).transposed().to_4x4()
    M.translation = c
    if roll_deg:
        M = M @ mathutils.Matrix.Rotation(math.radians(roll_deg), 4, "Z")
    Mi = M.inverted()
    bm = bmesh.new()
    vs = []
    for half in (-thick / 2, thick / 2):
        for pw in pts:
            q = Mi @ (pw + yv * half)
            vs.append(bm.verts.new(q))
    f0 = bm.faces.new(vs[:4])
    f1 = bm.faces.new(vs[4:][::-1])
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((vs[i], vs[4 + i], vs[4 + j], vs[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = bl.mesh_obj(name, bm)
    o.matrix_world = M
    mod = o.modifiers.new("Bevel", "BEVEL")
    mod.width = bevel
    mod.segments = 2
    mod.limit_method = "ANGLE"
    if mat:
        bl.assign(o, mat)
    return o


def rafters(prefix, span=3.0, rise=1.2, count=6, spacing=0.6, size=(0.06, 0.14), origin=(0, 0, 2.4),
            mat=None, seed=5):
    """Pairs of plumb-cut rafters meeting a ridge beam: a gable roof skeleton.
    size = (thickness, depth). The ridge is as deep as the rafters and its top
    is flush with their top edges at the ridge face."""
    rnd = random.Random(seed)
    ox, oy, oz = origin
    ridge_w = size[0] * 1.2
    slope = rise / (span / 2)
    parts = []
    for i in range(count):
        y = oy + i * spacing
        for side in (-1, 1):
            o = rafter(f"{prefix}_r{i}{'L' if side < 0 else 'R'}", (ox + side * span / 2, oz),
                       ox + side * ridge_w / 2, slope, size[1], size[0], y, mat=mat,
                       roll_deg=rnd.uniform(-0.3, 0.3))
            parts.append(o)
    top_at_face = oz + slope * (span / 2 - ridge_w / 2)
    ridge = board(f"{prefix}_ridge", (ridge_w, spacing * (count - 1) + 0.3, size[1] * 1.3),
                  (ox, oy + spacing * (count - 1) / 2, top_at_face - size[1] * 1.3 / 2 + 0.01), mat=mat)
    parts.append(ridge)
    return parts
