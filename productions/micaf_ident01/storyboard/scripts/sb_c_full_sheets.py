#!/usr/bin/env python3
"""Sheets for the fuller Direction C and B boards (system python + Pillow).

    python3 sb_c_full_sheets.py [C]   -> storyboard/STORYBOARD_C_FULL_1.png, _2.png, _OVERVIEW.png
    python3 sb_c_full_sheets.py B     -> storyboard/STORYBOARD_B_FULL_1.png, _2.png, _OVERVIEW.png  (4 Dec 2026)

Reads storyboard/panels_<d>_full/<D>01-<D>12.png (960x400) and panels.json (beats, camera notes, and the motion arrows
projected from the scene: sb_c_full.py for C, scripts/blocking_b.py --panels for B). Every sheet stays under 1920x1080
(CLAUDE.md rule 3).
"""
import json
import math
import pathlib
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

DIR = (sys.argv[1] if len(sys.argv) > 1 else "C").upper()
CFG = {
    "C": dict(
        name="C · THE BRIDGE SLIDES HOME",
        sub="Three monoliths in the dark; the Bridge rises up its own diagonal between the pillars like a keystone, "
            "and light blazes through the closing gaps until only the true cuts keep it.",
        acts=[(0.0, 2.2, "dark world: three monoliths apart"), (2.2, 7.6, "the Bridge rises; the gaps close"),
              (7.6, 10.4, "seated; arc to frontal"), (10.4, 14.2, "lock-up, type, hold"), (14.2, 15.0, "exit")],
        cols=[(48, 30, 24), (92, 46, 22), (70, 52, 30), (110, 70, 34), (40, 34, 30)],
        halves=("0–6.5 s", "7.2–15 s"),
        source="built from the traced logo (TRACE-IOU 0.9988)"),
    "B": dict(
        name="B · THE GRADIENT OPENS",
        sub="The flat M; a push into the band where red turns orange; the face opens into the gradient's own sheets, "
            "and out of the same colour the camera pulls back to the lock-up.",
        acts=[(0.0, 0.9, "M arrives"), (0.9, 2.7, "readable; the push begins"),
              (2.7, 4.17, "push into the band"), (4.17, 6.6, "the gradient opens: sheets"),
              (6.6, 10.4, "the join; pull back to the lock-up"), (10.4, 14.2, "lock-up, type, hold"),
              (14.2, 15.0, "exit")],
        cols=[(60, 28, 24), (92, 40, 26), (120, 54, 28), (140, 80, 36), (96, 50, 30), (110, 70, 34), (40, 34, 30)],
        halves=("0.4–4.1 s", "5.2–12.8 s"),
        source="stills of the B motion test's own timeline (scripts/blocking_b.py), traced logo (TRACE-IOU 0.9988)"),
}[DIR]
SB = pathlib.Path(__file__).resolve().parents[1]
PAN = SB / f"panels_{DIR.lower()}_full"
LOGD = json.load(open(PAN / "panels.json"))
LOG = {p["id"]: p for p in LOGD["panels"]}
RW, RH = LOGD["res"]
FONT = "/System/Library/Fonts/Helvetica.ttc"
f_h1 = ImageFont.truetype(FONT, 30, index=1)
f_h2 = ImageFont.truetype(FONT, 17)
f_id = ImageFont.truetype(FONT, 15, index=1)
f_tx = ImageFont.truetype(FONT, 14)
f_sm = ImageFont.truetype(FONT, 12)
BG, FG, DIM, ACC, ARW = (18, 18, 18), (235, 232, 226), (150, 146, 140), (254, 143, 64), (140, 205, 255)
SW, PAD, GAP = 1880, 32, 20
TOTAL = 15.0
# proposed acts on the 15 s theatrical timeline, read off the panel times (not a measured cut)
ACTS = CFG["acts"]
ACT_COL = CFG["cols"]
MIN_ARROW = 16   # px at render size; shorter moves (C06) are left to the caption


def secs(p):
    return float(p["t"].split()[0])


def arrow(d, a, b, col, w):
    (x0, y0), (x1, y1) = a, b
    ang = math.atan2(y1 - y0, x1 - x0)
    hl = 6 * w
    tip = (x1, y1)
    l = (x1 - hl * math.cos(ang - 0.45), y1 - hl * math.sin(ang - 0.45))
    r = (x1 - hl * math.cos(ang + 0.45), y1 - hl * math.sin(ang + 0.45))
    base = (x1 - 0.8 * hl * math.cos(ang), y1 - 0.8 * hl * math.sin(ang))
    for c, ww, grow in (((8, 8, 8), w + 4, 3), (col, w, 0)):
        d.line([(x0, y0), base], fill=c, width=ww)
        if grow:
            gl = (l[0] - grow * math.cos(ang - 0.45 + math.pi), l[1] - grow * math.sin(ang - 0.45 + math.pi))
            d.polygon([(x1 + grow * math.cos(ang), y1 + grow * math.sin(ang)), l, r], fill=c, outline=c, width=grow)
        else:
            d.polygon([tip, l, r], fill=c)


def panel_image(pid, pw, ph, arrows=True):
    im = Image.open(PAN / f"{pid}.png").convert("RGB")
    if arrows:
        d = ImageDraw.Draw(im)
        for a in LOG[pid]["arrows"]:
            (x0, y0), (x1, y1) = a["from"], a["to"]
            inside = all(-2 <= x <= RW + 2 and -2 <= y <= RH + 2 for x, y in ((x0, y0), (x1, y1)))
            if inside and math.hypot(x1 - x0, y1 - y0) >= MIN_ARROW:
                arrow(d, (x0, y0), (x1, y1), ARW, 5)
    return im.resize((pw, ph), Image.LANCZOS)


def timeline(d, x, y, w, here):
    d.text((x, y), "15.0 s THEATRICAL · 360 frames @ 24 (proposed timing)", font=f_id, fill=ACC)
    y += 24
    bh = 22
    for (a, b, name), col in zip(ACTS, ACT_COL):
        xa, xb = x + w * a / TOTAL, x + w * b / TOTAL
        d.rectangle([xa, y, xb - 2, y + bh], fill=col)
        if d.textlength(name, font=f_sm) < xb - xa - 10:
            d.text((xa + 6, y + 4), name, font=f_sm, fill=FG)
    for s in range(0, 16):
        xs = x + w * s / TOTAL
        d.line([(xs, y + bh), (xs, y + bh + 4)], fill=DIM)
        if s % 5 == 0 or s == 15:
            d.text((xs - 6, y + bh + 22), f"{s}s", font=f_sm, fill=DIM)
    for p in LOGD["panels"]:
        xs = x + w * secs(p) / TOTAL
        on = p["id"] in here
        d.polygon([(xs, y + bh + 2), (xs - 5, y + bh + 11), (xs + 5, y + bh + 11)], fill=ACC if on else DIM)
        lab = p["id"]
        d.text((xs - d.textlength(lab, font=f_sm) / 2, y + bh + 11), lab, font=f_sm, fill=ACC if on else DIM)
    return y + bh + 40


FOOT = (f"Storyboard stills, Blender {LOGD['blender']} Cycles CPU, {RW}x{RH} (2.40:1), {LOGD['samples']} samples, "
        f"{CFG['source']}. Not look-dev, not approved. Times are proposals.")
LEGEND = ("Blue arrows: each piece's centre to where it seats, projected from the scene (to scale; moves under "
          f"{MIN_ARROW} px and pieces outside the frame are not drawn).   'new' = in-between beat added 4 Dec; "
          f"'= {DIR}#' = the 30 Nov board's panel.")


def detail_sheet(name, title, ids):
    cols = 3
    pw = (SW - 2 * PAD - (cols - 1) * GAP) // cols
    ph = round(pw * RH / RW)
    cap = 84
    rows = math.ceil(len(ids) / cols)
    h = PAD + 92 + rows * (ph + cap + GAP) + 86 + 52
    s = Image.new("RGB", (SW, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), title, font=f_h1, fill=FG)
    d.text((PAD, PAD + 36), CFG["sub"], font=f_h2, fill=DIM)
    y0 = PAD + 92
    for k, pid in enumerate(ids):
        x, y = PAD + (k % cols) * (pw + GAP), y0 + (k // cols) * (ph + cap + GAP)
        s.paste(panel_image(pid, pw, ph), (x, y))
        d.rectangle([x - 1, y - 1, x + pw, y + ph], outline=(60, 60, 60))
        p = LOG[pid]
        tag = "new" if p.get("new") else f"= {p['was']}"
        head = f"{pid}   {p['t']}   {p['f']}"
        d.text((x, y + ph + 6), head, font=f_id, fill=ACC)
        d.text((x + d.textlength(head, font=f_id) + 14, y + ph + 7), tag, font=f_tx, fill=DIM)
        for i, line in enumerate(textwrap.wrap(p["beat"], 84)[:2]):
            d.text((x, y + ph + 26 + i * 17), line, font=f_tx, fill=FG)
        d.text((x, y + ph + 62), textwrap.shorten(p["cam_note"], 90), font=f_tx, fill=DIM)
    y = y0 + rows * (ph + cap + GAP)
    y = timeline(d, PAD, y, SW - 2 * PAD, set(ids))
    d.text((PAD, y), LEGEND, font=f_sm, fill=DIM)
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
    h = PAD + 70 + rows * (ph + 30 + 14) + 86 + 40
    s = Image.new("RGB", (SW, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), f"{CFG['name']} · all 12 beats", font=f_h1, fill=FG)
    y0 = PAD + 50
    for k, pid in enumerate(ids):
        x, y = PAD + (k % cols) * (pw + 14), y0 + (k // cols) * (ph + 30 + 14)
        s.paste(panel_image(pid, pw, ph, arrows=False), (x, y))
        d.rectangle([x - 1, y - 1, x + pw, y + ph], outline=(60, 60, 60))
        d.text((x, y + ph + 6), f"{pid}  {LOG[pid]['t']}", font=f_id, fill=ACC)
    y = timeline(d, PAD, y0 + rows * (ph + 30 + 14), SW - 2 * PAD, set(ids))
    d.text((PAD, y), FOOT, font=f_sm, fill=DIM)
    s = s.crop((0, 0, SW, y + 30))
    assert s.width < 1920 and s.height < 1080, s.size
    s.save(SB / name)
    print("wrote", SB / name, s.size)


ids = [f"{DIR}{i:02d}" for i in range(1, 13)]
detail_sheet(f"STORYBOARD_{DIR}_FULL_1.png", f"{CFG['name']} · fuller board 1/2 ({CFG['halves'][0]})", ids[:6])
detail_sheet(f"STORYBOARD_{DIR}_FULL_2.png", f"{CFG['name']} · fuller board 2/2 ({CFG['halves'][1]})", ids[6:])
overview(f"STORYBOARD_{DIR}_FULL_OVERVIEW.png")
