#!/usr/bin/env python3
"""Proof 04 diagrams (system Python): geometry plans/elevations with the camera paths, the occluder (reveal) geometry,
measured path curves and the recognition-timing chart.

    python3 scripts/p04_diagrams.py

Writes review/diagrams/{GEOMETRY_W4_A1_A2.png, GEOMETRY_W5_A3.png, REVEAL_GEOMETRY.png, PATH_COMPARISON.png,
RECOGNITION_TIMING.png}. Every number drawn comes from layouts/*/layout.json, camera/*/camera_plan.json and
review/metrics_*/conv_metrics.json (MEASURED on plans and Workbench ID renders).
"""
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "review/diagrams"
NAMES = "TIPSY"
VAR = {"A1v2": "W4v2", "A2v2": "W4v2", "A3v2": "W5v2"}
COL = {"A1v2": (255, 150, 90), "A2v2": (110, 210, 255), "A3v2": (190, 240, 120)}
LCOL = {"T": (230, 90, 70), "I": (240, 200, 80), "P": (110, 200, 120), "S": (90, 160, 240), "Y": (200, 120, 230)}
ROLE = {"plaza": (60, 66, 84), "terrace": (66, 72, 90), "stair": (84, 90, 110), "backstair": (84, 90, 110),
        "forecourt": (60, 66, 84), "wall": (52, 56, 70), "fin": (70, 74, 90), "rearmass": (50, 54, 68)}


def F(s):
    try:
        return ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", s)
    except OSError:
        return ImageFont.load_default()


def load(v):
    lay = json.load(open(ROOT / f"layouts/{VAR[v]}/layout.json"))
    plan = json.load(open(ROOT / f"camera/{v}/camera_plan.json"))
    met = json.load(open(ROOT / f"review/metrics_{v}/conv_metrics.json"))
    return lay, plan, met


class Canvas:
    def __init__(self, w, h, lo, hi, title):
        self.im = Image.new("RGB", (w, h), (14, 18, 30))
        self.d = ImageDraw.Draw(self.im)
        self.w, self.h, self.lo, self.hi = w, h, np.array(lo, float), np.array(hi, float)
        self.s = min((w - 80) / (hi[0] - lo[0]), (h - 90) / (hi[1] - lo[1]))
        self.d.text((12, 8), title, font=F(17), fill=(235, 225, 170))

    def px(self, u, v):
        return 50 + (u - self.lo[0]) * self.s, self.h - 40 - (v - self.lo[1]) * self.s

    def grid(self, step, lab):
        for g in np.arange(np.ceil(self.lo[0] / step) * step, self.hi[0] + 1e-6, step):
            x, _ = self.px(g, 0)
            self.d.line([(x, 34), (x, self.h - 40)], fill=(28, 34, 50))
            self.d.text((x - 10, self.h - 34), f"{g:.0f}", font=F(11), fill=(120, 126, 150))
        for g in np.arange(np.ceil(self.lo[1] / step) * step, self.hi[1] + 1e-6, step):
            _, y = self.px(0, g)
            self.d.line([(50, y), (self.w - 10, y)], fill=(28, 34, 50))
            self.d.text((6, y - 7), f"{g:.0f}", font=F(11), fill=(120, 126, 150))
        self.d.text((self.w - 330, self.h - 20), lab, font=F(12), fill=(150, 156, 180))


def hull(pts):
    pts = sorted(set(map(tuple, np.round(pts, 3))))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def draw_world(cv, lay, axes, xslab=None):
    a0, a1 = axes
    for s in lay["env"]:
        P = np.array(s["corners"], float)
        if xslab is not None and (P[:, 0].max() < xslab[0] or P[:, 0].min() > xslab[1]):
            continue
        h = hull(P[:, [a0, a1]])
        if len(h) >= 3:
            cv.d.polygon([cv.px(*p) for p in h], fill=ROLE.get(s["role"], (60, 60, 70)), outline=(96, 102, 126))
    for n in NAMES:
        L = lay["letters"][n]
        Fp, Bp = np.vstack(L["front_polys"]), np.vstack(L["back_polys"])
        h = hull(np.vstack([Fp, Bp])[:, [a0, a1]])
        cv.d.polygon([cv.px(*p) for p in h], outline=LCOL[n], fill=(40, 44, 60))
        hf = hull(Fp[:, [a0, a1]])
        if len(hf) >= 2:
            cv.d.line([cv.px(*p) for p in hf + [hf[0]]], fill=LCOL[n], width=3)
        c = np.array(L["front_centre_m"])
        q = cv.px(c[a0], c[a1])
        cv.d.text((q[0] + 5, q[1] - 16), f"{n}  k={L['k']:.2f}", font=F(13), fill=LCOL[n])
    C = np.array(lay["hero"]["loc"])
    q = cv.px(C[a0], C[a1])
    cv.d.ellipse([q[0] - 6, q[1] - 6, q[0] + 6, q[1] + 6], outline=(255, 255, 255), width=2)
    cv.d.text((q[0] + 8, q[1] + 4), "C (hero viewpoint)", font=F(13), fill=(255, 255, 255))
    return C


def draw_path(cv, plan, axes, col, label, met=None):
    a0, a1 = axes
    loc = np.array([r["loc"] for r in plan["frames"]])
    pts = [cv.px(p[a0], p[a1]) for p in loc]
    cv.d.line(pts, fill=col, width=3)
    for i, r in enumerate(plan["frames"]):
        if (r["f"] - 144) % 24 == 0:
            x, y = pts[i]
            cv.d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=col)
            cv.d.text((x + 5, y + 2), f"{r['f'] / 24:.0f}s", font=F(11), fill=col)
    x, y = pts[0]
    cv.d.text((x + 6, y - 18), f"{label} start", font=F(13), fill=col)


def geometry_sheet(vs, world, fname, title):
    lay = load(vs[0])[0]
    top = Canvas(1100, 900, (-420, -330), (420, 820), "PLAN (x across, y depth; metres; 1 H = 20 m)")
    top.grid(50, "plan, metres")
    draw_world(top, lay, (0, 1))
    side = Canvas(1100, 520, (-330, -65), (820, 320), "ELEVATION (y depth across, z height; solids near the axis |x| < 60 m)")
    side.grid(50, "elevation, metres")
    C = draw_world(side, lay, (1, 2), xslab=(-60, 60))
    # sight lines from C to the word's bottom and top (all letters project onto these from C)
    for tn in (0.07894, 0.21053):
        y1 = 430
        side.d.line([side.px(C[1], C[2]), side.px(y1, C[2] + tn * (y1 - C[1]))], fill=(150, 150, 180), width=1)
    side.d.text(side.px(300, C[2] + 0.21 * 452 + 8), "sight lines from C: word top / baseline", font=F(12), fill=(170, 170, 200))
    for v in vs:
        _, plan, met = load(v)
        draw_path(top, plan, (0, 1), COL[v], v)
        draw_path(side, plan, (1, 2), COL[v], v)
    sheet = Image.new("RGB", (1100 + 20 + 540, 900 + 520 + 50), (10, 12, 18))
    sheet.paste(top.im, (0, 40)); sheet.paste(side.im, (0, 40 + 900 + 10))
    d = ImageDraw.Draw(sheet)
    d.text((10, 8), title, font=F(20), fill=(240, 220, 150))
    # table
    y = 50
    d.text((1120, y), f"World {world}: {lay['name']}", font=F(16), fill=(230, 230, 230)); y += 28
    d.text((1120, y), "letter  k     front y (m)  base z  top z  body gain", font=F(13), fill=(200, 200, 200)); y += 20
    for n in NAMES:
        L = lay["letters"][n]
        fp = np.vstack(L["front_polys"])
        d.text((1120, y), f"{n}      {L['k']:.2f}   {L['front_centre_m'][1]:8.1f}   {fp[:, 2].min():6.1f}  {fp[:, 2].max():6.1f}  "
                          f"{L.get('gain', 0):.2f}", font=F(13), fill=LCOL[n]); y += 19
    y += 10
    ei = lay["env_info"]
    lines = [f"plane PI through C and the baseline: slope {ei['PI']['slope_deg']} deg (letters' feet all lie on it)",
             f"forecourt lip: {ei['forecourt']['lip_r']} m in front of C, {-ei['forecourt']['lip_tan_at_hero'] * ei['forecourt']['lip_r']:.3f} m below the eye",
             f"ascent stair: {ei['forecourt']['n']} steps, riser {ei['forecourt']['riser_m']} m, tread {ei['forecourt']['tread_m']} m",
             f"chasm floor z = {ei['floor_z']} m",
             f"hero: C = {lay['hero']['loc']}, lens {lay['hero']['lens']} mm, shift_y {lay['hero']['shift_y']}"]
    if "walls" in ei:
        for w in ei["walls"]:
            lines.append(f"wall tier {w['tier']}: x {w['x'][0]:.1f}-{w['x'][1]:.1f} m, top z {w['z_top']} m, ends y {w['y'][1]} m "
                         f"(inner face at |tan| {w['tan_clear_at_end']} from C; word reaches 0.279)")
    for ln in lines:
        d.text((1120, y), ln, font=F(12), fill=(190, 196, 210)); y += 18
    y += 10
    for v in vs:
        d.text((1120, y), f"{v} path (dots = 1 s)", font=F(14), fill=COL[v]); y += 20
    sheet.save(OUT / fname)


def reveal_sheet():
    lay = load("A2v2")[0]
    C = np.array(lay["hero"]["loc"])
    ei = lay["env_info"]["forecourt"]
    cv = Canvas(1500, 760, (C[1] - 62, C[2] - 26), (C[1] + 14, C[2] + 6),
                "REVEAL GEOMETRY near C (elevation, metres): the forecourt lip is the physical occluder")
    cv.grid(5, "elevation near C, metres")
    for s in lay["env"]:
        if s["role"] in ("forecourt", "backstair", "stair"):
            P = np.array(s["corners"], float)
            h = hull(P[:, [1, 2]])
            cv.d.polygon([cv.px(*p) for p in h], fill=ROLE[s["role"]], outline=(96, 102, 126))
    ly, lz = ei["lip_y"], ei["lip_z"]
    # band: camera positions (y, z) from which the lip hides the word's top (above line 1) / bottom (above line 2)
    for tn, lab, col in ((0.21053, "above this line: word fully hidden (lip covers the word top)", (230, 120, 120)),
                         (0.07894, "below this line: word fully visible (lip under the baseline)", (120, 220, 140))):
        y0 = C[1] - 62
        cv.d.line([cv.px(ly, lz), cv.px(y0, lz - tn * (ly - y0))], fill=col, width=2)
        q = cv.px(y0 + 2, lz - tn * (ly - y0) + 0.6)
        cv.d.text(q, lab, font=F(13), fill=col)
    for v in ("A2v2", "A3v2"):
        _, plan, met = load(v)
        mf = {r["f"]: r for r in met["frames"]}
        for r in plan["frames"]:
            x, y, z = r["loc"]
            if C[1] - 62 <= y <= C[1] + 14 and z >= C[2] - 26:
                wv = mf.get(r["f"], {}).get("word_vis") or 0.0
                q = cv.px(y, z)
                c = tuple(int(a * (0.35 + 0.65 * wv)) for a in COL[v])
                cv.d.ellipse([q[0] - 4, q[1] - 4, q[0] + 4, q[1] + 4], fill=c, outline=COL[v])
                if r["f"] % 6 == 0:
                    cv.d.text((q[0] + 6, q[1] - 14), f"{v} f{r['f']}", font=F(11), fill=COL[v])
    q = cv.px(C[1], C[2])
    cv.d.ellipse([q[0] - 7, q[1] - 7, q[0] + 7, q[1] + 7], outline=(255, 255, 255), width=2)
    cv.d.text((q[0] + 8, q[1] - 22), "C", font=F(15), fill=(255, 255, 255))
    q = cv.px(ly, lz)
    cv.d.text((q[0] + 6, q[1] + 4), f"lip ({ei['lip_r']} m ahead, {C[2] - lz:.2f} m below C)", font=F(13), fill=(240, 240, 240))
    cv.d.text((60, 40), "Dots: camera position every frame (A2v2 blue, A3v2 green), brighter = larger share of the word visible "
                        "(MEASURED from the ID render). Lateral offsets are not shown in this view.", font=F(13), fill=(200, 200, 210))
    cv.im.save(OUT / "REVEAL_GEOMETRY.png")


def curves():
    data = {}
    for v in VAR:
        lay, plan, met = load(v)
        H = lay["H"]; C = np.array(lay["hero"]["loc"])
        fr = np.array([r["f"] for r in plan["frames"]]); loc = np.array([r["loc"] for r in plan["frames"]])
        hd = np.radians([r["heading_deg"] for r in plan["frames"]]); pt = np.radians([r["pitch_deg"] for r in plan["frames"]])
        fwd = np.stack([np.sin(hd) * np.cos(pt), np.cos(hd) * np.cos(pt), np.sin(pt)], 1)
        w = np.degrees(np.arccos(np.clip((fwd[1:] * fwd[:-1]).sum(1), -1, 1))) * 24; w = np.r_[w[0], w]
        sp = np.r_[0, np.linalg.norm(np.diff(loc, axis=0), axis=1) * 24 / H]
        mf = {r["f"]: r for r in met["frames"]}
        g = lambda k: np.array([np.nan if mf.get(f, {}).get(k) is None else float(mf[f][k]) for f in fr])  # noqa: E731
        data[v] = {"f": fr, "dist": np.linalg.norm(loc - C, axis=1) / H, "z": (loc[:, 2] - C[2]) / H, "speed": sp, "w": w,
                   "E": np.minimum(g("E_word"), 1.0), "vis": g("word_vis"), "run": g("partial_run"), "n": g("n_letters_ok"),
                   "sum": met["summary"]}
    return data


def path_comparison(data):
    rows = [("distance to C (H = 20 m)", "dist", None), ("camera height relative to C (H)", "z", None),
            ("camera speed (H/s)", "speed", None), ("view turn rate (deg/s)", "w", None),
            ("word misalignment E (cap heights, clipped at 1)", "E", (0, 1)),
            ("visible share of the word (ID render)", "vis", (0, 1)),
            ("letters recognisable (proxy, 0-5)", "n", (0, 5)), ("longest run of adjacent aligned letters (0-5)", "run", (0, 5))]
    W, ch = 1800, 130
    im = Image.new("RGB", (W, 60 + len(rows) * (ch + 30) + 60), (12, 12, 16)); d = ImageDraw.Draw(im)
    d.text((14, 12), "Proof 04: A1 | A2 | A3 camera paths and recognition measures (MEASURED; global frames 144-311 at 24 fps)",
           font=F(20), fill=(240, 220, 150))
    x0, x1 = 80, W - 20
    fx = lambda f: x0 + (f - 144) / (311 - 144) * (x1 - x0)  # noqa: E731
    y = 50
    for lab, k, rng in rows:
        allv = np.concatenate([data[v][k][~np.isnan(data[v][k])] for v in VAR])
        lo, hi = rng if rng else (min(0.0, allv.min()), allv.max() * 1.05 + 1e-6)
        fy = lambda val: y + 20 + ch - (val - lo) / (hi - lo + 1e-9) * ch  # noqa: E731
        d.rectangle([x0, y + 20, x1, y + 20 + ch], outline=(60, 60, 70))
        d.text((x0, y + 2), lab, font=F(15), fill=(220, 220, 220))
        for val in np.linspace(lo, hi, 3):
            d.text((8, fy(val) - 8), f"{val:.1f}", font=F(12), fill=(150, 150, 150))
        for f in range(144, 312, 24):
            d.line([fx(f), y + 20, fx(f), y + 20 + ch], fill=(34, 34, 44))
        for v in VAR:
            pts = [(fx(f), fy(val)) for f, val in zip(data[v]["f"], data[v][k]) if not np.isnan(val)]
            if len(pts) > 1:
                d.line(pts, fill=COL[v], width=2)
        y += ch + 30
    for f in range(144, 312, 24):
        d.text((fx(f) - 22, y), f"f{f} ({f / 24:.0f} s)", font=F(12), fill=(170, 170, 170))
    d.text((x0, y + 22), "A1v2 orange, A2v2 blue, A3v2 green. Proxies only: the human blind test decides readability.", font=F(14),
           fill=(200, 200, 200))
    im.save(OUT / "PATH_COMPARISON.png")


def timing(data):
    W = 1700
    im = Image.new("RGB", (W, 520), (12, 12, 16)); d = ImageDraw.Draw(im)
    d.text((14, 12), "Proof 04 recognition timing (MEASURED proxies from projection + Workbench ID renders; 24 fps)",
           font=F(20), fill=(240, 220, 150))
    x0, x1 = 120, W - 30
    fx = lambda f: x0 + (f - 144) / (311 - 144) * (x1 - x0)  # noqa: E731
    for f in range(144, 312, 12):
        d.line([fx(f), 60, fx(f), 420], fill=(30, 30, 40) if f % 24 else (50, 50, 62))
        if f % 24 == 0:
            d.text((fx(f) - 20, 425), f"f{f} {f / 24:.0f}s", font=F(12), fill=(170, 170, 170))
    for (a, b, lab) in [(144, 199, "mystery"), (200, 249, "relationship"), (250, 279, "reveal"), (280, 311, "hold")]:
        d.text((fx(a) + 4, 62), lab, font=F(12), fill=(130, 130, 150))
    y = 90
    for v in VAR:
        s = data[v]["sum"]
        d.text((14, y + 22), v, font=F(22), fill=COL[v])
        f1 = s.get("first_single_letter_recognisable"); fp = s.get("earliest_partial_word_frame")
        fr = s.get("proxy_recognition_frame"); fc = s.get("convergence_frame_E<=0.01")
        a, b = s.get("word_vis_last_rise_0.1_frame"), s.get("word_vis_last_rise_0.9_frame")
        if f1:
            d.rectangle([fx(f1), y + 6, fx(fr or 311), y + 22], fill=(80, 70, 60))
            d.text((fx(f1) + 3, y + 6), f"single letter readable from f{f1}", font=F(12), fill=(240, 220, 200))
        if fp:
            d.rectangle([fx(fp), y + 28, fx(fr or 311) + 2, y + 44], fill=(110, 90, 60))
            d.text((fx(fp) + 3, y + 46), f"2+ adjacent letters f{fp}", font=F(12), fill=(240, 210, 160))
        if a and b and (b - a) < 40:
            d.rectangle([fx(a), y + 64, fx(b), y + 80], fill=COL[v])
            d.text((fx(a) - 330, y + 64), f"occluder clears word 10%->90%: f{a}-f{b} = {b - a} fr ({(b - a) / 24:.2f} s)",
                   font=F(12), fill=COL[v])
        for fm, lab in ((fr, "word recognised (proxy)"), (fc, "aligned E<=0.01")):
            if fm:
                d.line([fx(fm), y, fx(fm), y + 88], fill=(255, 255, 255) if lab.startswith("word") else (150, 150, 150), width=2)
                d.text((fx(fm) + 4, y + 82 if lab.startswith("word") else y + 96), f"{lab} f{fm}", font=F(11),
                       fill=(255, 255, 255) if lab.startswith("word") else (160, 160, 160))
        y += 110
    d.text((14, 470), "Target (Director): whole-word recognition event ~0.3-0.5 s; no sequential T, TI, TIP...; letters should not "
                      "become recognisable before the word. Proxy thresholds: letter in frame >= 85 %, facing <= 60 deg, visible >= 70 %.",
           font=F(13), fill=(200, 200, 200))
    im.save(OUT / "RECOGNITION_TIMING.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    geometry_sheet(["A1v2", "A2v2"], "W4v2", "GEOMETRY_W4v2_A1_A2.png", "Proof 04 geometry: world W4v2 (A1v2, A2v2)")
    geometry_sheet(["A3v2"], "W5v2", "GEOMETRY_W5v2_A3.png", "Proof 04 geometry: world W5v2 chamber (A3v2)")
    reveal_sheet()
    data = curves()
    path_comparison(data)
    timing(data)
    print({v: {k: data[v]["sum"].get(k) for k in ("first_single_letter_recognisable", "earliest_partial_word_frame",
                                                   "proxy_recognition_frame", "occluder_clearing_frames_0.1_to_0.9")} for v in VAR})


if __name__ == "__main__":
    main()
