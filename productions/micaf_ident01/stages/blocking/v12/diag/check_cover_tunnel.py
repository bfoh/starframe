"""PLAN-ROLL-COVER in the tunnel, split by distance from V. Run from productions/micaf_ident01/scripts.

Replicates plan_qc's plane() for tunnel frames (tunnel_q > 0), then reports, per frame, the lit share of the planned
strands' centre px (dvp <= 0.4 px, |k| under the gather) for all px and for px farther than R px from V, and where
the unlit centre px sit (distance from V on screen). Usage: python3 check_cover_tunnel.py V12_DIR [R_px ...]
"""
import sys
import json
import math
import pathlib
import numpy as np
from PIL import Image
import micaf_plan as P

vdir = pathlib.Path(sys.argv[1])
Rs = [float(x) for x in sys.argv[2:]] or [6.0, 10.0, 14.0]
tA = json.load(open(vdir / "track_A.json"))
lg = json.load(open(vdir / "blocking_log.json"))
r11 = lg["v10"]["v11"]
piv, roll_deg = np.array(r11["pivot"]), float(r11["roll_deg"])
o = np.array(lg["v10"]["gold_line"]["origin"])
dvec = np.array(lg["v10"]["gold_line"]["dir"])
nvec = np.array([-dvec[1], dvec[0]])
s_m, y_pl = float(P.COMB_SPACING), float(P.COMB_Y)
W, H = 320, 180
idx = {f: i for i, f in enumerate(tA["frames"])}
uu, vv = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
out = []
for f in range(190, 252):
    qv = P.tunnel_q(f)
    if qv <= 0 or f not in idx:
        continue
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
    a_ = (X - o[0]) * dvec[0] + (Z - o[1]) * dvec[1] - (piv - o).dot(dvec)
    q = qv / (P.TUNNEL_L_PX * t / fpx)
    w = P.tunnel_w(f)
    dth = math.radians(P.TUNNEL_DTHETA)
    D = q * a_ + 1.0
    th = np.arctan(q * v / D)
    kc = (1 - w) * v / (D * s_m) + w * th / dth
    k = np.round(kc)
    G = np.abs((1 - w) / (np.cos(th) * s_m) + w * q * np.cos(th) / dth) / np.abs(D)
    dvp = np.abs(kc - k) / G * fpx / t
    r_px = np.sqrt((a_ + 1.0 / q) ** 2 + v ** 2) * fpx / t           # distance from V on screen (rotation keeps it)
    a = np.asarray(Image.open(vdir / "frames" / f"f{f:04d}.png").convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    cen = (dvp <= 0.4) & (np.abs(k) <= max(1.0, P.comb_gather(f) - 1.5))
    if cen.sum() < 100:
        continue
    lit = Y > 40
    row = {"f": f, "all": round(float((cen & lit).sum() / cen.sum()), 4)}
    for R in Rs:
        m = cen & (r_px > R)
        row[f">{R:g}px"] = round(float((m & lit).sum() / max(m.sum(), 1)), 4)
    sp_px = (1.0 / G) * fpx / t                                       # local spacing of the strands on screen (px)
    for S in (2.0, 3.0):
        m = cen & (sp_px >= S)
        row[f"sp>={S:g}px"] = round(float((m & lit).sum() / max(m.sum(), 1)), 4)
    dark = cen & ~lit
    if dark.any():
        row["unlit_spacing_px_pcts_50_90_99"] = [round(float(np.percentile(sp_px[dark], p)), 2) for p in (50, 90, 99)]
        rd = r_px[dark]
        row["unlit_px"] = int(dark.sum())
        row["unlit_r_px_pcts_50_90_99"] = [round(float(np.percentile(rd, p)), 1) for p in (50, 90, 99)]
    out.append(row)
for r in out[::3]:
    print(r)
print("smallest:", {key: min(r[key] for r in out) for key in out[0] if key not in ("f", "unlit_px", "unlit_r_px_pcts_50_90_99", "unlit_spacing_px_pcts_50_90_99")})
