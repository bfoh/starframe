"""v13's new VID-PAN-KICK frames (video_motion on blocking_v13.mp4: [158, 236, 279, 280, 451]; v12 had [199, 419], and
419 + 32 = 451 is the same shot-B frame). Camera A is the same smooth dolly (camera_qc PASS from its track); is the
'kick' the packets moving along the strands? The same global-motion estimate (starframe.media.phase_shift, grey at
width 192, as video_motion) on consecutive PNG frames, v13 against the same frames rendered with the packets off
(diag/nopk_kick, SF_PLAN_SET COMB_PULSE_A 0). The kick indices are 0-based frame-list indices (index i = frame i + 1).
Run from STARFRAME: PYTHONPATH=lib python3 productions/micaf_ident01/stages/blocking/v13/diag/check_kicks.py
"""
import pathlib
import numpy as np
from PIL import Image
from starframe import media

vd = pathlib.Path(__file__).resolve().parents[1]


def grey(p):
    im = Image.open(p).convert("L")
    w = 192
    return np.asarray(im.resize((w, round(im.height * w / im.width)), Image.BILINEAR)).astype(float) / 255.0


print("frame | v13 dx dy peak  %W/s | packets off: dx dy peak  %W/s")
for a, b in ((154, 162), (232, 240), (275, 284)):
    rows = []
    for f in range(a + 1, b + 1):
        r = []
        for d in (vd / "frames", vd / "diag" / "nopk_kick" / "frames"):
            dx, dy, pk = media.phase_shift(grey(d / f"f{f - 1:04d}.png"), grey(d / f"f{f:04d}.png"))
            r.append((dx, dy, pk, np.hypot(dx, dy) / 192 * 100 * 24))
        rows.append((f, r))
        print(f"f{f} | {r[0][0]:+6.2f} {r[0][1]:+6.2f} {r[0][2]:.2f} {r[0][3]:6.1f} | "
              f"{r[1][0]:+6.2f} {r[1][1]:+6.2f} {r[1][2]:.2f} {r[1][3]:6.1f}")
    s13 = np.array([r[0][3] for _, r in rows]); s0 = np.array([r[1][3] for _, r in rows])
    print(f"  f{a + 1}-{b}: largest frame-to-frame change of %W/s: v13 {np.abs(np.diff(s13)).max():.1f}, "
          f"packets off {np.abs(np.diff(s0)).max():.1f}\n")
