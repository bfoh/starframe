"""Unit tests for the camera_qc additions of 20 Nov 2026 and camera_plot.

    python3 -m unittest discover -s .claude/skills/cinematography/tests -p 'test_camera_qc_additions.py' -v

  PARALLAX-CROSSING  a truck past a near post warns, past a far wall passes (WARN severity)
  CAM-STEP-JUMP      a frozen (repeated) frame or a teleport fails; an eased dolly passes
  CAM-ANG-KICK floor a fixed-direction move passes (float noise ignored) while a real
                     angular-velocity step on a pan is still caught
  camera_plot        writes the path and speed PNGs, with extra panels when data exist
"""
import json
import pathlib
import sys
import tempfile
import unittest

from PIL import Image

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import camera_plot  # noqa: E402
import camera_qc  # noqa: E402
from starframe import easing as E  # noqa: E402
from starframe import testing as T  # noqa: E402

N = 120


def truck(n=N, dist=6.0):
    """Camera trucks +x with a FIXED view (+y): no rotation at all."""
    pos = [(-dist / 2 + dist * E.cruise_profile(0.3, 0.3)(i / (n - 1)), -6.0, 1.5) for i in range(n)]
    aim = [(p[0], 0.0, 1.5) for p in pos]
    return pos, aim


class Additions(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def qc(self, name, pos, aim, objects=None, **kw):
        t = T.make_track(str(self.d / f"{name}.json"), cameras={"Camera": {"pos": pos, "aim": aim, "lens": 35}},
                         objects=objects or {"Subject": {"pos": [(0.0, 0.0, 1.0)] * len(pos)}})
        rep = camera_qc.run(t, str(self.d / f"{name}_qc"), do_plot=False, **kw)
        return rep, {c["id"]: c for c in rep.checks}, t

    def test_parallax_near_layer_warns_far_layer_passes(self):
        pos, aim = truck()
        objs = {"NearPost": {"pos": [(0.0, -3.0, 1.0)] * N}, "FarWall": {"pos": [(0.0, 40.0, 1.5)] * N}}
        rep, c, _ = self.qc("par_near", pos, aim, objs, static=["NearPost"])
        self.assertFalse(c["PARALLAX-CROSSING"]["passed"])
        self.assertEqual(c["PARALLAX-CROSSING"]["severity"], "warn")
        self.assertTrue(rep.passed)                          # a WARN never fails the report
        rep, c, _ = self.qc("par_far", pos, aim, objs, static=["FarWall"])
        self.assertTrue(c["PARALLAX-CROSSING"]["passed"], c["PARALLAX-CROSSING"]["value"])
        self.assertNotIn("CAM-CROSSING", c)                  # no rotation: the old check is silent here

    def test_parallax_speed_matches_geometry(self):
        """Peak screen speed of a post 3 m in front of a 35 mm camera moving at v:
        v / d / (frame width at 1 m = 36/35) * 100 %W/s (pinhole, derived)."""
        pos, aim = truck()
        objs = {"NearPost": {"pos": [(0.0, -3.0, 1.5)] * N}}
        _, _, t = self.qc("par_geo", pos, aim, objs, static=["NearPost"])
        tr = json.loads(pathlib.Path(t).read_text())
        sp = [v for v in camera_qc.layer_screen_speed(tr, "Camera", "NearPost") if v is not None]
        vmax = 6.0 / (120 / 24.0) / (1 - 0.3)                 # cruise peak speed (m/s)
        expect = vmax / 3.0 / (36.0 / 35.0) * 100
        self.assertAlmostEqual(max(sp), expect, delta=0.03 * expect)

    def test_step_jump_catches_frozen_frame_and_teleport(self):
        pos, aim = truck()
        rep, c, _ = self.qc("smooth", pos, aim)
        self.assertTrue(c["CAM-STEP-JUMP"]["passed"], c["CAM-STEP-JUMP"]["value"])
        frozen = list(pos)
        frozen[60] = frozen[59]                              # a repeated frame at a naive join
        rep, c, _ = self.qc("frozen", frozen, aim)
        self.assertFalse(c["CAM-STEP-JUMP"]["passed"])
        self.assertTrue(any(abs(f - 61) <= 1 for f in c["CAM-STEP-JUMP"]["value"]), c["CAM-STEP-JUMP"]["value"])
        tele = [(p[0] + (0.3 if i >= 60 else 0.0), p[1], p[2]) for i, p in enumerate(pos)]
        rep, c, _ = self.qc("teleport", tele, aim)
        self.assertFalse(c["CAM-STEP-JUMP"]["passed"])

    def test_ang_kick_floor_ignores_noise_keeps_real_kicks(self):
        pos, aim = truck()
        rep, c, _ = self.qc("fixed_dir", pos, aim)
        self.assertTrue(c["CAM-ANG-KICK"]["passed"])
        # a pan whose rate steps from 3 to 9 deg/s at frame 60: still a kick
        aim2, x = [], 0.0
        for i in range(N):
            aim2.append((pos[i][0] + x, 0.0, 1.5))
            x += (0.3 if i < 60 else 0.9) / 24.0 * 6.0
        rep, c, _ = self.qc("pan_step", pos, aim2)
        self.assertFalse(c["CAM-ANG-KICK"]["passed"] and c["CAM-STEP-JUMP"]["passed"] and
                         c["CAM-ACCEL-KICK"]["passed"])
        self.assertFalse(c["CAM-ANG-KICK"]["passed"])


class Plot(unittest.TestCase):
    def test_plot_writes_path_and_speed(self):
        with tempfile.TemporaryDirectory() as d:
            pos, aim = truck()
            n = len(pos)
            extra = {"marks": [61], "framing_h": [0.3 + 0.4 * i / (n - 1) for i in range(n)], "target_frac": 0.7,
                     "focus_distance": [6.0] * n, "fstop": [2.8] * n}
            t = T.make_track(str(pathlib.Path(d) / "t.json"), cameras={"Camera": {"pos": pos, "aim": aim}},
                             objects={"Subject": {"pos": [(0.0, 0.0, 1.0)] * n},
                                      "Post": {"pos": [(1.0, 4.0, 1.0)] * n}}, extra=extra)
            p1, p2 = camera_plot.run(t, str(pathlib.Path(d) / "cam"), subject="Subject", static=["Post"])
            with Image.open(p1) as a, Image.open(p2) as b:
                self.assertEqual(a.size, (1500, 680))
                self.assertEqual(b.size[1], 40 + 170 * 5)      # speed, rotation, framing, focus, static layer
                a = a.convert("RGB")
            # the camera path is drawn: blue pixels exist in the top view
            px = a.load()
            blue = sum(1 for x in range(20, 740, 3) for y in range(50, 660, 3) if px[x, y] == camera_plot.CAM)
            self.assertGreater(blue, 20)


if __name__ == "__main__":
    unittest.main()
