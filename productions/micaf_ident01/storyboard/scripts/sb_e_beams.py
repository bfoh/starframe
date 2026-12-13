"""Direction E 'FIRST LIGHT' — the 2D beam pass.

The scene (sb_e_firstlight.py) renders the beauty WITHOUT beam geometry (camera-only ribbons cost up to
four minutes a panel at a quarter of full size), and writes, per panel:
  raw/EXX.png          the beauty (sRGB, Standard view, the panel's exposure applied)
  raw/EXX_depth.png    planar camera depth, 16-bit linear, 0..depth_max metres
  raw/EXX_beams.json   the camera (matrix, lens, sensor, focus) and every beam: the mirror's reflected
                       sun ray at that instant, start, end, strength, seam flag
This script draws each beam in 2D from those exact 3D lines: perspective-correct samples along the line,
hidden where the render's depth is nearer, splatted into width classes (width in metres / depth) and
Gaussian-blurred, plus the lens's defocus where the panel uses depth of field. Peak radiance of a beam is
independent of distance (a constant-width shaft of haze); brightness and colour are DESIGNED, not simulated.
Panels with beam gain 0 are copied byte-for-byte, so the lock-up keeps the brand's exact pixels.

usage: python3 sb_e_beams.py PANEL_DIR [--only E03,E05]
"""
import json
import math
import pathlib
import shutil
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

I_BASE = 0.016            # linear radiance of one beam at full strength (designed)
W0, W1 = 1.2, 0.7         # beam width in metres at the mirror and at its end (designed: threads, not the mirror)
SPREAD = 2.4              # per-beam strength = u^SPREAD (u uniform per mirror): a few bright threads, many faint
VIEW_CAP = 3.0            # path through a shaft seen end-on: 1/sin(theta), capped
COLOUR = "#FFCF94"
GLOW = (0.22, 1 / 80)     # a wide soft glow of the beams: amount, sigma as a share of frame width
SHOULDER = 0.72           # beams are added under a soft shoulder above this linear level
SIGMAS = [0.5 * 2 ** k for k in range(9)]   # 0.5 .. 128 px
NEAR = (8.0, 45.0)        # m: beams fade in with distance from the lens (a shaft passing the lens is a fog, not a thread)
SIG_CAP = 0.010           # the widest beam core, as a share of frame width (designed: threads)


def srgb2lin(c):
    c = np.asarray(c, dtype=np.float64)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lin2srgb(c):
    c = np.clip(c, 0.0, None)
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * np.power(c, 1 / 2.4) - 0.055)


def hexlin(h):
    h = h.lstrip("#")
    return srgb2lin([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def mj(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * u * (10 - 15 * u + 6 * u * u)


def smooth(a, b, x):
    return mj((x - a) / (b - a))


def shoulder(x):
    k = SHOULDER
    return np.where(x <= k, x, k + (1 - k) * (1 - np.exp(-(x - k) / (1 - k))))


def along(s, fade0=0.62, fade_in=0.0, L=None, tail_m=None, end_m=None):
    """The beam's strength along its length: soft at the mirror, rising, fading over its last part so the
    M stays readable (the same profile the 3D material used).
    With tail_m (shot 3), only the beam's last tail_m metres before the M are drawn, fading in over a third of
    that and out over the last end_m metres: the part in the air converging on the M. A beam from a mirror
    behind the camera otherwise passes under the lens and sweeps the whole lower frame."""
    if tail_m:
        dist = (1.0 - s) * L
        return smooth(tail_m, tail_m * 0.66, dist) * smooth(end_m * 0.25, end_m, dist)
    return smooth(fade_in, fade_in + 0.10, s) * (1.0 - smooth(fade0, 1.0, s)) * (0.25 + 0.75 * np.power(s, 1.2))


def draw(raw_dir, pid, out_dir):
    meta = json.load(open(raw_dir / f"{pid}_beams.json"))
    src = raw_dir / f"{pid}.png"
    dst = out_dir / f"{pid}.png"
    beams = meta["beams"]
    if meta["gain"] <= 0 or not beams:
        shutil.copyfile(src, dst)
        return dict(id=pid, beams_drawn=0, copied=True)
    img = np.asarray(Image.open(src).convert("RGB"), dtype=np.float64) / 255.0
    H, W = img.shape[:2]
    dep = np.asarray(Image.open(raw_dir / f"{pid}_depth.png"), dtype=np.float64)
    dep = dep / 65535.0 * meta["depth_max"]
    if dep.shape != (H, W):
        raise SystemExit(f"{pid}: depth {dep.shape} vs beauty {(H, W)}")
    M = np.array(meta["matrix_world"])
    R, T = M[:3, :3], M[:3, 3]
    f_px = meta["lens"] / meta["sensor"] * W
    fstop, focus = meta.get("fstop"), meta.get("focus")
    flen = meta["lens"] / 1000.0
    exp_scale = 2.0 ** meta["exposure"]
    near_f = meta.get("near") or NEAR          # per-panel near fade (shot 3 close-ups let threads reach the M)

    P = np.array([b[:6] for b in beams], dtype=np.float64)
    idx = np.array([b[8] if len(b) > 8 else k for k, b in enumerate(beams)], dtype=np.float64)
    u_r = np.modf(np.sin(idx * 12.9898 + 4.1414) * 43758.5453)[0] % 1.0     # a fixed random number per mirror
    spread = meta.get("spread", SPREAD)
    A = np.array([b[6] for b in beams], dtype=np.float64) * meta["gain"] * (0.08 * (spread <= SPREAD)
                                                                            + 0.92 * u_r ** spread) * 2.2
    c0 = (P[:, :3] - T) @ R            # world -> camera (rows of R are camera axes in world: R^T (p - T))
    c1 = (P[:, 3:] - T) @ R
    near = 0.3
    xs, ys, zs, amt, sig = [], [], [], [], []
    for i in range(len(P)):
        a, b = c0[i], c1[i]
        # Clip the line to the view frustum (near plane and the four sides, with a margin for the blur) before
        # sampling: a beam passing near the lens projects to a line far longer than the frame, and sampling all
        # of it at the capped count left the on-screen part as dots ~10 px apart (the "speckled carpet").
        s_a, s_b = 0.0, 1.0
        mg = 0.05 * W + 40.0
        for g0, g1 in ((-a[2] - near, -b[2] - near),
                       (f_px * a[0] + (W / 2 + mg) * -a[2], f_px * b[0] + (W / 2 + mg) * -b[2]),
                       ((W / 2 + mg) * -a[2] - f_px * a[0], (W / 2 + mg) * -b[2] - f_px * b[0]),
                       (f_px * a[1] + (H / 2 + mg) * -a[2], f_px * b[1] + (H / 2 + mg) * -b[2]),
                       ((H / 2 + mg) * -a[2] - f_px * a[1], (H / 2 + mg) * -b[2] - f_px * b[1])):
            if g0 < 0 and g1 < 0:
                s_a, s_b = 1.0, 0.0
                break
            if g0 < 0:
                s_a = max(s_a, g0 / (g0 - g1))
            elif g1 < 0:
                s_b = min(s_b, g0 / (g0 - g1))
        if s_b - s_a <= 1e-6:
            continue
        pa, pb = a + (b - a) * s_a, a + (b - a) * s_b
        za, zb = -pa[2], -pb[2]
        ua = np.array([W / 2 + f_px * pa[0] / za, H / 2 - f_px * pa[1] / za])
        ub = np.array([W / 2 + f_px * pb[0] / zb, H / 2 - f_px * pb[1] / zb])
        Ls = float(np.hypot(*(ub - ua)))
        if not np.isfinite(Ls):
            continue
        n = int(min(max(Ls / 0.5, 6), 9000))
        tau = np.linspace(0.0, 1.0, n)
        sl = (tau / zb) / ((1 - tau) / za + tau / zb)          # perspective-correct: 1/z is linear on screen
        s = s_a + (s_b - s_a) * sl
        pts = a[None, :] + (b - a)[None, :] * s[:, None]
        z = -pts[:, 2]
        u = W / 2 + f_px * pts[:, 0] / z
        v = H / 2 - f_px * pts[:, 1] / z
        ds = Ls / max(n - 1, 1)
        d = (b - a) / np.linalg.norm(b - a)
        view = pts / np.linalg.norm(pts, axis=1)[:, None]
        sin_t = np.sqrt(np.clip(1 - (view @ d) ** 2, 0, 1))
        vf = np.minimum(1.0 / np.maximum(sin_t, 1e-3), meta.get("view_cap", VIEW_CAP))
        wpx = f_px * (W0 + (W1 - W0) * s) * meta.get("wscale", 1.0) / z
        sg2 = (0.42 * wpx) ** 2 + 0.35 ** 2
        if fstop:
            coc_m = flen * flen / (fstop * max(focus - flen, 1e-3)) * np.abs(z - focus) / z
            sg2 = sg2 + (coc_m / (meta["sensor"] / 1000.0) * W / 2.4) ** 2
        L3 = float(np.linalg.norm(b - a))
        prof = along(s, meta.get("fade0", 0.62), meta.get("fade_in", 0.0), L3, meta.get("tail_m"), meta.get("end_m", 3.0))
        peak = I_BASE * A[i] * prof * vf * smooth(near_f[0], near_f[1], z)
        xs.append(u); ys.append(v); zs.append(z); sig.append(np.minimum(np.sqrt(sg2), SIG_CAP * W)); amt.append(peak * ds)
    if not xs:
        shutil.copyfile(src, dst)
        return dict(id=pid, beams_drawn=0, copied=True)
    u, v, z = np.concatenate(xs), np.concatenate(ys), np.concatenate(zs)
    sg, am = np.concatenate(sig), np.concatenate(amt)
    inside = (u >= 0) & (u < W - 1) & (v >= 0) & (v < H - 1) & (am > 0)
    u, v, z, sg, am = u[inside], v[inside], z[inside], sg[inside], am[inside]
    ix, iy = np.floor(u).astype(int), np.floor(v).astype(int)
    d_img = dep[np.clip(np.round(v).astype(int), 0, H - 1), np.clip(np.round(u).astype(int), 0, W - 1)]
    vis = z <= d_img + 0.6 + 0.004 * z                      # hidden behind anything the render saw nearer
    u, v, sg, am, ix, iy = u[vis], v[vis], sg[vis], am[vis], ix[vis], iy[vis]
    fx, fy = u - ix, v - iy
    lk = np.clip(np.log2(np.maximum(sg, SIGMAS[0]) / SIGMAS[0]), 0, len(SIGMAS) - 1 - 1e-9)
    k0 = np.floor(lk).astype(int)
    wk1 = lk - k0
    B = np.zeros((H, W))
    for k in range(len(SIGMAS)):
        wk = np.where(k0 == k, 1 - wk1, 0.0) + np.where(k0 + 1 == k, wk1, 0.0)
        sel = wk > 0
        if not sel.any():
            continue
        e = am[sel] * wk[sel] * math.sqrt(2 * math.pi) * SIGMAS[k]
        buf = np.zeros(H * W)
        for dx, dy, ww in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
            idx = (iy[sel] + dy) * W + (ix[sel] + dx)
            buf += np.bincount(idx, weights=e * ww[sel], minlength=H * W)
        B += gaussian_filter(buf.reshape(H, W), SIGMAS[k], mode="constant")
    B = B + GLOW[0] * gaussian_filter(B, W * GLOW[1], mode="constant")
    add = B[..., None] * hexlin(COLOUR)[None, None, :] * exp_scale
    lin = srgb2lin(img)
    out = lin + (shoulder(lin + add) - shoulder(lin))
    Image.fromarray((np.clip(lin2srgb(out), 0, 1) * 255 + 0.5).astype(np.uint8)).save(dst)
    return dict(id=pid, beams_drawn=int(len(P)), samples=int(len(u)), peak_add=round(float(add.max()), 4),
                mean_add_srgb=round(float((lin2srgb(np.clip(out, 0, 1)) - img).mean() * 255), 2))


def main():
    a = sys.argv[1:]
    out_dir = pathlib.Path(a[0]).resolve()
    raw_dir = out_dir / "raw"
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    ids = sorted(p.name[:-11] for p in raw_dir.glob("*_beams.json"))
    rep = []
    for pid in ids:
        if only and pid not in only:
            continue
        r = draw(raw_dir, pid, out_dir)
        print("SF_BEAMS", r, flush=True)
        rep.append(r)
    log = out_dir / "beams_log.json"
    prev = json.load(open(log)) if log.exists() else {}
    prev.update({r["id"]: r for r in rep})
    json.dump(prev, open(log, "w"), indent=1)


if __name__ == "__main__":
    main()
