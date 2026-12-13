"""V27 (v07) seal test: shot B's rims (RIM_B, peak 2.5 in v06) at peaks 2.5, 1.6, 1.2 and 1.0 on the seal frames
f248-251, so the halo outside the mark (PLAN-SEAL-HALO) can be weighed against how much the seal still lights.
    blender36 -b v06/blocking_a.blend --python seal_test.py -- OUTDIR"""
import sys
import bpy
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
sc.camera = bpy.data.objects["CamB"]
fcs = []
for n in ("RimU_mat", "RimL_mat"):
    nt = bpy.data.materials[n].node_tree
    fcs += [fc for fc in nt.animation_data.action.fcurves if "emit" in fc.data_path and "inputs[1]" in fc.data_path]
base = [[(kp.co[0], kp.co[1]) for kp in fc.keyframe_points] for fc in fcs]
for peak in (2.5, 1.6, 1.2, 1.0):
    for fc, b in zip(fcs, base):
        for kp, (fr, v) in zip(fc.keyframe_points, b):
            kp.co[1] = v * peak / 2.5 if fr >= 199 else v
            kp.handle_left[1] = kp.handle_right[1] = kp.co[1]
        fc.update()
    for f in (248, 249, 250, 251, 252):
        sc.frame_set(f)
        sc.render.filepath = f"{out}/p{int(peak * 10):02d}_f{f:04d}.png"
        bpy.ops.render.render(write_still=True)
print("SEAL_TEST_DONE", len(fcs))
