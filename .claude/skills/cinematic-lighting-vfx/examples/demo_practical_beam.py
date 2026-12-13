"""Demo: a motivated volumetric beam. The lamp is IN FRAME (housing + glowing
lens, looks.practical_beam); its beam tilts down onto a generic brushed-gold
mark and the bevels catch it, while the camera pushes in slowly.

Story: the light finds the mark. The beam has a visible source, so the glow
on the lens is motivated (controlled bloom, title_comp); there is no white-out.
  frames 1-30   the lamp tilts from above the mark onto it (min-jerk)
  frames 30-48  hold on the mark; dust keeps drifting (noise W, 0.25/s)
  camera        push-in 0.5 m over 48 frames (min-jerk), fixed lens 32 mm
The studio is darker than the stills (pool 0.02, no face card, no glint);
the bevel ring (120 W, as in the stills) draws the edges, the beam is the key. The volume cone is 7 m long so it ends
inside the backdrop, never in mid-air.

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_practical_beam.py -- --out OUT --render 1 --stage blocking
Look-dev still of the QC frame (metal checks need bevel lines wider than a pixel):
      ... --stage lookdev --res 480x270 --samples 48 --opt still=40
QC (frame 40, masks rendered at frame 40):
      python3 ../scripts/light_qc.py OUT/frames/f0040.png --mask OUT/mask_mark.png --beam-mask OUT/mask_beam.png --ref OUT/reference/f0040.png --out OUT/qc_light --gold --glow --studio
"""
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
import mathutils  # noqa: E402

import lighting_rigs as LR  # noqa: E402
import looks as LK  # noqa: E402
import title_comp as TC  # noqa: E402
from starframe import bl, demo  # noqa: E402
from starframe import easing as E  # noqa: E402

END = 48
QC_FRAME = 40
APEX = (-2.3, -0.6, 2.75)
AIM_FROM, AIM_TO = (0.55, 0.5, 2.35), (0.0, 0.0, 1.2)
CAM_FROM, CAM_TO = (1.0, -5.4, 1.55), (0.85, -4.9, 1.5)
LOOK_FROM, LOOK_TO = (-0.55, 0.0, 1.75), (-0.45, 0.0, 1.7)


def _lerp(p, q, t):
    return tuple(a + (b - a) * t for a, b in zip(p, q))


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=END)
    target = (0.0, 0.0, 1.2)
    mat = LK.brushed_gold("Gold")
    root, parts, _ = LK.generic_lockup(mat, mark_only=True, location=target)
    LK.title_light_rig(target, CAM_FROM, 1.04, ring_power=float(a.opts.get("ring_power", 120)), card_strength=0.08,
                       glint_power=0.0, floor_z=0.0, pool_strength=0.02, fov_deg=64)
    # length 7 m: the volume runs past the mark into the backdrop (2.6 m behind
    # it). v1 used 1.15 x the aim distance and the beam stopped in mid-air.
    # Haze thick at the lens, thin at the subject. Measured at blocking, frame 37
    # (light_qc on the mark; scratch probes 20 Nov 2026):
    #   uniform 0.10              BEAM 0.194 PASS  HALO 0.62 FAIL  EDGE 0.056 FAIL (veiled)
    #   0.12 -> x0.2  by 2.6 m    BEAM 0.121 PASS  HALO 0.33 FAIL  EDGE 0.137
    #   0.20 -> x0.1  by 2.2 m    BEAM 0.169 PASS  HALO 0.29 FAIL  EDGE 0.195
    #   0.20 -> x0.0  by 2.0 m    BEAM 0.029 FAIL  HALO 0.16 PASS  (shaft stops short of the mark)
    #   0.25 -> x0.05 by 2.5 m    BEAM 0.139 PASS  HALO 0.24 PASS  EDGE 0.20   <- default
    beam = LK.practical_beam(APEX, AIM_FROM, angle_deg=float(a.opts.get("angle", 12)),
                             energy=float(a.opts.get("energy", 500)), density=float(a.opts.get("density", 0.25)),
                             dust=0.6, lens_strength=25.0, length=7.0,
                             falloff_end=float(a.opts.get("falloff", 0.05)),
                             falloff_dist=float(a.opts.get("falloff_dist", 2.5)))
    pivot, noise = beam["pivot"], beam["noise"]
    frames = range(1, END + 1)

    def aim(f):
        t = E.min_jerk(E.clamp01((f - 1) / 29.0))
        q = mathutils.Vector(_lerp(AIM_FROM, AIM_TO, t)) - mathutils.Vector(APEX)
        return {"rot": q.to_track_quat("-Z", "Y")}
    bl.bake(pivot, frames, aim)
    cam = bl.add_camera("Camera", lens=32, location=CAM_FROM, target=LOOK_FROM)

    def cam_at(f):
        t = E.min_jerk((f - 1) / (END - 1))
        loc = _lerp(CAM_FROM, CAM_TO, t)
        d = mathutils.Vector(_lerp(LOOK_FROM, LOOK_TO, t)) - mathutils.Vector(loc)
        return {"loc": loc, "rot": d.to_track_quat("-Z", "Y")}
    bl.bake(cam, frames, cam_at)
    for f, w in ((1, 0.0), (END, 0.25 * END / 24)):
        noise.inputs["W"].default_value = w
        noise.inputs["W"].keyframe_insert("default_value", frame=f)
    for fc in noise.id_data.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
    names = [p.name for p in parts]

    def after(args):
        TC.build_comp(preset=a.opts.get("preset", "controlled"), out_dir=args.out, reference=True)

    def post(args):
        bpy.context.scene.frame_set(QC_FRAME)
        LR.render_mask(names, os.path.join(args.out, "mask_mark.png"))
        LR.render_mask([beam["cone"].name], os.path.join(args.out, "mask_beam.png"))
    spec = {"name": "practical_beam", "track": ["Camera", pivot.name] + names[:1], "frames": frames,
            "after_stage": after, "post_render": post}
    if a.opts.get("still"):            # one representative frame (e.g. look-dev size for the metal checks)
        spec["render_frames"] = [int(a.opts["still"])]
    return spec


if __name__ == "__main__":
    demo.main(build)
