"""Unit tests: light_qc glow / legibility checks on synthetic frames with KNOWN
halo, clean edges, veiling glow and grain (system python, numpy + PIL + SciPy).

    python3 -m unittest discover -s .claude/skills/cinematic-lighting-vfx/tests -p "test_*.py" -v
"""
import json
import pathlib
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import light_qc  # noqa: E402

W, H = 480, 270


def letters_mask():
    """Three bold 'letters' (bars with counters) ~60 px tall, 8-12 px strokes,
    gaps of 14 px: a stand-in for a word-mark at look-dev size."""
    m = np.zeros((H, W), bool)
    for x0 in (120, 200, 280):
        m[105:165, x0:x0 + 60] = True
        m[117:153, x0 + 12:x0 + 48] = False        # counter (hole)
        m[129:141, x0 + 48:x0 + 60] = False        # notch
    return m


def disp(lin):
    """Display transform stand-in: Reinhard + 2.2 gamma (concave, like Filmic)."""
    x = np.maximum(lin, 0)
    return (x / (1 + x)) ** (1 / 2.2)


def save(d, name, Y_or_rgb):
    a = Y_or_rgb if Y_or_rgb.ndim == 3 else np.repeat(Y_or_rgb[..., None], 3, 2)
    p = pathlib.Path(d) / f"{name}.png"
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(p)
    return str(p)


def save_mask(d, m):
    p = pathlib.Path(d) / "mask.png"
    Image.fromarray((m * 255).astype(np.uint8)).save(p)
    return str(p)


def checks(d, frame, mask, **kw):
    out = str(pathlib.Path(d) / "qc")
    light_qc.run(frame, mask, out, **kw)
    with open(out + ".json") as fh:
        return {c["id"]: c for c in json.load(fh)["checks"]}


class GlowQC(unittest.TestCase):
    def setUp(self):
        self.m = letters_mask()
        self.lin = np.where(self.m, 0.9, 0.012)          # gold-ish letters on a dark studio

    def test_clean_edges_pass(self):
        with tempfile.TemporaryDirectory() as d:
            f, mk = save(d, "f", disp(self.lin)), save_mask(d, self.m)
            c = checks(d, f, mk, glow=True, ref=f, studio=True)
        self.assertTrue(c["GLOW-HALO"]["passed"], c["GLOW-HALO"]["value"])
        self.assertLess(abs(c["GLOW-HALO"]["value"]), 0.02)
        self.assertTrue(c["EDGE-CONTRAST"]["passed"], c["EDGE-CONTRAST"]["value"])
        self.assertAlmostEqual(c["LEGIBILITY"]["value"], 1.0, places=3)
        self.assertTrue(c["SURROUND-CRUSH"]["passed"], c["SURROUND-CRUSH"]["value"])

    def test_known_halo_value(self):
        """Outside luma = bg + c within 5 px of the mask: halo = c / (inside - bg)."""
        Y = np.where(self.m, 0.6, 0.05)
        d_out = ndi.distance_transform_edt(~self.m)
        for c_add, want in ((0.05, True), (0.25, False)):
            Yh = Y + np.where(~self.m & (d_out <= 5.0), c_add, 0.0)
            with tempfile.TemporaryDirectory() as d:
                f, mk = save(d, "f", Yh), save_mask(d, self.m)
                c = checks(d, f, mk, glow=True)
            expect = c_add / (0.6 - 0.05)
            self.assertAlmostEqual(c["GLOW-HALO"]["value"], expect, delta=0.02)
            self.assertEqual(c["GLOW-HALO"]["passed"], want, (c_add, c["GLOW-HALO"]["value"]))

    def _bloom(self, lin, thr, k, sigma):
        """FOG_GLOW-like: only what exceeds the threshold glows (bright pass
        minus threshold, as measured in Blender 3.6), added k x blurred."""
        return lin + k * ndi.gaussian_filter(np.maximum(lin - thr, 0), sigma)

    def test_overglow_fails_and_controlled_passes(self):
        """Letters 0.6 linear with 3.0 highlight lines inside their top edges.
        controlled: threshold 1.0, +20 % glow (highlights only) -> PASS
        overglow:   threshold 0.15, +100 % glow, wide -> FAIL (measured 0.90 / 0.45)."""
        d_in = ndi.distance_transform_edt(self.m)
        yy = np.mgrid[0:H, 0:W][0]
        lin = np.where(self.m, 0.6, 0.012)
        lin = np.where(self.m & (d_in >= 2) & (d_in < 3.5) & (yy < 125), 3.0, lin)
        res = {}
        for name, (thr, k, sig) in (("controlled", (1.0, 0.2, 3.0)), ("overglow", (0.15, 1.0, 10.0))):
            with tempfile.TemporaryDirectory() as d:
                ref = save(d, "ref", disp(lin))
                f = save(d, "f", disp(self._bloom(lin, thr, k, sig)))
                res[name] = checks(d, f, save_mask(d, self.m), glow=True, ref=ref)
        self.assertTrue(res["controlled"]["LEGIBILITY"]["passed"], res["controlled"]["LEGIBILITY"]["value"])
        self.assertTrue(res["controlled"]["GLOW-HALO"]["passed"], res["controlled"]["GLOW-HALO"]["value"])
        self.assertFalse(res["overglow"]["LEGIBILITY"]["passed"], res["overglow"]["LEGIBILITY"]["value"])
        self.assertFalse(res["overglow"]["GLOW-HALO"]["passed"], res["overglow"]["GLOW-HALO"]["value"])
        self.assertLess(res["overglow"]["LEGIBILITY"]["value"], res["controlled"]["LEGIBILITY"]["value"])

    def test_uniform_veil_reduces_legibility(self):
        """A flat veil lowers LEGIBILITY with its size relative to the dark
        side (bg 0.012): ~0.8x the background keeps > 0.9, a veil as bright as
        the letters keeps < 0.6. GLOW-HALO stays ~0 (uniform, no local halo)."""
        with tempfile.TemporaryDirectory() as d:
            ref = save(d, "ref", disp(self.lin))
            mk = save_mask(d, self.m)
            small = checks(d, save(d, "a", disp(self.lin + 0.01)), mk, glow=True, ref=ref)
            big = checks(d, save(d, "b", disp(self.lin + 0.9)), mk, glow=True, ref=ref)
        self.assertGreater(small["LEGIBILITY"]["value"], 0.9)
        self.assertLess(big["LEGIBILITY"]["value"], 0.6)
        self.assertLess(abs(big["GLOW-HALO"]["value"]), 0.02)

    def test_grain_does_not_break_edge_contrast(self):
        rng = np.random.default_rng(3)
        Y = disp(self.lin)
        g = rng.normal(0, 0.02, Y.shape)
        with tempfile.TemporaryDirectory() as d:
            mk = save_mask(d, self.m)
            clean = checks(d, save(d, "c", Y), mk, glow=True)["EDGE-CONTRAST"]["value"]
            ref = save(d, "r", Y + g)
            noisy = checks(d, save(d, "n", Y + g), mk, glow=True, ref=ref)
        self.assertAlmostEqual(noisy["EDGE-CONTRAST"]["value"], clean, delta=0.1 * clean)
        self.assertAlmostEqual(noisy["LEGIBILITY"]["value"], 1.0, places=3)   # same grain in both

    def test_edge_contrast_is_local_not_cancelled(self):
        """Left half: bright mark on dark ground; right half: dark mark on bright
        ground. Mean subject = mean surround (SEPARATION ~0), yet every edge
        has a 0.4 step: EDGE-CONTRAST must see it."""
        yy, xx = np.mgrid[0:H, 0:W]
        disc = (xx - 240) ** 2 + (yy - 135) ** 2 < 70 ** 2
        left = xx < 240
        Y = np.where(left, 0.1, 0.5)
        Y = np.where(disc, np.where(left, 0.5, 0.1), Y)
        with tempfile.TemporaryDirectory() as d:
            c = checks(d, save(d, "f", Y), save_mask(d, disc), glow=True)
        self.assertGreater(c["EDGE-CONTRAST"]["value"], 0.3)
        self.assertFalse(c["LIGHT-SEPARATION"]["passed"])

    def test_crushed_surround_fails(self):
        for bg, want in ((0.0, False), (0.06, True)):
            Y = np.where(self.m, 0.6, bg)
            with tempfile.TemporaryDirectory() as d:
                c = checks(d, save(d, "f", Y), save_mask(d, self.m), studio=True)
            self.assertEqual(c["SURROUND-CRUSH"]["passed"], want, (bg, c["SURROUND-CRUSH"]["value"]))

    def test_backward_compatible_without_flags(self):
        with tempfile.TemporaryDirectory() as d:
            c = checks(d, save(d, "f", disp(self.lin)), save_mask(d, self.m))
        self.assertFalse({"GLOW-HALO", "EDGE-CONTRAST", "LEGIBILITY", "SURROUND-CRUSH"} & set(c))
        self.assertIn("LIGHT-CLIP", c)

    def test_radii_scale_with_width(self):
        """The same picture at 2x size measures the same halo (radii scale)."""
        Y = np.where(self.m, 0.6, 0.05)
        d_out = ndi.distance_transform_edt(~self.m)
        Y = Y + np.where(~self.m, 0.2 * np.exp(-d_out / 4.0), 0)
        big_m = np.kron(self.m, np.ones((2, 2), bool))
        big_Y = np.kron(Y, np.ones((2, 2)))
        with tempfile.TemporaryDirectory() as d:
            a = checks(d, save(d, "a", Y), save_mask(d, self.m), glow=True)["GLOW-HALO"]["value"]
            pb = pathlib.Path(d) / "big"
            pb.mkdir()
            b = checks(str(pb), save(str(pb), "b", big_Y), save_mask(str(pb), big_m), glow=True)["GLOW-HALO"]["value"]
        self.assertAlmostEqual(a, b, delta=0.03)

    def test_reference_size_mismatch_raises(self):
        with tempfile.TemporaryDirectory() as d:
            f = save(d, "f", disp(self.lin))
            r = save(d, "r", np.zeros((10, 10)))
            with self.assertRaises(ValueError):
                light_qc.run(f, save_mask(d, self.m), str(pathlib.Path(d) / "qc"), ref=r)


if __name__ == "__main__":
    unittest.main()
