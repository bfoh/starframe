#!/usr/bin/env python3
"""Lens study measurements (MEASURED by projection of the real letter outlines; no render needed).

    python3 lens_measure.py VARIANTS.json LETTERS_WORLD.json --frame 311 --out OUT.json

For each camera variant (plan JSON with loc, quat, lens; 36 mm sensor, horizontal fit, 16:9) the front
outline (y = 0) and back outline (y = depth) of every letter are projected and rasterised at 1920x1080
(an analysis raster, not a render). Per letter: front area, visible side-wall area (silhouette of the
extruded solid minus the front, which is nearest and occludes the rest), side/front ratio, cap height
on screen, back/front scale (perspective depth convergence) and the horizontal view angle of its centre.
Rectilinear edge stretch for a round object at the word's edge is 1/cos^2(angle) (reported for context).
"""
import argparse
import json
import math

import numpy as np
from PIL import Image, ImageDraw

W, Hh = 1920, 1080


def cam_basis(q):
    w, x, y, z = q
    R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                  [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                  [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])
    return R  # columns: cam x (right), cam y (up), cam z (back)


def project(P, loc, R, lens):
    v = (np.asarray(P) - loc) @ R          # camera coords
    zc = -v[:, 2]
    k = lens / 18.0                         # 1 / tan(hfov/2)
    xn = v[:, 0] / zc * k
    yn = v[:, 1] / zc * k * (16 / 9)
    return np.stack([(xn + 1) / 2 * W, (1 - yn) / 2 * Hh], 1), zc


def raster(polys):
    im = Image.new("L", (W, Hh), 0)
    d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon([tuple(x) for x in p], fill=1)
    return np.array(im, bool)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("variants")
    ap.add_argument("letters")
    ap.add_argument("--frame", type=int, default=311)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    V = json.load(open(a.variants))
    Lw = json.load(open(a.letters))
    depth = Lw["depth_m"]
    res = {"frame": a.frame, "analysis_raster": [W, Hh], "variants": []}
    for v in V["variants"]:
        plan = json.load(open(v["plan"]))
        r = next(x for x in plan["frames"] if x["f"] == a.frame)
        loc, R, lens = np.array(r["loc"]), cam_basis(r["quat"]), r["lens"]
        row = {"lens": lens, "dist_m": v["dist_to_front_plane_m"], "letters": {}}
        tf = ts = 0
        allfront = np.zeros((Hh, W), bool)
        for n in Lw["names"]:
            fronts, sil = [], []
            for loop in Lw["outlines"][n]:
                F = np.array(loop, float)
                B = F + [0, depth, 0]
                pf, _ = project(F, loc, R, lens)
                pb, _ = project(B, loc, R, lens)
                fronts.append(pf)
                sil.append(pb)
                for i in range(len(F)):
                    j = (i + 1) % len(F)
                    sil.append(np.array([pf[i], pf[j], pb[j], pb[i]]))
            # front with holes (even-odd: holes are later loops)
            fm = raster(fronts[:1])
            for h in fronts[1:]:
                fm &= ~raster([h])
            sm = raster(sil) | fm
            side = sm & ~fm
            allfront |= fm
            cx = np.mean(np.array(Lw["outlines"][n][0])[:, 0])
            c3 = np.array([[cx, 0, 10.0]])
            pc, zc = project(c3, loc, R, lens)
            ang = math.degrees(math.atan(((pc[0, 0] / W) * 2 - 1) * 18 / lens))
            ys = np.where(fm.any(1))[0]
            row["letters"][n] = {"front_px": int(fm.sum()), "side_px": int(side.sum()),
                                 "side_over_front": round(float(side.sum() / max(fm.sum(), 1)), 3),
                                 "cap_px": int(ys.max() - ys.min() + 1) if len(ys) else 0,
                                 "back_over_front_scale": round(float(zc[0] / (zc[0] + depth)), 4),
                                 "view_angle_deg": round(ang, 2),
                                 "round_edge_stretch": round(1 / math.cos(math.radians(ang)) ** 2, 3)}
            tf += fm.sum(); ts += side.sum()
        xs = np.where(allfront.any(0))[0]
        row["word_width_frac"] = round(float((xs.max() - xs.min() + 1) / W), 4)
        row["side_over_front_word"] = round(float(ts / tf), 3)
        caps = [row["letters"][n]["cap_px"] for n in Lw["names"]]
        row["cap_px_spread"] = round(float((max(caps) - min(caps)) / np.mean(caps)), 4)
        res["variants"].append(row)
        print(lens, "word", row["word_width_frac"], "side/front", row["side_over_front_word"],
              {n: (row["letters"][n]["side_over_front"], row["letters"][n]["view_angle_deg"]) for n in Lw["names"]},
              "back/front", row["letters"]["I"]["back_over_front_scale"], "cap spread", row["cap_px_spread"])
    json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
