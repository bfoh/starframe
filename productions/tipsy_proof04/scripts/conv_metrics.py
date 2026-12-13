#!/usr/bin/env python3
"""Proof 03: per-frame convergence, visibility and readability-proxy measures (system Python).

    python3 conv_metrics.py camera/X/camera_plan.json layouts/X/layout.json --out DIR [--id ID_FRAMES_DIR]

Per frame (MEASURED by projection; with --id also from the Workbench ID render, which includes occlusion):
  E_word      RMS distance between the letters' projected front outlines and the hero wordmark, after the best
              scale + translation fit, in cap heights (0 = exactly the wordmark). 80 points per letter.
  disp_max    largest single-letter displacement from its wordmark position after that fit (cap heights)
  size_spread largest / smallest per-letter scale (1 = consistent sizes)
  inversions  pairwise left-right order errors against T-I-P-S-Y (0 = reading order)
  facing_max  largest angle between a letter's front normal and the view ray (deg; > 90 = seen from behind)
  inframe_i   share of letter i's front inside the frame;  vis_i (with --id) share of it not hidden
  letter_ok   letter i individually recognisable (proxy): in frame >= 0.85, facing <= 60 deg, vis >= 0.7
  word_ok     all five letter_ok AND inversions 0 AND disp_max <= 0.35 AND size_spread <= 1.35
  depth_ratio farthest / nearest visible solid (letters and piers with >= 0.5 % of the frame), with --id
Summary: proxy recognition frame (word_ok from then on), convergence frame (E_word <= 0.01 from then on),
the interval between them, and frames where word_ok is true earlier than that (flashes).
These are proxies: the Director's blind human test decides recognition.
"""
import argparse
import json
import math
import pathlib
import sys

import numpy as np
from PIL import Image
from skimage.draw import polygon as skpoly

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[3] / "lib"))
import conv_layout as CL  # noqa: E402
from starframe.plot import chart  # noqa: E402

NAMES = CL.NAMES
FRONT_N = np.array([0.0, -1.0, 0.0])


def resample(polys, n=80):
    per = [np.sum(np.linalg.norm(np.diff(np.vstack([p, p[:1]]), axis=0), axis=1)) for p in polys]
    out = []
    for p, L in zip(polys, per):
        m = max(4, int(round(n * L / sum(per))))
        Q = np.vstack([p, p[:1]])
        seg = np.linalg.norm(np.diff(Q, axis=0), axis=1)
        cum = np.r_[0, np.cumsum(seg)]
        s = np.linspace(0, cum[-1], m, endpoint=False)
        idx = np.clip(np.searchsorted(cum, s, side="right") - 1, 0, len(seg) - 1)
        tt = (s - cum[idx]) / np.maximum(seg[idx], 1e-12)
        out.append(Q[idx] + (Q[idx + 1] - Q[idx]) * tt[:, None])
    return np.vstack(out)


def shoelace(x, y):
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def fit(q, p):
    qm, pm = q.mean(0), p.mean(0)
    s = float(((q - qm) * (p - pm)).sum() / max(((q - qm) ** 2).sum(), 1e-18))
    return s, pm - s * qm


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("layout")
    ap.add_argument("--out", required=True)
    ap.add_argument("--id", default=None)
    ap.add_argument("--res", default="320x180")
    a = ap.parse_args()
    plan = json.load(open(a.plan))
    lay = json.load(open(a.layout))
    C = np.array(lay["hero"]["loc"])
    pts = {n: resample([np.array(p) for p in lay["letters"][n]["front_polys"]]) for n in NAMES}
    polys = {n: [np.array(p) for p in lay["letters"][n]["front_polys"]] for n in NAMES}
    fc = {n: np.array(lay["letters"][n]["front_centre_m"]) for n in NAMES}
    q = {}
    for n in NAMES:
        u, v, _ = CL.project(pts[n], C, 0.0, 0.0)
        q[n] = np.c_[u, v]
    capt = float(np.median([q[n][:, 1].max() - q[n][:, 1].min() for n in ("T", "I", "Y")]))
    W, Hh = (int(x) for x in a.res.split("x"))
    idd = pathlib.Path(a.id) if a.id else None
    rows = []
    for r in plan["frames"]:
        f = r["f"]
        loc = np.array(r["loc"])
        h, p_ = math.radians(r["heading_deg"]), math.radians(r["pitch_deg"])
        idimg = None
        if idd and (idd / f"f{f:04d}.png").exists():
            idimg = np.asarray(Image.open(idd / f"f{f:04d}.png").convert("RGB")).astype(int)
            Hh, W = idimg.shape[:2]
        row = {"f": f, "letters": {}}
        P, Q, ok_all = [], [], True
        for n in NAMES:
            u, v, zf = CL.project(pts[n], loc, h, p_)
            d = loc - fc[n]
            facing = math.degrees(math.acos(np.clip(d @ FRONT_N / np.linalg.norm(d), -1, 1)))
            Lr = {"facing_deg": round(facing, 2), "dist_m": round(float(np.linalg.norm(d)), 2)}
            if zf.min() <= 0.5:
                Lr.update(valid=False, inframe=0.0)
                ok_all = False
            else:
                # in-frame share and the analytic front mask (pixels) for visibility
                tot, mask = 0.0, np.zeros((Hh, W), bool)
                for poly in polys[n]:
                    uu, vv, _ = CL.project(poly, loc, h, p_)
                    xn, yn = CL.to_ndc(uu, vv, r["lens"], r["shift_y"])
                    px, py = (xn + 1) * 0.5 * W, (1 - yn) * 0.5 * Hh
                    tot += shoelace(px, py) * (1 if tot == 0 else -1)
                    rr, cc = skpoly(py, px, shape=(Hh, W))
                    m = np.zeros((Hh, W), bool)
                    m[rr, cc] = True
                    mask ^= m
                area_in = float(mask.sum())
                Lr.update(valid=True, inframe=round(min(1.0, area_in / max(tot, 1e-9)), 4), area_px=round(area_in, 1))
                if idimg is not None and area_in > 0:
                    code = 40 * (NAMES.index(n) + 1)
                    vis = ((np.abs(idimg[..., 0] - code) <= 6) & (idimg[..., 1] <= 6) & (idimg[..., 2] <= 6)).sum()
                    Lr["vis"] = round(min(1.0, float(vis) / area_in), 4)
                P.append(np.c_[u, v])
                Q.append(q[n])
            row["letters"][n] = Lr
        if ok_all:
            Pa, Qa = np.vstack(P), np.vstack(Q)
            s, t = fit(Qa, Pa)
            row["E_word"] = round(float(np.sqrt(((s * Qa + t - Pa) ** 2).sum(1).mean()) / (abs(s) * capt)), 5)
            sizes, disps = [], []
            for n, Pi, Qi in zip(NAMES, P, Q):
                si, ti = fit(Qi, Pi)
                sizes.append(si)
                disps.append(float(np.linalg.norm(Pi.mean(0) - (s * Qi.mean(0) + t)) / (abs(s) * capt)))
                row["letters"][n]["shape_err"] = round(float(np.sqrt(((si * Qi + ti - Pi) ** 2).sum(1).mean()) /
                                                             (abs(si) * capt)), 4)
            row["disp_max"] = round(max(disps), 4)
            row["size_spread"] = round(max(sizes) / max(min(sizes), 1e-9), 4) if min(sizes) > 0 else 99.0
            cu = [Pi[:, 0].mean() for Pi in P]
            row["inversions"] = sum(1 for i in range(5) for j in range(i + 1, 5) if cu[i] > cu[j])
        else:
            row.update(E_word=None, disp_max=None, size_spread=None, inversions=None)
        row["facing_max"] = max(Lr["facing_deg"] for Lr in row["letters"].values())
        lok = []
        for n in NAMES:
            Lr = row["letters"][n]
            ok = Lr.get("valid", False) and Lr["inframe"] >= 0.85 and Lr["facing_deg"] <= 60 and Lr.get("vis", 1.0) >= 0.7
            Lr["ok"] = bool(ok)
            lok.append(ok)
        row["n_letters_ok"] = int(sum(lok))
        # Proof 04: whole-word visibility (share of the five fronts' in-frame area not hidden) and partial words:
        # the longest run of adjacent letters that are each recognisable and in place (disp <= 0.35 cap, in order)
        if all(row["letters"][n].get("valid") for n in NAMES):
            ar = [row["letters"][n].get("area_px", 0.0) for n in NAMES]
            row["word_vis"] = round(sum(a_ * row["letters"][n].get("vis", 1.0) for a_, n in zip(ar, NAMES)) / max(sum(ar), 1e-9), 4) if idimg is not None else None
            run = best = 0
            for i_, n in enumerate(NAMES):
                okp = lok[i_] and row.get("disp_max") is not None and disps[i_] <= 0.35 and (i_ == 0 or cu[i_ - 1] < cu[i_] or run == 0)
                run = run + 1 if okp else 0
                best = max(best, run)
            row["partial_run"] = best
        else:
            row["word_vis"], row["partial_run"] = (0.0 if idimg is not None else None), 0
        row["word_ok"] = bool(all(lok) and row["inversions"] == 0 and row["disp_max"] <= 0.35 and row["size_spread"] <= 1.35)
        if idimg is not None:
            dists = []
            for i, n in enumerate(NAMES):
                code = 40 * (i + 1)
                letter_px = (((np.abs(idimg[..., 0] - code) <= 6) & (idimg[..., 2] <= 6)) |
                             ((np.abs(idimg[..., 1] - code) <= 6) & (idimg[..., 0] <= 6))).sum()
                pier_px = ((np.abs(idimg[..., 2] - code) <= 6) & (idimg[..., 0] <= 6) & (idimg[..., 1] <= 6)).sum()
                if letter_px >= 0.005 * W * Hh:
                    dists.append(np.linalg.norm(loc - fc[n]))
                if pier_px >= 0.005 * W * Hh:
                    pc = np.array(lay["letters"][n]["pier_corners"])
                    dists.append(np.linalg.norm(loc - pc.mean(0)))
            row["n_solids_visible"] = len(dists)
            row["depth_ratio"] = round(float(max(dists) / min(dists)), 3) if dists else None
        rows.append(row)

    frames = [r["f"] for r in rows]

    def first_from(cond):
        for i in range(len(rows)):
            if all(cond(r) for r in rows[i:]):
                return rows[i]["f"]
        return None
    rec = first_from(lambda r: r["word_ok"])
    conv = first_from(lambda r: r["E_word"] is not None and r["E_word"] <= 0.01)
    flashes = [r["f"] for r in rows if r["word_ok"] and (rec is None or r["f"] < rec)]
    Ew = [r["E_word"] if r["E_word"] is not None else 3.0 for r in rows]
    # final reveal: the last time the visible share of the word rose through 0.1 and 0.9
    vis_ = [r.get("word_vis") or 0.0 for r in rows]
    def last_cross(th):
        for i in range(len(rows) - 1, 0, -1):
            if vis_[i] >= th and vis_[i - 1] < th:
                return rows[i]["f"]
        return rows[0]["f"] if vis_ and vis_[0] >= th else None
    pr = [r.get("partial_run", 0) for r in rows]
    first_partial = next((r["f"] for r in rows if r.get("partial_run", 0) >= 2), None)
    run_start = None
    for i in range(len(rows) - 1, -1, -1):
        if pr[i] >= 2:
            run_start = rows[i]["f"]
        elif run_start is not None:
            break
    summ = {"plan": a.plan, "layout": a.layout, "id": a.id, "res": [W, Hh],
            "proxy_recognition_frame": rec, "convergence_frame_E<=0.01": conv,
            "recognition_to_convergence_frames": (conv - rec) if (rec and conv) else None,
            "E_word_at_recognition": next((r["E_word"] for r in rows if r["f"] == rec), None),
            "early_word_ok_frames": flashes,
            "first_frame_E<": {str(th): next((r["f"] for r in rows if r["E_word"] is not None and r["E_word"] <= th), None)
                               for th in (1.0, 0.5, 0.25, 0.1, 0.05, 0.02, 0.01)},
            "frames_with_4plus_letters_recognisable_before_recognition":
                [r["f"] for r in rows if r["n_letters_ok"] >= 4 and (rec is None or r["f"] < rec)],
            "hero_E_word": rows[-1]["E_word"],
            "first_single_letter_recognisable": next((r["f"] for r in rows if r["n_letters_ok"] >= 1), None),
            "earliest_partial_word_frame": first_partial,
            "final_partial_run_start_frame": run_start,
            "word_vis_last_rise_0.1_frame": last_cross(0.1) if idd else None,
            "word_vis_last_rise_0.9_frame": last_cross(0.9) if idd else None}
    if rec and run_start:
        summ["partial_to_word_frames"] = rec - run_start
    if idd and summ["word_vis_last_rise_0.1_frame"] and summ["word_vis_last_rise_0.9_frame"]:
        summ["occluder_clearing_frames_0.1_to_0.9"] = summ["word_vis_last_rise_0.9_frame"] - summ["word_vis_last_rise_0.1_frame"]
    if idd:
        dr = [r.get("depth_ratio") for r in rows if r.get("depth_ratio")]
        summ["depth_ratio_median_before_recognition"] = round(float(np.median([r["depth_ratio"] for r in rows
                                                                               if r.get("depth_ratio") and (rec is None or r["f"] < rec)] or [0])), 3)
        summ["solids_visible_median_before_recognition"] = float(np.median([r["n_solids_visible"] for r in rows
                                                                            if "n_solids_visible" in r and (rec is None or r["f"] < rec)] or [0]))
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    json.dump({"summary": summ, "frames": rows}, open(out / "conv_metrics.json", "w"), indent=0)
    series = [("E_word: distance from the wordmark (cap heights, clipped at 2)", frames, [min(2.0, e) for e in Ew]),
              ("largest letter displacement (cap heights, clipped at 2)", frames,
               [min(2.0, r["disp_max"]) if r["disp_max"] is not None else 2.0 for r in rows]),
              ("letters individually recognisable (proxy, 0-5)", frames, [r["n_letters_ok"] for r in rows]),
              ("word readable (proxy, 0/1)", frames, [1 if r["word_ok"] else 0 for r in rows]),
              ("order errors (pairs)", frames, [r["inversions"] if r["inversions"] is not None else 10 for r in rows]),
              ("largest front facing angle (deg)", frames, [r["facing_max"] for r in rows])]
    if idd:
        for n in NAMES:
            series.append((f"{n} front visible share", frames, [r["letters"][n].get("vis", 0.0) for r in rows]))
        series.append(("depth ratio, farthest / nearest visible solid", frames, [r.get("depth_ratio") or 0 for r in rows]))
        series.append(("whole-word visible share (0-1)", frames, [r.get("word_vis") or 0 for r in rows]))
    series.append(("longest partial word (adjacent letters in place, 0-5)", frames, [r.get("partial_run", 0) for r in rows]))
    chart(str(out / "conv_metrics.png"), series, title=f"Proof 04 convergence measures: {plan.get('name')} (MEASURED; proxies, not recognition)",
          marks=[m for m in (rec, conv) if m], row_h=100)
    print(json.dumps(summ))


if __name__ == "__main__":
    main()
