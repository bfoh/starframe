"""Light-to-object transformation (Blender 3.6 Cycles, brand-agnostic).

Projected light becomes a solid metal object in three readable phases, with
no white-out (the HOME MADE audit found transformations hidden behind a
flash):
  1 BEAM      a projector cone grows through haze: its FRONT travels from the
              lens (density masked by distance from the apex)
  2 LIGHT-FORM where the beam front reaches the object, the object appears as
              translucent light (emission + transparency, same silhouette)
  3 FORMING   a forming EDGE sweeps across the object along the beam's
              direction: behind it the surface is gold metal, ahead of it
              light; the edge is a thin, bounded emission band (strength and
              width are data, measured by transform_qc for clipping/flash)
  4 SPENT     the beam and the spot fade out; the solid object holds.
Every animated quantity is a Value node or light property keyed on EVERY
frame (LINEAR) from easing curves, so the sequence is deterministic and the
per-frame values are exported for QC.

  fx = FX()                         per-frame value tracks
  beam(fx, apex, target, ...)       spot + volumetric cone with a moving front
  light_form_material(fx, ...)      the object's light -> gold material
  sweep_frame(objs, apex)           Empty whose +X runs along the beam's
                                    direction projected on the object plane
  solid_fraction(objs, sweep, front, w)  area share already solid (for QC)
"""
import math
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parents[2] / "cinematic-lighting-vfx" / "scripts"))

import bpy  # noqa: E402
import mathutils  # noqa: E402

import lighting_rigs as LR  # noqa: E402
from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402


class FX:
    """Named per-frame tracks: keys [(frame, value, curve_name)] -> {frame: value}."""

    def __init__(self, frames):
        self.frames = list(frames)
        self.tracks = {}

    def track(self, name, keys):
        keys = sorted(keys)
        vals = {}
        for f in self.frames:
            if f <= keys[0][0]:
                v = keys[0][1]
            elif f >= keys[-1][0]:
                v = keys[-1][1]
            else:
                for (f0, v0, _), (f1, v1, c1) in zip(keys, keys[1:]):
                    if f0 <= f <= f1:
                        cv = E.CURVES[c1 or "min_jerk"]
                        v = v0 + (v1 - v0) * cv((f - f0) / (f1 - f0))
                        break
            vals[f] = float(v)
        self.tracks[name] = vals
        return vals

    def set(self, name, values):
        """A track given directly as {frame: value} (e.g. computed from geometry)."""
        self.tracks[name] = {f: float(values[f]) for f in self.frames}
        return self.tracks[name]

    def key_socket(self, socket, name, scale=1.0):
        """Key a node socket's default_value on every frame from track `name` (x scale)."""
        for f, v in self.tracks[name].items():
            socket.default_value = v * scale
            socket.keyframe_insert("default_value", frame=f)
        _linear(socket.id_data)

    def key_prop(self, idblock, prop, name, scale=1.0):
        for f, v in self.tracks[name].items():
            setattr(idblock, prop, v * scale)
            idblock.keyframe_insert(prop, frame=f)
        _linear(idblock)


def _linear(idb):
    ad = getattr(idb, "animation_data", None)
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"


def _value(nt, label):
    n = nt.nodes.new("ShaderNodeValue")
    n.label = n.name = label
    return n


def _maprange(nt, value_socket, lo, hi, a, b, lo_sock=None, hi_sock=None):
    m = nt.nodes.new("ShaderNodeMapRange")
    m.clamp = True
    nt.links.new(value_socket, m.inputs["Value"])
    m.inputs["From Min"].default_value, m.inputs["From Max"].default_value = lo, hi
    m.inputs["To Min"].default_value, m.inputs["To Max"].default_value = a, b
    if lo_sock is not None:
        nt.links.new(lo_sock, m.inputs["From Min"])
    if hi_sock is not None:
        nt.links.new(hi_sock, m.inputs["From Max"])
    return m.outputs["Result"]


def _math(nt, op, a, b=None):
    m = nt.nodes.new("ShaderNodeMath")
    m.operation = op
    for i, x in enumerate((a, b)):
        if x is None:
            continue
        if isinstance(x, (int, float)):
            m.inputs[i].default_value = x
        else:
            nt.links.new(x, m.inputs[i])
    return m.outputs[0]


def _distance_from(nt, empty):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    tc.object = empty
    vl = nt.nodes.new("ShaderNodeVectorMath")
    vl.operation = "LENGTH"
    nt.links.new(tc.outputs["Object"], vl.inputs[0])
    return vl.outputs["Value"]


def beam(fx, apex, target, angle_deg=13.0, energy=900.0, color=(1.0, 0.86, 0.62), density=0.16, soft=0.25):
    """Spot + volume cone. Tracks used: beam_front (metres from the apex),
    beam_density (0..1 scale), spot (0..1 scale of `energy`)."""
    ap = bl.add_empty("BeamApex", tuple(apex))
    spot = bl.spot_light("ProjectorLamp", energy, apex, target, spot_deg=angle_deg, blend=0.15, radius=0.01,
                         color=color)
    cone = LR.cone_mesh("BeamVolume", apex, target, angle_deg * 1.15)
    mat, noise, mr = LR.volume_material("BeamDust", density=density, color=(1, 1, 1), anisotropy=0.65)
    nt = mat.node_tree
    vol = next(n for n in nt.nodes if n.type == "PRINCIPLED_VOLUME")
    front = _value(nt, "beam_front")
    dscale = _value(nt, "beam_density")
    dist = _distance_from(nt, ap)
    # mask 1 behind the front, 0 ahead of it, `soft` metres of fall-off
    lo = _math(nt, "SUBTRACT", front.outputs[0], soft)
    mask = _maprange(nt, dist, 0, 1, 1.0, 0.0, lo_sock=lo, hi_sock=front.outputs[0])
    d = _math(nt, "MULTIPLY", mr.outputs["Result"], mask)
    d = _math(nt, "MULTIPLY", d, dscale.outputs[0])
    nt.links.new(d, vol.inputs["Density"])
    bl.assign(cone, mat)
    cone.visible_shadow = False
    fx.key_socket(front.outputs[0], "beam_front")
    fx.key_socket(dscale.outputs[0], "beam_density")
    fx.key_prop(spot.data, "energy", "spot", scale=energy)
    return ap, spot, cone


def sweep_frame(objs, apex, name="SweepAxis"):
    """Empty at the objects' centre whose local +X is the beam direction
    projected on the object plane (XZ), so the forming edge travels the same
    way the light does. Returns (empty, u_min, u_max)."""
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ v.co for o in objs for v in o.data.vertices]
    c = sum(pts, mathutils.Vector()) / len(pts)
    d = c - mathutils.Vector(apex)
    d.y = 0.0
    d.normalize()
    ang = math.atan2(-d.z, d.x)                      # rotation about +Y taking +X onto d
    e = bl.add_empty(name, tuple(c))
    e.rotation_euler = (0.0, ang, 0.0)
    bpy.context.view_layer.update()
    Mi = e.matrix_world.inverted()
    us = [(Mi @ p).x for p in pts]
    return e, min(us), max(us)


def light_form_material(fx, apex_empty, sweep_empty, name="LightToGold", gold_base=None, roughness=0.22,
                        light_color=(1.0, 0.86, 0.62), edge_color=(1.0, 0.72, 0.38), solid_soft=0.02,
                        band_width=0.025, edge_noise=0.012, reveal_soft=0.15, opacity=0.55):
    """Tracks used: beam_front, light (emission strength of the light-form),
    solid_front (u along the sweep axis), edge (band emission strength)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.blend_method = "HASHED"
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    v_beam, v_light, v_solid, v_edge = (_value(nt, k) for k in ("beam_front", "light", "solid_front", "edge"))
    # coordinates
    dist = _distance_from(nt, apex_empty)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    tc.object = sweep_empty
    sx = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sx.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 18.0
    nz.inputs["Detail"].default_value = 4.0
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    jit = _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", nz.outputs["Fac"], 0.5), 2 * edge_noise)
    u = _math(nt, "ADD", sx.outputs["X"], jit)
    # reveal by the beam front; solid behind the forming front; band at the front
    lo = _math(nt, "SUBTRACT", v_beam.outputs[0], reveal_soft)
    reveal = _maprange(nt, dist, 0, 1, 1.0, 0.0, lo_sock=lo, hi_sock=v_beam.outputs[0])
    slo = _math(nt, "SUBTRACT", v_solid.outputs[0], solid_soft)
    solid = _maprange(nt, u, 0, 1, 1.0, 0.0, lo_sock=slo, hi_sock=v_solid.outputs[0])
    centre = _math(nt, "SUBTRACT", v_solid.outputs[0], solid_soft / 2)
    band = _maprange(nt, _math(nt, "ABSOLUTE", _math(nt, "SUBTRACT", u, centre)), 0, band_width, 1.0, 0.0)
    band = _math(nt, "MULTIPLY", band, reveal)
    # shaders
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*light_color, 1)
    nt.links.new(v_light.outputs[0], em.inputs["Strength"])
    lf = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(_math(nt, "MULTIPLY", reveal, opacity), lf.inputs["Fac"])
    nt.links.new(tr.outputs[0], lf.inputs[1])
    nt.links.new(em.outputs[0], lf.inputs[2])
    gold = nt.nodes.new("ShaderNodeBsdfPrincipled")
    gold.inputs["Base Color"].default_value = (*(gold_base or bl.GOLD_LINEAR), 1)
    gold.inputs["Metallic"].default_value = 1.0
    gold.inputs["Roughness"].default_value = roughness
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(solid, mix.inputs["Fac"])
    nt.links.new(lf.outputs[0], mix.inputs[1])
    nt.links.new(gold.outputs[0], mix.inputs[2])
    ee = nt.nodes.new("ShaderNodeEmission")
    ee.inputs["Color"].default_value = (*edge_color, 1)
    nt.links.new(_math(nt, "MULTIPLY", band, v_edge.outputs[0]), ee.inputs["Strength"])
    add = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(mix.outputs[0], add.inputs[0])
    nt.links.new(ee.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    for node, track in ((v_beam, "beam_front"), (v_light, "light"), (v_solid, "solid_front"), (v_edge, "edge")):
        fx.key_socket(node.outputs[0], track)
    return m


def solid_fraction(objs, sweep_empty, front, soft=0.02):
    """Face-area share whose centre is fully solid (u <= front - soft): the
    QC proxy for how much of the object has become metal (edge noise ignored)."""
    Mi = sweep_empty.matrix_world.inverted()
    tot = sol = 0.0
    for o in objs:
        M = o.matrix_world
        for p in o.data.polygons:
            u = (Mi @ (M @ p.center)).x
            tot += p.area
            sol += p.area if u <= front - soft else 0.0
    return sol / tot if tot else 0.0


def area_cdf(objs, sweep_empty):
    """Sorted (u, cumulative area share) along the sweep axis."""
    Mi = sweep_empty.matrix_world.inverted()
    rows = sorted(((Mi @ (o.matrix_world @ p.center)).x, p.area) for o in objs for p in o.data.polygons)
    tot = sum(a for _, a in rows) or 1.0
    out, acc = [], 0.0
    for u, a in rows:
        acc += a / tot
        out.append((u, acc))
    return out


def front_for_fraction(cdf, p, soft=0.02):
    """solid_front value at which a share p of the area is solid
    (solid_fraction(..., front, soft) ~= p). AREA-UNIFORM SWEEP: driving the
    edge by area share instead of distance keeps the visible change at the
    designed rate even where the object is dense (v1 swept distance with
    min-jerk: 5->95 % in 1.375 s, measured 20 Nov 2026)."""
    if p <= 0:
        return cdf[0][0] - 0.05
    if p >= 1:
        return cdf[-1][0] + soft + 0.05
    for (u0, c0), (u1, c1) in zip(cdf, cdf[1:]):
        if c1 >= p:
            t = 0.0 if c1 == c0 else (p - c0) / (c1 - c0)
            return u0 + (u1 - u0) * t + soft
    return cdf[-1][0] + soft
