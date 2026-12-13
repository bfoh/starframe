"""MICAF STUDIOS ident 01, Direction C "The Bridge slides home": the fuller storyboard (12 panels, 960x400).

    cd storyboard/scripts && nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python sb_c_full.py -- \
        --out ../panels_c_full [--only C03,C05] [--samples 64] [--arrows-only]

The Director, 4 Dec 2026: "Yes, fuller board" (to "Want a fuller C storyboard (more panels, larger), built the same way
from the logo?"). Same scene as the 30 Nov board (sb_build.py: the traced logo, TRACE-IOU 0.9988, cut into the three
pieces, Blender 3.6 Cycles CPU). Six of the twelve beats are the original C1-C6 (same states and cameras); six are new
in-between beats. Storyboard stills, not a gated stage, not look-dev; times are proposals.

Writes one PNG per panel and panels.json with, for every moving piece, where it is and where it seats (projected into
the picture), so the sheets can draw the motion arrows from the scene itself.
"""
import json
import pathlib
import sys
import time

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sb_build as SB  # noqa: E402
from starframe import bl  # noqa: E402

W, H = 960, 400
ZB = SB.px(0, SB.B_)[1]          # the floor = the mark's bottom edge
ZM = SB.ZMARK
C_WORLD = dict(objs="pieces", thick=4.0, ground=True, world="#060302", albedo=0.8)
# the Bridge | Orange pillar seam (the lower slash extended to the top, S2-T2): midpoint and unit direction
_s2, _t2 = Vector((*SB.px(*SB.S2),)), Vector((*SB.px(*SB.T2),))
SEAM = Vector(((_s2.x + _t2.x) / 2, 0, (_s2.y + _t2.y) / 2))
SEAM_U = Vector((_s2.x - _t2.x, 0, _s2.y - _t2.y)).normalized()
# a camera on the plane that holds the seam line and the depth axis sees straight through the slot along its length
SEAM_CAM = SEAM - SEAM_U * 0.35 + Vector((0, -1.1, 0))


def apart(p, b):
    """Pillars p metres out to each side; the Bridge b metres down its own 45 deg diagonal (as the 30 Nov board)."""
    return {"RedPillar": (-p, 0, 0), "OrangePillar": (p, 0, 0), "Bridge": (-b, 0, -b)}


PANELS = [
    dict(id="C01", t="0.60 s", f="f14", new=True,
         beat="From black, the rim light comes first: the cut faces and edges glow, the fronts stay dark; a polished floor",
         cam_note="Camera: low, three-quarter, almost still (slow creep in)",
         cam=dict(loc=(-0.95, -2.5, ZB + 0.05), tgt=(0.08, 0, ZM + 0.22), lens=32),
         offsets=apart(0.42, 0.26), rim=500, key=25, face_emit=0.0, **C_WORLD),
    dict(id="C02", t="1.50 s", f="f36", was="C1",
         beat="A dark haze world; three monoliths apart, seen low and three-quarter",
         cam_note="Camera: low three-quarter; the key light comes up on the faces",
         cam=dict(loc=(-0.95, -2.5, ZB + 0.05), tgt=(0.08, 0, ZM + 0.22), lens=30),
         offsets=apart(0.42, 0.26), rim=900, key=160, face_emit=0.0, **C_WORLD),
    dict(id="C03", t="2.60 s", f="f62", new=True,
         beat="Close on the Bridge: it begins to rise out of the floor, its top edge catching the light",
         cam_note="Camera: floor level, 45 mm, the Bridge's top edge leads the frame",
         cam=dict(loc=(-0.55, -1.5, ZB + 0.03), tgt=(-0.05, 0, 0.06), lens=45),
         offsets=apart(0.34, 0.20), rim=900, key=70, card=0.0, face_emit=0.0, **C_WORLD),
    dict(id="C04", t="4.00 s", f="f96", was="C2",
         beat="The pillars close in; the Bridge rises out of the floor up its own diagonal, like a keystone",
         cam_note="Camera: wide, low; slow arc to the right",
         cam=dict(loc=(-1.6, -2.6, ZB + 0.12), tgt=(0.05, 0, ZM + 0.12), lens=28),
         offsets=apart(0.22, 0.12), rim=900, key=50, card=2.5, **C_WORLD),
    dict(id="C05", t="5.20 s", f="f125", new=True,
         beat="Counter-angle from the right: the gaps narrow to slots; the light behind them grows",
         cam_note="Camera: cut to the reverse three-quarter, slightly higher, 35 mm",
         cam=dict(loc=(1.05, -2.3, ZB + 0.38), tgt=(0.0, 0, ZM + 0.04), lens=35),
         offsets=apart(0.11, 0.065), rim=800, key=40, card=5, **C_WORLD),
    dict(id="C06", t="6.50 s", f="f156", was="C3",
         beat="Near contact: light blazes through every narrowing gap",
         cam_note="Camera: back to the left three-quarter, pushing in",
         cam=dict(loc=(-1.1, -2.4, ZB + 0.2), tgt=(0.0, 0, ZM + 0.05), lens=35),
         offsets=apart(0.035, 0.025), rim=600, key=30, card=9, **C_WORLD),
    dict(id="C07", t="7.20 s", f="f173", new=True,
         beat="Macro down the Bridge-Orange seam: the last light is squeezed to a hairline as the Bridge seats",
         cam_note="Camera: 85 mm, looking up the seam's own line, drifting up the diagonal",
         cam=dict(loc=tuple(SEAM_CAM), tgt=tuple(SEAM), lens=85),
         offsets=apart(0.010, 0.007), rim=500, key=25, card=12, **C_WORLD),
    dict(id="C08", t="8.00 s", f="f192", was="C4",
         beat="Seated: the seams vanish, only the true cuts keep the light; the camera arcs toward frontal",
         cam_note="Camera: arc toward frontal begins (50 mm)",
         cam=dict(loc=(-0.7, -2.6, ZB + 0.25), tgt=(0.0, 0, ZM), lens=50),
         rim=500, key=20, card=6, face_emit=0.1, **C_WORLD),
    dict(id="C09", t="9.20 s", f="f221", new=True,
         beat="The arc nears frontal; the world falls away, the faces begin to glow in their own colours",
         cam_note="Camera: arc completes into the lens axis; floor and haze fade",
         cam=dict(loc=(-0.32, -3.4, ZM - 0.02), tgt=(0.0, 0, ZM), lens=70),
         objs="pieces", thick=4.0, ground=True, world="#030101", albedo=0.45, face_emit=0.45,
         rim=200, key=8, card=3),
    dict(id="C10", t="10.40 s", f="f250", was="C5",
         beat="Frontal lock-up: the faces rise to the exact gradient, the cuts to white",
         cam_note="Camera: locked frontal (brand-exact)",
         cam=SB.LK, objs="pieces", thick=4.0, face_emit=1.0, albedo=0.0, card=1.0, card_col="#FFFFFF"),
    dict(id="C11", t="12.80 s", f="f307", was="C6",
         beat="MICAF STUDIOS lands under the mark; hold",
         cam_note="Camera: locked; one slow glint along the cuts during the hold",
         cam=SB.LK, objs="pieces", thick=4.0, face_emit=1.0, albedo=0.0, card=1.0, card_col="#FFFFFF", type=True),
    dict(id="C12", t="14.60 s", f="f350", new=True,
         beat="Exit: the faces and the type go first, the light in the cuts last, to black",
         cam_note="Camera: locked",
         cam=SB.LK, objs="pieces", thick=4.0, face_emit=0.12, albedo=0.0, card=1.4, card_col="#FFE6C4",
         type=True, type_emit=0.1),
]


def centre(o):
    return o.matrix_world @ (sum((Vector(b) for b in o.bound_box), Vector()) / 8)


def to_px(sc, cam, v):
    c = world_to_camera_view(sc, cam, v)
    return [round(c.x * W, 1), round((1 - c.y) * H, 1)]


def main():
    a = bl.args_after_dashes()
    out = pathlib.Path(a[a.index("--out") + 1]).resolve()
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    arrows_only = "--arrows-only" in a          # recompute panels.json arrows without rendering
    out.mkdir(parents=True, exist_ok=True)
    S = SB.build()
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = W, H
    if "--samples" in a:
        sc.cycles.samples = int(a[a.index("--samples") + 1])
    # Fog Glow spreads over a fixed number of pixels in 3.6 (lesson 2026-12-04): the 30 Nov board used size 8 at
    # 480 px wide, so size 9 at 960 keeps the same glow in proportion.
    gl = next(n for n in sc.node_tree.nodes if n.type == "GLARE")
    gl.size = 9
    log = {"res": [W, H], "samples": sc.cycles.samples, "glare_size": 9, "blender": bpy.app.version_string,
           "panels": []}
    for P in PANELS:
        if only and P["id"] not in only:
            continue
        SB.apply(S, {k: v for k, v in P.items() if k not in ("id", "t", "f", "beat", "cam_note", "new", "was")})
        # matrix_world of the camera and pieces is stale until the depsgraph runs; without this the arrows were
        # projected through the previous panel's camera (found 4 Dec 2026: C05 arrows at x < 0)
        bpy.context.view_layer.update()
        bl.guard_resolution()
        cam = S["cam"]
        arrows = []
        for k, off in (P.get("offsets") or {}).items():
            o = S["pieces"][k]
            now = centre(o)
            home = now - Vector(off)
            arrows.append({"piece": k, "from": to_px(sc, cam, now), "to": to_px(sc, cam, home)})
        dt = None
        if not arrows_only:
            sc.render.filepath = str(out / f"{P['id']}.png")
            t = time.time()
            bpy.ops.render.render(write_still=True)
            dt = round(time.time() - t, 2)
            print(f"SF_PANEL {P['id']} {dt}s", flush=True)
        log["panels"].append({k: P.get(k) for k in ("id", "t", "f", "beat", "cam_note", "new", "was")}
                             | {"seconds": dt, "arrows": arrows})
    old = out / "panels.json"
    if (only or arrows_only) and old.exists():
        prev = {q["id"]: q for q in json.load(open(old))["panels"]}
        for q in log["panels"]:
            if arrows_only and q["id"] in prev:
                q["seconds"] = prev[q["id"]].get("seconds")   # keep the render time of the image on disk
        prev.update({q["id"]: q for q in log["panels"]})
        log["panels"] = [prev[p["id"]] for p in PANELS if p["id"] in prev]
    (out / "panels.json").write_text(json.dumps(log, indent=1))


main()
