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
Added for v03 (stages/blocking/v03/V03_DESIGN.md; the pixel ones also run on v01/v02 for comparison):
  PLAN-ENTRY-STEP     largest frame-to-frame mean-luma step f110-160 <= 8 (P1; PROPOSAL limit)
  PLAN-NOTCH-CENTROID screen drift of the notch's centroid under camera A, f1-146, frame widths <= 0.002 (P2)
  PLAN-SPECTRUM-COVER mean share of lit pixels (luma > 40) over f148-158 >= 0.5 (wall-to-wall; PROPOSAL)
  PLAN-JOIN-BAR       lit share at f180 in (0, 0.35] (one bar is left; PROPOSAL)
  PLAN-JOIN-MATCH     IoU of the lit masks of f180 and f181 >= 0.6 (the cut lands on the bar; PROPOSAL)
  v03 plan geometry:  PLAN-FILL-GAP (keystone >= 8 f after the last pillar, 95 % fill), PLAN-KEY-CAM (camera B
                      progress >= 0.97 when the keystone starts), PLAN-SEAL (keystone light on its seat frame <= 50 %
                      of 3 f before), PLAN-SAFE-B (whole mark inside the 2.39:1 picture from the pillars' half fill to
                      f250), PLAN-STRIKE-GAP (6..8 f), PLAN-SHRED-INSIDE (>= 99 % of strand corners inside the
                      outline), PLAN-BARS-BEHIND (> 0 m)
  PLAN-JOIN-FLAT (changed for v03): counts only flat frames whose median luma > 20 (a held colour card, the defect it
                      was written for); the designed near-black one-bar frames are listed separately in its detail.
  PLAN-TEAR-MAXSTEP window: f24 to the frame before HIT 2 (v03 moved HIT 2 to f32; v01/v02 keep f24-32).
Usage: plan_qc.py DIR [REPORT_NAME] [PLAN_MODULE.py]  (the version's own plan copy, for re-runs of v01/v02)
"""
import importlib.util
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


def lit(path, thr=40):
    return luma(Image.open(path))[0] > thr


def _sat_val(a):
    mx, mn = a.max(axis=2), a.min(axis=2)
    return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0.0), mx


def _largest(mask):
    from scipy import ndimage
    lab, n = ndimage.label(mask)
    if n == 0:
        return mask
    sizes = ndimage.sum(mask, lab, range(1, n + 1))
    return lab == (int(np.argmax(sizes)) + 1)


def v04_checks(rep, vdir, tA, tB, cut_poly, res, means):
    """V1-V7 (V04_DESIGN.md). Pixel checks read frames; plan checks read the version's plan module with v03
    fallbacks, so the same checks run on v03 for comparison."""
    from PIL import ImageDraw
    from scipy import ndimage
    W, H = res
    fp = vdir / "frames"

    def frame(f):
        _y, a = luma(Image.open(fp / f"f{f:04d}.png"))
        return _y, a
    # V1 PLAN-CUT-LEAD: the band within 3 px inside the cut's walls (VL-VA, VA-T1, T1-VR; not the open top edge VR-VL,
    # which is the block's outline) is as bright as the brightest 5 % outside the cut
    fails, tested = [], 0
    for i, f in enumerate(tA["frames"]):
        if not 100 <= f <= 146:
            continue
        M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
        lens = tA["objects"]["CamA"]["lens"][i]
        pp = [project(M, lens, 36.0, res, np.array([x, 0.0, z])) for x, z in cut_poly]
        if any(d <= 0.02 for _u, _v, d in pp):
            continue
        im = Image.new("L", (W, H), 0)
        ImageDraw.Draw(im).polygon([(u, v) for u, v, _d in pp], fill=1)
        cm = np.asarray(im).astype(bool)
        lm = Image.new("L", (W, H), 0)
        dr = ImageDraw.Draw(lm)
        for k in range(3):                                   # the walls; edge 3 (VR -> VL) is the open top
            dr.line([pp[k][:2], pp[k + 1][:2]], fill=1, width=7)
        bandm = cm & np.asarray(lm).astype(bool)
        if bandm.sum() < 20 or (~cm).sum() < 200:
            continue
        Y, _a = frame(f)
        tested += 1
        b_med, o95 = float(np.median(Y[bandm])), float(np.percentile(Y[~cm], 95))
        if b_med < o95:
            fails.append((f, round(b_med), round(o95)))
    rep.check("PLAN-CUT-LEAD", len(fails), "==", 0, f"frames f100-146 (of {tested} with the cut's edge in frame) whose "
              f"edge band median luma < the 95th percentile outside the cut: {fails[:8]}")
    # V2 PLAN-BAR-GREY and PLAN-BAR-ONEBYONE
    worst = (0.0, None)
    for f in range(156, 179):
        _Y, a = frame(f)
        Y = _Y
        s, _v = _sat_val(a)
        lit_ = Y > 40
        if lit_.sum() < 50:
            continue
        g = float((lit_ & (s < 0.25) & (Y < 170)).sum() / lit_.sum())
        if g > worst[0]:
            worst = (g, f)
    rep.check("PLAN-BAR-GREY", round(worst[0], 3), "<=", 0.05, f"largest dim-grey share of lit px f156-178 (sat < 0.25, "
              f"luma 40-170) at f{worst[1]}")
    comps = {f: ndimage.label(frame(f)[0] > 40)[1] for f in range(166, 180)}
    drops = {f: comps[f - 1] - comps[f] for f in range(167, 180)}
    fd = max(drops, key=drops.get)
    rep.check("PLAN-BAR-ONEBYONE", drops[fd], "<=", 1, f"largest one-frame drop of lit components f167-179 at "
              f"f{fd - 1}->f{fd}; counts {list(comps.values())}")
    # V3 PLAN-CUT-ORDER (plan) and PLAN-CUT-GREY-B (pixels)
    cut_b = getattr(P, "cut_b_strength", None) or (lambda f, which="U": P.keys(P.CUT_B, f))
    seat = next(f for f in range(P.CUT, P.F_END + 1) if P.fill(f, "Bridge") >= 0.95)
    first = next(f for f in range(P.CUT, P.F_END + 1) if cut_b(f, "U") > 1e-3)
    rep.check("PLAN-CUT-ORDER", first - seat, ">=", 0, f"shot B's cut first lit f{first}; keystone seated (95 %) f{seat}")
    greys = []
    for f in range(236, 257):
        Y, a = frame(f)
        s, _v = _sat_val(a)
        n_ = (s < 0.15) & (Y > 20)
        if n_.sum() >= 100 and 40 <= float(np.median(Y[n_])) <= 170:
            greys.append((f, round(float(np.median(Y[n_])))))
    rep.check("PLAN-CUT-GREY-B", len(greys), "<=", 2, f"frames f236-256 where the cut reads as a grey plane: {greys}")
    # V4 PLAN-EXIT-ONE, PLAN-EXIT-T1, PLAN-EXIT-BLACK
    mcomp, lastlit = [], None
    for f in range(347, P.F_END + 1):
        Y, _a = frame(f)
        n_ = ndimage.label(Y > 60)[1]
        mcomp.append((f, n_))
        if n_:
            lastlit = f
    rep.check("PLAN-EXIT-ONE", max(n for _f, n in mcomp), "<=", 1, f"lit components (luma > 60) f347-{P.F_END}: "
              f"{[c for c in mcomp if c[1]]}")
    if lastlit:
        Y, _a = frame(lastlit)
        ys_, xs_ = np.nonzero(Y > 60)
        wgt = Y[ys_, xs_]
        cx_, cy_ = float((xs_ * wgt).sum() / wgt.sum()), float((ys_ * wgt).sum() / wgt.sum())
        i = tB["frames"].index(lastlit)
        t1 = tB["objects"]["T1"]["screen"][i]                 # Blender camera view: x right, y UP, 0..1
        tx, ty = t1[0] * W, (1.0 - t1[1]) * H
        d = math.hypot(cx_ - tx, cy_ - ty)
        rep.check("PLAN-EXIT-T1", round(d, 1), "<=", 3.0, f"last lit frame f{lastlit}: lit centroid ({cx_:.1f}, "
                  f"{cy_:.1f}) px vs T1 ({tx:.1f}, {ty:.1f})")
    else:
        rep.check("PLAN-EXIT-T1", 99.0, "<=", 3.0, "no lit frame after f347")
    blk = 0
    for f in range(P.F_END, 0, -1):
        if int(np.asarray(Image.open(fp / f"f{f:04d}.png")).max()) <= 2:
            blk += 1
        else:
            break
    rep.check("PLAN-EXIT-BLACK", blk, ">=", 8, f"black frames (max code <= 2) at the end: f{P.F_END - blk + 1}-f{P.F_END}")
    # V5 PLAN-CAMB-START
    rep.check("PLAN-CAMB-START", round(P.cam_b_progress(193), 3), ">=", 0.10, "camera B progress at f193")
    # V6 PLAN-FACE-SAT: the block's pixels with value >= 40 stay saturated while the faces fill and leave
    bad = []
    for ref, rng in ((80, range(44, 81)), (330, range(337, 351))):
        _Y, a = frame(ref)
        s, v = _sat_val(a)
        blockm = _largest((s > 0.5) & (v > 60))
        for f in rng:
            _Y, a = frame(f)
            s, v = _sat_val(a)
            sel = blockm & (v >= 40)
            if sel.sum() >= 50 and float(np.median(s[sel])) < 0.6:
                bad.append((f, round(float(np.median(s[sel])), 2)))
    rep.check("PLAN-FACE-SAT", len(bad), "==", 0, f"frames f44-80 / f337-350 whose block pixels (value >= 40) have "
              f"median saturation < 0.6: {bad[:10]}")
    # V7 PLAN-GLINT-SEEN
    ref = np.asarray(Image.open(fp / "f0286.png").convert("RGB")).astype(int)
    seen = []
    for f in range(283, 343):
        d = np.abs(np.asarray(Image.open(fp / f"f{f:04d}.png").convert("RGB")).astype(int) - ref).max(axis=2)
        if int((d > 20).sum()) >= 60:
            seen.append(f)
    rep.check("PLAN-GLINT-SEEN", len(seen), ">=", 12, f"frames f283-342 with >= 60 px changed by > 20 levels vs f286: "
              f"{seen[:6]}{'...' if len(seen) > 6 else ''}")


def main(vdir, report_name="plan_qc", plan_file=None):
    global P
    if plan_file:
        spec = importlib.util.spec_from_file_location("plan_version", plan_file)
        P = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(P)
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
    log0 = json.load(open(vdir / "blocking_log.json"))
    if "v03" not in log0:                         # v03 cuts on one bar instead of covering the lens
        for f in (P.CUT - 1, P.CUT):
            _, a = luma(Image.open(vdir / "frames" / f"f{f:04d}.png"))
            med = np.median(a.reshape(-1, 3), axis=0)
            cov = float((np.abs(a - med).max(axis=2) <= 30).mean())
            rep.check(f"PLAN-JOIN-COVER-F{f}", round(cov, 3), ">=", 0.95,
                      f"median colour {med.round().astype(int).tolist()}")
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
        lvl_f = P.face_readable(f) if hasattr(P, "face_readable") else P.keys(P.FACE_A, f)   # v04: face sweep (V6)
        if inside and lvl_f >= 0.5:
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
    flat, dark_flat = [], []
    for f in range(166, 197):
        Yf, a = luma(Image.open(vdir / "frames" / f"f{f:04d}.png"))
        med = np.median(a.reshape(-1, 3), axis=0)
        if float((np.abs(a - med).max(axis=2) <= 30).mean()) >= 0.95:
            (flat if float(np.median(Yf)) > 20 else dark_flat).append(f)
    rep.check("PLAN-JOIN-FLAT", len(flat), "<=", 2, f"flat colour-card frames {flat}; near-black flat frames (one bar "
              f"or black, not counted) {dark_flat}")
    hit2 = log0.get("plan", {}).get("hits", [25, 33])[1]
    t1 = hit2 - 1 if "hits" in log0.get("plan", {}) else 32
    area = {f: int((luma(Image.open(vdir / "frames" / f"f{f:04d}.png"))[0] > 200).sum()) for f in range(24, t1 + 1)}
    rise = max(1, area[t1] - area[24])
    steps = {f: (area[f] - area[f - 1]) / rise for f in range(25, t1 + 1)}
    fs = max(steps, key=steps.get)
    rep.check("PLAN-TEAR-MAXSTEP", round(steps[fs], 3), "<=", 0.6,
              f"largest step at f{fs - 1}->f{fs}; bright px f24-{t1} {list(area.values())}")
    if "extra" in tB and "targets" in tB["extra"] and "v03" not in log:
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
    # ---- v03 checks: pixels (every version) ----
    steps_e = {f: means[f] - means[f - 1] for f in range(111, 161) if f in means and f - 1 in means}
    fe = max(steps_e, key=lambda k: abs(steps_e[k]))
    rep.check("PLAN-ENTRY-STEP", round(abs(steps_e[fe]), 2), "<=", 8,
              f"largest step f{fe - 1}->f{fe}: {means[fe - 1]:.1f} -> {means[fe]:.1f} (PROPOSAL limit)")
    cover = [float(lit(vdir / "frames" / f"f{f:04d}.png").mean()) for f in range(148, 159)]
    rep.check("PLAN-SPECTRUM-COVER", round(float(np.mean(cover)), 3), ">=", 0.5,
              f"lit share (luma > 40) f148-158: min {min(cover):.2f}, max {max(cover):.2f} (PROPOSAL limit)")
    m180, m181 = lit(vdir / "frames" / f"f{P.CUT - 1:04d}.png"), lit(vdir / "frames" / f"f{P.CUT:04d}.png")
    share = float(m180.mean())
    rep.check("PLAN-JOIN-BAR", round(share, 3), "<=", 0.35, f"lit share at f{P.CUT - 1} (must also be > 0: "
              f"{'yes' if share > 0 else 'NO'}) (PROPOSAL limit)")
    if share == 0:
        rep.checks[-1]["passed"] = False
    iou = float((m180 & m181).sum() / max(1, (m180 | m181).sum()))
    rep.check("PLAN-JOIN-MATCH", round(iou, 3), ">=", 0.6, f"IoU of the lit masks f{P.CUT - 1}/f{P.CUT} (PROPOSAL limit)")
    # notch centroid from the logged lock-up corners (composition px -> world)
    cc = sc["corners_comp_px"]
    Fw = sc["frame_w_at_plane_m"]
    def comp2w(k):
        return (cc[k][0] - 960) * Fw / 1920, 1.0 - (cc[k][1] - 540) * Fw / 1920
    pts_n = [comp2w(k) for k in ("VL", "VA", "T1", "VR")]
    a2 = cx2 = cz2 = 0.0
    for (x0, z0), (x1, z1) in zip(pts_n, pts_n[1:] + pts_n[:1]):
        k_ = x0 * z1 - x1 * z0
        a2 += k_
        cx2 += (x0 + x1) * k_
        cz2 += (z0 + z1) * k_
    cen = np.array([cx2 / (3 * a2), 0.0, cz2 / (3 * a2)])
    uv = []
    for i, f in enumerate(tA["frames"]):
        if f <= 146:
            M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
            u_, v_, _ = project(M, tA["objects"]["CamA"]["lens"][i], 36.0, res, cen)
            uv.append((u_, v_))
    uv = np.array(uv)
    dn = np.sqrt(((uv[:, 0] - uv[0, 0]) / W) ** 2 + ((uv[:, 1] - uv[0, 1]) / W) ** 2)
    rep.check("PLAN-NOTCH-CENTROID", round(float(dn.max()), 5), "<=", 0.002,
              f"screen drift of the notch centroid f1-146, frame widths (centroid x {cen[0]:.4f}, z {cen[2]:.4f} m)")
    # ---- v03 checks: plan geometry ----
    v3 = log.get("v03")
    if v3:
        seat95 = {n: next(f for f in range(P.CUT, P.F_END + 1) if P.fill(f, n) >= 0.95) for n in P.FILL}
        lastp = max(seat95["RedPillar"], seat95["OrangePillar"])
        rep.check("PLAN-FILL-GAP", seat95["Bridge"] - lastp, ">=", 8, f"95 % filled: {seat95} (keystone last)")
        k0 = P.FILL["Bridge"][0]
        rep.check("PLAN-KEY-CAM", round(P.cam_b_progress(k0), 3), ">=", 0.97, f"camera B progress at f{k0}, when the "
                  "keystone's sweep starts")
        sb = seat95["Bridge"]
        l0, l3 = P.keys(P.BRIDGE_LIGHT, sb), P.keys(P.BRIDGE_LIGHT, sb - 3)
        rep.check("PLAN-SEAL", round(l0 / l3, 3) if l3 > 0 else 0.0, "<=", 0.5,
                  f"keystone light f{sb - 3} {l3:.2f} -> seat f{sb} {l0:.2f}")
        half = max(next(f for f in range(P.CUT, P.F_END + 1) if P.fill(f, n) >= 0.5)
                   for n in ("RedPillar", "OrangePillar"))
        out_fr = []
        for i, f in enumerate(tB["frames"]):
            if half <= f <= P.RESOLVE:
                M = np.array(tB["objects"]["CamB"]["matrix"][i]).reshape(4, 4)
                pts = [project(M, tB["objects"]["CamB"]["lens"][i], 36.0, tB["resolution"], p) for p in wpts]
                if not all(d > 0 and 0 <= u <= W and band <= v <= H - band for u, v, d in pts):
                    out_fr.append(f)
        rep.check("PLAN-SAFE-B", len(out_fr), "==", 0, f"frames f{half}-f{P.RESOLVE} with part of the mark outside the "
                  f"2.39:1 picture: {out_fr[:12]}")
        g = P.HITS[1] - P.HITS[0]
        rep.check("PLAN-STRIKE-GAP", g, "<=", 8, f"HIT 1 f{P.HITS[0]}, HIT 2 f{P.HITS[1]} (rule 6..8 f)")
        if g < 6:
            rep.checks[-1]["passed"] = False
        rep.check("PLAN-SHRED-INSIDE", round(v3["shred_inside"], 4), ">=", 0.99,
                  f"{v3['n_shred']} strands; corners inside the mark's outline")
        rep.check("PLAN-BARS-BEHIND", round(v3["bar_min_y"] - v3["depth"], 4), ">", 0.0,
                  f"nearest bar y {v3['bar_min_y']:.4f} m, back face y {v3['depth']:.3f} m ({v3['n_bars']} bars)")
    # ---- v04 checks (stages/blocking/v04/V04_DESIGN.md; the pixel ones also run on v03 for comparison) ----
    v04_checks(rep, vdir, tA, tB, pts_n, res, means)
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
    main(sys.argv[1], *(sys.argv[2:4]))       # optional report name and the version's own plan module (re-runs)
