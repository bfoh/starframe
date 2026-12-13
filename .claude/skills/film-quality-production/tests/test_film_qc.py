"""Unit tests: gates only open with the Director's words; lessons; render cost.

    python3 -m unittest discover -s .claude/skills/film-quality-production/tests -v
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve()
S = HERE.parents[1] / "scripts"
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(S))

import render_bench  # noqa: E402


def gate(*args, env=None):
    r = subprocess.run([sys.executable, str(S / "gate.py"), *map(str, args)], capture_output=True, text=True, env=env)
    return r.returncode, r.stdout + r.stderr


class Gates(unittest.TestCase):
    def test_gate_sequence(self):
        with tempfile.TemporaryDirectory() as d:
            prod = pathlib.Path(d) / "prod"
            self.assertEqual(gate("init", prod, "--title", "test")[0], 0)
            self.assertNotEqual(gate("init", prod)[0], 0, "init must not overwrite")
            # storyboard opens; scene waits for the chosen board; blocking waits for the approved scene
            self.assertEqual(gate("can-start", prod, "storyboard")[0], 0)
            self.assertNotEqual(gate("can-start", prod, "scene")[0], 0)
            self.assertNotEqual(gate("can-start", prod, "blocking")[0], 0)
            self.assertNotEqual(gate("approve", prod, "scene", "--quote", "yes")[0], 0)
            self.assertEqual(gate("approve", prod, "storyboard", "--quote", "develop A")[0], 0)
            self.assertEqual(gate("can-start", prod, "scene")[0], 0)
            self.assertNotEqual(gate("can-start", prod, "blocking")[0], 0)
            self.assertEqual(gate("approve", prod, "scene", "--quote", "good")[0], 0)
            self.assertEqual(gate("can-start", prod, "blocking")[0], 0)
            self.assertNotEqual(gate("can-start", prod, "motion")[0], 0)
            self.assertNotEqual(gate("approve", prod, "blocking", "--quote", " ")[0], 0, "empty quote refused")
            # lookdev cannot be approved before motion is approved
            self.assertNotEqual(gate("approve", prod, "lookdev", "--quote", "yes")[0], 0)
            # failed QC blocks approval unless the Director overrules knowingly
            rep = pathlib.Path(d) / "qc.json"
            rep.write_text(json.dumps({"title": "camera", "passed": False,
                                       "checks": [{"id": "CAM-ROLL", "passed": False, "severity": "fail"}]}))
            gate("record-qc", prod, "blocking", rep)
            self.assertNotEqual(gate("approve", prod, "blocking", "--quote", "go ahead")[0], 0)
            self.assertEqual(gate("approve", prod, "blocking", "--quote", "go ahead", "--despite-qc")[0], 0)
            self.assertEqual(gate("can-start", prod, "motion")[0], 0)
            g = json.loads((prod / "gates.json").read_text())
            self.assertEqual(g["stages"]["blocking"]["director_approval"]["quote"], "go ahead")
            self.assertTrue(g["stages"]["blocking"]["director_approval"]["despite_qc"])
            self.assertNotEqual(gate("can-start", prod, "final")[0], 0, "final needs its own approval")
            self.assertEqual(gate("revoke", prod, "blocking", "--reason", "test")[0], 0)
            self.assertNotEqual(gate("can-start", prod, "motion")[0], 0)

    def test_production_without_board_gates(self):
        """gates.json files from before the storyboard and scene stages keep their own order."""
        with tempfile.TemporaryDirectory() as d:
            prod = pathlib.Path(d) / "prod"
            gate("init", prod)
            p = prod / "gates.json"
            g = json.loads(p.read_text())
            g["order"] = ["blocking", "motion", "lookdev", "final"]
            del g["stages"]["storyboard"], g["stages"]["scene"]
            p.write_text(json.dumps(g))
            self.assertEqual(gate("status", prod)[0], 0)
            self.assertEqual(gate("can-start", prod, "blocking")[0], 0)
            self.assertNotEqual(gate("can-start", prod, "motion")[0], 0)
            code, out = gate("approve", prod, "storyboard", "--quote", "yes")
            self.assertNotEqual(code, 0)
            self.assertIn("no storyboard gate", out)


class Lessons(unittest.TestCase):
    def test_add_search_index(self):
        with tempfile.TemporaryDirectory() as d:
            env = dict(os.environ, SF_LESSONS_DIR=d)
            r = subprocess.run([sys.executable, str(S / "lessons.py"), "add", "--discipline", "animation",
                                "--title", "Spring overshoot collides kerned letters", "--symptom", "R and A touch",
                                "--cause", "overshoot 3 %", "--cause-status", "verified", "--fix", "zeta 1.0",
                                "--test", "MOT-CLEARANCE", "--source", "demo_lettering"], capture_output=True,
                               text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
            r = subprocess.run([sys.executable, str(S / "lessons.py"), "search", "kerned"], capture_output=True,
                               text=True, env=env)
            self.assertIn("Spring overshoot", r.stdout)
            self.assertIn("verified", (pathlib.Path(d) / "INDEX.md").read_text())


class RenderBench(unittest.TestCase):
    def test_summary_and_projection(self):
        log = {"settings": {"res": [320, 180], "samples": 4}, "load_start": [2.0], "load_end": [3.0],
               "frames": [{"frame": i, "seconds": s} for i, s in enumerate([30.0, 2.0, 2.2, 1.8, 2.0], 1)],
               "total_seconds": 38.0}
        s = render_bench.summarize(log, frames=100, to="640x360", to_samples=8)
        self.assertEqual(s["median_s"], 2.0)
        self.assertGreater(s["first_frame_overhead_s"], 25)
        self.assertAlmostEqual(s["projection"]["scale"], 8.0)
        self.assertIn("ESTIMATE", s["projection"]["kind"])
        busy = dict(log, load_start=[999.0])
        self.assertTrue(render_bench.summarize(busy)["contaminated"])

    def test_blender_log_parse(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "b.log"
            p.write_text("Fra:1 Mem:12M\n Time: 00:41.50 (Saving: 00:00.10)\n Time: 01:02.00 (Saving: 00:00.1)\n")
            r = render_bench.blender_log(p)
            self.assertEqual(r["frames"], 2)
            self.assertAlmostEqual(r["max_s"], 62.0)


class CutDetection(unittest.TestCase):
    def test_local_and_match_cues(self):
        from starframe import media
        import numpy as np
        rng = np.random.default_rng(0)
        diff = np.r_[0.0, 0.02 + 0.002 * rng.standard_normal(299)]
        peak = np.full(300, 0.8)
        diff[80:300] = 0.15 + 0.01 * rng.standard_normal(220)    # busy shots dominate: global threshold rises
        diff[60] = 0.09                                           # cut in a calm shot, small globally (STARBOY 565-like)
        diff[150], peak[150] = 0.20, 0.05                         # cut inside a busy shot: correlation peak collapses
        diff[250] = 0.6                                           # flash
        cuts, thr = media.cut_candidates(diff, peak)
        for f in (60, 150, 250):
            self.assertIn(f, cuts)
        self.assertGreater(thr, 0.20, "the old global rule alone would have missed frames 60 and 150")
        self.assertLessEqual(len(cuts), 5, cuts)


@unittest.skipUnless(os.environ.get("SF_SLOW_TESTS") == "1", "set SF_SLOW_TESTS=1 (ffmpeg, ~40 s)")
class InjectedDefects(unittest.TestCase):
    def test_selftest_demo(self):
        with tempfile.TemporaryDirectory() as d:
            r = subprocess.run([sys.executable, str(HERE.parents[1] / "examples" / "demo_qc_catches_defects.py"),
                                "--out", d], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout[-1500:])


if __name__ == "__main__":
    unittest.main()
