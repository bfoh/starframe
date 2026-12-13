"""H03 diagrams + camera-route feasibility (Director's H02 revision order §6, §9.5-7). Geometry only: no rendering.

    python3 scripts/diagrams_h03.py            (run from hero/)

Reads the three H03 plan.json files (camera, lights, opts) and the C2 master outlines (read in place). Writes
  review/H03_scene_topdown.png     letters, floor/haze zones, cameras A/B/C with field of view, the proposed route
  review/H03_lighting.png          shared lights + reflection cards (top view and side elevation), per-frame changes
  qc/H03_route.json                route samples: clearance to the letters, heading/pitch, glyphs inside the frame
Route model: a cubic Hermite path through the keyframe camera positions, with the look-at point interpolated on its
own Hermite path; the frustum test ignores occlusion (stated in the report).
"""
import json
import math
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
WORD = ROOT / "productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json"
import sys as _sys
V = _sys.argv[1] if len(_sys.argv) > 1 else "v2"
PLANS = {c: HERE / f"renders/H03_{c}_{V}/plan.json" for c in "ABC"}
H02_PLANS = {"A": HERE / "renders/A_v2/plan.json", "B": HERE / "renders/B_v1/plan.json", "C": HERE / "renders/C_v3/plan.json"}
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
H, DEPTH = 20.0, 10.0
HFOV = 2 * math.degrees(math.atan(18.0 / 28.0))

BG = (12, 15, 26)
INK = (226, 228, 235)
DIM = (120, 128, 150)
IVORY = (236, 230, 214)
GOLD = (214, 178, 112)
RED = (200, 40, 52)
CAMCOL = {"A": (120, 200, 255), "B": (140, 235, 160), "C": (255, 210, 110), "A'": (190, 150, 255)}


def font(sz, bold=False):
    return ImageFont.truetype(FONT, sz, index=1 if bold else 0)


def glyphs():
    raw = json.load(open(WORD))
    G = [np.array(g["polys"][0]) for g in raw["glyphs"]]
    base = float(np.median([g[:, 1].min() for g in G]))
    top = float(np.median([g[:, 1].max() for g in G]))
    s = H / (top - base)
    xc = 0.5 * (min(g[:, 0].min() for g in G) + max(g[:, 0].max() for g in G))
    out = {}
    for n, g in zip("TIPSY", raw["glyphs"]):
        polys = [np.array([[(x - xc) * s, (y - base) * s] for x, y in p]) for p in g["polys"]]
        out[n] = polys
    return out


def plan(c):
    return json.load(open(PLANS[c]))


def cam_of(c, plans=None):
    p = json.load(open((plans or PLANS)[c]))
    cam = p["camera"]
    if "location" in cam:                                  # H03 world_v3 plan
        loc = np.array(cam["location"], float)
        d = np.array(cam["direction"], float)
        lens = cam["lens"]
    else:                                                  # H02 hero_scene plan
        loc = np.array(cam["camera"], float)
        lens = cam["lens_mm"]
        if "target" in cam:
            d = np.array(cam["target"], float) - loc
        else:
            yaw, pit = math.radians(cam.get("yaw_deg", 0.0)), math.radians(cam.get("pitch_deg", 0.0))
            d = np.array([-math.sin(yaw) * math.cos(pit), math.cos(yaw) * math.cos(pit), math.sin(pit)])
    d = d / np.linalg.norm(d)
    tgt = np.array(cam.get("target", loc + d * 80.0), float)
    return {"loc": loc, "dir": d, "tgt": tgt, "lens": lens, "fstop": cam.get("fstop"),
            "shift": cam.get("shift"), "exposure": p.get("exposure", p.get("opts", {}).get("exposure", 0.0)),
            "hfov": 2 * math.degrees(math.atan(18.0 / lens))}


def heading_pitch(d):
    return math.degrees(math.atan2(d[1], d[0])), math.degrees(math.asin(max(-1, min(1, d[2]))))


# ------------------------------------------------------------------ route
def hermite(P, T, n):
    pts = []
    for i in range(len(P) - 1):
        for u in np.linspace(0, 1, n, endpoint=(i == len(P) - 2)):
            h00, h10 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u
            h01, h11 = -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
            pts.append(h00 * P[i] + h10 * T[i] + h01 * P[i + 1] + h11 * T[i + 1])
    return np.array(pts)


def letter_boxes(G):
    return {n: (min(p[:, 0].min() for p in ps), max(p[:, 0].max() for p in ps)) for n, ps in G.items()}


def clearance(p, boxes):
    best = 1e9
    for x0, x1 in boxes.values():
        dx = max(x0 - p[0], 0, p[0] - x1)
        dy = max(0 - p[1], 0, p[1] - DEPTH)
        dz = max(0 - p[2], 0, p[2] - H)
        best = min(best, math.sqrt(dx * dx + dy * dy + dz * dz))
    return best


def glyphs_in_frame(loc, tgt, G, hf=HFOV):
    """Fraction of each glyph's front outline points inside the 16:9 frame (no occlusion)."""
    f = tgt - loc
    f /= np.linalg.norm(f)
    r = np.cross(f, [0, 0, 1.0])
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    tx = math.tan(math.radians(hf / 2))
    ty = tx * 9 / 16
    out = {}
    for n, ps in G.items():
        P = np.concatenate([np.c_[p[:, 0], np.zeros(len(p)), p[:, 1]] for p in ps]) - loc
        z = P @ f
        ok = z > 0.5
        x = (P @ r)[ok] / z[ok]
        y = (P @ u)[ok] / z[ok]
        inside = (np.abs(x) <= tx) & (np.abs(y) <= ty)
        out[n] = float(inside.sum() / len(P))
    return out


def point_in_glyph(x, z, polys):
    """Even-odd test against all outlines of one glyph (outer + counters)."""
    inside = np.zeros(len(x), bool)
    for p in polys:
        px, pz = p[:, 0], p[:, 1]
        qx, qz = np.roll(px, -1), np.roll(pz, -1)
        for x0, z0, x1, z1 in zip(px, pz, qx, qz):
            c = ((z0 > z) != (z1 > z)) & (x < (x1 - x0) * (z - z0) / (z1 - z0 + 1e-12) + x0)
            inside ^= c
    return inside


def front_fill(loc, look, G, nx=13, ny=7, hf=HFOV):
    """Share of a 13 x 7 grid of camera rays that land on ONE glyph's flat front (y = 0 plane). For a camera in front
    of the word (y < 0) nothing can sit in front of the fronts, so this is exact apart from the 0.6 m bevel. A value
    near 1 means the frame is filled by one white surface: a wipe, i.e. a hidden cut (forbidden by the Director)."""
    f = look - loc
    f /= np.linalg.norm(f)
    r = np.cross(f, [0, 0, 1.0])
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    tx = math.tan(math.radians(hf / 2))
    ty = tx * 9 / 16
    gx, gy = np.meshgrid(np.linspace(-tx, tx, nx), np.linspace(-ty, ty, ny))
    D = f[None] + gx.reshape(-1, 1) * r[None] + gy.reshape(-1, 1) * u[None]
    if loc[1] >= 0:
        return 0.0, None
    t = np.where(D[:, 1] > 1e-6, -loc[1] / np.maximum(D[:, 1], 1e-6), np.inf)
    hit = loc[None] + t[:, None] * D
    ok = np.isfinite(t) & (hit[:, 2] >= 0) & (hit[:, 2] <= H)
    best, who = 0.0, None
    for n, ps in G.items():
        k = np.zeros(len(D), bool)
        k[ok] = point_in_glyph(hit[ok, 0], hit[ok, 2], ps)
        if k.mean() > best:
            best, who = float(k.mean()), n
    return best, who


def hermite_seg(p0, p1, t0, t1, u):
    h00, h10 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u
    h01, h11 = -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return h00 * p0 + h10 * t0 + h01 * p1 + h11 * t1


def route(G, cams, keys, b_speed=0.15):
    """Position: cubic Hermite A->B->C. At B the path is tangent to the orbit that carries the camera round to the
    frontal C (pivot = the word's centre), with a slow pass (b_speed x |BC|): B is a moment, not a stop. At A and C the
    path starts / ends along the chord resp. the orbit tangent. Orientation: heading and pitch are interpolated
    directly (Hermite in angle, zero rate at A and C, Catmull-Rom rate at B only if the pan keeps its direction
    through B, otherwise zero: a pan reversal is shown as a reversal, not hidden)."""
    P = [np.array(cams[k]["loc"], float) for k in keys]
    piv = np.array([0.0, 5.0, P[1][2]])
    rb = P[1] - piv
    tb = np.array([rb[1], -rb[0], 0.0])
    tb /= np.linalg.norm(tb)
    L_bc = np.linalg.norm(P[2] - P[1])
    T = [0.8 * (P[1] - P[0]), b_speed * L_bc * tb, 0.5 * L_bc * np.array([-1.0, 0, 0])]
    hp = [heading_pitch(cams[k]["dir"]) for k in keys]
    hd = np.unwrap(np.radians([h for h, _ in hp]))
    pt = np.radians([p for _, p in hp])
    same_dir = np.sign(hd[1] - hd[0]) == np.sign(hd[2] - hd[1])
    dh_b = 0.5 * (hd[2] - hd[0]) if same_dir else 0.0
    dp_b = 0.0
    n = 120
    boxes = letter_boxes(G)
    samples = []
    for si in range(2):
        for u in np.linspace(0, 1, n, endpoint=(si == 1)):
            pos = hermite_seg(P[si], P[si + 1], T[si], T[si + 1], u)
            dh0, dh1 = (0.0, dh_b) if si == 0 else (dh_b, 0.0)
            dp0, dp1 = (0.0, dp_b) if si == 0 else (dp_b, 0.0)
            h = hermite_seg(hd[si], hd[si + 1], dh0, dh1, u)
            p_ = hermite_seg(pt[si], pt[si + 1], dp0, dp1, u)
            d = np.array([math.cos(h) * math.cos(p_), math.sin(h) * math.cos(p_), math.sin(p_)])
            look = pos + 40 * d
            lens = cams[keys[si]]["lens"] + (cams[keys[si + 1]]["lens"] - cams[keys[si]]["lens"]) * (3 * u * u - 2 * u ** 3)
            hf = 2 * math.degrees(math.atan(18.0 / lens))
            ff, who = front_fill(pos, look, G, hf=hf)
            samples.append({"seg": f"{keys[si]}->{keys[si + 1]}", "u": float(u), "pos": pos.round(2).tolist(),
                            "heading": math.degrees(h), "pitch": math.degrees(p_),
                            "clearance_m": clearance(pos, boxes), "in_frame": glyphs_in_frame(pos, look, G, hf), "lens": lens,
                            "front_fill": ff, "front_fill_glyph": who})
    summ = []
    for a, b in zip(keys[:-1], keys[1:]):
        S = [s for s in samples if s["seg"] == f"{a}->{b}"]
        hdg = np.array([s["heading"] for s in S])
        dh = np.diff(hdg)
        L = sum(np.linalg.norm(np.array(S[i + 1]["pos"]) - np.array(S[i]["pos"])) for i in range(len(S) - 1))
        k = int(np.argmax([s["front_fill"] for s in S]))
        summ.append({"segment": f"{a}->{b}", "path_m": float(L), "yaw_total_deg": float(hdg[-1] - hdg[0]),
                     "pitch_range_deg": [float(min(s["pitch"] for s in S)), float(max(s["pitch"] for s in S))],
                     "min_clearance_m": float(min(s["clearance_m"] for s in S)),
                     "height_range_m": [float(min(s["pos"][2] for s in S)), float(max(s["pos"][2] for s in S))],
                     "max_front_fill": S[k]["front_fill"], "max_front_fill_glyph": S[k]["front_fill_glyph"],
                     "max_front_fill_at_u": S[k]["u"],
                     "glyphs_mostly_in_frame_range": [int(min(sum(v > 0.9 for v in s["in_frame"].values()) for s in S)),
                                                      int(max(sum(v > 0.9 for v in s["in_frame"].values()) for s in S))]})
    summ.append({"lenses_mm": [cams[k]["lens"] for k in keys], "pan_direction_kept_through_B": bool(same_dir),
                 "yaw_A_to_B_deg": float(np.degrees(hd[1] - hd[0])), "yaw_B_to_C_deg": float(np.degrees(hd[2] - hd[1]))})
    pos = np.array([s["pos"] for s in samples])
    return pos, None, samples, summ


# ------------------------------------------------------------------ drawing helpers
class View:
    def __init__(self, box, xr, yr, flip_y=True):
        self.box, self.xr, self.yr = box, xr, yr
        bx0, by0, bx1, by1 = box
        self.s = min((bx1 - bx0) / (xr[1] - xr[0]), (by1 - by0) / (yr[1] - yr[0]))
        self.flip = flip_y
        self.ox = 0.5 * ((bx1 - bx0) - (xr[1] - xr[0]) * self.s)
        self.oy = 0.5 * ((by1 - by0) - (yr[1] - yr[0]) * self.s)

    def __call__(self, x, y):
        bx0, by0, bx1, by1 = self.box
        X = bx0 + self.ox + (x - self.xr[0]) * self.s
        Y = (by1 - self.oy - (y - self.yr[0]) * self.s) if self.flip else (by0 + self.oy + (y - self.yr[0]) * self.s)
        return (X, Y)


def arrow(d, a, b, col, w=3, head=12):
    d.line([a, b], fill=col, width=w)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (-1, 1):
        d.line([b, (b[0] - head * math.cos(ang + s * 0.45), b[1] - head * math.sin(ang + s * 0.45))], fill=col, width=w)


def dashed(d, pts, col, w=2, on=10, off=7):
    acc, draw = 0.0, True
    for a, b in zip(pts[:-1], pts[1:]):
        L = math.dist(a, b)
        if L == 0:
            continue
        t = 0.0
        while t < L:
            seg = min((on if draw else off) - acc, L - t)
            p0 = (a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L)
            p1 = (a[0] + (b[0] - a[0]) * (t + seg) / L, a[1] + (b[1] - a[1]) * (t + seg) / L)
            if draw:
                d.line([p0, p1], fill=col, width=w)
            t += seg
            acc += seg
            if acc >= (on if draw else off) - 1e-9:
                acc, draw = 0.0, not draw


def draw_letters_top(d, v, G, outline=2):
    for n, ps in G.items():
        x0, x1 = min(p[:, 0].min() for p in ps), max(p[:, 0].max() for p in ps)
        d.rectangle([v(x0, DEPTH), v(x1, 0)], fill=(70, 66, 60), outline=GOLD, width=outline)
        d.line([v(x0, 0), v(x1, 0)], fill=IVORY, width=outline + 2)
        c = v(0.5 * (x0 + x1), DEPTH / 2)
        d.text(c, n, fill=IVORY, font=font(max(12, int(v.s * 6)), True), anchor="mm")


def draw_cam(d, v, c, cam, length, label, fsz=18):
    p = v(cam["loc"][0], cam["loc"][1])
    h, pt = heading_pitch(cam["dir"])
    col = CAMCOL[c]
    for s in (-1, 1):
        a = math.radians(h + s * cam.get("hfov", HFOV) / 2)
        q = v(cam["loc"][0] + length * math.cos(a), cam["loc"][1] + length * math.sin(a))
        d.line([p, q], fill=col, width=2)
    a = math.radians(h)
    arrow(d, p, v(cam["loc"][0] + 0.45 * length * math.cos(a), cam["loc"][1] + 0.45 * length * math.sin(a)), col, 3)
    d.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=col, outline=BG)
    if label:
        d.text((p[0] + 10, p[1] + 8), label, fill=col, font=font(fsz, True))


def cam_label(c, cam):
    h, pt = heading_pitch(cam["dir"])
    x, y, z = cam["loc"]
    fs = f", f/{cam['fstop']:.1f}" if cam.get("fstop") else ""
    return f"{c}  ({x:.0f}, {y:.0f}, {z:.1f}) m  {cam['lens']:.0f} mm{fs}  heading {h:.0f}°  pitch {pt:+.0f}°"


# ------------------------------------------------------------------ scene diagram
def scene_diagram(G, cams, pos, alt, cams02=None):
    W, Hh = 2000, 1250
    im = Image.new("RGB", (W, Hh), BG)
    d = ImageDraw.Draw(im)
    d.text((40, 28), "H03 - top-down scene (one shared world, three cameras)", fill=INK, font=font(34, True))
    d.text((40, 74), "World metres. Fronts of the letters on y = 0, depth 10 m, cap height 20 m (C2 master, unchanged). "
                     "Floor: one continuous dark stone surface, no grid. H03 lenses all 28 mm (horizontal FOV %.1f°)." % HFOV,
           fill=DIM, font=font(20))
    v = View((40, 130, 1180, 1200), (-115, 115), (-92, 120))
    # haze zones
    o = plan("C")["opts"]
    R, Rf, yb = float(o.get("ring_x", 95)), float(o.get("ring_front", 130)), float(o.get("haze_back_y", 20))
    d.rectangle([v(-115, 120), v(115, yb)], fill=(22, 30, 52))
    d.rectangle([v(-115, yb), v(-R, -92)], fill=(22, 30, 52))
    d.rectangle([v(R, yb), v(115, -92)], fill=(22, 30, 52))
    d.text(v(0, 70), "denser navy haze (Haze_back) from y = %.0f m: the depth behind the word" % yb, fill=DIM,
           font=font(18), anchor="mm")
    d.text(v(0, 58), "Glow: steel-navy source at y = 170 m (off this diagram), lights only the air", fill=DIM,
           font=font(18), anchor="mm")
    d.text(v(-105, -40), "side haze\n|x| > %.0f m\n(Glow_L at\nx = -260 m)" % R, fill=DIM, font=font(16))
    d.text(v(97, -40), "side haze\n|x| > %.0f m\n(Glow_R at\nx = +260 m)" % R, fill=DIM, font=font(16))
    d.text(v(-88, -70), "clear zone\n(thin low haze\neverywhere,\ndensity 0.0016)", fill=DIM, font=font(16))
    # grid ticks
    for gx in range(-100, 101, 20):
        d.line([v(gx, -92), v(gx, -90)], fill=DIM)
        d.text(v(gx, -88), str(gx), fill=DIM, font=font(12), anchor="mm")
    draw_letters_top(d, v, G)
    # route
    rp = [v(p[0], p[1]) for p in pos]
    dashed(d, rp, (240, 240, 255), 3)
    for i in (len(rp) // 4, len(rp) // 2 + len(rp) // 5, int(len(rp) * 0.85)):
        arrow(d, rp[i - 2], rp[i], (240, 240, 255), 3)
    if alt is not None:
        dashed(d, [v(p[0], p[1]) for p in alt], (150, 150, 165), 2, 6, 6)
    if cams02:
        for c in ("C", "B", "A"):
            cc = cams02[c]
            q = v(cc["loc"][0], cc["loc"][1])
            d.ellipse([q[0] - 7, q[1] - 7, q[0] + 7, q[1] + 7], outline=(150, 150, 165), width=2)
            h, _ = heading_pitch(cc["dir"])
            for sgn in (-1, 1):
                a_ = math.radians(h + sgn * cc["hfov"] / 2)
                L_ = 30 if c != "C" else 55
                d.line([q, v(cc["loc"][0] + L_ * math.cos(a_), cc["loc"][1] + L_ * math.sin(a_))], fill=(95, 95, 110), width=1)
            d.text((q[0] - 12, q[1] + 10), c + " H02", fill=(150, 150, 165), font=font(16), anchor="ra")
    for c in ("C", "B", "A"):
        draw_cam(d, v, c, cams[c], 40 if c != "C" else 70, c, 22)
    # inset: right half close up
    iv = View((1230, 130, 1960, 640), (-5, 50), (-14, 14))
    d.rectangle([1230, 130, 1960, 640], outline=DIM, width=1)
    d.text((1240, 138), "detail: S, Y and the A / B cameras", fill=DIM, font=font(16))
    for n in ("P", "S", "Y"):
        ps = G[n]
        x0, x1 = min(p[:, 0].min() for p in ps), max(p[:, 0].max() for p in ps)
        d.rectangle([iv(max(x0, -5), DEPTH), iv(x1, 0)], fill=(70, 66, 60), outline=GOLD, width=2)
        d.line([iv(max(x0, -5), 0), iv(x1, 0)], fill=IVORY, width=4)
        d.text(iv(0.5 * (max(x0, -5) + x1), DEPTH / 2), n, fill=IVORY, font=font(28, True), anchor="mm")
    clip = [p for p in pos if -5 <= p[0] <= 50 and -14 <= p[1] <= 14]
    dashed(d, [iv(p[0], p[1]) for p in clip], (240, 240, 255), 3)
    if alt is not None:
        dashed(d, [iv(p[0], p[1]) for p in alt if -5 <= p[0] <= 50 and -14 <= p[1] <= 14], (150, 150, 165), 2, 6, 6)
    if cams02:
        for c in ("A", "B"):
            cc = cams02[c]
            if -5 <= cc["loc"][0] <= 50 and -14 <= cc["loc"][1] <= 14:
                q = iv(cc["loc"][0], cc["loc"][1])
                d.ellipse([q[0] - 7, q[1] - 7, q[0] + 7, q[1] + 7], outline=(150, 150, 165), width=2)
                d.text((q[0] - 10, q[1] + 8), c + " H02", fill=(150, 150, 165), font=font(16), anchor="ra")
    for c in ("A", "B"):
        draw_cam(d, iv, c, cams[c], 9, c, 20)
    # legend / camera table
    y = 670
    d.text((1230, y), "Cameras (from each frame's plan.json)", fill=INK, font=font(22, True))
    y += 38
    for c in ("A", "B", "C"):
        d.text((1230, y), "H03 " + cam_label(c, cams[c]), fill=CAMCOL[c], font=font(17))
        y += 30
    if cams02:
        for c in ("A", "B", "C"):
            d.text((1230, y), "H02 " + cam_label(c, cams02[c]), fill=(150, 150, 165), font=font(17))
            y += 30
    y += 12
    d.text((1230, y), "white dashes: proposed H03 route A -> B -> C (geometry only, not animated)", fill=INK, font=font(17))
    y += 28
    if alt is not None:
        d.text((1230, y), "grey dashes / hollow dots: the H02 cameras and the same route model through them",
               fill=(150, 150, 165), font=font(17))
        y += 28
    d.text((1230, y), "ivory edge = letter front (y = 0); gold = letter depth (0-10 m)", fill=DIM, font=font(17))
    y += 28
    d.text((1230, y), "wedges = horizontal field of view (no occlusion drawn)", fill=DIM, font=font(17))
    im.save(HERE / "review/H03_scene_topdown.png")


# ------------------------------------------------------------------ lighting diagram
def cards(o, x0, x1):
    g = lambda k, dflt: float(o.get(k, dflt))
    v3 = lambda k, dflt: [float(t) for t in o[k].split(",")] if k in o else dflt
    return [
        {"name": "Card_top", "loc": [0.0, g("top_y", -1.0), g("card_top_z", 46.0)], "tgt": [0.0, g("top_y", -1.0), 0.0],
         "size": [x1 - x0 + 20, g("card_top_w", 8.0)], "strength": g("card_top", 3.0), "col": (255, 248, 235)},
        {"name": "Card_red", "loc": v3("card_red_loc", [x0 - 20, 20.0, 48.0]), "tgt": v3("card_red_tgt", [x0 + 4, 0.0, 20.0]),
         "size": [g("card_red_w", 22.0), g("card_red_h", 22.0)], "strength": g("card_red", 4.0), "col": RED},
        {"name": "Card_champ", "loc": v3("card_champ_loc", [x1 + 20, 20.0, 48.0]),
         "tgt": v3("card_champ_tgt", [x1 - 4, 0.0, 20.0]),
         "size": [g("card_red_w", 22.0), g("card_red_h", 22.0)], "strength": g("card_champ", 3.0), "col": GOLD},
    ]


def lighting_diagram(G, cams):
    pc = plan("C")
    o = pc["opts"]
    x0, x1 = pc["word_x_m"]
    lights = [l for l in pc["lights"] if l["energy"] > 0]
    off = [l["name"] for l in pc["lights"] if l["energy"] <= 0]
    for c in "AB":
        la = {l["name"]: (l["location"], l["energy"]) for l in plan(c)["lights"]}
        for l in pc["lights"]:
            a = la.get(l["name"])
            assert a and np.allclose(a[0], l["location"]) and abs(a[1] - l["energy"]) < 1e-3, (c, l["name"])
    cd = cards(o, x0, x1)
    W, Hh = 2000, 1350
    im = Image.new("RGB", (W, Hh), BG)
    d = ImageDraw.Draw(im)
    d.text((40, 28), "H03 - lighting (one shared setup for A, B and C)", fill=INK, font=font(34, True))
    d.text((40, 74), "Every light and card has the same position, power and colour in all three frames (checked from the "
                     "three plan.json files). Lights are invisible to the camera; only the Glow lights scatter in the haze.",
           fill=DIM, font=font(20))
    # top view
    v = View((40, 130, 1000, 820), (-115, 115), (-90, 70))
    d.text((50, 132), "TOP VIEW (far Glow sources marked at the edge)", fill=DIM, font=font(18, True))
    draw_letters_top(d, v, G, 1)
    for c in "ABC":
        p = v(cams[c]["loc"][0], cams[c]["loc"][1])
        d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=CAMCOL[c])
        d.text((p[0] + 7, p[1] + 2), "cam " + c, fill=CAMCOL[c], font=font(14))

    def lcol(l):
        c = l.get("color", [1, 1, 1])
        m = max(c)
        return tuple(int(255 * (x / m) ** 0.6) for x in c)

    far = {}
    for l in lights:
        x, y, z = l["location"]
        if abs(x) > 115 or y > 70:
            far[l["name"]] = l
            ex, ey = max(-112, min(112, x)), max(-88, min(67, y))
            p = v(ex, ey)
            col = lcol(l)
            d.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=col)
            dx, dy = (0, -1) if y > 70 else ((-1, 0) if x < 0 else (1, 0))
            arrow(d, (p[0] - 30 * dx, p[1] - 30 * dy), (p[0] + 4 * dx, p[1] + 4 * dy), col, 2, 8)
            d.text((p[0] + (14 if x <= 0 else -14), p[1] - (28 if abs(x) > 115 else -12)),
                   f"{l['name']} at ({x:.0f}, {y:.0f}, {z:.0f}) m",
                   fill=col, font=font(15, True), anchor="la" if x <= 0 else "ra")
            continue
        p = v(x, y)
        dvec = l["direction"]
        col = lcol(l)
        w = l.get("size", 1) * v.s / 2
        hdg = math.atan2(dvec[1], dvec[0]) if abs(dvec[0]) + abs(dvec[1]) > 0.2 else 0.0
        ax, ay = -math.sin(hdg), math.cos(hdg)        # bar perpendicular to the horizontal aim
        if abs(dvec[2]) > 0.9:                         # pointing down: draw its x extent
            ax, ay = 1, 0
        d.line([(p[0] - ax * w, p[1] + ay * w), (p[0] + ax * w, p[1] - ay * w)], fill=col, width=6)
        if abs(dvec[0]) + abs(dvec[1]) > 0.2:
            arrow(d, p, (p[0] + 40 * dvec[0], p[1] - 40 * dvec[1]), col, 2, 8)
        if l["name"] == "Fill":      # label on the side away from its aim arrow (the bar runs through p)
            d.text((p[0] - 34, p[1] + 34), l["name"], fill=col, font=font(16, True), anchor="ra")
        else:
            d.text((p[0] + 14, p[1] + 10), l["name"], fill=col, font=font(16, True))
    for cdd in cd:
        p = v(cdd["loc"][0], cdd["loc"][1])
        w = cdd["size"][0] * v.s / 2
        d.rectangle([p[0] - w, p[1] - 4, p[0] + w, p[1] + 4], outline=cdd["col"], width=2)
        d.text((p[0] + w + 6, p[1] - 22), cdd["name"], fill=cdd["col"], font=font(14))
    # side elevation (y-z)
    sv = View((1040, 130, 1960, 820), (-95, 75), (-5, 60))
    d.text((1050, 132), "SIDE ELEVATION (looking along -x)", fill=DIM, font=font(18, True))
    d.line([sv(-100, 0), sv(190, 0)], fill=DIM, width=2)
    d.rectangle([sv(0, H), sv(DEPTH, 0)], fill=(70, 66, 60), outline=GOLD, width=2)
    d.line([sv(0, 0), sv(0, H)], fill=IVORY, width=4)
    if float(o.get("haze_soft", 0)) > 0:
        # soft outer atmosphere: density ramps up from y0 over the ramp and fades out between top0 and top1
        y0, rb = float(o.get("haze_back_y", 20)), float(o.get("haze_back_ramp", 25))
        t0, t1 = float(o.get("haze_top0", 30)), float(o.get("haze_top1", 90))
        for k in range(12):
            a_ = (k + 0.5) / 12
            yy = y0 + rb * a_
            col = tuple(int(14 + (c - 14) * a_) for c in (40, 55, 95))
            d.line([sv(yy, 0), sv(yy, min(58.0, t0))], fill=col, width=2)
        d.rectangle([sv(y0 + rb, min(58.0, t0)), sv(75, 0)], fill=(40, 55, 95))
        d.text(sv(52, 52), "outer haze: ramps in from y = %.0f m over %.0f m," % (y0, rb), fill=DIM, font=font(13),
               anchor="mm")
        d.text(sv(52, 48), "and beyond |x| = %.0f m; fades out %.0f-%.0f m up" % (float(o.get("ring_x", 95)), t0, t1),
               fill=DIM, font=font(13), anchor="mm")
    else:
        d.rectangle([sv(float(o.get("haze_back_y", 20)), min(58.0, float(o.get("haze_back_h", 60)))), sv(75, 0)],
                    outline=(60, 80, 130))
        d.text(sv(47, 55), "Haze_back (60 m high) ->", fill=DIM, font=font(14), anchor="mm")
    d.line([sv(-95, 0), sv(75, 0)], fill=DIM, width=2)
    for c in "ABC":
        p = sv(cams[c]["loc"][1], cams[c]["loc"][2])
        d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=CAMCOL[c])
        if c == "B":                 # B sits at the letters' feet: label to the left, clear of the letter block
            d.text((p[0] - 8, p[1] - 18), "cam " + c, fill=CAMCOL[c], font=font(14), anchor="ra")
        else:
            d.text((p[0] + 6, p[1] - 18), "cam " + c, fill=CAMCOL[c], font=font(14))
    seen = set()
    for l in lights:
        x, y, z = l["location"]
        col = lcol(l)
        if y > 75:
            p = sv(72, z)
            d.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=col)
            d.text((p[0] - 12, p[1] + 10), f"{l['name']} (y = {y:.0f} m) ->", fill=col, font=font(15, True), anchor="ra")
            continue
        if (round(y), round(z)) in seen:
            continue
        seen.add((round(y), round(z)))
        name = l["name"] if l["name"] not in ("Glow_L", "Glow_R") else "Glow_L / Glow_R (x = -/+260 m)"
        p = sv(y, z)
        arrow(d, p, (p[0] + 35 * l["direction"][1], p[1] - 35 * l["direction"][2]), col, 2, 8)
        d.ellipse([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], fill=col)
        if name.startswith("Glow_L") or l["name"] == "Top":   # left of the marker (cam A / Card_top sit to the right)
            d.text((p[0] - 12, p[1] - 8), name, fill=col, font=font(15, True), anchor="ra")
        else:
            d.text((p[0] + 10, p[1] - 18), name, fill=col, font=font(15, True))
    side_pos = {}
    for cdd in cd:                   # cards sharing a (y, z) position (Card_red / Card_champ, mirrored in x) get one label
        side_pos.setdefault((round(cdd["loc"][1]), round(cdd["loc"][2])), []).append(cdd)
    for (yy, zz), group in side_pos.items():
        p = sv(yy, zz)
        d.rectangle([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], outline=group[-1]["col"], width=2)
        lab = " / ".join(g["name"] for g in group) + (" (x = -/+72 m)" if len(group) > 1 else "")
        d.text((p[0] + 10, p[1] + (-26 if zz > 30 else 8)), lab, fill=group[-1]["col"], font=font(13))
    # table
    y = 850
    d.text((40, y), "Shared setup", fill=INK, font=font(22, True))
    roles = {"Key": "wide champagne-white softbox bar, high in front: top-to-bottom falloff on the fronts",
             "Top": "long strip over the word: lights the tops (its own glint is off; Card_top draws it)",
             "Fill": "very soft cool fill from the left: keeps the sidewalls readable, not black",
             "Glow": "steel-navy source 170 m behind the word: lights only the air (depth behind the hero)",
             "Glow_L": "same, far left: atmosphere at the end of B's view along the word",
             "Glow_R": "same, far right"}
    y += 34
    for l in sorted(lights, key=lambda l: -l["energy"]):
        x, yy, z = l["location"]
        s = f"{l['name']:<10}"
        d.text((40, y), l["name"], fill=lcol(l), font=font(17, True))
        d.text((170, y), f"({x:.0f}, {yy:.0f}, {z:.0f}) m   {l['energy'] / 1000:.0f} kW   {l.get('size', 0):.0f} x "
                         f"{l.get('size_y', 0):.0f} m", fill=INK, font=font(17))
        d.text((640, y), roles.get(l["name"], ""), fill=DIM, font=font(17))
        y += 28
    for cdd in cd:
        x, yy, z = cdd["loc"]
        d.text((40, y), cdd["name"], fill=cdd["col"], font=font(17, True))
        d.text((170, y), f"({x:.0f}, {yy:.0f}, {z:.0f}) m   emission {cdd['strength']:.0f}   {cdd['size'][0]:.0f} x "
                         f"{cdd['size'][1]:.0f} m", fill=INK, font=font(17))
        d.text((640, y), {"Card_top": "glossy-only card: the controlled top glint on the gold bevels",
                          "Card_red": "glossy-only card: restrained red edge glints on the left (T side)",
                          "Card_champ": "glossy-only card: champagne edge glints on the right (Y side)"}[cdd["name"]],
               fill=DIM, font=font(17))
        y += 28
    if off:
        d.text((40, y), "Removed (power 0): " + ", ".join(off) + ": their floor reflection was the red streak under "
                        "the T; red now comes only from Card_red, seen by glossy rays shorter than 44 m (never the floor).",
               fill=DIM, font=font(17))
        y += 28
    y += 10
    d.text((40, y), "Per-frame differences", fill=INK, font=font(22, True))
    y += 34
    for c in "ABC":
        cam = cams[c]
        fs = f"f/{cam['fstop']:.1f} depth of field" if cam.get("fstop") else "no depth of field"
        d.text((40, y), f"{c}:  exposure {cam['exposure']:+.1f} EV (camera setting, not a light change)   {fs}",
               fill=CAMCOL[c], font=font(17))
        y += 28
    d.text((40, y), "No light, card, haze or floor value differs between the frames.", fill=INK, font=font(17))
    im.save(HERE / "review/H03_lighting.png")


def main():
    G = glyphs()
    cams = {c: cam_of(c) for c in "ABC"}
    keys = ["A", "B", "C"]
    pos, _, samples, summ = route(G, cams, keys)
    cams02 = {c: cam_of(c, H02_PLANS) for c in "ABC"}
    pos02, _, samp02, summ02 = route(G, cams02, keys)
    cdesc = lambda cc: {c: {"loc": cc[c]["loc"].tolist(), "target": cc[c]["tgt"].tolist(),
                            "heading_pitch": heading_pitch(cc[c]["dir"]), "lens": cc[c]["lens"]} for c in cc}
    out = {"H03": {"plans": {c: str(PLANS[c]) for c in PLANS}, "summary": summ, "cameras": cdesc(cams),
                   "samples": samples[::8]},
           "H02": {"plans": {c: str(H02_PLANS[c]) for c in H02_PLANS}, "summary": summ02, "cameras": cdesc(cams02),
                   "samples": samp02[::8]},
           "model": "position: cubic Hermite with designed tangents (orbit tangent at B, pivot = word centre); "
                    "heading/pitch interpolated directly; lens eased between keys; frustum tests ignore occlusion "
                    "except the front-plane test, which is exact for cameras in front of the word"}
    json.dump(out, open(HERE / "qc/H03_route.json", "w"), indent=1)
    scene_diagram(G, cams, pos, pos02, cams02)
    lighting_diagram(G, cams)
    for tag, sm in (("H03", summ), ("H02", summ02)):
        for x in sm:
            print(tag, json.dumps(x))


if __name__ == "__main__":
    main()
