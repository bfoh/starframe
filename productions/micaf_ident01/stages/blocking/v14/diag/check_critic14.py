"""Critic 14's claims on v14, measured. Run from productions/micaf_ident01/scripts:
PYTHONPATH=. python3 ../stages/blocking/v14/diag/check_critic14.py > ../stages/blocking/v14/diag/check_critic14.txt
Also writes ../stages/blocking/v14/sheets/kymograph_v13_v14.png (the critic's own test)."""
import json, math, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import micaf_plan as P

v14 = pathlib.Path(__file__).resolve().parents[1]
v13 = v14.parent / "v13"
W, H = 320, 180
tA = json.load(open(v13 / "track_A.json"))
lg = json.load(open(v13 / "blocking_log.json"))
r11 = lg["v10"]["v11"]
piv, roll_deg = np.array(r11["pivot"]), float(r11["roll_deg"])
o = np.array(lg["v10"]["gold_line"]["origin"])
dvec = np.array(lg["v10"]["gold_line"]["dir"])
nvec = np.array([-dvec[1], dvec[0]])
s_m, y_pl = float(P.COMB_SPACING), float(P.COMB_Y)
idx = {f: i for i, f in enumerate(tA["frames"])}


def Y(d, f):
    a = np.asarray(Image.open(d / f"f{f:04d}.png").convert("RGB")).astype(float)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def cam(f):
    i = idx[f]
    M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
    return M[:3, 3], tA["objects"]["CamA"]["lens"][i] / 36.0 * W, y_pl - M[1, 3]


def wall(f):
    c, fpx, t = cam(f)
    uu, vv = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
    X = c[0] + t * (uu - W / 2) / fpx
    Z = c[2] - t * (vv - H / 2) / fpx
    al = math.radians(roll_deg * P.comb_roll_u(f))
    dx, dz = X - piv[0], Z - piv[1]
    X, Z = piv[0] + dx * math.cos(al) + dz * math.sin(al), piv[1] - dx * math.sin(al) + dz * math.cos(al)
    v = (X - o[0]) * nvec[0] + (Z - o[1]) * nvec[1]
    a = ((X - o[0]) * dvec[0] + (Z - o[1]) * dvec[1]) * fpx / t
    k = np.round(v / s_m)
    return k, np.abs(v - k * s_m) * fpx / t, a


def strands(d, f):
    Yf = Y(d, f)
    k, dist, a = wall(f)
    out = {}
    for kk in np.unique(k):
        if kk == 0:
            continue
        m = (k == kk) & (dist <= 0.5)
        if m.sum() < 80:
            continue
        b = np.floor(a[m]).astype(int)
        q = np.unique(b)
        out[int(kk)] = (q, np.array([Yf[m][b == x].mean() for x in q]))
    return out


F14, F13 = v14 / "frames", v13 / "frames"
print("== (1) the slanted wall on the way in vs the way back: along-strand max/min (median over strands), plan dim depth pa")
for f in (150, 155, 160, 165, 170, 176, 182, 188, 247, 256, 266, 270, 276, 280):
    S = strands(F14, f)
    r = np.median([p.max() / max(p.min(), 1) for _, p in S.values()])
    mn = np.median([p.min() for _, p in S.values()]); mx = np.median([p.max() for _, p in S.values()])
    print(f"  v14 f{f}: pa {P.keys(P.COMB_PULSE_A, f):.2f}; max/min {r:.2f} (min {mn:.0f}, max {mx:.0f}); "
          f"roll {roll_deg * P.comb_roll_u(f):5.1f} deg")

print("\n== (2) head and tail: around each local maximum along a strand, the distance to half-way down to the strand's")
print("   minimum, ahead (up the strand, the direction of travel) and behind (median over all packets, px)")
for f in (188, 247, 276):
    ah, be = [], []
    for q, p in strands(F14, f).values():
        lo = p.min()
        for i in range(3, len(p) - 3):
            if p[i] == p[max(0, i - 6):i + 7].max() and p[i] - lo > 25:
                half = lo + 0.5 * (p[i] - lo)
                j = i
                while j < len(p) - 1 and p[j] > half:
                    j += 1
                g = i
                while g > 0 and p[g] > half:
                    g -= 1
                if j < len(p) - 1 and g > 0:
                    ah.append(j - i); be.append(i - g)
    print(f"  v14 f{f}: {len(ah)} packets; ahead of the peak {np.median(ah):.0f} px, behind it {np.median(be):.0f} px")

print("\n== (3) wagon wheel: the largest packet move in one frame against the packet spacing (plan, camera A)")
worst = (0, 0, 0)
for f in range(141, 290):
    c, fpx, t = cam(f)
    mv = P.keys(P.COMB_PULSE_SPEED, f) * (1 + P.COMB_PACKET_SPREAD) * fpx / t
    lam = P.COMB_PULSE[0] * fpx / t
    if mv / lam > worst[0]:
        worst = (mv / lam, f, mv)
print(f"  largest: f{worst[1]}, the fastest strand moves {worst[2]:.1f} px a frame = {worst[0]:.2f} of the spacing "
      f"(a wagon wheel needs more than 0.5)")

print("\n== (4) frame change (mean |difference| from the frame before, luma) in the holds; packets on vs off")
nk = v13 / "diag" / "nopk_kick" / "frames"
for a, b in ((182, 189), (244, 252)):
    ch = [np.abs(Y(F14, f) - Y(F14, f - 1)).mean() for f in range(a, b + 1)]
    print(f"  v14 f{a}-{b}: {min(ch):.1f}-{max(ch):.1f}")
for a, b in ((234, 240), (277, 284)):
    on = [np.abs(Y(F14, f) - Y(F14, f - 1)).mean() for f in range(a, b + 1)]
    off = [np.abs(Y(nk, f) - Y(nk, f - 1)).mean() for f in range(a, b + 1)]
    print(f"  f{a}-{b}: v14 {min(on):.1f}-{max(on):.1f}; same frames, packets off (v13/diag/nopk_kick) {min(off):.1f}-{max(off):.1f}")

print("\n== (5) the gather's first frames: lit share (luma > 40) of the top-left and bottom-right corners (80 x 45 px)")
for f in range(284, 293):
    Yf = Y(F14, f)
    print(f"  f{f}: top-left {float((Yf[:45, :80] > 40).mean()):.3f}, bottom-right {float((Yf[-45:, -80:] > 40).mean()):.3f}")

# (6) the critic's kymograph: 6 neighbouring strands, luma along each (rows) against time (f152-189 down the page)
fr = list(range(152, 190))
ks = [-7, -6, -5, -4, -3, -2]
FT = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 15)
panels = []
for lab, d in (("v13 (one speed)", F13), ("v14 (each strand its own speed)", F14)):
    cols = []
    for kk in ks:
        rows = []
        for f in fr:
            q, p = strands(d, f)[kk]
            g = np.arange(-60, 120)
            rows.append(np.interp(g, q, p, left=0, right=0))
        cols.append(np.array(rows))
    panels.append((lab, cols))
sx, sy = 2, 6
pw = 180 * sx
im = Image.new("RGB", (6 * (pw + 8) + 10, 2 * (len(fr) * sy + 40) + 50), (24, 24, 24))
dr = ImageDraw.Draw(im)
dr.text((8, 6), "Kymograph f152-189 (time runs down), 6 neighbouring strands, luma along each strand (up the strand to the "
        "right), each panel stretched from its 5th to 99th percentile. A packet is a streak; its slope is its speed.", font=FT, fill=(235, 235, 235))
for r, (lab, cols) in enumerate(panels):
    y0 = 40 + r * (len(fr) * sy + 40)
    dr.text((8, y0 - 18 + 14), lab, font=FT, fill=(220, 220, 220))
    for c, A in enumerate(cols):
        lo_, hi_ = np.percentile(A[A > 0], 5), np.percentile(A[A > 0], 99)
        img = Image.fromarray(np.clip((A - lo_) / (hi_ - lo_) * 255, 0, 255).astype(np.uint8)).resize((pw, len(fr) * sy), Image.NEAREST)
        im.paste(img.convert("RGB"), (10 + c * (pw + 8), y0 + 16))
im.save(v14 / "sheets" / "kymograph_v13_v14.png")
print("\nwrote sheets/kymograph_v13_v14.png")

print("\n== (7) is (1)'s slanted contrast the packets? the same measure on frames rendered with the packets off (v13/diag/nopk)")
nopk = v13 / "diag" / "nopk" / "frames"
for f in (160, 166, 172, 262, 268):
    for lab, d in (("packets off", nopk), ("v14", F14)):
        S = strands(d, f)
        r = np.median([p.max() / max(p.min(), 1) for _, p in S.values()])
        print(f"  f{f} {lab:11s}: max/min {r:.2f}")
