"""Demo: controlled bloom on a gold title frame, with its negative control.

Generic lock-up (star in a ring + a word, looks.generic_lockup) in brushed
gold, lit exactly like demo_gold_looks (title_light_rig). ONE Cycles render;
the compositor (title_comp.build_comp) writes:
  frames/f0001.png     main grade: preset (default "controlled") + vignette
  reference/f0001.png  same grade, bloom off       -> light_qc --ref (LEGIBILITY)
  halo/f0001.png       preset "halo"               -> visible glow, measured within budget
  overglow/f0001.png   preset "overglow"           -> the negative control (must FAIL)
  raw/raw0001.exr      linear render                -> title_comp.recomposite()
  comp_params.json     every parameter used
Options: --opt preset=controlled|halo|overglow|off  --opt comp=PARAMS.json
         --opt variant=brushed|polished

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_title_bloom.py -- --out OUT --render 1 --stage lookdev --res 480x270 --samples 48
QC:   python3 ../scripts/light_qc.py OUT/frames/f0001.png --mask OUT/mask.png --ref OUT/reference/f0001.png --out OUT/qc_light --gold --glow --studio
      python3 ../scripts/light_qc.py OUT/overglow/f0001.png --mask OUT/mask.png --ref OUT/reference/f0001.png --out OUT/qc_overglow --gold --glow --studio   (must FAIL)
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
sys.path.insert(0, str(_HERE.parent))

import demo_gold_looks as G  # noqa: E402
import lighting_rigs as LR  # noqa: E402
import title_comp as TC  # noqa: E402
from starframe import bl, demo  # noqa: E402


def build(a):
    preset = a.opts.get("preset", "controlled")
    variant = a.opts.get("variant", "brushed")
    bl.reset(fps=24, frame_start=1, frame_end=1)
    names, L = G.stage_set(a, "lockup", variant)

    def after(args):
        branches = {k: k for k in ("halo", "overglow") if k != preset}
        TC.build_comp(params=a.opts.get("comp"), preset=preset, out_dir=args.out, reference=True,
                      branches=branches, raw_exr=True)

    def post(args):
        LR.render_mask(names, os.path.join(args.out, "mask.png"))
    return {"name": f"title_bloom_{preset}_{variant}", "track": [], "frames": [1], "after_stage": after,
            "post_render": post}


if __name__ == "__main__":
    demo.main(build)
