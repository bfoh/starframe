#!/usr/bin/env python3
"""EffectCraft Test C: restrained finishing of the TIPSY Proof 01 lit footage, measured against the original.

    python3 tipsy_finish.py --src productions/tipsy_pilot001/stages/motion/v8_lit_960/frames \
        --out sandbox/effectcraft/testC [--first 144 --count 168]

The Blender frames are imported by path (read-only; nothing is written next to them). Two comps:
  TestC_original  the footage alone (identity check: must equal the Blender frames)
  TestC_finish    footage + one adjustment layer: Curves (lift the letter faces toward warm white,
                  hold the navy blacks, roll highlights off so nothing clips; a slight warm split in
                  the mids) + Vignette 12. Nothing else: no glow, flare, grain, text or brand element.
Renders both with the CLI (PNG + H.264), then measures: frame count, identity of the original comp,
clipping, black level, contrast, letter-face luma and warmth (Lab b*), navy drift (dE2000), per-frame
change; and writes the normal-speed side-by-side (ffmpeg hstack, 928x522 halves; under the 1920 rule).
"""
import argparse
import json
import pathlib
import subprocess
import sys
import time

import numpy as np
from PIL import Image
from skimage.color import rgb2lab, deltaE_ciede2000

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcp_client import Mcp, text_of, ROOT, CLI  # noqa: E402

FFMPEG = str(pathlib.Path.home() / ".local/bin/ffmpeg")
GRADE = {"rgb": "0,0 0.06,0.05 0.6,0.70 0.9,0.95 1,1",
         "red": "0,0 0.6,0.615 1,1",
         "blue": "0,0 0.6,0.585 1,1"}
VIGNETTE = 12.0

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--src", default=str(ROOT / "productions/tipsy_pilot001/stages/motion/v8_lit_960/frames"))
ap.add_argument("--out", default=str(ROOT / "sandbox/effectcraft/testC"))
ap.add_argument("--first", type=int, default=144)
ap.add_argument("--count", type=int, default=168)
ap.add_argument("--label", default="Proof 01 v8 path",
                help="what the source is, printed on the side-by-side (was hard-coded 'v8 path' until 22 Nov 2026)")
a = ap.parse_args()
LABEL = a.label
SRC, OUT = pathlib.Path(a.src), pathlib.Path(a.out)
OUT.mkdir(parents=True, exist_ok=True)
dur = a.count / 24.0
log, timing = [], {}
m = Mcp()


def call(tool, args):
    t0 = time.time()
    res = m.call(tool, args)
    txt = text_of(res)
    err = bool(res.get("isError")) if isinstance(res, dict) else False
    log.append({"tool": tool, "args": args, "seconds": round(time.time() - t0, 3), "is_error": err, "reply": txt[:3000]})
    if err:
        raise SystemExit(f"step failed: {tool} {args}: {txt[:400]}")
    try:
        return json.loads(txt)
    except Exception:
        return txt


def ex(cmd, **p):
    return call("execute_command", {"command": cmd, "params": p})


t0 = time.time()
try:
    call("open_project", {"new": True})
    item = ex("file.import", paths=[str(SRC / f"f{a.first:04d}.png")], sequence=True, frameRate=24)["items"][0]
    proj = call("get_project", {})
    info = next(i for i in proj["items"] if i["id"] == item)
    ex("comp.new", name="TestC_original", width=960, height=540, frameRate=24, duration=dur, background="#000000", open=True)
    ex("layer.addItem", item=item)
    ex("comp.new", name="TestC_finish", width=960, height=540, frameRate=24, duration=dur, background="#000000", open=True)
    ex("layer.addItem", item=item)
    ex("layer.newAdjustment")
    call("add_effect", {"layer": "#1", "effect": "ec.color.curves", "values": GRADE})
    call("add_effect", {"layer": "#1", "effect": "ec.stylize.ccvignette", "values": {"amount": VIGNETTE}})
    comp = call("get_comp", {})
    call("save_project", {"path": str(OUT / "TestC_tipsy_finish.ecproj")})
finally:
    m.close()
timing["build_s"] = round(time.time() - t0, 2)
json.dump(log, open(OUT / "testC_commands.json", "w"), indent=1)

for name in ("TestC_original", "TestC_finish"):
    (OUT / "frames" / name).mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    r = subprocess.run([CLI, "--project", str(OUT / "TestC_tipsy_finish.ecproj"), "render", "--comp", name, "--out",
                        str(OUT / "frames" / name / f"{name}.png"), "--format", "png", "--channels", "rgb"],
                       capture_output=True, text=True)
    timing[f"{name}_png_s"] = round(time.time() - t0, 2)
    if r.returncode:
        raise SystemExit(r.stderr[-800:])
t0 = time.time()
r = subprocess.run([CLI, "--project", str(OUT / "TestC_tipsy_finish.ecproj"), "render", "--comp", "TestC_finish",
                    "--out", str(OUT / "TestC_finish.mp4"), "--format", "h264"], capture_output=True, text=True)
timing["TestC_finish_mp4_s"] = round(time.time() - t0, 2)

# ---------------------------------------------------------------- measure
orig = sorted((OUT / "frames/TestC_original").glob("*.png"))
fin = sorted((OUT / "frames/TestC_finish").glob("*.png"))
W = np.array([0.2126, 0.7152, 0.0722])
q = {"source": str(SRC), "first": a.first, "count": a.count, "item": info, "comp": {k: comp.get(k) for k in
     ("name", "width", "height", "frameRate", "duration")}, "frames_original": len(orig), "frames_finish": len(fin),
     "timing_s": timing, "grade": GRADE, "vignette": VIGNETTE}
ident, rows = [], []
for k in range(min(len(orig), len(fin), a.count)):
    s = np.asarray(Image.open(SRC / f"f{a.first + k:04d}.png").convert("RGB")).astype(float)
    o = np.asarray(Image.open(orig[k]).convert("RGB")).astype(float)
    f = np.asarray(Image.open(fin[k]).convert("RGB")).astype(float)
    ident.append(float(np.abs(o - s).mean()))
    ls, lf = s @ W, f @ W
    face = ls > 90          # letter faces/sides lit enough to be "subject"; navy world is ~13
    navy = ls < 30
    lab_s, lab_f = rgb2lab(s / 255.0), rgb2lab(f / 255.0)
    row = {"frame": a.first + k,
           "clip_src": float((ls >= 254).mean()), "clip_fin": float((lf >= 254).mean()),
           "p1_src": float(np.percentile(ls, 1)), "p1_fin": float(np.percentile(lf, 1)),
           "p99_src": float(np.percentile(ls, 99)), "p99_fin": float(np.percentile(lf, 99)),
           "contrast_src": float(np.percentile(ls, 95) - np.percentile(ls, 5)),
           "contrast_fin": float(np.percentile(lf, 95) - np.percentile(lf, 5)),
           "mean_change": float(np.abs(f - s).mean())}
    if face.any():
        row.update({"face_luma_src": float(ls[face].mean()), "face_luma_fin": float(lf[face].mean()),
                    "face_b_src": float(lab_s[face][:, 2].mean()), "face_b_fin": float(lab_f[face][:, 2].mean())})
    if navy.any():
        row["navy_dE2000"] = float(deltaE_ciede2000(lab_s[navy], lab_f[navy]).mean())
    rows.append(row)


def agg(key, fn=np.mean):
    v = [r[key] for r in rows if key in r]
    return round(float(fn(v)), 4) if v else None


q["identity_original_vs_blender_mean_abs_levels"] = {"mean": round(float(np.mean(ident)), 4),
                                                     "max_frame": round(float(np.max(ident)), 4)}
for k in ("clip_src", "clip_fin"):
    q[f"{k}_max_share"] = agg(k, np.max)
for k in ("p1_src", "p1_fin", "p99_src", "p99_fin", "contrast_src", "contrast_fin", "face_luma_src", "face_luma_fin",
          "face_b_src", "face_b_fin", "navy_dE2000", "mean_change"):
    q[f"{k}_mean"] = agg(k)
q["navy_dE2000_max"] = agg("navy_dE2000", np.max)
# temporal stability: per-frame change of the finish should track the original's
d_src = [float(np.abs(np.asarray(Image.open(SRC / f"f{a.first + k + 1:04d}.png").convert("L")).astype(float) -
                      np.asarray(Image.open(SRC / f"f{a.first + k:04d}.png").convert("L")).astype(float)).mean())
         for k in range(len(rows) - 1)]
d_fin = [float(np.abs(np.asarray(Image.open(fin[k + 1]).convert("L")).astype(float) -
                      np.asarray(Image.open(fin[k]).convert("L")).astype(float)).mean()) for k in range(len(rows) - 1)]
q["frame_to_frame_change_corr"] = round(float(np.corrcoef(d_src, d_fin)[0, 1]), 4)
q["frame_to_frame_change_ratio_max"] = round(float(max(f_ / max(s_, 1e-6) for s_, f_ in zip(d_src, d_fin))), 3)
json.dump({"summary": q, "frames": rows}, open(OUT / "testC_measures.json", "w"), indent=1)

# ---------------------------------------------------------------- side by side (normal speed)
sbs = OUT / "TestC_side_by_side.mp4"
from PIL import ImageDraw  # noqa: E402
lab = Image.new("RGBA", (1872, 552), (0, 0, 0, 0))
dl = ImageDraw.Draw(lab)
dl.text((10, 9), f"ORIGINAL - Blender Cycles lit, {LABEL} (no finishing)", fill=(235, 235, 235, 255))
dl.text((946, 9), "EFFECTCRAFT FINISH - Curves (face lift, warm mids, highlight roll-off) + Vignette 12",
        fill=(235, 235, 235, 255))
lab.save(OUT / "sbs_labels.png")
fc = ("[0:v]scale=928:522:flags=lanczos,pad=936:552:4:30:color=0x101010[a];"
      "[1:v]scale=928:522:flags=lanczos,pad=936:552:4:30:color=0x101010[b];[a][b]hstack=inputs=2[h];"
      "[h][2:v]overlay=0:0[v]")
subprocess.run([FFMPEG, "-nostdin", "-y", "-loglevel", "error", "-framerate", "24", "-start_number", str(a.first),
                "-i", str(SRC / "f%04d.png"), "-framerate", "24", "-i", str(OUT / "frames/TestC_finish/TestC_finish_%05d.png"), "-i", str(OUT / "sbs_labels.png"),
                "-filter_complex", fc, "-map", "[v]", "-frames:v", str(a.count), "-c:v", "libx264", "-crf", "16",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(sbs)], check=True)
print(json.dumps(q, indent=1))
