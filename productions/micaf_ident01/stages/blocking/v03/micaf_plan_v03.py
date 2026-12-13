"""MICAF ident 01, Direction A theatrical (360 f @ 24): the motion and light PLAN as pure functions of the frame.

No bpy here, so the same numbers are used by the Blender scene (blocking_a.py) and by system-python checks.
Frame ranges follow PLAN.md section 3 as revised by stages/blocking/v03/V03_DESIGN.md (the Netflix beats in MICAF
form); every value that is not in the plan is marked PROPOSAL (blocking choice).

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
# v03: after the crossing the camera slows (3.3 -> 0.6 m/s) while the bars thin out and one bar is left (the Netflix
# sting's 3.05-4.0 s), so the last bar barely grows into the cut (v02 kept 2.2 m/s into a swish).
SPEED_A = [(73, 0.0), (80, 0.30), (88, 0.42), (103, 0.52), (113, 1.0), (124, 2.5), (133, 3.3), (139, 3.4),
           (148, 3.3), (158, 2.6), (168, 1.6), (180, 0.6)]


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
# v03 (V03_DESIGN.md): the Netflix push-through. The M shreds into strands of its own colours (the faces dissolve while
# the strands brighten: v02 dimmed the faces and the light went out at entry), the camera crosses the notch into a
# wall-to-wall field of slanted bars, the bars go out one by one until one is left, the cut lands on that bar, the bar
# widens into the Bridge made of light, beams converge to form the pillars, and the Bridge turns to its gradient last.
FACE_A = [(1, 0.0), (26, 0.0), (40, 0.12), (56, 0.32), (72, 0.55), (90, 0.75), (110, 0.8), (120, 0.8), (140, 0.0),
          (180, 0.0)]   # C-3: >= .5 by f72; f120-140: the ink dissolves into strands (sparse proof: faces still lit at
                        # f144 showed the notch's walls as flat planes, as in v01)
HITS = (25, 32)               # P7: HIT 2 seven frames after HIT 1 (v02: 24), so the two strikes read as one cut
CUT_U = [(1, 0.0), (24, 0.0), (25, 2.0), (27, 5.0), (36, 8.0), (60, 5.0), (90, 4.0), (118, 4.5), (126, 3.0), (134, 1.6),
         (140, 0.6), (146, 0.0), (180, 0.0)]
CUT_L = [(1, 0.0), (31, 0.0), (32, 2.0), (34, 5.0), (43, 8.0), (67, 5.0), (110, 4.0), (126, 3.0), (134, 1.5), (142, 0.4),
         (146, 0.0), (180, 0.0)]
# The cut OPENS from the hairline to its full shape (PLAN beat 2: "ignites x8 wider in 0.12 s"). Value = 1 closed (on
# the hairline) -> 0 open, ease-out. P9: at the exit it closes back onto the hairline (ease-in).
TEAR_U = (25, 28)
TEAR_L = (32, 35)
EXIT_CLOSE = (344, 353)


def tear_closed(f, win):
    a, b = win
    if f <= a:
        return 1.0
    if f >= b:
        return 0.0
    u = (f - a) / (b - a)
    return (1 - u) ** 2


def cut_closed(f):
    """Shape-key value of a cut card for the whole film: the tear (TEAR_U / TEAR_L is passed by the caller) is applied
    separately; this is the exit only: 0 open -> 1 on the hairline over EXIT_CLOSE."""
    a, b = EXIT_CLOSE
    return smooth((f - a) / (b - a))


CUT_WARM = [(1, 0.0), (122, 0.0), (136, 1.0), (180, 1.0)]    # cut light turns warm before the camera reaches it
# P6: shot B's cut starts dark, warms up while the pillars form, and settles to white on the seal (v02: 6.0 at f181)
# sparse proofs: lit from f196, then f214, the empty notch read as a flat beige plane (dim warm light) -> the cut stays
# dark while the pieces form and lights WHITE with the keystone's seal (the light returns to the cut)
CUT_B = [(181, 0.0), (238, 0.0), (248, 1.0), (344, 1.0), (353, 0.9), (357, 0.0), (360, 0.0)]
CUT_WHITE = [(181, 1.0), (360, 1.0)]                         # shot B's cut is white
SPARK = [(1, 0.0), (12, 0.0), (13, 8.0), (15, 40.0), (24, 40.0), (30, 15.0), (50, 4.0), (60, 0.0), (353, 0.0), (355, 10.0),
         (358, 0.0), (360, 0.0)]                             # P9: the last spark goes out where the first one lit
HAIR_U_LEN = [(12, 0.0), (13, 0.02), (24, 1.0)]              # T-LIGHT-11: tear T1 -> top edge in 0.46 s
HAIR_U_STR = [(12, 0.0), (13, 25.0), (25, 25.0), (29, 0.0), (348, 0.0), (351, 3.0), (354, 3.0), (358, 0.0)]
HAIR_L_LEN = [(25, 0.0), (26, 0.03), (31, 1.0)]              # lower tear T2 -> bottom edge, 0.25 s (P7: f26-31)
HAIR_L_STR = [(25, 0.0), (26, 25.0), (32, 25.0), (36, 0.0), (348, 0.0), (351, 3.0), (354, 3.0), (358, 0.0)]
HAIR_EXIT_LEN = [(340, 1.0), (351, 1.0), (358, 0.0)]          # P9: the hairline runs back into T1 / T2
# beat 5: the shred. Each strand starts at its own frame in SHRED_T0 (the shred spreads), all share the SHRED gain.
SHRED = [(1, 0.0), (106, 0.0), (118, 0.45), (132, 1.0), (142, 0.9), (147, 0.4), (150, 0.0), (360, 0.0)]
SHRED_T0 = (106, 128)
# beats 6-7: the bar field. BAR_GAIN for all bars; each bar goes out on its own frame in BAR_THIN (fade BAR_FADE f).
BAR_GAIN = [(1, 0.0), (112, 0.0), (128, 0.5), (140, 1.0), (180, 1.0), (181, 0.0), (360, 0.0)]
BAR_THIN = (156, 178)
BAR_FADE = 3.0
LAST_BAR_D = 3.0              # m ahead of camera A at f180: the one bar left (a scaled copy of shot B's first frame)
LAST_BAR_T0 = 146
# beat 8: the Bridge made of light, then the pillars from converging beams, then the keystone turns to object last
# sparse proof: #FFF0D6 at 1.8 rendered pure white over 11-14 % of the frame f182-196 -> gold, 1.3
BRIDGE_C = "#FFD08A"          # gold: the far end of the bar field, the last bar, the Bridge made of light
BRIDGE_LIGHT = [(181, 1.3), (240, 1.3), (246, 1.3), (247, 0.0), (360, 0.0)]
BRIDGE_THIN = (181, 193)      # the bar widens into the Bridge's shape (ease-out, like the tear)
THIN_K = 0.12                 # the bar's width as a share of the Bridge's
# Each piece's gradient SWEEPS across it along the slot's bisector (u_key) over FILL[piece], just behind the landing
# beams: the Red pillar from its lower left up (its beams rise), the Orange pillar from its upper right down (its beams
# descend), then the keystone, the Bridge, from the bottom up, pushing its light out of the top (the seal). Sparse proof:
# a uniform fade read as a dark translucent rectangle, and the Bridge's cross-fade as a colour change, not an event.
FILL = {"RedPillar": (202, 230), "OrangePillar": (206, 234), "Bridge": (240, 247)}
SWEEP_DIR = {"RedPillar": +1, "OrangePillar": -1, "Bridge": +1}
SWEEP_SOFT = {"RedPillar": 0.05, "OrangePillar": 0.05, "Bridge": 0.03}   # m
BEAMS = {"RedPillar": (70, (200, 228), +1), "OrangePillar": (70, (204, 232), -1)}  # n, landing window, travel sign
BEAM_DUR = (14, 20)           # frames of travel, minimum-jerk
BEAM_DIST = (0.6, 1.6)        # m of travel along the beam's own axis
BEAM_FADE = 6                 # frames from landing to gone
BEAM_STR = 2.2
FACE_EXIT = [(341, 1.0), (352, 0.0)]                           # exit: faces first


def sweep(f, piece):
    """Share of the piece the sweep has passed: linear for the pillars (it trails their landing beams), eased for the
    keystone."""
    a, b = FILL[piece]
    u = min(1.0, max(0.0, (f - a) / (b - a)))
    return smooth(u) if piece == "Bridge" else u


def fill(f, piece):
    """Share of the piece showing its gradient (sweep x exit): what the fill-order and seal checks read."""
    lvl = sweep(f, piece)
    if f >= FACE_EXIT[0][0]:
        lvl *= 1.0 - smooth((f - FACE_EXIT[0][0]) / (FACE_EXIT[1][0] - FACE_EXIT[0][0]))
    return lvl


def piece_on(f, piece):
    """Display level of a piece's gradient behind its sweep (1 from the sweep's start, then the exit)."""
    a = FILL[piece][0]
    lvl = 1.0 if f >= a else 0.0
    if f >= FACE_EXIT[0][0]:
        lvl *= 1.0 - smooth((f - FACE_EXIT[0][0]) / (FACE_EXIT[1][0] - FACE_EXIT[0][0]))
    return lvl


def thin(f):
    return tear_closed(f, BRIDGE_THIN)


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


def cam_b_progress(f):
    """Share of camera B's pull-back already done (0 at f181, 1 at the lock-up)."""
    return (cam_b_g(f) - D0_PULL) / (1 - D0_PULL)


def summary():
    m, s = letter_starts()
    return {"speed_a": SPEED_A, "cut": CUT, "resolve": RESOLVE, "d0_pull": D0_PULL, "letters_micaf": m,
            "letters_studios": s, "type_complete": s[-1] + LETTER_DUR, "hits": HITS,
            "tear": {"upper": TEAR_U, "lower": TEAR_L, "exit": EXIT_CLOSE}, "shred_t0": SHRED_T0,
            "bar_thin": BAR_THIN, "last_bar_d": LAST_BAR_D, "bridge_thin": BRIDGE_THIN, "fill": FILL,
            "beams": BEAMS, "beam_dur": BEAM_DUR, "beam_dist": BEAM_DIST}
