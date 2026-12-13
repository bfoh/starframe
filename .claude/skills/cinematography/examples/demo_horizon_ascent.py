"""Demo: horizon-to-cloud ascent that reads as rising, not as a scale change.

What makes an ascent readable (see references/horizon-cloud-ascension.md):
1. A stable anchor: the horizon stays in frame and moves one way only.
2. Depth layers that move at different speeds: near trees drop out of frame
   fast, far hills barely move, the cloud deck approaches then passes.
3. Overlapping timing: the camera starts rising first; the tilt down to
   the cloud sea starts later and finishes before the rise lands, so the shot
   settles on a composed frame (horizon in the upper third).
4. Penetrating the cloud deck through several thin layers (progressive),
   never one opaque card (a pop).

Run:  blender36 -b --factory-startup --python-exit-code 1 --python demo_horizon_ascent.py -- --out OUT [--render 1]
QC:   python3 ../scripts/camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --horizon up
"""
import pathlib
import random
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent.parent / "scripts"))

import bpy  # noqa: E402

import camera_rigs as R  # noqa: E402
from starframe import bl, demo  # noqa: E402


def cloud_card_material(name, seed, density=0.55):
    """Cheap cloud card: noise -> alpha. The lighting skill has the volumetric
    version (demo_cloud_progression); cards are the blocking stand-in."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.blend_method = "HASHED"
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    df = nt.nodes.new("ShaderNodeBsdfDiffuse")
    df.inputs["Color"].default_value = (0.92, 0.92, 0.95, 1)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 3.0
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["W"].default_value = seed
    noise.noise_dimensions = "4D"
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = density
    ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = min(0.99, density + 0.2)
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(df.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m


def build(a):
    bl.reset(fps=24, frame_start=1, frame_end=120)
    bl.world(horizon=(0.55, 0.62, 0.75), zenith=(0.12, 0.25, 0.55), strength=1.2)
    g = bl.plane("Ground", 4000)
    bl.assign(g, bl.checker_material("Fields", c1=(0.16, 0.22, 0.10), c2=(0.12, 0.18, 0.08), scale=600))
    rnd = random.Random(7)
    tree = bl.principled("Tree", base=(0.05, 0.12, 0.04), roughness=0.9)
    for i in range(70):  # foreground / mid-ground parallax layer
        x, y = rnd.uniform(-60, 60), rnd.uniform(5, 160)
        h = rnd.uniform(4, 9)
        t = bl.cylinder(f"Tree{i:02d}", h * 0.22, h, (x, y, h / 2), segments=8, smooth=False)
        bl.assign(t, tree)
    hill = bl.principled("Hill", base=(0.20, 0.24, 0.30), roughness=1.0)
    for i in range(7):  # far layer
        x = -1500 + i * 500 + rnd.uniform(-120, 120)
        h = bl.box(f"Hill{i}", (rnd.uniform(500, 800), 200, rnd.uniform(60, 140)), (x, 1800 + rnd.uniform(-200, 200), 0))
        bl.assign(h, hill)
    for k, z in enumerate((110, 122, 134, 146, 158)):  # progressive deck, not one card
        c = bl.plane(f"CloudLayer{k}", 3000, (0, 600, z))
        bl.assign(c, cloud_card_material(f"Cloud{k}", seed=k * 1.7, density=0.48 + 0.03 * k))
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 3.5
    so = bl.link(bpy.data.objects.new("Sun", sun))
    so.rotation_euler = (0.9, 0.2, 0.6)
    cam = bl.add_camera("Camera", lens=28, clip_end=20000)
    frames = range(1, 121)
    R.crane_ascent(cam, frames, start=(0, -20, 1.7), end=(0, 120, 240), via=[(0, 10, 40)],
                   pitch_deg=(1.0, -9.0), rise=("min_jerk", 0.0, 1.0), tilt=("min_jerk", 0.30, 0.85))

    def after_stage(args):
        # cloud cards need their real (transparent) material even in blocking
        bpy.context.view_layer.material_override = None
        bpy.context.scene.cycles.transparent_max_bounces = 12
    return {"name": "horizon_ascent", "track": ["Camera"], "frames": frames, "after_stage": after_stage,
            "qc": ["camera_qc.py {out}/track.json --out {out}/qc_camera --ease-ends --horizon up"]}


demo.main(build)
