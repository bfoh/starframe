#!/usr/bin/env python3
"""Geometry views QC for a 3D emblem (pure numpy/PIL), from the orthographic
face-class renders of emblem_reveal.inspection(): red = front faces (incl.
front bevel), green = side walls, blue = back faces (incl. back bevel).

    python3 view_qc.py DIR --out OUT_BASE [--front 0 --tq 35 --side 90 --rear 180]

Checks (MEASURED):
  VIEW-COVERAGE       every view shows the subject (0.1-95 % of the frame)
  VIEW-FRONT-WALLS    wall pixels in the front view <= 0.5 % of the emblem
                      (front faces coplanar; nothing leaks round the edge)
  VIEW-REAR-MIRROR    rear silhouette mirrored == front silhouette, IoU >= 0.99
                      (no part hangs off the back; the sculpture is whole)
  VIEW-REAR-FINISH    back-face pixels in the rear view >= 90 % (a designed,
                      bevelled back, not open or inverted geometry)
  VIEW-3Q-THICKNESS   wall share in the three-quarter view 5-40 % (WARN):
                      below, it reads as a cut-out; above, as a slab
                      (design range, practice note: not from a source)
  VIEW-SIDE-PROFILE   side-view width / height >= 0.08 (WARN): paper-thin
                      profiles are what the audits call "flat extrusions"
"""
import argparse
import pathlib
import sys

import numpy as np
from PIL import Image

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe.report import Report  # noqa: E402


def classes(path):
    a = np.asarray(Image.open(path).convert("RGBA"), float) / 255.0
    # subject = opaque AND lit: an RGB file has no alpha, and a blank frame must not
    # count as "all subject" (v1 passed VIEW-SIDE-PROFILE on an empty render)
    m = (a[..., 3] > 0.5) & (a[..., :3].max(axis=2) > 0.2)
    cls = np.argmax(a[..., :3], axis=2)          # 0 front, 1 wall, 2 back
    n = max(1, m.sum())
    frac = [float(((cls == k) & m).sum() / n) for k in range(3)]
    return m, frac


def run(d, out, front=0, tq=35, side=90, rear=180):
    d = pathlib.Path(d)
    f = lambda y: d / f"classes_yaw{int(y):03d}.png"  # noqa: E731
    rep = Report("Emblem geometry views (orthographic face classes)", str(d))
    mf, ff = classes(f(front))
    mr, fr = classes(f(rear))
    mt, ft = classes(f(tq))
    ms, _ = classes(f(side))
    cov = {y: float(mm.mean()) for y, mm in ((front, mf), (tq, mt), (side, ms), (rear, mr))}
    bad = {y: round(c, 4) for y, c in cov.items() if not (0.001 <= c <= 0.95)}   # a side view of a thin part can be ~0.3 %
    rep.check("VIEW-COVERAGE", bad, "empty", None, "every view shows the subject (0.1-95 % of the frame); "
              "an empty or blank view makes the other checks meaningless")
    rep.check("VIEW-FRONT-WALLS", round(ff[1], 5), "<=", 0.005, "front faces coplanar, nothing leaks round the edge")
    flip = mr[:, ::-1]
    iou = float((flip & mf).sum() / max(1, (flip | mf).sum()))
    rep.check("VIEW-REAR-MIRROR", round(iou, 5), ">=", 0.99, "the rear is the mirror of the front: nothing missing or hanging off")
    rep.check("VIEW-REAR-FINISH", round(fr[2], 4), ">=", 0.90, "a designed, bevelled back")
    rep.check("VIEW-3Q-THICKNESS", round(ft[1], 4), "in", [0.05, 0.40],
              "thickness reads at three-quarter without becoming a slab (design range)", severity="warn")
    ys, xs = np.nonzero(ms)
    ratio = float((xs.max() - xs.min() + 1) / (ys.max() - ys.min() + 1)) if len(xs) else 0.0
    rep.check("VIEW-SIDE-PROFILE", round(ratio, 4), ">=", 0.08, "not a paper-thin cut-out", severity="warn")
    rep.note(f"class shares front/wall/back: front view {[round(x, 3) for x in ff]}, three-quarter "
             f"{[round(x, 3) for x in ft]}, rear {[round(x, 3) for x in fr]}")
    rep.write(out)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--front", type=int, default=0)
    ap.add_argument("--tq", type=int, default=35)
    ap.add_argument("--side", type=int, default=90)
    ap.add_argument("--rear", type=int, default=180)
    a = ap.parse_args()
    r = run(a.dir, a.out, a.front, a.tq, a.side, a.rear)
    print("PASS" if r.passed else "FAIL", a.out)
    sys.exit(0 if r.passed else 1)
