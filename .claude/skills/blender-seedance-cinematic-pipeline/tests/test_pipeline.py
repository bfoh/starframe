"""Unit tests for the Blender -> Seedance pipeline scripts (system python 3; ffmpeg for the kit test).

Synthetic inputs with KNOWN defects: each check must catch its defect and pass the clean case. No network, no
BytePlus call, no paid generation.
"""
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

import numpy as np
from scipy import ndimage

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import hybrid_io as io  # noqa: E402
import seedance_caps as caps  # noqa: E402
import hybrid_qc  # noqa: E402
import composite_identity  # noqa: E402
import build_kit  # noqa: E402

def jload(p):
    with open(p) as fh:
        return json.load(fh)


HAVE_FFMPEG = pathlib.Path(io.FFMPEG).exists() or shutil.which("ffmpeg")


class TestCostAndCaps(unittest.TestCase):
    def test_token_formula_reproduces_account_records(self):
        # MEASURED 22 Nov 2026 from seedance_list_tasks (this account) and the server README baseline
        for (w, h, s), want in {(1920, 1080, 4): 196425, (1920, 1080, 5): 245025, (1920, 1080, 6): 293625,
                                (1920, 1080, 8): 390825, (1112, 834, 4): 87850, (854, 480, 4): 38830}.items():
            self.assertEqual(round(caps.tokens(w, h, s)), want, (w, h, s))

    def test_validate_catches_bad_shapes(self):
        e, _ = caps.validate({"omni_reference_task_type": "edit", "video_references": ["https://x/v.mp4"], "duration": 5,
                              "ratio": "adaptive", "generate_audio": False})
        self.assertTrue(any("duration -1" in x for x in e))
        e, _ = caps.validate({"first_frame": "a.png", "image_references": ["b.png"], "duration": 5, "ratio": "adaptive"})
        self.assertTrue(any("cannot be combined" in x for x in e))
        e, _ = caps.validate({"video_references": ["/tmp/guide.mp4"], "duration": 5, "ratio": "16:9"})
        self.assertTrue(any("local file" in x for x in e))
        media = {"https://x/v.mp4": {"width": 480, "height": 270, "fps": 24, "seconds": 3.0, "mb": 1, "local": False}}
        e, _ = caps.validate({"omni_reference_task_type": "edit", "video_references": ["https://x/v.mp4"], "duration": -1,
                              "ratio": "adaptive"}, media)
        self.assertTrue(any("px <" in x for x in e))
        self.assertTrue(any("4-30 s" in x for x in e))
        e, w = caps.validate({"first_frame": "a.png", "last_frame": "b.png", "duration": 5, "ratio": "adaptive",
                              "generate_audio": False, "resolution": "720p"})
        self.assertEqual(e, [])
        e, w = caps.validate({"prompt": "x", "duration": 5, "resolution": "1080p", "generate_audio": False})
        self.assertTrue(any("rule 3" in x for x in w))


def scene(n=30, W=320, H=180, pan=2.0, scale=1.0, flicker=0.0, seed=1, id_dx=0):
    """A panning textured background with a fixed bright 'T' (the identity) in the middle."""
    rng = np.random.default_rng(seed)
    tex = ndimage.gaussian_filter(rng.random((H, W + 4 * n * 3)), 3)
    tex = (tex - tex.min()) / (tex.max() - tex.min()) * 0.35 + 0.05
    yy, xx = np.mgrid[0:H, 0:W]
    cx, cy = W / 2, H / 2

    def t_mask(s, dx=0):
        x, y = (xx - cx - dx) / s, (yy - cy) / s
        return ((np.abs(x) < 40) & (y > -40) & (y < -25)) | ((np.abs(x) < 8) & (y >= -25) & (y < 40))
    m_exact = t_mask(1.0)
    m = t_mask(scale, id_dx)
    frames = []
    for i in range(n):
        off = int(round(pan * i))
        bg = tex[:, off:off + W].copy()
        bg += flicker * (1 if i % 2 else -1)
        f = np.repeat(bg[..., None], 3, axis=2)
        f[m] = (0.95, 0.94, 0.92)
        frames.append(np.clip(f, 0, 1))
    return frames, m_exact


def write_dir(d, frames, prefix="f"):
    d.mkdir(parents=True, exist_ok=True)
    for i, f in enumerate(frames):
        io.save_png(d / f"{prefix}{i + 1:04d}.png", f)


class TestHybridQC(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = pathlib.Path(tempfile.mkdtemp())
        b, m = scene()
        write_dir(cls.tmp / "blender", b)
        write_dir(cls.tmp / "masks", [m.astype(np.float32)] * len(b), "m")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def run_qc(self, name, frames):
        write_dir(self.tmp / name, frames)
        out = self.tmp / f"qc_{name}"
        hybrid_qc.main(["--blender", str(self.tmp / "blender"), "--generated", str(self.tmp / name),
                        "--identity-masks", str(self.tmp / "masks"), "--out", str(out)])
        r = jload((str(out) + ".json"))
        return r["result"], {c["id"]: c["result"] for c in r["checks"]}

    def test_identical_passes(self):
        res, c = self.run_qc("same", scene()[0])
        self.assertEqual(res, "PASS", c)

    def test_warped_identity_fails(self):
        res, c = self.run_qc("warp", scene(scale=1.08)[0])
        self.assertEqual(c["HQ-IDENTITY"], "FAIL", c)

    def test_identity_sliding_fails(self):
        # a 2 px slide of the letter over a correctly moving set: invisible to the old Otsu-IoU ratio at 720p sizes,
        # caught by the outline-drift measure
        res, c = self.run_qc("slide", scene(id_dx=2)[0])
        self.assertEqual(c["HQ-IDENTITY"], "FAIL", c)

    def test_flicker_fails(self):
        res, c = self.run_qc("flick", scene(flicker=0.03)[0])
        self.assertEqual(c["HQ-FLICKER"], "FAIL", c)

    def test_different_camera_fails(self):
        res, c = self.run_qc("cam", scene(pan=4.0)[0])
        self.assertEqual(c["HQ-CAMERA"], "FAIL", c)

    def test_composite_restores_exact_identity(self):
        rng = np.random.default_rng(7)
        plate = [np.clip(rng.random((180, 320, 3)) * 0.5, 0, 1) for _ in range(30)]
        write_dir(self.tmp / "plate", plate)
        out = self.tmp / "comp"
        rc = composite_identity.main(["--plate", str(self.tmp / "plate"), "--blender", str(self.tmp / "blender"),
                                      "--identity-masks", str(self.tmp / "masks"), "--out", str(out)])
        self.assertEqual(rc, 0)
        rep = jload((out / "composite_report.json"))
        self.assertEqual(rep["COMP-IDENTITY-EXACT"]["result"], "PASS")
        # and the composite restores a warped identity: QC of the composite vs Blender passes identity
        res, c = self.run_qc("comp_copy", io.read_seq(out))
        self.assertEqual(c["HQ-IDENTITY"], "PASS", c)


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not found")
class TestKit(unittest.TestCase):
    def make(self, tmp, key_size=None):
        W, H, n = 854, 480, 96          # 854x480 is just above Seedance's reference-video pixel minimum; 4 s
        rng = np.random.default_rng(3)
        yy, xx = np.mgrid[0:H, 0:W]
        ident = (np.abs(xx - W / 2) < 120) & (np.abs(yy - H / 2) < 40)
        beauty = [np.clip(np.repeat(ndimage.gaussian_filter(rng.random((H, W)), 4)[..., None], 3, 2) * 0.4 + ident[..., None] * 0.5, 0, 1)
                  for _ in range(n)]
        write_dir(tmp / "beauty", beauty)
        idf = np.zeros((H, W, 3), np.float32)
        idf[ident] = (40 / 255, 0, 0)
        idf[yy > H * 0.7] = (0, 0, 128 / 255)
        write_dir(tmp / "id", [idf] * n)
        if key_size:
            (tmp / "keys").mkdir()
            io.save_png(tmp / "keys" / "f0001.png", np.zeros((key_size[1], key_size[0], 3), np.float32))
        io.write_json(tmp / "plan.json", {"shot": "synthetic", "production": "test", "fps": 24, "frames": [1, n],
                   "look": {"view_transform": "Standard"}})
        io.write_json(tmp / "rights.json", {c: {"owner": "test", "source": "synthetic", "usage": "test"} for c in build_kit.CLASS.values()})
        (tmp / "asset.json").write_text("{}")
        args = ["--plan", str(tmp / "plan.json"), "--beauty", str(tmp / "beauty"), "--id", str(tmp / "id"),
                "--opening", "1", "--ending", str(n), "--hero", "40", "--identity-asset", str(tmp / "asset.json"),
                "--rights", str(tmp / "rights.json"), "--out", str(tmp / "kit")]
        if key_size:
            args += ["--keyframes", str(tmp / "keys")]
        return build_kit.main(args)

    def test_kit_builds_and_passes(self):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            self.assertEqual(self.make(t), 0)
            man = jload((t / "kit" / "manifest.json"))
            for k in ("01_opening.png", "02_ending.png", "03_hero.png", "04_camera_guide.mp4", "05_beauty_pass.mp4",
                      "07_identity_reference.png"):
                self.assertIn(k, man["files"])
            self.assertEqual(man["masks"]["identity"]["frames"], 96)
            self.assertGreater(man["masks"]["identity"]["ending_pixels"], 0)
            self.assertEqual(man["files"]["04_camera_guide.mp4"]["frames"], 96)

    def test_kit_size_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            self.assertEqual(self.make(t, key_size=(960, 540)), 1)
            chk = jload((t / "kit" / "kit_check.json"))
            self.assertEqual({c["id"]: c["result"] for c in chk["checks"]}["KIT-SIZE-CONSISTENT"], "FAIL")


if __name__ == "__main__":
    unittest.main()
