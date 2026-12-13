#!/usr/bin/env python3
"""Measure an H04 motion proof: scale on screen, shrink rate, wipes, clearance, the reveal sequence. System python.

    python3 analyze_h04.py motion/H04_M1

Reads (all written by motion_h04.py / word_legibility.py): id/ (flat ID frames: R front, G back, B other faces, code
40*(i+1) per letter), id/camera_log.json, id/track.json, qc/legibility_frames.json, the route's cam_plan.json.
Writes qc/motion_metrics.json and qc/motion_curves.png (+ a reveal band: which letters the legibility proxy calls
readable on every frame).

Every value is MEASURED from the ID pass or the camera track, except legibility, which is a geometric PROXY
(word_legibility.py; INFERRED, not a reading test).
"""
import json
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

NAMES = "TIPSY"
CODES = {n: 40 * (i + 1) for i, n in enumerate(NAMES)}
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
WORD_C = np.array([0.0, 0.0, 10.0])          # centre of the word's front (x mid, y = 0, half cap height)


def font(sz):
    return ImageFont.truetype(FONT, sz)


def id_stats(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    n = a.shape[0] * a.shape[1]
    out = {"front": 0.0, "side": 0.0, "any": 0.0, "max_front_letter": None, "max_front": 0.0, "max_any_letter": None,
           "max_any": 0.0, "rows_with_letter": 0.0}
    anym = np.zeros(a.shape[:2], bool)
    for nm, c in CODES.items():
        fr = (np.abs(a[..., 0] - c) <= 3) & (a[..., 1] <= 3)
        sd = (np.abs(a[..., 2] - c) <= 3) & (a[..., 0] <= 3)
        bk = (np.abs(a[..., 1] - c) <= 3) & (a[..., 0] <= 3)
        m = fr | sd | bk
        anym |= m
        out["front"] += fr.sum() / n
        out["side"] += sd.sum() / n
        if fr.sum() / n > out["max_front"]:
            out["max_front"], out["max_front_letter"] = float(fr.sum() / n), nm
        if m.sum() / n > out["max_any"]:
            out["max_any"], out["max_any_letter"] = float(m.sum() / n), nm
    out["any"] = float(anym.sum() / n)
    tall = 0.0
    for nm, c in CODES.items():
        m = ((np.abs(a[..., 0] - c) <= 3) & (a[..., 1] <= 3)) | ((np.abs(a[..., 2] - c) <= 3) & (a[..., 0] <= 3)) | \
            ((np.abs(a[..., 1] - c) <= 3) & (a[..., 0] <= 3))
        yy = np.where(m.any(1))[0]
        if len(yy) > 8:
            tall = max(tall, (yy.max() - yy.min() + 1) / a.shape[0])
    out["tallest_letter"] = float(tall)
    ys = np.where(anym.any(1))[0]
    out["word_rows"] = float((ys.max() - ys.min() + 1) / a.shape[0]) if len(ys) else 0.0   # letters' vertical extent
    return out


def main(d):
    d = pathlib.Path(d)
    plan = json.load(open(d / "cam_plan.json"))
    log = json.load(open(d / "id/camera_log.json"))["frames"]
    leg = {r["frame"]: r for r in json.load(open(d / "qc/legibility_frames.json"))}
    fps = plan["fps"]
    marks = plan["marks"]
    rows = []
    for r in log:
        f = r["frame"]
        st = id_stats(d / f"id/f{f:04d}.png")
        L = leg.get(f)
        caps = [L["letters"][n]["cap_px"] for n in NAMES if L and L["letters"][n].get("in_frame", 0) >= 0.4
                and "cap_px" in L["letters"][n]] if L else []
        reading = "".join(n if L and L["letters"][n]["score"] >= 0.5 else "." for n in NAMES)
        pos = np.array([r["x"], r["y"], r["z"]])
        rows.append({"frame": f, "t": (f - 1) / fps, "speed": r["speed_mps"], "turn": r["turn_rate_dps"],
                     "accel": r["accel_mps2"], "clearance": r["clearance_m"], "nearest": r["nearest_letter"],
                     "dist_word": float(np.linalg.norm(pos - WORD_C)), "height": r["z"], "y": r["y"],
                     "cap_med_px": float(np.median(caps)) if caps else None, "reading": reading,
                     "word_score": L["word"] if L else None, **st})
    H = json.load(open(d / "id/track.json"))["resolution"][1]
    # monument scale on screen: median cap height of the letters at least 40 % in frame, % of frame height
    for r in rows:
        r["cap_pct"] = 100.0 * r["cap_med_px"] / H if r["cap_med_px"] else None
    # shrink rate = -d ln(scale)/dt, scale = letters' vertical extent on screen (ID rows) when < 100 %, else cap
    sc = np.array([max(r["any"], 1e-4) for r in rows])
    lns = 0.5 * np.log(sc)                     # linear size ~ sqrt(frame share)
    rate = -np.gradient(lns) * fps
    for r, k in zip(rows, rate):
        r["shrink_per_s"] = None if not np.isfinite(k) else float(k)
    # reveal events (proxy)
    first_letter = next((r for r in rows if r["reading"] != "....."), None)
    first_partial = None
    for r in rows:
        s = r["reading"]
        if any(s[i] != "." and s[i + 1] != "." for i in range(4)):
            first_partial = r
            break
    first_word = None
    for k in range(len(rows) - 11):
        if all(rows[k + j]["word_score"] is not None and rows[k + j]["word_score"] >= 0.5 for j in range(12)):
            first_word = rows[k]
            break
    stable = None
    for k in range(len(rows)):
        if all(r["word_score"] is not None and r["word_score"] >= 0.6 for r in rows[k:]):
            stable = rows[k]
            break
    still = [r for r in rows if r["speed"] < 0.05 and r["turn"] < 0.1]
    hold0 = None
    for k in range(len(rows)):
        if all(r["speed"] < 0.05 and r["turn"] < 0.1 for r in rows[k:]):
            hold0 = rows[k]
            break
    seq, prev = [], None
    for r in rows:
        if r["reading"] != prev:
            seq.append({"frame": r["frame"], "t": round(r["t"], 3), "reading": r["reading"],
                        "dist_word_m": round(r["dist_word"], 1)})
            prev = r["reading"]
    mid = [k for k in marks if k not in ("A", "C")][0]
    fB, fC = marks[mid], marks["C"]
    seg = [r for r in rows if fB <= r["frame"] <= fC]
    capB = seg[0]["any"]
    half = None
    for r in seg:
        if r["any"] <= capB / 4:             # half the linear size = a quarter of the area
            half = r
            break
    shr = [r for r in seg if r["shrink_per_s"] is not None]
    mx = max(shr, key=lambda r: r["shrink_per_s"]) if shr else None
    m = {"route": plan["name"], "description": plan["description"], "fps": fps, "frames": len(rows), "marks": marks,
         "path_m": plan["path_m"],
         "events_proxy": {
             "first_letter": first_letter and {"frame": first_letter["frame"], "t": round(first_letter["t"], 3),
                                               "reading": first_letter["reading"]},
             "first_partial_word": first_partial and {"frame": first_partial["frame"], "t": round(first_partial["t"], 3),
                                                      "reading": first_partial["reading"]},
             "first_confident_word_12f": first_word and {"frame": first_word["frame"], "t": round(first_word["t"], 3)},
             "word_stable_from": stable and {"frame": stable["frame"], "t": round(stable["t"], 3)},
             "final_hold": hold0 and {"from_frame": hold0["frame"], "from_t": round(hold0["t"], 3),
                                      "duration_s": round((rows[-1]["frame"] - hold0["frame"] + 1) / fps, 3)},
             "word_readable_while_moving_s": stable and hold0 and round((hold0["frame"] - stable["frame"]) / fps, 3)},
         "reading_sequence_proxy": seq,
         "mid_to_C": {"from_mark": mid, "letters_share_at_B": round(capB, 3), "letters_share_at_C": round(next(r["any"] for r in rows if r["frame"] == fC), 3),
                    "tallest_letter_pct_at_B": round(100 * seg[0]["tallest_letter"], 1),
                    "tallest_letter_pct_at_C": round(100 * next(r["tallest_letter"] for r in rows if r["frame"] == fC), 1),
                    "dist_at_B_m": next(r["dist_word"] for r in rows if r["frame"] == fB),
                    "dist_at_C_m": next(r["dist_word"] for r in rows if r["frame"] == fC),
                    "time_to_half_linear_size_s": half and round((half["frame"] - fB) / fps, 3),
                    "max_shrink_per_s": mx and round(mx["shrink_per_s"], 3),
                    "max_shrink_at": mx and {"frame": mx["frame"], "t": round(mx["t"], 3)},
                    "max_shrink_halving_time_s": mx and round(math.log(2) / mx["shrink_per_s"], 3)},
         "max_speed_mps": max(r["speed"] for r in rows), "max_turn_dps": max(r["turn"] for r in rows),
         "min_clearance": min(({"m": r["clearance"], "frame": r["frame"], "letter": r["nearest"]} for r in rows),
                              key=lambda x: x["m"]),
         "max_single_letter_front_fill": max(({"share": round(r["max_front"], 3), "frame": r["frame"],
                                               "letter": r["max_front_letter"]} for r in rows), key=lambda x: x["share"]),
         "max_single_letter_fill_any_face": max(({"share": round(r["max_any"], 3), "frame": r["frame"],
                                                  "letter": r["max_any_letter"]} for r in rows), key=lambda x: x["share"]),
         "rows": rows}
    (d / "qc").mkdir(exist_ok=True)
    json.dump(m, open(d / "qc/motion_metrics.json", "w"), indent=0)
    plot(rows, marks, fps, d / "qc/motion_curves.png", plan["name"])
    e = m["events_proxy"]
    print(json.dumps({k: v for k, v in m.items() if k not in ("rows", "reading_sequence_proxy")}, indent=1))
    print("reading:", " | ".join(f"{s['t']:.2f}s {s['reading']}" for s in seq))
    return m


def plot(rows, marks, fps, out, title):
    W, PH = 1100, 150
    panels = [("camera speed (m/s)", [r["speed"] for r in rows], (40, 110, 220), None),
              ("view turn rate (deg/s); dashed = HFOV/7 = 9.4 deg/s (RED 7 s rule)", [r["turn"] for r in rows],
               (230, 120, 40), 2 * math.degrees(math.atan(18 / 28)) / 7),
              ("monument on screen: tallest letter's height (% of frame height; 100 = cropped by the frame)",
               [100 * r["tallest_letter"] for r in rows], (40, 160, 90), None),
              ("letters' share of the frame (%): all faces (green), fronts only (ivory), largest single front (red)",
               [100 * r["any"] for r in rows], (40, 160, 90), None),
              ("camera clearance to the nearest letter (m)", [r["clearance"] for r in rows], (150, 80, 200), None)]
    Ht = 40 + PH * len(panels) + 70
    im = Image.new("RGB", (W, Ht), (250, 250, 248))
    dr = ImageDraw.Draw(im)
    dr.text((12, 10), f"{title}: measured from the camera track and the ID pass (legibility band = PROXY)", fill=(20, 20, 20),
            font=font(15))
    n = len(rows)
    l, r_ = 70, W - 20

    def X(i):
        return l + (r_ - l) * i / (n - 1)
    for k, (lab, ys, col, ref) in enumerate(panels):
        top = 40 + k * PH
        t, b = top + 20, top + PH - 14
        dr.rectangle([l, t, r_, b], outline=(200, 200, 200))
        dr.text((l, top + 3), lab, fill=(40, 40, 40), font=font(12))
        vals = [y for y in ys if y is not None]
        logs = "log" in lab
        if logs:
            vals = [math.log10(max(v, 0.5)) for v in vals]
        lo, hi = (min(vals), max(vals)) if vals else (0, 1)
        if k == 3:
            lo, hi = 0.0, max(vals)
        if hi - lo < 1e-9:
            hi += 1
        def Y(v):
            v = math.log10(max(v, 0.5)) if logs else v
            return b - (b - t) * (v - lo) / (hi - lo)
        dr.text((8, t - 6), f"{(10 ** hi if logs else hi):.1f}", fill=(90, 90, 90), font=font(11))
        dr.text((8, b - 10), f"{(10 ** lo if logs else lo):.1f}", fill=(90, 90, 90), font=font(11))
        if ref:
            dr.line([l, Y(ref), r_, Y(ref)], fill=(200, 60, 60), width=1)
        def line(ys_, c, w=2):
            pts = [(X(i), Y(y)) for i, y in enumerate(ys_) if y is not None]
            if len(pts) > 1:
                dr.line(pts, fill=c, width=w)
        line(ys, col)
        if k == 3:
            line([100 * r["front"] for r in rows], (200, 180, 120))
            line([100 * r["max_front"] for r in rows], (210, 50, 50))
        for nm, f in marks.items():
            x = X(f - 1)
            for yy in range(t, b, 6):
                dr.line([x, yy, x, yy + 3], fill=(200, 40, 40))
            dr.text((x + 3, t + 2), nm, fill=(200, 40, 40), font=font(12))
    # reveal band
    top = 40 + PH * len(panels) + 4
    dr.text((l, top), "legibility PROXY per frame (letter drawn = score >= 0.5)   time (s):", fill=(40, 40, 40), font=font(12))
    for i, rr in enumerate(rows):
        for j, ch in enumerate(rr["reading"]):
            if ch != ".":
                dr.rectangle([X(i) - 2, top + 18 + j * 8, X(i) + 3, top + 24 + j * 8], fill=(30, 30, 30))
    for j, ch in enumerate(NAMES):
        dr.text((l - 16, top + 15 + j * 8), ch, fill=(30, 30, 30), font=font(9))
    for s in range(0, 8):
        x = X(min(s * fps, n - 1))
        dr.text((x - 3, Ht - 16), str(s), fill=(60, 60, 60), font=font(11))
    im.save(out)


if __name__ == "__main__":
    main(sys.argv[1])
