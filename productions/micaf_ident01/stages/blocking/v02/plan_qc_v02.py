#!/usr/bin/env python3
"""Plan metrics for the Direction A blocking that no studio tool measures (system python: numpy, Pillow).

    python3 scripts/plan_qc.py stages/blocking/v01

From PIXELS (frames/f%04d.png):
  PLAN-WHITE-SHARE    largest share of pixels with luma > 240 in any frame <= 0.60 (HOME MADE f-T1 rule,
                      cam/continuity-and-transitions.md section 3; PLAN beat 6)
  PLAN-BLACK-FIRST / -LAST   first and last frames true black (max code value 0; cinematic-ident checklist)
  PLAN-JOIN-LUMA      mean-luma step across the hidden join f180|181 <= 15 levels (STARBOY sky case study)
  PLAN-JOIN-COVER     share of f180 and f181 within 30 code values of each frame's median colour (the Bridge
                      covers the lens) >= 0.95 (PLAN beat 7)
From the PLAN (track_A.json, track_B.json, micaf_plan.py, the cleaned trace):
  PLAN-READABLE       shot-A frames with the whole mark inside the centred 2.39:1 picture AND faces >= 50 % of the
                      lock-up level >= 31 (PLAN, NEW; Archetype B needs >= 1.3 s)
  PLAN-NEARCLIP       smallest distance from camera A to the mark's surface (front plane or cut walls) > 0.005 m
  PLAN-PIVOT-DRIFT-A / -B   largest screen drift of the push target (A) and of T1 (B), frame widths, <= 0.002
  PLAN-HOLD           complete lock-up readable from the last letter's full level to the start of the exit >= 2.2 s
Added for v02 (BLOCKING_V01_REPORT.md section 7; they also run on v01 for comparison):
  PLAN-JOIN-FLAT      frames in f166-196 that are >= 95 % one colour (within 30 code values of the median) <= 2
  PLAN-TEAR-MAXSTEP   largest one-frame step of the bright area (luma > 200) as a share of its whole rise f24-f32
                      <= 0.6 (the cut opens over several frames instead of switching on; 0.6 is a PROPOSAL). A first
                      version counted frames to 90 % of the f32 area and passed v01 too (glare keeps growing), so it
                      was replaced before any result was reported.
  PLAN-KEYSTONE-GAP   frames between the last pillar seating and the Bridge seating (offset <= 1 mm) >= 8
  PLAN-KEYSTONE-SCREEN  largest on-screen distance of the Bridge from where it seats, measured with camera B, between
                      the last pillar seating and its own seating, frame widths >= 0.02 (the landing is visible)
  PLAN-BLADES-BEHIND  nearest blade vertex behind the mark's back face (m) > 0 (v02 scenes log it; v01 has none)
"""
import json
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "lib"))
sys.path.insert(0, str(HERE))
import micaf_plan as P  # noqa: E402
from starframe.report import Report  # noqa: E402


def luma(img):
    a = np.asarray(img.convert("RGB")).astype(float)
    return a @ [0.2126, 0.7152, 0.0722], a


def project(cam_m, lens, sensor, res, pw):
    """Pinhole, horizontal sensor fit; camera looks along +y with z up (the fixed orientation of both shots)."""
    W, H = res
    c = np.array(cam_m)[:3, 3]
    d = np.asarray(pw) - c
    f = lens / sensor * W
    return W / 2 + f * d[0] / d[1], H / 2 - f * d[2] / d[1], d[1]


def main(vdir, report_name="plan_qc"):
    vdir = pathlib.Path(vdir)
    rep = Report("MICAF blocking: plan metrics", str(vdir))
    fr = sorted((vdir / "frames").glob("f*.png"))
    # ---- pixels ----
    white, means = [], {}
    for p in fr:
        f = int(p.stem[1:])
        Y, _ = luma(Image.open(p))
        white.append((f, float((Y > 240).mean())))
        means[f] = float(Y.mean())
    fw, ws = max(white, key=lambda t: t[1])
    rep.check("PLAN-WHITE-SHARE", round(ws, 3), "<=", 0.60, f"worst frame f{fw}")
    for name, f in (("PLAN-BLACK-FIRST", 1), ("PLAN-BLACK-LAST", P.F_END)):
        mx = int(np.asarray(Image.open(vdir / "frames" / f"f{f:04d}.png")).max())
        rep.check(name, mx, "==", 0, f"largest code value on f{f}")
    step = abs(means[P.CUT] - means[P.CUT - 1])
    rep.check("PLAN-JOIN-LUMA", round(step, 2), "<=", 15, f"mean luma f{P.CUT - 1} {means[P.CUT - 1]:.1f} -> "
              f"f{P.CUT} {means[P.CUT]:.1f}")
    for f in (P.CUT - 1, P.CUT):
        _, a = luma(Image.open(vdir / "frames" / f"f{f:04d}.png"))
        med = np.median(a.reshape(-1, 3), axis=0)
        cov = float((np.abs(a - med).max(axis=2) <= 30).mean())
        rep.check(f"PLAN-JOIN-COVER-F{f}", round(cov, 3), ">=", 0.95, f"median colour {med.round().astype(int).tolist()}")
    # ---- plan geometry ----
    tA = json.load(open(vdir / "track_A.json"))
    tB = json.load(open(vdir / "track_B.json"))
    log = json.load(open(vdir / "blocking_log.json"))
    sc = log["scene"]
    clean = json.load(open(ROOT / "productions/micaf_ident01/brand/clean/micaf_clean.json"))
    mark = clean["glyphs"][0]["polys"][0]
    cx, cy = sc["content_centre_m"]
    zc = 1.0
    wpts = [np.array([x - cx, 0.0, y - cy + zc]) for x, y in mark]
    res = tA["resolution"]
    W, H = res
    band = (H - W / 2.39) / 2                     # centred 2.39:1 extraction inside 16:9
    readable = []
    for i, f in enumerate(tA["frames"]):
        M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
        lens = tA["objects"]["CamA"]["lens"][i]
        pts = [project(M, lens, 36.0, res, p) for p in wpts]
        inside = all(d > 0 and 0 <= u <= W and band <= v <= H - band for u, v, d in pts)
        if inside and P.keys(P.FACE_A, f) >= 0.5:
            readable.append(f)
    runs, cur = [], []
    for f in readable:
        if cur and f != cur[-1] + 1:
            runs.append(cur)
            cur = []
        cur.append(f)
    if cur:
        runs.append(cur)
    longest = max(runs, key=len) if runs else []
    rep.check("PLAN-READABLE", len(longest), ">=", 31,
              f"longest run f{longest[0]}-f{longest[-1]} ({len(longest) / P.FPS:.2f} s)" if longest else "none")
    # near clip: front plane while in front of it, cut walls while inside the cut's depth (0..depth)
    depth = sc["depth_frac"] * clean["height_m"]
    cut_m = [mark[i] for i in range(len(mark))]   # polygon of the mark; distance to its edges in xz
    def seg_d(p, a, b):
        a, b, p = np.array(a), np.array(b), np.array(p)
        t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1)
        return float(np.linalg.norm(p - (a + t * (b - a))))
    nearest = (1e9, None)
    for i, f in enumerate(tA["frames"]):
        c = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)[:3, 3]
        if c[1] < 0:
            d = -c[1]
        elif c[1] <= depth:
            q = (c[0] + cx, c[2] - zc + cy)       # back to trace metres
            d = min(seg_d(q, cut_m[k], cut_m[(k + 1) % len(cut_m)]) for k in range(len(cut_m)))
        else:
            d = c[1] - depth
        if d < nearest[0]:
            nearest = (d, f)
    rep.check("PLAN-NEARCLIP", round(nearest[0], 4), ">", 0.005, f"closest at f{nearest[1]} (clip_start 0.005 m)")
    for name, tr, obj in (("PLAN-PIVOT-DRIFT-A", tA, "Focus"), ("PLAN-PIVOT-DRIFT-B", tB, "T1")):
        s = np.array(tr["objects"][obj]["screen"])[:, :2]
        ref = s[-1] if name.endswith("B") else s[0]
        d = s - ref
        dw = np.sqrt(d[:, 0] ** 2 + (d[:, 1] * H / W) ** 2)
        rep.check(name, round(float(dw.max()), 5), "<=", 0.002, f"{obj} screen drift, frame widths")
    # ---- v02 checks ----
    flat = []
    for f in range(166, 197):
        _, a = luma(Image.open(vdir / "frames" / f"f{f:04d}.png"))
        med = np.median(a.reshape(-1, 3), axis=0)
        if float((np.abs(a - med).max(axis=2) <= 30).mean()) >= 0.95:
            flat.append(f)
    rep.check("PLAN-JOIN-FLAT", len(flat), "<=", 2, f"flat frames {flat}")
    area = {f: int((luma(Image.open(vdir / "frames" / f"f{f:04d}.png"))[0] > 200).sum()) for f in range(24, 33)}
    rise = max(1, area[32] - area[24])
    steps = {f: (area[f] - area[f - 1]) / rise for f in range(25, 33)}
    fs = max(steps, key=steps.get)
    rep.check("PLAN-TEAR-MAXSTEP", round(steps[fs], 3), "<=", 0.6,
              f"largest step at f{fs - 1}->f{fs}; bright px f24-32 {list(area.values())}")
    seat = {}
    tg = tB["extra"]["targets"]
    for n in ("RedPillar", "OrangePillar", "Bridge"):
        R = np.array(tg[n]).reshape(4, 4)[:3, 3]
        d = [float(np.linalg.norm(np.array(m).reshape(4, 4)[:3, 3] - R)) for m in tB["objects"][n]["matrix"]]
        last_far = max([i for i, v in enumerate(d) if v > 0.001] or [-1])
        seat[n] = tB["frames"][last_far + 1] if last_far + 1 < len(d) else None
    lastp = max(seat["RedPillar"], seat["OrangePillar"])
    rep.check("PLAN-KEYSTONE-GAP", seat["Bridge"] - lastp, ">=", 8, f"seated (<= 1 mm): {seat}")
    resB = tB["resolution"]
    cen = tB["objects"]["Bridge"]["center"]
    rest_c = np.array(cen[-1])
    disp = []
    for i, f in enumerate(tB["frames"]):
        if lastp <= f <= seat["Bridge"]:
            M = np.array(tB["objects"]["CamB"]["matrix"][i]).reshape(4, 4)
            lens = tB["objects"]["CamB"]["lens"][i]
            u1, v1, _ = project(M, lens, 36.0, resB, np.array(cen[i]))
            u0, v0, _ = project(M, lens, 36.0, resB, rest_c)
            disp.append(math.hypot(u1 - u0, v1 - v0) / resB[0])
    rep.check("PLAN-KEYSTONE-SCREEN", round(max(disp), 4) if disp else 0.0, ">=", 0.02,
              f"f{lastp}-f{seat['Bridge']}, Bridge centre vs its seated position under camera B")
    v2 = log.get("v02")
    if v2:
        rep.check("PLAN-BLADES-BEHIND", round(v2["blade_min_y"] - v2["depth"], 4), ">", 0.0,
                  f"nearest blade vertex y {v2['blade_min_y']:.4f} m, back face y {v2['depth']:.3f} m, matte y "
                  f"{v2['matte_y']:.3f} m")
    m, s = P.letter_starts()
    full = s[-1] + P.LETTER_DUR
    hold = (P.TYPE_EXIT[0] - full) / P.FPS
    rep.check("PLAN-HOLD", round(hold, 2), ">=", 2.2, f"complete lock-up f{full:.1f} -> exit f{P.TYPE_EXIT[0]}")
    rep.note("PLAN-READABLE counts frames with faces >= 50 % of the lock-up level by the PLAN's display level "
             "(FACE_A), not by pixels; the strike glare also lifts the faces on screen.")
    rep.note("PLAN-NEARCLIP is geometric: blades are thin additive cards and may pass nearer than clip_start; that "
             "clips a blade, never the mark.")
    rep.write(str(vdir / "qc" / report_name))
    print("PASS" if rep.passed else "FAIL", vdir / "qc" / report_name)
    for c in rep.checks:
        print(c["id"], c["value"], "PASS" if c["passed"] else "FAIL", c["why"])


if __name__ == "__main__":
    main(sys.argv[1], *(sys.argv[2:3]))       # optional report name (v01 re-run for comparison: plan_qc_v02checks)
