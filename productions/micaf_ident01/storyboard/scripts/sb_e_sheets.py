#!/usr/bin/env python3
"""Sheets for Direction E "First Light" (system python + numpy + Pillow), 4 Dec 2026.

    python3 sb_e_sheets.py   -> storyboard/STORYBOARD_E_1.png, _2.png, _PLAN.png, _OVERVIEW.png

Reads storyboard/panels_e/E01-E12.png (960x400), panels.json and field.json (written by sb_e_firstlight.py: panel
times, cameras, the locked share and heat per panel, every mirror's place and lock time). The top and side views are
drawn from the panels' real camera coordinates and the field's real mirrors; the heat strips use the scene's own
temperature stops; the hue chart compares the brand ramp with black-body colour (CIE 1931 2-degree observer, analytic
fit of Wyman, Sloan and Shirley 2013, sRGB D65). Every sheet stays under 1920x1080 (CLAUDE.md rule 3).
"""
import colorsys
import json
import math
import pathlib
import textwrap

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SB = pathlib.Path(__file__).resolve().parents[1]
PAN = SB / "panels_e"
LOGD = json.load(open(PAN / "panels.json"))
LOG = {p["id"]: p for p in LOGD["panels"]}
FIELD = json.load(open(PAN / "field.json"))
WD = LOGD["world"]
RW, RH = LOGD["res"]
FONT = "/System/Library/Fonts/Helvetica.ttc"
f_h1 = ImageFont.truetype(FONT, 30, index=1)
f_h2 = ImageFont.truetype(FONT, 17)
f_id = ImageFont.truetype(FONT, 15, index=1)
f_tx = ImageFont.truetype(FONT, 14)
f_sm = ImageFont.truetype(FONT, 12)
f_xs = ImageFont.truetype(FONT, 10)
BG, FG, DIM, ACC = (18, 18, 18), (235, 232, 226), (150, 146, 140), (254, 143, 64)
RED, GOLD, WHITE, BLUE = (230, 34, 38), (214, 170, 96), (255, 240, 220), (140, 205, 255)
SW, PAD, GAP = 1880, 32, 20
TOTAL = 18.0
NAME = "E · FIRST LIGHT"
SUB = ("Before dawn, a field of mirrors sleeps face-down around a black stele. The sun clears the ridge; the mirrors "
       "turn over in one wave and aim it at the stele's crown. Cut: from the M, every mirror holds the sun. Cut: the dark "
       "metal M heats until it glows in its own colours and its two cuts burn white; the camera pulls back and stops "
       "down; the world falls to black: MICAF STUDIOS.")
CUT_U = LOG.get("E11", LOGD["panels"][-1])["state"]["cuts"]["cut_u"]["lock_median"]
CUT_L = LOG.get("E11", LOGD["panels"][-1])["state"]["cuts"]["cut_l"]["lock_median"]
ACTS = [(0.0, 3.8, "I · BEFORE DAWN: the sleeping field, the first flash", (52, 38, 44)),
        (3.8, 8.0, "II · THE FIELD WAKES: the wave, the fan, a thousand suns", (120, 80, 34)),
        (8.0, 12.0, "III · THE HEAT: kindling, the gradient, the strike", (150, 52, 28)),
        (12.0, 17.0, "IV · MICAF STUDIOS: stop down, the M alone, the name", (96, 64, 40)),
        (17.0, 18.0, "exit", (44, 36, 32))]
EDIT_CUTS = [7.0, 8.0]                 # on beats of the kept 120 BPM soundtrack                 # shot 1 E01-E04 · shot 2 E05 (the M's point of view) · shot 3 E06-E12
SHOTS = [["E01", "E02", "E03", "E04"], ["E05"], ["E06", "E07", "E08", "E09"]]
MARKS = [(3.5, "first flash"), (CUT_U, "M cut 1"), (CUT_L, "M cut 2"), (13.2, "M alone"), (14.3, "name readable")]
ACT_OF = {"E01": "I", "E02": "I", "E03": "II", "E04": "II", "E05": "II", "E06": "III", "E07": "III", "E08": "III",
          "E09": "IV", "E10": "IV", "E11": "IV", "E12": "IV"}
MOVE = {
    "E01": "85 mm f/2.8 · low across rows of sleeping bronze backs, into the sunrise; a slow creep",
    "E02": "24 mm · the first mirror turns over and sweeps the sun across the lens (3.5 s, on the beat)",
    "E03": "24 mm · the camera turns with the first beam and rises (16 m) toward the stele",
    "E04": "24 mm · rising and drifting left: the fan of beams converges on the dark M",
    "E05": "CUT · 20 mm on the M's face, looking out (1.0 s): the far, locked rings blaze with suns",
    "E06": "CUT · 35 mm f/2.8, face on, close: dark metal in the light; it kindles red at the right edge",
    "E07": "50 mm · pulling back along the axis (sine ease): dark at the left, then red, orange at the right",
    "E08": "70 mm · pulling back: the M outshines the world; its two dark cuts flare white",
    "E09": "85 mm · the pull-back lands on the lock-up at 12.0 s and stops down 3.5 stops",
    "E10": "85 mm lock-up · exposure −10 stops: the world is black; the M shows the brand colours",
    "E11": "85 mm lock-up · no join: the name fades in, readable at 14.3 s",
    "E12": "85 mm lock-up · exit: the name leaves first, then the M cools from the left",
}
FOOT = (f"Storyboard stills, Blender 3.6.23 Cycles CPU, {RW}x{RH}, {LOGD['samples']} samples, Standard view; "
        f"{WD['n_mirrors']} mirrors aimed by the law of reflection; beams drawn in 2D from each mirror's exact ray "
        "(sb_e_beams.py), brightness designed; the M, cuts and type are the traced logo. Not look-dev, not approved.")


def frame_of(t):
    return round(t * 24) + 1


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def s2l(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def l2s(c):
    c = np.clip(c, 0, 1)
    return np.round(255 * np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)).astype(int)


STOPS = [(T, s2l(np.array(hexrgb(h), float))) for T, h in WD["heat_stops"]]


def heat_rgb(T):
    """The scene's colour ramp (linear interpolation in linear RGB, like Blender's ColorRamp), as sRGB."""
    if T <= STOPS[0][0]:
        return tuple(l2s(STOPS[0][1]))
    for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
        if T <= b:
            u = (T - a) / (b - a)
            return tuple(l2s(ca + (cb - ca) * u))
    return tuple(l2s(STOPS[-1][1]))


# ---- black body hue (same method as the 4 Dec measurement)
LAM = np.arange(380, 781, 1.0)


def _g(x, mu, s1, s2):
    return np.exp(-0.5 * ((x - mu) / np.where(x < mu, s1, s2)) ** 2)


XB = 1.056 * _g(LAM, 599.8, 37.9, 31.0) + 0.362 * _g(LAM, 442.0, 16.0, 26.7) - 0.065 * _g(LAM, 501.1, 20.4, 26.2)
YB = 0.821 * _g(LAM, 568.8, 46.9, 40.5) + 0.286 * _g(LAM, 530.9, 16.3, 31.1)
ZB = 1.217 * _g(LAM, 437.0, 11.8, 36.0) + 0.681 * _g(LAM, 459.0, 26.0, 13.8)
MX = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])


def bb_srgb(T):
    lm = LAM * 1e-9
    B = 1 / (lm ** 5 * (np.exp(1.4388e-2 / (lm * T)) - 1))
    xyz = np.array([np.sum(B * XB), np.sum(B * YB), np.sum(B * ZB)])
    rgb = np.clip(MX @ (xyz / xyz[1]), 0, None)
    return l2s(rgb / rgb.max())


def hue(rgb):
    h = colorsys.rgb_to_hsv(*(np.array(rgb) / 255.0))[0] * 360
    return h - 360 if h > 300 else h


def lerp(a, b, u):
    return tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3))


def timeline(d, x, y, w, here):
    d.text((x, y), "18.0 s · 432 frames @ 24 fps", font=f_id, fill=ACC)
    y += 24
    bh = 22
    for a, b, name, col in ACTS:
        xa, xb = x + w * a / TOTAL, x + w * b / TOTAL
        d.rectangle([xa, y, xb - 2, y + bh], fill=col)
        if d.textlength(name, font=f_sm) < xb - xa - 10:
            d.text((xa + 6, y + 4), name, font=f_sm, fill=FG)
    xa, xb = x + w * WD["T0"] / TOTAL, x + w * WD["T_END"] / TOTAL
    d.rectangle([xa, y + bh + 1, xb, y + bh + 4], fill=GOLD)
    for s in range(0, 19):
        xs = x + w * s / TOTAL
        d.line([(xs, y + bh), (xs, y + bh + 4)], fill=DIM)
        if s % 3 == 0 or s == 18:
            d.text((xs - 6, y + bh + 22), f"{s}s", font=f_sm, fill=DIM)
    for t in EDIT_CUTS:
        xs = x + w * t / TOTAL
        d.line([(xs, y), (xs, y + bh)], fill=(255, 70, 70), width=3)
        d.text((xs - 10, y + bh + 4), "CUT", font=f_xs, fill=(255, 110, 110))
    for t, lab in MARKS:
        xs = x + w * t / TOTAL
        d.line([(xs, y - 15), (xs, y + 1)], fill=WHITE, width=2)
        d.polygon([(xs - 4, y + 1), (xs + 4, y + 1), (xs, y + 6)], fill=WHITE)
        d.text((xs + 4, y - 17), lab, font=f_xs, fill=WHITE)
    for p in LOGD["panels"]:
        xs = x + w * p["t"] / TOTAL
        on = p["id"] in here
        d.polygon([(xs, y + bh + 6), (xs - 5, y + bh + 15), (xs + 5, y + bh + 15)], fill=ACC if on else DIM)
        d.text((xs - d.textlength(p["id"], font=f_sm) / 2, y + bh + 15), p["id"], font=f_sm, fill=ACC if on else DIM)
    return y + bh + 42


def detail_sheet(name, title, ids):
    cols = 3
    pw = (SW - 2 * PAD - (cols - 1) * GAP) // cols
    ph = round(pw * RH / RW)
    cap = 84
    rows = math.ceil(len(ids) / cols)
    h = PAD + 92 + rows * (ph + cap + GAP) + 160
    s = Image.new("RGB", (SW, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), title, font=f_h1, fill=FG)
    for i, line in enumerate(textwrap.wrap(SUB, 200)[:2]):
        d.text((PAD, PAD + 34 + i * 20), line, font=f_h2, fill=DIM)
    y0 = PAD + 92
    for k, pid in enumerate(ids):
        x, y = PAD + (k % cols) * (pw + GAP), y0 + (k // cols) * (ph + cap + GAP)
        s.paste(Image.open(PAN / f"{pid}.png").convert("RGB").resize((pw, ph), Image.LANCZOS), (x, y))
        d.rectangle([x - 1, y - 1, x + pw, y + ph], outline=(60, 60, 60))
        p = LOG[pid]
        head = f"{pid}   {p['t']:.1f} s   f{frame_of(p['t'])}"
        d.text((x, y + ph + 6), head, font=f_id, fill=ACC)
        d.text((x + d.textlength(head, font=f_id) + 14, y + ph + 7), f"Act {ACT_OF[pid]}", font=f_tx, fill=DIM)
        for i, line in enumerate(textwrap.wrap(p["beat"], 84)[:2]):
            d.text((x, y + ph + 26 + i * 17), line, font=f_tx, fill=FG)
        d.text((x, y + ph + 62), textwrap.shorten(MOVE[pid], 96), font=f_tx, fill=DIM)
    y = y0 + rows * (ph + cap + GAP) + 18
    y = timeline(d, PAD, y, SW - 2 * PAD, set(ids))
    d.text((PAD, y), f"Gold bar: the wave of mirrors ({WD['T0']:.1f}–{WD['T_END']:.1f} s). White ticks: the first "
                     "flash, the M's two cuts flaring, the M alone, the name fully readable (79 % of the film). Red: the two "
                     "edit cuts (shot 1, the reverse shot from the M, shot 3).", font=f_sm, fill=DIM)
    d.text((PAD, y + 18), FOOT, font=f_sm, fill=DIM)
    s = s.crop((0, 0, SW, y + 18 + 28))
    assert s.width < 1920 and s.height < 1080, s.size
    s.save(SB / name)
    print("wrote", SB / name, s.size)


def overview(name):
    cols = 6
    pw = (SW - 2 * PAD - (cols - 1) * 14) // cols
    ph = round(pw * RH / RW)
    ids = [p["id"] for p in LOGD["panels"]]
    rows = math.ceil(len(ids) / cols)
    h = PAD + 70 + rows * (ph + 30 + 14) + 160
    s = Image.new("RGB", (SW, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), f"{NAME} · all 12 beats", font=f_h1, fill=FG)
    y0 = PAD + 50
    for k, pid in enumerate(ids):
        x, y = PAD + (k % cols) * (pw + 14), y0 + (k // cols) * (ph + 30 + 14)
        s.paste(Image.open(PAN / f"{pid}.png").convert("RGB").resize((pw, ph), Image.LANCZOS), (x, y))
        d.rectangle([x - 1, y - 1, x + pw, y + ph], outline=(60, 60, 60))
        d.text((x, y + ph + 6), f"{pid}  {LOG[pid]['t']:.1f} s", font=f_id, fill=ACC)
    y = timeline(d, PAD, y0 + rows * (ph + 30 + 14) + 18, SW - 2 * PAD, set(ids))
    d.text((PAD, y), FOOT, font=f_sm, fill=DIM)
    s = s.crop((0, 0, SW, y + 30))
    assert s.width < 1920 and s.height < 1080, s.size
    s.save(SB / name)
    print("wrote", SB / name, s.size)


def catmull(pts, n=16):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in range(2)))
    out.append(pts[-1])
    return out


def lock_col(t):
    u = (t - WD["T0"] - WD["D_ROT"]) / (WD["T_END"] - WD["T0"] - WD["D_ROT"])
    u = min(1, max(0, u))
    return lerp((255, 214, 140), (120, 40, 24), u)


def top_view(d, x0, y0, size):
    xmin, xmax, ymin, ymax = -245.0, 245.0, -245.0, 30.0
    sc = size / (xmax - xmin)
    hpx = (ymax - ymin) * sc

    def P(x, y):
        return (x0 + (x - xmin) * sc, y0 + 60 + (ymax - y) * sc)

    d.rectangle([x0, y0, x0 + size, y0 + 60 + hpx + 10], fill=(12, 12, 12), outline=(50, 50, 50))
    for m in FIELD:
        qx, qy = P(m["x"], m["y"])
        col = WHITE if m["role"] != "face" else lock_col(m["lock"])
        d.rectangle([qx - 1, qy - 1, qx + 1, qy + 1], fill=col)
    sx0, sx1 = P(-WD["stele"][0] / 2, WD["FACE_Y"]), P(WD["stele"][0] / 2, WD["FACE_Y"] + WD["stele"][3])
    d.rectangle([sx0[0], sx1[1], sx1[0], sx0[1]], fill=(200, 200, 200))
    cams = [p for p in LOGD["panels"] if p["id"] in ("E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08", "E09")]
    for shot in SHOTS:
        if len(shot) < 2:
            continue
        path = catmull([(LOG[i]["cam"]["loc"][0], LOG[i]["cam"]["loc"][1]) for i in shot])
        for k in range(len(path) - 1):
            d.line([P(*path[k]), P(*path[k + 1])], fill=BLUE, width=2)
    placed = []
    for p in cams:
        lx, ly, lz = p["cam"]["loc"]
        tx, ty, _ = p["cam"]["tgt"]
        ang = math.atan2(ty - ly, tx - lx)
        hf = math.atan(18.0 / p["cam"]["lens"])
        for s_ in (-1, 1):
            d.line([P(lx, ly), P(lx + 22 * math.cos(ang + s_ * hf), ly + 22 * math.sin(ang + s_ * hf))],
                   fill=(110, 110, 110))
        qx, qy = P(lx, ly)
        d.ellipse([qx - 4, qy - 4, qx + 4, qy + 4], fill=ACC)
        lab = f"{p['id']} {p['cam']['lens']:.0f} mm"
        ty_ = qy - 6
        while any(abs(ty_ - b) < 12 and abs(qx - a) < 80 for a, b in placed):
            ty_ += 12
        placed.append((qx, ty_))
        d.text((qx + 8, ty_), lab, font=f_xs, fill=FG)
    ax, ay = P(-200, -238)
    d.line([(ax, ay - 2), (ax, ay + 14)], fill=(255, 150, 80), width=2)
    d.text((ax + 6, ay + 2), "to the sunrise (sun 1° up)", font=f_xs, fill=(255, 150, 80))
    d.text((x0 + 10, y0 + 8), "TOP VIEW (real mirrors and panel cameras, metres)", font=f_id, fill=ACC)
    d.text((x0 + 10, y0 + 28), f"{WD['n_mirrors']} mirrors in {WD['n_rings']} rings, coloured by when they lock "
                               "(pale = early, dark = late); white: the last 6 %, aimed at the cuts", font=f_xs, fill=DIM)
    d.text((x0 + 10, y0 + 42), "grey bar: the stele · blue: shot 1 (E01–E04) and shot 3, the pull-back (E06–E09); E05 is the M's view",
           font=f_xs, fill=DIM)
    return y0 + 60 + hpx + 10


def side_view(d, x0, y0, w, h):
    ymin, ymax, zmin, zmax = -240.0, 12.0, -4.0, 72.0
    sc = min(w / (ymax - ymin), (h - 40) / (zmax - zmin))

    def P(y, z):
        return (x0 + (y - ymin) * sc, y0 + 36 + (zmax - z) * sc)

    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(12, 12, 12), outline=(50, 50, 50))
    d.line([P(ymin, 0), P(ymax, 0)], fill=(70, 70, 70))
    sy, st = WD["FACE_Y"], WD["stele"]
    d.rectangle([P(sy, st[2])[0], P(sy, st[2])[1], P(sy + st[3], 0)[0], P(sy + st[3], 0)[1]], fill=(120, 120, 120))
    mz = WD["M_Z"]
    hm = WD["M_W"] / 1.51 / 2
    d.line([P(sy - 0.6, mz - hm), P(sy - 0.6, mz + hm)], fill=ACC, width=4)
    for m in FIELD[::23]:
        if abs(m["x"]) < 40:
            d.line([P(m["y"], 2.6), P(WD["M_FRONT"], mz)], fill=(90, 74, 46))
    cams = [p for p in LOGD["panels"] if p["id"] in ("E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08", "E09")]
    for shot in SHOTS:
        if len(shot) < 2:
            continue
        path = catmull([(LOG[i]["cam"]["loc"][1], LOG[i]["cam"]["loc"][2]) for i in shot])
        for k in range(len(path) - 1):
            d.line([P(*path[k]), P(*path[k + 1])], fill=BLUE, width=2)
    for p in cams:
        qx, qy = P(p["cam"]["loc"][1], p["cam"]["loc"][2])
        d.ellipse([qx - 4, qy - 4, qx + 4, qy + 4], fill=ACC)
        d.text((qx + 6, qy - 14), p["id"], font=f_xs, fill=FG)
    d.text((x0 + 10, y0 + 8), "SIDE VIEW (y–z, metres): shot 1 rises over the field; shot 3 pulls back from the M to the lock-up",
           font=f_id, fill=ACC)
    return y0 + h


def heat_panel(d, x0, y0, w):
    d.text((x0, y0), "THE HEAT: the M's colour is its temperature, T = (850 K + 650 K · x) · g", font=f_id, fill=ACC)
    y = y0 + 24
    bw, bh = w - 120, 16
    for g in (0.6, 0.7, 0.8, 0.9, 1.0):
        for k in range(bw):
            x = k / (bw - 1)
            d.line([(x0 + 110 + k, y), (x0 + 110 + k, y + bh)], fill=heat_rgb((850 + 650 * x) * g))
        d.text((x0, y + 2), f"g = {g:.1f}", font=f_sm, fill=FG)
        y += bh + 4
    brand = [(0.0, "#E62226"), (0.34, "#E62226"), (0.50, "#EE4A2D"), (0.66, "#F77635"), (0.82, "#FE8F40"),
             (1.0, "#FE8F40")]
    bl_ = [(p, s2l(np.array(hexrgb(h), float))) for p, h in brand]
    for k in range(bw):
        x = k / (bw - 1)
        for (a, ca), (b, cb) in zip(bl_, bl_[1:]):
            if x <= b:
                c = l2s(ca + (cb - ca) * ((x - a) / (b - a) if b > a else 0))
                break
        d.line([(x0 + 110 + k, y + 4), (x0 + 110 + k, y + 4 + bh)], fill=tuple(c))
    d.text((x0, y + 6), "logo ramp", font=f_sm, fill=FG)
    y += bh + 12
    d.text((x0 + 110, y), "left edge of the M  to  right edge.  At g = 1 the heat ramp is the logo ramp, stop for stop "
                          "(the scene uses the logo's stops as its temperature scale).", font=f_xs, fill=DIM)
    y += 14
    d.text((x0 + 110, y), "Why the right runs hotter: about twice as many mirrors aim at the M's right fifth as at its left "
                          "(MEASURED from the beams: 262 vs 125).", font=f_xs, fill=DIM)
    y += 20
    # hue chart: brand hue at x vs black-body hue at T = 850 + 650 x
    ch = 120
    d.rectangle([x0 + 110, y, x0 + 110 + bw, y + ch], fill=(12, 12, 12), outline=(50, 50, 50))
    hmin, hmax = -4.0, 34.0

    def Y(hh):
        return y + ch - (hh - hmin) / (hmax - hmin) * ch

    for hh in (0, 10, 20, 30):
        d.line([(x0 + 110, Y(hh)), (x0 + 110 + bw, Y(hh))], fill=(40, 40, 40))
        d.text((x0 + 76, Y(hh) - 7), f"{hh}°", font=f_xs, fill=DIM)
    pb, pk = [], []
    for k in range(0, bw, 4):
        x = k / (bw - 1)
        for (a, ca), (b, cb) in zip(bl_, bl_[1:]):
            if x <= b:
                c = l2s(ca + (cb - ca) * ((x - a) / (b - a) if b > a else 0))
                break
        pb.append((x0 + 110 + k, Y(hue(c))))
        pk.append((x0 + 110 + k, Y(hue(bb_srgb(850 + 650 * x)))))
    d.line(pb, fill=ACC, width=3)
    d.line(pk, fill=WHITE, width=2)
    d.text((x0, y + 8), "hue", font=f_sm, fill=FG)
    hb0, hb1 = hue(hexrgb("#E62226")), hue(hexrgb("#FE8F40"))
    hk0, hk1 = hue(bb_srgb(850)), hue(bb_srgb(1500))
    d.text((x0 + 120, y + 6), f"orange: the logo ramp ({hb0:.1f}° to {hb1:.1f}°)   white: black body at 850 to 1500 K "
                              f"({hk0:.1f}° to {hk1:.1f}°)", font=f_xs, fill=FG)
    y += ch + 6
    d.text((x0 + 110, y), "MEASURED: the logo's ends sit within about 2° of hue of metal at about 850 K and 1500 K. "
                          "Saturation and brightness differ; the film uses the logo's own colours.", font=f_xs, fill=DIM)
    return y + 18


def curve_panel(d, x0, y0, w, h):
    d.text((x0, y0), "THE WAVE AND THE HEAT over time", font=f_id, fill=ACC)
    y = y0 + 24
    ch = h - 50
    d.rectangle([x0 + 40, y, x0 + w, y + ch], fill=(12, 12, 12), outline=(50, 50, 50))

    def P(t, v):
        return (x0 + 40 + (w - 40) * t / TOTAL, y + ch - v * ch)

    hc = LOGD["heat_curve"]
    d.line([P(q["t"], q["L_face"]) for q in hc], fill=GOLD, width=2)
    d.line([P(q["t"], (q["g"] - 0.5) / 0.5) for q in hc], fill=RED, width=3)
    for t, lab in MARKS:
        d.line([P(t, 0), P(t, 1)], fill=(70, 70, 70))
    for s in range(0, 19, 3):
        d.text((P(s, 0)[0] - 6, y + ch + 4), f"{s}s", font=f_xs, fill=DIM)
    d.text((x0 + 48, y + 6), "gold: share of mirrors locked on the M   red: heat g (0.5 to 1.0), a designed lag",
           font=f_xs, fill=FG)
    return y + ch + 20


def plan_sheet(name):
    h = 1070
    s = Image.new("RGB", (SW, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), f"{NAME} · plan: the field, the camera, the heat", font=f_h1, fill=FG)
    d.text((PAD, PAD + 34), "Each mirror's face bisects the sun and its target (law of reflection; the log records "
                            f"a worst miss of {WD['aim_worst_miss_m'] * 1000:.2f} mm). The wave starts at the hero "
                            "mirror on the axis and runs in toward the stele.", font=f_tx, fill=DIM)
    d.text((PAD, PAD + 52), "The last 6 % to lock aim into the two cuts: those cavities run hottest and burn white. "
                            "Two edit cuts (to the M's view and back); no join at the end: the world goes to black by the exposure alone.",
                            font=f_tx, fill=DIM)
    tv = 820
    yb = top_view(d, PAD, PAD + 84, tv)
    side_view(d, PAD, yb + 14, tv, 258)
    rx = PAD + tv + 30
    rw = SW - PAD - rx
    y = heat_panel(d, rx, PAD + 84, rw)
    y = curve_panel(d, rx, y + 10, rw, 170)
    d.text((rx, y + 4), "THE LAYERS UNDER IT", font=f_id, fill=ACC)
    y += 28
    for line in ("Filmmaking is directing light: crews bounce the sun with mirrors. Here, a whole valley of them.",
                 "A heliostat field is one segmented mirror, a lens the size of a valley, laid out like an amphitheatre.",
                 "The logo's red and orange ends match the hues of heating metal (measured above); the film shows the gradient as heat.",
                 "The Benben stone at Heliopolis: where the sun's first rays fell, the prototype of the obelisk.",
                 "Ouarzazate: Atlas Studios (1983) and Noor III's ~7,400 mirrors share one desert (inspiration only).",
                 "The reverse shot: the field turns to the M, and from the M every mirror aimed near it holds the sun.",
                 "The cuts burn white: a crack in hot metal glows brighter than its face (cavity glow)."):
        d.text((rx, y), "·  " + line, font=f_tx, fill=FG)
        y += 21
    y = max(y + 10, yb + 14 + 258 + 14)
    y = timeline(d, PAD, y + 16, SW - 2 * PAD, {p["id"] for p in LOGD["panels"]})
    d.text((PAD, y), FOOT, font=f_sm, fill=DIM)
    s = s.crop((0, 0, SW, y + 30))
    assert s.width < 1920 and s.height < 1080, s.size
    s.save(SB / name)
    print("wrote", SB / name, s.size)


if __name__ == "__main__":
    ids = [f"E{i:02d}" for i in range(1, 13)]
    detail_sheet("STORYBOARD_E_1.png", f"{NAME} · board 1/2 (0–9 s: before dawn, the field wakes)", ids[:6])
    detail_sheet("STORYBOARD_E_2.png", f"{NAME} · board 2/2 (9–18 s: the heat, the strike, the name)", ids[6:])
    overview("STORYBOARD_E_OVERVIEW.png")
    plan_sheet("STORYBOARD_E_PLAN.png")
