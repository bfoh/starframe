#!/usr/bin/env python3
"""When does a word made of fixed 3D letters become readable? Measured per frame.

For perspective reveals (OFFICIAL TIPSY TV Proof 01, 21 Nov 2026): the letters never move,
the camera does, and the word must stay unreadable until a planned moment, then read.
Whether a viewer reads it is a HUMAN question (the Director's unlabelled 24 fps viewing).
This script gives a repeatable GEOMETRIC PROXY so camera paths can be compared and tuned
before anyone watches: what share of each letter's front face is visible, how much of the
letter is in frame, how foreshortened it is, and how big it is on screen.

    python3 word_legibility.py ID_FRAMES_DIR TRACK.json LETTERS_WORLD.json --out OUT_BASE
        [--early-end 240] [--target 264] [--window 12] [--late-start 288]

Inputs: an ID pass (each letter's FRONT faces in red = code, BACK faces in green = code,
everything else black; exact codes: 1 sample, no filter, Standard view), the track.json
of the same camera, and the letters' front-face outlines in world space with their codes.

Per letter and frame (all MEASURED from the ID pixels and the projected outline):
  in_frame   share of its outline points inside the frame and in front of the camera
  unocc      visible front-face pixels / projected front-face area (clipped to the frame)
  aniso      sigma_min / sigma_max of the best affine map from the glyph plane to the screen
             (1 = seen square-on, 0 = edge-on)
  cap_px     screen height of the cap height (from the affine map)
  score      = ramp(in_frame, 0.4, 0.8) * ramp(unocc, 0.5, 0.85) * ramp(aniso, 0.15, 0.45)
               * ramp(cap_px / frame_h, 0.03, 0.08)
             (first version required in_frame >= 0.98: on TIPSY path v1 it called f239 unreadable while
             the frame plainly read "TIP" with the T and P partly cropped, 21 Nov 2026; corrected)
  mirror     the same score from the BACK faces (a word seen from behind reads mirrored)
Word score = min over letters (every letter must read); partial = longest run of adjacent
letters with score >= 0.5.

Checks (PRACTICE VALUES, set 21 Nov 2026 before any human calibration; INFERRED legibility):
  LEG-EARLY-WORD     max word score before --early-end <= 0.2
  LEG-EARLY-PARTIAL  (warn) no run of >= 2 adjacent readable letters before --early-end
  LEG-EARLY-MIRROR   max mirrored word score before --early-end <= 0.2
  LEG-FIRST          first frame of the first run of >= --window frames with word score >= 0.5,
                     within +-12 frames of --target
  LEG-LATE           word score >= 0.6 on every frame from --late-start to the end
"""
import argparse
import json
import pathlib
import sys

import numpy as np
from PIL import Image

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe.report import Report  # noqa: E402


def ramp(x, a, b):
    return float(np.clip((x - a) / (b - a), 0.0, 1.0))


def project_pts(M, P, lens, sensor, W, H):
    """World points (N,3) -> pixel coords (N,2) and depth (N,) (depth <= 0: behind camera)."""
    Minv = np.linalg.inv(M)
    Ph = np.hstack([P, np.ones((len(P), 1))]) @ Minv.T
    z = -Ph[:, 2]
    fx = lens / sensor
    with np.errstate(divide="ignore", invalid="ignore"):
        u = 0.5 + fx * Ph[:, 0] / z
        v = 0.5 + fx * (W / H) * Ph[:, 1] / z
    return np.stack([u * W, (1.0 - v) * H], axis=1), z


def area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))


def clip_rect(P, W, H):
    """Sutherland-Hodgman clip of polygon P to [0,W]x[0,H]."""
    def clip(poly, inside, inter):
        out = []
        n = len(poly)
        for i in range(n):
            a, b = poly[i - 1], poly[i]
            ia, ib = inside(a), inside(b)
            if ib:
                if not ia:
                    out.append(inter(a, b))
                out.append(b)
            elif ia:
                out.append(inter(a, b))
        return out
    poly = [tuple(p) for p in P]
    for axis, lim, keep_lo in ((0, 0.0, False), (0, W, True), (1, 0.0, False), (1, H, True)):
        if not poly:
            break
        def inside(p, axis=axis, lim=lim, keep_lo=keep_lo):
            return p[axis] <= lim if keep_lo else p[axis] >= lim

        def inter(a, b, axis=axis, lim=lim):
            t = (lim - a[axis]) / (b[axis] - a[axis])
            return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        poly = clip(poly, inside, inter)
    return np.array(poly) if len(poly) >= 3 else np.zeros((0, 2))


def densify(poly, step):
    P = np.asarray(poly, float)
    Q = np.vstack([P, P[:1]])
    out = []
    for a, b in zip(Q[:-1], Q[1:]):
        n = max(1, int(np.linalg.norm(b - a) / step))
        out.extend(a + (b - a) * (k / n) for k in range(n))
    return np.array(out)


def letter_metrics(M, lens, sensor, W, H, outline_polys, front_px, back_px):
    outer = np.asarray(outline_polys[0], float)
    step = (outer[:, 2].max() - outer[:, 2].min()) / 100.0
    outline_polys = [densify(p, step) for p in outline_polys]
    pts = np.vstack([np.asarray(p, float) for p in outline_polys])
    q, z = project_pts(M, pts, lens, sensor, W, H)
    ok = z > 1e-6
    inside = ok & (q[:, 0] >= 0) & (q[:, 0] <= W) & (q[:, 1] >= 0) & (q[:, 1] <= H)
    in_frame = float(inside.mean())
    res = {"in_frame": round(in_frame, 3), "front_px": int(front_px), "back_px": int(back_px)}
    if not ok.all():
        res.update(unocc=0.0, aniso=0.0, cap_px=0.0, score=0.0, mirror=0.0, behind_camera=True)
        return res
    # projected area, clipped to the frame (outer minus holes)
    A = 0.0
    off = 0
    for k, poly in enumerate(outline_polys):
        n = len(poly)
        qp = q[off:off + n]
        off += n
        a = area(clip_rect(qp, W, H))
        A += a if k == 0 else -a
    # affine map glyph plane (x, z) -> screen
    G = np.stack([pts[:, 0], pts[:, 2], np.ones(len(pts))], axis=1)
    sol, *_ = np.linalg.lstsq(G, q, rcond=None)
    Aff = sol[:2].T
    sv = np.linalg.svd(Aff, compute_uv=False)
    aniso = float(sv[-1] / max(sv[0], 1e-9))
    cap_m = float(outer[:, 2].max() - outer[:, 2].min())
    cap_px = float(np.linalg.norm(Aff @ np.array([0.0, cap_m])))
    unocc = float(front_px / A) if A > 1 else 0.0
    unocc_b = float(back_px / A) if A > 1 else 0.0
    base = ramp(in_frame, 0.4, 0.8) * ramp(aniso, 0.15, 0.45) * ramp(cap_px / H, 0.03, 0.08)
    res.update(unocc=round(min(unocc, 1.5), 3), aniso=round(aniso, 3), cap_px=round(cap_px, 1),
               score=round(base * ramp(unocc, 0.5, 0.85), 3), mirror=round(base * ramp(unocc_b, 0.5, 0.85), 3))
    return res


def run(frames_dir, track_path, letters_path, out, early_end=240, target=264, window=12, late_start=288):
    track = json.load(open(track_path))
    L = json.load(open(letters_path))
    names = L["names"]
    codes = L["id_codes"]
    cam = track["objects"]["Camera"]
    files = {int(p.stem[1:]): p for p in pathlib.Path(frames_dir).glob("f*.png")}
    rows = []
    for i, f in enumerate(track["frames"]):
        if f not in files:
            continue
        a = np.asarray(Image.open(files[f]).convert("RGB")).astype(int)
        H, W = a.shape[:2]
        M = np.array(cam["matrix"][i], float).reshape(4, 4)
        lens = cam["lens"][i] if isinstance(cam["lens"], list) else cam["lens"]
        sw = cam["sensor_width"][i] if isinstance(cam["sensor_width"], list) else cam["sensor_width"]
        per = {}
        for n in names:
            c = codes[n]
            fpx = int((np.abs(a[..., 0] - c) <= 3).sum() - ((np.abs(a[..., 0] - c) <= 3) & (a[..., 1] > 3)).sum())
            bpx = int(((np.abs(a[..., 1] - c) <= 3) & (a[..., 0] <= 3)).sum())
            per[n] = letter_metrics(M, lens, sw, W, H, L["outlines"][n], fpx, bpx)
        sc = [per[n]["score"] for n in names]
        mi = [per[n]["mirror"] for n in names]
        run_len, best = 0, 0
        for s in sc:
            run_len = run_len + 1 if s >= 0.5 else 0
            best = max(best, run_len)
        rows.append({"frame": f, "word": round(min(sc), 3), "mirror_word": round(min(mi), 3),
                     "readable_letters": int(sum(s >= 0.5 for s in sc)), "longest_run": best, "letters": per})
    rep = Report("Word legibility proxy (fixed 3D letters, moving camera)", str(frames_dir))
    if not rows:
        rep.check("LEG-FRAMES", 0, ">=", 1, "no ID frames found")
        rep.write(out)
        return rep, rows
    fr = [r["frame"] for r in rows]
    early = [r for r in rows if r["frame"] < early_end]
    if early:
        e = max(early, key=lambda r: r["word"])
        rep.check("LEG-EARLY-WORD", e["word"], "<=", 0.2, f"highest word score before f{early_end} (at f{e['frame']})")
        p = max(early, key=lambda r: r["longest_run"])
        rep.check("LEG-EARLY-PARTIAL", p["longest_run"], "<=", 1,
                  f"longest run of adjacent readable letters before f{early_end} (at f{p['frame']}): a partial word",
                  severity="warn")
        m = max(early, key=lambda r: r["mirror_word"])
        rep.check("LEG-EARLY-MIRROR", m["mirror_word"], "<=", 0.2, f"mirrored word score before f{early_end} (f{m['frame']})")
    first = None
    step = (fr[1] - fr[0]) if len(fr) > 1 else 1
    need = max(1, int(np.ceil(window / step)))
    for k in range(len(rows)):
        seg = rows[k:k + need]
        if len(seg) == need and all(r["word"] >= 0.5 for r in seg):
            first = rows[k]["frame"]
            break
    rep.check("LEG-FIRST", first, "in", [target - 12, target + 12],
              f"first frame of a run of >= {window} frames with word score >= 0.5 (sampled every {step}; None = never)")
    late = [r for r in rows if r["frame"] >= late_start]
    if late:
        lo = min(late, key=lambda r: r["word"])
        rep.check("LEG-LATE", lo["word"], ">=", 0.6, f"lowest word score from f{late_start} (at f{lo['frame']})")
    rep.note("PROXY, not a reading test: thresholds are practice values (21 Nov 2026) to be calibrated against "
             "the Director's and independent viewers' unlabelled 24 fps viewing. A letter cropped by the frame scores 0 "
             "even if a viewer could guess it; italic and bold shapes may read at steeper angles than the ramp assumes.")
    rep.write(out)
    with open(out + "_frames.json", "w") as fh:
        json.dump(rows, fh)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fps = track.get("fps", 24)
        t = np.array(fr) / fps
        fig, ax = plt.subplots(2, 1, figsize=(10, 5.5), sharex=True)
        ax[0].plot(t, [r["word"] for r in rows], "k-", lw=2, label="word score (min of letters)")
        ax[0].plot(t, [r["mirror_word"] for r in rows], "m--", lw=1, label="mirrored word score")
        for n, col in zip(names, ["#d62728", "#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd"]):
            ax[0].plot(t, [r["letters"][n]["score"] for r in rows], color=col, lw=0.8, alpha=0.8, label=n)
        ax[0].axhline(0.5, color="grey", lw=0.5)
        ax[0].axhline(0.2, color="grey", lw=0.5, ls=":")
        ax[0].set_ylabel("score (proxy)")
        ax[0].legend(fontsize=7, ncol=4, loc="upper left")
        ax[1].step(t, [r["readable_letters"] for r in rows], "k-", where="mid", label="letters readable")
        ax[1].step(t, [r["longest_run"] for r in rows], "r-", where="mid", label="longest adjacent run")
        ax[1].set_ylabel("letters")
        ax[1].set_xlabel("global time (s)")
        ax[1].legend(fontsize=7)
        for a_ in ax:
            for x, lab in ((early_end / fps, "10 s"), (target / fps, "11 s"), (late_start / fps, "12 s")):
                a_.axvline(x, color="#888", lw=0.7, ls="--")
        ax[0].set_title("Legibility proxy (INFERRED from geometry; not a human reading test)")
        fig.tight_layout()
        fig.savefig(out + "_plot.png", dpi=110)
        plt.close(fig)
    except ImportError:
        rep.note("matplotlib missing: no plot")
    return rep, rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("frames")
    ap.add_argument("track")
    ap.add_argument("letters")
    ap.add_argument("--out", required=True)
    ap.add_argument("--early-end", type=int, default=240)
    ap.add_argument("--target", type=int, default=264)
    ap.add_argument("--window", type=int, default=12)
    ap.add_argument("--late-start", type=int, default=288)
    a = ap.parse_args()
    r, rows = run(a.frames, a.track, a.letters, a.out, a.early_end, a.target, a.window, a.late_start)
    for row in rows:
        print(f"f{row['frame']}: word {row['word']:.2f} mirror {row['mirror_word']:.2f} readable "
              f"{row['readable_letters']} run {row['longest_run']}  " +
              " ".join(f"{n}:{row['letters'][n]['score']:.2f}/{row['letters'][n]['in_frame']:.2f}/"
                       f"{row['letters'][n]['aniso']:.2f}/{row['letters'][n]['unocc']:.2f}" for n in row["letters"]))
    print("PASS" if r.passed else "FAIL", a.out)
    sys.exit(0 if r.passed else 1)
