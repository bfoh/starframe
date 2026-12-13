#!/usr/bin/env python3
"""Proof 03 path comparison sheet: plans/elevations of A4, B4, C4 + overlaid measured curves (system Python)."""
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
F = lambda s: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", s)
COL = {"A": (255, 150, 90), "B": (110, 210, 255), "C": (190, 240, 120)}
nz = lambda v: np.nan if v is None else float(v)
data = {}
for x in "ABC":
    lay = json.load(open(f"layouts/{x}/layout.json")); H = lay["H"]; C = np.array(lay["hero"]["loc"])
    plan = json.load(open(f"camera/{x}4/camera_plan.json")); met = json.load(open(f"stages/wb/{x}4_metrics/conv_metrics.json"))
    fr = np.array([r["f"] for r in plan["frames"]]); loc = np.array([r["loc"] for r in plan["frames"]])
    hd = np.radians([r["heading_deg"] for r in plan["frames"]]); pt = np.radians([r["pitch_deg"] for r in plan["frames"]])
    fwd = np.stack([np.sin(hd) * np.cos(pt), np.cos(hd) * np.cos(pt), np.sin(pt)], 1)
    w = np.degrees(np.arccos(np.clip((fwd[1:] * fwd[:-1]).sum(1), -1, 1))) * 24; w = np.r_[w[0], w]
    mf = {r["f"]: r for r in met["frames"]}
    E = np.array([min(nz(mf[f]["E_word"]), 1.0) if f in mf and mf[f]["E_word"] is not None else np.nan for f in fr])
    data[x] = {"f": fr, "dist": np.linalg.norm(loc - C, axis=1) / H, "z": loc[:, 2] / H, "w": w, "E": E,
               "n": np.array([nz(mf[f]["n_letters_ok"]) if f in mf else np.nan for f in fr]),
               "rec": met["summary"]["proxy_recognition_frame"], "conv": met["summary"]["convergence_frame_E<=0.01"]}
rows = [("distance to hero viewpoint C (H)", "dist", None), ("camera height (H; C = 0.5)", "z", None),
        ("view rotation speed (deg/s)", "w", None), ("word alignment error E (proxy, clipped at 1; 0 = exact)", "E", (0, 1.0)),
        ("letters recognisable (proxy: in frame, facing <= 60 deg, >= 70 % visible in the ID pass)", "n", (0, 5))]
W = 1800; ch = 150; th = 560; sh = 260; pw = (W - 40) // 3
def fit(im, w_, h_):
    im = im.copy(); im.thumbnail((w_, h_)); return im
sheet = Image.new("RGB", (W, 40 + th + 30 + sh + 30 + len(rows) * (ch + 26) + 60), (12, 12, 16)); dr = ImageDraw.Draw(sheet)
dr.text((14, 10), "Proof 03: the three camera paths compared (MEASURED on the plans and the ID renders; global frames 144-311, 24 fps)", font=F(20), fill=(240, 220, 150))
for j, x in enumerate("ABC"):
    t = fit(Image.open(f"review/paths/{x}/study_top.png").convert("RGB"), pw, th)
    s = fit(Image.open(f"review/paths/{x}/study_side.png").convert("RGB"), pw, sh)
    X = 10 + j * (pw + 10)
    sheet.paste(t, (X, 40)); sheet.paste(s, (X, 40 + th + 30))
    dr.text((X + 4, 40 + th + 6), f"{x}: plan (dots = 1 s)", font=F(15), fill=COL[x])
    dr.text((X + 4, 40 + th + 30 + sh + 4), f"{x}: elevation", font=F(15), fill=COL[x])
y = 40 + th + 30 + sh + 30
x0, x1 = 70, W - 20
fx = lambda f: x0 + (f - 144) / (311 - 144) * (x1 - x0)
for lab, key, rng in rows:
    allv = np.concatenate([data[x][key][~np.isnan(data[x][key])] for x in "ABC"])
    lo, hi = rng if rng else (min(0, allv.min()), allv.max() * 1.05)
    fy = lambda v: y + 20 + ch - (v - lo) / (hi - lo + 1e-9) * ch
    dr.rectangle([x0, y + 20, x1, y + 20 + ch], outline=(60, 60, 70))
    dr.text((x0, y + 2), lab, font=F(15), fill=(220, 220, 220))
    for v in np.linspace(lo, hi, 3):
        dr.text((10, fy(v) - 8), f"{v:.1f}", font=F(12), fill=(150, 150, 150))
    for f in range(144, 312, 24):
        dr.line([fx(f), y + 20, fx(f), y + 20 + ch], fill=(34, 34, 44))
    for x in "ABC":
        d = data[x]; pts = [(fx(f), fy(v)) for f, v in zip(d["f"], d[key]) if not np.isnan(v)]
        dr.line(pts, fill=COL[x], width=2)
        if key in ("E", "n"):
            for fm, sty in ((d["rec"], 1), (d["conv"], 3)):
                dr.line([fx(fm), y + 20, fx(fm), y + 20 + ch], fill=COL[x], width=sty)
    y += ch + 26
for f in range(144, 312, 24):
    dr.text((fx(f) - 14, y), f"{f} ({f/24:.0f} s)", font=F(12), fill=(170, 170, 170))
dr.text((x0, y + 20), "A orange, B blue, C green. Thin vertical = proxy recognition frame, thick = convergence (E <= 0.01). "
        "Proxies only: the human blind test decides readability.", font=F(14), fill=(200, 200, 200))
sheet.save("review/paths/PATH_COMPARISON.png"); print(sheet.size, {x: (data[x]["rec"], data[x]["conv"]) for x in "ABC"})
