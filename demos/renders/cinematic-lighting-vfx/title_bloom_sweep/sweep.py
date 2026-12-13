"""Recomposite the title_bloom raw EXR with a glow dose sweep (compositor only, no Cycles)."""
import json, os, sys
sys.path.insert(0, "/Users/ebenezerbarning/Desktop/STARFRAME/lib")
sys.path.insert(0, "/Users/ebenezerbarning/Desktop/STARFRAME/.claude/skills/cinematic-lighting-vfx/scripts")
import bpy
import title_comp as TC
args = sys.argv[sys.argv.index("--") + 1:]
src_blend, exr, out = args[0], args[1], args[2]
bpy.ops.wm.open_mainfile(filepath=src_blend)          # same colour management as the demo
os.makedirs(out, exist_ok=True)
SWEEP = {
    "off": ("off", {}),
    "controlled": ("controlled", {}),
    "overglow_v1": ("overglow", {}),
    "t1.0_m-0.5_s8": (None, {"bloom": {"type": "FOG_GLOW", "threshold": 1.0, "mix": -0.5, "size": 8}}),
    "t0.5_m0_s8": (None, {"bloom": {"type": "FOG_GLOW", "threshold": 0.5, "mix": 0.0, "size": 8}}),
    "t0.0_m0_s9": (None, {"bloom": {"type": "FOG_GLOW", "threshold": 0.0, "mix": 0.0, "size": 9}}),
    "t0.0_m0.5_s9": (None, {"bloom": {"type": "FOG_GLOW", "threshold": 0.0, "mix": 0.5, "size": 9}}),
    "t0.0_m0.8_s9": (None, {"bloom": {"type": "FOG_GLOW", "threshold": 0.0, "mix": 0.8, "size": 9}}),
}
for name, (preset, params) in SWEEP.items():
    TC.recomposite(exr, os.path.join(out, name + ".png"), params=params, preset=preset, allow_dimming=True)
    print("SWEEP_OK", name, flush=True)
