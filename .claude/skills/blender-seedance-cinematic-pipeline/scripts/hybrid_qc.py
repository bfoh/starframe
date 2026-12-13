#!/usr/bin/env python3
"""Side-by-side technical QC of a GENERATED clip against the BLENDER proof it was guided by (system python 3).

    python3 hybrid_qc.py --blender SRC --generated SRC --identity-masks DIR --out OUT_BASE [--fps 24] [--sbs]

SRC: PNG directory or video. Masks: the kit's 06_masks/identity (mNNNN.png, white = identity-critical pixels).
The generated clip is scaled to the Blender size and aligned by frame index (a length difference is reported).

Measured checks (the Director's Phase 8 items 1, 4, 5, 6, 7; the rest are artistic and listed as NOT MEASURED):
  HQ-LENGTH          frame-count difference                                  FAIL > 0.4 s (Seedance edit tolerance)
  HQ-CAMERA          per-frame shift of the SET (median phase correlation of textured tiles off the identity, %W):
                     p95 |difference|  PASS <= 0.30 %W/frame, WARN <= 0.60, else FAIL
  HQ-IDENTITY        outline drift of the identity: along the outline normals, the position of the strongest luma
                     step in the generated frame minus that in the Blender frame, median per 16 px cell (px at the
                     Blender size); per-frame p95 over cells, worst frame: PASS <= 0.5 px, WARN <= 1.0 px, else FAIL. (Replaced an Otsu-IoU
                     ratio on 22 Nov 2026: on the TIPSY pilot it PASSED a 2.5 px breathing warp at 0.9895 and WARNED
                     on an exact composite at 0.935, because its threshold depended on the pixels around the letters.)
  HQ-IDENTITY-IOU    the old Otsu-IoU ratio, kept for information only (WARN < 0.93, never FAIL)
  HQ-IDENTITY-TONE   mean |luma difference| inside the eroded identity mask     WARN > 0.08
  HQ-FLICKER         p99 |second difference| of region mean luma, generated vs Blender: FAIL > 3x Blender + 0.004
  HQ-LIGHT-CONT      correlation of the identity-region luma curves             WARN < 0.80
It never says a result is good. A PASS means the generated clip did not measurably break the Blender proof.
"""
import argparse
import pathlib
import subprocess
import sys

import numpy as np
from scipy import ndimage

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hybrid_io as io  # noqa: E402


def shift(a, b):
    """Translation of b relative to a (pixels, sub-pixel), Hann-windowed phase correlation."""
    h, w = a.shape
    win = np.outer(np.hanning(h), np.hanning(w))
    A, B = np.fft.fft2((a - a.mean()) * win), np.fft.fft2((b - b.mean()) * win)   # mean removed: brightness flicker is not motion
    R = A.conj() * B
    R /= np.abs(R) + 1e-9
    r = np.fft.ifft2(R).real
    y, x = np.unravel_index(np.argmax(r), r.shape)

    def sub(c, n, get):
        l, m, rr = get((c - 1) % n), get(c), get((c + 1) % n)
        d = l - 2 * m + rr
        return c + (0.5 * (l - rr) / d if abs(d) > 1e-12 else 0.0)
    fy = sub(y, h, lambda i: r[i, x])
    fx = sub(x, w, lambda i: r[y, i])
    if fy > h / 2:
        fy -= h
    if fx > w / 2:
        fx -= w
    return fx, fy


def set_shift(a, b, mask, tile=40):
    """Median shift of the textured tiles that do not touch the mask (pixels of the small image)."""
    h, w = a.shape
    out = []
    for y in range(0, h - tile + 1, tile // 2):
        for x in range(0, w - tile + 1, tile // 2):
            if mask[y:y + tile, x:x + tile].mean() > 0.02:
                continue
            ta, tb = a[y:y + tile, x:x + tile], b[y:y + tile, x:x + tile]
            if ta.std() < 0.004 or tb.std() < 0.004:
                continue
            out.append(shift(ta, tb))
    if not out:
        return shift(a, b)
    o = np.array(out)
    return float(np.median(o[:, 0])), float(np.median(o[:, 1]))


def small(l, width=320):
    h, w = l.shape
    k = max(1, w // width)
    return l[: h // k * k, : w // k * k].reshape(h // k, k, w // k, k).mean(axis=(1, 3)), k


def otsu(v):
    hist, edges = np.histogram(v, bins=128, range=(0, 1))
    p = hist / max(hist.sum(), 1)
    c = edges[:-1] + (edges[1] - edges[0]) / 2
    w0 = np.cumsum(p)
    m0 = np.cumsum(p * c)
    mt = m0[-1]
    w1 = 1 - w0
    with np.errstate(divide="ignore", invalid="ignore"):
        s = (mt * w0 - m0) ** 2 / (w0 * w1)
    s[~np.isfinite(s)] = 0
    return c[int(np.argmax(s))]


def identity_iou(l, m):
    if m.sum() < 0.005 * m.size:
        return None
    pad = max(3, int(0.03 * (np.ptp(np.nonzero(m)[0]) + 1)))
    ys, xs = np.nonzero(ndimage.binary_dilation(m, iterations=pad))
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    roi, mm = l[y0:y1, x0:x1], m[y0:y1, x0:x1]
    t = otsu(roi)
    best = 0.0
    for b in (roi > t, roi <= t):
        u = (b | mm).sum()
        best = max(best, (b & mm).sum() / u if u else 0.0)
    return best


def _edge_pos(sl, pts, nrm, R=3.5, step=0.25):
    """Sub-pixel position (px along the normal) of the strongest luma step near each outline point (sl pre-smoothed)."""
    s = np.arange(-R, R + step / 2, step)
    prof = ndimage.map_coordinates(sl, [pts[:, :1] + nrm[:, :1] * s, pts[:, 1:] + nrm[:, 1:] * s], order=1, mode="nearest")
    g = np.abs(np.gradient(prof, axis=1))
    k = np.argmax(g, axis=1)
    idx = np.clip(k[:, None] + np.arange(-4, 5)[None], 0, len(s) - 1)    # +-1 px around the peak
    w = np.take_along_axis(g, idx, 1)
    w = np.clip(w - 0.5 * g.max(axis=1, keepdims=True), 0, None)          # upper half of the peak only
    pos = (w * s[idx]).sum(1) / np.maximum(w.sum(1), 1e-12)
    return pos, g.max(axis=1)


def identity_drift(lb, lg, m, cell=16):
    """Displacement (px) of the identity outline in lg relative to lb. At every 2nd outline pixel the luma profile is
    sampled along the outline normal (+-3.5 px) in both frames and the strongest step located; differences are
    median-pooled per 16 px cell (a breathing or sliding letter moves coherently, pixel noise does not). Returns one
    |median| per cell. Points where the Blender frame has no clear step (< 0.02 luma/px) are skipped.
    (A phase-correlation version failed on a noisy plate around an exact identity: 14 px false drift, 22 Nov 2026.)"""
    if m.sum() < 0.0005 * m.size:
        return []
    edge = m ^ ndimage.binary_erosion(m)
    ys, xs = np.nonzero(edge)
    ys, xs = ys[::2], xs[::2]
    sm = ndimage.gaussian_filter(m.astype(np.float32), 1.5)
    gy, gx = np.gradient(sm)
    n = np.stack([gy[ys, xs], gx[ys, xs]], 1)
    nn = np.linalg.norm(n, axis=1)
    ok = nn > 1e-3
    pts, n = np.stack([ys, xs], 1)[ok].astype(np.float64), n[ok] / nn[ok, None]
    if not len(pts):
        return []
    pb, sb = _edge_pos(ndimage.gaussian_filter(lb, 1.0), pts, n)
    pg, _ = _edge_pos(ndimage.gaussian_filter(lg, 1.0), pts, n)
    keep = sb >= 0.02
    d, cells = (pg - pb)[keep], (pts[keep] // cell).astype(np.int64)
    if not len(d):
        return []
    key = cells[:, 0] * 100000 + cells[:, 1]
    return [abs(float(np.median(d[key == k]))) for k in np.unique(key) if (key == k).sum() >= 3]


def second_diff_p99(x):
    x = np.asarray(x, float)
    return float(np.percentile(np.abs(x[2:] - 2 * x[1:-1] + x[:-2]), 99)) if len(x) > 2 else 0.0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--blender", required=True)
    ap.add_argument("--generated", required=True)
    ap.add_argument("--identity-masks", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=float, default=24.0)
    ap.add_argument("--sbs", action="store_true", help="also write OUT_sbs.mp4 (Blender | generated)")
    a = ap.parse_args(argv)
    B = io.read_seq(a.blender)
    H, W = B[0].shape[:2]
    G = io.read_seq(a.generated, size=(W, H))
    M = [io.load_png(p, "L") > 0.5 for p in io.png_list(a.identity_masks)]
    n = min(len(B), len(G), len(M))
    rows, checks = [], []

    def add(cid, res, value, rule):
        checks.append({"id": cid, "result": res, "value": value, "rule": rule})
    dlen = (len(G) - len(B)) / a.fps
    add("HQ-LENGTH", "PASS" if abs(dlen) <= 0.4 else "FAIL", {"blender": len(B), "generated": len(G), "diff_s": round(dlen, 3)}, "|diff| <= 0.4 s")
    sb, sg = [(0.0, 0.0)], [(0.0, 0.0)]
    prev = None
    for i in range(n):
        lb, lg = io.luma(B[i]), io.luma(G[i])
        # camera motion is read from the SET: median phase-correlation shift of textured tiles that do not touch the
        # identity. A whole-frame correlation (even with the identity feathered out) locked onto the static letter
        # and missed a 2x camera-speed error (VERIFIED by test_different_camera_fails, 22 Nov 2026).
        cb, k = small(lb)
        cg, _ = small(lg)
        ms, _ = small(ndimage.binary_dilation(M[i], iterations=3).astype(np.float32))
        if prev is not None:
            sb.append(tuple(v * k / W * 100 for v in set_shift(prev[0], cb, prev[2])))
            sg.append(tuple(v * k / W * 100 for v in set_shift(prev[1], cg, prev[2])))
        prev = (cb, cg, ms > 0)
        m = M[i]
        er = ndimage.binary_erosion(m, iterations=2)
        ib, ig = identity_iou(lb, m), identity_iou(lg, m)
        d = identity_drift(lb, lg, m)
        rows.append({"frame": i + 1, "shift_b": sb[-1], "shift_g": sg[-1], "iou_b": ib, "iou_g": ig,
                     "drift_p95": float(np.percentile(d, 95)) if d else None, "drift_tiles": len(d),
                     "tone": float(np.abs(lb[er] - lg[er]).mean()) if er.any() else None,
                     "id_b": float(lb[m].mean()) if m.any() else None, "id_g": float(lg[m].mean()) if m.any() else None,
                     "env_b": float(lb[~m].mean()), "env_g": float(lg[~m].mean())})
    dev = np.array([np.hypot(r["shift_g"][0] - r["shift_b"][0], r["shift_g"][1] - r["shift_b"][1]) for r in rows[1:]])
    p95 = float(np.percentile(dev, 95)) if len(dev) else 0.0
    add("HQ-CAMERA", "PASS" if p95 <= 0.30 else ("WARN" if p95 <= 0.60 else "FAIL"),
        {"p95_pctW_per_frame": round(p95, 3), "max": round(float(dev.max()), 3) if len(dev) else 0,
         "worst_frame": int(np.argmax(dev)) + 2 if len(dev) else None}, "p95 <= 0.30 %W/frame (WARN <= 0.60)")
    ratios = [r["iou_g"] / r["iou_b"] for r in rows if r["iou_b"] and r["iou_g"] is not None]
    if ratios:
        mn = min(ratios)
        worst = [r["frame"] for r in rows if r["iou_b"] and r["iou_g"] / r["iou_b"] == mn][0]
        add("HQ-IDENTITY-IOU", "PASS" if mn >= 0.93 else "WARN",
            {"min_ratio": round(mn, 4), "median_ratio": round(float(np.median(ratios)), 4), "worst_frame": worst,
             "frames_measured": len(ratios)}, "information only: min Otsu-IoU ratio >= 0.93 (insensitive to < 3 px drift)")
    dr = [(r["drift_p95"], r["frame"], r["drift_tiles"]) for r in rows if r["drift_p95"] is not None]
    if dr:
        worst = max(dr)
        vals = [v for v, _, _ in dr]
        add("HQ-IDENTITY", "PASS" if worst[0] <= 0.5 else ("WARN" if worst[0] <= 1.0 else "FAIL"),
            {"worst_frame_p95_px": round(worst[0], 3), "worst_frame": worst[1], "median_frame_p95_px": round(float(np.median(vals)), 3),
             "frames_measured": len(dr), "tiles_median": int(np.median([t for _, _, t in dr]))},
            "identity outline drift, worst per-frame p95 <= 0.5 px (WARN <= 1.0)")
    else:
        add("HQ-IDENTITY", "FAIL", "no measurable identity outline", "identity outline tiles with texture in both clips")
    tones = [r["tone"] for r in rows if r["tone"] is not None]
    tmax = max(tones) if tones else None
    add("HQ-IDENTITY-TONE", "PASS" if tmax is not None and tmax <= 0.08 else "WARN", round(tmax, 4) if tmax is not None else None,
        "mean |luma diff| inside the eroded identity mask <= 0.08")
    fl = {}
    worst_fl = "PASS"
    for reg in ("id", "env"):
        xb = [r[f"{reg}_b"] for r in rows if r[f"{reg}_b"] is not None]
        xg = [r[f"{reg}_g"] for r in rows if r[f"{reg}_g"] is not None]
        fb, fg = second_diff_p99(xb), second_diff_p99(xg)
        fl[reg] = {"blender": round(fb, 5), "generated": round(fg, 5)}
        if fg > 3 * fb + 0.004:
            worst_fl = "FAIL"
    add("HQ-FLICKER", worst_fl, fl, "generated p99 |d2 mean luma| <= 3x Blender + 0.004, per region")
    xb = np.array([r["id_b"] for r in rows if r["id_b"] is not None and r["id_g"] is not None])
    xg = np.array([r["id_g"] for r in rows if r["id_b"] is not None and r["id_g"] is not None])
    corr = float(np.corrcoef(xb, xg)[0, 1]) if len(xb) > 2 and xb.std() > 1e-6 and xg.std() > 1e-6 else None
    add("HQ-LIGHT-CONT", "PASS" if corr is None or corr >= 0.8 else "WARN", None if corr is None else round(corr, 3),
        "identity-region luma curves correlate >= 0.80 (skipped when either is constant)")
    res = "FAIL" if any(c["result"] == "FAIL" for c in checks) else ("WARN" if any(c["result"] == "WARN" for c in checks) else "PASS")
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    io.write_json(str(out) + ".json", {"result": res, "checks": checks, "frames": rows,
                                       "inputs": {"blender": a.blender, "generated": a.generated, "masks": a.identity_masks}})
    md = [f"# Hybrid QC: generated vs Blender proof", "", f"Result: **{res}** (measured; not an artistic judgement, not approval)", "",
          "| Check | Result | Value | Rule |", "|---|---|---|---|"]
    md += [f"| {c['id']} | {c['result']} | {c['value']} | {c['rule']} |" for c in checks]
    md += ["", "## NOT MEASURED: judge at normal speed (Director, zero-context critics)",
           "- 2 Framing and composition", "- 3 Character and object consistency beyond the identity mask",
           "- 8 Physical plausibility", "- 9 Storytelling clarity", "- 10 Actual aesthetic improvement over the Blender proof",
           "- Reject a result that looks better as stills but is less coherent in motion."]
    pathlib.Path(str(out) + ".md").write_text("\n".join(md) + "\n")
    if a.sbs:
        tmp = pathlib.Path(str(out) + "_sbs")
        tmp.mkdir(exist_ok=True)
        for i in range(n):
            io.save_png(tmp / f"f{i + 1:04d}.png", np.concatenate([B[i], G[i]], axis=1))
        io.encode_mp4(tmp, str(out) + "_sbs.mp4", fps=a.fps, crf=18)
    print(f"HYBRID-QC {res}")
    for c in checks:
        print(f"  {c['result']:4s} {c['id']}: {c['value']}")
    _ = subprocess
    return 0 if res != "FAIL" else 1


if __name__ == "__main__":
    sys.exit(main())
