"""Demo: brushed vs polished gold on a GENERIC mark (star in a ring), same
light, same dark studio. Measured with light_qc --gold --glow --studio.

  variant=brushed   looks.brushed_gold (anisotropic faces, polished bevels)
  variant=polished  looks.polished_gold (isotropic, roughness 0.12)
  framing=mark      the mark fills ~80 % of the frame height (default)
  framing=lockup    mark + word

Lighting (looks.py): dark_studio (gradient world, backdrop pool, dark glossy
floor) + bevel_ring (10 strips, key top-left) + face_card (gradient card
behind the camera, so the polished faces mirror something).

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_gold_looks.py -- --out OUT --render 1 --stage lookdev --res 480x270 --samples 48 [--opt variant=polished]
QC:   python3 ../scripts/light_qc.py OUT/frames/f0001.png --mask OUT/mask.png --out OUT/qc_light --gold --glow --studio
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

import lighting_rigs as LR  # noqa: E402
import looks as LK  # noqa: E402
import title_comp as TC  # noqa: E402
from starframe import bl, demo  # noqa: E402

# Shared with demo_title_bloom.py so the stills are comparable.
LIGHT = dict(ring_power=120.0, ring_n=10, key_deg=120.0, key_bias=0.6, card_strength=0.4, glint_power=10.0,
             pool_strength=0.06, brushed_roughness=0.25, anisotropy=0.75)


def stage_set(a, framing, variant, light=None):
    """Build the subject, studio and light; return (names, target, camera)."""
    L = dict(LIGHT, **(light or {}))
    for k, v in a.opts.items():           # --opt ring_power=30 etc. for calibration runs
        if k in L:
            L[k] = float(v)
    if variant == "polished":
        mat = LK.polished_gold("Gold", roughness=0.12)
    else:
        mat = LK.brushed_gold("Gold", roughness=L["brushed_roughness"], anisotropy=L["anisotropy"])
    mark_only = framing == "mark"
    root, parts, word = LK.generic_lockup(mat, mark_only=mark_only, location=(0, 0, 1.2))
    if mark_only:
        target, cam_loc, lens, size = (0.0, 0.0, 1.2), (0.0, -4.6, 1.32), 70, 1.04
    else:
        target, cam_loc, lens, size = (0.25, 0.0, 1.2), (0.25, -8.2, 1.45), 50, 4.1
    LK.title_light_rig(target, cam_loc, size, ring_power=L["ring_power"], ring_n=int(L["ring_n"]),
                       ring_radius_k=1.3 if mark_only else 1.6, key_deg=L["key_deg"], key_bias=L["key_bias"],
                       card_strength=L["card_strength"], glint_power=L["glint_power"],
                       glint_at=(-0.22, 0.18) if mark_only else (-0.5, 0.12),
                       floor_z=0.0 if mark_only else None,   # wide frame: a glossy floor read as a grey band
                       pool_strength=L["pool_strength"])
    bl.add_camera("Camera", lens=lens, location=cam_loc, target=target)
    names = [p.name for p in parts] + ([word.name] if word else [])
    return names, L


def build(a):
    variant = a.opts.get("variant", "brushed")
    framing = a.opts.get("framing", "mark")
    bl.reset(fps=24, frame_start=1, frame_end=1)
    names, L = stage_set(a, framing, variant)

    def after(args):
        # vignette only (no bloom): the material comparison is judged without glow
        TC.build_comp(preset="off", out_dir=args.out)
        with open(os.path.join(args.out, "light.json"), "w") as fh:
            json.dump(L, fh, indent=1)

    def post(args):
        LR.render_mask(names, os.path.join(args.out, "mask.png"))
    return {"name": f"gold_looks_{variant}_{framing}", "track": [], "frames": [1], "after_stage": after,
            "post_render": post, "extra": {"light": L}}


if __name__ == "__main__":
    demo.main(build)
