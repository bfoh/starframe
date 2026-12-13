#!/usr/bin/env python3
"""Sheets for Direction D "The Wheel of Life" (system python + Pillow), 4 Dec 2026.

    python3 sb_d_sheets.py   -> storyboard/STORYBOARD_D_1.png, _2.png, _PLAN.png, _OVERVIEW.png

Reads storyboard/panels_d/D01-D12.png (960x400), strip_00-11.png and panels.json (written by sb_d_wheel.py: panel
times, cameras, sculpture phases, strip cells). The top view is drawn from the panels' real camera coordinates; the
heartbeat curve is the same function the scene uses. Every sheet stays under 1920x1080 (CLAUDE.md rule 3).
"""
import json
import math
import pathlib
import textwrap

from PIL import Image, ImageDraw, ImageFont

SB = pathlib.Path(__file__).resolve().parents[1]
PAN = SB / "panels_d"
LOGD = json.load(open(PAN / "panels.json"))
LOG = {p["id"]: p for p in LOGD["panels"]}
RW, RH = LOGD["res"]
W = LOGD["wheel"]
FONT = "/System/Library/Fonts/Helvetica.ttc"
f_h1 = ImageFont.truetype(FONT, 30, index=1)
f_h2 = ImageFont.truetype(FONT, 17)
f_id = ImageFont.truetype(FONT, 15, index=1)
f_tx = ImageFont.truetype(FONT, 14)
f_sm = ImageFont.truetype(FONT, 12)
f_xs = ImageFont.truetype(FONT, 10)
BG, FG, DIM, ACC = (18, 18, 18), (235, 232, 226), (150, 146, 140), (254, 143, 64)
RED, GOLD, WHITE = (230, 34, 38), (214, 170, 96), (255, 240, 220)
SW, PAD, GAP = 1880, 32, 20
TOTAL = 18.0
NAME = "D · THE WHEEL OF LIFE"
SUB = ("Twenty-four sculptures of the M, each an instant of one heartbeat, on a black turntable. It spins, the light "
       "strobes, the still Ms come alive; the light lets go and the wheel stops on one frame: MICAF STUDIOS.")
ACTS = [(0.0, 4.8, "I · STILLNESS: macro, pull-back, along the wheel", (60, 40, 30)),
        (4.8, 10.4, "II · IT LIVES: it turns; the strobe locks; 60 bpm", (128, 52, 28)),
        (10.4, 13.1, "III · ONE FRAME: one heart; the stop", (150, 86, 34)),
        (13.1, 17.0, "IV · MICAF STUDIOS: plate, name, hold", (96, 64, 40)),
        (17.0, 18.0, "exit", (44, 36, 32))]
MARKS = [(6.0, "STROBE LOCK"), (11.6, "light lets go"), (12.9, "stop"), (14.3, "name readable")]
STROBE = (6.0, 11.6)
ACT_OF = {"D01": "I", "D02": "I", "D03": "I", "D04": "II", "D05": "II", "D06": "II", "D07": "II", "D08": "III",
          "D09": "III", "D10": "III", "D11": "IV", "D12": "IV"}
MOVE = {
    "D01": "100 mm f/2 · macro drift on the Bridge's rolled edge · the rim draws the edge first",
    "D02": "100 to 24 mm · eased pull-back on distance, low: the wheel revealed under its ring of light",
    "D03": "to 85 mm f/2 · the lens lengthens into a strip; the camera now holds to 7.2 s",
    "D04": "85 mm, same frame · the wheel spins up (drawn at 6°/frame, 180° shutter): the row smears",
    "D05": "85 mm, same frame · one short white flash per frame: sharp again; the jewel keeps racing",
    "D06": "28 mm · one rise to 7 m, 9 m in front of the hub, looking down 37°: the beat circles below",
    "D07": "35 mm · a descending spiral from the right to the front of the wheel, the gate",
    "D08": "50 mm · in the gate: the M opens, its heart floods the bronze; a new sculpture each frame",
    "D09": "50 mm · strobe off: steady light; the wheel decelerates (drawn at 1.2°/frame blur)",
    "D10": "the lock-up camera scaled onto the sculpture · the stop: sculpture 6, closed, in the gate",
    "D11": "the A9 lock-up camera · world to plate; the name fades in, readable at 14.3 s",
    "D12": "the A9 lock-up camera · exit: the name leaves first, then the M's light",
}
FOOT = (f"Storyboard stills, Blender 3.6.23 Cycles CPU, {RW}x{RH} (2.40:1), {LOGD['samples']} samples, Standard view; "
        "the M is the traced logo's three pieces (sb_build.py). Not look-dev, not approved. Times are proposals.")


def bump(u):
    return math.sin(math.pi * u) ** 2 if 0.0 <= u <= 1.0 else 0.0


def beat(phi):
    phi %= 1.0
    return bump(phi / 0.34) + 0.5 * bump((phi - 0.38) / 0.22)


def frame_of(t):
    return round(t * 24) + 1


def lerp(a, b, u):
    return tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3))


def beat_col(a):
    return lerp((90, 22, 20), (255, 160, 70), min(1.0, a))


def timeline(d, x, y, w, here):
    d.text((x, y), "18.0 s THEATRICAL · 432 frames @ 24 (proposed timing)", font=f_id, fill=ACC)
    y += 24
    bh = 22
    for a, b, name, col in ACTS:
        xa, xb = x + w * a / TOTAL, x + w * b / TOTAL
        d.rectangle([xa, y, xb - 2, y + bh], fill=col)
        if d.textlength(name, font=f_sm) < xb - xa - 10:
            d.text((xa + 6, y + 4), name, font=f_sm, fill=FG)
    xa, xb = x + w * STROBE[0] / TOTAL, x + w * STROBE[1] / TOTAL
    d.rectangle([xa, y + bh + 1, xb, y + bh + 4], fill=WHITE)
    for s in range(0, 19):
        xs = x + w * s / TOTAL
        d.line([(xs, y + bh), (xs, y + bh + 4)], fill=DIM)
        if s % 3 == 0 or s == 18:
            d.text((xs - 6, y + bh + 22), f"{s}s", font=f_sm, fill=DIM)
    for t, lab in MARKS:
        xs = x + w * t / TOTAL
        d.line([(xs, y - 15), (xs, y + 1)], fill=WHITE, width=2)
        d.polygon([(xs - 4, y + 1), (xs + 4, y + 1), (xs, y + 6)], fill=WHITE)
        d.text((xs + 4, y - 17), lab, font=f_xs, fill=WHITE)
    for p in LOGD["panels"]:
        xs = x + w * p["t"] / TOTAL
        on = p["id"] in here
        d.polygon([(xs, y + bh + 6), (xs - 5, y + bh + 15), (xs + 5, y + bh + 15)], fill=ACC if on else DIM)
        lab = p["id"]
        d.text((xs - d.textlength(lab, font=f_sm) / 2, y + bh + 15), lab, font=f_sm, fill=ACC if on else DIM)
    return y + bh + 42


def detail_sheet(name, title, ids):
    cols = 3
    pw = (SW - 2 * PAD - (cols - 1) * GAP) // cols
    ph = round(pw * RH / RW)
    cap = 84
    rows = math.ceil(len(ids) / cols)
    h = PAD + 92 + rows * (ph + cap + GAP) + 120 + 40
    s = Image.new("RGB", (SW, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), title, font=f_h1, fill=FG)
    for i, line in enumerate(textwrap.wrap(SUB, 190)[:2]):
        d.text((PAD, PAD + 34 + i * 20), line, font=f_h2, fill=DIM)
    y0 = PAD + 92
    for k, pid in enumerate(ids):
        x, y = PAD + (k % cols) * (pw + GAP), y0 + (k // cols) * (ph + cap + GAP)
        im = Image.open(PAN / f"{pid}.png").convert("RGB").resize((pw, ph), Image.LANCZOS)
        s.paste(im, (x, y))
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
    d.text((PAD, y), "White bar: the strobe is on (6.0–11.6 s). White ticks: the strobe lock, the release, the stop, "
                     "the name fully readable (79 % of the film).", font=f_sm, fill=DIM)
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
    h = PAD + 70 + rows * (ph + 30 + 14) + 120 + 40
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


def top_view(s, d, x0, y0, size):
    """The wheel from above at rest (sculpture 0 at the front, -Y toward the bottom), with every panel camera."""
    xmin, xmax, ymin, ymax = -6.2, 6.2, -11.6, 5.2
    sc = size / max(xmax - xmin, ymax - ymin)
    ox = x0 + (size - (xmax - xmin) * sc) / 2

    def P(x, y):
        return (ox + (x - xmin) * sc, y0 + (ymax - y) * sc)

    d.rectangle([x0, y0, x0 + size, y0 + size], fill=(12, 12, 12), outline=(50, 50, 50))
    cx, cy = P(0, 0)
    for r, col, wd in ((3.75, GOLD, 2), (0.55, GOLD, 1)):
        d.ellipse([cx - r * sc, cy - r * sc, cx + r * sc, cy + r * sc], outline=col, width=wd)
    for n in range(24):                       # brass spokes
        a = math.radians(-90 + 15 * n + 7.5)
        d.line([P(0.6 * math.cos(a), 0.6 * math.sin(a)), P(3.6 * math.cos(a), 3.6 * math.sin(a))], fill=(70, 58, 36))
    r = W["R_RING"] + 0.35                    # the halo, drawn just outside for legibility
    for k in range(72):
        if k % 2 == 0:
            a0, a1 = math.radians(k * 5), math.radians(k * 5 + 5)
            d.line([P(r * math.cos(a0), r * math.sin(a0)), P(r * math.cos(a1), r * math.sin(a1))], fill=WHITE, width=1)
    half = 0.5 * 0.909 * W["SC"]
    for i, sc_ in enumerate(LOGD["sculptures"]):
        a = math.radians(-90 + 15 * i)
        px, py = W["R_RING"] * math.cos(a), W["R_RING"] * math.sin(a)
        tx, ty = -math.sin(a), math.cos(a)
        col = beat_col(sc_["beat"])
        d.line([P(px - half * tx, py - half * ty), P(px + half * tx, py + half * ty)], fill=col, width=5)
        lx, ly = P(1.12 * W["R_RING"] * math.cos(a) * 0.82, 1.12 * W["R_RING"] * math.sin(a) * 0.82)
        lab = str(i)
        d.text((lx - d.textlength(lab, font=f_xs) / 2, ly - 6), lab, font=f_xs, fill=DIM if sc_["beat"] < 0.01 else FG)
    cams = [p for p in LOGD["panels"] if p.get("cam")]
    path = catmull([(p["cam"]["loc"][0], p["cam"]["loc"][1]) for p in cams])
    for k in range(len(path) - 1):
        d.line([P(*path[k]), P(*path[k + 1])], fill=(140, 205, 255), width=2)
    placed = []
    for p in cams:
        lx, ly, lz = p["cam"]["loc"]
        tx, ty, _ = p["cam"]["tgt"]
        ang = math.atan2(ty - ly, tx - lx)
        hf = math.atan(18.0 / p["cam"]["lens"])
        L = 1.4
        for s_ in (-1, 1):
            d.line([P(lx, ly), P(lx + L * math.cos(ang + s_ * hf), ly + L * math.sin(ang + s_ * hf))],
                   fill=(110, 110, 110), width=1)
        qx, qy = P(lx, ly)
        d.ellipse([qx - 5, qy - 5, qx + 5, qy + 5], fill=ACC)
        lab = f"{p['id']} · {p['cam']['lens']:.0f} mm · z {lz:.1f}"
        ty_ = qy - 7
        while any(abs(ty_ - py_) < 13 and abs(qx - px_) < 90 for px_, py_ in placed):
            ty_ += 13
        placed.append((qx, ty_))
        if abs(ty_ - (qy - 7)) > 1:
            d.line([(qx + 5, qy), (qx + 9, ty_ + 6)], fill=(110, 110, 110))
        d.text((qx + 10, ty_), lab, font=f_xs, fill=FG)
    d.text((x0 + 10, y0 + 8), "TOP VIEW (real panel cameras, metres)", font=f_id, fill=ACC)
    d.text((x0 + 10, y0 + 28), "wheel at rest, sculpture 0 at the front · blue: the one-take path, D01 to D10",
           font=f_xs, fill=DIM)
    d.text((x0 + 10, y0 + 42), "sculptures coloured by how open they are; dashed white: the ring of light",
           font=f_xs, fill=DIM)


def heartbeat_plot(d, x0, y0, w, h):
    d.text((x0, y0), "THE HEARTBEAT (one second, 60 bpm) and the 24 sculptures that sample it", font=f_id, fill=ACC)
    y0 += 26
    ph = h - 60
    d.rectangle([x0, y0, x0 + w, y0 + ph], fill=(12, 12, 12), outline=(50, 50, 50))
    for a, b, lab in ((0.0, 0.34, "LUB"), (0.38, 0.60, "DUB"), (0.60, 1.0, "REST (closed)")):
        xa = x0 + w * a
        d.text((xa + 6, y0 + 6), lab, font=f_sm, fill=DIM)
    pts = [(x0 + w * k / 400, y0 + ph - 10 - (ph - 28) * beat(k / 400)) for k in range(401)]
    d.line(pts, fill=RED, width=3)
    for k in range(24):
        ph_ = k / 24
        a = beat(ph_)
        qx, qy = x0 + w * ph_, y0 + ph - 10 - (ph - 28) * a
        d.ellipse([qx - 4, qy - 4, qx + 4, qy + 4], fill=beat_col(a), outline=WHITE)
        i = (24 - k) % 24
        d.text((qx - d.textlength(str(i), font=f_xs) / 2, y0 + ph + 4), str(i), font=f_xs, fill=FG)
    d.text((x0, y0 + ph + 18), "numbers: the sculpture that holds each phase (sculpture i holds (−i/24) mod 1). Open "
                               "distance at 1.0 = 0.11 × the M's width; the Bridge also rolls 25°.",
           font=f_sm, fill=DIM)
    return y0 + ph + 40


def plan_sheet(name):
    h = 1060
    s = Image.new("RGB", (SW, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), f"{NAME} · plan: camera, heartbeat, strobe", font=f_h1, fill=FG)
    d.text((PAD, PAD + 34), "Why it works: 24 sculptures, one every 15°. The wheel turns 15° per frame, so each frame "
                            "the next sculpture stands where the last one stood. Lit by one short flash per frame, the "
                            "wheel looks still,", font=f_tx, fill=DIM)
    d.text((PAD, PAD + 52), "and the M at any place runs one heartbeat per second (the front M at frame f shows phase "
                            "f/24). Nothing on the wheel is animated: the motion is made by the light.",
           font=f_tx, fill=DIM)
    tv = 700
    top_view(s, d, PAD, PAD + 84, tv)
    rx = PAD + tv + 24
    rw = SW - PAD - rx
    y = heartbeat_plot(d, rx, PAD + 84, rw, 250)
    strip = LOGD.get("strip", [])
    d.text((rx, y), "THE STROBE STRIP: the front place on 12 strobe frames (every 2nd frame of one second), fixed camera",
           font=f_id, fill=ACC)
    y += 24
    cols, g = 6, 8
    cw = (rw - (cols - 1) * g) // cols
    ch = round(cw * 160 / 384)
    for k, row in enumerate(strip):
        x, yy = rx + (k % cols) * (cw + g), y + (k // cols) * (ch + 22)
        im = Image.open(PAN / f"strip_{k:02d}.png").convert("RGB").resize((cw, ch), Image.LANCZOS)
        s.paste(im, (x, yy))
        d.text((x, yy + ch + 3), f"f{row['strobe_frame']} · sculpture {row['front_sculpture']} · open "
                                 f"{row['beat']:.2f}", font=f_xs, fill=FG)
    y += 2 * (ch + 22) + 6
    d.text((rx, y), "The wheel advances 30° between cells, yet the frame barely changes: only the front M opens "
                    "and closes. That is the illusion.", font=f_sm, fill=DIM)
    y += 34
    d.text((rx, y), "THE LAYERS UNDER IT", font=f_id, fill=ACC)
    y += 24
    for line in ("Zoetrope: Greek zoe (life) + tropos (turning), coined for the 'wheel of life', the toy before cinema.",
                 "24 sculptures = 24 frames = one second of film. The film's own frame rate is the strobe.",
                 "The M's block is W:H 1.512 (measured): about 3:2, a film frame; each M is mounted on a plate of its own block.",
                 "60 bpm, a resting heart: lub (open), dub (half open), rest (closed, 40 % of the beat).",
                 "A warm heart light between each M and its bronze plate glows through the cuts: the cuts are where life shows.",
                 "The logo is the last frame of the animation: the wheel stops on it (T-CONCEPT-04)."):
        d.text((rx, y), "·  " + line, font=f_tx, fill=FG)
        y += 21
    y = max(y + 10, PAD + 84 + tv + 24)
    y = timeline(d, PAD, y + 16, SW - 2 * PAD, {p["id"] for p in LOGD["panels"]})
    d.text((PAD, y), FOOT, font=f_sm, fill=DIM)
    s = s.crop((0, 0, SW, y + 30))
    assert s.width < 1920 and s.height < 1080, s.size
    s.save(SB / name)
    print("wrote", SB / name, s.size)


ids = [f"D{i:02d}" for i in range(1, 13)]
detail_sheet("STORYBOARD_D_1.png", f"{NAME} · board 1/2 (0–8 s: stillness, the turn, the strobe)", ids[:6])
detail_sheet("STORYBOARD_D_2.png", f"{NAME} · board 2/2 (9–18 s: among them, one frame, the name)", ids[6:])
overview("STORYBOARD_D_OVERVIEW.png")
plan_sheet("STORYBOARD_D_PLAN.png")
