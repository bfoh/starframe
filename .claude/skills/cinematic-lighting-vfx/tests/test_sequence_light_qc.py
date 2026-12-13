"""sequence_light_qc: a lit, unclipped turn passes; a clipped frame, a dark turn and a
light still changing in the hold each fail their own check (synthetic frames)."""
import pathlib
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import sequence_light_qc as SQ  # noqa: E402


def _ids(rep):
    return {c["id"]: c["passed"] for c in rep.to_dict()["checks"]}


def _frames(d, values, clip_frame=None):
    """values[i] = subject brightness of frame i+1 (a 40x30 block on black, 160x90 frame)."""
    for i, v in enumerate(values):
        a = np.zeros((90, 160, 3), np.uint8)
        a[30:60, 60:100] = (int(255 * v), int(200 * v), int(90 * v))
        if clip_frame == i + 1:
            a[30:60, 60:100] = 255
        Image.fromarray(a).save(pathlib.Path(d) / ("f%04d.png" % (i + 1)))


class SequenceLightQC(unittest.TestCase):
    def test_lit_turn_passes(self):
        with tempfile.TemporaryDirectory() as d:
            _frames(d, [0.6] * 30)
            r = SQ.run(d, str(pathlib.Path(d) / "q"), rng=(5, 20), hold_from=21)
            self.assertTrue(r.passed, r.to_dict())

    def test_clipped_frame_fails_clip(self):
        with tempfile.TemporaryDirectory() as d:
            _frames(d, [0.6] * 30, clip_frame=12)
            ids = _ids(SQ.run(d, str(pathlib.Path(d) / "q"), rng=(5, 20)))
            self.assertFalse(ids["SEQ-CLIP"])
            self.assertTrue(ids["SEQ-LEGIBLE"])

    def test_dark_turn_fails_legible(self):
        with tempfile.TemporaryDirectory() as d:
            _frames(d, [0.05] * 20 + [0.6] * 10)      # lit only after the turn (HOME MADE c2 v4)
            ids = _ids(SQ.run(d, str(pathlib.Path(d) / "q"), rng=(5, 20)))
            self.assertFalse(ids["SEQ-LEGIBLE"])
            self.assertTrue(ids["SEQ-CLIP"])

    def test_light_moving_in_hold_fails_settle(self):
        with tempfile.TemporaryDirectory() as d:
            _frames(d, [0.6] * 20 + list(np.linspace(0.6, 0.9, 10)))
            ids = _ids(SQ.run(d, str(pathlib.Path(d) / "q"), hold_from=21))
            self.assertFalse(ids["SEQ-SETTLE"])

    def test_alpha_mask_is_read_as_alpha(self):
        """A render_mask PNG: white subject in ALPHA, RGB nearly black. Read as luminance it
        would be empty (the 15-px HOME MADE reel mask, 20 Nov 2026)."""
        with tempfile.TemporaryDirectory() as d:
            _frames(d, [0.6] * 10)
            m = np.zeros((90, 160, 4), np.uint8)
            m[30:60, 60:100, 3] = 255
            Image.fromarray(m, "RGBA").save(pathlib.Path(d) / "mask.png")
            r = SQ.run(d, str(pathlib.Path(d) / "q"), mask=str(pathlib.Path(d) / "mask.png"))
            self.assertTrue(_ids(r)["SEQ-MASK-AREA"])
            import json
            ser = json.load(open(str(pathlib.Path(d) / "q") + "_series.json"))
            self.assertGreater(ser["subject"][0], 0.3)
            self.assertLess(ser["halo"][0], 0.05)

    def test_empty_mask_fails_area(self):
        with tempfile.TemporaryDirectory() as d:
            _frames(d, [0.6] * 5)
            Image.fromarray(np.zeros((90, 160), np.uint8)).save(pathlib.Path(d) / "mask.png")
            self.assertFalse(_ids(SQ.run(d, str(pathlib.Path(d) / "q"), mask=str(pathlib.Path(d) / "mask.png")))["SEQ-MASK-AREA"])


if __name__ == "__main__":
    unittest.main()
