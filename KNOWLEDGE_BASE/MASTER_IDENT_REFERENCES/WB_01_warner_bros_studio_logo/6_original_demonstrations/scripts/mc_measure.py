#!/usr/bin/env python3
"""Measurements for the WB_01 masterclasses (system python 3.9: numpy + Pillow). Everything here is MEASURED from the
rendered frames, the ID masks and the exported camera track; none of it is an artistic judgement.

    python3 mc_measure.py --mc A|B|C --frames DIR --ids DIR --track track.json --out DIR [--track-linear track_linear.json]

MC-A  per frame: lit share of the medallion (luma > 0.10), highlight share (>= 0.75), warm ratio R/B inside the mask,
      and the radius (metres, back-projected onto the face plane y = -0.6) of the lit pixels: p10 / median.
      The design claim "terraces light from the outside in" predicts the p10 radius falls as the light angle rises.
MC-B  per frame: screen height of the 1.72 m figure and of the monolith (projected from the track), horizon height
      (from the camera pitch), camera speed / acceleration; eased vs linear (with --track-linear).
MC-C  per frame: recognition = IoU of the subject mask against the final frame's mask, raw and after bbox
      normalisation (shape only); the mark's width share and centre; motion of the mark and of the background
      during the hold.
Writes OUT/measure.json and OUT/curves.png.
"""
import argparse
import json
import math
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
FPS = 24.0


def load(p, mode="RGB"):
    return np.asarray(Image.open(p).convert(mode), dtype=np.float32) / 255.0


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def cam_series(track, name="Cam"):
    c = track["objects"][name]
    M = np.array(c["matrix"], dtype=float).reshape(-1, 4, 4)
    return M, np.array(c["lens"], float), np.array(c["sensor_width"], float)


def project(M, lens, sensor, W, H, P):
    """World point(s) P (n,3) -> pixel x, y (from top), depth; Blender camera (-Z forward, sensor fit horizontal)."""
    inv = np.linalg.inv(M)
    P = np.atleast_2d(P)
    ph = np.c_[P, np.ones(len(P))] @ inv.T
    z = -ph[:, 2]
    k = lens / sensor * W
    return W / 2 + k * ph[:, 0] / z, H / 2 - k * ph[:, 1] / z, z


def backproject_plane_y(M, lens, sensor, W, H, xs, ys, y_plane):
    k = lens / sensor * W
    d_cam = np.stack([(xs - W / 2) / k, -(ys - H / 2) / k, -np.ones_like(xs)], axis=1)
    d = d_cam @ M[:3, :3].T
    o = M[:3, 3]
    t = (y_plane - o[1]) / d[:, 1]
    return o + d * t[:, None]


def first_at(series, thr, frames, sustain=6, above=True):
    s = np.asarray(series)
    for i in range(len(s)):
        win = s[i:i + sustain]
        if len(win) and np.all(win >= thr if above else win <= thr):
            return int(frames[i])
    return None


def bbox(mask):
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def norm_mask(mask, size=256):
    b = bbox(mask)
    if b is None:
        return np.zeros((size, size), bool)
    x0, y0, x1, y1 = b
    crop = Image.fromarray((mask[y0:y1, x0:x1] * 255).astype(np.uint8))
    return np.asarray(crop.resize((size, size), Image.BILINEAR)) > 127


def iou(a, b):
    u = np.logical_or(a, b).sum()
    return float(np.logical_and(a, b).sum() / u) if u else 0.0


def plot(out, series, n, title):
    Wp, rh, pad = 1400, 140, 56
    img = Image.new("RGB", (Wp, pad + len(series) * (rh + 30)), (14, 14, 18))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, 14)
    for i, (name, ys, col, marks) in enumerate(series):
        y0 = pad + i * (rh + 30)
        ys = np.array(ys, dtype=float)
        ok = np.isfinite(ys)
        lo, hi = (np.nanmin(ys), np.nanmax(ys)) if ok.any() else (0, 1)
        hi = hi if hi > lo else lo + 1
        d.rectangle([60, y0, Wp - 20, y0 + rh], outline=(60, 60, 70))
        d.text((64, y0 - 18), f"{name}   min {lo:.3g}  max {hi:.3g}", fill=col, font=f)
        for s in range(0, int(n / FPS) + 1):
            x = 60 + (Wp - 80) * s * FPS / max(n - 1, 1)
            d.line([(x, y0), (x, y0 + rh)], fill=(35, 35, 45))
            if i == len(series) - 1:
                d.text((x - 4, y0 + rh + 4), f"{s}s", fill=(150, 150, 160), font=f)
        for m in marks or []:
            x = 60 + (Wp - 80) * (m - 1) / max(n - 1, 1)
            d.line([(x, y0), (x, y0 + rh)], fill=(200, 60, 60))
        pts = [(60 + (Wp - 80) * k / max(n - 1, 1), y0 + rh - (rh - 4) * (v - lo) / (hi - lo) - 2)
               for k, v in enumerate(ys) if np.isfinite(v)]
        if len(pts) > 1:
            d.line(pts, fill=col, width=2)
    d.text((60, 12), title, fill=(230, 230, 230), font=ImageFont.truetype(FONT, 18))
    img.save(out)


def kin(track):
    M, lens, sensor = cam_series(track)
    pos = M[:, :3, 3]
    v = np.gradient(pos, 1 / FPS, axis=0)
    a = np.gradient(v, 1 / FPS, axis=0)
    sp, ac = np.linalg.norm(v, axis=1), np.linalg.norm(a, axis=1)
    # one-sided first/last differences (np.gradient at the ends is one-sided already)
    return sp, ac, pos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mc", required=True)
    ap.add_argument("--frames", required=True)
    ap.add_argument("--ids", required=True)
    ap.add_argument("--track", required=True)
    ap.add_argument("--track-linear")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    track = json.load(open(a.track))
    files = sorted(pathlib.Path(a.frames).glob("f*.png"))
    ids = {p.name: p for p in pathlib.Path(a.ids).glob("f*.png")}
    frames = [int(p.stem[1:]) for p in files]
    n = len(files)
    M, lens, sensor = cam_series(track)
    W, H = track["resolution"]
    res = {"mc": a.mc, "frames": n, "fps": FPS, "label": "MEASURED", "per_frame": {}}
    pf = res["per_frame"]
    Lmean, warm = [], []
    masks = []
    for i, p in enumerate(files):
        im = load(p)
        m = load(ids[p.name], "L") > 0.5 if p.name in ids else np.zeros(im.shape[:2], bool)
        masks.append(m)
        Lmean.append(float(luma(im).mean()))
        warm.append(float(im[..., 0].mean() / max(im[..., 2].mean(), 1e-6)))
    pf["luma_mean"] = [round(x, 4) for x in Lmean]
    pf["warm_rb"] = [round(x, 4) for x in warm]
    series = [("frame mean luma (0-1)", Lmean, (230, 230, 230), None), ("warm R/B (frame)", warm, (240, 150, 60), None)]

    if a.mc == "A":
        lit, hi, warm_s, r10, r50 = [], [], [], [], []
        for i, p in enumerate(files):
            im = load(p)
            m = masks[i]
            Y = luma(im)
            sel = m & (Y > 0.10)
            lit.append(float(sel.sum() / max(m.sum(), 1)))
            hi.append(float((m & (Y >= 0.75)).sum() / max(m.sum(), 1)))
            warm_s.append(float(im[..., 0][m].mean() / max(im[..., 2][m].mean(), 1e-6)) if m.any() else np.nan)
            ys, xs = np.nonzero(sel)
            if len(xs) > 30:
                f = frames[i] - 1
                P = backproject_plane_y(M[f], lens[f], sensor[f], W, H, xs + 0.5, ys + 0.5, -0.6)
                r = np.hypot(P[:, 0], P[:, 2] - 3.4)
                r = r[r < 3.2]
                r10.append(float(np.percentile(r, 10)) if len(r) else np.nan)
                r50.append(float(np.median(r)) if len(r) else np.nan)
            else:
                r10.append(np.nan)
                r50.append(np.nan)
        pf.update(lit_share=[round(x, 4) for x in lit], highlight_share=[round(x, 4) for x in hi],
                  warm_rb_subject=[round(x, 4) if np.isfinite(x) else None for x in warm_s],
                  lit_radius_p10_m=[round(x, 3) if np.isfinite(x) else None for x in r10],
                  lit_radius_median_m=[round(x, 3) if np.isfinite(x) else None for x in r50])
        fin = float(np.median(lit[-12:]))
        res["summary"] = {
            "lit_share_final": round(fin, 3),
            "lit_share_first_ge_10pct_of_final_frame": first_at(lit, 0.10 * fin, frames, 3),
            "lit_share_first_ge_50pct_of_final_frame": first_at(lit, 0.50 * fin, frames, 3),
            "lit_share_first_ge_90pct_of_final_frame": first_at(lit, 0.90 * fin, frames, 3),
            "lit_radius_p10_m_at": {str(f): (round(r10[f - 1], 3) if np.isfinite(r10[f - 1]) else None) for f in (1, 12, 24, 36, 48, 60, 72, 96, 120, 144) if f <= n},
            "highlight_share_max": round(float(np.max(hi)), 4), "highlight_share_final": round(float(np.median(hi[-12:])), 4),
            "warm_rb_subject_first_last": [round(float(np.nanmedian(warm_s[:12])), 3), round(float(np.nanmedian(warm_s[-12:])), 3)]}
        series += [("medallion lit share (luma > 0.10)", lit, (230, 190, 60), [120]),
                   ("highlight share (luma >= 0.75)", hi, (255, 230, 150), None),
                   ("lit radius p10 (m, face plane)", r10, (120, 200, 255), None),
                   ("lit radius median (m)", r50, (150, 220, 150), None)]

    if a.mc == "B":
        fig_h, mono_h, mono_top_y, horizon_y = [], [], [], []
        for f in range(n):
            x, y, z = project(M[f], lens[f], sensor[f], W, H, np.array([[2.5, -22, 0.0], [2.5, -22, 1.72]]))
            fig_h.append(float(abs(y[0] - y[1]) / H) if np.all(z > 0) else np.nan)
            x2, y2, z2 = project(M[f], lens[f], sensor[f], W, H, np.array([[0, -1.5, 0.0], [0, -1.5, 38.04]]))
            mono_h.append(float(abs(y2[0] - y2[1]) / H))
            mono_top_y.append(float(y2[1] / H))
            fwd = -M[f, :3, 2]
            pitch = math.asin(max(-1, min(1, fwd[2])))
            k = lens[f] / sensor[f] * W
            horizon_y.append(float((H / 2 + k * math.tan(pitch)) / H))
        sp, ac, pos = kin(track)
        pf.update(figure_screen_height=[round(x, 4) if np.isfinite(x) else None for x in fig_h],
                  monolith_screen_height=[round(x, 4) for x in mono_h], monolith_top_y=[round(x, 4) for x in mono_top_y],
                  horizon_y=[round(x, 4) for x in horizon_y], cam_speed=[round(float(x), 3) for x in sp],
                  cam_accel=[round(float(x), 3) for x in ac])
        summ = {"figure_screen_height_frame1": round(fig_h[0], 4), "monolith_screen_height_frame1": round(mono_h[0], 3),
                "monolith_top_y_frame1": round(mono_top_y[0], 3), "monolith_top_y_last": round(mono_top_y[-1], 3),
                "horizon_y_first_last": [round(horizon_y[0], 3), round(horizon_y[-1], 3)],
                "horizon_monotonic_up": bool(np.all(np.diff(horizon_y) <= 1e-6)),
                "eased": {"speed_start": round(float(sp[0]), 3), "speed_peak": round(float(sp.max()), 3),
                          "speed_end": round(float(sp[-1]), 4), "accel_peak": round(float(ac.max()), 2),
                          "path_length_m": round(float(np.sum(np.linalg.norm(np.diff(pos, axis=0), axis=1))), 2)}}
        series += [("figure screen height (share of H)", fig_h, (230, 190, 60), None),
                   ("monolith top y (0 top .. 1 bottom; <0 = above frame)", mono_top_y, (200, 160, 255), None),
                   ("horizon y (0 top .. 1 bottom)", horizon_y, (120, 200, 255), None),
                   ("camera speed m/s (eased)", sp, (150, 220, 150), None),
                   ("camera acceleration m/s^2 (eased)", ac, (255, 120, 120), None)]
        if a.track_linear:
            tl = json.load(open(a.track_linear))
            sp2, ac2, _ = kin(tl)
            summ["linear"] = {"speed_start": round(float(sp2[0]), 3), "speed_peak": round(float(sp2.max()), 3),
                              "speed_end": round(float(sp2[-1]), 4), "accel_peak": round(float(ac2.max()), 2)}
            series += [("camera speed m/s (LINEAR comparison)", sp2, (150, 150, 150), None),
                       ("camera acceleration m/s^2 (LINEAR comparison)", ac2, (180, 90, 90), None)]
        res["summary"] = summ

    if a.mc == "C":
        final = masks[-1]
        fn = norm_mask(final)
        raw, shape, wshare, cx, cy = [], [], [], [], []
        for m in masks:
            raw.append(iou(m, final))
            shape.append(iou(norm_mask(m), fn))
            b = bbox(m)
            if b:
                wshare.append((b[2] - b[0]) / W)
                cx.append((b[0] + b[2]) / 2 / W)
                cy.append((b[1] + b[3]) / 2 / H)
            else:
                wshare.append(np.nan)
                cx.append(np.nan)
                cy.append(np.nan)
        hold0 = 100
        bgdiff = []
        bg = ~np.logical_or.reduce(masks[hold0 - 1:]) if n >= hold0 else ~final
        ref = luma(load(files[hold0 - 1])) if n >= hold0 else None
        for i, p in enumerate(files):
            bgdiff.append(float(np.abs(luma(load(p)) - ref)[bg].mean()) if ref is not None and i >= hold0 - 1 else np.nan)
        pf.update(iou_raw=[round(x, 4) for x in raw], iou_shape=[round(x, 4) for x in shape],
                  mark_width_share=[round(float(x), 4) for x in wshare], mark_cx=[round(float(x), 4) for x in cx],
                  mark_cy=[round(float(x), 4) for x in cy],
                  background_diff_from_frame_100=[round(x, 4) if np.isfinite(x) else None for x in bgdiff])
        hold = slice(hold0 - 1, n)
        w_hold = np.array(wshare[hold])
        summ = {"final_mark_width_share": round(float(wshare[-1]), 4), "final_centre": [round(float(cx[-1]), 4), round(float(cy[-1]), 4)],
                "hold_from_frame": hold0, "hold_width_change_pct": round(float(100 * (w_hold.max() - w_hold.min()) / w_hold[-1]), 3),
                "hold_background_mean_abs_luma_change_by_last_frame": round(float(bgdiff[-1]), 4)}
        for thr in (0.80, 0.90, 0.95, 0.98):
            f1 = first_at(shape, thr, frames, 6)
            f2 = first_at(raw, thr, frames, 6)
            summ[f"iou_shape_ge_{thr}"] = {"frame": f1, "t_s": round((f1 - 1) / FPS, 3) if f1 else None,
                                           "pct_of_running_time": round(100 * (f1 - 1) / n, 1) if f1 else None}
            summ[f"iou_raw_ge_{thr}"] = {"frame": f2, "t_s": round((f2 - 1) / FPS, 3) if f2 else None}
        summ["iou_shape_frame1"] = round(shape[0], 3)
        res["summary"] = summ
        series += [("recognition: shape IoU vs final silhouette (bbox-normalised)", shape, (230, 190, 60), [18, 54, 100]),
                   ("framing: raw IoU vs final frame", raw, (200, 160, 255), None),
                   ("mark width share of frame", wshare, (120, 200, 255), None),
                   ("hold: background change vs frame 100 (mean |dL|)", bgdiff, (150, 220, 150), None)]
    json.dump(res, open(out / "measure.json", "w"), indent=1)
    plot(out / "curves.png", series, n, f"MC-{a.mc}: per-frame measurements (MEASURED), {n} frames at 24 fps")
    print(json.dumps(res.get("summary", {}), indent=1))


if __name__ == "__main__":
    main()
