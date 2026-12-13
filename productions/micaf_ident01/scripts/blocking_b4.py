"""MICAF STUDIOS ident 01, Direction B "The gradient opens": blocking motion test v04 (15 s, 360 f).

The Director, 4 Dec 2026, to "Build a B v04 with panes on black (no lit wall) to fix the tunnel wash?": "Yes, employ
the recently installed skills to build v04", then: "make it more animatic. introduce the wow factor. make it
captivating. make it elegant and extraordinarily amazing". The brief, with what each installed skill gave, is
stages/blocking/B_v04/V04_BRIEF.md.

v03 (scripts/blocking_b3.py, stages/blocking/B_v03) made the window read (MEASURED: the whole outline with an open,
dark inside for 30 frames) and the far M a visible target, but its critic's most important problem was CONFIRMED: after
the window the tunnel reads as an orange wash, and VERIFIED at f150 the lit wall is most of it. Also CONFIRMED: the
picture's change drops about 84 % once the window frame has passed; red to orange is front-loaded; the wall's hard end
(an arc) and the frame's rounded tips read as stray shapes. v04 keeps v03's camera, build, opening M, window frame and
lock-up, and changes (all PROPOSALS):

1. No lit wall. The blades stand on black for the whole corridor.
2. Glass blades: each pane is a translucent face (A_FACE) with a lit outline (EDGE_M wide) in the same brand colour,
   so the blades read as objects with edges instead of a wash. Colour by depth: red at the doorway, orange at the last
   blade, spread over the whole corridor (v03's wall carried the colour and the panes only varied about it).
3. The ignition (the "wow"): the doorway is dark while the face dissolves; then a wave runs from the doorway to the far
   M (T_W0 -> T_ANSWER). As it passes a blade, its outline is drawn along its length, then its face fills, each a
   beat apart. When the wave arrives, the far M answers: its outline lights first (a LAND_RIM_PX band), then its
   face fills. Until then the far M is dark.
4. A near layer: NEAR_N smaller blades 0.25-2.4 m behind the doorway, nearer the axis (still out of the corridor to
   the far M and R_CORE from the lens path), so motion parallax carries on after the window frame has passed.
5. The window frame's inner side is square-capped at the two cut tips (v03's arcs read as a rounded blob).

    cd productions/micaf_ident01
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/blocking_b4.py -- \
        --out stages/blocking/B_v04 [--every 6 | --frames 1,96 | --range 90-110] [--no-render] [--profile]

Stage: blocking (Cycles CPU, 4 samples + OIDN), 432x180 (2.40:1), Standard view, no lights (pure emission).
"""
import json
import math
import pathlib
import random
import sys
import time

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import blocking_b as B1  # noqa: E402  (v01: P, D0, LENS0, ramp_lin, stage, TYPE, FACE_EXIT)
import blocking_c as BC  # noqa: E402  (BIS, clearance, POLY)
SB = BC.SB
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402

PROD = BC.PROD
FPS, N = 24, 360
W, H = 432, 180
P = B1.P                                   # where red turns orange (ramp 0.58), on the Bridge
D0, LENS0 = B1.D0, B1.LENS0                # readable framing: the mark at 38 % of the picture height at 30 mm
W_M = SB.XMAX - SB.XMIN                    # the mark's width (m)
LK = SB.LK                                 # the brand lock-up camera (mark + type), 135 mm
LK_D = -LK["loc"][1]
DEPTH = SB.DEPTH
OPEN_K = 0.15            # the opening M is 9 mm deep and its matte 1.1 cm behind its front face: proof 1 (6 cm deep,
                         # matte at 7 cm) showed the matte's black through the dissolving face near the cuts (f88-90)
MATTE_Y = 0.011

# ------------------------------------------------------------------ the dive: one forward speed profile
T_PUSH, T_R1, V_W = 1.3, 1.0, 0.7          # still until 1.3 s; min-jerk ramp to 0.7 m/s by 2.3 s (the window speed)
T_ACC, T_R2, V_M = 4.0, 1.2, 2.2           # v04 render 2: 0.7 m/s held until 4.0 s (v03, v04 render 1: 3.3 s), so the
                                           # ignition (3.0-3.85 s) and the far M's outline (3.85-4.05 s) play while the
                                           # camera is slow; then smoothstep up to 2.2 m/s by 5.2 s. Render 1's critic:
                                           # "the reveal is seen in passing rather than watched" (f77-120)
T_EXIT = 7.0                               # no frame ray meets the wall any more; the camera starts to decelerate
T_LAND = 10.0                              # landed (min-jerk deceleration) on the lock-up's 30 mm equivalent
LK30_D = SB.LK["loc"][1] * -1 * LENS0 / SB.LK["lens"]   # 2.89 m: the same picture of the front plane as LK
LK30 = {"loc": (SB.LK["loc"][0], -LK30_D, SB.LK["loc"][2]), "lens": LENS0}
LAND_K, TYPE_K = 0.15, 0.25                # the landing M 9 mm deep (v02 60 mm), the type 3 mm (v02 12 mm)
R_X, R_Z = 1.25, 0.52                      # the blades' elliptical envelope (v03: the tube's semi-axes), the frame's 2.4:1
Z_EXIT = 1.0 / math.hypot(18.0 / LENS0 / R_X, 7.5 / LENS0 / R_Z)   # from the tube end, every frame ray leaves it
D_DIS0, D_DIS1 = 2.8, 2.15                 # the face dissolves between these distances (log-smoothstep), at 0.7 m/s:
                                           # the M 43 -> 56 % of the picture height (v02: 2.0 -> 0.6 m, accelerating)
D_HIDE = 0.0075
R_CORE = 0.12                              # no sheet comes nearer than this to the travel axis
FADE_NEAR, FADE_FAR = 0.12, 0.60           # sheets fade out between these view depths (m) (render 1: 0.15, 0.75)
SHEETS_N = 150                             # proof 1's main layer (v03 120, in front of a lit wall); v04: SHEETS_MAIN
# ---- v04: no wall. Glass blades on black, coloured by depth, lit by a wave (the ignition)
PANE_U, U_JIT = (0.34, 0.86), 0.035        # colour by depth: red (#E62226) at the doorway -> orange (#FE8F40) at the
                                           # last blade, +- a little; v03 varied +-0.15 about a lit wall's colour
A_FACE, EDGE_M = 0.12, 0.014               # a blade: translucent face (alpha), lit outline 1.4 cm wide (alpha 1).
                                           # Proofs 1-2: faces at 0.30 / 0.15 overlapped into two soft masses (f113-150)
PANE_Y0, PANE_IN = 1.2, 1.5                # the main layer begins 1.2 m behind the doorway, its density rising over
                                           # 1.5 m. Proof 1 (0.3 / 0.8 m): the open M was filled edge to edge (f78-90)
NEAR_N, NEAR_Y, NEAR_RR = 0, (0.25, 2.4), (0.10, 0.45)   # the near layer (proof 1: 22 small blades) is replaced by
                                           # the gates: near blades inside the doorway's view filled the window
GATES_Y = ()                               # M-shaped gates (the window frame's band, every 1.3 m): REJECTED by the
                                           # check (--profile with GATES_Y = (1.3, 2.6, 3.9, 5.2, 6.5)): each covers 10-20 %
                                           # of the lit far M at some frame (f93-125), since an M scaled about P (on the
                                           # narrow Bridge) crosses the far M's pillars. Kept as code for the record
SHEETS_MAIN = 0                            # the scattered blades, outside the rings (proofs 1-2: 150, 90: a wash;
                                           # render 1: 60). Render 2: none. VERIFIED (qc/critic_checks/split_test.py, f125
                                           # and f136): the rings alone read as rings round a clear pocket; the 60
                                           # scattered blades made the density, the slabs and the black rectangle
SCATTER_W, SCATTER_L = (0.07, 0.16), (0.25, 0.60)   # their size range (m); proof 3 (v03's 0.18-0.50 x 0.5-1.4) massed
                                           # into slabs near the camera (f112-132)
DEPTH_DIM = (5.0, 10.0, 0.3)               # blades dim with view depth: full to 5 m, 0.3 by 10 m, so the corridor emerges
                                           # from the dark and the far M is the brightest thing in the distance (proof 3:
                                           # sub-pixel far blades overlapped into an orange haze round the pocket)
SCATTER_OUT = 1.3                          # ... each centred beyond this multiple of its depth's ring ellipse
RING_STEP = 1.1                            # THE RINGS: every RING_STEP m behind the doorway (render 1: 1.3) (up to the last blade's
                                           # depth, set below once Y_OPEN is known), RING_N blades at exactly 45 deg
RING_N = 12                                # on an ellipse round the corridor to the far M at that depth (so each ring
RING_W, RING_L, RING_SWEEP = 0.08, 0.30, 1.2   # frames the far M), pushed out until clear; each lit as a sweep by the
                                           # wave (RING_SWEEP m of wave travel round the ring); alternate rings turned
                                           # half a step. The camera passes through one every ~0.6 s, so the window
                                           # frame's rhythm carries on (v03: the change fell 84 % after it). Proof 2
                                           # (fixed rr 0.55, blades 0.42 m): 32 of 60 blades survived, no ring read
GATE_IGN_M = 0.8                           # a gate lights over this much wave travel (~0.06 s)
PANE_END_GAP = 0.5                         # the last panes stop this far short of the landing camera
T_W0, T_ANSWER = 3.0, 3.85                 # the ignition wave leaves the doorway (f72, face alpha 0.22) and reaches the far M (f92)
J_M = 0.6                                  # each blade ignites up to this far (m of wave travel) late: a beat apart
IGN_EDGE_M = 1.6                           # its outline is drawn along its length over this much wave travel (~0.14 s)
IGN_LAG_M, IGN_FACE_M = 0.8, 2.5           # its face starts filling this far behind the wave, over this much
LAND_RIM_PX = 40                           # the far M's outline (logo px; 14 px is under a pixel at its far size)
ANS_RIM = (0.0, 0.2)                       # the far M's outline rises over this (s after T_ANSWER) ...
ANS_FILL = (0.25, 0.95)                    # ... then its face fills (smoothstep)
CORRIDOR_M = 0.05                          # no pane within this margin of the corridor to the far M's outline
RIM_PX, RIM_DY = 14, 0.001                 # the window frame: a 14 px (2.5 cm) band of the face along the M's outline,
                                           # 1 mm in front of it, kept while the face dissolves (proof 4: with the mouth
                                           # dark, the open M was black on the black matte and its outline vanished)

DT = 1.0 / (FPS * 40)


def v_of(t):
    if t < T_PUSH:
        return 0.0
    if t < T_PUSH + T_R1:
        return V_W * E.min_jerk((t - T_PUSH) / T_R1)
    if t < T_ACC:
        return V_W
    if t < T_EXIT:
        return V_W + (V_M - V_W) * E.smoothstep((t - T_ACC) / T_R2)
    if t < T_LAND:
        return V_M * (1.0 - E.min_jerk((t - T_EXIT) / (T_LAND - T_EXIT)))
    return 0.0


def _integrate():
    ts, ss, s = [0.0], [0.0], 0.0
    t = 0.0
    while t < 15.0 + DT:
        s += 0.5 * (v_of(t) + v_of(t + DT)) * DT
        t += DT
        ts.append(t)
        ss.append(s)
    return ts, ss


TS, SS = _integrate()


def S_of(t):
    i = min(len(TS) - 2, max(0, int(t / DT)))
    k = (t - TS[i]) / DT
    return SS[i] + (SS[i + 1] - SS[i]) * k


Y_OPEN = -LK30_D + D0 - S_of(T_LAND)        # the opening M's front face (the landing M's front face is y = 0)
Y_START = Y_OPEN - D0


def cam_y(t):
    return Y_START + S_of(t)


def t_at_open_dist(d):
    """First time the camera is d in front of the opening face."""
    lo, hi = T_PUSH, T_EXIT
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if Y_OPEN - cam_y(mid) > d:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


T_DIS0, T_DIS1, T_CROSS = t_at_open_dist(D_DIS0), t_at_open_dist(D_DIS1), t_at_open_dist(0.0)

def camera(t):
    """-> (phase, loc, lens). The camera always looks along +Y (frontal, never rotates), on one 30 mm lens. It leaves
    the P axis for the lock-up's only after the tube (T_EXIT), so inside the tube no pane comes nearer than R_CORE to
    its axis."""
    if t >= T_LAND:
        return "lockup", Vector(LK30["loc"]), LENS0
    y = cam_y(t)
    lens = LENS0
    w = E.smoothstep((t - T_EXIT) / (T_LAND - T_EXIT)) if t > T_EXIT else 0.0
    xz = Vector((P.x, P.z)).lerp(Vector((LK30["loc"][0], LK30["loc"][2])), w)
    phase = ("readable" if t < T_PUSH else "push" if t < T_CROSS else "tunnel" if t < T_EXIT else "landing")
    return phase, Vector((xz.x, y, xz.y)), lens


L_T = S_of(T_EXIT) - D0 + Z_EXIT                 # v03's tube length (its walls left the frame at T_EXIT): the blades thin from here
Y_PANE_END = -LK30_D - PANE_END_GAP              # the last panes (world y)
RINGS_Y = tuple(round(RING_STEP * k, 3) for k in range(1, 40) if RING_STEP * k <= Y_PANE_END - Y_OPEN + 1e-6)
C_W = cam_y(T_DIS0)                              # the camera where the window starts to open


def far_frac(t):
    """The far (landing) M's width as a fraction of the picture width."""
    loc = camera(t)[1]
    return W_M * LENS0 / (36.0 * -loc.y)


def face_alpha(t):
    d = Y_OPEN - cam_y(t)
    if d >= D_DIS0:
        return 1.0
    if d <= D_DIS1:
        return 0.0
    return 1.0 - E.smoothstep((math.log(D_DIS0) - math.log(d)) / (math.log(D_DIS0) - math.log(D_DIS1)))


# ------------------------------------------------------------------ the pieces arrive (lit, travelling)
ARRIVE = {  # piece: (start s, end s, direction it comes FROM (2D x,z), distance m)
    "RedPillar": (0.06, 0.70, Vector((-1.0, 0.0)), 0.55),
    "Bridge": (0.22, 0.86, -BC.BIS, 0.55),
    "OrangePillar": (0.38, 1.02, Vector((1.0, 0.0)), 0.55),
}
LIT_AT = 0.08     # full brightness at 8 % of the slide's time (render 1: 15 % with 0.30 m and ease-out cubic, so only
                  # ~5 % of the width was travelled lit; v01: 60 %)


def arrive(k, t):
    t0, t1, d, dist = ARRIVE[k]
    u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    off = d * dist * (1.0 - E.ease_out_power(u, 2.0))
    level = E.smoothstep(min(1.0, u / LIT_AT)) if t >= t0 else 0.0
    return (off.x, off.y), level


def piece_gaps(t):
    poly = {}
    for k, pts in BC.POLY.items():
        (ox, oz), _ = arrive(k, t)
        poly[k] = [p + Vector((ox, oz)) for p in pts]
    return (BC.clearance(poly["RedPillar"], poly["Bridge"]), BC.clearance(poly["Bridge"], poly["OrangePillar"]))


FACE_EXIT = B1.FACE_EXIT     # display level of the landed faces at the exit (14.2 -> 14.75 s)
TYPE = BC.pchip([(9.7, 0.0), (11.2, 1.0), (14.2, 1.0), (14.6, 0.0)])   # display level of the type (v01: 10.0 -> 11.5 s)


# ------------------------------------------------------------------ materials
def ramp_node(nt, stops):
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = stops[0][0], (*SB.srgb2lin(stops[0][1]), 1)
    els[1].position, els[1].color = stops[-1][0], (*SB.srgb2lin(stops[-1][1]), 1)
    for pos, h in stops[1:-1]:
        el = els.new(pos)
        el.color = (*SB.srgb2lin(h), 1)
    return ramp


def glass_material():
    """One material for every blade. Colour: the brand ramp at the blade's own ramp position (face attribute "pu", set
    by depth). Alpha: the larger of the outline (1 within EDGE_M of the blade's border, measured in metres from its UVs
    and its size "plen" x "pw") and the face (A_FACE). Both are switched on by the ignition wave (the Value node
    "Wave", keyed to the wave's world y): x = wave - y - "pjit"; the outline is drawn along the blade's length (from the
    end "pdir") over IGN_EDGE_M of x, the face fills from IGN_LAG_M over IGN_FACE_M. Emission strength 1 (the brand
    colour exactly, Standard view). The alpha fades to 0 as the blade comes within FADE_FAR -> FADE_NEAR of the lens."""
    mat = bpy.data.materials.new("M_Glass")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    N_, L = nt.nodes.new, nt.links.new

    def attr(name):
        a = N_("ShaderNodeAttribute")
        a.attribute_type, a.attribute_name = "GEOMETRY", name
        return a.outputs["Fac"]

    def math_(op, a, b=None, v=None):
        m = N_("ShaderNodeMath")
        m.operation = op
        for k, x in enumerate((a, b)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                m.inputs[k].default_value = x
            else:
                L(x, m.inputs[k])
        return m.outputs[0]

    def mrange(x, f0, f1, t0, t1, smooth=False):
        m = N_("ShaderNodeMapRange")
        if smooth:
            m.interpolation_type = "SMOOTHSTEP"
        m.clamp = True
        m.inputs["From Min"].default_value, m.inputs["From Max"].default_value = f0, f1
        m.inputs["To Min"].default_value, m.inputs["To Max"].default_value = t0, t1
        L(x, m.inputs["Value"])
        return m.outputs["Result"]

    ramp = ramp_node(nt, SB.RAMP)
    L(attr("pu"), ramp.inputs["Fac"])
    em = N_("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 1.0
    L(ramp.outputs["Color"], em.inputs["Color"])
    tc = N_("ShaderNodeTexCoord")
    uv = N_("ShaderNodeSeparateXYZ")
    L(tc.outputs["UV"], uv.inputs[0])
    U, V = uv.outputs["X"], uv.outputs["Y"]
    du = math_("MULTIPLY", math_("MINIMUM", U, math_("SUBTRACT", 1.0, U)), attr("plen"))
    dv = math_("MULTIPLY", math_("MINIMUM", V, math_("SUBTRACT", 1.0, V)), attr("pw"))
    edge = mrange(math_("MINIMUM", du, dv), 0.0, EDGE_M, 1.0, 0.0)
    geo = N_("ShaderNodeNewGeometry")
    pos = N_("ShaderNodeSeparateXYZ")
    L(geo.outputs["Position"], pos.inputs[0])
    wave = N_("ShaderNodeValue")
    wave.name = wave.label = "Wave"
    wave.outputs[0].default_value = -1e3
    x = math_("SUBTRACT", math_("SUBTRACT", wave.outputs[0], pos.outputs["Y"]), attr("pjit"))
    reveal = mrange(x, 0.0, IGN_EDGE_M, 0.0, 1.05)
    ud = math_("ABSOLUTE", math_("SUBTRACT", U, attr("pdir")))
    draw = mrange(math_("SUBTRACT", reveal, ud), 0.0, 0.04, 0.0, 1.0, smooth=True)
    face = mrange(x, IGN_LAG_M, IGN_LAG_M + IGN_FACE_M, 0.0, A_FACE, smooth=True)
    a0 = math_("MAXIMUM", math_("MULTIPLY", edge, draw), face)
    cd = N_("ShaderNodeCameraData")
    near = math_("MULTIPLY", mrange(cd.outputs["View Z Depth"], FADE_NEAR, FADE_FAR, 0.0, 1.0, smooth=True),
                 mrange(cd.outputs["View Z Depth"], DEPTH_DIM[0], DEPTH_DIM[1], 1.0, DEPTH_DIM[2], smooth=True))
    tr = N_("ShaderNodeBsdfTransparent")
    mx = N_("ShaderNodeMixShader")
    L(math_("MULTIPLY", a0, near), mx.inputs["Fac"])
    L(tr.outputs[0], mx.inputs[1])
    L(em.outputs[0], mx.inputs[2])
    out = N_("ShaderNodeOutputMaterial")
    L(mx.outputs[0], out.inputs["Surface"])
    return mat, wave


def emit_material(name, lin):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.name = "em"
    em.inputs["Color"].default_value = (*lin, 1)
    em.inputs["Strength"].default_value = 0.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return mat


def black_material(name):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0, 0, 0, 1)
    em.inputs["Strength"].default_value = 0.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return mat


# ------------------------------------------------------------------ geometry
# the corridor from the camera to the far M's outline, in coordinates relative to the P axis: at a pane's depth it is
# the far M's box scaled toward the camera axis, for the camera on the P axis and on the lock-up's axis (it moves
# between them only after the tube), as seen from where the window starts to open (the widest case)
_BOX = (SB.XMIN - P.x, SB.XMAX - P.x, SB.px(0, SB.B_)[1] - P.z, SB.px(0, SB.T_)[1] - P.z)
_LKREL = (LK30["loc"][0] - P.x, LK30["loc"][2] - P.z)


def corridor(y):
    f = min(1.0, max(0.0, (y - C_W) / (0.0 - C_W)))
    xs, zs = [], []
    for ax, az in ((0.0, 0.0), _LKREL):
        xs += [(1 - f) * ax + f * _BOX[0], (1 - f) * ax + f * _BOX[1]]
        zs += [(1 - f) * az + f * _BOX[2], (1 - f) * az + f * _BOX[3]]
    return min(xs) - CORRIDOR_M, max(xs) + CORRIDOR_M, min(zs) - CORRIDOR_M, max(zs) + CORRIDOR_M


def rect_hits_box(cx, cz, ux, uz, hl, hw, box):
    """Separating-axis test: a pane (centre, long axis u, half sizes) against an axis-aligned box."""
    vx, vz = -uz, ux
    pts = [(cx + ux * a * hl + vx * b * hw, cz + uz * a * hl + vz * b * hw) for a in (-1, 1) for b in (-1, 1)]
    x0, x1, z0, z1 = box
    if max(q[0] for q in pts) < x0 or min(q[0] for q in pts) > x1:
        return False
    if max(q[1] for q in pts) < z0 or min(q[1] for q in pts) > z1:
        return False
    for (ax, az), h in (((ux, uz), hl), ((vx, vz), hw)):
        c = cx * ax + cz * az
        bp = [X * ax + Z * az for X in (x0, x1) for Z in (z0, z1)]
        if max(bp) < c - h or min(bp) > c + h:
            return False
    return True


def _rect_dist(x, z, ux, uz, hl, hw):
    """Distance from the point (0, 0) to a rectangle centred at (x, z) with long axis u (-1 if inside)."""
    qx = abs(x * ux + z * uz) - hl
    qz = abs(-x * uz + z * ux) - hw
    return math.hypot(max(qx, 0.0), max(qz, 0.0)) if (qx > 0 or qz > 0) else -1.0


def pane_u(yr):
    """Colour by depth: the ramp position of a blade yr m behind the doorway."""
    k = min(1.0, max(0.0, (yr - PANE_Y0) / (Y_PANE_END - Y_OPEN - PANE_Y0)))
    return PANE_U[0] + (PANE_U[1] - PANE_U[0]) * k


def ring_ellipse(yr):
    """The ellipse round the corridor to the far M at yr m behind the doorway: centred on the corridor's box, its semi-axes
    the box's half-sizes x sqrt(2) (it passes through the box's corners)."""
    x0, x1, z0, z1 = corridor(Y_OPEN + yr)
    return (x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2 * math.sqrt(2), (z1 - z0) / 2 * math.sqrt(2)


def make_sheets(seed=23):
    """Glass blades at the M's 45 deg, one mesh with per-face attributes (pu: ramp position; plen, pw: size; pjit:
    ignition delay; pdir: which end the outline is drawn from) and 0..1 UVs. The main layer begins PANE_Y0 m behind
    the doorway (density rising over PANE_IN m), runs past the old tube's end (L_T) and stops PANE_END_GAP m short of
    the landing camera, thinning from L_T. The near layer: NEAR_N smaller blades NEAR_Y m behind the doorway, nearer
    the axis. None within R_CORE of the lens path, and none in the corridor to the far M's outline."""
    rnd = random.Random(seed)
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    y_a, y_b = PANE_Y0, Y_PANE_END - Y_OPEN
    y_thin = L_T
    recs, tries = [], 0

    def place(yr, rr, w, ln, near, th=None, ang=None, jit=None, xz=None):
        th = rnd.uniform(0, 2 * math.pi) if th is None else th
        x, z = (rr * R_X * math.cos(th), rr * R_Z * math.sin(th)) if xz is None else xz
        ang = math.radians(45 + rnd.uniform(-5, 5)) if ang is None else ang
        ux, uz = math.cos(ang), math.sin(ang)
        vx, vz = -uz, ux
        dist = min(_rect_dist(x - k * _LKREL[0], z - k * _LKREL[1], ux, uz, ln / 2, w / 2)   # to the lens path: the
                   for k in (0.0, 0.25, 0.5, 0.75, 1.0))                                         # P axis -> LK30 axis
        if dist < R_CORE or rect_hits_box(x, z, ux, uz, ln / 2, w / 2, corridor(Y_OPEN + yr)):
            return False
        if near is False:
            xc, zc, ra, rb = ring_ellipse(yr)
            if ((x - xc) / ra) ** 2 + ((z - zc) / rb) ** 2 < SCATTER_OUT ** 2:
                return False
        if near == "probe":
            return True
        us = min(PANE_U[1], max(PANE_U[0], pane_u(yr) + rnd.gauss(0, U_JIT)))
        c = Vector((P.x + x, Y_OPEN + yr, P.z + z))
        u, v = Vector((ux, 0, uz)), Vector((vx, 0, vz))
        corners = ((-1, -1), (1, -1), (1, 1), (-1, 1))
        vs_co = [c + u * su * ln / 2 + v * sv * w / 2 for su, sv in corners]
        face = bm.faces.new([bm.verts.new(q) for q in vs_co])
        for lp, (su, sv) in zip(face.loops, corners):
            lp[uvl].uv = ((su + 1) / 2, (sv + 1) / 2)
        recs.append({"y_rel": round(yr, 3), "r_axis_min": round(dist, 3), "w": round(w, 3), "len": round(ln, 3),
                     "u": round(us, 4), "jit": round(rnd.uniform(0.0, J_M) if jit is None else jit, 3),
                     "dir": rnd.choice((0, 1)),
                     "near": near, "y": round(c.y, 4), "corners_xz": [[round(q.x, 4), round(q.z, 4)] for q in vs_co]})
        return True

    rings = []
    for k, yr in enumerate(RINGS_Y):
        xc, zc, ra, rb = ring_ellipse(yr)
        pushes = []
        for i in range(RING_N):
            th = 2 * math.pi * (i + 0.5 * (k % 2)) / RING_N
            for step in range(60):                      # push out along the ray until clear of corridor and lens path
                push = 0.02 * step
                xz = (xc + (ra + push) * math.cos(th), zc + (rb + push) * math.sin(th))
                st = rnd.getstate()
                ok = place(yr, 0, RING_W, RING_L, "probe", th=th, ang=math.radians(45), xz=xz)
                rnd.setstate(st)
                if ok:
                    place(yr, 0, RING_W, RING_L, "ring", th=th, ang=math.radians(45), jit=RING_SWEEP * i / RING_N, xz=xz)
                    pushes.append(round(push, 2))
                    break
        rings.append({"y_rel": yr, "centre_rel_P": [round(xc, 3), round(zc, 3)], "semi_axes": [round(ra, 3), round(rb, 3)],
                      "blades": len(pushes), "push_m": pushes})
    n_near = 0
    while n_near < NEAR_N and tries < 200000:
        tries += 1
        yr = rnd.uniform(*NEAR_Y)
        rr = rnd.uniform(*NEAR_RR)
        w = math.exp(rnd.uniform(math.log(0.07), math.log(0.18)))
        n_near += place(yr, rr, w, rnd.uniform(0.22, 0.55), True)
    n_main = 0
    while n_main < SHEETS_MAIN and tries < 400000:
        tries += 1
        yr = rnd.uniform(y_a, y_b)
        keep = E.smoothstep((yr - PANE_Y0) / PANE_IN)
        if yr > y_thin:
            keep *= 1.0 - 0.7 * (yr - y_thin) / (y_b - y_thin)
        if rnd.random() > keep:
            continue
        rr = (0.88 if yr < L_T else 1.0) * math.sqrt(rnd.random())
        w = math.exp(rnd.uniform(math.log(SCATTER_W[0]), math.log(SCATTER_W[1])))
        n_main += place(yr, rr, w, rnd.uniform(*SCATTER_L), False)
    me = bpy.data.meshes.new("Panes")
    bm.to_mesh(me)
    bm.free()
    for name, key in (("pu", "u"), ("plen", "len"), ("pw", "w"), ("pjit", "jit"), ("pdir", "dir")):
        at = me.attributes.new(name, "FLOAT", "FACE")
        for i, r in enumerate(recs):
            at.data[i].value = float(r[key])
    o = bl.link(bpy.data.objects.new("Panes", me))
    mat, wave = glass_material()
    bl.assign(o, mat)
    return [o], recs, wave, rings


def inset_poly(poly, w):
    """Inward offset of a simple polygon by w: convex corners mitred; reflex corners (the tips of the M's two cuts,
    about 10 and 14 deg) square-capped: the band runs w past the tip and ends square (v03 used the erosion's arc there,
    which its critic saw as a rounded blob at f107-109; a miter would reach about 0.29 m across the material, v03 rim
    check). The M's narrowest band (the Bridge, 110 px) is far wider than 2 x the band, so no band collapses."""
    n = len(poly)
    area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n)) / 2
    sg = 1.0 if area > 0 else -1.0
    edges, norms = [], []
    for i in range(n):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % n]
        dx, dz = x1 - x0, z1 - z0
        ln = math.hypot(dx, dz)
        edges.append((dx, dz))
        norms.append((-dz / ln * sg, dx / ln * sg))          # inward
    out = []
    for i in range(n):
        d, e = edges[i - 1], edges[i]
        na, nb = norms[i - 1], norms[i]
        px_, pz_ = poly[i]
        if (d[0] * e[1] - d[1] * e[0]) * sg > 0:            # convex: miter
            p0 = (px_ + na[0] * w, pz_ + na[1] * w)
            q0 = (px_ + nb[0] * w, pz_ + nb[1] * w)
            den = d[0] * e[1] - d[1] * e[0]
            a = ((q0[0] - p0[0]) * e[1] - (q0[1] - p0[1]) * e[0]) / den
            out.append((p0[0] + a * d[0], p0[1] + a * d[1]))
        else:                                               # reflex: a square cap w beyond the tip, across the bisector
            ax_, az_ = na[0] + nb[0], na[1] + nb[1]
            la = math.hypot(ax_, az_)
            ax_, az_ = ax_ / la, az_ / la
            s_ = w * (1.0 - (na[0] * ax_ + na[1] * az_))     # na.a == nb.a: the cap is perpendicular to the bisector
            out += [(px_ + na[0] * w, pz_ + na[1] * w), (px_ + na[0] * w + ax_ * s_, pz_ + na[1] * w + az_ * s_),
                    (px_ + nb[0] * w + ax_ * s_, pz_ + nb[1] * w + az_ * s_), (px_ + nb[0] * w, pz_ + nb[1] * w)]
    return out


def poly_simple(poly):
    """True if no two non-adjacent edges cross."""
    n = len(poly)

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            a, b, c, d = poly[i], poly[(i + 1) % n], poly[j], poly[(j + 1) % n]
            if cross(a, b, c) * cross(a, b, d) < 0 and cross(c, d, a) * cross(c, d, b) < 0:
                return False
    return True


RIM_W = RIM_PX * W_M / (SB.R_ - SB.L_)
RIM_INNER = inset_poly(SB.m(SB.MARK), RIM_W)
LAND_RIM_W = LAND_RIM_PX * W_M / (SB.R_ - SB.L_)
LAND_RIM_INNER = inset_poly(SB.m(SB.MARK), LAND_RIM_W)
V_WAVE = (0.0 - Y_OPEN) / (T_ANSWER - T_W0)        # the wave runs from the doorway's face to the far M's face


def wave_y(t):
    """The ignition wave's world y (below Y_OPEN before T_W0: nothing lit)."""
    return Y_OPEN + V_WAVE * (t - T_W0)


def answer(t):
    """The far M: (outline level, face fill), display levels."""
    if t < T_ANSWER:
        return 0.0, 0.0
    r = E.smoothstep(min(1.0, (t - T_ANSWER - ANS_RIM[0]) / (ANS_RIM[1] - ANS_RIM[0])))
    k = (t - T_ANSWER - ANS_FILL[0]) / (ANS_FILL[1] - ANS_FILL[0])
    return r, E.smoothstep(min(1.0, max(0.0, k)))


def gate_level(t, yr):
    return E.smoothstep(min(1.0, max(0.0, (wave_y(t) - (Y_OPEN + yr)) / GATE_IGN_M)))


def _pip(x, z, poly):
    inside, n = False, len(poly)
    for i in range(n):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % n]
        if (z0 > z) != (z1 > z) and x < x0 + (z - z0) * (x1 - x0) / (z1 - z0):
            inside = not inside
    return inside


def gate_cover(yr, step=0.006):
    """The largest share of the far M's area that a gate yr m behind the doorway covers, from T_ANSWER (the far M
    lit) until the camera passes the gate, with the frame. The camera is on the P axis until T_EXIT, so a far-M point q
    (relative to P) is behind the gate's point q / s, s = (-cam_y) / (y_gate - cam_y): covered if q / s is in the band
    (inside the M, outside its inset)."""
    out = [(x - P.x, z - P.z) for x, z in SB.m(SB.MARK)]
    inn = [(x - P.x, z - P.z) for x, z in RIM_INNER]
    xs, zs = [q[0] for q in out], [q[1] for q in out]
    pts = [(x * step, z * step) for x in range(int(min(xs) / step), int(max(xs) / step) + 1)
           for z in range(int(min(zs) / step), int(max(zs) / step) + 1) if _pip(x * step, z * step, out)]
    yg = Y_OPEN + yr
    worst = (0.0, None)
    for f in range(math.ceil(T_ANSWER * FPS), N + 1):
        t = f / FPS
        c = cam_y(t)
        if c >= yg - D_HIDE:
            break
        if t > T_EXIT:
            return None, f            # the camera leaves the P axis before passing this gate: not checked, not kept
        sc = -c / (yg - c)
        cov = sum(1 for (x, z) in pts if _pip(x / sc, z / sc, out) and not _pip(x / sc, z / sc, inn)) / len(pts)
        if cov > worst[0]:
            worst = (cov, f)
    return worst


def build():
    S = SB.build()
    SB.apply(S, dict(objs="pieces", thick=1.0, ground=False, world="#000000", sheets=None, face_emit=1.0, albedo=0.0,
                     cam=dict(loc=(0, -3, 0), tgt=(0, 0, 0), lens=30)))
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, N
    S["cam"].data.clip_end = 500.0
    # the landing M (the brand lock-up) stays at the origin with the type; one material, so its exit fade is one key
    S["mat_land"] = S["mat_mark"].copy()
    S["mat_land"].name = "M_Brand_Land"
    for o in S["pieces"].values():
        o.data.materials.clear()
        o.data.materials.append(S["mat_land"])
        o.scale = (1, 1, LAND_K)               # thin, so its sides cannot show from the 30 mm lock-up distance
        o.location.y = DEPTH / 2 * LAND_K      # front face stays on y = 0
    for o in S["type"]:
        o.scale = (1, 1, TYPE_K)
        o.location.y = 0.006 * TYPE_K          # sb_build.solid: extrude 0.006 each side, front face on y = 0
    # the opening M: copies of the pieces at Y_OPEN, one material each so each can arrive on its own clock
    S["open"] = {}
    for k, o in S["pieces"].items():
        c = o.copy()
        c.data = o.data.copy()
        c.name = f"Open_{k}"
        bl.link(c)
        m = S["mat_mark"].copy()
        m.name = f"M_Open_{k}"
        c.data.materials.clear()
        c.data.materials.append(m)
        c.scale = (1, 1, OPEN_K)    # curve local z is the depth axis (as sb_build.apply)
        S["open"][k] = c
    # the matte: black, with an M-shaped hole, just behind the opening face: while the face dissolves the tunnel shows
    # only through the M, the black around it stays black
    x0, z0 = SB.px(-1600, -1300)
    x1, z1 = SB.px(2300, 1900)
    rect = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
    S["matte"] = bl.curve_from_polys("Matte", [rect, SB.m(SB.MARK)], extrude=0.0, bevel=0.0)
    S["matte"].rotation_euler = (math.pi / 2, 0, 0)
    S["matte"].location = (0, Y_OPEN + MATTE_Y, 0)
    bl.assign(S["matte"], black_material("M_Matte"))
    S["rim"] = bl.curve_from_polys("Rim", [SB.m(SB.MARK), RIM_INNER], extrude=0.0, bevel=0.0)
    S["rim"].rotation_euler = (math.pi / 2, 0, 0)
    S["rim"].location = (0, Y_OPEN - RIM_DY, 0)
    rm = S["mat_mark"].copy()
    rm.name = "M_Rim"
    rm.node_tree.nodes["bsdf"].inputs["Emission Strength"].default_value = 1.0   # the face's level once arrived
    bl.assign(S["rim"], rm)
    S["land_rim"] = bl.curve_from_polys("LandRim", [SB.m(SB.MARK), LAND_RIM_INNER], extrude=0.0, bevel=0.0)
    S["land_rim"].rotation_euler = (math.pi / 2, 0, 0)
    S["land_rim"].location = (0, -RIM_DY, 0)            # 1 mm in front of the landing M's front face (y = 0)
    lr = S["mat_mark"].copy()
    lr.name = "M_LandRim"
    bl.assign(S["land_rim"], lr)
    S["gates"] = []
    for k, yr in enumerate(GATES_Y):
        g = bl.curve_from_polys(f"Gate_{k}", [SB.m(SB.MARK), RIM_INNER], extrude=0.0, bevel=0.0)
        g.rotation_euler = (math.pi / 2, 0, 0)
        g.location = (0, Y_OPEN + yr, 0)
        bl.assign(g, emit_material(f"M_Gate_{k}", tuple(B1.ramp_lin(pane_u(yr)))))
        S["gates"].append((yr, g))
    S["sheets2"], S["sheet_recs"], S["wave"], S["rings"] = make_sheets()
    return S


# ------------------------------------------------------------------ what is in frame (decides when the panes hide)
def panes_in_frame(loc, lens, recs):
    """Panes (all parallel to the picture) whose screen rectangle meets the frame and that are beyond FADE_NEAR."""
    hx, hz, n = 18.0 / lens, 7.5 / lens, 0
    for r in recs:
        d = r["y"] - loc.y
        if d <= FADE_NEAR:
            continue
        xs = [(q[0] - loc.x) / d for q in r["corners_xz"]]
        zs = [(q[1] - loc.z) / d for q in r["corners_xz"]]
        if max(xs) > -hx and min(xs) < hx and max(zs) > -hz and min(zs) < hz:
            n += 1
    return n


# ------------------------------------------------------------------ keys
def key_all(S):
    sc = bpy.context.scene
    cam = S["cam"]
    cam.rotation_mode = "QUATERNION"
    q = Vector((0, 1, 0)).to_track_quat("-Z", "Y")
    om = {k: o.active_material.node_tree.nodes["bsdf"] for k, o in S["open"].items()}
    lm = S["mat_land"].node_tree.nodes["bsdf"]
    lrm = S["land_rim"].active_material.node_tree.nodes["bsdf"]
    wv = S["wave"].outputs[0]
    tb = [m.node_tree.nodes["bsdf"] for m in (S["mat_micaf"], S["mat_studios"])]
    # the mark's faces are specular (0.35): anything lit behind the camera shows in them, so the panes are hidden as
    # soon as they have left the frame for good (render 1 hid them by position)
    cams = {f: camera(f / FPS) for f in range(1, N + 1)}
    npane = {f: panes_in_frame(cams[f][1], cams[f][2], S["sheet_recs"]) for f in cams}
    F_PANES_OFF = 1 + max(f for f in cams if npane[f] > 0)
    S["hide_at"] = {"panes": F_PANES_OFF}
    log = []
    for f in range(1, N + 1):
        t = f / FPS
        phase, loc, lens = camera(t)
        cam.location = loc
        cam.rotation_quaternion = q
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        cam.data.keyframe_insert("lens", frame=f)
        d_open = Y_OPEN - loc.y
        alpha = face_alpha(t)
        levels = {}
        for k, o in S["open"].items():
            (ox, oz), lv = arrive(k, t)
            o.location = (ox, Y_OPEN + DEPTH / 2 * OPEN_K, oz)
            o.keyframe_insert("location", frame=f)
            levels[k] = lv
            om[k].inputs["Emission Strength"].default_value = lv ** 2.2
            om[k].inputs["Alpha"].default_value = alpha
            om[k].inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
            om[k].inputs["Alpha"].keyframe_insert("default_value", frame=f)
            o.hide_render = d_open <= D_HIDE or lv <= 1e-4
            o.keyframe_insert("hide_render", frame=f)
        S["matte"].hide_render = d_open <= -MATTE_Y
        S["matte"].keyframe_insert("hide_render", frame=f)
        S["rim"].hide_render = t < T_DIS0 or d_open <= D_HIDE
        S["rim"].keyframe_insert("hide_render", frame=f)
        wv.default_value = wave_y(t)
        wv.keyframe_insert("default_value", frame=f)
        gl = {}
        for yr, g in S["gates"]:
            lv = gate_level(t, yr)
            gl[yr] = round(lv, 3)
            em = g.active_material.node_tree.nodes["em"]
            em.inputs["Strength"].default_value = lv ** 2.2
            em.inputs["Strength"].keyframe_insert("default_value", frame=f)
            g.hide_render = lv <= 1e-4 or loc.y >= Y_OPEN + yr - D_HIDE    # passed: hidden (specular faces ahead)
            g.keyframe_insert("hide_render", frame=f)
        for o in S["sheets2"]:
            o.hide_render = not (t >= T_DIS0 and f < F_PANES_OFF)
            o.keyframe_insert("hide_render", frame=f)
        rim_l, fill = answer(t)
        land_l = FACE_EXIT(t) * fill
        lm.inputs["Emission Strength"].default_value = land_l ** 2.2
        lm.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        for o in S["pieces"].values():
            o.hide_render = land_l <= 1e-4
            o.keyframe_insert("hide_render", frame=f)
        lrm.inputs["Emission Strength"].default_value = rim_l ** 2.2
        lrm.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        S["land_rim"].hide_render = rim_l <= 1e-4 or fill >= 0.999   # same colour as the full face: then hidden
        S["land_rim"].keyframe_insert("hide_render", frame=f)
        tl = TYPE(t)
        for b in tb:
            b.inputs["Emission Strength"].default_value = tl ** 2.2
            b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        for o in S["type"]:
            o.hide_render = tl <= 1e-4
            o.keyframe_insert("hide_render", frame=f)
        d_land = -loc.y
        log.append({"f": f, "t": round(t, 4), "phase": phase, "cam_y": round(loc.y, 5), "lens": round(lens, 3),
                    "speed_mps": round(v_of(t), 4), "d_open_face": round(d_open, 5), "d_land_face": round(d_land, 4),
                    "land_mark_frac_of_width": round(W_M * lens / (36.0 * d_land), 5), "face_alpha": round(alpha, 3),
                    "levels": {k: round(v, 3) for k, v in levels.items()},
                    "wave_y": round(wave_y(t), 3), "wave_rel_doorway": round(wave_y(t) - Y_OPEN, 3),
                    "panes_in_frame": npane[f] if t >= T_DIS0 else 0,
                    "far_rim": round(rim_l, 3), "far_fill": round(fill, 3), "gates": gl,
                    "land_level": round(land_l, 3), "type": round(tl, 3)})
    for a in bpy.data.actions:
        for fc in a.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    return log


def profile():
    rows = []
    for f in range(1, N + 1, 1):
        t = f / FPS
        ph, loc, lens = camera(t)
        d = Y_OPEN - loc.y
        whole = (d > 0 and SB.XMIN - loc.x > -0.6 * d and SB.XMAX - loc.x < 0.6 * d
                 and SB.px(0, SB.B_)[1] - loc.z > -0.25 * d and SB.px(0, SB.T_)[1] - loc.z < 0.25 * d)
        h_frac = (SB.px(0, SB.T_)[1] - SB.px(0, SB.B_)[1]) / (0.5 * d) if d > 0 else 0.0
        rows.append((f, ph, round(v_of(t), 3), round(loc.y, 3), round(d, 4), round(lens, 2),
                     round(W_M * lens / (36 * -loc.y), 4), round(face_alpha(t), 3), int(whole), round(h_frac, 3)))
    return rows


def main():
    a = bl.args_after_dashes()
    arg = lambda k: a[a.index(k) + 1]  # noqa: E731
    facts = {"Y_OPEN": Y_OPEN, "L_T": L_T, "Z_EXIT": Z_EXIT, "T_DIS0": T_DIS0, "T_DIS1": T_DIS1, "T_CROSS": T_CROSS,
             "T_EXIT": T_EXIT, "T_LAND": T_LAND, "LK30": LK30, "C_W": C_W, "Y_PANE_END": Y_PANE_END, "W_M": W_M,
             "far_frac_at": {f: round(far_frac(f / FPS), 4) for f in (1, 60, 80, 100, 120, 150, 168, 200, 240)}}
    if "--profile" in a:
        print("SF_FACTS", json.dumps(facts, default=str), flush=True)
        rows = profile()
        for i, r in enumerate(rows):
            if r[0] % 4 == 0 or r[1] != rows[max(0, i - 1)][1]:
                print("SF_ROW", *r, flush=True)
        gaps = [(f, *(round(g * 1000, 1) for g in piece_gaps(f / FPS))) for f in range(1, 26)]
        print("SF_GAPS", gaps, flush=True)
        print("SF_TIMES", {k: round(v, 3) for k, v in dict(T_DIS0=T_DIS0, T_DIS1=T_DIS1, T_CROSS=T_CROSS).items()},
              "L_T", round(L_T, 3), "tube end y", round(Y_OPEN + L_T, 3), flush=True)
        print("SF_LENS_SET", sorted({r[5] for r in rows}), flush=True)
        outer = SB.m(SB.MARK)
        inside = all(SB.XMIN < x < SB.XMAX and SB.px(0, SB.B_)[1] < z < SB.px(0, SB.T_)[1] for x, z in RIM_INNER)
        print("SF_RIM width m", round(RIM_W, 4), "inner points", len(RIM_INNER), "simple", poly_simple(RIM_INNER),
              "inside the M's box", inside, "outer simple", poly_simple(outer), flush=True)
        inside2 = all(SB.XMIN < x < SB.XMAX and SB.px(0, SB.B_)[1] < z < SB.px(0, SB.T_)[1] for x, z in LAND_RIM_INNER)
        print("SF_LAND_RIM width m", round(LAND_RIM_W, 4), "inner points", len(LAND_RIM_INNER), "simple",
              poly_simple(LAND_RIM_INNER), "inside the M's box", inside2, flush=True)
        for yr in GATES_Y:
            cov = gate_cover(yr)
            passes = next((f for f in range(1, N + 1) if cam_y(f / FPS) >= Y_OPEN + yr - D_HIDE), None)
            print("SF_GATE y_rel", yr, "colour u", round(pane_u(yr), 3), "lit f", round((T_W0 + yr / V_WAVE) * FPS, 1),
                  "camera passes f", passes, "max far-M cover (share, f)", cov, flush=True)
        fa = {f: round(face_alpha(f / FPS), 3) for f in range(56, 80, 2)}
        print("SF_WAVE V m/s", round(V_WAVE, 3), "leaves f", round(T_W0 * FPS, 1), "answers f",
              round(T_ANSWER * FPS, 1), "far M full f", round((T_ANSWER + ANS_FILL[1]) * FPS, 1),
              "last blade (y_rel", round(Y_PANE_END - Y_OPEN, 2), ") outlined by f",
              round((T_W0 + (Y_PANE_END - Y_OPEN + J_M + IGN_EDGE_M) / V_WAVE) * FPS, 1),
              "face alpha", fa, flush=True)
        win = [r[0] for r in rows if r[8] and r[7] <= 0.5]
        print("SF_WINDOW whole outline and face alpha <= 0.5:", len(win), "frames", win[:1], win[-1:], flush=True)
        print("SF_WHOLE_LAST", max((r[0] for r in rows if r[8]), default=None), flush=True)
        return
    out = (PROD / arg("--out")).resolve()
    out.mkdir(parents=True, exist_ok=True)
    S = build()
    sc = bpy.context.scene
    settings = B1.stage(sc, (W, H), int(arg("--samples")) if "--samples" in a else None)
    log = key_all(S)
    gaps = [{"f": f, "gap_red_bridge_mm": round(piece_gaps(f / FPS)[0] * 1000, 3),
             "gap_bridge_orange_mm": round(piece_gaps(f / FPS)[1] * 1000, 3)} for f in range(1, 27)]
    (out / "blocking_log.json").write_text(json.dumps({
        "director": ["Yes, employ the recently installed skills to build v04", "make it more animatic. introduce the wow factor. make it captivating. make it elegant and extraordinarily amazing"], "date": "4 Dec 2026", "render": 2, "fps": FPS, "frames": N, "res": [W, H], "P": list(P),
        "D0": D0, "facts": {k: (v if not isinstance(v, dict) else {kk: list(vv) if isinstance(vv, tuple) else vv
                                                                  for kk, vv in v.items()}) for k, v in facts.items()},
        "hide_at_frame": S["hide_at"], "rings": S["rings"], "sheets": S["sheet_recs"], "piece_gaps": gaps, "settings": settings, "frames_log": log}, indent=1,
        default=str))
    print("SF_HIDE", S["hide_at"], flush=True)
    print("SF_PANES", len(S["sheet_recs"]), "rings", sum(r["near"] == "ring" for r in S["sheet_recs"]), flush=True)
    for r in S["rings"]:
        print("SF_RING", json.dumps(r), flush=True)
    bl.save(str(out / "blocking_b4.blend"))
    trk = out / "tracks"
    fx, fe = math.floor(T_CROSS * FPS), math.floor(T_EXIT * FPS)
    for name, f0, f1, objs in (("readable+push", 1, fx, ["Cam", "Open_Bridge"]), ("tunnel", fx + 1, fe, ["Cam"]),
                               ("landing+lockup", fe + 1, N, ["Cam", "Bridge"])):
        bl.export_track(str(trk / f"cam_{name}.json"), objs, frames=range(f0, f1 + 1))
    if "--no-render" in a:
        return
    if "--range" in a:
        lo, hi = (int(x) for x in arg("--range").split("-"))
        frames, sub = list(range(lo, hi + 1)), "frames"
    elif "--frames" in a:
        frames, sub = [int(x) for x in arg("--frames").split(",")], "proof"
    elif "--every" in a:
        frames, sub = sorted(set(list(range(1, N + 1, int(arg("--every")))) + [N])), "proof"
    else:
        frames, sub = list(range(1, N + 1)), "frames"
    t0 = time.time()
    r = bl.render_frames(str(out / sub), frames=frames, settings=settings)
    print("SF_DONE", len(r["frames"]), "frames", round(time.time() - t0, 1), "s; median", r.get("median_s_per_frame"),
          flush=True)


if __name__ == "__main__":
    main()
