"""Demo suite: every camera rig on the NEUTRAL set (no client material).

    blender36 -b --factory-startup --python-exit-code 1 --python demo_camera_suite.py -- \
        --out OUT --opt rig=RIG [--opt variant=V] [--render 1 --stage blocking]

RIG (variant)            rig function                       what must land
dolly_in                 shot_rigs.dolly_in                 Monolith fills 70 % of frame height, centred
truck_alongside          shot_rigs.truck_alongside          Runner held at screen (0.40, 0.50); layers pass
crane_ascent             camera_rigs.crane_ascent           6 s rise 0.6 -> 6.5 m, pitch +4 -> -20 deg, horizon up
orbit_controlled         camera_rigs.orbit                  28 deg around the Monolith, centred, level
closeup_reveal           shot_rigs.closeup_reveal           boss at 0.6 m f/2 -> Monolith 75 % height f/5.6
handoff (naive)          shot_rigs.handoff                  truck -> orbit join at f73 with no kick
                                                            (naive: two separately timed rigs, a kick)
cut_match (crossed)      truck_alongside x2 + markers       cut at f73: same side, same direction, same spot
                                                            (crossed: B across the line)
The runner script examples/run_camera_suite.py runs build+render, camera_qc,
cut_qc, camera_plot and review_pack for each. Every rig writes track.json with
'extra' (marks, framing, focus) so the plots show what was designed.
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

import bpy  # noqa: E402

import camera_rigs as R  # noqa: E402
import neutral_set as NS  # noqa: E402
import shot_rigs as S  # noqa: E402
from starframe import bl, demo  # noqa: E402
from starframe import easing as E  # noqa: E402

LAYERS = ["NearStub03", "MidPost04", "FarPost06"]   # one marker per depth layer near the action


def _framing_h(plan):
    return [None if st.get("framing") is None else st["framing"]["h"] for st in plan]


def rig_dolly_in(a):
    bl.reset(fps=24, frame_start=1, frame_end=120)
    s = NS.build()
    cam = bl.add_camera("Camera", lens=35)
    frames = range(1, 121)
    plan = S.dolly_in(cam, s["monolith"], frames, start=(-3.0, -10.5, 1.6), frac=0.70, fit="height",
                      screen_xy=(0.5, 0.5), timing="cruise", ramp=(0.3, 0.3))
    return {"name": "dolly_in", "track": ["Camera", "Monolith"] + LAYERS, "frames": frames,
            "extra": {"subject": "Monolith", "framing_h": _framing_h(plan), "target_frac": 0.70, "framing_of": "Monolith",
                      "solved_distance_m": plan[-1]["solved_distance"]},
            "qc_args": ["--ease-ends", "--subject", "Monolith", "--static"] + LAYERS[1:],
            "intent": "push in on the monolith and land it at 70 % of frame height, centred"}


def rig_truck_alongside(a):
    bl.reset(fps=24, frame_start=1, frame_end=120)
    s = NS.build(runner=True)
    cam = bl.add_camera("Camera", lens=35)
    frames = range(1, 121)
    S.truck_alongside(cam, [(-10.0, NS.RUNNER_Y, 0.45), (-3.0, NS.RUNNER_Y, 0.45)], frames, subject=s["runner"],
                      offset=(0.0, 5.0), height=1.2, screen_xy=(0.4, 0.5), timing="cruise", ramp=(0.3, 0.3))
    return {"name": "truck_alongside", "track": ["Camera", "Runner", "Monolith"] + LAYERS, "frames": frames,
            "extra": {"subject": "Runner"},
            "qc_args": ["--ease-ends", "--subject", "Runner", "--static", "Monolith"] + LAYERS,
            "intent": "travel with the runner: it holds its place on screen while the world slides past in layers"}


def rig_crane_ascent(a):
    # 6 s: a 24 deg tilt needs >= 4.8 s of min-jerk tilt at 28 mm to stay under the
    # RED 7 s rule (24 / 4.8 * 1.875 = 9.4 deg/s vs HFOV/7 = 9.35); 5 s measured 5.41 s crossing
    n = 144
    bl.reset(fps=24, frame_start=1, frame_end=n)
    NS.build()
    cam = bl.add_camera("Camera", lens=28)
    frames = range(1, n + 1)
    R.crane_ascent(cam, frames, start=(0.0, -12.0, 0.6), end=(0.0, -9.5, 6.5), pitch_deg=(4.0, -20.0), yaw_deg=0.0,
                   rise=("min_jerk", 0.0, 1.0), tilt=("min_jerk", 0.06, 0.94))
    return {"name": "crane_ascent", "track": ["Camera", "Monolith"] + LAYERS, "frames": frames,
            "extra": {"subject": "Monolith"},
            "qc_args": ["--ease-ends", "--subject", "Monolith", "--horizon", "up"],
            "intent": "rise from ground level and look down onto the monolith and its field of markers"}


def rig_orbit_controlled(a):
    bl.reset(fps=24, frame_start=1, frame_end=120)
    NS.build()
    cam = bl.add_camera("Camera", lens=28)
    frames = range(1, 121)
    R.orbit(cam, NS.MONO_CENTER, 7.0, -112, -84, frames, height=(0.0, 0.7), timing="cruise", radius_end=6.3)
    return {"name": "orbit_controlled", "track": ["Camera", "Monolith"] + LAYERS, "frames": frames,
            "extra": {"subject": "Monolith"},
            "qc_args": ["--ease-ends", "--subject", "Monolith"],
            "intent": "a slow 28 degree turn that reveals the monolith's side and depth, landing near frontal"}


def rig_closeup_reveal(a):
    n = 144
    bl.reset(fps=24, frame_start=1, frame_end=n)
    s = NS.build()
    cam = bl.add_camera("Camera", lens=50)
    cam.data.clip_start = 0.02
    frames = range(1, n + 1)
    plan = S.closeup_reveal(cam, NS.EMBLEM_FRONT, (0, -1, 0), s["monolith"], frames, start_dist=0.6, frac=0.75,
                            fit="height", lens=50.0, fstop=(2.0, 5.6), timing="min_jerk",
                            direction=a.opts.get("direction", "pull"))
    return {"name": "closeup_reveal", "track": ["Camera", "EmblemBoss", "Monolith"] + LAYERS, "frames": frames,
            "extra": {"subject": "EmblemBoss", "framing_h": _framing_h(plan), "framing_of": "Monolith", "target_frac": 0.75,
                      "focus_distance": [st["focus_distance"] for st in plan], "fstop": [st["fstop"] for st in plan],
                      "dof_near": [st["dof_near"] for st in plan], "dof_far": [st["dof_far"] for st in plan],
                      "solved_distance_m": plan[-1]["solved_distance"]},
            "qc_args": ["--ease-ends", "--subject", "EmblemBoss"],
            "intent": "open on the emblem's boss in shallow focus and pull back until the whole monolith stands in frame"}


HANDOFF_A = dict(points=[(-3.0, -7.0, 1.5), (0.0, -7.0, 1.5)], frames=72)
HANDOFF_B = dict(center=NS.MONO_CENTER, radius=7.0, start_deg=-90, end_deg=-60, frames=120, height=(0.05, 0.6),
                 radius_end=6.2)


def rig_handoff(a):
    variant = a.opts.get("variant", "good")
    n = HANDOFF_A["frames"] + HANDOFF_B["frames"]
    bl.reset(fps=24, frame_start=1, frame_end=n)
    NS.build()
    cam = bl.add_camera("Camera", lens=28)
    frames = range(1, n + 1)
    join = HANDOFF_A["frames"] + 1
    if variant == "naive":
        # UNSUCCESSFUL on purpose: each shot timed on its own and keyed back to back.
        # A cruises out at its own speed with a fixed view; B starts at its own speed
        # and rotation, and its first frame repeats A's last position.
        na = HANDOFF_A["frames"]
        R.dolly_track(cam, HANDOFF_A["points"], range(1, na + 1),
                      aim_path=[(-3.0, 0.0, 1.5), (0.0, 0.0, 1.5)], timing=E.cruise_profile(0.333, 1e-6))
        b = HANDOFF_B
        R.orbit(cam, b["center"], b["radius"], b["start_deg"], b["end_deg"], range(na + 1, n + 1),
                height=b["height"], timing=E.cruise_profile(1e-6, 0.375), radius_end=b["radius_end"])
        info = {"join_frames": [join]}
    else:
        legA = S.leg_path(HANDOFF_A["points"], HANDOFF_A["frames"], aim_dir=(0, 1, 0), aim_dist=7.0)
        b = HANDOFF_B
        legB = S.leg_orbit(b["center"], b["radius"], b["start_deg"], b["end_deg"], b["frames"], height=b["height"],
                           radius_end=b["radius_end"])
        _, info = S.handoff(cam, legA, legB, ease_in_s=1.0, ease_out_s=1.5, speed_blend_s=1.0)
    with open(os.path.join(a.out, "cutlist.json"), "w") as fh:
        json.dump({"track": "track.json", "subject": "Monolith", "line": [[-10.0, 0.0], [10.0, 0.0]],
                   "shots": [{"name": "A_truck", "camera": "Camera", "start": 1, "end": join - 1},
                             {"name": "B_orbit", "camera": "Camera", "start": join, "end": n,
                              "cut_in": "connected"}]}, fh, indent=1)
    return {"name": f"handoff{'' if variant == 'good' else '_' + variant}",
            "track": ["Camera", "Monolith"] + LAYERS, "frames": frames,
            "extra": {"subject": "Monolith", "marks": info["join_frames"], "handoff": info},
            "qc_args": ["--ease-ends", "--subject", "Monolith", "--static"] + LAYERS[1:],
            "intent": "one continuous move: track along the front, then swing round the monolith without a bump"}


def rig_cut_match(a):
    variant = a.opts.get("variant", "match")
    n, cut = 144, 73
    bl.reset(fps=24, frame_start=1, frame_end=n)
    s = NS.build(runner=True)
    frames = range(1, n + 1)
    path = [(-9.0, NS.RUNNER_Y, 0.45), (-1.5, NS.RUNNER_Y, 0.45)]
    camA = bl.add_camera("CamA", lens=35)
    S.truck_alongside(camA, path, frames, subject=s["runner"], offset=(0.0, 5.0), height=1.2, screen_xy=(0.4, 0.5),
                      timing="cruise", ramp=(0.3, 0.3))
    camB = bl.add_camera("CamB", lens=50)
    across = 3.0 if variant == "match" else -3.0   # crossed: B on the far side of the runner's line
    S.truck_alongside(camB, path, frames, subject=None, offset=(3.0, across), height=1.0, screen_xy=(0.4, 0.5),
                      timing="cruise", ramp=(0.3, 0.3))
    sc = bpy.context.scene
    sc.camera = camA
    mA = sc.timeline_markers.new("A", frame=1)
    mA.camera = camA
    mB = sc.timeline_markers.new("B", frame=cut)
    mB.camera = camB
    with open(os.path.join(a.out, "cutlist.json"), "w") as fh:
        json.dump({"track": "track.json", "subject": "Runner",
                   "shots": [{"name": "A_truck", "camera": "CamA", "start": 1, "end": cut - 1},
                             {"name": "B_three_quarter", "camera": "CamB", "start": cut, "end": n,
                              "cut_in": "match"}]}, fh, indent=1)
    return {"name": f"cut_{variant}", "track": ["CamA", "CamB", "Runner", "Monolith"] + LAYERS, "frames": frames,
            "extra": {"subject": "Runner", "marks": [cut], "cut_frames": [cut]},
            "qc_args": ["--camera", "CamA", "--ease-ends"], "qc_args_b": ["--camera", "CamB", "--ease-ends"],
            "intent": "cut from a side truck to a three-quarter tracking angle on the same side of the runner's line"}


RIGS = {"dolly_in": rig_dolly_in, "truck_alongside": rig_truck_alongside, "crane_ascent": rig_crane_ascent,
        "orbit_controlled": rig_orbit_controlled, "closeup_reveal": rig_closeup_reveal, "handoff": rig_handoff,
        "cut_match": rig_cut_match}


def build(a):
    rig = a.opts.get("rig", "dolly_in")
    spec = RIGS[rig](a)
    spec["after_stage"] = NS.keep_materials
    with open(os.path.join(a.out, "suite_spec.json"), "w") as fh:
        json.dump({k: spec[k] for k in ("name", "qc_args", "intent") if k in spec} |
                  {"qc_args_b": spec.get("qc_args_b"), "rig": rig, "variant": a.opts.get("variant")}, fh, indent=1)
    spec["qc"] = ["camera_qc.py {out}/track.json --out {out}/qc_camera " + " ".join(spec["qc_args"])]
    return spec


demo.main(build)
