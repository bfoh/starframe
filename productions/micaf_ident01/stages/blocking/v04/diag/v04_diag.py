"""v04 diagnostics: second measurements beside three recorded plan checks that, on inspection, measure something else.

They do NOT replace the recorded checks (plan_qc.json keeps its PASS/FAIL); they say what the frames show.
  1. PLAN-FACE-SAT counts the white cut (and its glow) inside the block mask. Here: the same rule on the block MINUS the
     cut (near-white pixels of the reference frame, dilated 2 px).
  2. PLAN-BAR-ONEBYONE counts connected components at luma > 40; a fading bar breaks into 1 px specks at that threshold.
     Here: the same count after a 1 px dilation, and components of >= 6 px.
  3. Lit share (luma > 40) per frame f146-162, and the exit glow's mean colour.

    python3 diag/v04_diag.py VDIR [VDIR_OLD ...]      -> prints, and writes VDIR/diag/v04_diag.json
"""
import json
import sys

import numpy as np
from PIL import Image
from scipy import ndimage


def load(v, f):
    return np.asarray(Image.open(f"{v}/frames/f{f:04d}.png").convert("RGB")).astype(float)


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def sat_val(a):
    mx, mn = a.max(2), a.min(2)
    return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0.0), mx


def face_sat(v):
    out = {}
    for ref, frames in ((80, range(44, 81)), (330, range(337, 351))):
        s, val = sat_val(load(v, ref))
        face = (val >= 40) & ~ndimage.binary_dilation((s < 0.25) & (val >= 200), iterations=2)
        rows = []
        for f in frames:
            s2, v2 = sat_val(load(v, f))
            m = face & (v2 >= 40)
            n = int(m.sum())
            rows.append([f, n, round(float(np.median(s2[m])), 3) if n >= 30 else None])
        out[f"ref{ref}"] = {"face_px": int(face.sum()), "rows": rows,
                            "fails": [r for r in rows if r[2] is not None and r[2] < 0.6]}
    return out


def one_by_one(v):
    rows = []
    for f in range(166, 181):
        m = luma(load(v, f)) > 40
        lab, n = ndimage.label(m)
        sz = np.array(ndimage.sum(m, lab, range(1, n + 1))) if n else np.array([])
        rows.append([f, int(n), int((sz >= 6).sum()), int(ndimage.label(ndimage.binary_dilation(m, iterations=1))[1])])
    drops = lambda k: max(rows[i][k] - rows[i + 1][k] for i in range(len(rows) - 1))
    return {"rows_f_raw_ge6_dilated": rows, "largest_drop": {"raw": drops(1), "ge6": drops(2), "dilated": drops(3)}}


def lit_share(v):
    return [[f, round(float((luma(load(v, f)) > 40).mean()), 3)] for f in range(146, 163)]


def exit_glow(v):
    out = []
    for f in range(346, 352):
        a = load(v, f)
        m = (luma(a) > 8) & (luma(a) < 60)
        out.append([f, int(m.sum()), [round(x, 1) for x in a[m].mean(0)] if m.any() else None])
    return out


if __name__ == "__main__":
    res = {}
    for v in sys.argv[1:]:
        res[v] = {"face_sat_faces_only": face_sat(v), "one_by_one": one_by_one(v), "lit_share_f146_162": lit_share(v),
                  "exit_glow_rgb": exit_glow(v)}
        r = res[v]
        print("==", v)
        print(" faces-only sat fails:", {k: x["fails"] for k, x in r["face_sat_faces_only"].items()})
        print(" one-by-one largest drop:", r["one_by_one"]["largest_drop"])
        print(" dilated counts f166-180:", [x[3] for x in r["one_by_one"]["rows_f_raw_ge6_dilated"]])
        ls = [x[1] for x in r["lit_share_f146_162"]]
        print(" lit share f146-162:", ls, "| mean f148-158:", round(float(np.mean(ls[2:13])), 3))
        print(" exit glow:", r["exit_glow_rgb"])
    json.dump(res, open(f"{sys.argv[1]}/diag/v04_diag.json", "w"), indent=1)
