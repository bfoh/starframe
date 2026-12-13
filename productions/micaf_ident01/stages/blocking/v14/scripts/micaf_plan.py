"""MICAF ident 01, Direction A theatrical (360 f @ 24): the motion and light PLAN as pure functions of the frame.

No bpy here, so the same numbers are used by the Blender scene (blocking_a.py) and by system-python checks.
Frame ranges follow PLAN.md section 3 as revised by stages/blocking/v03/V03_DESIGN.md (the Netflix beats in MICAF
form) and stages/blocking/v04/V04_DESIGN.md (V1-V7, the Director: "Yes, build v04") and stages/blocking/v05/V05_DESIGN.md
(V8-a, V9-V12, the Director: "Yes, build v05") and stages/blocking/v06/V06_DESIGN.md (V20 first, V21, V14-V17, and
V22: the Director, "let the strands emanate from the M"); every value that is not in the plan is marked PROPOSAL (blocking
choice). Earlier plans are kept as stages/blocking/v0N/micaf_plan_v0N.py.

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
CUT = 199                     # first frame of shot B (hidden join f198|199). V13 (v05): 18 f later (v04: f181), the
                              # strand act's time; shot B's assembly is 18 f shorter (RESOLVE unchanged)
RESOLVE = 247                 # camera lands on the lock-up. V17 (v06): 3 f earlier (v05: f250), so camera B has
                              # 98 % of its pull-back done when the keystone's sweep starts (v05: 95.5 %)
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
V0_B = 0.5                    # V5: camera B leaves the cut already moving (start velocity, share of the mean speed)


def _quintic_v0(u, v0):
    """Quintic with p(0)=0, p'(0)=v0, p''(0)=0, p(1)=1, p'(1)=p''(1)=0 (v0 = 0: minimum jerk)."""
    u = min(1.0, max(0.0, u))
    return v0 * u + (10 - 6 * v0) * u ** 3 + (-15 + 8 * v0) * u ** 4 + (6 - 3 * v0) * u ** 5


def cam_b_g(f):
    """Fraction of the T1 -> lock-up-camera distance: eased on DISTANCE (T-CAM-01) from 0.36 at f181 to 1 at f250."""
    if f >= RESOLVE:
        return 1.0
    u = (f - CUT) / (RESOLVE - CUT)
    # v01-v03: minimum jerk (the sine of T-CAM-01 landed with a deceleration still on: CAM-JERK-KICK at f250). v04 (V5):
    # the same landing, but the pull-back starts with velocity V0_B, so the Bridge does not sit cropped f181-193
    # (v03: 0.04 of the pull-back done by f193).
    return D0_PULL + (1 - D0_PULL) * _quintic_v0(u, V0_B)


# ------------------------------------------------------------------ light (display levels / strengths)
# v03 (V03_DESIGN.md): the Netflix push-through. The M shreds into strands of its own colours (the faces dissolve while
# the strands brighten: v02 dimmed the faces and the light went out at entry), the camera crosses the notch into a
# wall-to-wall field of slanted bars, the bars go out one by one until one is left, the cut lands on that bar, the bar
# widens into the Bridge made of light, beams converge to form the pillars, and the Bridge turns to its gradient last.
# V6: the faces fill by a SWEEP left to right along the brand gradient (FACE_SWEEP_A), at full level behind the front,
# after the second strike's ignition has settled (v03 faded them in uniformly under the cut's glow: muddy brown).
# f120-140: the ink dissolves into strands (sparse proof v03: faces still lit at f144 showed the notch's walls as planes)
# V8-a (v05): no shred; the faces stay whole and lit until the camera crosses the mark's plane, so the bar field is seen
# only through the cut (v04: the shred looked like the bars and both critics saw no window; VERIFIED by diagnostic)
# V16 (v06): the faces fade out over f141-146 (v05 lost them in one frame at the crossing: luma -16.6, f145 -> f146),
# while the strands behind the mark are revealed (STRAND_FILL), so the M dissolves into its own light
FACE_LEVEL_A = [(1, 0.0), (43, 0.0), (44, 0.8), (141, 0.8), (146, 0.0), (180, 0.0)]
FACE_CLEAR_A = (137, 146)     # V16/V22: the faces turn transparent over these frames (proof 4: clearing with the fade
                              # f141-146 still stepped +9.8 at f144)
FACE_SWEEP_A = (44, 74)       # C-3: the faces are >= half filled by f59 and complete by f74
FACE_SOFT_A = 0.06            # m
HITS = (25, 32)               # P7: HIT 2 seven frames after HIT 1 (v02: 24), so the two strikes read as one cut
# V6: after the ignition the cut settles to 1.5 (white, little glow). v03 held 4-8 until f118: its glow alone put 2100-
# 3300 of the mark's 3860 px at value >= 40, saturation 0.15, before the faces had any light.
# V1-a: the cut's interior clears f118-126 (no warm colour, no slow fade: a dim cut reads as a flat plane, v03 VERIFIED);
# its light moves to the RIM (RIM_A), so the bar field is seen through a lit window.
CUT_U = [(1, 0.0), (24, 0.0), (25, 2.0), (27, 5.0), (31, 6.0), (37, 3.0), (44, 1.5), (106, 1.5), (107, 0.0), (180, 0.0)]
CUT_L = [(1, 0.0), (31, 0.0), (32, 2.0), (34, 5.0), (38, 6.0), (44, 2.5), (50, 1.5), (106, 1.5), (107, 0.0), (180, 0.0)]


def iris_a(f):
    """V8-a: share of each cut's interior cleared (ease-out from the centroid). v10 render 3 (IRIS_A_V10): after f103,
    the frame the Director chose, the clearing continues more slowly (cubic Hermite from f103's value with slope m0 per
    frame to 1 at f1, monotone), so the cut's glow fades over ~8 frames instead of collapsing in 2 (render 2: the halo
    above the mark fell 86.6 -> 39.0 over f103-105; both critics read a blink)."""
    a, b = IRIS_A
    v10 = globals().get("IRIS_A_V10") if globals().get("COMB_ON") else None
    if v10 and f > v10[0]:
        f0, f1, m0 = v10
        p0 = smooth((f0 - a) / (b - a))
        T = f1 - f0
        t = min(1.0, (f - f0) / T)
        return ((2 * t ** 3 - 3 * t ** 2 + 1) * p0 + (t ** 3 - 2 * t ** 2 + t) * T * m0 + (-2 * t ** 3 + 3 * t ** 2))
    return smooth((f - a) / (b - a))
# V20 (v06): the rims at 1.0 (v05: 4.0). Their Fog Glow filled the open notch, so the cut never read dark (both v05
# critics; VERIFIED: compositor off 66-67 % dark, rims 1.0 -> 0.51-0.69 dark, 4.0 -> 0.00). V16: they fade with the faces.
RIM_A = [(1, 0.0), (100, 0.0), (106, 1.0), (141, 1.0), (146, 0.0), (180, 0.0)]   # V1-a: the light at the cut's edges
# V8-a: the interior clears as an IRIS from each cut's centroid outward (v04 faded it as a whole: a pale grey wash
# f122-124); 0 = nothing cleared, 1 = cleared to the rim. The interior strength (CUT_U/CUT_L) holds until it is done.
IRIS_A = (101, 107)           # V13: the window opens 18 f earlier (V8-a: f119-125), so the strands are
                              # born inside it (NF_01 beats 1-2)
RIM_PX = 3.0                  # rim width held constant on screen (px at 320 wide)
# The cut OPENS from the hairline to its full shape (PLAN beat 2: "ignites x8 wider in 0.12 s"). Value = 1 closed (on
# the hairline) -> 0 open, ease-out. P9: at the exit it closes back onto the hairline (ease-in).
TEAR_U = (25, 28)
TEAR_L = (32, 35)
EXIT_CLOSE = {"U": (341, 346), "L": (336, 341)}   # V4/V9: the lower cut goes first, then the upper (each >= 4 f)


def tear_closed(f, win):
    a, b = win
    if f <= a:
        return 1.0
    if f >= b:
        return 0.0
    u = (f - a) / (b - a)
    return (1 - u) ** 2


def cut_closed(f, which="U"):
    """Shape-key value of a cut card for the whole film: the tear (TEAR_U / TEAR_L is passed by the caller) is applied
    separately; this is the exit only: 0 open -> 1 on the hairline over EXIT_CLOSE[which]."""
    a, b = EXIT_CLOSE[which]
    return smooth((f - a) / (b - a))


CUT_WARM = [(1, 0.0), (180, 0.0)]          # V1-a: no warm turn (v03: f122-136 warmed the cut into an orange plane)
# P6: shot B's cut starts dark, warms up while the pillars form, and settles to white on the seal (v02: 6.0 at f181)
# sparse proofs: lit from f196, then f214, the empty notch read as a flat beige plane (dim warm light) -> the cut stays
# dark while the pieces form and lights WHITE with the keystone's seal (the light returns to the cut)
# V3: the keystone seals at f247; only then does the cut light: its rim first (RIM_B, glare), the interior f248-251.
CUT_B = {"U": [(199, 0.0), (248, 0.0), (250, 1.0), (346, 1.0), (347, 0.0), (360, 0.0)],   # sparse proof: f248-251
         "L": [(199, 0.0), (248, 0.0), (250, 1.0), (336, 1.0), (341, 0.0), (360, 0.0)]}   # showed 2 grey frames
RIM_B = [(199, 0.0), (247, 0.0), (248, 2.5), (250, 2.5), (253, 0.0), (360, 0.0)]


def cut_b_strength(f, which="U"):
    return keys(CUT_B[which], f)
CUT_WHITE = [(199, 1.0), (360, 1.0)]                         # shot B's cut is white
SPARK = [(1, 0.0), (12, 0.0), (13, 8.0), (15, 40.0), (24, 40.0), (30, 8.0), (36, 2.0), (40, 0.0), (348, 0.0), (349, 15.0),
         (350, 40.0), (352, 40.0), (353, 0.0), (360, 0.0)]   # V9: the last spark flares at T1 like the first (40) and
                                                             # holds alone f350-352 (v04: 2 px at luma 82, one frame)
SPARK_EXIT_SCALE = (347, 354, 3.0)  # V14 (v06): the exit spark at 3x radius (2.6 px at f350; v05 0.86 px never glared;
                                    # one-frame test: 12 px over the glare threshold). The opening spark is unchanged.
HAIR_U_LEN = [(12, 0.0), (13, 0.02), (24, 1.0)]              # T-LIGHT-11: tear T1 -> top edge in 0.46 s
HAIR_U_STR = [(12, 0.0), (13, 25.0), (25, 25.0), (29, 0.0), (344, 0.0), (346, 3.0), (349, 3.0), (350, 0.0)]
HAIR_L_LEN = [(25, 0.0), (26, 0.03), (31, 1.0)]              # lower tear T2 -> bottom edge, 0.25 s (P7: f26-31)
HAIR_L_STR = [(25, 0.0), (26, 25.0), (32, 25.0), (36, 0.0)]  # V4: the lower cut goes out as it collapses (no hairline)
HAIR_EXIT_LEN = [(340, 1.0), (346, 1.0), (350, 0.0)]          # V4/V9: the upper hairline runs back into T1 (4 f)
# beat 5: the shred. Each strand starts at its own frame in SHRED_T0 (the shred spreads), all share the SHRED gain.
SHRED = [(1, 0.0), (106, 0.0), (118, 0.45), (132, 1.0), (142, 0.9), (147, 0.4), (150, 0.0), (360, 0.0)]
SHRED_ON = False              # V8-a (v05): the strands are built (PLAN-SHRED-INSIDE still reads them) but never shown
SHRED_T0 = (106, 128)
# beats 6-7: the bar field. BAR_GAIN for all bars; each bar goes out on its own frame in BAR_THIN (fade BAR_FADE f).
BAR_GAIN = [(1, 0.0), (108, 0.0), (122, 0.8), (132, 1.0), (180, 1.0), (181, 0.0), (360, 0.0)]  # V1-a: lit window
# V2: three tiers of going out. The 12 bars that stay most visible go out one a frame, nearest first (out at f168-179);
# the next 40 over f160-167; the rest (small, far) over f156-163.
BAR_THIN = (156, 163)
BAR_MID = (157, 164)          # V10 (v05): 3 f earlier (v04: f160-167)
BAR_LAST0 = 165               # V10: the last 12 go out f165.5-176.5, so the gold bar is alone f177-180 (v04: f180 only)
BAR_N_LAST, BAR_N_MID = 12, 40
BAR_W = (0.003, 0.02)         # m (v03: up to 0.045, which read as flat boards)
BAR_FADE = 3.0
LAST_BAR_D = 3.0              # m ahead of camera A at f180: the one bar left (a scaled copy of shot B's first frame)
LAST_BAR_T0 = 189             # V13: the gold strand joins the settled wall (v04: f146)
# beat 8: the Bridge made of light, then the pillars from converging beams, then the keystone turns to object last
# sparse proof: #FFF0D6 at 1.8 rendered pure white over 11-14 % of the frame f182-196 -> gold, 1.3
BRIDGE_C = "#FFD08A"          # gold: the far end of the bar field, the last bar, the Bridge made of light
BRIDGE_LIGHT = [(199, 1.3), (240, 1.3), (246, 1.3), (247, 0.0), (360, 0.0)]
BRIDGE_THIN = (199, 205)      # V13: 6 f (v04: f181-193)      # the bar widens into the Bridge's shape (ease-out, like the tear)
BRIDGE_RIM = [(199, 0.0), (201, 0.0), (205, 2.2), (246, 2.2), (247, 0.0), (360, 0.0)]  # V5: the edge that glows
BRIDGE_RIM_W = 0.010          # m
THIN_K = 0.045                # the bar's width as a share of the Bridge's. V21 (v06): 0.045 (v05: 0.12, a 4-5 px tapered
                              # blade at the join), so the Bridge starts inside the 2 px strand that shot B opens on
LAST_STRAND = True            # V21: the strand left before the cut is a thin edge-to-edge strand (blocking_a.py)
LAST_STRAND_PX = 2.0          # its width at the join, px at 320 (v05 wall strands after the push: about 1.5-4 px)
LAST_STRAND_HALF = 1.2        # m: half its length in shot B's space at f199 (past the frame edges)
LAST_STRAND_NARROW = 0.6      # its width when it appears (f189) as a share of the join's: it widens with the push
# Each piece's gradient SWEEPS across it along the slot's bisector (u_key) over FILL[piece], just behind the landing
# beams: the Red pillar from its lower left up (its beams rise), the Orange pillar from its upper right down (its beams
# descend), then the keystone, the Bridge, from the bottom up, pushing its light out of the top (the seal). Sparse proof:
# a uniform fade read as a dark translucent rectangle, and the Bridge's cross-fade as a colour change, not an event.
FILL = {"RedPillar": (215, 233), "OrangePillar": (217, 235), "Bridge": (240, 247)}   # V13: v04 (202, 230), (206, 234)
SWEEP_DIR = {"RedPillar": +1, "OrangePillar": -1, "Bridge": +1}
SWEEP_SOFT = {"RedPillar": 0.05, "OrangePillar": 0.05, "Bridge": 0.03}   # m
BEAMS = {"RedPillar": (70, (213, 231), +1), "OrangePillar": (70, (215, 233), -1)}  # V13: v04 (200, 228), (204, 232)  # n, landing window, travel sign
BEAM_DUR = (10, 14)           # frames of travel, minimum-jerk (V13: v04 14-20, so no beam starts before the cut)
BEAM_DIST = (0.6, 1.6)        # m of travel along the beam's own axis
BEAM_FADE = 6                 # frames from landing to gone
BEAM_STR = 2.2
# V4/V6: the exit starts 5 f earlier (hold 2.22 s) and the faces WIPE back the way they came (the keystone first),
# instead of fading through brown.
EXIT_SWEEP = {"Bridge": (330, 335), "RedPillar": (332, 339), "OrangePillar": (332, 339)}   # V9: f330 (v04: f337)


# ------------------------------------------------------------------ V13 (v05): the strand act (NF_01 study)
# Director, 1 Dec 2026: "study it carefully frame by frame, especially the strands of colors and how they come about,
# move and transition ... replicate similar for our project". NF_01 (KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/
# NF_01_netflix_ident/4_verified_principles/ANALYSIS.md) measured seven beats. v05 builds beats 1-6 from MICAF's own
# mark, colours and angle: one bundle of long parallel strands, attached to camera A, turned by a rig (rotating the
# bundle about the camera = turning the camera; the camera's own path and aim are unchanged).
STRAND_ON = True
STRAND_N_WALL, STRAND_N_RING = 150, 200      # sparse proof 2: 230/250 at strength 3 put 54-68 % of the frame near white      # strands that make the wall / that surround the axis (the burst)
STRAND_SEED = 41
STRAND_HAIR_T0 = 104          # beat 1: one hairline, alone f104-115 (NF_01: 1.13 s alone; here 0.5 s)
STRAND_GROUPS = 8             # beat 2: groups split out of the hairline, inner first (NF_01: 1 -> 45 strands in 1.7 s)
STRAND_OPEN0, STRAND_OPEN_STEP, STRAND_OPEN_DUR = 112, 4, 12   # group g opens f112+4g .. +12 (all open by f152)
STRAND_FADE_IN = 6.0
# beat 3: the bundle's direction in camera space, (frame, yaw deg (+ = right), pitch deg (+ = up)); Catmull-Rom.
# The vanishing point sits above the window (same x as the aim), comes down into frame at the crossing, passes the
# centre (f155: the burst), arcs to the lower right and leaves through the right edge (NF_01: in frame 1.12 s).
STRAND_DIR = [(100, None, 32.0), (146, None, 14.0), (155, 0.0, 0.0), (162, 16.0, -8.0), (168, 55.0, -4.0),
              (173, 90.0, 0.0), (199, 90.0, 0.0)]          # None: the aim's yaw (VP above the window)
STRAND_ROLL = (171, 195, 2.25)  # beat 4: parallel strands turn to the Bridge's angle; NF_01 fit 90(1-(1-u)^2.25)
STRAND_PUSH = (184, 196)      # beat 5: the wall pushes in (the rig moves toward the camera: strands widen and spread)
STRAND_PUSH_K = 0.45          # push distance as a share of the wall strands' median depth
STRAND_GATHER = (190, 195)    # beat 6: strands go out, farthest from the gold strand's line first
STRAND_FADE_OUT = 3.0
STRAND_W = (0.0025, 0.007)    # wall strands' width on screen, share of the frame width (NF_01 wall 0.5-0.85 % W)
STRAND_STR = 1.0
STRAND_STR_C = [1.6, 1.25, 1.2, 1.05, 0.95, 0.95, 0.85, 0.75]  # crimson .. pale gold (sparse proof 3: gold at 0.55-0.65 read tan)
STRAND_HAIR_STR = 10.0
STRAND_FALLOFF = 8.0         # m: strength x k / (k + distance)
STRAND_PAL_GAMMA = 1.35      # > 1: more of the deep end of the palette (NF_01's wall is saturated)
STRAND_ACCENT = 0.05          # share of strands in a colour from the other end of the palette (NF_01's accents)
STRAND_VIS = (100, 198)

# ------------------------------------------------------------------ V22 (v06): the strands emanate from the M
# Director, 1 Dec 2026, after "Yes, build v06": "let the strands emanate from the M". In v05 they split out of a hairline
# seen through the open cut, apart from the mark. v06: every strand leaves the M's face at its own point, in the face's
# colour there (the brand gradient, red on the left -> orange on the right), and runs toward the camera, so the mark
# radiates its own light. The bundle runs along camera A's travel, whose vanishing point is the cut's centroid (the push
# aims there), so the strands stay fixed to the mark while the camera pushes. The first strand leaves T1 (where the
# opening spark was) in gold, the cut's light; the rest follow in groups, outward from the cut. Beyond the mark's plane
# the same lines stay hidden until the faces fade (STRAND_FILL); then the whole bundle shows, with the camera inside it.
STRAND_EMANATE = True
STRAND_DIR = [(100, None, "AIM"), (146, None, "AIM"), (155, 0.0, 0.0), (162, 16.0, -8.0), (168, 55.0, -4.0),
              (173, 90.0, 0.0), (199, 90.0, 0.0)]    # v06: the vanishing point sits on the cut's centroid until f146
STRAND_SPIN = (148, 168, 90.0)   # deg: the bundle turns a quarter about its own axis while the view turns (a bank), so
                                 # the strands that leave the face BELOW the cut become the wall, sorted by face colour
STRAND_GROW = 10.0               # f: a strand runs out from the face toward the lens (ease-out)
STRAND_EMA_T0 = 104              # the first strand, from T1, in gold
STRAND_OPEN0, STRAND_OPEN_STEP = 108, 4    # groups 1-7 leave the face at f108, 112, ... 132, inner first
STRAND_FILL = (136, 150)         # the lines beyond the mark's plane are revealed (the depth clip opens) as the faces fade
                                 # (proof 2, f138-146: mean luma +28 over f144-146)
STRAND_SPREAD = (146, 166)       # the bundle opens from the mark's size to the wall's (shape keys)
STRAND_EMA_PX = (1.0, 2.2)       # px at 320: a strand's width on screen at birth. Each is a cone with its apex at the
                                 # camera, so it keeps that width from the face to the lens (proof 1: constant metres
                                 # made 5-20 px wedges toward the lens). On the wall it has v05's constant width.
STRAND_REACH = [(100, 0.55), (124, 0.6), (140, 1.0), (180, 1.0)]   # a ray runs out to (1 - reach) of the face's
                                 # distance: 2.2x the root's distance from the cut early, to the lens by f140
STRAND_WALL_FAN = 1.8            # the wall leaves the face over a fan 1.8x wider than the one it fills
STRAND_EMA_HAIR_STR = 2.0        # the first strand (v05's hairline was 10, seen only through the notch)
STRAND_WALL_R = (0.36, 0.46)     # m: the wall's strands leave the face on this band below the cut's centroid
STRAND_EMA_GOLD = "#FFB35C"      # V19: the cut's light, deeper than v05's pale gold (which read grey-tan)
STRAND_STR_C = [1.45, 1.4, 1.3, 1.2, 1.0, 0.9, 0.8, 0.75]   # the brand gradient in 8 steps, red .. orange (proof 1: orange overlaps read yellow-white)
STRAND_NEAR = 0.25               # m: strands fade out nearer the lens than this (no giant bars at the crossing)
STRAND_FALLOFF_E = 4.0           # m: k in k / (k + distance) for the emanating strands (v05: 8; proof 2 burst luma 112)
STRAND_TUNNEL_T0 = 150           # the wall strands that are off screen on the wall appear in the tunnel from here


def catmull(keys_, f, idx):
    """Catmull-Rom through (frame, v...) keys, component idx; clamps outside."""
    ks = [(k[0], k[idx]) for k in keys_]
    if f <= ks[0][0]:
        return ks[0][1]
    if f >= ks[-1][0]:
        return ks[-1][1]
    i = max(j for j in range(len(ks) - 1) if ks[j][0] <= f)
    p0, p1, p2, p3 = ks[max(0, i - 1)], ks[i], ks[i + 1], ks[min(len(ks) - 1, i + 2)]
    t = (f - p1[0]) / (p2[0] - p1[0])
    dt = p2[0] - p1[0]
    m1 = (p2[1] - p0[1]) / (p2[0] - p0[0]) * dt if p2[0] != p0[0] else 0.0
    m2 = (p3[1] - p1[1]) / (p3[0] - p1[0]) * dt if p3[0] != p1[0] else 0.0
    if i == 0:
        m1 = 0.0
    if i + 1 == len(ks) - 1:
        m2 = 0.0
    t2, t3 = t * t, t * t * t
    return (2 * t3 - 3 * t2 + 1) * p1[1] + (t3 - 2 * t2 + t) * m1 + (-2 * t3 + 3 * t2) * p2[1] + (t3 - t2) * m2


def strand_roll(f, phi_end):
    a, b, p = STRAND_ROLL
    u = min(1.0, max(0.0, (f - a) / (b - a)))
    return phi_end * (1 - (1 - u) ** p)


def strand_push(f):
    a, b = STRAND_PUSH
    return smooth((f - a) / (b - a))


def sweep(f, piece):
    """Share of the piece the sweep has passed: linear for the pillars (it trails their landing beams), eased for the
    keystone; at the exit the front runs back the way it came (V4/V6)."""
    a, b = FILL[piece]
    u = min(1.0, max(0.0, (f - a) / (b - a)))
    s = smooth(u) if piece == "Bridge" else u
    e0, e1 = EXIT_SWEEP[piece]
    if f > e0:
        s *= 1.0 - smooth((f - e0) / (e1 - e0))
    return s


def fill(f, piece):
    """Share of the piece showing its gradient: what the fill-order and seal checks read."""
    return sweep(f, piece)


def piece_on(f, piece):
    """Display level of a piece's gradient behind its sweep (1 from the sweep's start to the end of its exit wipe)."""
    return 1.0 if FILL[piece][0] <= f <= EXIT_SWEEP[piece][1] else 0.0


def face_share_a(f):
    """V6: share of the one-piece M that shot A's face sweep has passed."""
    a, b = FACE_SWEEP_A
    return min(1.0, max(0.0, (f - a) / (b - a)))


def face_readable(f):
    """Display level of shot A's faces counted as readable: the level once the sweep has passed (>= 95 %), else 0."""
    return keys(FACE_LEVEL_A, f) if face_share_a(f) >= 0.95 else 0.0


def thin(f):
    return tear_closed(f, BRIDGE_THIN)


# V13 (v05): the bar field is replaced by the strand act; its code stays for v03/v04 (BAR_ON).
BAR_ON = False
BAR_N = 600                   # v04 full-render QC: at 420 bars, V2's narrower bars (log-mean width 0.009 m, v03 0.016)
                              # dropped PLAN-SPECTRUM-COVER from 0.554 to 0.455; more bars of the same width restore it
GLINT_U = (283, 303)          # one glint down the upper cut ... (V9/V11: retimed into the shorter hold)
GLINT_L = (306, 318)          # ... then down the lower cut (C-6: emission > 1, shows as glare above white)
GLINT_PEAK = 6.0              # V15 (v06): set by the glint test (diag/glint_test), see V06_DESIGN.md
GLINT_STR = [(1, 0.0), (282, 0.0), (287, GLINT_PEAK), (301, GLINT_PEAK), (303, 0.0), (306, 0.0), (309, GLINT_PEAK),
             (315, GLINT_PEAK), (318, 0.0), (360, 0.0)]      # V11: fades in over 5 f
GLINT_IN = 0.05               # m: V11, the head starts this far down VL->VA and the lower glint stops this short of B2
GLINT_LEN, GLINT_W = 0.18, 0.022   # V7 (sparse 2: 0.12 x 0.008 read as a 1 px sliver, 42-69 px changed): a streak along the cut's EDGE, over the face (v03: a 8 mm dot, white on white)

# ------------------------------------------------------------------ type (PLAN beat 9, C-4)
LETTER_STAGGER = 0.12 * FPS   # 2.88 frames
# v01-v04: LETTER_DUR = 0.4 s (9.6 frames from black to full)
LETTER_DUR = 0.25 * FPS       # V9 (v05): 6 frames (v04: 0.4 s), so the lock-up completes 6.5 f sooner
STUDIOS_WITH = 1              # V9: STUDIOS starts with MICAF's 2nd letter (v04: the 3rd)
TYPE_START = 251
TYPE_EXIT = (330, 340)        # V9: the exit starts at f330 (hold 2.20 s >= 2.2; v04 f337)


def letter_starts():
    """MICAF one letter every 0.12 s from f251; STUDIOS starts with MICAF's 3rd letter."""
    m = [TYPE_START + i * LETTER_STAGGER for i in range(5)]
    s = [m[STUDIOS_WITH] + i * LETTER_STAGGER for i in range(7)]
    return m, s


def letter_level(f, start):
    if f >= TYPE_EXIT[0]:
        return 1.0 - smooth((f - TYPE_EXIT[0]) / (TYPE_EXIT[1] - TYPE_EXIT[0]))
    return smooth((f - start) / LETTER_DUR)


def cam_b_progress(f):
    """Share of camera B's pull-back already done (0 at f181, 1 at the lock-up)."""
    return (cam_b_g(f) - D0_PULL) / (1 - D0_PULL)


# ------------------------------------------------------------------ v07: V23-V27 of the v06 report
# The Director, 2 Dec 2026, to "Build v07 with V23 (fix the stop at the pass-through) first?": "Yes, build v07"
# (stages/blocking/v07/V07_DESIGN.md). Read as the v06 report's section 7, V23 first, then V24-V27.
# V23 (a): the bundle's turn starts at f143, overlapping the dissolve, instead of being held until f146 (v06: mean |dY|
# 1.4 at f146; cause MEASURED: camera A travels along the strands' axis without rotating). The vanishing point follows
# one monotone path through these knots (yaw deg, + right; pitch deg, + up; None / "AIM" = camera A's travel) and
# passes each at its frame: progress = PCHIP of the arc length along a centripetal Catmull-Rom curve, held exactly
# before the first knot and after the last (no overshoot, so the roots do not slide before f143 and nothing moves
# back after f173; v06's Catmull-Rom on each angle overshot yaw to 94.4 deg at about f182).
STRAND_TURN_PATH = [(143, None, "AIM"), (152, 0.0, 0.0), (162, 16.0, -8.0), (168, 55.0, -4.0), (173, 90.0, 0.0)]
STRAND_VP_FROM = 146          # QC windows stay v06's: the measured VP is counted from the crossing ...
STRAND_TURN_END = 173         # ... and the parallel-strand angle from the turn's end
# V23 (b): a faint brightness pulse along every strand, fixed in the world while the camera travels, so forward motion
# reads inside the bundle (long lines along the travel do not change on screen). Cosine, wavelength PULSE_LAMBDA m,
# each strand at its own phase (no rings); multiplier 1 - A + 2 A g, mean 1, so the mean light is unchanged.
# Displacement per frame / wavelength = camera step / lambda (0.14 / 0.8 at 3.4 m/s), at any depth: no strobing.
PULSE_LAMBDA = 0.8            # m
PULSE_A = [(1, 0.0), (130, 0.0), (138, 0.35), (160, 0.35), (168, 0.0), (360, 0.0)]   # PROPOSAL: faint, tunnel only
PULSE_SEED = 43               # its own random stream: the strands' layout (STRAND_SEED) is unchanged
# V24: the roll starts at f166 while the turn eases out (v06: f171; the angular speed fell to 0.8 deg/f between the
# turn's peak, 6.5, and the roll's, 5.2). Both turn the strands the same way (MEASURED on v06: the angle rises through
# 180 deg). NF_01's shape is kept; the roll is 29 f instead of 24.
STRAND_ROLL = (166, 195, 2.25)   # proof 1: from f167 its first step only showed at f168 (0.46); from f166
# V25: the gather ends without a one-frame collapse (v06: 3448 -> 680 lit px, f194 -> f195). The wall goes out over
# STRAND_GATHER, farthest from the gold strand's line first; then the 8 nearest go out one a frame from STRAND_LAST_T1
# (dark at f189 ... f196), so the gold strand is alone f196-198.
STRAND_GATHER = (186, 192)
STRAND_LAST_N, STRAND_LAST_T1 = 8, 189
# V25: the lone strand slides into its join position, accelerating (w(u) = 0.4 u + 0.6 u^2), so it is still moving
# when the cut lands (v06: 0.25 px/f, mean |dY| 0.5-0.6). It comes from LAST_SLIDE px nearer the frame centre: the way
# the wall's strands spread under the push.
LAST_SLIDE = (189, 198, 6.0)  # frames, px at 320 (PROPOSAL)
# V26: the exit hairline is a SEGMENT (a, b) along T1 -> VR (0 = T1) that appears inside what is left of the closing V
# and runs down into T1, never longer than the frame before (v06: the full T1-VR line lit at f345-346 while the V's
# thin T1 end had already gone: 31 -> 35 -> 46 px). Keys (frame, a, b), linear.
HAIR_EXIT_SEG = [(344, 0.35, 0.95), (345, 0.35, 0.92), (346, 0.25, 0.76), (347, 0.12, 0.54), (348, 0.04, 0.30),
                 (349, 0.0, 0.10), (350, 0.0, 0.0)]   # proof 1: (0.25, 0.85) at f346 measured 34 px after 29 at f345
# V26: the green-cyan glow at f345-348 is the denoiser (VERIFIED, diag/tint_test3: OpenImageDenoise at 4 samples beside
# the dark glossy pieces; denoiser off -> 0 green px, specular 0 -> 11 against 921). The pieces' specular goes to 0 once
# their exit wipe is done.
PIECE_SPEC_OFF = 340
# V27: the seal's rim at 1.2 (v06: 2.5), going out as the cut's interior fills (f248-250), so rim + interior never
# exceed the glare threshold for long (diag/seal_test: rim alone at 1.2 -> 2 px outside the mark; held at 1.2 under the
# full interior -> 188; v06 877).
RIM_B = [(199, 0.0), (247, 0.0), (248, 1.2), (250, 0.0), (360, 0.0)]


def hair_exit_seg(f):
    """V26: the exit hairline's segment (a, b) along T1 -> VR at frame f (None before the first key)."""
    ks = HAIR_EXIT_SEG
    if f < ks[0][0]:
        return None
    if f >= ks[-1][0]:
        return ks[-1][1], ks[-1][2]
    for (f0, a0, b0), (f1, a1, b1) in zip(ks, ks[1:]):
        if f0 <= f <= f1:
            u = (f - f0) / (f1 - f0)
            return a0 + (a1 - a0) * u, b0 + (b1 - b0) * u


def last_slide(f):
    """V25: share of LAST_SLIDE still to travel at frame f (1 at the start, 0 at the join)."""
    a, b, _px = LAST_SLIDE
    u = min(1.0, max(0.0, (f - a) / (b - a)))
    return 1.0 - (0.4 * u + 0.6 * u * u)


def _cr_centripetal(pts, n=200):
    """Dense samples of a centripetal Catmull-Rom curve through 2-D points (phantom end points by reflection).
    Returns the samples and, for each knot, the index of its sample."""
    P_ = [(2 * pts[0][0] - pts[1][0], 2 * pts[0][1] - pts[1][1])] + list(pts) + \
         [(2 * pts[-1][0] - pts[-2][0], 2 * pts[-1][1] - pts[-2][1])]
    out, knot_idx = [], [0]

    def tj(ti, a, b):
        return ti + max(1e-6, math.hypot(b[0] - a[0], b[1] - a[1])) ** 0.5
    for i in range(1, len(P_) - 2):
        p0, p1, p2, p3 = P_[i - 1], P_[i], P_[i + 1], P_[i + 2]
        t0 = 0.0
        t1 = tj(t0, p0, p1)
        t2 = tj(t1, p1, p2)
        t3 = tj(t2, p2, p3)
        for k in range(n + 1):
            if k == 0 and out:
                continue
            t = t1 + (t2 - t1) * k / n
            def lerp(a, b, ta, tb):
                w = (t - ta) / (tb - ta)
                return (a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w)
            a1, a2, a3 = lerp(p0, p1, t0, t1), lerp(p1, p2, t1, t2), lerp(p2, p3, t2, t3)
            b1, b2 = lerp(a1, a2, t0, t2), lerp(a2, a3, t1, t3)
            out.append(lerp(b1, b2, t1, t2))
        knot_idx.append(len(out) - 1)
    return out, knot_idx


_TURN_CACHE = {}


def strand_turn(f, yaw0, p_aim):
    """V23 (a): the bundle's (yaw, pitch) in degrees at frame f, along STRAND_TURN_PATH."""
    kn = [(fr, yaw0 if y is None else y, p_aim if p == "AIM" else p) for fr, y, p in STRAND_TURN_PATH]
    if f <= kn[0][0]:
        return kn[0][1], kn[0][2]
    if f >= kn[-1][0]:
        return kn[-1][1], kn[-1][2]
    key = (round(yaw0, 6), round(p_aim, 6))
    if key not in _TURN_CACHE:
        pts, ki = _cr_centripetal([(y, p) for _f, y, p in kn])
        cum = [0.0]
        for a, b in zip(pts, pts[1:]):
            cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        ks = [(kn[0][0] - 10, 0.0)] + [(fr, cum[i]) for (fr, _y, _p), i in zip(kn, ki)] + [(kn[-1][0] + 10, cum[-1])]
        _TURN_CACHE[key] = (pts, cum, ks)
    pts, cum, ks = _TURN_CACHE[key]
    s = IC.pchip(ks, f)
    j = max(0, min(len(cum) - 2, next((i for i, c in enumerate(cum) if c >= s), len(cum) - 1) - 1))
    w = (s - cum[j]) / max(cum[j + 1] - cum[j], 1e-9)
    return pts[j][0] + (pts[j + 1][0] - pts[j][0]) * w, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * w


# ------------------------------------------------------------------ v08: V28-V31 of the v07 report
# The Director, 2 Dec 2026, to "Build v08 with V28 (the crossing) first?": "Yes, build v08"
# (stages/blocking/v08/V08_DESIGN.md). Read as the v07 report's section 7, V28 first, then V29-V31. D-32 (where the
# end spark sits) and D-33 (what "farthest first" means) are unanswered, so both stay as built.
# V28 (first): the crossing. The faces clear from f131 and dim from f135, so their solid share falls over ten frames,
# not two (v07: FACE_CLEAR_A (137, 146) and the level held to f141, so 0.15 -> 0.02 over f140-142). The lines beyond
# the mark's plane are revealed with them, from f128 (v07: f136-150); without that, the faces' early exit opens the
# window on an unfilled depth (variant A: ENTRY-STEP 17.1 at f141 -> 142). Chosen from key-frame proofs, f128-156:
# variant B (stages/blocking/v08/diag/xB, spliced into v07 as cB): FACE-OUT 0.026, ENTRY-STEP 7.86, FLOW 10.6.
# The meeting point (V28 b) needed no change in the scene: the rise was in the measure (V08_DESIGN.md, VERIFIED).
FACE_CLEAR_A = (131, 143)
FACE_LEVEL_A = [(1, 0.0), (43, 0.0), (44, 0.8), (135, 0.8), (144, 0.0), (180, 0.0)]
STRAND_FILL = (128, 142)
# V29: every wall strand still lit when the push starts is scheduled (v07 scheduled only those on screen at f196; the
# rest of the lit wall defaulted to the gather's first frame: -38 % of the light at f186).
STRAND_GATHER_ALL = True
# V29 (b): the report's "spread the wall's fade over f182-192" (t1 from f185), front-loaded so the light left falls by
# a similar share each frame (blocking_a: STRAND_GATHER_SHAPE). The last bulk strands are long, bright diagonals (each
# about a tenth of what is lit at f190), so the bulk's tail runs on to f194, between the last eight (proofs g1-g8 in
# stages/blocking/v08/diag; g7 chosen: f185-193 lose 13-27 % a frame; f194 -38 %, inside V25's one-a-frame tail).
# v07: STRAND_GATHER (186, 192), linear in count. The last eight (f189-196) and the lone gold strand are unchanged.
STRAND_GATHER = (185, 194)
STRAND_GATHER_SHAPE = 4.5
# V30: the last spark flares, then fades (v07: held at 40 for f350-352, then black in one frame; both critics, twice).
# It still ends by f352, so the 8 black frames at the end (PLAN-EXIT-BLACK) are kept.
SPARK = [(1, 0.0), (12, 0.0), (13, 8.0), (15, 40.0), (24, 40.0), (30, 8.0), (36, 2.0), (40, 0.0), (348, 0.0), (349, 20.0),
         (350, 60.0), (351, 24.0), (352, 8.0), (353, 0.0), (360, 0.0)]
# V31: the letters go out in the reverse of their arrival (v07: all twelve together over f330-340; both critics, twice),
# the way the pieces do (keystone first, pillars after). Each letter fades over LETTER_OUT_DUR frames; the first to go
# is the last to arrive, at TYPE_EXIT[0], the first to arrive goes LETTER_OUT_SPREAD frames later, so the type is out by
# TYPE_EXIT[1] as before (2.88 f between arrivals -> 1.0 f between exits).
LETTER_OUT_SPREAD = 7.0
LETTER_OUT_DUR = 3.0
_letter_level_v07 = letter_level


def letter_level(f, start):
    """V31: as v07 until the exit; then each letter goes out at its own frame, in the reverse of arrival."""
    if f < TYPE_EXIT[0]:
        return _letter_level_v07(f, start)
    m, s_ = letter_starts()
    a0, a1 = min(m + s_), max(m + s_)
    e0 = TYPE_EXIT[0] + (a1 - start) / max(a1 - a0, 1e-6) * LETTER_OUT_SPREAD
    return 1.0 - smooth((f - e0) / LETTER_OUT_DUR)


# ------------------------------------------------------------------ v09: V35 the burst (+ V33 the rims)
# The Director, 2 Dec 2026, with a frame of v08 at 0:05 (f120): "i need you to work on the busting forth of the color
# bars. streamline it, let it look clean and more professional. this will be the last round of iteration before we add
# sound to it. take your time and do a good job" (stages/blocking/v09/V09_DESIGN.md). The strands' lines (b, fin), the
# turn, the wall, the gather and everything after are unchanged; only how the burst shows them changes.
# In v08 (MEASURED on v08 by the v09 checks): strands lay over 49 % of the face by f127, ran 15-75 % of the way from the
# M's outline to the frame's edge over f116-127, mixed red and orange at neighbouring angles (hue steps back 15 deg),
# had their cores clipped (R 255), and the white rims crossed the full fan to f143 (1,310 near-white px).
# V35 (a) each strand's burst starts where its ray leaves the M's outline (no strand over the face) and runs out to
# (1 + G) times that distance (beyond the frame's edge) with the 10-frame ease-out; (b) colour by the ray's angle,
# u = (1 + cos theta) / 2 (red to the left, orange to the right, the gradient's middle straight down; also the wall's
# order); (c) born by angle: a front sweeps both ways from the gold first strand (its own ray from the outline now,
# alone f104-108), ease-out, f108-126, both sides finishing together; (d) one weight: 1.2-1.7 px (v08 1.0-2.2);
# (e) light: strands closer than 0.5 deg to a kept one are left out of the burst and arrive during the crossing
# (f132-146, interleaved), each strand's light is scaled down where its neighbours crowd (1.5 deg kernel), and the
# burst's exposure is set so the cores sit at the brand colours (red 0.5, orange up to 0.7 of v08's), handing back to
# v08's level as the faces clear (f128-142); a soft root over the first 6 % beyond the outline.
# Chosen from key-frame proofs b1-b5 and lv0.35/lv0.5/s0.5/s0.8 (stages/blocking/v09/diag).
# Render 2 (2 Dec 2026): render 1's soft root (15 %) left the red rays' roots under luma 40 for 1-2 px beyond the
# outline, so 30 % of the outside light at f124 did not touch the M (PLAN-EMANATE-ROOT 0.70; v08 1.0; diag/root_gap.py).
# Proof r1 (soft 6 %) 0.97, r2 (15 % with a 0.4 floor) 0.97; no bright band at the outline in either (diag/r1, r2).
# Render 3 (2 Dec 2026), after both critics of render 2 (stages/blocking/v09/review_render2, checked by measurement):
# - "every strand appears at full length in one frame" (CONFIRMED: the gold strand reached 88 % of the way from the
#   outline to the frame's edge on its first frame): the burst gets its own growth, 16 f, and reach G 3 (tip at 4x the
#   outline's distance, still past every edge), so a ray runs out over 3-7 frames (proof g1: 32, 66, 100 %);
# - "streaks on the faces while they are still solid, f129-132" (CONFIRMED: lines over 29-55 % of the face at f131-132
#   at 98-100 % of its level): the part of a ray inside the outline shows only as the window hands over ("inside"),
#   and the hand-over ("open") now follows the faces' visible fade, 1 - (1 - clear) * level / 0.8 (it was f128-142).
STRAND_BURST_EDGE = {"G": 3.0, "grow": 16.0, "inside": True, "colour": "angle", "hair_edge": True, "soft": 0.06,
                     "density": {"sigma": 1.5, "p": 1.0, "min_sep": 0.5, "refill": (132, 146)},
                     "level": {"all": 0.5, "4": 0.55, "5": 0.6, "6": 0.65, "7": 0.7},
                     "open": [(1, 0.0), (131, 0.0), (133, 0.07), (135, 0.26), (137, 0.56), (139, 0.85), (141, 0.98),
                              (142, 1.0), (360, 1.0)]}
STRAND_BURST_SWEEP = (108, 126, None)
STRAND_EMA_PX = (1.2, 1.7)
# V33 (v08 report): the white rims go out with the faces (v08: held to f141, out f146), so they no longer cross the
# full fan. Render 1 faded them f135-143 with the faces' LEVEL, but the faces also clear (FACE_CLEAR_A), so they read
# gone by f138 while the rims were still at half: 470 near-white px at f139 (PLAN-RIM-OUT). Render 2: the rims follow
# the faces' visible fade, (1 - clear) * level, as emission (^2.2), one frame behind (edges leave last, T-EDIT-04).
# Proofs r1, r2: PLAN-RIM-OUT 1.
RIM_A = [(1, 0.0), (100, 0.0), (106, 1.0), (132, 1.0), (134, 0.84), (136, 0.52), (138, 0.16), (140, 0.016), (141, 0.0),
         (180, 0.0)]
# Render 3: the pulses along the strands carry the motion through f138-150 (both critics of render 2: "the burst
# stalls" f139-144; MEASURED: per-frame change f141-143 7.8, 5.8, 5.0 against v08's 12.6, 11.7, 10.6 -- v08's white
# rims crossing the frame had carried it, and lines along the camera's travel barely change on screen). Amplitude
# 0.35 -> 0.6 over f138-150, back to 0.35 by f160 (proof g2: 10.8, 9.1, 8.2; mean luma steps <= 4.8, flash proxy 1).
PULSE_A = [(1, 0.0), (130, 0.0), (138, 0.6), (150, 0.6), (160, 0.35), (168, 0.0), (360, 0.0)]
# Render 4 (2 Dec 2026), after both critics of render 3 (stages/blocking/v09/review/critic_checks.md, checked by
# measurement):
# - "the faces dissolve in about 6 frames (0.25 s), not about half a second" (both; CONFIRMED: with the strands dark
#   the faces' luma fell 88 -> 4 over f135-141, because they cleared (f131-143) and dimmed (f135-144) at once, and the
#   product of two eases falls fast in the middle). Now the faces' VISIBLE level follows one smoothstep over f129-145,
#   so it falls from 95 % to 5 % over f131-143 (12 f, the intent's half a second). They turn see-through only, the
#   level held at 0.8 until they are clear; the opacity for a wanted display level comes from FACE_ALPHA_OF_DISPLAY.
#   The hand-over ("open") and the rims (edges last, one frame behind, as emission ^2.2) follow the same visible level.
# - "the strands grow as a dome, not as rays" (both; MEASURED, diag/tip_front.py: rays straight down crossed the
#   frame's edge 1-3 f after their birth, the side rays 5-7 f): each ray gets its own reach so it crosses the frame's
#   edge 3 frames after its birth whatever its angle ("reach_f", blocking_a.strand_emanate), the gold strand's own
#   3 frames, which both critics read as a strand running out.
FACE_FADE_A = (129, 145)


def face_vis_a(f):
    """v09 render 4: the visible share of shot A's faces during the crossing (1 solid, 0 gone)."""
    a, b = FACE_FADE_A
    return 1.0 - smooth((f - a) / (b - a))


# The faces' display level (median luma inside the face over black, as a share of the solid face's) against their
# opacity, MEASURED on the faces-only proof diag/h1_faces (opacity = visible^2.2 there). A plain ^2.2 is wrong for
# these faces: their red sits near clipping, so the first 30 % of opacity removed costs only 4 % of the display level
# (proof h1: 95 % -> 5 % took 9 f, f133-142, not the 12 f planned).
FACE_ALPHA_OF_DISPLAY = [(0.0, 0.0), (0.018, 0.001), (0.064, 0.0053), (0.149, 0.0168), (0.258, 0.0402), (0.38, 0.0795),
                         (0.526, 0.1382), (0.645, 0.2176), (0.746, 0.3171), (0.84, 0.4331), (0.905, 0.5596),
                         (0.961, 0.6881), (0.977, 0.858), (1.0, 1.0)]


def face_alpha_a(f):
    """v09 render 4: the faces' opacity, so their display level over black follows face_vis_a (linear in the table)."""
    v = face_vis_a(f)
    t = FACE_ALPHA_OF_DISPLAY
    for (d0, a0), (d1, a1) in zip(t, t[1:]):
        if v <= d1:
            return a0 + (a1 - a0) * (v - d0) / (d1 - d0)
    return 1.0


FACE_LEVEL_A = [(1, 0.0), (43, 0.0), (44, 0.8), (144, 0.8), (146, 0.0), (180, 0.0)]
STRAND_BURST_EDGE = dict(STRAND_BURST_EDGE, reach_f=3.0, reach_margin=1.05, G_range=(1.0, 40.0),
                         open=[(1, 0.0)] + [(f, round(1.0 - face_vis_a(f), 4)) for f in range(129, 146)] + [(360, 1.0)])
RIM_A = ([(1, 0.0), (100, 0.0), (106, 1.0)] + [(f, round(face_vis_a(f - 1) ** 2.2, 4)) for f in range(129, 147)]
         + [(180, 0.0)])


# ------------------------------------------------------------------ v10 (V36): the M becomes its strands
# The Director (2 Dec 2026), with v09's f103 attached: "at this point of the video where the strands are about to burst
# forth, this is how i want it. i want the 'M' or this image attached to seamlessly transition into the strands of
# evenly spaced vertical or diagonal strands of colored lights wihch also seamlessly transitions into the next frames.
# let the transitions be smooth, seamless and beautiful to the eye of the viewer."
# Read as V36 (stages/blocking/v10/V10_DESIGN.md). f1-103 are v09's, unchanged. From f104 the M's faces divide into
# evenly spaced strands at the bridge's own angle (the keystone axis, 54.97 deg on screen: the angle of the lone strand
# at the cut, so no turn and no roll are needed). The bridge's centre line lights first as the gold strand and runs out
# to the frame's edges; the comb spreads from it across both faces, each band narrowing into a line of its own colour;
# the lines grow past the M's outline and the comb continues sideways until the frame is an even wall. Camera A keeps
# its push (same line, same aim) but slows and stops short of the M, at the distance where the gold strand sits exactly
# on shot B's first line. The wall then goes out from both edges inward onto the gold strand (cut f198|199 unchanged).
# The radial burst, the tunnel, the turn and the roll (V13, V22, V23-V25, V28, V35) are not used.
COMB_ON = True
STRAND_ON = False                 # the v05-v09 strand act is not built
LAST_BAR_SHOW = False             # the comb's gold strand is the last line (LastBar stays built for the log, hidden)
COMB_T0 = 104                     # first frame of the comb ('one' is hidden from here; CombFace takes over)
COMB_Y = -0.0045                  # m: the comb's plane, just in front of the rims (-0.0035); additive, never occludes
COMB_FACE_SOLID = True            # the face is a copy of the M's solid (its wall slivers stay through the swap at f104)
COMB_CLEAN = (104, 198, 64)       # the strand act renders at 64 samples without the denoiser (OIDN overshoot, diag/nodenoise)
COMB_SPACING = 0.0621             # m between strand centres (8.0 px at f130, 6.5 px at f104, 10.9 px at f198)
COMB_W_PX = 1.5                   # strand width, px at 320 (held on screen while the camera pushes)
COMB_GOLD_PX = 2.0                # the gold strand's width (= LAST_STRAND_PX, shot B's first line)
COMB_S_LINE = 1.0                 # strands' emission: the brand colours at display level 1.0, not clipped (D-37)
COMB_S_GOLD = 1.3                 # = BRIDGE_LIGHT at the cut (shot B's first line)
COMB_GOLD_C = BRIDGE_C            # #FFD08A, shot B's first line and the Bridge made of light
COMB_CRIMSON = "#8E0F1A"          # the field left of the M deepens toward crimson (MS.WARM[0])
COMB_GOLD_LEAD = 0.08             # m of the clock: every strand but the gold one waits this long (the gold leads)
COMB_THIN = 0.12                  # m of the clock over which a face band narrows into its line
COMB_GROW0 = 0.06                 # m of the clock after its band starts narrowing before a strand grows past the outline
COMB_GROW_R = 0.35                # clock m per m of growth along a strand (growth is 1/0.35 = 2.9x the comb's spread)
COMB_GROW_R_GOLD = 0.18           # the gold strand grows along its length 2x faster
COMB_VIS_SOFT = 0.03              # m of the clock over which a growing tip / a new strand fades in
COMB_CLOCK = (104, 140, 2.35)     # the clock: smoothstep from 0 at f104 to 2.35 m at f140 (everything revealed by ~f134)
COMB_OUT0 = 0.58                  # m of the clock: strands other than the gold one grow past the M only after this, so
#                                   the M first becomes a striped M (its cuts kept as gaps), then unfolds (proof p1: solid
#                                   corners were left while lines already ran to the frame's edges, f114-116)
COMB_AA_PX = 1.0                  # analytic anti-aliasing width of a line's edge (px)
COMB_WIDE = (124, 150, 0.4)       # after the M has gone, the brand gradient widens across the wall (x 1/0.4)
COMB_PULSE = (0.5, 0.030)         # travelling pulses along the strands: wavelength (m), speed (m/frame, toward up-right)
COMB_PULSE_A = [(1, 0.0), (122, 0.0), (134, 0.35), (172, 0.35), (182, 0.0), (360, 0.0)]   # dims 1 -> 1 - pa (never above the brand level)
COMB_GATHER = (176, 194, 30.0, 1.8)   # strands with |index| > G go out; G = Gmax (1 - u)^p over f176-194 (front-loaded)
COMB_GATHER_SOFT = 1.2            # strands: a strand fades over this many index units of G (about 1-2 frames at the end)
# the gold strand swells into the cut so that f198 meets shot B's first frame (p2: f198 core RGB 255/248/147, rms width
# 0.88 px; v09 f199 255/255/223, 1.07 px; v09 itself had the same step). Multipliers of COMB_S_GOLD and COMB_GOLD_PX.
COMB_GOLD_SWELL = [(1, 1.0), (188, 1.0), (198, 2.2), (360, 2.2)]
COMB_GOLD_WIDEN = [(1, 1.0), (360, 1.0)]   # p6: x1.1 made f198 wider than f199 (rms 1.17 vs 1.07 px); the swell's light widens it
RIM_A = [(1, 0.0), (100, 0.0), (106, 1.0), (108, 1.0), (114, 0.0), (180, 0.0)]   # the cut's edges hand their light to
#                                     the gold strand as it lights (p1: still grey over the strands at f112-114)
RIM_TINT_A = [(1, 0.0), (106, 0.0), (110, 1.0), (360, 1.0)]   # v10 render 2: the rims turn from white to the M's own
#                                     colours (brand gradient at their x) before they fade, not through grey (render 1, f111-113)
# v10 render 3 (both render-2 critics ranked the stop-start transformation first; MEASURED: mark-box change 8.7 at f104,
# 2.0-2.6 at f106-107, 4.5-5.0 at f117-118; halo above the mark 86.6 -> 39.0 over f103-105):
IRIS_A_V10 = (103, 111, 0.14)     # the cut clears from its centre outward f103-111 (render 2: f101-107); f<=103 unchanged
CUT_U = [p for p in CUT_U if p[0] < 106] + [(110, 1.5), (111, 0.0), (180, 0.0)]   # interior held until the iris is done
CUT_L = [p for p in CUT_L if p[0] < 106] + [(110, 1.5), (111, 0.0), (180, 0.0)]
RIM_A = [(1, 0.0), (100, 0.0), (106, 1.0), (109, 1.0), (115, 0.0), (180, 0.0)]   # the edges stay lit while most of the
#                                     interior clears (iris 0.86 at f108), then fade while the M stripes (render 2: f108-114)
RIM_TINT_A = [(1, 0.0), (107, 0.0), (110, 1.0), (360, 1.0)]   # and reach the M's colours by f110, when the gold strand
#                                     spans the frame (render 3's first run tinted f108-112: its half-tint, a pale peach
#                                     beside the gold strand at f110, failed PLAN-GOLD-TRACE 0.582; render 2: f106-110)
COMB_OUT0 = 0.40                  # render 2: 0.58; the unfold now starts as the last bands narrow (render 2: a lull at
#                                   f116-118, all bands narrowed and nothing growing yet, then a surge)
COMB_GATHER_SIDE = (1.0, 0.83)    # share of G on the screen's (left, right) of the gold strand: both sides empty from their
#                                   own frame edge in step (MEASURED render 2 f184: the frame reaches 199.0 px left and
#                                   164.9 px right of the gold strand; index-symmetric G emptied the left first on screen)
SPEED_A_V10_END = 0.006           # m/frame of camera A at f198 (0.144 m/s): it never stops
# v10 render 5 (both render-4 critics ranked first that f102-117 goes by too fast to read. MEASURED render 4: the cut's
# white 440 -> 121 px over f103-105; the gold strand 17 -> 266 gold px in one frame, f107-108, edge to edge by f110; the
# face's gaps open over the whole face in 4 frames, f113-116, with no order by distance from the gold strand; the
# striped M lasts 2 frames, f115-116. NF_01 grammar: one hairline alone 1.13 s, then 1 -> 45 strands over 1.7 s.)
# Every clock-metre threshold of render 4 is kept (lead, thin, grow0, out0, growth rates); only the clock's pace changes:
# f104-116 the gold band narrows and the gold strand runs out to the frame's edges; f116-136 the face narrows band by band
# outward from it (a band every ~2.5 frames); from f133 the strands unfold; the wall is complete by f160 (render 4: f134).
COMB_CLOCK_KEYS = [(100, 0.0), (104, 0.0), (108, 0.05), (116, 0.173), (122, 0.33), (130, 0.53), (138, 0.73),
                   (146, 1.13), (154, 1.95), (160, 2.35), (180, 2.35)]
IRIS_A_V10 = (103, 115, 0.11)     # the cut's last white lingers to f115 (render 4: f111; f<=103 unchanged)
CUT_U = [p for p in CUT_U if p[0] < 106] + [(114, 1.5), (115, 0.0), (180, 0.0)]
CUT_L = [p for p in CUT_L if p[0] < 106] + [(114, 1.5), (115, 0.0), (180, 0.0)]
RIM_A = [(1, 0.0), (100, 0.0), (106, 1.0), (110, 1.0), (116, 0.0), (180, 0.0)]   # lit while the iris clears, fade f110-116
#   (render 5's first run held them to f112 and faded them to f118: bright red slivers beside the gold strand f112-115,
#   PLAN-COMB-SEAM 0.153 at f116 and PLAN-COMB-CLIP 0.017 at f112; QC in diag/render5a_qc)
RIM_TINT_A = [(1, 0.0), (107, 0.0), (110, 1.0), (360, 1.0)]   # in the M's colours by f110 (render 4's timing)
COMB_WIDE = (142, 166, 0.4)       # render 4: (124, 150); the gradient widens once the M has unfolded
COMB_PULSE_A = [(1, 0.0), (140, 0.0), (152, 0.35), (172, 0.35), (182, 0.0), (360, 0.0)]   # render 4: rise f122-134
COMB_NARROWED = 0.85              # m of the clock by which every face band has narrowed (reach 0.60 + lead + thin + 0.05)


def comb_clock(f):
    kk = globals().get("COMB_CLOCK_KEYS")
    if kk:
        return 0.0 if f <= kk[1][0] else keys(kk, f)
    a, b, cmax = COMB_CLOCK
    return 0.0 if f <= a else cmax * smooth((f - a) / (b - a))


def comb_gather(f):
    a, b, gmax, p = COMB_GATHER
    if f <= a:
        return gmax
    u = min(1.0, (f - a) / (b - a))
    return gmax * (1.0 - u) ** p


def comb_wide(f):
    a, b, _k = COMB_WIDE
    return smooth((f - a) / (b - a))


def _solve3(A, b):
    """Gaussian elimination with partial pivoting for a 3x3 system (no numpy in the plan)."""
    M = [list(r) + [v] for r, v in zip(A, b)]
    for i in range(3):
        piv = max(range(i, 3), key=lambda r: abs(M[r][i]))
        M[i], M[piv] = M[piv], M[i]
        for r in range(i + 1, 3):
            k = M[r][i] / M[i][i]
            M[r] = [x - k * y for x, y in zip(M[r], M[i])]
    x = [0.0, 0.0, 0.0]
    for i in (2, 1, 0):
        x[i] = (M[i][3] - sum(M[i][j] * x[j] for j in range(i + 1, 3))) / M[i][i]
    return x


def cam_a_lambda_v10(d_lock, lam_end, f0=103, cut=None):
    """V36: v09's lambda (cam_a_lambda) up to f0, then a quartic speed v(t) = v0 + a0 t + c2 t^2 + c3 t^3 + c4 t^4
    (t = f - f0) that keeps v09's speed and acceleration at f0, arrives at CUT-1 at SPEED_A_V10_END with zero
    acceleration, and covers exactly the distance to lam_end (where the gold strand meets shot B's first line). Same
    line, same aim: only the distance changes. (A cubic with a free end acceleration dipped to 0.105 m/s at f190 and
    rose again; the quartic declines monotonically after its peak, 0.71 m/s at f119.)"""
    base = cam_a_lambda(d_lock)
    d0 = base[f0] * d_lock
    v0 = (base[f0 - 1] - base[f0 + 1]) / 2 * d_lock
    a0 = (base[f0 - 1] - 2 * base[f0] + base[f0 + 1]) * -d_lock
    cut = CUT if cut is None else cut                  # v11: called with v10's cut (199) for the frames v11 keeps
    T = (cut - 1) - f0
    dd = d0 - lam_end * d_lock
    v1 = SPEED_A_V10_END
    c2, c3, c4 = _solve3([[T ** 2, T ** 3, T ** 4], [2 * T, 3 * T ** 2, 4 * T ** 3], [T ** 3 / 3.0, T ** 4 / 4.0, T ** 5 / 5.0]],
                         [v1 - v0 - a0 * T, -a0, dd - v0 * T - a0 * T ** 2 / 2.0])

    def dist(t):                                       # exact integral of the quartic speed
        return v0 * t + a0 * t ** 2 / 2 + c2 * t ** 3 / 3 + c3 * t ** 4 / 4 + c4 * t ** 5 / 5
    lam = {f: v for f, v in base.items() if f <= f0}
    for f in range(f0 + 1, cut + 1):
        lam[f] = (d0 - dist(min(f, cut - 1) - f0)) / d_lock
    return lam



# ------------------------------------------------------------------ v11: V37 the roll (the Director's D-39 to D-45)
# The Director, 3 Dec 2026 (notes/DIRECTOR_NOTES.md), answering v10 render 5's decisions:
#   D-39 "from diagonal, transition to vertical, roll back to diagonal before continuing to the golden strand and the
#        rest follow"; the time for it: "Add about 2 s (Recommended)" (shot A grows by about 48 frames, shot B is
#        unchanged and starts later). D-40 keep the gold thread. D-41 "Spread the gradient". D-42 to D-45 keep.
# v11 keeps render 5's f1-160 exactly (the wall is complete by f153 and the clock reaches 2.35 m at f160). Every key
# after f160 moves 48 frames later, shot B included, so shot B's frames are render 5's f199-360 at f247-408. Into the
# 48 frames: once the wall is complete the whole wall rolls in its own plane about a point on the gold strand from the
# keystone's 54.97 deg to vertical, holds there half a second, and rolls back to 54.97 deg, landing as the gather
# starts. Camera A keeps render 5's push to f160, then eases into a slow creep, so it arrives at the same distance
# (the gold strand on shot B's first line) at the new cut, f246|247.
B_SHIFT = 48                      # frames added to shot A
INSERT_AT = 160                   # keys after this frame (v10 numbering) move B_SHIFT later


def _late(f):
    return f + B_SHIFT if f > INSERT_AT else f


def _keys_late(k):
    return [(_late(t[0]),) + tuple(t[1:]) for t in k]


def _win_late(w, n=2):
    return tuple(_late(x) for x in w[:n]) + tuple(w[n:])


_V10_CUT = CUT
CUT, RESOLVE, F_END = _late(CUT), _late(RESOLVE), _late(F_END)
# shot B (every value it uses that names a frame)
BEAMS = {k: (n, _win_late(w), sg) for k, (n, w, sg) in BEAMS.items()}
BRIDGE_LIGHT, BRIDGE_RIM, BRIDGE_THIN = _keys_late(BRIDGE_LIGHT), _keys_late(BRIDGE_RIM), _win_late(BRIDGE_THIN)
CUT_B = {k: _keys_late(v) for k, v in CUT_B.items()}
CUT_WHITE, RIM_B = _keys_late(CUT_WHITE), _keys_late(RIM_B)
EXIT_CLOSE = {k: _win_late(v) for k, v in EXIT_CLOSE.items()}
EXIT_SWEEP = {k: _win_late(v) for k, v in EXIT_SWEEP.items()}
FILL = {k: _win_late(v) for k, v in FILL.items()}
GLINT_U, GLINT_L, GLINT_STR = _win_late(GLINT_U), _win_late(GLINT_L), _keys_late(GLINT_STR)
HAIR_EXIT_LEN, HAIR_EXIT_SEG, HAIR_U_STR = _keys_late(HAIR_EXIT_LEN), _keys_late(HAIR_EXIT_SEG), _keys_late(HAIR_U_STR)
SPARK, SPARK_EXIT_SCALE = _keys_late(SPARK), _win_late(SPARK_EXIT_SCALE)
PIECE_SPEC_OFF, TYPE_START, TYPE_EXIT = _late(PIECE_SPEC_OFF), _late(TYPE_START), _win_late(TYPE_EXIT)
# shot A's keys that end after f160 (their late keys only; nothing before f161 changes)
CUT_U, CUT_L, CUT_WARM = _keys_late(CUT_U), _keys_late(CUT_L), _keys_late(CUT_WARM)
FACE_LEVEL_A, RIM_A, RIM_TINT_A = _keys_late(FACE_LEVEL_A), _keys_late(RIM_A), _keys_late(RIM_TINT_A)
COMB_CLOCK_KEYS = _keys_late(COMB_CLOCK_KEYS)
COMB_CLEAN = _win_late(COMB_CLEAN)                       # (104, 246, 64)
COMB_PULSE_A = _keys_late(COMB_PULSE_A)                   # the pulses hold through the roll, fade f220-230
COMB_GOLD_SWELL = _keys_late(COMB_GOLD_SWELL)             # the gold strand swells into the cut f236-246
COMB_GOLD_WIDEN = _keys_late(COMB_GOLD_WIDEN)
LAST_BAR_T0, LAST_SLIDE = _late(LAST_BAR_T0), _win_late(LAST_SLIDE)   # built for the log, hidden (LAST_BAR_SHOW)
# not shifted (not built since v05/v10: STRAND_ON False, BAR_ON False, SHRED_ON False): STRAND_*, BAR_*, SHRED, PULSE_A
# D-39: the roll. The whole wall (strands, gold strand, pulses) turns in its own plane about COMB_ROLL_PIVOT (the gold
# strand's point nearest the frame's centre at the vertical moment, so the gold strand stays the axis of the move and
# the frame's corners travel least) from the keystone's angle to COMB_ROLL_TO on screen and straight back.
# Strobe limit (proof v11/diag/q1, MEASURED): with 24-frame minimum-jerk rolls the strands at the frame's corners moved
# 0.69 of their spacing per frame at the peak (f174-176), which reads as the lines running backwards (wagon wheel) at
# 24 fps without motion blur. The roll now starts as the wall completes, uses the whole window, and turns at an even
# rate between eased ramps (30 % of each leg, minimum-jerk velocity ramps): at most 0.37 of a spacing per frame at
# the corners (computed on q1's camera), within 2 deg of vertical for 13 frames (0.54 s).
COMB_ROLL = (150, 188, 188, 226)  # out f150-188 (as the last strands finish unfolding), back f188-226
COMB_ROLL_RAMP = 0.3              # share of each leg spent easing in / out
COMB_ROLL_TO = 90.0               # deg on screen: vertical
COMB_ROLL_PIVOT_F = 188           # the pivot is the gold strand's point nearest camera A's frame centre at this frame
COMB_GATHER = (222, 242, 30.0, 1.8)   # render 5: (176, 194); starts 2 f before the roll lands (lesson: overlap the
#                                       next beat's start), 20 f, the same front-loaded shape
# the f191 lone strand (render 5, MEASURED: one left strand of 137 px for one frame): below G 2 both sides share the
# same threshold, so the last strand on each side goes out together (each side still empties from its own frame edge
# in step above it, COMB_GATHER_SIDE)
COMB_GATHER_EVEN_BELOW = 2.0
# v11 render 2: render 1 kept one strand more on the left than on the right over f230-237 (11/9 ... 2/1, MEASURED,
# v11/diag/check_critics2.txt); critic 7 read the left's red strands as lingering. The right's share blends from 0.83 to
# 1 as G falls from 8 to 4, so the last four strands on each side go out in step by count (5/5 at f234 ... 1/1 at f238)
COMB_GATHER_EVEN_BAND = (4.0, 8.0)
# D-41: the wall's colour is an even hue ramp across the frame, from crimson-red at the left edge to the brand orange
# at the right (render 5: crimson over the left 60 %, vermilion only within ~50 px of the gold strand). Stops are the
# brand's own colours (micaf_scene RED, WARM) placed by hue so hue rises linearly left to right; the field is fixed
# in screen x (world x under camera A) while the strands roll through it, so a vertical strand is one colour. It takes
# over from the M's own gradient over COMB_WIDE (render 5's window, f142-166) and spans the frame's width at
# COMB_WALL_REF_F (the middle of the vertical hold).
COMB_WIDE = (142, 166, 1.0)
COMB_WALL_REF_F = 194
_WALL_STOPS = ["#C31A21", "#E62226", "#EE4A2D", "#F25F30", "#F77635", "#FE8F40"]   # left edge = RED 60 % + crimson


def _hue(hx):
    import colorsys
    r, g, b = (int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h = colorsys.rgb_to_hsv(r, g, b)[0] * 360.0
    return h - 360.0 if h > 300 else h


def _hue_ok(hx):
    """OKLCH hue (deg) of an sRGB hex colour (Ottosson's OKLab), a perceptual hue scale"""
    import math
    c = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    l = (0.4122214708 * c[0] + 0.5363325363 * c[1] + 0.0514459929 * c[2]) ** (1 / 3)
    m = (0.2119034982 * c[0] + 0.6806995451 * c[1] + 0.1073969566 * c[2]) ** (1 / 3)
    s = (0.0883024619 * c[0] + 0.2817188376 * c[1] + 0.6299787005 * c[2]) ** (1 / 3)
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return math.degrees(math.atan2(b, a))


# v11 render 1 placed the stops by HSV hue (0 / 0.046 / 0.419 / 0.621 / 0.823 / 1). Measured on render 1 in OKLCH, the
# left third of the wall spanned 3.4 deg of hue and the right third 12.3 deg, and both v11 critics read the left ~40 %
# as one red (v11/diag/check_critics.txt). Render 2 places the same six stops by OKLCH hue, so the perceived hue rises
# evenly from the left edge to the right (D-41 "Spread the gradient": "the wall's hue changes evenly"); the vermilion
# widens and moves left. COMB_WALL_SPACE "hsv" restores render 1.
COMB_WALL_SPACE = "oklch"
_HF = _hue_ok if COMB_WALL_SPACE == "oklch" else _hue
COMB_WALL_RAMP = [(round((_HF(h) - _HF(_WALL_STOPS[0])) / (_HF(_WALL_STOPS[-1]) - _HF(_WALL_STOPS[0])), 4), h)
                  for h in _WALL_STOPS]
CAM_A_V11 = (160, 30)             # camera A: render 5's push to f160, then a quintic ease over 30 f into a constant creep


def _roll_ease(u, r=None):
    """Position 0..1 of an even-rate turn with minimum-jerk velocity ramps over the first and last r of the leg."""
    r = COMB_ROLL_RAMP if r is None else r
    u = min(1.0, max(0.0, u))

    def I(y):                                          # integral of the minimum-jerk velocity ramp 0..y
        return y ** 6 - 3 * y ** 5 + 2.5 * y ** 4
    if u < r:
        p = r * I(u / r)
    elif u <= 1 - r:
        p = r * 0.5 + (u - r)
    else:
        p = (1 - r) - r * I((1 - u) / r)
    return p / (1 - r)


def comb_roll_u(f):
    """Share of the roll to vertical at frame f: 0 (keystone angle) .. 1 (vertical)."""
    a, b, c, d = COMB_ROLL
    if f <= a or f >= d:
        return 0.0
    if f < b:
        return _roll_ease((f - a) / (b - a))
    if f <= c:
        return 1.0
    return 1.0 - _roll_ease((f - c) / (d - c))


def cam_a_lambda_v11(d_lock, lam_end, cut=None):
    """V37: render 5's lambda (cam_a_lambda_v10 with its cut f199) to CAM_A_V11[0], then v(t) = v1 + (v0 - v1) h(t/tau),
    h a quintic with h(0) = 1 and v10's speed, acceleration and speed curvature at f0, h(1) = h'(1) = h''(1) = 0, and
    v1 (the creep) set so the camera arrives at lam_end at CUT - 1 (fixed point on v1). Monotone: no dip and rise."""
    f0, tau = CAM_A_V11
    base = cam_a_lambda_v10(d_lock, lam_end, cut=_V10_CUT)
    dm = {f: v * d_lock for f, v in base.items()}
    v0 = (dm[f0 - 1] - dm[f0 + 1]) / 2.0
    a0 = -(dm[f0 - 1] - 2 * dm[f0] + dm[f0 + 1])
    vv = {f: (dm[f - 1] - dm[f + 1]) / 2.0 for f in (f0 - 1, f0, f0 + 1)}
    k0 = vv[f0 + 1] - 2 * vv[f0] + vv[f0 - 1]
    cut = CUT if cut is None else cut                 # v12 calls it with v11's cut (f247)
    T = (cut - 1) - f0
    dd = dm[f0] - lam_end * d_lock

    def quintic_h(c1, c2):
        # h = 1 + c1 u + c2/2 u^2 + c3 u^3 + c4 u^4 + c5 u^5 with h(1) = h'(1) = h''(1) = 0
        r0, r1, r2 = -(1 + c1 + c2 / 2.0), -(c1 + c2), -c2
        c3, c4, c5 = _solve3([[1, 1, 1], [3, 4, 5], [6, 12, 20]], [r0, r1, r2])
        return [1.0, c1, c2 / 2.0, c3, c4, c5]
    v1 = 0.003
    for _ in range(100):
        cf = quintic_h(a0 * tau / (v0 - v1), k0 * tau * tau / (v0 - v1))
        area = sum(c / (i + 1) for i, c in enumerate(cf))
        v1n = (dd - v0 * tau * area) / (T - tau * area)
        if abs(v1n - v1) < 1e-12:
            break
        v1 = v1n

    def dist(t):
        if t <= tau:
            u = t / tau
            return v1 * t + (v0 - v1) * tau * sum(c * u ** (i + 1) / (i + 1) for i, c in enumerate(cf))
        return dist(tau) + v1 * (t - tau)
    lam = {f: v for f, v in base.items() if f <= f0}
    for f in range(f0 + 1, cut + 1):
        lam[f] = (dm[f0] - dist(min(f, cut - 1) - f0)) / d_lock
    global CAM_A_V11_LOG
    CAM_A_V11_LOG = {"f0": f0, "tau": tau, "v0_m_per_f": v0, "a0": a0, "k0": k0, "creep_m_per_f": v1,
                     "h": cf, "arrive_err_m": dm[f0] - dist(T) - lam_end * d_lock}
    return lam


CAM_A_V11_LOG = None


# ------------------------------------------------------------------ v12: V38 the tunnel, V39 the join (3 Dec 2026)
# The Director (notes/DIRECTOR_NOTES.md, "v12 brief"): "Fix the f248 join"; then, with v09's f159 attached (MEASURED
# match 0.947): "after the burst forth of the light bars, it turns vertical and goes diagonal again. i would like you to
# add some more animations to the light bars similar to what we had before , so let me from diagonal to vertical to the
# attached image back to diagonal then continue"; and "make sure the diagonal to vertical light bars are not abandoned".
# v12 keeps v11 render 2's f1-188 (the roll out to vertical) and inserts B_SHIFT2 frames after f188: at vertical the
# wall folds into a tunnel (its strands become a pencil of lines through a vanishing point on the gold strand, which
# rises from far below the frame), and it unfolds again while it rolls back to the keystone's angle. Every key after
# f188 (v11 numbering) moves B_SHIFT2 later, shot B included. Line motion while the tunnel forms and unfolds is computed
# by v12/diag/sim_tunnel.py (it exceeds v11's 0.4-spacing roll limit there: see V12_DESIGN.md).
B_SHIFT2 = 28                     # f188-216 vertical while the tunnel opens; v12/diag/sim_tunnel.py variant C
INSERT_AT2 = 188
_V11_CUT = CUT


def _late2(f):
    return f + B_SHIFT2 if f > INSERT_AT2 else f


def _keys_late2(k):
    return [(_late2(t[0]),) + tuple(t[1:]) for t in k]


def _win_late2(w, n=2):
    return tuple(_late2(x) for x in w[:n]) + tuple(w[n:])


CUT, RESOLVE, F_END = _late2(CUT), _late2(RESOLVE), _late2(F_END)
BEAMS = {k: (n, _win_late2(w), sg) for k, (n, w, sg) in BEAMS.items()}
BRIDGE_LIGHT, BRIDGE_RIM, BRIDGE_THIN = _keys_late2(BRIDGE_LIGHT), _keys_late2(BRIDGE_RIM), _win_late2(BRIDGE_THIN)
CUT_B = {k: _keys_late2(v) for k, v in CUT_B.items()}
CUT_WHITE, RIM_B = _keys_late2(CUT_WHITE), _keys_late2(RIM_B)
EXIT_CLOSE = {k: _win_late2(v) for k, v in EXIT_CLOSE.items()}
EXIT_SWEEP = {k: _win_late2(v) for k, v in EXIT_SWEEP.items()}
FILL = {k: _win_late2(v) for k, v in FILL.items()}
GLINT_U, GLINT_L, GLINT_STR = _win_late2(GLINT_U), _win_late2(GLINT_L), _keys_late2(GLINT_STR)
HAIR_EXIT_LEN, HAIR_EXIT_SEG, HAIR_U_STR = _keys_late2(HAIR_EXIT_LEN), _keys_late2(HAIR_EXIT_SEG), _keys_late2(HAIR_U_STR)
SPARK, SPARK_EXIT_SCALE = _keys_late2(SPARK), _win_late2(SPARK_EXIT_SCALE)
PIECE_SPEC_OFF, TYPE_START, TYPE_EXIT = _late2(PIECE_SPEC_OFF), _late2(TYPE_START), _win_late2(TYPE_EXIT)
CUT_U, CUT_L, CUT_WARM = _keys_late2(CUT_U), _keys_late2(CUT_L), _keys_late2(CUT_WARM)
FACE_LEVEL_A, RIM_A, RIM_TINT_A = _keys_late2(FACE_LEVEL_A), _keys_late2(RIM_A), _keys_late2(RIM_TINT_A)
COMB_CLOCK_KEYS = _keys_late2(COMB_CLOCK_KEYS)
COMB_CLEAN = _win_late2(COMB_CLEAN)                      # (104, 274, 64)
COMB_PULSE_A = _keys_late2(COMB_PULSE_A)                  # the pulses run through the tunnel, fade f248-258
COMB_GOLD_SWELL = _keys_late2(COMB_GOLD_SWELL)            # the gold strand swells into the cut f264-274
COMB_GOLD_WIDEN = _keys_late2(COMB_GOLD_WIDEN)
LAST_BAR_T0, LAST_SLIDE = _late2(LAST_BAR_T0), _win_late2(LAST_SLIDE)
COMB_GATHER = _win_late2(COMB_GATHER)                     # (250, 270, 30.0, 1.8): starts 4 f before the roll lands
# the roll: out f150-188 exactly as v11 ("not abandoned"); vertical f188-214 while the tunnel opens; back f214-252, the
# same 38-frame leg as v11's (f216-254)
COMB_ROLL = (150, 188, 188 + B_SHIFT2, 226 + B_SHIFT2)
# camera A: v11's path to f194 (its creep from f190), then a quintic ease over 24 f into a slower creep that reaches the
# same distance at the new cut (the gold strand on shot B's first line)
CAM_A_V12 = (194, 24)
CAM_A_V12_LOG = None


def cam_a_lambda_v12(d_lock, lam_end, cut=None):
    global CAM_A_V12_LOG
    cut = CUT if cut is None else cut                  # v13 calls it with v12's cut to keep v12's path to f218
    base = cam_a_lambda_v11(d_lock, lam_end, cut=_V11_CUT)
    f0, tau = CAM_A_V12
    vc = CAM_A_V11_LOG["creep_m_per_f"]
    vc_meas = (base[f0 - 1] - base[f0 + 1]) * d_lock / 2.0
    R = (base[f0] - lam_end) * d_lock
    T = (cut - 1) - f0
    v2 = (R - vc * tau / 2.0) / (T - tau / 2.0)

    def dist(t):
        if t <= tau:
            u = t / tau
            return v2 * t + (vc - v2) * tau * (u - (2.5 * u ** 4 - 3 * u ** 5 + u ** 6))
        return dist(tau) + v2 * (t - tau)
    lam = {f: v for f, v in base.items() if f <= f0}
    for f in range(f0 + 1, cut + 1):
        lam[f] = (base[f0] * d_lock - dist(min(f, cut - 1) - f0)) / d_lock
    CAM_A_V12_LOG = {"f0": f0, "tau": tau, "creep_v11_m_per_f": vc, "creep_v11_measured": vc_meas, "creep_m_per_f": v2,
                     "remaining_m": R, "arrive_err_m": base[f0] * d_lock - dist(T) - lam_end * d_lock}
    return lam


# V38 the tunnel. Each strand k is the line through the vanishing point V (on the gold strand, L px below the pivot on
# screen) and the point where strand k crossed the reference line (through the pivot, across the strands). Its index as
# a function of the angle theta about V: k = (1 - w) (L / s) tan(theta) + w theta / dtheta. With 1/L = 0 this is v11's
# wall exactly (k = across / spacing), so every frame outside the tunnel renders as v11; with w = 1 the burst's strands
# are evenly spaced in angle (dtheta), like v09 f159. Every level set is a straight line through V, at every frame.
# tunnel_q = L_ref / L (0 = parallel); w blends in while V is still below the frame (where the two agree near the axis).
TUNNEL_L_PX = 50.0                # px below the pivot at tunnel_q 1 (V at y about 150 of 180; v09 f159: about 140)
TUNNEL_Q = (190, 218, 250, 1.12)  # minimum jerk 0 -> 1.12 over f190-218, back to 0 over f218-250 (proof p1: PCHIP keys
                                  # from f186 had the edge strands leaning 3 deg by f188, so the upright wall barely read)
TUNNEL_DTHETA = 3.0               # deg between neighbouring strands in the full burst (60 lines, 120 rays)
TUNNEL_EVEN = (500.0, 100.0)      # px: w 0 -> 1 as V comes from 500 to 100 px below the pivot (still under the frame;
                                  # sim: peak median line motion 1.08 spacings/f, against 1.21 with (240, 120))
TUNNEL_COLOUR = [(1, 0.0), (184, 0.0), (190, 1.0), (234, 1.0), (254, 0.0), (F_END, 0.0)]   # colour by strand, not by x
TUNNEL_CAP = 0.45                 # a strand is at most this share of its neighbours' distance wide (no additive pile-up)
TUNNEL_CORE_PX = (2.0, 8.0)       # px: the strands fade into V over this radius (a dark point, as in v09 f159)


def tunnel_q(f):
    a, b, c, qm = TUNNEL_Q
    if f <= a or f >= c:
        return 0.0
    if f <= b:
        return qm * _quintic_v0((f - a) / (b - a), 0.0)
    return qm * (1.0 - _quintic_v0((f - b) / (c - b), 0.0))


def tunnel_w(f):
    qa, qb = TUNNEL_L_PX / TUNNEL_EVEN[0], TUNNEL_L_PX / TUNNEL_EVEN[1]
    return smooth((tunnel_q(f) - qa) / (qb - qa))


def comb_gather_key(f):
    """The gather index keyed in the comb's materials. While the tunnel is open no strand is gathered: the burst's
    near-horizontal rays carry |k| up to 90 / TUNNEL_DTHETA (30), which the wall's threshold (30, x 0.83 on the right)
    hid (proof p1: black wedges beside V). The gather starts at f250, when tunnel_q is back to 0."""
    return 1e3 if tunnel_q(f) > 0 else comb_gather(f)


def tunnel_colour(f):
    return min(1.0, max(0.0, keys(TUNNEL_COLOUR, f)))


# V39 the join (D-17). v11 MEASURED (v12/diag/join_v11.json): the strand went from 4.9 px to 19.9 px wide in the one frame
# f247 -> f248 (a third of its 51.7 px), on (1 - u)^2 over 6 f; its ends drew in on the same curve from 1.2 m away, so the
# line hung 32-36 px below the keystone's base f248-250; and it drew in to the Bridge's lowest corner (S1), below where
# its axis meets the base. v12: the line first draws in to where its own axis meets the keystone's base and top
# (BRIDGE_DRAW_IN, minimum jerk from just past the frame's edge), and the keystone widens from the line over 12 frames
# on a minimum-jerk curve of its width (BRIDGE_THIN), the rim coming up in its second half.
# Render 2 (critics 10 and 11; MEASURED, v12/diag/check_critics_v12.txt): the lower end retreated 38 px in two frames
# (f277-278) and the visible widening took about 6 frames. The draw-in now takes 8 frames and the widening 13, in order:
# a first try (draw-in 10 f, widening from CUT + 2) widened the keystone while the strand's end was still below its base,
# so the keystone's corner and the strand's end showed as two prongs (f280-282, diag/r2_join_lowerend.png). Now the
# keystone is still line-wide at f281 and the strand's end is within 1 px of the base at f282.
BRIDGE_THIN = (CUT + 5, CUT + 18)
BRIDGE_DRAW_IN = (CUT, CUT + 8)
BRIDGE_DRAW_MARGIN_PX = 6.0
BRIDGE_RIM = [(1, 0.0), (CUT + 12, 0.0), (CUT + 18, 2.2)] + [t for t in BRIDGE_RIM if t[0] > CUT + 18]


def thin(f):
    """Shape-key value of the Bridge's 'thin' key: width share g = THIN_K + (1 - THIN_K) * minimum jerk."""
    a, b = BRIDGE_THIN
    g = THIN_K + (1.0 - THIN_K) * _quintic_v0((f - a) / (b - a), 0.0) if f > a else THIN_K
    return (1.0 - g) / (1.0 - THIN_K)


def draw_in_u(f):
    a, b = BRIDGE_DRAW_IN
    return _quintic_v0((f - a) / (b - a), 0.0) if f > a else 0.0


# shot B's literal frame numbers (blocking_a SB, plan_qc B()) are v10's plus the total shift
B_SHIFT = B_SHIFT + B_SHIFT2


# ------------------------------------------------------------------ v13: V40 the mirror, V41 light in the strands
# (3 Dec 2026). The Director (notes/DIRECTOR_NOTES.md, "v13 brief"), asked "D-50: rebuild the unfold as the mirror of the
# fold (about +1.25 s)?": "Build the mirror"; then, while it was being set up: "the animations of the color strands look
# flat and lame. make it exciting and more cinematic. add this what you are currently doing".
# V40: v12 unfolded the fan while the wall rolled back, so V left down and to the left and the left side's lines swung
# about 70 deg against the right side's 6 (critic 12's first problem; MEASURED v12/diag/check_critic12.txt). v13 unfolds
# while the wall is still upright (f218-246, the fold's 28 frames reversed: V goes straight down), holds upright for the
# 2 frames it held before the fold (f246-248), and rolls back over the roll out's 38 frames (f248-286). Every key after
# f218 (v12 numbering) moves B_SHIFT3 later, shot B included: 32 frames (1.33 s), against the "about +1.25 s" asked.
B_SHIFT3 = 32
INSERT_AT3 = 218
_V12_CUT = CUT


def _late3(f):
    return f + B_SHIFT3 if f > INSERT_AT3 else f


def _keys_late3(k):
    return [(_late3(t[0]),) + tuple(t[1:]) for t in k]


def _win_late3(w, n=2):
    return tuple(_late3(x) for x in w[:n]) + tuple(w[n:])


CUT, RESOLVE, F_END = _late3(CUT), _late3(RESOLVE), _late3(F_END)
BEAMS = {k: (n, _win_late3(w), sg) for k, (n, w, sg) in BEAMS.items()}
BRIDGE_LIGHT, BRIDGE_RIM = _keys_late3(BRIDGE_LIGHT), _keys_late3(BRIDGE_RIM)
BRIDGE_THIN, BRIDGE_DRAW_IN = _win_late3(BRIDGE_THIN), _win_late3(BRIDGE_DRAW_IN)
CUT_B = {k: _keys_late3(v) for k, v in CUT_B.items()}
CUT_WHITE, RIM_B = _keys_late3(CUT_WHITE), _keys_late3(RIM_B)
EXIT_CLOSE = {k: _win_late3(v) for k, v in EXIT_CLOSE.items()}
EXIT_SWEEP = {k: _win_late3(v) for k, v in EXIT_SWEEP.items()}
FILL = {k: _win_late3(v) for k, v in FILL.items()}
GLINT_U, GLINT_L, GLINT_STR = _win_late3(GLINT_U), _win_late3(GLINT_L), _keys_late3(GLINT_STR)
HAIR_EXIT_LEN, HAIR_EXIT_SEG, HAIR_U_STR = _keys_late3(HAIR_EXIT_LEN), _keys_late3(HAIR_EXIT_SEG), _keys_late3(HAIR_U_STR)
SPARK, SPARK_EXIT_SCALE = _keys_late3(SPARK), _win_late3(SPARK_EXIT_SCALE)
PIECE_SPEC_OFF, TYPE_START, TYPE_EXIT = _late3(PIECE_SPEC_OFF), _late3(TYPE_START), _win_late3(TYPE_EXIT)
CUT_U, CUT_L, CUT_WARM = _keys_late3(CUT_U), _keys_late3(CUT_L), _keys_late3(CUT_WARM)
FACE_LEVEL_A, RIM_A, RIM_TINT_A = _keys_late3(FACE_LEVEL_A), _keys_late3(RIM_A), _keys_late3(RIM_TINT_A)
COMB_CLOCK_KEYS = _keys_late3(COMB_CLOCK_KEYS)
COMB_CLEAN = _win_late3(COMB_CLEAN)                      # (104, 306, 64)
COMB_PULSE_A = _keys_late3(COMB_PULSE_A)                  # (v12's dims; V41 replaces them below)
COMB_GOLD_SWELL = _keys_late3(COMB_GOLD_SWELL)            # the gold strand swells into the cut f296-306
COMB_GOLD_WIDEN = _keys_late3(COMB_GOLD_WIDEN)
LAST_BAR_T0, LAST_SLIDE = _late3(LAST_BAR_T0), _win_late3(LAST_SLIDE)
COMB_GATHER = _win_late3(COMB_GATHER)                     # (282, 302, 30.0, 1.8): starts 4 f before the roll lands
COMB_ROLL = (150, 188, 248, 286)                          # out f150-188 (v11), upright f188-248, back f248-286
TUNNEL_Q = (190, 218, 246, 1.12)                          # fold f190-218, unfold f218-246: the same curve reversed
# colour by strand while the fan is open, by x while the wall rolls: the switch back mirrors the switch in (f184-190,
# the end of the roll out) at the start of the roll back (f246-252); upright the two agree
TUNNEL_COLOUR = [(1, 0.0), (184, 0.0), (190, 1.0), (246, 1.0), (252, 0.0), (F_END, 0.0)]
# camera A: v12's path to f218 (its creep from f218 is 1.23 mm a frame), then a quintic ease over 24 f into the slower
# creep that reaches the same distance at the new cut (the gold strand on shot B's first line)
CAM_A_V13 = (218, 24)
CAM_A_V13_LOG = None


def cam_a_lambda_v13(d_lock, lam_end):
    global CAM_A_V13_LOG
    base = cam_a_lambda_v12(d_lock, lam_end, cut=_V12_CUT)
    f0, tau = CAM_A_V13
    vc = CAM_A_V12_LOG["creep_m_per_f"]
    R = (base[f0] - lam_end) * d_lock
    T = (CUT - 1) - f0
    v2 = (R - vc * tau / 2.0) / (T - tau / 2.0)

    def dist(t):
        if t <= tau:
            u = t / tau
            return v2 * t + (vc - v2) * tau * (u - (2.5 * u ** 4 - 3 * u ** 5 + u ** 6))
        return dist(tau) + v2 * (t - tau)
    lam = {f: v for f, v in base.items() if f <= f0}
    for f in range(f0 + 1, CUT + 1):
        lam[f] = (base[f0] * d_lock - dist(min(f, CUT - 1) - f0)) / d_lock
    CAM_A_V13_LOG = {"f0": f0, "tau": tau, "creep_v12_m_per_f": vc, "creep_m_per_f": v2, "remaining_m": R,
                     "arrive_err_m": base[f0] * d_lock - dist(T) - lam_end * d_lock}
    return lam


# V41 light in the strands ("flat and lame ... exciting and more cinematic"). Geometry, spacing, colours and the roll
# stay as answered (D-39, D-41, D-46, D-47); what changes is the light in them:
#  - packets: each strand carries travelling packets of light, a bright head with a tail that fades behind it (exp of
#    COMB_PACKET_K over a wavelength), at its own random phase, instead of v10-v12's gentle cosine dims. Between packets a
#    strand sits at 1 - pa of its brand level; a head reaches the brand level and never passes it (lesson: over-exposed
#    strands clip red to R 255 and turn orange).
#  - energy: the dims deepen and the packets speed up as the wall turns upright and folds (COMB_PULSE_SPEED, m a frame
#    along the strand; in the fan, outward from V along each ray), and calm down as it unfolds and rolls back.
#  - the burst: as the fan arrives, a ring of full brand level races out of V to the frame's edges and fades (TUNNEL_RING):
#    the act's one light event.
#  - the gold strand is never dimmed: it stays the brightest line through the act (D-40, the thread to the cut).
# proof p1 (pa 0.30-0.55, k 3.5) and p2 (0.40-0.70, k 5): the packets barely read at 320 px; MEASURED along the upright
# strands at f188, max / min luma 1.28 (p1) and 1.47 (p2) against v12's 1.26 (the display lifts the dimmed parts). p3:
# between packets a strand sits at 15-20 % of its brand level, and the tails are longer (k 3: a comet, a third of the
# wavelength)
COMB_PACKET_K = 3.0
COMB_PULSE_A = [(1, 0.0), (140, 0.0), (152, 0.50), (188, 0.80), (204, 0.85), (246, 0.85), (262, 0.80), (280, 0.60),
                (290, 0.0), (F_END, 0.0)]
COMB_PULSE_SPEED = [(1, 0.030), (160, 0.030), (188, 0.050), (200, 0.100), (218, 0.080), (246, 0.045), (286, 0.035),
                    (F_END, 0.030)]
# proof p3 (a bare ring, sigma 14 px, f209-225): +1-2 luma at f214, not an event. p4: a front with a wake behind it
TUNNEL_RING = {"t": (209, 229), "r1_px": 320.0, "sigma_px": 16.0, "wake_px": 70.0,
               "amp": [(1, 0.0), (208, 0.0), (210, 1.0), (216, 0.85), (229, 0.0), (F_END, 0.0)]}


def comb_pulse_phase(f):
    """The packets' phase (wavelengths travelled) at frame f: the sum of COMB_PULSE_SPEED / wavelength from COMB_T0.
    Up to f160 it equals v10-v12's (f - COMB_T0) x 0.030 / 0.5."""
    lam_ = COMB_PULSE[0]
    return sum(keys(COMB_PULSE_SPEED, g) / lam_ for g in range(int(COMB_T0) + 1, int(f) + 1)) if f > COMB_T0 else 0.0


def tunnel_ring_r_px(f):
    a, b = TUNNEL_RING["t"]
    if f <= a:
        return 0.0
    u = min(1.0, (f - a) / (b - a))
    return TUNNEL_RING["r1_px"] * (1.0 - (1.0 - u) ** 3)            # out fast, slowing: a burst


def tunnel_ring_a(f):
    return min(1.0, max(0.0, keys(TUNNEL_RING["amp"], f)))


B_SHIFT = B_SHIFT + B_SHIFT3

# ---- v14 (3 Dec 2026): V42 packets at their own speeds. The Director's answer to D-51: "Packets at own speeds"
# (notes/DIRECTOR_NOTES.md, "v14 brief"). Critic 13 saw v13's packets move up the wall as one block. MEASURED on v13:
# random phase per strand (neighbours' along-strand correlation at zero offset -0.21), but every strand ran at one speed
# (COMB_PULSE_SPEED), so the whole pattern scrolled together and phase correlation read it as a pan (f239-240, f278;
# stages/blocking/v13/BLOCKING_V13_REPORT.md 2.2, 3.1). Each strand k now travels at m_k x the act's speed curve,
# m_k = 1 + COMB_PACKET_SPREAD x (2 n_k - 1), n_k a second white noise of k (uniform 0..1). The phase is
# uu / lambda - m_k x comb_pulse_phase(f) + noise(k), so every strand keeps the curve's shape (faster into the fold,
# calmer after) at its own pace, and neighbours overtake one another. Nothing else changes. The gold strand is never
# dimmed, so its speed does not show.
COMB_PACKET_SPREAD = 0.25


def summary():
    m, s = letter_starts()
    return {"speed_a": SPEED_A, "cut": CUT, "resolve": RESOLVE, "d0_pull": D0_PULL, "letters_micaf": m,
            "letters_studios": s, "type_complete": s[-1] + LETTER_DUR, "hits": HITS,
            "tear": {"upper": TEAR_U, "lower": TEAR_L, "exit": EXIT_CLOSE}, "shred_t0": SHRED_T0,
            "bar_thin": BAR_THIN, "last_bar_d": LAST_BAR_D, "bridge_thin": BRIDGE_THIN, "fill": FILL,
            "beams": BEAMS, "beam_dur": BEAM_DUR, "beam_dist": BEAM_DIST,
            "v04": {"v0_b": V0_B, "face_sweep_a": FACE_SWEEP_A, "rim_px": RIM_PX, "bar_tiers": [BAR_THIN, BAR_MID,
                    BAR_LAST0, BAR_N_LAST, BAR_N_MID], "bar_w": BAR_W, "exit_sweep": EXIT_SWEEP,
                    "exit_close": EXIT_CLOSE, "glint": [GLINT_LEN, GLINT_W]},
            "v05": {"shred_on": SHRED_ON, "face_level_a": FACE_LEVEL_A, "iris_a": IRIS_A, "letter_dur": LETTER_DUR,
                    "studios_with": STUDIOS_WITH, "type_exit": TYPE_EXIT, "glint_u": GLINT_U, "glint_l": GLINT_L,
                    "glint_in": GLINT_IN, "bar_mid": BAR_MID, "bar_last0": BAR_LAST0,
                    "v13": {"cut": CUT, "strand_dir": STRAND_DIR, "roll": STRAND_ROLL, "push": STRAND_PUSH,
                            "gather": STRAND_GATHER, "hair_t0": STRAND_HAIR_T0, "open": [STRAND_OPEN0, STRAND_OPEN_STEP,
                            STRAND_OPEN_DUR, STRAND_GROUPS], "last_bar_t0": LAST_BAR_T0, "vis": STRAND_VIS}},
            "v06": {"resolve": RESOLVE, "face_level_a": FACE_LEVEL_A, "rim_a": RIM_A, "spark_exit_scale": SPARK_EXIT_SCALE,
                    "glint_peak": GLINT_PEAK, "v22": {"emanate": STRAND_EMANATE, "spin": STRAND_SPIN,
                    "grow": STRAND_GROW, "t0": STRAND_EMA_T0, "open": [STRAND_OPEN0, STRAND_OPEN_STEP],
                    "fill": STRAND_FILL, "spread": STRAND_SPREAD, "wall_r": STRAND_WALL_R,
                    "gold": STRAND_EMA_GOLD, "near": STRAND_NEAR,
                    "px": STRAND_EMA_PX, "reach": STRAND_REACH, "wall_fan": STRAND_WALL_FAN}},
            "v07": {"turn_path": STRAND_TURN_PATH, "pulse": [PULSE_LAMBDA, PULSE_A], "roll": STRAND_ROLL,
                    "gather": STRAND_GATHER, "last_n_t1": [STRAND_LAST_N, STRAND_LAST_T1], "last_slide": LAST_SLIDE,
                    "hair_exit_seg": HAIR_EXIT_SEG, "piece_spec_off": PIECE_SPEC_OFF, "rim_b": RIM_B},
            "v09": {"burst_edge": STRAND_BURST_EDGE, "burst_sweep": STRAND_BURST_SWEEP, "ema_px": STRAND_EMA_PX,
                    "rim_a": RIM_A},
            "v10": {"comb_on": COMB_ON, "t0": COMB_T0, "y": COMB_Y, "spacing": COMB_SPACING, "w_px": COMB_W_PX,
                    "gold_px": COMB_GOLD_PX, "s_line": COMB_S_LINE, "s_gold": COMB_S_GOLD, "gold_c": COMB_GOLD_C,
                    "lead": COMB_GOLD_LEAD, "thin": COMB_THIN, "out0": COMB_OUT0, "grow0": COMB_GROW0, "grow_r": COMB_GROW_R,
                    "grow_r_gold": COMB_GROW_R_GOLD, "vis_soft": COMB_VIS_SOFT, "clock": COMB_CLOCK,
                    "wide": COMB_WIDE, "pulse": [COMB_PULSE, COMB_PULSE_A], "gather": [COMB_GATHER, COMB_GATHER_SOFT],
                    "rim_a": RIM_A, "rim_tint_a": RIM_TINT_A, "speed_end": SPEED_A_V10_END, "face_solid": COMB_FACE_SOLID, "clean": COMB_CLEAN,
                    "gold_swell": COMB_GOLD_SWELL, "gold_widen": COMB_GOLD_WIDEN,
                    "iris_v10": IRIS_A_V10, "gather_side": COMB_GATHER_SIDE,
                    "clock_keys": globals().get("COMB_CLOCK_KEYS"), "narrowed": globals().get("COMB_NARROWED")},
            "v11": {"b_shift": B_SHIFT, "insert_at": INSERT_AT, "roll": COMB_ROLL, "roll_to": COMB_ROLL_TO,
                    "roll_ramp": COMB_ROLL_RAMP, "roll_pivot_f": COMB_ROLL_PIVOT_F,
                    "gather_even_below": COMB_GATHER_EVEN_BELOW, "gather_even_band": COMB_GATHER_EVEN_BAND,
                    "wall_space": COMB_WALL_SPACE, "wall_ramp": COMB_WALL_RAMP,
                    "wall_ref_f": COMB_WALL_REF_F, "cam_a": CAM_A_V11, "cam_a_log": CAM_A_V11_LOG},
            "v12": {"b_shift2": B_SHIFT2, "insert_at2": INSERT_AT2, "roll": COMB_ROLL, "gather": COMB_GATHER,
                    "cam_a": CAM_A_V12, "cam_a_log": CAM_A_V12_LOG, "tunnel": {"L_px": TUNNEL_L_PX, "q": TUNNEL_Q,
                    "dtheta": TUNNEL_DTHETA, "even": TUNNEL_EVEN, "colour": TUNNEL_COLOUR, "cap": TUNNEL_CAP,
                    "core_px": TUNNEL_CORE_PX}, "bridge_thin": BRIDGE_THIN, "bridge_draw_in": BRIDGE_DRAW_IN,
                    "bridge_rim": BRIDGE_RIM, "draw_margin_px": BRIDGE_DRAW_MARGIN_PX},
            "v13": {"b_shift3": B_SHIFT3, "insert_at3": INSERT_AT3, "roll": COMB_ROLL, "tunnel_q": TUNNEL_Q,
                    "tunnel_colour": TUNNEL_COLOUR, "cam_a": CAM_A_V13, "cam_a_log": CAM_A_V13_LOG,
                    "packet_k": COMB_PACKET_K, "pulse_a": COMB_PULSE_A, "pulse_speed": COMB_PULSE_SPEED,
                    "ring": TUNNEL_RING, "gather": COMB_GATHER, "cut": CUT, "f_end": F_END},
            "v14": {"packet_spread": COMB_PACKET_SPREAD}}
