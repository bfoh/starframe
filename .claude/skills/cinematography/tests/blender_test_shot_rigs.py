"""Blender test (nothing rendered): every rig lands its designed end framing and
the handoff join has no velocity kick, measured on the BAKED scene with
Blender's own world_to_camera_view.

    blender36 -b --factory-startup --python-exit-code 1 --python .claude/skills/cinematography/tests/blender_test_shot_rigs.py

  - aim_for_screen puts a target on a requested screen point, roll 0 (float32: 1e-6)
  - dolly_in: last frame Monolith bbox height = 0.70 of frame (+-0.003), centre held
    on (0.5, 0.5) every frame (+-0.002)
  - truck_alongside: Runner screen position constant on every frame (+-0.002), also
    on a curved path with heading='path'
  - closeup_reveal: first frame on the detail (+-0.002), last frame Monolith = 0.75 of
    frame height (+-0.003); keyed focus distance = plane distance to the focus point
    every frame (+-1 mm); f-stop 2.0 -> 5.6; DOF keys LINEAR; 'push' = reversed plan
  - handoff: no CAM-ACCEL/JERK/ANG-KICK, no CAM-STEP-JUMP, speed 2nd difference around
    the join <= 0.5 % of speed, cut_qc CUT-CAM-VEL / CUT-CAM-ROT pass at the join, leg B
    frames outside the blend lie on the designed orbit (+-1 mm)
  - naive back-to-back keys of the same two moves: a kick IS found within 2 frames
    of the join and CUT-CAM-VEL fails (the known-bad case)
  - orbit and crane_ascent (existing rigs): last frame lands the designed pose and
    the orbit keeps the subject centred (+-0.002)
Exits 1 if any expectation fails.
"""
import json
import math
import pathlib
import subprocess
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
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402

import camera_rigs as R  # noqa: E402
import cut_qc  # noqa: E402
import neutral_set as NS  # noqa: E402
import shot_rigs as S  # noqa: E402
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402
from starframe import motion as M  # noqa: E402

fails = []
TMP = tempfile.TemporaryDirectory()


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  {detail}"), flush=True)
    if not cond:
        fails.append(name)


def screen(cam, p):
    sc = bpy.context.scene
    v = world_to_camera_view(sc, cam, mathutils.Vector(p))
    return v.x, v.y, v.z


def box_h(cam, obj):
    ys = [screen(cam, c)[1] for c in bl.bbox_world(obj)]
    return max(ys) - min(ys)


def fresh(n, runner=False):
    bl.reset(fps=24, frame_start=1, frame_end=n)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 320, 180
    return NS.build(runner=runner)


# ---------------------------------------------------------------- aim solve
worst = 0.0
for loc, tgt, sxy in [((0, -8, 1.6), (0.3, 0, 1.2), (0.4, 0.5)), ((2, -5, 4), (0, 0, 1), (0.62, 0.33)),
                      ((-6, 2, 0.4), (0, 0, 2), (0.5, 0.7)), ((1, -3, 1), (1.5, 2, 1), (0.25, 0.55))]:
    q = S.aim_for_screen(loc, tgt, sxy, 35.0, 36.0, 16 / 9)
    p = S.project(loc, q, tgt, 35.0, 36.0, 16 / 9)
    worst = max(worst, abs(p[0] - sxy[0]), abs(p[1] - sxy[1]))
    right = q @ mathutils.Vector((1, 0, 0))
    worst = max(worst, abs(right.z))  # roll 0: camera right axis is horizontal
# mathutils vectors / quaternions are single precision: 1e-6 is float32 round-off
expect("aim_for_screen: target on the requested screen point, roll 0 (<= 1e-6)", worst <= 1e-6, f"{worst:.2e}")

# ---------------------------------------------------------------- dolly_in
s = fresh(120)
cam = bl.add_camera("Camera", lens=35)
plan = S.dolly_in(cam, s["monolith"], range(1, 121), start=(-3.0, -10.5, 1.6), frac=0.70, fit="height")
sc = bpy.context.scene
dev = 0.0
for f in range(1, 121, 7):
    sc.frame_set(f)
    x, y, _ = screen(cam, NS.MONO_CENTER)
    dev = max(dev, abs(x - 0.5), abs(y - 0.5))
sc.frame_set(120)
h = box_h(cam, s["monolith"])
expect("dolly_in lands 0.70 of frame height on the last frame (+-0.003)", abs(h - 0.70) <= 0.003, f"h={h:.4f}")
expect("dolly_in holds the subject centre on (0.5, 0.5) (+-0.002)", dev <= 0.002, f"{dev:.4f}")
sc.frame_set(1)
expect("dolly_in starts wider than it lands", box_h(cam, s["monolith"]) < 0.6, f"{box_h(cam, s['monolith']):.3f}")

# ---------------------------------------------------------------- truck_alongside
for name, path, heading in [("straight", [(-10, NS.RUNNER_Y, 0.45), (-3, NS.RUNNER_Y, 0.45)], "path"),
                            ("curved", [(-10, -4, 0.45), (-6, -5.5, 0.45), (-2, -4.5, 0.45)], "path")]:
    s = fresh(120, runner=True)
    cam = bl.add_camera("Camera", lens=35)
    S.truck_alongside(cam, path, range(1, 121), subject=s["runner"], offset=(0.0, 5.0), height=1.2,
                      screen_xy=(0.4, 0.5), heading=heading)
    sc = bpy.context.scene
    dev = 0.0
    for f in range(1, 121, 3):
        sc.frame_set(f)
        x, y, _ = screen(cam, s["runner"].matrix_world.translation)
        dev = max(dev, abs(x - 0.4), abs(y - 0.5))
    expect(f"truck_alongside ({name}): runner held at (0.40, 0.50) every frame (+-0.002)", dev <= 0.002, f"{dev:.5f}")

# ---------------------------------------------------------------- closeup_reveal
s = fresh(144)
cam = bl.add_camera("Camera", lens=50)
cam.data.clip_start = 0.02
plan = S.closeup_reveal(cam, NS.EMBLEM_FRONT, (0, -1, 0), s["monolith"], range(1, 145), start_dist=0.6, frac=0.75,
                        lens=50.0, fstop=(2.0, 5.6))
sc = bpy.context.scene
sc.frame_set(1)
x, y, z = screen(cam, NS.EMBLEM_FRONT)
expect("closeup_reveal opens on the detail (centred +-0.002, 0.6 m away)",
       abs(x - 0.5) <= 0.002 and abs(y - 0.5) <= 0.002 and abs(z - 0.6) < 0.01, f"{x:.4f},{y:.4f},{z:.3f}")
sc.frame_set(144)
h = box_h(cam, s["monolith"])
expect("closeup_reveal lands the Monolith at 0.75 of frame height (+-0.003)", abs(h - 0.75) <= 0.003, f"h={h:.4f}")
worst = 0.0
for f in range(1, 145, 5):
    sc.frame_set(f)
    fwd = cam.matrix_world.to_quaternion() @ mathutils.Vector((0, 0, -1))
    want = (mathutils.Vector(NS.EMBLEM_FRONT) - cam.matrix_world.translation).dot(fwd)
    worst = max(worst, abs(cam.data.dof.focus_distance - want))
expect("closeup_reveal focus distance follows the focus point every frame (+-1 mm)", worst <= 1e-3, f"{worst:.2e} m")
sc.frame_set(1)
f0 = cam.data.dof.aperture_fstop
sc.frame_set(144)
f1 = cam.data.dof.aperture_fstop
expect("closeup_reveal f-stop pulled 2.0 -> 5.6", abs(f0 - 2.0) < 1e-4 and abs(f1 - 5.6) < 1e-4, f"{f0}, {f1}")
lin = all(kp.interpolation == "LINEAR" for fc in cam.data.animation_data.action.fcurves for kp in fc.keyframe_points)
expect("closeup_reveal DOF keys are LINEAR and DOF is on", lin and cam.data.dof.use_dof)
cam2 = bl.add_camera("CamPush", lens=50)
push = S.closeup_reveal(cam2, NS.EMBLEM_FRONT, (0, -1, 0), s["monolith"], range(1, 145), start_dist=0.6, frac=0.75,
                        lens=50.0, fstop=(2.0, 5.6), direction="push")
rev = max(max(abs(a - b) for a, b in zip(p["loc"], q["loc"])) for p, q in zip(plan, reversed(push)))
expect("closeup_reveal direction='push' is the pull reversed (<= 1e-9 m)", rev <= 1e-9, f"{rev:.2e}")


# ---------------------------------------------------------------- handoff
def export(names, n, extra=None):
    path = str(pathlib.Path(TMP.name) / f"t{len(fails)}_{n}_{names[0]}.json")
    bl.export_track(path, names, range(1, n + 1), extra=extra)
    return path


def camera_qc_checks(track):
    """camera_qc.py run by the SYSTEM python (it needs Pillow, which Blender's python lacks)."""
    out = str(pathlib.Path(TMP.name) / "qc_cam")
    subprocess.run(["python3", str(HERE.parents[1] / "scripts" / "camera_qc.py"), track, "--out", out, "--no-plot",
                    "--ease-ends"], stdin=subprocess.DEVNULL, capture_output=True, timeout=600)
    return {c["id"]: c for c in json.loads(pathlib.Path(out + ".json").read_text())["checks"]}


def cut_check(track, join, n):
    cl = pathlib.Path(TMP.name) / "cuts.json"
    cl.write_text(json.dumps({"track": track, "subject": "Monolith", "line": [[-10, 0], [10, 0]],
                              "shots": [{"name": "A", "camera": "Camera", "start": 1, "end": join - 1},
                                        {"name": "B", "camera": "Camera", "start": join, "end": n,
                                         "cut_in": "connected"}]}))
    rep = cut_qc.run(str(cl), str(pathlib.Path(TMP.name) / "cuts_qc"))
    return {c["id"].split("@")[0]: c for c in rep.checks}


NA, NB = 72, 120
n = NA + NB
fresh(n)
cam = bl.add_camera("Camera", lens=28)
legA = S.leg_path([(-3.0, -7.0, 1.5), (0.0, -7.0, 1.5)], NA, aim_dir=(0, 1, 0), aim_dist=7.0)
legB = S.leg_orbit(NS.MONO_CENTER, 7.0, -90, -60, NB, height=(0.05, 0.6), radius_end=6.2)
plan, info = S.handoff(cam, legA, legB, ease_in_s=1.0, ease_out_s=1.5, speed_blend_s=1.0)
join = info["join_frames"][0]
t = export(["Camera", "Monolith"], n)
tr = M.load_track(t)
cm = M.camera_metrics(tr)
sm = cm["summary"]
expect("handoff: join frame is the first frame of leg B", join == NA + 1, join)
expect("handoff: no CAM-ACCEL/JERK/ANG-KICK anywhere",
       not (sm["accel_spike_frames"] or sm["jerk_spike_frames"] or sm["ang_acc_spike_frames"]),
       (sm["accel_spike_frames"], sm["jerk_spike_frames"], sm["ang_acc_spike_frames"]))
q = camera_qc_checks(t)
expect("handoff: camera_qc.py passes CAM-STEP-JUMP, kicks, ease ends (system python)",
       all(q[k]["passed"] for k in ("CAM-STEP-JUMP", "CAM-ACCEL-KICK", "CAM-JERK-KICK", "CAM-ANG-KICK",
                                    "CAM-EASE-ENDS-START", "CAM-EASE-ENDS-END")),
       {k: v["value"] for k, v in q.items() if not v["passed"]})
sp = cm["speed"]
# the move decelerates through the join BY DESIGN (1.22 -> 0.90 m/s): a kick is a kink in that change,
# so test the second difference of speed around the join (naive back-to-back keys: 50-78 %, measured)
d2 = max(abs(sp[i + 1] - 2 * sp[i] + sp[i - 1]) / max(sp[i], 1e-9) for i in range(join - 4, join + 3))
expect("handoff: speed changes smoothly through the join (2nd difference <= 0.5 % of speed)", d2 <= 0.005,
       f"{d2:.5f}")
c = cut_check(t, join, n)
expect("handoff: cut_qc CUT-CAM-VEL and CUT-CAM-ROT pass at the join",
       c["CUT-CAM-VEL"]["passed"] and c["CUT-CAM-ROT"]["passed"], (c["CUT-CAM-VEL"]["value"], c["CUT-CAM-ROT"]["value"]))
bmax = info["blend_m"][0] * 1.5
L = 0.0
on_orbit = 0.0
for st in plan[join - 1:]:
    p = mathutils.Vector(st["loc"])
    a = math.degrees(math.atan2(p.y, p.x))
    if a < -90 + math.degrees(bmax / 7.0) + 1.0:
        continue                                   # still inside the blend window
    u = E.clamp01((a + 90) / 30.0)
    me = u * u * u * (u * (6 * u - 15) + 10)
    r_want = 7.0 + (6.2 - 7.0) * me
    on_orbit = max(on_orbit, abs(math.hypot(p.x, p.y) - r_want))
expect("handoff: leg B outside the blend lies on the designed orbit (+-1 mm)", on_orbit <= 1e-3, f"{on_orbit:.2e} m")
expect("handoff: starts and ends at rest (<= 2 % of peak)",
       sm["start_speed"] <= 0.02 * sm["max_speed"] and sm["end_speed"] <= 0.02 * sm["max_speed"])

# known-bad: the same two moves timed separately and keyed back to back
fresh(n)
cam = bl.add_camera("Camera", lens=28)
R.dolly_track(cam, [(-3.0, -7.0, 1.5), (0.0, -7.0, 1.5)], range(1, NA + 1),
              aim_path=[(-3.0, 0.0, 1.5), (0.0, 0.0, 1.5)], timing=E.cruise_profile(0.333, 1e-6))
R.orbit(cam, NS.MONO_CENTER, 7.0, -90, -60, range(NA + 1, n + 1), height=(0.05, 0.6),
        timing=E.cruise_profile(1e-6, 0.375), radius_end=6.2)
t = export(["Camera", "Monolith"], n)
tr = M.load_track(t)
sm = M.camera_metrics(tr)["summary"]
q = camera_qc_checks(t)
found = [f for k in ("CAM-ACCEL-KICK", "CAM-JERK-KICK", "CAM-ANG-KICK", "CAM-STEP-JUMP") for f in q[k]["value"]
         if abs(f - (NA + 1)) <= 2]
expect("naive back-to-back join: a kick is found within 2 frames of the join", bool(found), found)
c = cut_check(t, NA + 1, n)
expect("naive back-to-back join: CUT-CAM-VEL or CUT-CAM-ROT fails", not (c["CUT-CAM-VEL"]["passed"] and
                                                                        c["CUT-CAM-ROT"]["passed"]),
       (c["CUT-CAM-VEL"]["value"], c["CUT-CAM-ROT"]["value"]))

# ---------------------------------------------------------------- orbit / crane (existing rigs)
s = fresh(120)
cam = bl.add_camera("Camera", lens=28)
R.orbit(cam, NS.MONO_CENTER, 7.0, -112, -84, range(1, 121), height=(0.0, 0.7), timing="cruise", radius_end=6.3)
sc = bpy.context.scene
sc.frame_set(120)
x, y, _ = screen(cam, NS.MONO_CENTER)
p = cam.matrix_world.translation
a = math.degrees(math.atan2(p.y - NS.MONO_CENTER[1], p.x - NS.MONO_CENTER[0]))
expect("orbit lands: subject centred (+-0.002), radius 6.3, angle -84, height +0.7 (+-1 mm / 0.01 deg)",
       abs(x - 0.5) <= 0.002 and abs(y - 0.5) <= 0.002 and abs(math.hypot(p.x, p.y) - 6.3) <= 1e-3 and
       abs(a + 84) <= 0.01 and abs(p.z - (NS.MONO_CENTER[2] + 0.7)) <= 1e-3, (x, y, tuple(p), a))
fresh(144)
cam = bl.add_camera("Camera", lens=28)
R.crane_ascent(cam, range(1, 145), start=(0.0, -12.0, 0.6), end=(0.0, -9.5, 6.5), pitch_deg=(4.0, -20.0),
               rise=("min_jerk", 0.0, 1.0), tilt=("min_jerk", 0.06, 0.94))
sc = bpy.context.scene
sc.frame_set(144)
p = cam.matrix_world.translation
fwd = cam.matrix_world.to_quaternion() @ mathutils.Vector((0, 0, -1))
pitch = math.degrees(math.asin(max(-1, min(1, fwd.z))))
x, y, _ = screen(cam, NS.MONO_CENTER)
expect("crane_ascent lands: end position (+-1e-5 m), pitch -20 deg (+-1e-3), Monolith in the safe box",
       (p - mathutils.Vector((0.0, -9.5, 6.5))).length <= 1e-5 and abs(pitch + 20.0) <= 1e-3 and
       0.05 <= x <= 0.95 and 0.05 <= y <= 0.95, (tuple(p), pitch, x, y))

TMP.cleanup()
print(f"blender_test_shot_rigs: {len(fails)} failed")
sys.exit(1 if fails else 0)
