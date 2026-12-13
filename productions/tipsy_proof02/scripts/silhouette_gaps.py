#!/usr/bin/env python3
"""Background gap between adjacent letters in the image, including their side walls (the whole extruded silhouette:
front face, back face and every side quad), for one frame of a camera plan. MEASURED by projection; no render.

    python3 silhouette_gaps.py CAMERA_PLAN.json LETTERS_WORLD.json --frame 311 [--width 960]
"""
import argparse, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi


def R(q):
    w, x, y, z = q
    return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
                     [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("letters"); ap.add_argument("--frame", type=int, default=311)
    ap.add_argument("--width", type=int, default=960)
    a = ap.parse_args()
    r = {r["f"]: r for r in json.load(open(a.plan))["frames"]}[a.frame]
    L = json.load(open(a.letters)); d = L["depth_m"]
    W, Hh, S = a.width, round(a.width * 9 / 16), 4          # supersample 4x
    Rt = R(r["quat"]).T; loc = np.array(r["loc"]); fpx = r["lens"] / 36.0 * W * S

    def P(p):
        c = Rt @ (np.asarray(p, float) - loc)
        return (W * S / 2 + fpx * c[0] / -c[2], Hh * S / 2 - fpx * c[1] / -c[2])
    masks = {}
    for n in L["names"]:
        im = Image.new("L", (W * S, Hh * S), 0); dr = ImageDraw.Draw(im)
        for poly in L["outlines"][n]:
            fr = [P((x, y, z)) for x, y, z in poly]; bk = [P((x, y + d, z)) for x, y, z in poly]
            dr.polygon(fr, fill=255); dr.polygon(bk, fill=255)
            for i in range(len(poly)):
                j = (i + 1) % len(poly)
                dr.polygon([fr[i], fr[j], bk[j], bk[i]], fill=255)
        masks[n] = np.asarray(im) > 0
    # outer contour only matters (counters are holes in the front but the side walls fill them); fill holes
    for n in masks:
        masks[n] = ndi.binary_fill_holes(masks[n])
    names = L["names"]; out = {}
    for n1, n2 in zip(names, names[1:]):
        dist = ndi.distance_transform_edt(~masks[n1])
        overlap = (masks[n1] & masks[n2]).any()
        g = 0.0 if overlap else float(dist[masks[n2]].min()) / S
        out[n1 + n2] = round(g, 2)
    print(json.dumps({"plan": a.plan, "frame": a.frame, "width_px": W, "silhouette_gap_px": out}))


if __name__ == "__main__":
    main()
