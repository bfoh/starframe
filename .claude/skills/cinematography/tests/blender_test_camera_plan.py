"""Blender test (nothing rendered): a planned camera move survives baking and
export exactly, and the follow camera has no start-up kick.

    blender36 -b --factory-startup --python-exit-code 1 --python .claude/skills/cinematography/tests/blender_test_camera_plan.py

  - bl.bake writes LINEAR keys: sub-frame positions lie on the straight line
    between frame samples (Bezier handles would add overshoot/drift)
  - bl.export_track positions equal the plan (<= 1e-6 m) on every frame
  - smooth_follow with its default pre-roll: a subject already moving at
    frame 1 is followed without the start-up acceleration step (< 2 % of the
    step measured without pre-roll)
Exits 1 if any expectation fails.
"""
import json
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import bpy  # noqa: E402

import camera_rigs as CR  # noqa: E402
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402

fails = []


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  {detail}"))
    if not cond:
        fails.append(name)


N = 48
bl.reset(frame_end=N)
cam = bl.add_camera("Camera", lens=35)


def plan(f):
    u = E.min_jerk((f - 1) / (N - 1))
    return (-2.0 + 4.0 * u, -8.0 + 1.5 * u, 1.6 + 0.4 * u)


bl.bake(cam, range(1, N + 1), lambda f: {"loc": plan(f)})
sc = bpy.context.scene
worst_sub = 0.0
for f in range(1, N):
    a, b = plan(f), plan(f + 1)
    sc.frame_set(f, subframe=0.5)
    mid = tuple(cam.location)
    lin = tuple((a[k] + b[k]) / 2 for k in range(3))
    worst_sub = max(worst_sub, max(abs(mid[k] - lin[k]) for k in range(3)))
expect("baked keys are LINEAR (sub-frame on the chord, <= 1e-5 m)", worst_sub <= 1e-5, f"{worst_sub:.2e} m")

with tempfile.TemporaryDirectory() as d:
    path = pathlib.Path(d) / "track.json"
    bl.export_track(str(path), ["Camera"])
    tr = json.loads(path.read_text())
M = tr["objects"]["Camera"]["matrix"]
worst = 0.0
for i, f in enumerate(tr["frames"]):
    m = M[i]
    pos = (m[3], m[7], m[11]) if len(m) == 16 else (m[0][3], m[1][3], m[2][3])
    worst = max(worst, max(abs(pos[k] - plan(f)[k]) for k in range(3)))
expect("exported track equals the plan on every frame (<= 1e-6 m)", worst <= 1e-6, f"{worst:.2e} m")
expect("export carries fps and lens", tr["fps"] == 24 and len(tr["objects"]["Camera"]["lens"]) == N)

# subject already moving at 1.2 m/s on frame 1
pts = [(1.2 * (f / 24.0), 0.0, 1.0) for f in range(72)]


def max_start_accel(out, n=6):
    x = [p[0] for p in out]
    return max(abs(x[i + 1] - 2 * x[i] + x[i - 1]) for i in range(1, n))


with_pre = max_start_accel(CR.smooth_follow(pts, fps=24, lag_s=0.3))
no_pre = max_start_accel(CR.smooth_follow(pts, fps=24, lag_s=0.3, preroll=0))
expect("follow camera: no start-up kick with pre-roll (< 2 % of the kick without)", with_pre < 0.02 * no_pre,
       f"with {with_pre:.2e}, without {no_pre:.2e}")

print(f"blender_test_camera_plan: {len(fails)} failed")
sys.exit(1 if fails else 0)
