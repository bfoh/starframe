"""OFFICIAL TIPSY TV, Pilot 001, PROOF 02: "The Impossible Perspective", upright monumental letters.

Global film frames 144-311 (6.0-13.0 s at 24 fps); scene frame number = global frame number.
The five letters come from an UPRIGHT CANDIDATE wordmark (brand/candidates/<KEY>/word_clean.json,
a proposal: the client's approved italic logo is not replaced). They are built once, by script,
and never move: only the camera and the lights are animated.

    blender36 -b --factory-startup --python-exit-code 1 --python p02_scene.py -- \
        --out DIR --stage blocking|motion|lookdev --render 1 [--res 960x540] \
        --opt type=A_LOGO_PROPORTIONED --opt look=clay|id|lit --opt cam=PATH.json | --opt scout=SCOUTS.json

cam=PATH.json   per-frame camera from p02_camera.py: loc (m), quaternion (w,x,y,z), lens, shift,
                focus distance, and the light schedule (front-light factor per frame)
scout=FILE.json static views, frames 1..N: {"views": [{"name", "loc_H", "target_H", "lens"}]}
look=clay       neutral clay letters (one material), dark floor, sun key + sky fill (geometry first)
look=id         flat emission ID pass for word_legibility.py (front faces red 40*(i+1), backs green)
look=lit        the cinematic look: satin silver-white metal fronts, darker metallic sides,
                champagne-gold bevels, navy floor and world; warm grazing sun, golden glow behind
                the word (seen through the passages), and a large soft front source whose strength
                follows the path's light schedule (the Shot 03/04 illumination transition)
mist=1          also write a 16-bit mist (depth) pass to OUT/mist/ (EffectCraft atmosphere matte)

Units: metres; cap height H (default 20 m); front faces on y = 0 facing -Y; depth to +y.
"""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
SK = ROOT / ".claude" / "skills"
for s in ("studio-identity-typography", "3d-modeling-materials", "cinematic-lighting-vfx", "cinematography"):
    sys.path.insert(0, str(SK / s / "scripts"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_pilot001" / "scripts"))

import bpy  # noqa: E402
import mathutils  # noqa: E402
import numpy as np  # noqa: E402

import emblem_builder as EB  # noqa: E402
import proof01_scene as P1  # noqa: E402  (Proof 01 helpers: load_letters, camera_log, look_id, id pass)
from starframe import bl, demo  # noqa: E402

PROD = HERE.parents[1]
G0, G1 = 144, 311
SENSOR = 36.0
NAMES = ["T", "I", "P", "S", "Y"]


# ------------------------------------------------------------------ letters

def solid(name, polys, depth, bevel_width, segments=4, profile=0.5, z_offset=0.0, rim_only=True, clamp=False,
          angle_deg=30.0, clean_frac=0.005):
    """emblem_builder.solid with the overlap clamp switchable. With the clamp ON, a dense curved outline
    (the S: 282 points, edges ~0.02 H) clamps the bevel to almost nothing: geom_test v1 had 35 bevel
    faces on the S and 17 on the P against 122 on the T, and smooth shading across the unbevelled rim
    made the S look twisted (21 Nov 2026). The counters' radii (>= 0.1 H) exceed the bevel (0.03 H), so
    without the clamp the bevel cannot fold over itself; mesh_integrity checks that."""
    import bmesh
    if len(polys) == 1 and len(polys[0]) <= 16:
        # simple straight glyph (T, I, Y): build the prism directly with n-gon caps (no fill triangles:
        # the T's collinear arm-underside points made 7 zero-area cap triangles, MEASURED 21 Nov 2026)
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        pts = polys[0]
        area2 = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
        if area2 < 0:
            pts = pts[::-1]
        back = [bm.verts.new((x, y, z_offset)) for x, y in pts]
        front = [bm.verts.new((x, y, z_offset + depth)) for x, y in pts]
        bm.faces.new(front)
        bm.faces.new(back[::-1])
        n = len(pts)
        for k in range(n):
            bm.faces.new((back[k], back[(k + 1) % n], front[(k + 1) % n], front[k]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(o)
    else:
        cu_obj = bl.curve_from_polys(name + "_curve", polys, extrude=depth / 2, bevel=0.0)
        o = bl.to_mesh(cu_obj, name)
        for v in o.data.vertices:
            v.co.z += depth / 2 + z_offset
    # merge the curve fill's cap TRIANGLES into n-gons: the bevel slides new vertices along the edges
    # leaving each rim vertex, and a long sliver triangle edge sends them metres into the cap (spikes;
    # geom_test v2, 21 Nov 2026). Only coplanar neighbours merge (0.5 deg), so curved sides stay.
    bm = bmesh.new()
    bm.from_mesh(o.data)
    caps = [f for f in bm.faces if abs(f.normal.z) > 0.999]
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(0.5), verts=[], edges=list({e for f in caps for e in f.edges}),
                             delimit=set())
    # ...then re-triangulate the merged caps with BEAUTY (max-min angle): internal edges now run across
    # the stroke, roughly perpendicular to the rim, which is what the bevel needs. A single concave
    # n-gon cap (the S) rendered with a dark hole in geom_test v3.
    caps = [f for f in bm.faces if abs(f.normal.z) > 0.999 and len(f.verts) > 3]
    if not (len(polys) == 1 and len(polys[0]) <= 16):
        bmesh.ops.triangulate(bm, faces=caps, quad_method="BEAUTY", ngon_method="BEAUTY")
    bm.to_mesh(o.data)
    bm.free()
    if bevel_width > 0:
        m = o.modifiers.new("Bevel", "BEVEL")
        m.width = bevel_width
        m.segments = segments
        m.profile = profile
        m.use_clamp_overlap = clamp
        m.harden_normals = True
        m.limit_method = "ANGLE"
        m.angle_limit = math.radians(angle_deg)
        if rim_only:
            EB._rim_weights(o)
            m.limit_method = "WEIGHT"
    o.data.use_auto_smooth = True
    o.data.auto_smooth_angle = math.radians(angle_deg)
    w = o.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
    w.keep_sharp = True
    if bevel_width > 0:
        EB.apply_bevel_and_clean(o, dist=bevel_width * clean_frac)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def solid_rim(name, polys, depth, bw, segments=4, z_offset=0.0):
    """Rim-bevelled solid built directly, without the Bevel modifier, for outlines whose minimum radius
    exceeds the bevel (engineer_outlines.py rounds the P and S corners to 1.2 * bevel). Each rim is a
    quarter-round of radius bw in `segments` rings: ring k at angle phi_k is the outline inset by
    bw*(1 - cos phi_k) (exact mitred parallel offset) at depth bw*(1 - sin phi_k) from the cap. Vertex
    normals are set analytically (custom split normals), so the bevel shades as a true round and meets
    the cap and the side wall without a seam. Why: the modifier's overlap clamp reduced the P and S
    bevels to 4 mm and 0 mm (MEASURED 21 Nov 2026, scout v1_lit), and without the clamp it folded."""
    import bmesh
    loops = []
    for i, poly in enumerate(polys):
        P = np.array(poly, float)
        if np.allclose(P[0], P[-1]):
            P = P[:-1]
        a2 = float(np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]))
        if (i == 0) != (a2 > 0):          # outer CCW, holes CW: the left normal then points into material
            P = P[::-1]
        loops.append(P)
    z_top, z_bot = z_offset + depth, z_offset
    phis = [k * (math.pi / 2) / segments for k in range(segments + 1)]
    bm = bmesh.new()
    vn = {}
    rings = []
    for P in loops:
        e = np.roll(P, -1, 0) - P
        e /= np.linalg.norm(e, axis=1)[:, None]
        nl = np.stack([-e[:, 1], e[:, 0]], 1)
        na = np.roll(nl, 1, 0)
        mdir = na + nl
        mdir /= np.linalg.norm(mdir, axis=1)[:, None]
        miter = 1.0 / np.clip(np.sum(mdir * na, 1), 0.25, None)
        F, B = [], []
        for phi in phis:
            inset, dz = bw * (1 - math.cos(phi)), bw * (1 - math.sin(phi))
            Q = P + mdir * (inset * miter)[:, None]
            rf = [bm.verts.new((q[0], q[1], z_top - dz)) for q in Q]
            rb = [bm.verts.new((q[0], q[1], z_bot + dz)) for q in Q]
            for v, o2 in zip(rf, -mdir):
                vn[v] = (o2[0] * math.cos(phi), o2[1] * math.cos(phi), math.sin(phi))
            for v, o2 in zip(rb, -mdir):
                vn[v] = (o2[0] * math.cos(phi), o2[1] * math.cos(phi), -math.sin(phi))
            F.append(rf)
            B.append(rb)
        n = len(P)
        for R in (F, B):
            for k in range(segments):
                for j in range(n):
                    bm.faces.new((R[k][j], R[k][(j + 1) % n], R[k + 1][(j + 1) % n], R[k + 1][j]))
        for j in range(n):
            bm.faces.new((B[0][j], B[0][(j + 1) % n], F[0][(j + 1) % n], F[0][j]))
        rings.append((F[-1], B[-1]))
    for side in (0, 1):
        edges = []
        for r in rings:
            ring = r[side]
            edges += [bm.edges.get((ring[j], ring[(j + 1) % len(ring)])) for j in range(len(ring))]
        bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=True, edges=edges,
                                normal=(0.0, 0.0, 1.0 if side == 0 else -1.0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.verts.index_update()
    normals = [None] * len(bm.verts)
    for v in bm.verts:
        normals[v.index] = vn[v]
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    me.use_auto_smooth = True
    me.normals_split_custom_set_from_vertices(normals)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def build_letters(data, H, depth_h, bevel_h, mode="rim", segments=4, profile=0.5, clamp=False):
    """Each glyph an extruded solid, front face on y=0. mode=all bevels every edge sharper than
    30 deg (rims AND vertical corners: highlights run around the whole letter); mode=rim bevels
    only the front/back rims. Bevel width = min(bevel_h*H, 0.25 * the glyph's stroke width)."""
    import logo_to_3d as L3
    depth, bevel = depth_h * H, bevel_h * H
    up = mathutils.Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4()
    out = []
    for i, g in enumerate(data["glyphs"]):
        polys = [[tuple(p) for p in poly] for poly in g["polys"]]
        cx = sum(p[0] for p in polys[0]) / len(polys[0])
        cy = sum(p[1] for p in polys[0]) / len(polys[0])
        local = [[(x - cx, y - cy) for x, y in poly] for poly in polys]
        bw = min(bevel, 0.25 * L3.stroke_width(local))
        if mode == "plan":
            # MEASURED per letter (stages/scout/bevel_c*_b*, 21 Nov 2026): straight letters bevel every
            # edge > 30 deg with no overlap clamp (the clamp collapsed the T's bevel: 79 % hard edges);
            # curved letters bevel the rims WITH the clamp (without it: 123 / 753 self-intersecting face
            # pairs on P / S at their terminals and bowl joins; with it: 0 and 0)
            # T, I and Y are built as n-gon prisms (see solid) and bevel every edge; with fill-triangle
            # caps the T had 7 zero-area faces and the Y 7 self-intersections (MEASURED, then fixed)
            curved = NAMES[i] in ("P", "S")
            rim, cl = curved, curved
        else:
            rim, cl = mode == "rim", clamp
        if mode == "plan" and data.get("engineered") and NAMES[i] in data["engineered"]["glyphs"]:
            o = solid_rim(f"L{i:02d}", local, depth, bw, segments=segments, z_offset=-depth)
        else:
            o = solid(f"L{i:02d}", local, depth, bw, segments=segments, profile=profile,
                      z_offset=-depth, rim_only=rim, clamp=cl,
                      clean_frac=0.02 if NAMES[i] == "T" else 0.005)
        o.matrix_world = mathutils.Matrix.Translation((cx, 0.0, cy)) @ up
        o.name = NAMES[i]
        o.data.name = NAMES[i] + "_mesh"
        out.append(o)
    bpy.context.view_layer.update()
    # NOTE: the object transforms are kept. Applying them to the mesh (me.transform) left the custom
    # split normals (harden normals / weighted normal) in the old frame: the S rendered as a twisted
    # ribbon in geom_test v1 (21 Nov 2026). Face classes use world-space normals instead.
    return out


def classify_faces(o):
    """Material slots by face class (world normals): 0 side/top/bottom, 1 front, 2 back, 3 bevel."""
    counts = [0, 0, 0, 0]
    mw = o.matrix_world
    rot = mw.to_3x3()
    for p in o.data.polygons:
        n = (rot @ p.normal).normalized()
        c = mw @ p.center
        if n.y < -0.995 and abs(c.y) < 0.05:     # the S's front sits ~1 mm off y=0 after the bevel clean-up
            k = 1
        elif n.y > 0.995:
            k = 2
        elif abs(n.y) < 0.02:
            k = 0
        else:
            k = 3
        p.material_index = k
        counts[k] += 1
    return counts


# ------------------------------------------------------------------ looks

def look_clay(letters, floor, H):
    m = bl.clay("P02Clay", value=0.62, roughness=0.55)
    mf = bl.clay("FloorClay", value=0.10, roughness=0.8)
    for o in letters:
        bl.assign(o, m)
    bl.assign(floor, mf)
    bl.world(horizon=(0.035, 0.04, 0.05), zenith=(0.075, 0.085, 0.11), strength=1.0)
    # one sun from the upper front-RIGHT: left side walls fall into shadow, so a face never merges
    # with the wall beside it (Proof 01 lesson "T1PSY"); hard-ish shadows give clay its scale
    P1._sun("SunKey", float(bpy.context.scene.get("sf_sun", 2.2)), float(bpy.context.scene.get("sf_sun_az", 35.0)),
            float(bpy.context.scene.get("sf_sun_el", 42.0)), (1.0, 1.0, 1.0), angle=2.0)
    return {"look": "clay"}


def _mat(name, base, metallic, roughness, clearcoat=0.0, cc_rough=0.1, spec=0.5):
    m = bl.principled(name, base=base, metallic=metallic, roughness=roughness)
    b = m.node_tree.nodes.get("Principled BSDF")
    try:
        b.inputs["Specular"].default_value = spec
        b.inputs["Clearcoat"].default_value = clearcoat
        b.inputs["Clearcoat Roughness"].default_value = cc_rough
    except Exception:
        pass
    return m


def look_lit(letters, floor, H, sched, word_w, gold_sched=None, graze_sched=None):
    sc = bpy.context.scene
    o = {k: float(v) for k, v in sc.items() if k.startswith("sf_l_")}

    def g(k, d):
        return o.get("sf_l_" + k, d)
    # lit c (21 Nov 2026, MEASURED): fronts L* 95-97 with 36-40 % clipped at the hero; gunmetal sides
    # caught the low sun as broad cream sheets. Satin fronts less glossy, sides darker and smoother
    # (narrower highlights), bevel champagne slightly lower so the gold never blows out.
    front = _mat("FrontSatinSilverWhite", (0.93, 0.925, 0.91), g("front_metal", 0.75), g("front_rough", 0.40),
                 clearcoat=g("front_cc", 0.10), cc_rough=0.15)
    side = _mat("SideGunmetal", (0.16, 0.17, 0.19), 1.0, g("side_rough", 0.26))
    bevel = _mat("BevelChampagne", (0.80, 0.66, 0.45), 1.0, g("bevel_rough", 0.24))
    for ob in letters:
        me = ob.data
        me.materials.clear()
        for m in (side, front, side, bevel):
            me.materials.append(m)
        classify_faces(ob)
    # near-matte deep navy: any gloss mirrored the white fronts at grazing incidence (floor 204-226 / 255
    # at f262/f310 with spec 0.04-0.12; matte 48-77; MEASURED 21 Nov 2026, scratchpad lightdiag)
    mf = _mat("NavyFloor", (0.0035, 0.005, 0.014), 0.0, g("floor_rough", 0.80), spec=g("floor_spec", 0.0))
    bl.assign(floor, mf)
    bl.world(color=(0.004, 0.007, 0.022), strength=1.0)
    # 1. warm grazing sun from the right, very low: narrow lines along bevels and right-facing walls
    wg = P1._sun("WarmGraze", g("graze", 2.4), 78.0, 9.0, (1.0, 0.80, 0.56), angle=1.5)
    # v5: the graze dims during the pull-back so its edge lines do not spell the letters before the reveal
    if graze_sched and len(graze_sched) > 1:
        zbase = wg.data.energy
        for f, k in graze_sched:
            wg.data.energy = zbase * k
            wg.data.keyframe_insert("energy", frame=f)
    # 2. golden glow BEHIND the word: a wide warm panel far back, facing the word's back. Seen from the
    #    front only through the passages between letters and on the floor inside them
    W = word_w
    #    (lit a, 21 Nov 2026: a panel taller than the letters threw its light over them onto the floor in
    #    front, which glared toward the camera and turned the gunmetal sides cream; now low, narrow-beam)
    gb = bl.area_light("GoldBehind", g("gold", 0.30e6), (0.0, 3.0 * H, 0.35 * H), target=(0.0, 0.0, 0.30 * H),
                       size=1.4 * W, size_y=0.45 * H, color=(1.0, 0.70, 0.36), spread_deg=g("gold_spread", 50.0))
    # Shot 01 "almost completely dark", Shot 02 "a distant opening emits soft golden light": the gold panel
    # follows the plan's gold_light schedule when there is one
    if gold_sched and len(gold_sched) > 1:
        gbase = gb.data.energy
        for f, k in gold_sched:
            gb.data.energy = gbase * k
            gb.data.keyframe_insert("energy", frame=f)
    # 3. cool rim from above-behind: tops and back edges, separates letter tops from the navy
    P1._sun("CoolRim", g("rim", 0.7), 180.0, 38.0, (0.72, 0.80, 1.0), angle=4.0)
    # 4. the large soft FRONT source (behind the camera's final position): silver-white fronts.
    #    Its strength follows the light schedule (illumination transition, Shots 03-04)
    fl = bl.area_light("FrontSoft", 1.0, (0.0, -10.0 * H, 3.2 * H), target=(0.0, 0.0, 0.5 * H),
                       size=1.6 * W, size_y=0.8 * H,
                       color=(g("front_cr", 0.97), g("front_cg", 0.98), g("front_cb", 1.0)))
    base = g("front", 0.60e6)   # lit variant b: hero fronts L* 88-90 median, 3 % clipped (MEASURED)
    for f, k in sched:
        fl.data.energy = base * k
        fl.data.keyframe_insert("energy", frame=f)
    if fl.data.animation_data and fl.data.animation_data.action:
        for fc in fl.data.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
    for ob in bpy.data.objects:
        if ob.type == "LIGHT":
            ob.data.cycles.max_bounces = 4
    return {"look": "lit"}


def look_id(letters, floor, front_zone=0.65):
    """Proof 01's ID pass, with the FRONT class = the front cap plus the front rim bevel (faces facing
    forward, n.y < -0.1, centred within `front_zone` m of the front plane). With the cap alone the
    0.6 m rim bevel hid 30-35 % of each stroke and word_legibility's unocc topped out at ~0.67 on a
    fully visible frontal word (path v1, 21 Nov 2026)."""
    black = bl.emission("ID_black", (0, 0, 0), 0.0)
    for i, o in enumerate(letters):
        front = bl.emission(f"ID_front_{i}", (40 * (i + 1) / 255.0, 0, 0), 1.0)
        back = bl.emission(f"ID_back_{i}", (0, 40 * (i + 1) / 255.0, 0), 1.0)
        me = o.data
        me.materials.clear()
        for m in (black, front, back):
            me.materials.append(m)
        mw = o.matrix_world
        rot = mw.to_3x3()
        for p in me.polygons:
            n = (rot @ p.normal).normalized()
            c = mw @ p.center
            p.material_index = 1 if (n.y < -0.1 and c.y < front_zone) else (2 if n.y > 0.995 else 0)
    bl.assign(floor, black)
    bl.world(color=(0, 0, 0), strength=0.0)
    return {"look": "id"}


def lit_after_stage(args):
    bpy.context.view_layer.material_override = None


def add_mist(out_dir, start, depth):
    sc = bpy.context.scene
    vl = bpy.context.view_layer
    vl.use_pass_mist = True
    sc.world.mist_settings.start = start
    sc.world.mist_settings.depth = depth
    sc.world.mist_settings.falloff = "LINEAR"
    sc.use_nodes = True
    nt = sc.node_tree
    rl = nt.nodes.get("Render Layers") or nt.nodes.new("CompositorNodeRLayers")
    comp = nt.nodes.get("Composite") or nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], comp.inputs["Image"])
    fo = nt.nodes.new("CompositorNodeOutputFile")
    fo.base_path = os.path.join(out_dir, "mist")
    fo.format.file_format = "PNG"
    fo.format.color_mode = "BW"
    fo.format.color_depth = "16"
    fo.file_slots[0].path = "mist"
    nt.links.new(rl.outputs["Mist"], fo.inputs[0])


# ------------------------------------------------------------------ build

def build(a):
    o = a.opts
    H = float(o.get("H", 20.0))
    depth_h = float(o.get("depth", 0.50))
    bevel_h = float(o.get("bevel", 0.03))
    look = o.get("look", "clay")
    key = o.get("type", "A_LOGO_PROPORTIONED")
    src = PROD / "brand" / "candidates" / key / "word_clean.json"
    if (src.parent / "word_3d.json").exists() and o.get("outline", "3d") == "3d":
        src = src.parent / "word_3d.json"          # P and S corners rounded for the rim bevel (engineer_outlines.py)
    data = P1.load_letters(str(src), H)
    sc_ = bpy.context.scene
    if o.get("scout"):
        views = json.load(open(o["scout"]))["views"]
        f0, f1 = 1, len(views)
    else:
        cam_plan = json.load(open(o["cam"]))
        f0, f1 = cam_plan["frames"][0]["f"], cam_plan["frames"][-1]["f"]
    bl.reset(fps=24, frame_start=f0, frame_end=f1)
    sc_ = bpy.context.scene
    for k, v in o.items():
        if k.startswith("l_") or k in ("sun", "sun_az", "sun_el"):
            sc_["sf_" + k] = float(v)
    # look overrides carried by the camera path spec (versioned with the path; command-line l_* options win)
    if not o.get("scout"):
        spec_p = pathlib.Path(cam_plan.get("spec", ""))
        if spec_p.is_file():
            for k, v in json.load(open(spec_p)).get("look_overrides", {}).items():
                if "l_" + k not in o:
                    sc_["sf_l_" + k] = float(v)
    letters = build_letters(data, H, depth_h, bevel_h, mode=o.get("bevel_mode", "plan"),
                            segments=int(o.get("segments", 4)), clamp=o.get("clamp", "0") == "1")
    floor = bl.plane("Floor", size=80 * H, location=(0, 0, 0))
    xs = [x for g in data["glyphs"] for x, _ in g["polys"][0]]
    word_w = max(xs) - min(xs)
    gold_sched = graze_sched = None
    if o.get("scout"):
        sched = [(f0, 1.0)]
    else:
        sched = [(r["f"], r.get("front_light", 1.0)) for r in cam_plan["frames"]]
        gold_sched = [(r["f"], r.get("gold_light", 1.0)) for r in cam_plan["frames"]]
        graze_sched = [(r["f"], r.get("graze_light", 1.0)) for r in cam_plan["frames"]]
    if look == "clay":
        info = look_clay(letters, floor, H)
    elif look == "lit":
        info = look_lit(letters, floor, H, sched, word_w, gold_sched, graze_sched)
    else:
        info = look_id(letters, floor, front_zone=1.05 * bevel_h * H + 0.02)
    cam = bl.add_camera("Camera", lens=40.0, sensor=SENSOR, clip_end=120 * H)
    cam.data.clip_start = 0.05
    cam.data.sensor_fit = "HORIZONTAL"
    frames = list(range(f0, f1 + 1))
    focus = {}
    if o.get("scout"):
        def at(f):
            v = views[f - 1]
            loc = tuple(c * H for c in v["loc_H"])
            focus[f] = tuple(c * H for c in v["target_H"])
            return {"loc": loc, "rot": P1.aim(loc, focus[f]), "lens": float(v.get("lens", 40))}
        bl.bake(cam, frames, at)
        meta = {"scouts": [v["name"] for v in views]}
    else:
        rows = {r["f"]: r for r in cam_plan["frames"]}
        prev = [None]

        def at(f):
            r = rows[f]
            q = mathutils.Quaternion(r["quat"])
            if prev[0] is not None and q.dot(prev[0]) < 0:
                q = -q                      # keep quaternion keys continuous (no sign flips)
            prev[0] = q
            fwd = q @ mathutils.Vector((0, 0, -1))
            focus[f] = tuple(mathutils.Vector(r["loc"]) + fwd * r.get("focus_m", 100.0))
            return {"loc": tuple(r["loc"]), "rot": q, "lens": float(r["lens"])}
        bl.bake(cam, frames, at)
        if any(abs(r.get("shift_y", 0.0)) > 1e-6 for r in cam_plan["frames"]):
            for f in frames:
                cam.data.shift_y = rows[f].get("shift_y", 0.0)
                cam.data.keyframe_insert("shift_y", frame=f)
        meta = {"cam_plan": o["cam"], "plan_name": cam_plan.get("name")}
    sc_.camera = cam
    if o.get("dof", "0") == "1" and not o.get("scout"):
        cam.data.dof.use_dof = True
        cam.data.dof.aperture_fstop = float(o.get("fstop", 8.0))
        for f in frames:
            cam.data.dof.focus_distance = rows[f].get("focus_m", 100.0)
            cam.data.dof.keyframe_insert("focus_distance", frame=f)
    rows_log = P1.camera_log(cam, letters, frames, H, a.out, focus)
    outlines = {n: [[[x, 0.0, y] for x, y in p] for p in g["polys"]] for n, g in zip(NAMES, data["glyphs"])}
    with open(os.path.join(a.out, "letters_world.json"), "w") as fh:
        json.dump({"names": NAMES, "cap_height_m": H, "depth_m": depth_h * H, "bevel_m": bevel_h * H,
                   "front_plane_y": 0.0, "outlines": outlines, "id_codes": {n: 40 * (i + 1) for i, n in enumerate(NAMES)},
                   "type": key, "source": str(src), "word_width_m": word_w}, fh)
    if o.get("mist", "0") == "1":
        add_mist(a.out, float(o.get("mist_start", 2.0 * H)), float(o.get("mist_depth", 14.0 * H)))
    spec = {"name": "tipsy_proof02" + ("_scout" if o.get("scout") else ""), "track": ["Camera"] + NAMES,
            "points": NAMES, "frames": frames,
            "extra": dict(meta, look=look, type=key, cap_height_m=H, depth_m=depth_h * H, bevel_m=bevel_h * H,
                          global_frames=[f0, f1], min_clearance_m=min(r["clearance_m"] for r in rows_log),
                          min_clearance_frame=min(rows_log, key=lambda r: r["clearance_m"])["frame_global"]),
            "qc": []}
    if o.get("frames"):
        fl = o["frames"]
        if fl.startswith("every"):
            k = int(fl[5:])
            want = set(range(f0, f1 + 1, k)) | {f1}
        else:
            want = {int(x) for x in fl.split(",")}
        spec["render_frames"] = sorted(f for f in want if f0 <= f <= f1)
    if look == "id":
        spec["after_stage"] = P1.id_after_stage
    elif look == "lit":
        spec["after_stage"] = lit_after_stage
    return spec


if __name__ == "__main__":
    demo.main(build)
