#!/usr/bin/env python3
"""SIMULATED generation defects for testing the Test C tooling on real pilot frames. NOT Seedance output.

    python3 simulate_plate.py BEAUTY_DIR OUT_DIR

Each frame of the Blender beauty is warped by a slow, smooth displacement field (amplitude 2.5 px, the kind of
'breathing' AI video shows on rigid letters) and its environment is regraded cooler/brighter, to stand in for a
generated plate. Purpose: prove that hybrid_qc catches letter drift and that composite_identity restores the exact
letters. Every output file is named sim_* and the folder carries a SIMULATED.txt notice.
"""
import pathlib
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
(out / "SIMULATED.txt").write_text("Simulated plate for tool testing. NOT Seedance output. Not for review as a creative result.\n")
files = sorted(src.glob("f*.png"))
for i, p in enumerate(files):
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float32) / 255.0
    H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = i / 24.0
    dx = 2.5 * np.sin(2 * np.pi * (yy / 260.0 + 0.35 * t))
    dy = 2.5 * np.sin(2 * np.pi * (xx / 410.0 + 0.27 * t))
    w = np.stack([ndimage.map_coordinates(a[..., c], [yy + dy, xx + dx], order=1, mode="nearest") for c in range(3)], -1)
    w = np.clip(w * np.array([0.96, 1.0, 1.08]) + 0.01, 0, 1)
    Image.fromarray((w * 255 + 0.5).astype(np.uint8)).save(out / f"f{i + 1:04d}.png")
print("SIMULATED", len(files), "frames ->", out)
