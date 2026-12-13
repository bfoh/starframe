"""Unit tests: light_qc on synthetic frames with known properties.

    python3 -m unittest discover -s .claude/skills/cinematic-lighting-vfx/tests -v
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

import light_qc  # noqa: E402

W, H = 320, 180


def disc_mask():
    yy, xx = np.mgrid[0:H, 0:W]
    return ((xx - 160) ** 2 + (yy - 90) ** 2) < 60 ** 2


def write(d, name, rgb, mask=None):
    p = pathlib.Path(d) / f"{name}.png"
    Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).save(p)
    if mask is not None:
        m = pathlib.Path(d) / f"{name}_mask.png"
        Image.fromarray((mask * 255).astype(np.uint8)).save(m)
        return str(p), str(m)
    return str(p)


def gold_frame(highlight=True, sat=1.0):
    m = disc_mask()
    yy, xx = np.mgrid[0:H, 0:W]
    shade = np.clip(0.25 + 0.6 * (1 - (yy - 30) / 120.0), 0.1, 0.95)
    gold = np.array([1.0, 0.77, 0.31])
    grey = gold.mean()
    col = grey + (gold - grey) * sat
    img = np.full((H, W, 3), 0.03)
    img[m] = (shade[m][:, None] * col)
    if highlight:
        band = m & (np.abs(xx - yy - 70) < 7)
        img[band] = np.array([1.0, 0.93, 0.75]) * 0.97
    return img, m


class LightQC(unittest.TestCase):
    def check(self, img, m, **kw):
        with tempfile.TemporaryDirectory() as d:
            f, mk = write(d, "f", img, m)
            out = str(pathlib.Path(d) / "qc")
            light_qc.run(f, mk, out, **kw)
            with open(out + ".json") as fh:
                return {c["id"]: c for c in json.load(fh)["checks"]}

    def test_lit_gold_passes_gold_checks(self):
        img, m = gold_frame()
        c = self.check(img, m, gold=True)
        for k in ("GOLD-HUE", "GOLD-SAT", "LIGHT-SEPARATION", "LIGHT-FORM-RANGE"):
            self.assertTrue(c[k]["passed"], (k, c[k]["value"]))

    def test_desaturated_gold_fails_sat(self):
        img, m = gold_frame(sat=0.15)
        c = self.check(img, m, gold=True)
        self.assertFalse(c["GOLD-SAT"]["passed"], c["GOLD-SAT"]["value"])

    def test_no_highlights_fails_metal_profile(self):
        img, m = gold_frame(highlight=False)
        img[m] = np.minimum(img[m], 0.5)
        c = self.check(img, m)
        self.assertFalse(c["LIGHT-HIGHLIGHTS"]["passed"], c["LIGHT-HIGHLIGHTS"]["value"])

    def test_faint_beam_fails_and_strong_beam_passes(self):
        yy, xx = np.mgrid[0:H, 0:W]
        beam = np.abs(yy - 90 - 0.2 * (xx - 160)) < 12
        screen = (xx > 260) & (np.abs(yy - 90) < 40)
        for level, want in ((0.04, False), (0.25, True)):
            img = np.full((H, W, 3), 0.05)
            img[beam] += level
            img[screen] = 0.8
            with tempfile.TemporaryDirectory() as d:
                f, mk = write(d, "f", img, screen)
                bm = pathlib.Path(d) / "beam.png"
                Image.fromarray((beam * 255).astype(np.uint8)).save(bm)
                out = str(pathlib.Path(d) / "qc")
                light_qc.run(f, mk, out, beam_mask=str(bm), profile="beam")
                with open(out + ".json") as fh:
                    c = {x["id"]: x for x in json.load(fh)["checks"]}
            self.assertEqual(c["BEAM-CONTRAST"]["passed"], want, (level, c["BEAM-CONTRAST"]["value"]))


if __name__ == "__main__":
    unittest.main()
