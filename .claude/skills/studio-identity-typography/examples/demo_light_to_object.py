"""Demo / benchmark: PROJECTED LIGHT BECOMES A SOLID METAL OBJECT.

Phases (light_to_object.py): the projector beam's front grows through haze
from outside the frame; where it reaches the object, the object appears as
translucent light; a bounded forming edge sweeps across it along the beam's
direction, leaving gold metal behind; the beam is spent and fades while the
studio comes up on the finished object, which then holds. The final frame is
the object's traced geometry at the ray-aligned brand lock-up.

Run:
  blender36 -b --factory-startup --python-exit-code 1 --python demo_light_to_object.py -- --out OUT \
     --opt logo=LOGO.json --opt glyphs=9,8,14 [--opt box=158,159,1600,800] [--opt lens=85] \
     [--opt variant=good|flash] [--opt window=90-115] --render 1 --stage motion
variant=flash is the NEGATIVE CONTROL: the object turns to metal in 2 frames
under a bright flash (the transition style the HOME MADE audit criticised);
transform_qc TX-DURATION / TX-FLASH / TX-WHITEOUT must fail.
QC:
  transform_qc.py OUT/frames OUT/track.json --out OUT/qc_transform
  silhouette_compare.py REF.png OUT/final_mask.png --out OUT/qc_silhouette   (trace_ref.py --glyphs ...)
  light_qc.py OUT/frames/f<last>.png --mask OUT/final_mask_stage.png --gold --out OUT/qc_light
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
import mathutils  # noqa: E402

import emblem_reveal as ER  # noqa: E402
import letter_arrival as LA  # noqa: E402
import light_to_object as LO  # noqa: E402
import lighting_rigs as LR  # noqa: E402
import logo_to_3d as L3  # noqa: E402
from starframe import bl, demo  # noqa: E402

ZC = 1.0
DEPTHS = {"p9": 0.06, "p14": 0.06, "p8": 0.04}


def build(a):
    o = a.opts
    data = L3.load(o["logo"])
    gl = [int(v) for v in o.get("glyphs", "").split(",") if v] or list(range(len(data["glyphs"])))
    flash = o.get("variant", "good") == "flash"
    lens = float(o.get("lens", 85))
    box = tuple(float(v) for v in o["box"].split(",")) if o.get("box") else None
    bdata = L3.brand_frame_data(data, (1920, 1080), box)
    # timing "spent" (v3, default): the beam is SPENT into the gold (spot and haze fall as the solid
    # share rises) and the studio comes up only after the haze is gone. v2 raised the studio over
    # 100-150 while the haze was still dense: the rig lit the haze, which swelled 0.100 -> 0.215 mean
    # luma in a ring around the reel (f100 -> f126; alpha mask); A/B at f126 with the studio held at its f100 values: 0.085
    # (VERIFIED 20 Nov 2026). A critic read v2 as "a swell, a switch-off and a frozen frame".
    timing = o.get("timing", "spent") if not flash else "v2"
    CAM_END, END = (150, 208) if timing == "spent" else (150, 188)
    bl.reset(fps=24, frame_start=1, frame_end=END)
    frames = list(range(1, END + 1))
    bl.world(color=(0.003, 0.003, 0.004))
    parts = {f"p{i}": i for i in gl}
    objs = ER.build_parts(data, parts, {k: DEPTHS.get(k, 0.05) for k in parts}, bevel=0.006, z_center=ZC)
    ol = list(objs.values())
    L3.ray_align(ol, bdata, lens=lens, z_center=ZC)
    finals = L3.final_matrices(ol)
    cam = bl.add_camera("Camera")
    L3.frame_brand(cam, bdata, lens, ZC)
    bpy.context.view_layer.update()
    lock_cam = cam.matrix_world.translation.copy()          # the lock-up camera position
    pts = [ob.matrix_world @ v.co for ob in ol for v in ob.data.vertices]
    c = sum(pts, mathutils.Vector()) / len(pts)
    apex = c + mathutils.Vector((-1.5, 1.2, 0.9))          # outside the frame, upper left, behind
    dists = [(p - apex).length for p in pts]
    d_far = max(dists)
    sweep, umin, umax = LO.sweep_frame(ol, apex)

    fx = LO.FX(frames)
    if not flash:
        fx.track("beam_front", [(1, 0.0, None), (56, d_far + 0.4, "ease_out_cubic")])
        fx.track("spot", [(1, 0.0, None), (30, 0.0, None), (56, 1.0, "min_jerk"), (120, 1.0, None), (150, 0.0, "min_jerk")])
        fx.track("beam_density", [(1, 1.0, None), (120, 1.0, None), (150, 0.0, "min_jerk")])
        fx.track("light", [(1, 0.0, None), (30, 0.0, None), (60, 3.0, "min_jerk"), (144, 3.0, None), (152, 0.0, "min_jerk")])
        frac = fx.track("solid_share", [(1, 0.0, None), (62, 0.0, None), (146, 1.0, "ease_in_out_sine")])
        cdf = LO.area_cdf(ol, sweep)
        fx.set("solid_front", {f: LO.front_for_fraction(cdf, frac[f]) for f in frames})
        fx.track("edge", [(1, 0.0, None), (60, 0.0, None), (72, 4.0, "min_jerk"), (132, 4.0, None), (148, 0.0, "min_jerk")])
        fx.track("studio", [(1, 0.15, None), (100, 0.15, None), (150, 1.0, "min_jerk")])
        if timing == "spent":
            up = fx.track("spot_up", [(1, 0.0, None), (30, 0.0, None), (56, 1.0, "min_jerk")])
            fx.set("spot", {f: up[f] * (1.0 - frac[f] ** 2) for f in frames})
            fx.set("beam_density", {f: 1.0 - frac[f] for f in frames})
            fx.track("studio", [(1, 0.15, None), (140, 0.15, None), (170, 1.0, "min_jerk")])
            del fx.tracks["spot_up"]
            fx.set("haze_light", dict(fx.tracks["studio"]))   # what the haze copies of the rig follow
            if o.get("studio", "late") == "follow":
                # v4: the studio rises WITH the solid share, so each part is lit as gold the moment it
                # forms (v3 critic: "the gold side is much darker than the white side ... reads as
                # light draining off the reel"). The rig is made invisible to volume scatter below,
                # so this cannot swell the haze as v2 did.
                fx.set("studio", {f: 0.15 + 0.85 * frac[f] for f in frames})
            k_sp = float(o.get("light_spent", 0.0))
            if k_sp > 0:     # the light-form's own glow is spent with the beam
                lt = fx.tracks["light"]
                fx.set("light", {f: lt[f] * (1.0 - k_sp * frac[f] ** 2) for f in frames})
    else:   # negative control: the change happens inside a flash
        fx.track("beam_front", [(1, 0.0, None), (56, d_far + 0.4, "ease_out_cubic")])
        fx.track("spot", [(1, 0.0, None), (30, 0.0, None), (56, 1.0, "min_jerk"), (102, 1.0, None), (104, 0.0, "linear")])
        fx.track("beam_density", [(1, 1.0, None), (102, 1.0, None), (104, 0.0, "linear")])
        fx.track("light", [(1, 0.0, None), (30, 0.0, None), (60, 3.0, "min_jerk"), (100, 3.0, None), (101, 40.0, "linear"),
                           (103, 0.0, "linear")])
        fx.track("solid_front", [(1, umin - 0.05, None), (101, umin - 0.05, None), (103, umax + 0.05, "linear")])
        fx.track("edge", [(1, 0.0, None), (100, 0.0, None), (101, 60.0, "linear"), (104, 0.0, "linear")])
        fx.track("studio", [(1, 0.15, None), (102, 0.15, None), (104, 1.0, "linear")])
    fx.track("camera", [(1, 0.0, None), (CAM_END, 1.0, "min_jerk")])

    ap, spot, cone = LO.beam(fx, apex, c, angle_deg=13.0)
    mat = LO.light_form_material(fx, ap, sweep, roughness=float(o.get("rough", 0.22)))
    for ob in ol:
        ob.data.materials.clear()
        ob.data.materials.append(mat)
    look = o.get("look", "studio")
    if look == "rig":   # Skill 5 title rig: dark studio + bevel strip ring + face card + glint (looks.py)
        import looks as LK
        before = set(bpy.data.objects)
        ext = max(max(p.x for p in pts) - min(p.x for p in pts), max(p.z for p in pts) - min(p.z for p in pts))
        LK.title_light_rig(tuple(c), tuple(lock_cam), subject_size=ext, ring_power=float(o.get("ring", 120)),
                           card_strength=float(o.get("card_strength", 0.4)), glint_power=float(o.get("glint", 10)),
                           pool_strength=float(o.get("pool", 0.06)))
        rig_vol = o.get("rig_volume", "1")
        # look test F (rig_volume=0): with the rig invisible to volume the beam vanished (f30 reel
        # luma 0.124 -> 0.003): the visible beam had been the RIG scattering in the haze, not the
        # projector spot. "split": each rig light becomes two, a haze-only copy on the old timing
        # (beam unchanged) and a surface-only original that follows the studio track.
        for ob in [x for x in bpy.data.objects if x not in before]:
            if rig_vol == "split" and ob.type == "LIGHT" and "haze_light" in fx.tracks:
                hz = ob.copy()
                hz.data = ob.data.copy()
                hz.name = ob.name + "_haze"
                ob.users_collection[0].objects.link(hz)
                for attr in ("visible_camera", "visible_diffuse", "visible_glossy", "visible_transmission"):
                    setattr(hz, attr, False)
                fx.key_prop(hz.data, "energy", "haze_light", scale=hz.data.energy)
            if rig_vol in ("0", "split"):   # the rig lights the metal, never the haze (Cycles ray visibility)
                ob.visible_volume_scatter = False
            if ob.type == "LIGHT":
                fx.key_prop(ob.data, "energy", "studio", scale=ob.data.energy)
            elif ob.type == "MESH":
                for m in ob.data.materials:
                    for n in (m.node_tree.nodes if m and m.use_nodes else []):
                        if n.type == "EMISSION":
                            fx.key_socket(n.inputs["Strength"], "studio", scale=n.inputs["Strength"].default_value)
    else:
        studio = LR.metal_studio(tuple(c), scale=1.2)
        card_w = float(o.get("card", 60))
        if card_w > 0:   # a flat metal face mirrors what is behind the camera: give it a large soft card to mirror
            studio.append(bl.area_light("FrontCard", card_w, (c.x - 0.3, -4.4, c.z + 1.1), tuple(c), size=3.0,
                                        size_y=1.4, color=(1.0, 0.95, 0.88)))
        for L in studio:
            fx.key_prop(L.data, "energy", "studio", scale=L.data.energy)
    LA.camera_settle(cam, frames, CAM_END, yaw_deg=-6.0, pitch_deg=2.0, dist_scale=1.1, target=(0.0, 0.0, ZC))
    sol = {str(f): LO.solid_fraction(ol, sweep, fx.tracks["solid_front"][f]) for f in frames}
    names = list(objs)
    win = None
    if o.get("window"):
        f0, f1 = (int(v) for v in o["window"].split("-"))
        win = list(range(f0, f1 + 1))
    if o.get("stills"):                       # look-test stills before a full run
        win = [int(v) for v in o["stills"].split(",")]

    def post(args):
        sc = bpy.context.scene
        keep = (sc.render.resolution_x, sc.render.resolution_y)
        sc.frame_set(END)
        LR.render_mask(names, os.path.join(args.out, "final_mask_stage.png"), samples=8)
        sc.render.resolution_x, sc.render.resolution_y = 1600, 900   # small subjects: 960x540 cost 1.2 points of IoU (measured)
        LR.render_mask(names, os.path.join(args.out, "final_mask.png"), samples=8)
        sc.render.resolution_x, sc.render.resolution_y = keep

    spec = {"name": "light_to_object" + ("_flash" if flash else ""), "track": ["Camera"] + names, "frames": frames,
            "extra": {"targets": finals, "lens_mm": lens, "glyphs": gl, "look": look, "timing": timing,
                      "fx": {"tracks": {k: {str(f): v for f, v in t.items()} for k, t in fx.tracks.items()},
                             "solid_fraction": sol, "u_range": [umin, umax]}},
            "post_render": post}
    if win:
        spec["render_frames"] = win
    return spec


demo.main(build)
