"""Are v13's two new plan_qc fails (PLAN-COMB-EVEN 0.829 at f270, PLAN-ROLL-COVER 0.7176 at f224) caused by the
light packets dimming the strands below the checks' luma > 40 threshold, or by the geometry?
Test: the same frames rendered by the same script with the packets off (SF_PLAN_SET COMB_PULSE_A 0, diag/nopk,
diag/nopk.log). plan_qc.v10_checks is run unchanged on one frame at a time, from v13's frames and from nopk's.
Run from productions/micaf_ident01/scripts:
PYTHONPATH=. python3 ../stages/blocking/v13/diag/check_fails.py ../stages/blocking/v13 > ../stages/blocking/v13/diag/check_fails.txt
"""
import sys, json, pathlib, shutil, tempfile, os
import numpy as np
from PIL import Image
import plan_qc as Q

vd = pathlib.Path(sys.argv[1]).resolve()
tA = json.load(open(vd / "track_A.json"))
res = tA["resolution"]
FR = [160, 166, 172, 201, 207, 213, 219, 224, 231, 262, 268]


class Rep:
    def __init__(self):
        self.c = {}

    def check(self, name, val, op, lim, txt=""):
        self.c[name] = val

    def note(self, *a, **k):
        pass


def run(src, f, tmp):
    d = pathlib.Path(tmp) / "v"
    if d.exists():
        shutil.rmtree(d)
    (d / "frames").mkdir(parents=True)
    for n in ("track_A.json", "track_B.json", "blocking_log.json"):
        os.symlink(vd / n, d / n)
    os.symlink(src / f"f{f:04d}.png", d / "frames" / f"f{f:04d}.png")
    r = Rep()
    try:
        Q.v10_checks(r, d, tA, res)
    except Exception as e:  # a check that needs other frames
        r.c["error"] = repr(e)[:80]
    return r.c


def lit_share(src, f, thr):
    a = np.asarray(Image.open(src / f"f{f:04d}.png").convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    return float((Y > thr).mean())


with tempfile.TemporaryDirectory() as tmp:
    print("frame | v13 (packets on): COMB-EVEN CV, ROLL-COVER | nopk (packets off, same script): COMB-EVEN CV, ROLL-COVER"
          " | lit share of the frame > 40: v13, nopk")
    for f in FR:
        a = run(vd / "frames", f, tmp)
        b = run(vd / "diag" / "nopk" / "frames", f, tmp)
        ev = lambda c: "-" if "PLAN-COMB-EVEN" not in c else f"{c['PLAN-COMB-EVEN']:.3f}"
        rc = lambda c: "-" if "PLAN-ROLL-COVER" not in c else f"{c['PLAN-ROLL-COVER']:.4f}"
        err = "".join(f" [{c['error']}]" for c in (a, b) if "error" in c)
        print(f"f{f} | {ev(a):>6s} {rc(a):>7s} | {ev(b):>6s} {rc(b):>7s} | "
              f"{lit_share(vd / 'frames', f, 40):.3f} {lit_share(vd / 'diag' / 'nopk' / 'frames', f, 40):.3f}{err}")
    print("\n'-' = the check does not run on that frame (COMB-EVEN skips the tunnel f190-246 and odd frames).")
