"""MICAF STUDIOS ident 01, Direction D "THE WHEEL OF LIFE": storyboard stills (Blender 3.6, Cycles CPU, headless).

    cd productions/micaf_ident01/storyboard
    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python scripts/sb_d_wheel.py -- \
        --out panels_d [--only D01,D02] [--samples 64] [--strip] [--res 960x400]

The idea (D_WHEEL_OF_LIFE.md): a zoetrope ("wheel of life"). 24 sculptures of the MICAF M stand on a black turntable,
each a different moment of one heartbeat: the M's three traced pieces part along the mark's own slash lines and close
again. Lit by a strobe synchronised to the turn, the still sculptures come alive.

Stills only: storyboard frames, not a gated stage. 960x400 (2.40:1), under the 1920/1080 gate.
- Brand geometry: the three pieces, the one-piece mark and the type come from brand/trace/micaf_full.json via
  sb_build.py (TRACE-IOU 0.9988). Only their poses are new.
- Colour: view transform Standard, so the lock-up panels (emission 1.0, no albedo) show the brand sRGB values as-is.
- --strip renders the "strobe strip": the front sculpture as the audience sees it on 12 consecutive strobe frames
  (every 2nd frame of one 1 s cycle). It is the proof that 24 still sculptures make one movement.
"""
import json
import math
import pathlib
import sys
import time

import bpy
from mathutils import Euler, Quaternion, Vector

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sb_build as SB  # noqa: E402  (also puts STARFRAME/lib on sys.path)
from starframe import bl  # noqa: E402

# ------------------------------------------------------------------ the wheel
N_ST = 24                  # 24 sculptures = 24 frames = one second of film at 24 fps
STEP = 360.0 / N_ST        # 15 deg: the turn per frame that makes the wheel look still under the strobe
R_RING = 3.2               # the sculptures' circle (m)
SC = 0.65                  # sculpture scale: the M 0.59 x 0.39 m
H_M = 1.0                  # the M's centre height above the floor
TT_R, TT_TOP = 3.75, 0.10  # turntable radius and top
W_M = SB.XMAX - SB.XMIN    # the traced M's width in logo metres (0.909)
XC = (SB.XMIN + SB.XMAX) / 2
ZC = SB.ZMARK
OPEN_D = 0.11 * W_M        # how far the pillars part at a full beat (logo metres, before SC)
GAP_L = 0.04               # logo metres between the M and its plate (the heart lives here)
PLATE_D = 0.03             # the black plate's thickness (logo metres)
HERO = 6                   # the sculpture the wheel stops on: phase 0.75, at rest (closed)
LK_OFF = Vector((60.0, 0.0, 0.0))  # the flat lock-up lives far from the wheel, in its own black


def bump(u):
    return math.sin(math.pi * u) ** 2 if 0.0 <= u <= 1.0 else 0.0


def beat(phi):
    """The heartbeat, 0 (closed) .. 1 (open): 'lub' (full) then 'dub' (half), closed from 0.60 to 1.0."""
    phi %= 1.0
    return bump(phi / 0.34) + 0.5 * bump((phi - 0.38) / 0.22)


def phase(i):
    """Sculpture i (counter-clockwise from above) holds phase -i/24, so a +15 deg turn per frame brings the next
    moment of the beat to the same place on screen: the animation plays forward."""
    return (-i / N_ST) % 1.0


def mspace(p2):
    return Vector((p2[0] - XC, 0.0, p2[1] - ZC))


_va, _t1 = mspace(SB.px(*SB.VA)), mspace(SB.px(*SB.T1))
SLASH = (_va - _t1).normalized()                        # the upper slash's direction (~54 deg)
RED_DIR = Vector((-SLASH.z, 0, SLASH.x)).normalized()    # perpendicular to it, up and left
if RED_DIR.x > 0:
    RED_DIR = -RED_DIR
_t2, _b2 = mspace(SB.px(*SB.T2)), mspace(SB.px(*SB.B2))
LSLASH = (_t2 - _b2).normalized()
ORA_DIR = Vector((LSLASH.z, 0, -LSLASH.x)).normalized()  # perpendicular to the lower slash, down and right
if ORA_DIR.x < 0:
    ORA_DIR = -ORA_DIR


def pose(k, a):
    """Offset and rotation of piece k (about its own centroid, in logo metres) at beat a."""
    if k == "RedPillar":
        return RED_DIR * OPEN_D * a + Vector((0, 0.04 * W_M * a, 0)), Euler((0, math.radians(-5 * a), math.radians(-12 * a)))
    if k == "OrangePillar":
        return ORA_DIR * OPEN_D * a + Vector((0, 0.04 * W_M * a, 0)), Euler((0, math.radians(5 * a), math.radians(12 * a)))
    q = Quaternion(SLASH, math.radians(25 * a))           # the Bridge comes forward and turns about its own length
    return Vector((0, -0.15 * W_M * a, 0.025 * W_M * a)), q.to_euler()


# ------------------------------------------------------------------ materials
def piece_material():
    mat = bpy.data.materials.new("M_Piece")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    st = SB.RAMP
    els[0].position, els[0].color = st[0][0], (*SB.srgb2lin(st[0][1]), 1)
    els[1].position, els[1].color = st[-1][0], (*SB.srgb2lin(st[-1][1]), 1)
    for pos, h in st[1:-1]:
        els.new(pos).color = (*SB.srgb2lin(h), 1)
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    p.name = "bsdf"
    p.inputs["Roughness"].default_value = 0.30
    p.inputs["Specular"].default_value = 0.5
    p.inputs["Clearcoat"].default_value = 0.6
    p.inputs["Clearcoat Roughness"].default_value = 0.06
    p.inputs["Emission Strength"].default_value = 0.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(tc.outputs["UV"], sep.inputs[0])
    L(sep.outputs["X"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], p.inputs["Base Color"])
    L(ramp.outputs["Color"], p.inputs["Emission"])
    L(p.outputs[0], out.inputs["Surface"])
    return mat


def emit_mat(name, hexcol, strength):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = (*SB.srgb2lin(hexcol), 1)
    e.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], out.inputs["Surface"])
    return mat


def haze_mat(density):
    mat = bpy.data.materials.new("Haze")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    v = nt.nodes.new("ShaderNodeVolumePrincipled")
    v.name = "vol"
    v.inputs["Density"].default_value = density
    v.inputs["Anisotropy"].default_value = 0.35
    v.inputs["Color"].default_value = (1, 0.96, 0.92, 1)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(v.outputs[0], out.inputs["Volume"])
    return mat


# ------------------------------------------------------------------ geometry
def piece_mesh(k, mat):
    """One traced piece as a mesh in logo metres, centred on the M, origin at the piece's centroid; UV.x = the
    gradient coordinate across the whole M (0 at its left edge, 1 at its right), so the ramp travels with the piece."""
    o = SB.solid("tmp_" + k, [SB.m(SB.PIECES[k])], SB.DEPTH / 2, mat)
    o = bl.to_mesh(o, name="P_" + k)
    me = o.data
    mw = o.matrix_world.copy()
    for v in me.vertices:
        v.co = mw @ v.co - Vector((XC, 0, ZC))
    o.matrix_world.identity()
    c = sum((v.co for v in me.vertices), Vector()) / len(me.vertices)
    c.y = SB.DEPTH / 2
    uvl = me.uv_layers.new(name="UVMap")
    for lp in me.loops:
        x = me.vertices[lp.vertex_index].co.x
        uvl.data[lp.index].uv = ((x + W_M / 2) / W_M, 0.5)
    for v in me.vertices:
        v.co -= c
    me.update()
    bpy.data.objects.remove(o, do_unlink=True)
    return me, c


def build():
    bl.reset(fps=24, frame_start=1, frame_end=2)
    sc = bpy.context.scene
    S = {"mat_piece": piece_material()}
    meshes = {k: piece_mesh(k, S["mat_piece"]) for k in SB.PIECES}
    global BX0, BX1, BZ0, BZ1
    pts = [v.co + c for me, c in meshes.values() for v in me.vertices]
    BX0, BX1 = min(q.x for q in pts), max(q.x for q in pts)
    BZ0, BZ1 = min(q.z for q in pts), max(q.z for q in pts)
    print(f"SF_BLOCK x {BX0:.4f}..{BX1:.4f} z {BZ0:.4f}..{BZ1:.4f} W:H {(BX1 - BX0) / (BZ1 - BZ0):.4f}", flush=True)
    brass = bl.principled("Brass", base=(0.62, 0.40, 0.20), metallic=1.0, roughness=0.22)
    lacquer = bl.principled("Lacquer", base=(0.006, 0.005, 0.005), roughness=0.2, Specular=0.6)
    S["mat_plate"] = bl.principled("PlateBronze", base=(0.09, 0.06, 0.035), metallic=1.0, roughness=0.38)
    S["mat_heart"] = emit_mat("Heart", "#FFC27A", 22.0)

    S["wheel"] = bl.add_empty("Wheel", (0, 0, 0))
    tt = bl.cylinder("Turntable", radius=TT_R, depth=TT_TOP, location=(0, 0, TT_TOP / 2), segments=192)
    bl.assign(tt, lacquer)
    tt.parent = S["wheel"]
    bpy.ops.mesh.primitive_torus_add(major_radius=TT_R, minor_radius=0.012, major_segments=192, minor_segments=12,
                                     location=(0, 0, TT_TOP))
    rim = bpy.context.active_object
    bl.assign(rim, brass)
    rim.parent = S["wheel"]
    hub = bl.cylinder("Hub", radius=0.55, depth=0.08, location=(0, 0, TT_TOP + 0.04), segments=96)
    bl.assign(hub, lacquer)
    hub.parent = S["wheel"]
    bpy.ops.mesh.primitive_torus_add(major_radius=0.55, minor_radius=0.008, major_segments=96,
                                     location=(0, 0, TT_TOP + 0.08))
    cap = bpy.context.active_object
    bl.assign(cap, brass)
    cap.parent = S["wheel"]

    S["stages"], S["hearts"], S["piece_objs"] = [], [], []
    dim = S["mat_piece"].copy()
    dim.name = "M_PieceDim"
    dim.node_tree.nodes["bsdf"].inputs["Emission Strength"].default_value = 0.0
    S["mat_dim"] = dim
    for i in range(N_ST):
        a = beat(phase(i))
        st = bl.add_empty(f"Stage{i:02d}", (0, 0, 0))
        st.parent = S["wheel"]
        ang = math.radians(-90.0 + STEP * i)
        st.location = (R_RING * math.cos(ang), R_RING * math.sin(ang), H_M)
        st.rotation_euler = (0, 0, ang + math.pi / 2)     # its front (-Y) faces outward
        st.scale = (SC, SC, SC)
        # The M is mounted on a black lacquered plate of its own 3:2 block (a film frame). Seen from behind, a sculpture
        # is a clean black frame, never a mirrored M (a one-sided M seen from behind is mirrored and reads close to an
        # N: found on render 1, review_d/evidence; two Ms back to back tangled when open: test 5). The heart sits
        # between the M and its plate.
        plate = bl.box(f"Plate{i:02d}", size=(BX1 - BX0, PLATE_D, BZ1 - BZ0))
        plate.parent = st
        plate.location = ((BX0 + BX1) / 2, SB.DEPTH + GAP_L + PLATE_D / 2, (BZ0 + BZ1) / 2)
        bl.assign(plate, S["mat_plate"])
        lows = []
        for side, par in (("F", st),):
            for k, (me, c) in meshes.items():
                off, rot = pose(k, a)
                o = bl.link(bpy.data.objects.new(f"S{i:02d}{side}_{k}", me))
                o.parent = par
                o.material_slots[0].link = "OBJECT"
                o.material_slots[0].material = S["mat_piece"]
                S["piece_objs"].append((i, o))
                o.location = c + off
                o.rotation_euler = rot
                bpy.context.view_layer.update()
                w = [o.matrix_world @ v.co for v in me.vertices]
                zmin = min(p.z for p in w)
                bot = [p for p in w if p.z < zmin + 0.01]
                lows.append(sum(bot, Vector()) / len(bot))
        bpy.context.view_layer.update()                     # one slender post carries the plate; the pieces are pinned to it
        p = st.matrix_world @ Vector(((BX0 + BX1) / 2, SB.DEPTH + GAP_L + PLATE_D / 2, BZ0))
        rod = bl.cylinder(f"Post{i:02d}", radius=0.007, depth=p.z - TT_TOP, segments=12,
                          location=(p.x, p.y, (p.z + TT_TOP) / 2))
        bl.assign(rod, brass)
        rod.parent = S["wheel"]
        rod.matrix_parent_inverse = S["wheel"].matrix_world.inverted()
        # the heart: a warm light behind the M's centre, seen through the cuts; brighter as the M opens
        hp = Vector((0, SB.DEPTH + GAP_L / 2, 0))      # inside, between the two Ms
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(0, 0, 0))
        hs = bpy.context.active_object
        hs.name = f"HeartBead{i:02d}"
        bl.assign(hs, S["mat_heart"])
        hs.parent = st
        hs.location = hp
        L = bpy.data.lights.new(f"Heart{i:02d}", "POINT")
        L.shadow_soft_size = 0.02
        L.color = (1.0, 0.78, 0.5)
        lo = bl.link(bpy.data.objects.new(f"Heart{i:02d}", L))
        lo.parent = st
        lo.location = hp
        S["stages"].append(st)
        S["hearts"].append((lo, hs, a))

    for n in range(N_ST):                                   # brass inlays: 24 spokes, one per frame
        ang = math.radians(-90.0 + STEP * n)
        inl = bl.box(f"Inlay{n:02d}", size=(2.95, 0.009, 0.003),
                     location=(2.1 * math.cos(ang), 2.1 * math.sin(ang), TT_TOP + 0.0015))
        inl.rotation_euler = (0, 0, ang)
        bl.assign(inl, brass)
        inl.parent = S["wheel"]

    S["mat_jewel"] = emit_mat("Jewel", "#FFE6C4", 9.0)       # the index: the only thing that betrays the speed
    ja = math.radians(-90.0 + STEP / 2)
    jw = bl.box("IndexJewel", size=(0.035, 0.16, 0.008), location=(3.52 * math.cos(ja), 3.52 * math.sin(ja), TT_TOP + 0.004))
    jw.rotation_euler = (0, 0, ja)
    bl.assign(jw, S["mat_jewel"])
    jw.parent = S["wheel"]
    fl = bl.plane("Floor", 80.0, (0, 0, 0))
    bl.assign(fl, bl.principled("FloorMat", base=(0.007, 0.006, 0.006), roughness=0.3, Specular=0.5))

    # light: the strobe halo above the wheel, a top spot, a rim from behind, a grazing key, the hero spot
    S["mat_halo"] = emit_mat("Halo", "#FFF0DC", 6.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=R_RING, minor_radius=0.025, major_segments=192, minor_segments=12,
                                     location=(0, 0, 3.4))
    S["halo"] = bpy.context.active_object
    bl.assign(S["halo"], S["mat_halo"])
    S["top"] = bl.spot_light("Top", 1500, (0, 0, 7.5), (0, 0, 0), spot_deg=62, blend=0.35, radius=0.3,
                             color=(1, 0.93, 0.84))
    S["rim"] = bl.area_light("Rim", 600, (0, 7.0, 6.5), target=(0, -3.2, 1.0), size=3, color=(1, 0.75, 0.5))
    S["key"] = bl.area_light("Key", 25, (-1.7, -3.7, 1.6), target=(-0.1, -3.2, 1.0), size=0.6, color=(1, 0.85, 0.7))
    S["herospot"] = bl.spot_light("HeroSpot", 400, (0.6, -5.6, 3.2), (0, -3.2, 1.0), spot_deg=11, blend=0.5,
                                  radius=0.05, color=(1, 0.9, 0.8))
    S["haze"] = bl.box("HazeBox", size=(30, 30, 8), location=(0, 0, 4))
    S["mat_haze"] = haze_mat(0.0025)
    bl.assign(S["haze"], S["mat_haze"])
    bl.world((0, 0, 0), 0.0)

    # the lock-up: the one-piece traced mark and the type, flat brand emission (as panel A9), far from the wheel
    S["mat_lk"] = SB.brand_material("M_LK", SB.RAMP)
    SB.set_brand(S["mat_lk"], 1.0, 0.0)
    S["mat_micaf"] = SB.brand_material("M_MICAF", [(0.0, SB.MICAF_C), (1.0, SB.MICAF_C)])
    S["mat_studios"] = SB.brand_material("M_STUDIOS", [(0.0, SB.STUDIOS_C), (1.0, SB.STUDIOS_C)])
    for mm in (S["mat_micaf"], S["mat_studios"]):
        SB.set_brand(mm, 1.0, 0.0)
    S["lk_mark"] = SB.solid("LK_Mark", [SB.m(SB.MARK)], SB.DEPTH / 2, S["mat_lk"])
    S["lk_type"] = []
    for i, g in enumerate(SB.TRACE["glyphs"]):
        if i == 0:
            continue
        mat = S["mat_micaf"] if i in (2, 3, 5, 7, 8) else S["mat_studios"]
        S["lk_type"].append(SB.solid(f"LK_Type{i:02d}", g["polys"], 0.006, mat))
    for o in [S["lk_mark"]] + S["lk_type"]:
        o.location += LK_OFF

    S["cam"] = bl.add_camera("Cam", 50, (0, -8, 1.2), (0, 0, 1.0))
    S["cam"].data.clip_start = 0.01
    S["settings"] = bl.set_stage("lookdev", res=(960, 400), samples=64)
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.use_nodes = True
    nt = sc.node_tree
    nt.nodes.clear()
    rl = nt.nodes.new("CompositorNodeRLayers")
    gl = nt.nodes.new("CompositorNodeGlare")
    gl.name = "glare"
    gl.glare_type, gl.quality, gl.threshold, gl.size, gl.mix = "FOG_GLOW", "HIGH", 1.0, 8, -0.6
    co = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
    nt.links.new(gl.outputs["Image"], co.inputs["Image"])
    return S


# ------------------------------------------------------------------ panels (times from D_WHEEL_OF_LIFE.md, 18.0 s)
def front_theta(i):
    """Wheel rotation (deg) that puts sculpture i at the front (facing the -Y camera)."""
    return (-STEP * i) % 360.0


LK = SB.lockup_cam()
FRONT = Vector((0, -R_RING, H_M))
BASE = dict(theta=0.0, spin=0.0, top=1500, halo=6.0, rim=600, key=0.0, hero=0.0, heart=1.0, haze=0.0025, lock=None,
            fstop=None, focus=None, glare=-0.6, only_hero=False, glow=0.3, top_col=(1, 0.93, 0.84), bead=1.0,
            boost_i=None, boost_k=1.0)
FAR = dict(loc=(0.0, -11.0, 1.05), tgt=(0.0, -3.0, 1.0), lens=85)      # D03-D05: one held long-lens camera
PANELS = [
    dict(id="D01", t=1.0, beat="STILLNESS. Macro: one sculpture frozen mid-breath; a rim of light draws its edge.",
         cam=dict(loc=(-0.55, -4.3, 1.03), tgt=(-0.1, -3.22, 1.04), lens=100), theta=front_theta(21),
         top=250, halo=0.6, rim=900, key=25, fstop=2.0, bead=0.06),
    dict(id="D02", t=2.8, beat="THE WHEEL. Pull back: 24 frozen sculptures on a black turntable under a ring of light.",
         cam=dict(loc=(-3.2, -7.4, 1.3), tgt=(0.2, -0.5, 1.9), lens=24), top=1100),
    dict(id="D03", t=4.5, beat="TWENTY-FOUR MOMENTS. The lens lengthens; the ring flattens into a strip: five Ms in a row, "
                               "closed to open, like frames of film.",
         cam=FAR, theta=front_theta(18), fstop=2.0, top=1100, halo=4.0),
    dict(id="D04", t=5.8, beat="IT TURNS. The same camera holds. The wheel spins up toward one revolution a second; the "
                               "row smears.",
         cam=FAR, theta=front_theta(18), spin=6.0, fstop=2.0, top=1100, halo=4.0),
    dict(id="D05", t=6.6, beat="THE STROBE LOCKS. Same camera: a hard white flash every frame. The smear snaps sharp in the "
                               "same places, but each place now holds another instant: every M breathes. Only the jewel "
                               "in the rim races on.",
         # three frames after D03's framing (theta +45 deg): same slots, other sculptures; the jewel on the far rim
         cam=FAR, theta=front_theta(15), fstop=2.0, top=4200, top_col=(0.93, 0.97, 1.0), halo=14.0, rim=1200, glow=0.12,
         haze=0.0012, glare=-0.25),
    dict(id="D06", t=8.4, beat="THE HEARTBEAT CIRCLES. Rise high in front of the wheel, looking down: the ring of light that makes it live; "
                               "the beat runs round below.",
         cam=dict(loc=(0.0, -9.0, 7.0), tgt=(0.0, -0.6, 0.6), lens=28)),
    dict(id="D07", t=9.8, beat="THE DESCENT. The camera spirals down toward the front of the wheel, the gate; the beat "
                               "keeps circling.",
         cam=dict(loc=(4.2, -5.6, 3.4), tgt=(0.0, -2.6, 0.9), lens=35)),
    dict(id="D08", t=11.0, beat="ONE HEART. In the gate, front and centre, the M opens; its heart floods the bronze behind "
                                "it; it closes.",
         cam=dict(loc=(0.0, -5.6, 1.06), tgt=(0.0, -3.2, 1.0), lens=50), theta=front_theta(20), boost_i=20, boost_k=4.0),
    dict(id="D09", t=12.3, beat="THE LIGHT LETS GO. The strobe stops; in steady light the wheel slows, bringing one M home.",
         cam=dict(loc=(0.0, -5.4, 1.04), tgt=(0.0, -3.2, 1.0), lens=50), theta=front_theta(HERO) + 3.0, spin=-1.2,
         halo=3.0),
    dict(id="D10", t=13.2, beat="THE ONE FRAME. It stops in the gate. Only it stays lit, already at the size and place of the "
                                "logo.",
         lockmatch=True, theta=front_theta(HERO), top=0, halo=0.0, rim=250, hero=400, only_hero=True),
    dict(id="D11", t=14.8, beat="MICAF STUDIOS. The world goes to black; the M becomes the flat mark in place; the name "
                                "fades in.",
         lock=dict(mark=1.0, type=1.0)),
    dict(id="D12", t=17.4, beat="EXIT. The name leaves first, then the M's light; black.",
         lock=dict(mark=0.35, type=0.0)),
]


def apply(S, P):
    q = dict(BASE)
    q.update(P)
    sc = bpy.context.scene
    w = S["wheel"]
    w.animation_data_clear()
    if q["spin"]:
        for f, th in ((0, q["theta"] - q["spin"]), (1, q["theta"]), (2, q["theta"] + q["spin"])):
            w.rotation_euler.z = math.radians(th)
            w.keyframe_insert("rotation_euler", index=2, frame=f)
        for fc in w.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
        sc.render.use_motion_blur = True
        sc.render.motion_blur_shutter = 0.5
    else:
        w.rotation_euler.z = math.radians(q["theta"])
        sc.render.use_motion_blur = False
    sc.frame_set(1)
    S["top"].data.energy = q["top"]
    S["top"].data.color = q["top_col"]
    S["mat_heart"].node_tree.nodes["emit"].inputs["Strength"].default_value = 22.0 * q["bead"]
    S["rim"].data.energy = q["rim"]
    S["key"].data.energy = q["key"]
    S["herospot"].data.energy = q["hero"]
    S["mat_halo"].node_tree.nodes["emit"].inputs["Strength"].default_value = q["halo"]
    S["halo"].hide_render = q["halo"] <= 0
    S["mat_haze"].node_tree.nodes["vol"].inputs["Density"].default_value = q["haze"]
    S["mat_piece"].node_tree.nodes["bsdf"].inputs["Emission Strength"].default_value = q["glow"]
    sc.node_tree.nodes["glare"].mix = q["glare"]
    for i, o in S["piece_objs"]:
        o.material_slots[0].material = S["mat_dim"] if (q["only_hero"] and i != HERO) else S["mat_piece"]
    for i, (lo, hs, a) in enumerate(S["hearts"]):
        g = q["heart"] * (0.0 if (q["only_hero"] and i != HERO) else 1.0)
        lo.data.energy = g * (0.25 + 4.0 * a) * (q["boost_k"] if q["boost_i"] == i else 1.0)
        hs.hide_render = g <= 0
    lock = q["lock"]
    lk_objs = [S["lk_mark"]] + S["lk_type"]
    for o in lk_objs:
        o.hide_render = lock is None
    cam = S["cam"]
    if lock is not None:
        SB.set_brand(S["mat_lk"], lock["mark"], 0.0)
        for mm in (S["mat_micaf"], S["mat_studios"]):
            SB.set_brand(mm, lock["type"], 0.0)
        for o in S["lk_type"]:
            o.hide_render = lock["type"] <= 0
        cam.location = Vector(LK["loc"]) + LK_OFF
        cam.data.lens = LK["lens"]
        cam.data.dof.use_dof = False
        bpy.context.view_layer.update()
        bl.look_at(cam, Vector(LK["tgt"]) + LK_OFF)
        sc.camera = cam
        return
    if P.get("lockmatch"):                                  # the A9 lock-up camera, scaled onto the front sculpture
        base, mc = Vector((0, -R_RING, H_M)), Vector((XC, 0, ZC))
        P = dict(P, cam=dict(loc=tuple(base + SC * (Vector(LK["loc"]) - mc)),
                             tgt=tuple(base + SC * (Vector(LK["tgt"]) - mc)), lens=LK["lens"]))
    cam.location = P["cam"]["loc"]
    cam.data.lens = P["cam"]["lens"]
    bpy.context.view_layer.update()
    bl.look_at(cam, P["cam"]["tgt"])
    d = cam.data.dof
    d.use_dof = q["fstop"] is not None
    if d.use_dof:
        d.aperture_fstop = q["fstop"]
        d.focus_distance = q["focus"] or (Vector(P["cam"]["tgt"]) - Vector(P["cam"]["loc"])).length
    sc.camera = cam
    return {k: (list(v) if isinstance(v, (tuple, list)) else v) for k, v in P["cam"].items()}


def render_strip(S, out, res=(384, 160), samples=32):
    """The front sculpture on 12 consecutive strobe frames (every 2nd frame of one 1 s beat): what the audience sees
    at one place on screen while the wheel turns 15 deg per frame."""
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.cycles.samples = samples
    rows = []
    for k in range(12):
        f = 2 * k
        P = dict(id=f"S{k:02d}", cam=dict(loc=(0.0, -5.05, 1.02), tgt=(0.0, -3.2, 1.0), lens=50),
                 theta=(STEP * f) % 360.0, top=2000, halo=8.0)
        apply(S, P)
        bl.guard_resolution()
        sc.render.filepath = str(out / f"strip_{k:02d}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        i_front = (-f) % N_ST          # sculpture i sits at -90 + 15 i + 15 f deg: at the front when i = -f (mod 24)
        rows.append({"cell": k, "strobe_frame": f, "front_sculpture": i_front, "phase": round(phase(i_front), 4),
                     "beat": round(beat(phase(i_front)), 3), "seconds": round(time.time() - t, 2)})
        print(f"SF_STRIP {k} f{f} sculpture {i_front} phase {phase(i_front):.3f} beat {beat(phase(i_front)):.2f}",
              flush=True)
    return rows


def render_sketch(S, out, n_blur, n_lock):
    """Motion sketch of the strobe lock, fixed D05 camera, the wheel at 15 deg per frame throughout:
    n_blur frames in steady light (180-degree shutter: the sculptures smear), then n_lock frames under the strobe
    (one short flash per frame = no blur: the wheel seems to stop and every M breathes)."""
    sc = bpy.context.scene
    d = out / "sketch"
    d.mkdir(parents=True, exist_ok=True)
    cam = dict(loc=(-1.8, -6.1, 1.55), tgt=(0.0, -1.5, 0.85), lens=35)   # 3/4 view: the Ms and the index jewel
    rows = []
    for f in range(n_blur + n_lock):
        lock = f >= n_blur
        P = dict(id=f"K{f:03d}", cam=cam, theta=(STEP * f) % 360.0, spin=0.0 if lock else STEP)
        if lock:
            P.update(top=2600, halo=14.0, glare=-0.4)
        apply(S, P)
        bl.guard_resolution()
        sc.render.filepath = str(d / f"f{f + 1:04d}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        i_front = (-f) % N_ST
        rows.append({"frame": f + 1, "strobe": lock, "theta": round((STEP * f) % 360.0, 2), "front_sculpture": i_front,
                     "front_beat": round(beat(phase(i_front)), 3), "seconds": round(time.time() - t, 2)})
        print(f"SF_SKETCH f{f + 1} {'strobe' if lock else 'steady'} {rows[-1]['seconds']}s", flush=True)
    return rows


def render_held(S, out, n_still, n_spin, n_lock):
    """Proof P1b (4 Dec 2026, after critic 2): the board's own held frame (D03-D05, FAR, 85 mm f/2) at normal speed.
    n_still frames at rest in D03's soft warm light; n_spin frames of spin-up in steady light (180-degree shutter), the
    speed easing in AND out (smoothstep) from 0 to 15 deg/frame, so the apparent motion settles into the lock; then
    n_lock frames under the strobe in D05's light (no blur). The rest angle is offset so the first strobe frame is
    slot-aligned with D03's framing (the same places)."""
    sc = bpy.context.scene
    d = out / "held"
    d.mkdir(parents=True, exist_ok=True)
    sm = lambda u: u * u * (3 - 2 * u)
    speeds = [STEP * sm(k / n_spin) for k in range(1, n_spin + 1)]
    turn = sum(speeds)
    th0 = front_theta(18) - (turn % STEP)          # after the spin-up, theta is slot-aligned again
    soft = dict(cam=FAR, fstop=2.0, top=1100, halo=4.0)
    hard = dict(cam=FAR, fstop=2.0, top=4200, top_col=(0.93, 0.97, 1.0), halo=14.0, rim=1200, glow=0.12,
                haze=0.0012, glare=-0.25)
    rows, th = [], th0
    for f in range(n_still + n_spin + n_lock):
        if f < n_still:
            kind, spin = "still", 0.0
        elif f < n_still + n_spin:
            kind, spin = "spinup", speeds[f - n_still]
            th += spin
        else:
            kind, spin = "strobe", 0.0
            th += STEP
        P = dict(id=f"H{f:03d}", theta=th % 360.0, spin=spin, **(hard if kind == "strobe" else soft))
        apply(S, P)
        bl.guard_resolution()
        sc.render.filepath = str(d / f"f{f + 1:04d}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        rows.append({"frame": f + 1, "kind": kind, "strobe": kind == "strobe", "theta": round(th % 360.0, 3),
                     "speed_deg_per_frame": round(spin if kind != "strobe" else STEP, 3),
                     "seconds": round(time.time() - t, 2)})
        print(f"SF_HELD f{f + 1} {kind} {rows[-1]['speed_deg_per_frame']} {rows[-1]['seconds']}s", flush=True)
    return rows


def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    out.mkdir(parents=True, exist_ok=True)
    S = build()
    sc = bpy.context.scene
    if "--samples" in a:
        sc.cycles.samples = int(a[a.index("--samples") + 1])
    if "--res" in a:
        rx, ry = (int(v) for v in a[a.index("--res") + 1].split("x"))
        sc.render.resolution_x, sc.render.resolution_y = rx, ry
    log = {"settings": {k: v for k, v in S["settings"].items() if isinstance(v, (int, float, str, list, tuple, bool))},
           "samples": sc.cycles.samples, "res": [sc.render.resolution_x, sc.render.resolution_y],
           "view_transform": "Standard", "wheel": dict(N_ST=N_ST, STEP=STEP, R_RING=R_RING, SC=SC, H_M=H_M,
                                                     HERO=HERO, OPEN_D_logo_m=round(OPEN_D, 4)),
           "sculptures": [{"i": i, "phase": round(phase(i), 4), "beat": round(beat(phase(i)), 3)} for i in range(N_ST)],
           "panels": []}
    for P in PANELS:
        if only and P["id"] not in only:
            continue
        rc = apply(S, P)
        bl.guard_resolution()
        sc.render.filepath = str(out / f"{P['id']}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        dt = round(time.time() - t, 2)
        print(f"SF_PANEL {P['id']} {dt}s", flush=True)
        log["panels"].append({"id": P["id"], "t": P["t"], "beat": P["beat"], "seconds": dt,
                              "theta": P.get("theta", 0.0), "cam": rc, "lock": P.get("lock")})
    if "--strip" in a:
        log["strip"] = render_strip(S, out)
    if "--sketch" in a:
        nb, nl = (int(v) for v in a[a.index("--sketch") + 1].split(","))
        log["sketch"] = render_sketch(S, out, nb, nl)
    if "--held" in a:
        n1, n2, n3 = (int(v) for v in a[a.index("--held") + 1].split(","))
        log["held"] = render_held(S, out, n1, n2, n3)
    old = out / "panels.json"
    if old.exists():
        prev = json.load(open(old))
        if only is not None or "--strip" in a or "--sketch" in a or "--held" in a:
            if not log["panels"] and "res" in prev:          # a proofs-only run keeps the panels' own settings
                log["aux_render"] = {"res": log["res"], "samples": log["samples"]}
                log["res"], log["samples"] = prev["res"], prev["samples"]
            have = {q["id"]: q for q in prev.get("panels", [])}
            have.update({q["id"]: q for q in log["panels"]})
            log["panels"] = [have[q["id"]] for q in PANELS if q["id"] in have]
            if "strip" not in log and "strip" in prev:
                log["strip"] = prev["strip"]
            for key in ("sketch", "held"):
                if key not in log and key in prev:
                    log[key] = prev[key]
    with open(out / "panels.json", "w") as fh:
        json.dump(log, fh, indent=1)
    (out.parent / "scenes").mkdir(exist_ok=True)
    bl.save(str(out.parent / "scenes" / "storyboard_d_wheel.blend"))


if __name__ == "__main__":
    main()
