#!/usr/bin/env python3
"""Direction E blocking E_v01: picture measurements (system python + numpy + Pillow).

    python3 scripts/blocking_e_measure.py stages/blocking/E_v01   -> qc/measure.json, qc/measure.md

E-FLASH   the first mirror's ray at the lens (plan.json): psi on the last frames of S1a; the veil per frame (post_log)
E-JOIN    the hidden cut f96 -> f97: mean display level of both frames and mean |dRGB| between them
E-PSE     APPROXIMATE flash count after ITU-R BT.1702's general-flash rule on the frame-average relative luminance
          (a pair of opposing changes >= 0.10 of white, the darker below 0.80; limit 3 in any 1 s). Frame-average only:
          not the 25 %-area rule, not the red-flash rule, not a certified Harding/PSE test.
E-BLACK   first and last frames: mean and max display level
E-LOCK    the lock-up at 16.0 s (f385): world outside the lit M and type (mean, p99); the M's colour against the
          board's E11 (same scene and framing, resized); hue at the M's left and right ends
E-TYPE    when the name is fully readable: the type band's level reaches 90 % of its hold level
E-MOVE    mean |frame difference| (display levels) per shot: a moving shot should keep it >= 5/255... reported, not gated
E-WAVE    beams drawn per frame (render_log): first beam, all 1,247 locked
E-COST    render seconds per frame (render_log) and the post's beam samples
"""
import colorsys
import json
import pathlib
import sys

import numpy as np
from PIL import Image

PROD = pathlib.Path(__file__).resolve().parents[1]
SHOTS = [("S1a", 1, 96), ("S1b", 97, 168), ("S2", 169, 192), ("S3", 193, 432)]


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), dtype=np.float64)


def lin(a):
    a = a / 255.0
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


def Y(a):
    L = lin(a)
    return 0.2126 * L[..., 0] + 0.7152 * L[..., 1] + 0.0722 * L[..., 2]


def hue(rgb):
    h, _, _ = colorsys.rgb_to_hsv(*(np.asarray(rgb) / 255.0))
    return round(h * 360.0, 1)


def main():
    out = pathlib.Path(sys.argv[1]).resolve()
    fr = out / "frames"
    plan = json.load(open(out / "plan.json"))
    post = json.load(open(out / "post_log.json"))
    rlog = json.load(open(out / "render_log.json"))
    N = plan["frames"]
    F = {f: load(fr / f"f{f:04d}.png") for f in range(1, N + 1)}
    R = {}

    sched = {r["f"]: r for r in plan["schedule"]}
    R["E-FLASH"] = dict(lens_at_cut=plan["flash"]["lens_at_cut"], lens_el_deg=plan["flash"]["lens_el_from_mirror_deg"],
                        first_beam_visible_s=plan["flash"]["first_beam_visible_s"],
                        psi_deg={f: sched[f]["psi_deg"] for f in range(92, 97)},
                        psi_at_4s=next(r["psi"] for r in plan["flash"]["psi_rows"] if abs(r["t"] - 4.0) < 1e-6),
                        veil={f: post[str(f)]["veil"] for f in range(93, 112) if str(f) in post},
                        mean_level={f: round(float(F[f].mean()), 1) for f in range(92, 104)})
    d = np.abs(F[96] - F[97])
    R["E-JOIN"] = dict(f96_mean=round(float(F[96].mean()), 1), f97_mean=round(float(F[97].mean()), 1),
                       mean_abs_drgb=round(float(d.mean()), 2), p99_abs_drgb=round(float(np.percentile(d, 99)), 1))

    yy = np.array([float(Y(F[f]).mean()) for f in range(1, N + 1)])
    runs, i = [], 0
    while i < N - 1:
        j = i
        s = np.sign(yy[i + 1] - yy[i])
        while j < N - 1 and np.sign(yy[j + 1] - yy[j]) in (s, 0):
            j += 1
        if abs(yy[j] - yy[i]) >= 0.10 and min(yy[i], yy[j]) < 0.80:
            runs.append(dict(f0=i + 1, f1=j + 1, dy=round(float(yy[j] - yy[i]), 3)))
        i = j if j > i else i + 1
    flashes = [(a["f1"], b["f0"]) for a, b in zip(runs, runs[1:]) if np.sign(a["dy"]) != np.sign(b["dy"])]
    worst = 0
    for f in range(1, N + 1):
        worst = max(worst, sum(1 for a, b in flashes if f <= a < f + 24))
    R["E-PSE"] = dict(transitions=runs, flashes=len(flashes), max_flashes_in_1s=worst, limit=3,
                      passed=worst <= 3, kind="APPROXIMATION (frame-average), not a certified test",
                      y_min=round(float(yy.min()), 4), y_max=round(float(yy.max()), 4))

    R["E-BLACK"] = dict(first_mean=round(float(F[1].mean()), 2), first_max=int(F[1].max()),
                        last_mean=round(float(F[N].mean()), 2), last_max=int(F[N].max()))

    lk = F[385]
    litm = lk.max(axis=2) > 40
    world = lk[~litm]
    e11p = PROD / "storyboard" / "panels_e" / "E11.png"
    lock = dict(world_mean=round(float(world.mean()), 2), world_p99=round(float(np.percentile(world, 99)), 1),
                lit_share=round(float(litm.mean()), 4))
    if e11p.exists():
        e11 = np.asarray(Image.open(e11p).convert("RGB").resize(lk.shape[1::-1], Image.LANCZOS), dtype=np.float64)
        m2 = litm & (e11.max(axis=2) > 40)
        rows = np.nonzero(litm.any(axis=1))[0]
        gaps = np.diff(rows)
        cut = rows[int(np.argmax(gaps))] + 1 if len(gaps) else lk.shape[0]
        mM = m2.copy()
        mM[cut:] = False
        lock.update(m_mean_abs_drgb_vs_E11=round(float(np.abs(lk[mM] - e11[mM]).mean()), 2),
                    m_mask_iou_vs_E11=round(float((litm & (e11.max(axis=2) > 40)).sum()
                                                  / max(1, (litm | (e11.max(axis=2) > 40)).sum())), 4))
        ys, xs = np.nonzero(mM)
        x0, x1 = xs.min(), xs.max()
        band = lambda a, b: lk[mM & (np.arange(lk.shape[1])[None, :] >= a) & (np.arange(lk.shape[1])[None, :] <= b)]
        sat = lambda px: px[(px.max(axis=1) - px.min(axis=1)) > 60]
        L = sat(band(x0, x0 + 3))
        Rr = sat(band(x1 - 3, x1))
        lock.update(hue_left=hue(L.mean(axis=0)) if len(L) else None, hue_right=hue(Rr.mean(axis=0)) if len(Rr) else None,
                    m_bbox=[int(x0), int(ys.min()), int(x1), int(ys.max())])
    R["E-LOCK"] = lock

    # the type band: rows below the M's gap in the lock-up frame
    rows = np.nonzero(litm.any(axis=1))[0]
    gaps = np.diff(rows)
    k = int(np.argmax(gaps))
    t0r, t1r = rows[k] + 1, rows[-1] + 1
    tb = [float(F[f][t0r:t1r].mean()) for f in range(1, N + 1)]
    hold = float(np.median(tb[355:395]))
    f90 = next((f for f in range(300, N + 1) if tb[f - 1] >= 0.9 * hold), None)
    R["E-TYPE"] = dict(band_rows=[int(t0r), int(t1r)], hold_level=round(hold, 2), readable_frame=f90,
                       readable_s=round((f90 - 1) / 24, 3) if f90 else None,
                       readable_share=round((f90 - 1) / 24 / 18.0, 3) if f90 else None)

    mv = {}
    for name, a, b in SHOTS:
        diffs = [float(np.abs(F[f + 1] - F[f]).mean()) for f in range(a, b)]
        mv[name] = dict(mean=round(float(np.mean(diffs)), 2), min=round(float(np.min(diffs)), 2),
                        max=round(float(np.max(diffs)), 2))
    R["E-MOVE"] = mv

    fl = rlog["frames"]
    beams = [fl[str(f)]["beams"] for f in range(1, N + 1) if str(f) in fl]
    secs = [fl[str(f)]["seconds"] for f in range(1, N + 1) if str(f) in fl]
    R["E-WAVE"] = dict(first_frame_with_beams=next((f for f in range(1, N + 1) if fl.get(str(f), {}).get("beams", 0) > 0), None),
                       all_locked_frame=next((f for f in range(1, N + 1) if fl.get(str(f), {}).get("beams", 0) >= 1247), None),
                       beams_at={f: fl[str(f)]["beams"] for f in (85, 97, 121, 145, 169, 193, 241, 265) if str(f) in fl})
    R["E-COST"] = dict(frames=len(secs), render_s_mean=round(float(np.mean(secs)), 2),
                       render_s_max=round(float(np.max(secs)), 2), render_s_total=round(float(np.sum(secs)), 1),
                       res=rlog.get("res"), samples=rlog.get("samples"))

    (out / "qc").mkdir(exist_ok=True)
    json.dump(R, open(out / "qc" / "measure.json", "w"), indent=1)
    lines = ["# Direction E blocking E_v01: measurements (MEASURED unless marked)", ""]
    for k, v in R.items():
        lines.append(f"## {k}")
        lines.append("```")
        lines.append(json.dumps(v, indent=1)[:3000])
        lines.append("```")
    (out / "qc" / "measure.md").write_text("\n".join(lines))
    print(json.dumps({k: (v if k not in ("E-PSE",) else {kk: vv for kk, vv in v.items() if kk != "transitions"})
                      for k, v in R.items()}, indent=1))


if __name__ == "__main__":
    main()
