"""MICAF STUDIOS ident 01, Direction B "The gradient opens": blocking motion test v02 (15 s, 360 f).

The Director, 4 Dec 2026, to "Build a B v02 that fixes the stalls and the sheet pops?": "Yes, build B v02".

v01 (scripts/blocking_b.py, stages/blocking/B_v01) was checked against its zero-context critic. CONFIRMED there:
two flat fields where the dive visibly stalls (f86-93, f152-164), one-frame sheet pops (f138, f151), black slivers in
the tunnel, sheet colours outside the mark's ramp, and an assembly that reads as a fade. v02 (all PROPOSALS):

1. Stall 1 (the push): v01's camera braked into the face (an exponential on the distance to the face: the absolute
   speed peaked at 2.6 s and fell to ~0 at the crossing). v02 keeps a slow, accelerating start but then holds its
   speed, so it goes through the face at 1.8 m/s and on into the tunnel without slowing. The face dissolves while the
   M's edges are still in frame, behind a black matte with an M-shaped hole: the M turns into a window onto the
   tunnel, never into a flat field. (The opening M is 9 mm deep and the matte 1.1 cm behind its face: at 6 cm and
   7 cm, proof 1 showed the matte's black through the dissolving face near the cuts, by parallax.)
2. Stall 2 (the join): v01 dived in and then pulled back out, and a reversal needs a featureless moment (a stall) or
   reads as a bounce (INFERRED from v01). v02 never reverses: the tunnel leads to the M itself, a small M at its far
   end (on the same axis, so the dive aims at the same red-to-orange point on both). The camera leaves the tunnel and
   lands on that M; there is no hidden join. This changes B's ending (v01: a pull-back) and is the Director's call.
   The landing is set by the far M's screen size (log, from the dolly's own rate, peak within 0.46 s, then (1-u)^2
   to rest at 10.4 s); the lens follows from it (30 -> 135 mm). It starts 0.8 s before the walls leave the frame:
   proof 1 started it as they left and showed ~8 frames of a 20 px M on black growing under 1 px per frame.
3. Pops: every sheet fades out by its distance to the lens (Camera Data, view depth 0.75 -> 0.15 m), and no sheet
   crosses a 0.12 m core around the travel axis.
4. Slivers: the tunnel is lined by an elliptical tube (the frame's 2.4:1) whose wall carries the brand ramp along its
   length, red at the entrance to orange at the exit, so no black shows at the edges.
5. Palette: sheets and wall use only the mark's own ramp (#E62226 -> #FE8F40), at emission <= 1, so nothing clips to
   cream (v01: WARM[:6], #8E0F1A -> #FFB35C, strength up to 2.1).
6. Sheets: broader (0.18-0.50 m by 0.5-1.4 m, v01 0.06-0.32 by 1.0-3.2), so they read as panes, not streaks;
   alpha 0.8 (proof 1 at 0.5: the panes in front of the black exit read brown).
7. Assembly: 0.30 m slides (v01 0.08 m, about 9 px), each piece lit within 15 % of its slide, so it travels lit.

Render 2 (after render 1's zero-context critic, review/critic_1.md; each point CONFIRMED by measurement first):
8. Window: the face dissolves from 2.0 m to 0.6 m (render 1: 0.75 -> 0.12 m, which began after the M's edges had
   left the frame, so the M never read as a window). At 1.9 m the whole M is still in frame.
9. Colour: the wall starts at ramp 0.50 (render 1: 0.30, a jump back to red after the face's 0.58), the panes spread
   +-0.15 about it within 0.34-0.86 (render 1: +-0.22).
10. The far M grows from the crossing on: the lens starts lengthening 0.4 s after the crossing (render 1: at 6.6 s),
    the far M's screen size following the same rate curve to the lock-up (rate continuous with the dolly's at the
    start, peak, then (1-u)^1.6, render 1 ^2). Render 1: the far M grew 2.9 -> 3.3 % of the width over f92-124.
11. Exit: the wall's light falls to 0 over its last WALL_DIM m, so its end ring is dark when it leaves the frame
    (render 1: a bright elliptical iris to black in ~13 frames, then a brake at f172). Panes run to the tube's end.
12. Landing at 10.0 s (render 1: 10.4 s); type 9.7 -> 11.2 s, hold to 14.2 s.
13. Assembly: 0.55 m slides, ease-out quad, full level at 8 % of each slide (render 1: the lit travel was ~5 % of
    the width, and the orange pillar barely moved).
14. Pane fade 0.60 -> 0.12 m view depth (render 1: 0.75 -> 0.15), so the nearest panes carry more of the speed.

    cd productions/micaf_ident01
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/blocking_b2.py -- \
        --out stages/blocking/B_v02 [--every 6 | --frames 1,96 | --range 90-110] [--no-render] [--profile]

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
T_PUSH, T_RAMP, V_C = 1.2, 1.8, 1.8        # still until 1.2 s; min-jerk ramp to 1.8 m/s by 3.0 s
T_VM, V_M = 5.6, 2.6                       # then on up to 2.6 m/s by 5.6 s (smoothstep: "rushing")
T_EXIT = 7.4                               # the camera is far enough down the tube that no frame ray hits the wall
                                           # (with the lens it has then), and starts to decelerate
ZOOM_AFTER = 0.4                           # the lens starts lengthening this long after the crossing (render 2;
                                           # render 1 started at T_EXIT - 0.8 and the far M barely grew in the tunnel)
T_LAND = 10.0                              # landed on the lock-up (render 1: 10.4)
ZOOM_A, ZOOM_B = 2.0, 1.6                  # the zoom's rate ~ u^A (1-u)^B: at rest at both ends, peak at A/(A+B) of
                                           # its span (here about T_EXIT); the lens never shortens
R_X, R_Z = 1.25, 0.52                      # the tube's semi-axes (the frame's 2.4:1)
Z_EXIT = 1.0 / math.hypot(18.0 / LENS0 / R_X, 7.5 / LENS0 / R_Z)   # from the tube end, every frame ray leaves it
TUBE_Y0 = 0.10                             # the tube starts this far behind the opening face (the matte is at 0.07)
D_DIS0, D_DIS1 = 2.0, 0.6                  # the face dissolves between these distances to it (log-smoothstep); at
                                           # 2.0 m the whole M is in frame (render 1: 0.75 m, after its edges had left;
                                           # proof r2a, 1.9 -> 0.25 m: the face and the tunnel share the ramp, so the
                                           # panes only showed through after f83, when the outline was leaving)
D_HIDE = 0.0075
R_CORE = 0.12                              # no sheet comes nearer than this to the travel axis
FADE_NEAR, FADE_FAR = 0.12, 0.60           # sheets fade out between these view depths (m) (render 1: 0.15, 0.75)
SHEETS_N, SHEET_ALPHA = 170, 0.8          # proof 1: 0.5 read brown against the black exit (f144-170)
TUBE_E = 0.85                              # wall emission (sheets 1.0, so they read in front of it)
U_WALL = (0.50, 0.86)                      # the wall's ramp position at the entrance and at the end (render 1: 0.30,
                                           # a jump back to red after the face around P, 0.58)
PANE_U, PANE_SPREAD = (0.34, 0.86), 0.15   # panes: +-0.15 about the wall's position, within this range (render 1: 0.22)
WALL_DIM = 3.0                             # the wall's light falls to 0 over its last 3 m (render 1: lit to the end)

DT = 1.0 / (FPS * 40)


def v_of(t):
    if t < T_PUSH:
        return 0.0
    if t < T_PUSH + T_RAMP:
        return V_C * E.min_jerk((t - T_PUSH) / T_RAMP)
    if t < T_EXIT:
        return V_C + (V_M - V_C) * E.smoothstep((t - T_PUSH - T_RAMP) / (T_VM - T_PUSH - T_RAMP))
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


Y_OPEN = -LK_D + D0 - S_of(T_LAND)          # the opening M's front face (the landing M's front face is y = 0)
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
T_L0 = T_CROSS + ZOOM_AFTER

# the zoom: lens = LENS0 * (135/LENS0)^Z(u), u from T_L0 to T_LAND, Z the normalised integral of u^A (1-u)^B. The far
# M's screen size s = W_M * lens / (36 * distance) then grows by the dolly's rate (v / distance) plus the zoom's rate,
# so it grows through the tunnel, fastest about the exit, and comes to rest with the camera (render 1: lens fixed until
# 6.6 s, the far M grew 2.9 -> 3.3 % of the width over f92-124, then fast and a long creep after the exit).
def _zoom_table(n=4000):
    us = [i / n for i in range(n + 1)]
    r = [u ** ZOOM_A * (1 - u) ** ZOOM_B for u in us]
    e, acc = [0.0], 0.0
    for a, b in zip(r, r[1:]):
        acc += 0.5 * (a + b) / n
        e.append(acc)
    return [x / e[-1] for x in e]


ZH = _zoom_table()


def zoom_e(u):
    u = min(1.0, max(0.0, u))
    i = min(len(ZH) - 2, int(u * (len(ZH) - 1)))
    k = u * (len(ZH) - 1) - i
    return ZH[i] + (ZH[i + 1] - ZH[i]) * k


def camera(t):
    """-> (phase, loc, lens). The camera always looks along +Y (frontal, never rotates). From T_L0 the lens follows
    the far M's planned screen size; the camera leaves the P axis for the lock-up's only after the tube (T_EXIT), so
    inside the tube no pane comes nearer than R_CORE to its axis."""
    if t >= T_LAND:
        return "lockup", Vector(LK["loc"]), LK["lens"]
    y = cam_y(t)
    lens = LENS0
    if t > T_L0:
        lens = LENS0 * (LK["lens"] / LENS0) ** zoom_e((t - T_L0) / (T_LAND - T_L0))
    w = E.smoothstep((t - T_EXIT) / (T_LAND - T_EXIT)) if t > T_EXIT else 0.0
    xz = Vector((P.x, P.z)).lerp(Vector((LK["loc"][0], LK["loc"][2])), w)
    phase = ("readable" if t < T_PUSH else "push" if t < T_CROSS else "tunnel" if t < T_EXIT else "landing")
    return phase, Vector((xz.x, y, xz.y)), lens


L_T = S_of(T_EXIT) - D0 + Z_EXIT * camera(T_EXIT)[2] / LENS0   # the tube's length: its walls leave the frame at T_EXIT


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
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(tc.outputs["Object"], sep.inputs[0])
    L(sep.outputs["Y"], mr.inputs["Value"])
    L(sep.outputs["Y"], dim.inputs["Value"])
    L(dim.outputs["Result"], em.inputs["Strength"])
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
    return U_WALL[0] + (U_WALL[1] - U_WALL[0]) * (yr - TUBE_Y0) / (L_T - TUBE_Y0)


def make_sheets(seed=23):
    """Broad translucent panes at the M's 45 deg, inside the tube, none within R_CORE of the axis; even density for
    the first half of their depth, then thinning to none at the tube's (dark) end, so the far end opens gradually onto
    the M and the last panes pass as the wall's light goes."""
    rnd = random.Random(seed)
    bms = [bmesh.new() for _ in BUCKETS]
    y_a, y_b = 0.25, L_T - 0.3
    y_thin = y_a + 0.50 * (y_b - y_a)
    recs, tries = [], 0
    while len(recs) < SHEETS_N and tries < 50000:
        tries += 1
        yr = rnd.uniform(y_a, y_b)
        if yr > y_thin and rnd.random() > (1.0 - (yr - y_thin) / (y_b - y_thin)) ** 1.5:
            continue
        th = rnd.uniform(0, 2 * math.pi)
        rr = 0.88 * math.sqrt(rnd.random())
        x, z = rr * R_X * math.cos(th), rr * R_Z * math.sin(th)
        ang = math.radians(45 + rnd.uniform(-5, 5))
        w = math.exp(rnd.uniform(math.log(0.18), math.log(0.50)))
        ln = rnd.uniform(0.5, 1.4)
        ux, uz = math.cos(ang), math.sin(ang)
        vx, vz = -uz, ux
        qx = abs(x * ux + z * uz) - ln / 2
        qz = abs(x * vx + z * vz) - w / 2
        dist = math.hypot(max(qx, 0.0), max(qz, 0.0)) if (qx > 0 or qz > 0) else -1.0
        if dist < R_CORE:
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
        rows.append((f, ph, round(v_of(t), 3), round(loc.y, 3), round(Y_OPEN - loc.y, 4), round(lens, 2),
                     round(W_M * lens / (36 * -loc.y), 4), round(face_alpha(t), 3)))
    return rows


def main():
    a = bl.args_after_dashes()
    arg = lambda k: a[a.index(k) + 1]  # noqa: E731
    facts = {"Y_OPEN": Y_OPEN, "L_T": L_T, "Z_EXIT": Z_EXIT, "T_DIS0": T_DIS0, "T_DIS1": T_DIS1, "T_CROSS": T_CROSS,
             "T_EXIT": T_EXIT, "T_L0": T_L0, "T_LAND": T_LAND, "ZOOM_A": ZOOM_A, "ZOOM_B": ZOOM_B, "W_M": W_M, "LK": LK}
    if "--profile" in a:
        print("SF_FACTS", json.dumps(facts, default=str), flush=True)
        rows = profile()
        for i, r in enumerate(rows):
            if r[0] % 4 == 0 or r[1] != rows[max(0, i - 1)][1]:
                print("SF_ROW", *r, flush=True)
        gaps = [(f, *(round(g * 1000, 1) for g in piece_gaps(f / FPS))) for f in range(1, 26)]
        print("SF_GAPS", gaps, flush=True)
        lens = [r[5] for r in rows]
        drops = [rows[i][0] for i in range(1, len(rows)) if lens[i] < lens[i - 1] - 1e-6]
        print("SF_LENS_DROPS", drops[:20], flush=True)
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
        "director": "Yes, build B v02 (4 Dec 2026)", "fps": FPS, "frames": N, "res": [W, H], "P": list(P),
        "D0": D0, "facts": {k: (v if not isinstance(v, dict) else {kk: list(vv) if isinstance(vv, tuple) else vv
                                                                  for kk, vv in v.items()}) for k, v in facts.items()},
        "hide_at_frame": S["hide_at"], "sheets": S["sheet_recs"], "piece_gaps": gaps, "settings": settings, "frames_log": log}, indent=1,
        default=str))
    print("SF_HIDE", S["hide_at"], flush=True)
    bl.save(str(out / "blocking_b2.blend"))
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
