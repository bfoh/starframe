#!/usr/bin/env python3
"""Proof 04 "The Revelation Chamber": environment solids built from the convergence construction (system Python).

Every solid is a convex 8-corner prism (corner index = ix*4 + iy*2 + iz, as p03_scene.box_from_corners), stored in
layout.json under "env" with its role, so Blender (p04_scene), clearance (p04_camera) and the plan/elevation
diagrams all use the same numbers.

Key relation (exact): every letter's bottom edge X = C + k (X_ref - C) lies on the plane PI through the hero centre C
and the reference baseline (z = 0 on y = 0):  z_PI(y) = C_z * (-y) / D  with C = (0, -D, C_z).
So a ground whose top is PI carries all five letters at once, at any depth, with no supports; and from C that
ground is seen exactly edge-on: it projects onto the word's baseline and adds nothing to the silhouette.

Roles: plaza (top on PI, letters stand on it), terrace (stepped front of the plaza), stair (processional stair from
the plaza edge up to a crest just in front of C: the physical occluder of the A2/A3 reveal), foundation (method B
blocks), rearmass (method C: the block the letter bodies grow out of), wall (A3 chamber walls), floor (chasm floor).
"""
import math

import numpy as np

FACES = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


def prism(name, role, x0, x1, y0, y1, zbot, ztop):
    """Corners; ztop may be a function of (x, y) (planar) or a number."""
    c = []
    for x in (x0, x1):
        for y in (y0, y1):
            for iz in (0, 1):
                c.append([x, y, zbot if iz == 0 else (ztop(x, y) if callable(ztop) else ztop)])
    return {"name": name, "role": role, "corners": np.round(np.array(c, float), 4).tolist()}


def planes(corners):
    """Outward half-spaces (n, d) with n.p <= d inside."""
    P = np.array(corners, float)
    cen = P.mean(0)
    out = []
    for f in FACES:
        a, b, c = P[f[0]], P[f[1]], P[f[2]]
        n = np.cross(b - a, c - a)
        if np.linalg.norm(n) < 1e-9:
            a, b, c = P[f[0]], P[f[2]], P[f[3]]
            n = np.cross(b - a, c - a)
        n = n / np.linalg.norm(n)
        d = float(n @ a)
        if n @ cen > d:
            n, d = -n, -d
        out.append((n, d))
    return out


def signed_distance(points, corners):
    """Lower bound of the distance to a convex solid (exact on faces), negative inside."""
    pl = planes(corners)
    N = np.array([n for n, _ in pl])
    D = np.array([d for _, d in pl])
    return (np.asarray(points, float) @ N.T - D).max(1)


def build_env(lay, env):
    """env spec (metres unless *_H): see the module doc. Returns a list of solids and info."""
    H = lay["H"]
    C = np.array(lay["hero"]["loc"])
    D = -C[1]
    zpi = lambda y: C[2] * (-y) / D           # noqa: E731  the plane through C and the baseline
    sink = env.get("sink_m", 0.05)             # ground just under the letters (no coplanar faces)
    zf = env.get("floor_z", -8.0 * H)
    solids = []
    info = {"PI": {"z_at_y0": 0.0, "slope_deg": round(math.degrees(math.atan(C[2] / D)), 3)}, "floor_z": zf}
    if "plaza" in env:
        p = env["plaza"]
        ye = p.get("y_edge", -3.0)
        x0, x1 = p.get("x", [-15 * H, 15 * H])
        solids.append(prism("Plaza", "plaza", x0, x1, ye, p.get("y_far", 150 * H), zf, lambda x, y: zpi(y) - sink))
        info["plaza_edge_y"] = ye
        # stepped front: terraces going down into the chasm toward the camera (method A, integrated base)
        ztop, y_hi = zpi(ye) - sink, ye
        for j, t in enumerate(p.get("terraces", [])):
            y_lo = y_hi - t["depth"]
            ztop -= t["drop"]
            hw = t["half_w"]
            solids.append(prism(f"Terrace_{j}", "terrace", -hw, hw, y_lo, y_hi, zf, ztop))
            y_hi = y_lo
    if "stair" in env:
        s = env["stair"]
        r0 = s["r0"]                        # crest distance in front of C (m)
        zc = C[2] - s["eye"]                # crest height: the hero camera stands 'eye' metres above it
        yc = C[1] + r0
        ye = env.get("plaza", {}).get("y_edge", -3.0)
        z_end = zpi(ye) - sink
        n = int(s["n"])
        dz = (zc - z_end) / n
        t = (ye - yc) / n
        hw = s["half_w"]
        hw_far = s.get("half_w_far", hw)
        for j in range(n):
            y0, y1 = yc + j * t, yc + (j + 1) * t
            w = hw + (hw_far - hw) * (j + 0.5) / n
            solids.append(prism(f"Stair_{j:02d}", "stair", -w, w, y0, y1, zf, zc - j * dz))
        # optional back stair: the crest is the top of a stepped mass; behind it a stair descends toward and past C,
        # so a camera can glide up it to the crest (the crest edge hides the word until the camera clears it)
        b = s.get("back")
        if b:
            zt, yb = zc, yc
            for j in range(int(b["n"])):
                y0 = yb - b["tread"]
                zt -= b["riser"]
                bw = b.get("half_w", hw) + b.get("flare", 0.0) * j * b["tread"]
                solids.append(prism(f"BackStair_{j:02d}", "stair", -bw, bw, y0, yb, zf, zt))
                yb = y0
        info["stair"] = {"crest_y": yc, "crest_z": zc, "crest_r": r0, "riser_m": round(dz, 3), "tread_m": round(t, 3),
                         "n": n, "crest_tan_at_hero": round((zc - C[2]) / r0, 5)}
    # H2 forecourt + ascending stair: the camera at C stands just behind the forecourt's back edge (the lip, r0 in
    # front of C, 'below_m' under the eye); a stair rises from the forecourt to the plaza edge, so from C its risers
    # face the camera and the word stands at the top. A camera rising from below C behind the lip has the whole word
    # hidden until the lip drops below the word's baseline in the image (the A2/A3 occluder).
    if "forecourt" in env:
        fc = env["forecourt"]
        yl = C[1] + fc["r0"]
        zfc = C[2] - fc["below_m"]
        yfoot = C[1] + fc["r_end"]
        hwf = fc["half_w"]
        solids.append(prism("Forecourt", "forecourt", -hwf, hwf, yl, yfoot, zf, zfc))
        ye = env.get("plaza", {}).get("y_edge", -3.0)
        st = env.get("ascent", {})
        n = int(st.get("n", 24))
        t = (ye - yfoot) / n
        # the last step's FRONT edge must stay under PI: seen from C it then sits just below the word's baseline
        # (with z_top = PI(ye) it stood 0.0789*t above PI and hid ~1.8 px of every letter foot at 960x540; VERIFIED
        # by silhouette_p03, 22 Nov 2026)
        z_top = zpi(ye - t) - sink
        dz = (z_top - zfc) / n
        hw0, hw1 = st.get("half_w", 45.0), st.get("half_w_far", st.get("half_w", 45.0))
        for j in range(n):
            w = hw0 + (hw1 - hw0) * (j + 0.5) / n
            solids.append(prism(f"Ascent_{j:02d}", "stair", -w, w, yfoot + j * t, yfoot + (j + 1) * t, zf, zfc + (j + 1) * dz))
        # back stair behind the lip: descends from the forecourt level toward and past C (the climb to the reveal)
        b = fc.get("back")
        if b:
            zt, yb = zfc, yl
            for j in range(int(b["n"])):
                y0 = yb - b["tread"]
                zt -= b["riser"]
                bw = b.get("half_w", hwf) + b.get("flare", 0.0) * j * b["tread"]
                solids.append(prism(f"BackStair_{j:02d}", "backstair", -bw, bw, y0, yb, zf, zt))
                yb = y0
        info["forecourt"] = {"lip_y": yl, "lip_z": zfc, "lip_r": fc["r0"], "lip_tan_at_hero": round(-fc["below_m"] / fc["r0"], 5),
                             "stair_foot_y": yfoot, "riser_m": round(dz, 3), "tread_m": round(t, 3), "n": n}
    # chamber walls (A3): stepped masses on both sides of the forecourt, tier widths in I-stem modules, inner faces kept
    # outside the word as seen from C (|tan x| >= tan_clear at each tier's far end), tops level (true perspective)
    if "walls" in env:
        w = env["walls"]
        x_in = w["x_in"]
        for j, t in enumerate(w["tiers"]):
            x0, x1 = x_in, x_in + t["width"]
            y1 = C[1] + x0 / t["tan_clear"]
            for side in (-1, 1):
                xa, xb = sorted((side * x0, side * x1))
                solids.append(prism(f"Wall_{'L' if side < 0 else 'R'}{j}", "wall", xa, xb, w["y0"], y1, zf, t["z_top"]))
            fins = w.get("fins")
            if fins:   # pilaster rhythm on the inner face: width and period in I-stem modules (scale cue, letter module)
                m = w.get("module_m", 4.3)
                fw, per, dep = fins["width_mod"] * m, fins["period_mod"] * m, fins["depth"]
                k_, yy = 0, w["y0"] + per / 2
                while yy + fw < y1 - m:
                    for side in (-1, 1):
                        xa, xb = sorted((side * (x0 - dep), side * x0))
                        solids.append(prism(f"Fin_{'L' if side < 0 else 'R'}{j}_{k_:02d}", "fin", xa, xb, yy, yy + fw, zf, t["z_top"]))
                    yy += per
                    k_ += 1
            info.setdefault("walls", []).append({"tier": j, "x": [x0, x1], "y": [w["y0"], round(y1, 2)], "z_top": t["z_top"],
                                                 "tan_clear_at_end": t["tan_clear"]})
            x_in = x1
    # backdrop (Proof 04 v2): the chamber's far end wall, stepped tiers far behind the word; each tier's top edge is
    # placed by its elevation from C (tan_top above the word top 0.211), so at the hero the word stands in front of it
    # with a band of sky above; optional vertical fins in I-stem modules (x module_mult) give scale
    if "backdrop" in env:
        bd = env["backdrop"]
        m = bd.get("module_m", 4.3) * bd.get("module_mult", 4)
        for j, t in enumerate(bd["tiers"]):
            zt = C[2] + t["tan_top"] * (t["y0"] - C[1])
            solids.append(prism(f"Backdrop_{j}", "backdrop", -t["half_w"], t["half_w"], t["y0"], t["y1"], zf, zt))
            if bd.get("fins"):
                xx = -t["half_w"] + m
                k_ = 0
                while xx + m <= t["half_w"]:
                    solids.append(prism(f"BdFin_{j}_{k_:02d}", "fin", xx, xx + m, t["y0"] - bd["fins"]["depth"], t["y0"], zf, zt))
                    xx += bd["fins"]["period_mult"] * m
                    k_ += 1
            info.setdefault("backdrop", []).append({"tier": j, "y": [t["y0"], t["y1"]], "z_top": round(zt, 2), "tan_top_from_C": t["tan_top"]})
    # flanks (Proof 04 v2): distant stepped masses on both sides, always outside the word as seen from C (inner face at
    # |tan| >= tan_in at the tier's far end), tops placed by elevation from C; the word sits against sky in the notch
    if "flanks" in env:
        fl = env["flanks"]
        m = fl.get("module_m", 4.3) * fl.get("module_mult", 4)
        for j, t in enumerate(fl["tiers"]):
            xin = t["tan_in"] * (t["y1"] - C[1])
            zt = C[2] + t["tan_top"] * (t["y0"] - C[1])
            for side in (-1, 1):
                xa, xb = sorted((side * xin, side * (xin + t["width"])))
                solids.append(prism(f"Flank_{'L' if side < 0 else 'R'}{j}", "flank", xa, xb, t["y0"], t["y1"], zf, zt))
                if fl.get("fins"):
                    xx, k_ = xin + m / 2, 0
                    while xx + m <= xin + t["width"]:
                        a_, b_ = sorted((side * xx, side * (xx + m)))
                        solids.append(prism(f"FlFin_{'L' if side < 0 else 'R'}{j}_{k_:02d}", "fin", a_, b_, t["y0"] - fl["fins"]["depth"],
                                            t["y0"], zf, zt))
                        xx += fl["fins"]["period_mult"] * m
                        k_ += 1
            info.setdefault("flanks", []).append({"tier": j, "y": [t["y0"], t["y1"]], "x_in": round(xin, 1), "z_top": round(zt, 1)})
    if "rearmass" in env:
        r = env["rearmass"]
        solids.append(prism("RearMass", "rearmass", r["x"][0], r["x"][1], r["y"], r["y"] + r.get("depth", 200.0),
                            zf, r["z_top"]))
    return solids, info


def surface_points(solids, step=4.0):
    """Points on every face (for drawing); clearance uses signed_distance."""
    pts = []
    for s in solids:
        P = np.array(s["corners"], float)
        for f in FACES:
            a, b, c, d = P[list(f)]
            la, lb = np.linalg.norm(b - a), np.linalg.norm(d - a)
            nu, nv = max(2, int(la / step) + 1), max(2, int(lb / step) + 1)
            for u in np.linspace(0, 1, min(nu, 60)):
                for v in np.linspace(0, 1, min(nv, 60)):
                    pts.append(a * (1 - u) * (1 - v) + b * u * (1 - v) + c * u * v + d * (1 - u) * v)
    return np.array(pts, float)


def clearance(points, solids, floor_z=None):
    pts = np.asarray(points, float)
    best = np.full(len(pts), np.inf)
    for s in solids:
        best = np.minimum(best, signed_distance(pts, s["corners"]))
    if floor_z is not None:
        best = np.minimum(best, pts[:, 2] - floor_z)
    return best
