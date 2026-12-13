"""Unit tests: logo tracing round trip, holes, provenance; silhouette compare.

    python3 -m unittest discover -s .claude/skills/studio-identity-typography/tests -v
"""
import hashlib
import json
import pathlib
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import logo_reconstruct as LR  # noqa: E402
import silhouette_compare as SC  # noqa: E402


def make_logo(path, ss=4, shift=0):
    """Anti-aliased test logo: ring (1 hole), 'O'-like block (1 hole), bar."""
    W, H = 640, 360
    im = Image.new("L", (W * ss, H * ss), 0)
    d = ImageDraw.Draw(im)
    s = lambda v: v * ss  # noqa: E731
    d.ellipse([s(60 + shift), s(80), s(260 + shift), s(280)], fill=255)
    d.ellipse([s(100 + shift), s(120), s(220 + shift), s(240)], fill=0)
    d.rectangle([s(300 + shift), s(120), s(400 + shift), s(240)], fill=255)
    d.rectangle([s(330 + shift), s(150), s(370 + shift), s(210)], fill=0)
    d.polygon([(s(430 + shift), s(240)), (s(470 + shift), s(120)), (s(500 + shift), s(120)),
               (s(460 + shift), s(240))], fill=255)
    a = im.resize((W, H), Image.BOX)
    rgba = Image.merge("RGBA", (a, a, a, a))
    rgba.save(path)
    return path


class Trace(unittest.TestCase):
    def test_round_trip_holes_and_provenance(self):
        with tempfile.TemporaryDirectory() as d:
            logo = make_logo(str(pathlib.Path(d) / "logo.png"))
            rep, data = LR.run(logo, str(pathlib.Path(d) / "t"), height_m=1.0)
            self.assertTrue(rep.passed, [c for c in rep.checks if not c["passed"]])
            self.assertEqual(len(data["glyphs"]), 3)
            self.assertEqual(sum(len(g["polys"]) - 1 for g in data["glyphs"]), 2)   # two holes
            self.assertEqual(data["source_sha256"], hashlib.sha256(open(logo, "rb").read()).hexdigest())
            iou = [c for c in rep.checks if c["id"] == "TRACE-IOU"][0]["value"]
            self.assertGreaterEqual(iou, 0.99)

    def test_trace_is_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            logo = make_logo(str(pathlib.Path(d) / "logo.png"))
            LR.run(logo, str(pathlib.Path(d) / "a"))
            LR.run(logo, str(pathlib.Path(d) / "b"))
            a = (pathlib.Path(d) / "a.json").read_bytes()
            b = (pathlib.Path(d) / "b.json").read_bytes()
            self.assertEqual(json.loads(a)["glyphs"], json.loads(b)["glyphs"])


class Silhouette(unittest.TestCase):
    def test_identical_passes_shifted_fails(self):
        with tempfile.TemporaryDirectory() as d:
            ref = make_logo(str(pathlib.Path(d) / "ref.png"))
            same = make_logo(str(pathlib.Path(d) / "same.png"))
            moved = make_logo(str(pathlib.Path(d) / "moved.png"), shift=4)
            r1, m1 = SC.run(ref, same, str(pathlib.Path(d) / "q1"))
            r2, m2 = SC.run(ref, moved, str(pathlib.Path(d) / "q2"))
            self.assertTrue(r1.passed)
            self.assertGreater(m1["iou"], 0.999)
            self.assertFalse(r2.passed)
            self.assertTrue((pathlib.Path(d) / "q2_overlay.png").exists())


if __name__ == "__main__":
    unittest.main()
