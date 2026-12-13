"""Analytic water surface for contact choreography (pure numpy; no Blender).

The SAME function drives the Blender water mesh and the QC, so "did the
water react exactly when and where the object touched it" is measurable.

h(x, y, t) = window * swell(x, y, t) + sum over contacts of strength * (
             amp * ring_packet + crater )

ring_packet  a damped wave packet whose crest travels outward at speed c
             (practice values for a ~1 m emblem: c 1.1 m/s, wavelength 0.45 m),
             amplitude decays with time (tau) and spreads with radius
crater       the dent the object pushes into the surface, recovering in
             crater_tau seconds
Onset is smooth (1 - exp(-dt/rise)), starting half a frame BEFORE the
contact frame, so the water is already moving on the frame of contact
(a ripple that starts after the contact reads as a separate event).
Time convention: t = (frame - 1) / fps.
"""
import math

import numpy as np

DEFAULT = {
    "c": 1.1, "wavelength": 0.45, "sigma": 0.45, "tau": 1.1, "amp": 0.045, "spread_r0": 0.6,
    "crater": 0.06, "crater_r": 0.35, "crater_tau": 0.25, "rise": 0.05,
    "swell_amp": 0.02, "swell_len": 7.0, "swell_dir": 0.5,
}


def t_of(frame, fps):
    return (frame - 1) / fps


def onset_time(contact_frame, fps):
    return (contact_frame - 1.5) / fps


def swell(x, y, t, p=DEFAULT):
    k = 2 * math.pi / p["swell_len"]
    w = math.sqrt(9.81 * k)                      # deep-water dispersion
    ux, uy = math.cos(p["swell_dir"]), math.sin(p["swell_dir"])
    a = p["swell_amp"]
    return a * np.sin(k * (x * ux + y * uy) - w * t) + 0.5 * a * np.sin(1.7 * k * (x * uy - y * ux) - 1.3 * w * t + 1.0)


def contact_field(x, y, t, src, p=DEFAULT, fps=24.0):
    dt = t - onset_time(src["frame"], fps)
    if np.isscalar(dt) and dt <= 0:
        return 0.0 * x
    dt = max(dt, 0.0)
    r = np.hypot(x - src["x"], y - src["y"])
    on = 1.0 - math.exp(-dt / p["rise"])
    front = p["c"] * dt
    k = 2 * math.pi / p["wavelength"]
    ring = (np.exp(-((r - front) / p["sigma"]) ** 2) * np.cos(k * (r - front))
            * math.exp(-dt / p["tau"]) / np.sqrt(1.0 + r / p["spread_r0"]))
    crater = -p["crater"] * np.exp(-(r / p["crater_r"]) ** 2) * math.exp(-dt / p["crater_tau"])
    return src.get("strength", 1.0) * on * (p["amp"] * ring + crater)


def height(x, y, frame, plan, window=None):
    """Surface height at (x, y) (scalars or arrays) on `frame` for a plan
    {"fps", "params", "contacts": [{"frame", "x", "y", "strength"}]}."""
    p = dict(DEFAULT, **plan.get("params", {}))
    fps = plan.get("fps", 24.0)
    t = t_of(frame, fps)
    h = swell(x, y, t, p) * (1.0 if window is None else window)
    for src in plan.get("contacts", []):
        h = h + contact_field(x, y, t, src, p, fps)
    return h


def edge_window(x, y, xr, yr, margin=3.0):
    """1 inside, 0 at the grid edge (lets a detailed grid meet a flat far plane)."""
    wx = np.clip(np.minimum(x - xr[0], xr[1] - x) / margin, 0, 1)
    wy = np.clip(np.minimum(y - yr[0], yr[1] - y) / margin, 0, 1)
    s = lambda u: u * u * (3 - 2 * u)  # noqa: E731
    return s(wx) * s(wy)
