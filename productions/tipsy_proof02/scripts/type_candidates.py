#!/usr/bin/env python3
"""OFFICIAL TIPSY TV Proof 02: three UPRIGHT, BOLD candidate wordmarks, built by script.

    python3 type_candidates.py --out productions/tipsy_proof02/brand/candidates

PROPOSALS ONLY. The client's approved static logo is not replaced (Director, 21 Nov 2026:
"do not replace the client's approved static logo without Director approval").

A  LOGO UPRIGHT      the traced approved logo (tipsy_pilot001/brand/tipsy_clean.json) with its
                     measured italic shear removed (x' = x - k*y, k measured on the I's edges),
                     same stroke weights and widths, re-spaced optically.
B  MONUMENT GROTESK  constructed heavy grotesque: stems 0.235 H, bars 0.205 H, soft
                     superellipse bowls (n 2.4), horizontal-cut S terminals, tight spacing.
C  PRESTIGE WIDE     constructed extended geometric sans: stems 0.20 H, bars 0.17 H, near-
                     elliptical bowls (n 2.1), wide letters, generous spacing.

Every candidate: cap height 1.0 (flat tops/bottoms exactly 0 and 1; the round S overshoots
1.2 %, standard optical practice), stems exactly vertical, spacing by one optical-area rule
(the clipped white area between neighbouring profiles is equal for every pair).
Pipeline per candidate: implicit/polygon shapes -> supersampled coverage mask (cap 600 px)
-> logo_reconstruct.py (trace + fidelity) -> outline_clean.py -> JSON the 3D build reads.
"""
import argparse
import json
import math
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
TY = ROOT / ".claude" / "skills" / "studio-identity-typography" / "scripts"
LOGO = ROOT / "productions" / "tipsy_pilot001" / "brand" / "tipsy_clean.json"
CAP = 600          # mask px per cap height
SS = 4             # supersampling
NAMES = "TIPSY"


# ------------------------------------------------------------------ shape primitives (H units)

class Canvas:
    """A single glyph's coverage on a supersampled grid, x in [x0, x1], y in [-0.1, 1.1]."""
    def __init__(self, width, pad=0.15):
        self.x0, self.x1, self.y0, self.y1 = -pad, width + pad, -0.1, 1.1
        self.s = CAP * SS
        self.W = int(round((self.x1 - self.x0) * CAP)) * SS
        self.H = int(round((self.y1 - self.y0) * CAP)) * SS
        self.x1 = self.x0 + self.W / self.s
        self.y0 = self.y1 - self.H / self.s
        xs = self.x0 + (np.arange(self.W) + 0.5) / self.s
        ys = self.y1 - (np.arange(self.H) + 0.5) / self.s
        self.X, self.Y = np.meshgrid(xs, ys)
        self.m = np.zeros((self.H, self.W), bool)

    def poly(self, pts):
        img = Image.new("1", (self.W, self.H), 0)
        ImageDraw.Draw(img).polygon([((x - self.x0) * self.s, (self.y1 - y) * self.s) for x, y in pts], fill=1)
        return np.array(img, bool)

    def rect(self, x0, y0, x1, y1):
        return (self.X >= x0) & (self.X <= x1) & (self.Y >= y0) & (self.Y <= y1)

    def sq(self, cx, cy, a, b, n):
        return (np.abs((self.X - cx) / a) ** n + np.abs((self.Y - cy) / b) ** n) <= 1.0


def glyph_T(w, s, h):
    c = Canvas(w)
    c.m = c.rect(0, 1 - h, w, 1) | c.rect(w / 2 - s / 2, 0, w / 2 + s / 2, 1)
    return c


def glyph_I(s):
    c = Canvas(s)
    c.m = c.rect(0, 0, s, 1)
    return c


def glyph_P(w, s, h, sc, yb, n):
    """Stem + bowl. Bowl from yb to 1; right side a superellipse half; sc = bowl side stroke."""
    c = Canvas(w)
    b = (1 - yb) / 2
    ym = yb + b
    a = min(b * 1.02, w - s * 1.2)
    xc = w - a
    outer = c.rect(0, yb, xc, 1) | (c.sq(xc, ym, a, b, n) & (c.X >= xc))
    inner = c.rect(s, yb + h, xc, 1 - h) | (c.sq(xc, ym, a - sc, b - h, n) & (c.X >= xc))
    c.m = c.rect(0, 0, s, 1) | (outer & ~inner)
    return c


def glyph_S(w, sc, h, n, ov=0.012, top_ratio=0.94, cut_t=0.55, cut_b=0.55, tilt_deg=0.0, smooth=0.0):
    """Two stacked superellipse rings sharing the middle stroke. Terminals cut horizontally,
    at a fraction of each COUNTER's half-height (so the cut crosses the counter's steep side,
    not its nearly flat bottom): top-right at yt + cut_t*(bt-h), bottom-left at ybo - cut_b*(bb-h)."""
    c = Canvas(w)
    tot = (1 + 2 * ov + h) / 2
    bt, bb = 0.485 * tot, 0.515 * tot
    yt = 1 + ov - bt
    ybo = -ov + bb
    ab = w / 2
    at = ab * top_ratio
    cx = w / 2
    X, Y = c.X, c.Y
    if tilt_deg:
        th = math.radians(tilt_deg)
    ring_t = c.sq(cx, yt, at, bt, n) & ~c.sq(cx, yt, at - sc, bt - h, n)
    ring_b = c.sq(cx, ybo, ab, bb, n) & ~c.sq(cx, ybo, ab - sc, bb - h, n)
    keep_t = ring_t & ~((X > cx) & (Y < yt)) & ~((X > cx) & (Y < yt + cut_t * (bt - h)) & (Y >= yt - 1e-9))
    keep_b = ring_b & ~((X < cx) & (Y > ybo)) & ~((X < cx) & (Y > ybo - cut_b * (bb - h)) & (Y <= ybo + 1e-9))
    c.m = keep_t | keep_b
    if smooth:
        from scipy.ndimage import gaussian_filter
        c.m = gaussian_filter(c.m.astype(np.float32), smooth * c.s) > 0.5
    return c


def y_crotch(w, s, arm, yj):
    cx = w / 2
    tan_a = (cx - s / 2) / (1 - yj)
    cos_a = 1 / math.sqrt(1 + tan_a ** 2)
    return 1 - (cx - arm / cos_a) / tan_a


def glyph_Y(w, s, arm, yj=None, crotch=None):
    """Arms meet the vertical stem at yj; arm perpendicular stroke = arm. With crotch=,
    yj is solved so the inside of the V bottoms out at that height."""
    if crotch is not None:
        lo, hi = 0.05, 0.9
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if y_crotch(w, s, arm, mid) < crotch:
                lo = mid
            else:
                hi = mid
        yj = 0.5 * (lo + hi)
    c = Canvas(w)
    cx = w / 2
    tan_a = (cx - s / 2) / (1 - yj)
    cos_a = 1 / math.sqrt(1 + tan_a ** 2)
    aw = arm / cos_a
    yc = 1 - (cx - aw) / tan_a
    pts = [(0, 1), (aw, 1), (cx, yc), (w - aw, 1), (w, 1), (cx + s / 2, yj), (cx + s / 2, 0),
           (cx - s / 2, 0), (cx - s / 2, yj)]
    c.m = c.poly(pts)
    return c


def glyph_from_polys(polys, pad=0.15):
    """Raster a traced glyph (H units, already upright, xmin at 0)."""
    w = max(max(x for x, _ in p) for p in polys)
    c = Canvas(w, pad)
    m = c.poly(polys[0])
    for hole in polys[1:]:
        m &= ~c.poly(hole)
    c.m = m
    return c


# ------------------------------------------------------------------ candidates

def logo_upright():
    d = json.load(open(LOGO))
    G = [[np.array(p) for p in g["polys"]] for g in d["glyphs"]]
    base = float(np.median([g[0][:, 1].min() for g in G]))
    top = float(np.median([g[0][:, 1].max() for g in G]))
    Hc = top - base
    I = (G[1][0] - [0, base]) / Hc
    # shear from the I's two long edges (slanted stems)
    ks = []
    for a, b in zip(I, np.roll(I, -1, 0)):
        v = b - a
        if abs(v[1]) > 0.5:
            ks.append(v[0] / v[1])
    k = float(np.mean(ks))
    out = []
    for g in G:
        polys = []
        for p in g:
            q = (p - [0, base]) / Hc
            q = np.c_[q[:, 0] - k * q[:, 1], q[:, 1]]
            polys.append(q)
        x0 = min(p[:, 0].min() for p in polys)
        out.append([[(float(x - x0), float(y)) for x, y in p] for p in polys])
    return {"shear_k": k, "shear_deg": math.degrees(math.atan(k)), "glyphs": out}


SPECS = {
    "A0_DESLANTED_TRACE_reference": dict(title="A0 reference: the traced logo with its italic shear removed (not a candidate)",
                                         gap_ref=0.10),
    "A_LOGO_PROPORTIONED": dict(title="A  Logo-proportioned upright (constructed from the approved logo's measured widths and weights)",
                                gap_ref=0.095, s=0.204, h=0.165, n=2.3),
    "B_MONUMENT_GROTESK": dict(title="B  Monument grotesk (constructed, heavy)", gap_ref=0.085,
                               s=0.235, h=0.205, n=2.4),
    "C_PRESTIGE_WIDE": dict(title="C  Prestige wide (constructed, extended)", gap_ref=0.14,
                            s=0.20, h=0.17, n=2.1),
    # C2: C after the Gate A critic (21 Nov 2026): T bar 0.96 H (smaller voids under the arms) with its end
    # >= 0.10 H from the I (no flag on the I -> no "1"); stems 0.215 H, bars 0.18 H (substantial weight,
    # counters kept open); S smoothed (no flats in the spine, flowing terminal joins); Y kerned 0.05 H
    # toward the S (S-Y was the loosest pair in every candidate)
    "C2_PRESTIGE_WIDE_REFINED": dict(title="C2 Prestige wide, refined after the Gate A critic", gap_ref=0.13,
                                     s=0.215, h=0.18, n=2.1, pair_min={"TI": 0.10}, pair_kern={"SY": -0.05}),
}


def build_glyphs(key):
    sp = SPECS[key]
    if key.startswith("A0"):
        lu = logo_upright()
        sp["shear_deg"] = lu["shear_deg"]
        return [glyph_from_polys(p) for p in lu["glyphs"]]
    s, h, n = sp["s"], sp["h"], sp["n"]
    if key.startswith("A_"):
        # measured on the de-slanted trace (A0): T 0.93 wide, P 0.858 (bowl base 0.364,
        # side stroke 0.207), S 0.889, Y 1.008 (crotch 0.59), stems 0.204, bars 0.165
        return [glyph_T(0.93, s, h), glyph_I(s), glyph_P(0.858, s, h, 0.205, 0.364, n),
                glyph_S(0.889, 0.20, h * 1.03, n, top_ratio=0.95), glyph_Y(1.008, s, s * 0.93, crotch=0.59)]
    if key.startswith("B"):
        return [glyph_T(0.90, s, h), glyph_I(s), glyph_P(0.75, s, h, s * 0.97, 0.40, n),
                glyph_S(0.76, s * 0.97, h * 1.02, n), glyph_Y(0.94, s, s * 0.93, 0.42)]
    if key.startswith("C2"):
        return [glyph_T(0.96, s, h), glyph_I(s), glyph_P(0.87, s, h, s * 0.97, 0.40, n),
                glyph_S(0.89, s * 0.97, h * 1.03, n, top_ratio=0.95, smooth=0.012),
                glyph_Y(1.07, s, s * 0.93, crotch=0.55)]
    return [glyph_T(1.04, s, h), glyph_I(s), glyph_P(0.86, s, h, s * 0.97, 0.41, n),
            glyph_S(0.88, s * 0.97, h * 1.03, n, top_ratio=0.95), glyph_Y(1.08, s, s * 0.93, 0.42)]


# ------------------------------------------------------------------ optical spacing

def profiles(c, depth_cap=0.05, band=(0.04, 0.96)):
    """Left/right profile (H units) per row inside the cap band: the real edges, and the
    edges clipped to depth_cap from the glyph's own extreme on that side (so a deep opening,
    under the T's arms or the P's bowl, counts only up to depth_cap)."""
    rows = np.where((c.Y[:, 0] >= band[0]) & (c.Y[:, 0] <= band[1]))[0]
    L, R = [], []
    for r in rows:
        xs = np.where(c.m[r])[0]
        if len(xs) == 0:
            L.append(np.nan); R.append(np.nan); continue
        L.append(c.X[r, xs[0]]); R.append(c.X[r, xs[-1]])
    L, R = np.array(L), np.array(R)
    Lc = np.minimum(L, np.nanmin(L) + depth_cap)
    Rc = np.maximum(R, np.nanmax(R) - depth_cap)
    return dict(L=L, R=R, Lc=Lc, Rc=Rc, band=band[1] - band[0])


def space(glyphs, gap_ref, min_frac=0.45, pair_min=None, pair_kern=None):
    """Offsets so every neighbouring pair has the same clipped white area (the area two
    straight stems at gap_ref would have), but never a real gap below min_frac * gap_ref."""
    prof = [profiles(c) for c in glyphs]
    band = prof[0]["band"]
    target = gap_ref * band
    offs = [0.0]
    pairs = []
    for i in range(1, len(glyphs)):
        pl, pr = prof[i - 1], prof[i]
        gap0c = pr["Lc"] - (pl["Rc"] + offs[-1])
        gap0 = pr["L"] - (pl["R"] + offs[-1])
        d_area = (target - float(np.nanmean(gap0c)) * band) / band
        pn = NAMES[i - 1] + NAMES[i]
        d_min = max(min_frac * gap_ref, (pair_min or {}).get(pn, 0.0)) - float(np.nanmin(gap0))
        d = max(d_area, d_min) + (pair_kern or {}).get(pn, 0.0)
        offs.append(d)
        g, gc = gap0 + d, gap0c + d
        pairs.append({"pair": NAMES[i - 1] + NAMES[i], "rule": "area" if d_area >= d_min else "min_gap",
                      "min_gap_H": round(float(np.nanmin(g)), 4),
                      "clipped_area_H2": round(float(np.nanmean(gc) * band), 4)})
    return offs, pairs


# ------------------------------------------------------------------ word mask + trace

def compose(glyphs, offs, pad=0.25):
    x1 = max(o + (c.x1 - c.x0) for o, c in zip(offs, glyphs))
    W = int(round((x1 + 2 * pad) * CAP))
    Hh = int(round(1.2 * CAP)) + 2 * int(pad * CAP)
    canvas = np.zeros((Hh, W), np.float32)
    for o, c in zip(offs, glyphs):
        cov = c.m.reshape(c.H // SS, SS, c.W // SS, SS).mean(axis=(1, 3))
        x_px = int(round((o + c.x0 + pad) * CAP))
        y_px = int(pad * CAP)
        h, w = cov.shape
        canvas[y_px:y_px + h, x_px:x_px + w] = np.maximum(canvas[y_px:y_px + h, x_px:x_px + w], cov)
    return canvas


def trace(mask_png, out_base):
    r = subprocess.run([sys.executable, str(TY / "logo_reconstruct.py"), str(mask_png), "--out", str(out_base),
                        "--fg", "light", "--height-m", "1.0"], capture_output=True, text=True)
    print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-400:])
    r2 = subprocess.run([sys.executable, str(TY / "outline_clean.py"), str(out_base) + ".json",
                         "--out", str(out_base) + "_clean"], capture_output=True, text=True)
    print(r2.stdout.strip().splitlines()[-1] if r2.stdout.strip() else r2.stderr[-400:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    summary = {}
    for key in SPECS:
        d = out / key
        d.mkdir(exist_ok=True)
        glyphs = build_glyphs(key)
        offs, pairs = space(glyphs, SPECS[key]["gap_ref"], pair_min=SPECS[key].get("pair_min"),
                            pair_kern=SPECS[key].get("pair_kern"))
        cov = compose(glyphs, offs)
        png = d / "word_mask.png"
        Image.fromarray((cov * 255).round().astype(np.uint8)).save(png)
        trace(png, d / "word")
        summary[key] = {k: v for k, v in SPECS[key].items()}
        summary[key]["offsets_H"] = [round(o, 4) for o in offs]
        summary[key]["pairs"] = pairs
        print(key, pairs)
    json.dump(summary, open(out / "candidates_build.json", "w"), indent=1)


if __name__ == "__main__":
    main()
