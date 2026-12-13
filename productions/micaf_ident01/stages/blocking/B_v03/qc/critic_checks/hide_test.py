"""Render one frame of a blend as is and with named objects hidden (to find which object draws a feature)."""
import sys
import bpy
a = sys.argv[sys.argv.index("--") + 1:]
blend, out, frame, names = a[0], a[1], int(a[2]), a[3].split(",")
bpy.ops.wm.open_mainfile(filepath=blend)
sc = bpy.context.scene
sc.frame_set(frame)
sc.render.image_settings.file_format = "PNG"
for o in bpy.data.objects:
    if any(o.name.startswith(n) for n in names):
        o.animation_data_clear()
        o.hide_render = True
sc.render.filepath = f"{out}/f{frame}_no_{'_'.join(names)}.png"
bpy.ops.render.render(write_still=True)
print("SF_HIDETEST", frame, names, flush=True)
