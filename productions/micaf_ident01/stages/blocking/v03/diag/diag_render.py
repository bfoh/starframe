import bpy, sys, os
BLEND=os.path.abspath("blocking_a.blend"); OUT=sys.argv[sys.argv.index("--")+1]
variants={"full":[], "noCut":["CutUpper","CutLower"], "noShred":["Shred"], "noMatte":["Matte"],
          "noPieces":["RedPillar","Bridge","OrangePillar","M_OnePiece"], "noBars":["Bar"], "onlyPieces":"ONLY"}
for f in (138,142):
    for name,pref in variants.items():
        bpy.ops.wm.open_mainfile(filepath=BLEND)
        sc=bpy.context.scene; sc.frame_set(f); sc.camera=bpy.data.objects["CamA"]
        for m in list(sc.timeline_markers): sc.timeline_markers.remove(m)
        assert sc.render.resolution_x==320 and sc.render.resolution_y==180 and sc.render.resolution_percentage==100
        if pref=="ONLY":
            kill=[o for o in bpy.data.objects if o.type=="MESH" and o.name.split(".")[0] not in ("RedPillar","Bridge","OrangePillar","M_OnePiece")]
        else:
            kill=[o for o in bpy.data.objects if any(o.name.startswith(p) for p in pref)]
        print("VARIANT",f,name,"removing",len(kill))
        for o in kill: bpy.data.objects.remove(o, do_unlink=True)
        sc.render.filepath=f"{OUT}/f{f}_{name}.png"; sc.render.image_settings.file_format="PNG"
        bpy.ops.render.render(write_still=True)
