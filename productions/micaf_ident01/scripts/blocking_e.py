"""Direction E 'FIRST LIGHT': the animated blocking proof (the board made to move).

Blender 3.6, Cycles CPU, headless. Run from the production folder, one job at a time, under nice, with E's own gates
(export SF_GATES=$PWD/direction_e/gates.json: the production gates.json holds v14's approvals, which are not E's):

  nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/blocking_e.py -- \
      --out stages/blocking/E_v01 --plan                       # cameras, tracks, cut list, per-frame state; no render
  ... -- --out stages/blocking/E_v01 --frames 20,96,97,250     # a few frames
  ... -- --out stages/blocking/E_v01 --every 2 [--offset 1]    # every 2nd frame (pass 1), then the rest (--offset 2)

The scene, the field, the heat and the beams are the board's (storyboard/scripts/sb_e_firstlight.py, imported, not
copied), so the film and the board agree. This file adds only TIME: the four shots' cameras, the light's schedule and
the stop-down. Per frame it writes raw/F####.png, its 16-bit depth and its beams (the board's format); the 2D beam
pass, the flash veil and the fade are added afterwards by scripts/blocking_e_post.py (system python).

Shots (24 fps, frame f is t = (f - 1) / 24; cuts on the kept track's 120 BPM grid, every 0.5 s):
  S1a  f1-96    0.0-4.0   low in the outer rows, a slow push toward the sunrise; the outermost mirror turns over
                          first and, as it settles, throws the sun into the lens. The camera ENDS ON the mirror's
                          reflected ray (solved, not posed), so the flash is the mirror's real turn.
  S1b  f97-168  4.0-7.0   a hidden cut inside the white: out of the flash, beside that first beam, looking along it
                          to the stele; the wave of turning mirrors runs away from us; rise and swing left (the fan).
  S2   f169-192 7.0-8.0   cut: from the M's own face, looking out (a thousand suns); dead still.
  S3   f193-432 8.0-18.0  cut: constant 85 mm, face on. Close on the M's right edge as it kindles; pull back on log
                          distance (min-jerk, landing) to the lock-up at 12.0; stop down 12.0-13.15; type fades in;
                          hold; type out; the M cools left to right to black.
"""
import json
import math
import os
import pathlib
import shutil
import sys
import time

import bpy
from mathutils import Vector

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "storyboard" / "scripts"))
import sb_e_firstlight as E  # noqa: E402  (the board's scene; its main() does not run on import)
from starframe import bl  # noqa: E402

FPS = 24
N = 432                                     # 18.0 s
SHOTS = [("S1a", 1, 96), ("S1b", 97, 168), ("S2", 169, 192), ("S3", 193, 432)]
T_CUT1, T_CUT2, T_CUT3 = 4.0, 7.0, 8.0
T_LAND = 12.0
EV_END, T_EV0, T_EV1 = -10.0, 12.0, 13.15   # the stop-down
TYPE_IN = (13.15, 14.40)                    # display-linear fade (name fully readable 14.4 s = 80 %)
TYPE_OUT = (16.70, 17.20)
COOL = (17.00, 17.95)                       # the M cools to true black (right edge reaches 600 K at 17.95 s)
FLASH_D = 19.6                              # m from the first mirror to the lens at the flash
FLASH_PSI0 = 1.6                            # deg: the veil's width (about the mirror's apparent half-height)


def tf(f):
    return (f - 1) / FPS


def mj(u):
    return E.mj(u)


def clamp01(u):
    return max(0.0, min(1.0, u))


def lerp(a, b, s):
    return a + (b - a) * s


def vlerp(a, b, s):
    return Vector(a).lerp(Vector(b), s)


def dirvec(yaw_deg, pitch_deg):
    """yaw 0 = +Y (toward the stele), positive to the right (+X); pitch up positive."""
    y, p = math.radians(yaw_deg), math.radians(pitch_deg)
    return Vector((math.sin(y) * math.cos(p), math.cos(y) * math.cos(p), math.sin(p)))


def shot_of(f):
    for name, a, b in SHOTS:
        if a <= f <= b:
            return name
    raise ValueError(f)


# ------------------------------------------------------------------ the first mirror's sweep (exact)
def hero_index(mirrors):
    return min(range(len(mirrors)), key=lambda i: mirrors[i]["raw"])


def hero_ray(m, t):
    """The first mirror's reflected sun ray at time t (None while its glass is away from the sun)."""
    n = E.mirror_normal(m, E.progress(m, t))
    d = -E.S_VEC
    if d.dot(n) >= 0.0:
        return None
    return (d - 2 * d.dot(n) * n).normalized()


def psi_deg(m, t, cam_loc):
    """Angle between the first mirror's reflected ray and the direction from it to the lens."""
    r = hero_ray(m, t)
    if r is None:
        return 180.0
    v = (Vector(cam_loc) - m["c"]).normalized()
    return math.degrees(math.acos(max(-1.0, min(1.0, r.dot(v)))))


# ------------------------------------------------------------------ cameras
class Cams:
    def __init__(self, mirrors):
        self.m = mirrors[hero_index(mirrors)]
        r = hero_ray(self.m, T_CUT1)
        self.L1a_end = self.m["c"] + r * FLASH_D      # on the first mirror's ray at 4.0 s
        self.lock = E.LOCK
        self.D = (Vector(E.LOCK["tgt"]) - Vector(E.LOCK["loc"])).normalized()
        self.dist_lock = (E.M_FRONT - E.LOCK["loc"][1]) / self.D.y

    def at(self, t):
        if t < T_CUT1:                                   # S1a: ease-in sine push, toward the sun
            u = clamp01(t / T_CUT1)
            s = 1.0 - math.cos(0.5 * math.pi * u)
            loc = vlerp((0.6, -176.0, 6.6), self.L1a_end, s)     # 35 m over four sleeping rows
            pitch = lerp(-1.5, -7.0, mj(u))
            tgt = loc + dirvec(180.0, pitch) * 100.0
            return dict(loc=tuple(loc), tgt=tuple(tgt), lens=35.0, shot="S1a")
        if t < T_CUT2:                                   # S1b: rise early, swing late (still moving at the cut)
            u = clamp01((t - T_CUT1) / 3.4)
            s_x = mj(u)
            s_z = 1.0 - (1.0 - u) ** 2.2
            s_y = mj(u)
            L0, L1 = Vector((1.8, -225.5, 7.2)), Vector((-70.0, -236.0, 42.0))
            loc = Vector((lerp(L0.x, L1.x, s_x), lerp(L0.y, L1.y, s_y), lerp(L0.z, L1.z, s_z)))
            tgt = vlerp((0.0, -20.0, 30.0), (0.0, -70.0, 18.0), mj(u))
            return dict(loc=tuple(loc), tgt=tuple(tgt), lens=24.0, shot="S1b")
        if t < T_CUT3:                                   # S2: dead still, from the M's face
            P = E.POV_M
            return dict(loc=tuple(P["loc"]), tgt=tuple(P["tgt"]), lens=P["lens"], shot="S2")
        # S3: constant 85 mm, constant orientation (the lock-up's): a pure dolly + truck, so nothing can whip
        u = clamp01((t - T_CUT3) / (T_LAND - T_CUT3))
        s = 0.85 * mj(u) + 0.15 * (1.0 - (1.0 - u) ** 3)     # a slow drift at the cut, a min-jerk landing
        d0 = 24.0
        d = d0 * (self.dist_lock / d0) ** s                  # log distance
        off = Vector((3.0, 0.0, E.M_Z - E.LOCK["loc"][2])) * (1.0 - s)
        loc = Vector(E.LOCK["loc"]) + self.D * (self.dist_lock - d) + off
        return dict(loc=tuple(loc), tgt=tuple(loc + self.D * 100.0), lens=85.0, shot="S3", dist=d)


# ------------------------------------------------------------------ the light's schedule
def keyed(t, keys):
    """Piecewise min-jerk between (t, value) keys, held outside."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(v0, v1, mj((t - t0) / (t1 - t0)))
    return keys[-1][1]


def exposure(t):
    if T_CUT2 <= t < T_CUT3:
        return -3.0                                       # S2: the thousand suns (board E05)
    if t < T_EV0:
        return 0.0
    return EV_END * clamp01((t - T_EV0) / (T_EV1 - T_EV0))   # linear in stops: an aperture closing


def cool(t):
    return 1.0 - 0.6 * mj((t - COOL[0]) / (COOL[1] - COOL[0]))


def type_level(t):
    a = mj((t - TYPE_IN[0]) / (TYPE_IN[1] - TYPE_IN[0]))
    b = 1.0 - mj((t - TYPE_OUT[0]) / (TYPE_OUT[1] - TYPE_OUT[0]))
    return a * b


def state(t, cams):
    c = cams.at(t)
    sh = c["shot"]
    P = dict(id=None, t=t, cam=dict(loc=c["loc"], tgt=c["tgt"], lens=c["lens"]), exposure=exposure(t),
             sun_el=keyed(t, [(0.0, 0.25), (3.4, E.SUN_EL)]),       # time-lapse liberty: the sun clears the ridge
             haze=keyed(t, [(2.5, 0.00004), (5.0, 0.00006)]), beam_gain=1.0, type=False, flash=False,
             g=E.heat_g(t) * cool(t), cut_g=(1.0 - 0.75 * mj((t - COOL[0]) / (COOL[1] - COOL[0])))
             if t > COOL[0] else None)
    if sh == "S2":
        P.update(beam_gain=0.0, glare=-0.6)
    if sh == "S3":
        P.update(E.SHOT3)
        P.update(k_bloom=keyed(t, [(8.0, 0.25), (9.4, 0.55), (11.0, 1.6), (12.4, 1.6), (13.15, 1.0)]),
                 nz=keyed(t, [(8.0, 0.06), (9.4, 0.04), (11.0, 0.015), (12.0, 0.0)]),
                 beam_gain=keyed(t, [(9.6, 0.0), (11.0, 0.6), (12.0, 0.96)]))
    return P, c


# ------------------------------------------------------------------ one frame
def apply_frame(S, f, cams):
    t = tf(f)
    P, c = state(t, cams)
    P["id"] = f"F{f:04d}"
    rc, st = E.apply(S, P)
    ev = P["exposure"]
    exp_k = 2.0 ** (-ev)
    # continuity fixes over the board's per-panel switches (a pop at -5 EV in a moving picture):
    b = E.smooth(-6.5, -3.5, ev)                       # 1 above -3.5 EV, 0 below -6.5 EV
    for role, mat in (("cut_u", S["mat_cut_u"]), ("cut_l", S["mat_cut_l"])):
        T = mat.node_tree.nodes["T"].outputs[0].default_value
        hot = max(0.0, (T - 1500.0) / 700.0)
        mat.node_tree.nodes["emit"].inputs["Strength"].default_value = exp_k * (1.0 + 1.8 * hot * b)
    if P.get("glare") is None:
        bpy.context.scene.node_tree.nodes["glare"].mix = lerp(-1.0, -0.55, b)
    # the type: a display-linear fade (emission scaled by level^2.2), hidden when off
    a = type_level(t)
    for o in S["type"]:
        o.hide_render = a <= 1e-4
    for mm in (S["mat_micaf"], S["mat_studios"]):
        E.SB.set_brand(mm, exp_k * a ** 2.2, 0.0)
    st["type_level"] = round(a, 4)
    st["shot"] = c["shot"]
    st["t"] = round(t, 4)
    st["psi_deg"] = round(psi_deg(cams.m, t, c["loc"]), 3)
    if "dist" in c:
        st["dist"] = round(c["dist"], 3)
    return P, st


def write_meta(S, raw, pid, st, beams):
    sc = bpy.context.scene
    cam = S["cam"]
    json.dump(dict(id=pid, res=[sc.render.resolution_x, sc.render.resolution_y], lens=cam.data.lens,
                   sensor=cam.data.sensor_width, matrix_world=[list(r) for r in cam.matrix_world],
                   depth_max=E.DEPTH_MAX, exposure=st["exposure"], gain=st["beam_gain"], fade0=st["fade0"],
                   spread=st["spread"], view_cap=st["view_cap"], fade_in=st["fade_in"], tail_m=st["tail_m"],
                   end_m=st["end_m"], wscale=st["wscale"], near=st["near"],
                   fstop=cam.data.dof.aperture_fstop if cam.data.dof.use_dof else None,
                   focus=cam.data.dof.focus_distance, pct=sc.render.resolution_percentage, beams=beams),
              open(raw / f"{pid}_beams.json", "w"))


# ------------------------------------------------------------------ main
def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    t_build = time.time()
    S = E.build()
    sc = bpy.context.scene
    res = (384, 160)
    if "--res" in a:
        res = tuple(int(v) for v in a[a.index("--res") + 1].split("x"))
    samples = int(a[a.index("--samples") + 1]) if "--samples" in a else 8
    settings = bl.set_stage("blocking", res=res, samples=samples)
    sc.view_settings.view_transform = "Standard"       # the board's colour pipeline (brand-exact at -10 EV)
    sc.view_settings.look = "None"
    sc.render.use_motion_blur = False
    sc.cycles.transparent_max_bounces = 256
    sc.frame_start, sc.frame_end = 1, N
    cams = Cams(S["mirrors"])
    hero = cams.m
    print(f"SF_BUILD {time.time() - t_build:.1f}s mirrors {len(S['mirrors'])} hero c={tuple(round(v, 2) for v in hero['c'])} "
          f"tau={hero['tau']:.3f} S1a end={tuple(round(v, 3) for v in cams.L1a_end)}", flush=True)

    if "--plan" in a:
        plan(S, cams, out, settings)
        return

    if "--frames" in a:
        frames = [int(x) for x in a[a.index("--frames") + 1].split(",")]
    elif "--every" in a:
        k = int(a[a.index("--every") + 1])
        off = int(a[a.index("--offset") + 1]) if "--offset" in a else 1
        frames = list(range(off, N + 1, k))
    elif "--range" in a:
        f0, f1 = (int(x) for x in a[a.index("--range") + 1].split("-"))
        frames = list(range(f0, f1 + 1))
    else:
        frames = list(range(1, N + 1))
    raw = out / "raw"
    raw.mkdir(exist_ok=True)
    if "--alpha-id" in a:
        # identity check: only the M and the type, film transparent, no compositor -> alpha = the brand silhouette
        # (the cuts are separate cavity meshes behind the M, hidden here, so they are not part of it, as in the logo)
        for f in frames:
            apply_frame(S, f, cams)
            keep = {"MarkM"} | {o.name for o in S["type"]}
            for o in bpy.data.objects:
                if o.type == "MESH":
                    o.hide_render = o.name not in keep or (o in S["type"] and type_level(tf(f)) <= 1e-4)
            sc.render.film_transparent = True
            sc.render.image_settings.color_mode = "RGBA"
            sc.use_nodes = False
            bl.guard_resolution()
            sc.render.filepath = str(out / f"F{f:04d}_alpha.png")
            bpy.ops.render.render(write_still=True)
            print(f"SF_ALPHA {f} {sc.render.filepath}", flush=True)
        return
    fo = sc.node_tree.nodes["depth_out"]
    fo.base_path = str(raw)
    logp = out / "render_log.json"
    log = json.load(open(logp)) if logp.exists() else {"frames": {}}
    log["settings"] = {k: v for k, v in settings.items() if isinstance(v, (int, float, str, list, tuple, bool))}
    log["res"], log["samples"], log["view_transform"] = list(res), samples, "Standard"
    min_free = float(os.environ.get("SF_MIN_FREE_GB", 3))
    t_all = time.time()
    for f in frames:
        free = shutil.disk_usage(out).free / 1e9
        if free < min_free:
            log["stopped"] = f"free disk {free:.1f} GB < {min_free} GB at frame {f}"
            print("SF_STOP", log["stopped"], flush=True)
            break
        pid = f"F{f:04d}"
        if "--skip-existing" in a and (raw / f"{pid}.png").exists() and (raw / f"{pid}_beams.json").exists():
            continue
        P, st = apply_frame(S, f, cams)
        bl.guard_resolution()
        sc.render.filepath = str(raw / f"{pid}.png")
        fo.file_slots[0].path = f"{pid}_depth"
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        dt = round(time.time() - t0, 2)
        dp = raw / f"{pid}_depth0001.png"
        if dp.exists():
            dp.replace(raw / f"{pid}_depth.png")
        beams = st.pop("beam_list")
        write_meta(S, raw, pid, st, beams)
        st["beams"] = len(beams)
        st["seconds"] = dt
        log["frames"][str(f)] = st
        print(f"SF_FRAME {f} t={st['t']:.3f} {st['shot']} {dt}s beams={len(beams)} ev={st['exposure']:.2f} "
              f"g={st['g']} psi={st['psi_deg']}", flush=True)
        if len(log["frames"]) % 10 == 0:
            json.dump(log, open(logp, "w"), indent=1)
    log["wall_s_last_call"] = round(time.time() - t_all, 1)
    json.dump(log, open(logp, "w"), indent=1)


def plan(S, cams, out, settings):
    """Key the camera on every frame (linear between frames), export one track per shot and the whole film, write the
    cut list and the per-frame schedule, and print the flash geometry. No render."""
    sc = bpy.context.scene
    cam = S["cam"]
    sched = []
    for f in range(1, N + 1):
        t = tf(f)
        P, c = state(t, cams)
        cam.location = c["loc"]
        cam.data.lens = c["lens"]
        bpy.context.view_layer.update()
        bl.look_at(cam, Vector(c["tgt"]))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
        sched.append(dict(f=f, t=round(t, 4), shot=c["shot"], loc=[round(v, 3) for v in c["loc"]],
                          lens=c["lens"], ev=round(P["exposure"], 3), sun_el=round(P["sun_el"], 3),
                          g=round(P["g"], 4), cut_g=P["cut_g"], k_bloom=P.get("k_bloom", 1.0),
                          beam_gain=P["beam_gain"], type_level=round(type_level(t), 4),
                          psi_deg=round(psi_deg(cams.m, t, c["loc"]), 3),
                          L_face=round(E.locked_share(S["mirrors"], t), 4)))
    for fc in (cam.animation_data.action.fcurves if cam.animation_data else []):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
    trk = out / "tracks"
    trk.mkdir(exist_ok=True)
    extra = dict(note="Direction E blocking E_v01; cuts at f97 (inside the flash), f169, f193")
    bl.export_track(str(trk / "film.json"), ["Cam", "MarkM"], frames=range(1, N + 1), extra=extra)
    for name, f0, f1 in SHOTS:
        bl.export_track(str(trk / f"cam_{name}.json"), ["Cam", "MarkM"], frames=range(f0, f1 + 1), extra=extra)
    (out / "cutlist.json").write_text(json.dumps({
        "track": "tracks/film.json", "subject": "MarkM",
        "shots": [dict(name=n, camera="Cam", start=a_, end=b_, track=f"tracks/cam_{n}.json",
                       **({} if i == 0 else {"cut_in": "break"})) for i, (n, a_, b_) in enumerate(SHOTS)]}, indent=1))
    # the flash: when the first mirror's ray crosses the lens, and how fast it sweeps there
    hero = cams.m
    rows = []
    for k in range(0, 61):
        t = 3.5 + k * 0.01
        r = hero_ray(hero, t)
        el = math.degrees(math.asin(r.z)) if r is not None else None
        rows.append(dict(t=round(t, 3), psi=round(psi_deg(hero, t, cams.at(min(t, T_CUT1 - 1e-6))["loc"]), 3),
                         ray_el=round(el, 3) if el is not None else None))
    t_beam = next((x / 1000 for x in range(2100, 4200) if (lambda r: r is not None and
                   math.degrees(math.asin(r.z)) > E.BEAM_MIN_EL)(hero_ray(hero, x / 1000))), None)
    flash = dict(hero_c=list(hero["c"]), hero_tau=hero["tau"], hero_lock=hero["lock"], lens_at_cut=list(cams.L1a_end),
                 lens_dist_m=FLASH_D, lens_el_from_mirror_deg=round(math.degrees(math.asin(
                     (cams.L1a_end - hero["c"]).normalized().z)), 3),
                 first_beam_visible_s=t_beam, psi_rows=rows)
    json.dump(dict(fps=FPS, frames=N, shots=SHOTS, settings={k: v for k, v in settings.items()
                   if isinstance(v, (int, float, str, list, tuple, bool))}, flash=flash, schedule=sched),
              open(out / "plan.json", "w"), indent=1)
    sc.frame_set(1)
    (out / "scenes").mkdir(exist_ok=True)
    bl.save(str(out / "scenes" / "blocking_e.blend"))
    print("SF_PLAN", json.dumps({k: v for k, v in flash.items() if k != "psi_rows"}), flush=True)
    for r in rows[::5]:
        print("SF_PSI", r, flush=True)


if __name__ == "__main__":
    main()
