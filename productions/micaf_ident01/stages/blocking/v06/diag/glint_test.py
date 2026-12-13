"""V15 (v06) glint test: the v06 scene's glint at peak strengths 10 (v05), 6 and 4 on the glint frames, so the
spill (px changed > 20 outside the block's box, PLAN-GLINT-SPILL) can be weighed against PLAN-GLINT-SEEN.
    blender36 -b BLEND --python glint_test.py -- OUTDIR"""
import sys
import bpy
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
sc.camera = bpy.data.objects["CamB"]
nt = bpy.data.materials["Glint_mat"].node_tree
fcs = [fc for fc in nt.animation_data.action.fcurves if "emit" in fc.data_path and "inputs[1]" in fc.data_path]
base = [[kp.co[1] for kp in fc.keyframe_points] for fc in fcs]
for peak in (10.0, 6.0, 4.0):
    for fc, b in zip(fcs, base):
        for kp, v in zip(fc.keyframe_points, b):
            kp.co[1] = v * peak / 10.0
            kp.handle_left[1] = kp.handle_right[1] = kp.co[1]
        fc.update()
    for f in (285, 290, 295, 300, 309, 312, 315):
        sc.frame_set(f)
        sc.render.filepath = f"{out}/p{int(peak):02d}_f{f:04d}.png"
        bpy.ops.render.render(write_still=True)
print("GLINT_TEST_DONE", len(fcs))
