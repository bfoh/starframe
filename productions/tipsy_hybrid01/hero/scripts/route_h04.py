#!/usr/bin/env python3
"""H04 camera routes for the A -> B -> C motion proof (Director's H04 order, 22 Nov 2026, Part 3). System python.

    python3 route_h04.py M1 --out motion/H04_M1/cam_plan.json

One continuous camera, 28 mm throughout (no zoom), 24 fps; M1 7 s (168 frames), M2 9 s (216 frames).

M1  the H03 route exactly as modelled in diagrams_h03.route() (H03_CONTINUITY_REPORT §3): cubic Hermite A -> B -> C,
    the B tangent along the orbit round the word's centre (b_speed 0.15 x |BC|), heading and pitch Hermite in angle
    (Catmull-Rom rate at B because the pan keeps its direction). Nothing about the path is changed. What M1 adds is
    TIMING, which the still-frame model did not have: the path is re-timed by arc length with quintic segments
    (zero speed and acceleration at A and C, a slow pass through B at 5 m/s = the model's own tangent speed at B
    for a 2.5-3 s segment), A at 0 s, B at 2.5 s, C at 5.5 s, then a 1.5 s hold. The camera's vertical lens shift
    ramps 0 -> C's shift over B -> C.

Writes a per-frame plan: loc, view direction (no roll: world-up), lens, shift_y, plus marks (A/B/C frames) and the
key data, for motion_h04.py (Blender) to bake.
"""
import argparse
import json
import math
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve()
HERO = HERE.parents[1]
FPS = 24
N_FRAMES = 168
LENS = 28.0


def cams_h03():
    out = {}
    for c in "ABC":
        p = json.load(open(HERO / f"renders/H03_{c}_v3/plan.json"))
        cam = p["camera"]
        d = np.array(cam["direction"], float)
        out[c] = {"loc": np.array(cam["location"], float), "dir": d / np.linalg.norm(d),
                  "shift_y": float((cam.get("shift") or [0, 0])[1]), "lens": float(cam["lens"])}
    return out


def heading_pitch(d):
    return math.atan2(d[1], d[0]), math.asin(max(-1.0, min(1.0, d[2])))


def hseg(p0, p1, t0, t1, u):
    h00, h10 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u
    h01, h11 = -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return h00 * p0 + h10 * t0 + h01 * p1 + h11 * t1


def quintic(s0, s1, v0, v1, a0, a1, T, t):
    """Quintic s(t) on [0, T] with position, speed and acceleration given at both ends."""
    M = np.array([[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 2, 0, 0, 0],
                  [1, T, T ** 2, T ** 3, T ** 4, T ** 5], [0, 1, 2 * T, 3 * T ** 2, 4 * T ** 3, 5 * T ** 4],
                  [0, 0, 2, 6 * T, 12 * T ** 2, 20 * T ** 3]], float)
    c = np.linalg.solve(M, np.array([s0, v0, a0, s1, v1, a1], float))
    return sum(c[k] * t ** k for k in range(6))


def m1_geometry(cams, b_speed=0.15, n=2000):
    """diagrams_h03.route() position + orientation, densely sampled per segment (u in [0, 1])."""
    P = [cams[k]["loc"] for k in "ABC"]
    piv = np.array([0.0, 5.0, P[1][2]])
    rb = P[1] - piv
    tb = np.array([rb[1], -rb[0], 0.0])
    tb /= np.linalg.norm(tb)
    L_bc = np.linalg.norm(P[2] - P[1])
    T = [0.8 * (P[1] - P[0]), b_speed * L_bc * tb, 0.5 * L_bc * np.array([-1.0, 0, 0])]
    hp = [heading_pitch(cams[k]["dir"]) for k in "ABC"]
    hd = np.unwrap([h for h, _ in hp])
    pt = np.array([p for _, p in hp])
    same_dir = np.sign(hd[1] - hd[0]) == np.sign(hd[2] - hd[1])
    dh_b = 0.5 * (hd[2] - hd[0]) if same_dir else 0.0
    segs = []
    for si in range(2):
        u = np.linspace(0, 1, n)
        pos = np.array([hseg(P[si], P[si + 1], T[si], T[si + 1], x) for x in u])
        dh0, dh1 = (0.0, dh_b) if si == 0 else (dh_b, 0.0)
        h = hseg(hd[si], hd[si + 1], dh0, dh1, u)
        p_ = hseg(pt[si], pt[si + 1], 0.0, 0.0, u)
        d = np.stack([np.cos(h) * np.cos(p_), np.sin(h) * np.cos(p_), np.sin(p_)], 1)
        s = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(pos, axis=0), axis=1))])
        segs.append({"pos": pos, "dir": d, "s": s})
    return segs


def retime(segs, t_keys, v_keys, shift_c):
    """Arc-length re-timing: quintic s(t) per segment, then hold. Returns per-frame rows."""
    rows = []
    for f in range(1, N_FRAMES + 1):
        t = (f - 1) / FPS
        if t <= t_keys[1]:
            si, t0, t1 = 0, t_keys[0], t_keys[1]
        elif t <= t_keys[2]:
            si, t0, t1 = 1, t_keys[1], t_keys[2]
        else:
            si, t0, t1 = 1, t_keys[1], t_keys[2]
            t = t1
        S = segs[si]
        L = S["s"][-1]
        s = quintic(0.0, L, v_keys[si], v_keys[si + 1], 0.0, 0.0, t1 - t0, t - t0)
        s = min(max(s, 0.0), L)
        i = int(np.searchsorted(S["s"], s))
        i = min(max(i, 1), len(S["s"]) - 1)
        w = (s - S["s"][i - 1]) / max(S["s"][i] - S["s"][i - 1], 1e-9)
        pos = (1 - w) * S["pos"][i - 1] + w * S["pos"][i]
        d = (1 - w) * S["dir"][i - 1] + w * S["dir"][i]
        d /= np.linalg.norm(d)
        uu = (t - t_keys[1]) / (t_keys[2] - t_keys[1]) if si == 1 else 0.0
        uu = min(max(uu, 0.0), 1.0)
        sh = shift_c * (uu ** 3 * (10 - 15 * uu + 6 * uu * uu))
        rows.append({"f": f, "t": round((f - 1) / FPS, 4), "seg": "1" if si == 0 and (f - 1) / FPS <= t_keys[1] else
                     ("2" if (f - 1) / FPS <= t_keys[2] else "hold"), "loc": pos.round(4).tolist(),
                     "dir": d.round(6).tolist(), "lens": LENS, "shift_y": round(sh, 6)})
    return rows


def m2_geometry(cams, apex_el=87.0, r_apex=80.0, pivot=(0.0, 0.0, 8.0), n=2000):
    """M2 (the minimum alternative): A -> apex -> C. Segment 1 rises from A ("crane up and over") to an apex high above
    the word's centre, almost in the front plane, looking down (every front edge-on: the sculpture's plan only).
    Segment 2 is ONE vertical arc round the word's centre down to C (radius 80 -> 82 m, so the word stays the same size
    on screen); all five fronts share the same elevation angle, so they swing into view together. The aim tracks the
    pivot and blends into C's level, shifted framing over the last third."""
    P0 = np.array(pivot)
    A, C = cams["A"]["loc"], cams["C"]["loc"]
    rc = C - P0
    R_C = float(np.linalg.norm(rc))
    th_C = math.atan2(rc[2], -rc[1])
    th_K = math.radians(apex_el)
    K = P0 + r_apex * np.array([0.0, -math.cos(th_K), math.sin(th_K)])
    L1 = float(np.linalg.norm(K - A))
    T_A = 0.6 * L1 * np.array([-0.25, 0.0, 1.0]) / np.linalg.norm([-0.25, 0.0, 1.0])
    T_K = 0.9 * L1 * np.array([0.0, -1.0, 0.0])
    dK = (P0 - K) / np.linalg.norm(P0 - K)
    hA, pA = heading_pitch(cams["A"]["dir"])
    hK, pK = heading_pitch(dK)
    u = np.linspace(0, 1, n)
    pos1 = np.array([hseg(A, K, T_A, T_K, x) for x in u])
    hh = hseg(hA, hK, 0.0, 0.0, u)
    pp = hseg(pA, pK, 0.0, 0.0, u)
    d1 = np.stack([np.cos(hh) * np.cos(pp), np.sin(hh) * np.cos(pp), np.sin(pp)], 1)
    th = th_K + (th_C - th_K) * u
    w = u ** 3 * (10 - 15 * u + 6 * u * u)
    R = r_apex + (R_C - r_apex) * w
    xs = C[0] * w
    pos2 = np.stack([xs + P0[0], P0[1] - R * np.cos(th), P0[2] + R * np.sin(th)], 1)
    look = P0[None] - pos2
    look /= np.linalg.norm(look, axis=1, keepdims=True)
    b = np.clip((u - 0.6) / 0.4, 0, 1)
    b = b ** 3 * (10 - 15 * b + 6 * b * b)
    d2 = (1 - b)[:, None] * look + b[:, None] * cams["C"]["dir"][None]
    d2 /= np.linalg.norm(d2, axis=1, keepdims=True)
    segs = []
    for pos, d in ((pos1, d1), (pos2, d2)):
        s_ = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(pos, axis=0), axis=1))])
        segs.append({"pos": pos, "dir": d, "s": s_})
    return segs, K


def m2b_geometry(cams, apex_el=87.0, r_apex=80.0, pivot=(0.0, 0.0, 8.0), reveal_el=62.0, v_float=15.0, n=3000):
    """M2b = M2 with three changes found by measuring M2 v1 (H04 report):
    1. the arc's aim tracks a point gliding from the pivot to C's aim point (no direction blend: in v1 the blend pitched
       the camera up ahead of the word, adding up to ~20 deg/s at f129);
    2. the rise ends with the arc's own pitch rate (v1: zero rate meeting the orbit rate = CAM-ANG-KICK at the apex);
    3. the arc is split at the reveal elevation so the retime can hold a steady float speed through the reveal.
    Returns three geometric segments: rise (A -> apex), float (apex -> reveal_el), descent (reveal_el -> C)."""
    P0 = np.array(pivot)
    A, C = cams["A"]["loc"], cams["C"]["loc"]
    Caim = C + float(np.linalg.norm(C - P0)) * cams["C"]["dir"]
    rc = C - P0
    R_C = float(np.linalg.norm(rc))
    th_C = math.atan2(rc[2], -rc[1])
    th_K = math.radians(apex_el)
    K = P0 + r_apex * np.array([0.0, -math.cos(th_K), math.sin(th_K)])
    L1 = float(np.linalg.norm(K - A))
    T_A = 0.6 * L1 * np.array([-0.25, 0.0, 1.0]) / np.linalg.norm([-0.25, 0.0, 1.0])
    T_K = 0.9 * L1 * np.array([0.0, -1.0, 0.0])
    dK = (P0 - K) / np.linalg.norm(P0 - K)
    hA, pA = heading_pitch(cams["A"]["dir"])
    hK, pK = heading_pitch(dK)
    u = np.linspace(0, 1, n)
    pos1 = np.array([hseg(A, K, T_A, T_K, x) for x in u])
    hh = hseg(hA, hK, 0.0, 0.0, u)
    pp = hseg(pA, pK, 0.0, float(np.linalg.norm(T_K)) / r_apex, u)    # end pitch rate = orbit rate (rad per unit u)
    d1 = np.stack([np.cos(hh) * np.cos(pp), np.sin(hh) * np.cos(pp), np.sin(pp)], 1)
    th = th_K + (th_C - th_K) * u
    w = u ** 3 * (10 - 15 * u + 6 * u * u)
    R = r_apex + (R_C - r_apex) * w
    pos2 = np.stack([P0[0] + C[0] * w, P0[1] - R * np.cos(th), P0[2] + R * np.sin(th)], 1)
    tgt = P0[None] + w[:, None] * (Caim - P0)[None]
    d2 = tgt - pos2
    d2 /= np.linalg.norm(d2, axis=1, keepdims=True)
    i = int(np.argmin(np.abs(np.degrees(th) - reveal_el)))
    out = []
    for pos, d in ((pos1, d1), (pos2[:i + 1], d2[:i + 1]), (pos2[i:], d2[i:])):
        s_ = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(pos, axis=0), axis=1))])
        out.append({"pos": pos, "dir": d, "s": s_})
    return out, K


def retime_n(segs, t_keys, v_keys, shift_c, shift_from=1):
    """retime() for any number of segments; shift_y ramps (smootherstep) from t_keys[shift_from] to the last key."""
    rows = []
    for f in range(1, N_FRAMES + 1):
        t_real = (f - 1) / FPS
        t = min(t_real, t_keys[-1])
        si = min(int(np.searchsorted(t_keys, t, side="right")) - 1, len(segs) - 1)
        S = segs[si]
        L = S["s"][-1]
        s = quintic(0.0, L, v_keys[si], v_keys[si + 1], 0.0, 0.0, t_keys[si + 1] - t_keys[si], t - t_keys[si])
        s = min(max(s, 0.0), L)
        i = min(max(int(np.searchsorted(S["s"], s)), 1), len(S["s"]) - 1)
        w = (s - S["s"][i - 1]) / max(S["s"][i] - S["s"][i - 1], 1e-9)
        pos = (1 - w) * S["pos"][i - 1] + w * S["pos"][i]
        d = (1 - w) * S["dir"][i - 1] + w * S["dir"][i]
        d /= np.linalg.norm(d)
        uu = min(max((t - t_keys[shift_from]) / (t_keys[-1] - t_keys[shift_from]), 0.0), 1.0)
        sh = shift_c * (uu ** 3 * (10 - 15 * uu + 6 * uu * uu))
        rows.append({"f": f, "t": round(t_real, 4), "seg": str(si + 1) if t_real <= t_keys[-1] else "hold",
                     "loc": pos.round(4).tolist(), "dir": d.round(6).tolist(), "lens": LENS, "shift_y": round(sh, 6)})
    return rows


def build(version):
    global N_FRAMES
    cams = cams_h03()
    if version == "M1":
        segs = m1_geometry(cams)
        t_keys = [0.0, 2.5, 5.5]
        v_keys = [0.0, 5.0, 0.0]
        rows = retime(segs, t_keys, v_keys, cams["C"]["shift_y"])
        desc = ("H03 route as modelled (diagrams_h03.route, b_speed 0.15), re-timed by arc length: A 0 s, B 2.5 s "
                "(5 m/s pass), C 5.5 s, hold to 7.0 s; 28 mm throughout")
        marks = {"A": 1, "B": int(round(t_keys[1] * FPS)) + 1, "C": int(round(t_keys[2] * FPS)) + 1}
        paths = {"AB_m": float(segs[0]["s"][-1]), "BC_m": float(segs[1]["s"][-1])}
    elif version == "M2":
        N_FRAMES = 216              # 9 s: at 7 s this route peaks at 76 m/s and 80 deg/s (route_h04 analysis, H04 report)
        segs, K = m2_geometry(cams)
        t_keys = [0.0, 2.7, 7.0]
        v_keys = [0.0, 3.0, 0.0]    # a near-stop at the apex: the rise arrives with no turn, the arc leaves with none
        rows = retime(segs, t_keys, v_keys, cams["C"]["shift_y"])
        desc = ("Minimum alternative: A (H03 A, unchanged) -> crane up and over to an apex 88 m above the word's centre "
                "(all fronts edge-on) -> one vertical arc round the word's centre down to C (radius 80 -> 82 m); "
                "A 0 s, apex 2.7 s (3 m/s), C 7.0 s, hold to 9.0 s (9 s, not 7 s); 28 mm throughout")
        marks = {"A": 1, "K": int(round(t_keys[1] * FPS)) + 1, "C": int(round(t_keys[2] * FPS)) + 1}
        paths = {"AK_m": float(segs[0]["s"][-1]), "KC_m": float(segs[1]["s"][-1]), "apex": K.round(2).tolist()}
    elif version == "M2b":
        N_FRAMES = 240              # 10 s (9.5 s measured: rise peak 57 deg/s; 10 s: 46 deg/s)
        segs, K = m2b_geometry(cams)
        t_keys = [0.0, 3.0, 5.1, 8.0]
        v_keys = [0.0, 15.0, 15.0, 0.0]
        rows = retime_n(segs, t_keys, v_keys, cams["C"]["shift_y"])
        desc = ("Minimum alternative, retimed: A (H03 A) -> crane up and over to an apex 88 m above the word's centre "
                "(fronts edge-on) -> float over the tipping plan at a steady 15 m/s while the fronts swing into view "
                "(reveal) -> descend the same vertical arc to C and land; A 0 s, apex 3.0 s, reveal end 5.1 s (62 deg), "
                "C 8.0 s, hold to 10.0 s; 28 mm throughout")
        marks = {"A": 1, "K": int(round(t_keys[1] * FPS)) + 1, "R": int(round(t_keys[2] * FPS)) + 1,
                 "C": int(round(t_keys[3] * FPS)) + 1}
        paths = {"rise_m": float(segs[0]["s"][-1]), "float_m": float(segs[1]["s"][-1]),
                 "descent_m": float(segs[2]["s"][-1]), "apex": K.round(2).tolist()}
    else:
        raise SystemExit(f"unknown route {version}")
    return {"name": f"H04_{version}", "description": desc, "fps": FPS, "frames": rows, "marks": marks,
            "path_m": paths, "lens_mm": LENS,
            "keys": {k: {"loc": cams[k]["loc"].tolist(), "dir": cams[k]["dir"].tolist(),
                         "shift_y": cams[k]["shift_y"]} for k in "ABC"}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("version")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    plan = build(a.version)
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    json.dump(plan, open(out, "w"), indent=0)
    P = np.array([r["loc"] for r in plan["frames"]])
    v = np.linalg.norm(np.diff(P, axis=0), axis=1) * FPS
    D = np.array([r["dir"] for r in plan["frames"]])
    w = np.degrees(np.arccos(np.clip((D[1:] * D[:-1]).sum(1), -1, 1))) * FPS
    print(plan["description"])
    print("path", plan["path_m"], "marks", plan["marks"])
    print("peak speed %.1f m/s at f%d; peak turn %.1f deg/s at f%d; monotonic speed>=0: %s"
          % (v.max(), int(v.argmax()) + 2, w.max(), int(w.argmax()) + 2, bool((v >= -1e-9).all())))
