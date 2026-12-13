"""Geometry integrity and bevel checks (Blender, bmesh + BVHTree).

Module use (inside Blender):   import mesh_integrity as MI; res = MI.check(obj)
CLI (on a .blend):
  blender36 -b FILE.blend --python-exit-code 1 --python mesh_integrity.py -- \
      --objects Emblem,Ring --out OUT_BASE [--open] [--max-hard-frac 0.05]   (closed solids by default)

Measured properties (evaluated mesh, world scale):
  non_manifold_edges   edges with != 2 faces (closed solids must have 0)
  boundary_edges       edges with exactly 1 face (holes in a 'solid')
  loose_verts / loose_edges
  degenerate_faces     area < 1e-10 m^2
  duplicate_verts      vertices closer than 1e-6 m to another
  winding_conflicts    manifold edges whose two faces run the same direction
  signed_volume        < 0 on a closed mesh = normals point inward
  self_intersections   face pairs that intersect and share no vertex
  hard_edge_length_frac  share of edge length with dihedral angle > 60 deg.
      Polished metal shows form through highlights that run along bevels; a
      90-degree unbevelled edge has no highlight, so the solid reads as stacked
      flat plates (STARBOY craft-round critique, Nov 2026).
  flat_face_frac       share of face area whose normal is within 10 deg of the
      object's dominant axis: high values flag "flat sheet" geometry
      (STARBOY ribbon: "78 % of it lies flat").
  unapplied_scale      object scale != 1 (bevel widths and modifiers lie)
"""
import json
import math
import os
import pathlib
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break


def _bm_world(obj):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = obj.evaluated_get(dg)
    me = ev.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(me)
    ev.to_mesh_clear()
    bm.transform(obj.matrix_world)
    bm.normal_update()
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    return bm


def check(obj, hard_angle_deg=60.0, max_intersection_pairs=200000):
    bm = _bm_world(obj)
    res = {"object": obj.name, "verts": len(bm.verts), "faces": len(bm.faces), "edges": len(bm.edges)}
    res["tris"] = sum(1 for f in bm.faces if len(f.verts) == 3)
    res["ngons"] = sum(1 for f in bm.faces if len(f.verts) > 4)
    res["non_manifold_edges"] = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    res["boundary_edges"] = sum(1 for e in bm.edges if len(e.link_faces) == 1)
    res["loose_edges"] = sum(1 for e in bm.edges if len(e.link_faces) == 0)
    res["loose_verts"] = sum(1 for v in bm.verts if not v.link_edges)
    res["degenerate_faces"] = sum(1 for f in bm.faces if f.calc_area() < 1e-10)
    res["zero_length_edges"] = sum(1 for e in bm.edges if e.calc_length() < 1e-9)
    d = bmesh.ops.find_doubles(bm, verts=bm.verts, dist=1e-6)
    res["duplicate_verts"] = len(d["targetmap"])

    # winding consistency on manifold edges
    conflicts = 0
    for e in bm.edges:
        if len(e.link_faces) == 2:
            v0, v1 = e.verts
            dirs = []
            for f in e.link_faces:
                vs = list(f.verts)
                i = vs.index(v0)
                dirs.append(vs[(i + 1) % len(vs)] is v1)
            if dirs[0] == dirs[1]:
                conflicts += 1
    res["winding_conflicts"] = conflicts

    # signed volume (divergence theorem over triangulated faces)
    vol = 0.0
    for f in bm.faces:
        vs = [v.co for v in f.verts]
        for i in range(1, len(vs) - 1):
            vol += vs[0].dot(vs[i].cross(vs[i + 1])) / 6.0
    res["signed_volume"] = vol

    # self-intersections (exclude face pairs sharing a vertex)
    tree = BVHTree.FromBMesh(bm, epsilon=0.0)
    pairs = tree.overlap(tree)
    bad = 0
    for a, b in pairs[:max_intersection_pairs]:
        if a >= b:
            continue
        fa, fb = bm.faces[a], bm.faces[b]
        if set(fa.verts) & set(fb.verts):
            continue
        bad += 1
    res["self_intersections"] = bad

    # bevel / hard-edge share by length
    hard = total = 0.0
    for e in bm.edges:
        L = e.calc_length()
        total += L
        if len(e.link_faces) == 2:
            ang = math.degrees(e.calc_face_angle(0.0))
            if ang > hard_angle_deg:
                hard += L
    res["hard_edge_length_frac"] = hard / total if total else 0.0

    # flatness: share of area facing the dominant axis
    areas = {}
    tot_a = 0.0
    for f in bm.faces:
        a = f.calc_area()
        tot_a += a
        n = f.normal
        k = max(range(3), key=lambda i: abs(n[i]))
        areas[k] = areas.get(k, 0.0) + a
    dom = max(areas, key=areas.get) if areas else 2
    axis = Vector([1.0 if i == dom else 0.0 for i in range(3)])
    flat = sum(f.calc_area() for f in bm.faces if abs(f.normal.dot(axis)) > math.cos(math.radians(10)))
    res["dominant_axis"] = "XYZ"[dom]
    res["flat_face_frac"] = flat / tot_a if tot_a else 0.0
    dims = obj.dimensions
    res["dimensions"] = [round(x, 6) for x in dims]
    res["unapplied_scale"] = any(abs(s - 1.0) > 1e-6 for s in obj.scale)
    bm.free()
    return res


RULES = {
    # id: (key, op, threshold, severity, why)
    "GEO-MANIFOLD": ("non_manifold_edges", "==", 0, "fail", "closed solids must be watertight (bevels, booleans, 3D print)"),
    "GEO-LOOSE": ("loose_verts", "==", 0, "fail", "stray vertices break bounds, origins and exports"),
    "GEO-DEGENERATE": ("degenerate_faces", "==", 0, "fail", "zero-area faces shade black and break bevels"),
    "GEO-DOUBLES": ("duplicate_verts", "==", 0, "fail", "doubled vertices = seams that catch light as cracks"),
    "GEO-WINDING": ("winding_conflicts", "==", 0, "fail", "inconsistent normals flip shading across an edge"),
    "GEO-SELF-INTERSECT": ("self_intersections", "==", 0, "fail", "interpenetrating faces flicker and bevel badly"),
    "GEO-VOLUME-SIGN": ("signed_volume", ">", 0, "fail", "negative volume = normals point inward"),
    "GEO-SCALE": ("unapplied_scale", "==", False, "warn", "apply scale before bevels / measurements"),
}


def evaluate(res, closed=True, max_hard_frac=0.05):
    from starframe.report import Report
    rep = Report(f"Geometry integrity: {res['object']}", res["object"])
    for cid, (key, op, thr, sev, why) in RULES.items():
        if not closed and cid in ("GEO-MANIFOLD", "GEO-VOLUME-SIGN"):
            continue
        rep.check(cid, res[key], op, thr, why, severity=sev)
    rep.check("GEO-BEVEL-HIGHLIGHT", round(res["hard_edge_length_frac"], 4), "<=", max_hard_frac,
              "share of edge length with dihedral > 60 deg; polished metal needs bevels to carry highlights",
              severity="fail" if max_hard_frac is not None else "warn")
    rep.note(f"verts {res['verts']}, faces {res['faces']} (tris {res['tris']}, ngons {res['ngons']}), "
             f"dims {res['dimensions']}, flat_face_frac {res['flat_face_frac']:.3f} on {res['dominant_axis']}")
    return rep


if __name__ == "__main__" and "--" in sys.argv:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--objects", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--open", action="store_true", help="meshes are open surfaces (skip manifold/volume)")
    ap.add_argument("--max-hard-frac", type=float, default=0.05)
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
    ok = True
    allres = []
    for name in a.objects.split(","):
        r = check(bpy.data.objects[name])
        rep = evaluate(r, closed=not a.open, max_hard_frac=a.max_hard_frac)
        rep.write(f"{a.out}_{name}")
        allres.append(r)
        ok &= rep.passed
        print(("PASS" if rep.passed else "FAIL"), name)
    with open(a.out + "_raw.json", "w") as f:
        json.dump(allres, f, indent=1)
    if not ok:
        raise SystemExit(1)
