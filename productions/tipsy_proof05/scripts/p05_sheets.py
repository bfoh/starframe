#!/usr/bin/env python3
"""Proof 05 review sheets (system Python, PIL only).

    python3 p05_sheets.py --frames stages/keyframes_vN --out review

Writes:
  KEYFRAMES_P05.png         the six keyframes, 2 x 3, with beat names and one-line captions
  COMPARE_P04_P05.png       each keyframe beside the rejected Proof 04 frame of the same beat, with the weakness
                            (critic words, OBSERVED) and what changed
  PLAN_CAMERAS_LIGHT.png    plan of the scene: letter bodies, chamber, stairs, the six camera positions with their
                            fields of view, and the light directions (a 'light direction chart')
  COLOUR_KEY_P05.png        the six frames as a thin colour-key strip (one row, small)
"""
import argparse
import json
import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve()
PROD = HERE.parents[1]
P04 = PROD.parent / "tipsy_proof04"
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def F(sz, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, sz)


BG = (12, 14, 22)
TXT = (225, 228, 235)
DIM = (150, 156, 170)
ACC = (231, 175, 85)
RED = (232, 34, 54)

CAPTION = {
    "K1": "Abstract: the white I edge against the red-lit side of the P body; no horizon, no scale, no letter",
    "K2": "Human scale: 1.43 m panel courses on the T body's gold side; crossbar overhang; paving underfoot",
    "K3": "The chamber discovered from beside the T: stair, forecourt lip, back stair; red/gold seams lead the eye",
    "K4": "Behind the lip: the stair to climb, seams converging on the hidden word; nothing of TIPSY visible",
    "K5": "Just over the lip: the whole word at once, the ledge still under it, seams pointing at it",
    "K6": "Hero from C at 32 mm: exact silhouette, deep navy, red left / gold right, word 47 % of the width",
}
P04_FRAME = {   # beat -> (Proof 04 variant, global frame, critic words, what changed)
    "K1": ("A1v2", 150, '"f1-24 is essentially a plain grey wall against the sky" (A1v2 critic)',
           "abstract light-shaped form; deep navy negative space; red edge light; no flat grey"),
    "K2": ("A2v2", 200, '"There is nothing of known size ... the sky is flat" (A2v2 critic)',
           "panel courses and paving at human scale; cast shadow of the crossbar; warm/cool contrast"),
    "K3": ("A3v2", 160, '"a generic open-roof corridor or canyon" (A3v2 critic)',
           "stepped chamber with seams, stair and lip as one composed space; letter body as foreground frame"),
    "K4": ("A3v2", 245, '"the stair face fills 70-85% of the frame ... reads as a grey wall" (A3v2 critic)',
           "4 cm nosings + lighter treads: stacked steps; lip has a nosing; seams lead to the hidden word"),
    "K5": ("A3v2", 272, '"a dead-level, featureless edge ... reads like a horizontal wipe" (A3v2 critic)',
           "the lip is a lit stone ledge with a shadow line; light and seams make it a place, not a matte"),
    "K6": ("A3v2", 311, '"a flat title on a stage, not a monument" (A3v2 critic)',
           "context: lit chamber tiers and seams; darker floor; wider 32 mm framing with air around the word"),
}


def fit(im, w):
    return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)


def keyframes_sheet(fr, cams, out):
    w, pad = 640, 18
    h = 360
    cols, rows = 3, 2
    W = cols * w + (cols + 1) * pad
    H = 70 + rows * (h + 70) + pad
    sheet = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(sheet)
    d.text((pad, 18), "OFFICIAL TIPSY TV  Proof 05  Visual Art Direction Gate: six keyframes (Cycles CPU look-dev stills, 960x540, not approved)",
           fill=TXT, font=F(22, True))
    for i, k in enumerate(["K1", "K2", "K3", "K4", "K5", "K6"]):
        x = pad + (i % cols) * (w + pad)
        y = 70 + (i // cols) * (h + 70)
        sheet.paste(fit(Image.open(fr / f"{k}.png").convert("RGB"), w), (x, y))
        c = cams[k]
        d.text((x, y + h + 6), f"{k}  {c['beat']}", fill=ACC, font=F(18, True))
        lens = f"{c['lens']} mm" + (f", shift {c['shift_y']}" if c.get("shift_y") else "")
        d.text((x + 330, y + h + 8), lens, fill=DIM, font=F(14))
        d.text((x, y + h + 32), CAPTION[k], fill=TXT, font=F(13))
    sheet.save(out)
    return out


def compare_sheet(fr, out):
    w, h, pad = 560, 315, 16
    W = 2 * w + 3 * pad + 470
    H = 70 + 6 * (h + pad) + pad
    sheet = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(sheet)
    d.text((pad, 16), "Proof 04 (rejected, Workbench clay)   vs   Proof 05 keyframe (Cycles look-dev), same beat", fill=TXT, font=F(22, True))
    d.text((pad, 44), "left: Proof 04 v2 frame named by the critic; right: Proof 05. Critic words are OBSERVED evidence, not approval.", fill=DIM, font=F(14))
    for i, k in enumerate(["K1", "K2", "K3", "K4", "K5", "K6"]):
        var, f, quote, fix = P04_FRAME[k]
        y = 70 + i * (h + pad)
        a = fit(Image.open(P04 / "stages" / "wb" / f"{var}_clay" / "frames" / f"f{f:04d}.png").convert("RGB"), w)
        b = fit(Image.open(fr / f"{k}.png").convert("RGB"), w)
        sheet.paste(a, (pad, y))
        sheet.paste(b, (2 * pad + w, y))
        d.text((pad + 6, y + 6), f"P04 {var} f{f}", fill=(255, 255, 255), font=F(14, True))
        d.text((2 * pad + w + 6, y + 6), f"P05 {k}", fill=(255, 255, 255), font=F(14, True))
        tx = 3 * pad + 2 * w
        d.text((tx, y + 4), {"K1": "1 Mystery", "K2": "2 Monumental scale", "K3": "3 Architectural discovery",
                             "K4": "4 Concealment", "K5": "5 Complete TIPSY recognition",
                             "K6": "6 Prestige / final hero"}[k], fill=ACC, font=F(18, True))
        d.text((tx, y + 36), "Proof 04 weakness:", fill=DIM, font=F(14, True))
        for j, line in enumerate(wrap(quote, 54)):
            d.text((tx, y + 56 + 18 * j), line, fill=TXT, font=F(14))
        y2 = y + 66 + 18 * len(wrap(quote, 54))
        d.text((tx, y2), "What changed:", fill=DIM, font=F(14, True))
        for j, line in enumerate(wrap(fix, 54)):
            d.text((tx, y2 + 20 + 18 * j), line, fill=TXT, font=F(14))
    sheet.save(out)
    return out


def wrap(s, n):
    out, cur = [], ""
    for wd in s.split():
        if len(cur) + len(wd) + 1 > n:
            out.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    if cur:
        out.append(cur)
    return out


def plan_sheet(cams, lay, out):
    W, H = 1500, 1150
    sheet = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(sheet)
    d.text((20, 16), "Proof 05 scene plan: one place, one light rig, six cameras (metres; +y away from the hero viewpoint C)", fill=TXT, font=F(22, True))
    x0, x1, y0, y1 = -260, 260, -330, 480          # world window
    sx = 1000 / (x1 - x0)
    ox, oy = 40, 1110

    def P(x, y):
        return (ox + (x - x0) * sx, oy - (y - y0) * sx)

    # grid
    for gx in range(-250, 251, 50):
        d.line([P(gx, y0), P(gx, y1)], fill=(24, 28, 40))
    for gy in range(-300, 481, 50):
        d.line([P(x0, gy), P(x1, gy)], fill=(24, 28, 40))
        d.text(P(x0 + 2, gy), f"{gy}", fill=(80, 86, 100), font=F(11))
    ei = lay["env_info"]
    # walls
    for t in ei["walls"]:
        for s in (-1, 1):
            xa, xb = sorted((s * t["x"][0], s * t["x"][1]))
            d.rectangle([P(xa, t["y"][1]), P(xb, t["y"][0])], outline=(70, 76, 96), fill=(30, 34, 48))
    fc = ei["forecourt"]
    d.rectangle([P(-42, fc["stair_foot_y"]), P(42, fc["lip_y"])], outline=(90, 96, 116))
    d.text(P(-38, fc["lip_y"] + 6), "forecourt", fill=DIM, font=F(12))
    d.rectangle([P(-38, -3), P(38, fc["stair_foot_y"])], outline=(90, 96, 116))
    d.text(P(-34, -36), "ascent stair (72 x 0.17 m)", fill=DIM, font=F(12))
    d.rectangle([P(-24, fc["lip_y"]), P(24, fc["lip_y"] - 84)], outline=(90, 96, 116))
    d.text(P(-22, fc["lip_y"] - 40), "back stair (200 x 0.17 m)", fill=DIM, font=F(12))
    # seams
    for t in ei["walls"][:2]:
        d.line([P(-t["x"][0], t["y"][0]), P(-t["x"][0], t["y"][1])], fill=RED, width=3)
        d.line([P(t["x"][0], t["y"][0]), P(t["x"][0], t["y"][1])], fill=ACC, width=3)
    # letter bodies (front and back outlines' x extents joined)
    for n, v in lay["letters"].items():
        fp = [p for poly in v["front_polys"] for p in poly]
        bp = [p for poly in v["back_polys"] for p in poly]
        fx = [p[0] for p in fp]
        bx = [p[0] for p in bp]
        fy, by = fp[0][1], bp[0][1]
        poly = [P(min(fx), fy), P(max(fx), fy), P(max(bx), by), P(min(bx), by)]
        d.polygon(poly, outline=(235, 235, 230), fill=(70, 72, 80))
        d.text(P(max(fx) + 2, fy - 4), n, fill=(255, 255, 255), font=F(14, True))
    # rays from C through the letter fronts (the hidden radial order)
    C = lay["hero"]["loc"]
    for n, v in lay["letters"].items():
        fp = [p for poly in v["front_polys"] for p in poly]
        for xx in (min(p[0] for p in fp), max(p[0] for p in fp)):
            fy = fp[0][1]
            tt = (480 - C[1]) / (fy - C[1])
            d.line([P(C[0], C[1]), P(C[0] + (xx - C[0]) * tt, 480)], fill=(40, 46, 62))
    d.ellipse([P(C[0] - 4, C[1] + 4), P(C[0] + 4, C[1] - 4)], fill=(255, 255, 255))
    d.text(P(6, C[1] - 4), "C (hero)", fill=TXT, font=F(13, True))
    # cameras
    for k, c in cams.items():
        if not k.startswith("K"):
            continue
        lx, ly = c["loc"][0], c["loc"][1]
        if c.get("rot_deg"):
            hd = math.radians(c["rot_deg"][1])
            dx, dy = math.sin(hd), math.cos(hd)   # heading h: +y turned toward +x
        else:
            dx, dy = c["target"][0] - lx, c["target"][1] - ly
        nrm = math.hypot(dx, dy) or 1
        dx, dy = dx / nrm, dy / nrm
        half = math.atan(18.0 / c["lens"])
        L = 60
        pts = [P(lx, ly)]
        for a_ in (-half, half):
            ca, sa = math.cos(a_), math.sin(a_)
            pts.append(P(lx + L * (dx * ca - dy * sa), ly + L * (dx * sa + dy * ca)))
        d.polygon(pts, outline=(120, 200, 255))
        d.ellipse([P(lx - 3, ly + 3), P(lx + 3, ly - 3)], fill=(120, 200, 255))
        d.text((pts[0][0] + 6, pts[0][1] + 2), f"{k} z {c['loc'][2]:.0f}", fill=(140, 210, 255), font=F(13, True))
    # light chart
    lx0 = 1080
    d.text((lx0, 90), "Light direction chart (plan)", fill=TXT, font=F(18, True))
    def arrow(x, y, ang, col, label):
        L = 70
        ex, ey = x + L * math.cos(ang), y - L * math.sin(ang)
        d.line([(x, y), (ex, ey)], fill=col, width=4)
        d.polygon([(ex, ey), (ex - 12 * math.cos(ang - 0.4), ey + 12 * math.sin(ang - 0.4)),
                   (ex - 12 * math.cos(ang + 0.4), ey + 12 * math.sin(ang + 0.4))], fill=col)
        d.text((x - 10, y + 12), label, fill=col, font=F(13))
    arrow(1180, 300, math.radians(90), (245, 240, 230), "white key: from behind C\n(portal opening), 15 deg up")
    arrow(1100, 420, math.radians(-14), RED, "red: from the far left,\nslightly behind, 6 deg up")
    arrow(1320, 520, math.radians(194), ACC, "gold: from the far right,\nslightly behind, 6 deg up")
    notes = ["Key per keyframe (x full): K1 0.25, K2 0.45,", "K3 0.40, K4 0.65, K5 1.0, K6 1.0",
             "(the portal light rises toward the reveal)", "red 0.6, gold 0.8 of base, constant",
             "seams: emissive, tiers 0 and 1, left red /", "right gold, strength 4", "sky: navy dome (brand #080E27 family)",
             "haze: mist pass mixed to horizon navy", "  (quadratic, 60 -> 1260 m, 0.8)"]
    for j, s in enumerate(notes):
        d.text((lx0, 640 + 22 * j), s, fill=DIM, font=F(14))
    sheet.save(out)
    return out


def colour_key(fr, out):
    w = 300
    ims = [fit(Image.open(fr / f"K{i}.png").convert("RGB"), w) for i in range(1, 7)]
    sheet = Image.new("RGB", (6 * w + 7 * 8, ims[0].height + 40), BG)
    d = ImageDraw.Draw(sheet)
    for i, im in enumerate(ims):
        sheet.paste(im, (8 + i * (w + 8), 30))
        d.text((8 + i * (w + 8), 8), f"K{i + 1}", fill=ACC, font=F(14, True))
    sheet.save(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--layout", default=str(PROD / "layouts" / "W6c" / "layout.json"))
    a = ap.parse_args()
    fr = pathlib.Path(a.frames)
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cams = json.load(open(PROD / "camera" / "keyframes.json"))
    lay = json.load(open(a.layout))
    for p in (keyframes_sheet(fr, cams, out / "KEYFRAMES_P05.png"), compare_sheet(fr, out / "COMPARE_P04_P05.png"),
              plan_sheet(cams, lay, out / "PLAN_CAMERAS_LIGHT.png"), colour_key(fr, out / "COLOUR_KEY_P05.png")):
        print(p)


if __name__ == "__main__":
    main()
