"""H03 keyframes (Director's H02 revision order, 22 Nov 2026): ONE physical world, three cameras.

    blender36 -b --factory-startup --python-exit-code 1 --python world_v3.py -- \
        --comp A|B|C --out DIR [--look lit|id] [--res 1280x720] [--samples N] [--blend PATH] [--opt key=value ...]

The world is identical for A, B and C: letters, floor, haze, sky and every light sit at the same world positions
with the same power. Only the camera changes (plus exposure, recorded per frame). Any per-frame light override
must be passed as --opt and is written to plan.json, so the lighting diagram can show it.

World (v3):
  letters  exact C2 master (word_3d.json, read in place) unless --opt geom=smooth (the A3 proposal file,
           hero/geometry/C2_smooth_v1, P and S only; transformed with the MASTER's scale and centring)
  floor    one infinite dark stone surface (no grid): diffuse with large, faint tonal variation + a capped gloss layer
  haze     one homogeneous low haze layer everywhere: the far floor and the sky converge to the same navy, so the
           horizon dissolves physically (no cove, no wall, no seam)
  sky      navy-black gradient
  lights   Key (champagne-white softbox, front-right, high), Top (long glint strip over the word), Rim_red (left,
           level with the letters, just behind the front plane), Rim_champ (right, same), Glow (large steel-navy
           source far behind the word, lighting the haze: the depth behind the hero), Fill (very soft, cool, left)
Lens: 28 mm for all three cameras (continuity: no zoom between keyframes).
"""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import hero_scene as HS  # noqa: E402  (adds the STARFRAME paths, imports bl / P1 / P2)
from hero_scene import H, RED, WHITE, WORD, WORD_SHA, f, lin, noise_rough, vec  # noqa: E402

import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
from starframe import bl  # noqa: E402

P1, P2 = HS.P1, HS.P2
GEOM_DIR = HERE.parents[1] / "geometry"
SMOOTH = GEOM_DIR / "C2_smooth_v1" / "word_3d_smooth_proposal.json"   # v1: INVALID (bevel inset crossings, S bays filled)
CHAMPAGNE = (0.886, 0.757, 0.522)        # champagne-gold bevel (the Director: "elegant champagne-gold bevels")
NAVY_HZ = (0.050, 0.075, 0.150)          # sky at the horizon (sRGB)
NAVY_ZN = (0.006, 0.009, 0.022)          # sky at the zenith (sRGB)


# ------------------------------------------------------------------ geometry
def load_word(o):
    data = P1.load_letters(str(WORD), H)
    if o.get("geom", "master") != "smooth":
        return data, {"geometry": "C2 master", "path": str(WORD), "sha256": WORD_SHA}
    # transform the proposal's P and S with the MASTER's scale and centring (load_letters derives them from the
    # outlines themselves, and a smoothed outline must not move or rescale the word)
    import numpy as np
    raw = json.load(open(WORD))
    G = [np.array(g["polys"][0]) for g in raw["glyphs"]]
    base = float(np.median([g[:, 1].min() for g in G]))
    top = float(np.median([g[:, 1].max() for g in G]))
    s = H / (top - base)
    xc = 0.5 * (min(g[:, 0].min() for g in G) + max(g[:, 0].max() for g in G))
    smooth_path = GEOM_DIR / o.get("smooth_set", "C2_smooth_v1") / "word_3d_smooth_proposal.json"
    sm = json.load(open(smooth_path))
    for gi in (2, 3):                                  # P, S
        data["glyphs"][gi] = dict(data["glyphs"][gi], polys=[[[(x - xc) * s, (y - base) * s] for x, y in p]
                                                              for p in sm["glyphs"][gi]["polys"]])
    return data, {"geometry": "C2 with P/S smoothing PROPOSAL (A3)", "path": str(smooth_path)}


# ------------------------------------------------------------------ materials
def capped_metal(name, base, refl, rough, tint=(1.0, 1.0, 1.0)):
    """Dark metal whose reflection is capped (Mix = refl over a dark diffuse, Glossy without Fresnel): seen edge-on,
    a Principled metal mirrors the bright navy haze at grazing Fresnel and the sidewalls turn the background's
    brightness (H03 C v1: sides 0.27 vs background 0.23, no separation)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    dif.inputs["Color"].default_value = (*base, 1)
    glo = nt.nodes.new("ShaderNodeBsdfGlossy")
    glo.inputs["Color"].default_value = (*tint, 1)
    glo.inputs["Roughness"].default_value = rough
    mix = nt.nodes.new("ShaderNodeMixShader")
    mix.inputs["Fac"].default_value = refl
    nt.links.new(dif.outputs[0], mix.inputs[1])
    nt.links.new(glo.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m


def letter_materials(o):
    front = bl.principled("Front_ivory", base=lin(vec(o, "front_col", WHITE)), roughness=0.32,
                          **{"Specular": f(o, "front_spec", 0.40), "Clearcoat": f(o, "cc", 0.0),
                             "Clearcoat Roughness": f(o, "cc_rough", 0.22)})
    noise_rough(front, 0.28, 0.36, 0.35)
    bevel = bl.principled("Bevel_champagne", base=lin(vec(o, "champ", CHAMPAGNE)), metallic=1.0)
    noise_rough(bevel, f(o, "gold_r0", 0.17), f(o, "gold_r1", 0.27), 1.5)
    if f(o, "side_refl", 0.0) > 0:
        side = capped_metal("Side_dark_metal", lin(vec(o, "side_col", (0.10, 0.11, 0.14))), f(o, "side_refl", 0.2),
                            f(o, "side_rough", 0.30), lin((0.80, 0.84, 0.95)))
        back = capped_metal("Back_dark_metal", lin(vec(o, "side_col", (0.10, 0.11, 0.14))), f(o, "side_refl", 0.2),
                            0.45, lin((0.80, 0.84, 0.95)))
        return front, side, back, bevel
    side = bl.principled("Side_dark_metal", base=lin(vec(o, "side_base", (0.085, 0.09, 0.115))),
                         metallic=f(o, "side_metal", 0.9))
    noise_rough(side, f(o, "side_r0", 0.28), f(o, "side_r1", 0.40), 0.9)
    back = bl.principled("Back_dark_metal", base=lin((0.07, 0.075, 0.095)), metallic=0.7, roughness=0.45)
    return front, side, back, bevel


def stone_floor(base, refl, gloss_rough, graze=0.0, c0=0.03):
    """One dark stone surface, no grid: diffuse with faint large-scale tonal drift (40 m and 3 m noise) plus a
    capped gloss layer (Mix = refl), so grazing Fresnel cannot turn it into a mirror (lesson, 22 Nov 2026)."""
    m = bpy.data.materials.new("Stone_floor")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 0.025
    n1.inputs["Detail"].default_value = 3.0
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 0.35
    n2.inputs["Detail"].default_value = 6.0
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    tone = nt.nodes.new("ShaderNodeMapRange")
    tone.inputs["From Min"].default_value, tone.inputs["From Max"].default_value = 0.1, 0.5
    tone.inputs["To Min"].default_value, tone.inputs["To Max"].default_value = 0.8, 1.15
    col = nt.nodes.new("ShaderNodeMixRGB")
    col.blend_type = "MULTIPLY"
    col.inputs["Fac"].default_value = 1.0
    col.inputs["Color1"].default_value = (*base, 1)
    comb = nt.nodes.new("ShaderNodeCombineRGB")
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    glo = nt.nodes.new("ShaderNodeBsdfGlossy")
    glo.inputs["Color"].default_value = (1, 1, 1, 1)
    rr = nt.nodes.new("ShaderNodeMapRange")
    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = gloss_rough * 0.8, gloss_rough * 1.25
    mix = nt.nodes.new("ShaderNodeMixShader")
    mix.inputs["Fac"].default_value = refl
    if graze > 0:
        # H04: real polished stone reflects more at grazing incidence. Boost the gloss share ONLY for |N.I| < c0
        # (from 0 at c0 to +graze at 0): a 0.5 m camera (B) sees the far floor mirror the lit air at the horizon
        # (soft horizon), while a 5 m camera (C) sees its floor in front of the word at |N.I| > c0 (unchanged).
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        dt = nt.nodes.new("ShaderNodeVectorMath")
        dt.operation = "DOT_PRODUCT"
        ab = nt.nodes.new("ShaderNodeMath")
        ab.operation = "ABSOLUTE"
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = c0, 0.0
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = refl, min(1.0, refl + graze)
        nt.links.new(geo.outputs["Normal"], dt.inputs[0])
        nt.links.new(geo.outputs["Incoming"], dt.inputs[1])
        nt.links.new(dt.outputs["Value"], ab.inputs[0])
        nt.links.new(ab.outputs[0], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
    nt.links.new(n1.outputs["Fac"], mul.inputs[0])
    nt.links.new(n2.outputs["Fac"], mul.inputs[1])
    nt.links.new(mul.outputs[0], tone.inputs["Value"])
    for ch in ("R", "G", "B"):
        nt.links.new(tone.outputs["Result"], comb.inputs[ch])
    nt.links.new(comb.outputs[0], col.inputs["Color2"])
    nt.links.new(col.outputs["Color"], dif.inputs["Color"])
    nt.links.new(n2.outputs["Fac"], rr.inputs["Value"])
    nt.links.new(rr.outputs["Result"], glo.inputs["Roughness"])
    nt.links.new(dif.outputs[0], mix.inputs[1])
    nt.links.new(glo.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m


# ------------------------------------------------------------------ world
def card(name, loc, target, size, size_y, color, strength, max_len=44.0):
    """Reflection card: an emissive panel seen ONLY by glossy rays (no camera, no diffuse, no shadow, not sampled as a
    light). It draws a glint of exactly known radiance on the bevels without lighting the floor or appearing in
    frame: the local control of the gold highlights (Director A1/C4, H03)."""
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    for v in bm.verts:
        v.co.x *= size
        v.co.y *= size_y
    ob = bl.mesh_obj(name, bm)
    ob.location = loc
    d = Vector(target) - Vector(loc)
    ob.rotation_euler = d.to_track_quat("Z", "Y").to_euler()     # +Z normal faces the target
    # emits only to rays shorter than max_len, transparent beyond: the letters' bevels are 26-40 m from their card,
    # every floor point in frame is >= 46 m away, so the floor gloss never shows a card (probe w15: it did)
    m = bpy.data.materials.new(name + "_em")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*color, 1)
    em.inputs["Strength"].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    lp = nt.nodes.new("ShaderNodeLightPath")
    lt = nt.nodes.new("ShaderNodeMath")
    lt.operation = "LESS_THAN"
    lt.inputs[1].default_value = max_len
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Ray Length"], lt.inputs[0])
    nt.links.new(lt.outputs[0], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    if hasattr(m, "cycles") and hasattr(m.cycles, "emission_sampling"):
        m.cycles.emission_sampling = "NONE"
    bl.assign(ob, m)
    for k in ("visible_camera", "visible_diffuse", "visible_transmission", "visible_volume_scatter", "visible_shadow"):
        setattr(ob, k, False)
    ob.visible_glossy = True
    return ob


def grad_card(name, loc, target, w, h, color, strength, g0, g1, max_len):
    """H04 L2: a BROAD reflection source with a vertical gradient (emission x smoothstep from g0 at its lower edge to g1
    at its upper edge), seen only by glossy rays (card()): long soft gradients in the dark metal, never in frame."""
    ob = card(name, loc, target, w, h, color, strength, max_len=max_len)
    nt = ob.active_material.node_tree
    em = next(n for n in nt.nodes if n.type == "EMISSION")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = -0.5 * h, 0.5 * h
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = g0 * strength, g1 * strength
    nt.links.new(tc.outputs["Object"], sp.inputs[0])
    nt.links.new(sp.outputs["Y"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], em.inputs["Strength"])
    return ob


def soft_haze(o, hb):
    """Haze_outer: a bounded box (+-X m, top `haze_top1`) of heterogeneous scatter, ramped by smoothsteps in world
    space: behind the word from y0 over `haze_back_ramp`, beyond |x| = ring_x over `ring_ramp`, in front beyond
    y = -ring_front over `ring_ramp`; faded out between `haze_top0` and `haze_top1` m. Beyond ~600 m its optical depth
    is saturated (0.006/m), so its far faces are never seen."""
    X = f(o, "haze_outer", 900.0)
    y0, rb = f(o, "haze_back_y", 20.0), f(o, "haze_back_ramp", 25.0)
    R, Rf, rr = f(o, "ring_x", 95.0), f(o, "ring_front", 130.0), f(o, "ring_ramp", 90.0)
    t0, t1 = f(o, "haze_top0", 30.0), f(o, "haze_top1", 90.0)
    box = bl.box("Haze_outer", size=(2 * X, 2 * X, t1 + 0.5), location=(0.0, 0.0, t1 / 2 - 0.25))
    m = bpy.data.materials.new("Haze_outer")
    m.use_nodes = True
    m.cycles.homogeneous_volume = False
    m.cycles.volume_step_rate = f(o, "haze_step_rate", 0.05)    # Cycles: step = 0.1 * mean box size * rate (~6 m)
    nt = m.node_tree
    nt.nodes.clear()
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])

    def math(op, a, b=None):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                nt.links.new(v, n.inputs[i])
        return n.outputs[0]

    def ramp(v, lo, hi, out_lo=0.0, out_hi=1.0):
        n = nt.nodes.new("ShaderNodeMapRange")
        n.interpolation_type = "SMOOTHSTEP"
        n.clamp = True
        nt.links.new(v, n.inputs["Value"])
        n.inputs["From Min"].default_value, n.inputs["From Max"].default_value = lo, hi
        n.inputs["To Min"].default_value, n.inputs["To Max"].default_value = out_lo, out_hi
        return n.outputs[0]

    x, y, z = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    behind = ramp(y, y0, y0 + rb)
    sides = ramp(math("ABSOLUTE", x), R, R + rr)
    front = ramp(math("MULTIPLY", y, -1.0), Rf, Rf + rr)
    t = math("MAXIMUM", math("MAXIMUM", behind, sides), front)
    top = ramp(z, t0, t1, 1.0, 0.0)
    dens = math("MULTIPLY", math("MULTIPLY", t, top), hb)
    v = nt.nodes.new("ShaderNodeVolumeScatter")
    v.inputs["Anisotropy"].default_value = 0.35
    v.inputs["Color"].default_value = (*lin(vec(o, "haze_col", (0.80, 0.86, 1.0))), 1)
    nt.links.new(dens, v.inputs["Density"])
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(v.outputs[0], out.inputs["Volume"])
    bl.assign(box, m)
    return box


def build_world(o, word):
    x0, x1 = word["x0"], word["x1"]
    floor = bl.plane("Floor", size=f(o, "floor_size", 8000.0))   # H04: floor_size 1700 ends inside the haze box (+-900 m)
    bl.assign(floor, stone_floor(lin(vec(o, "floor_col", (0.040, 0.043, 0.055))), f(o, "refl", 0.05), f(o, "floor_gloss_r", 0.30),
                                 f(o, "floor_graze", 0.0), f(o, "floor_graze_c0", 0.03)))
    haze = HS.haze_box(f(o, "haze", 0.0016), size=(8000.0, 8000.0, f(o, "haze_h", 90.0)), anisotropy=0.35,
                       color=lin(vec(o, "haze_col", (0.80, 0.86, 1.0))))
    # denser haze BEHIND the word (from 10 m behind the letters' backs): the floor behind the word dissolves into lit
    # atmosphere within a few pixels instead of meeting the far air at an edge, and the Glow inside it gives the
    # hero its depth. Bounded box, homogeneous (cheap); its top fades with elevation because the path through it does
    hb = f(o, "haze_back", 0.006)
    if hb > 0 and f(o, "haze_soft", 0.0) > 0:
        # ONE outer atmosphere with a smooth density field instead of Haze_back + the ring boxes. The hard box faces
        # creased the image along their edges (H03 C v2: two diagonal lines in each upper corner = the ring's top inner
        # edge, local gradient 0.031 vs 0.004; the chord through a homogeneous box grows linearly from 0 at its edge).
        # density = haze_back * max(behind, sides, front ramps) * top fade, every ramp a smoothstep
        soft_haze(o, hb)
    elif hb > 0:
        y0, hh = f(o, "haze_back_y", 20.0), f(o, "haze_back_h", 60.0)
        col = lin(vec(o, "haze_col", (0.80, 0.86, 1.0)))
        back = HS.haze_box(hb, size=(8000.0, 4000.0, hh), anisotropy=0.35, color=col)
        back.name = "Haze_back"
        back.location = (0.0, y0 + 2000.0, hh / 2 - 0.5)
        if f(o, "haze_ring", 1.0) > 0:
            # the same denser air on the other sides too, beyond a clear zone around the sculpture (|x| < R, and
            # y > -Rf in front): the world dissolves into lit navy haze in every direction, so B's view along the
            # word ends in atmosphere (depth), not in an empty black floor (H03 probes w9/w10)
            R, Rf = f(o, "ring_x", 95.0), f(o, "ring_front", 130.0)
            for nm, sz, loc in (("Haze_left", (4000.0, 8000.0, hh), (-R - 2000.0, 0.0)),
                                ("Haze_right", (4000.0, 8000.0, hh), (R + 2000.0, 0.0)),
                                ("Haze_front", (2 * R, 4000.0, hh), (0.0, -Rf - 2000.0))):
                bx = HS.haze_box(hb, size=sz, anisotropy=0.35, color=col)
                bx.name = nm
                bx.location = (loc[0], loc[1], hh / 2 - 0.5)
    fd = f(o, "fog", 0.0)
    if fd > 0:
        # low ground mist behind the word only (from just behind the letters' backs): the far floor fades into the
        # same lit air as the sky, so no dark band / horizon line forms at the letters' feet (H03 C v1 measured one)
        fh, fy = f(o, "fog_h", 8.0), f(o, "fog_y0", 14.0)
        g = HS.haze_box(fd, size=(8000.0, 4000.0, fh), anisotropy=0.35, color=lin(vec(o, "haze_col", (0.80, 0.86, 1.0))))
        g.name = "Haze_ground"
        g.location = (0.0, fy + 2000.0, fh / 2 - 0.5)
    bl.world(color=lin(NAVY_HZ), strength=f(o, "sky", 1.0), horizon=lin(vec(o, "sky_hz", NAVY_HZ)),
             zenith=lin(vec(o, "sky_zn", NAVY_ZN)))
    L = {}
    L["Key"] = bl.area_light("Key", 2.6e5 * f(o, "key", 1.0), vec(o, "key_loc", (45.0, -50.0, 60.0)),
                             target=vec(o, "key_tgt", (0.0, 0.0, 9.0)), size=f(o, "key_size", 30.0),
                             size_y=f(o, "key_size_y", 16.0), color=(1.0, 0.95, 0.88))
    L["Top"] = bl.area_light("Top", 1.4e5 * f(o, "top", 1.0), (0.0, f(o, "top_y", -1.0), f(o, "top_z", 46.0)),
                             target=(0.0, f(o, "top_y", -1.0), 0.0), size=x1 - x0 + 20.0, size_y=f(o, "top_w", 6.0),
                             color=(1.0, 0.96, 0.90))
    sp = f(o, "rim_spread", 40.0)
    ry = f(o, "rim_y", 1.0)
    L["Rim_red"] = bl.area_light("Rim_red", 2.0e5 * f(o, "rim_red", 0.7), (x0 - f(o, "rim_dx", 45.0), ry, f(o, "rim_z", 10.0)), target=(0.0, ry, f(o, "rim_tz", 10.0)),
                                 size=3.0, size_y=24.0, color=lin(RED), spread_deg=sp)
    L["Rim_champ"] = bl.area_light("Rim_champ", 2.0e5 * f(o, "rim_champ", 1.0), (x1 + f(o, "rim_dx", 45.0), ry, f(o, "rim_z", 10.0)), target=(0.0, ry, f(o, "rim_tz", 10.0)),
                                   size=3.0, size_y=24.0, color=lin(CHAMPAGNE), spread_deg=sp)
    L["Glow"] = bl.area_light("Glow", 4.0e6 * f(o, "glow", 1.0), vec(o, "glow_loc", (0.0, 170.0, 22.0)),
                              target=vec(o, "glow_tgt", (0.0, 0.0, 30.0)), size=f(o, "glow_size", 160.0), size_y=50.0,
                              color=lin(vec(o, "glow_col", (0.55, 0.66, 0.95))))
    gs = f(o, "glow_side", 0.0)
    if gs > 0:
        # distant light all round the horizon (left and right of the clear zone): it only reaches the air near it, so
        # every view that looks past the sculpture ends in luminous navy atmosphere; never inside any frame
        rx, ry_, rz = vec(o, "glow_side_loc", (260.0, -30.0, 25.0))
        for nm, sx in (("Glow_L", -1.0), ("Glow_R", 1.0)):
            L[nm] = bl.area_light(nm, 4.0e6 * f(o, "glow", 1.0) * gs, (sx * rx, ry_, rz), target=(0.0, 0.0, 30.0),
                                  size=f(o, "glow_size", 160.0), size_y=50.0,
                                  color=lin(vec(o, "glow_col", (0.55, 0.66, 0.95))))
    if f(o, "cards", 1.0) > 0:
        w = x1 - x0 + 20.0
        card("Card_top", (0.0, f(o, "top_y", -1.0), f(o, "card_top_z", 46.0)), (0.0, f(o, "top_y", -1.0), 0.0), w,
             f(o, "card_top_w", 8.0), lin(vec(o, "card_top_col", (1.0, 0.97, 0.92))), f(o, "card_top", 3.0))
        card("Card_red", vec(o, "card_red_loc", (x0 - 20.0, 20.0, 48.0)), vec(o, "card_red_tgt", (x0 + 4.0, 0.0, 20.0)),
             f(o, "card_red_w", 22.0), f(o, "card_red_h", 22.0), lin(RED), f(o, "card_red", 4.0))
        card("Card_champ", vec(o, "card_champ_loc", (x1 + 20.0, 20.0, 48.0)),
             vec(o, "card_champ_tgt", (x1 - 4.0, 0.0, 20.0)), f(o, "card_red_w", 22.0), f(o, "card_red_h", 22.0),
             lin(CHAMPAGNE), f(o, "card_champ", 3.0))
    for k in ("rc1", "rc2", "rc3"):
        if f(o, k, 0.0) > 0:
            g0, g1 = vec(o, k + "_g", (1.0, 1.0))
            grad_card("Refl_" + k, vec(o, k + "_loc", (150.0, 120.0, 40.0)), vec(o, k + "_tgt", (0.0, 0.0, 10.0)),
                      f(o, k + "_w", 160.0), f(o, k + "_h", 60.0), lin(vec(o, k + "_col", (0.92, 0.94, 1.0))),
                      f(o, k, 1.0), g0, g1, f(o, k + "_len", 1.0e5))
    if f(o, "glow_glossy", 1.0) <= 0:
        # the Glow sources exist to light the air: unseen by glossy rays they no longer mirror in the dark sidewalls
        # (H03 C v1: sidewalls 0.27, as bright as the background) or in the floor
        for nm, li in L.items():
            if nm.startswith("Glow"):
                li.visible_glossy = False
    if f(o, "top_glossy", 0.0) <= 0:
        L["Top"].visible_glossy = False          # the Top light only lights the tops; its glint comes from Card_top
    if f(o, "rake", 0.0) > 0:
        # H04 L1: one large directional RAKING key (diffuse only by default: rake_glossy=0, so it neither mirrors in
        # the floor nor burns the gold; the bevel glints stay Card_top's job)
        L["Rake"] = bl.area_light("Rake", 2.6e5 * f(o, "rake", 1.0), vec(o, "rake_loc", (122.0, -45.0, 88.0)),
                                  target=vec(o, "rake_tgt", (0.0, 0.0, 10.0)), size=f(o, "rake_size", 40.0),
                                  size_y=f(o, "rake_size_y", 25.0), color=lin(vec(o, "rake_col", (1.0, 0.95, 0.86))),
                                  spread_deg=f(o, "rake_spread", 180.0))
        if f(o, "rake_glossy", 0.0) <= 0:
            L["Rake"].visible_glossy = False
    L["Fill"] = bl.area_light("Fill", 1.2e5 * f(o, "fill", 1.0), vec(o, "fill_loc", (-70.0, -55.0, 35.0)),
                              target=(0.0, 0.0, 8.0), size=60.0, size_y=30.0, color=(0.85, 0.90, 1.0), spread_deg=70.0)
    return floor, haze, L


# ------------------------------------------------------------------ cameras
def cam_C(o, word):
    """Frontal hero: pitch 0 + lens shift (fronts parallel to the sensor = exact proportions). As C v3 unless opts."""
    cx = 0.5 * (word["x0"] + word["x1"])
    lens = f(o, "lens", 28.0)
    hfov = 2 * math.atan(36.0 / (2 * lens))
    dist = (word["x1"] - word["x0"]) / f(o, "width", 0.80) / 2 / math.tan(hfov / 2)
    cz = f(o, "cam_z", 1.5)
    vfov_half = math.atan(36.0 / (2 * lens) * 9 / 16)
    t = (H / 2 - cz) / dist / math.tan(vfov_half)
    shift_y = (t - (2 * f(o, "mid", 0.56) - 1)) * (9 / 16) / 2
    cam = HS.camera("Cam", (cx, -dist, cz), lens=lens, shift=(0.0, shift_y), rot=(90.0, 0.0, 0.0))
    return cam, {"distance_m": dist, "shift_y": shift_y, "pitch_deg": 0.0}


def cam_look(o, default_loc, default_tgt, default_fstop=None):
    loc, tgt = vec(o, "cam", default_loc), vec(o, "tgt", default_tgt)
    cam = bl.add_camera("Cam", lens=f(o, "lens", 28.0), location=loc, target=tgt)
    cam.data.clip_start, cam.data.clip_end = 0.05, 9000
    fs = f(o, "fstop", default_fstop or 0)
    if fs > 0:
        cam.data.dof.use_dof = True
        cam.data.dof.focus_distance = f(o, "focus", (Vector(tgt) - Vector(loc)).length)
        cam.data.dof.aperture_fstop = fs
    if "roll" in o:
        bpy.context.view_layer.update()
        cam.rotation_euler.rotate_axis("Z", math.radians(f(o, "roll", 0)))
    return cam, {"target": list(tgt)}


def describe(ob):
    mw = ob.matrix_world
    d = {"name": ob.name, "type": ob.type, "location": list(mw.translation),
         "direction": list((mw.to_3x3() @ Vector((0, 0, -1))).normalized())}
    if ob.type == "LIGHT":
        li = ob.data
        d.update(energy=li.energy, color=list(li.color), light_type=li.type)
        if li.type == "AREA":
            d.update(size=li.size, size_y=li.size_y, spread_deg=math.degrees(li.spread))
    if ob.type == "CAMERA":
        c = ob.data
        d.update(lens=c.lens, sensor=c.sensor_width, shift=[c.shift_x, c.shift_y],
                 fstop=c.dof.aperture_fstop if c.dof.use_dof else None,
                 focus=c.dof.focus_distance if c.dof.use_dof else None)
    return d


def main():
    a = HS.parse()
    o = a.opt
    os.makedirs(a.out, exist_ok=True)
    sc = bl.reset(fps=24, frame_start=1, frame_end=1)
    data, geom = load_word(o)
    letters = P2.build_letters(data, H, 0.5, 0.03, mode="plan")
    bpy.context.view_layer.update()
    xs = [(L.matrix_world @ Vector(c)).x for L in letters for c in L.bound_box]
    word = {"x0": min(xs), "x1": max(xs)}
    if a.look == "id":
        HS.id_materials(letters, 1.05 * 0.03 * H + 0.02)
    else:
        HS.assign_letters(letters, letter_materials(o))
    floor, haze, lights = build_world(o, word)
    if a.comp == "C":
        cam, info = cam_C(o, word)
    elif a.comp == "B":
        cam, info = cam_look(o, (52.0, -6.0, 1.2), (-17.0, 6.0, 15.0))
    else:
        cam, info = cam_look(o, (12.0, -2.2, 3.5), (15.5, 0.6, 11.0), default_fstop=2.8)
    sc.camera = cam
    for ob in bpy.data.objects:
        if ob.type == "LIGHT":
            ob.visible_camera = False
            # the haze is lit only by the sky and the far Glow (art direction): the near softboxes, strips and fill
            # light the letters and the floor but do not scatter in the air (probe w2: they veiled the whole frame)
            if not ob.name.startswith("Glow") and o.get("haze_lights", "glow") == "glow":
                ob.visible_volume_scatter = False
    settings = bl.set_stage("lookdev", sc, res=a.res, samples=a.samples)
    sc.view_settings.view_transform = "Filmic"
    sc.view_settings.look = o.get("look", "Medium High Contrast")
    sc.view_settings.exposure = f(o, "exposure", 0.0)
    if a.look == "id":
        for ob in bpy.data.objects:
            if ob.type == "LIGHT":
                ob.hide_render = True
        haze.hide_render = True
        for ob in bpy.data.objects:
            if ob.name.startswith("Card_"):
                ob.hide_render = True
        for nm in ("Haze_back", "Haze_left", "Haze_right", "Haze_front", "Haze_ground", "Haze_outer"):
            if nm in bpy.data.objects:
                bpy.data.objects[nm].hide_render = True
        bl.assign(floor, bl.emission("ID_set", (0, 0, 128 / 255.0), 1.0))
        bl.world(color=(0, 0, 0), strength=0.0)
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        sc.view_settings.exposure = 0.0
        sc.render.use_motion_blur = False
        sc.cycles.use_denoising = False
        sc.cycles.filter_width = 1.0
        sc.cycles.samples = a.samples or 16
        cam.data.dof.use_dof = False
    bpy.context.view_layer.update()
    plan = {"world": "H03 shared world v3", "comp": a.comp, "look": a.look, "res": list(a.res),
            "word_x_m": [word["x0"], word["x1"]], "geometry": geom, "opts": o, "camera": dict(describe(cam), **info),
            "lights": [describe(ob) for ob in bpy.data.objects if ob.type == "LIGHT"],
            "haze": {"density": f(o, "haze", 0.0016), "height_m": f(o, "haze_h", 90.0)},
            "exposure": sc.view_settings.exposure, "settings": settings}
    with open(os.path.join(a.out, "plan.json"), "w") as fh:
        json.dump(plan, fh, indent=1, default=str)
    if a.blend:
        bl.save(a.blend)
    bl.render_frames(a.out, frames=[1], scene=sc, prefix=a.comp + "_")


if __name__ == "__main__":
    main()
