"""Critic test (v04 critics 1 and 2, issue 1): render f124-144 with the faces held solid (no shred strands, face level
held at 0.8) beside the delivered build, to see whether the cut reads as a window when the surface does not shred.
    blender36 -b --factory-startup --python diag/window_diag_render.py -- OUTDIR   (run in stages/blocking/v04)"""
import bpy, sys, os
BLEND = os.path.abspath("blocking_a.blend"); OUT = sys.argv[sys.argv.index("--") + 1]
for f in (124, 128, 132, 136, 140, 144):
    for name in ("full", "solidFaces"):
        bpy.ops.wm.open_mainfile(filepath=BLEND)
        sc = bpy.context.scene; sc.camera = bpy.data.objects["CamA"]
        for m in list(sc.timeline_markers): sc.timeline_markers.remove(m)
        assert sc.render.resolution_x == 320 and sc.render.resolution_y == 180 and sc.render.resolution_percentage == 100
        if name == "solidFaces":
            for o in [o for o in bpy.data.objects if o.name.startswith("Shred")]:
                bpy.data.objects.remove(o, do_unlink=True)
            nt = bpy.data.materials["MarkA"].node_tree
            act = nt.animation_data.action
            for fc in [c for c in act.fcurves if c.data_path == 'nodes["lvl"].outputs[0].default_value']:
                act.fcurves.remove(fc)
            nt.nodes["lvl"].outputs[0].default_value = 0.8
        sc.frame_set(f)
        sc.render.filepath = f"{OUT}/f{f}_{name}.png"; sc.render.image_settings.file_format = "PNG"
        bpy.ops.render.render(write_still=True)
        print("DIAG", f, name)
