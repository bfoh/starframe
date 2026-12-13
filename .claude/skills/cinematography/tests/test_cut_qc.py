"""Unit tests: cut_qc catches known defects across cuts (synthetic tracks).

    python3 -m unittest discover -s .claude/skills/cinematography/tests -p 'test_cut_qc.py' -v

Each defect case must FAIL its check and the clean case must PASS:
  crossed line (camera B across the subject's travel line) -> CUT-LINE-SIDE + CUT-SCREEN-DIR
  subject lands elsewhere on screen after a match cut      -> CUT-POS-JUMP
  connected cut whose speed doubles / pan reverses         -> CUT-CAM-VEL / CUT-CAM-ROT
  incoming camera looks away from the subject              -> SHOT-SUBJ-IN-FRAME
"""
import json
import math
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve()
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import cut_qc  # noqa: E402
from starframe import easing as E  # noqa: E402
from starframe import testing as T  # noqa: E402

N, CUT = 96, 49


def runner(n=N, speed=1.5):
    return [(-4.0 + speed * i / 24.0, 0.0, 0.5) for i in range(n)]


def follow(subj, offset, aim_shift=(0, 0, 0)):
    pos = [(s[0] + offset[0], s[1] + offset[1], s[2] + offset[2]) for s in subj]
    aim = [(s[0] + aim_shift[0], s[1] + aim_shift[1], s[2] + aim_shift[2]) for s in subj]
    return pos, aim


class CutQC(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_cut(self, cams, subj, kind="match", line=None, name="t", **kw):
        T.make_track(str(self.d / f"{name}.json"), cameras=cams, objects={"Runner": {"pos": subj}})
        a, b = list(cams)[0], list(cams)[-1]
        cl = {"track": f"{name}.json", "subject": "Runner",
              "shots": [{"name": "A", "camera": a, "start": 1, "end": CUT - 1},
                        {"name": "B", "camera": b, "start": CUT, "end": N, "cut_in": kind}]}
        if line:
            cl["line"] = line
        (self.d / f"{name}_cuts.json").write_text(json.dumps(cl))
        rep = cut_qc.run(str(self.d / f"{name}_cuts.json"), str(self.d / f"{name}_qc"), **kw)
        return rep, {c["id"].split("@")[0]: c for c in rep.checks}

    def cams(self, b_offset, b_aim_shift=(0, 0, 0)):
        s = runner()
        pa, aa = follow(s, (0.0, -6.0, 0.7))
        pb, ab = follow(s, b_offset, b_aim_shift)
        return {"CamA": {"pos": pa, "aim": aa, "lens": 35}, "CamB": {"pos": pb, "aim": ab, "lens": 50}}, s

    def test_clean_match_cut_passes(self):
        cams, s = self.cams((3.0, -3.0, 0.5))
        rep, c = self.run_cut(cams, s)
        self.assertTrue(rep.passed, [(x["id"], x["value"]) for x in rep.checks if not x["passed"]])
        self.assertLess(c["CUT-POS-JUMP"]["value"], 1e-6)
        self.assertEqual(c["CUT-SCREEN-DIR"]["value"], 1)
        self.assertEqual(c["CUT-LINE-SIDE"]["value"], 1)

    def test_crossed_line_fails(self):
        cams, s = self.cams((3.0, +3.0, 0.5))          # B on the far side of the runner's line
        rep, c = self.run_cut(cams, s)
        self.assertFalse(rep.passed)
        self.assertFalse(c["CUT-LINE-SIDE"]["passed"])
        self.assertFalse(c["CUT-SCREEN-DIR"]["passed"])
        self.assertTrue(c["CUT-POS-JUMP"]["passed"])     # same screen spot: only the side/direction are wrong

    def test_camera_on_the_line_is_neutral(self):
        cams, s = self.cams((5.0, 0.0, 0.5))           # B straight ahead on the line, looking back
        rep, c = self.run_cut(cams, s)
        self.assertTrue(c["CUT-LINE-SIDE"]["passed"])

    def test_position_jump_fails_for_match_but_not_break(self):
        cams, s = self.cams((3.0, -3.0, 0.5), b_aim_shift=(-0.45, -0.45, 0.0))  # 0.64 m sideways: lands near x 0.7 in B
        rep, c = self.run_cut(cams, s, name="jump")
        self.assertFalse(c["CUT-POS-JUMP"]["passed"])
        self.assertGreater(c["CUT-POS-JUMP"]["value"], 0.10)
        rep2, c2 = self.run_cut(cams, s, kind="break", name="brk")
        self.assertNotIn("CUT-POS-JUMP", c2)
        self.assertTrue(rep2.passed)

    def test_static_subject_needs_a_line(self):
        s = [(0.0, 0.0, 1.0)] * N
        pa = [(-3 + 3 * E.min_jerk(i / (N - 1)), -6.0, 1.5) for i in range(N)]
        pb = [(p[0], +6.0, 1.5) for p in pa]          # other side of the y = 0 line
        cams = {"CamA": {"pos": pa, "aim": s, "lens": 35}, "CamB": {"pos": pb, "aim": s, "lens": 35}}
        rep, c = self.run_cut(cams, s, name="still")
        self.assertNotIn("CUT-LINE-SIDE", c)           # no travel direction, no line: not checked, noted
        rep2, c2 = self.run_cut(cams, s, line=[[-10, 0], [10, 0]], name="still_line")
        self.assertFalse(c2["CUT-LINE-SIDE"]["passed"])

    def connected(self, speed_after=1.0, pan_after=1.0, name="c"):
        """One camera trucking +x at 1 m/s while its view pans slowly (the aim
        offset from the camera grows at 0.25 m/s); after the cut the speed and
        the pan rate are multiplied (1.0 = one continuous move, -1 = the pan reverses)."""
        s = [(0.0, 0.0, 1.0)] * N
        pos, aim, x, off = [], [], -2.0, 0.0
        for i in range(N):
            pos.append((x, -6.0, 1.5))
            aim.append((x + off, 0.0, 1.0))
            after = i + 1 >= CUT
            x += (1.0 * (speed_after if after else 1.0)) / 24.0
            off += (0.25 * (pan_after if after else 1.0)) / 24.0
        cams = {"Camera": {"pos": pos, "aim": aim, "lens": 35}}
        return self.run_cut(cams, s, kind="connected", line=[[-10, 0], [10, 0]], name=name)

    def test_connected_continuous_move_passes(self):
        rep, c = self.connected()
        self.assertTrue(c["CUT-CAM-VEL"]["passed"], c["CUT-CAM-VEL"]["value"])
        self.assertTrue(c["CUT-CAM-ROT"]["passed"], c["CUT-CAM-ROT"]["value"])
        self.assertLess(c["CUT-CAM-VEL"]["value"], 0.01)

    def test_connected_speed_kick_fails(self):
        rep, c = self.connected(speed_after=2.0, name="kick")
        self.assertFalse(c["CUT-CAM-VEL"]["passed"])
        self.assertGreater(c["CUT-CAM-VEL"]["value"], 0.3)

    def test_connected_pan_reversal_fails(self):
        rep, c = self.connected(pan_after=-1.0, name="rev")
        self.assertFalse(c["CUT-CAM-ROT"]["passed"])

    def test_subject_out_of_frame_in_shot_b(self):
        cams, s = self.cams((3.0, -3.0, 0.5), b_aim_shift=(12.0, -2.0, 0.0))  # B looks far ahead of the runner
        rep, c = self.run_cut(cams, s, name="away")
        bad = [x for x in rep.checks if x["id"] == "SHOT-SUBJ-IN-FRAME:B"][0]
        self.assertFalse(bad["passed"])
        good = [x for x in rep.checks if x["id"] == "SHOT-SUBJ-IN-FRAME:A"][0]
        self.assertTrue(good["passed"])


if __name__ == "__main__":
    unittest.main()
