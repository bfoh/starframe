#!/usr/bin/env python3
"""End-to-end studio-identity pipeline on a 2D logo (system python driver).

    python3 run_logo_pipeline.py --out OUT [--logo LOGO.png] [--every 24] [--stage motion]

Without --logo, a generic test logo is generated (make_test_logo.py).
Steps:
 1. trace     logo_reconstruct.py   -> logo.json + trace fidelity report
 2. 3D+frame  demo_logo_final_frame, plain and ray-aligned extrusion
              (logo_to_3d.ray_align for the lock-up lens --lens, default 85)
 3. compare   silhouette_compare.py for ortho + a lens sweep -> table
 4. assembly  demo_wordmark_assembly, ray-aligned at --lens, proof stills every N
              frames (--every 1 = the full motion proof) -> motion_qc +
              silhouette of the animation's LAST frame vs the logo
Writes OUT/PIPELINE_SUMMARY.md. Exit 1 if a required check fails.
"""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parent
SCRIPTS = SKILL / "scripts"
MOTION_QC = SKILL.parent / "animation-motion" / "scripts" / "motion_qc.py"
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe import paths  # noqa: E402

LENSES = (300.0, 135.0, 85.0, 50.0)


def blender(script, *args, log=None):
    cmd = ["nice", "-n", "19", paths.blender(), "-b", "--factory-startup", "--python-exit-code", "1",
           "--python", str(script), "--", *map(str, args)]
    with open(log, "w") if log else open("/dev/null", "w") as fh:
        r = subprocess.run(stdin=subprocess.DEVNULL, args=cmd, stdout=fh, stderr=subprocess.STDOUT)
    if r.returncode != 0:
        raise SystemExit(f"Blender failed: {script.name} (see {log})")


def py(script, *args):
    r = subprocess.run(stdin=subprocess.DEVNULL, args=[sys.executable, str(script), *map(str, args)], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--logo")
    ap.add_argument("--every", type=int, default=24)
    ap.add_argument("--stage", default="motion")
    ap.add_argument("--lens", type=float, default=85.0, help="lock-up focal length (a creative choice)")
    a = ap.parse_args()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    logo = a.logo
    if not logo:
        blender(HERE / "make_test_logo.py", "--out", out, log=out / "make_test_logo.log")
        logo = str(out / "test_logo.png")
    lines = [f"# Logo pipeline summary", "", f"Source logo: `{logo}`", ""]
    ok = True
    rc, txt = py(SCRIPTS / "logo_reconstruct.py", logo, "--out", out / "logo", "--height-m", "1.0")
    if not (out / "logo.json").exists():
        raise SystemExit("trace failed: " + txt)
    ok &= rc == 0
    lines += ["## 1. Trace fidelity", "", f"`{txt}`", "", (out / "logo_fidelity.md").read_text(), ""]
    lines += ["## 2-3. Final-frame silhouette by lens (front plane matched to the logo)", "",
              "Plain extrusion vs ray-aligned extrusion (back faces scaled onto the lock-up camera's view rays, "
              f"aligned for {int(a.lens)} mm).", "",
              "| Geometry | Camera | IoU | boundary p95 (% height) | precision | recall | result |",
              "|---|---|---|---|---|---|---|"]
    for geo, extra in (("plain", []), ("ray-aligned", ["--opt", "align=rays", "--opt", f"align_lens={int(a.lens)}"])):
        d = out / f"final_frame_{geo}"
        blender(HERE / "demo_logo_final_frame.py", "--out", d, "--render", "1", "--stage", "lookdev",
                "--res", "800x450", "--samples", "32", "--save-blend", "0", "--opt", f"logo={out / 'logo.json'}",
                "--opt", f"cam={int(a.lens)}", "--opt", "lenses=ortho," + ",".join(str(int(x)) for x in LENSES),
                *extra, log=out / f"final_frame_{geo}.log")
        for tag in ["ortho"] + [f"{int(x)}mm" for x in LENSES]:
            base = d / f"qc_sil_{tag}"
            py(SCRIPTS / "silhouette_compare.py", logo, d / f"final_mask_{tag}.png", "--out", base)
            j = json.loads((pathlib.Path(str(base) + ".json")).read_text())
            c = {x["id"]: x["value"] for x in j["checks"]}
            lines.append(f"| {geo} | {tag} | {c.get('SIL-IOU')} | {c.get('SIL-BOUNDARY-P95')} | "
                         f"{c.get('SIL-PRECISION')} | {c.get('SIL-RECALL')} | {'PASS' if j['passed'] else 'FAIL'} |")
            if (geo, tag) in (("plain", "ortho"), ("ray-aligned", f"{int(a.lens)}mm")):
                ok &= j["passed"]   # the build reproduces the logo; the aligned lock-up is exact
    lines += ["", "A plain extrusion only matches in orthographic. Ray-aligned geometry matches at the lens it "
              "was aligned for; at other lenses it is no better than plain, so re-align whenever the lock-up "
              "camera changes.", ""]
    asm = out / "assembly"
    blender(HERE / "demo_wordmark_assembly.py", "--out", asm, "--render", "1", "--every", str(a.every), "--stage", a.stage,
            "--save-blend", "0", "--opt", f"logo={out / 'logo.json'}", "--opt", f"lens={int(a.lens)}", "--opt", "align=rays",
            log=out / "assembly.log")
    rc, txt = py(MOTION_QC, asm / "track.json", "--out", asm / "qc_motion", "--points", asm / "points.npz",
                 "--min-clearance", "0.002")
    ok &= rc == 0
    lines += ["", "## 4. Wordmark assembly", "", f"Motion QC: `{txt}`", ""]
    if (asm / "final_mask.png").exists():
        rc, txt = py(SCRIPTS / "silhouette_compare.py", logo, asm / "final_mask.png", "--out", asm / "qc_silhouette")
        ok &= rc == 0
        lines.append(f"Final frame of the animation vs logo: `{txt}`")
    else:
        ok = False
        lines.append("Final-frame silhouette of the animation: final_mask.png missing (see assembly.log).")
    (out / "PIPELINE_SUMMARY.md").write_text("\n".join(lines) + "\n")
    print(("PASS" if ok else "FAIL"), out / "PIPELINE_SUMMARY.md")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
