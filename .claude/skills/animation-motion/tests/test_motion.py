"""Unit tests: easing exactness, water onset timing, contact_qc verdicts.

    python3 -m unittest discover -s .claude/skills/animation-motion/tests -v
"""
import json
import math
import pathlib
import sys
import tempfile
import unittest

import numpy as np

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import contact_qc  # noqa: E402
import motion_plan as MP  # noqa: E402
import water as W  # noqa: E402
from starframe import easing as E  # noqa: E402
from starframe import testing as T  # noqa: E402


class Easing(unittest.TestCase):
    def test_min_jerk_endpoints(self):
        self.assertEqual(E.min_jerk(0.0), 0.0)
        self.assertEqual(E.min_jerk(1.0), 1.0)
        self.assertAlmostEqual(E.min_jerk(0.5), 0.5)

    def test_spring_overshoot_exact(self):
        for want in (0.02, 0.05, 0.10):
            omega, zeta = E.spring_for(want, 0.6)
            self.assertAlmostEqual(E.spring_peak(omega, zeta)[1] - 1.0, want, places=3)

    def test_spring_follow_lands_exactly(self):
        out = E.spring_follow(lambda t: E.min_jerk(t / 2.0), 72, fps=24, omega=12, zeta=0.55)
        self.assertAlmostEqual(out[-1], 1.0, places=9)

    def test_stagger_accelerando_shrinks(self):
        s = MP.stagger(5, 10, 8, rhythm="accelerando", accel=0.85)
        gaps = np.diff(s)
        self.assertTrue(all(gaps[i] >= gaps[i + 1] for i in range(len(gaps) - 1)), s)


class Water(unittest.TestCase):
    plan = {"fps": 24.0, "params": {"swell_amp": 0.0}, "contacts": [{"frame": 40, "x": 0.0, "y": 0.0, "strength": 1.0}]}

    def test_still_before_onset_moving_on_contact_frame(self):
        self.assertEqual(float(W.height(0.0, 0.0, 39, self.plan)), 0.0)
        self.assertLess(float(W.height(0.0, 0.0, 40, self.plan)), -0.002)   # crater already forming

    def test_ring_travels_outward(self):
        def crest(f):
            r = np.linspace(0.05, 4.0, 400)
            h = np.array([float(W.height(x, 0.0, f, self.plan)) for x in r])
            return r[int(np.argmax(h))]
        self.assertGreater(crest(64), crest(52))


def contact_track(path, touch_gap=0.0, ripple_delay=0, momentum=0.10):
    """Object skims at frame 30: lowest point at the surface + touch_gap."""
    fps, n, c = 24.0, 60, 30
    xs, zs, x = [], [], -3.0
    for f in range(1, n + 1):
        v = 4.0 * (1 - momentum * E.smoothstep(E.clamp01((f - c) / 2.0)))
        x += v / fps
        L = (1 - ((f - 1) / (c - 1)) ** 2) * 0.8 if f <= c else 4 * 0.25 * ((f - c) / 30) * (1 - (f - c) / 30)
        xs.append(x)
        zs.append(L + touch_gap)
    low = [[xs[i], 0.0, zs[i]] for i in range(n)]
    plan = {"fps": fps, "params": {"swell_amp": 0.0},
            "contacts": [{"frame": c + ripple_delay, "x": xs[c - 1], "y": 0.0, "strength": 1.0}]}
    # disable the crater so the synthetic touch sits exactly on the surface
    plan["params"]["crater"] = 0.0
    plan["params"]["amp"] = 0.0
    T.make_track(path, fps=fps, objects={"Emblem": {"pos": [(xs[i], 0.0, zs[i] + 0.05) for i in range(n)]}},
                 extra={"water": plan, "lowest": {"Emblem": low}, "planned_contacts": [c]})
    return path


class ContactQC(unittest.TestCase):
    def verdicts(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            t = contact_track(str(pathlib.Path(d) / "t.json"), **kw)
            out = str(pathlib.Path(d) / "qc")
            r = contact_qc.run(t, "Emblem", out)
            with open(out + ".json") as fh:
                return r.passed, {c["id"].split("@")[0]: c["passed"] for c in json.load(fh)["checks"]}

    def test_good_contact_passes(self):
        ok, c = self.verdicts()
        self.assertTrue(ok, c)

    def test_hover_fails(self):
        ok, c = self.verdicts(touch_gap=0.06)
        self.assertFalse(c["CONTACT-TOUCH:0"])
        self.assertFalse(c["CONTACT-MEASURED"])

    def test_late_ripple_fails(self):
        ok, c = self.verdicts(ripple_delay=4)
        self.assertFalse(c["RIPPLE-SYNC-TIME:0"])

    def test_no_momentum_loss_fails(self):
        ok, c = self.verdicts(momentum=0.0)
        self.assertFalse(c["CONTACT-MOMENTUM:0"])


if __name__ == "__main__":
    unittest.main()
