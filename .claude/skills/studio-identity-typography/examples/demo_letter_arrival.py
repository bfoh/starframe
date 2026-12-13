"""Demo / benchmark: PREMIUM 3D LETTER ARRIVAL into an exact lock-up.

Letters enter from deliberate depth positions behind the lock-up plane
(emerging from a dark absorption volume, so there is no static pre-roll and no
opacity fade), travel a cubic path toward camera, decelerate over ~70 % of
their travel (AE-style ease, letter_arrival.ARRIVAL_CURVES["premium"]), set
DOWN onto their baseline, and resolve into the traced lock-up; the camera eases
from an oblique, wider position onto the ray-aligned lock-up camera, so the
letters' thickness shows in motion and vanishes in the final frame.

Run (generic logo; no client material needed):
  blender36 -b --factory-startup --python-exit-code 1 --python demo_letter_arrival.py -- \
      --out OUT --opt logo=LOGO.json [--opt roles=ROLES.json] [--opt lens=85] \
      [--opt box=158,159,1600,800] [--opt variant=good|bad] --render 1 --stage motion
ROLES.json (optional): {"words": {W: {"glyphs": [i...], "colour": "white"|"gold"}},
  "rules": {"glyphs": [i, j]}, "emblem": {"glyphs": {name: i}}}; without it every
  glyph is one word in x order.
variant=bad is the NEGATIVE CONTROL: static camera, letters straight along the
camera axis, linear timing, under-damped spring (overshoot) — letter_qc must fail.
QC (system python):
  letter_qc.py OUT/track.json --out OUT/qc_letters
  motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --order <word letters>
  camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends
  silhouette_compare.py REF.png OUT/final_mask.png --out OUT/qc_silhouette   (REF: trace_ref.py LOGO.json --glyphs 0,...,N --box ... --res 1600x900)
"""
import json
import math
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

import letter_arrival as LA  # noqa: E402
import lighting_rigs as LR  # noqa: E402
import logo_to_3d as L3  # noqa: E402
from starframe import bl, demo  # noqa: E402

ZC = 1.0
DEPTH_FRAC = 0.035


def build(a):
    o = a.opts
    data = L3.load(o["logo"])
    H = data["height_m"]
    roles = json.load(open(o["roles"])) if o.get("roles") else None
    lens = float(o.get("lens", 85))
    bad = o.get("variant", "good") == "bad"
    box = tuple(float(v) for v in o["box"].split(",")) if o.get("box") else None
    bdata = L3.brand_frame_data(data, (1920, 1080), box)

    # ---- timeline (frames at 24 fps)
    # v3: depth must be SEEN. At 85 mm the camera is ~5.7 H away, so 0.6 H of depth is only ~10 %
    # growth, and v2's gate hid most of it (visible growth 0.02-0.06; critic: "a sideways type-on").
    dW1, dW2, near = (float(o.get(k, v)) * H for k, v in (("depth1", 3.0), ("depth2", 2.4), ("gate_near", 1.5)))
    # v4: approach "ray" (default). v3's offset starts all projected near one point behind the emblem:
    # letters slid up to ~95 px and emerged through the reel (critic, 20 Nov 2026).
    appr = o.get("approach", "ray")
    if appr == "ray":
        W1 = dict(start_frame=10, interval=5, travel=34, depth=dW1, lateral=0.0, lift=0.02 * H, yaw_deg=40,
                  seat=0.04 * H, approach="ray")
        # PRODUCTIONS travel 28 (v4: 24): with a 12-frame light-up, 24 frames left only 0.09-0.11
        # visible growth (the premium curve closes depth early); stagger 2.2 vs 5: still faster
        W2 = dict(start_frame=58, interval=2.2, travel=int(o.get("travel2", 28)), depth=float(o.get("depth2r", 3.0)) * H,
                  lateral=0.0, lift=0.0, yaw_deg=float(o.get("yaw2", 30)), seat=0.02 * H, rhythm="even", approach="ray")
    else:
        W1 = dict(start_frame=10, interval=5, travel=34, depth=dW1, lateral=0.5 * H, lift=0.12 * H, yaw_deg=40,
                  seat=0.04 * H)
        W2 = dict(start_frame=58, interval=2.2, travel=24, depth=dW2, lateral=0.3 * H, lift=0.0, yaw_deg=30,
                  seat=0.02 * H, rhythm="even")
    RULE = (88, 112)
    CAM_END = 112
    END = CAM_END + 38
    bl.reset(fps=24, frame_start=1, frame_end=END)
    frames = list(range(1, END + 1))
    bl.world(color=(0.004, 0.004, 0.006))
    gold = bl.gold("Gold", roughness=0.22)
    white = LA.white_satin()
    glyphs = L3.build(data, depth_frac=DEPTH_FRAC, mat=gold, z_center=ZC)
    L3.ray_align(glyphs, bdata, lens=lens, depth_frac=DEPTH_FRAC, z_center=ZC)
    cam = bl.add_camera("Camera")
    L3.frame_brand(cam, bdata, lens, ZC)
    bpy.context.view_layer.update()
    lock_cam = cam.matrix_world.translation.copy()          # lock-up camera (before camera_settle)
    LR.metal_studio((0, 0, ZC), scale=1.4)
    # gate near face well behind the lock-up plane: letters emerge from darkness WHILE still
    # approaching in depth (v2 had it just behind the letters' backs: 0.047 m)
    y_near = near if not bad else DEPTH_FRAC * H + 0.012
    finals = L3.final_matrices(glyphs)

    cx = lambda i: sum(p[0] for p in data["glyphs"][i]["polys"][0]) / len(data["glyphs"][i]["polys"][0])  # noqa: E731
    if roles:
        words = {w: (spec["glyphs"], spec.get("colour", "gold")) for w, spec in roles["words"].items()}
        rules = list(roles.get("rules", {}).get("glyphs", []))
    else:
        words = {"WORD": (sorted(range(len(glyphs)), key=cx), "gold")}
        rules = []
    plan, letters, word_names = {}, {}, {}
    for wi, (w, (idx, colour)) in enumerate(words.items()):
        objs = [glyphs[i] for i in sorted(idx, key=cx)]
        LA.two_tone(objs, white if colour == "white" else gold, gold)
        params = dict(W1 if wi == 0 else W2)
        if bad:
            params.update(travel=12, timing="linear", axis_only=True)
        if params.get("approach") == "ray":
            params["cam"] = tuple(lock_cam)
        p = LA.plan_word(objs, **params)
        plan.update(p)
        word_names[w] = [ob.name for ob in objs]
        for n, v in p.items():
            letters[n] = {"word": w, "f0": v["f0"], "f1": v["f1"]}
    # v5: letters LIGHT UP out of black (per-letter, over `emerge` x travel frames) instead of
    # crossing a volumetric gate: v3/v4 crossed it at peak speed and popped on in 0-1 frames.
    lightup = appr == "ray" and not bad and o.get("lightup", "on") != "off"
    cam_locs = None
    if not bad:
        LA.camera_settle(cam, frames, CAM_END, target=(0.0, 0.0, ZC))
        sc0 = bpy.context.scene
        cam_locs = {}
        for f in frames:
            sc0.frame_set(f)
            cam_locs[f] = tuple(cam.matrix_world.translation)
        sc0.frame_set(frames[0])
    visibility, density, curtain = None, None, None
    if lightup:
        # 12 frames min_jerk from f0: 10 % -> 90 % in about 7 frames (LA-EMERGE >= 6) while the
        # letter is still 0.6-2.6 m back (LA-VISIBLE-GROWTH >= 0.15); swept in Python first
        n_on = int(o.get("emerge", 12))
        sched = {n: (v["f0"], v["f0"] + n_on) for n, v in plan.items()}
        visibility = LA.light_up([white, gold], sched, frames, timing=o.get("emerge_curve", "min_jerk"),
                                 stops=float(o.get("emerge_stops", 0.0)))
        # black ground: a dense curtain BEHIND every letter's start. Without it the ground was
        # (9, 9, 13) and the unlit letters showed as a black wordmark from frame 1 (look test)
        y_c = max(v["start_loc"][1] for v in plan.values()) + 0.15
        LA.depth_gate(name="BlackCurtain", y_near=y_c, y_far=y_c + 3.0, z_center=ZC, density=8.0)
        curtain = {"y_near": y_c, "density": 8.0}
    else:
        # gate density solved so every letter waits at <= 2 % transmittance (v1 used a fixed
        # 3.0: letters at 0.35-0.6 H depth showed through at 16-39 %, a visible static pre-roll)
        min_start = min(v["start_loc"][1] for v in plan.values()) - y_near
        density = max(3.0, math.log(1 / 0.02) / max(1e-3, min_start))
        LA.depth_gate(y_near=y_near, z_center=ZC, density=density)
    LA.bake_plan(plan, frames, spring=(14.0, 0.35) if bad else None, cam_locs=cam_locs if appr == "ray" else None)
    for i in rules:                     # draw outward from the end nearest the logo centre
        g = glyphs[i]
        xs = [p[0] for p in data["glyphs"][i]["polys"][0]]
        inner = max(xs) if cx(i) < 0 else min(xs)
        LA.rule_draw(g, inner, RULE[0], RULE[1], frames)
    names = [g.name for g in glyphs]

    def after_stage(args):
        sc = bpy.context.scene
        w, h = sc.render.resolution_x, sc.render.resolution_y   # stage size, aspect forced to 16:9
        sc.render.resolution_y = int(round(w * 9 / 16))
        bpy.context.scene.frame_set(END)

    def post(args):
        import mesh_integrity as MI
        sc = bpy.context.scene
        keep = (sc.render.resolution_x, sc.render.resolution_y)
        sc.frame_set(END)
        sc.render.resolution_x, sc.render.resolution_y = 1600, 900      # below the 1920/1080 gate; 960x540 failed thin strokes (IoU 0.977 vs 0.984, same frame)
        LR.render_mask(names, os.path.join(args.out, "final_mask.png"), samples=8)
        sc.render.resolution_x, sc.render.resolution_y = keep
        geo = {}
        for g in glyphs:
            rep = MI.evaluate(MI.check(g))
            geo[g.name] = {"passed": rep.passed, "failed": [c["id"] for c in rep.checks if not c["passed"]]}
        with open(os.path.join(args.out, "mesh_integrity.json"), "w") as f:
            json.dump(geo, f, indent=1)

    spec = {"name": "letter_arrival" + ("_bad" if bad else ""), "track": ["Camera"] + names, "points": names,
            "frames": frames,
            "extra": {"targets": finals, "letters": letters, "words": word_names, "height_m": H,
                      "lens_mm": lens, "brand_frame": {"frame_px": bdata["frame_px"], "logo_box_px": bdata["logo_box_px"],
                                                       "shift": bdata["shift"]},
                      "variant": "bad" if bad else "good",
                      **({"depth_gate": {"density": density, "y_near": y_near}} if density else {}),
                      **({"visibility": visibility, "curtain": curtain} if visibility else {})},
            "after_stage": after_stage, "post_render": post}
    if o.get("stills"):                       # look-test stills before a full run
        spec["render_frames"] = [int(v) for v in o["stills"].split(",")]
    return spec


demo.main(build)
