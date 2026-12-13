#!/usr/bin/env python3
"""Proof 02 camera-path sheet (copied from Proof 01's camera_path_sheet.py; only the beat map differs).

    python3 camera_path_sheet.py CAMERA_LOG.json LETTERS_WORLD.json --out PNG
        [--legibility QC_LEGIBILITY_frames.json] [--title TEXT]

Top view (X right, Y up; the word's front faces lie on Y = 0 and face -Y, the extrusion runs to
Y = depth): each letter's floor-level footprint (dark) and its full-height X extent (light, so the
T's crossbar shows over the T-I room). Side view (Y right, Z up) at the same scale. The camera path is
coloured by the PROOF 02 five-shot beat map, with a marker and aim line every 12 frames (global numbers),
the front-plane crossing and the first sustained legibility frame. Graphs below: speed, acceleration,
view turn rate (with the 7-second pan guide HFOV/7), pitch and heading, clearance to the nearest
letter and camera height, lens / HFOV / focus distance, and the legibility proxy (word score and
readable letters). Everything is read from the logs; nothing is re-simulated. System Python + Pillow.
"""
import argparse
import json
import math
import pathlib
import sys

from PIL import Image, ImageDraw

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe.plot import chart  # noqa: E402

BEATS = [(0, 28, (70, 120, 220), "01 forbidden edge 06.00-07.20"),
         (29, 59, (40, 160, 160), "02 cathedral of forms 07.20-08.50"),
         (60, 95, (230, 150, 40), "03 discovery 08.50-10.00"),
         (96, 127, (210, 60, 60), "04 impossible alignment 10.00-11.30"),
         (128, 167, (120, 70, 180), "05 monument 11.30-13.00")]


def beat_color(local):
    for a, b, c, _ in BEATS:
        if a <= local <= b:
            return c
    return (0, 0, 0)


def spans_at(poly, z):
    xs = []
    n = len(poly)
    for k in range(n):
        x0, _, z0 = poly[k]
        x1, _, z1 = poly[(k + 1) % n]
        if (z0 - z) * (z1 - z) <= 0 and z0 != z1:
            xs.append(x0 + (z - z0) * (x1 - x0) / (z1 - z0))
    xs.sort()
    return [(xs[i], xs[i + 1]) for i in range(0, len(xs) - 1, 2)]


def view(rows, L, size, extent, axes, legible_frame=None, title=""):
    """axes: ('x','y') top or ('y','z') side. extent: (u0, u1, v0, v1) metres."""
    W, H = size
    u0, u1, v0, v1 = extent
    pad = 40
    s = min((W - 2 * pad) / (u1 - u0), (H - 2 * pad - 20) / (v1 - v0))
    im = Image.new("RGB", (W, H), (250, 250, 248))
    d = ImageDraw.Draw(im)
    d.text((10, 6), title, fill=(20, 20, 20))

    def P(u, v):
        return (pad + (u - u0) * s, H - pad - (v - v0) * s)

    # metre grid every 10 m
    for g in range(int(math.floor(u0 / 10)) * 10, int(u1) + 1, 10):
        d.line([P(g, v0), P(g, v1)], fill=(232, 232, 232))
        d.text((P(g, v0)[0] - 8, P(g, v0)[1] + 4), f"{g}", fill=(150, 150, 150))
    for g in range(int(math.floor(v0 / 10)) * 10, int(v1) + 1, 10):
        d.line([P(u0, g), P(u1, g)], fill=(232, 232, 232))
        d.text((4, P(u0, g)[1] - 6), f"{g}", fill=(150, 150, 150))
    depth = L["depth_m"]
    Hc = L["cap_height_m"]
    if axes == ("x", "y"):
        for n in L["names"]:
            poly = L["outlines"][n][0]
            xs = [p[0] for p in poly]
            d.rectangle([P(min(xs), depth), P(max(xs), 0)], fill=(222, 222, 222), outline=(190, 190, 190))
        for n in L["names"]:
            for poly in L["outlines"][n]:
                for a, b in spans_at(poly, 0.02 * Hc):
                    d.rectangle([P(a, depth), P(b, 0)], fill=(120, 120, 120))
            xs = [p[0] for p in L["outlines"][n][0]]
            d.text((P((min(xs) + max(xs)) / 2, depth)[0] - 3, P(0, depth)[1] - 14), n, fill=(30, 30, 30))
        d.line([P(u0, 0), P(u1, 0)], fill=(200, 120, 120))
        d.text((P(u1, 0)[0] - 120, P(u1, 0)[1] + 3), "front plane y=0 (faces look -y)", fill=(200, 120, 120))
    else:
        d.rectangle([P(0, Hc), P(depth, 0)], fill=(150, 150, 150))
        d.text((P(0, Hc)[0], P(0, Hc)[1] - 14), "letters (y 0-8 m, z 0-20 m)", fill=(60, 60, 60))
        d.line([P(u0, 0), P(u1, 0)], fill=(160, 160, 160))
    key = {"x": "x", "y": "y", "z": "z"}
    pts = [(r[key[axes[0]]], r[key[axes[1]]]) for r in rows]
    for k in range(len(pts) - 1):
        d.line([P(*pts[k]), P(*pts[k + 1])], fill=beat_color(rows[k]["frame_local"]), width=3)
    # aim lines every 12 frames (direction from the camera's heading/pitch; length 8 m)
    for r in rows:
        if r["frame_local"] % 12 and r["frame_local"] != 167:
            continue
        hd, pt = math.radians(r["heading_deg"]), math.radians(r["pitch_deg"])
        dirv = {"x": math.sin(hd) * math.cos(pt), "y": math.cos(hd) * math.cos(pt), "z": math.sin(pt)}
        # heading: 0 = looking +y, positive = toward +x (as logged)
        a = (r[key[axes[0]]], r[key[axes[1]]])
        b = (a[0] + 8 * dirv[axes[0]], a[1] + 8 * dirv[axes[1]])
        d.line([P(*a), P(*b)], fill=(240, 140, 40), width=1)
        x, y = P(*a)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(20, 20, 20))
        d.text((x + 4, y + 2), str(r["frame_global"]), fill=(40, 40, 40))
    # only a real crossing of the front plane (sign change of y); Proof 01's camera came from behind the letters,
    # Proof 02's never crosses (the old test labelled f144 as a crossing on the v5/v6c sheets, 22 Nov 2026; corrected)
    cross = next((rows[k + 1] for k in range(len(rows) - 1) if rows[k]["y"] >= 0 > rows[k + 1]["y"]), None)
    if cross:
        x, y = P(cross[key[axes[0]]], cross[key[axes[1]]])
        d.rectangle([x - 5, y - 5, x + 5, y + 5], outline=(200, 0, 0), width=2)
        d.text((x + 7, y - 14), f"crosses y=0 at f{cross['frame_global']}", fill=(200, 0, 0))
    if legible_frame is not None:
        r = next((r for r in rows if r["frame_global"] >= legible_frame), None)
        if r:
            x, y = P(r[key[axes[0]]], r[key[axes[1]]])
            d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=(0, 140, 0), width=3)
            d.text((x + 9, y + 4), f"first sustained legibility f{legible_frame} (proxy)", fill=(0, 120, 0))
    # legend
    ly = 22
    for a, b, c, t in BEATS:
        d.rectangle([W - 260, ly, W - 248, ly + 10], fill=c)
        d.text((W - 244, ly - 1), f"local {a}-{b}: {t}", fill=(40, 40, 40))
        ly += 14
    return im


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("camera_log")
    ap.add_argument("letters")
    ap.add_argument("--out", required=True)
    ap.add_argument("--legibility")
    ap.add_argument("--first", type=int, help="first sustained legibility frame (from the legibility report)")
    ap.add_argument("--title", default="PROOF 01 V2 camera path")
    a = ap.parse_args()
    rows = json.load(open(a.camera_log))["frames"]
    L = json.load(open(a.letters))
    top = view(rows, L, (1400, 760), (-55, 45, -62, 16), ("x", "y"), a.first,
               "TOP VIEW (metres): dark = letter footprint at floor level, light = full-height x extent "
               "(the T crossbar spans the T-I room); camera every 12 frames with aim (orange)")
    side = view(rows, L, (1400, 360), (-62, 16, 0, 26), ("y", "z"), a.first,
                "SIDE VIEW (y right, z up, metres): camera height through the room and the retreat")
    fr = [r["frame_global"] for r in rows]
    series = [
        ("camera speed (m/s)", fr, [r["speed_mps"] for r in rows]),
        ("camera acceleration (m/s^2)", fr, [r["accel_mps2"] for r in rows]),
        (f"view turn rate (deg/s); 7-second pan guide HFOV/7 = {rows[0]['hfov_deg'] / 7:.1f} deg/s",
         fr, [r["turn_rate_dps"] for r in rows]),
        ("pitch (deg, + = looking up)", fr, [r["pitch_deg"] for r in rows]),
        ("heading (deg, 0 = looking +y into the faces, + = toward +x)", fr, [r["heading_deg"] for r in rows]),
        ("clearance to nearest letter (m)", fr, [r["clearance_m"] for r in rows]),
        ("camera height (m)", fr, [r["height_m"] for r in rows]),
        (f"lens {rows[0]['lens_mm']:.0f} mm fixed, HFOV {rows[0]['hfov_deg']:.1f} deg; focus distance (m)",
         fr, [r["focus_m"] for r in rows]),
    ]
    if a.legibility:
        F = json.load(open(a.legibility))
        lf = [f["frame"] for f in F]
        series += [("legibility proxy: word score (0-1, min over letters)", lf, [f["word"] for f in F]),
                   ("legibility proxy: readable letters (0-5)", lf, [f["readable_letters"] for f in F])]
    marks = [240, 264] + ([a.first] if a.first else [])
    gp = pathlib.Path(a.out).with_suffix(".graphs.png")
    chart(str(gp), series, title="per-frame camera log (global frames; dashed: 240 = 10 s, 264 = 11 s target, "
                                 "first sustained legibility)", width=1400, row_h=120, marks=marks)
    g = Image.open(gp)
    sheet = Image.new("RGB", (1400, 40 + top.height + side.height + g.height), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    d.text((10, 12), a.title, fill=(0, 0, 0))
    y = 40
    for im in (top, side, g):
        sheet.paste(im, (0, y))
        y += im.height
    sheet.save(a.out)
    gp.unlink()
    print(a.out, sheet.size)


if __name__ == "__main__":
    main()
