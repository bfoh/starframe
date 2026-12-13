"""TIPSY Hybrid Pilot: three cinematic hero compositions (Director, 22 Nov 2026, "CREATE THREE CINEMATIC HERO
COMPOSITIONS"). Stills only: no animation, no Seedance.

    blender36 -b --factory-startup --python-exit-code 1 --python hero_scene.py -- \
        --comp A|B|C --out DIR [--look lit|id] [--res 1280x720] [--samples N] [--blend PATH] [--opt key=value ...]

A  The Impossible Surface   macro on the S: front, gold bevel and side wall as layered sweeping bands; word unreadable
B  The Monumental Discovery eye-height on a stone plaza at the foot of the letters, low backlight, long shadows, haze
C  The Hero Revelation      near-frontal wordmark, about 80 % of the frame width, on an infinity cove (no horizon line),
                            pitch 0 with lens shift so the fronts project as the exact wordmark

Geometry: the exact C2 PRESTIGE WIDE REFINED letters (word_3d.json, read in place), built exactly as H01
(P2.build_letters(data, 20, 0.5, 0.03, mode="plan")): cap height 20 m, depth 10 m, bevel 0.6 m, fronts on y = 0.
look=id: R = letter fronts (identity), G = other letter faces, B = set; no blur (for measurement only).
"""
import argparse
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(ROOT / "lib"))
for s in ("studio-identity-typography", "3d-modeling-materials", "cinematic-lighting-vfx", "cinematography"):
    sys.path.insert(0, str(ROOT / ".claude" / "skills" / s / "scripts"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_pilot001" / "scripts"))
sys.path.insert(0, str(ROOT / "productions" / "tipsy_proof02" / "scripts"))

import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
from starframe import bl  # noqa: E402
import proof01_scene as P1  # noqa: E402
import p02_scene as P2  # noqa: E402

WORD = ROOT / "productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json"
WORD_SHA = "aae8658bd320bd433cfa626d21bb33781cb1d7f7da19b3ca98498580a46b39f9"
H = 20.0
WHITE, RED, GOLD, NAVY = (0.969, 0.965, 0.949), (0.910, 0.133, 0.212), (0.906, 0.686, 0.333), (0.031, 0.055, 0.153)


def lin(c):
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)


def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("--comp", required=True, choices=["A", "B", "C"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--look", default="lit", choices=["lit", "id"])
    ap.add_argument("--res", default="1280x720")
    ap.add_argument("--samples", type=int, default=None)
    ap.add_argument("--blend", default=None)
    ap.add_argument("--opt", action="append", default=[])
    a = ap.parse_args(bl.args_after_dashes())
    a.opt = dict(kv.split("=", 1) for kv in a.opt)
    a.res = tuple(int(v) for v in a.res.lower().split("x"))
    return a


def f(o, k, d):
    return float(o.get(k, d))


def vec(o, k, d):
    return tuple(float(v) for v in o[k].split(",")) if k in o else d


# ------------------------------------------------------------------ materials
def noise_rough(m, lo, hi, scale):
    """Roughness varied by a fine noise (lo..hi): breaks the uniform 'plastic' sheen of a constant roughness."""
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 6.0
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = lo, hi
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])
    return m


def letter_materials(o):
    front = noise_rough(bl.principled("Front_white", base=lin(WHITE), roughness=0.34, **{"Specular": 0.35}), 0.30, 0.40, 0.35)
    side = noise_rough(bl.principled("Side_graphite", base=lin((0.12, 0.125, 0.15)), metallic=0.85), 0.24, 0.36, 0.9)
    bevel = noise_rough(bl.principled("Bevel_gold", base=lin(GOLD), metallic=1.0), 0.14, 0.24, 1.5)
    back = bl.principled("Back_graphite", base=lin((0.10, 0.10, 0.12)), metallic=0.6, roughness=0.45)
    return front, side, back, bevel


def assign_letters(letters, mats):
    front, side, back, bevel = mats
    for L in letters:
        me = L.data
        me.materials.clear()
        for m in (side, front, back, bevel):        # classify_faces slots: 0 side, 1 front, 2 back, 3 bevel
            me.materials.append(m)
        P2.classify_faces(L)


def id_materials(letters, front_zone):
    for i, L in enumerate(letters):
        # R only = flat front; R+G = bevel (still inside the identity silhouette: R > 0 = front + bevel, unchanged);
        # G only = sides / back. Bevels got their own code after the gold check ran on side walls (22 Nov 2026).
        v = 40 * (i + 1) / 255.0
        fr = bl.emission(f"ID_front_{i}", (v, 0, 0), 1.0)
        ot = bl.emission(f"ID_other_{i}", (0, v, 0), 1.0)
        bv = bl.emission(f"ID_bevel_{i}", (v, v, 0), 1.0)
        me = L.data
        me.materials.clear()
        me.materials.append(ot)
        me.materials.append(fr)
        me.materials.append(bv)
        rot = L.matrix_world.to_3x3()
        for p in me.polygons:
            n = (rot @ p.normal).normalized()
            c = L.matrix_world @ p.center
            if n.y < -0.1 and c.y < front_zone:
                p.material_index = 1 if n.y < -0.995 else 2
            else:
                p.material_index = 0


# ------------------------------------------------------------------ sets
def cove(name, y_curve, radius, top=260.0, width=900.0, y_start=-700.0, segs=28):
    """Infinity cove: a floor that bends up into a back wall with no edge, so no horizon line exists."""
    prof = [(y_start, 0.0), (y_curve, 0.0)]
    for k in range(1, segs + 1):
        a = (math.pi / 2) * k / segs
        prof.append((y_curve + radius * math.sin(a), radius * (1 - math.cos(a))))
    prof.append((y_curve + radius, top))
    bm = bmesh.new()
    rows = []
    for x in (-width / 2, width / 2):
        rows.append([bm.verts.new((x, y, z)) for y, z in prof])
    for i in range(len(prof) - 1):
        bm.faces.new((rows[0][i], rows[1][i], rows[1][i + 1], rows[0][i + 1]))
    o = bl.mesh_obj(name, bm)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def cove_material(floor_rough, wall_rough, floor_col, wall_col, spec=0.5, refl=None):
    """Floor bends into wall (by height z). With refl set, the floor is diffuse plus a CAPPED gloss layer (Mix fac =
    refl): from a 1.8-3 m camera a Principled floor is seen at grazing incidence, where Fresnel reflectance -> 1 for
    any Specular value, and it mirrored the lights as a white/pink/gold glow (probes p3-p7 C, 22 Nov 2026)."""
    if refl is None:
        m = bl.principled("Cove", base=floor_col, roughness=floor_rough, **{"Specular": spec})
        nt = m.node_tree
        bsdf = nt.nodes["Principled BSDF"]
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.0, 25.0
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = floor_rough, wall_rough
        mix = nt.nodes.new("ShaderNodeMixRGB")
        mix.inputs["Color1"].default_value = (*floor_col, 1)
        mix.inputs["Color2"].default_value = (*wall_col, 1)
        fac = nt.nodes.new("ShaderNodeMapRange")
        fac.inputs["From Min"].default_value, fac.inputs["From Max"].default_value = 0.0, 25.0
        nt.links.new(geo.outputs["Position"], sep.inputs[0])
        nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
        nt.links.new(sep.outputs["Z"], fac.inputs["Value"])
        nt.links.new(fac.outputs["Result"], mix.inputs["Fac"])
        nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])
        nt.links.new(mix.outputs["Color"], bsdf.inputs["Base Color"])
        return m
    m = bpy.data.materials.new("Cove")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    wallf = nt.nodes.new("ShaderNodeMapRange")                  # 0 on the floor, 1 up the wall
    wallf.inputs["From Min"].default_value, wallf.inputs["From Max"].default_value = 0.0, 25.0
    col = nt.nodes.new("ShaderNodeMixRGB")
    col.inputs["Color1"].default_value = (*floor_col, 1)
    col.inputs["Color2"].default_value = (*wall_col, 1)
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    glo = nt.nodes.new("ShaderNodeBsdfGlossy")
    glo.inputs["Roughness"].default_value = floor_rough
    glo.inputs["Color"].default_value = (1, 1, 1, 1)
    gfac = nt.nodes.new("ShaderNodeMapRange")                   # refl on the floor -> 0 on the wall
    gfac.inputs["From Min"].default_value, gfac.inputs["From Max"].default_value = 0.0, 25.0
    gfac.inputs["To Min"].default_value, gfac.inputs["To Max"].default_value = refl, 0.0
    mixs = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], wallf.inputs["Value"])
    nt.links.new(sep.outputs["Z"], gfac.inputs["Value"])
    nt.links.new(wallf.outputs["Result"], col.inputs["Fac"])
    nt.links.new(col.outputs["Color"], dif.inputs["Color"])
    nt.links.new(gfac.outputs["Result"], mixs.inputs["Fac"])
    nt.links.new(dif.outputs[0], mixs.inputs[1])
    nt.links.new(glo.outputs[0], mixs.inputs[2])
    nt.links.new(mixs.outputs[0], out.inputs["Surface"])
    return m


def plaza_material(slab=2.4):
    """Honed dark stone in 2.4 m slabs with fine joints: the scale ruler of comp B."""
    m = bl.principled("Plaza_stone", base=lin((0.10, 0.10, 0.11)), roughness=0.3)
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.0 / slab
    br.inputs["Mortar Size"].default_value = 0.012
    br.inputs["Mortar Smooth"].default_value = 0.2
    br.inputs["Brick Width"].default_value = 1.0
    br.inputs["Row Height"].default_value = 1.0
    br.offset = 0.0
    br.inputs["Color1"].default_value = (*lin((0.085, 0.085, 0.095)), 1)
    br.inputs["Color2"].default_value = (*lin((0.115, 0.112, 0.118)), 1)
    br.inputs["Mortar"].default_value = (*lin((0.025, 0.025, 0.03)), 1)
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.6
    nz.inputs["Detail"].default_value = 8.0
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = 0.18, 0.42
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.35
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(br.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])
    nt.links.new(br.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m


def haze_box(density, size=(900.0, 900.0, 140.0), anisotropy=0.55, color=(1, 1, 1), height=None):
    if height:
        size = (size[0], size[1], height)
    """Bounded haze (a closed box): a WORLD volume is infinite and absorbed the sun and sky completely (probe p1_B
    rendered black, 22 Nov 2026)."""
    o = bl.box("Haze", size=size, location=(0, 0, size[2] / 2 - 0.5))
    m = bpy.data.materials.new("Haze")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    v = nt.nodes.new("ShaderNodeVolumeScatter")
    v.inputs["Density"].default_value = density
    v.inputs["Anisotropy"].default_value = anisotropy
    v.inputs["Color"].default_value = (*color, 1)
    nt.links.new(v.outputs[0], out.inputs["Volume"])
    bl.assign(o, m)
    return o


def camera(name, loc, target=None, lens=50.0, shift=(0.0, 0.0), rot=None, dof=None):
    cam = bl.add_camera(name, lens=lens, location=loc, target=target or (loc[0], loc[1] + 10, loc[2]))
    if rot is not None:
        cam.rotation_mode = "XYZ"
        cam.rotation_euler = tuple(math.radians(v) for v in rot)
    cam.data.shift_x, cam.data.shift_y = shift
    cam.data.clip_start, cam.data.clip_end = 0.05, 5000
    if dof:
        cam.data.dof.use_dof = True
        cam.data.dof.focus_distance, cam.data.dof.aperture_fstop = dof
    return cam


# ------------------------------------------------------------------ compositions
def comp_C(letters, o, word):
    """Near-frontal hero: pitch 0 + lens shift keeps the fronts parallel to the sensor (exact proportions)."""
    x0, x1 = word["x0"], word["x1"]
    cx = 0.5 * (x0 + x1)
    lens = f(o, "lens", 50.0)
    width_frac = f(o, "width", 0.80)
    hfov = 2 * math.atan(36.0 / (2 * lens))
    dist = (word["x1"] - word["x0"] - 0) / width_frac / 2 / math.tan(hfov / 2)
    cz = f(o, "cam_z", 4.0)
    dx = f(o, "cam_dx", 0.0)            # lateral offset, recentred by shift_x: fronts stay parallel to the sensor
    loc = (cx + dx, -dist, cz)
    shift_x = -dx * lens / (36.0 * dist)
    # vertical shift so the word's mid-height (z = H/2) sits at frame height fraction 'mid' (0.5 = centre)
    vfov_half = math.atan(36.0 / (2 * lens) * 9 / 16)
    t = (H / 2 - cz) / dist / math.tan(vfov_half)            # where z = H/2 lands without shift, in half-heights
    mid = f(o, "mid", 0.52)
    shift_y = (t - (2 * mid - 1)) * (9 / 16) / 2             # shift is in units of the larger sensor dimension
    cam = camera("Cam", loc, lens=lens, shift=(shift_x, shift_y), rot=(90.0, 0.0, 0.0))
    yc, rad = f(o, "cove_y", 55.0), f(o, "cove_r", 45.0)
    c = cove("Cove", yc, rad)
    bl.assign(c, cove_material(f(o, "floor_rough", 0.16), 0.95, vec(o, "floor_col", lin((0.016, 0.019, 0.032))), lin((0.030, 0.034, 0.058)),
                               spec=f(o, "floor_spec", 0.5), refl=(f(o, "refl", 0.06) if f(o, "refl", 0.06) >= 0 else None)))
    bl.world(color=lin((0.004, 0.006, 0.014)), strength=1.0)
    k = f(o, "key", 1.0)
    # key: big soft box, front-right and high (the lesson: a front-LEFT key lit the I's left wall into a '1')
    bl.area_light("Key", 2.6e6 * k, vec(o, "key_loc", (55.0, -dist * 0.55, 70.0)), target=(cx, 0, H * 0.55),
                  size=f(o, "key_size", 60.0), size_y=f(o, "key_size_y", 30.0), color=(1.0, 0.96, 0.90))
    # fill: very soft from front-left, low, keeps the front gradient from falling into grey
    bl.area_light("Fill", 0.7e6 * k * f(o, "fill", 1.0), vec(o, "fill_loc", (cx - 70.0, -dist * 0.6, 45.0)), target=(cx, 0, H * 0.4),
                  size=80.0, size_y=30.0, color=(0.92, 0.95, 1.0), spread_deg=f(o, "fill_spread", 60.0))
    # rims: tall strips behind each end: red behind-left, gold behind-right, grazing the side walls and bevels
    # rims (rig v2, 22 Nov 2026): vertical strips level with the letters, outside the word. A side bevel (normal
    # +-x, -y) seen from a frontal camera mirrors what is level with it to the side, so these paint red on the
    # left-facing bevels and gold on the right-facing ones. Rig v1 (behind and above) lit the floor in front of the
    # word pink and gold: VERIFIED by switching the rims off (probes t_norim / p8_C).
    sp = f(o, "rim_spread", 40.0)
    # rim_y > 0 puts the strips just BEHIND the front plane (fronts at y = 0, normal -y): the fronts get no light from
    # them (no red/gold cast on the brand white), while the 45-degree bevels still mirror them (C v2 -> v3)
    ry = f(o, "rim_y", -2.0)
    bl.area_light("Rim_red", 2.0e5 * f(o, "rim", 1.0), (x0 - f(o, "rim_dx", 45.0), ry, 10.0), target=(cx, ry, 10.0),
                  size=3.0, size_y=24.0, color=lin(RED), spread_deg=sp)
    bl.area_light("Rim_gold", 2.0e5 * f(o, "rim", 1.0), (x1 + f(o, "rim_dx", 45.0), ry, 10.0), target=(cx, ry, 10.0),
                  size=3.0, size_y=24.0, color=lin(GOLD), spread_deg=sp)
    # top strip directly over the word: the top bevels (normal up-front) mirror what is straight above them, so it
    # draws a gold line along every letter top; it also lights the tops, giving the letters mass
    if f(o, "top", 1.0) > 0:
        ty = f(o, "top_y", -1.0)
        bl.area_light("Top", 4.0e5 * f(o, "top", 1.0), (cx, ty, f(o, "top_z", 46.0)), target=(cx, ty + f(o, "top_tilt", 0.0), 0.0),
                      size=x1 - x0 + 20.0, size_y=6.0, color=(1.0, 0.97, 0.93))
    # back pool on the cove wall: separates the silhouettes without any glow on the letters
    bl.area_light("Pool", 3.0e6 * f(o, "pool", 1.0), (cx, 20.0, 2.0), target=(cx, yc + rad, 30.0),
                  size=70.0, size_y=20.0, color=vec(o, "pool_col", lin((0.16, 0.24, 0.62))))
    return cam, {"lens_mm": lens, "camera": list(loc), "shift_x": shift_x, "shift_y": shift_y, "pitch_deg": 0.0, "yaw_deg": 0.0,
                 "distance_m": dist, "target_width_frac": width_frac}


def comp_A(letters, o, word):
    """Macro on the S: the camera sits just off the front plane and looks across the S's sweep."""
    S = [L for L in letters if L.name == "S"][0]
    sx = S.matrix_world.translation.x
    loc = vec(o, "cam", (sx + 9.0, -6.5, 15.5))
    tgt = vec(o, "tgt", (sx - 2.0, 1.5, 11.0))
    cam = bl.add_camera("Cam", lens=f(o, "lens", 65.0), location=loc, target=tgt)
    cam.data.clip_start, cam.data.clip_end = 0.05, 3000
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = f(o, "focus", (Vector(tgt) - Vector(loc)).length)
    cam.data.dof.aperture_fstop = f(o, "fstop", 2.8)
    if "roll" in o:
        cam.rotation_mode = "XYZ"
        bpy.context.view_layer.update()
        cam.rotation_euler.rotate_axis("Z", math.radians(f(o, "roll", 0)))
    floor = bl.plane("Floor", size=3000)
    bl.assign(floor, bl.principled("Floor_dark", base=lin((0.02, 0.022, 0.03)), roughness=0.3))
    bl.world(color=lin((0.006, 0.008, 0.02)), strength=1.0)
    # a long soft strip, high and to the right, laid along the S so its reflection runs down the gold bevel
    bl.area_light("Strip", 6.0e4 * f(o, "strip", 1.0), vec(o, "strip_loc", (sx + 14.0, -12.0, 26.0)), target=vec(o, "strip_tgt", (sx, 0, 12)),
                  size=f(o, "strip_w", 1.5), size_y=30.0, color=(1.0, 0.95, 0.88))
    bl.area_light("Key", 9.0e4 * f(o, "key", 1.0), vec(o, "key_loc", (sx + 30.0, -30.0, 30.0)), target=(sx, 0, 10),
                  size=20.0, size_y=10.0, color=(1.0, 0.96, 0.92))
    bl.area_light("Rim_red", 8.0e4 * f(o, "rim", 1.0), (sx - 25.0, 25.0, 12.0), target=(sx, -2, 10),
                  size=2.0, size_y=30.0, color=lin(RED))
    bl.area_light("Rim_gold", 5.0e4 * f(o, "rim", 1.0), (sx + 20.0, 28.0, 22.0), target=(sx, -2, 12),
                  size=2.0, size_y=20.0, color=lin(GOLD))
    return cam, {"lens_mm": cam.data.lens, "camera": list(loc), "target": list(tgt), "fstop": cam.data.dof.aperture_fstop}


def comp_B(letters, o, word):
    """Eye height on the plaza near the Y, looking back along the word into a low warm backlight and haze."""
    loc = vec(o, "cam", (word["x1"] + 6.0, -14.0, 1.7))
    tgt = vec(o, "tgt", (word["x0"] + 25.0, 6.0, 15.0))
    cam = bl.add_camera("Cam", lens=f(o, "lens", 20.0), location=loc, target=tgt)
    cam.data.clip_start, cam.data.clip_end = 0.05, 6000
    floor = bl.plane("Plaza", size=4000)
    bl.assign(floor, plaza_material(f(o, "slab", 2.4)))
    bl.world(color=lin(NAVY), strength=f(o, "sky", 1.0), horizon=vec(o, "horizon", lin((0.55, 0.30, 0.16))),
             zenith=vec(o, "zenith", lin((0.015, 0.03, 0.09))))
    sun = P1._sun("Sun", f(o, "sun", 5.0), f(o, "sun_az", 160.0), f(o, "sun_el", 9.0), (1.0, 0.72, 0.42), angle=0.8)
    P1._sun("Sky_fill", f(o, "fill", 0.25), -20.0, 50.0, (0.55, 0.65, 1.0), angle=20.0)
    if f(o, "haze", 0.0015) > 0:
        haze_box(f(o, "haze", 0.0015), color=(1.0, 0.93, 0.86), height=f(o, "haze_h", 140.0))
    return cam, {"lens_mm": cam.data.lens, "camera": list(loc), "target": list(tgt)}


def main():
    a = parse()
    o = a.opt
    os.makedirs(a.out, exist_ok=True)
    sc = bl.reset(fps=24, frame_start=1, frame_end=1)
    data = P1.load_letters(str(WORD), H)
    letters = P2.build_letters(data, H, 0.5, 0.03, mode="plan")
    bpy.context.view_layer.update()
    xs = []
    for L in letters:
        bb = [L.matrix_world @ Vector(c) for c in L.bound_box]
        xs += [v.x for v in bb]
    word = {"x0": min(xs), "x1": max(xs)}
    if a.look == "id":
        id_materials(letters, 1.05 * 0.03 * H + 0.02)
    else:
        assign_letters(letters, letter_materials(None))
    cam, info = {"A": comp_A, "B": comp_B, "C": comp_C}[a.comp](letters, o, word)
    sc.camera = cam
    for ob in bpy.data.objects:
        if ob.type == "LIGHT" and hasattr(ob, "visible_camera"):
            ob.visible_camera = False          # softboxes light the set; they are never seen as cards
    settings = bl.set_stage("lookdev", sc, res=a.res, samples=a.samples)
    sc.view_settings.view_transform = "Filmic"
    sc.view_settings.look = o.get("look", "Medium High Contrast")
    sc.view_settings.exposure = f(o, "exposure", 0.0)
    if a.look == "id":
        for ob in bpy.data.objects:
            if ob.type == "LIGHT":
                ob.hide_render = True
            elif ob.type == "MESH" and ob.name not in [L.name for L in letters]:
                bl.assign(ob, bl.emission("ID_set", (0, 0, 128 / 255.0), 1.0))
        bl.world(color=(0, 0, 0), strength=0.0)
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        sc.view_settings.exposure = 0.0
        sc.render.use_motion_blur = False
        sc.cycles.use_denoising = False
        sc.cycles.filter_width = 1.0
        sc.cycles.samples = a.samples or 16
        cam.data.dof.use_dof = False
    plan = {"comp": a.comp, "look": a.look, "res": list(a.res), "word_x_m": [word["x0"], word["x1"]],
            "identity_asset": {"path": str(WORD), "sha256": WORD_SHA, "status": "C2 upright proposal (D-P3-2 open)"},
            "camera": info, "opts": o, "settings": settings}
    with open(os.path.join(a.out, "plan.json"), "w") as fh:
        json.dump(plan, fh, indent=1, default=str)
    if a.blend:
        bl.save(a.blend)
    bl.render_frames(a.out, frames=[1], scene=sc, prefix=a.comp + "_")


if __name__ == "__main__":
    main()
