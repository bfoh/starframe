"""Critic 1, issue 3 (the corridor reads as a dense field, rings not readable): render f125 and f136 with the rings only
and with the scattered blades only. The Panes mesh's faces are in placement order: the 72 ring blades, then the 60
scattered ones (blocking_log.json 'sheets', field 'near').

    cd productions/micaf_ident01
    nice -n 19 blender36 -b stages/blocking/B_v04/render1/blocking_b4.blend --python-exit-code 1 \
        --python stages/blocking/B_v04/render1/qc/critic_checks/split_test.py
(render 1's files were moved into render1/ when render 2 replaced them; the paths above are the current ones)
"""
import json
import pathlib
import sys

import bmesh
import bpy

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[6] / "lib"))
from starframe import bl  # noqa: E402

log = json.loads((HERE.parents[1] / "blocking_log.json").read_text())
kinds = [r["near"] for r in log["sheets"]]
me = bpy.data.objects["Panes"].data
orig = me.copy()
for keep, tag in (("ring", "rings_only"), (False, "scatter_only")):
    bm = bmesh.new()
    bm.from_mesh(orig)
    bm.faces.ensure_lookup_table()
    gone = [f for f, k in zip(bm.faces, kinds) if k != keep]
    bmesh.ops.delete(bm, geom=gone, context="FACES")
    bm.to_mesh(me)
    bm.free()
    me.update()
    r = bl.render_frames(str(HERE / tag), frames=[125, 136], settings=log["settings"])
    print("SF_SPLIT", tag, "faces", len(me.polygons), r.get("median_s_per_frame"), flush=True)
