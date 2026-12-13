"""Occlusion test: does the window's rim / matte hide part of the far M at f86? Renders f86 three ways."""
import sys
import bpy
a = sys.argv[sys.argv.index("--") + 1:]
blend, out, frame = a[0], a[1], int(a[2])
bpy.ops.wm.open_mainfile(filepath=blend)
sc = bpy.context.scene
sc.frame_set(frame)
sc.render.image_settings.file_format = "PNG"


def hide(names):
    for o in bpy.data.objects:
        if any(o.name.startswith(n) for n in names):
            o.animation_data_clear()
            o.hide_render = True


for tag, names in (("asis", []), ("norim", ["Rim"]), ("noface", ["Rim", "Matte", "Open_"]),
                   ("onlyfar", ["Rim", "Matte", "Open_", "Sheet_", "Tube"])):
    hide(names)
    sc.render.filepath = f"{out}/f{frame}_{tag}.png"
    bpy.ops.render.render(write_still=True)
    print("SF_OCCL", tag, flush=True)
