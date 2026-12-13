"""Look-development setups for gold titles (Blender 3.6 LTS, Cycles CPU).

brushed_gold()   Principled gold with anisotropy along a DEFINED tangent
                 (object-space vector -> world, so the brushing travels with
                 the object), fine directional bump (grooves) and long
                 low-contrast roughness streaks. edge_polish=True keeps the
                 bevels and side walls polished (machined faces, diamond-cut
                 edges), using the object-space normal as the mask.
polished_gold()  The comparison: the same gold, isotropic and low roughness.
bevel_ring()     Strip lights on a ring around the view axis, each strip
                 tangent to the ring. A rounded bevel whose outward normal
                 points toward a strip reflects it into the lens, so every
                 edge direction of a mark gets a highlight line. key_deg /
                 key_bias make one side brighter so the ring does not read as
                 a neon outline.
face_card()      Emissive gradient card BEHIND the camera: a flat polished
                 face reflects what is behind the lens, so without it the
                 faces mirror the dark world and read black.
face_glint()     One light placed by mirror geometry so a frontal face
                 reflects it at a chosen screen point (the brushed streak).
dark_studio()    Dark gradient world + a backdrop with a soft pool of light
                 behind the subject + optional dark glossy floor. Keeps the
                 surround dark but not crushed, so edges stay separable.
practical_beam() A visible lamp in frame (housing + emissive lens) that drives
                 a spot light and a volume cone (lighting_rigs.cone_mesh /
                 volume_material). Everything hangs off one pivot: aim it with
                 aim_pivot() and key it to move the beam.
title_light_rig() All four above in one call (the demonstrated setup).
generic_lockup() Generic test subject (star in a ring + a word in Blender's
                 built-in font). Never a client mark.

Every number here is a starting value measured on the demos (recipes:
references/brushed-gold.md, polished-bevel-reflections.md, dark-studio.md,
motivated-volumetric-light.md); the look itself is the Director's call.
"""
import math
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bpy  # noqa: E402
import mathutils  # noqa: E402

from starframe import bl  # noqa: E402

_HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))


def _node(nt, kind, loc=(0, 0), **inputs):
    n = nt.nodes.new(kind)
    n.location = loc
    for k, v in inputs.items():
        n.inputs[k].default_value = v
    return n


# ------------------------------------------------------------ materials

def polished_gold(name="PolishedGold", roughness=0.12, tint=1.0, distribution="MULTI_GGX"):
    """bl.gold() (measured base colour) at polished roughness, isotropic."""
    m = bl.gold(name, roughness=roughness, tint=tint)
    m.node_tree.nodes["Principled BSDF"].distribution = distribution
    return m


def brushed_gold(name="BrushedGold", roughness=0.25, anisotropy=0.75, brush_axis="X", line_density=900.0,
                 bump_strength=0.05, streak_density=40.0, streak_amount=0.12, tint=1.0, edge_polish=True,
                 edge_roughness=0.12, face_normal_axis="Z", distribution="MULTI_GGX"):
    """Brushed gold for Blender 3.6 Cycles.

    brush_axis       object-space axis the grooves run along ("X" or "Y").
    Tangent          Cycles stretches the highlight ALONG the tangent
                     (Blender 3.6 manual, Principled BSDF: Anisotropic). Real
                     brushing spreads reflections ACROSS the grooves, so the
                     tangent is the in-face axis perpendicular to brush_axis,
                     plus 0.35 along the face normal axis so side walls (whose
                     normal is that in-face axis) still get a valid,
                     non-parallel tangent.
    line_density     grooves per metre (noise frequency across the grooves).
    streak_density   frequency of the long roughness streaks (per metre).
    streak_amount    roughness varies by +-streak_amount * roughness.
    edge_polish      faces whose object-space normal is within ~15 deg of
                     face_normal_axis are brushed; bevels and side walls fall
                     back to edge_roughness with no anisotropy.
    distribution     MULTI_GGX: multiscatter keeps rough metal from darkening
                     (anisotropy works with GGX and Multiscatter GGX in Cycles).
    """
    if brush_axis not in ("X", "Y") or face_normal_axis not in ("X", "Y", "Z"):
        raise ValueError("brush_axis must be X or Y; face_normal_axis X, Y or Z")
    m = bl.gold(name, roughness=roughness, tint=tint)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.distribution = distribution
    L = nt.links.new
    axes = {"X": 0, "Y": 1, "Z": 2}
    ib, inrm = axes[brush_axis], axes[face_normal_axis]
    across = [i for i in range(3) if i not in (ib, inrm)][0]
    tan = [0.0, 0.0, 0.0]
    tan[across] = 1.0
    tan[inrm] = 0.35
    tc = _node(nt, "ShaderNodeTexCoord", (-1400, 0))
    comb = _node(nt, "ShaderNodeCombineXYZ", (-900, -500), X=tan[0], Y=tan[1], Z=tan[2])
    vt = _node(nt, "ShaderNodeVectorTransform", (-700, -500))
    vt.vector_type, vt.convert_from, vt.convert_to = "VECTOR", "OBJECT", "WORLD"
    L(comb.outputs[0], vt.inputs[0])
    L(vt.outputs[0], p.inputs["Tangent"])
    # grooves: noise stretched along the brush axis -> bump
    sc = [line_density] * 3
    sc[ib] = 1.5
    m1 = _node(nt, "ShaderNodeMapping", (-1200, 300))
    m1.inputs["Scale"].default_value = sc
    n1 = _node(nt, "ShaderNodeTexNoise", (-1000, 300), Scale=1.0, Detail=2.0, Roughness=0.5)
    bump = _node(nt, "ShaderNodeBump", (-500, 300), Strength=bump_strength, Distance=0.0005)
    L(tc.outputs["Object"], m1.inputs["Vector"])
    L(m1.outputs[0], n1.inputs["Vector"])
    L(n1.outputs["Fac"], bump.inputs["Height"])
    L(bump.outputs[0], p.inputs["Normal"])
    # streaks: long low-frequency roughness variation along the brush axis
    sc2 = [streak_density] * 3
    sc2[ib] = 0.4
    m2 = _node(nt, "ShaderNodeMapping", (-1200, 0))
    m2.inputs["Scale"].default_value = sc2
    n2 = _node(nt, "ShaderNodeTexNoise", (-1000, 0), Scale=1.0, Detail=1.0)
    rr = _node(nt, "ShaderNodeMapRange", (-700, 0))
    rr.inputs["From Min"].default_value = 0.3
    rr.inputs["From Max"].default_value = 0.7
    rr.inputs["To Min"].default_value = roughness * (1 - streak_amount)
    rr.inputs["To Max"].default_value = roughness * (1 + streak_amount)
    L(tc.outputs["Object"], m2.inputs["Vector"])
    L(m2.outputs[0], n2.inputs["Vector"])
    L(n2.outputs["Fac"], rr.inputs["Value"])
    rough_out, aniso_out = rr.outputs["Result"], None
    if edge_polish:
        # face factor: 1 on brushed faces (|N_obj . axis| > 0.97), 0 on bevels/sides
        sep = _node(nt, "ShaderNodeSeparateXYZ", (-1200, -250))
        L(tc.outputs["Normal"], sep.inputs[0])
        ab = _node(nt, "ShaderNodeMath", (-1000, -250))
        ab.operation = "ABSOLUTE"
        L(sep.outputs[face_normal_axis], ab.inputs[0])
        face = _node(nt, "ShaderNodeMapRange", (-800, -250))
        face.interpolation_type = "SMOOTHSTEP"
        face.inputs["From Min"].default_value = 0.93
        face.inputs["From Max"].default_value = 0.985
        L(ab.outputs[0], face.inputs["Value"])
        # roughness = edge_roughness on bevels/sides -> streaked roughness on faces
        mixr = _node(nt, "ShaderNodeMapRange", (-450, 0))
        mixr.inputs["To Min"].default_value = edge_roughness
        L(face.outputs["Result"], mixr.inputs["Value"])
        L(rr.outputs["Result"], mixr.inputs["To Max"])
        rough_out = mixr.outputs["Result"]
        an = _node(nt, "ShaderNodeMath", (-450, -250))
        an.operation = "MULTIPLY"
        an.inputs[1].default_value = anisotropy
        L(face.outputs["Result"], an.inputs[0])
        aniso_out = an.outputs[0]
        bs = _node(nt, "ShaderNodeMath", (-700, 500))
        bs.operation = "MULTIPLY"
        bs.inputs[1].default_value = bump_strength
        L(face.outputs["Result"], bs.inputs[0])
        L(bs.outputs[0], bump.inputs["Strength"])
    L(rough_out, p.inputs["Roughness"])
    if aniso_out is not None:
        L(aniso_out, p.inputs["Anisotropic"])
    else:
        p.inputs["Anisotropic"].default_value = anisotropy
    m["sf_look"] = "brushed_gold"
    return m


# -------------------------------------------------------------- frames

def _basis(target, camera_loc):
    """a: unit vector target->camera; u: screen right; v: screen up."""
    t = mathutils.Vector(target)
    a = (mathutils.Vector(camera_loc) - t).normalized()
    up = mathutils.Vector((0, 0, 1))
    if abs(a.dot(up)) > 0.98:
        up = mathutils.Vector((0, 1, 0))
    u = up.cross(a).normalized()
    v = a.cross(u).normalized()
    return t, a, u, v


def _orient(obj, x_axis, z_axis):
    z = z_axis.normalized()
    x = (x_axis - z * x_axis.dot(z)).normalized()
    y = z.cross(x)
    M = mathutils.Matrix((x, y, z)).transposed()
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = M.to_quaternion()


def bevel_ring(target, camera_loc, subject_size=1.0, n=10, radius_k=1.3, depth_k=0.0, power=120.0,
               key_deg=120.0, key_bias=0.6, strip_fill=0.55, width_k=0.05, color=(1.0, 0.96, 0.9),
               spread_deg=120.0, phase_deg=0.0, reflection_only=True):
    """Strip lights on a ring of radius radius_k*subject_size around the
    target->camera axis, depth_k*subject_size toward the camera (negative =
    behind the subject's face). Each strip is tangent to the ring and faces
    the target. A strip at angle alpha from the view axis is mirrored by the
    part of a bevel tilted alpha/2 from the face (depth 0 -> alpha 90 deg ->
    the 45 deg middle of a rounded bevel).

    power      W per strip at the key side (watts scale with subject_size^2).
    key_deg    screen angle of the brightest strip (0 = right, 90 = top).
    key_bias   0 = all strips equal (neon outline), 1 = opposite side dark.
    Strips are hidden from the camera (visible_camera=False) and still seen in
    reflections. reflection_only=True also hides them from diffuse rays
    (visible_diffuse=False): they draw lines in the metal without lighting
    the backdrop or floor (the CG version of flagging a strip)."""
    t, a, u, v = _basis(target, camera_loc)
    s = subject_size
    R = radius_k * s
    length = 2 * math.pi * R / n * strip_fill
    out = []
    for k in range(n):
        phi = math.radians(phase_deg) + 2 * math.pi * k / n
        d = u * math.cos(phi) + v * math.sin(phi)
        tang = -u * math.sin(phi) + v * math.cos(phi)
        pos = t + d * R + a * (depth_k * s)
        w = (1 - key_bias) + key_bias * (0.5 + 0.5 * math.cos(phi - math.radians(key_deg)))
        o = bl.area_light(f"BevelStrip{k:02d}", power * w * s * s, tuple(pos), tuple(t), size=length,
                          size_y=width_k * s, color=color, spread_deg=spread_deg)
        _orient(o, tang, pos - t)
        o.visible_camera = False
        if reflection_only:
            o.visible_diffuse = False
        out.append(o)
    return out


def keyable_input(node, name="Strength"):
    """(socket, full_value) to key in order to scale `node.inputs[name]`.
    A socket that is LINKED ignores its default_value, so keying it does nothing:
    face_card's emission Strength comes from a Map Range, and on the HOME MADE emblem
    (20 Nov 2026) a 'rise from black' keyed on it left the card at full strength (the
    back read p99.9 luma 0.27 at f1; hiding the card: 0.004). For a linked input a
    Math MULTIPLY is inserted after the link and its factor (1.0) is returned."""
    sock = node.inputs[name]
    if not sock.is_linked:
        return sock, sock.default_value
    nt = node.id_data
    src = sock.links[0].from_socket
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = 1.0
    nt.links.new(src, mul.inputs[0])
    nt.links.new(mul.outputs[0], sock)
    return mul.inputs[1], 1.0


def face_card(target, camera_loc, subject_size=1.0, strength=0.4, color=(1.0, 0.95, 0.86), behind_k=1.5,
              width_k=5.0, height_k=4.0, bright_side="left", dark_at=0.25, bright_at=0.9, reflection_only=True,
              name="FaceCard"):
    """Emissive gradient card behind the camera. A frontal polished face
    mirrors what is behind the lens: with this card it shows graded gold
    instead of a black mirror of the world.

    bright_side  left/right/top/bottom: where the card is brightest. Use a
                 gradient ACROSS the brushing tangent: brushed anisotropy
                 smears reflections along the tangent (vertical for
                 horizontal grooves), which erases a gradient running the
                 same way (observed 20 Nov 2026: a top-bright card gave a
                 flat face on horizontally brushed gold).
    dark_at/bright_at  card fraction (0..1 from the dark side) where the
                 smoothstep ramp starts/ends.
    strength     emission at the bright end (scene-linear).
    reflection_only  visible_diffuse=False: lights the metal through
                 reflections only, never spills on the backdrop/floor."""
    t, a, u, v = _basis(target, camera_loc)
    s = subject_size
    pos = mathutils.Vector(camera_loc) + a * (behind_k * s)
    o = bl.plane(name, 1.0, tuple(pos))
    o.scale = (width_k * s, height_k * s, 1)
    _orient(o, -u, -a)           # normal (+Z) faces the subject; local +Y = screen up
    m = bpy.data.materials.new(name + "Mat")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    outn = _node(nt, "ShaderNodeOutputMaterial", (400, 0))
    em = _node(nt, "ShaderNodeEmission", (200, 0), Color=(*color, 1))
    tc = _node(nt, "ShaderNodeTexCoord", (-600, 0))
    sep = _node(nt, "ShaderNodeSeparateXYZ", (-400, 0))
    mr = _node(nt, "ShaderNodeMapRange", (-200, 0))
    mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs["To Max"].default_value = strength
    # local +X = -u (screen left), +Y = screen up, so Generated X = 1 at the
    # left end and Y = 1 at the top. A frontal mirror shows the card's left
    # half on the face's left half (rays reflect back past the camera).
    axis = "X" if bright_side in ("left", "right") else "Y"
    flip = bright_side in ("right", "bottom")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    src = sep.outputs[axis]
    if flip:
        inv = _node(nt, "ShaderNodeMath", (-300, -150))
        inv.operation = "SUBTRACT"
        inv.inputs[0].default_value = 1.0
        nt.links.new(src, inv.inputs[1])
        src = inv.outputs[0]
    mr.inputs["From Min"].default_value = dark_at
    mr.inputs["From Max"].default_value = bright_at
    nt.links.new(src, mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], em.inputs["Strength"])
    nt.links.new(em.outputs[0], outn.inputs["Surface"])
    bl.assign(o, m)
    o.visible_camera = False
    o.visible_shadow = False
    if reflection_only:
        o.visible_diffuse = False
    return o


def face_glint(target, camera_loc, subject_size=1.0, at=(-0.22, 0.18), distance_k=3.0, size_k=0.3, power=10.0,
               color=(1.0, 0.97, 0.92), reflection_only=True, name="FaceGlint"):
    """A light placed by mirror geometry: a flat face through `target` that
    faces the camera reflects it at screen offset `at` (units of
    subject_size, u = right, v = up). On brushed gold the anisotropy smears
    it ACROSS the grooves into the characteristic streak; on polished gold
    it is a soft highlight of size ~size_k. power in W x subject_size^2."""
    t, a, u, v = _basis(target, camera_loc)
    s = subject_size
    P = t + u * (at[0] * s) + v * (at[1] * s)
    d = (P - mathutils.Vector(camera_loc)).normalized()
    r = d - 2 * d.dot(a) * a                      # mirror about the face normal (= a)
    pos = P + r * (distance_k * s)
    o = bl.area_light(name, power * s * s, tuple(pos), tuple(P), size=size_k * s, color=color)
    o.visible_camera = False
    if reflection_only:
        o.visible_diffuse = False
    return o


def dark_studio(target, camera_loc, subject_size=1.0, horizon=(0.012, 0.011, 0.010), zenith=(0.003, 0.003, 0.004),
                backdrop=True, backdrop_k=2.5, base=0.03, pool_strength=0.06, pool_radius_k=1.4,
                pool_color=(1.0, 0.9, 0.78), pool_offset=(0.0, 0.0), floor_z=None, floor_base=0.02,
                floor_roughness=0.3, fov_deg=40.0):
    """Dark studio that keeps edges separable.

    World: horizon/zenith gradient (linear values; the faces reflect it).
    Backdrop: plane backdrop_k*subject_size behind the target, facing the
      camera, sized to fill a fov_deg view, diffuse `base` grey plus an
      emissive pool (spherical falloff, radius pool_radius_k*subject_size,
      centre offset in screen units of subject_size) of strength
      pool_strength: a stand-in for a background light (noise-free, cheap).
    Floor: optional dark glossy plane at floor_z.
    Returns dict(world, backdrop, floor)."""
    w = bl.world(horizon=horizon, zenith=zenith, strength=1.0)
    t, a, u, v = _basis(target, camera_loc)
    s = subject_size
    out = {"world": w, "backdrop": None, "floor": None}
    if backdrop:
        dist = (mathutils.Vector(camera_loc) - t).length + backdrop_k * s
        span = 2.6 * dist * math.tan(math.radians(fov_deg) / 2)
        pos = t - a * (backdrop_k * s)
        o = bl.plane("Backdrop", 1.0, tuple(pos))
        o.scale = (span, span, 1)
        _orient(o, u, a)
        m = bl.principled("BackdropMat", base=(base, base, base), roughness=0.9, Specular=0.0)
        nt = m.node_tree
        p = nt.nodes["Principled BSDF"]
        tc = _node(nt, "ShaderNodeTexCoord", (-900, 0))
        mp = _node(nt, "ShaderNodeMapping", (-700, 0))
        r = pool_radius_k * s
        # object coords of the plane span -0.5..0.5 (scaled by `span` in the object)
        mp.inputs["Location"].default_value = (-pool_offset[0] * s / r, -pool_offset[1] * s / r, 0)
        mp.inputs["Scale"].default_value = (span / r, span / r, 1)
        gr = _node(nt, "ShaderNodeTexGradient", (-500, 0))
        gr.gradient_type = "SPHERICAL"
        ramp = _node(nt, "ShaderNodeMapRange", (-300, 0))
        ramp.interpolation_type = "SMOOTHSTEP"
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        nt.links.new(mp.outputs[0], gr.inputs["Vector"])
        nt.links.new(gr.outputs["Fac"], ramp.inputs["Value"])
        bl._bsdf_input(p, "Emission").default_value = (*pool_color, 1)
        nt.links.new(ramp.outputs["Result"], p.inputs["Emission Strength"])
        ramp.inputs["To Max"].default_value = pool_strength
        bl.assign(o, m)
        out["backdrop"] = o
    if floor_z is not None:
        f = bl.plane("Floor", 60, (t.x, t.y, floor_z))
        bl.assign(f, bl.principled("FloorMat", base=(floor_base,) * 3, roughness=floor_roughness))
        out["floor"] = f
    return out


def title_light_rig(target, camera_loc, subject_size=1.0, ring_power=120.0, ring_n=10, ring_radius_k=1.3,
                    key_deg=120.0, key_bias=0.6, card_strength=0.4, card_side="left", glint_power=10.0,
                    glint_at=(-0.22, 0.18), studio=True, floor_z=None, pool_strength=0.06, **studio_kw):
    """One call for a gold title in a dark studio (the demonstrated setup of
    demo_gold_looks / demo_title_bloom): dark_studio + bevel_ring +
    face_card + face_glint. subject_size = the subject's largest extent in
    metres; the ring uses min(subject_size, 1.6) with radius_k so a wide
    word-mark does not push the strips far away. Returns dict of objects."""
    ring_size = min(subject_size, 1.6)
    out = {"studio": dark_studio(target, camera_loc, subject_size, floor_z=floor_z, pool_strength=pool_strength,
                                 **studio_kw) if studio else None}
    out["ring"] = bevel_ring(target, camera_loc, ring_size, n=ring_n, power=ring_power, key_deg=key_deg,
                             key_bias=key_bias, radius_k=ring_radius_k)
    out["card"] = face_card(target, camera_loc, subject_size, strength=card_strength, bright_side=card_side)
    out["glint"] = face_glint(target, camera_loc, ring_size, at=glint_at, power=glint_power)
    return out


# --------------------------------------------------------- practical beam

def aim_pivot(pivot, target):
    """Point the pivot's -Z (beam axis) at target (world-up roll)."""
    bpy.context.view_layer.update()
    return bl.look_at(pivot, target)


def practical_beam(apex, target, angle_deg=16.0, energy=1500.0, color=(1.0, 0.85, 0.62), density=0.12, dust=0.6,
                   lens_strength=25.0, housing_radius=0.11, housing_len=0.32, length=None, falloff_end=1.0,
                   falloff_dist=None, name="Practical"):
    """A visible lamp driving a volumetric beam.

    apex           lens centre (world). The housing extends behind it.
    target         where the beam lands (sets the aim and the cone length).
    lens_strength  emission of the lens disc (scene-linear): the visible
                   source in frame that motivates the beam; it is the hottest
                   pixel, so it is what bloom should catch.
    energy/density as lighting_rigs.projector_beam (spot W; volume density).
    The cone is cone_mesh at angle_deg*1.15 (the light's soft edge, not the
    mesh, bounds the beam). Returns dict(pivot, spot, cone, noise, lens,
    housing). Animate the pivot (aim_pivot + keyframes) to move the beam.
    length         volume length (m). Make it reach the surface the beam lands
                   on (backdrop/floor): a cone that ends in mid-air shows a
                   blunt end (observed 20 Nov 2026).
    falloff_end    density multiplier at falloff_dist from the lens (smoothstep
                   from 1 at the lens; constant beyond). < 1 = haze thickest
                   at the source, thin at the subject, so the subject is not
                   veiled (frame 37 of demo_practical_beam v2 measured
                   GLOW-HALO 0.62 / EDGE-CONTRAST 0.056 with uniform haze).
    falloff_dist   default: the apex-target distance."""
    import lighting_rigs as LR
    apex_v, tgt_v = mathutils.Vector(apex), mathutils.Vector(target)
    L = length or (tgt_v - apex_v).length * 1.15
    pivot = bl.add_empty(name + "Pivot", tuple(apex_v), display="SINGLE_ARROW", size=0.3)
    aim_pivot(pivot, target)
    parts = []
    housing = bl.cylinder(name + "Housing", radius=housing_radius, depth=housing_len,
                          location=(0, 0, housing_len / 2 + 0.002), segments=24)
    bl.assign(housing, bl.principled(name + "HousingMat", base=(0.04, 0.04, 0.045), metallic=0.7, roughness=0.35))
    lens = bl.cylinder(name + "Lens", radius=housing_radius * 0.82, depth=0.006, location=(0, 0, 0.0), segments=24)
    bl.assign(lens, bl.emission(name + "LensMat", color, lens_strength))
    lens.visible_shadow = False
    spot = bl.spot_light(name + "Spot", energy, (0, 0, -0.03), (0, 0, -1), spot_deg=angle_deg, blend=0.2,
                         radius=housing_radius * 0.5, color=color)
    cone = LR.cone_mesh(name + "Beam", (0, 0, -0.01), (0, 0, -L), angle_deg * 1.15, length=L)
    mat, noise, mr = LR.volume_material(name + "Dust", density=density, color=(1, 1, 1), anisotropy=0.6,
                                        noise_amount=dust)
    if falloff_end != 1.0:
        # density x smoothstep(1 -> falloff_end) over the distance from the
        # lens; the cone's local -Z is the beam axis (object coordinates)
        nt = mat.node_tree
        vol = next(n for n in nt.nodes if n.type == "PRINCIPLED_VOLUME")
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        fall = nt.nodes.new("ShaderNodeMapRange")
        fall.interpolation_type = "SMOOTHSTEP"
        fall.inputs["From Min"].default_value = 0.0
        fall.inputs["From Max"].default_value = -(falloff_dist or (tgt_v - apex_v).length)
        fall.inputs["To Min"].default_value = 1.0
        fall.inputs["To Max"].default_value = falloff_end
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        nt.links.new(tc.outputs["Object"], sep.inputs[0])
        nt.links.new(sep.outputs["Z"], fall.inputs["Value"])
        nt.links.new(mr.outputs["Result"], mul.inputs[0])
        nt.links.new(fall.outputs["Result"], mul.inputs[1])
        nt.links.new(mul.outputs[0], vol.inputs["Density"])
    bl.assign(cone, mat)
    cone.visible_shadow = False
    for o in (housing, lens, spot, cone):
        o.parent = pivot
        o.matrix_parent_inverse = mathutils.Matrix.Identity(4)
        parts.append(o)
    bpy.context.view_layer.update()
    return {"pivot": pivot, "spot": spot, "cone": cone, "noise": noise, "lens": lens, "housing": housing}


# ------------------------------------------------------- generic subject

def generic_lockup(mat_mark, mat_word=None, word="STARFRAME", location=(0, 0, 1.2), mark_only=False,
                   bevel_frac=0.025, word_size=0.52):
    """Generic test lock-up (same layout as studio-identity-typography's
    make_test_logo.py): a bevelled star in a ring at the left, a word in
    Blender's built-in font at the right, standing upright facing -Y.
    Returns (root, mark_parts, word_obj_or_None). Width ~4.1 m (mark 1.04 m)."""
    sys.path.insert(0, str(_HERE.parents[1] / "3d-modeling-materials" / "scripts"))
    import emblem_builder as EB
    from starframe import shapes
    root = bl.add_empty("Lockup", location)
    ring = EB.solid("MarkRing", shapes.ring(0.52, 0.45, 160), 0.07, bevel_width=bevel_frac * 1.04 * 0.6,
                    mat=mat_mark)
    star_root, star_parts = EB.emblem("MarkStar", [shapes.star(5, 0.36, 0.15)], depth=0.06, bevel_frac=bevel_frac,
                                      tiers=((0.62, 0.03),), mat=mat_mark, upright=False, back_tiers=False)
    mark = bl.add_empty("Mark", (0 if mark_only else -1.55, 0, 0))
    for o in [ring] + star_parts:
        o.parent = mark
    star_root.parent = mark
    for p in star_parts:
        p.parent = mark
    bpy.data.objects.remove(star_root, do_unlink=True)
    mark.rotation_euler = (math.radians(90), 0, 0)
    mark.parent = root
    word_obj = None
    if not mark_only:
        cu = bpy.data.curves.new("Word", "FONT")
        cu.body = word
        cu.size = word_size
        cu.align_x, cu.align_y = "LEFT", "CENTER"
        cu.space_character = 1.06
        cu.extrude = 0.035
        cu.bevel_depth = 0.008
        cu.bevel_resolution = 3
        word_obj = bl.link(bpy.data.objects.new("Word", cu))
        word_obj.location = (-0.85, 0.0, -0.02)
        word_obj.rotation_euler = (math.radians(90), 0, 0)
        word_obj.parent = root
        bl.assign(word_obj, mat_word or mat_mark)
    bpy.context.view_layer.update()
    return root, [ring] + star_parts, word_obj
