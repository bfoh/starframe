"""MICAF STUDIOS ident 01: shared scene module (Blender 3.6, headless).

Identity geometry, the lock-up camera and the brand materials, built only from the CLEANED trace of the approved
logo (`brand/clean/micaf_clean.json`, TRACE-IOU 0.9967). Every script of this production imports it, so the
storyboard, identity check and blocking shots all use the same mark.

    sys.path.insert(0, ".../productions/micaf_ident01/scripts"); import micaf_scene as MS
    ids = MS.build_identity()     # one-piece M, three pieces, 12 type glyphs, two cut-light cards
    cam = MS.lockup_camera()

Coordinates.
- Trace metres: x right, y up, origin at the logo image centre (logo_reconstruct).
- World: the lock-up's content centre (bounding box of all 13 glyphs) sits on the camera axis at (0, 0, ZC); the
  logo's front faces lie on the plane y = 0 and face -y.
- The lock-up camera is at (0, -D, ZC), looks along +y, 50 mm on a 36 mm sensor with no lens shift, so camera_qc and
  cut_qc (pinhole, horizontal fit) project exactly what is rendered.

Proposals still open with the Director (PLAN.md section 8): lens and mark width (D-7), extrusion depth (D-8), the split
into pieces (D-9). Change them here only, then re-run identity/id_check.py: ray_align is exact for one lens only.
"""
import json
import math
import pathlib
import sys

ROOT = pathlib.Path("/Users/ebenezerbarning/Desktop/STARFRAME")
PROD = ROOT / "productions" / "micaf_ident01"
for _p in (ROOT / "lib", ROOT / ".claude/skills/studio-identity-typography/scripts",
           ROOT / ".claude/skills/3d-modeling-materials/scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import bmesh  # noqa: E402
import bpy  # noqa: E402
import mathutils  # noqa: E402
from mathutils import Vector  # noqa: E402

import emblem_builder as EB  # noqa: E402
import logo_to_3d as L3  # noqa: E402
from starframe import bl  # noqa: E402

CLEAN = PROD / "brand" / "clean" / "micaf_clean.json"
DATA = L3.load(CLEAN)
MPP = DATA["metres_per_px"]                  # metres per UPSCALED px
UP = DATA["upscale"]
W_UP, H_UP = DATA["image_size"]

# ---- proposals (PLAN.md "Derived framing"; D-7, D-8 open) ----
LENS, SENSOR = 50.0, 36.0
MARK_W_FRAC = 0.27            # mark width / frame width at the lock-up
ZC = 1.0                      # height of the lock-up camera axis
DEPTH_FRAC = 0.06             # extrusion depth / logo image height (storyboard value)
COMP = (1920, 1080)           # composition frame: 16:9, composed for a centred 2.39:1 extraction

# ---- measured brand colours (BRIEF.md; panel A9 reproduced them within 1 code value) ----
RED, ORANGE = "#E62226", "#FE8F40"
RAMP = [(0.0, RED), (0.34, RED), (0.50, "#EE4A2D"), (0.66, "#F77635"), (0.82, ORANGE), (1.0, ORANGE)]
MICAF_C, STUDIOS_C = "#E92525", "#F79A59"
WARM = ["#8E0F1A", "#E62226", "#EE4A2D", "#F25F30", "#FE8F40", "#FFB35C", "#FFD08A", "#FFF0D6"]
CUT_STRIKE, CUT_LOCK = "#FFF4E2", "#FFFFFF"

# reading order (PLAN beat 9): glyph index in the trace -> object name
MICAF_G = [(2, "M"), (3, "I"), (5, "C"), (7, "A"), (8, "F")]
STUDIOS_G = [(1, "S1"), (4, "T"), (6, "U"), (9, "D"), (10, "I"), (11, "O"), (12, "S2")]


def srgb2lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)


def src_px(pm):
    """Trace metres -> source-image px (706x555 JPEG, edge coordinates)."""
    return ((pm[0] / MPP + W_UP / 2) / UP, (H_UP / 2 - pm[1] / MPP) / UP)


# ---- the mark's 11 corners, read from the cleaned trace (never typed in) ----
_EXPECT = {"BR": (604.5, 348.7), "TR": (604.5, 17.6), "VR": (490.5, 17.6), "T1": (246.8, 253.5),
           "VA": (330.0, 140.7), "VL": (207.1, 16.6), "TL": (100.6, 16.6), "BL": (100.7, 349.2),
           "B1": (308.0, 349.2), "T2": (445.1, 219.8), "B2": (359.1, 349.0)}
_MARK = [tuple(p) for p in DATA["glyphs"][0]["polys"][0]]
assert len(DATA["glyphs"][0]["polys"]) == 1 and len(_MARK) == 11, "cleaned mark must be one 11-corner polygon"
C = {}
for _k, _e in _EXPECT.items():
    _d = [math.dist(src_px(p), _e) for p in _MARK]
    _i = min(range(11), key=_d.__getitem__)
    assert _d[_i] < 3.0, f"corner {_k} not found near {_e} (nearest {_d[_i]:.2f} px)"
    C[_k] = _MARK[_i]
assert len({C[k] for k in C}) == 11


def _isect(p1, p2, p3, p4):
    """Intersection of the infinite lines p1p2 and p3p4."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / den, (a * (y3 - y4) - (y1 - y2) * b) / den)


# seams: each slash extended past its tip to the far edge of the mark (PLAN section 2)
C["S1"] = _isect(C["VA"], C["T1"], C["BL"], C["B1"])      # upper slash -> bottom edge
C["S2"] = _isect(C["B2"], C["T2"], C["VR"], C["TR"])      # lower slash -> top edge
PIECES = {"RedPillar": ["TL", "VL", "VA", "T1", "S1", "BL"],
          "Bridge": ["S1", "T1", "VR", "S2", "T2", "B1"],
          "OrangePillar": ["S2", "TR", "BR", "B2", "T2"]}
CUTS = {"CutUpper": ["VL", "VA", "T1", "VR"], "CutLower": ["B1", "T2", "B2"]}

# ---- lock-up framing ----
_all = [p for g in DATA["glyphs"] for poly in g["polys"] for p in poly]
CX_M = (min(p[0] for p in _all) + max(p[0] for p in _all)) / 2
CY_M = (min(p[1] for p in _all) + max(p[1] for p in _all)) / 2
XL, XR = min(p[0] for p in _MARK), max(p[0] for p in _MARK)
MARK_W_M = XR - XL
F_PLANE = MARK_W_M / MARK_W_FRAC              # frame width at the logo plane (m)
D = F_PLANE * LENS / SENSOR                   # lock-up camera distance (m)


def world(pm, y=0.0):
    return Vector((pm[0] - CX_M, y, pm[1] - CY_M + ZC))


def comp_px(pm, frame=COMP):
    """Trace metres -> composition-frame px at the lock-up."""
    k = frame[0] / F_PLANE
    return (frame[0] / 2 + (pm[0] - CX_M) * k, frame[1] / 2 - (pm[1] - CY_M) * k)


def ref_box(frame=COMP):
    """trace_ref.py --box for the lock-up: where the whole logo IMAGE sits in the composition frame."""
    k = frame[0] / F_PLANE
    iw_m, ih_m = DATA["frame_width_m"], DATA["height_m"]
    return (frame[0] / 2 - (CX_M + iw_m / 2) * k, frame[1] / 2 - (ih_m / 2 - CY_M) * k, iw_m * k, ih_m * k)


W = {k: world(v) for k, v in C.items()}        # corners in world space
THROAT = W["VA"]                               # where the V meets the slash
FRAME_DATA = dict(DATA, frame_width_m=F_PLANE)


def _orient_ccw(poly):
    a = 0.5 * sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))
    return poly if a > 0 else poly[::-1]


_UPRIGHT = mathutils.Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4()


def _solid(name, poly_m, depth):
    poly_m = _orient_ccw(list(poly_m))
    cx = sum(p[0] for p in poly_m) / len(poly_m)
    cy = sum(p[1] for p in poly_m) / len(poly_m)
    o = EB.solid(name, [[(x - cx, y - cy) for x, y in poly_m]], depth, 0.0, z_offset=-depth)
    o.matrix_world = mathutils.Matrix.Translation(world((cx, cy))) @ _UPRIGHT
    return o


def _brand_uv(o):
    """Rest-pose gradient coordinate: u = x across the mark (0 at its left edge, 1 at its right), stored as UV so it
    travels with a moving piece (PLAN: never computed from world or object coordinates)."""
    me = o.data
    uv = me.uv_layers.new(name="brand_u")
    M = o.matrix_world
    for loop in me.loops:
        x = (M @ me.vertices[loop.vertex_index].co).x + CX_M
        uv.data[loop.index].uv = ((x - XL) / MARK_W_M, 0.5)


def _flat(name, poly_m, y=-1e-4):
    bm = bmesh.new()
    vs = [bm.verts.new(world(p, y)) for p in poly_m]
    f = bm.faces.new(vs)
    bmesh.ops.triangulate(bm, faces=[f])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return bl.link(bpy.data.objects.new(name, me))


def build_identity(depth_frac=DEPTH_FRAC, ray=True, lens=LENS):
    """Everything is built at the rest (lock-up) pose. Returns a dict of objects."""
    depth = depth_frac * DATA["height_m"]
    g = L3.build(DATA, depth_frac=depth_frac, bevel_frac=0.0, prefix="G", z_center=ZC, stroke_frac=0,
                 rim_only=False, clean=False)
    shift = mathutils.Matrix.Translation((-CX_M, 0.0, -CY_M))
    for o in g:
        o.matrix_world = shift @ o.matrix_world
    one = g[0]
    one.name = one.data.name = "M_OnePiece"
    micaf, studios = [], []
    for idx, nm in MICAF_G:
        g[idx].name = g[idx].data.name = f"T_MICAF_{nm}"
        micaf.append(g[idx])
    for idx, nm in STUDIOS_G:
        g[idx].name = g[idx].data.name = f"T_STUDIOS_{nm}"
        studios.append(g[idx])
    pieces = [_solid(nm, [C[k] for k in keys], depth) for nm, keys in PIECES.items()]
    bpy.context.view_layer.update()
    for o in [one] + pieces:
        _brand_uv(o)
    if ray:
        L3.ray_align([one] + pieces + micaf + studios, FRAME_DATA, lens=lens, depth_frac=depth_frac, z_center=ZC,
                     sensor=SENSOR)
    cuts = [_flat(nm, [C[k] for k in keys]) for nm, keys in CUTS.items()]
    return {"one": one, "pieces": pieces, "micaf": micaf, "studios": studios, "type": micaf + studios,
            "cuts": cuts, "depth": depth}


def lockup_camera(name="CamLock", lens=LENS, dist=None):
    """Front-on lock-up camera on the content axis; `dist` defaults to the distance that puts the mark at
    MARK_W_FRAC of the frame width with this lens."""
    d = dist if dist is not None else F_PLANE * lens / SENSOR
    cd = bpy.data.cameras.new(name)
    cd.lens, cd.sensor_width, cd.sensor_fit = lens, SENSOR, "HORIZONTAL"
    cd.clip_start, cd.clip_end = 0.005, d + 200.0
    cam = bl.link(bpy.data.objects.new(name, cd))
    cam.rotation_mode = "XYZ"
    cam.rotation_euler = (math.pi / 2, 0.0, 0.0)
    cam.location = (0.0, -d, ZC)
    bpy.context.scene.camera = cam
    return cam


# ---- materials ----
def brand_material(name="MarkBrand"):
    """Gradient from the rest-pose UV 'brand_u'. Base colour = ramp x albedo, emission = ramp x strength."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    uvn = nt.nodes.new("ShaderNodeUVMap")
    uvn.uv_map = "brand_u"
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = RAMP[0][0], (*srgb2lin(RAMP[0][1]), 1)
    els[1].position, els[1].color = RAMP[-1][0], (*srgb2lin(RAMP[-1][1]), 1)
    for pos, h in RAMP[1:-1]:
        els.new(pos).color = (*srgb2lin(h), 1)
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.name = "albedo"
    mix.inputs[1].default_value = (0, 0, 0, 1)
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    p.name = "bsdf"
    p.inputs["Roughness"].default_value = 0.38
    p.inputs["Specular"].default_value = 0.35
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    L = nt.links.new
    L(uvn.outputs["UV"], sep.inputs[0])
    L(sep.outputs["X"], ramp.inputs["Fac"])
    L(ramp.outputs["Color"], mix.inputs[2])
    L(mix.outputs["Color"], p.inputs["Base Color"])
    L(ramp.outputs["Color"], p.inputs["Emission"])
    L(p.outputs[0], out.inputs["Surface"])
    set_brand(mat, 1.0, 0.0)
    return mat


def set_brand(mat, emit, albedo, frame=None):
    nt = mat.node_tree
    s = nt.nodes["bsdf"].inputs["Emission Strength"]
    a = nt.nodes["albedo"].inputs["Fac"]
    s.default_value, a.default_value = emit, albedo
    if frame is not None:
        s.keyframe_insert("default_value", frame=frame)
        a.keyframe_insert("default_value", frame=frame)


def emit_material(name, hexcol, strength=1.0):
    """Pure emission (no BSDF): colour and strength stay unlinked, so both are directly keyable."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.name = "emit"
    e.inputs["Color"].default_value = (*srgb2lin(hexcol), 1)
    e.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], out.inputs["Surface"])
    return mat


def set_emit(mat, strength=None, hexcol=None, frame=None):
    e = mat.node_tree.nodes["emit"]
    if strength is not None:
        e.inputs["Strength"].default_value = strength
        if frame is not None:
            e.inputs["Strength"].keyframe_insert("default_value", frame=frame)
    if hexcol is not None:
        e.inputs["Color"].default_value = (*srgb2lin(hexcol), 1)
        if frame is not None:
            e.inputs["Color"].keyframe_insert("default_value", frame=frame)


def linear_keys(id_data):
    ad = getattr(id_data, "animation_data", None)
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"


def standard_view(scene=None, glare=False, glare_size=7):
    """Standard view transform: emission 1.0 renders the exact brand sRGB (MEASURED on storyboard panel A9)."""
    sc = scene or bpy.context.scene
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = 0.0
    sc.view_settings.gamma = 1.0
    w = sc.world or bpy.data.worlds.new("World")
    sc.world = w
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0, 0, 0, 1)
    bg.inputs["Strength"].default_value = 0.0
    if glare:
        sc.use_nodes = True
        nt = sc.node_tree
        nt.nodes.clear()
        rl = nt.nodes.new("CompositorNodeRLayers")
        gl = nt.nodes.new("CompositorNodeGlare")
        # size 7 = the glow may cover a quarter of the image (Blender 3.6 manual: size is relative to the image).
        # Size 8 (storyboard) lifted the whole frame to grey during the strikes (blocking v01, f29-f61).
        gl.glare_type, gl.quality, gl.threshold, gl.size = "FOG_GLOW", "MEDIUM", 1.02, glare_size
        comp = nt.nodes.new("CompositorNodeComposite")
        nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
        nt.links.new(gl.outputs["Image"], comp.inputs["Image"])


def summary():
    """Numbers for the identity log."""
    return {"lens_mm": LENS, "sensor_mm": SENSOR, "mark_w_frac": MARK_W_FRAC, "depth_frac": DEPTH_FRAC,
            "mark_w_m": round(MARK_W_M, 6), "frame_w_at_plane_m": round(F_PLANE, 6), "lockup_distance_m": round(D, 6),
            "content_centre_m": [round(CX_M, 6), round(CY_M, 6)],
            "corners_src_px": {k: [round(v, 2) for v in src_px(p)] for k, p in C.items()},
            "corners_comp_px": {k: [round(v, 1) for v in comp_px(p)] for k, p in C.items()},
            "ref_box_comp_px": [round(v, 3) for v in ref_box()]}
