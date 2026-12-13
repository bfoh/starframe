"""Identity check renders for MICAF ident 01 (Blender 3.6, Cycles CPU, headless).

    nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python id_check.py -- --out identity

Renders RGBA silhouette masks at 1600x900 (below the 1920/1080 gate) through the ray-aligned 50 mm lock-up camera:
  lock_onepiece   one-piece M + type        (what the final frame must be)
  lock_pieces     three pieces + type       (the pieces must make the same M: SEAM-ALPHA)
  mark_pieces     three pieces only         (SIL on the mark)
  type_only       twelve letters            (SIL on the type)
  neg_lens24      one-piece + type, 24 mm at the distance that frames the plane the same: a WRONG lens for the
                  ray alignment, kept as the negative control (its side walls must show; PLAN step 0.4)
plus one colour still of the lock-up (960x540, Standard view, cuts as display white) and the identity .blend.
Masks use a white emission override, so alpha is pure geometry.
"""
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bpy  # noqa: E402

import micaf_scene as MS  # noqa: E402
from starframe import bl  # noqa: E402


def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    (out / "masks").mkdir(parents=True, exist_ok=True)
    bl.reset(fps=24, frame_start=1, frame_end=1)
    ids = MS.build_identity()
    cam = MS.lockup_camera()
    sc = bpy.context.scene
    log = {"scene": MS.summary(), "renders": {}}

    # ---- masks ----
    settings = bl.set_stage("lookdev", res=(1600, 900), samples=16)
    MS.standard_view(sc)
    sc.render.film_transparent = True
    sc.render.image_settings.color_mode = "RGBA"
    sc.cycles.use_denoising = False
    white = MS.emit_material("MaskWhite", "#FFFFFF", 1.0)
    bpy.context.view_layer.material_override = white
    log["settings_masks"] = settings
    groups = {"one": [ids["one"]], "pieces": ids["pieces"], "type": ids["type"], "cuts": ids["cuts"]}

    def show(*keys):
        for k, objs in groups.items():
            for o in objs:
                o.hide_render = k not in keys

    def render(name):
        bl.guard_resolution(sc)
        sc.render.filepath = str(out / "masks" / f"{name}.png")
        t = time.time()
        bpy.ops.render.render(write_still=True)
        log["renders"][name] = round(time.time() - t, 2)
        print("SF_RENDER", name, log["renders"][name], flush=True)

    show("one", "type")
    render("lock_onepiece")
    show("pieces", "type")
    render("lock_pieces")
    show("pieces")
    render("mark_pieces")
    show("type")
    render("type_only")
    # negative control: same framing of the logo plane, wrong lens for the ray alignment
    cam.data.lens = 24.0
    cam.location.y = -MS.F_PLANE * 24.0 / MS.SENSOR
    show("one", "type")
    render("neg_lens24")
    cam.data.lens = MS.LENS
    cam.location.y = -MS.D

    # ---- colour still for the Director (the lock-up as the plan intends it to end) ----
    bpy.context.view_layer.material_override = None
    settings_c = bl.set_stage("lookdev", res=(960, 540), samples=32)
    MS.standard_view(sc)
    sc.render.film_transparent = False
    sc.render.image_settings.color_mode = "RGB"
    log["settings_colour"] = settings_c
    brand = MS.brand_material()
    for o in [ids["one"]] + ids["pieces"]:
        o.data.materials.clear()
        o.data.materials.append(brand)
    for o in ids["micaf"]:
        o.data.materials.append(MS.emit_material("TypeMICAF_" + o.name, MS.MICAF_C))
    for o in ids["studios"]:
        o.data.materials.append(MS.emit_material("TypeSTUDIOS_" + o.name, MS.STUDIOS_C))
    for o in ids["cuts"]:
        o.data.materials.append(MS.emit_material("Cut_" + o.name, MS.CUT_LOCK))
    show("one", "type", "cuts")
    sc.render.filepath = str(out / "lockup_colour_960.png")
    t = time.time()
    bl.guard_resolution(sc)
    bpy.ops.render.render(write_still=True)
    log["renders"]["lockup_colour_960"] = round(time.time() - t, 2)
    show("one", "pieces", "type", "cuts")
    for o in ids["pieces"]:
        o.hide_render = True
    bl.save(str(out / "micaf_identity.blend"))
    log["objects"] = {k: [o.name for o in v] for k, v in groups.items()}
    log["blender"] = bpy.app.version_string
    (out / "identity_log.json").write_text(json.dumps(log, indent=1, default=str))
    print("SF_DONE", out)


main()
