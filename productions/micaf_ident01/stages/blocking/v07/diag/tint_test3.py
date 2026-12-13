"""V26 (v07) tint test, part 3: the blocking stage renders 4 samples with the denoiser on, and the green appears only
when the dark glossy pieces (black base, specular 0.35) are visible beside the hairline (part 2). Is it the denoiser?
Camera B, f346 and f347, glare as delivered:
  den_on (as delivered), den_off (denoiser off), den_on_nospec (pieces' specular 0), den_off_glare (= den_off)
    blender36 -b v06/blocking_a.blend --python tint_test3.py -- OUTDIR"""
import sys
import bpy
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
sc.camera = bpy.data.objects["CamB"]
print("DENOISER", sc.cycles.denoiser, "passes", sc.cycles.denoising_input_passes, "samples", sc.cycles.samples)
spec = {n: bpy.data.materials["MarkB_" + n].node_tree.nodes["bsdf"].inputs["Specular"]
        for n in ("Bridge", "RedPillar", "OrangePillar")}
for var in ("den_on", "den_off", "den_on_nospec"):
    sc.cycles.use_denoising = var != "den_off"
    for s in spec.values():
        s.default_value = 0.0 if var == "den_on_nospec" else 0.35
    for f in (346, 347):
        sc.frame_set(f)
        sc.render.filepath = f"{out}/{var}_f{f:04d}.png"
        bpy.ops.render.render(write_still=True)
print("TINT_TEST3_DONE")
