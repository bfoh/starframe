"""V26 (v07) tint test, part 2: isolate the object that turns the exit hairline's edges green-cyan (part 1: the green
is there with the glare muted, so it is in the render, and hiding by hide_render failed because hide_render is
keyed). Here the keyed visibility is removed first. Camera B, f346, glare muted, variants:
  base, hair_only (every mesh hidden but HairU), no_hair, no_pieces (Bridge, pillars hidden), no_matte
    blender36 -b v06/blocking_a.blend --python tint_test2.py -- OUTDIR"""
import sys
import bpy
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
sc.camera = bpy.data.objects["CamB"]
gl = next(n for n in sc.node_tree.nodes if n.bl_idname == "CompositorNodeGlare")
gl.mute = True
sc.frame_set(346)
meshes = [o for o in bpy.data.objects if o.type == "MESH"]
state = {o.name: o.hide_render for o in meshes}           # as evaluated at f346
for o in meshes:                                          # drop keyed visibility, keep the f346 state
    ad = o.animation_data
    if ad and ad.action:
        for fc in [fc for fc in ad.action.fcurves if fc.data_path == "hide_render"]:
            ad.action.fcurves.remove(fc)
    o.hide_render = state[o.name]
print("VISIBLE_AT_346", sorted(n for n, h in state.items() if not h))
variants = {"base": set(), "hair_only": {o.name for o in meshes if o.name != "HairU"}, "no_hair": {"HairU"},
            "no_pieces": {"Bridge", "RedPillar", "OrangePillar"}, "no_matte": {"Matte"}}
for var, hide in variants.items():
    for o in meshes:
        o.hide_render = state[o.name] or (o.name in hide)
    sc.render.filepath = f"{out}/{var}_f0346.png"
    bpy.ops.render.render(write_still=True)
print("TINT_TEST2_DONE")
