#!/usr/bin/env python3
"""Camera-path plots from a track.json (system python, numpy + Pillow; no matplotlib).

    python3 camera_plot.py TRACK.json --out OUT_BASE [--camera NAME] [--subject NAME]
        [--every 12] [--marks 73,121] [--title TEXT] [--static NAME ...]

Writes
  OUT_BASE_path.png   top view (X right, Y up) and side view (camera path's main
                      horizontal axis / Z), both at EQUAL scale with a metre grid:
                      camera path (blue), camera every N frames with its aim line
                      (orange, drawn to the subject distance), subject path (green),
                      other exported objects as grey dots, marks (joins / cuts) red.
  OUT_BASE_speed.png  camera speed (m/s); view angular speed (deg/s) with the RED
                      7 s limit HFOV/7 for each frame's lens (dashed red); and, when
                      the track 'extra' holds them, subject screen height (% of frame
                      height) and focus distance (m) / f-stop; with --static, the
                      screen speed (%W/s) of those layers against 14.3 %W/s (7 s/width).
Marks default to track extra['marks'] (join or cut frames).
"""
import argparse
import json
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe import motion as M  # noqa: E402

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from camera_qc import layer_screen_speed  # noqa: E402

BG, INK, GRID = (250, 250, 248), (30, 30, 30), (226, 226, 222)
CAM, AIM, SUBJ, OTHER, MARK, LIMIT = (50, 110, 210), (235, 130, 40), (40, 150, 90), (160, 160, 160), (200, 50, 50), (210, 60, 60)


def _nice_step(span):
    for s in (0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100):
        if span / s <= 12:
            return s
    return 200


class View:
    """Equal-scale world->pixel mapping for one panel."""

    def __init__(self, box, pts, pad=0.08):
        self.l, self.t, self.r, self.b = box
        P = np.asarray(pts, float)
        lo, hi = P.min(axis=0), P.max(axis=0)
        span = np.maximum(hi - lo, 0.5)
        lo, hi = lo - span * pad, hi + span * pad
        sx = (self.r - self.l) / (hi[0] - lo[0])
        sy = (self.b - self.t) / (hi[1] - lo[1])
        self.s = min(sx, sy)
        cx, cy = (lo + hi) / 2
        self.cx, self.cy = cx, cy
        self.lo = (cx - (self.r - self.l) / 2 / self.s, cy - (self.b - self.t) / 2 / self.s)
        self.hi = (cx + (self.r - self.l) / 2 / self.s, cy + (self.b - self.t) / 2 / self.s)

    def __call__(self, x, y):
        return (self.l + (x - self.lo[0]) * self.s, self.b - (y - self.lo[1]) * self.s)

    def inside(self, x, y):
        return self.lo[0] <= x <= self.hi[0] and self.lo[1] <= y <= self.hi[1]

    def grid(self, d, xlabel, ylabel):
        step = _nice_step(max(self.hi[0] - self.lo[0], self.hi[1] - self.lo[1]))
        x = math.ceil(self.lo[0] / step) * step   # ticks inside the panel only
        while x <= self.hi[0]:
            px, _ = self(x, 0)
            d.line([px, self.t, px, self.b], fill=GRID)
            d.text((px + 2, self.b - 12), f"{x:g}", fill=(120, 120, 120))
            x += step
        y = math.ceil(self.lo[1] / step) * step
        while y <= self.hi[1]:
            _, py = self(0, y)
            d.line([self.l, py, self.r, py], fill=GRID)
            d.text((self.l + 2, py - 11), f"{y:g}", fill=(120, 120, 120))
            y += step
        d.rectangle([self.l, self.t, self.r, self.b], outline=(190, 190, 190))
        d.text((self.r - 160, self.t + 4), f"{xlabel} / {ylabel}  grid {step:g} m", fill=(90, 90, 90))


def _dot(d, p, r, col):
    d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)


def path_png(tr, cam, subject, every, marks, out, title):
    o = tr["objects"][cam]
    Ms = np.array(o["matrix"], float).reshape(-1, 4, 4)
    pos, fwd = Ms[:, :3, 3], -Ms[:, :3, 2]
    frames = tr["frames"]
    subj = None
    if subject and subject in tr["objects"]:
        so = tr["objects"][subject]
        subj = np.array(so["center"], float) if so.get("center") else np.array(so["matrix"], float).reshape(-1, 4, 4)[:, :3, 3]
    if subj is not None:
        L = np.linalg.norm(subj - pos, axis=1)
    else:
        L = np.full(len(pos), 0.25 * max(1.0, float(np.ptp(pos, axis=0).max())))
    tips = pos + fwd * L[:, None]
    others = {}
    for n, ob in tr["objects"].items():
        if n in (cam, subject) or ob.get("type") == "CAMERA" or not ob.get("center"):
            continue
        others[n] = np.array(ob["center"][0], float)
    for n, ob in tr["objects"].items():
        if ob.get("type") == "CAMERA" and n != cam:
            others[n + " (camera)"] = np.array(ob["matrix"][0], float).reshape(4, 4)[:3, 3]
    core = [pos, tips] + ([subj] if subj is not None else [])
    # side-view axis: main horizontal axis of the camera path (or of its view)
    xy = pos[:, :2] - pos[:, :2].mean(axis=0)
    if np.ptp(xy, axis=0).max() > 0.2:
        _, _, vt = np.linalg.svd(xy, full_matrices=False)
        ax = vt[0]
    else:
        f = fwd[:, :2].mean(axis=0)
        ax = f / (np.linalg.norm(f) + 1e-12)
    if np.dot(ax, (pos[-1, :2] - pos[0, :2])) < 0 or (np.ptp(xy, axis=0).max() <= 0.2 and ax[np.argmax(np.abs(ax))] < 0):
        ax = -ax

    def side(p):
        p = np.atleast_2d(p)
        return np.stack([p[:, :2] @ ax, p[:, 2]], axis=1)
    W, H = 1500, 680
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((12, 8), title, fill=INK)
    d.text((12, 24), "blue: camera path (dots every %d frames, frame no.)   orange: aim line to subject distance   "
           "green: subject   grey: other objects   red: marks (joins / cuts)" % every, fill=(80, 80, 80))
    top = View((20, 50, W // 2 - 10, H - 20), np.concatenate([c[:, :2] for c in core]))
    sv = View((W // 2 + 10, 50, W - 20, H - 20), np.concatenate([side(c) for c in core] + [np.array([[0, 0]])]))
    top.grid(d, "X", "Y (top view)")
    sv.grid(d, "along (%.2f, %.2f)" % tuple(ax), "Z (side view)")
    _, gz = sv(0, 0)
    d.line([sv.l, gz, sv.r, gz], fill=(150, 120, 90), width=2)
    for view, proj in ((top, lambda p: np.atleast_2d(p)[:, :2]), (sv, side)):
        for n, p in others.items():
            q = proj(p)[0]
            if view.inside(*q):
                _dot(d, view(*q), 2.5, OTHER)
        if subj is not None:
            sp = proj(subj)
            d.line([view(*q) for q in sp], fill=SUBJ, width=3)
            _dot(d, view(*sp[0]), 4, SUBJ)
            _dot(d, view(*sp[-1]), 6, SUBJ)
        cp = proj(pos)
        tp = proj(tips)
        idx = list(range(0, len(pos), every))
        if idx[-1] != len(pos) - 1:
            idx.append(len(pos) - 1)
        for i in idx:
            d.line([view(*cp[i]), view(*tp[i])], fill=AIM, width=1)
        d.line([view(*q) for q in cp], fill=CAM, width=3)
        for i in idx:
            pp = view(*cp[i])
            _dot(d, pp, 3.5, CAM)
            d.text((pp[0] + 4, pp[1] + 2), str(frames[i]), fill=(40, 60, 120))
        for m in marks:
            if m in frames:
                pp = view(*cp[frames.index(m)])
                d.ellipse([pp[0] - 7, pp[1] - 7, pp[0] + 7, pp[1] + 7], outline=MARK, width=2)
    im.save(out)
    return out


def _panel(d, box, xs, series, label, marks, hlines=()):
    l, t, r, b = box
    d.rectangle([l, t, r, b], outline=(200, 200, 200))
    vals = [v for _, ys, _ in series for v in ys if v is not None and np.isfinite(v)]
    vals += [v for _, ys in hlines for v in ys if v is not None and np.isfinite(v)]
    if not vals:
        d.text((l + 5, t + 5), label + ": no data", fill=(120, 0, 0))
        return
    lo, hi = min(0.0, min(vals)), max(vals)
    hi = hi if hi - lo > 1e-12 else lo + 1
    x0, x1 = min(xs), max(xs)

    def P(x, y):
        return l + (x - x0) / max(x1 - x0, 1) * (r - l), b - (y - lo) / (hi - lo) * (b - t)
    for m in marks:
        if x0 <= m <= x1:
            xm, _ = P(m, lo)
            for yy in range(int(t), int(b), 6):
                d.line([xm, yy, xm, yy + 3], fill=MARK)
    for name, ys in hlines:
        pts = [P(x, y) for x, y in zip(xs, ys) if y is not None and np.isfinite(y)]
        for a, c in zip(pts[::2], pts[1::2]):
            d.line([a, c], fill=LIMIT, width=1)
    for name, ys, col in series:
        pts = [P(x, y) for x, y in zip(xs, ys) if y is not None and np.isfinite(y)]
        if len(pts) > 1:
            d.line(pts, fill=col, width=2)
    d.text((l + 5, t - 15), label, fill=INK)
    d.text((l - 55, t - 2), f"{hi:.3g}", fill=(90, 90, 90))
    d.text((l - 55, b - 10), f"{lo:.3g}", fill=(90, 90, 90))
    d.text((l, b + 3), f"{x0:g}", fill=(90, 90, 90))
    d.text((r - 60, b + 3), f"{x1:g} frame", fill=(90, 90, 90))


def speed_png(tr, cam, subject, marks, out, title, static=None):
    cm = M.camera_metrics(tr, cam)
    xs = cm["frames"]
    limit = [h / 7.0 for h in cm["hfov_deg"]]
    panels = [("camera speed (m/s)", [("speed", cm["speed"], CAM)], []),
              ("view angular speed (deg/s); dashed red = RED 7 s limit HFOV/7",
               [("ang", cm["ang_speed_deg_s"], AIM)], [("limit", limit)])]
    ex = tr.get("extra") or {}
    if ex.get("framing_h"):
        fh = [None if v is None else 100 * v for v in ex["framing_h"]]
        last = next((v for v in reversed(fh) if v is not None), None)
        tgt = ex.get("target_frac")
        panels.append((f"{ex.get('framing_of', 'subject')} screen height (% of frame height, shown up to 200 %); "
                       f"last frame {last:.2f} %" + (f", target {100 * tgt:.1f} %" if tgt else ""),
                       [("h", [None if v is None else min(v, 200.0) for v in fh], SUBJ)],
                       [("target", [100 * tgt] * len(xs))] if tgt else []))
    if ex.get("focus_distance"):
        panels.append(("focus distance (m, blue) and f-stop (orange)",
                       [("focus", ex["focus_distance"], CAM), ("fstop", ex["fstop"], AIM)], []))
    if static:
        cols = [(120, 120, 120), (40, 150, 90), (200, 70, 160), (90, 90, 200), (60, 160, 180)]
        names = [n for n in static if n in tr["objects"]]
        panels.append(("static layers " + ", ".join(f"{n}" for n in names) +
                       ": screen speed (%W/s); dashed = 14.3 %W/s (7 s per width)",
                       [(n, layer_screen_speed(tr, cam, n), cols[k % len(cols)]) for k, n in enumerate(names)],
                       [("limit", [100 / 7.0] * len(xs))]))
    row = 170
    W, H = 1100, 40 + row * len(panels)
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((10, 8), title, fill=INK)
    for k, (label, series, hl) in enumerate(panels):
        top = 40 + k * row
        _panel(d, (70, top + 18, W - 20, top + row - 22), xs, series, label, marks, hl)
    im.save(out)
    return out


def run(track, out, camera=None, subject=None, every=12, marks=None, title=None, static=None):
    tr = M.load_track(track)
    cam = camera or next(k for k, v in tr["objects"].items() if v.get("type") == "CAMERA")
    ex = tr.get("extra") or {}
    if marks is None:
        marks = ex.get("marks", [])
    if subject is None:
        subject = ex.get("subject")
    title = title or f"{pathlib.Path(track).parent.name}  camera {cam}"
    return (path_png(tr, cam, subject, every, marks, out + "_path.png", title),
            speed_png(tr, cam, subject, marks, out + "_speed.png", title, static))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("track")
    ap.add_argument("--out", required=True)
    ap.add_argument("--camera")
    ap.add_argument("--subject")
    ap.add_argument("--every", type=int, default=12)
    ap.add_argument("--marks", help="comma-separated frames (default: track extra['marks'])")
    ap.add_argument("--title")
    ap.add_argument("--static", nargs="+")
    a = ap.parse_args()
    mk = [int(x) for x in a.marks.split(",")] if a.marks else None
    for p in run(a.track, a.out, a.camera, a.subject, a.every, mk, a.title, a.static):
        print(p)
