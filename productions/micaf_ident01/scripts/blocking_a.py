"""MICAF ident 01, Direction A theatrical BLOCKING (360 f @ 24, 320x180, Cycles CPU, headless).

    export SF_GATES=productions/micaf_ident01/gates.json
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python blocking_a.py -- \
        --out stages/blocking/v10 [--frames every4|all|1,25,49] [--no-render]
    diagnostics only: SF_PLAN_SET='{"COMB_T0": 105}' sets plan values; SF_RENDER_SET='{"samples": 64, "denoise": false}'

v10 (3 Dec 2026): the Director, with v09's f103 attached: "i want the 'M" or this image attached to seamlessly
transition into the strands of evenly spaced vertical or diagonal strands of colored lights wihch also seamlessly
transitions into the next frames" (stages/blocking/v10/V10_DESIGN.md). V36 the comb (comb_material, comb_meshes;
micaf_plan v10 block): from f104 the M's face (CombFace, a copy of the M's own solid with the M's surface, so the swap
is invisible: diag/swap_one) narrows band by band, from the gold strand outward, into evenly spaced strands at the
keystone's 54.97 deg; the gold one (k 0, the Bridge's centre line) lights first and runs edge to edge; the rest grow
past the M's outline (CombOuter: the plane minus the M's outline, plus its cuts) into a full wall, coloured by the
brand gradient across x; the wall gathers to the gold strand (|k| > G go out, f176-194), which swells into the cut so
f198 meets shot B's first frame. Camera A keeps v09's path to f103, then a quartic speed profile to the distance at
which the gold strand lands on shot B's line (cam_a_lambda_v10). The strand tunnel (STRAND_ON), the last bar and the
turn are off. The strand act f104-198 renders at 64 samples without the denoiser (COMB_CLEAN; diag/nodenoise).
v09 is stages/blocking/v09/blocking_a_v09.py; with COMB_ON False and STRAND_ON True the plan builds v09.
v11 (3 Dec 2026, V37 the roll; the Director's answers to D-39..D-45, notes/DIRECTOR_NOTES.md; micaf_plan v11 block):
render 5's f1-160 unchanged; every key after f160 moves B_SHIFT (48) frames later, shot B included (f247-408). The
comb's lookups turn about COMB_ROLL_PIVOT (the gold strand's point nearest camera A's aim) by -alpha(f), so the whole
wall rolls rigidly on screen from 54.97 deg to vertical and back (COMB_ROLL); its colour is an even hue ramp fixed in
world x (D-41, COMB_WALL_RAMP); below G 2 both sides of the gather share one threshold (the f191 lone strand); camera
A eases from render 5's push at f160 into a constant creep (cam_a_lambda_v11). Shot B's literal frames use B_SHIFT.

v09 (2 Dec 2026): the Director: "i need you to work on the busting forth of the color bars. streamline it, let it look
clean and more professional" (stages/blocking/v09/V09_DESIGN.md). V35 in strand_emanate (micaf_plan.STRAND_BURST_EDGE,
STRAND_BURST_SWEEP): each strand's burst starts where its ray leaves the M's outline (per-strand k in UV map "ks"; the
emanate window's near/far), runs out past the frame's edge, is coloured by its angle, is born by a front sweeping both
ways from the gold first strand, at one weight and at the brand colours' exposure (thinning, a crowding gain and a
level, handed back as the faces clear). The lines themselves are unchanged. V33 the rims go out with the faces (plan
value). v08 is stages/blocking/v08/blocking_a_v08.py; with STRAND_BURST_EDGE and STRAND_BURST_SWEEP unset this script
builds v08's burst.

v08 (2 Dec 2026): the Director: "Yes, build v08" (V28 first, then V29-V31 of the v07 report; stages/blocking/v08/
V08_DESIGN.md). V28 the faces clear over f131-143 and dim f135-144, and the depth beyond the mark's plane opens
f128-142 with them, so the faces leave over ten frames, not two (plan values only). V29 every wall strand lit when
the push starts is scheduled (STRAND_GATHER_ALL), front-loaded over f185-194 (STRAND_GATHER_SHAPE), never later than
the push's cut. V30 the end spark flares and fades, V31 the letters go out in the reverse of their arrival (plan
values only). v07 is stages/blocking/v07/blocking_a_v07.py.

v07 (2 Dec 2026): the Director: "Yes, build v07" (V23 first, then V24-V27 of the v06 report; stages/blocking/v07/
V07_DESIGN.md). V23 the bundle's turn starts at f143 along one monotone path (micaf_plan.strand_turn), overlapping the
dissolve, and a faint brightness pulse fixed in the world runs along every strand f130-168 (add_pulse), so the
pass-through never stops (v06: mean |dY| 1.4 at f146). V24 the roll starts at f167, while the turn eases out. V25 the 8
strands nearest the gold strand go out one a frame (f189-196) and the lone strand slides 6 px into its join,
accelerating. V26 the exit hairline is a segment that appears inside the closing V's remnant and runs into T1, and the
pieces' specular goes to 0 after their exit (the denoiser's green, VERIFIED by diag/tint_test3). V27 the seal's rim at
1.2, going out as the cut fills. v06 is stages/blocking/v06/blocking_a_v06.py.

v06 (1 Dec 2026): the Director: "Yes, build v06", then "let the strands emanate from the M" (stages/blocking/v06/
V06_DESIGN.md). V22 strand_emanate(): every strand leaves the M's face at its own point, in the face's colour there,
and runs toward the lens (cone strands, apex at the camera, so 1.0-2.2 px on screen from root to lens); the bundle's
axis is camera A's travel, so its vanishing point stays on the cut's centroid; groups leave the face outward from the
cut f108-132, the first strand from T1 in a deeper gold (V19); the lines beyond the plane show as the faces clear
(Transparent mix, f137-146) and fade (f141-146, V16); a quarter spin about the axis f148-168 maps the face below the cut
onto the wall, sorted red -> orange. V20 the rims at 1.0 (Fog Glow had filled the window). V21 the last strand is a thin
edge-to-edge strip (BridgeStrand in shot B, LastBar its homothety in shot A, widening with the push). V14 the exit
spark at 3x radius f347-354. V15 the glint's peak 6 (diag/glint_test). V17 camera B lands f247. v05 is
stages/blocking/v05/blocking_a_v05.py.

v05 (1 Dec 2026): V8-a, V9-V12 of the v04 report (stages/blocking/v05/V05_DESIGN.md). The Director: "Yes, build v05".
V8-a no shred: the faces stay whole and lit until the camera crosses the mark's plane, so the bar field is seen only
through the cut, and the cut's interior clears as an iris from its centroid outward; V9 the type builds faster (STUDIOS
with MICAF's 2nd letter, 0.25 s a letter), so the exit starts at f330 and each exit event has >= 4 frames, ending on a
spark at strength 40 alone for 3 frames; V10 the last bars go out 3 f earlier, so the gold bar is alone f177-180; V11
the glint's head starts 5 cm inside the face with its tail growing behind it, and fades in; V12 deeper near reds.
v04 is stages/blocking/v04/blocking_a_v04.py.

v04 (1 Dec 2026): V1-V7 of the v03 report, V1-a for the entry (stages/blocking/v04/V04_DESIGN.md). The Director: "Yes,
build v04". V1-a the cut's light moves to a screen-constant rim and its interior clears, so the camera enters a lit
window onto the bar field; V2 narrower bars, a saturated gold instead of white-gold, light bars fade through orange, the
12 most visible go out one a frame nearest first; V3 the cut lights after the keystone's seal, rim first; V4 the lower
cut goes first, the upper closes into its hairline, back into T1, last spark, 9 f of black; V5 camera B leaves the cut
moving, the Bridge of light has a glowing rim; V6 the faces fill (and leave) by a sweep, and the cut's glow is lowered
after the ignition; V7 the glint is a streak along the cut's edge over the face. v03 is stages/blocking/v03/
blocking_a_v03.py.

v03 (30 Nov 2026): back to the Netflix reference, in MICAF form (stages/blocking/v03/V03_DESIGN.md). The Director:
"note that the second is deviating from the netflix reference. let v3 return to the reference with much improvements"
after "Yes, build v03" (the v02 report's P1-P9).
Shot A (CamA, f1-180): locked opening; two strikes 7 f apart (P7); push along the line to the CENTROID of the notch (P2,
fixed orientation, so that point is the focus of expansion); the M shreds into strands of its own colours while its
faces dissolve (no hard hide, P1); through the notch into a wall-to-wall field of slanted bars (lens-facing, the M's
own angles, red near -> gold far); the bars go out one by one until one white-gold bar is left.
Join f180|181: a cut on that bar. It is a scaled copy (about each camera) of shot B's first frame of the Bridge light,
so it lands on the same pixels.
Shot B (CamB, f181-360): pull-back on the line T1 -> lock-up camera (minimum-jerk on distance, T1 holds its pixel); the
bar widens into the Bridge made of light; beams converge along the slash angle to form the pillars, which fill from
light to their gradient; the Bridge turns to its gradient LAST and its light goes out on the seat frame (seal, P5);
type f251-284; glint; exit: faces and type first, then the cut closes back into its hairline, the hairline runs back
into T1 and a last spark goes out (P9). All numbers: micaf_plan.py. Geometry and lock-up camera: micaf_scene.py.

Blocking deviations from the stage preset, logged in blocking_log.json:
- no clay override: in this film the light IS the subject (emissive cuts, bars, strands); clay would render black;
- Standard view transform + Fog Glow above 1.02 (as the storyboard and the identity check), not Filmic;
- transparent_max_bounces 32: the bars are additive light (transparent + emission) and overlap;
- dither 0, so the first and last frames are true black.
v01 and v02 are kept as stages/blocking/v01/blocking_a_v01.py and stages/blocking/v02/blocking_a_v02.py.
"""
import json
import math
import pathlib
import random
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

import micaf_plan as P  # noqa: E402
import micaf_scene as MS  # noqa: E402
from starframe import bl  # noqa: E402
import os  # noqa: E402
# diagnostics only (v10 swap test): SF_PLAN_SET='{"COMB_T0": 105}' sets plan values for this run; logged as "plan_set"
PLAN_SET = json.loads(os.environ.get("SF_PLAN_SET", "{}") or "{}")
for _k, _v in PLAN_SET.items():
    assert hasattr(P, _k), f"SF_PLAN_SET: no plan value {_k}"
    setattr(P, _k, _v)

ALL = range(1, P.F_END + 1)
SB = getattr(P, "B_SHIFT", 0)                     # v11: shot B's literal frame numbers below are v10's + SB
A_FR = range(1, P.CUT)
B_FR = range(P.CUT, P.F_END + 1)


def lvl(x):
    return max(0.0, x) ** 2.2


def mix_hex(h1, h2, t):
    a, b = MS.srgb2lin(h1), MS.srgb2lin(h2)
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def key_input(sock, f, value):
    sock.default_value = value
    sock.keyframe_insert("default_value", frame=f)


def key_visible(objs, shown_frames):
    shown = set(shown_frames)
    for o in objs:
        prev = None
        for f in ALL:
            h = f not in shown
            if h != prev:
                o.hide_render = h
                o.keyframe_insert("hide_render", frame=f)
                prev = h


# ------------------------------------------------------------------ light objects
def additive_material(name, hexcol, strength):
    """Light-blade: transparent + emission, so a blade ADDS light and never occludes (no dark stripes at low gain)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = (*MS.srgb2lin(hexcol), 1)
    e.inputs["Strength"].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tr.outputs[0], add.inputs[0])
    nt.links.new(e.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    mat["base"] = strength
    return mat


def tint_rim_material(mat, u_off, u_w):
    """v10: a rim's colour = mix(its white, the brand gradient at its world x, keyed Value "rc"), so the rims hand their
    light to the comb in the M's own colours instead of fading through grey (render 1: grey over f111-113)."""
    nt = mat.node_tree
    N, Lk = nt.nodes, nt.links.new
    em = N["emit"]
    white = tuple(em.inputs["Color"].default_value)
    geo = N.new("ShaderNodeNewGeometry")
    sep = N.new("ShaderNodeSeparateXYZ")
    Lk(geo.outputs["Position"], sep.inputs[0])
    add = N.new("ShaderNodeMath")
    add.operation = "ADD"
    add.inputs[1].default_value = u_off
    Lk(sep.outputs["X"], add.inputs[0])
    div = N.new("ShaderNodeMath")
    div.operation = "DIVIDE"
    div.inputs[1].default_value = u_w
    Lk(add.outputs[0], div.inputs[0])
    ramp = N.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = MS.RAMP[0][0], (*MS.srgb2lin(MS.RAMP[0][1]), 1)
    els[1].position, els[1].color = MS.RAMP[-1][0], (*MS.srgb2lin(MS.RAMP[-1][1]), 1)
    for pos, h in MS.RAMP[1:-1]:
        els.new(pos).color = (*MS.srgb2lin(h), 1)
    Lk(div.outputs[0], ramp.inputs["Fac"])
    rc = N.new("ShaderNodeValue")
    rc.name = "rc"
    mix = N.new("ShaderNodeMixRGB")
    Lk(rc.outputs[0], mix.inputs["Fac"])
    mix.inputs[1].default_value = white
    Lk(ramp.outputs["Color"], mix.inputs[2])
    Lk(mix.outputs["Color"], em.inputs["Color"])
    return rc


def lin_col(c):
    return MS.srgb2lin(c) if isinstance(c, str) else tuple(c)


def ramp_lin(u):
    """The brand gradient (MS.RAMP) at u in 0..1, linear light."""
    st = MS.RAMP
    u = max(0.0, min(1.0, u))
    for (p0, h0), (p1, h1) in zip(st, st[1:]):
        if u <= p1:
            return mix_hex(h0, h1, (u - p0) / (p1 - p0) if p1 > p0 else 0.0)
    return MS.srgb2lin(st[-1][1])


def add_pulse(nt, s, m, pulse):
    """V23 (b) (v07): multiply the strength `s` by a travelling brightness pulse along the strand. Phase = (the strand
    mesh's local y + the camera's travel) / lambda + the strand's own phase (UV map "ph", u), so the pattern is fixed in
    the world while the camera-attached rig travels: the pulses stream toward the lens at the camera's speed. The
    multiplier is 1 - A + 2 A (0.5 + 0.5 cos 2 pi phase), mean 1; A and the travel are keyed Value nodes."""
    lam, amp, trav = pulse
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sx = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sx.inputs[0])
    uvp = nt.nodes.new("ShaderNodeUVMap")
    uvp.uv_map = "ph"
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(uvp.outputs["UV"], sp.inputs[0])
    tv, av = nt.nodes.new("ShaderNodeValue"), nt.nodes.new("ShaderNodeValue")
    tv.name, av.name = "travel", "pulse_a"
    for node, kk in ((tv, trav), (av, amp)):
        for f, v in kk.items():
            node.outputs[0].default_value = float(v)
            node.outputs[0].keyframe_insert("default_value", frame=f)
    ph = m("ADD", m("DIVIDE", m("ADD", sx.outputs["Y"], tv.outputs[0]), float(lam)), sp.outputs["X"])
    g = m("MULTIPLY", m("ADD", m("COSINE", m("MULTIPLY", ph, 2.0 * math.pi), 0.0), 1.0), 0.5)
    mod = m("ADD", m("SUBTRACT", 1.0, av.outputs[0]), m("MULTIPLY", m("MULTIPLY", av.outputs[0], 2.0), g))
    return m("MULTIPLY", s, mod)


def window_material(name, col, strength, r_in, r_out, gain=None, fade_col=None, clip=None, falloff=None, emanate=None,
                    pulse=None):
    """Additive light whose strength = strength * gain(f) * clamp((f - t0) / r_in) * clamp((t1 - f) / r_out), with t0,
    t1 read per face from the UV map "tw" (u = t0, v = t1). One material serves many strips that each switch at their
    own frame (the shred spreads, the bars go out one by one, each beam arrives and fades). gain: (frame, value) keys or
    None (1). The frame number is a Value node keyed f1 = 1 .. f360 = 360 (linear). fade_col (V2): while going out the
    colour moves to fade_col with the same factor as the strength (a light colour fading by strength alone reads grey)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    uvn = nt.nodes.new("ShaderNodeUVMap")
    uvn.uv_map = "tw"
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    fr = nt.nodes.new("ShaderNodeValue")
    fr.name = "frame"
    for f in (1, P.F_END):
        fr.outputs[0].default_value = float(f)
        fr.outputs[0].keyframe_insert("default_value", frame=f)
    gn = nt.nodes.new("ShaderNodeValue")
    gn.name = "gain"
    gn.outputs[0].default_value = 1.0

    def m(op, a, b, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        n.use_clamp = clamp
        for i, x in enumerate((a, b)):
            if isinstance(x, (int, float)):
                n.inputs[i].default_value = float(x)
            else:
                nt.links.new(x, n.inputs[i])
        return n.outputs[0]
    nt.links.new(uvn.outputs["UV"], sep.inputs[0])
    a = m("DIVIDE", m("SUBTRACT", fr.outputs[0], sep.outputs["X"]), r_in, True)
    b = m("DIVIDE", m("SUBTRACT", sep.outputs["Y"], fr.outputs[0]), r_out, True)
    s = m("MULTIPLY", m("MULTIPLY", m("MULTIPLY", a, b), gn.outputs[0]), strength)
    if clip is not None:
        # V13: hide what is nearer the camera than the keyed distance "clip" (the strands behind the mark plane)
        cd = nt.nodes.new("ShaderNodeCameraData")
        cl = nt.nodes.new("ShaderNodeValue")
        cl.name = "clip"
        for f, v in clip.items():
            cl.outputs[0].default_value = float(v)
            cl.outputs[0].keyframe_insert("default_value", frame=f)
        s = m("MULTIPLY", s, m("MULTIPLY", m("SUBTRACT", cd.outputs["View Z Depth"], cl.outputs[0]), 40.0, True))
    if falloff is not None:
        # V13: light falls off with distance, k / (k + d) (NF_01: strands brighter near the lens, dim at the VP)
        cd2 = nt.nodes.new("ShaderNodeCameraData")
        s = m("MULTIPLY", s, m("DIVIDE", float(falloff), m("ADD", cd2.outputs["View Distance"], float(falloff))))
    if emanate is not None:
        # V22 (v06): a strand runs out of the mark's face toward the lens. Visible only between near and far (View Z):
        #   near = face(f) * (1 - ease((f - t0) / grow) * reach(f)): from the face plane toward the lens as the strand
        #          grows, at most to (1 - reach) of the face's distance (reach keyed: the rays lengthen as the camera nears);
        #   far  = keyed: the face plane until the fill, then far away (the lines beyond the mark are revealed);
        #   and it fades out nearer the lens than lens_near (View Distance), so nothing passes the lens as a giant bar.
        grow, face_keys, far_keys, lens_near, reach_keys = emanate[:5]
        edge = emanate[5] if len(emanate) > 5 else None
        cd3 = nt.nodes.new("ShaderNodeCameraData")
        fv, rv, hv = nt.nodes.new("ShaderNodeValue"), nt.nodes.new("ShaderNodeValue"), nt.nodes.new("ShaderNodeValue")
        fv.name, rv.name, hv.name = "face_z", "far_z", "reach"
        for node, kk in ((fv, face_keys), (rv, far_keys), (hv, reach_keys)):
            for f, v in kk.items():
                node.outputs[0].default_value = float(v)
                node.outputs[0].keyframe_insert("default_value", frame=f)
        g = m("DIVIDE", m("SUBTRACT", fr.outputs[0], sep.outputs["X"]), float(grow), True)
        one_m = m("SUBTRACT", 1.0, g)
        ge = m("SUBTRACT", 1.0, m("MULTIPLY", one_m, one_m))                       # ease-out
        zd = cd3.outputs["View Z Depth"]
        if edge is None:
            near = m("MULTIPLY", fv.outputs[0], m("SUBTRACT", 1.0, m("MULTIPLY", ge, hv.outputs[0])))
            far = rv.outputs[0]
        else:
            # V35 (v09): the burst starts at the M's OUTLINE. k (UV map "ks", u) = the strand's root distance from the
            # vanishing point over the distance at which its ray leaves the M, both in the face plane; the ray's point
            # that projects onto the outline then has View Z = face_z * k on every frame (the lines run along the
            # camera's travel). So the visible part runs from the outline (far = face_z * k, nothing over the face)
            # out to a tip at (1 + G * ease) times the outline's screen distance (near = face_z * k / (1 + G ease)).
            # "reach" now hands over to v08's open window: near * (1 - reach), 0 once the faces clear. far opens
            # with the depth fill as before (far_z - face_z (1 - k)), so the inner part runs in from the outline.
            uvk = nt.nodes.new("ShaderNodeUVMap")
            uvk.uv_map = "ks"
            sk = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(uvk.outputs["UV"], sk.inputs[0])
            k_ = sk.outputs["X"]
            if edge.get("density"):
                # the strand's own gain (UV "ks", v) during the burst, back to 1 as the window hands over ("reach")
                gk = sk.outputs["Y"]
                s = m("MULTIPLY", s, m("ADD", gk, m("MULTIPLY", m("SUBTRACT", 1.0, gk), hv.outputs[0])))
            lv = edge.get("level", {}).get(name.split("Strand_mat")[-1], edge.get("level", {}).get("all"))
            if lv is not None:
                # the burst's exposure for this colour (b3: cores clipped at R 255; orange read G 145-174 against the
                # brand's 143, red G 57-75 against 34), back to 1 as the window hands over
                s = m("MULTIPLY", s, m("ADD", float(lv), m("MULTIPLY", 1.0 - float(lv), hv.outputs[0])))
            fk = m("MULTIPLY", fv.outputs[0], k_)
            ge_b = ge
            if edge.get("grow"):
                # v09 render 3: the burst's own growth time (both critics of render 2: with STRAND_GROW 10 and G 5 a
                # ray reached 94 % of the way to the frame's edge on its first frame, so it appeared at full length)
                g_b = m("DIVIDE", m("SUBTRACT", fr.outputs[0], sep.outputs["X"]), float(edge["grow"]), True)
                om_b = m("SUBTRACT", 1.0, g_b)
                ge_b = m("SUBTRACT", 1.0, m("MULTIPLY", om_b, om_b))
            g_v = float(edge["G"])
            if edge.get("reach_f"):
                # v09 render 4: each strand's own reach (UV map "kg", u), so every ray crosses the frame's edge
                # reach_f frames after its birth (strand_emanate)
                uvg = nt.nodes.new("ShaderNodeUVMap")
                uvg.uv_map = "kg"
                sgk = nt.nodes.new("ShaderNodeSeparateXYZ")
                nt.links.new(uvg.outputs["UV"], sgk.inputs[0])
                g_v = sgk.outputs["X"]
            near = m("MULTIPLY", m("DIVIDE", fk, m("ADD", 1.0, m("MULTIPLY", ge_b, g_v))),
                     m("SUBTRACT", 1.0, hv.outputs[0]))
            far = m("SUBTRACT", rv.outputs[0], m("MULTIPLY", fv.outputs[0], m("SUBTRACT", 1.0, k_)))
            if edge.get("inside"):
                # v09 render 3: the part of a ray that projects inside the M's outline (View Z beyond face_z * k)
                # shows only as the window hands over ("reach"), so no line crosses a face that is still solid
                # (render 2: lines over 29-55 % of the face at f131-132 while it was at 98-100 % of its level)
                ins = m("MULTIPLY", m("SUBTRACT", zd, fk), 40.0, True)
                s = m("MULTIPLY", s, m("SUBTRACT", 1.0, m("MULTIPLY", ins, m("SUBTRACT", 1.0, hv.outputs[0]))))
            if edge.get("soft"):
                # a soft root: the light rises over the first `soft` share of the ray's screen distance beyond the
                # outline (z from far to far / (1 + soft)), so the dense roots do not merge into a bright band
                sf = float(edge["soft"]) / (1.0 + float(edge["soft"]))
                ramp = m("DIVIDE", m("SUBTRACT", far, zd), m("MULTIPLY", far, sf), True)
                fl = float(edge.get("soft_floor", 0.0))
                if fl > 0.0:
                    # v09 render 2: the root starts at `soft_floor` of the ray's light, not 0 (render 1: the red rays'
                    # roots read luma < 40 for 1-2 px beyond the outline, so PLAN-EMANATE-ROOT fell to 0.70 at f124)
                    ramp = m("ADD", fl, m("MULTIPLY", ramp, 1.0 - fl))
                s = m("MULTIPLY", s, ramp)
        s = m("MULTIPLY", s, m("MULTIPLY", m("SUBTRACT", zd, near), 40.0, True))
        s = m("MULTIPLY", s, m("MULTIPLY", m("SUBTRACT", far, zd), 40.0, True))
        s = m("MULTIPLY", s, m("DIVIDE", m("SUBTRACT", cd3.outputs["View Distance"], float(lens_near)),
                                float(lens_near), True))
    if pulse is not None:
        s = add_pulse(nt, s, m, pulse)
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = (*lin_col(col), 1)
    nt.links.new(s, e.inputs["Strength"])
    if fade_col is not None:
        mix = nt.nodes.new("ShaderNodeMixRGB")
        mix.inputs["Color1"].default_value = (*lin_col(fade_col), 1)
        mix.inputs["Color2"].default_value = (*lin_col(col), 1)
        nt.links.new(b, mix.inputs["Fac"])
        nt.links.new(mix.outputs["Color"], e.inputs["Color"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tr.outputs[0], add.inputs[0])
    nt.links.new(e.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    if gain:
        for f in ALL:
            gn.outputs[0].default_value = P.keys(gain, f)
            gn.outputs[0].keyframe_insert("default_value", frame=f)
    mat["base"] = strength
    return mat


def add_sweep(mat, target, axis, soft, lit_behind):
    """Multiply the socket `target` by a soft mask along `axis` (world position . axis compared with the keyed Value
    node "thr"): lit_behind=True shows the surface where position < thr (the gradient behind the sweep), False where
    position > thr (the light ahead of it). Returns the Value node "lvl" output that replaces the old keyed input."""
    nt = mat.node_tree
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    dot_ = nt.nodes.new("ShaderNodeVectorMath")
    dot_.operation = "DOT_PRODUCT"
    dot_.inputs[1].default_value = tuple(axis)
    nt.links.new(geo.outputs["Position"], dot_.inputs[0])
    thr = nt.nodes.new("ShaderNodeValue")
    thr.name = "thr"
    lv = nt.nodes.new("ShaderNodeValue")
    lv.name = "lvl"
    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    if lit_behind:
        nt.links.new(thr.outputs[0], sub.inputs[0])
        nt.links.new(dot_.outputs["Value"], sub.inputs[1])
    else:
        nt.links.new(dot_.outputs["Value"], sub.inputs[0])
        nt.links.new(thr.outputs[0], sub.inputs[1])
    div = nt.nodes.new("ShaderNodeMath")
    div.operation = "DIVIDE"
    div.inputs[1].default_value = soft
    nt.links.new(sub.outputs[0], div.inputs[0])
    half = nt.nodes.new("ShaderNodeMath")          # +0.5 then clamp: the two masks of one sweep sum to exactly 1
    half.operation = "ADD"                         # (sparse proof: two masks clamped at 0 left a dark seam)
    half.use_clamp = True
    half.inputs[1].default_value = 0.5
    nt.links.new(div.outputs[0], half.inputs[0])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(half.outputs[0], mul.inputs[0])
    nt.links.new(lv.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], target)
    return thr.outputs[0], lv.outputs[0]


def add_iris(mat, target, centre, soft):
    """V8-a: multiply `target` by a soft radial mask: 1 farther than the keyed radius "irs_thr" from `centre` (world),
    0 inside it, so the surface clears from the centre outward. Returns (radius Value output, level Value output)."""
    nt = mat.node_tree
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    dist = nt.nodes.new("ShaderNodeVectorMath")
    dist.operation = "DISTANCE"
    dist.inputs[1].default_value = tuple(centre)
    nt.links.new(geo.outputs["Position"], dist.inputs[0])
    thr = nt.nodes.new("ShaderNodeValue")
    thr.name = "irs_thr"
    lv = nt.nodes.new("ShaderNodeValue")
    lv.name = "irs_lvl"
    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    nt.links.new(dist.outputs["Value"], sub.inputs[0])
    nt.links.new(thr.outputs[0], sub.inputs[1])
    div = nt.nodes.new("ShaderNodeMath")
    div.operation = "DIVIDE"
    div.inputs[1].default_value = soft
    nt.links.new(sub.outputs[0], div.inputs[0])
    half = nt.nodes.new("ShaderNodeMath")
    half.operation = "ADD"
    half.use_clamp = True
    half.inputs[1].default_value = 0.5
    nt.links.new(div.outputs[0], half.inputs[0])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(half.outputs[0], mul.inputs[0])
    nt.links.new(lv.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], target)
    return thr.outputs[0], lv.outputs[0]


def quads_object(name, quads, tws, mat):
    """One mesh of flat quads (4 world points each); every face carries its (t0, t1) in the UV map "tw"."""
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("tw")
    for q, tw in zip(quads, tws):
        f = bm.faces.new([bm.verts.new(p) for p in q])
        for lp in f.loops:
            lp[uv].uv = tw
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    o.data.materials.append(mat)
    return o


def quad(c, ang, length, width):
    """Lens-facing quad (x-z plane) centred on c, long axis at `ang` (radians from +x toward +z)."""
    u = Vector((math.cos(ang), 0, math.sin(ang)))
    v = Vector((-math.sin(ang), 0, math.cos(ang)))
    return [c + u * su * length / 2 + v * sv * width / 2 for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def inside(poly, x, z):
    """Point in polygon (x-z), even-odd rule."""
    c = False
    for (x1, z1), (x2, z2) in zip(poly, poly[1:] + poly[:1]):
        if (z1 > z) != (z2 > z) and x < x1 + (z - z1) * (x2 - x1) / (z2 - z1):
            c = not c
    return c


def poly_centroid(pts):
    a = cx = cz = 0.0
    for (x0, z0), (x1, z1) in zip(pts, pts[1:] + pts[:1]):
        k = x0 * z1 - x1 * z0
        a += k
        cx += (x0 + x1) * k
        cz += (z0 + z1) * k
    return cx / (3 * a), cz / (3 * a)


def seg_dist(px, pz, ax, az, bx, bz):
    dx, dz = bx - ax, bz - az
    t = max(0.0, min(1.0, ((px - ax) * dx + (pz - az) * dz) / (dx * dx + dz * dz)))
    return math.hypot(px - ax - t * dx, pz - az - t * dz)


SLASH = [44, 45, 46, 53, 54, 55, 56, 57]     # the M's own angles (deg): V edges / cut edges 43-45, slashes 53.6-56.4


def shred_field(poly, n, seed, uofx):
    """Beat 5: strands of the M's own colours lying ON its faces (1.5-4 mm in front), every corner inside the outline,
    at the M's angles; each starts at its own frame in SHRED_T0. Returns (objects, share of corners inside)."""
    rnd = random.Random(seed)
    xs, zs = [p[0] for p in poly], [p[1] for p in poly]
    groups = {}
    made = tries = 0
    while made < n and tries < n * 200:
        tries += 1
        x, z = rnd.uniform(min(xs), max(xs)), rnd.uniform(min(zs), max(zs))
        ang = math.radians(rnd.choice(SLASH) + rnd.uniform(-2, 2))
        ln = math.exp(rnd.uniform(math.log(0.04), math.log(0.22)))
        w = math.exp(rnd.uniform(math.log(0.004), math.log(0.016)))
        q = quad(Vector((x, -0.0015 - rnd.uniform(0, 0.0025), z)), ang, ln, w)
        if not all(inside(poly, p.x, p.z) for p in q):
            continue
        ci = min(7, int(uofx(x) * 8))
        groups.setdefault(ci, ([], []))
        groups[ci][0].append(q)
        groups[ci][1].append((rnd.uniform(*P.SHRED_T0), 1e4))
        made += 1
    objs, corners, ins = [], 0, 0
    for ci, (qs, tws) in sorted(groups.items()):
        mat = window_material(f"Shred_mat{ci}", ramp_lin((ci + 0.5) / 8), 2.0, 4.0, 1.0, P.SHRED)
        objs.append(quads_object(f"Shred_{ci}", qs, tws, mat))
        for q in qs:
            corners += 4
            ins += sum(inside(poly, p.x, p.z) for p in q)
    return objs, ins / max(1, corners)


BAR_PAL = MS.WARM[:7] + ["#FFE6A8"]            # crimson, #E62226, vermilion, ..., #FE8F40, amber, gold, pale gold
# V12 (v05): the near reds overlapped additively and clipped to salmon (v04 median saturation 0.73-0.77, f146-150).
# Deeper reds with less green and blue, at lower strength (BAR_STR), keep their saturation when three overlap.
BAR_PAL[1], BAR_PAL[2] = "#E3141C", "#E8301E"   # v04: #E62226, #EE4A2D
# V2: the last bucket was white-gold #FFF0D6 (saturation 0.16): any dimmed or sub-pixel bar of it read grey (v03 dim-grey
# share up to 0.24); #FFE6A8 is 0.34. The light buckets (5-7) go out through #FE8F40.
BAR_FADE_COL = {5: "#FE8F40", 6: "#FE8F40", 7: "#FE8F40"}
F_PX = 50.0 / 36.0 * 320                       # camera focal length in px at 320 wide (lens 50, sensor 36)


def screen(cam, p, W=320, H=180):
    """Pixel position and depth of world point p seen by a camera at `cam` looking along +y (both shots)."""
    d = p - cam
    if d.y <= 1e-6:
        return None
    return W / 2 + F_PX * d.x / d.y, H / 2 - F_PX * d.z / d.y, d.y
BAR_STR = [1.6, 1.2, 1.2, 1.4, 1.3, 1.1, 0.95, 0.85]     # lighter colours dimmer, so overlaps do not clip to white
                                                          # (V12: buckets 1-2 were 1.6, 1.5)


def bar_field(n, seed, aim, d_push, y0, y1, clear, posA):
    """Beats 6-7: lens-facing bars at the M's angles at depths y0..y1 behind the mark, spread about the push axis
    (wider with depth, so the field is wall-to-wall), never nearer than `clear` to the axis (no bar floods the lens),
    coloured by depth (red near -> gold far). V2: each goes out at its own frame in three tiers: the BAR_N_LAST bars
    that stay most visible under camera A (posA) go out one a frame from BAR_LAST0, nearest first; the next BAR_N_MID
    over BAR_MID; the rest over BAR_THIN."""
    rnd = random.Random(seed)
    recs = []
    for _ in range(n):
        y = y0 + (y1 - y0) * rnd.random() ** 1.4
        ax = aim + d_push * (y / d_push.y)
        X, Z = 0.2 + 0.4 * y, 0.12 + 0.28 * y
        ang = math.radians(rnd.choice(SLASH) + rnd.uniform(-3, 3))
        ln = math.exp(rnd.uniform(math.log(0.3), math.log(1.8)))
        w = math.exp(rnd.uniform(math.log(P.BAR_W[0]), math.log(P.BAR_W[1])))
        for _t in range(200):
            x, z = ax.x + rnd.uniform(-X, X), ax.z + rnd.uniform(-Z, Z)
            ux, uz = math.cos(ang) * ln / 2, math.sin(ang) * ln / 2
            if seg_dist(ax.x, ax.z, x - ux, z - uz, x + ux, z + uz) - w / 2 >= clear:
                break
        fy = (y - y0) / 5.0
        ci = max(0, min(7, int(fy * 8 + rnd.uniform(-0.8, 0.8))))
        recs.append({"c": Vector((x, y, z)), "ang": ang, "ln": ln, "w": w, "ci": ci, "t1": rnd.uniform(*P.BAR_THIN),
                     "r": rnd.random()})

    def vis(rec, f):
        """Projected size (px^2, length clipped to the frame width) of a bar under camera A at frame f if its centre is
        in frame, it is >= 0.25 m ahead and >= 0.6 px wide; else 0."""
        c = screen(posA[f], rec["c"])
        if c is None or c[2] < 0.25 or not (4 <= c[0] <= 316 and 4 <= c[1] <= 176):
            return 0.0
        L = min(320.0, F_PX * rec["ln"] / c[2])
        Wd = F_PX * rec["w"] / c[2]
        return L * Wd if Wd >= 0.6 else 0.0
    last_f = P.BAR_LAST0 + P.BAR_N_LAST - 1
    for rec in recs:
        rec["vis_end"] = min(vis(rec, f) for f in range(P.BAR_LAST0 - 1, last_f + 1))
        rec["vis_mid"] = vis(rec, P.BAR_MID[0])
    last = sorted([r_ for r_ in recs if r_["vis_end"] > 0], key=lambda r_: -r_["vis_end"])[:P.BAR_N_LAST]
    for i, rec in enumerate(sorted(last, key=lambda r_: (r_["c"] - posA[P.BAR_LAST0]).y)):   # nearest first
        rec["t1"] = P.BAR_LAST0 + i + 0.5            # out (strength 0) between frames: one bar a frame
        rec["tier"] = "last"
    mid = sorted([r_ for r_ in recs if "tier" not in r_ and r_["vis_mid"] > 0], key=lambda r_: -r_["vis_mid"])
    for rec in mid[:P.BAR_N_MID]:
        rec["t1"] = P.BAR_MID[0] + rec["r"] * (P.BAR_MID[1] - P.BAR_MID[0])
        rec["tier"] = "mid"
    groups = {}
    for rec in recs:
        groups.setdefault(rec["ci"], ([], []))
        groups[rec["ci"]][0].append(quad(rec["c"], rec["ang"], rec["ln"], rec["w"]))
        groups[rec["ci"]][1].append((0.0, rec["t1"]))
    objs = []
    for ci, (qs, tws) in sorted(groups.items()):
        mat = window_material(f"Bar_mat{ci}", BAR_PAL[ci], BAR_STR[ci], 1.0, P.BAR_FADE, P.BAR_GAIN,
                              BAR_FADE_COL.get(ci))
        objs.append(quads_object(f"Bar_{ci}", qs, tws, mat))
    tiers = {"last": [round(r_["t1"], 1) for r_ in recs if r_.get("tier") == "last"],
             "n_mid": sum(1 for r_ in recs if r_.get("tier") == "mid"), "n_last": len(last)}
    return objs, tiers


def strand_act(posA, aim_w, lastbar_px, phi_end, mark_back_y):
    """V13 (v05): NF_01 beats 1-6 (micaf_plan V13). One bundle of long parallel strands, built in camera space (camera
    at the origin looking +y) and attached to camera A by the rig "StrandRig", whose rotation turns the bundle about the
    camera (= the camera turning). The strands start collapsed onto one hairline 3 m below the camera, split out of it
    in groups (shape keys), cross the frame as a burst, turn parallel and roll to the Bridge's angle, push in, and go out
    toward the gold strand. Colours: MICAF's palette sorted across the wall (red -> pale gold)."""
    rnd = random.Random(P.STRAND_SEED)
    fW, L, h = 50.0 / 36.0, 150.0, 3.0
    c0 = (0.0, -h)

    def path_ok(x, z):                       # the opening path from the hairline must not pass the camera
        dx, dz = x - c0[0], z - c0[1]
        ln = math.hypot(dx, dz)
        return ln < 1e-6 or abs(c0[0] * dz - c0[1] * dx) / ln >= 0.4
    recs = [{"x": 0.0, "z": -h, "kind": "hair", "wfrac": 0.006}]
    while len(recs) < 1 + P.STRAND_N_WALL:
        d = math.exp(rnd.uniform(math.log(0.8), math.log(9.0)))
        a = rnd.uniform(-0.48, 0.48)
        if path_ok(-d, a * d):
            recs.append({"x": -d, "z": a * d, "kind": "wall",
                         "wfrac": math.exp(rnd.uniform(*[math.log(v) for v in P.STRAND_W]))})
    while len(recs) < 1 + P.STRAND_N_WALL + P.STRAND_N_RING:
        r = math.exp(rnd.uniform(math.log(0.6), math.log(9.0)))
        th = rnd.uniform(0, 2 * math.pi)
        x, z = r * math.cos(th), r * math.sin(th)
        if x < 0 and abs(z) < 0.5 * abs(x):
            continue
        recs.append({"x": x, "z": z, "kind": "ring", "wfrac": math.exp(rnd.uniform(*[math.log(v) for v in P.STRAND_W])),
                     "static": not path_ok(x, z)})   # sparse proof 3: rejecting them left a black wedge above the VP
    for rc in recs:
        depth = abs(rc["x"]) if rc["kind"] == "wall" else math.hypot(rc["x"], rc["z"])
        rc["w"] = max(0.002, rc["wfrac"] * depth / fW)
    # rig pose per frame
    yaw0 = math.degrees(math.atan(aim_w[0] / fW))
    dirk = [(f, yaw0 if y is None else y, pt) for f, y, pt in P.STRAND_DIR]
    wall_d = sorted(abs(rc["x"]) for rc in recs if rc["kind"] == "wall")
    push_d = P.STRAND_PUSH_K * wall_d[len(wall_d) // 2]

    def rot(f):
        return (Matrix.Rotation(math.radians(-P.strand_roll(f, phi_end)), 3, "Y")
                @ Matrix.Rotation(math.radians(-P.catmull(dirk, f, 1)), 3, "Z")
                @ Matrix.Rotation(math.radians(P.catmull(dirk, f, 2)), 3, "X"))

    def cam_space(f, p):                     # rig-local point -> camera space (camera A at the origin)
        return Vector((0.0, -push_d * P.strand_push(f), 0.0)) + rot(f) @ p

    def proj(q):
        return Vector((160 + F_PX * q.x / q.y, 90 - F_PX * q.z / q.y))
    # wall geometry at the settled frame: across position, distance from the gold strand's line, on screen or not
    fref = P.STRAND_ROLL[1] + 1
    centre = Vector((160.0, 90.0))
    for rc in recs:
        q1, q2 = cam_space(fref, Vector((rc["x"], 0, rc["z"]))), cam_space(fref, Vector((rc["x"], 1, rc["z"])))
        rc["on"] = False
        if q1.y > 0.05 and q2.y > 0.05:
            s1, s2 = proj(q1), proj(q2)
            dv = (s2 - s1).normalized()
            n = Vector((-dv.y, dv.x)) if dv.x >= 0 else Vector((dv.y, -dv.x))
            rc["across"] = n.dot(s1 - centre)
            rc["d_bar"] = abs(n.dot(s1 - lastbar_px))
            rc["on"] = abs(rc["across"]) < 160 * abs(n.x) + 90 * abs(n.y) + 2
    # colours: every wall strand ranked by its across position at the push's start (roll 86 % done, no parallax yet),
    # crimson on the left -> pale gold on the right, like the mark's faces. The first v05 render ranked only the 54
    # strands on screen at fref (after the push, which reorders by depth) and the rest fell back to z / r, mostly
    # crimson: PLAN-STRAND-ORDER 0.34 (VERIFIED by a Python replica of this function: bucket-vs-across Spearman
    # -0.14..-0.26 over f180-188 as built, -0.88..-0.91 ranked at f184)
    fcol = P.STRAND_PUSH[0]
    for rc in recs:
        if rc["kind"] != "wall":
            continue
        q1, q2 = cam_space(fcol, Vector((rc["x"], 0, rc["z"]))), cam_space(fcol, Vector((rc["x"], 1, rc["z"])))
        s1, s2 = proj(q1), proj(q2)
        dv = (s2 - s1).normalized()
        n = Vector((-dv.y, dv.x)) if dv.x >= 0 else Vector((dv.y, -dv.x))
        rc["across_c"] = n.dot(s1 - centre)
    on = sorted([rc for rc in recs if rc["kind"] == "wall"], key=lambda r_: r_["across_c"])
    for i, rc in enumerate(on):
        rc["ci"] = (i / max(1, len(on) - 1)) ** P.STRAND_PAL_GAMMA * 7.999
    zs = [(rc["x"] / math.hypot(rc["x"], rc["z"]), rc) for rc in recs if "ci" not in rc and rc["kind"] != "hair"]
    for i, (_v, rc) in enumerate(sorted(zs, key=lambda t: t[0])):    # sparse proof 3: by z, the fan was all red
        rc["ci"] = (i / max(1, len(zs) - 1)) ** P.STRAND_PAL_GAMMA * 7.999
    for rc in recs:
        if rc["kind"] == "hair":
            rc["ci"] = 1
            continue
        c = int(max(0, min(7, rc["ci"] + rnd.uniform(-0.6, 0.6))))
        rc["ci"] = 7 - c if rnd.random() < P.STRAND_ACCENT else c
    # groups (beat 2): inner first, seen from the hairline (angle from straight down); the hairline is group 0
    others = sorted([rc for rc in recs if rc["kind"] != "hair"], key=lambda r_: abs(math.atan2(r_["x"], -r_["z"])))
    for i, rc in enumerate(others):
        rc["g"] = 1 + int(i * (P.STRAND_GROUPS - 1) / len(others))
    recs[0]["g"] = 0
    g0 = {g: (P.STRAND_HAIR_T0 if g == 0 else P.STRAND_OPEN0 + P.STRAND_OPEN_STEP * (g - 1))
          for g in range(P.STRAND_GROUPS)}
    # going out (beat 6): the gather, farthest from the gold strand first; near strands before the push reaches them
    G0, G1 = P.STRAND_GATHER
    on_d = sorted([rc for rc in recs if rc["kind"] == "wall" and rc["on"]], key=lambda r_: -r_["d_bar"])
    for i, rc in enumerate(on_d):
        rc["t1"] = G0 + (G1 - G0) * i / max(1, len(on_d) - 1)
    for rc in recs:
        rc.setdefault("t1", G0 if rc["kind"] == "wall" else (166.0 if rc["kind"] == "hair" else 170.0))
        if rc["kind"] == "wall":                 # out before the push brings it nearer than 0.4 of its depth
            for f in range(P.STRAND_PUSH[0], P.STRAND_PUSH[1] + 1):
                if abs(rc["x"]) - push_d * P.strand_push(f) < 0.4 * abs(rc["x"]):
                    rc["t1"] = min(rc["t1"], f - P.STRAND_FADE_OUT)
                    break
        rc["t0"] = g0[rc["g"]]
    # depth clip: before the crossing nothing nearer than the mark's back (the matte) shows
    clip = {f: (mark_back_y + 0.02 - posA[f].y if posA[f].y < mark_back_y + 0.02 else -100.0) for f in A_FR}
    pal = {ci: BAR_PAL[ci] for ci in range(8)}
    mats = {ci: window_material(f"Strand_mat{ci}", pal[ci], P.STRAND_STR * P.STRAND_STR_C[ci], P.STRAND_FADE_IN,
                                P.STRAND_FADE_OUT, clip=clip, falloff=P.STRAND_FALLOFF) for ci in range(8)}
    mats["hair"] = window_material("Strand_mat_hair", MS.WARM[1], P.STRAND_HAIR_STR, 3.0, P.STRAND_FADE_OUT, clip=clip,
                                   falloff=P.STRAND_FALLOFF)
    rig = bl.link(bpy.data.objects.new("StrandRig", None))
    objs = []
    for key in list(range(8)) + ["hair"]:
        mine = [rc for rc in recs if (rc["kind"] == "hair") == (key == "hair") and (key == "hair" or rc["ci"] == key)]
        if not mine:
            continue
        bm = bmesh.new()
        uv = bm.loops.layers.uv.new("tw")
        finals = []
        for rc in mine:
            hw = rc["w"] / 2
            corners = [(-hw, -hw), (hw, -hw), (hw, hw), (-hw, hw)]
            vs = []
            bx, bz = (rc["x"], rc["z"]) if rc.get("static") else c0
            for yy in (-L, L):
                for cx, cz in corners:
                    vs.append(bm.verts.new((bx + cx, yy, bz + cz)))
                    finals.append((Vector((rc["x"] + cx, yy, rc["z"] + cz)), rc["g"]))
            for k in range(4):
                fc = bm.faces.new([vs[k], vs[(k + 1) % 4], vs[4 + (k + 1) % 4], vs[4 + k]])
                for lp in fc.loops:
                    lp[uv].uv = (rc["t0"], rc["t1"])
        me = bpy.data.meshes.new(f"Strands_{key}")
        bm.to_mesh(me)
        bm.free()
        o = bl.link(bpy.data.objects.new(f"Strands_{key}", me))
        o.data.materials.append(mats[key])
        o.parent = rig
        o.shape_key_add(name="Basis")
        for g in range(1, P.STRAND_GROUPS):
            if not any(gg == g for _p, gg in finals):
                continue
            kb = o.shape_key_add(name=f"open{g}", from_mix=False)   # from_mix=True would add the other groups' offsets
            for i, (pf, gg) in enumerate(finals):
                if gg == g and not mine[i // 8].get("static"):
                    kb.data[i].co = pf
            a = g0[g]
            for f in range(a - 1, a + P.STRAND_OPEN_DUR + 2):
                kb.value = 1 - (1 - min(1.0, max(0.0, (f - a) / P.STRAND_OPEN_DUR))) ** 2
                kb.keyframe_insert("value", frame=f)
        objs.append(o)
    bl.bake(rig, A_FR, lambda f: {"loc": posA[f] + Vector((0.0, -push_d * P.strand_push(f), 0.0)),
                                  "rot": rot(f).to_quaternion()})
    vp = {}
    for f in range(P.STRAND_VIS[0], P.STRAND_VIS[1] + 1):
        d = rot(f) @ Vector((0, 1, 0))
        vp[f] = [round(160 + F_PX * d.x / d.y, 1), round(90 - F_PX * d.z / d.y, 1)] if d.y > 1e-4 else None
    log = {"n": len(recs), "n_on_wall": sum(1 for rc in recs if rc["kind"] == "wall" and rc["on"]), "n_ranked": len(on),
           "colour_frame": fcol, "push_d": round(push_d, 3), "h": h, "yaw0": round(yaw0, 2),
           "phi_end": round(phi_end, 2), "lastbar_px": [round(lastbar_px.x, 1), round(lastbar_px.y, 1)],
           "vp_px": vp, "groups": {g: sum(1 for rc in recs if rc["g"] == g) for g in range(P.STRAND_GROUPS)},
           "colours": {ci: sum(1 for rc in recs if rc["ci"] == ci) for ci in range(8)},
           "gather_t1": sorted(round(rc["t1"], 1) for rc in on_d)}
    return objs, rig, log


def add_fade_alpha(mat, fac_of, frames):
    """V16/V22 (v06): mix the material's surface with a transparent BSDF, fac keyed per frame (1 opaque, 0 clear), so
    a fading face stops hiding what is behind it (proof 3: the faces went dark but stayed opaque, so the strands
    beyond the mark appeared only when the cut filled the frame: mean luma +11.7 a frame at f144-146)."""
    nt = mat.node_tree
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    src = out.inputs["Surface"].links[0].from_socket
    mix = nt.nodes.new("ShaderNodeMixShader")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(src, mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    for f in frames:
        key_input(mix.inputs["Fac"], f, fac_of(f))
    return mix


def comb_material(name, face, cfg):
    """V36 (v10): the M becomes its strands. One additive material draws evenly spaced lines at the keystone axis
    (direction d, normal n, both in the x-z face plane), every line's centre at AIM_B + k * spacing * n (k integer;
    k = 0 is the bridge's centre line, the gold strand). Everything is a function of the world position and a few
    Value nodes keyed per frame:
      clk  the clock (m): a strand k starts when clk passes |v_k| (+ the gold lead for k != 0)
      wpx  world metres per screen pixel at the comb's plane (line widths are held in px while the camera pushes)
      sface the faces' emission (lvl of FACE_LEVEL_A), gth the gather index, pa/pt the pulses, wb the widening field.
    face=True (CombFace, the M's own face polygon): each band starts as the solid face (half-width > spacing / 2, the
    face's colour and strength) and narrows into its line as the clock passes it, brightening to the line's strength.
    face=False (CombOuter, the rest of the plane): lines are born thin; a point shows when the clock passes
    |v_k| + lead + grow0 + r * (its distance along its line from the M's bounding box), so lines grow out of the M along
    their length (r = 0.35: 2.9x faster than the comb spreads sideways) and the comb continues past the M's sides."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    N, Lk = nt.nodes, nt.links.new

    def m(op, a, b=None, clamp=False):
        n_ = N.new("ShaderNodeMath")
        n_.operation = op
        n_.use_clamp = clamp
        for i, x in enumerate((a, b)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                n_.inputs[i].default_value = float(x)
            else:
                Lk(x, n_.inputs[i])
        return n_.outputs[0]

    def mix(a, b, t):
        return m("ADD", a, m("MULTIPLY", m("SUBTRACT", b, a), t))

    def clamp01(x):
        return m("MINIMUM", m("MAXIMUM", x, 0.0), 1.0)

    def smooth01(x):
        c = clamp01(x)
        return m("MULTIPLY", m("MULTIPLY", c, c), m("SUBTRACT", 3.0, m("MULTIPLY", c, 2.0)))

    def val(nm):
        n_ = N.new("ShaderNodeValue")
        n_.name = nm
        return n_.outputs[0]
    geo = N.new("ShaderNodeNewGeometry")
    sep = N.new("ShaderNodeSeparateXYZ")
    Lk(geo.outputs["Position"], sep.inputs[0])
    X, Z = sep.outputs["X"], sep.outputs["Z"]
    o, d, n, s = cfg["origin"], cfg["d"], cfg["n"], cfg["spacing"]
    Xg, Zg = X, Z                                    # the pattern's lookups (rolled in v11); colour keeps world x
    if cfg.get("pivot") is not None:
        # v11 (V37): the wall rolls on screen by +alpha (counter-clockwise, x right, z up under camera A) about the
        # pivot: every lookup turns by -alpha. rc, rs = cos, sin alpha keyed per frame (1, 0 outside the roll)
        px_, pz_ = cfg["pivot"]
        rc_, rs_ = val("rc"), val("rs")
        rc_.default_value = 1.0
        dxp, dzp = m("SUBTRACT", X, px_), m("SUBTRACT", Z, pz_)
        Xg = m("ADD", px_, m("ADD", m("MULTIPLY", dxp, rc_), m("MULTIPLY", dzp, rs_)))
        Zg = m("ADD", pz_, m("SUBTRACT", m("MULTIPLY", dzp, rc_), m("MULTIPLY", dxp, rs_)))
    dx, dz = m("SUBTRACT", Xg, o[0]), m("SUBTRACT", Zg, o[1])
    v = m("ADD", m("MULTIPLY", dx, n[0]), m("MULTIPLY", dz, n[1]))           # across the strands (m)
    uu = m("ADD", m("MULTIPLY", dx, d[0]), m("MULTIPLY", dz, d[1]))          # along the strands (m)
    tun = cfg.get("tunnel")
    cap_h = r_v = None
    if tun:
        # v12 (V38) the tunnel: strand k is the line through V (on the gold strand, 1/tq m below the pivot along -d)
        # and the point where it crossed the reference line through the pivot; its index as a function of the angle
        # theta about V is k = (1 - tw) b / (s (tq a + 1)) + tw theta / dtheta. tq = 0 gives v11's k = v / s exactly.
        # dv is the distance to strand k's centre line (|kc - k| / the strands per metre G); the pulses run along the
        # distance from V (= uu when tq = 0); a strand is at most tcap of the local spacing wide (no additive pile-up).
        tq, tw, tcap, tc = val("tq"), val("tw"), val("tcap"), val("tc")
        tcap.default_value = 1e3
        dth = math.radians(tun["dtheta"])
        a_ = m("SUBTRACT", uu, tun["u_pivot"])
        D_ = m("ADD", m("MULTIPLY", tq, a_), 1.0)
        qb = m("MULTIPLY", tq, v)
        th = m("ARCTANGENT", m("DIVIDE", qb, D_))
        kc = mix(m("DIVIDE", v, m("MULTIPLY", D_, s)), m("DIVIDE", th, dth), tw)
        k = m("ROUND", kc)
        cth = m("COSINE", th)
        G = m("DIVIDE", m("ABSOLUTE", m("ADD", m("DIVIDE", m("SUBTRACT", 1.0, tw), m("MULTIPLY", cth, s)),
                                             m("DIVIDE", m("MULTIPLY", m("MULTIPLY", tw, tq), cth), dth))),
              m("ABSOLUTE", D_))
        dv = m("DIVIDE", m("ABSOLUTE", m("SUBTRACT", kc, k)), G)
        vk = m("MULTIPLY", k, s)
        Sq = m("SQRT", m("ADD", m("MULTIPLY", D_, D_), m("MULTIPLY", qb, qb)))
        rad = m("DIVIDE", m("ADD", m("MULTIPLY", a_, 2.0),
                              m("MULTIPLY", tq, m("ADD", m("MULTIPLY", a_, a_), m("MULTIPLY", v, v)))), m("ADD", Sq, 1.0))
        uu = m("ADD", m("SUBTRACT", uu, a_), rad)
        r_v = m("DIVIDE", Sq, m("MAXIMUM", tq, 1e-9))
        cap_h = m("DIVIDE", m("MULTIPLY", tcap, 0.5), G)
    else:
        k = m("ROUND", m("DIVIDE", v, s))
        vk = m("MULTIPLY", k, s)
        dv = m("ABSOLUTE", m("SUBTRACT", v, vk))
    ak = m("ABSOLUTE", k)
    is_gold = m("SUBTRACT", 1.0, m("MINIMUM", ak, 1.0))
    front = m("ADD", m("ABSOLUTE", vk), m("MULTIPLY", m("SUBTRACT", 1.0, is_gold), cfg["lead"]))
    clk, wpx, sface = val("clk"), val("wpx"), val("sface")
    gth, pa, pt, wb = val("gth"), val("pa"), val("pt"), val("wb")
    sg, gw = val("sg"), val("gw")                     # the gold strand's swell into the cut (strength, width)
    w_line = m("MULTIPLY", wpx, mix(cfg["w_px"], m("MULTIPLY", cfg["gold_px"], gw), is_gold))
    h_line = m("MULTIPLY", w_line, 0.5)
    s_line = mix(cfg["s_line"], m("MULTIPLY", cfg["s_gold"], sg), is_gold)
    if face:
        e = smooth01(m("DIVIDE", m("SUBTRACT", clk, front), cfg["thin"]))
        h0 = m("ADD", s / 2.0, m("MULTIPLY", wpx, 1.0))                      # > half the spacing: solid
        h = mix(h0, h_line, e)
        strength = mix(sface, s_line, e)
        gmix = m("MULTIPLY", is_gold, e)
        vis = None
    else:
        (x0, z0), (x1, z1) = cfg["bbox"]
        qx = m("MINIMUM", m("MAXIMUM", Xg, x0), x1)
        qz = m("MINIMUM", m("MAXIMUM", Zg, z0), z1)
        du = m("ABSOLUTE", m("ADD", m("MULTIPLY", m("SUBTRACT", Xg, qx), d[0]),
                             m("MULTIPLY", m("SUBTRACT", Zg, qz), d[1])))
        rr = mix(cfg["grow_r"], cfg["grow_r_gold"], is_gold)
        t_ = m("ADD", m("ADD", front, cfg["grow0"]), m("MULTIPLY", rr, du))
        t_ = m("ADD", t_, m("MULTIPLY", m("SUBTRACT", 1.0, is_gold), cfg["out0"]))   # the M stripes first, then unfolds
        vis = smooth01(m("DIVIDE", m("SUBTRACT", clk, t_), cfg["vis_soft"]))
        if tun:
            # v12 proof p3: the clock holds at 2.35 m, enough for the upright wall's |k| <= 26 but not for the tunnel's
            # near-horizontal rays (|k| up to 30 = 90 deg / dtheta): they lit only within ~0.25 m of the M's box, a black
            # band with a vertical edge beside V (f206-236). The wall is fully grown by then, so vis is 1 while tq > 0.
            vis = m("MAXIMUM", vis, m("GREATER_THAN", tq, 0.0))
        h, strength, gmix = h_line, s_line, is_gold
    if cap_h is not None:
        h = m("MINIMUM", h, cap_h)
    cover = clamp01(m("ADD", m("DIVIDE", m("SUBTRACT", h, dv), m("MULTIPLY", wpx, cfg["aa_px"])), 0.5))
    # v10 render 3: G scaled per side (screen left, right of the gold strand), so both sides empty from their own frame
    # edge in step; n points to the screen's left when n[0] < 0 (world +x is screen right under camera A)
    gl, gr = cfg.get("gather_side", (1.0, 1.0))
    on_right = m("GREATER_THAN", m("MULTIPLY", k, 1.0 if n[0] >= 0 else -1.0), 0.5)
    gth_all = gth
    side = mix(gl, gr, on_right)
    if cfg.get("gather_even_band"):
        # v11 render 2: near the gold strand both sides are read by count (the strands there are the same distance
        # apart on screen), far out by share of reach (the corners). The side share blends to 1 as G falls from hi to
        # lo, smoothly, so the right side keeps losing about a strand a frame and never holds (G x share is monotone).
        lo_, hi_ = cfg["gather_even_band"]
        side = mix(side, 1.0, smooth01(m("DIVIDE", m("SUBTRACT", hi_, gth_all), hi_ - lo_)))
    gth = m("MULTIPLY", gth, side)
    if cfg.get("gather_even_below"):                 # v11: the last strands on both sides go out together
        gth = m("MAXIMUM", gth, m("MINIMUM", gth_all, cfg["gather_even_below"]))
    gather = m("MAXIMUM", is_gold, clamp01(m("DIVIDE", m("SUBTRACT", gth, ak), cfg["gather_soft"])))
    wn = N.new("ShaderNodeTexWhiteNoise")
    wn.noise_dimensions = "1D"
    Lk(k, wn.inputs["W"])
    ptk = pt
    if cfg.get("packet_k") and cfg.get("packet_spread"):
        # v14 (V42, "Packets at own speeds"): strand k's packets travel at m_k x the speed curve, m_k = 1 + spread x
        # (2 n_k - 1), n_k a second white noise of k (W offset so it is independent of the phase noise)
        wn2 = N.new("ShaderNodeTexWhiteNoise")
        wn2.noise_dimensions = "1D"
        Lk(m("ADD", k, 101.37), wn2.inputs["W"])
        sp_ = float(cfg["packet_spread"])
        ptk = m("MULTIPLY", pt, m("ADD", 1.0 - sp_, m("MULTIPLY", wn2.outputs["Value"], 2.0 * sp_)))
    ph = m("ADD", m("SUBTRACT", m("DIVIDE", uu, cfg["pulse_lambda"]), ptk), wn.outputs["Value"])
    # pulses only dim a strand, from 1 down to 1 - pa (proof p2: 1 + pa cos lifted the red strands past their brand
    # level to R 255 in 12-42 % of the lit px, f130-188)
    if cfg.get("packet_k"):
        # v13 (V41): packets. Along +uu the phase rises, and it falls with time, so the pattern travels toward +uu (up
        # the strand; in the fan, out of V along each ray). Within a wavelength the head is at fr -> 1 (it leads) and the
        # tail exp(-k (1 - fr)) fades behind it; the head's front edge softens over the last 5 % so it does not alias.
        # Level = (1 - pa) + pa x packet: the head reaches the brand level, never more.
        fr = m("FRACT", ph)
        pk = m("MULTIPLY", m("EXPONENT", m("MULTIPLY", m("SUBTRACT", 1.0, fr), -float(cfg["packet_k"]))),
               m("SUBTRACT", 1.0, smooth01(m("DIVIDE", m("SUBTRACT", fr, 0.95), 0.05))))
        pulse = m("ADD", m("SUBTRACT", 1.0, pa), m("MULTIPLY", pa, pk))
        pulse = mix(pulse, 1.0, is_gold)                 # the gold strand is never dimmed (D-40, the thread to the cut)
        if r_v is not None and cfg.get("ring_sigma_px"):
            # the burst: a ring at radius rr (m) from V, ra of the way from the strand's dimmed level to its brand level
            rr_, ra_ = val("rr"), val("ra")
            z_ = m("DIVIDE", m("SUBTRACT", r_v, rr_), m("MULTIPLY", wpx, float(cfg["ring_sigma_px"])))
            zp, zn = m("MAXIMUM", z_, 0.0), m("MINIMUM", z_, 0.0)
            # proof p3: a bare ring read only +1-2 luma at f214; the front is a Gaussian edge and behind it a wake that
            # fades over ring_wake_px toward V, so the light floods out of V and the fan behind the front stays lit
            wk = float(cfg.get("ring_sigma_px")) / float(cfg.get("ring_wake_px") or 1e-3)
            ring = m("MULTIPLY", ra_, m("MULTIPLY", m("EXPONENT", m("MULTIPLY", m("MULTIPLY", zp, zp), -1.0)),
                                        m("EXPONENT", m("MULTIPLY", zn, wk))))
            pulse = m("ADD", pulse, m("MULTIPLY", m("SUBTRACT", 1.0, pulse), ring))
    else:
        pulse = m("SUBTRACT", 1.0, m("MULTIPLY", pa, m("SUBTRACT", 0.5, m("MULTIPLY", 0.5,
                                                                           m("COSINE", m("MULTIPLY", ph, 2.0 * math.pi))))))
    amt = m("MULTIPLY", m("MULTIPLY", strength, cover), m("MULTIPLY", gather, pulse))
    if vis is not None:
        amt = m("MULTIPLY", amt, vis)
    if r_v is not None:                                # v12: the strands fade into V (a dark point, as in v09 f159)
        r0_, r1_ = tun["core_px"]
        amt = m("MULTIPLY", amt, smooth01(m("DIVIDE", m("SUBTRACT", r_v, m("MULTIPLY", wpx, r0_)), m("MULTIPLY", wpx, r1_))))
    # colour: the brand gradient across x (the M's own faces), widening across the wall once the M has gone, deepening
    # toward crimson left of the M; the gold strand mixes to the gold of shot B's first line
    uq = m("DIVIDE", m("ADD", X, cfg["u_off"]), cfg["u_w"])
    ue = mix(uq, m("ADD", 0.5, m("MULTIPLY", m("SUBTRACT", uq, 0.5), cfg["wide_k"])), wb)
    ramp = N.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = MS.RAMP[0][0], (*MS.srgb2lin(MS.RAMP[0][1]), 1)
    els[1].position, els[1].color = MS.RAMP[-1][0], (*MS.srgb2lin(MS.RAMP[-1][1]), 1)
    for pos, hx in MS.RAMP[1:-1]:
        els.new(pos).color = (*MS.srgb2lin(hx), 1)
    Lk(ue, ramp.inputs["Fac"])
    crim = N.new("ShaderNodeMixRGB")
    Lk(clamp01(m("MULTIPLY", ue, -0.8)), crim.inputs["Fac"])
    Lk(ramp.outputs["Color"], crim.inputs[1])
    crim.inputs[2].default_value = (*MS.srgb2lin(cfg["crimson"]), 1)
    base_col = crim.outputs["Color"]
    if cfg.get("wall_ramp"):
        # v11 (D-41): the wall's even hue ramp across world x (fixed on screen while the strands roll through it)
        xl_, xr_ = cfg["wall_x"]
        wr = N.new("ShaderNodeValToRGB")
        we = wr.color_ramp.elements
        stops = cfg["wall_ramp"]
        we[0].position, we[0].color = stops[0][0], (*MS.srgb2lin(stops[0][1]), 1)
        we[1].position, we[1].color = stops[-1][0], (*MS.srgb2lin(stops[-1][1]), 1)
        for pos, hx in stops[1:-1]:
            we.new(pos).color = (*MS.srgb2lin(hx), 1)
        Xc = X
        if tun:                                         # v12: in the tunnel each strand keeps the colour it had upright
            # render 2: by ray, not by line. Below V (D < 0) a line's colour flipped side (critics 10 and 11; MEASURED at
            # f217: left of V red above, orange below), against the Director's v09 f159 (lower left red, lower right
            # orange). sign(D) mirrors the index below V, so each side keeps its own colour and nothing flips at V's
            # horizontal.
            Xc = mix(X, m("ADD", tun["x_pivot"], m("MULTIPLY", m("MULTIPLY", k, m("SIGN", D_)), s * tun["x_sign"])), tc)
        Lk(clamp01(m("DIVIDE", m("SUBTRACT", Xc, xl_), xr_ - xl_)), wr.inputs["Fac"])
        wmix = N.new("ShaderNodeMixRGB")
        Lk(wb, wmix.inputs["Fac"])
        Lk(crim.outputs["Color"], wmix.inputs[1])
        Lk(wr.outputs["Color"], wmix.inputs[2])
        base_col = wmix.outputs["Color"]
    gold = N.new("ShaderNodeMixRGB")
    Lk(gmix, gold.inputs["Fac"])
    Lk(base_col, gold.inputs[1])
    gold.inputs[2].default_value = (*MS.srgb2lin(cfg["gold"]), 1)
    em = N.new("ShaderNodeEmission")
    em.name = "emit"
    Lk(gold.outputs["Color"], em.inputs["Color"])
    Lk(amt, em.inputs["Strength"])
    out = N.new("ShaderNodeOutputMaterial")
    if face and cfg.get("face_opaque"):
        # the face is a copy of the M's solid (walls, back face): opaque, so the gaps between its stripes are black and
        # the back face never shows through them. The same surface as the M (micaf_scene.brand_material: albedo 0,
        # specular 0.35, roughness 0.38), so the rims' and the cut's reflections in it carry through the swap at f104
        bs = N.new("ShaderNodeBsdfPrincipled")
        bs.inputs["Base Color"].default_value = (0, 0, 0, 1)
        bs.inputs["Roughness"].default_value = 0.38
        bs.inputs["Specular"].default_value = 0.35
        Lk(gold.outputs["Color"], bs.inputs["Emission"])
        Lk(amt, bs.inputs["Emission Strength"])
        Lk(bs.outputs[0], out.inputs["Surface"])
        return mat
    tr = N.new("ShaderNodeBsdfTransparent")
    add = N.new("ShaderNodeAddShader")
    Lk(tr.outputs[0], add.inputs[0])
    Lk(em.outputs[0], add.inputs[1])
    Lk(add.outputs[0], out.inputs["Surface"])
    return mat


def comb_meshes(mark_poly, cut_polys, y, outer, hull):
    """V36: CombFace = the M's face polygon; CombOuter = the plane `outer` ((x0, z0), (x1, z1)) minus `hull` (the M's
    outline with its two cuts filled), plus the two cuts. Built with scanfill (bmesh triangle_fill); areas are returned
    for the log (ring + cuts + face = outer)."""
    def poly_area(pp):
        return 0.5 * abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pp, pp[1:] + pp[:1])))

    def mesh_from_loops(name, loops):
        bm = bmesh.new()
        edges = []
        for lp in loops:
            vs = [bm.verts.new(Vector((x, y, z))) for x, z in lp]
            edges += [bm.edges.new((vs[i], vs[(i + 1) % len(vs)])) for i in range(len(vs))]
        bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=edges)
        area = sum(f.calc_area() for f in bm.faces)
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        return bl.link(bpy.data.objects.new(name, me)), area
    xs, zs = [p[0] for p in mark_poly], [p[1] for p in mark_poly]
    bx0, bx1, bz0, bz1 = min(xs), max(xs), min(zs), max(zs)
    face, a_face = mesh_from_loops("CombFace", [mark_poly])
    # the ring: the outer rectangle with the M's outline (its cuts filled: `hull`) as a hole, so ring + cuts + face
    # tile the plane exactly (p1 used the bounding box: a 0.24 % sliver of it was in neither mesh)
    (ox0, oz0), (ox1, oz1) = outer
    ring, a_ring = mesh_from_loops("CombRing", [[(ox0, oz0), (ox1, oz0), (ox1, oz1), (ox0, oz1)], hull])
    cuts = []
    a_cuts = 0.0
    for i, cp in enumerate(cut_polys):
        c_, a_ = mesh_from_loops(f"CombCut{i}", [cp])
        cuts.append(c_)
        a_cuts += a_
    # join ring + cuts into CombOuter
    bpy.ops.object.select_all(action="DESELECT")
    for o_ in [ring] + cuts:
        o_.select_set(True)
    bpy.context.view_layer.objects.active = ring
    bpy.ops.object.join()
    ring.name = ring.data.name = "CombOuter"
    areas = {"face": a_face, "ring": a_ring, "cuts": a_cuts, "outer": (ox1 - ox0) * (oz1 - oz0), "hull": poly_area(hull),
             "box": (bx1 - bx0) * (bz1 - bz0), "face_poly": poly_area(mark_poly),
             "cuts_poly": sum(poly_area(cp) for cp in cut_polys)}
    return face, ring, ((bx0, bz0), (bx1, bz1)), areas


def strand_emanate(posA, d_push, lastbar_px, phi_end, geo):
    """V22 (v06): the Director, "let the strands emanate from the M". The same bundle, rig and beats 3-6 as V13
    (strand_act), but the strands are BORN ON THE MARK: each leaves the M's face at its own point, in the face's colour
    there, and runs out toward the lens (a depth window in the material grows from the face plane to the lens). The
    bundle's axis is camera A's travel, so the camera-attached rig is fixed to the mark while the camera pushes, and the
    vanishing point is the cut's centroid. The first strand leaves T1 in gold; groups follow outward from the cut.
    The lines beyond the mark's plane are revealed as the faces fade (STRAND_FILL). After the crossing the bundle opens
    from the mark's size to the wall's (shape key "spread", radial in the rig) while it turns a quarter about its own
    axis (STRAND_SPIN), so the strands from the face BELOW the cut become the wall, sorted by the face's colour."""
    rnd = random.Random(P.STRAND_SEED)
    fW, L = 50.0 / 36.0, 150.0
    W = geo["W"]
    yaw0 = math.degrees(math.atan2(d_push.x, d_push.y))
    p_aim = math.degrees(math.asin(d_push.z))
    R_d = Matrix.Rotation(math.radians(-yaw0), 3, "Z") @ Matrix.Rotation(math.radians(p_aim), 3, "X")
    a0, a1, sig0 = P.STRAND_SPIN
    if (Matrix.Rotation(math.radians(-sig0), 3, "Y") @ Vector((0, 0, -1))).x > 0:
        sig0 = -sig0                     # the face below the cut must land on the wall's side (rig-local x < 0)
    Rsp = Matrix.Rotation(math.radians(-sig0), 3, "Y")                 # e-frame (about the axis, at birth) -> rig-local

    def sigma(f):
        return sig0 * (1.0 - P.smooth((f - a0) / (a1 - a0)))
    fe = P.STRAND_EMA_T0
    yf = geo["y_face"]

    def e_of(pw):                        # world point -> lateral position about the bundle's axis
        q = R_d.transposed() @ (pw - posA[fe])
        return Vector((q.x, 0.0, q.z))

    def w_of(e):                         # lateral position -> the point where that line meets the face plane
        a, b = R_d @ e, R_d @ Vector((0, 1, 0))
        return posA[fe] + a + b * ((yf - posA[fe].y - a.y) / b.y)
    polys = [geo["mark"]] + geo["cuts"]

    def on_face(x, z, margin=0.006):
        if not inside(geo["mark"], x, z) or any(inside(c, x, z) for c in geo["cuts"]):
            return False
        return all(seg_dist(x, z, ax, az, bx, bz) >= margin
                   for pg in polys for (ax, az), (bx, bz) in zip(pg, pg[1:] + pg[:1]))

    def wfrac():
        return math.exp(rnd.uniform(*[math.log(v) for v in P.STRAND_W]))

    def w_e():                           # screen width at birth (px): the strand is a cone with its apex at the camera
        return math.exp(rnd.uniform(*[math.log(v) for v in P.STRAND_EMA_PX])) / F_PX
    recs = []
    # the first strand: out of the cut at T1 (the opening spark's point), gold
    t1w, aim = geo["T1"], geo["AIM"]
    dv = Vector((t1w.x - aim.x, 0, t1w.z - aim.z)).normalized()
    hp = next(Vector((t1w.x, yf, t1w.z)) + dv * 0.002 * k for k in range(1, 300)
              if on_face(t1w.x + dv.x * 0.002 * k, t1w.z + dv.z * 0.002 * k))
    e = e_of(hp)
    recs.append({"kind": "hair", "pw": hp, "b": Rsp @ e, "fin": Rsp @ e, "we": P.STRAND_EMA_PX[1] / F_PX,
                 "wf": P.STRAND_EMA_PX[1] / F_PX, "ci": "hair"})
    # the wall: leaves the face on a band below the cut; its rig-local final place is v05's (x = -d, z = a d), on the
    # same ray, so the spread is radial and the wall's order across = the face's x order (the brand gradient)
    tries = 0
    while sum(1 for r_ in recs if r_["kind"] == "wall") < P.STRAND_N_WALL:
        tries += 1
        r, a = rnd.uniform(*P.STRAND_WALL_R), rnd.uniform(-0.48, 0.48)
        # V22: the wall leaves a wider fan of the face than it fills (x STRAND_WALL_FAN), so its colours span more of
        # the gradient; the spread narrows the fan back to the wall's (a small swing, not radial)
        de = math.atan(a) * P.STRAND_WALL_FAN
        e = Rsp.transposed() @ (Vector((-math.cos(de), 0.0, math.sin(de))) * r)
        pw = w_of(e)
        if not on_face(pw.x, pw.z):
            continue
        d = math.exp(rnd.uniform(math.log(0.8), math.log(9.0)))
        recs.append({"kind": "wall", "pw": pw, "b": Rsp @ e, "fin": Vector((-d, 0.0, a * d)), "we": w_e(),
                     "wf": max(0.002, wfrac() * d / fW)})
    xs, zs = [p[0] for p in geo["mark"]], [p[1] for p in geo["mark"]]
    n_gap = int(round(P.STRAND_N_RING * 0.3))
    ring_n = 0
    while ring_n < P.STRAND_N_RING - n_gap:            # the burst: anywhere on the face outside the wall's band
        x, z = rnd.uniform(min(xs), max(xs)), rnd.uniform(min(zs), max(zs))
        if not on_face(x, z):
            continue
        pw = Vector((x, yf, z))
        b = Rsp @ e_of(pw)
        if b.x < 0 and abs(b.z) < 0.5 * abs(b.x):
            continue                                   # that wedge is the wall's (as v05)
        rr = math.exp(rnd.uniform(math.log(0.6), math.log(9.0)))
        recs.append({"kind": "ring", "pw": pw, "b": b, "fin": b.normalized() * rr, "we": w_e(),
                     "wf": max(0.002, wfrac() * rr / fW)})
        ring_n += 1
    # the cut opens to the top edge, so no face lies above it: 30 % of the burst leave the top corners and fan into
    # that sector while the bundle opens (the only strands whose spread is not radial)
    top = max(zs)
    corners = {1: (W["VR"].x + 0.01, W["TR"].x - 0.01), -1: (W["TL"].x + 0.01, W["VL"].x - 0.01)}
    while ring_n < P.STRAND_N_RING:
        th = rnd.uniform(math.radians(28), math.radians(152))
        side = 1 if th < math.pi / 2 else -1
        x, z = rnd.uniform(*corners[side]), rnd.uniform(top - 0.14, top - 0.008)
        if not on_face(x, z):
            continue
        pw = Vector((x, yf, z))
        rr = math.exp(rnd.uniform(math.log(0.6), math.log(9.0)))
        recs.append({"kind": "ring", "gap": True, "pw": pw, "b": Rsp @ e_of(pw),
                     "fin": Rsp @ (Vector((math.cos(th), 0, math.sin(th))) * rr), "we": w_e(),
                     "wf": max(0.002, wfrac() * rr / fW)})
        ring_n += 1
    # gold accents: 5 % of the burst leave the cut's edges (the cut's light) instead of the face
    rims_ = [geo["cuts"][0], geo["cuts"][1]]           # VL-VA-T1-VR and B1-T2-B2 (the open sides excluded)
    ring = [r_ for r_ in recs if r_["kind"] == "ring" and not r_.get("gap")]
    for rc in rnd.sample(ring, int(round(P.STRAND_ACCENT * P.STRAND_N_RING))):
        for _t in range(500):
            pts = rnd.choice(rims_)
            i = rnd.randrange(len(pts) - 1)
            u = rnd.random()
            px, pz = (pts[i][0] + u * (pts[i + 1][0] - pts[i][0]), pts[i][1] + u * (pts[i + 1][1] - pts[i][1]))
            q = Vector((px - aim.x, 0, pz - aim.z)).normalized() * 0.012
            if on_face(px + q.x, pz + q.z, 0.004):
                rc["pw"] = Vector((px + q.x, yf, pz + q.z))
                rc["b"] = Rsp @ e_of(rc["pw"])
                rc["fin"] = rc["b"].normalized() * rc["fin"].length
                rc["ci"] = "gold"
                break
    # V35 (v09, the Director: "work on the busting forth of the color bars. streamline it, let it look clean and more
    # professional"): every strand's burst starts where its ray leaves the M's outline, so no strand lies over the
    # face; k = root distance / exit distance from the vanishing point (AIM), both in the face plane. Geometry (b, fin)
    # is unchanged, so the tunnel, the wall and everything after are the same lines.
    edge = getattr(P, "STRAND_BURST_EDGE", None)
    for rc in recs:
        rc["theta"] = math.degrees(math.atan2(rc["pw"].z - aim.z, rc["pw"].x - aim.x))
    if edge:
        def exit_dist(pw):
            d = Vector((pw.x - aim.x, 0.0, pw.z - aim.z))
            r0 = d.length
            u = d / r0
            last, s = r0, r0
            while s < r0 + 2.0:
                s += 0.0015
                if on_face(aim.x + u.x * s, aim.z + u.z * s, 0.0):
                    last = s
            return last, r0
        for rc in recs:
            q, r0 = exit_dist(rc["pw"])
            rc["q_x"] = aim.x + (rc["pw"].x - aim.x) * q / r0
            rc["q_z"] = aim.z + (rc["pw"].z - aim.z) * q / r0
            rc["k"] = 1.0 if (rc["kind"] == "hair" and not edge.get("hair_edge")) else r0 / q
        if edge.get("colour"):
            # the colour is sorted around the M (v08: the face's colour at a random root, so neighbouring rays mixed red
            # and orange) and the gold accents take their place's colour. "exit": the face's colour where the ray leaves
            # it; "angle": the brand gradient by the ray's angle, u = (1 + cos theta) / 2 (red to the left, orange to
            # the right, the middle of the gradient straight down)
            for rc in recs:
                if rc["kind"] == "hair":
                    continue
                u = (geo["uofx"](rc["q_x"]) if edge["colour"] == "exit"
                     else 0.5 + 0.5 * math.cos(math.radians(rc["theta"])))
                rc["ci"] = max(0, min(7, int(u * 8)))
    for rc in recs:
        rc.setdefault("ci", max(0, min(7, int(geo["uofx"](rc["pw"].x) * 8))))
    # groups: the first strand (0), then outward from the cut (distance of the origin from the upper cut's edges)
    cu = geo["cuts"][0]
    others = sorted([r_ for r_ in recs if r_["kind"] != "hair"],
                    key=lambda r_: min(seg_dist(r_["pw"].x, r_["pw"].z, ax, az, bx, bz)
                                       for (ax, az), (bx, bz) in zip(cu, cu[1:] + cu[:1])))
    for i, rc in enumerate(others):
        rc["g"] = 1 + int(i * (P.STRAND_GROUPS - 1) / len(others))
        rc["t0"] = P.STRAND_OPEN0 + P.STRAND_OPEN_STEP * (rc["g"] - 1) + rnd.uniform(0, P.STRAND_OPEN_STEP)
    recs[0]["g"], recs[0]["t0"] = 0, float(fe)
    sweep = getattr(P, "STRAND_BURST_SWEEP", None)
    if sweep:
        # V35 (v09): the strands are born in angular order, a front sweeping both ways around the vanishing point from
        # the angle th0 (None: the first strand's) with an ease-out, f0 -> f1 (v08: groups by distance from the cut plus
        # a random 0-4 f, so neighbours were born up to 28 f apart)
        f0, f1, th0 = sweep
        th0 = recs[0]["theta"] if th0 is None else th0

        def dth(rc):                     # signed angle from th0, -180..180
            return (rc["theta"] - th0 + 180.0) % 360.0 - 180.0
        # each side's front is normalised by that side's own extent, so both fronts finish together at f1
        dmax = {sg: max([abs(dth(rc)) for rc in others if (dth(rc) >= 0) == sg] or [1.0]) for sg in (True, False)}
        for rc in others:
            d_ = dth(rc)
            u = abs(d_) / dmax[d_ >= 0]
            rc["t0"] = f0 + (f1 - f0) * (1.0 - math.sqrt(max(0.0, 1.0 - u)))
    # rig pose per frame (as strand_act, plus the spin about the bundle's own axis)
    dirk = [(f, yaw0 if y is None else y, p_aim if pt == "AIM" else pt) for f, y, pt in P.STRAND_DIR]
    wall_d = sorted(abs(rc["fin"].x) for rc in recs if rc["kind"] == "wall")
    push_d = P.STRAND_PUSH_K * wall_d[len(wall_d) // 2]

    hold = P.STRAND_DIR[1][0]
    path = getattr(P, "STRAND_TURN_PATH", None)

    def rot(f):                          # held exactly on the travel until f146 (Catmull-Rom dipped 1.7 px at f120)
        if path is not None:             # V23 (v07): one monotone path from f143, held exactly before and after
            yw, pt = P.strand_turn(f, yaw0, p_aim)
        else:
            yw, pt = (yaw0, p_aim) if f <= hold else (P.catmull(dirk, f, 1), P.catmull(dirk, f, 2))
        return (Matrix.Rotation(math.radians(-P.strand_roll(f, phi_end)), 3, "Y")
                @ Matrix.Rotation(math.radians(-yw), 3, "Z")
                @ Matrix.Rotation(math.radians(pt), 3, "X")
                @ Matrix.Rotation(math.radians(sigma(f)), 3, "Y"))

    def cam_space(f, p):
        return Vector((0.0, -push_d * P.strand_push(f), 0.0)) + rot(f) @ p

    def proj(q):
        return Vector((160 + F_PX * q.x / q.y, 90 - F_PX * q.z / q.y))
    centre = Vector((160.0, 90.0))
    fref, fcol = P.STRAND_ROLL[1] + 1, P.STRAND_PUSH[0]
    for rc in recs:
        rc["on"] = False
        for f, key in ((fref, ""), (fcol, "_c")):
            q1, q2 = cam_space(f, rc["fin"]), cam_space(f, rc["fin"] + Vector((0, 1, 0)))
            if q1.y > 0.05 and q2.y > 0.05:
                s1, s2 = proj(q1), proj(q2)
                dv_ = (s2 - s1).normalized()
                n = Vector((-dv_.y, dv_.x)) if dv_.x >= 0 else Vector((dv_.y, -dv_.x))
                rc["across" + key] = n.dot(s1 - centre)
                if key == "":
                    rc["d_bar"] = abs(n.dot(s1 - lastbar_px))
                    rc["on"] = abs(rc["across"]) < 160 * abs(n.x) + 90 * abs(n.y) + 2
                else:                    # V29 (v08): also lit on screen when the push starts
                    rc["on_c"] = abs(rc["across_c"]) < 160 * abs(n.x) + 90 * abs(n.y) + 2
    for rc in recs:                      # wall strands that are off screen on the wall appear in the tunnel, not on the face
        if rc["kind"] == "wall" and not rc["on"]:
            rc["t0"], rc["g"] = float(P.STRAND_TUNNEL_T0), P.STRAND_GROUPS - 1
    dens = (edge or {}).get("density")
    if dens:
        # V35 (v09): where the burst's rays crowd (b2: 17 per 10 deg at the lower right against about 10 elsewhere) their
        # overlap clipped to yellow (median hue 38 against the orange's 25). Each strand's light during the burst is
        # scaled by (median density / its density)^p, never above 1; density = a Gaussian kernel (sigma deg) of the
        # burst's strand angles
        bu = [rc for rc in recs if rc["kind"] != "hair" and rc["t0"] < P.STRAND_TUNNEL_T0]
        if dens.get("min_sep"):
            # strands closer in angle than min_sep deg to the last one kept overlap on screen as one thick clipped bar
            # (b4: 9 strands within 2.5 deg at -58, R 255 G 166-195); they join the tunnel at STRAND_TUNNEL_T0 instead,
            # like the off-wall strands, so their lines are unchanged
            kept, last = [], None
            for rc in sorted(bu, key=lambda q: q["theta"]):
                if last is None or rc["theta"] - last >= float(dens["min_sep"]):
                    kept.append(rc)
                    last = rc["theta"]
                else:
                    rc["t0"], rc["thinned"] = float(P.STRAND_TUNNEL_T0), True
            bu = kept
            if dens.get("refill"):
                # they arrive during the crossing instead (behind the clearing faces), interleaved across the angles by
                # the golden ratio so no sector fills at once
                r0, r1 = dens["refill"]
                th_ = sorted((rc for rc in recs if rc.get("thinned")), key=lambda q: q["theta"])
                for i, rc in enumerate(th_):
                    rc["t0"] = r0 + (r1 - r0) * ((i * 0.6180339887) % 1.0)
        sg = float(dens["sigma"])

        def dn(t):
            return sum(math.exp(-0.5 * (((q["theta"] - t + 180.0) % 360.0 - 180.0) / sg) ** 2) for q in bu)
        for rc in bu:
            rc["dens"] = dn(rc["theta"])
        ref = sorted(rc["dens"] for rc in bu)[len(bu) // 2]
        for rc in bu:
            rc["gain"] = min(1.0, (ref / rc["dens"]) ** float(dens["p"]))
    if edge and edge.get("reach_f"):
        # v09 render 4 (both critics of render 3: "the strands grow as a dome, not as rays"; MEASURED with
        # diag/tip_front.py: one reach G puts every tip at the same multiple of its outline's distance, but the frame's
        # edge is about 2x that distance straight down and about 3x at the sides (log m_edge), so rays below crossed
        # the edge 1-3 f after their first light and the side rays 5-7 f, and the side tips formed a front). Each ray gets its own G, so its tip
        # passes the frame's edge reach_f frames after its birth whatever its angle. On screen a ray's tip sits at
        # (1 + G ease) times the outline's distance from the vanishing point, so G = (margin E / o - 1) / ease(reach_f /
        # grow), with o the outline's and E the frame edge's distance from the vanishing point along the ray, on screen,
        # at birth + reach_f (held at f143, the last frame of the fixed vanishing point; camera A looks along +y with no
        # rotation, the pinhole of plan_qc.project).
        nf_, mg_ = float(edge["reach_f"]), float(edge.get("reach_margin", 1.05))
        g_lo, g_hi = edge.get("G_range", (1.0, 40.0))
        u_ = min(1.0, nf_ / float(edge.get("grow", P.STRAND_GROW)))
        ge_n = 1.0 - (1.0 - u_) ** 2

        def scr(p_, f_):
            d_ = p_ - posA[f_]
            return 160.0 + F_PX * d_.x / d_.y, 90.0 - F_PX * d_.z / d_.y
        aimw = Vector((aim.x, yf, aim.z))
        for rc in recs:
            if "q_z" not in rc:
                continue
            f_ = min(int(round(rc["t0"] + nf_)), 143)
            vx, vy = scr(aimw, f_)
            ex, ey = scr(Vector((rc["q_x"], yf, rc["q_z"])), f_)
            o_ = math.hypot(ex - vx, ey - vy)
            if o_ < 1e-6:
                rc["G"] = float(g_hi)
                continue
            dx, dy = (ex - vx) / o_, (ey - vy) / o_
            ts = [t for t in ((320.0 - vx) / dx if dx > 1e-9 else None, -vx / dx if dx < -1e-9 else None,
                              (180.0 - vy) / dy if dy > 1e-9 else None, -vy / dy if dy < -1e-9 else None)
                  if t is not None]
            rc["m_edge"] = min(ts) / o_
            rc["G"] = min(float(g_hi), max(float(g_lo), (mg_ * rc["m_edge"] - 1.0) / ge_n))
    # going out (beat 6), as strand_act
    G0, G1 = P.STRAND_GATHER
    gall = getattr(P, "STRAND_GATHER_ALL", False)   # V29 (v08): v07 scheduled only the strands on screen at fref; the
    #                                                 rest of the lit wall defaulted to G0 (-38 % of the light at f186)
    on_d = sorted([rc for rc in recs if rc["kind"] == "wall" and (rc["on"] or (gall and rc.get("on_c")))],
                  key=lambda r_: -r_.get("d_bar", 0.0))
    n_last = getattr(P, "STRAND_LAST_N", 0)
    last8 = []
    if n_last:
        # V25 (v07): the n_last strands nearest the gold strand's line, among those the push does not cut before their
        # turn, go out one a frame from STRAND_LAST_T1 (v06: the last 10 went out together at f195)
        def t_cut(rc):
            for f in range(P.STRAND_PUSH[0], P.STRAND_PUSH[1] + 1):
                if abs(rc["fin"].x) - push_d * P.strand_push(f) < 0.4 * abs(rc["fin"].x):
                    return f - P.STRAND_FADE_OUT
            return 1e9
        ok = [rc for rc in on_d if rc["on"] and t_cut(rc) >= P.STRAND_LAST_T1 + n_last]   # on screen at the join
        last8 = sorted(ok, key=lambda r_: r_["d_bar"])[:n_last][::-1]       # farthest of them first
        for k, rc in enumerate(last8):
            rc["t1"] = float(P.STRAND_LAST_T1 + k)
        on_d = [rc for rc in on_d if all(rc is not q for q in last8)]
    for i, rc in enumerate(on_d):
        rc["t1"] = G0 + (G1 - G0) * i / max(1, len(on_d) - 1)
    for rc in recs:
        rc.setdefault("t1", G0 if rc["kind"] == "wall" else (166.0 if rc["kind"] == "hair" else 170.0))
        if rc["kind"] == "wall":
            for f in range(P.STRAND_PUSH[0], P.STRAND_PUSH[1] + 1):
                if abs(rc["fin"].x) - push_d * P.strand_push(f) < 0.4 * abs(rc["fin"].x):
                    rc["cap"] = f - P.STRAND_FADE_OUT
                    rc["t1"] = min(rc["t1"], rc["cap"])
                    break
    ga = getattr(P, "STRAND_GATHER_SHAPE", 0.0)
    if ga and len(on_d) > 1:
        # V29 (v08): a schedule linear in count takes the same number of strands each frame, so each frame takes a
        # larger share of what is left (v08 proof g1: -19, -20, -34, -50, -42 %). Front-loaded instead, so the count
        # left falls by about the same share each frame (e^(-a/6) for a 6-frame gather):
        # t(i) = G0 + (G1 - G0) (-ln(1 - (1 - e^-a) i / (N - 1)) / a), in the order the strands already go out (after
        # the push's cuts), and never later than a strand's cut. (Proof g2 used the concave inverse by mistake: 44 of
        # 118 strands in f191, -73 % at f192.)
        order = sorted(range(len(on_d)), key=lambda j: (on_d[j]["t1"], j))
        nn = len(order) - 1
        for i, j in enumerate(order):
            t = G0 + (G1 - G0) * (-math.log(1.0 - (1.0 - math.exp(-ga)) * i / nn) / ga)
            on_d[j]["t1"] = min(t, on_d[j].get("cap", 1e9))
    # the depth window: the face plane's View Z (camera A looks along +y) and the far limit (the fill)
    fa, fb = P.STRAND_FILL
    face_z = {f: yf - posA[f].y for f in A_FR}
    far_z = {}
    for f in A_FR:
        u = min(1.0, max(0.0, (f - fa) / (fb - fa)))
        far_z[f] = face_z[f] + 0.002 if u <= 0 else (1000.0 if u >= 1 else face_z[f] + 0.02 * (50000.0 ** u))
    ema = (P.STRAND_GROW, face_z, far_z, P.STRAND_NEAR, {f: P.keys(P.STRAND_REACH, f) for f in A_FR})
    if edge:                                                          # V35 (v09): reach keys = the hand-over
        ema = ema[:4] + ({f: P.keys(edge["open"], f) for f in A_FR}, edge)
    cols = {ci: ramp_lin((ci + 0.5) / 8) for ci in range(8)}
    cols["gold"] = cols["hair"] = P.STRAND_EMA_GOLD
    strs = {ci: P.STRAND_STR * P.STRAND_STR_C[ci] for ci in range(8)}
    strs["gold"], strs["hair"] = P.STRAND_STR * 1.0, P.STRAND_EMA_HAIR_STR
    pulse = None
    if hasattr(P, "PULSE_A"):                                         # V23 (b) (v07)
        rph = random.Random(P.PULSE_SEED)                             # its own stream: the layout above is unchanged
        for rc in recs:
            rc["ph"] = rph.random()
        pulse = (P.PULSE_LAMBDA, {f: P.keys(P.PULSE_A, f) for f in A_FR},
                 {f: (posA[f] - posA[A_FR[0]]).dot(d_push) for f in A_FR})
    mats = {k: window_material(f"Strand_mat{k}", cols[k], strs[k], P.STRAND_FADE_IN if k != "hair" else 3.0,
                               P.STRAND_FADE_OUT, falloff=P.STRAND_FALLOFF_E, emanate=ema, pulse=pulse) for k in cols}
    rig = bl.link(bpy.data.objects.new("StrandRig", None))
    objs = []
    for key in cols:
        mine = [rc for rc in recs if rc["ci"] == key]
        if not mine:
            continue
        bm = bmesh.new()
        uv = bm.loops.layers.uv.new("tw")
        uvp = bm.loops.layers.uv.new("ph") if pulse is not None else None
        uvk = bm.loops.layers.uv.new("ks") if edge else None
        uvg = bm.loops.layers.uv.new("kg") if (edge and edge.get("reach_f")) else None
        finals = []
        for rc in mine:
            hf = rc["wf"] / 2
            vs = []
            for yy in (-L, 0.0, L):                    # birth: a cone, width = we * |y| (constant on screen)
                he = rc["we"] * abs(yy) / 2
                for cx, cz in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    vs.append(bm.verts.new((rc["b"].x + cx * he, yy, rc["b"].z + cz * he)))
                    finals.append(Vector((rc["fin"].x + cx * hf, yy, rc["fin"].z + cz * hf)))
            for seg in (0, 4):
                for k in range(4):
                    fc = bm.faces.new([vs[seg + k], vs[seg + (k + 1) % 4], vs[seg + 4 + (k + 1) % 4], vs[seg + 4 + k]])
                    for lp in fc.loops:
                        lp[uv].uv = (rc["t0"], rc["t1"])
                        if uvp is not None:
                            lp[uvp].uv = (rc["ph"], 0.0)
                        if uvk is not None:
                            lp[uvk].uv = (rc["k"], rc.get("gain", 1.0))
                        if uvg is not None:
                            lp[uvg].uv = (rc.get("G", float(edge["G"])), 0.0)
        me = bpy.data.meshes.new(f"Strands_{key}")
        bm.to_mesh(me)
        bm.free()
        o = bl.link(bpy.data.objects.new(f"Strands_{key}", me))
        o.data.materials.append(mats[key])
        o.parent = rig
        o.shape_key_add(name="Basis")
        kb = o.shape_key_add(name="spread", from_mix=False)
        for i, pf in enumerate(finals):
            kb.data[i].co = pf
        sa, sb = P.STRAND_SPREAD
        for f in range(sa - 1, sb + 2):
            kb.value = P.smooth((f - sa) / (sb - sa))
            kb.keyframe_insert("value", frame=f)
        objs.append(o)
    bl.bake(rig, A_FR, lambda f: {"loc": posA[f] + Vector((0.0, -push_d * P.strand_push(f), 0.0)),
                                  "rot": rot(f).to_quaternion()})
    vp = {}
    for f in range(P.STRAND_VIS[0], P.STRAND_VIS[1] + 1):
        d = rot(f) @ Vector((0, 1, 0))
        vp[f] = [round(160 + F_PX * d.x / d.y, 1), round(90 - F_PX * d.z / d.y, 1)] if d.y > 1e-4 else None

    def spearman(a, b):
        ra = {v: i for i, v in enumerate(sorted(range(len(a)), key=lambda k: a[k]))}
        rb = {v: i for i, v in enumerate(sorted(range(len(b)), key=lambda k: b[k]))}
        n = len(a)
        return 1 - 6 * sum((ra[i] - rb[i]) ** 2 for i in range(n)) / (n * (n * n - 1)) if n > 2 else None
    wc = [rc for rc in recs if rc["kind"] == "wall" and "across_c" in rc]
    log = {"mode": "emanate (V22)", "n": len(recs), "n_on_wall": sum(1 for rc in recs if rc["kind"] == "wall" and rc["on"]),
           "push_d": round(push_d, 3), "yaw0": round(yaw0, 2), "pitch_aim": round(p_aim, 2), "spin0": sig0,
           "phi_end": round(phi_end, 2), "lastbar_px": [round(lastbar_px.x, 1), round(lastbar_px.y, 1)], "vp_px": vp,
           "first_strand_origin": [round(v, 4) for v in hp], "n_gap": n_gap,
           "groups": {g: sum(1 for rc in recs if rc.get("g") == g) for g in range(P.STRAND_GROUPS)},
           "group_t0": {g: round(min(rc["t0"] for rc in recs if rc.get("g") == g), 1) for g in range(P.STRAND_GROUPS)},
           "colours": {str(k): sum(1 for rc in recs if rc["ci"] == k) for k in cols},
           "wall_u": [round(min(geo["uofx"](rc["pw"].x) for rc in recs if rc["kind"] == "wall"), 3),
                      round(max(geo["uofx"](rc["pw"].x) for rc in recs if rc["kind"] == "wall"), 3)],
           "wall_spearman_x_vs_across_f184": round(spearman([rc["pw"].x for rc in wc], [rc["across_c"] for rc in wc]), 3),
           "origins_on_face": all(on_face(rc["pw"].x, rc["pw"].z, 0.0) for rc in recs),
           "tries_wall": tries, "gather_t1": sorted(round(rc["t1"], 1) for rc in on_d),
           # v08 diagnostics: each scheduled wall strand, in its out order (d_bar None = no screen distance at fref)
           "gather_detail": [{"t1": round(rc["t1"], 2), "d_bar": (round(rc["d_bar"], 1) if "d_bar" in rc else None),
                              "on": rc["on"], "on_c": rc.get("on_c"), "cap": rc.get("cap"),
                              "across_c": (round(rc["across_c"], 1) if "across_c" in rc else None)}
                             for rc in sorted(on_d, key=lambda r_: r_["t1"])]}
    if edge or sweep:                                                 # v09 (V35)
        burst = [rc for rc in recs if rc["t0"] < P.STRAND_TUNNEL_T0]
        log["v09"] = {"edge": {k: v for k, v in (edge or {}).items()}, "sweep": sweep,
                      "n_burst": len(burst), "n_thinned": sum(1 for rc in recs if rc.get("thinned")),
                      "k": ([round(min(rc["k"] for rc in recs), 3),
                             round(sorted(rc["k"] for rc in recs)[len(recs) // 2], 3),
                             round(max(rc["k"] for rc in recs), 3)] if edge else None),
                      "theta_hist_10deg": {str(b_): sum(1 for rc in burst if int((rc["theta"] + 180) // 10) * 10 - 180 == b_)
                                           for b_ in range(-180, 180, 10)},
                      "t0_range": [round(min(rc["t0"] for rc in burst), 1), round(max(rc["t0"] for rc in burst), 1)],
                      "hair_theta": round(recs[0]["theta"], 1),
                      "G": ([round(min(rc["G"] for rc in recs if "G" in rc), 2),
                             round(sorted(rc["G"] for rc in recs if "G" in rc)[sum(1 for rc in recs if "G" in rc) // 2], 2),
                             round(max(rc["G"] for rc in recs if "G" in rc), 2)]
                            if any("G" in rc for rc in recs) else None),
                      "strands": [{"kind": rc["kind"], "theta": round(rc["theta"], 2), "k": round(rc.get("k", 1.0), 4),
                                   "ci": rc["ci"], "t0": round(rc["t0"], 2), "t1": round(rc["t1"], 2),
                                   "we_px": round(rc["we"] * F_PX, 2), "gain": round(rc.get("gain", 1.0), 3),
                                   "G": round(rc["G"], 2) if "G" in rc else None,
                                   "m_edge": round(rc["m_edge"], 3) if "m_edge" in rc else None} for rc in recs]}
    if path is not None or last8 or pulse is not None:               # v07
        log["v07"] = {"turn_path": P.STRAND_TURN_PATH,
                      "turn_deg": {f: [round(v, 2) for v in P.strand_turn(f, yaw0, p_aim)] for f in range(141, 176)},
                      "last8_t1": [rc["t1"] for rc in last8], "last8_d_bar": [round(rc["d_bar"], 1) for rc in last8],
                      "pulse": [P.PULSE_LAMBDA, P.PULSE_A] if pulse is not None else None,
                      "travel_f146": round(pulse[2][146], 3) if pulse is not None else None}
    return objs, rig, log


def poly_inward(pts):
    """Inward unit normals (x-z) of each edge of a polygon given as world Vectors."""
    a2 = sum(p.x * q.z - q.x * p.z for p, q in zip(pts, pts[1:] + pts[:1]))
    out = []
    for p, q in zip(pts, pts[1:] + pts[:1]):
        d = q - p
        n = Vector((-d.z, 0, d.x)) if a2 > 0 else Vector((d.z, 0, -d.x))
        out.append(n.normalized())
    return out


def rim_object(name, pts, w_basis, keyed, mat, skip=()):
    """V1-a / V5: a rim of light = one quad per polygon edge, from the edge `w_basis` m inward. `keyed`: {shape key
    name: (pts, width)} for shape keys (same topology), e.g. a wider rim or the Bridge's thin bar. `skip`: edge indices
    left dark (a cut's open side on the block's outline: sparse proof v04, a lit top edge drew a white bar across the
    frame at f138-142)."""
    def quads_for(pp, w):
        ns = poly_inward(pp)
        return [[p, q, q + n * w, p + n * w] for i, ((p, q), n) in enumerate(zip(zip(pp, pp[1:] + pp[:1]), ns))
                if i not in skip]
    bm = bmesh.new()
    for qd in quads_for(pts, w_basis):
        bm.faces.new([bm.verts.new(p) for p in qd])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    o.data.materials.append(mat)
    o.shape_key_add(name="Basis")
    kbs = {}
    for kname, (kp, kw) in keyed.items():
        kb = o.shape_key_add(name=kname)
        flat = [p for qd in quads_for(kp, kw) for p in qd]
        for i, p in enumerate(flat):
            kb.data[i].co = p
        kbs[kname] = kb
    return o, kbs


def strip(name, start, end, width, inward, y, hexcol):
    """Hairline: unit-length quad from `start` toward `end` (world), offset `inward` m into the cut; its length is
    animated with scale.x (the object's local x runs along the edge)."""
    d = end - start
    L = d.length
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    for vx, vz in ((0, -width / 2), (1, -width / 2), (1, width / 2), (0, width / 2)):
        bm.verts.new((vx, 0, vz))
    bm.faces.new(bm.verts)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    perp = Vector((-d.z, 0, d.x)).normalized()
    o.location = start + perp * inward + Vector((0, y, 0))
    o.rotation_euler = (0, math.atan2(-d.z, d.x), 0)
    o.data.materials.append(MS.emit_material(name + "_mat", hexcol, 0.0))
    o["length"] = L
    return o


def dot(name, loc, radius, hexcol):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=radius)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    o.location = loc
    o.data.materials.append(MS.emit_material(name + "_mat", hexcol, 0.0))
    return o


def path_point(pts, u):
    """Point at arc-length fraction u along a polyline."""
    segs = [(a, b, (b - a).length) for a, b in zip(pts, pts[1:])]
    tot = sum(s[2] for s in segs)
    t = max(0.0, min(1.0, u)) * tot
    for a, b, ln in segs:
        if t <= ln:
            return a + (b - a) * (t / ln if ln else 0)
        t -= ln
    return pts[-1].copy()


def empty(name, loc):
    o = bl.add_empty(name, location=loc, size=0.02)
    return o


def matte(name, corners, y, size=(14.0, 10.0)):
    """Black, opaque plane at depth y with a hole = the mark's rectangle (corners TL, TR, BR, BL in world x/z), so the
    light behind the mark is seen only through the cut, the gaps between pieces and the open keystone slot."""
    cx = sum(c.x for c in corners) / 4
    cz = sum(c.z for c in corners) / 4
    hw, hh = size[0] / 2, size[1] / 2
    outer = [Vector((cx - hw, y, cz + hh)), Vector((cx + hw, y, cz + hh)), Vector((cx + hw, y, cz - hh)),
             Vector((cx - hw, y, cz - hh))]
    inner = [Vector((c.x, y, c.z)) for c in corners]
    bm = bmesh.new()
    vo = [bm.verts.new(p) for p in outer]
    vi = [bm.verts.new(p) for p in inner]
    for k in range(4):
        bm.faces.new([vo[k], vo[(k + 1) % 4], vi[(k + 1) % 4], vi[k]])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bl.link(bpy.data.objects.new(name, me))
    o.data.materials.append(MS.emit_material(name + "_mat", "#000000", 0.0))
    return o


def add_closed_key(obj, a, b, inward):
    """Shape key "closed": every vertex of a cut card moved onto its hairline (the segment a->b, offset `inward` into
    the cut, as strip() places it). Value 1 = closed (a line), 0 = the card's full shape."""
    obj.shape_key_add(name="Basis")
    k = obj.shape_key_add(name="closed")
    d = b - a
    perp = Vector((-d.z, 0, d.x)).normalized()
    M, Mi = obj.matrix_world, obj.matrix_world.inverted()
    for i, v in enumerate(obj.data.vertices):
        p = M @ v.co
        t = max(0.0, min(1.0, (p - a).dot(d) / d.length_squared))
        q = a + d * t + perp * inward
        k.data[i].co = Mi @ Vector((q.x, p.y, q.z))
    return k


# ------------------------------------------------------------------ build
def build():
    bl.reset(fps=P.FPS, frame_start=1, frame_end=P.F_END)
    sc = bpy.context.scene
    ids = MS.build_identity()
    one, pieces = ids["one"], {o.name: o for o in ids["pieces"]}
    C, W = MS.C, MS.W
    # --- key points (world) ---
    ys = [p[1] for p in MS._MARK]
    MC = MS.world(((MS.XL + MS.XR) / 2, (max(ys) + min(ys)) / 2))     # mark centre
    P0 = Vector((MC.x, -MS.D, MC.z))                                   # opening camera: mark centred, lock-up size
    LOCK = Vector((0.0, -MS.D, MS.ZC))
    T1, T2 = W["T1"], W["T2"]
    notch = [(W[k].x, W[k].z) for k in MS.CUTS["CutUpper"]]
    ax_, az_ = poly_centroid(notch)
    AIM = Vector((ax_, 0.0, az_))                                      # P2: the push aims at the notch's centroid
    AIM_B = (T1 + T2) / 2                                              # a point on the Bridge band's centre line
    mark_poly = [(W2.x, W2.z) for W2 in (MS.world(p) for p in MS._MARK)]

    def uofx(x):                                                       # brand gradient coordinate of a world x
        return (x + MS.CX_M - MS.XL) / MS.MARK_W_M
    # keystone axis: bisector of the two slashes (upper slash S1->T1, lower slash T2->S2), pointing up the slot
    u_key = ((W["T1"] - W["S1"]).normalized() + (W["S2"] - W["T2"]).normalized()).normalized()
    nb = Vector((-u_key.z, 0, u_key.x))
    # --- materials ---
    matA = MS.brand_material("MarkA")
    one.data.materials.append(matA)
    matP = {}
    for n, o in pieces.items():
        matP[n] = MS.brand_material("MarkB_" + n)                       # v03: each piece fills on its own clock
        o.data.materials.append(matP[n])
    letters = []
    for o in ids["micaf"]:
        o.data.materials.append(MS.emit_material("Type_" + o.name, MS.MICAF_C, 0.0))
        letters.append(o)
    for o in ids["studios"]:
        o.data.materials.append(MS.emit_material("Type_" + o.name, MS.STUDIOS_C, 0.0))
        letters.append(o)
    cut_u, cut_l = ids["cuts"]
    for o in ids["cuts"]:                       # additive, so the light behind the mark shows through the cut
        o.data.materials.append(additive_material(o.name + "_mat", MS.CUT_STRIKE, 0.0))
    spark = dot("Spark", T1 + Vector((0, -0.004, 0)), 0.0045, "#FFF6E8")
    hair_u = strip("HairU", T1, W["VR"], 0.008, 0.006, -0.003, MS.CUT_STRIKE)
    hair_l = strip("HairL", T2, W["B1"], 0.008, 0.006, -0.003, MS.CUT_STRIKE)
    key_u = add_closed_key(cut_u, T1, W["VR"], 0.006)
    key_l = add_closed_key(cut_l, T2, W["B1"], 0.006)
    for kb, win, wh in ((key_u, P.TEAR_U, "U"), (key_l, P.TEAR_L, "L")):
        for f in ALL:
            kb.value = max(P.tear_closed(f, win), P.cut_closed(f, wh))   # the tear opens it; V4: the exit closes it
            kb.keyframe_insert("value", frame=f)
    # V8-a: each cut's interior clears as an iris from its own centroid (shot A); shot B keeps the mask open (radius < 0)
    iris = {}
    for o, names in ((cut_u, MS.CUTS["CutUpper"]), (cut_l, MS.CUTS["CutLower"])):
        cen = sum((W[k] for k in names), Vector()) / len(names)
        rmax = max((W[k] - cen).length for k in names)
        soft = 0.12 * rmax
        em = o.data.materials[0].node_tree.nodes["emit"]
        thr_i, lvl_i = add_iris(o.data.materials[0], em.inputs["Strength"], cen, soft)
        iris[o.name] = (thr_i, lvl_i, -soft, rmax + soft, rmax)
    depth = ids["depth"]
    mte = matte("Matte", [W["TL"], W["TR"], W["BR"], W["BL"]], depth + 0.003)
    glint = quads_object("Glint", [quad(Vector((0, 0, 0)), 0.0, P.GLINT_LEN, P.GLINT_W)], [(0.0, 1e4)],
                         additive_material("Glint_mat", MS.CUT_STRIKE, 0.0))
    t_ = (C["VA"][1] - C["T1"][1]) / (C["VR"][1] - C["T1"][1])
    x_edge = C["T1"][0] + t_ * (C["VR"][0] - C["T1"][0])
    PT = MS.world(((C["VA"][0] + x_edge) / 2, C["VA"][1]))           # the throat (v02's aim), for the glint path
    top_mid = MS.world(((C["VL"][0] + C["VR"][0]) / 2, C["VL"][1] - 0.012), -0.003)
    path_u = [top_mid, PT + Vector((0, -0.003, 0)), (PT + (T1 - PT) * 0.85) + Vector((0, -0.003, 0))]
    bot_mid = MS.world(((C["B1"][0] + C["B2"][0]) / 2, C["B1"][1] + 0.012), -0.003)
    path_l = [T2 + (bot_mid - T2) * 0.08 + Vector((0, -0.003, 0)), bot_mid]
    # --- cameras (before the bars: V2 picks the last bars by what camera A sees) ---
    lam = P.cam_a_lambda(MS.D)
    v10_log = None
    if getattr(P, "COMB_ON", False):
        # V36 (v10): camera A keeps its push line and aim but stops short of the M, at the distance where the comb's
        # gold strand (the bridge's centre line, AIM_B along u_key, at COMB_Y) projects onto shot B's first line
        # (BridgeStrand, the same line at y -0.0035, seen from camera B at the cut). Both cameras are unrotated, so the
        # angle already matches; the offset of the line from the frame's centre fixes the distance (one equation).
        nB = Vector((-u_key.z, 0.0, u_key.x))
        cB0 = T1 + (LOCK - T1) * P.cam_b_g(P.CUT)
        ratio = (AIM_B - cB0).dot(nB) / (-0.0035 - cB0.y)                 # shot B's line offset / F_PX
        a_, b_ = (AIM_B - AIM).dot(nB), (P0 - AIM).dot(nB)
        lam_end = (a_ - ratio * P.COMB_Y) / (b_ + ratio * MS.D)
        lam = (P.cam_a_lambda_v13 if hasattr(P, "cam_a_lambda_v13") else
               P.cam_a_lambda_v12 if hasattr(P, "cam_a_lambda_v12") else
               P.cam_a_lambda_v11 if hasattr(P, "cam_a_lambda_v11") else P.cam_a_lambda_v10)(MS.D, lam_end)
        v10_log = {"lam_end": lam_end, "d_end_m": lam_end * MS.D, "line_offset_px_B": ratio * F_PX,
                   "cam_b_at_cut": list(cB0), "d_m": {f: round(lam[f] * MS.D, 5) for f in A_FR}}
    posA = {f: AIM + (P0 - AIM) * lam[f] for f in A_FR}
    posB = {f: T1 + (LOCK - T1) * P.cam_b_g(f) for f in B_FR}
    # --- shot A light: the shred (beat 5) and the bar field (beats 6-7) ---
    d_push = (AIM - P0).normalized()                                   # camera A's travel
    shred_objs, shred_in = shred_field(mark_poly, 340, 5, uofx)
    bar_objs, bar_tiers = (bar_field(P.BAR_N, 13, AIM, d_push, depth + 0.012, 7.0, 0.07, posA)
                           if getattr(P, "BAR_ON", True) else ([], {}))
    # --- V1-a / V3: rims of light on both cuts, held at RIM_PX on screen ---
    RIM_Y, W_MIN, W_MAX = -0.0035, 0.0002, 0.04
    rims, rim_keys = [], []
    for cname in ("CutUpper", "CutLower"):
        pts = [Vector((W[k].x, RIM_Y, W[k].z)) for k in MS.CUTS[cname]]
        ro, kb = rim_object("Rim" + cname[3], pts, W_MIN, {"wide": (pts, W_MAX)},
                            additive_material("Rim" + cname[3] + "_mat", MS.CUT_STRIKE, 0.0),
                            skip=(len(pts) - 1,))           # VR->VL (top) / B2->B1 (bottom): the open side
        rims.append(ro)
        rim_keys.append(kb["wide"])
    rim_tint = []
    if getattr(P, "COMB_ON", False) and getattr(P, "RIM_TINT_A", None):
        rim_tint = [tint_rim_material(ro.data.materials[0], MS.CX_M - MS.XL, MS.MARK_W_M) for ro in rims]

    def rim_w(f):
        cam = posA[f] if f < P.CUT else posB[f]
        dist = RIM_Y - cam.y
        return P.RIM_PX * (36.0 / 50.0) * dist / 320.0
    for kb in rim_keys:
        for f in ALL:
            kb.value = max(0.0, min(1.0, (rim_w(f) - W_MIN) / (W_MAX - W_MIN)))
            kb.keyframe_insert("value", frame=f)
    camA = MS.lockup_camera("CamA")
    camB = MS.lockup_camera("CamB")
    bl.bake(camA, A_FR, lambda f: {"loc": posA[f]})
    bl.bake(camB, B_FR, lambda f: {"loc": posB[f]})
    for name, cam, f in (("A", camA, 1), ("B", camB, P.CUT)):
        m = sc.timeline_markers.new(name, frame=f)
        m.camera = cam
    sc.camera = camA
    # --- the Bridge made of light (shot B) and the last bar (shot A) ---
    bpoly = [C[k] for k in MS.PIECES["Bridge"]]
    blight = MS._flat("BridgeLight", bpoly, y=-0.003)
    blight.data.materials.append(additive_material("BridgeLight_mat", P.BRIDGE_C, 0.0))
    blight.shape_key_add(name="Basis")
    kthin = blight.shape_key_add(name="thin")
    thin_pts = []
    for i, v in enumerate(blight.data.vertices):
        w = (v.co - AIM_B).dot(nb)
        kthin.data[i].co = v.co - nb * w * (1 - P.THIN_K)
        thin_pts.append(kthin.data[i].co.copy())
    for f in range(P.CUT - 1, P.BRIDGE_THIN[1] + 3):
        kthin.value = P.thin(f)
        kthin.keyframe_insert("value", frame=f)
    cA, cB = posA[P.CUT - 1], posB[P.CUT]
    kk = P.LAST_BAR_D / (thin_pts[0].y - cB.y)                         # homothety about each camera: same pixels
    bridge_strand = None
    join_log = None
    if getattr(P, "LAST_STRAND", False):
        # V21 (v06): the strand left before the cut is a thin, untapered strand running edge to edge like the wall's
        # (v05: a tapered blade, the Bridge's thinned shape, static f195-199, which both critics read as another
        # object). Shot B opens on the same strand (BridgeStrand); its ends draw in to the Bridge's length while the
        # Bridge widens (BRIDGE_THIN). Shot A's LastBar is that strand's f199 shape scaled about each camera (same px).
        y_s = -0.0035
        ws = P.LAST_STRAND_PX * (AIM_B.y - cB.y) / F_PX
        sb = [(Vector((v.co.x, 0, v.co.z)) - Vector((AIM_B.x, 0, AIM_B.z))).dot(u_key) for v in blight.data.vertices]
        c0 = Vector((AIM_B.x, y_s, AIM_B.z))

        def strip_pts(s0, s1, w):
            return [c0 + u_key * s + nb * (sg * w / 2) for s, sg in ((s0, -1), (s1, -1), (s1, 1), (s0, 1))]
        long_pts = strip_pts(-P.LAST_STRAND_HALF, P.LAST_STRAND_HALF, ws)
        short_pts = strip_pts(min(sb), max(sb), ws)
        join_log = None
        if hasattr(P, "BRIDGE_DRAW_IN"):
            # v12 (V39): the strand draws in to where its own axis meets the keystone's base (S1-B1) and top (VR-S2);
            # v11 drew it in to the Bridge's extreme corners, so its lower end stood below the base (S1 is lower)
            def axis_hit(p_, q_):
                ex, ez = q_.x - p_.x, q_.z - p_.z
                den = u_key.x * (-ez) - u_key.z * (-ex)
                rx, rz = p_.x - c0.x, p_.z - c0.z
                return (rx * (-ez) - rz * (-ex)) / den
            s_base, s_top = axis_hit(W["S1"], W["B1"]), axis_hit(W["VR"], W["S2"])
            short_pts = strip_pts(s_base, s_top, ws)
            # the lower end starts BRIDGE_DRAW_MARGIN_PX past the frame's edge at the cut (camera B), so the first frame
            # of shot B is the same edge-to-edge line, and draws in on a minimum-jerk curve
            def lower_end(kv):
                return c0 + u_key * (-P.LAST_STRAND_HALF + kv * (s_base + P.LAST_STRAND_HALF))

            def outside_px(kv):
                q_ = screen(cB, lower_end(kv))
                return max(-q_[0], q_[0] - 320.0, -q_[1], q_[1] - 180.0)
            lo_, hi_ = 0.0, 1.0
            assert outside_px(hi_) < 0, "the keystone's base must be in frame at the cut"
            for _ in range(60):
                mid_ = (lo_ + hi_) / 2
                lo_, hi_ = (mid_, hi_) if outside_px(mid_) > P.BRIDGE_DRAW_MARGIN_PX else (lo_, mid_)
            k0_draw = lo_
            join_log = {"s_base": s_base, "s_top": s_top, "s_min_corner": min(sb), "s_max_corner": max(sb),
                        "k0": k0_draw, "outside_px_at_cut": outside_px(k0_draw),
                        "base_px_at_cut": list(screen(cB, lower_end(1.0))[:2]),
                        "top_px_at_cut": list(screen(cB, c0 + u_key * s_top)[:2])}
        bridge_strand = quads_object("BridgeStrand", [long_pts], [(0.0, 1e4)],
                                     additive_material("BridgeStrand_mat", P.BRIDGE_C, 0.0))
        bridge_strand.shape_key_add(name="Basis")
        kr = bridge_strand.shape_key_add(name="draw_in")
        for i, p in enumerate(short_pts):
            kr.data[i].co = p
        for f in range(P.CUT - 1, P.BRIDGE_THIN[1] + 3):
            kr.value = (k0_draw + (1.0 - k0_draw) * P.draw_in_u(f)) if join_log else 1.0 - P.thin(f)
            kr.keyframe_insert("value", frame=f)
        last_pts = [cA + (p - cB) * (P.LAST_BAR_D / (y_s - cB.y)) for p in long_pts]
        last_bar = quads_object("LastBar", [last_pts], [(P.LAST_BAR_T0, 1e4)],
                                window_material("LastBar_mat", P.BRIDGE_C, P.keys(P.BRIDGE_LIGHT, P.CUT), 6.0, 1.0))
        # it keeps widening with the push until the cut (v05: static for 5 f): width x LAST_STRAND_NARROW at its start
        last_bar.shape_key_add(name="Basis")
        kn = last_bar.shape_key_add(name="narrow")
        mid = [(last_pts[0] + last_pts[3]) / 2, (last_pts[1] + last_pts[2]) / 2]
        for i, p in enumerate(last_pts):
            m_ = mid[0] if i in (0, 3) else mid[1]
            kn.data[i].co = m_ + (p - m_) * P.LAST_STRAND_NARROW
        for f in range(P.LAST_BAR_T0 - 1, P.CUT + 1):
            kn.value = 1.0 - P.smooth((f - P.LAST_BAR_T0) / (P.CUT - 1 - P.LAST_BAR_T0))
            kn.keyframe_insert("value", frame=f)
        if hasattr(P, "LAST_SLIDE"):
            # V25 (v07): it slides into its join position, accelerating, from LAST_SLIDE px nearer the frame centre
            # (v06: still for 4 frames). The offset is along the strand's screen normal, scaled to its depth.
            sa_, sb_, spx = P.LAST_SLIDE
            cen_w = sum(last_pts, Vector()) / 4
            s0, s1 = screen(cA, last_pts[0]), screen(cA, last_pts[1])
            ds = Vector((s1[0] - s0[0], s1[1] - s0[1])).normalized()
            nrm = Vector((-ds.y, ds.x))
            sc_ = screen(cA, cen_w)
            if nrm.dot(Vector((sc_[0] - 160.0, sc_[1] - 90.0))) < 0:
                nrm = -nrm                                             # points from the frame centre to the strand
            slide_log = {}

            def slide(f):
                depth_ = (cen_w - posA[min(f, P.CUT - 1)]).y
                d_px = -nrm * spx * P.last_slide(f)                    # toward the centre by the share left
                slide_log[f] = round(spx * P.last_slide(f), 2)
                return {"loc": Vector((d_px.x * depth_ / F_PX, 0.0, -d_px.y * depth_ / F_PX))}
            bl.bake(last_bar, range(sa_ - 1, P.CUT + 1), slide)
    else:
        bm = bmesh.new()
        uv = bm.loops.layers.uv.new("tw")
        bv = [bm.verts.new(cA + (p - cB) * kk) for p in thin_pts]
        for poly in blight.data.polygons:
            fc = bm.faces.new([bv[i] for i in poly.vertices])
            for lp in fc.loops:
                lp[uv].uv = (P.LAST_BAR_T0, 1e4)
        me = bpy.data.meshes.new("LastBar")
        bm.to_mesh(me)
        bm.free()
        last_bar = bl.link(bpy.data.objects.new("LastBar", me))
        last_bar.data.materials.append(window_material("LastBar_mat", P.BRIDGE_C, P.keys(P.BRIDGE_LIGHT, P.CUT), 6.0,
                                                       1.0))
    # --- V13 (v05): the strand act (NF_01 beats 1-6) ---
    strand_objs, strand_log = [], {}
    if getattr(P, "STRAND_ON", False):
        lb = [screen(posA[P.CUT - 1], v.co) for v in last_bar.data.vertices]
        lb_px = Vector((sum(q[0] for q in lb) / len(lb), sum(q[1] for q in lb) / len(lb)))
        mu = sum(q[0] for q in lb) / len(lb), sum(-q[1] for q in lb) / len(lb)
        sxx = sum((q[0] - mu[0]) ** 2 for q in lb)
        szz = sum((-q[1] - mu[1]) ** 2 for q in lb)
        sxz = sum((q[0] - mu[0]) * (-q[1] - mu[1]) for q in lb)
        phi_end = math.degrees(0.5 * math.atan2(2 * sxz, sxx - szz))          # the gold strand's angle, up-positive
        rel = AIM - P0
        aim_w = (50.0 / 36.0 * rel.x / rel.y, 50.0 / 36.0 * rel.z / rel.y)
        if getattr(P, "STRAND_EMANATE", False):                               # V22 (v06)
            geo = {"mark": mark_poly, "cuts": [[(W[k].x, W[k].z) for k in MS.CUTS[c]] for c in ("CutUpper", "CutLower")],
                   "W": W, "T1": T1, "AIM": AIM, "y_face": -0.001, "uofx": uofx}
            strand_objs, strand_rig, strand_log = strand_emanate(posA, d_push, lb_px, phi_end, geo)
        else:
            strand_objs, strand_rig, strand_log = strand_act(posA, aim_w, lb_px, phi_end, depth + 0.003)
    # --- V36 (v10): the M becomes its strands (comb_material, comb_meshes) ---
    comb_objs = []
    if getattr(P, "COMB_ON", False):
        cut_polys = [[(W[k].x, W[k].z) for k in MS.CUTS[c]] for c in ("CutUpper", "CutLower")]
        outer = ((MC.x - 3.0, MC.z - 2.0), (MC.x + 3.0, MC.z + 2.0))          # > the frame at the comb's plane f104+
        tips = [(W[k].x, W[k].z) for k in ("VA", "T1", "T2")]               # the cuts' inner corners
        hull = [p for p in mark_poly if min((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for q in tips) > 1e-12]
        cface, couter, bbox, areas = comb_meshes(mark_poly, cut_polys, P.COMB_Y, outer, hull)
        face_y = P.COMB_Y
        if getattr(P, "COMB_FACE_SOLID", False):
            # swap test (diag/swap_one): the flat face lost the M's wall slivers that camera A sees off the lock-up
            # rays (189 px > 10 code values at f104). The face is now a copy of the M's own solid, front plane y = 0.
            bpy.data.objects.remove(cface, do_unlink=True)
            cface = bl.link(bpy.data.objects.new("CombFace", one.data.copy()))
            cface.data.name = "CombFace"
            cface.matrix_world = one.matrix_world.copy()
            cface.data.materials.clear()
            face_y = 0.0
            areas["face_mesh"] = "copy of M_OnePiece (solid, ray-aligned), front plane y 0"
        cfg = dict(origin=(AIM_B.x, AIM_B.z), d=(u_key.x, u_key.z), n=(-u_key.z, u_key.x), spacing=P.COMB_SPACING,
                   lead=P.COMB_GOLD_LEAD, w_px=P.COMB_W_PX, gold_px=P.COMB_GOLD_PX, s_line=P.COMB_S_LINE,
                   s_gold=P.COMB_S_GOLD, thin=P.COMB_THIN, bbox=bbox, grow0=P.COMB_GROW0, grow_r=P.COMB_GROW_R,
                   grow_r_gold=P.COMB_GROW_R_GOLD, out0=P.COMB_OUT0, vis_soft=P.COMB_VIS_SOFT, aa_px=P.COMB_AA_PX,
                   gather_soft=P.COMB_GATHER_SOFT, pulse_lambda=P.COMB_PULSE[0], u_off=MS.CX_M - MS.XL,
                   u_w=MS.MARK_W_M, wide_k=P.COMB_WIDE[2], crimson=P.COMB_CRIMSON, gold=P.COMB_GOLD_C,
                   face_opaque=getattr(P, "COMB_FACE_SOLID", False),
                   gather_side=getattr(P, "COMB_GATHER_SIDE", (1.0, 1.0)),
                   packet_k=getattr(P, "COMB_PACKET_K", None),
                   packet_spread=getattr(P, "COMB_PACKET_SPREAD", None),
                   ring_sigma_px=getattr(P, "TUNNEL_RING", {}).get("sigma_px"),
                   ring_wake_px=getattr(P, "TUNNEL_RING", {}).get("wake_px"))
        v11_log = None
        if hasattr(P, "COMB_ROLL"):
            # v11 (V37): the pivot is the gold strand's point nearest camera A's frame centre at COMB_ROLL_PIVOT_F (camera
            # A is unrotated: the centre is its x, z); the roll is the angle from the keystone axis to COMB_ROLL_TO on
            # screen; the wall ramp spans the frame's width at COMB_WALL_REF_F
            cpv = posA[P.COMB_ROLL_PIVOT_F]
            tp_ = (cpv.x - AIM_B.x) * u_key.x + (cpv.z - AIM_B.z) * u_key.z
            pivot = (AIM_B.x + tp_ * u_key.x, AIM_B.z + tp_ * u_key.z)
            roll_deg = P.COMB_ROLL_TO - math.degrees(math.atan2(u_key.z, u_key.x))
            cr = posA[P.COMB_WALL_REF_F]
            hw = (P.COMB_Y - cr.y) * (320 / 2) / F_PX
            cfg.update(pivot=pivot, wall_x=(cr.x - hw, cr.x + hw), wall_ramp=P.COMB_WALL_RAMP,
                       gather_even_below=getattr(P, "COMB_GATHER_EVEN_BELOW", None),
                       gather_even_band=getattr(P, "COMB_GATHER_EVEN_BAND", None))
            if hasattr(P, "TUNNEL_Q"):
                al_v = math.radians(roll_deg)                                  # the across direction n, upright
                nx_up = -u_key.z * math.cos(al_v) - u_key.x * math.sin(al_v)
                cfg.update(tunnel=dict(u_pivot=tp_, dtheta=P.TUNNEL_DTHETA, x_pivot=pivot[0], x_sign=nx_up,
                                       core_px=P.TUNNEL_CORE_PX))
            v11_log = {"pivot": list(pivot), "roll_deg": roll_deg, "roll": P.COMB_ROLL, "wall_x": [cr.x - hw, cr.x + hw],
                       "wall_ramp": P.COMB_WALL_RAMP, "cam_a": getattr(P, "CAM_A_V11_LOG", None),
                       "alpha_deg": {f: round(roll_deg * P.comb_roll_u(f), 4) for f in A_FR if P.comb_roll_u(f) > 0}}
        cmats = [comb_material("CombFace_mat", True, cfg), comb_material("CombOuter_mat", False, cfg)]
        cface.data.materials.append(cmats[0])
        couter.data.materials.append(cmats[1])
        for mt, y_pl in zip(cmats, (face_y, P.COMB_Y)):
            nd = mt.node_tree.nodes
            for f in A_FR:
                key_input(nd["clk"].outputs[0], f, P.comb_clock(f))
                key_input(nd["wpx"].outputs[0], f, (y_pl - posA[f].y) / F_PX)
                key_input(nd["sface"].outputs[0], f, lvl(P.keys(P.FACE_LEVEL_A, f)))
                key_input(nd["gth"].outputs[0], f, (P.comb_gather_key if hasattr(P, "comb_gather_key") else P.comb_gather)(f))
                key_input(nd["pa"].outputs[0], f, P.keys(P.COMB_PULSE_A, f))
                key_input(nd["pt"].outputs[0], f, P.comb_pulse_phase(f) if hasattr(P, "comb_pulse_phase") else
                          max(0, f - P.COMB_T0) * P.COMB_PULSE[1] / P.COMB_PULSE[0])
                key_input(nd["wb"].outputs[0], f, P.comb_wide(f))
                key_input(nd["sg"].outputs[0], f, P.keys(P.COMB_GOLD_SWELL, f))
                key_input(nd["gw"].outputs[0], f, P.keys(P.COMB_GOLD_WIDEN, f))
                if v11_log is not None:
                    al = math.radians(v11_log["roll_deg"] * P.comb_roll_u(f))
                    key_input(nd["rc"].outputs[0], f, math.cos(al))
                    key_input(nd["rs"].outputs[0], f, math.sin(al))
                if "tunnel" in cfg:                                            # v12 (V38)
                    tqv = P.tunnel_q(f)
                    key_input(nd["tq"].outputs[0], f, tqv / (P.TUNNEL_L_PX * (y_pl - posA[f].y) / F_PX))
                    key_input(nd["tw"].outputs[0], f, P.tunnel_w(f))
                    key_input(nd["tc"].outputs[0], f, P.tunnel_colour(f))
                    key_input(nd["tcap"].outputs[0], f, P.TUNNEL_CAP if tqv > 0 else 1e3)
                    if "rr" in nd:                                             # v13 (V41) the burst
                        key_input(nd["rr"].outputs[0], f, P.tunnel_ring_r_px(f) * (y_pl - posA[f].y) / F_PX)
                        key_input(nd["ra"].outputs[0], f, P.tunnel_ring_a(f) if tqv > 0 else 0.0)
        comb_objs = [cface, couter]
        v10_log.update({"bbox": [list(b) for b in bbox], "areas": areas, "gold_line": {"origin": [AIM_B.x, AIM_B.z],
                        "dir": [u_key.x, u_key.z]}, "spacing_px": {f: round(P.COMB_SPACING * F_PX / (P.COMB_Y - posA[f].y), 2)
                                                               for f in (104, 120, 130, 150, 170, P.CUT - 1)},
                        "v11": v11_log})
    # V5: the Bridge of light's glowing rim (follows the bar's widening; leaves with the keystone's sweep)
    bpts = [v.co.copy() for v in blight.data.vertices]
    brim, bkb = rim_object("BridgeRim", [p + Vector((0, -0.0005, 0)) for p in bpts], P.BRIDGE_RIM_W,
                           {"thin": ([p + Vector((0, -0.0005, 0)) for p in thin_pts], P.BRIDGE_RIM_W * P.THIN_K)},
                           additive_material("BridgeRim_mat", P.BRIDGE_C, 0.0))
    for f in range(P.CUT - 1, P.BRIDGE_THIN[1] + 3):
        bkb["thin"].value = P.thin(f)
        bkb["thin"].keyframe_insert("value", frame=f)
    # --- sweeps: each piece shows its gradient behind a front moving along u_key (pillars trail their beams; the
    # keystone rises last and pushes its light out of the top)
    srange, lvl_p = {}, {}
    for n in pieces:
        sb = [MS.world(C[k]).dot(u_key) for k in MS.PIECES[n]]
        sd, soft = P.SWEEP_DIR[n], P.SWEEP_SOFT[n]
        srange[n] = (min(sb), max(sb))
        a0, a1 = (min(sb) - soft, max(sb) + soft) if sd > 0 else (max(sb) + soft, min(sb) - soft)
        thr_p, lvl_p[n] = add_sweep(matP[n], matP[n].node_tree.nodes["bsdf"].inputs["Emission Strength"], u_key, soft,
                                    sd > 0)
        socks = [thr_p]
        if n == "Bridge":
            thr_l, lvl_l = add_sweep(blight.data.materials[0],
                                     blight.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], u_key, soft,
                                     False)
            thr_r, lvl_r = add_sweep(brim.data.materials[0],
                                     brim.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], u_key, soft,
                                     False)
            socks += [thr_l, thr_r]
        for f in B_FR:
            for sk in socks:
                key_input(sk, f, a0 + (a1 - a0) * P.sweep(f, n))
    # --- beams converging on the pillars (beat 8) ---
    beams, beam_log = [], []
    for piece, (n, (l0, l1), sgn) in P.BEAMS.items():
        poly = [(W[k].x, W[k].z) for k in MS.PIECES[piece]]
        rnd = random.Random(23 if piece == "RedPillar" else 29)
        xs, zs = [p[0] for p in poly], [p[1] for p in poly]
        mats = {}
        for i in range(n):
            for _t in range(500):
                x, z = rnd.uniform(min(xs), max(xs)), rnd.uniform(min(zs), max(zs))
                ang = math.radians(rnd.choice([53, 54, 55, 56, 57]) + rnd.uniform(-1.5, 1.5))
                ln = math.exp(rnd.uniform(math.log(0.05), math.log(0.16)))
                wd = math.exp(rnd.uniform(math.log(0.006), math.log(0.018)))
                q = quad(Vector((x, 0, z)), ang, ln, wd)
                if all(inside(poly, p.x, p.z) for p in q):
                    break
            s_lo, s_hi = srange[piece]                                 # land at the sweep's front, 2 f ahead of it
            frac = (x * u_key.x + z * u_key.z - s_lo) / (s_hi - s_lo)
            frac = frac if sgn > 0 else 1.0 - frac
            t_land = min(l1, max(l0, l0 + (l1 - l0) * frac + rnd.uniform(-1.5, 1.5)))
            dur = rnd.uniform(*P.BEAM_DUR)
            t0 = t_land - dur
            dirv = Vector((math.cos(ang), 0, math.sin(ang))) * sgn
            tgt = Vector((x, -0.003 - rnd.uniform(0, 0.0015), z))
            start = tgt - dirv * rnd.uniform(*P.BEAM_DIST) + Vector((0, -rnd.uniform(0, 0.25), 0))
            ci = min(5, int(uofx(x) * 6))
            if ci not in mats:
                mats[ci] = window_material(f"Beam_{piece}_mat{ci}", ramp_lin((ci + 0.5) / 6), P.BEAM_STR, 3.0,
                                           float(P.BEAM_FADE))
            o = quads_object(f"Beam_{piece[0]}_{i:03d}", [quad(Vector((0, 0, 0)), ang, ln, wd)],
                             [(t0, t_land + P.BEAM_FADE)], mats[ci])
            fr = range(int(math.floor(t0)), int(math.ceil(t_land)) + 1)
            bl.bake(o, fr, lambda f, s0=start, s1=tgt, a=t0, d=dur: {"loc": s0 + (s1 - s0) * P._quintic((f - a) / d)})
            key_visible([o], range(int(math.floor(t0)), int(math.ceil(t_land + P.BEAM_FADE)) + 1))
            beams.append(o)
            beam_log.append({"name": o.name, "t0": round(t0, 2), "t_land": round(t_land, 2), "target": list(tgt),
                             "start": list(start)})
    # --- QC markers ---
    far = AIM + (P0 - AIM) * (-9.0 / (P0 - AIM).length)                 # on the push line, 9 m behind the mark
    focus = empty("Focus", far)
    bl.bake(focus, ALL, lambda f: {"loc": far if f < P.CUT else T1})
    empty("Aim", AIM)
    empty("T1", T1)
    # --- V6: shot A's faces fill by a sweep left to right along the brand gradient ---
    xs_m = [p[0] for p in mark_poly]
    thr_a, lvl_a = add_sweep(matA, matA.node_tree.nodes["bsdf"].inputs["Emission Strength"], (1.0, 0.0, 0.0),
                             P.FACE_SOFT_A, True)
    fa0, fa1 = min(xs_m) - P.FACE_SOFT_A, max(xs_m) + P.FACE_SOFT_A
    for f in A_FR:
        key_input(thr_a, f, fa0 + (fa1 - fa0) * P.face_share_a(f))
    if getattr(P, "STRAND_EMANATE", False):                            # V16/V22: the M dissolves into its own light
        fa_, fb_ = P.FACE_CLEAR_A                                     # the faces clear a little ahead of their fade
        # v09 render 4: micaf_plan.face_alpha_a, when defined, sets the faces' see-through fade on its own
        add_fade_alpha(matA, getattr(P, "face_alpha_a", None) or (lambda f: 1.0 - P.smooth((f - fa_) / (fb_ - fa_))),
                       A_FR)
    # --- light keys ---
    eu = cut_u.data.materials[0].node_tree.nodes["emit"]
    el = cut_l.data.materials[0].node_tree.nodes["emit"]
    ms_, ss_ = P.letter_starts()
    for f in ALL:
        if f < P.CUT:
            key_input(lvl_a, f, lvl(P.keys(P.FACE_LEVEL_A, f)))
            for o, ck in ((cut_u, P.CUT_U), (cut_l, P.CUT_L)):
                thr_i, lvl_i, r0, r1, _rm = iris[o.name]
                key_input(lvl_i, f, P.keys(ck, f))
                key_input(thr_i, f, r0 + (r1 - r0) * P.iris_a(f))
            col = (*mix_hex(MS.CUT_STRIKE, "#FE8F40", P.keys(P.CUT_WARM, f)), 1)
            rs = P.keys(P.RIM_A, f)
        else:
            for n in pieces:
                key_input(lvl_p[n], f, lvl(P.piece_on(f, n)))
            for o, wh in ((cut_u, "U"), (cut_l, "L")):
                thr_i, lvl_i, r0, _r1, _rm = iris[o.name]
                key_input(lvl_i, f, P.cut_b_strength(f, wh))
                key_input(thr_i, f, r0)
            col = (*mix_hex("#FFD08A", MS.CUT_LOCK, P.keys(P.CUT_WHITE, f)), 1)
            key_input(lvl_l, f, max(0.0, P.keys(P.BRIDGE_LIGHT, f)))
            if bridge_strand is not None:                              # V21: gone once it has drawn in
                key_input(bridge_strand.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f,
                          max(0.0, P.keys(P.BRIDGE_LIGHT, f)) * (1.0 - P.smooth((f - P.BRIDGE_THIN[1] + 2) / 3.0)))
            key_input(lvl_r, f, max(0.0, P.keys(P.BRIDGE_RIM, f)))
            rs = P.keys(P.RIM_B, f)
        for ro in rims:
            key_input(ro.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, max(0.0, rs))
        for rc in rim_tint:
            key_input(rc.outputs[0], f, P.keys(P.RIM_TINT_A, f) if f < P.CUT else 0.0)
        key_input(eu.inputs["Color"], f, col)
        key_input(el.inputs["Color"], f, col)
        key_input(spark.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.SPARK, f))
        key_input(hair_u.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.HAIR_U_STR, f))
        key_input(hair_l.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.HAIR_L_STR, f))
        key_input(glint.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, P.keys(P.GLINT_STR, f))
        for o, st in zip(letters, ms_ + ss_):
            key_input(o.data.materials[0].node_tree.nodes["emit"].inputs["Strength"], f, lvl(P.letter_level(f, st)))
    for h, lk in ((hair_u, P.HAIR_U_LEN), (hair_l, P.HAIR_L_LEN)):
        L = h["length"]
        bl.bake(h, range(1, 60), lambda f, lk=lk, L=L: {"scale": (max(1e-4, P.keys(lk, f)) * L, 1, 1)})
    L = hair_u["length"]
    if hasattr(P, "HAIR_EXIT_SEG"):
        # V26 (v07): the exit hairline is a segment (a, b) along T1 -> VR that appears inside what is left of the
        # closing V and runs down into T1 (v06: the whole line lit at f345-346, longer than the V's remnant)
        base, dv = hair_u.location.copy(), W["VR"] - T1

        def hair_exit(f, L=L):
            ab = P.hair_exit_seg(f)
            if ab is None:
                return {"loc": base, "scale": (L, 1, 1)}
            a_, b_ = ab
            return {"loc": base + dv * a_, "scale": (max(1e-4, b_ - a_) * L, 1, 1)}
        bl.bake(hair_u, range(340 + SB, P.F_END + 1), hair_exit)
        bl.bake(hair_u, [12], lambda f: {"loc": base})                 # the opening hairline keeps its place
    else:
        bl.bake(hair_u, range(340 + SB, P.F_END + 1),
                lambda f, L=L: {"scale": (max(1e-4, P.keys(P.HAIR_EXIT_LEN, f)) * L, 1, 1)})
    if hasattr(P, "PIECE_SPEC_OFF"):
        # V26 (v07): the pieces' specular goes to 0 once their exit wipe is done (VERIFIED, diag/tint_test3: the
        # denoiser at 4 samples turned the hairline's glow green-cyan beside the dark glossy pieces)
        for n in pieces:
            sp_ = matP[n].node_tree.nodes["bsdf"].inputs["Specular"]
            key_input(sp_, P.PIECE_SPEC_OFF - 1, 0.35)
            key_input(sp_, P.PIECE_SPEC_OFF, 0.0)

    # V7: a streak along the cut's EDGE over the face (VL -> VA -> T1, then T2 -> B2), oriented along its path
    yg = Vector((0, -0.004, 0))
    off = P.GLINT_W / 2 + 0.003                       # sparse proof: half the streak sat on the white cut (unseen)
    nu = poly_inward([W[k] for k in MS.CUTS["CutUpper"]])      # edges VL-VA (0), VA-T1 (1)
    nl = poly_inward([W[k] for k in MS.CUTS["CutLower"]])      # edge T2-B2 (1)
    gpath_u = [W["VL"] + yg - nu[0] * off, W["VA"] + yg - (nu[0] + nu[1]).normalized() * off, W["T1"] + yg - nu[1] * off]
    gpath_l = [W["T2"] + yg - nl[1] * off, W["B2"] + yg - nl[1] * off]
    # V11: the head starts GLINT_IN down VL->VA (VL is on the block's top edge) and the lower glint stops GLINT_IN short
    # of B2 (on the bottom edge); the streak's tail grows behind the head, so it never reaches past the path's start
    du = (gpath_u[1] - gpath_u[0]).normalized()
    gpath_u[0] = gpath_u[0] + du * P.GLINT_IN
    dl = (gpath_l[1] - gpath_l[0]).normalized()
    gpath_l[1] = gpath_l[1] - dl * P.GLINT_IN

    def plen(pts, u):
        segs = [(b - a).length for a, b in zip(pts, pts[1:])]
        return max(0.0, min(1.0, u)) * sum(segs)

    def glint_u(f):
        a0, a1 = P.GLINT_U
        b0, b1 = P.GLINT_L
        if f <= a1:
            return gpath_u, P.smooth((f - a0) / (a1 - a0))
        return gpath_l, P.smooth((f - b0) / (b1 - b0))

    def glint_key(f):
        pth, u = glint_u(f)
        p = path_point(pth, u)                                    # the HEAD (v04: the streak's centre)
        q = path_point(pth, min(1.0, u + 0.01)) if u < 0.99 else p + (p - path_point(pth, u - 0.01))
        d = (q - p).normalized()
        ln = max(0.01, min(P.GLINT_LEN, plen(pth, u) + 0.01))       # the tail grows behind the head
        return {"loc": p - d * (ln / 2), "rot": (0.0, math.atan2(-d.z, d.x), 0.0), "scale": (ln / P.GLINT_LEN, 1, 1)}
    bl.bake(glint, range(P.GLINT_U[0] - 2, P.GLINT_L[1] + 3), glint_key)
    rest = {n: o.matrix_world.copy() for n, o in pieces.items()}
    # --- visibility ---
    key_visible([one], range(1, P.COMB_T0) if getattr(P, "COMB_ON", False) else A_FR)
    key_visible(comb_objs, range(P.COMB_T0, P.CUT) if comb_objs else [])
    key_visible(list(pieces.values()), B_FR)
    key_visible([spark], list(range(13, 41)) + list(range(348 + SB, 354 + SB)))
    key_visible([hair_u], list(range(13, 30)) + list(range(344 + SB, 351 + SB)))
    key_visible([hair_l], range(26, 37))
    key_visible(rims, list(range(100, 150)) + list(range(246 + SB, 255 + SB)))
    key_visible([brim], range(P.CUT, P.FILL["Bridge"][1] + 2))
    key_visible(shred_objs, range(P.SHRED_T0[0], 151) if P.SHRED_ON else [])   # V8-a: hidden
    key_visible(bar_objs, range(P.BAR_GAIN[1][0], P.CUT))
    key_visible(strand_objs, range(P.STRAND_VIS[0], P.STRAND_VIS[1] + 1) if strand_objs else [])
    key_visible([last_bar], range(P.LAST_BAR_T0, P.CUT) if getattr(P, "LAST_BAR_SHOW", True) else [])
    if bridge_strand is not None:
        key_visible([bridge_strand], range(P.CUT, P.BRIDGE_THIN[1] + 2))
    if hasattr(P, "SPARK_EXIT_SCALE"):                                 # V14: the exit spark at 3x radius
        sa_, sb_, sk_ = P.SPARK_EXIT_SCALE
        bl.bake(spark, range(sa_ - 2, sb_ + 3), lambda f: {"scale": (sk_,) * 3 if sa_ <= f <= sb_ else (1.0,) * 3})
    key_visible([blight], range(P.CUT, P.FILL["Bridge"][1] + 2))
    key_visible([glint], range(P.GLINT_U[0] - 1, P.GLINT_L[1] + 1))
    key_visible(letters, range(P.TYPE_START, P.F_END + 1))
    for mat in bpy.data.materials:
        if mat.node_tree:
            MS.linear_keys(mat.node_tree)
    for o in [cut_u, cut_l, blight, brim] + rims + ([bridge_strand, last_bar] if bridge_strand is not None else []):
        for fc in o.data.shape_keys.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    bar_min_y = min(((o.matrix_world @ v.co).y for o in bar_objs for v in o.data.vertices), default=None)
    notch_c = Vector((ax_, 0.0, az_))
    return {"camA": camA, "camB": camB, "pieces": pieces, "rest": rest, "one": one, "beams": beams,
            "points": {"AIM": list(AIM), "P0": list(P0), "MC": list(MC), "LOCK": list(LOCK), "AIM_B": list(AIM_B),
                       "throat_v02": list(PT), "notch_centroid": list(notch_c), "u_key": list(u_key)},
            "v03": {"depth": depth, "matte_y": depth + 0.003, "bar_min_y": bar_min_y, "d_push": list(d_push),
                    "shred_inside": shred_in, "n_shred": sum(len(o.data.polygons) for o in shred_objs),
                    "n_bars": sum(len(o.data.polygons) for o in bar_objs), "last_bar_scale": kk,
                    "last_bar_cam_a": list(cA), "bridge_cam_b": list(cB), "beams": beam_log},
            "v04": {"bar_tiers": bar_tiers, "rim_px": P.RIM_PX, "rim_w_f1": rim_w(1), "rim_w_f146": rim_w(146),
                    "rim_w_f250": rim_w(250), "bar_w": P.BAR_W, "v0_b": P.V0_B, "face_sweep_a": P.FACE_SWEEP_A},
            "v05": {"shred_on": P.SHRED_ON, "iris": {k: {"r_max": v[4], "r0": v[2], "r1": v[3]} for k, v in iris.items()},
                    "bar_pal_12": BAR_PAL[1:3], "bar_str": BAR_STR, "glint_in": P.GLINT_IN, "v13": strand_log},
            "camA_y": {f: posA[f].y for f in A_FR}, "v10": v10_log, "v12_join": join_log}


def setup_render(sc):
    # SF_RES="1920,1080": v14 exactly as it looks (blocking settings: samples, denoiser, no blur, glare) at another size.
    # The Director, 3 Dec 2026: "Yes, skip to final" (gates.json; a 1080p render of v14 as it looks now). Sizes are
    # resolution-independent here (every px value is "px at 320", converted to world units; Fog Glow size is relative
    # to the image). bl.set_stage refuses >= 1920 x 1080 without the recorded 'final' approval (SF_GATES).
    res = os.environ.get("SF_RES")
    st = bl.set_stage("blocking", res=tuple(int(v) for v in res.split(",")) if res else None)
    if res:
        st["res_override"] = res
    dev = os.environ.get("SF_CYCLES_DEVICE")
    if dev:
        # GPU only on the rented Higgsfield L40S box. The Director, 3 Dec 2026: "do the rendering on higgsfield with the
        # mcp instead of on my mac so it's faster", then "i have added some credit on higgsfield. please check and
        # continue rendering" (authorizations/paid_generation.json). Off by default: the 13 Nov rule (Cycles CPU)
        # stands everywhere else. The denoiser stays OIDN, as on the CPU, so the look does not change with the device.
        cp = bpy.context.preferences.addons["cycles"].preferences
        cp.compute_device_type = dev
        cp.get_devices()
        used = []
        for d in cp.devices:
            d.use = d.type == dev
            if d.use:
                used.append(d.name)
        if not used:
            raise RuntimeError(f"SF_CYCLES_DEVICE={dev}: no {dev} device found")
        bpy.context.scene.cycles.device = "GPU"
        bpy.context.scene.cycles.denoiser = "OPENIMAGEDENOISE"
        st["device"] = {"type": dev, "devices": used, "blender": bpy.app.version_string}
    rs = json.loads(os.environ.get("SF_RENDER_SET", "{}") or "{}")      # diagnostics only, e.g. {"samples": 64, "denoise": false}
    if rs:
        if "samples" in rs:
            bpy.context.scene.cycles.samples = int(rs["samples"])
        if "denoise" in rs:
            bpy.context.scene.cycles.use_denoising = bool(rs["denoise"])
        st["render_set"] = rs
    cc = getattr(P, "COMB_CLEAN", None)
    if cc and getattr(P, "COMB_ON", False):
        # the strand act renders without the denoiser (diag/nodenoise: at 4 samples OIDN overshot 1.5 px red strands to
        # R 255 in 13-31 % of the lit px, f150/f180; at 64 samples without it, 0 %, peaks R 212-214)
        c0, c1, n_s = cc
        base = (bpy.context.scene.cycles.samples, bpy.context.scene.cycles.use_denoising)

        def _clean(scene, *_a):
            clean = c0 <= scene.frame_current <= c1
            scene.cycles.samples = n_s if clean else base[0]
            scene.cycles.use_denoising = (not clean) and base[1]
        bpy.app.handlers.frame_change_pre.append(_clean)
        st["comb_clean"] = {"frames": [c0, c1], "samples": n_s, "denoise": False, "other_frames": list(base)}
    bpy.context.view_layer.material_override = None
    # diagnostics only (SF_RENDER_SET): {"glare": false} or {"glare_size": 9}; v14 is glare on, size 7
    MS.standard_view(sc, glare=bool(rs.get("glare", True)), glare_size=int(rs.get("glare_size", 7)))
    sc.cycles.transparent_max_bounces = 32
    sc.render.dither_intensity = 0.0
    st["overrides"] = {"dither_intensity": "0: dither put 1/255 on 40 % of the black frames (v01 f1, f360)","material_override": "None: the light is the subject (emissive cuts, blades); clay renders black",
                       "view_transform": "Standard + Fog Glow 1.02 (brand-exact emission, as the identity check)",
                       "transparent_max_bounces": 32}
    return st


def frames_from(spec):
    if spec == "all":
        return list(ALL)
    if spec == "every4":
        extra = {13, 25, 32, 44, 49, 59, 72, 74, 103, 112, 118, 120, 122, 126, 130, 134, 138, 139, 140, 142, 144, 146, 147,
                 148, 150, 156, 160, 166, 168, 170, 172, 174, 176, 178, 179, 180, 181, 182, 187, 190, 193, 196, 204,
                 214, 230, 240, 244, 247, 248, 249, 250, 251, 283, 300, 313, 325, 337, 339, 341, 343, 345, 347, 348,
                 349, 350, 351, 352, 353, 356, 358, 360}
        extra = {f + SB if f >= 199 else f for f in extra}
        return sorted(set(range(1, P.F_END + 1, 4)) | extra)
    return sorted(int(x) for x in spec.split(","))


def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    spec = a[a.index("--frames") + 1] if "--frames" in a else "every4"
    out.mkdir(parents=True, exist_ok=True)
    S = build()
    sc = bpy.context.scene
    settings = setup_render(sc)
    # ---- plan exports (deterministic QC reads these) ----
    sc.camera = S["camA"]
    bl.export_track(str(out / "track_A.json"), ["CamA", "Focus", "Aim", "T1"], frames=list(A_FR))
    sc.camera = S["camB"]
    bl.export_track(str(out / "track_B.json"), ["CamB", "Focus", "T1"], frames=list(B_FR))
    bm = S["v03"]["beams"]
    pick = [b["name"] for b in sorted(bm, key=lambda b: b["t_land"])]
    pick = [pick[0], pick[len(pick) // 3], pick[2 * len(pick) // 3], pick[-1]]
    tg = {b["name"]: [1, 0, 0, b["target"][0], 0, 1, 0, b["target"][1], 0, 0, 1, b["target"][2], 0, 0, 0, 1]
          for b in bm if b["name"] in pick}
    bl.export_track(str(out / "track_beams.json"), pick, frames=list(B_FR), extra={"targets": tg})
    cut = {"track": "track_A.json", "subject": "Focus",
           "shots": [{"name": "A", "camera": "CamA", "start": 1, "end": P.CUT - 1},
                     {"name": "B", "camera": "CamB", "start": P.CUT, "end": P.F_END, "track": "track_B.json",
                      "cut_in": "break"}]}
    (out / "cutlist.json").write_text(json.dumps(cut, indent=1))
    log = {"settings": {k: v for k, v in settings.items() if isinstance(v, (int, float, str, list, tuple, bool, dict))},
           "scene": MS.summary(), "plan": P.summary(), "points": S["points"], "v03": S["v03"], "v04": S["v04"], "v05": S["v05"],
           "camA_y": {str(k): round(v, 4) for k, v in S["camA_y"].items()}, "frames": spec, "v10": S["v10"], "v12_join": S.get("v12_join"), "plan_set": PLAN_SET}
    bl.save(str(out / "blocking_a.blend"))
    if "--no-render" not in a:
        fr = frames_from(spec)
        fdir = out / "frames"
        for shot, cam, rng in (("A", S["camA"], A_FR), ("B", S["camB"], B_FR)):
            sub = [f for f in fr if f in rng]
            if not sub:
                continue
            sc.camera = cam
            r = bl.render_frames(str(fdir), sub, prefix="f", settings=log["settings"])
            shutil.move(str(fdir / "render_log.json"), str(out / f"render_log_{shot}.json"))
            log[f"render_{shot}"] = {k: r.get(k) for k in ("total_seconds", "median_s_per_frame", "stopped")}
            if r.get("stopped"):
                break
    (out / "blocking_log.json").write_text(json.dumps(log, indent=1, default=str))
    print("SF_DONE", out)


main()
