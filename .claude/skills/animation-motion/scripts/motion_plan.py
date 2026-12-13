"""Motion planning helpers (pure python + mathutils when inside Blender).

Plans are per-frame dicts {frame: {"loc": (x,y,z), "rot": quaternion}} that
bl.bake() keys LINEARLY. Design rules encoded here:
- Arcs, not straight lines: organic travel follows a curved path (12
  principles: "Arcs"). quad_arc() lifts the midpoint sideways or up.
- Weight from physics: spring_follow() lets the object lag a min-jerk guide
  and overshoot when the guide stops; overshoot/settle are parameters you can
  measure, not hand-placed bounces.
- Exact landing: the residual is faded out in the last frames so the final
  pose equals the target to machine precision.
- Stagger with rhythm: stagger() spaces starts evenly or accelerating
  (accelerando reads as momentum building toward the lock-up).
"""
import math
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe import easing as E  # noqa: E402


def quad_arc(p0, p1, lift=(0, 0, 0)):
    """Quadratic Bezier from p0 to p1 whose control point is the midpoint
    plus `lift`. Returns f(u) -> point, u in [0, 1]."""
    c = tuple((a + b) / 2 + l for a, b, l in zip(p0, p1, lift))

    def f(u):
        return tuple((1 - u) ** 2 * a + 2 * (1 - u) * u * m + u * u * b for a, m, b in zip(p0, c, p1))
    return f


def stagger(n, start, interval, rhythm="even", accel=0.7):
    """Start frames for n elements. 'accelerando' shrinks each gap by `accel`."""
    out, t, gap = [], float(start), float(interval)
    for i in range(n):
        out.append(round(t))
        t += gap
        if rhythm == "accelerando":
            gap *= accel
    return out


def arrival(frames, f_start, f_end, path_fn, overshoot_omega=14.0, zeta=1.0, fps=24.0, exact_end_frames=6,
            guide="min_jerk"):
    """Progress per frame for an element that travels path_fn between
    f_start and f_end with spring follow-through. Before f_start progress is 0;
    the spring runs until the last frame of `frames`, landing exactly on 1.
    Default zeta 1.0 (critically damped, no overshoot): SKILL.md requires it
    for lock-up neighbours millimetres apart. zeta < 1 overshoots by design;
    pass it explicitly only where the layout has room (the default was 0.5
    until 20 Nov 2026; every caller in this repo passed zeta explicitly).
    Returns {frame: progress}."""
    frames = list(frames)
    curve = E.CURVES[guide]
    dur = max(1, f_end - f_start) / fps

    def g(t):
        return curve(t / dur)
    n_after = frames[-1] - f_start + 1
    prog = E.spring_follow(g, n_after, fps=fps, omega=overshoot_omega, zeta=zeta, exact_end_frames=exact_end_frames)
    out = {}
    for f in frames:
        out[f] = 0.0 if f < f_start else prog[f - f_start]
    return out


def slerp_angles(a0, a1, p):
    """Linear blend of Euler angles (degrees) by progress p (may exceed 1:
    rotation overshoot follows translation overshoot, which reads as weight)."""
    return tuple(math.radians(x + (y - x) * p) for x, y in zip(a0, a1))
