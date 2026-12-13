"""Lighting and atmosphere rigs (Blender 3.6+, Cycles CPU).

metal_studio()   Metal shows what it reflects: large soft sources make broad
                 gradients, thin strip lights draw clean highlight lines along
                 bevels, a dark surround supplies contrast. Small point lights
                 only make specks (see demo_gold_lighting variant=point).
projector_beam() A visible beam needs something to scatter from. Confine the
                 participating medium to a cone mesh around the spot light
                 (cheap, controllable) instead of filling the world with fog
                 (slow, washes out the frame). Dust = noise in the density.
cloud_slab()     A volumetric cloud deck: Principled Volume in a box, density
                 shaped by 4D noise; coverage and evolution are animatable.
render_mask()    Alpha mask of chosen objects (film transparent, others
                 hidden), for light_qc and silhouette checks.
"""
import math
import os
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bmesh  # noqa: E402
import bpy  # noqa: E402

from starframe import bl  # noqa: E402


def metal_studio(target=(0, 0, 1), scale=1.0, warm=(1.0, 0.95, 0.88), cool=(0.85, 0.92, 1.0), power=1.0):
    t = target
    s = scale
    return [
        bl.area_light("Softbox", 350 * power * s * s, (t[0] - 2.2 * s, t[1] - 3.0 * s, t[2] + 1.6 * s), t,
                      size=2.5 * s, size_y=1.5 * s, color=warm),
        bl.area_light("StripL", 180 * power * s * s, (t[0] - 1.6 * s, t[1] - 0.6 * s, t[2] + 0.1 * s), t,
                      size=0.15 * s, size_y=3.0 * s, color=warm),
        bl.area_light("StripR", 180 * power * s * s, (t[0] + 1.7 * s, t[1] - 0.4 * s, t[2] + 0.2 * s), t,
                      size=0.15 * s, size_y=3.0 * s, color=cool),
        bl.area_light("Top", 120 * power * s * s, (t[0], t[1] - 0.8 * s, t[2] + 2.2 * s), t, size=1.5 * s),
    ]


def point_lights(target=(0, 0, 1), power=1.0):
    """The UNSUCCESSFUL rig, kept for comparison: tiny sources on metal."""
    out = []
    for name, loc in (("PtKey", (-2, -3, 2.6)), ("PtFill", (2.2, -2.5, 1.6)), ("PtRim", (0, 2, 2.4))):
        L = bpy.data.lights.new(name, "POINT")
        L.energy = 220 * power
        L.shadow_soft_size = 0.02
        o = bl.link(bpy.data.objects.new(name, L))
        o.location = (target[0] + loc[0], target[1] + loc[1], target[2] + loc[2] - 1)
        out.append(o)
    return out


def volume_material(name, density=0.05, color=(1, 1, 1), anisotropy=0.6, noise_scale=6.0, noise_amount=0.6,
                    w_seed=0.0):
    """Principled Volume whose density is modulated by 4D noise (dust/haze).
    Animate the noise W input to make the medium drift."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*color, 1)
    vol.inputs["Anisotropy"].default_value = anisotropy
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "4D"
    noise.inputs["Scale"].default_value = noise_scale
    noise.inputs["Detail"].default_value = 3.0
    noise.inputs["W"].default_value = w_seed
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.35
    mr.inputs["From Max"].default_value = 0.75
    mr.inputs["To Min"].default_value = density * (1 - noise_amount)
    mr.inputs["To Max"].default_value = density * (1 + noise_amount)
    nt.links.new(noise.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], vol.inputs["Density"])
    nt.links.new(vol.outputs[0], out.inputs["Volume"])
    return m, noise, mr


def cone_mesh(name, apex, target, angle_deg, length=None, segments=32):
    """Closed cone from apex toward target with the given full angle."""
    import mathutils
    apex = mathutils.Vector(apex)
    d = mathutils.Vector(target) - apex
    L = length or d.length * 1.1
    r = math.tan(math.radians(angle_deg) / 2) * L
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segments, radius1=r, radius2=0.0, depth=L)
    # create_cone is centred on origin along Z with the tip at +L/2: move tip to origin, open along -Z
    for v in bm.verts:
        v.co.z -= L / 2
    o = bl.mesh_obj(name, bm)
    o.location = apex
    q = d.to_track_quat("-Z", "Y")
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = q
    return o


def projector_beam(apex, target, angle_deg=14.0, energy=900.0, color=(1.0, 0.86, 0.62), density=0.08,
                   dust=0.6):
    """Spot light + scattering cone that exactly contains the spot's cone."""
    spot = bl.spot_light("ProjectorLamp", energy, apex, target, spot_deg=angle_deg, blend=0.15, radius=0.01,
                         color=color)
    cone = cone_mesh("BeamVolume", apex, target, angle_deg * 1.15)
    mat, noise, mr = volume_material("BeamDust", density=density, color=(1, 1, 1), anisotropy=0.65,
                                     noise_amount=dust)
    bl.assign(cone, mat)
    cone.visible_shadow = False
    return spot, cone, noise


def cloud_slab(name="CloudDeck", center=(0, 0, 140), size=(3000, 3000, 40), density=0.03, coverage=0.5,
               scale=0.004, color=(1, 1, 1), edge=0.08, taper=0.25):
    """Volumetric cloud deck: box + Principled Volume. coverage (0..1) moves
    the noise threshold: animate it for clouds that form / clear (keep
    From Max = From Min + edge). edge = softness of cloud boundaries: 0.18
    made a featureless veil from below (probe 20 Nov 2026), 0.08 gives
    readable bases and gaps. taper = how fast the threshold rises with
    height (domed tops). Noise Fac sits near 0.5 with a small spread, so
    coverage ~0.5 at the base is "half covered": with taper 0.45 and
    coverage 0.42 only a thin sparse base layer existed, visible along
    grazing paths from above but transparent from below (measured
    20 Nov 2026; volume step rate 4 -> 0.1 changed nothing)."""
    o = bl.box(name, size, center)
    m = bpy.data.materials.new(name + "Mat")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*color, 1)
    vol.inputs["Anisotropy"].default_value = 0.3
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "4D"
    noise.inputs["Scale"].default_value = 1.0
    noise.inputs["Detail"].default_value = 5.0
    noise.inputs["Roughness"].default_value = 0.55
    mapn = nt.nodes.new("ShaderNodeMapping")
    mapn.inputs["Scale"].default_value = (scale, scale, scale * 3)
    # Height shaping: the threshold RISES with height inside the slab
    # (density = noise - taper*h), so only the strongest noise survives near
    # the top -> billowing, broken tops. v1 multiplied a symmetric falloff,
    # which clipped every cloud at one height and read as a flat fog floor
    # from above (probe 20 Nov 2026). The bottom fades in over the lowest 15 %.
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    h_sub = nt.nodes.new("ShaderNodeMath")
    h_sub.operation = "MULTIPLY_ADD"          # noise + h * (-taper)
    h_sub.inputs[1].default_value = -taper
    base = nt.nodes.new("ShaderNodeMapRange")
    base.inputs["From Min"].default_value = 0.0
    base.inputs["From Max"].default_value = 0.15
    thr = nt.nodes.new("ShaderNodeMapRange")
    thr.name = "Coverage"
    thr.inputs["From Min"].default_value = 1.0 - coverage
    thr.inputs["From Max"].default_value = 1.0 - coverage + edge
    thr.inputs["To Max"].default_value = density
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    L = nt.links.new
    L(tc.outputs["Object"], mapn.inputs["Vector"])
    L(mapn.outputs[0], noise.inputs["Vector"])
    L(tc.outputs["Generated"], sep.inputs[0])          # Generated Z: 0 bottom .. 1 top of the box
    L(sep.outputs["Z"], h_sub.inputs[0])
    L(noise.outputs["Fac"], h_sub.inputs[2])
    # MULTIPLY_ADD computes in0*in1 + in2 = h*(-taper) + noise
    L(h_sub.outputs[0], thr.inputs["Value"])
    L(sep.outputs["Z"], base.inputs["Value"])
    L(thr.outputs["Result"], mul.inputs[0])
    L(base.outputs["Result"], mul.inputs[1])
    L(mul.outputs[0], vol.inputs["Density"])
    L(vol.outputs[0], out.inputs["Volume"])
    bl.assign(o, m)
    return o, noise, thr


def render_mask(names, path, samples=16):
    """Render an alpha mask of the named objects at the current resolution.
    The compositor is bypassed while the mask renders (a vignette, grain or
    bloom chain from title_comp would otherwise change the mask, and File
    Output branches would be overwritten by the mask render)."""
    sc = bpy.context.scene
    saved = {o.name: o.hide_render for o in sc.objects}
    eng, tr = sc.render.engine, sc.render.film_transparent
    use_comp = sc.render.use_compositing
    cm = sc.render.image_settings.color_mode
    smp = sc.cycles.samples if eng == "CYCLES" else None
    vl = bpy.context.view_layer
    ovr = vl.material_override
    try:
        for o in sc.objects:
            if o.type in ("MESH", "CURVE", "FONT", "VOLUME"):
                o.hide_render = o.name not in names
        sc.render.engine = "CYCLES"
        sc.cycles.samples = samples
        sc.render.film_transparent = True
        sc.render.use_compositing = False
        sc.render.image_settings.color_mode = "RGBA"
        vl.material_override = bpy.data.materials.get("SF_Clay") or bl.clay("SF_Clay")
        sc.render.filepath = path
        bl.guard_resolution(sc)
        bpy.ops.render.render(write_still=True)
    finally:
        for n, h in saved.items():
            sc.objects[n].hide_render = h
        sc.render.engine, sc.render.film_transparent = eng, tr
        sc.render.use_compositing = use_comp
        sc.render.image_settings.color_mode = cm
        if smp is not None:
            sc.cycles.samples = smp
        vl.material_override = ovr
    return path
