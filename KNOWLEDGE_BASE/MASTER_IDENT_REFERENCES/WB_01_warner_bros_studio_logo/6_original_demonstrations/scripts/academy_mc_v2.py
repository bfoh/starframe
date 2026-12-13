"""STARFRAME academy, WB_01 masterclasses A/B/C: original exercises with generic geometry (no brand geometry).

    blender36 -b --factory-startup --python-exit-code 1 --python academy_mc.py -- \
        --mc A|B|C --look wb|eevee|cycles|id --out DIR [--res 480x270] [--frames all|1,60,144|1-144:2]
        [--samples N] [--blend PATH] [--track PATH] [--timing eased|linear] [--opt k=v ...]

Looks
  wb      Workbench clay blocking (GPU; the Director's 22 Nov 2026 academy brief: "Use Workbench or EEVEE blocking")
  eevee   EEVEE motion proof with the real lights and materials (GPU, same brief)
  cycles  Cycles CPU look-dev stills (studio 'lookdev' preset, 960x540, 96 spp)
  id      Workbench flat white-on-black mask of the subject (for shape / light measurements)
Every render goes through bl.render_frames (resolution guard, per-frame log). Run under nice -n 19.

MC-A The Sculptural Discovery (6 s): a stepped, lathe-turned bronze medallion revealed by a grazing strip light that
      turns from behind the face plane (only riser edges glint) to 40 deg in front, while the camera drifts out of a
      macro view into a three-quarter view. Cards TC-03, TC-04, TC-08, TC-12.
MC-B The Monumental Camera (8 s): eye-height start behind a 1.8 m figure, crane up over a 38 m monolith to a field of
      monoliths fading into mist; min-jerk guide + critically damped follow (smooth start, exponential arrival).
      --timing linear gives the constant-speed comparison. Cards TC-01, TC-05, TC-10.
MC-C The Recognition Moment (7 s): four fragments at different depths (homothety about the viewpoint H) form one
      original ring-and-disc mark only from H. A light AT H throws the complete mark as a shadow on the back wall
      before the camera arrives; the camera's critically damped arrival closes the fragments onto their own shadow;
      a slowly drifting wall wash keeps the locked hold alive. Cards TC-03, TC-05, TC-06, TC-07, TC-09.
"""
import json
import math
import pathlib
import sys
import time

import bmesh
import bpy
from mathutils import Vector

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe import bl, easing as E  # noqa: E402

FPS = 24


def srgb(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


# ------------------------------------------------------------------ args
def parse():
    a = bl.args_after_dashes()
    o = {"look": "eevee", "res": None, "frames": "all", "samples": None, "blend": None, "track": None,
         "timing": "eased", "opt": {}}
    i = 0
    while i < len(a):
        k = a[i].lstrip("-")
        if k == "opt":
            kk, vv = a[i + 1].split("=", 1)
            o["opt"][kk] = vv
        else:
            o[k] = a[i + 1]
        i += 2
    return o


def frame_list(spec, n):
    if spec == "all":
        return list(range(1, n + 1))
    out = []
    for part in spec.split(","):
        if "-" in part:
            rng, _, st = part.partition(":")
            a, b = rng.split("-")
            out += list(range(int(a), int(b) + 1, int(st or 1)))
        else:
            out.append(int(part))
    return out


# ------------------------------------------------------------------ geometry helpers
def revolve(name, prof, seg=192):
    bm = bmesh.new()
    rings = []
    for k in range(seg):
        ang = 2 * math.pi * k / seg
        ca, sa = math.cos(ang), math.sin(ang)
        rings.append([bm.verts.new((r * ca, r * sa, z)) for r, z in prof])
    n = len(prof)
    for k in range(seg):
        r0, r1 = rings[k], rings[(k + 1) % seg]
        for j in range(n):
            j1 = (j + 1) % n
            bm.faces.new((r0[j], r0[j1], r1[j1], r1[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    o = bl.mesh_obj(name, bm)
    o.data.use_auto_smooth = True
    o.data.auto_smooth_angle = math.radians(30)
    return o


def arc_poly(r_out, r_in, a0, a1, n=96):
    a0, a1 = math.radians(a0), math.radians(a1)
    outer = [(r_out * math.cos(a0 + (a1 - a0) * i / n), r_out * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    inner = [(r_in * math.cos(a1 - (a1 - a0) * i / n), r_in * math.sin(a1 - (a1 - a0) * i / n)) for i in range(n + 1)]
    return [outer + inner]


def disc_poly(r, cx=0.0, cy=0.0, n=96):
    return [[(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]]


def solid_from_polys(name, polys, depth, bevel):
    o = bl.curve_from_polys(name, polys, extrude=depth / 2 - bevel, bevel=bevel, bevel_res=3)
    o = bl.to_mesh(o, name=name)
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.use_auto_smooth = True
    o.data.auto_smooth_angle = math.radians(35)
    return o


# ------------------------------------------------------------------ materials
def _nodes(m):
    nt = m.node_tree
    return nt, nt.nodes, nt.links, nt.nodes["Principled BSDF"]


def metal_lathe(name, base, rough, freq=40.0, bump=0.25):
    """Metal with fine concentric lathe rings (local XY radius): visible only in grazing light."""
    m = bl.principled(name, base=base, metallic=1.0, roughness=rough)
    nt, N, L, bsdf = _nodes(m)
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    comb = N.new("ShaderNodeCombineXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    L.new(sep.outputs["X"], comb.inputs["X"])
    L.new(sep.outputs["Y"], comb.inputs["Y"])
    ln = N.new("ShaderNodeVectorMath")
    ln.operation = "LENGTH"
    L.new(comb.outputs[0], ln.inputs[0])
    mul = N.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = 2 * math.pi * freq
    L.new(ln.outputs["Value"], mul.inputs[0])
    sn = N.new("ShaderNodeMath")
    sn.operation = "SINE"
    L.new(mul.outputs[0], sn.inputs[0])
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    bp.inputs["Distance"].default_value = 0.002
    L.new(sn.outputs[0], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], bsdf.inputs["Normal"])
    return m


def jointed(name, base, rough, spec=0.3, courses=None, joint=0.02, dark=0.45, coords="Object"):
    """Dielectric with dark joint lines every `courses` = {axis: spacing} metres (axis in 'XYZ')."""
    m = bl.principled(name, base=base, roughness=rough)
    nt, N, L, bsdf = _nodes(m)
    bsdf.inputs["Specular"].default_value = spec
    if courses:
        tc = N.new("ShaderNodeTexCoord")
        sep = N.new("ShaderNodeSeparateXYZ")
        L.new(tc.outputs[coords], sep.inputs[0])
        acc = None
        for ax, sp in courses.items():
            dv = N.new("ShaderNodeMath")
            dv.operation = "DIVIDE"
            dv.inputs[1].default_value = sp
            L.new(sep.outputs[ax], dv.inputs[0])
            fr = N.new("ShaderNodeMath")
            fr.operation = "FRACT"
            L.new(dv.outputs[0], fr.inputs[0])
            lt = N.new("ShaderNodeMath")
            lt.operation = "LESS_THAN"
            lt.inputs[1].default_value = joint / sp
            L.new(fr.outputs[0], lt.inputs[0])
            if acc is None:
                acc = lt
            else:
                mx = N.new("ShaderNodeMath")
                mx.operation = "MAXIMUM"
                L.new(acc.outputs[0], mx.inputs[0])
                L.new(lt.outputs[0], mx.inputs[1])
                acc = mx
        mix = N.new("ShaderNodeMixRGB")
        mix.blend_type = "MULTIPLY"
        mix.inputs["Color1"].default_value = (*base, 1)
        mix.inputs["Color2"].default_value = (dark, dark, dark, 1)
        L.new(acc.outputs[0], mix.inputs["Fac"])
        L.new(mix.outputs[0], bsdf.inputs["Base Color"])
    return m


# ------------------------------------------------------------------ animation helpers
def bake_camera(cam, frames, pose):
    """pose(f) -> (location, target, roll_deg). Keys every frame, LINEAR, quaternion sign kept continuous."""
    prev = None
    for f in frames:
        loc, tgt, roll = pose(f)
        cam.location = loc
        bpy.context.view_layer.update()
        q = bl.look_at(cam, tgt, roll_deg=roll)
        if prev is not None and prev.dot(q) < 0:
            q.negate()
            cam.rotation_quaternion = q
        prev = q.copy()
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
    for fc in cam.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"


def key_light(obj, frames, fn):
    """fn(f) -> dict(energy=, location=, target=)."""
    for f in frames:
        d = fn(f)
        if "location" in d:
            obj.location = d["location"]
            bpy.context.view_layer.update()
            obj.keyframe_insert("location", frame=f)
        if "target" in d:
            q = bl.look_at(obj, d["target"])
            obj.keyframe_insert("rotation_quaternion", frame=f)
        if "energy" in d:
            obj.data.energy = d["energy"]
            obj.data.keyframe_insert("energy", frame=f)
    for ad in (obj.animation_data, obj.data.animation_data):
        if ad and ad.action:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"


def arrival_profile(n, t_guide, omega, timing="eased"):
    """Per-frame progress 0..1 for frames 1..n. eased: min-jerk guide over t_guide s followed by a critically damped
    spring (zeta 1): smooth start, exponential arrival, last frames exact (spring_follow). linear: constant speed."""
    if timing == "linear":
        return [min(1.0, i / (t_guide * FPS)) for i in range(n)]
    # v2: let the critically damped follower finish on its own, then scale by its last value. A critically damped
    # follower of a monotone guide is a positive-weighted average of past guide values, so it never overshoots and
    # the scaled curve still only decelerates while landing exactly on 1.0. (v1 used exact_end_frames=8, which pushed
    # the 0.2 % residual into the last 8 frames: speed rose 0.033 -> 0.076 m/s at frames 184-187, VERIFIED.)
    x = E.spring_follow(lambda t: E.min_jerk(t / t_guide), n, fps=FPS, omega=omega, zeta=1.0, exact_end_frames=0)
    return [v / x[-1] for v in x]


def bezier(p0, p1, p2, p3, s):
    u = 1 - s
    return Vector(p0) * u ** 3 + Vector(p1) * 3 * u * u * s + Vector(p2) * 3 * u * s * s + Vector(p3) * s ** 3


# ------------------------------------------------------------------ MC-A
def build_A(o):
    N = 144
    sc = bl.reset(fps=FPS, frame_start=1, frame_end=N)
    c = 0.035
    tiers = [(3.0, 2.70, 1.20), (2.70, 2.15, 0.90), (2.15, 1.60, 0.60), (1.60, 1.05, 0.30), (1.05, 0.45, 0.05)]
    # (r, z) loop, outer back -> rim -> terraces stepping DOWN towards the bore -> bore -> back (closed by the revolve)
    prof = [(3.0, -0.40), (3.0, 1.20 - c), (3.0 - c, 1.20)]
    for i, (r_out, r_in, z) in enumerate(tiers):
        if i > 0:
            prof.append((r_out, z))                    # concave foot of the riser above
        prof += [(r_in + c, z), (r_in, z - c)]         # tread, then 45-degree chamfer onto the riser below
    prof.append((0.45, -0.40))
    med = revolve("Medallion", prof, seg=256)
    med.rotation_euler = (math.radians(90), 0, 0)
    C = Vector((0, 0, 3.4))
    med.location = C
    bl.assign(med, metal_lathe("Bronze", srgb((0.55, 0.40, 0.27)), float(o["opt"].get("rough", 0.30)), freq=36, bump=0.35))
    cradle = bl.box("Cradle", size=(2.4, 1.6, 0.9), location=(0, -0.3, 0.15))
    bl.assign(cradle, jointed("Basalt", srgb((0.10, 0.10, 0.11)), 0.55, spec=0.4))
    fl = bl.plane("Floor", size=120)
    bl.assign(fl, bl.principled("FloorDark", base=srgb((0.030, 0.030, 0.034)), roughness=0.38))
    bl.world(color=srgb((0.004, 0.004, 0.006)))
    frames = list(range(1, N + 1))
    # grazing strip: turns about the vertical through C from 1.5 deg to 40 deg in front of the face plane
    graze = bl.area_light("Graze", 1.0, (10, 0, 3.6), target=tuple(C), size=0.5, size_y=8.0, color=(1.0, 0.93, 0.84))
    gE = float(o["opt"].get("graze", 6000))

    def gfn(f):
        # +1.5 deg: rays skimming over the far rim reach only the outermost riser; each smaller riser is lit in turn as
        # the angle rises (riser at radius r lit once tan(phi) >= (1.2 - z_top(r)) / (3 + r), all by ~12.5 deg)
        s = E.min_jerk((f - 1) / 120)
        phi = math.radians(1.5 + 48.5 * s)
        d = 10.0
        R = C + Vector((0, -1.2, 0))      # pivot on the RIM's front plane (the rim stands 1.2 m proud of C)
        return {"location": (R.x + d * math.cos(phi), R.y - d * math.sin(phi), R.z + 0.4), "target": tuple(R), "energy": gE}
    key_light(graze, frames, gfn)
    rim = bl.area_light("Rim", float(o["opt"].get("rim", 900)), (-6, 7, 9), target=tuple(C), size=3.0, color=(0.75, 0.85, 1.0))
    fill = bl.area_light("Fill", 1.0, (9, -12, 9), target=tuple(C), size=6.0, size_y=4.0, color=(1.0, 0.97, 0.92))
    fE = float(o["opt"].get("fill", 3000))
    key_light(fill, frames, lambda f: {"energy": fE * E.min_jerk((f - 96) / 40)})
    cam = bl.add_camera("Cam", lens=40, location=(-1.3, -2.2, 2.4), target=(-2.2, -0.6, 2.7))
    cam.data.clip_start = 0.05
    prog = [E.min_jerk((f - 1) / 131) for f in frames]
    P0, P1, P2, P3 = (-1.3, -2.2, 2.4), (0.0, -5.0, 2.5), (7.0, -10.5, 3.6), (10.5, -12.5, 4.4)
    T0, T1 = Vector((-2.2, -0.6, 2.7)), Vector((0.0, -0.4, 3.3))
    bake_camera(cam, frames, lambda f: (bezier(P0, P1, P2, P3, prog[f - 1]), T0.lerp(T1, prog[f - 1]), 0.0))
    return dict(N=N, subject=["Medallion"], marks=[96, 132], plan={
        "beats": [[1, 30, "edges only: riser arcs glint, treads dark"], [30, 96, "light turns in, lathe rings and treads appear, camera pulls out of macro"],
                  [96, 132, "fill opens the whole form; three-quarter view"], [133, 144, "hold"]],
        "camera": "40 mm constant; min-jerk over frames 1-132 along a Bezier from 1.8 m off the terraces to 16.3 m at 40 deg azimuth",
        "light": "graze strip 0.5x8 m turning +1.5 -> +50 deg off the rim plane about C over frames 1-120 (min-jerk); terraces light from the outside in; cool rim; 6x4 m fill from front-right-above fades in 96-136"})


# ------------------------------------------------------------------ MC-B
def build_B(o):
    N = 192
    sc = bl.reset(fps=FPS, frame_start=1, frame_end=N)
    stone = jointed("Stone", srgb((0.46, 0.43, 0.39)), 0.85, spec=0.25, courses={"Z": 1.5, "X": 3.0}, joint=0.03, dark=0.55)
    pav = jointed("Paving", srgb((0.42, 0.40, 0.37)), 0.8, spec=0.2, courses={"X": 1.0, "Y": 1.0}, joint=0.03, dark=0.5)
    podium_z = 12 * 0.17
    mono = bl.box("Monolith", size=(12, 3, 36), location=(0, 0, podium_z + 18))
    bl.assign(mono, stone)
    pod = bl.box("Podium", size=(20, 10, podium_z), location=(0, -1, podium_z / 2))
    bl.assign(pod, stone)
    for i in range(12):                                   # 12 risers of 0.17 m, treads 0.40 m
        h = (i + 1) * 0.17
        y0 = -6.0 - (12 - i) * 0.40
        st = bl.box(f"Step_{i:02d}", size=(16, -6.0 - y0, h), location=(0, (y0 - 6.0) / 2, h / 2))
        bl.assign(st, stone)
    plaza = bl.plane("Plaza", size=6000)
    bl.assign(plaza, pav)
    far = []                                              # an avenue of repeats receding into mist (scale by repetition)
    for i in range(10):
        y = 140 * 1.35 ** i
        for side in (-1, 1):
            sc_ = (0.9, 1.1, 1.0, 1.15, 0.95)[(i + (side > 0)) % 5]
            x = side * (36 + 0.02 * y)
            m = bl.box(f"Far_{i:02d}_{'LR'[side > 0]}", size=(12 * sc_, 3 * sc_, 36 * sc_), location=(x, y, 18 * sc_))
            bl.assign(m, stone)
            far.append(m.name)
    fig_mat = bl.principled("Figure", base=srgb((0.06, 0.06, 0.07)), roughness=0.7)
    body = bl.cylinder("Figure", radius=0.22, depth=1.45, location=(2.5, -22, 0.725), segments=24)
    head = bl.cylinder("FigureHead", radius=0.11, depth=0.24, location=(2.5, -22, 1.60), segments=16)
    for ob in (body, head):
        bl.assign(ob, fig_mat)
    bl.world(horizon=srgb((0.66, 0.69, 0.74)), zenith=srgb((0.20, 0.27, 0.42)), strength=float(o["opt"].get("sky", 1.0)))
    ld = bpy.data.lights.new("Sun", "SUN")
    ld.energy = float(o["opt"].get("sun", 4.5))
    ld.color = (1.0, 0.84, 0.66)
    ld.angle = math.radians(1.0)
    sun = bl.link(bpy.data.objects.new("Sun", ld))
    to_sun = Vector((-0.75, 0.55, 0.28)).normalized()     # sun behind-left, ~15 deg up: left faces warm, fronts in shade
    sun.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()
    w = bpy.context.scene.world
    w.mist_settings.start, w.mist_settings.depth, w.mist_settings.falloff = 30.0, 1100.0, "QUADRATIC"
    frames = list(range(1, N + 1))
    cam = bl.add_camera("Cam", lens=24, location=(4, -34, 1.6), target=(0, 0, 8))
    cam.data.clip_start = 0.1
    cam.data.clip_end = 8000
    prog = arrival_profile(N, 5.0, float(o["opt"].get("omega", 2.2)), o["timing"])
    B0, B1, B2, B3 = (4, -34, 1.6), (4, -34, 6.0), (-10, -31, 22), (-14, -30, 28)
    yaw0, pitch0 = math.degrees(math.atan2(-4.0, 34.0)), math.degrees(math.atan2(6.4, 34.2))
    yaw1, pitch1 = math.degrees(math.atan2(10.0, 630.0)), math.degrees(math.atan2(-20.0, 630.0))
    bank = float(o["opt"].get("bank", 0.0))

    def pose(f):
        s = prog[f - 1]
        p = bezier(B0, B1, B2, B3, s)
        yaw, pitch = math.radians(yaw0 + (yaw1 - yaw0) * s), math.radians(pitch0 + (pitch1 - pitch0) * s)
        dirv = Vector((math.sin(yaw) * math.cos(pitch), math.cos(yaw) * math.cos(pitch), math.sin(pitch)))
        return p, p + dirv * 100.0, bank * math.sin(math.pi * s)
    bake_camera(cam, frames, pose)
    return dict(N=N, subject=["Monolith", "Figure"], static=far[:4] + ["Figure"], marks=[], mist=True, plan={
        "beats": [[1, 30, "eye height beside a 1.7 m figure: the monolith's top is out of frame"],
                  [30, 120, "crane up and drift left past the monolith's corner"],
                  [120, 192, "the avenue of monoliths opens beyond it into mist; the giant stays as a frame-right foreground; exponential arrival"]],
        "camera": f"24 mm constant; Bezier (4,-34,1.6) -> (-14,-30,28); yaw {yaw0:.1f} -> {yaw1:.1f} deg, pitch {pitch0:.1f} -> {pitch1:.1f} deg; "
                  f"timing {o['timing']} (eased: min-jerk guide 5 s + critically damped follow, omega {o['opt'].get('omega', 2.2)})",
        "light": "sun behind-left ~15 deg up (warm): left faces lit, front faces in shade; sky gradient; mist 30 -> 1130 m quadratic"})


# ------------------------------------------------------------------ MC-C
H = Vector((0.0, -40.0, 6.0))
M = Vector((0.0, 0.0, 6.0))


def place_part(o, k):
    o.rotation_euler = (math.radians(90), 0, 0)
    o.scale = (k, k, k)
    o.location = H + k * (M - H)


def build_C(o):
    N = 168
    sc = bl.reset(fps=FPS, frame_start=1, frame_end=N)
    # The view light sits on the axis 2 m behind H, so each fragment is lit by 1/d^2 with d = 2 + 40k and would
    # betray its depth by brightness alone. --opt equalize=1 (default) scales each fragment's albedo by (d/d_max)^2
    # so all four read as one surface from H (a forced-perspective painting trick; documented as such).
    eq = o["opt"].get("equalize", "1") == "1"
    LE = float(o["opt"].get("light_behind", 0.5))   # view light this far behind H on the axis (v1: 2.0)
    parts = []
    for name, polys, dy, depth in (
            # v2 mark: a ring with two openings (15-75 deg holds the dot; 205-235 deg separates the arcs), so the
            # depth split happens at a gap and no butt joint is visible from H (v1's 195-deg joint showed as a line)
            ("ArcA", arc_poly(4.0, 2.9, 75, 205), 0.0, 1.0),
            ("ArcB", arc_poly(4.0, 2.9, 235, 375), 9.0, 1.0),
            ("Disc", disc_poly(1.5), -14.0, 0.8),
            ("Dot", disc_poly(0.55, 3.45 * math.cos(math.radians(45)), 3.45 * math.sin(math.radians(45))), 18.0, 0.8)):
        k = (40.0 + dy) / 40.0
        ob = solid_from_polys(name, polys, depth=depth, bevel=0.06)
        place_part(ob, k)
        a = 0.85 * ((LE + 40 * k) / (LE + 40 * 1.45)) ** 2 if eq else 0.62
        bl.assign(ob, bl.principled(f"Stone_{name}", base=srgb((a, a * 0.975, a * 0.93)), roughness=0.42))
        parts.append(ob)
    wall = bl.plane("Wall", size=200, location=(0, 30, 0))
    wall.rotation_euler = (math.radians(90), 0, 0)
    wall.location = (0, 30, 20)
    bl.assign(wall, bl.principled("Plaster", base=srgb((0.23, 0.23, 0.24)), roughness=0.9))
    fl = bl.plane("Floor", size=300)
    bl.assign(fl, bl.principled("FloorC", base=srgb((0.05, 0.05, 0.055)), roughness=0.5))
    bl.world(color=srgb((0.006, 0.007, 0.010)))
    frames = list(range(1, N + 1))
    # the viewpoint light: a spot on the H-M axis LE m behind H, aimed at M; its shadow of the parts is the whole mark
    # (shadow/fragment mismatch at the ring edge ~ 2.9 * (1 - (70+LE)/(LE+40) / 1.75): 0.06 m at LE 2, 0.015 m at 0.5)
    spot = bl.spot_light("ViewLight", 1.0, tuple(H + Vector((0, -LE, 0))), target=tuple(M), spot_deg=34, blend=0.35,
                         radius=0.04, color=(1.0, 0.95, 0.88))
    sE = float(o["opt"].get("spot", 2.2e5))
    key_light(spot, frames, lambda f: {"energy": sE * E.min_jerk((f - 18) / 36)})
    graze = bl.area_light("SideGraze", float(o["opt"].get("graze", 3000)), (-16, -4, 7.5), target=(0, -3, 6), size=0.8, size_y=10.0,
                          color=(0.80, 0.86, 1.0))
    wash = bl.area_light("WallWash", 1.0, (-8, 22, 6), target=(-8, 30, 9), size=14.0, size_y=8.0, color=(1.0, 0.80, 0.62))
    wE = float(o["opt"].get("wash", 1800))
    key_light(wash, frames, lambda f: {"energy": wE, "location": (-9 + 6 * (f - 1) / (N - 1), 22, 6),
                                       "target": (-9 + 6 * (f - 1) / (N - 1), 30, 9)})
    cam = bl.add_camera("Cam", lens=50, location=(14, -26, 4), target=tuple(M))
    cam.data.clip_start = 0.1
    prog = arrival_profile(N, 3.0, float(o["opt"].get("omega", 2.6)), o["timing"])
    az0, d0, z0 = math.radians(float(o["opt"].get("az0", 22))), 30.0, 4.0
    aim0 = Vector((-1.0, -3.0, 0.0))     # v2: opening aim offset (fades out with progress): all fragments start in frame

    def pose(f):
        s = prog[f - 1]
        az, dist, z = az0 * (1 - s), d0 + (40.0 - d0) * s, z0 + (6.0 - z0) * s
        loc = Vector((dist * math.sin(az), -dist * math.cos(az), z))
        return loc, M + aim0 * (1 - s), 0.0
    bake_camera(cam, frames, pose)
    return dict(N=N, subject=["ArcA", "ArcB", "Disc", "Dot"], marks=[18, 54], plan={
        "beats": [[1, 18, "fragments in side light only: abstract"], [18, 54, "the viewpoint light comes on: the complete mark appears as a shadow on the wall"],
                  [18, 100, "camera arrives at H (critically damped): fragments close onto their shadow"], [100, 168, "locked hold, wall wash drifts slowly"]],
        "camera": f"50 mm constant; orbit {o['opt'].get('az0', 22)} deg -> 0 about M, aim offset (-1,-3,0) -> 0, distance 30 -> 40 m, z 4 -> 6; min-jerk guide 3 s + critically damped follow",
        "light": "spot on the axis 0.5 m behind H, 0 -> on over frames 18-54 (fragment albedo equalised for 1/d^2); cool side graze strip; warm wall wash drifting 6 m over 7 s"})


# ------------------------------------------------------------------ looks
def look_eevee(sc, res, samples, mist):
    import os
    if os.environ.get("SF_ALLOW_GPU_PREVIEW") != "1":
        raise PermissionError("EEVEE uses the GPU: set SF_ALLOW_GPU_PREVIEW=1 (academy brief 22 Nov 2026: "
                              "'Use Workbench or EEVEE blocking')")
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    ev = sc.eevee
    ev.taa_render_samples = samples or 24
    ev.use_gtao = True
    ev.gtao_distance = 0.4
    ev.use_ssr = True
    ev.use_ssr_refraction = False
    ev.use_soft_shadows = True
    ev.shadow_cube_size = "2048"
    ev.shadow_cascade_size = "4096"
    ev.use_bloom = False
    ev.use_motion_blur = True
    ev.motion_blur_shutter = 0.5
    vt = sc.view_settings
    vt.view_transform, vt.look = "Filmic", "Medium High Contrast"
    sc.render.image_settings.file_format = "PNG"
    if mist:
        mist_comp(sc)
    return {"stage": "eevee_motion_proof", "engine": "BLENDER_EEVEE", "res": list(res), "taa_samples": ev.taa_render_samples,
            "motion_blur_shutter": 0.5, "blender": bpy.app.version_string}


def mist_comp(sc, color=None):
    bpy.context.view_layer.use_pass_mist = True
    sc.use_nodes = True
    nt = sc.node_tree
    nt.nodes.clear()
    rl = nt.nodes.new("CompositorNodeRLayers")
    mix = nt.nodes.new("CompositorNodeMixRGB")
    mix.inputs[2].default_value = (*(color or srgb((0.60, 0.64, 0.70))), 1)
    ramp = nt.nodes.new("CompositorNodeMath")
    ramp.operation = "MULTIPLY"
    ramp.inputs[1].default_value = 0.85
    out = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Mist"], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], mix.inputs[0])
    nt.links.new(rl.outputs["Image"], mix.inputs[1])
    nt.links.new(mix.outputs[0], out.inputs[0])


def look_id(sc, res, subject):
    import os
    if os.environ.get("SF_ALLOW_GPU_PREVIEW") != "1":
        raise PermissionError("Workbench ID masks use the GPU: set SF_ALLOW_GPU_PREVIEW=1 (academy brief 22 Nov 2026)")
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sh = sc.display.shading
    sh.light = "FLAT"
    sh.color_type = "OBJECT"
    sh.show_shadows = False
    sh.show_cavity = False
    sc.display.render_aa = "OFF"
    for ob in bpy.data.objects:
        if ob.type == "MESH":
            ob.color = (1, 1, 1, 1) if ob.name in subject else (0, 0, 0, 1)
    w = bpy.data.worlds.new("IDWorld")
    w.use_nodes = False
    w.color = (0, 0, 0)
    sc.world = w
    vt = sc.view_settings
    vt.view_transform, vt.look = "Standard", "None"
    sc.use_nodes = False
    sc.render.image_settings.file_format = "PNG"
    sc.render.dither_intensity = 0.0
    return {"stage": "id_mask", "engine": "BLENDER_WORKBENCH", "res": list(res)}


def main():
    o = parse()
    build = {"A": build_A, "B": build_B, "C": build_C}[o["mc"]]
    info = build(o)
    sc = bpy.context.scene
    res = tuple(int(v) for v in o["res"].split("x")) if o["res"] else None
    if o["look"] == "wb":
        settings = bl.set_stage("blocking_wb", res=res or (480, 270))
        sc.display.shading.show_shadows = True
    elif o["look"] == "eevee":
        settings = look_eevee(sc, res or (480, 270), int(o["samples"]) if o["samples"] else None, info.get("mist"))
    elif o["look"] == "cycles":
        settings = bl.set_stage("lookdev", res=res, samples=int(o["samples"]) if o["samples"] else None)
        if info.get("mist"):
            mist_comp(sc)
    elif o["look"] == "id":
        settings = look_id(sc, res or (480, 270), info["subject"])
    if o["blend"]:
        bl.save(o["blend"])
        print("SF_BLEND", o["blend"])
    if o["track"]:
        names = ["Cam"] + info["subject"] + [n for n in info.get("static", []) if n not in info["subject"]]
        bl.export_track(o["track"], names, extra={"marks": info["marks"], "plan": info["plan"], "timing": o["timing"],
                                                   "mc": o["mc"], "opts": o["opt"]})
        print("SF_TRACK", o["track"])
    if o["frames"] != "none":
        frames = frame_list(o["frames"], info["N"])
        t = time.time()
        log = bl.render_frames(o["out"], frames=frames, settings=settings)
        print("SF_DONE", len(log["frames"]), "frames", round(time.time() - t, 1), "s median", log.get("median_s_per_frame"))
    if o.get("out"):
        pathlib.Path(o["out"]).mkdir(parents=True, exist_ok=True)
        with open(pathlib.Path(o["out"]) / "plan.json", "w") as fh:
            json.dump({"mc": o["mc"], "look": o["look"], "timing": o["timing"], "opts": o["opt"], **info["plan"]}, fh, indent=1)


if __name__ == "__main__":
    main()
