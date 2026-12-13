"""Upright wall (f188): each strand's colour as its column's 95th percentile along its length (removes pulse dimming
and the peak's sub-pixel phase), against the ramp's colour at that x (from the plan's stops, linear-light mix, as the
shader's ColorRamp). MEASURED."""
import sys, json
import numpy as np
from PIL import Image
sys.path.insert(0, "../../../scripts")
import micaf_plan as P
lg = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "blocking_log.json"))
wx = lg["v10"]["v11"]["wall_x"]; ramp = lg["v10"]["v11"]["wall_ramp"]
tA = json.load(open("track_A.json")); idx = {f: i for i, f in enumerate(tA["frames"])}
def lin(h): c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def srgb(c): c = np.clip(c, 0, 1); return np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055) * 255
def ramp_at(t):
    ps = [p for p, _h in ramp]; cs = [lin(h) for _p, h in ramp]
    t = min(1, max(0, t))
    for i in range(len(ps) - 1):
        if ps[i] <= t <= ps[i + 1]:
            u = (t - ps[i]) / max(ps[i + 1] - ps[i], 1e-9); return srgb(cs[i] * (1 - u) + cs[i + 1] * u)
    return srgb(cs[-1])
d = sys.argv[1]; f = 188
a = np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
col = np.percentile(Y[20:160], 95, axis=0)
M = np.array(tA["objects"]["CamA"]["matrix"][idx[f]]).reshape(4, 4); c = M[:3, 3]
fpx = tA["objects"]["CamA"]["lens"][idx[f]] / 36 * 320; t_ = P.COMB_Y - c[1]
out = []
for x in range(1, 319):
    if col[x] > 60 and col[x] >= col[x - 1] and col[x] > col[x + 1]:
        rgb = np.percentile(a[20:160, x], 95, axis=0)
        X = c[0] + t_ * (x + 0.5 - 160) / fpx; tt = (X - wx[0]) / (wx[1] - wx[0])
        want = ramp_at(tt)
        if rgb[0] > 240 and rgb[1] > 170: continue          # the gold strand
        out.append((x, rgb.round().astype(int).tolist(), want.round().astype(int).tolist(), round(float(rgb.sum() / want.sum()), 2)))
for o in out[::2]: print("  x", o[0], "rendered", o[1], "ramp", o[2], "ratio", o[3])
r = np.array([o[3] for o in out]); xs = np.array([o[0] for o in out])
print(f"  ratio rendered/ramp: left half {r[xs < 160].mean():.2f}, right half {r[xs >= 160].mean():.2f}")
