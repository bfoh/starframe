"""V23 (v07) pulse test: the v07 proof scene with the travelling pulse off (every Strand_mat's "pulse_a" keys set to
0), camera A, f143-149, so the turn's share of the motion at the pass-through (PLAN-FLOW) can be told from the
pulse's. Compare with the same frames of _proof1 (pulse on).
    blender36 -b v07/_proof1/blocking_a.blend --python pulse_test.py -- OUTDIR"""
import sys
import bpy
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
sc.camera = bpy.data.objects["CamA"]
n = 0
for mat in bpy.data.materials:
    if mat.name.startswith("Strand_mat") and mat.node_tree.animation_data:
        for fc in mat.node_tree.animation_data.action.fcurves:
            if 'nodes["pulse_a"]' in fc.data_path:
                for kp in fc.keyframe_points:
                    kp.co[1] = kp.handle_left[1] = kp.handle_right[1] = 0.0
                fc.update()
                n += 1
for f in range(143, 150):
    sc.frame_set(f)
    sc.render.filepath = f"{out}/nopulse_f{f:04d}.png"
    bpy.ops.render.render(write_still=True)
print("PULSE_TEST_DONE", n)
