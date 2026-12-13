#!/usr/bin/env python3
"""Lens study at one frame: same word width, camera moved along its view axis so only perspective changes.

    python3 lens_variants.py CAMERA_PLAN.json --frame 311 --lenses 35,40,50 --out DIR

Writes DIR/plan_<lens>mm.json (a copy of the plan with that frame's loc/lens/focus replaced).
The front plane is y = 0; the view ray from the original camera hits it at T; the new camera sits at
T - fwd * d * lens/lens0 (d = original distance to T), so the word keeps its framing (NDC) to first order.
"""
import argparse
import copy
import json
import math
import pathlib


def fwd_from_quat(q):
    w, x, y, z = q
    # camera looks down its local -Z
    return (-(2 * (x * z + w * y)), -(2 * (y * z - w * x)), -(1 - 2 * (x * x + y * y)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--frame", type=int, default=311)
    ap.add_argument("--lenses", default="35,40,50")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    P = json.load(open(a.plan))
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    i = next(k for k, r in enumerate(P["frames"]) if r["f"] == a.frame)
    r = P["frames"][i]
    L0 = r["lens"]
    fx, fy, fz = fwd_from_quat(r["quat"])
    t = -r["loc"][1] / fy
    T = [r["loc"][0] + fx * t, 0.0, r["loc"][2] + fz * t]
    d0 = math.dist(r["loc"], T)
    rows = []
    for L in [float(x) for x in a.lenses.split(",")]:
        d = d0 * L / L0
        loc = [T[0] - fx * d, T[1] - fy * d, T[2] - fz * d]
        Q = copy.deepcopy(P)
        Q["frames"][i].update(loc=[round(v, 4) for v in loc], lens=L, focus_m=round(r["focus_m"] - d0 + d, 3))
        Q["name"] = f'{P.get("name", "plan")}_lens{int(L)}'
        p = out / f"plan_{int(L)}mm.json"
        json.dump(Q, open(p, "w"))
        rows.append({"lens": L, "loc": Q["frames"][i]["loc"], "dist_to_front_plane_m": round(d, 2),
                     "hfov_deg": round(2 * math.degrees(math.atan(18 / L)), 2), "plan": str(p)})
    json.dump({"frame": a.frame, "aim_point_on_front_plane": [round(v, 3) for v in T], "variants": rows},
              open(out / "variants.json", "w"), indent=1)
    for x in rows:
        print(x)


if __name__ == "__main__":
    main()
