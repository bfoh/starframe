"""Timing curves for camera and object motion.

Every function maps normalised time t in [0, 1] to normalised progress, unless
stated otherwise. Pure python (no numpy) so it runs identically in Blender and
in the system interpreter, which lets tests check the exact curve Blender keys.

Sources (see references/SOURCES.md):
- Penner easing equations (robertpenner.com/easing).
- Minimum-jerk trajectory: Flash & Hogan (1985), J. Neuroscience 5(7):1688-1703
  -> x(t) = 10t^3 - 15t^4 + 6t^5  (identical to Perlin's smootherstep).
- Damped spring step response: standard second-order system
  (Holden, "Spring-It-On", theorangeduck.com).
"""
import math

# ---------------------------------------------------------------- basics

def clamp01(t):
    return 0.0 if t <= 0.0 else 1.0 if t >= 1.0 else t


def lerp(a, b, t):
    return a + (b - a) * t


def remap(x, a, b):
    """Normalise x from [a, b] to [0, 1] and clamp."""
    if b == a:
        return 1.0 if x >= b else 0.0
    return clamp01((x - a) / (b - a))


def linear(t):
    return clamp01(t)


def smoothstep(t):
    t = clamp01(t)
    return t * t * (3 - 2 * t)


def min_jerk(t):
    """Minimum-jerk / smootherstep: zero velocity AND acceleration at both ends.

    The default for operated camera moves: a dolly or crane that starts and
    stops without a visible kick.
    """
    t = clamp01(t)
    return t * t * t * (t * (6 * t - 15) + 10)


smootherstep = min_jerk


def ease_in_out_sine(t):
    t = clamp01(t)
    return -(math.cos(math.pi * t) - 1) / 2


def ease_in_out_cubic(t):
    t = clamp01(t)
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def ease_out_cubic(t):
    t = clamp01(t)
    return 1 - (1 - t) ** 3


def ease_in_cubic(t):
    t = clamp01(t)
    return t ** 3


def ease_in_power(t, p=2.0):
    return clamp01(t) ** p


def ease_out_power(t, p=2.0):
    return 1 - (1 - clamp01(t)) ** p


def ease_out_expo(t):
    t = clamp01(t)
    return 1.0 if t >= 1 else 1 - 2 ** (-10 * t)


# ------------------------------------------------- cubic-bezier (CSS / AE)

def cubic_bezier(x1, y1, x2, y2):
    """Return f(t) for a CSS-style cubic-bezier(x1, y1, x2, y2) timing curve.

    Lets a director's After Effects / CSS curve be reproduced exactly.
    """
    def bez(a1, a2, s):
        return 3 * a1 * s * (1 - s) ** 2 + 3 * a2 * s * s * (1 - s) + s ** 3

    def dbez(a1, a2, s):
        return 3 * a1 * (1 - s) ** 2 + 6 * (a2 - a1) * s * (1 - s) + 3 * (1 - a2) * s * s

    def f(t):
        t = clamp01(t)
        s = t
        for _ in range(12):  # Newton
            d = dbez(x1, x2, s)
            if abs(d) < 1e-9:
                break
            s2 = s - (bez(x1, x2, s) - t) / d
            if s2 < 0 or s2 > 1:
                break
            s = s2
        if abs(bez(x1, x2, s) - t) > 1e-7:  # bisection fallback
            lo, hi = 0.0, 1.0
            for _ in range(60):
                s = (lo + hi) / 2
                if bez(x1, x2, s) < t:
                    lo = s
                else:
                    hi = s
        return bez(y1, y2, s)
    return f


# ----------------------------------------------------- springs / settling

def spring_step(t_sec, omega, zeta):
    """Unit step response of a damped harmonic oscillator, starting at rest.

    t_sec: seconds since release; omega: natural frequency (rad/s);
    zeta: damping ratio (1 = critical, <1 overshoots).
    Returns progress (1.0 = target). Overshoot appears as values > 1.
    """
    if t_sec <= 0:
        return 0.0
    if zeta < 1.0:
        wd = omega * math.sqrt(1 - zeta * zeta)
        e = math.exp(-zeta * omega * t_sec)
        return 1 - e * (math.cos(wd * t_sec) + zeta / math.sqrt(1 - zeta * zeta) * math.sin(wd * t_sec))
    if zeta == 1.0:
        return 1 - math.exp(-omega * t_sec) * (1 + omega * t_sec)
    r1 = -omega * (zeta - math.sqrt(zeta * zeta - 1))
    r2 = -omega * (zeta + math.sqrt(zeta * zeta - 1))
    # x(0)=0, x'(0)=0, x(inf)=1
    return 1 + (r2 * math.exp(r1 * t_sec) - r1 * math.exp(r2 * t_sec)) / (r1 - r2)


def zeta_for_overshoot(overshoot):
    """Damping ratio giving a fractional peak overshoot (0.05 = 5 %)."""
    if overshoot <= 0:
        return 1.0
    L = math.log(overshoot)
    return -L / math.sqrt(math.pi ** 2 + L * L)


def settle_time(omega, zeta, tol=0.01, horizon=20.0, dt=1 / 480):
    """Last time the response is outside +/- tol of the target (seconds)."""
    last = 0.0
    t = 0.0
    while t < horizon:
        if abs(spring_step(t, omega, zeta) - 1) > tol:
            last = t
        t += dt
    return last


def spring_for(overshoot, settle_seconds, tol=0.01):
    """(omega, zeta) for a spring with the given overshoot that settles within
    +/- tol of the target after settle_seconds. Bisection on omega."""
    zeta = zeta_for_overshoot(overshoot)
    lo, hi = 0.1, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if settle_time(mid, zeta, tol, horizon=settle_seconds * 4 + 1) > settle_seconds:
            lo = mid
        else:
            hi = mid
    return hi, zeta


def spring_peak(omega, zeta, horizon=10.0, dt=1 / 960):
    """(time, value) of the response maximum: verifies the requested overshoot."""
    best = (0.0, 0.0)
    t = 0.0
    while t < horizon:
        v = spring_step(t, omega, zeta)
        if v > best[1]:
            best = (t, v)
        t += dt
    return best


# ----------------------------------------------------- composite profiles

def cruise_profile(ramp_in=0.25, ramp_out=0.25, samples=4096):
    """Position curve for a move that eases in, cruises at constant speed and
    eases out, with continuous acceleration (no jerk spike at ramp ends).

    Velocity is a min-jerk ramp up, a flat cruise and a min-jerk ramp down;
    position is its normalised integral. Returns f(t) -> [0, 1].
    The right curve for long dolly / tracking moves where a constant
    operator speed reads more cinematic than a continuous ease.
    """
    ramp_in = max(1e-6, ramp_in)
    ramp_out = max(1e-6, ramp_out)

    def vel(t):
        if t < ramp_in:
            return min_jerk(t / ramp_in)
        if t > 1 - ramp_out:
            return min_jerk((1 - t) / ramp_out)
        return 1.0

    xs = [i / samples for i in range(samples + 1)]
    pos = [0.0]
    for i in range(1, len(xs)):
        pos.append(pos[-1] + 0.5 * (vel(xs[i - 1]) + vel(xs[i])) / samples)
    total = pos[-1]
    pos = [p / total for p in pos]

    def f(t):
        t = clamp01(t)
        x = t * samples
        i = min(int(x), samples - 1)
        a = x - i
        return pos[i] * (1 - a) + pos[i + 1] * a
    return f


def spring_follow(guide, n_frames, fps=24.0, omega=12.0, zeta=0.55,
                  substeps=32, exact_end_frames=6):
    """Progress per frame of a mass pulled by a damped spring toward a guide.

    guide(t_sec) -> target progress (e.g. a min-jerk travel that stops at 1).
    The mass lags the guide, then overshoots and settles when the guide stops:
    weight and follow-through come from physics, not hand-placed bounces.
    The last `exact_end_frames` frames blend the (tiny) residual out with a
    min-jerk curve so the final frame is exactly 1.0 (logo lock-ups must land
    exactly; see lessons L-final-pose-exact).
    Returns a list of n_frames floats (frame 0 = t 0).
    """
    dt = 1.0 / (fps * substeps)
    x, v = guide(0.0), 0.0
    out = []
    for f in range(n_frames):
        out.append(x)
        for s in range(substeps):
            t = (f * substeps + s) * dt
            a = omega * omega * (guide(t) - x) - 2 * zeta * omega * v
            v += a * dt          # semi-implicit Euler: stable for these rates
            x += v * dt
    k = min(exact_end_frames, n_frames - 1)
    if k > 0:
        start = n_frames - 1 - k
        for i in range(k + 1):
            # fade each frame's own residual: unchanged at i=0, exactly 1 at i=k
            out[start + i] = 1.0 + (out[start + i] - 1.0) * (1.0 - min_jerk(i / k))
    return out


def overshoot_of(series, target=1.0):
    """Peak overshoot beyond target as a fraction of total travel."""
    start = series[0]
    travel = abs(target - start) or 1.0
    sign = 1 if target >= start else -1
    return max(0.0, max(sign * (x - target) for x in series) / travel)


def settle_frame(series, target=1.0, tol=0.01):
    """First frame after which the series stays within tol*travel of target."""
    travel = abs(target - series[0]) or 1.0
    last_out = -1
    for i, x in enumerate(series):
        if abs(x - target) > tol * travel:
            last_out = i
    return last_out + 1


# ----------------------------------------------------------- path helpers

def _dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def catmull_rom(points, samples_per_segment=64, alpha=0.5):
    """Centripetal Catmull-Rom through `points` (no cusps or self-loops).
    Returns a dense polyline (list of tuples). Endpoints are duplicated."""
    P = [tuple(points[0])] + [tuple(p) for p in points] + [tuple(points[-1])]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        t0 = 0.0
        t1 = t0 + max(_dist(p0, p1), 1e-9) ** alpha
        t2 = t1 + max(_dist(p1, p2), 1e-9) ** alpha
        t3 = t2 + max(_dist(p2, p3), 1e-9) ** alpha
        for s in range(samples_per_segment):
            t = t1 + (t2 - t1) * s / samples_per_segment

            def L(pa, pb, ta, tb):
                if tb == ta:
                    return pa
                return tuple(((tb - t) * a + (t - ta) * b) / (tb - ta) for a, b in zip(pa, pb))
            A1 = L(p0, p1, t0, t1)
            A2 = L(p1, p2, t1, t2)
            A3 = L(p2, p3, t2, t3)
            B1 = L(A1, A2, t0, t2)
            B2 = L(A2, A3, t1, t3)
            out.append(L(B1, B2, t1, t2))
    out.append(tuple(points[-1]))
    return out


class ArcLengthPath:
    """Constant-speed parametrisation of a polyline: at(s) for s in [0, 1]
    returns the point at fraction s of the total length. Combine with a timing
    curve so screen speed follows the curve, not the spacing of control points
    (uneven control points are a classic cause of camera 'surging')."""

    def __init__(self, polyline):
        self.pts = [tuple(p) for p in polyline]
        self.cum = [0.0]
        for a, b in zip(self.pts, self.pts[1:]):
            self.cum.append(self.cum[-1] + _dist(a, b))
        self.length = self.cum[-1]

    def at(self, s):
        if self.length == 0:
            return self.pts[0]
        d = clamp01(s) * self.length
        lo, hi = 0, len(self.cum) - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if self.cum[mid] < d:
                lo = mid
            else:
                hi = mid
        seg = self.cum[hi] - self.cum[lo]
        a = 0.0 if seg == 0 else (d - self.cum[lo]) / seg
        return tuple(x + (y - x) * a for x, y in zip(self.pts[lo], self.pts[hi]))


CURVES = {
    "linear": linear,
    "smoothstep": smoothstep,
    "min_jerk": min_jerk,
    "ease_in_out_sine": ease_in_out_sine,
    "ease_in_out_cubic": ease_in_out_cubic,
    "ease_out_cubic": ease_out_cubic,
    "ease_in_cubic": ease_in_cubic,
    "ease_out_expo": ease_out_expo,
}
