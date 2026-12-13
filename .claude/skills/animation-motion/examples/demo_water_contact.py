"""Demo (PRIORITY BENCHMARK): water-contact choreography.

A gold star emblem dives toward the water, skims it twice and rises away.
What makes contact read as contact (each one measured by contact_qc.py):
  - the lowest point actually meets the surface on the planned frame
    (no hover, no plunge), computed from the evaluated mesh every frame
  - the water reacts ON that frame, AT that point: the surface is the
    analytic field in water.py (crater + travelling ring packet), whose
    sources are placed at the measured touch points
  - the object loses momentum: horizontal speed drops ~10 % per touch,
    spin slows 15 %, and the trailing edge kicks the nose up (+7 deg, damped)
  - the centre moves smoothly; the spin is phased so a TIP is the lowest
    point exactly on each contact frame (the tip strikes the water)
  - bounces decay: vertical restitution ~0.7 then ~0.75 (each rebound is
    slower than the arrival)
  - descent accelerates into the first touch (ease-in), never eases into it
variant=bad reproduces the STARBOY B09-B11 failure pattern for comparison:
constant speed, constant spin, the object passes 6 cm ABOVE the water at
the "contacts", and the ripples start 4 frames late.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_water_contact.py -- --out OUT [--render 1 --stage blocking] [--opt variant=bad]
QC:   python3 ../scripts/contact_qc.py OUT/track.json --object Emblem --out OUT/qc_contact
      python3 ../../cinematography/scripts/camera_qc.py OUT/track.json --camera Camera --subject Emblem --out OUT/qc_camera
"""
import math
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))
sys.path.insert(0, str(_HERE.parents[2] / "3d-modeling-materials" / "scripts"))
sys.path.insert(0, str(_HERE.parents[2] / "cinematography" / "scripts"))

import bpy  # noqa: E402
import mathutils  # noqa: E402
import numpy as np  # noqa: E402

import camera_rigs as R  # noqa: E402
import emblem_builder as EB  # noqa: E402
import water as W  # noqa: E402
from starframe import bl, demo, shapes  # noqa: E402
from starframe import easing as E  # noqa: E402

END = 120
FPS = 24
GRID_X, GRID_Y, STEP = (-18.0, 18.0), (-6.0, 12.0), 0.09


def water_meshes(mat):
    nx = int((GRID_X[1] - GRID_X[0]) / STEP) + 1
    ny = int((GRID_Y[1] - GRID_Y[0]) / STEP) + 1
    xs, ys = np.meshgrid(np.linspace(*GRID_X, nx), np.linspace(*GRID_Y, ny))
    me = bpy.data.meshes.new("WaterNear")
    verts = np.stack([xs.ravel(), ys.ravel(), np.zeros(xs.size)], axis=1)
    faces = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)
             for j in range(ny - 1) for i in range(nx - 1)]
    me.from_pydata(verts.tolist(), [], faces)
    for p in me.polygons:
        p.use_smooth = True
    near = bl.link(bpy.data.objects.new("WaterNear", me))
    bl.assign(near, mat)
    # flat far water around the detailed grid (a frame with a hole, no overlap)
    big = 600.0
    for n, (cx, cy, sx, sy) in enumerate([
            ((GRID_X[0] - big / 2) / 1, 0.5 * (GRID_Y[0] + GRID_Y[1]), big, big * 2),
            ((GRID_X[1] + big / 2), 0.5 * (GRID_Y[0] + GRID_Y[1]), big, big * 2),
            (0.0, GRID_Y[0] - big / 2, GRID_X[1] - GRID_X[0], big),
            (0.0, GRID_Y[1] + big / 2, GRID_X[1] - GRID_X[0], big)]):
        o = bl.plane(f"WaterFar{n}", 1.0, (cx, cy, 0.0))
        o.scale = (sx, sy, 1)
        bl.assign(o, mat)
    return near, xs.ravel(), ys.ravel(), W.edge_window(xs.ravel(), ys.ravel(), GRID_X, GRID_Y)


def build(a):
    bad = a.opts.get("variant", "good") == "bad"
    bl.reset(fps=FPS, frame_start=1, frame_end=END)
    bl.world(horizon=(0.78, 0.74, 0.68), zenith=(0.22, 0.34, 0.58), strength=1.0)
    water_mat = bl.principled("Water", base=(0.015, 0.035, 0.045), roughness=0.035)
    near, X, Y, WIN = water_meshes(water_mat)
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 3.5
    sun.angle = math.radians(1.2)
    sun.color = (1.0, 0.88, 0.72)
    so = bl.link(bpy.data.objects.new("Sun", sun))
    so.rotation_euler = (math.radians(-74), 0, math.radians(-12))   # low, behind the action: glints on ripples
    gold = bl.gold("Gold", roughness=0.2)
    em = EB.solid("Emblem", [shapes.star(5, 0.55, 0.23)], 0.09, bevel_width=0.008, mat=gold, z_offset=-0.045)
    dg = bpy.context.evaluated_depsgraph_get()
    ev = em.evaluated_get(dg)
    tmp = ev.to_mesh()
    V = np.array([v.co[:] for v in tmp.vertices])      # local verts incl. bevel
    ev.to_mesh_clear()

    frames = list(range(1, END + 1))
    contacts = [] if bad else [44, 72]
    plan_c = [44, 72]                                  # where the bad variant SHOULD have touched
    dip, L0, h_arc, L_end = 0.035, 1.3, 0.30, 0.45
    v0 = 4.2
    # horizontal speed: -10 % over 2 frames at each touch (smoothstep), integrated
    sp = []
    for f in frames:
        v = v0
        for c in contacts:
            v *= 1.0 - 0.10 * E.smoothstep(E.clamp01((f - c) / 2.0))
        sp.append(v)
    x = np.cumsum([0.0] + [s / FPS for s in sp[:-1]]) - 9.5

    def L_of(f):  # lowest-point height over the undisturbed surface
        c1, c2 = plan_c
        if bad:  # eases INTO each "contact" and floats 6 cm above the water
            if f <= c1:
                return 0.06 + (L0 - 0.06) * (1 - E.clamp01((f - 1) / (c1 - 1))) ** 2
            if f <= c2:
                return 0.06 + 0.05 * math.sin(math.pi * (f - c1) / (c2 - c1))
            return 0.06 + (L_end - 0.06) * E.ease_out_cubic((f - c2) / (END - c2))
        if f <= c1:
            u = (f - 1) / (c1 - 1)
            return -dip + (L0 + dip) * (1 - u * u)              # accelerating dive into the touch
        if f <= c2:
            v = (f - c1) / (c2 - c1)
            return -dip + 4 * h_arc * v * (1 - v)              # ballistic rebound arc
        return -dip + (L_end + dip) * E.ease_out_cubic((f - c2) / (END - c2))

    def react(f):  # nose-up reaction after each touch, peak at 3 frames, decays
        out = 0.0
        for n, c in enumerate(contacts):
            t = (f - c) / 3.0
            if t > 0:
                out += (7.0 if n == 0 else 5.0) * t * math.exp(1 - t)
        return out

    def rot(pitch, spin):
        return mathutils.Quaternion((0, 1, 0), -math.radians(pitch)) @ mathutils.Quaternion((0, 0, 1), math.radians(spin))

    # Lowest-point envelope: for a given pitch, the lowest any vertex can get
    # over one 72-deg symmetry period of spin, and the spin phase that achieves
    # it. The CENTRE follows the envelope (smooth); pinning the actual lowest
    # vertex instead made the centre kink every time another tip became lowest
    # (kicks every 11-12 frames = 72 deg at 150 deg/s, measured).
    pitches = np.arange(0.0, 30.01, 0.5)
    phases = np.arange(0.0, 72.0, 0.5)
    env, best = [], []
    for pt in pitches:
        zs = [float((V @ np.array(rot(pt, ph).to_matrix()).T)[:, 2].min()) for ph in phases]
        k = int(np.argmin(zs))
        env.append(zs[k])
        best.append(phases[k])

    def env_at(pt):
        return float(np.interp(pt, pitches, env))

    def phase_at(pt):
        return float(best[int(round(np.clip(pt, 0, 30) / 0.5))])

    rate_sp, spin = [], 0.0
    for f in frames:
        rate = 150.0
        for c in contacts:
            rate *= 1.0 - 0.15 * E.smoothstep(E.clamp01((f - c) / 2.0))
        rate_sp.append(spin)
        spin += rate / FPS
    spins = np.array(rate_sp)
    # phase the spin so a tip is at the low point exactly on each contact frame:
    # the tip strikes the water (small corrections, spread smoothly from the
    # previous contact so the spin rate never jumps)
    prev = 1
    for c in contacts:
        want = phase_at(9.0 + react(c))
        d = (want - spins[c - 1]) % 72.0
        d = d - 72.0 if d > 36.0 else d
        for i, f in enumerate(frames):
            spins[i] += d * E.smoothstep(E.clamp01((f - prev) / (c - prev)))
        prev = c
    plan, lowest = {}, []
    srcs = []
    for i, f in enumerate(frames):
        pitch = 9.0 + react(f)
        q = rot(pitch, spins[i])
        Vr = V @ np.array(q.to_matrix()).T
        k = int(np.argmin(Vr[:, 2]))
        lx, ly = x[i] + Vr[k, 0], Vr[k, 1]
        surf = float(W.swell(x[i], 0.0, W.t_of(f, FPS)))   # swell at the centre (smooth)
        zc = L_of(f) + surf - env_at(pitch)
        plan[f] = {"loc": (float(x[i]), 0.0, float(zc)), "rot": q}
        if f in plan_c:
            srcs.append({"frame": f + (4 if bad else 0), "x": float(lx), "y": float(ly),
                         "strength": 1.0 if f == plan_c[0] else 0.75})
    bl.bake(em, frames, lambda f: plan[f])
    water_plan = {"fps": FPS, "params": {}, "contacts": srcs}

    def deform(scene, *_):
        h = W.height(X, Y, scene.frame_current, water_plan, window=WIN)
        co = np.stack([X, Y, h], axis=1).astype(np.float32)
        near.data.vertices.foreach_set("co", co.ravel())
        near.data.update()
    bpy.app.handlers.frame_change_post.append(deform)

    # exact lowest vertex per frame from the evaluated, animated mesh (truth for QC)
    sc = bpy.context.scene
    for f in frames:
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        ev = em.evaluated_get(dg)
        me = ev.to_mesh()
        P = np.array([(ev.matrix_world @ v.co)[:] for v in me.vertices])
        ev.to_mesh_clear()
        lowest.append(P[int(np.argmin(P[:, 2]))].tolist())

    cam = bl.add_camera("Camera", lens=32, clip_end=2000)
    centres = [plan[f]["loc"] for f in frames]
    aims = R.smooth_follow([(c[0], c[1], 0.55 * c[2] + 0.1) for c in centres], FPS, 0.18)
    locs = R.smooth_follow([(0.45 * c[0], -8.5, 0.8 + 0.12 * c[2]) for c in centres], FPS, 0.35)
    bl.bake(cam, frames, lambda f: {"loc": locs[f - 1], "rot": R._aim_quat(locs[f - 1], aims[f - 1])})
    sc.frame_set(1)

    def after_stage(args):
        bpy.context.view_layer.material_override = None   # water must look like water even at blocking
    return {"name": "water_contact" + ("_bad" if bad else ""), "track": ["Camera", "Emblem"], "frames": frames,
            "extra": {"water": water_plan, "lowest": {"Emblem": lowest}, "planned_contacts": plan_c,
                      "variant": "bad" if bad else "good"},
            "after_stage": after_stage}


demo.main(build)
