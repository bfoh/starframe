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
Added for v05 V13 (the strand act, V05_DESIGN.md V13; measured with NF_01's structure-tensor method):
  PLAN-STRAND-VP      frames from the crossing (f146) whose measured vanishing point is inside the picture >= 10
                      (NF_01: 1.12 s); the detail gives measured minus planned VP
  PLAN-STRAND-TURN    rms of the measured strand angle minus the plan's roll, parallel frames up to the gather <= 3 deg
  PLAN-STRAND-ORDER   min |Spearman| of hue against the across position on the settled wall >= 0.6 (NF_01 0.67-0.84)
  PLAN-STRAND-CONT    share of lit px in shapes that run border to border, median on the settled wall >= 0.85 (same
                      metric on NF_01's wall 0.93-0.998). Two earlier definitions were replaced before any result was
                      reported: peak columns only (1.00 on v05, too lenient) and NF_01's lit share of lit columns after
                      turning the frame upright (VERIFIED artefact: 0.58 on synthetic continuous 1-2 px lines at 54 deg)
  PLAN-STRAND-WHITE   largest near-white share of lit px (sat < 0.25, max > 200; NF_01's definition) over the act
                      <= 0.03 (a first version counted all channels > 220 over the picture; replaced likewise)
  With STRAND_ON the bar-era windows follow the act: BAR-GREY f148..CUT-2, BAR-ONEBYONE the gather..CUT,
  LONE-BAR the 11 frames before the cut, BAR-RED-SAT the wall before the push, CUT-GREY-A the iris, CAMB-START 12 f
  after the cut.
Added for v06 (stages/blocking/v06/V06_DESIGN.md; pixel checks, so they also run on v05 for comparison):
  PLAN-WINDOW-DARK    median share of px with luma < 20 inside the upper cut (eroded 2 px), f108 to the frame before
                      STRAND_FILL opens the bundle behind the plane (f135) >= 0.4 (V20; v05 report 0.00)
  PLAN-EMANATE-OUT    median share of the frame lit (luma > 40, sat > 0.3) outside the M's silhouette (outline + cut,
                      dilated 2 px), f118-135 >= 0.005 (V22, the Director: "let the strands emanate from the M"; PROPOSAL)
  PLAN-EMANATE-ROOT   smallest share of that outside light in 8-connected shapes touching the M >= 0.9 (it leaves the M,
                      not the air)
  PLAN-EMANATE-HUE    median hue of the outside light left of the vanishing point minus right of it <= -5 deg (red
                      left, orange right, like the faces)
  PLAN-LAST-THIN      widest median width of the last strand f(CUT-4)..(CUT-1) / the wall's median width <= 1.5 (V21;
                      widths from profiles perpendicular to the structure-tensor angle)
  PLAN-LAST-EDGE      borders touched by the largest lit shape on those frames >= 2 (it runs edge to edge)
  PLAN-GOLD-SAT       median saturation of gold-hued lit px (hue 30-55 deg) f150-158 >= 0.6 (V19; PROPOSAL)
Added for v10 V36 (stages/blocking/v10/V10_DESIGN.md; run on v09 first with v10's plan, v09/qc/plan_qc_v10checks.md):
  PLAN-COMB-SWAP      px of f104 differing by > 2 from f104 rendered with the M kept (diag/swap_one) <= 20
  PLAN-COMB-ANGLE     |structure-tensor angle - the plan's 54.97 deg| on the wall f130-176 <= 0.5
  PLAN-COMB-EVEN      coefficient of variation of the strand spacing (luma profile peaks) f130-176 <= 0.08
  PLAN-COMB-ONLINE    share of lit px on a planned strand (half width + 1.5 px) f126-190 >= 0.97
  PLAN-COMB-SEAM      share of lit px off every strand within 2 px of the M's outline, narrowed bands, f116-134 <= 0.03
  PLAN-GOLD-TRACE     share of gold px on the planned gold strand f110-198 >= 0.95, and gold px on every frame
  PLAN-CUT-MATCH      the lone line across the cut: offset and angle differences <= 0.5 (px, deg)
  PLAN-CUT-LOOK       largest channel difference of its core colour across the cut <= 30
  PLAN-GATHER-ORDER   strands go out from the outside in, both sides within 1 strand where the frame does not cut them
                      (AMENDED after the render 2 critics: each side as a share of its own reach to the frame's edge)
  PLAN-COMB-CLIP      share of lit px with R >= 254 and G < 100 f104-198 <= 0.02
  PLAN-CAM-FLOW       frames after camera A's peak speed where it speeds up again == 0
  PLAN-ROLL-COVER     v11: lit share of px on the planned strands' centres during the roll >= 0.97
  PLAN-JOIN-WIDEN     v12: largest one-frame growth of the keystone's width after the cut, share of its widest <= 0.15
  PLAN-JOIN-TAIL      v12: frames with a thin line >= 8 px past the widening keystone == 0
  PLAN-TUNNEL-MOTION  v12 (note, computed): the strands' shift per frame while the tunnel forms and unfolds (D-48)
  PLAN-ROLL-STROBE    v11: largest per-frame shift of the strands across themselves at the frame's corners, in
                      strand spacings, computed from camera A's track and the roll <= 0.4 (PROPOSAL limit)
  With COMB_ON the bar-era windows follow the comb: CUT-LEAD ends at f107, BAR-GREY f148..CUT-2, LONE-BAR the 11 frames
  before the cut, BAR-RED-SAT f150..the gather; BAR-ONEBYONE and WINDOW-TEXTURE are not run (notes say why).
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


def B(f):
    """v11: shot B's literal frame numbers are v10's plus B_SHIFT (48 frames added to shot A)."""
    return f + getattr(P, "B_SHIFT", 0)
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
    cl1 = (P.COMB_T0 + 3) if getattr(P, "COMB_ON", False) else 146   # v10: the rims hand their light on from f108
    for i, f in enumerate(tA["frames"]):
        if not 100 <= f <= cl1:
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
    rep.check("PLAN-CUT-LEAD", len(fails), "==", 0, f"frames f100-{cl1} (of {tested} with the cut's edge in frame) whose "
              f"edge band median luma < the 95th percentile outside the cut: {fails[:8]}"
              + (" (v10: window ends at f107; from f108 the rims hand their light to the gold strand, RIM_A, and the M "
                 "stripes)" if getattr(P, "COMB_ON", False) else ""))
    # V2 PLAN-BAR-GREY and PLAN-BAR-ONEBYONE
    worst = (0.0, None)
    gr = range(148, P.CUT - 1) if (getattr(P, "STRAND_ON", False) or getattr(P, "COMB_ON", False)) else range(156, 179)     # V13 (v05): the strand act (v04: f156-178)
    for f in gr:
        _Y, a = frame(f)
        Y = _Y
        s, _v = _sat_val(a)
        lit_ = Y > 40
        if lit_.sum() < 50:
            continue
        g = float((lit_ & (s < 0.25) & (Y < 170)).sum() / lit_.sum())
        if g > worst[0]:
            worst = (g, f)
    rep.check("PLAN-BAR-GREY", round(worst[0], 3), "<=", 0.05, f"largest dim-grey share of lit px f{gr[0]}-{gr[-1]} (sat < 0.25, "
              f"luma 40-170) at f{worst[1]}")
    l0 = getattr(P, "BAR_LAST0", 168)               # v05: the window follows the last tier (v04: f167-179)
    l1 = l0 + 12
    if getattr(P, "STRAND_ON", False):                                         # V13: the gather, up to the cut
        l0, l1 = P.STRAND_GATHER[0], P.CUT
    if getattr(P, "COMB_ON", False):
        rep.note("PLAN-BAR-ONEBYONE not run on v10: the comb's strands go out in pairs, one on each side of the gold "
                 "strand, by design (V36); PLAN-GATHER-ORDER measures the gather instead.")
    else:
        comps = {f: ndimage.label(frame(f)[0] > 40)[1] for f in range(l0 - 2, l1)}
        drops = {f: comps[f - 1] - comps[f] for f in range(l0 - 1, l1)}
        fd = max(drops, key=drops.get)
        rep.check("PLAN-BAR-ONEBYONE", drops[fd], "<=", 1, f"largest one-frame drop of lit components f{l0 - 1}-{l1 - 1} "
                  f"at f{fd - 1}->f{fd}; counts {list(comps.values())}")
    # V3 PLAN-CUT-ORDER (plan) and PLAN-CUT-GREY-B (pixels)
    cut_b = getattr(P, "cut_b_strength", None) or (lambda f, which="U": P.keys(P.CUT_B, f))
    seat = next(f for f in range(P.CUT, P.F_END + 1) if P.fill(f, "Bridge") >= 0.95)
    first = next(f for f in range(P.CUT, P.F_END + 1) if cut_b(f, "U") > 1e-3)
    rep.check("PLAN-CUT-ORDER", first - seat, ">=", 0, f"shot B's cut first lit f{first}; keystone seated (95 %) f{seat}")
    greys = []
    for f in range(B(236), B(257)):
        Y, a = frame(f)
        s, _v = _sat_val(a)
        n_ = (s < 0.15) & (Y > 20)
        if n_.sum() >= 100 and 40 <= float(np.median(Y[n_])) <= 170:
            greys.append((f, round(float(np.median(Y[n_])))))
    rep.check("PLAN-CUT-GREY-B", len(greys), "<=", 2, f"frames f{B(236)}-{B(256)} where the cut reads as a grey plane: {greys}")
    # V4 PLAN-EXIT-ONE, PLAN-EXIT-T1, PLAN-EXIT-BLACK
    ec = getattr(P, "EXIT_CLOSE", None)
    e1 = ec["L"][1] + 2 if isinstance(ec, dict) else B(347)     # v05: after the lower cut is out (v04: f347)
    mcomp, lastlit = [], None
    for f in range(e1, P.F_END + 1):
        Y, _a = frame(f)
        n_ = ndimage.label(Y > 60)[1]
        mcomp.append((f, n_))
        if n_:
            lastlit = f
    rep.check("PLAN-EXIT-ONE", max(n for _f, n in mcomp), "<=", 1, f"lit components (luma > 60) f{e1}-{P.F_END}: "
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
        rep.check("PLAN-EXIT-T1", 99.0, "<=", 3.0, f"no lit frame after f{e1}")
    blk = 0
    for f in range(P.F_END, 0, -1):
        if int(np.asarray(Image.open(fp / f"f{f:04d}.png")).max()) <= 2:
            blk += 1
        else:
            break
    rep.check("PLAN-EXIT-BLACK", blk, ">=", 8, f"black frames (max code <= 2) at the end: f{P.F_END - blk + 1}-f{P.F_END}")
    # V5 PLAN-CAMB-START
    rep.check("PLAN-CAMB-START", round(P.cam_b_progress(P.CUT + 12), 3), ">=", 0.10,
              f"camera B progress at f{P.CUT + 12} (12 f after the cut)")
    # V6 PLAN-FACE-SAT: the block's pixels with value >= 40 stay saturated while the faces fill and leave
    bad = []
    tx0 = P.TYPE_EXIT[0]                             # v05: the exit window follows the plan (v04: f337-350)
    for ref, rng in ((80, range(44, 81)), (tx0 - 7, range(tx0, tx0 + 14))):
        _Y, a = frame(ref)
        s, v = _sat_val(a)
        blockm = _largest((s > 0.5) & (v > 60))
        for f in rng:
            _Y, a = frame(f)
            s, v = _sat_val(a)
            sel = blockm & (v >= 40)
            if sel.sum() >= 50 and float(np.median(s[sel])) < 0.6:
                bad.append((f, round(float(np.median(s[sel])), 2)))
    rep.check("PLAN-FACE-SAT", len(bad), "==", 0, f"frames f44-80 / f{tx0}-{tx0 + 13} whose block pixels (value >= 40) have "
              f"median saturation < 0.6: {bad[:10]}")
    # V7 PLAN-GLINT-SEEN
    # v05: only the glint's own frames count (v04's window f283-342 also took in 5 exit frames: 46 -> 41)
    g0, g1 = P.GLINT_U[0], P.GLINT_L[1]
    ref = np.asarray(Image.open(fp / f"f{g0 - 4:04d}.png").convert("RGB")).astype(int)
    seen = []
    for f in range(g0, g1 + 1):
        d = np.abs(np.asarray(Image.open(fp / f"f{f:04d}.png").convert("RGB")).astype(int) - ref).max(axis=2)
        if int((d > 20).sum()) >= 60:
            seen.append(f)
    rep.check("PLAN-GLINT-SEEN", len(seen), ">=", 12, f"frames f{g0}-{g1} with >= 60 px changed by > 20 levels vs "
              f"f{g0 - 4}: {seen[:6]}{'...' if len(seen) > 6 else ''}")


def v05_checks(rep, vdir, tA, wpts, res):
    """V8-a, V9-V12 (stages/blocking/v05/V05_DESIGN.md). Every one also runs on v04 for comparison."""
    from PIL import ImageDraw
    from scipy import ndimage
    W, H = res
    fp = vdir / "frames"

    def frame(f):
        return luma(Image.open(fp / f"f{f:04d}.png"))

    def poly_mask(i, keys):
        M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
        lens = tA["objects"]["CamA"]["lens"][i]
        pp = [project(M, lens, 36.0, res, np.array([wpts[k][0], 0.0, wpts[k][1]])) for k in keys]
        if any(d <= 0.02 for _u, _v, d in pp):
            return None
        im = Image.new("L", (W, H), 0)
        ImageDraw.Draw(im).polygon([(u, v) for u, v, _d in pp], fill=1)
        return np.asarray(im).astype(bool)
    # V8-a PLAN-WINDOW-TEXTURE: inside the cut the bar field, on the faces a flat surface
    ratios = []
    for i, f in enumerate(tA["frames"]):
        if not 128 <= f <= 144:
            continue
        cu, cl, bl_ = poly_mask(i, ["VL", "VA", "T1", "VR"]), poly_mask(i, ["B1", "T2", "B2"]), \
            poly_mask(i, ["TL", "TR", "BR", "BL"])
        if cu is None or bl_ is None:
            continue
        inner = ndimage.binary_erosion(cu, iterations=4)
        faces = ndimage.binary_erosion(bl_ & ~cu & ~(cl if cl is not None else False), iterations=4)
        if inner.sum() < 30 or faces.sum() < 30:
            continue
        Y, _a = frame(f)
        ratios.append((f, round(float(Y[inner].std() / max(Y[faces].std(), 1.0)), 2)))
    if getattr(P, "COMB_ON", False):
        rep.note("PLAN-WINDOW-TEXTURE not run on v10: by f128 the M has become its strands (V36); there is no cut window "
                 "or face left to compare.")
    else:
        worst = min(ratios, key=lambda t: t[1])
        rep.check("PLAN-WINDOW-TEXTURE", worst[1], ">=", 2.0, f"smallest ratio (luma spread inside the cut / on the faces) "
                  f"f128-144 at f{worst[0]}; {ratios}")
    # V8-a PLAN-CUT-GREY-A: the cut's interior does not pass through a grey plane as it clears
    greys = []
    for i, f in enumerate(tA["frames"]):
        ir = getattr(P, "IRIS_A", (119, 125))         # v04 has no iris: the V8-a design window f116-130
        if not ir[0] - 3 <= f <= ir[1] + 5:          # v05 V13: follows the iris (V8-a design: f116-130)
            continue
        cu = poly_mask(i, ["VL", "VA", "T1", "VR"])
        if cu is None:
            continue
        inner = ndimage.binary_erosion(cu, iterations=4)
        Y, a = frame(f)
        s_, _v = _sat_val(a)
        n_ = inner & (s_ < 0.25)
        if n_.sum() >= 100 and 40 <= float(np.median(Y[n_])) <= 200:
            greys.append((f, round(float(np.median(Y[n_]))), int(n_.sum())))
    rep.check("PLAN-CUT-GREY-A", len(greys), "<=", 1, f"frames f{getattr(P, 'IRIS_A', (119, 125))[0] - 3}-{getattr(P, 'IRIS_A', (119, 125))[1] + 5} whose cut interior has >= 100 neutral px "
              f"(sat < 0.25) at median luma 40-200: {greys}")
    # V9 PLAN-EXIT-EVENTS (plan) and PLAN-EXIT-SPARK (pixels)
    ev = {"Bridge wipe": P.EXIT_SWEEP["Bridge"][1] - P.EXIT_SWEEP["Bridge"][0],
          "pillar wipe": P.EXIT_SWEEP["RedPillar"][1] - P.EXIT_SWEEP["RedPillar"][0],
          "type out": P.TYPE_EXIT[1] - P.TYPE_EXIT[0],
          "lower cut out": P.EXIT_CLOSE["L"][1] - P.EXIT_CLOSE["L"][0],
          "upper cut closes": P.EXIT_CLOSE["U"][1] - P.EXIT_CLOSE["U"][0],
          "hairline back": P.HAIR_EXIT_LEN[-1][0] - P.HAIR_EXIT_LEN[-2][0],
          "last spark": sum(1 for f in range(B(300), P.F_END + 1) if P.keys(P.SPARK, f) > 1e-3)}
    k_ = min(ev, key=ev.get)
    rep.check("PLAN-EXIT-EVENTS", ev[k_], ">=", 4, f"shortest exit event: {k_}; all (frames): {ev}")
    hair_gone = P.HAIR_EXIT_LEN[-1][0]
    sp = []
    for f in range(hair_gone, P.F_END + 1):
        Y, _a = frame(f)
        n_ = int((Y >= 200).sum())
        if n_ >= 6:
            sp.append((f, n_))
    rep.check("PLAN-EXIT-SPARK", len(sp), ">=", 2, f"frames from f{hair_gone} (hairline gone) with the last spark >= 6 px "
              f"at luma >= 200: {sp}")
    # V10 PLAN-LONE-BAR
    lone = []
    lr = range(P.CUT - 11, P.CUT) if (getattr(P, "STRAND_ON", False) or getattr(P, "COMB_ON", False)) else range(170, 181)
    for f in lr:
        m_ = frame(f)[0] > 40
        if ndimage.label(ndimage.binary_dilation(m_, iterations=1))[1] == 1:
            lone.append(f)
    rep.check("PLAN-LONE-BAR", len(lone), ">=", 4, f"frames f{lr[0]}-{lr[-1]} with exactly one bar (components after a 1 px "
              f"dilation): {lone}")
    # V11 PLAN-GLINT-SPILL: no glint light outside the block
    g0, g1 = P.GLINT_U[0], P.GLINT_L[1]
    _Y, a0 = frame(g0 - 4)
    s0, v0 = _sat_val(a0)
    blockm = _largest((s0 > 0.5) & (v0 > 60))
    ys_, xs_ = np.nonzero(blockm)
    box = np.zeros_like(blockm)
    box[max(0, ys_.min() - 1):ys_.max() + 2, max(0, xs_.min() - 1):xs_.max() + 2] = True
    ref = a0.astype(int)
    spill = []
    for f in range(g0, g1 + 1):
        _Y, a = frame(f)
        d = np.abs(a.astype(int) - ref).max(axis=2) > 20
        spill.append((f, int((d & ~box).sum())))
    wf = max(spill, key=lambda t: t[1])
    rep.check("PLAN-GLINT-SPILL", wf[1], "<=", 30, f"largest count of px changed by > 20 outside the block's box, "
              f"f{g0}-{g1}, at f{wf[0]}; frames over 30: {[t for t in spill if t[1] > 30][:8]}")
    # V12 PLAN-BAR-RED-SAT
    meds = []
    rr = range(P.STRAND_PUSH[0] - 4, P.STRAND_GATHER[0]) if getattr(P, "STRAND_ON", False) else range(146, 151)   # V13: the wall
    if getattr(P, "COMB_ON", False):
        rr = range(150, P.COMB_GATHER[0])                                                   # v10: the comb's wall
    for f in rr:
        _Y, a = frame(f)
        mx, mn = a.max(axis=2), a.min(axis=2)
        r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
        red = (r_ >= g_) & (r_ >= b_) & (mx > 60) & ((g_ - b_) / np.maximum(mx - mn, 1) < 0.33) & (mx - mn > 0)
        s_ = (mx - mn) / np.maximum(mx, 1)
        meds.append((f, round(float(np.median(s_[red])), 3) if red.sum() >= 50 else None))
    vals = [m_ for _f, m_ in meds if m_ is not None]
    rep.check("PLAN-BAR-RED-SAT", min(vals) if vals else 0.0, ">=", 0.8, f"median saturation of red-hued lit px "
              f"(hue < 20 deg), f{rr[0]}-{rr[-1]}: {meds}")


def _tensor(Y, exclude=None):
    """Structure-tensor strand orientation and least-squares vanishing point; the same method as NF_01's
    3_measurements/nf_strands.py, so v05 and the reference are measured alike. Returns (signed angle 0..180, + =
    rising to the right; coherence; vp (u, v) px or None; eigen ratio). `exclude` (bool HxW, v08): gradient samples
    there are left out, instead of zeroing pixels, which draws false edges along what was zeroed."""
    from scipy import ndimage
    Ys = ndimage.gaussian_filter(Y, 1.0)
    gx, gy = ndimage.sobel(Ys, 1), ndimage.sobel(Ys, 0)
    m = np.hypot(gx, gy)
    ok = np.ones_like(m, bool) if exclude is None else ~exclude
    w = (m > max(np.percentile(m[ok], 80), 1e-6)) & ok
    if w.sum() < 50:
        return None, 0.0, None, 0.0
    jxx, jyy, jxy = (gx * gx)[w].sum(), (gy * gy)[w].sum(), (gx * gy)[w].sum()
    th_g = 0.5 * np.degrees(np.arctan2(2 * jxy, jxx - jyy))
    sgn = float((-(th_g + 90)) % 180)
    coh = float(np.hypot(jxx - jyy, 2 * jxy) / max(jxx + jyy, 1e-6))
    ys, xs = np.nonzero(w)
    n = np.stack([gx[w], gy[w]], 1)
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    wt = m[w]
    A = (n[:, :, None] * n[:, None, :] * wt[:, None, None]).sum(0)
    b = (n * ((n[:, 0] * xs + n[:, 1] * ys) * wt)[:, None]).sum(0)
    ev = np.linalg.eigvalsh(A)
    vp = tuple(np.linalg.solve(A, b)) if ev[0] / ev[1] > 0.02 else None
    return sgn, coh, vp, float(ev[0] / ev[1])


def v13_checks(rep, vdir, res):
    """V13 (v05 strand act, V05_DESIGN.md V13): measured from pixels with NF_01's own method."""
    from scipy import ndimage, stats
    W, H = res
    fp = vdir / "frames"
    log = json.load(open(vdir / "blocking_log.json"))["v05"]["v13"]
    phi_end = log["phi_end"]

    def frame(f):
        return luma(Image.open(fp / f"f{f:04d}.png"))
    # PLAN-STRAND-VP: frames whose measured vanishing point is inside the picture (NF_01: 1.12 s)
    # from the crossing (f146): before it the mark's own faces fill the frame (lit share 0.68-0.78 at f138-145) and
    # their edges, not the strands, set the measured VP (a first window from f140 counted 6 such frames)
    inside, plan_in, devs = [], [int(f) for f, v in log["vp_px"].items() if v and 0 <= v[0] <= W and 0 <= v[1] <= H], []
    v0 = getattr(P, "STRAND_VP_FROM", P.STRAND_DIR[1][0])       # v07: explicit (the crossing, f146)
    v1 = getattr(P, "STRAND_TURN_END", P.STRAND_DIR[-2][0])     # v07: explicit (the turn's end, f173)
    for f in range(v0, v1):
        sgn, coh, vp, cond = _tensor(frame(f)[0])
        if vp is not None and 0 <= vp[0] <= W and 0 <= vp[1] <= H:
            inside.append(f)
            pv = log["vp_px"].get(str(f))
            if pv:
                devs.append(math.hypot(vp[0] - pv[0], vp[1] - pv[1]))
    rep.check("PLAN-STRAND-VP", len(inside), ">=", 10,
              f"frames f{v0}-{v1 - 1} with the measured VP inside the picture: "
              f"f{inside[0] if inside else '-'}-{inside[-1] if inside else '-'} ({len(inside) / P.FPS:.2f} s; plan "
              f"{len(plan_in)} f f{min(plan_in) if plan_in else '-'}-{max(plan_in) if plan_in else '-'}; NF_01 1.12 s). "
              f"Measured minus planned VP: median {np.median(devs) if devs else float('nan'):.1f} px, "
              f"max {max(devs) if devs else float('nan'):.1f} px")
    # PLAN-STRAND-TURN: measured strand angle against the plan's roll once the strands are parallel
    a0, a1 = v1, P.STRAND_GATHER[0]
    errs, rows = [], []
    for f in range(a0, a1):
        sgn, coh, _vp, _c = _tensor(frame(f)[0])
        want = P.strand_roll(f, phi_end)
        e = (sgn - want + 90) % 180 - 90
        errs.append(e)
        rows.append(f"f{f} {sgn:.1f}/{want:.1f}")
    rms = float(np.sqrt(np.mean(np.square(errs))))
    rep.check("PLAN-STRAND-TURN", round(rms, 2), "<=", 3.0,
              f"rms of measured minus planned strand angle f{a0}-{a1 - 1} (deg, measured/plan): "
              f"{', '.join(rows[::4])}")
    # PLAN-STRAND-ORDER and -CONT on the settled wall, before the push
    w0, w1 = P.STRAND_ROLL[1] - 15, P.STRAND_PUSH[0] + 4
    rhos, conts = [], []
    for f in range(w0, w1 + 1):
        Y, a = frame(f)
        sgn, _coh, _vp, _c = _tensor(Y)
        mx, mn = a.max(axis=2), a.min(axis=2)
        sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
        d = np.maximum(mx - mn, 1e-6)
        r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
        hue = np.where(mx == r_, ((g_ - b_) / d) % 6, np.where(mx == g_, (b_ - r_) / d + 2, (r_ - g_) / d + 4)) * 60
        hue = np.where(hue > 300, hue - 360, hue)
        m = (Y > 40) & (sat > 0.3)
        if m.sum() < 200:
            continue
        th = math.radians(sgn)
        nx, ny = -math.sin(th), -math.cos(th)            # normal to the strand direction (image y down)
        vv, uu = np.nonzero(m)
        across = nx * (uu - W / 2) + ny * (vv - H / 2)
        rhos.append(abs(float(stats.spearmanr(hue[m], across)[0])))
        # continuity: share of lit px in 8-connected shapes that touch two different borders of the picture (a strand
        # that runs edge to edge). Calibrated on synthetic 0.8-2.2 px lines: continuous 1.00, dashed 0.03 (53.7 and 90
        # deg). Same metric on NF_01's wall 9.7-11.0 s: median 0.985 (0.93-0.998). Merged neighbours count as one shape.
        lab, nl = ndimage.label(Y > 40, structure=np.ones((3, 3)))
        if nl:
            bt = [set(np.unique(lab[0])), set(np.unique(lab[-1])), set(np.unique(lab[:, 0])), set(np.unique(lab[:, -1]))]
            ok = [i for i in range(1, nl + 1) if sum(i in b_ for b_ in bt) >= 2]
            conts.append(float(np.isin(lab, ok).sum() / max((lab > 0).sum(), 1)))
    rep.check("PLAN-STRAND-ORDER", round(min(rhos), 3) if rhos else None, ">=", 0.6,
              f"|Spearman| of hue against the across position, lit saturated px, f{w0}-{w1}: min "
              f"{min(rhos):.2f}, median {np.median(rhos):.2f} (NF_01 0.67-0.84)" if rhos else "no wall frames")
    rep.check("PLAN-STRAND-CONT", round(float(np.median(conts)), 3) if conts else None, ">=", 0.85,
              f"share of lit px (luma > 40) in shapes running border to border, median over f{w0}-{w1}: "
              f"range {min(conts):.3f}-{max(conts):.3f} (same metric on NF_01's wall: 0.93-0.998, median 0.985)" if conts else "no wall frames")
    # PLAN-STRAND-WHITE: the cores stay coloured
    worst = (0.0, v0)
    for f in range(v0, P.CUT):
        Y, a = frame(f)
        mx, mn = a.max(axis=2), a.min(axis=2)
        lit_ = Y > 40
        nw = float(((mx - mn) / np.maximum(mx, 1) < 0.25)[lit_ & (mx > 200)].sum() / max(lit_.sum(), 1))
        worst = max(worst, (nw, f))
    rep.check("PLAN-STRAND-WHITE", round(worst[0], 4), "<=", 0.03,
              f"largest near-white share of lit px (saturation < 0.25 and max channel > 200; NF_01's definition, "
              f"NF_01 wall <= 0.008), f{v0}-{P.CUT - 1}, at f{worst[1]}")


def _strand_widths(Y, sgn, thr=40, n_lines=7):
    """Widths (px) of the lit runs crossed by lines perpendicular to the strand direction `sgn` (the _tensor angle),
    sampled every 0.25 px with bilinear interpolation, on n_lines lines spread along the strand direction."""
    from scipy import ndimage
    H, W = Y.shape
    th = math.radians(sgn)
    dx, dy = math.cos(th), -math.sin(th)                 # strand direction (image y down)
    nx, ny = -math.sin(th), -math.cos(th)               # its normal
    L = math.hypot(W, H)
    t = np.arange(-L / 2, L / 2, 0.25)
    out = []
    for s in np.linspace(-0.3, 0.3, n_lines) * W:
        cu, cv = W / 2 + s * dx, H / 2 + s * dy
        u, v = cu + t * nx, cv + t * ny
        ok = (u >= 0) & (u <= W - 1) & (v >= 0) & (v <= H - 1)
        if ok.sum() < 8:
            continue
        val = ndimage.map_coordinates(Y, [v[ok], u[ok]], order=1) > thr
        run = 0
        for b in np.append(val, False):
            if b:
                run += 1
            elif run:
                out.append(run * 0.25)
                run = 0
    return [w for w in out if w >= 0.5]


def v06_checks(rep, vdir, tA, mark3, cutw, res):
    """v06 (stages/blocking/v06/V06_DESIGN.md): V20 PLAN-WINDOW-DARK, V22 PLAN-EMANATE-OUT / -ROOT / -HUE, V21
    PLAN-LAST-THIN / -EDGE, V19 PLAN-GOLD-SAT. All pixel checks; they also run on v05 for comparison."""
    from PIL import ImageDraw
    from scipy import ndimage
    W, H = res
    fp = vdir / "frames"
    log13 = json.load(open(vdir / "blocking_log.json"))["v05"]["v13"]
    idx = {f: i for i, f in enumerate(tA["frames"])}

    def frame(f):
        return luma(Image.open(fp / f"f{f:04d}.png"))

    def proj_mask(f, pts3):
        i = idx[f]
        M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
        lens = tA["objects"]["CamA"]["lens"][i]
        pp = [project(M, lens, 36.0, res, p) for p in pts3]
        if any(d <= 0.02 for _u, _v, d in pp):
            return None
        im = Image.new("L", (W, H), 0)
        ImageDraw.Draw(im).polygon([(u, v) for u, v, _d in pp], fill=1)
        return np.asarray(im).astype(bool)

    def hue_sat(a):
        a = a.astype(float)
        mx, mn = a.max(axis=2), a.min(axis=2)
        d = np.maximum(mx - mn, 1e-6)
        r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
        hue = np.where(mx == r_, ((g_ - b_) / d) % 6, np.where(mx == g_, (b_ - r_) / d + 2, (r_ - g_) / d + 4)) * 60
        return np.where(hue > 300, hue - 360, hue), np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    cut3 = [np.array([cutw[k][0], 0.0, cutw[k][1]]) for k in ("VL", "VA", "T1", "VR")]
    # V20 PLAN-WINDOW-DARK: the open cut reads as a dark window (v05: 0.00 on every frame f104-144)
    f_end = getattr(P, "STRAND_FILL", (137, 150))[0]    # from STRAND_FILL the bundle beyond the plane shows by design
    rows = []
    for f in range(108, f_end):
        if f not in idx or not (fp / f"f{f:04d}.png").exists():
            continue
        cu = proj_mask(f, cut3)
        if cu is None:
            continue
        inner = ndimage.binary_erosion(cu, iterations=2)
        if inner.sum() < 30:
            continue
        Y, _a = frame(f)
        rows.append((f, round(float((Y[inner] < 20).mean()), 2)))
    med = float(np.median([r for _f, r in rows])) if rows else 0.0
    rep.check("PLAN-WINDOW-DARK", round(med, 3), ">=", 0.4,
              f"median share of px with luma < 20 inside the upper cut (eroded 2 px), f108-{f_end - 1}: "
              f"{rows[::3]} (v05 report: 0.00 on every frame f104-144)")
    # V22 the strands emanate from the M (Director, 1 Dec 2026): light OUTSIDE the M's silhouette (outline + cut),
    # connected to it, redder on the left
    o0, o1 = P.STRAND_OPEN0 + 10, f_end - 1
    outs, roots, dh = [], [], []
    for f in range(o0, o1 + 1):
        if f not in idx or not (fp / f"f{f:04d}.png").exists():
            continue
        mk, cu = proj_mask(f, mark3), proj_mask(f, cut3)
        if mk is None:
            continue
        sil = ndimage.binary_dilation(mk | (cu if cu is not None else False), iterations=2)
        Y, a = frame(f)
        hue, sat = hue_sat(a)
        litm = Y > 40
        out = litm & (sat > 0.3) & ~sil
        outs.append((f, round(float(out.mean()), 4)))
        if out.sum() >= 30:
            lab, _n = ndimage.label(litm, structure=np.ones((3, 3)))
            touch = np.setdiff1d(np.unique(lab[litm & sil]), [0])
            roots.append((f, round(float(np.isin(lab[out], touch).mean()), 3)))
            vp = log13.get("vp_px", {}).get(str(f))
            vu = vp[0] if vp else W / 2
            uu = np.nonzero(out)[1]
            hl, hr = hue[out][uu < vu], hue[out][uu >= vu]
            if hl.size >= 15 and hr.size >= 15:
                dh.append((f, round(float(np.median(hl) - np.median(hr)), 1)))
    om = float(np.median([s for _f, s in outs])) if outs else 0.0
    rep.check("PLAN-EMANATE-OUT", round(om, 4), ">=", 0.005,
              f"median share of the frame lit (luma > 40, sat > 0.3) OUTSIDE the M's silhouette (outline + cut, "
              f"dilated 2 px), f{o0}-{o1}: {outs[::3]} (PROPOSAL limit)")
    rm = min(r for _f, r in roots) if roots else 0.0
    rep.check("PLAN-EMANATE-ROOT", round(rm, 3), ">=", 0.9,
              f"smallest share of that outside light in shapes that touch the M (8-connected, luma > 40), frames "
              f"with >= 30 outside px: {roots[::3]}" if roots else "no frame with >= 30 lit px outside the M")
    dm = float(np.median([d for _f, d in dh])) if dh else 0.0
    rep.check("PLAN-EMANATE-HUE", round(dm, 1), "<=", -5.0,
              f"median hue (deg, red 0, orange ~25) of the outside light left of the vanishing point minus right of it: "
              f"{dh[::3]} (negative = redder on the left, like the faces)" if dh else "too few outside px on a side")
    # V21 PLAN-LAST-THIN / -EDGE: the last strand is as thin as the wall's and runs edge to edge
    w0, w1 = P.STRAND_ROLL[1] - 15, P.STRAND_PUSH[0] + 4
    wall = []
    for f in range(w0, w1 + 1):
        Y, _a = frame(f)
        sgn = _tensor(Y)[0]
        if sgn is not None:
            wall += _strand_widths(Y, sgn)
    last, edges = [], []
    for f in range(P.CUT - 4, P.CUT):
        Y, _a = frame(f)
        sgn = _tensor(Y)[0]
        if sgn is None:
            continue
        ws_ = _strand_widths(Y, sgn)
        if ws_:
            last.append((f, round(float(np.median(ws_)), 2)))
        lab, nl = ndimage.label(Y > 40, structure=np.ones((3, 3)))
        if nl:
            big = np.bincount(lab.ravel())[1:].argmax() + 1
            bt = [lab[0], lab[-1], lab[:, 0], lab[:, -1]]
            edges.append((f, sum(bool((b_ == big).any()) for b_ in bt)))
    wm = float(np.median(wall)) if wall else float("nan")
    lm = max(w for _f, w in last) if last else float("nan")
    rep.check("PLAN-LAST-THIN", round(lm / wm, 2) if wall and last else None, "<=", 1.5,
              f"widest median width of the last strand f{P.CUT - 4}-{P.CUT - 1} {last} px over the wall's median "
              f"{wm:.2f} px (f{w0}-{w1}, {len(wall)} runs; perpendicular profiles, luma > 40)")
    ne = min(n for _f, n in edges) if edges else 0
    rep.check("PLAN-LAST-EDGE", ne, ">=", 2, f"picture borders touched by the largest lit shape, f{P.CUT - 4}-"
              f"{P.CUT - 1}: {edges}")
    # V19 PLAN-GOLD-SAT: the far (gold) strands near the VP stay saturated (v05's pale gold read grey-tan)
    gs = []
    for f in range(150, 159):
        Y, a = frame(f)
        hue, sat = hue_sat(a)
        g_ = (Y > 40) & (hue >= 30) & (hue <= 55) & (a.max(axis=2) > 60)
        if g_.sum() >= 30:
            gs.append((f, round(float(np.median(sat[g_])), 3), int(g_.sum())))
    gm = float(np.median([s for _f, s, _n in gs])) if gs else 0.0
    rep.check("PLAN-GOLD-SAT", round(gm, 3), ">=", 0.6,
              f"median saturation of gold-hued lit px (hue 30-55 deg), f150-158 (frame, sat, px): {gs[::2]} "
              f"(PROPOSAL limit)")


def v07_checks(rep, vdir, res):
    """v07 (stages/blocking/v07/V07_DESIGN.md): V23 PLAN-FLOW, V24 PLAN-ROLL-CONT, V25 PLAN-GATHER-STEP and
    PLAN-LONE-MOVE, V26 PLAN-EXIT-LEN and PLAN-EXIT-HUE, V27 PLAN-SEAL-HALO. All pixel checks; they also run on v06
    for comparison. Checks that need consecutive frames are skipped (with a note) when a frame is missing."""
    from scipy import ndimage
    W, H = res
    fp = vdir / "frames"

    def have(fs):
        return all((fp / f"f{f:04d}.png").exists() for f in fs)

    def frame(f):
        return luma(Image.open(fp / f"f{f:04d}.png"))
    # V23 PLAN-FLOW: something moves on every frame of the pass-through (v06: mean |dY| 1.4 at f146)
    if have(range(137, 166)):
        diffs, prev = [], frame(137)[0]
        for f in range(138, 166):
            Y = frame(f)[0]
            diffs.append((f, round(float(np.abs(Y - prev).mean()), 1)))
            prev = Y
        lo = min(diffs, key=lambda t: t[1])
        rep.check("PLAN-FLOW", lo[1], ">=", 5.0, f"smallest mean |dY| (luma, whole frame) f138-165 at f{lo[0]}; every "
                  f"3rd frame: {diffs[::3]} (PROPOSAL limit)")
    else:
        rep.note("PLAN-FLOW not run: f137-165 are not all rendered.")
    # V24 PLAN-ROLL-CONT: the turn hands over to the roll without stopping at horizontal (v06: 0.8 deg/f between peaks
    # of 6.5 and 5.2). Angular speed = frame-to-frame change of the structure-tensor angle, frames with coherence
    # >= 0.85 (parallel strands; before that the strands radiate from a VP inside the picture and the angle is moot).
    r0 = getattr(P, "STRAND_ROLL", (171, 195, 2.25))[0]
    fr_ = range(158, max(r0, 171) + 9)
    if have(fr_):
        ang = {}
        for f in fr_:
            s, coh, _vp, _c = _tensor(frame(f)[0])
            if s is not None and coh >= 0.85:
                ang[f] = s
        sp = {f: round(abs((ang[f] - ang[f - 1] + 90) % 180 - 90), 2) for f in ang if f - 1 in ang}
        pk = [f for f in sp if 160 <= f <= 170]
        if pk:
            fpk = max(pk, key=sp.get)
            after = [f for f in sp if f > fpk]
            frl = max(after, key=sp.get) if after else fpk
            seg = [sp[f] for f in sp if fpk <= f <= frl]
            ratio = min(seg) / max(min(sp[fpk], sp[frl]), 1e-6)
            rep.check("PLAN-ROLL-CONT", round(ratio, 2), ">=", 0.5,
                      f"smallest angular speed between the turn's peak (f{fpk}, {sp[fpk]} deg/f) and the next peak "
                      f"(f{frl}, {sp[frl]} deg/f) over the smaller peak; 1.0 = no dip. Speeds (deg/f): "
                      f"{', '.join(f'f{f} {v}' for f, v in sorted(sp.items()))}")
        else:
            rep.note("PLAN-ROLL-CONT not run: no parallel-strand frame f160-170.")
    else:
        rep.note("PLAN-ROLL-CONT not run: f158-179 are not all rendered.")
    # V25 PLAN-GATHER-STEP: the strands go out without a one-frame collapse (v06: 3448 -> 680 lit px, f194 -> f195)
    g0 = getattr(P, "STRAND_PUSH", (184, 196))[0]
    if have(range(g0, P.CUT)):
        litn = {f: int((frame(f)[0] > 40).sum()) for f in range(g0, P.CUT)}
        drops = [(f, round(1 - litn[f] / max(litn[f - 1], 1), 2)) for f in range(g0 + 1, P.CUT)]
        worst = max(drops, key=lambda t: t[1])
        rep.check("PLAN-GATHER-STEP", worst[1], "<=", 0.5,
                  f"largest one-frame drop of the lit px (luma > 40) f{g0}-{P.CUT - 1}, at f{worst[0] - 1} -> f{worst[0]}; "
                  f"lit px: {list(litn.values())} (PROPOSAL limit)")
    else:
        rep.note("PLAN-GATHER-STEP not run: the gather frames are not all rendered.")
    # V25 PLAN-LONE-MOVE: the lone strand still moves into the cut (v06: mean |dY| 0.5-0.6 on f195-198)
    lf = range(P.CUT - 5, P.CUT)
    if have(lf):
        Ys = {f: frame(f)[0] for f in lf}
        dd = [(f, round(float(np.abs(Ys[f] - Ys[f - 1]).mean()), 2)) for f in range(P.CUT - 4, P.CUT)]
        offs = []
        for f in lf:
            m = Ys[f] > 40
            sgn = _tensor(Ys[f])[0]
            if m.sum() < 20 or sgn is None:
                continue
            th = math.radians(sgn)
            nx, ny = -math.sin(th), -math.cos(th)
            vv, uu = np.nonzero(m)
            w = Ys[f][m]
            offs.append((f, round(float(((nx * (uu - W / 2) + ny * (vv - H / 2)) * w).sum() / w.sum()), 2)))
        mv = [round(b[1] - a[1], 2) for a, b in zip(offs, offs[1:])]
        lo = min(dd, key=lambda t: t[1])
        rep.check("PLAN-LONE-MOVE", lo[1], ">=", 1.0,
                  f"smallest mean |dY| f{P.CUT - 4}-{P.CUT - 1} (at f{lo[0]}): {dd}; the lit line's luma-weighted "
                  f"offset along its normal (px) {offs}, moves {mv} px/f (PROPOSAL limit)")
    else:
        rep.note("PLAN-LONE-MOVE not run: the last frames before the cut are not all rendered.")
    # V26 PLAN-EXIT-LEN / -HUE: the exit hairline never grows, and its glow is not green (v06: 31 -> 35 -> 46 px,
    # f344-346; glow RGB (31, 39, 28) at f346, VERIFIED by diag/tint_test*: the denoiser beside the glossy pieces)
    e0 = getattr(P, "EXIT_CLOSE", {"U": (341, 346)})["U"][0] - 3
    ef = range(e0, B(353))
    if have(ef):
        lens, hues = [], []
        for f in ef:
            Y, a = frame(f)
            m = Y > 200
            if m.sum() >= 3:
                big = _largest(m)
                vv, uu = np.nonzero(big)
                pts = np.stack([uu, vv], 1).astype(float)
                c = pts.mean(0)
                if len(pts) > 2:
                    _ev, evec = np.linalg.eigh(np.cov((pts - c).T))
                    pr = (pts - c) @ evec[:, -1]
                    lens.append((f, int(round(pr.max() - pr.min() + 1))))
                else:
                    lens.append((f, 1))
            g = (Y > 20) & (Y <= 100)
            if f >= e0 + 2 and g.sum() >= 50:
                hues.append((f, round(float(np.median(a[..., 1][g] - a[..., 0][g])), 1)))
        grow = [(b[0], b[1] - a[1]) for a, b in zip(lens, lens[1:])]
        gmax = max(grow, key=lambda t: t[1]) if grow else (None, 0)
        rep.check("PLAN-EXIT-LEN", gmax[1], "<=", 2,
                  f"largest one-frame growth (px) of the longest bright shape (luma > 200, principal extent), f{e0}-{B(352)}, "
                  f"at f{gmax[0]}; lengths {lens}")
        hmax = max(hues, key=lambda t: t[1]) if hues else (None, 0.0)
        rep.check("PLAN-EXIT-HUE", hmax[1], "<=", 2.0,
                  f"largest per-frame median of G - R over the glow px (luma 20-100, frames with >= 50), f{e0 + 2}-{B(352)}, "
                  f"at f{hmax[0]}: {hues} (> 0: greener than red; a neutral white's edges round to +-1; PROPOSAL limit)")
    else:
        rep.note("PLAN-EXIT-LEN / -HUE not run: the exit frames are not all rendered.")
    # V27 PLAN-SEAL-HALO: lit px outside the lock-up when the cut lights again (v06: 877 at f250)
    ref_f = P.TYPE_EXIT[0] - 5
    sf = range(P.RESOLVE - 1, P.RESOLVE + 8)
    if have(list(sf) + [ref_f]):
        mk = ndimage.binary_dilation(frame(ref_f)[0] > 20, iterations=2)
        outs = [(f, int(((frame(f)[0] > 20) & ~mk).sum())) for f in sf]
        worst = max(outs, key=lambda t: t[1])
        rep.check("PLAN-SEAL-HALO", worst[1], "<=", 100,
                  f"largest count of px with luma > 20 outside the lock-up (lit at f{ref_f}, dilated 2 px), "
                  f"f{sf[0]}-{sf[-1]}, at f{worst[0]}: {outs} (PROPOSAL limit)")
    else:
        rep.note("PLAN-SEAL-HALO not run: the seal frames are not all rendered.")


def v08_checks(rep, vdir, res):
    """v08 (stages/blocking/v08/V08_DESIGN.md): V28 PLAN-FACE-OUT and PLAN-VP-MONO (the crossing), V29
    PLAN-GATHER-SPREAD, V30 PLAN-SPARK-FADE (pixels) and V31 PLAN-LETTER-ORDER (the plan's keys, which the scene keys
    exactly; the letters touch at 320 px, so pixels cannot separate them). They also run on v07 for comparison.
    Pixel checks are skipped (with a note) when a frame is missing."""
    from scipy import ndimage
    from scipy.stats import spearmanr
    W, H = res
    fp = vdir / "frames"

    def have(fs):
        return all((fp / f"f{f:04d}.png").exists() for f in fs)

    def frame(f):
        return luma(Image.open(fp / f"f{f:04d}.png"))

    def sat_of(a):
        mx, mn = a.max(-1), a.min(-1)
        return (mx - mn) / np.maximum(mx, 1)
    # V28 PLAN-FACE-OUT: the faces leave steadily, not in two frames (v07: solid share 0.15 -> 0.06 -> 0.02, f140-142)
    ff = range(128, 147)
    if have(ff):
        sh = []
        for f in ff:
            Y, a = frame(f)
            loc = ndimage.uniform_filter(Y, 7)
            var = ndimage.uniform_filter(Y * Y, 7) - loc * loc
            sh.append((f, round(float(((var < 30) & (sat_of(a) > 0.4) & (Y > 60)).mean()), 3)))
        drops = [(b[0], round(a[1] - b[1], 3)) for a, b in zip(sh, sh[1:])]
        w = max(drops, key=lambda t: t[1])
        rep.check("PLAN-FACE-OUT", w[1], "<=", 0.04,
                  f"largest one-frame drop of the solid-face share (px with 7x7 luma variance < 30, sat > 0.4, luma > "
                  f"60), f128-146, at f{w[0] - 1} -> f{w[0]}; shares {sh} (PROPOSAL limit)")
    else:
        rep.note("PLAN-FACE-OUT not run: f128-146 are not all rendered.")
    # V28 PLAN-VP-MONO: the strands' meeting point never rises on its way down (v07: y 83 -> 74, f142 -> f145)
    vf = range(136, 163)
    if have(vf):
        ys = []
        for f in vf:
            Y, a = frame(f)
            # the white rims and cuts are not strands. Amended (V08_DESIGN.md, before the v08 render): gradients
            # within 3 px of near-white px are left out; zeroing those px (the first definition) drew false edges
            # along the rims -- variant B with the rims dark measured a 1.3 px rise, with them 7.0 px.
            wm = (sat_of(a) < 0.3) & (Y > 120)
            ex = ndimage.binary_dilation(wm, iterations=3) if wm.any() else wm
            _s, _c, vp, _r = _tensor(Y, exclude=ex)
            if vp is not None and -W <= vp[0] <= 2 * W and -H <= vp[1] <= 2 * H:
                ys.append((f, round(float(vp[1]), 1)))
        run, worst = -1e9, (None, 0.0)
        for f, y in ys:
            run = max(run, y)
            if run - y > worst[1]:
                worst = (f, round(run - y, 1))
        rep.check("PLAN-VP-MONO", worst[1], "<=", 2.0,
                  f"largest rise (px) of the strands' meeting point above the lowest it has been so far (least-squares "
                  f"intersection; gradients within 3 px of near-white px left out; image y grows downward), f136-162, at f{worst[0]}; y: {ys} "
                  f"(PROPOSAL limit)")
    else:
        rep.note("PLAN-VP-MONO not run: f136-162 are not all rendered.")
    # V29 PLAN-GATHER-SPREAD: the wall goes out without large one-frame drops (v07: -38 % at f186, -44 % at f191)
    gf = range(180, P.CUT)
    if have(gf):
        litn = {f: int((frame(f)[0] > 40).sum()) for f in gf}
        # the wall phase only: while more than 3x the lone strand's light is lit. The last few strands go out one at a
        # time by design, and two strands -> one is a 50 % drop however it is timed
        floor = 3 * litn[P.CUT - 1]
        drops = [(f, round(1 - litn[f] / max(litn[f - 1], 1), 2)) for f in list(gf)[1:] if litn[f - 1] > floor]
        worst = max(drops, key=lambda t: t[1]) if drops else (None, 0.0)
        rep.check("PLAN-GATHER-SPREAD", worst[1], "<=", 0.3,
                  f"largest one-frame drop of the lit px (luma > 40) f180-{P.CUT - 1} while more than 3x the lone "
                  f"strand's ({litn[P.CUT - 1]} px at f{P.CUT - 1}) is lit, at f{worst[0]}; lit px: "
                  f"{list(litn.values())} (PROPOSAL limit; PLAN-GATHER-STEP keeps its 0.5 until the Director decides "
                  f"D-16)")
    else:
        rep.note("PLAN-GATHER-SPREAD not run: f180-198 are not all rendered.")
    # V30 PLAN-SPARK-FADE: the last spark flares, then fades (v07: 607 px on f350-352, then 0)
    sf = range(B(345), P.F_END + 1)
    if have(sf):
        lit = {f: frame(f)[0] > 20 for f in sf}
        last = max((f for f in sf if lit[f].any()), default=None)
        if last is not None:
            vv, uu = np.nonzero(lit[last])
            cy, cx = vv.mean(), uu.mean()
            yy, xx = np.mgrid[0:H, 0:W]
            disk = (yy - cy) ** 2 + (xx - cx) ** 2 <= 15 ** 2
            n = [(f, int((lit[f] & disk).sum())) for f in range(max(sf[0], last - 5), min(P.F_END, last + 1) + 1)]
            pk = max(n, key=lambda t: t[1])
            after = [t for t in n if t[0] >= pk[0]]
            dr = [(b[0], round((a[1] - b[1]) / max(pk[1], 1), 2)) for a, b in zip(after, after[1:])]
            w = max(dr, key=lambda t: t[1]) if dr else (None, 0.0)
            rep.check("PLAN-SPARK-FADE", w[1], "<=", 0.6,
                      f"largest one-frame drop of the last spark's lit px (luma > 20, within 15 px of its last lit "
                      f"position) after its peak, as a share of the peak ({pk[1]} px at f{pk[0]}), at f{w[0]}; "
                      f"px {n} (PROPOSAL limit)")
        else:
            rep.note(f"PLAN-SPARK-FADE not run: no lit spark found f{B(345)}-{P.F_END}.")
    else:
        rep.note(f"PLAN-SPARK-FADE not run: f{B(345)}-{P.F_END} are not all rendered.")
    # V31 PLAN-LETTER-ORDER: the letters go out in the reverse of their arrival (v07: all together, f330-340)
    ms, ss = P.letter_starts()
    starts = list(ms) + list(ss)
    outs = []
    for st in starts:
        o = next((f for f in range(P.TYPE_EXIT[0], P.F_END + 1) if P.letter_level(f, st) <= 0.05), P.F_END)
        outs.append(o)
    rho = 0.0 if len(set(outs)) == 1 else float(spearmanr(starts, outs)[0])
    rep.check("PLAN-LETTER-ORDER", round(rho, 2), "<=", -0.9,
              f"Spearman of each letter's arrival (start frame) against the frame its keyed level falls to <= 0.05 "
              f"(the plan's keys; MICAF then STUDIOS): starts {[round(x, 1) for x in starts]}, out {outs}; spread "
              f"{max(outs) - min(outs)} f (-1 = exactly the reverse of arrival)")


def v09_checks(rep, vdir, tA, mark3, cutw, res):
    """v09 (stages/blocking/v09/V09_DESIGN.md): the Director, "work on the busting forth of the color bars. streamline
    it, let it look clean and more professional". V35 the burst: PLAN-BURST-OVERFACE (no strand over the M's face
    before the depth fill), PLAN-BURST-CONT (each ray runs on from the M's outline to the frame's edge),
    PLAN-BURST-HUE-ORDER (the colour is sorted by the ray's angle), PLAN-BURST-RISE (the burst is born without a jump);
    V33 PLAN-RIM-OUT (the white rims are gone before the full fan). Pixel checks on camera A's frames, written before
    the v09 render and run on v08 first. Missing frames are skipped and reported."""
    from PIL import ImageDraw
    from scipy import ndimage
    from scipy.stats import spearmanr
    W, H = res
    fp = vdir / "frames"
    idx = {f: i for i, f in enumerate(tA["frames"])}
    vp_log = json.load(open(vdir / "blocking_log.json"))["v05"]["v13"].get("vp_px", {})

    def have(f):
        return f in idx and (fp / f"f{f:04d}.png").exists()

    def frame(f):
        return luma(Image.open(fp / f"f{f:04d}.png"))

    def proj_mask(f, pts3):
        i = idx[f]
        M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
        pp = [project(M, tA["objects"]["CamA"]["lens"][i], 36.0, res, p) for p in pts3]
        if any(d <= 0.02 for _u, _v, d in pp):
            return None
        im = Image.new("L", (W, H), 0)
        ImageDraw.Draw(im).polygon([(u, v) for u, v, _d in pp], fill=1)
        return np.asarray(im).astype(bool)

    def hue_sat(a):
        a = a.astype(float)
        mx, mn = a.max(axis=2), a.min(axis=2)
        d = np.maximum(mx - mn, 1e-6)
        r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
        hue = np.where(mx == r_, ((g_ - b_) / d) % 6, np.where(mx == g_, (b_ - r_) / d + 2, (r_ - g_) / d + 4)) * 60
        return np.where(hue > 300, hue - 360, hue), np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    up3 = [np.array([cutw[k][0], 0.0, cutw[k][1]]) for k in ("VL", "VA", "T1", "VR")]
    lo3 = [np.array([cutw[k][0], 0.0, cutw[k][1]]) for k in ("B1", "T2", "B2")]

    def masks(f):
        mk = proj_mask(f, mark3)
        if mk is None:
            return None
        cuts = np.zeros_like(mk)
        for c3 in (up3, lo3):
            cm = proj_mask(f, c3)
            if cm is not None:
                cuts |= cm
        return mk & ~cuts, mk | cuts, cuts               # face, silhouette (outline + cuts), cuts

    def vp_of(f):
        v = vp_log.get(str(f))
        return (v[0], v[1]) if v else (W / 2, H / 2)
    fill0 = P.STRAND_FILL[0]
    # PLAN-BURST-OVERFACE: strands add light, so over the face a strand px is brighter than the face in its column
    # (the face's gradient is horizontal); 25th percentile of the column = the face's own level
    rows = []
    for f in range(110, fill0):
        if not have(f):
            continue
        m_ = masks(f)
        if m_ is None:
            continue
        face, _sil, cuts = m_
        core = ndimage.binary_erosion(face, iterations=3) & ~ndimage.binary_dilation(cuts, iterations=5)
        if core.sum() < 200:
            continue
        Y, _a = frame(f)
        over = np.zeros_like(core)
        for c in np.nonzero(core.any(axis=0))[0]:
            v = Y[core[:, c], c]
            if v.size >= 5:
                over[core[:, c], c] = v > np.percentile(v, 25) + 15
        rows.append((f, round(float(over.sum() / core.sum()), 4)))
    if rows:
        fw, vw = max(rows, key=lambda t: t[1])
        rep.check("PLAN-BURST-OVERFACE", vw, "<=", 0.02,
                  f"largest share of the M's face (eroded 3 px, 5 px clear of the cuts' edges) where strand light lies "
                  f"over it (luma > its column's 25th percentile + 15), f110-{fill0 - 1}, worst f{fw}: {rows[::2]} "
                  f"(PROPOSAL limit)")
    else:
        rep.note("PLAN-BURST-OVERFACE not run: no frames f110-%d" % (fill0 - 1))
    # polar samples about the vanishing point: 0.25 deg x 0.5 px
    th = np.radians(np.arange(0.0, 360.0, 0.25))
    rr = np.arange(0.0, 420.0, 0.5)

    def polar(img, vp, order=1):
        X = vp[0] + np.outer(np.cos(th), rr)
        Yv = vp[1] - np.outer(np.sin(th), rr)
        ins = (X >= 0) & (X <= W - 1) & (Yv >= 0) & (Yv <= H - 1)
        out = ndimage.map_coordinates(img.astype(float), [Yv.clip(0, H - 1), X.clip(0, W - 1)], order=order)
        return out.reshape(X.shape), ins
    # PLAN-BURST-CONT: along each ray that is lit just beyond the M's outline, the share of samples lit out to the edge
    conts = []
    for f in range(116, fill0):
        if not have(f):
            continue
        m_ = masks(f)
        if m_ is None:
            continue
        sil = ndimage.binary_dilation(m_[1], iterations=2)
        Y, _a = frame(f)
        L, ins = polar(Y, vp_of(f))
        S, _ = polar(sil, vp_of(f), order=0)
        Lp = np.maximum(np.maximum(L, np.roll(L, 1, axis=0)), np.roll(L, -1, axis=0))
        cs = []
        for i in range(len(th)):
            si = np.nonzero(S[i] > 0.5)[0]
            ei = np.nonzero(ins[i])[0]
            if si.size == 0 or ei.size == 0:
                continue
            a0, a1 = si.max() + 1, ei.max()
            if a1 - a0 < 20:
                continue
            if (Lp[i, a0:a0 + 10] > 40).mean() < 0.6:
                continue
            cs.append(float((Lp[i, a0:a1] > 40).mean()))
        if cs:
            conts.append((f, round(float(np.median(cs)), 3), len(cs)))
    if conts:
        cm = float(np.median([c for _f, c, _n in conts]))
        rep.check("PLAN-BURST-CONT", round(cm, 3), ">=", 0.85,
                  f"median, over f116-{conts[-1][0]} (the burst before the depth fill), of each frame's median share of a ray lit (luma > 40) from the M's "
                  f"outline (+2 px) to the frame's edge, rays lit just beyond the outline (frame, median, rays): "
                  f"{conts} (PROPOSAL limit)")
    else:
        rep.note("PLAN-BURST-CONT not run: no frames f116-%d" % (fill0 - 1))
    # PLAN-BURST-HUE-ORDER (by 2-degree bins of the px angle about the VP) and the outside light per frame
    # the first strand is gold by design (V19; v06 onward), not part of the sorted gradient: its own angle +-3 deg is
    # left out of the hue order (b2 and v08 f120: its 2-degree bin reads hue 58-60, the gradient's top is 25)
    lg = json.load(open(vdir / "blocking_log.json"))
    l13 = lg["v05"]["v13"]
    if "v09" in l13:
        hair_th = l13["v09"]["hair_theta"]
    else:
        o_, am = l13["first_strand_origin"], lg["points"]["AIM"]
        hair_th = math.degrees(math.atan2(o_[2] - am[2], o_[0] - am[0]))
    hos, outn = [], []
    for f in range(104, min(fill0 + 4, 132)):
        if not have(f):
            continue
        m_ = masks(f)
        if m_ is None:
            continue
        sil = ndimage.binary_dilation(m_[1], iterations=2)
        Y, a = frame(f)
        hue, sat = hue_sat(a)
        o = (Y > 40) & (sat > 0.3) & ~sil
        outn.append((f, int(o.sum())))
        if f < 116 or o.sum() < 300:
            continue
        vy, vx = np.nonzero(o)
        vp = vp_of(f)
        ang = np.degrees(np.arctan2(vp[1] - vy, vx - vp[0]))
        keep = np.abs((ang - hair_th + 180.0) % 360.0 - 180.0) > 3.0
        vy, vx, ang = vy[keep], vx[keep], ang[keep]
        bins = np.floor(ang / 2.0).astype(int)
        med_h, cosb = [], []
        for b_ in np.unique(bins):
            sel = bins == b_
            if sel.sum() >= 10:
                med_h.append(float(np.median(hue[vy[sel], vx[sel]])))
                cosb.append(math.cos(math.radians(2.0 * b_ + 1.0)))
        if len(med_h) >= 10:
            # AMENDED before the v09 render (stages/blocking/v09/diag/hue_order_test.txt): the first definition, the
            # Spearman of the bins' median hue against their cosine >= 0.9, reads 0.84-0.91 on a PERFECTLY sorted
            # burst, because the brand gradient holds one hue over its red third (colour bins 0-2: -1.2 deg) and its
            # orange end (24.7-25.0), so noise ranks the ties. Amended: the largest step BACK, in degrees, of a bin's
            # median hue below the highest median of the bins to its left (bins ordered by cosine, left to right);
            # 0 = never out of order. The Spearman is still reported.
            o_ = np.argsort(cosb, kind="stable")
            hh = np.array(med_h)[o_]
            back = float(np.max(np.maximum.accumulate(hh) - hh))
            hos.append((f, round(back, 1), round(float(spearmanr(cosb, med_h)[0]), 3)))
    if hos:
        hm = float(np.median([h for _f, h, _s in hos]))
        rep.check("PLAN-BURST-HUE-ORDER", round(hm, 1), "<=", 3.0,
                  f"median over f116-{hos[-1][0]} of the largest step back (deg) of the outside light's median hue per "
                  f"2-degree bin about the vanishing point, bins ordered by cosine (red on the left -> orange on the "
                  f"right; 0 = in order), the gold first strand's angle {hair_th:.1f} +-3 deg left out. (frame, step back, Spearman as first defined): {hos[::2]} (AMENDED before the "
                  f"v09 render, see diag/hue_order_test.txt; PROPOSAL limit)")
    if len(outn) >= 3:
        peak = max(n for _f, n in outn)
        steps = [(f2, (n2 - n1) / max(peak, 1), f2 - f1) for (f1, n1), (f2, n2) in zip(outn, outn[1:])]
        fr_, st, gap = max(steps, key=lambda t: t[1])
        rep.check("PLAN-BURST-RISE", round(st, 3), "<=", 0.15,
                  f"largest rise of the outside light (luma > 40, sat > 0.3, outside the M) from one frame to the next "
                  f"as a share of its peak {peak} px, f{outn[0][0]}-{outn[-1][0]}: at f{fr_} over {gap} f "
                  f"(px per frame: {outn[::2]}) (PROPOSAL limit{'; frames missing, so steps span 2 f' if gap > 1 else ''})")
    # PLAN-RIM-OUT (V33): near-white px on the cuts' edges, f139-146
    rim = []
    for f in range(139, 147):
        if not have(f):
            continue
        m_ = masks(f)
        if m_ is None:
            continue
        cuts = m_[2]
        band = ndimage.binary_dilation(cuts ^ ndimage.binary_erosion(cuts), iterations=4)
        Y, a = frame(f)
        _h, sat = hue_sat(a)
        rim.append((f, int(((Y > 150) & (sat < 0.3) & band).sum())))
    if rim:
        rm_ = max(rim, key=lambda t: t[1])
        rep.check("PLAN-RIM-OUT", rm_[1], "<=", 100,
                  f"largest count of near-white px (luma > 150, sat < 0.3) within 4 px of the cuts' edges, f139-146, "
                  f"at f{rm_[0]}: {rim} (the white rims crossing the full fan; PROPOSAL limit)")


def _line_fit(Y, a, thr=30):
    """One lit line: luma-weighted principal axis. Returns (angle deg rising to the right, signed offset from the
    frame's centre along the normal px, rms width px, core RGB (median of the brightest 10 %), lit px)."""
    H, W = Y.shape
    m = Y > thr
    if m.sum() < 20:
        return None
    vv, uu = np.nonzero(m)
    w = Y[m]
    c = np.array([(uu * w).sum() / w.sum(), (vv * w).sum() / w.sum()])
    X = np.stack([uu - c[0], vv - c[1]], 1)
    C = (X * w[:, None]).T @ X / w.sum()
    _ev, evec = np.linalg.eigh(C)
    d = evec[:, 1] if evec[0, 1] >= 0 else -evec[:, 1]
    n = np.array([-d[1], d[0]])
    t = X @ n
    core = Y >= np.percentile(Y[m], 90)
    return (math.degrees(math.atan2(-d[1], d[0])), float(np.dot(c - np.array([W / 2, H / 2]), n)),
            math.sqrt(float((w * t * t).sum() / w.sum())), np.median(a[core], axis=0), int(m.sum()))


def v10_checks(rep, vdir, tA, res):
    """v10 (stages/blocking/v10/V10_DESIGN.md): the Director, "i want the 'M" or this image attached to seamlessly
    transition into the strands of evenly spaced vertical or diagonal strands of colored lights wihch also seamlessly
    transitions into the next frames". V36 the comb: the M's face becomes evenly spaced strands at the keystone's 55 deg,
    which unfold across the frame, gather to the gold one and cut to shot B. Pixel checks against the comb's geometry
    (blocking_log "v10": the gold line and the spacing), written before the v10 render and run on v09 first (v09 has no
    comb: its values show what v09's frames do against the same lines). Missing frames are skipped and reported."""
    from scipy import ndimage
    W, H = res
    fp = vdir / "frames"
    idx = {f: i for i, f in enumerate(tA["frames"])}
    lg = json.load(open(vdir / "blocking_log.json"))
    g10 = lg.get("v10") or {}
    src = "this version's blocking_log"
    if "gold_line" not in g10:                       # v09 and earlier: the comb's lines from the v10 proof's log
        g10 = json.load(open(ROOT / "productions/micaf_ident01/stages/blocking/v10/diag/p2/blocking_log.json"))["v10"]
        src = "v10/diag/p2's blocking_log (this version has no comb)"
    o = np.array(g10["gold_line"]["origin"])
    dvec = np.array(g10["gold_line"]["dir"])
    nvec = np.array([-dvec[1], dvec[0]])
    s_m = float(getattr(P, "COMB_SPACING", 0.0621))
    y_pl = float(getattr(P, "COMB_Y", -0.0045))
    ang_plan = math.degrees(math.atan2(dvec[1], dvec[0]))
    r11 = g10.get("v11") or {}                         # v11 (V37): the roll's pivot and angle, from the build's log
    piv, roll_deg = r11.get("pivot"), float(r11.get("roll_deg") or 0.0)
    if not hasattr(P, "comb_roll_u"):
        roll_deg = 0.0
    g_end = P.COMB_GATHER[0] if hasattr(P, "COMB_ROLL") else 176   # the wall checks run until the gather starts

    def ang_at(f):
        return ang_plan + (roll_deg * P.comb_roll_u(f) if roll_deg else 0.0)

    def adiff(a_, b_):
        return abs((a_ - b_ + 90.0) % 180.0 - 90.0)

    def have(f):
        return f in idx and (fp / f"f{f:04d}.png").exists()

    def frame(f):
        return luma(Image.open(fp / f"f{f:04d}.png"))

    def plane(f):
        """per pixel: the comb index k and the distance to line k's centre in px, on the comb's plane"""
        i = idx[f]
        M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
        c = M[:3, 3]
        fpx = tA["objects"]["CamA"]["lens"][i] / 36.0 * W
        t = y_pl - c[1]
        uu, vv = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
        X = c[0] + t * (uu - W / 2) / fpx
        Z = c[2] - t * (vv - H / 2) / fpx
        al = math.radians(roll_deg * P.comb_roll_u(f)) if roll_deg else 0.0
        if al:                                         # v11: the lookups turn by -alpha about the pivot (the wall rolls)
            dxp, dzp = X - piv[0], Z - piv[1]
            X, Z = piv[0] + dxp * math.cos(al) + dzp * math.sin(al), piv[1] - dxp * math.sin(al) + dzp * math.cos(al)
        v = (X - o[0]) * nvec[0] + (Z - o[1]) * nvec[1]
        qv = P.tunnel_q(f) if hasattr(P, "tunnel_q") and piv is not None else 0.0
        if qv > 0:                                     # v12 (V38): strand k is a line through V (see comb_material)
            uu_ = (X - o[0]) * dvec[0] + (Z - o[1]) * dvec[1]
            a_ = uu_ - ((np.array(piv) - o).dot(dvec))
            q = qv / (P.TUNNEL_L_PX * t / fpx)
            w = P.tunnel_w(f)
            dth = math.radians(P.TUNNEL_DTHETA)
            D = q * a_ + 1.0
            th = np.arctan(q * v / D)
            kc = (1 - w) * v / (D * s_m) + w * th / dth
            k = np.round(kc)
            G = np.abs((1 - w) / (np.cos(th) * s_m) + w * q * np.cos(th) / dth) / np.abs(D)
            return k, np.abs(kc - k) / G * fpx / t, (1.0 / G) * fpx / t, v
        k = np.round(v / s_m)
        return k, np.abs(v - k * s_m) * fpx / t, s_m * fpx / t, v
    tun_fr = {f for f in range(1, P.CUT) if hasattr(P, "tunnel_q") and P.tunnel_q(f) > 0}
    if tun_fr:
        rep.note(f"v12: the tunnel f{min(tun_fr)}-{max(tun_fr)} (tunnel_q > 0): PLAN-COMB-ANGLE and -EVEN measure parallel "
                 "walls and skip these frames; plane() models the tunnel's lines for ONLINE, SEAM, GOLD-TRACE, ROLL-COVER.")
    rep.note(f"v10 checks: the comb's lines from {src}: gold line through ({o[0]:.4f}, {o[1]:.4f}) at {ang_plan:.2f} deg, "
             f"spacing {s_m} m on the plane y {y_pl}.")
    # PLAN-COMB-SWAP (VERIFIED-type): f104 against the same scene rendered with the M kept one more frame
    ref = vdir / "diag" / "swap_one" / "frames" / "f0104.png"
    if have(104) and ref.exists():
        a1 = np.asarray(Image.open(fp / "f0104.png").convert("RGB")).astype(int)
        a0 = np.asarray(Image.open(ref).convert("RGB")).astype(int)
        dd = np.abs(a1 - a0).max(axis=2)
        rep.check("PLAN-COMB-SWAP", int((dd > 2).sum()), "<=", 20,
                  f"px of f104 that differ by > 2 code values from f104 rendered by the same script with the M kept "
                  f"(SF_PLAN_SET COMB_T0 105, diag/swap_one); largest difference {int(dd.max())} (PROPOSAL limit)")
    else:
        rep.note("PLAN-COMB-SWAP not run: no diag/swap_one/frames/f0104.png beside this version's frames.")
    # AMENDED before v10 render 5 (written before it was rendered): the wall checks start once every face band has
    # narrowed into its strand (comb_clock >= COMB_NARROWED), never before f130 (ANGLE, EVEN) / f126 (ONLINE).
    # Render 5's slower clock moves that from f119 to f142; render 4's windows are unchanged by this rule.
    _nar = next((f for f in range(104, P.CUT) if hasattr(P, 'COMB_NARROWED') and P.comb_clock(f) >= P.COMB_NARROWED), 0)
    # PLAN-COMB-ANGLE / -EVEN: the wall, f130-176
    angs, evens = [], []
    w0 = max(130, _nar + (_nar % 2))
    for f in range(w0, g_end + 1, 2):
        if not have(f) or f in tun_fr:
            continue
        Y, _a = frame(f)
        sg, coh, _vp, _r = _tensor(Y)
        if sg is not None:
            angs.append((f, round(sg, 2), round(coh, 3)))
        th = math.radians(sg if sg is not None else ang_at(f))
        ns = np.array([math.sin(th), math.cos(th)])         # screen normal of lines rising at th (v down)
        uu, vv = np.meshgrid(np.arange(W), np.arange(H))
        tt = (uu - W / 2) * ns[0] + (vv - H / 2) * ns[1]
        bins = np.arange(tt.min(), tt.max() + 0.25, 0.25)
        idb = np.digitize(tt.ravel(), bins)
        cnt = np.bincount(idb, minlength=len(bins) + 1)
        sm = np.bincount(idb, weights=Y.ravel(), minlength=len(bins) + 1)
        prof = np.where(cnt >= 20, sm / np.maximum(cnt, 1), np.nan)
        pv = np.nan_to_num(prof)
        pk = [i for i in range(1, len(pv) - 1) if pv[i] >= pv[i - 1] and pv[i] > pv[i + 1] and pv[i] > 40
              and pv[i] == pv[max(0, i - 8):i + 9].max()]
        if len(pk) >= 6:
            sp = np.diff(np.array(pk) * 0.25)
            sp = sp[(sp > 2)]
            _k, _dv, sp_plan, _v = plane(f)
            evens.append((f, round(float(sp.std() / sp.mean()), 3), round(float(sp.mean()), 2), round(sp_plan, 2)))
    # AMENDED after the v10 run (stages/blocking/v10/diag/angle_test.txt): the structure tensor reads lines drawn at
    # exactly 54.97 deg as 56.09-56.14 deg (thin anti-aliased lines, 8-10 px apart), so it is biased by about 1 deg
    # here. The check now fits each strand (8-connected shape, luma > 60, >= 150 px) by its principal axis and takes
    # the median per frame; the tensor's reading is still reported.
    pca = []
    for f in range(w0, g_end + 1, 2):
        if not have(f) or f in tun_fr:
            continue
        Y, _a = frame(f)
        lab, nl = ndimage.label(Y > 60)
        aa = []
        for i_ in range(1, nl + 1):
            vv, uu = np.nonzero(lab == i_)
            if uu.size < 150:
                continue
            Xc = np.stack([uu - uu.mean(), vv - vv.mean()], 1).astype(float)
            _e, ev = np.linalg.eigh(Xc.T @ Xc)
            dd_ = ev[:, 1] if ev[0, 1] >= 0 else -ev[:, 1]
            aa.append(math.degrees(math.atan2(-dd_[1], dd_[0])))
        if len(aa) >= 5:
            # v11: angles are compared modulo 180 (a vertical strand's axis reads +-90)
            aa = [x_ + 180.0 * round((ang_at(f) - x_) / 180.0) for x_ in aa]
            pca.append((f, round(float(np.median(aa)), 3), len(aa), round(ang_at(f), 3)))
    if pca:
        worst = max(pca, key=lambda t: adiff(t[1], t[3]))
        rep.check("PLAN-COMB-ANGLE", round(adiff(worst[1], worst[3]), 3), "<=", 0.5,
                  f"largest |median strand angle - planned angle| (deg; each strand fitted by its principal axis; the "
                  f"plan {ang_plan:.2f} deg plus the v11 roll), wall frames f{w0}-{g_end}, at f{worst[0]}; (frame, median "
                  f"angle, strands, planned): {pca[::3]}; the structure "
                  f"tensor reads (frame, angle, coherence) {angs[::3]}, biased by about +1.1 deg at this angle "
                  f"(AMENDED after the v10 run, diag/angle_test.txt; PROPOSAL limit)")
    else:
        rep.note(f"PLAN-COMB-ANGLE not run: no wall frames f130-{g_end}.")
    if evens:
        worst = max(evens, key=lambda t: t[1])
        dev = max(abs(e[2] / e[3] - 1) for e in evens)
        rep.check("PLAN-COMB-EVEN", worst[1], "<=", 0.08,
                  f"largest coefficient of variation of the spacing between neighbouring strands (peaks of the luma "
                  f"profile across the strands, 0.25-px bins), f{w0}-{g_end}, at f{worst[0]}; measured mean spacing vs plan "
                  f"within {dev * 100:.1f} %; (frame, CV, mean px, plan px): {evens[::3]} (PROPOSAL limit)")
    else:
        rep.note(f"PLAN-COMB-EVEN not run: no wall frames f130-{g_end} with 6 strands or more.")
    # PLAN-COMB-ONLINE: lit px lie on the planned lines (no stray light, no seam, no misplaced strand), f126-190
    ons, seams = [], []
    on_end = g_end + 14                              # render 5: f190 = the gather's start + 14
    for f in range(116, on_end + 1, 2):
        if not have(f):
            continue
        Y, _a = frame(f)
        k, dvp, _sp, v = plane(f)
        lit_ = Y > 40
        hw = np.where(k == 0, getattr(P, "COMB_GOLD_PX", 2.0) / 2, getattr(P, "COMB_W_PX", 1.5) / 2) + 1.5
        off = lit_ & (dvp > hw)
        if f >= max(126, _nar) and lit_.sum() > 200:
            ons.append((f, round(float(1 - off.sum() / lit_.sum()), 4)))
        # SEAM: the M's outline band (camera A projection of the face plane's polygon), px of bands already narrowed
        clk = P.comb_clock(f) if hasattr(P, "comb_clock") else None
        if clk is not None and f <= 134:
            mk = None
            try:
                clean = json.load(open(ROOT / "productions/micaf_ident01/brand/clean/micaf_clean.json"))
                sc = lg["scene"]
                cx, cy = sc["content_centre_m"]
                mark = clean["glyphs"][0]["polys"][0]
                i = idx[f]
                Mx = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
                pp = [project(Mx, tA["objects"]["CamA"]["lens"][i], 36.0, res, np.array([x - cx, 0.0, y - cy + 1.0]))
                      for x, y in mark]
                from PIL import ImageDraw
                im = Image.new("L", (W, H), 0)
                ImageDraw.Draw(im).polygon([(u, vq) for u, vq, _d in pp], fill=1)
                mk = np.asarray(im).astype(bool)
            except (KeyError, FileNotFoundError):
                pass
            if mk is not None and mk.sum() > 0:
                band = ndimage.binary_dilation(mk, iterations=2) & ~ndimage.binary_erosion(mk, iterations=2)
                vk = k * s_m
                narrowed = clk >= np.abs(vk) + np.where(k == 0, 0.0, getattr(P, "COMB_GOLD_LEAD", 0.08)) + \
                    getattr(P, "COMB_THIN", 0.12)
                sel = band & narrowed
                if sel.sum() >= 50:
                    seams.append((f, round(float((off & sel).sum() / sel.sum()), 4), int(sel.sum())))
    if ons:
        worst = min(ons, key=lambda t: t[1])
        rep.check("PLAN-COMB-ONLINE", worst[1], ">=", 0.97,
                  f"smallest share of lit px (luma > 40) within half a strand's width + 1.5 px of a planned strand's "
                  f"centre, f{max(126, _nar)}-{on_end} (AMENDED before render 5: from the frame every band has narrowed), at f{worst[0]}: {ons[::4]} (PROPOSAL limit)")
    else:
        rep.note(f"PLAN-COMB-ONLINE not run: no frames f126-{on_end}.")
    if seams:
        worst = max(seams, key=lambda t: t[1])
        rep.check("PLAN-COMB-SEAM", worst[1], "<=", 0.03,
                  f"largest share of lit px off every planned strand within 2 px of the M's outline, counting only "
                  f"bands already narrowed into their strand, f116-134, at f{worst[0]}; (frame, share, px): {seams} "
                  f"(PROPOSAL limit)")
    else:
        rep.note("PLAN-COMB-SEAM not run: no frames f116-134 with narrowed bands on the outline.")
    # PLAN-GOLD-TRACE: gold-hued px lie on the gold strand, f110-198 (D-38: one strand is the gold one)
    gts, missing = [], []
    for f in range(110, P.CUT, 2):
        if not have(f):
            continue
        Y, a = frame(f)
        k, dvp, _sp, _v = plane(f)
        mx_, mn_ = a.max(axis=2), a.min(axis=2)
        # AMENDED after the v10 run (diag/gold_trace_test.txt): saturation >= 0.3 leaves out the cut's white rims
        # (saturation 0.11-0.16 at f108-110, fading out f108-114), which the colour gate alone counted as gold
        gold = (a[..., 0] >= 230) & (a[..., 1] >= 175) & (Y > 120) & ((mx_ - mn_) / np.maximum(mx_, 1) >= 0.3)
        if gold.sum() == 0:
            missing.append(f)
            continue
        gts.append((f, round(float((gold & (k == 0) & (dvp <= 2.5)).sum() / gold.sum()), 3), int(gold.sum())))
    if gts:
        worst = min(gts, key=lambda t: t[1])
        rep.check("PLAN-GOLD-TRACE", worst[1], ">=", 0.95,
                  f"smallest share of gold px (R >= 230, G >= 175, luma > 120, saturation >= 0.3; AMENDED after the "
                  f"v10 run) within 2.5 px of the planned gold "
                  f"strand (k 0), f110-{P.CUT - 1}, at f{worst[0]}; frames with no gold px {missing}; "
                  f"(frame, share, px): {gts[::4]} (PROPOSAL limit)")
        if missing:
            rep.checks[-1]["passed"] = False
    else:
        rep.note("PLAN-GOLD-TRACE not run: no frames f110-198.")
    # PLAN-CUT-MATCH: the last frame of shot A against the first of shot B
    if have(P.CUT - 1) and (fp / f"f{P.CUT:04d}.png").exists():
        r0 = _line_fit(*frame(P.CUT - 1))
        r1 = _line_fit(*frame(P.CUT))
        if r0 and r1:
            dpos, dang = abs(r1[1] - r0[1]), abs(r1[0] - r0[0])
            rep.check("PLAN-CUT-MATCH", round(max(dpos, dang), 3), "<=", 0.5,
                      f"the line across the cut f{P.CUT - 1}/f{P.CUT}: offset {r0[1]:.2f} -> {r1[1]:.2f} px "
                      f"(diff {dpos:.2f} px), angle {r0[0]:.2f} -> {r1[0]:.2f} deg (diff {dang:.2f}); the larger of the "
                      f"two diffs; also rms width {r0[2]:.2f} -> {r1[2]:.2f} px, core RGB "
                      f"{r0[3].astype(int).tolist()} -> {r1[3].astype(int).tolist()} (PROPOSAL limit)")
            rep.check("PLAN-CUT-LOOK", round(float(np.abs(r1[3] - r0[3]).max()), 1), "<=", 30,
                      f"largest channel difference of the line's core colour across the cut (width ratio "
                      f"{r1[2] / max(r0[2], 1e-6):.2f}) (PROPOSAL limit)")
    else:
        rep.note("PLAN-CUT-MATCH not run: f%d or f%d missing." % (P.CUT - 1, P.CUT))
    # PLAN-GATHER-ORDER: strands go out from the outside in, both sides alike, f172-198
    gath = []
    reach = {}
    for f in range(g_end - 4, P.CUT):
        if not have(f):
            continue
        Y, _a = frame(f)
        k, dvp, _sp, vm = plane(f)
        on = (Y > 40) & (dvp <= 2.0)
        ks = k[on]
        # k > 0 lies on the screen's LEFT of the gold strand (nvec points left: its x is -0.82). Before the v10 render 3
        # amendment this detail labelled the sides the other way round.
        kl = int(ks.max()) if (ks > 0).any() else 0
        kr = int(-ks.min()) if (ks < 0).any() else 0
        gath.append((f, kl, kr, int(k.max()), int(-k.min())))
        reach[f] = (float(vm.max()) / s_m, float(-vm.min()) / s_m)   # the frame's reach in strands, not rounded
    if len(gath) >= 3:
        up = [(b[0], max(b[1] - a[1], b[2] - a[2])) for a, b in zip(gath, gath[1:])]
        worst_up = max(up, key=lambda t: t[1])
        inner = [g for g in gath if g[1] < g[3] - 1 and g[2] < g[4] - 1]
        asym_idx = [(f, abs(l_ - r_)) for f, l_, r_, fl, fr_ in inner]
        # AMENDED after the v10 render 2 critics ("both sides alike" is read on screen: the frame reaches ~199 px left
        # and ~165 px right of the gold strand, so index-symmetric strands emptied the left first): each side's
        # outermost lit strand as a share of its own reach to the frame's edge, the difference in strands of the
        # shorter side
        asym_int = [(f, round(abs(l_ / max(fl, 1) - r_ / max(fr_, 1)) * min(fl, fr_), 2)) for f, l_, r_, fl, fr_ in inner]
        # AMENDED after the v11 full render: the reach is the frame's edge in strands, not rounded to a whole strand.
        # Rounding moved v11's reach 18.59 -> 19 (left) and 15.31 -> 15 (right) in opposite directions and alone made
        # the sides differ by 1.16 at f228 (v11/diag/check_cover_gather.py); the strands themselves did not change.
        asym = [(f, round(abs(l_ / max(reach[f][0], 1) - r_ / max(reach[f][1], 1)) * min(reach[f]), 2))
                for f, l_, r_, fl, fr_ in inner]
        wa = max(asym, key=lambda t: t[1]) if asym else (None, 0)
        wai = max(asym_int, key=lambda t: t[1]) if asym_int else (None, 0)
        wi = max(asym_idx, key=lambda t: t[1]) if asym_idx else (None, 0)
        rep.check("PLAN-GATHER-ORDER", round(max(worst_up[1], wa[1] - 1, 0), 2), "<=", 0,
                  f"the outermost lit strand's index on each side may only fall (largest rise {worst_up[1]} at "
                  f"f{worst_up[0]}) and the two sides, each as a share of its own reach to the frame's edge, differ by "
                  f"<= 1 strand where neither is cut by the frame (largest {wa[1]} at f{wa[0]}; AMENDED after the v10 "
                  f"render 2 critics; reach not rounded, AMENDED after the v11 full render: with the reach rounded to "
                  f"whole strands as before, {wai[1]} at f{wai[0]}; by raw index the sides differ by up to {wi[1]} at "
                  f"f{wi[0]}); (frame, left, right, frame's left, frame's right; screen sides): {gath[::2]}")
    else:
        rep.note(f"PLAN-GATHER-ORDER not run: fewer than 3 frames f{g_end - 4}-{P.CUT - 1}.")
    # PLAN-COMB-CLIP: red strands past their brand level (R at 255 while G stays red's)
    clips = []
    for f in range(104, P.CUT, 4):
        if not have(f):
            continue
        Y, a = frame(f)
        lit_ = Y > 40
        if lit_.sum() < 100:
            continue
        clips.append((f, round(float(((a[..., 0] >= 254) & (a[..., 1] < 100) & lit_).sum() / lit_.sum()), 3)))
    if clips:
        worst = max(clips, key=lambda t: t[1])
        rep.check("PLAN-COMB-CLIP", worst[1], "<=", 0.02,
                  f"largest share of lit px with R >= 254 and G < 100 (red past its brand R 230), f104-{P.CUT - 1}, "
                  f"at f{worst[0]}: {clips[::3]} (PROPOSAL limit)")
    if roll_deg and piv is not None:
        # v11 PLAN-ROLL-COVER: during the roll every planned strand is drawn along its whole length in the frame (no
        # corner left dark where the turned lookups would leave the grown wall): lit share of px within 0.4 px of a
        # planned strand's centre, strands the gather has not taken (|k| <= its threshold), f COMB_ROLL
        r0_, _r1, _r2, r3_ = P.COMB_ROLL
        # AMENDED after the v11 full render: from the first frame the roll has turned the wall by >= 0.1 deg (f153), every
        # frame. Over f150-152 (0.00-0.03 deg) the wall is still unfolding: the same measure reads 0.9052 / 0.9577 /
        # 0.9893 on v11 and 0.9056 / 0.9577 / 0.9901 on render 5, which has no roll (v11/diag/check_cover_gather.py).
        cs = next((f for f in range(r0_, r3_ + 1) if roll_deg * P.comb_roll_u(f) >= 0.1), r0_)
        cov = []
        for f in range(cs, r3_ + 1):
            if not have(f):
                continue
            Y, _a = frame(f)
            k, dvp, _sp, _v = plane(f)
            cen = (dvp <= 0.4) & (np.abs(k) <= max(1.0, P.comb_gather(f) - 1.5))
            if cen.sum() >= 100:
                cov.append((f, round(float((cen & (Y > 40)).sum() / cen.sum()), 4)))
        if cov:
            worst = min(cov, key=lambda t: t[1])
            rep.check("PLAN-ROLL-COVER", worst[1], ">=", 0.97,
                      f"smallest lit share (luma > 40) of px within 0.4 px of a planned strand's centre during the roll "
                      f"f{cs}-{r3_} (AMENDED after the v11 full render: from the first frame turned >= 0.1 deg; f150 "
                      f"read 0.9052 before, the unfold, as render 5), at f{worst[0]}: {cov[::6]} (PROPOSAL limit)")
        else:
            rep.note("PLAN-ROLL-COVER not run: no roll frames rendered.")
        # v11 PLAN-ROLL-STROBE (computed from camera A's track and the plan, not from pixels): the largest shift of the
        # strands across themselves at the frame's corners in one frame, as a share of their spacing. Above 0.5 a
        # grating reads as running backwards at 24 fps without motion blur (proof v11/diag/q1: 0.69 read as the
        # corners turning the other way); limit 0.4 (PROPOSAL)
        st_ = []
        for f in range(r0_ + 1, r3_ + 1):
            if f not in idx or (f - 1) not in idx:
                continue
            u0, u1 = P.comb_roll_u(f - 1), P.comb_roll_u(f)
            if u0 == u1:
                continue
            th = math.radians(ang_plan + roll_deg * (u0 + u1) / 2)
            dth = math.radians(roll_deg * abs(u1 - u0))
            dv = np.array([math.cos(th), math.sin(th)])
            Mx = np.array(tA["objects"]["CamA"]["matrix"][idx[f]]).reshape(4, 4)
            c = Mx[:3, 3]
            fpx = tA["objects"]["CamA"]["lens"][idx[f]] / 36.0 * W
            t = y_pl - c[1]
            cs = [np.array([c[0] + t * (u - W / 2) / fpx, c[2] - t * (vq - H / 2) / fpx]) for u, vq in ((0, 0), (W, 0), (0, H), (W, H))]
            a_ = max(abs((cq - np.array(piv)).dot(dv)) for cq in cs)
            st_.append((f, round(a_ * dth / s_m, 3)))
        if st_:
            worst = max(st_, key=lambda t: t[1])
            rep.check("PLAN-ROLL-STROBE", worst[1], "<=", 0.4,
                      f"largest shift of the strands across themselves at the frame's corners per frame, in strand "
                      f"spacings (computed from camera A's track and the plan's roll, f{r0_}-{r3_}), at f{worst[0]}; "
                      f"{st_[::4]} (PROPOSAL limit)")
    # PLAN-CAM-FLOW: camera A's speed, f100-198: no jolt at the comb's start, no dip and rise after its peak
    pos = {f: np.array(tA["objects"]["CamA"]["matrix"][idx[f]]).reshape(4, 4)[:3, 3] for f in tA["frames"]}
    sp = {f: float(np.linalg.norm(pos[f] - pos[f - 1])) * P.FPS for f in range(100, P.CUT) if f - 1 in pos and f in pos}
    if sp:
        fpk = max(sp, key=sp.get)
        rises = [(f, round(sp[f] - sp[f - 1], 4)) for f in sp if f > fpk + 1 and f - 1 in sp and sp[f] > sp[f - 1] + 1e-4]
        j = {f: (sp[f] - sp[f - 1]) - (sp[f - 1] - sp[f - 2]) for f in sp if f - 1 in sp and f - 2 in sp}
        jw = max(j, key=lambda f: abs(j[f]))
        rep.check("PLAN-CAM-FLOW", len(rises), "==", 0,
                  f"frames after camera A's peak speed ({sp[fpk]:.3f} m/s at f{fpk}) where it speeds up again "
                  f"{rises[:8]}; speed f103 {sp.get(103, 0):.3f}, f104 {sp.get(104, 0):.3f}, f{P.CUT - 1} "
                  f"{sp.get(P.CUT - 1, 0):.3f} m/s; largest change of acceleration {abs(j[jw]):.4f} m/s per f^2 at f{jw}")


def v12_checks(rep, vdir, tA, res):
    """v12 (stages/blocking/v12/V12_DESIGN.md). V39 the join (D-17), measured on the pixels as v12/diag/measure_join.py:
      PLAN-JOIN-WIDEN  largest growth of the lit band's width across the strand in one frame, CUT-1 .. CUT+16, as a share
                       of its widest width in that window (v11: 15.0 of 51.7 px at f247 -> f248 = 0.29); <= 0.15 (PROPOSAL)
      PLAN-JOIN-TAIL   frames CUT .. CUT+16 where the band is wide (> 2x the line) and a thin line (<= line + 1.5 px) runs
                       on >= 8 px past its wide part along the axis (v11: f248-251); == 0
    V38 the tunnel (computed from the plan and camera A's track, as PLAN-ROLL-STROBE; not pixels):
      PLAN-TUNNEL-MOTION median and 99th percentile of the strands' shift across themselves per frame, in local spacings,
                       over px whose spacing is >= 3 px, while the tunnel forms and unfolds. Reported against v11's 0.4
                       roll limit; not a pass condition until the Director decides (D-48)."""
    W, H = res
    fp = vdir / "frames"

    def Yf(f):
        a = np.asarray(Image.open(fp / f"f{f:04d}.png").convert("RGB")).astype(float)
        return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    c0, c1 = P.CUT - 1, P.CUT + 16
    fr = [f for f in range(c0, c1 + 1) if (fp / f"f{f:04d}.png").exists()]
    if c0 in fr and len(fr) >= 10:
        Y0 = Yf(c0)
        yy, xx = np.nonzero(Y0 > 100)
        wt = Y0[yy, xx]
        mx, my = np.average(xx, weights=wt), np.average(yy, weights=wt)
        ev, evc = np.linalg.eigh(np.cov(np.vstack([xx - mx, yy - my]), aweights=wt))
        u = evc[:, 1] if evc[1, 1] > 0 else -evc[:, 1]
        n = np.array([-u[1], u[0]])
        widths, tails = {}, []
        for f in fr:
            Y = Yf(f)
            yy, xx = np.nonzero(Y > 100)
            if len(xx) < 20:
                continue
            s_ = (xx - mx) * u[0] + (yy - my) * u[1]
            w_ = (xx - mx) * n[0] + (yy - my) * n[1]
            prof = []
            for b0 in np.arange(np.floor(s_.min()), np.ceil(s_.max()) + 4, 4):
                m_ = (s_ >= b0) & (s_ < b0 + 4)
                if m_.sum():
                    prof.append((b0 + 2, float(w_[m_].max() - w_[m_].min() + 1)))
            ws = np.array([q[1] for q in prof])
            widths[f] = float(np.percentile(ws, 90))
            line_w = 4.9
            wide = [q[0] for q in prof if q[1] > 2 * line_w]
            if wide and f >= P.CUT:
                thin_lo = [q for q in prof if q[0] < min(wide) and q[1] <= line_w + 1.5]
                thin_hi = [q for q in prof if q[0] > max(wide) and q[1] <= line_w + 1.5]
                ext = max((min(wide) - min(q[0] for q in thin_lo)) if thin_lo else 0.0,
                          (max(q[0] for q in thin_hi) - max(wide)) if thin_hi else 0.0)
                if ext >= 8:
                    tails.append((f, round(ext, 1)))
        wmax = max(widths.values())
        steps = [(f, round((widths[f] - widths[f - 1]) / wmax, 3)) for f in sorted(widths) if f - 1 in widths]
        worst = max(steps, key=lambda t: t[1])
        rep.check("PLAN-JOIN-WIDEN", worst[1], "<=", 0.15,
                  f"largest one-frame growth of the band's width across the strand (90th percentile of 4-px stations, "
                  f"luma > 100) as a share of its widest ({wmax:.1f} px), f{c0}-{c1}, at f{worst[0]}; widths "
                  f"{[(f, round(widths[f], 1)) for f in sorted(widths)]} (PROPOSAL limit; v11 0.29)")
        rep.check("PLAN-JOIN-TAIL", len(tails), "==", 0,
                  f"frames with a thin line >= 8 px past the wide part along the axis, f{P.CUT}-{c1}: {tails}")
    else:
        rep.note(f"PLAN-JOIN-WIDEN / -TAIL not run: f{c0}-{c1} not rendered.")
    if hasattr(P, "tunnel_q"):
        lg = json.load(open(vdir / "blocking_log.json"))
        r11 = (lg.get("v10") or {}).get("v11") or {}
        piv, roll_deg = r11.get("pivot"), float(r11.get("roll_deg") or 0.0)
        o = np.array(lg["v10"]["gold_line"]["origin"])
        dvec = np.array(lg["v10"]["gold_line"]["dir"])
        nvec = np.array([-dvec[1], dvec[0]])
        s_m, y_pl = float(P.COMB_SPACING), float(P.COMB_Y)
        idx = {f: i for i, f in enumerate(tA["frames"])}
        uu, vv = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)

        def kfield(f):
            i = idx[f]
            M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
            c = M[:3, 3]
            fpx = tA["objects"]["CamA"]["lens"][i] / 36.0 * W
            t = y_pl - c[1]
            X = c[0] + t * (uu - W / 2) / fpx
            Z = c[2] - t * (vv - H / 2) / fpx
            al = math.radians(roll_deg * P.comb_roll_u(f))
            dxp, dzp = X - piv[0], Z - piv[1]
            X, Z = piv[0] + dxp * math.cos(al) + dzp * math.sin(al), piv[1] - dxp * math.sin(al) + dzp * math.cos(al)
            v = (X - o[0]) * nvec[0] + (Z - o[1]) * nvec[1]
            a_ = (X - o[0]) * dvec[0] + (Z - o[1]) * dvec[1] - (np.array(piv) - o).dot(dvec)
            q = P.tunnel_q(f) / (P.TUNNEL_L_PX * t / fpx)
            w = P.tunnel_w(f)
            dth = math.radians(P.TUNNEL_DTHETA)
            D = q * a_ + 1.0
            with np.errstate(divide="ignore", invalid="ignore"):
                th = np.arctan(q * v / D)
                kc = (1 - w) * v / (D * s_m) + w * th / dth
                G = np.abs((1 - w) / (np.cos(th) * s_m) + w * q * np.cos(th) / dth) / np.abs(D)
            return kc, (1.0 / G) * fpx / t
        fr_t = [f for f in range(1, P.CUT) if P.tunnel_q(f) > 0 or P.tunnel_q(f - 1) > 0]
        rows = []
        prev = None
        for f in range(min(fr_t) - 1, max(fr_t) + 1):
            if f not in idx:
                prev = None
                continue
            kc, sp = kfield(f)
            if prev is not None:
                dk = np.abs(kc - prev[0])
                per = 180.0 / P.TUNNEL_DTHETA
                dk = np.minimum(dk, np.abs(per - dk))
                ok = (sp >= 3) & (prev[1] >= 3) & np.isfinite(dk)
                if ok.sum():
                    rows.append((f, round(float(np.median(dk[ok])), 3), round(float(np.percentile(dk[ok], 99)), 3)))
            prev = (kc, sp)
        if rows:
            wm = max(rows, key=lambda r: r[1])
            busy = [r[0] for r in rows if r[1] > 0.4]
            rep.note(f"PLAN-TUNNEL-MOTION (computed, D-48): median shift of the strands across themselves per frame peaks "
                     f"at {wm[1]} spacings (99th percentile {wm[2]}) at f{wm[0]}; {len(busy)} frames have a median above "
                     f"v11's 0.4 roll limit: {busy}; per frame (f, median, p99): {rows[::2]}")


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
        if v3.get("bar_min_y") is None:          # v05 V13: no bars; the strands are clipped by depth in their shader
            rep.note("PLAN-BARS-BEHIND not run: v05 (V13) builds no bars. The strands are 300 m long and pass through "
                     "the mark's depth; a depth clip in their shader hides every strand nearer than the mark's back "
                     "face until the camera crosses it.")
        else:
            rep.check("PLAN-BARS-BEHIND", round(v3["bar_min_y"] - v3["depth"], 4), ">", 0.0,
                      f"nearest bar y {v3['bar_min_y']:.4f} m, back face y {v3['depth']:.3f} m ({v3['n_bars']} bars)")
    # ---- v04 checks (stages/blocking/v04/V04_DESIGN.md; the pixel ones also run on v03 for comparison) ----
    v04_checks(rep, vdir, tA, tB, pts_n, res, means)
    if isinstance(getattr(P, "EXIT_CLOSE", None), dict):     # v04 onward (v05 checks run on v04 for comparison)
        v05_checks(rep, vdir, tA, {k: comp2w(k) for k in cc}, res)
    if getattr(P, "COMB_ON", False):                         # v10 V36 (also run on v09 with v10's plan, for comparison)
        v10_checks(rep, vdir, tA, res)                                     # v10; also on v09 for comparison
    if hasattr(P, "BRIDGE_DRAW_IN") or hasattr(P, "tunnel_q"):          # v12 V38/V39 (the join checks also run on v11)
        v12_checks(rep, vdir, tA, res)
    if getattr(P, "COMB_ON", False) and not getattr(P, "STRAND_ON", False):
        rep.note("Not applicable to v10 (V36 builds no strand tunnel: STRAND_ON False), so not run: PLAN-STRAND-VP, "
                 "-TURN, -ORDER, -CONT, -WHITE (v05 V13: the vanishing point, the turn and the settled wall of the "
                 "tunnel), PLAN-WINDOW-DARK and PLAN-EMANATE-OUT/-ROOT/-HUE, PLAN-LAST-THIN/-EDGE, PLAN-GOLD-SAT "
                 "(v06), PLAN-FLOW, PLAN-ROLL-CONT, PLAN-GATHER-STEP, PLAN-LONE-MOVE, PLAN-EXIT-LEN/-HUE, PLAN-SEAL-HALO "
                 "(v07), PLAN-FACE-OUT, PLAN-VP-MONO, PLAN-GATHER-SPREAD, PLAN-SPARK-FADE, PLAN-LETTER-ORDER (v08), "
                 "PLAN-BURST-OVERFACE/-CONT/-HUE-ORDER/-RISE, PLAN-RIM-OUT (v09). The v10 checks replace those that "
                 "measured the strands (COMB-ANGLE/-EVEN/-ONLINE/-SEAM, GOLD-TRACE, GATHER-ORDER, CUT-MATCH, CAM-FLOW).")
    if getattr(P, "STRAND_ON", False):                       # v05 V13: the strand act
        v13_checks(rep, vdir, res)
        v06_checks(rep, vdir, tA, wpts, {k: comp2w(k) for k in cc}, res)   # v06; also on v05 for comparison
        v07_checks(rep, vdir, res)                                         # v07; also on v06 for comparison
        v08_checks(rep, vdir, res)                                         # v08; also on v07 for comparison
        v09_checks(rep, vdir, tA, wpts, {k: comp2w(k) for k in cc}, res)   # v09; also on v08 for comparison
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
