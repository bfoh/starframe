#!/usr/bin/env python3
"""Proof 03/04 convergence: exact perspective placement of the five TIPSY letters (system Python).

    python3 conv_layout.py LAYOUT_SPEC.json --out layouts/NAME      -> layout.json, top/side study images

Construction (all exact, no approximation):
  reference word  = Proof 02's coplanar C2 word: fronts on y = 0 (facing -y), base z = 0, cap height H, depth d.
  hero camera C   = (x_C, -D, e), level (heading 0, pitch 0), lens f mm (36 mm sensor, horizontal fit), shift s.
  letter i        : X_world = C + k_i * (Sh_i(X_ref) - C)
                    Sh_i: x' = x + y * tan(theta_i), theta_i = atan((x_ci - x_C) / D)
  * A central homothety about the camera centre leaves every image point unchanged, so from C each letter
    projects exactly onto its reference projection, for any depth factor k_i: the five letters can stand at
    very different depths and sizes and still compose the reference wordmark from C, and only from C.
  * The shear aims each letter's extrusion along the horizontal ray from C to the letter centre, so from C the
    outer side walls lie behind the front face (no "T-arm end face" touching the I, Proof 02 lesson).
  * The shear is horizontal: fronts stay true, upright letters parallel to the image plane; verticals stay
    vertical and horizontals level in the world (upright, straight, non-italic from every viewpoint).
  * Each letter stands on a pier: the same transform applied to a reference box under the letter, extended
    down to the common floor, so the pier tops also align into one baseline from C.
  The single free parameter per letter is k_i (its depth along its own ray): lateral position and scale follow.
  extrusion "cone" (forced-perspective solid): instead of the shear, every point of the letter at reference depth y
  goes to C + k_i (1 + y/D) ((x, 0, z) - C), i.e. the body lies inside the cone of rays from C through the letter
  outline. From C nothing but the front outline is visible, for ANY depth (no inner walls, no arm undersides);
  elsewhere the letter is a long monolith whose cross-section is the letter, flaring by the ray angle (vertical
  walls stay vertical; tops and bottoms slope by atan(half cap / D), 3.8 deg at D = 7.6 H). "depth_gain" g sets the
  reference depth g*D, so the back face is (1 + g) times the front.
Spec: {"name", "H": 20, "ref": letters_world.json, "hero": {"x_H": 0, "dist_H", "height_H", "lens", "shift_y"},
       "depth_H": 0.4, "bevel_H": 0.03, "k": {"T": .., ...}, "pier": {"margin_H": 0.05, "floor_H": -6}}
"""
import argparse
import json
import math
import pathlib

import numpy as np
from PIL import Image, ImageDraw

NAMES = ["T", "I", "P", "S", "Y"]
SENSOR = 36.0


# ------------------------------------------------------------------ camera model (same as p02_camera / Blender)

def cam_basis(heading, pitch):
    """heading from +Y toward +X, pitch up positive (radians). Returns right, up, fwd."""
    fwd = np.array([math.sin(heading) * math.cos(pitch), math.cos(heading) * math.cos(pitch), math.sin(pitch)])
    right = np.array([math.cos(heading), -math.sin(heading), 0.0])
    up = np.cross(right, fwd)
    return right, up, fwd


def project(P, loc, heading, pitch):
    """Points (n,3) -> tan-space (u, v) and forward depth zf. u = x/z, v = y/z (unshifted)."""
    right, up, fwd = cam_basis(heading, pitch)
    rel = np.asarray(P, float) - np.asarray(loc, float)
    zf = rel @ fwd
    with np.errstate(divide="ignore", invalid="ignore"):
        u = (rel @ right) / zf
        v = (rel @ up) / zf
    return u, v, zf


def to_ndc(u, v, lens, shift):
    tanh_ = SENSOR / 2.0 / lens
    tanv_ = tanh_ * 9.0 / 16.0
    return u / tanh_, v / tanv_ - 2.0 * (16.0 / 9.0) * shift


# ------------------------------------------------------------------ layout

def load_ref(path):
    L = json.load(open(path))
    polys = {n: [np.array([[p[0], p[2]] for p in poly], float) for poly in L["outlines"][n]] for n in L["names"]}
    return L, polys


def shear_homothety(C, k, theta):
    """4x4 matrix: X -> C + k (Sh X - C), Sh: x += y tan(theta)."""
    Sh = np.eye(4)
    Sh[0, 1] = math.tan(theta)
    T1, T2, Sc = np.eye(4), np.eye(4), np.eye(4)
    T1[:3, 3] = -np.asarray(C)
    T2[:3, 3] = np.asarray(C)
    Sc[0, 0] = Sc[1, 1] = Sc[2, 2] = k
    return T2 @ Sc @ T1 @ Sh


def apply(M, P):
    P = np.asarray(P, float)
    return (np.c_[P, np.ones(len(P))] @ M.T)[:, :3]


def build(spec):
    H = float(spec.get("H", 20.0))
    L, polys = load_ref(spec["ref"])
    hero = spec["hero"]
    C = np.array([hero.get("x_H", 0.0) * H, -hero["dist_H"] * H, hero["height_H"] * H])
    mode = spec.get("extrusion", "shear")
    d = spec.get("depth_H", 0.40) * H if mode == "shear" else spec.get("depth_gain", 0.5) * hero["dist_H"] * H
    g0 = spec.get("depth_gain", 0.5)
    # Proof 04: per-letter depth gains, or every body reaching a common rear plane (method C, letters grow out of a
    # rear mass): g_i = (y_rear - C_y) / (k_i D) - 1
    gains = {}
    for n_ in NAMES:
        if spec.get("rear_y") is not None:
            gains[n_] = (spec["rear_y"] + hero["dist_H"] * H) / (float(spec["k"][n_]) * hero["dist_H"] * H) - 1.0
        else:
            gains[n_] = float(spec.get("depth_gain_per", {}).get(n_, g0))
    margin = (spec.get("pier") or {}).get("margin_H", 0.05) * H
    floor = (spec.get("pier") or {}).get("floor_H", -6.0) * H
    out = {"name": spec["name"], "H": H, "ref": spec["ref"], "spec": spec,
           "hero": {"loc": C.tolist(), "heading_deg": 0.0, "pitch_deg": 0.0, "lens": hero["lens"],
                    "shift_y": hero.get("shift_y", 0.0)},
           "extrusion": mode, "depth_ref_m": d, "bevel_m": spec.get("bevel_H", 0.03) * H, "floor_z": floor, "letters": {},
           "piers": spec.get("pier") is not None and not (spec.get("pier") or {}).get("off", False)}
    pier_spec = (spec.get("pier") or {})
    for n in NAMES:
        P = np.vstack(polys[n])
        xmin, xmax, zmin, zmax = P[:, 0].min(), P[:, 0].max(), P[:, 1].min(), P[:, 1].max()
        xc = 0.5 * (xmin + xmax)
        # pier x-range: under the whole letter (+margin), or "foot": under the letter's ground contact only
        px0, px1 = xmin - margin, xmax + margin
        if pier_spec.get("mode") == "foot":
            foot = P[P[:, 1] < zmin + 0.05 * H, 0]
            fc_, fw_ = 0.5 * (foot.min() + foot.max()), foot.max() - foot.min()
            w_ = float(np.clip(fw_ + 2 * margin, pier_spec.get("min_width_H", 0.3) * H, pier_spec.get("max_width_H", 0.45) * H))
            px0, px1 = fc_ - w_ / 2, fc_ + w_ / 2
        theta = math.atan2(xc - C[0], -C[1])          # ray from C to the letter centre at y = 0
        k = float(spec["k"][n])
        M = shear_homothety(C, k, theta)
        zb_ref = C[2] + (floor - C[2]) / k
        if mode == "cone":
            gi = gains[n]

            def cone(P3, y=None):
                P3 = np.asarray(P3, float)
                t = 1.0 + (P3[:, 1] if y is None else y) / d * gi
                base = np.c_[P3[:, 0], np.zeros(len(P3)), P3[:, 2]]
                return C + k * t[:, None] * (base - C)
            front = [cone(np.c_[p[:, 0], np.zeros(len(p)), p[:, 1]]) for p in polys[n]]
            back = [cone(np.c_[p[:, 0], np.full(len(p), d), p[:, 1]]) for p in polys[n]]
            mids = [cone(np.c_[p[:, 0], np.full(len(p), d * f), p[:, 1]]) for f in (0.25, 0.5, 0.75) for p in polys[n]]
            box = np.array([[x, y, z] for x in (px0, px1) for y in (0.0, d) for z in (zb_ref, zmin)])
            pier = cone(box)
        else:
            front = [apply(M, np.c_[p[:, 0], np.zeros(len(p)), p[:, 1]]) for p in polys[n]]
            back = [apply(M, np.c_[p[:, 0], np.full(len(p), d), p[:, 1]]) for p in polys[n]]
            mids = []
            # pier: reference box under the letter, bottom chosen so that its transform reaches the floor
            box = np.array([[x, y, z] for x in (px0, px1) for y in (0.0, d) for z in (zb_ref, zmin)])
            pier = apply(M, box)
        fc = apply(M, np.array([[xc, 0.0, 0.5 * (zmin + zmax)]]))[0]
        out["letters"][n] = {
            "k": k, "theta_deg": round(math.degrees(theta), 4), "M": M.tolist(),
            "front_centre_m": fc.round(3).tolist(), "distance_from_hero_m": round(float(np.linalg.norm(fc - C)), 3),
            "cap_height_m": round(k * (zmax - zmin), 3), "width_m": round(k * (xmax - xmin), 3),
            "base_z_m": round(float(C[2] + k * (zmin - C[2])), 3), "top_z_m": round(float(C[2] + k * (zmax - C[2])), 3),
            "depth_m": round(float(np.linalg.norm(back[0].mean(0) - front[0].mean(0))), 3),
            "front_y_m": round(float(front[0][0, 1]), 3), "back_scale": round(float(1 + gains[n]), 4) if mode == "cone" else 1.0,
            "gain": round(float(gains[n]), 6),
            "ref_bbox_m": [xmin, xmax, zmin, zmax], "pier_ref_bottom_m": zb_ref,
            "front_polys": [f.round(4).tolist() for f in front], "back_polys": [b.round(4).tolist() for b in back],
            "mid_polys": [m.round(3).tolist() for m in mids],
            "pier_corners": pier.round(4).tolist()}
    if spec.get("env"):
        import chamber
        out["env"], out["env_info"] = chamber.build_env(out, spec["env"])
    return out


def sample_points(lay, step=3):
    """World points on every solid (fronts, backs, piers) for clearance checks."""
    pts = []
    for n in NAMES:
        L = lay["letters"][n]
        for poly in L["front_polys"] + L["back_polys"] + L.get("mid_polys", []):
            pts.extend(poly[::step])
        if not lay.get("piers", True):
            continue
        c = np.array(L["pier_corners"])
        # pier edges, sampled
        for i in range(8):
            for j in range(i + 1, 8):
                if bin(i ^ j).count("1") == 1:
                    for t in np.linspace(0, 1, 25):
                        pts.append((c[i] * (1 - t) + c[j] * t).tolist())
    return np.array(pts, float)


# ------------------------------------------------------------------ study images (plan and elevation)

def study_images(lay, out_dir, paths=None, scale_px=None):
    """Top view (x-y) and side elevation (y-z), with the hero camera and its rays; optional camera paths."""
    H = lay["H"]
    C = np.array(lay["hero"]["loc"])
    allp = np.vstack([np.array(lay["letters"][n]["pier_corners"]) for n in NAMES] + [C[None]])
    if paths:
        allp = np.vstack([allp] + [np.array(p["loc"]) for p in paths])
    cols = {"T": (230, 90, 70), "I": (240, 200, 80), "P": (110, 200, 120), "S": (90, 160, 240), "Y": (200, 120, 230)}
    out = {}
    for view, (ax, ay, lab) in {"top": (0, 1, "plan: x across, y depth (H)"),
                                "side": (1, 2, "elevation: y depth across, z height (H)")}.items():
        lo, hi = allp[:, [ax, ay]].min(0) - 0.6 * H, allp[:, [ax, ay]].max(0) + 0.6 * H
        W = 1400
        s = (W - 80) / max(hi - lo)
        Hpx = int((hi[1] - lo[1]) * s) + 80
        im = Image.new("RGB", (W, Hpx), (14, 18, 30))
        dr = ImageDraw.Draw(im)

        def px(p):
            return (40 + (p[ax] - lo[0]) * s, Hpx - 40 - (p[ay] - lo[1]) * s)
        # 1-H grid
        for g in np.arange(math.floor(lo[0] / H), math.ceil(hi[0] / H) + 1):
            x = 40 + (g * H - lo[0]) * s
            dr.line([(x, 0), (x, Hpx)], fill=(28, 34, 50))
        for g in np.arange(math.floor(lo[1] / H), math.ceil(hi[1] / H) + 1):
            y = Hpx - 40 - (g * H - lo[1]) * s
            dr.line([(0, y), (W, y)], fill=(28, 34, 50))
        for n in NAMES:
            L = lay["letters"][n]
            pc = np.array(L["pier_corners"])
            if view == "top":
                quad = pc[[0, 2, 6, 4]] if False else None
                # pier footprint (x,y): corners with z = top
                top = pc[pc[:, 2] >= pc[:, 2].max() - 1e-6]
                hull = top[np.argsort(np.arctan2(top[:, 1] - top[:, 1].mean(), top[:, 0] - top[:, 0].mean()))]
                dr.polygon([px(p) for p in hull], outline=(90, 96, 120), fill=(30, 36, 54))
                F, B = np.vstack(L["front_polys"]), np.vstack(L["back_polys"])
                quad = [F[F[:, 0].argmin()], F[F[:, 0].argmax()], B[B[:, 0].argmax()], B[B[:, 0].argmin()]]
                dr.polygon([px(p) for p in quad], outline=cols[n])
                dr.line([px(F[F[:, 0].argmin()]), px(F[F[:, 0].argmax()])], fill=cols[n], width=4)
                fc = np.array(L["front_centre_m"])
                dr.line([px(C), px(fc + (fc - C) * 0.15)], fill=(70, 70, 90))
            else:
                # side: pier and letter as y-z rectangles
                def rect(p0, p1, **kw):
                    a_, b_ = px(p0), px(p1)
                    dr.rectangle([min(a_[0], b_[0]), min(a_[1], b_[1]), max(a_[0], b_[0]), max(a_[1], b_[1])], **kw)
                ys, zs = pc[:, 1], pc[:, 2]
                rect([0, ys.min(), zs.min()], [0, ys.max(), zs.max()], outline=(90, 96, 120), fill=(30, 36, 54))
                fp = np.vstack(L["front_polys"])
                bp = np.vstack(L["back_polys"])
                quad = [[0, fp[:, 1].min(), fp[:, 2].max()], [0, bp[:, 1].max(), bp[:, 2].max()],
                        [0, bp[:, 1].max(), bp[:, 2].min()], [0, fp[:, 1].min(), fp[:, 2].min()]]
                dr.polygon([px(p) for p in quad], outline=cols[n], width=3)
                y0, z0, z1 = fp[:, 1].min(), fp[:, 2].min(), fp[:, 2].max()
                dr.line([px(C), px(np.array([0, y0, z0]))], fill=(60, 60, 80))
                dr.line([px(C), px(np.array([0, y0, z1]))], fill=(60, 60, 80))
            fc = np.array(L["front_centre_m"])
            q = px(fc)
            dr.text((q[0] + 6, q[1] - 16), f"{n} k={L['k']:.2f}", fill=cols[n])
        if paths:
            pcol = [(255, 255, 255), (255, 170, 60), (120, 220, 255)]
            for j, p in enumerate(paths):
                P = np.array(p["loc"])
                dr.line([px(x) for x in P], fill=pcol[j % 3], width=3)
                dr.ellipse([px(P[0])[0] - 5, px(P[0])[1] - 5, px(P[0])[0] + 5, px(P[0])[1] + 5], outline=pcol[j % 3], width=2)
                dr.text((px(P[0])[0] + 8, px(P[0])[1]), f"{p['name']} start", fill=pcol[j % 3])
                for i_, lab_ in p.get("ticks", []):
                    q_ = px(P[i_])
                    dr.ellipse([q_[0] - 3, q_[1] - 3, q_[0] + 3, q_[1] + 3], fill=pcol[j % 3])
                    dr.text((q_[0] + 5, q_[1] + 2), lab_, fill=pcol[j % 3])
        c = px(C)
        dr.ellipse([c[0] - 7, c[1] - 7, c[0] + 7, c[1] + 7], fill=(255, 255, 255))
        dr.text((c[0] + 10, c[1] + 4), "hero viewpoint C", fill=(255, 255, 255))
        dr.text((10, 8), f"{lay['name']}: {lab}; grid = 1 H = {H:.0f} m", fill=(220, 220, 230))
        p = pathlib.Path(out_dir) / f"study_{view}.png"
        im.save(p)
        out[view] = str(p)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    spec = json.load(open(a.spec))
    lay = build(spec)
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    json.dump(lay, open(out / "layout.json", "w"))
    # verification: project every letter front from C and compare with the reference projection
    H = lay["H"]
    C = np.array(lay["hero"]["loc"])
    L, polys = load_ref(spec["ref"])
    err = 0.0
    for n in NAMES:
        for pr, pw in zip(polys[n], lay["letters"][n]["front_polys"]):
            u0, v0, _ = project(np.c_[pr[:, 0], np.zeros(len(pr)), pr[:, 1]], C, 0.0, 0.0)
            u1, v1, _ = project(np.array(pw), C, 0.0, 0.0)
            err = max(err, float(np.abs(u0 - u1).max()), float(np.abs(v0 - v1).max()))
    lay["verify_max_tan_error"] = err
    json.dump(lay, open(out / "layout.json", "w"))
    imgs = study_images(lay, out)
    rows = [{n: {k: lay["letters"][n][k] for k in ("k", "theta_deg", "distance_from_hero_m", "cap_height_m",
                                                    "width_m", "base_z_m", "top_z_m", "depth_m", "front_y_m")}}
            for n in NAMES]
    print(json.dumps({"name": lay["name"], "hero": lay["hero"], "verify_max_tan_error": err, "images": imgs}))
    for r in rows:
        print(json.dumps(r))


if __name__ == "__main__":
    main()
