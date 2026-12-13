"""Direction E blocking proof: per-frame post (system python 3.9, numpy, Pillow, SciPy).

    python3 scripts/blocking_e_post.py stages/blocking/E_v01 [--frames 1,97] [--every 2 --offset 1]

For each rendered frame (raw/F####.png + depth + beams, written by scripts/blocking_e.py):
  1. the 2D beam pass: the board's own sb_e_beams.draw(), unchanged (exact rays, depth-occluded, frustum-clipped);
  2. the flash veil (DESIGNED look, MEASURED timing): while the lens is near the first mirror's reflected ray, a warm
     white veil V = exp(-(psi / 1.6 deg)^2), psi being the exact angle between that ray and the lens (plan.json);
     after the hidden cut at 4.0 s it holds white for 2 frames and decays with a 0.2 s time constant (about 0.7 s
     back, the study's white-out return). Screen blend in display space;
  3. the fade up from black over 0-0.6 s (display-linear, min-jerk).
Writes frames/f####.png and post_log.json.
"""
import json
import math
import pathlib
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "storyboard" / "scripts"))
import sb_e_beams as B  # noqa: E402

FPS = 24
VEIL_RGB = np.array([1.0, 0.955, 0.885])    # warm white (display)
PSI0 = 1.6
T_CUT = 4.0
HOLD = 2                                    # frames held white after the cut
TAU = 0.2                                   # s


def mj(u):
    u = max(0.0, min(1.0, u))
    return u * u * u * (10 - 15 * u + 6 * u * u)


def veil(f, psi):
    t = (f - 1) / FPS
    if t < T_CUT:
        return math.exp(-(psi / PSI0) ** 2) if psi < 30 else 0.0
    t_hold = T_CUT + (HOLD - 1) / FPS
    if t <= t_hold + 1e-9:
        return 1.0
    v = math.exp(-(t - t_hold) / TAU)
    return v * (1.0 - mj((t - 4.55) / 0.35))    # lands on exactly zero by 4.9 s


def fade(f):
    return mj(((f - 1) / FPS) / 0.6)


def main():
    a = sys.argv[1:]
    out = pathlib.Path(a[0]).resolve()
    raw, comp, frames = out / "raw", out / "comp", out / "frames"
    comp.mkdir(exist_ok=True)
    frames.mkdir(exist_ok=True)
    plan = json.load(open(out / "plan.json"))
    psi = {r["f"]: r["psi_deg"] for r in plan["schedule"]}
    have = sorted(int(p.name[1:5]) for p in raw.glob("F????_beams.json"))
    if "--frames" in a:
        sel = {int(x) for x in a[a.index("--frames") + 1].split(",")}
        have = [f for f in have if f in sel]
    if "--every" in a:
        k = int(a[a.index("--every") + 1])
        off = int(a[a.index("--offset") + 1]) if "--offset" in a else 1
        have = [f for f in have if (f - off) % k == 0]
    logp = out / "post_log.json"
    log = json.load(open(logp)) if logp.exists() else {}
    for f in have:
        pid = f"F{f:04d}"
        r = B.draw(raw, pid, comp)
        img = np.asarray(Image.open(comp / f"{pid}.png").convert("RGB"), dtype=np.float64) / 255.0
        v = veil(f, psi[f])
        if v > 0:
            img = 1.0 - (1.0 - img) * (1.0 - v * VEIL_RGB[None, None, :])
        k = fade(f)
        if k < 1.0:
            img = img * k
        Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)).save(frames / f"f{f:04d}.png")
        r.update(veil=round(v, 4), fade=round(k, 4))
        log[str(f)] = r
        print("SF_POST", f, r, flush=True)
    json.dump(log, open(logp, "w"), indent=1)


if __name__ == "__main__":
    main()
