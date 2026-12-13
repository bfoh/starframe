"""V26 (v07) tint test: what makes the green-cyan glow beside the exit hairline (v06 f346-347, glow RGB about
(31, 39, 28), px like (195, 253, 248) next to white)? Renders v06's scene, camera B, f346 and f347, in four variants:
  base      as delivered
  noglare   the compositor's Glare node muted
  nohair    HairU hidden (the hairline at strength 3)
  nocut     CutUpper hidden (the closing cut card at strength 1)
    blender36 -b v06/blocking_a.blend --python tint_test.py -- OUTDIR"""
import sys
import bpy
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
sc.camera = bpy.data.objects["CamB"]
gl = next(n for n in sc.node_tree.nodes if n.bl_idname == "CompositorNodeGlare")
hu, cu = bpy.data.objects["HairU"], bpy.data.objects["CutUpper"]
print("HairU colour", tuple(round(c, 4) for c in hu.data.materials[0].node_tree.nodes["emit"].inputs["Color"].default_value))
for var in ("base", "noglare", "nohair", "nocut"):
    gl.mute = var == "noglare"
    for f in (346, 347):
        sc.frame_set(f)
        hu.hide_render = (var == "nohair") or hu.hide_render
        cu.hide_render = (var == "nocut") or cu.hide_render
        sc.render.filepath = f"{out}/{var}_f{f:04d}.png"
        bpy.ops.render.render(write_still=True)
print("TINT_TEST_DONE")
