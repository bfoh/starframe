"""Demo / benchmark: MONUMENTAL EMBLEM REVEAL + front/three-quarter/rear proof.

The emblem's parts are built from the trace with a depth PER PART and bevels
front and back (emblem_reveal.build_parts), parented to a pivot, and turned
on a slow eased turntable from a rear three-quarter view (lit only by rim
strips behind it) into the exact lock-up (ray-aligned, brand framing), while
the camera rises from a low angle onto the lock-up camera. Lights stay fixed,
so highlights travel across the faces as the sculpture turns.
After the render: orthographic face-class views at 0/35/90/145/180 deg for
view_qc.py, clay views of the same yaws for the eye, and the final mask for
silhouette_compare.py.

Run:
  blender36 -b --factory-startup --python-exit-code 1 --python demo_emblem_reveal.py -- --out OUT \
     --opt logo=LOGO.json --opt roles=ROLES.json [--opt box=158,159,1600,800] [--opt lens=85] \
     [--opt variant=good|flat] [--opt loop=0|96] --render 1 --stage motion
ROLES.json needs "emblem": {"glyphs": {part_name: glyph_index}}; optional
"depths": {part_name: fraction of logo height}.
variant=flat is the NEGATIVE CONTROL: 4 mm depth, no back bevel -> VIEW-3Q-THICKNESS
and VIEW-SIDE-PROFILE warn. loop=N renders an N-frame 360 deg inspection loop
instead of the reveal (seamless: pose N+1 == pose 1).
"""
import json
import os
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))
sys.path.insert(0, str(_HERE.parents[2] / "cinematic-lighting-vfx" / "scripts"))
sys.path.insert(0, str(_HERE.parents[2] / "3d-modeling-materials" / "scripts"))

import bpy  # noqa: E402

import emblem_reveal as ER  # noqa: E402
import letter_arrival as LA  # noqa: E402
import lighting_rigs as LR  # noqa: E402
import logo_to_3d as L3  # noqa: E402
from starframe import bl, demo  # noqa: E402
from starframe import easing as E  # noqa: E402

ZC = 1.0
DEPTHS = {"reel": 0.06, "play": 0.06, "roof": 0.05, "chimney": 0.05, "side_arc": 0.04}   # x logo height


def build(a):
    o = a.opts
    data = L3.load(o["logo"])
    roles = json.load(open(o["roles"]))
    parts = roles["emblem"]["glyphs"]
    flat = o.get("variant", "good") == "flat"
    depths = {k: 0.004 for k in parts} if flat else dict(DEPTHS, **roles.get("depths", {}))
    lens = float(o.get("lens", 85))
    box = tuple(float(v) for v in o["box"].split(",")) if o.get("box") else None
    bdata = L3.brand_frame_data(data, (1920, 1080), box)
    loop_n = int(o.get("loop", 0))
    TT_END, END = 144, 180
    if loop_n:
        END = loop_n
    bl.reset(fps=24, frame_start=1, frame_end=END)
    frames = list(range(1, END + 1))
    bl.world(color=(0.004, 0.004, 0.006))
    gold = bl.gold("Gold", roughness=0.22)
    objs = ER.build_parts(data, parts, depths, bevel=0.0 if flat else 0.006, mat=gold, z_center=ZC)
    ol = list(objs.values())
    L3.ray_align(ol, bdata, lens=lens, z_center=ZC)
    finals = L3.final_matrices(ol)
    piv, bounds = ER.pivot(ol)
    cam = bl.add_camera("Camera")
    cam_d = L3.frame_brand(cam, bdata, lens, ZC)
    # ray_align scales each back by k = (d + depth) / d about the lens: walls vanish at the lock-up
    # but the solid is no longer true. Recorded so the deviation is a number, not a surprise.
    flare = {n: data["height_m"] * depths.get(n, 0.04) / cam_d for n in objs}
    c = (bounds[0] + bounds[1]) / 2
    look = o.get("look", "studio")
    rim_w = float(o.get("rim", 260))
    if look == "rig":   # Skill 5 title rig (looks.py): dark studio + strip ring + face card + glint
        import looks as LK
        lock_cam = cam.matrix_world.translation.copy()
        ext = max(bounds[1].x - bounds[0].x, bounds[1].z - bounds[0].z)
        before = set(bpy.data.objects)
        rig = LK.title_light_rig(tuple(c), tuple(lock_cam), subject_size=ext, ring_power=float(o.get("ring", 50)),
                                 card_strength=float(o.get("card_strength", 0.2)), glint_power=float(o.get("glint", 2)),
                                 pool_strength=float(o.get("pool", 0.0)))
        if o.get("rise_in", "off") != "off":
            # back-first look test (yaw_from -180): the back was fully lit at f1 by the card and
            # glint, so the shot no longer came "out of darkness". Every rig light except the
            # ring (ramped separately below) and every rig emitter rises from black (min_jerk).
            q0, q1 = (int(v) for v in o["rise_in"].split("-"))
            ring_set = set(rig["ring"])
            def _rise(f):
                return 0.0 if f <= q0 else 1.0 if f >= q1 else E.CURVES["min_jerk"]((f - q0) / (q1 - q0))
            # look test K: with every rig light at 0 the back still showed at f1 (p99.9 luma 0.27):
            # the gold mirrors the dark studio's world gradient. It rises with the rig.
            wnt = bpy.context.scene.world.node_tree
            for n in [n for n in wnt.nodes if n.type == "BACKGROUND"]:
                full = n.inputs["Strength"].default_value
                for f in range(1, END + 1):
                    n.inputs["Strength"].default_value = full * _rise(f)
                    n.inputs["Strength"].keyframe_insert("default_value", frame=f)
            for ob in [x for x in bpy.data.objects if x not in before and x not in ring_set]:
                if ob.type == "LIGHT":
                    full = ob.data.energy
                    for f in range(1, END + 1):
                        ob.data.energy = full * _rise(f)
                        ob.data.keyframe_insert("energy", frame=f)
                elif ob.type == "MESH":
                    for m in ob.data.materials:
                        for n in (m.node_tree.nodes if m and m.use_nodes else []):
                            if n.type == "EMISSION":
                                sock, full = LK.keyable_input(n)    # face_card: Strength is linked
                                for f in range(1, END + 1):
                                    sock.default_value = full * _rise(f)
                                    sock.keyframe_insert("default_value", frame=f)
        if o.get("ring_ramp", "100-144") != "off":
            # The strips exist for bevel highlights AT the lock-up. Mid-turn the front faces
            # mirror them: v3 clipped up to 2430 px at f79 (ring off: 0 px; glint or card off:
            # no change; 20 Nov 2026). Ramp them in as the turn ends (min_jerk).
            r0, r1 = (int(v) for v in o.get("ring_ramp", "100-144").split("-"))
            for L in rig["ring"]:
                full = L.data.energy
                for f in range(1, END + 1):
                    u = 0.0 if f <= r0 else 1.0 if f >= r1 else E.CURVES["min_jerk"]((f - r0) / (r1 - r0))
                    L.data.energy = full * u
                    L.data.keyframe_insert("energy", frame=f)
        env = float(o.get("turn_env", 0.5))
        if env > 0:
            # TURN LIGHT: v4 (ring ramped in) turned in near-black (p99.9 luma 0.07 over f1-100;
            # critic: "a dark smudge followed by a fade-up on a flat logo"). A flat polished face
            # shows only what it mirrors: give it a large, soft, warm band to mirror at every yaw,
            # seen ONLY by glossy rays (black to the camera, no light on the backdrop). It rises out
            # of darkness, carries the turn, and hands over to the ring (0 by the ring's end), so
            # the lock-up frame is the benchmarked look.
            r0, r1 = (int(v) for v in o.get("ring_ramp", "100-144").split("-")) \
                if o.get("ring_ramp", "100-144") != "off" else (TT_END, TT_END)
            e0, e1 = (int(v) for v in o.get("env_in", "1-40").split("-"))
            w = bpy.context.scene.world
            nt = w.node_tree
            out = next(n for n in nt.nodes if n.type == "OUTPUT_WORLD")
            old_bg = out.inputs["Surface"].links[0].from_socket
            tc, sep = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
            ramp = nt.nodes.new("ShaderNodeValToRGB")          # elevation -> soft wall band
            cr = ramp.color_ramp
            cr.elements[0].position, cr.elements[0].color = 0.30, (0, 0, 0, 1)   # floor dark
            cr.elements[1].position, cr.elements[1].color = 0.75, (0, 0, 0, 1)   # top dark
            for pos, col in ((0.45, (1.0, 0.92, 0.80, 1)), (0.58, (1.0, 0.92, 0.80, 1))):
                e = cr.elements.new(pos)
                e.color = col
            mapz = nt.nodes.new("ShaderNodeMapRange")       # z in [-1, 1] -> [0, 1]
            mapz.inputs["From Min"].default_value, mapz.inputs["From Max"].default_value = -1.0, 1.0
            bg = nt.nodes.new("ShaderNodeBackground")
            lp, mix = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeMixShader")
            nt.links.new(tc.outputs["Generated"], sep.inputs[0])
            nt.links.new(sep.outputs["Z"], mapz.inputs["Value"])
            nt.links.new(mapz.outputs["Result"], ramp.inputs["Fac"])
            sweep = float(o.get("env_sweep", 0.0))
            if sweep > 0:
                # azimuth gradient: the band is brighter on one side, so a highlight travels
                # across the face as it turns (v5 critic: "an even, flat gold face ... a 2D cut-out")
                mapx = nt.nodes.new("ShaderNodeMapRange")
                mapx.inputs["From Min"].default_value, mapx.inputs["From Max"].default_value = -1.0, 1.0
                mapx.inputs["To Min"].default_value, mapx.inputs["To Max"].default_value = 1.0 - sweep, 1.0
                nt.links.new(sep.outputs["X"], mapx.inputs["Value"])
                mul = nt.nodes.new("ShaderNodeMixRGB")
                mul.blend_type, mul.inputs["Fac"].default_value = "MULTIPLY", 1.0
                nt.links.new(ramp.outputs["Color"], mul.inputs[1])
                nt.links.new(mapx.outputs["Result"], mul.inputs[2])
                nt.links.new(mul.outputs[0], bg.inputs["Color"])
            else:
                nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
            nt.links.new(lp.outputs["Is Glossy Ray"], mix.inputs["Fac"])
            nt.links.new(old_bg, mix.inputs[1])
            nt.links.new(bg.outputs[0], mix.inputs[2])
            nt.links.new(mix.outputs[0], out.inputs["Surface"])
            sk = bg.inputs["Strength"]
            for f in range(1, END + 1):
                up = 0.0 if f <= e0 else 1.0 if f >= e1 else E.CURVES["min_jerk"]((f - e0) / (e1 - e0))
                keep = float(o.get("env_hold", 0.0))   # share of the turn light kept at the lock-up
                dn = 1.0 if f <= r0 else keep if f >= r1 else 1.0 - (1.0 - keep) * E.CURVES["min_jerk"]((f - r0) / (r1 - r0))
                sk.default_value = env * up * dn
                sk.keyframe_insert("default_value", frame=f)
    else:
        LR.metal_studio(tuple(c), scale=1.2)
    for nm, sx in (("RimL", -1.0), ("RimR", 1.0)) if rim_w > 0 else ():   # behind the emblem, outside the frame
        L = bl.area_light(nm, rim_w, (c.x + 1.6 * sx, c.y + 1.4, c.z + 0.5), tuple(c), size=0.2, size_y=2.0,
                          color=(1.0, 0.93, 0.82))
        L.visible_camera = False
    if loop_n:
        render_frames = ER.loop_turntable(piv, loop_n)
    else:
        ER.turntable(piv, frames, 1, TT_END, yaw_from=float(o.get("yaw_from", -110.0)))
        LA.camera_settle(cam, frames, TT_END, yaw_deg=0.0, pitch_deg=-6.0, dist_scale=1.08, target=(0.0, 0.0, ZC))
        render_frames = None
    names = list(objs)

    def post(args):
        sc = bpy.context.scene
        keep = (sc.render.resolution_x, sc.render.resolution_y)
        sc.frame_set(END if not loop_n else 1)
        LR.render_mask(names, os.path.join(args.out, "final_mask_stage.png"), samples=8)   # for light_qc
        sc.render.resolution_x, sc.render.resolution_y = 1600, 900   # small subjects: 960x540 cost 1.2 points of IoU (measured)
        LR.render_mask(names, os.path.join(args.out, "final_mask.png"), samples=8)
        sc.render.resolution_x, sc.render.resolution_y = keep
        vdir = os.path.join(args.out, "views")
        os.makedirs(vdir, exist_ok=True)
        # inspect the TRUE solids (same builder, no ray_align): in an orthographic view the
        # ray-aligned backs flare out and read as front-wall leaks (A/B test 20 Nov 2026:
        # FRONT-WALLS 0.053 ray-aligned vs 0 true, same bevel)
        true = ER.build_parts(data, parts, depths, bevel=0.0 if flat else 0.006, mat=gold, z_center=ZC)
        tl = list(true.values())
        tpiv, tb = ER.pivot(tl, name="InspectPivot")
        tpiv.rotation_mode = "XYZ"
        tpiv.keyframe_insert("rotation_euler", frame=1)
        for ob in ol:
            ob.hide_render = True
        try:
            ER.inspection(tl, tpiv, tb, vdir, mode="classes")
            ER.inspection(tl, tpiv, tb, vdir, mode="clay")
        finally:
            for ob in ol:
                ob.hide_render = False
            for ob in tl + [tpiv]:
                bpy.data.objects.remove(ob, do_unlink=True)
        with open(os.path.join(args.out, "ray_align_flare.json"), "w") as f:
            json.dump({"back_scale_minus_1": flare, "camera_distance_m": cam_d}, f, indent=1)
        import mesh_integrity as MI
        geo = {}
        for ob in ol:
            rep = MI.evaluate(MI.check(ob))
            geo[ob.name] = {"passed": rep.passed, "failed": [c["id"] for c in rep.checks if not c["passed"]]}
        with open(os.path.join(args.out, "mesh_integrity.json"), "w") as f:
            json.dump(geo, f, indent=1)

    spec = {"name": "emblem_reveal" + ("_flat" if flat else "") + ("_loop" if loop_n else ""),
            "track": ["Camera"] + names, "frames": frames,
            "extra": {"targets": finals, "depths": depths, "lens_mm": lens, "turntable": [1, TT_END, -110.0],
                      "brand_frame": {"logo_box_px": bdata["logo_box_px"], "shift": bdata["shift"]}},
            "post_render": post}
    if o.get("stills"):                       # look-test stills before a full run
        render_frames = [int(v) for v in o["stills"].split(",")]
    if render_frames:
        spec["render_frames"] = render_frames
    return spec


demo.main(build)
