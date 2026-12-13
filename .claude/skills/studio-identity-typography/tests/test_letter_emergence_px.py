"""letter_emergence_px: a letter that brightens over ~10 frames passes; one that pops on in a
frame fails LA-EMERGE-PX, and one brighter while arriving than when landed fails
LA-ARRIVAL-FLASH (synthetic frames drawn from the track's own projection)."""
import json
import pathlib
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
import letter_emergence_px as LE  # noqa: E402
from starframe.testing import make_track, project  # noqa: E402

N, RES = 30, (160, 90)
CAM = {"Camera": {"pos": [(0.0, -5.0, 0.0)] * N, "aim": [(0.0, 0.0, 0.0)] * N, "lens": 50.0}}
CENTRES = {"A": (-0.6, 0.0, 0.0), "B": (0.6, 0.0, 0.0)}


def _square(c, s=0.2):
    return np.array([(c[0] + dx, c[1], c[2] + dz) for dx in (-s, 0, s) for dz in (-s, 0, s)])


def _scene(d, vis, brightness):
    """vis[name][i]: keyed visibility; brightness[name][i]: drawn level (0-1+)."""
    tp = pathlib.Path(d) / "track.json"
    make_track(str(tp), cameras=CAM, objects={n: {"pos": [c] * N} for n, c in CENTRES.items()},
               resolution=RES, extra={"letters": list(CENTRES), "visibility": vis})
    track = json.load(open(tp))
    M = np.array(track["objects"]["Camera"]["matrix"][0], float).reshape(4, 4)
    pts = {n: np.repeat(_square(c)[None], N, axis=0) for n, c in CENTRES.items()}
    np.savez(pathlib.Path(d) / "points.npz", frames=np.arange(1, N + 1), **pts)
    fr = pathlib.Path(d) / "frames"
    fr.mkdir()
    for i in range(N):
        a = np.zeros((RES[1], RES[0], 3), np.uint8)
        for n in CENTRES:
            q = np.array([project(M, p, 50.0, 36.0, RES) for p in pts[n][i]])
            x0, x1 = int(q[:, 0].min() * RES[0]), int(q[:, 0].max() * RES[0])
            y0, y1 = int((1 - q[:, 1].max()) * RES[1]), int((1 - q[:, 1].min()) * RES[1])
            a[y0:y1 + 1, x0:x1 + 1] = int(min(1.0, brightness[n][i]) * 220)
        Image.fromarray(a).save(fr / ("f%04d.png" % (i + 1)))
    return str(fr), str(tp), str(pathlib.Path(d) / "points.npz")


def _ramp(f0, n):
    return [0.0 if i + 1 <= f0 else min(1.0, (i + 1 - f0) / n) for i in range(N)]


class LetterEmergencePx(unittest.TestCase):
    def _ids(self, rep):
        return {c["id"]: c["passed"] for c in rep.to_dict()["checks"]}

    def test_gradual_emergence_passes(self):
        with tempfile.TemporaryDirectory() as d:
            v = {"A": _ramp(5, 10), "B": _ramp(8, 10)}
            rep, per = LE.run(*_scene(d, v, v), str(pathlib.Path(d) / "q"))
            ids = self._ids(rep)
            self.assertTrue(ids["LA-EMERGE-PX"], per)
            self.assertTrue(ids["LA-ARRIVAL-FLASH"], per)
            self.assertGreaterEqual(per["A"]["emerge_px"], 6)

    def test_pop_fails_emerge(self):
        """Keyed over 10 frames (the key passes) but the pixels jump in one frame:
        the Filmic-shoulder case of c1 v5."""
        with tempfile.TemporaryDirectory() as d:
            v = {"A": _ramp(5, 10), "B": _ramp(8, 10)}
            drawn = {"A": v["A"], "B": [0.0 if x < 0.3 else 1.0 for x in v["B"]]}
            rep, per = LE.run(*_scene(d, v, drawn), str(pathlib.Path(d) / "q"))
            self.assertFalse(self._ids(rep)["LA-EMERGE-PX"])
            self.assertLessEqual(per["B"]["emerge_px"], 1)

    def test_arrival_flash_fails(self):
        """Brighter while arriving than when landed (the PRODUCTIONS yaw glint of c1 v5)."""
        with tempfile.TemporaryDirectory() as d:
            v = {"A": _ramp(5, 10), "B": _ramp(8, 10)}
            flash = [min(1.0, x * 2.5) if x < 1.0 else 0.4 for x in v["B"]]
            rep, per = LE.run(*_scene(d, v, {"A": v["A"], "B": flash}), str(pathlib.Path(d) / "q"))
            self.assertFalse(self._ids(rep)["LA-ARRIVAL-FLASH"])
            self.assertGreater(per["B"]["overshoot"], 0.25)


if __name__ == "__main__":
    unittest.main()
