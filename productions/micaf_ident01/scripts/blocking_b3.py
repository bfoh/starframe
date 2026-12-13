"""MICAF STUDIOS ident 01, Direction B "The gradient opens": blocking motion test v03 (15 s, 360 f).

The Director, 4 Dec 2026, to "Build a B v03 that opens the window at mid size with a darker tunnel mouth?":
"Yes, build v03".

v02 (scripts/blocking_b2.py, stages/blocking/B_v02, render 2) fixed v01's stalls and sheet pops (MEASURED), but both of
its zero-context critics found that the central beat, the M turning into a window, does not read. Render 2 MEASURED: the
whole outline was in frame only until f76, where the face was still 0.66 opaque, and the tunnel showed the face's own
colours. Also CONFIRMED: the far M was a speck (2.9-3.5 % of the width) until f124, and the move stopped when the last
panes left (f176-185). v03 keeps v02's build, panes, palette and forward landing (D-B6 is open) and changes
(all PROPOSALS):

1. The window opens at mid size, while the camera is slow. The push eases to 0.7 m/s and holds it while the face
   dissolves, from 2.8 m to 2.15 m (the M 43 % -> 56 % of the picture height, about 1 s), and only then accelerates
   to 2.2 m/s through the open M. The whole outline stays in frame until about 1.25 m.
2. The inside differs from the face: the tunnel's mouth is dark. The wall is unlit for its first 3 m and its light
   rises to full by 5 m in (MOUTH), and the panes begin PANE_Y0 m in (their density rising over the next PANE_IN
   m). So the open M shows a dark hole, lit panes deeper in and the lit M at the end, not the face's colours with
   texture. NEW (proof 4, a dark inside on the black matte lost the outline): a window frame, a RIM_PX band of the
   face along the M's outline, stays lit while the rest dissolves (D-B7).
3. A visible target from the window on: one fixed 30 mm lens, no zoom. The landing camera is the lock-up camera's
   30 mm equivalent (2.89 m from the mark instead of 13.01 m at 135 mm: the same picture of the front plane), so the
   far M is only 11.3 m away when the window opens: 5.4 % of the width there, 6.7 % at the crossing, 12 % at the exit,
   26 % landed (v02: 2.9-3.5 % to f124). The landing M and the type are made thin (9 mm and 3 mm deep, v02 60 mm
   and 12 mm), so their sides cannot show at the shorter distance; the lock-up identity is measured to confirm it.
   No pane enters the corridor from the camera to the far M's outline, so nothing cuts into it.
4. No gap before the landing: the panes carry on past the tube's end, thinning, up to 0.5 m short of the landing
   camera, so they pass the camera while it decelerates; the M takes the speed over from them. The wall's end is
   nearly hard (WALL_DIM 0.1 m), since render 2's 3 m dim read as a fog-ellipse to its critic. MEASURED in the
   render: the last pane leaves the frame at f191, so the M is still alone for about 2 s (see the report).

    cd productions/micaf_ident01
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/blocking_b3.py -- \
        --out stages/blocking/B_v03 [--every 6 | --frames 1,96 | --range 90-110] [--no-render] [--profile]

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
T_ACC, T_R2, V_M = 3.3, 1.2, 2.2           # the window is open by 3.3 s; smoothstep up to 2.2 m/s by 4.5 s
T_EXIT = 7.0                               # no frame ray meets the wall any more; the camera starts to decelerate
T_LAND = 10.0                              # landed (min-jerk deceleration) on the lock-up's 30 mm equivalent
LK30_D = SB.LK["loc"][1] * -1 * LENS0 / SB.LK["lens"]   # 2.89 m: the same picture of the front plane as LK
LK30 = {"loc": (SB.LK["loc"][0], -LK30_D, SB.LK["loc"][2]), "lens": LENS0}
LAND_K, TYPE_K = 0.15, 0.25                # the landing M 9 mm deep (v02 60 mm), the type 3 mm (v02 12 mm)
R_X, R_Z = 1.25, 0.52                      # the tube's semi-axes (the frame's 2.4:1)
Z_EXIT = 1.0 / math.hypot(18.0 / LENS0 / R_X, 7.5 / LENS0 / R_Z)   # from the tube end, every frame ray leaves it
TUBE_Y0 = 0.10                             # the tube starts this far behind the opening face (the matte is at 0.07)
D_DIS0, D_DIS1 = 2.8, 2.15                 # the face dissolves between these distances (log-smoothstep), at 0.7 m/s:
                                           # the M 43 -> 56 % of the picture height (v02: 2.0 -> 0.6 m, accelerating)
D_HIDE = 0.0075
R_CORE = 0.12                              # no sheet comes nearer than this to the travel axis
FADE_NEAR, FADE_FAR = 0.12, 0.60           # sheets fade out between these view depths (m) (render 1: 0.15, 0.75)
SHEETS_N, SHEET_ALPHA = 120, 0.8          # proof 1: 0.5 read brown against the black exit (f144-170)
TUBE_E = 0.85                              # wall emission (sheets 1.0, so they read in front of it)
U_WALL = (0.50, 0.86)                      # the wall's ramp position at the entrance and at the end (render 1: 0.30,
                                           # a jump back to red after the face around P, 0.58)
PANE_U, PANE_SPREAD = (0.34, 0.86), 0.15   # panes: +-0.15 about the wall's position, within this range (render 1: 0.22)
WALL_DIM = 0.1                             # the wall's light falls to 0 over its last 0.1 m (v02 r2: 3 m, read as a
                                           # fog-ellipse; proof 2 of v03: 0.4 m, still a soft ellipse)
MOUTH = (3.0, 5.0)                         # ... is 0 for its first 3 m and rises to full by 5 m in (smoothstep). Through
                                           # the open M (f86) the wall shows from 1.5 m in (top, bottom) and 3.4 m (sides):
                                           # proofs 2-3 (full by 2.5 m, by 4 m) still filled the M with lit wall
PANE_Y0, PANE_IN = 2.0, 2.5                # panes begin 2.0 m in, their density rising over the next 2.5 m (proof
                                           # 1: 1.2 / 1.5 m filled the open M edge to edge, the dark mouth hidden)
PANE_END_GAP = 0.5                         # the last panes stop this far short of the landing camera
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


L_T = S_of(T_EXIT) - D0 + Z_EXIT                 # the tube's length: its walls leave the frame at T_EXIT
Y_PANE_END = -LK30_D - PANE_END_GAP              # the last panes (world y)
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


def tube_material(y0, y1):
    """Emission in the brand ramp by world Y: red (U_WALL[0]) at the entrance, orange (U_WALL[1]) at the end."""
    mat = bpy.data.materials.new("M_Tube")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = y0, y1
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = U_WALL
    ramp = ramp_node(nt, SB.RAMP)
    em = nt.nodes.new("ShaderNodeEmission")
    dim = nt.nodes.new("ShaderNodeMapRange")         # TUBE_E, falling to 0 over the last WALL_DIM m (smoothstep)
    dim.interpolation_type = "SMOOTHSTEP"
    dim.inputs["From Min"].default_value, dim.inputs["From Max"].default_value = y1 - WALL_DIM, y1
    dim.inputs["To Min"].default_value, dim.inputs["To Max"].default_value = TUBE_E, 0.0
    mouth = nt.nodes.new("ShaderNodeMapRange")       # x 0 until MOUTH[0] m in, rising to 1 by MOUTH[1] m (smoothstep)
    mouth.interpolation_type = "SMOOTHSTEP"
    mouth.inputs["From Min"].default_value, mouth.inputs["From Max"].default_value = y0 + MOUTH[0], y0 + MOUTH[1]
    mouth.inputs["To Min"].default_value, mouth.inputs["To Max"].default_value = 0.0, 1.0
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(tc.outputs["Object"], sep.inputs[0])
    L(sep.outputs["Y"], mr.inputs["Value"])
    L(sep.outputs["Y"], dim.inputs["Value"])
    L(sep.outputs["Y"], mouth.inputs["Value"])
    L(dim.outputs["Result"], mul.inputs[0])
    L(mouth.outputs["Result"], mul.inputs[1])
    L(mul.outputs[0], em.inputs["Strength"])
    L(mr.outputs["Result"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], em.inputs["Color"])
    L(em.outputs[0], out.inputs["Surface"])
    return mat


def sheet_material(name, lin, alpha):
    """Emission at strength 1 (the brand colour exactly, Standard view), mixed with transparency; the mix fades to
    fully transparent as the sheet comes within FADE_FAR -> FADE_NEAR of the lens (view Z depth), so no sheet can
    cross the lens in one frame (v01 f138, f151)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*lin, 1)
    em.inputs["Strength"].default_value = 1.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    cd = nt.nodes.new("ShaderNodeCameraData")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = FADE_NEAR, FADE_FAR
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = alpha
    mx = nt.nodes.new("ShaderNodeMixShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(cd.outputs["View Z Depth"], mr.inputs["Value"])
    L(mr.outputs["Result"], mul.inputs[0])
    L(mul.outputs[0], mx.inputs["Fac"])
    L(tr.outputs[0], mx.inputs[1])
    L(em.outputs[0], mx.inputs[2])
    L(mx.outputs[0], out.inputs["Surface"])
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
def make_tube(y0, y1, segs=96):
    bm = bmesh.new()
    rings = []
    for y in (y0, y1):
        rings.append([bm.verts.new((P.x + R_X * math.cos(2 * math.pi * i / segs), y,
                                    P.z + R_Z * math.sin(2 * math.pi * i / segs))) for i in range(segs)])
    for i in range(segs):
        j = (i + 1) % segs
        bm.faces.new((rings[0][i], rings[0][j], rings[1][j], rings[1][i]))
    me = bpy.data.meshes.new("Tube")
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new("Tube", me))
    bl.assign(o, tube_material(y0, y1))
    return o


BUCKETS = [0.34, 0.44, 0.52, 0.60, 0.70, 0.82]   # ramp positions: #E62226 ... #FE8F40


def u_wall(yr):
    return U_WALL[0] + (U_WALL[1] - U_WALL[0]) * min(1.0, (yr - TUBE_Y0) / (L_T - TUBE_Y0))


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


def make_sheets(seed=23):
    """Broad translucent panes at the M's 45 deg. They begin PANE_Y0 m inside the dark mouth (density rising over
    PANE_IN m), run past the tube's end and stop PANE_END_GAP m short of the landing camera, thinning from the tube's
    end, so they pass the camera while it decelerates. None within R_CORE of the travel axis, and none in the
    corridor to the far M's outline."""
    rnd = random.Random(seed)
    bms = [bmesh.new() for _ in BUCKETS]
    y_a, y_b = PANE_Y0, Y_PANE_END - Y_OPEN
    y_thin = L_T            # proof 1: thinning from 1 m before the end left 5 panes past it, all out of frame by f188
    recs, tries = [], 0
    while len(recs) < SHEETS_N and tries < 200000:
        tries += 1
        yr = rnd.uniform(y_a, y_b)
        keep = E.smoothstep((yr - PANE_Y0) / PANE_IN)
        if yr > y_thin:
            keep *= 1.0 - 0.7 * (yr - y_thin) / (y_b - y_thin)
        if rnd.random() > keep:
            continue
        th = rnd.uniform(0, 2 * math.pi)
        rr = (0.88 if yr < L_T else 1.0) * math.sqrt(rnd.random())
        x, z = rr * R_X * math.cos(th), rr * R_Z * math.sin(th)
        ang = math.radians(45 + rnd.uniform(-5, 5))
        w = math.exp(rnd.uniform(math.log(0.18), math.log(0.50)))
        ln = rnd.uniform(0.5, 1.4)
        ux, uz = math.cos(ang), math.sin(ang)
        vx, vz = -uz, ux
        dist = min(_rect_dist(x - k * _LKREL[0], z - k * _LKREL[1], ux, uz, ln / 2, w / 2)   # to the lens path: the
                   for k in (0.0, 0.25, 0.5, 0.75, 1.0))                                         # P axis -> LK30 axis
        if dist < R_CORE or rect_hits_box(x, z, ux, uz, ln / 2, w / 2, corridor(Y_OPEN + yr)):
            continue
        us = min(PANE_U[1], max(PANE_U[0], u_wall(yr) + rnd.choice((-PANE_SPREAD, PANE_SPREAD)) + rnd.gauss(0, 0.04)))
        bi = min(range(len(BUCKETS)), key=lambda i: abs(BUCKETS[i] - us))
        c = Vector((P.x + x, Y_OPEN + yr, P.z + z))
        u, v = Vector((ux, 0, uz)), Vector((vx, 0, vz))
        bm = bms[bi]
        vs_co = [c + u * su * ln / 2 + v * sv * w / 2 for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        vs = [bm.verts.new(q) for q in vs_co]
        bm.faces.new(vs)
        recs.append({"y_rel": round(yr, 3), "r_axis_min": round(dist, 3), "w": round(w, 3), "len": round(ln, 3),
                     "bucket": bi, "y": round(c.y, 4), "corners_xz": [[round(q.x, 4), round(q.z, 4)] for q in vs_co]})
    objs = []
    for bi, u in enumerate(BUCKETS):
        me = bpy.data.meshes.new(f"Sheet_{bi}")
        bms[bi].to_mesh(me)
        bms[bi].free()
        o = bl.link(bpy.data.objects.new(f"Sheet_{bi}", me))
        bl.assign(o, sheet_material(f"M_Sheet_{bi}", tuple(B1.ramp_lin(u)), SHEET_ALPHA))
        objs.append(o)
    return objs, recs


def inset_poly(poly, w, arc_n=6):
    """Inward offset (erosion) of a simple polygon by w: convex corners mitred, reflex corners (the tips of the M's two
    cuts, about 10 and 14 deg) rounded with an arc of radius w about the tip, as an erosion is. A miter there would
    reach about 0.29 m across the material (rim check, 4 Dec 2026). The M's narrowest band (the Bridge, 110 px) is far
    wider than 2 x RIM_PX, so no band collapses."""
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
        else:                                               # reflex: arc about the tip, from na to nb through the inside
            a0, a1 = math.atan2(na[1], na[0]), math.atan2(nb[1], nb[0])
            da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
            for k in range(arc_n + 1):
                a = a0 + da * k / arc_n
                out.append((px_ + w * math.cos(a), pz_ + w * math.sin(a)))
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
    S["tube"] = make_tube(Y_OPEN + TUBE_Y0, Y_OPEN + L_T)
    S["sheets2"], S["sheet_recs"] = make_sheets()
    return S


# ------------------------------------------------------------------ what is in frame (decides when tube and panes hide)
def wall_hit_y(loc, lens, n=48):
    """Nearest world y at which a ray through the frame's border meets the tube's wall before its end (None: no
    wall in frame). The camera is inside the (convex) ellipse, so the border rays are the last to leave it."""
    best = None
    ox, oz = loc.x - P.x, loc.z - P.z
    for k in range(n):
        a = 2 * math.pi * k / n
        m = max(abs(math.cos(a)), abs(math.sin(a)))
        dx, dz = math.cos(a) / m * 18.0 / lens, math.sin(a) / m * 7.5 / lens
        A = (dx / R_X) ** 2 + (dz / R_Z) ** 2
        B = 2 * (ox * dx / R_X ** 2 + oz * dz / R_Z ** 2)
        C = (ox / R_X) ** 2 + (oz / R_Z) ** 2 - 1
        disc = B * B - 4 * A * C
        if disc < 0:
            continue
        tt = (-B + math.sqrt(disc)) / (2 * A)
        y = loc.y + tt
        if tt > 0 and Y_OPEN + TUBE_Y0 < y < Y_OPEN + L_T:
            best = y if best is None else min(best, y)
    return best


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
    tb = [m.node_tree.nodes["bsdf"] for m in (S["mat_micaf"], S["mat_studios"])]
    # the mark's faces are specular (0.35): anything lit behind the camera shows in them, so the tube and the panes
    # are hidden as soon as they have left the frame for good (render 1 hid them by position)
    cams = {f: camera(f / FPS) for f in range(1, N + 1)}
    wall = {f: wall_hit_y(cams[f][1], cams[f][2]) for f in cams}
    npane = {f: panes_in_frame(cams[f][1], cams[f][2], S["sheet_recs"]) for f in cams}
    f_exit = math.ceil(T_EXIT * FPS)
    F_TUBE_OFF = next(f for f in range(f_exit, N + 2) if all(wall.get(g) is None for g in range(f, N + 1)))
    F_PANES_OFF = 1 + max(f for f in cams if npane[f] > 0)
    S["hide_at"] = {"tube": F_TUBE_OFF, "panes": F_PANES_OFF}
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
        inside = t >= T_DIS0 and f < F_TUBE_OFF
        S["tube"].hide_render = not inside
        S["tube"].keyframe_insert("hide_render", frame=f)
        for o in S["sheets2"]:
            o.hide_render = not (t >= T_DIS0 and f < F_PANES_OFF)
            o.keyframe_insert("hide_render", frame=f)
        land_l = FACE_EXIT(t) if t >= T_DIS0 else 0.0
        lm.inputs["Emission Strength"].default_value = land_l ** 2.2
        lm.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
        for o in S["pieces"].values():
            o.hide_render = land_l <= 1e-4
            o.keyframe_insert("hide_render", frame=f)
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
                    "levels": {k: round(v, 3) for k, v in levels.items()}, "inside": inside,
                    "wall_in_frame_from_y": None if wall[f] is None else round(wall[f], 3),
                    "panes_in_frame": npane[f] if t >= T_DIS0 else 0,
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
        "director": "Yes, build v03 (4 Dec 2026)", "fps": FPS, "frames": N, "res": [W, H], "P": list(P),
        "D0": D0, "facts": {k: (v if not isinstance(v, dict) else {kk: list(vv) if isinstance(vv, tuple) else vv
                                                                  for kk, vv in v.items()}) for k, v in facts.items()},
        "hide_at_frame": S["hide_at"], "sheets": S["sheet_recs"], "piece_gaps": gaps, "settings": settings, "frames_log": log}, indent=1,
        default=str))
    print("SF_HIDE", S["hide_at"], flush=True)
    bl.save(str(out / "blocking_b3.blend"))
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
