"""Unit tests for the supplement-C QC scripts on synthetic data (no Blender,
no client material): letter_qc, view_qc, transform_qc. Each check must
PASS on a known-good case and FAIL on the defect it was written for.

    python3 -m unittest discover -s .claude/skills/studio-identity-typography/tests -v
"""
import json
import pathlib
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import letter_qc as LQ  # noqa: E402
import transform_qc as TQ  # noqa: E402
import view_qc as VQ  # noqa: E402
from starframe.testing import make_track  # noqa: E402


def _ids(rep):
    return {c["id"]: c["passed"] for c in rep.checks}


def _bezier(p0, p1, p2, p3, s):
    return ((1 - s) ** 3) * p0 + 3 * ((1 - s) ** 2) * s * p1 + 3 * (1 - s) * s * s * p2 + s ** 3 * p3


class LetterQC(unittest.TestCase):
    N, H = 100, 0.2
    FINALS = {"A": np.array([-0.1, 0.0, 1.0]), "B": np.array([0.1, 0.0, 1.0])}
    TIMES = {"A": (5, 45), "B": (10, 50)}

    CAM = np.array([0.0, -5.0, 1.0])

    def _track(self, d, good=True, depth=2.0, gate=(5.5, 1.2), mode="ray"):
        """good + mode "ray": the v5 design (start on the camera ray through the seat, per-letter
        light-up over 10 frames). good + mode "gate": the v2-v4 design (offset start, depth gate)."""
        objs, targets, vis = {}, {}, {}
        for name, T in self.FINALS.items():
            f0, f1 = self.TIMES[name]
            P0 = T + np.array([0.3, depth if good else 0.3, 0.02])
            ray = (T - self.CAM) / np.linalg.norm(T - self.CAM)
            pos = []
            for f in range(1, self.N + 1):
                t = 0.0 if f <= f0 else 1.0 if f >= f1 else (f - f0) / (f1 - f0)
                if good and mode == "ray":
                    u = 1 - (1 - t) ** 3
                    pos.append(T + (1 - u) ** 3 * ray * 3.0 + np.array([0, 0, 3 * (1 - u) * u * u * 0.04 * self.H]))
                elif good:    # seat path: depth done early, last tangent straight down, decelerating
                    u = 1 - (1 - t) ** 3
                    P1 = P0 + np.array([0.5, 1.0, 0.0]) * (T - P0)
                    pos.append(_bezier(P0, P1, T + np.array([0, 0, 0.04 * self.H]), T, u))
                else:         # straight along the view axis, linear, overshoots the seat and springs back
                    over = 0.03 * np.sin(np.pi * (t - 0.8) / 0.2) if t > 0.8 else 0.0   # passes the seat by ~5 mm
                    pos.append(T + np.array([0.0, (1 - t) * 0.3 - over, 0.0]))
            M = np.eye(4)
            M[:3, 3] = T
            targets[name] = M.ravel().tolist()
            objs[name] = {"pos": pos, "min_z": [p[2] - 0.05 for p in pos]}
            vis[name] = [0.0 if f <= f0 else min(1.0, (f - f0) / 10.0) for f in range(1, self.N + 1)]
        extra = {"targets": targets, "height_m": self.H, "words": {"W": ["A", "B"]},
                 "letters": {n: {"word": "W", "f0": self.TIMES[n][0], "f1": self.TIMES[n][1]} for n in self.FINALS}}
        if good and mode == "ray":
            extra["visibility"] = vis
        elif good:
            extra["depth_gate"] = {"density": gate[0], "y_near": gate[1]}
        cam = {"Camera": {"pos": [(0, -5, 1)] * self.N, "aim": [(0, 0, 1)] * self.N, "lens": 85.0}}
        return make_track(str(pathlib.Path(d) / "track.json"), cameras=cam, objects=objs, resolution=(480, 270),
                          extra=extra)

    def test_good_passes_bad_fails(self):
        with tempfile.TemporaryDirectory() as d:
            rg = LQ.run(self._track(d, True), str(pathlib.Path(d) / "good"))
            self.assertTrue(rg.passed, [c for c in rg.checks if not c["passed"]])
            rb = LQ.run(self._track(d, False), str(pathlib.Path(d) / "bad"))
            ids = _ids(rb)
            self.assertFalse(rb.passed)
            for cid in ("LA-SEAT-DIRECTION", "LA-LANDING-DEPTH", "LA-OVERSHOOT", "LA-PREROLL"):
                self.assertFalse(ids[cid], cid)

    def test_depth_hidden_behind_gate_fails_visible_growth(self):
        """v2 regression: the depth move happened behind the gate (a 'sideways type-on')."""
        with tempfile.TemporaryDirectory() as d:
            r = LQ.run(self._track(d, True, depth=0.3, gate=(15.0, 0.01), mode="gate"), str(pathlib.Path(d) / "hidden"))
            self.assertFalse(_ids(r)["LA-VISIBLE-GROWTH"])

    def test_offset_start_slides_and_gate_pops(self):
        """v3/v4 regression: offset starts slide across the screen and a thin gate pops letters on."""
        with tempfile.TemporaryDirectory() as d:
            r = LQ.run(self._track(d, True, depth=2.0, gate=(15.0, 1.2), mode="gate"), str(pathlib.Path(d) / "offset"))
            ids = _ids(r)
            self.assertFalse(ids["LA-EMERGE"])
            self.assertFalse(ids["LA-SLIDE"])


def _save_rgba(path, rgb_mask_pairs, size=(240, 135)):
    a = np.zeros((size[1], size[0], 4), np.uint8)
    for color, m in rgb_mask_pairs:
        a[m, :3] = color
        a[m, 3] = 255
    Image.fromarray(a, "RGBA").save(path)


class ViewQC(unittest.TestCase):
    def _views(self, d, leak=0.0, empty=False):
        W, Hh = 240, 135
        yy, xx = np.mgrid[0:Hh, 0:W]
        shape = (xx > 80) & (xx < 150) & (yy > 30) & (yy < 110) & ~((xx > 80) & (xx < 100) & (yy > 30) & (yy < 60))
        rear = shape[:, ::-1]
        if empty:
            for y in (0, 35, 90, 180):
                Image.fromarray(np.zeros((Hh, W, 3), np.uint8), "RGB").save(f"{d}/classes_yaw{y:03d}.png")
            return
        front = [((255, 0, 0), shape)]
        if leak:
            ring = (xx > 78) & (xx < 152) & (yy > 28) & (yy < 112) & ~shape
            front = [((0, 255, 0), ring), ((255, 0, 0), shape)]
        _save_rgba(f"{d}/classes_yaw000.png", front)
        _save_rgba(f"{d}/classes_yaw180.png", [((0, 0, 255), rear)])
        tq_front = (xx > 80) & (xx < 135) & (yy > 30) & (yy < 110)
        tq_wall = (xx >= 135) & (xx < 150) & (yy > 30) & (yy < 110)
        _save_rgba(f"{d}/classes_yaw035.png", [((255, 0, 0), tq_front), ((0, 255, 0), tq_wall)])
        _save_rgba(f"{d}/classes_yaw090.png", [((0, 255, 0), (xx > 110) & (xx < 122) & (yy > 30) & (yy < 110))])

    def test_good_passes(self):
        with tempfile.TemporaryDirectory() as d:
            self._views(d)
            r = VQ.run(d, d + "/qc")
            self.assertTrue(r.passed, [c for c in r.checks if not c["passed"]])

    def test_wall_leak_fails(self):
        with tempfile.TemporaryDirectory() as d:
            self._views(d, leak=1.0)
            self.assertFalse(_ids(VQ.run(d, d + "/qc"))["VIEW-FRONT-WALLS"])

    def test_empty_views_fail_coverage(self):
        """v1 regression: blank RGB renders passed VIEW-SIDE-PROFILE."""
        with tempfile.TemporaryDirectory() as d:
            self._views(d, empty=True)
            r = VQ.run(d, d + "/qc")
            self.assertFalse(r.passed)
            self.assertFalse(_ids(r)["VIEW-COVERAGE"])


class TransformQC(unittest.TestCase):
    N, W, Hh = 140, 160, 90

    def _clip(self, d, flash=False):
        yy, xx = np.mgrid[0:self.Hh, 0:self.W]
        m = (xx > 72) & (xx < 88) & (yy > 39) & (yy < 51)          # ~1.3 % of the frame
        Image.fromarray((m * 255).astype(np.uint8), "L").save(f"{d}/mask.png")
        fr = pathlib.Path(d) / "frames"
        fr.mkdir()
        sol = {}
        for f in range(1, self.N + 1):
            s = float(np.clip((f - 10) / 72.0, 0, 1))
            sol[str(f)] = s
            v = 0.2 + 0.4 * s
            if flash and f in (50, 51):
                v = 1.0
            a = np.full((self.Hh, self.W, 3), 0.02)
            a[m] = v
            Image.fromarray((a * 255).round().astype(np.uint8), "RGB").save(fr / f"f{f:04d}.png")
        extra = {"fx": {"tracks": {"solid_share": sol}, "solid_fraction": sol, "u_range": [0, 1]}}
        objs = {"Obj": {"pos": [(0, 0, 1)] * self.N}}
        return str(fr), make_track(f"{d}/track.json", objects=objs, extra=extra)

    def test_good_passes(self):
        with tempfile.TemporaryDirectory() as d:
            fr, tr = self._clip(d)
            r = TQ.run(fr, tr, d + "/qc", mask=d + "/mask.png")
            self.assertTrue(r.passed, [c for c in r.checks if not c["passed"]])

    def test_small_subject_flash_caught_only_in_subject_region(self):
        """The frame-wide check misses a flash on a small subject; the subject check catches it."""
        with tempfile.TemporaryDirectory() as d:
            fr, tr = self._clip(d, flash=True)
            ids = _ids(TQ.run(fr, tr, d + "/qc", mask=d + "/mask.png"))
            self.assertTrue(ids["TX-FLASH"])
            self.assertFalse(ids["TX-FLASH-SUBJECT"])


if __name__ == "__main__":
    unittest.main()
