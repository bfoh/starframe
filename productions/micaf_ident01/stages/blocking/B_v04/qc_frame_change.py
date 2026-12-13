"""Frame-to-frame change, near-black share and colour: v02 (render 2, as delivered), v03, v04 render 1 and v04 (copied from
B_v03/qc_frame_change.py, 4 Dec 2026; only the sources, tunnel frames and plot changed;
render 2's tunnel starts at its own crossing, read from the log).

    python3 qc_frame_change.py        (run in stages/blocking/B_v04)

Per frame f >= 2:
- change: mean |frame f - frame f-1| over all pixels and channels (0-255);
- near_black_pct: share of pixels whose max channel is under 16;
- edge_black_pct: the same share in the outer 15 % border band (render 1 measured the tunnel's black slivers with it);
- hue_mean_deg: mean signed hue (red 359 deg = -1 deg) of the non-black pixels (max channel >= 16).

"Low-change runs" are runs of >= 4 frames whose change is under 1.5 while the camera log says it moves (speed > 0 or
lens changing): where the v01 critic saw the dive stall. "Spikes": change > 12 and > 1.8x both neighbours.
Tunnel colours: percentiles of the non-black pixels over each version's tunnel frames, against the mark's ramp
#E62226 (230, 34, 38, hue -1 deg) -> #FE8F40 (254, 143, 64, hue 25 deg).
Writes qc/frame_change.json and qc/frame_change.png.
"""
import colorsys
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
SRC = {"v02": HERE.parent / "B_v02" / "frames", "v03": HERE.parent / "B_v03" / "frames",
       "v04r1": HERE / "render1" / "frames", "v04": HERE / "frames"}
LOGS = {"v02": HERE.parent / "B_v02" / "blocking_log.json", "v03": HERE.parent / "B_v03" / "blocking_log.json",
        "v04r1": HERE / "render1" / "blocking_log.json", "v04": HERE / "blocking_log.json"}
# tunnel frames: v02 from its camera log; v03 on, from the first frame inside the window (d_open_face <= 0) to f167
TUNNEL = {"v02": (92, 177)}
for _k in ("v03", "v04r1", "v04"):
    TUNNEL[_k] = (next(r["f"] for r in json.loads(LOGS[_k].read_text())["frames_log"] if r["d_open_face"] <= 0), 167)
LOW, RUN, EDGE = 1.5, 4, 0.15


def moving(rows):
    mv = {}
    for a, b in zip(rows, rows[1:]):
        mv[b["f"]] = abs(b["cam_y"] - a["cam_y"]) > 1e-5 or abs(b["lens"] - a["lens"]) > 1e-4
    return mv


def hue_signed(rgb):
    """Signed hue in degrees of an (n, 3) array of 0-255 RGB."""
    r, g, b = (rgb[:, i] / 255.0 for i in range(3))
    mx, mn = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    d = np.where(mx - mn < 1e-6, 1e-6, mx - mn)
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60.0
    return np.where(h > 180, h - 360, h)


res = {}
for k, d in SRC.items():
    rows = json.loads(LOGS[k].read_text())["frames_log"]
    mv = moving(rows)
    prev, ch, blk, eblk, hue = None, {}, {}, {}, {}
    t0, t1 = TUNNEL[k]
    tun = []
    for f in range(1, 361):
        im = np.asarray(Image.open(d / f"f{f:04d}.png").convert("RGB"), dtype=np.float32)
        h, w, _ = im.shape
        nb = im.max(axis=2) < 16
        blk[f] = float(nb.mean() * 100)
        band = np.ones((h, w), bool)
        band[int(h * EDGE):h - int(h * EDGE), int(w * EDGE):w - int(w * EDGE)] = False
        eblk[f] = float(nb[band].mean() * 100)
        px = im[~nb]
        hue[f] = float(hue_signed(px).mean()) if len(px) else None
        if t0 <= f <= t1:
            tun.append(px[::7])
        if prev is not None:
            ch[f] = float(np.abs(im - prev).mean())
        prev = im
    runs, cur = [], []
    for f in range(2, 361):
        if mv.get(f) and ch[f] < LOW:
            cur.append(f)
        else:
            if len(cur) >= RUN:
                runs.append([cur[0], cur[-1], round(max(ch[x] for x in cur), 2)])
            cur = []
    if len(cur) >= RUN:
        runs.append([cur[0], cur[-1], round(max(ch[x] for x in cur), 2)])
    spikes = [[f, round(ch[f], 1), round(ch[f - 1], 1), round(ch.get(f + 1, 0), 1)] for f in range(3, 360)
              if ch[f] > 12 and ch[f] > 1.8 * max(ch[f - 1], ch[f + 1])]
    tp = np.concatenate(tun)
    hs = hue_signed(tp)
    val = tp.max(axis=1)
    res[k] = {"change": {str(f): round(v, 3) for f, v in ch.items()},
              "near_black_pct": {str(f): round(v, 2) for f, v in blk.items()},
              "edge_black_pct": {str(f): round(v, 2) for f, v in eblk.items()},
              "hue_mean_deg": {str(f): (None if v is None else round(v, 2)) for f, v in hue.items()},
              "low_change_runs_while_moving": runs, "one_frame_spikes": spikes,
              "tunnel_colour": {"frames": [t0, t1], "n": int(len(tp)),
                                "p5": np.percentile(tp, 5, axis=0).round().tolist(),
                                "p50": np.percentile(tp, 50, axis=0).round().tolist(),
                                "p95": np.percentile(tp, 95, axis=0).round().tolist(),
                                "hue_deg_signed_p2_p98": [round(float(np.percentile(hs, 2)), 1),
                                                          round(float(np.percentile(hs, 98)), 1)],
                                "value_p2_p50": [int(np.percentile(val, 2)), int(np.percentile(val, 50))]}}
    print(k, "low-change runs while moving:", runs, "| one-frame spikes:", spikes, "| tunnel colour:",
          res[k]["tunnel_colour"]["p5"], res[k]["tunnel_colour"]["p95"], res[k]["tunnel_colour"]["hue_deg_signed_p2_p98"],
          res[k]["tunnel_colour"]["value_p2_p50"])

(HERE / "qc").mkdir(exist_ok=True)
(HERE / "qc" / "frame_change.json").write_text(json.dumps(
    {"note": "mean |f - (f-1)| (0-255); near-black = max channel < 16 (whole frame and outer %d %% band); hue: mean "
             "signed hue of non-black pixels; runs: >= %d frames under %.1f while the camera moves; spikes: > 12 and "
             "> 1.8x both neighbours; v02 = v02 render 2 (as delivered)" % (EDGE * 100, RUN, LOW),
     **res}, indent=1))

# plot: change per frame, v01 grey, v02 brown, v03 orange
Wp, Hp, pad = 1440, 360, 40
img = Image.new("RGB", (Wp, Hp), (18, 18, 18))
dr = ImageDraw.Draw(img)
ymax = 30.0
X = lambda f: pad + (f - 1) / 359 * (Wp - 2 * pad)  # noqa: E731
Y = lambda v: Hp - pad - min(v, ymax) / ymax * (Hp - 2 * pad)  # noqa: E731
for v in (0, 5, 10, 20, 30):
    dr.line([(pad, Y(v)), (Wp - pad, Y(v))], fill=(50, 50, 50))
    dr.text((4, Y(v) - 6), str(v), fill=(150, 150, 150))
for f in range(0, 361, 24):
    dr.line([(X(max(f, 1)), Hp - pad), (X(max(f, 1)), Hp - pad + 5)], fill=(150, 150, 150))
    dr.text((X(max(f, 1)) - 8, Hp - pad + 8), f"{f // 24}s", fill=(150, 150, 150))
dr.line([(pad, Y(LOW)), (Wp - pad, Y(LOW))], fill=(90, 90, 160))
for k, col in (("v02", (150, 150, 150)), ("v03", (130, 80, 45)), ("v04r1", (120, 120, 200)), ("v04", (254, 143, 64))):
    pts = [(X(int(f)), Y(v)) for f, v in res[k]["change"].items()]
    dr.line(pts, fill=col, width=2)
dr.text((pad, 8), "mean frame change (0-255): v02 grey, v03 brown, v04 render 1 lilac, v04 render 2 orange; blue line = 1.5 "
        "(low-change threshold)", fill=(220, 220, 220))
img.save(HERE / "qc" / "frame_change.png")
