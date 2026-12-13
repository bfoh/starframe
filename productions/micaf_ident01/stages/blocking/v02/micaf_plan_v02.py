"""MICAF ident 01, Direction A theatrical (360 f @ 24): the motion and light PLAN as pure functions of the frame.

No bpy here, so the same numbers are used by the Blender scene (blocking_a.py) and by system-python checks.
Frame ranges follow PLAN.md section 3; every value that is not in the plan is marked PROPOSAL (blocking choice).

Display levels vs emission. Face and type levels are DISPLAY levels (what the pixel should read, 0..1 of the lock-up
value); the scene converts them with level ** 2.2 (cinematic-ident display_to_linear), because under the Standard view
emission 1.0 IS the brand colour. Cut, spark, hairline, glint and blade values are emission strengths (> 1 glares).
"""
import math
import sys

sys.path.insert(0, "/Users/ebenezerbarning/.claude/skills/cinematic-ident/scripts")
import ident_curves as IC  # noqa: E402

FPS = 24
F_END = 360
CUT = 181                     # first frame of shot B (hidden join f180|181)
RESOLVE = 250                 # camera lands on the lock-up
D0_PULL = 0.36                # T-CAM-01: pull-back starts at 36 % of the final distance (Summit)


def keys(k, f):
    """Monotone cubic (PCHIP) through (frame, value) keys, clamped at both ends."""
    return IC.pchip(k, f)


def smooth(u):
    return IC.smoothstep(min(1.0, max(0.0, u)))


# ------------------------------------------------------------------ shot A camera
# forward speed along the push line (m/s): PCHIP keys, Gaussian-smoothed, quintic start (see _speed_table). Tuned so
# that: +10 % by f103 (plan: 9 %/s, +12 %), x3.86 at f139 (plan: x3.3-4.4), the mark plane is crossed between f147
# (8.9 cm in front) and f148 (5.0 cm behind the face, still inside the 6 cm deep cut), and the camera still travels at
# ~2.2 m/s into the join (plan: "keeps its speed into the cut").
SPEED_A = [(73, 0.0), (80, 0.30), (88, 0.42), (103, 0.52), (113, 1.0), (124, 2.5), (133, 3.3), (139, 3.4),
           (148, 3.35), (160, 2.9), (170, 2.45), (180, 2.2)]


SMOOTH_SIGMA = 4.0            # frames: Gaussian smoothing of the speed curve (PCHIP alone left jerk kicks at its keys)
PUSH_START, RAMP = 73, 10     # quintic ramp f73-83: the push leaves rest with zero acceleration (CAM-JERK-KICK at f73)


def _speed_table(sub=20):
    """Forward speed (m/s) on a 1/sub-frame grid, f1..CUT: PCHIP keys -> Gaussian smoothing -> quintic start ramp."""
    n = (CUT - 1) * sub + 1
    ts = [1 + i / sub for i in range(n)]
    raw = [keys(SPEED_A, t) if t > PUSH_START else 0.0 for t in ts]
    rad = int(3 * SMOOTH_SIGMA * sub)
    ker = [math.exp(-0.5 * (j / (SMOOTH_SIGMA * sub)) ** 2) for j in range(-rad, rad + 1)]
    ks = sum(ker)
    sm = []
    for i in range(n):
        acc = 0.0
        for j, w in enumerate(ker):
            q = i + j - rad
            q = -q if q < 0 else (2 * (n - 1) - q if q > n - 1 else q)   # reflect at the ends
            acc += raw[q] * w
        sm.append(acc / ks)
    return ts, [0.0 if t <= PUSH_START else v * _quintic((t - PUSH_START) / RAMP)
                for t, v in zip(ts, sm)]


def _quintic(u):
    u = min(1.0, max(0.0, u))
    return u * u * u * (u * (6 * u - 15) + 10)


def _integrate_a(d_lock, sub=20):
    ts, sp = _speed_table(sub)
    y, yy = {1: -d_lock}, -d_lock
    for i in range(1, len(ts)):
        yy += 0.5 * (sp[i] + sp[i - 1]) / FPS / sub
        if abs(ts[i] - round(ts[i])) < 1e-9:
            y[int(round(ts[i]))] = yy
    return y


def cam_a_lambda(d_lock):
    """Per frame f1-180: lambda = signed distance to the mark plane / D (1 at the opening, < 0 past the plane).
    Position = target + (P0 - target) * lambda, orientation fixed, so the target never leaves its pixel."""
    y = _integrate_a(d_lock)
    return {f: -v / d_lock for f, v in y.items()}


# ------------------------------------------------------------------ shot B camera
def cam_b_g(f):
    """Fraction of the T1 -> lock-up-camera distance: eased on DISTANCE (T-CAM-01) from 0.36 at f181 to 1 at f250."""
    if f >= RESOLVE:
        return 1.0
    u = (f - CUT) / (RESOLVE - CUT)
    # minimum-jerk on distance, not T-CAM-01's sine: the sine lands with a deceleration still on, which measured as a
    # CAM-JERK-KICK at f250 and CAM-EASE-ENDS-START 0.023 (v01 plan check, 30 Nov 2026). Same start, end and pivot.
    return D0_PULL + (1 - D0_PULL) * _quintic(u)


# ------------------------------------------------------------------ light (display levels / strengths)
# v02: the faces dim as the camera reaches the cut (f126-142), so the faces near the lens read as a dark frame around the
# window of light instead of flat red planes (both v01 critics, f144-147).
FACE_A = [(1, 0.0), (26, 0.0), (40, 0.12), (56, 0.32), (72, 0.55), (90, 0.75), (110, 0.8), (126, 0.8), (142, 0.3),
          (180, 0.3)]   # C-3: >= .5 by f72
FACE_B = [(181, 0.55), (200, 0.62), (225, 0.86), (246, 1.0), (341, 1.0), (352, 0.0), (360, 0.0)]          # exit: faces first
# v01 measured 62 % of pixels above 240 at f139/f141 (studio rule: <= 60 %): the cut now turns warm and dims from f122
# v02: peaks 14 -> 8 and the hold 6-9 -> 4-5: in v01 the strike glare was the largest, hottest thing in the frame
# above the mark through the whole readable phase (f25-120).
CUT_U = [(1, 0.0), (24, 0.0), (25, 2.0), (27, 5.0), (36, 8.0), (60, 5.0), (90, 4.0), (118, 4.5), (126, 3.0), (134, 1.6),
         (140, 0.9), (150, 0.6), (180, 0.6)]
CUT_L = [(1, 0.0), (48, 0.0), (49, 2.0), (51, 5.0), (60, 8.0), (84, 5.0), (110, 4.0), (126, 3.0), (134, 1.5), (150, 1.0),
         (180, 1.0)]
# v02: the cut OPENS from the hairline to its full shape (PLAN beat 2: "ignites x8 wider in 0.12 s"), instead of the
# whole card appearing at f25 (VERIFIED in v01). Value = 1 closed (on the hairline) -> 0 open, ease-out.
TEAR_U = (25, 28)
TEAR_L = (49, 52)


def tear_closed(f, win):
    a, b = win
    if f <= a:
        return 1.0
    if f >= b:
        return 0.0
    u = (f - a) / (b - a)
    return (1 - u) ** 2
CUT_B = [(181, 6.0), (215, 3.0), (246, 1.0), (347, 1.0), (358, 0.0), (360, 0.0)]                           # cuts leave last
CUT_WARM = [(1, 0.0), (122, 0.0), (136, 1.0), (180, 1.0)]    # cut light turns warm before the camera reaches it
CUT_WHITE = [(181, 0.0), (246, 1.0), (360, 1.0)]             # white-gold -> pure white at the lock-up
SPARK = [(1, 0.0), (12, 0.0), (13, 8.0), (15, 40.0), (24, 40.0), (30, 15.0), (50, 4.0), (60, 0.0), (360, 0.0)]
HAIR_U_LEN = [(12, 0.0), (13, 0.02), (24, 1.0)]              # T-LIGHT-11: tear T1 -> top edge in 0.46 s
HAIR_U_STR = [(12, 0.0), (13, 25.0), (25, 25.0), (29, 0.0)]
HAIR_L_LEN = [(42, 0.0), (43, 0.03), (48, 1.0)]              # lower tear T2 -> bottom edge, 0.25 s
HAIR_L_STR = [(42, 0.0), (43, 25.0), (49, 25.0), (53, 0.0)]
# v02: every blade is BEHIND the mark (v01 mirrored the ring field toward the lens, so it was drawn over the faces) and
# a black matte around the mark's rectangle hides them except through the cut, the gaps and the open keystone slot.
# Blades are sheets running along the push (they converge on its focus of expansion), not cards facing the lens.
# Shot B: the light behind the mark stays on until the keystone (Bridge) seals the slot at ~f246.
BLADE_OUT_GAIN = [(1, 0.0), (116, 0.0), (132, 0.7), (140, 1.0), (180, 1.0), (181, 1.0), (215, 0.6), (238, 0.3), (247, 0.0),
                  (360, 0.0)]
CORRIDOR_GAIN = [(1, 0.0), (118, 0.0), (136, 0.8), (146, 1.0), (180, 1.0), (181, 0.8), (220, 0.45), (240, 0.15),
                 (247, 0.0), (360, 0.0)]
# v01: the warm cut card filled the lens at f147 (a flat orange frame) and f148 snapped to the dark corridor: a flash.
# From f140 (under the densest blades) the cut cards stop drawing, so the cut is a WINDOW onto the corridor behind the
# mark and the approach flies into it continuously. They return for shot B.
CUT_HIDDEN_A = (140, 180)
# v02 join: the BridgeWipe crosses the lens at CONSTANT speed along the band normal, 0.15 m in front of the camera,
# centred on the cut (offset +v/2 at f180, -v/2 at f181); it keeps moving across camera B's lens and leaves. v01 eased
# it onto the lens and the Bridge left from rest: f176-185 were one flat colour (VERIFIED, both critics: blocks).
WIPE_DIST = 0.15              # m in front of the lens
WIPE_V = 0.052                # m per frame along the band normal; 0.036 covered f179-182 (4 f) in the sparse proof
WIPE_FRAMES = (166, 196)      # keyed and visible (it is outside the frame before and after)


def wipe_offset(f):
    return WIPE_V * (CUT - 0.5 - f)
GLINT_U = (290, 314)          # one glint down the upper cut ...
GLINT_L = (316, 334)          # ... then down the lower cut (C-6: emission > 1, shows as glare above white)
GLINT_STR = [(1, 0.0), (289, 0.0), (292, 10.0), (312, 10.0), (314, 0.0), (316, 0.0), (318, 10.0), (332, 10.0), (334, 0.0),
             (360, 0.0)]

# ------------------------------------------------------------------ type (PLAN beat 9, C-4)
LETTER_STAGGER = 0.12 * FPS   # 2.88 frames
LETTER_DUR = 0.4 * FPS        # 9.6 frames from black to full
TYPE_START = 251
TYPE_EXIT = (342, 352)


def letter_starts():
    """MICAF one letter every 0.12 s from f251; STUDIOS starts with MICAF's 3rd letter."""
    m = [TYPE_START + i * LETTER_STAGGER for i in range(5)]
    s = [m[2] + i * LETTER_STAGGER for i in range(7)]
    return m, s


def letter_level(f, start):
    if f >= TYPE_EXIT[0]:
        return 1.0 - smooth((f - TYPE_EXIT[0]) / (TYPE_EXIT[1] - TYPE_EXIT[0]))
    return smooth((f - start) / LETTER_DUR)


# ------------------------------------------------------------------ piece settle (shot B)
def settle(f, f0, f1, omega_t=8.6):
    """Critically damped approach (zeta = 1) from 1 at f0 to EXACTLY 0 at f1: (1 + w t) e^(-w t), with w chosen so
    the residual at f1 is 0.2 % of the travel, then a 0.3 s window removes that residual (MOT-FINAL-POS <= 1e-5 m)."""
    if f <= f0:
        return 1.0
    if f >= f1:
        return 0.0
    T = (f1 - f0) / FPS
    t = (f - f0) / FPS
    w = omega_t / T
    x = (1 + w * t) * math.exp(-w * t)
    win = 1.0 - smooth((t - (T - 0.3)) / 0.3)
    return x * win


# v02 keystone: the Bridge does not start on the lens any more (a proxy, BridgeWipe, crosses the lens). It waits BELOW
# the mark, displaced along the bisector of the two slashes (53.6 and 56.4 deg; the slot widens downward, so sliding up
# along the bisector never touches a pillar), with the light showing through the empty slot; the pillars seat first
# and the Bridge slides up into the slot last. v01: its travel was 91 % depth, so no landing could be seen.
def slide(f, f0, f1):
    """Keystone slide: minimum-jerk from 1 (held) at f0 to exactly 0 at f1, zero velocity AND acceleration at both
    ends. The critically damped settle starts with acceleration w^2, which is hidden at the cut for the pillars but
    measured as MOT-ACCEL-KICK at f223 for a piece released from a hold (v02 plan check, 30 Nov 2026)."""
    return 1.0 - _quintic((f - f0) / (f1 - f0))


SETTLE = {"RedPillar": (CUT, 224, (-0.11, -0.06, 0.03)),      # (start, seated, offset at start: x, y toward camera, z)
          "OrangePillar": (184, 228, (0.08, -0.09, -0.02)),
          "Bridge": (222, 246, "axis")}                         # "axis": KEY_D0 m down the slot's bisector, held to f222
KEY_D0 = 0.30
ORDER = ["RedPillar", "OrangePillar", "Bridge"]                 # MOT-ORDER: the keystone seats last


def summary():
    m, s = letter_starts()
    return {"speed_a": SPEED_A, "cut": CUT, "resolve": RESOLVE, "d0_pull": D0_PULL, "letters_micaf": m,
            "letters_studios": s, "type_complete": s[-1] + LETTER_DUR, "settle": SETTLE, "order": ORDER,
            "key_d0": KEY_D0, "wipe": {"dist": WIPE_DIST, "v": WIPE_V, "frames": WIPE_FRAMES},
            "tear": {"upper": TEAR_U, "lower": TEAR_L}}
