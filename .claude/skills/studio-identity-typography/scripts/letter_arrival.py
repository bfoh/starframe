"""Premium 3D letter arrival (Blender 3.6, brand-agnostic).

Letters ENTER FROM DELIBERATE DEPTH POSITIONS behind the lock-up plane, travel
a controlled 3D path, DECELERATE over most of their travel, SEAT DOWN onto
their baseline (the last part of the path comes from above, never through the
baseline), and RESOLVE EXACTLY into the traced lock-up (kerning and baseline
are the trace's own: the final matrix of every glyph IS its built matrix).

Pieces (all parameters are data, so each brand gets its own choreography):
  two_tone(objs, face, walls)   front face + bevel in the logo colour, side
                                walls in a second material (they are invisible
                                at the ray-aligned lock-up, so the final frame
                                keeps the logo's colours, but they show the
                                letters' thickness in motion)
  depth_gate(...)               dark ABSORPTION volume behind the lock-up
                                plane: letters emerge from darkness as they
                                come forward (no static pre-roll, no opacity
                                fade); homogeneous, so cheap in Cycles
  seat_path(start, final, seat) cubic Bezier whose last tangent is straight
                                down onto the baseline
  ARRIVAL_CURVES                timing curves as cubic-bezier (After Effects
                                speed-graph equivalents: influence out / in)
  plan_word(...) / bake_plan()  per-letter start frame, travel, depth, lateral
                                offset, lift, yaw; baked per frame
  rule_draw(...)                a rule/underline drawn outward from its inner end

Order safety: every letter enters from the SAME side with the same lateral
offset and a later start than its neighbour, so neighbours keep their
left-right order at every frame (proof in references/premium-letter-arrival.md);
motion_qc MOT-CLEARANCE measures it anyway.
Measured by letter_qc.py (LA-*) + motion_qc.py (MOT-*).
"""
import math
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

import bmesh  # noqa: E402
import bpy  # noqa: E402
import mathutils  # noqa: E402

from starframe import bl  # noqa: E402
from starframe import easing as E  # noqa: E402

# (x1, y1, x2, y2) of a CSS / After Effects-style speed curve.
# "premium": starts from rest (hidden in the depth gate), peak speed early,
# ~70 % of the time spent decelerating = AE ease with ~33 % influence out and
# ~88 % influence in.  "linear" exists only for the negative control.
ARRIVAL_CURVES = {
    "premium": (0.33, 0.0, 0.12, 1.0),
    "gentle": (0.42, 0.0, 0.20, 1.0),
    "linear": (0.0, 0.0, 1.0, 1.0),
}


def curve(name_or_tuple):
    """A named ARRIVAL_CURVES entry, an easing.CURVES name (e.g. "min_jerk"),
    a (x1, y1, x2, y2) tuple, or a callable."""
    if callable(name_or_tuple):
        return name_or_tuple
    if isinstance(name_or_tuple, str) and name_or_tuple not in ARRIVAL_CURVES:
        return E.CURVES[name_or_tuple]
    p = ARRIVAL_CURVES[name_or_tuple] if isinstance(name_or_tuple, str) else name_or_tuple
    return E.cubic_bezier(*p)


def white_satin(name="WhiteSatin", value=0.86, roughness=0.32):
    return bl.principled(name, base=(value, value, value * 0.985), metallic=0.0, roughness=roughness)


def two_tone(objs, face_mat, wall_mat, face_min_nz=0.3):
    """Faces whose LOCAL normal points to the front (+z in the glyph's build
    frame, i.e. the front face and the front bevel) get face_mat; side walls
    and the back get wall_mat. Returns {obj: (n_face, n_wall)}."""
    out = {}
    for o in objs:
        me = o.data
        me.materials.clear()
        me.materials.append(face_mat)
        me.materials.append(wall_mat)
        nf = nw = 0
        for p in me.polygons:
            front = p.normal.z >= face_min_nz
            p.material_index = 0 if front else 1
            nf += front
            nw += not front
        out[o.name] = (nf, nw)
    return out


def light_up(mats, schedule, frames, prop="sf_vis", timing="min_jerk", stops=0.0):
    """Per-letter 'from darkness': each material in `mats` gets a Mix Shader between
    black and its own surface, driven by the object property `prop` (Attribute node,
    type OBJECT). Every object using these materials is set to 1 (lit); objects in
    `schedule` {name: (f_a, f_b)} are keyed 0 -> 1 over f_a..f_b. Black on a black
    ground: a lighting change, not an opacity fade (a dark letter still occludes).
    Why: a volumetric gate couples visibility to speed. HOME MADE v3/v4 letters crossed
    it at peak speed and went 10 % -> 90 % in 0-1 frames (measured), a pop.
    stops > 0: the light rises in exposure STOPS, x = 2^(-stops * (1 - r)) once r > 0,
    so the change is spread evenly on a log (Filmic) display. With linear radiance
    (stops 0) the white HOME MADE letters looked 88 % lit at x = 0.5 and their bright
    part rose in 3-4 frames (letter_emergence_px, c1 v5).
    Returns {name: [visibility per frame]} for letter_qc (extra["visibility"])."""
    for m in mats:
        if m.get("sf_light_up"):
            continue
        nt = m.node_tree
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
        src = out.inputs["Surface"].links[0].from_socket
        attr = nt.nodes.new("ShaderNodeAttribute")
        attr.attribute_type, attr.attribute_name = "OBJECT", prop
        black = nt.nodes.new("ShaderNodeEmission")
        black.inputs["Color"].default_value = (0.0, 0.0, 0.0, 1.0)
        black.inputs["Strength"].default_value = 0.0
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(attr.outputs["Fac"], mix.inputs["Fac"])
        nt.links.new(black.outputs[0], mix.inputs[1])
        nt.links.new(src, mix.inputs[2])
        nt.links.new(mix.outputs[0], out.inputs["Surface"])
        m["sf_light_up"] = 1
    for o in bpy.data.objects:
        if o.type == "MESH" and any(sl.material in mats for sl in o.material_slots):
            o[prop] = 1.0
    cv = curve(timing)
    vis = {}
    for name, (fa, fb) in schedule.items():
        o = bpy.data.objects[name]
        v = []
        for f in frames:
            x = 0.0 if f <= fa else 1.0 if f >= fb else float(cv((f - fa) / (fb - fa)))
            if stops > 0 and 0.0 < x < 1.0:
                x = 2.0 ** (-stops * (1.0 - x))
            o[prop] = x
            o.keyframe_insert(f'["{prop}"]', frame=f)
            v.append(x)
        vis[name] = v
    return vis


def depth_gate(name="DepthGate", y_near=0.05, y_far=4.0, half_x=4.0, z_center=1.0, half_z=3.0, density=3.0):
    """Box of pure absorption behind the lock-up plane (y > y_near; the camera
    looks along +y). Transmittance through t metres = exp(-density * t):
    density 3 -> 41 % at 0.3 m, 5 % at 1 m. Keep y_near behind the deepest
    back face of the lock-up so the final frame is untouched."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    o = bl.mesh_obj(name, bm)
    o.scale = (2 * half_x, y_far - y_near, 2 * half_z)
    o.location = (0.0, 0.5 * (y_near + y_far), z_center)
    m = bpy.data.materials.new(name + "Mat")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    ab = nt.nodes.new("ShaderNodeVolumeAbsorption")
    ab.inputs["Color"].default_value = (0.0, 0.0, 0.0, 1.0)
    ab.inputs["Density"].default_value = density
    nt.links.new(ab.outputs[0], out.inputs["Volume"])
    o.data.materials.append(m)
    o.visible_shadow = True
    return o


def seat_path(start, final, seat=0.04, lead=(0.5, 1.0, 0.0)):
    """Cubic Bezier: P0 = start, P1 = start + lead * (final - start) per axis
    (heads toward the slot and toward camera first), P2 = final + (0, 0, seat),
    P3 = final. The last tangent 3 * (P3 - P2) points straight down: the letter
    SETS onto its baseline from above. lead_y = 1.0 puts P1 in the lock-up plane,
    so the depth travel is finished (< 2 mm) by ~55 % of the move and the landing
    has no scale change. v1 used lead_y 0.6: depth still closing at 72 % and the
    landing read 64-73 deg from vertical in 3D (measured 20 Nov 2026)."""
    P0 = mathutils.Vector(start)
    P3 = mathutils.Vector(final)
    d = P3 - P0
    P1 = P0 + mathutils.Vector((d.x * lead[0], d.y * lead[1], d.z * lead[2]))
    P2 = P3 + mathutils.Vector((0.0, 0.0, seat))

    def f(u):
        a = 1.0 - u
        return a ** 3 * P0 + 3 * a * a * u * P1 + 3 * a * u * u * P2 + u ** 3 * P3
    return f


def plan_word(objs, start_frame, interval, travel, depth, lateral, lift, yaw_deg=40.0, depth_alt=0.12,
              seat=0.04, rhythm="accelerando", accel=0.92, timing="premium", from_side=+1, axis_only=False,
              approach="offset", cam=None):
    """Choreography for one word, objects given in READING order.
    depth    metres behind the lock-up plane (+y) where each letter starts
    depth_alt  alternate letters start depth*(1 +/- depth_alt): layered parallax
    lateral  sideways offset of every start (same side for all: order safety)
    lift     start height above the final position
    yaw_deg  start turn about the vertical axis (reveals thickness, resolves to 0)
    axis_only  negative control: straight along the camera axis (reads as a fade)
    approach "offset": start = final + (lateral, depth, lift). Every start then
             projects near ONE shared point, so letters far from it slide across
             the screen (HOME MADE v3: H about 95 px at 480, against the reading
             direction; critic: "a sideways slide-in"). "ray": start on the
             lock-up camera's ray through the letter's own final position (`cam`
             = lock-up camera location), + lift + lateral: the letter grows in
             place, the yaw turn shows its thickness, and the seat sets it down.
    Returns {name: {...}} for bake_plan()."""
    gaps, t, g = [], float(start_frame), float(interval)
    for i in range(len(objs)):
        gaps.append(int(round(t)))
        t += g
        if rhythm == "accelerando":
            g *= accel
    plan = {}
    for i, o in enumerate(objs):
        M = o.matrix_world.copy()
        loc_f = M.to_translation()
        dpt = depth * (1.0 + (depth_alt if i % 2 else -depth_alt))
        if axis_only:
            start = loc_f + mathutils.Vector((0.0, dpt, 0.0))
        elif approach == "ray":
            ray = (loc_f - mathutils.Vector(cam)).normalized()
            ray_dist = dpt / max(1e-6, ray.y)
            offset = mathutils.Vector((from_side * lateral, 0.0, lift))
            start = loc_f + ray * ray_dist + offset
        else:
            start = loc_f + mathutils.Vector((from_side * lateral, dpt, lift))
        plan[o.name] = {"final": [v for row in M for v in row], "start_loc": list(start), "f0": gaps[i],
                        "f1": gaps[i] + travel, "yaw_deg": 0.0 if axis_only else from_side * yaw_deg,
                        "seat": 0.0 if axis_only else seat, "timing": timing, "axis_only": axis_only,
                        # ray: P1 = final, so the path runs down the ray, then the seat sets it down.
                        # With the offset lead (0.5, 1, 0) P1 kept the start height: from a ray start
                        # below the baseline the letter rose into place (screen dip 0.048 m, measured)
                        "lead": (1.0, 1.0, 1.0) if approach == "ray" else (0.5, 1.0, 0.0),
                        "approach": "axis" if axis_only else approach}
        if approach == "ray" and not axis_only:
            plan[o.name].update(ray_dist=ray_dist, offset=list(offset))
    return plan


def bake_plan(plan, frames, spring=None, cam_locs=None):
    """Bake loc/rot per frame. spring=(omega, zeta) adds a spring follow-through
    on the progress (negative control: zeta < 1 overshoots into neighbours).
    cam_locs {frame: camera location}: for approach "ray", the depth runs along the
    ray from the RENDER camera at each frame through the final position, so a moving
    camera does not turn the approach into a slide. HOME MADE v4 used the lock-up
    camera's rays while the camera was still settling (0.78 m right, 0.33 m up at
    f15): every letter slid 0.045-0.054 frame widths in one direction (measured;
    critic: "a diagonal slide-in")."""
    for name, p in plan.items():
        o = bpy.data.objects[name]
        M = mathutils.Matrix([p["final"][k:k + 4] for k in range(0, 16, 4)])
        loc_f, rot_f = M.to_translation(), M.to_quaternion()
        scale_f = M.to_scale()
        start = mathutils.Vector(p["start_loc"])
        path = (lambda u, s=start, f=loc_f: s.lerp(f, u)) if p["axis_only"] else seat_path(start, loc_f, p["seat"], lead=tuple(p.get("lead", (0.5, 1.0, 0.0))))
        cv = curve(p["timing"])
        f0, f1 = p["f0"], p["f1"]
        if spring:
            omega, zeta = spring
            n = frames[-1] - f0 + 1
            prog_s = E.spring_follow(lambda t: cv(t / max(1e-6, (f1 - f0) / 24.0)), n, omega=omega, zeta=zeta,
                                     exact_end_frames=3)

        def prog(f):
            if f <= f0:
                return 0.0
            if spring:
                return prog_s[f - f0]
            return 1.0 if f >= f1 else cv((f - f0) / (f1 - f0))

        if cam_locs and p.get("approach") == "ray" and "ray_dist" in p:
            def path_f(u, f, P3=loc_f, D=p["ray_dist"], off=mathutils.Vector(p["offset"]), s=p["seat"]):
                ray = (P3 - mathutils.Vector(cam_locs[f])).normalized()
                return P3 + (1.0 - u) ** 3 * (ray * D + off) + mathutils.Vector((0.0, 0.0, 3 * (1.0 - u) * u * u * s))
        else:
            path_f = None

        def st(f, path=path, rot_f=rot_f, yaw=p["yaw_deg"], path_f=path_f):
            u = prog(f)
            r = 1.0 - (1.0 - min(max(u, 0.0), 1.0)) ** 1.5      # turn completes slightly ahead of travel
            q = mathutils.Quaternion((0, 0, 1), math.radians(yaw * (1.0 - r)))
            if path_f is not None:
                return {"loc": path_f(min(u, 1.0), f), "rot": q @ rot_f}
            return {"loc": path(u) if u <= 1.0 else loc_f + (path(1.0) - path(0.999)) * (u - 1.0) * 1000,
                    "rot": q @ rot_f}
        bl.bake(o, frames, st)
        o.scale = scale_f
    return plan


def rule_draw(obj, inner_x, f0, f1, frames, timing="gentle"):
    """Draw a horizontal rule outward from its inner end (the end nearest the
    word): x-scale 0.001 -> 1 about inner_x, eased."""
    M = obj.matrix_world.copy()
    loc_f, rot_f = M.to_translation(), M.to_quaternion()
    cv = curve(timing)
    obj.rotation_mode = "QUATERNION"
    for f in frames:
        u = 0.0 if f <= f0 else 1.0 if f >= f1 else cv((f - f0) / (f1 - f0))
        s = max(0.001, u)
        obj.location = (inner_x + (loc_f.x - inner_x) * s, loc_f.y, loc_f.z)
        obj.rotation_quaternion = rot_f
        obj.scale = (s, 1.0, 1.0)
        # hidden until it starts: at x-scale 0.001 the bevelled end caps still rendered
        # as two specks from frame 1 (HOME MADE v3, luma 29-30 on black; critic issue 5)
        obj.hide_render = f <= f0
        for path in ("location", "rotation_quaternion", "scale", "hide_render"):
            obj.keyframe_insert(path, frame=f)
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"


def camera_settle(cam, frames, f_end, yaw_deg=7.0, pitch_deg=3.0, dist_scale=1.15, target=(0.0, 0.0, 1.0),
                  timing="min_jerk"):
    """Camera that eases from an oblique, slightly wider position onto the
    lock-up camera's exact pose (set it with frame_brand() first): position by
    yaw/pitch/distance about the target, aimed at the target; frames >= f_end
    hold the lock-up pose exactly. Default timing min_jerk: zero velocity AND
    acceleration at both ends. v1 used a cubic-bezier ease, which stops with
    non-zero deceleration: camera_qc CAM-JERK-KICK at the stop frame, and 9 deg
    of yaw gave CAM-CROSSING 4.0 s < 7 s (measured 20 Nov 2026)."""
    loc_f = cam.location.copy()
    rot_f = cam.rotation_euler.copy()
    tgt = mathutils.Vector(target)
    d = (loc_f - tgt).length
    cv = curve(timing)
    for f in frames:
        u = 1.0 if f >= f_end else cv((f - frames[0]) / max(1, f_end - frames[0]))
        yaw, pitch, dist = math.radians(yaw_deg * (1 - u)), math.radians(pitch_deg * (1 - u)), d * (1 + (dist_scale - 1) * (1 - u))
        if u >= 1.0:
            cam.location, cam.rotation_euler = loc_f, rot_f
        else:
            off = mathutils.Vector((math.sin(yaw) * math.cos(pitch), -math.cos(yaw) * math.cos(pitch), math.sin(pitch)))
            cam.location = tgt + off * dist
            q = (tgt - cam.location).to_track_quat("-Z", "Y")
            cam.rotation_euler = q.to_euler("XYZ")
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    if cam.animation_data and cam.animation_data.action:
        for fc in cam.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"
