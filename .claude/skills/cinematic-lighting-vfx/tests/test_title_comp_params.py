"""Unit tests: title_comp parameters as data (pure python, no Blender).

    python3 -m unittest discover -s .claude/skills/cinematic-lighting-vfx/tests -p "test_*.py" -v
"""
import json
import pathlib
import sys
import tempfile
import unittest

import numpy as np

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import title_comp as TC  # noqa: E402


class CompParams(unittest.TestCase):
    def test_controlled_default(self):
        P = TC.resolve()
        self.assertEqual(P["bloom"]["type"], "FOG_GLOW")
        self.assertEqual(P["bloom"]["threshold"], 1.0)
        self.assertAlmostEqual(TC.added_glow(P), 0.2)
        self.assertGreater(P["vignette"]["amount"], 0)
        self.assertEqual(P["grain"]["amount"], 0.0)          # grain is opt-in

    def test_overglow_is_stronger_than_controlled(self):
        c, o = TC.resolve(preset="controlled"), TC.resolve(preset="overglow")
        self.assertGreater(TC.added_glow(o), TC.added_glow(c))
        self.assertLess(o["bloom"]["threshold"], c["bloom"]["threshold"])
        self.assertGreater(o["bloom"]["size"], c["bloom"]["size"])

    def test_halo_sits_between_controlled_and_overglow(self):
        c, h, o = (TC.resolve(preset=k) for k in ("controlled", "halo", "overglow"))
        self.assertGreater(TC.added_glow(h), TC.added_glow(c))
        self.assertGreater(c["bloom"]["threshold"], h["bloom"]["threshold"])
        self.assertGreater(h["bloom"]["threshold"], o["bloom"]["threshold"])

    def test_off_and_reference(self):
        self.assertIsNone(TC.resolve(preset="off")["bloom"])
        P = TC.resolve(params={"grain": {"amount": 0.03}})
        R = TC.reference_of(P)
        self.assertIsNone(R["bloom"])
        self.assertEqual(R["vignette"], P["vignette"])
        self.assertEqual(R["grain"], P["grain"])
        self.assertIsNotNone(P["bloom"])                       # original untouched

    def test_validation_refuses_bad_values(self):
        bad = [{"bloom": {"type": "BLOOM"}},                  # 4.2+ only
               {"bloom": {"mix": 0.3}},                        # dims the picture
               {"bloom": {"size": 10}},
               {"bloom": {"threshold": -1}},
               {"bloom": {"strength": 1}},                     # unknown key
               {"grain": {"amount": 0.5}},
               {"vignette": {"amount": 1.5}},
               {"halation": {}},
               {"overlay": {"x": 0.5}}]                        # overlay without a path
        for p in bad:
            with self.assertRaises(ValueError, msg=p):
                TC.resolve(params=p)
        self.assertEqual(TC.resolve(params={"bloom": {"mix": 0.3}}, allow_dimming=True)["bloom"]["mix"], 0.3)

    def test_json_params_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "comp.json"
            p.write_text(json.dumps({"bloom": {"threshold": 2.0}, "vignette": {"amount": 0.1}}))
            P = TC.resolve(params=str(p))
        self.assertEqual(P["bloom"]["threshold"], 2.0)
        self.assertEqual(P["bloom"]["mix"], -0.8)            # rest of the preset kept
        self.assertEqual(P["vignette"]["amount"], 0.1)

    def test_overlay_defaults_filled(self):
        P = TC.resolve(params={"overlay": {"path": "/x/title.png", "y": 0.2}})
        self.assertEqual(P["overlay"]["y"], 0.2)
        self.assertEqual(P["overlay"]["opacity"], 1.0)
        self.assertFalse(P["overlay"]["before_bloom"])

    def test_vignette_mask_shape(self):
        v = TC.vignette_mask(480, 270, start=0.55)
        self.assertAlmostEqual(float(v[135, 240]), 1.0, places=6)
        self.assertLess(float(v[0, 0]), 0.01)
        self.assertAlmostEqual(float(v[135, 240]), 1.0)
        row = v[135, 240:]
        self.assertTrue(np.all(np.diff(row) <= 1e-7))         # monotonic toward the edge

    def test_grain_field_reproducible(self):
        a, b = TC.grain_field(200, 100, seed=5), TC.grain_field(200, 100, seed=5)
        self.assertTrue(np.array_equal(a, b))
        self.assertAlmostEqual(float(a.mean()), 1.0, delta=0.02)
        self.assertAlmostEqual(float(a.std()), 1.0, delta=1e-3)
        self.assertFalse(np.array_equal(a, TC.grain_field(200, 100, seed=6)))


if __name__ == "__main__":
    unittest.main()
