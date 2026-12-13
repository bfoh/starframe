"""v14's VID-PAN-KICK (video_motion on blocking_v14.mp4: [154, 195, 199, 236, 276, 451], 0-based frame-list indices:
index i = frame i + 1; v13 had [158, 236, 279, 280, 451]). The same global-motion estimate (starframe.media.phase_shift,
grey at width 192) on consecutive PNG frames, v14 against v13 and against v13 with the packets off where rendered
(v13/diag/nopk_kick). Run from STARFRAME: PYTHONPATH=lib python3 productions/micaf_ident01/stages/blocking/v14/diag/check_kicks.py"""
import pathlib
import numpy as np
from PIL import Image
from starframe import media

v14 = pathlib.Path(__file__).resolve().parents[1]
v13 = v14.parent / "v13"
nopk = v13 / "diag" / "nopk_kick" / "frames"


def grey(p):
    im = Image.open(p).convert("L")
    return np.asarray(im.resize((192, 108), Image.BILINEAR)).astype(float) / 255.0


def pan(d, f):
    if not (d / f"f{f - 1:04d}.png").exists() or not (d / f"f{f:04d}.png").exists():
        return None
    dx, dy, pk = media.phase_shift(grey(d / f"f{f - 1:04d}.png"), grey(d / f"f{f:04d}.png"))
    return dx, dy, pk, np.hypot(dx, dy) / 192 * 100 * 24


print("frame | v14: dx dy peak %W/s | v13 | v13 packets off (where rendered)")
for a, b in ((152, 158), (193, 202), (234, 239), (274, 281)):
    for f in range(a, b + 1):
        cells = []
        for d in (v14 / "frames", v13 / "frames", nopk):
            r = pan(d, f)
            cells.append("-" if r is None else f"{r[0]:+6.2f} {r[1]:+6.2f} {r[2]:.2f} {r[3]:6.1f}")
        print(f"f{f} | " + " | ".join(cells))
    print()
