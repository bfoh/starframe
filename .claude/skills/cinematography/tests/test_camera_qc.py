"""Unit tests: camera_qc catches known defects on synthetic camera tracks.

    python3 -m unittest discover -s .claude/skills/cinematography/tests -v
"""
import json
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

import camera_qc  # noqa: E402
from starframe import easing as E  # noqa: E402
from starframe import testing as T  # noqa: E402


def dolly(n=120, dist=3.0, kick_at=None, roll=0.0, aim_sweep=0.0):
    pos, aim = [], []
    for i in range(n):
        u = E.min_jerk(i / (n - 1))
        x = -dist / 2 + dist * u
        if kick_at is not None and i >= kick_at:
            x += 0.004 * (i - kick_at)          # sudden extra velocity from one frame on
        pos.append((x, -6.0, 1.5))
        aim.append((aim_sweep * (u - 0.5), 0.0, 1.0))
    return pos, aim


def checks(track, **kw):
    with tempfile.TemporaryDirectory() as d:
        out = str(pathlib.Path(d) / "qc")
        camera_qc.run(track, out, **kw)
        with open(out + ".json") as fh:
            return {c["id"]: c for c in json.load(fh)["checks"]}


class CameraQC(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def track(self, name, pos, aim, roll=None, lens=35.0):
        n = len(pos)
        return T.make_track(str(self.d / f"{name}.json"), cameras={"Camera": {"pos": pos, "aim": aim, "lens": lens}},
                            objects={"Subject": {"pos": [(0.0, 0.0, 1.0)] * n}},
                            rolls={"Camera": [roll or 0.0] * n})

    def run_qc(self, t, **kw):
        base = dict(ease_ends=True, subject="Subject", horizon=None, max_roll=0.5, min_crossing=7.0, safe=0.9)
        base.update(kw)
        return checks(t, **{k: v for k, v in base.items()})

    def test_smooth_dolly_passes(self):
        c = self.run_qc(self.track("ok", *dolly()))
        for k in ("CAM-ACCEL-KICK", "CAM-JERK-KICK", "CAM-ROLL", "CAM-EASE-ENDS-START", "CAM-EASE-ENDS-END"):
            self.assertTrue(c[k]["passed"], (k, c[k]["value"]))

    def test_velocity_kick_is_caught(self):
        c = self.run_qc(self.track("kick", *dolly(kick_at=60)))
        self.assertFalse(c["CAM-ACCEL-KICK"]["passed"] and c["CAM-JERK-KICK"]["passed"])
        frames = (c["CAM-ACCEL-KICK"]["value"] or []) + (c["CAM-JERK-KICK"]["value"] or [])
        self.assertTrue(any(abs(f - 61) <= 2 for f in frames), frames)

    def test_roll_is_caught(self):
        c = self.run_qc(self.track("roll", *dolly(), roll=2.0))
        self.assertFalse(c["CAM-ROLL"]["passed"])
        self.assertAlmostEqual(abs(c["CAM-ROLL"]["value"]), 2.0, delta=0.05)

    def test_fast_pan_warns(self):
        pos, aim = dolly(n=48, aim_sweep=40.0)       # aim sweeps 40 m across in 2 s at 6 m distance
        c = self.run_qc(self.track("pan", pos, aim))
        self.assertFalse(c["CAM-CROSSING"]["passed"])
        self.assertEqual(c["CAM-CROSSING"]["severity"], "warn")

    def test_linear_start_fails_ease_ends(self):
        n = 72
        pos = [(-1.5 + 3.0 * i / (n - 1), -6.0, 1.5) for i in range(n)]
        c = self.run_qc(self.track("linear", pos, [(0, 0, 1.0)] * n))
        self.assertFalse(c["CAM-EASE-ENDS-START"]["passed"])


if __name__ == "__main__":
    unittest.main()
