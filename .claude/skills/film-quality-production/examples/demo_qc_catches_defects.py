#!/usr/bin/env python3
"""Demo + self-test: the QC tools must catch defects we inject on purpose.

    python3 demo_qc_catches_defects.py --out OUT

Builds a 6 s 24 fps clip (numpy frames, ffmpeg encode; no client material):
  - a slow pan across a static fractal still that triples its speed at 3.0 s
    (a camera "kick")
  - 3 black frames at 2.0 s (a failed render / missing frames)
  - a 0.9 s frozen picture from 4.5 s (repeated frames)
  - a tone with a 0.8 s dropout from 1.0 s
then runs media_inspect.py, video_motion.py and review_pack.py and checks
that each defect is reported at the right time. A clean variant with the
defects whitelisted must pass. Exit 1 if any expectation fails.
"""
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
S = HERE.parent / "scripts"
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe import paths  # noqa: E402

FPS = 24


def make_clip(out):
    """Frames are composed in numpy and only ENCODED by ffmpeg.

    (v1 panned over testsrc2, whose own moving elements dominated the phase
    correlation. v2 injected the defects with an ffmpeg filter graph in which
    `split` fed both inputs of `freezeframes`; under heavy CPU load that graph
    deadlocked: every ffmpeg thread parked on a condition variable, measured
    20 Nov 2026. Composing the frames here keeps the test deterministic.)"""
    import shutil
    import numpy as np
    from PIL import Image
    still = out.parent / "pan_still.png"
    subprocess.run(stdin=subprocess.DEVNULL, args=[paths.ffmpeg(), "-nostdin", "-hide_banner", "-v", "error", "-y",
                   "-f", "lavfi", "-i", "mandelbrot=s=1600x480:start_scale=0.6", "-frames:v", "1", str(still)],
                   check=True)
    src = np.asarray(Image.open(still).convert("RGB"))
    fdir = out.parent / "_defect_frames"
    shutil.rmtree(fdir, ignore_errors=True)
    fdir.mkdir(parents=True)
    frames = []
    for n in range(6 * FPS):
        t = n / FPS
        x = int(30 * t if t < 3 else 90 + 90 * (t - 3))   # pan 30 px/s, x3 at 3.0 s (a camera "kick")
        f = src[60:420, x:x + 640].copy()
        if 48 <= n <= 50:
            f[:] = 0                                       # 3 black frames at 2.0 s
        frames.append(f)
    for n in range(108, 130):
        frames[n] = frames[107]                            # frozen picture from 4.5 s
    for n, f in enumerate(frames):
        Image.fromarray(f).save(fdir / f"f{n:04d}.png")
    cmd = [paths.ffmpeg(), "-nostdin", "-hide_banner", "-v", "error", "-y",
           "-framerate", str(FPS), "-start_number", "0", "-i", str(fdir / "f%04d.png"),
           "-f", "lavfi", "-i", "sine=f=330:d=6:sample_rate=48000",
           "-af", "volume=enable='between(t,1,1.8)':volume=0",   # 0.8 s audio dropout from 1.0 s
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
           "-c:a", "aac", "-b:a", "128k", "-shortest", str(out)]
    subprocess.run(stdin=subprocess.DEVNULL, args=cmd, check=True)
    shutil.rmtree(fdir, ignore_errors=True)
    return out


def run(script, *args):
    r = subprocess.run(stdin=subprocess.DEVNULL, args=[sys.executable, str(S / script), *map(str, args)], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def checks_of(base):
    j = json.load(open(str(base) + ".json"))
    return {c["id"]: c for c in j["checks"]}, j["passed"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    clip = make_clip(out / "defects.mp4")
    exp = []

    def expect(name, cond, detail=""):
        exp.append((name, bool(cond), detail))

    run("media_inspect.py", clip, "--out", out / "media", "--fps", FPS, "--frames", 6 * FPS,
        "--width", 640, "--height", 360)
    c, passed = checks_of(out / "media")
    expect("media: run fails overall", not passed)
    blk = c["MEDIA-BLACK"]["value"]
    expect("media: black at ~2.0 s found", any(abs(e["start"] - 2.0) < 0.1 for e in blk), blk)
    frz = c["MEDIA-FREEZE"]["value"]
    expect("media: freeze at ~4.5 s found", any(abs(e["start"] - 4.46) < 0.2 for e in frz), frz)
    expect("media: frame count exact", c["MEDIA-FRAMES"]["passed"], c["MEDIA-FRAMES"]["value"])
    sil = c.get("AUDIO-SILENCE", {}).get("value", [])
    expect("media: audio dropout at ~1.0 s found", any(abs(e["start"] - 1.0) < 0.15 for e in sil), sil)

    run("media_inspect.py", clip, "--out", out / "media_whitelisted", "--fps", FPS, "--frames", 6 * FPS,
        "--width", 640, "--height", 360, "--allow-black", "1.9-2.2", "--allow-freeze", "4.3-5.5",
        "--allow-silence", "0.9-1.9")
    c2, passed2 = checks_of(out / "media_whitelisted")
    expect("media: passes when the same events are planned", passed2,
           [k for k, v in c2.items() if not v["passed"]])

    run("video_motion.py", clip, "--out", out / "motion", "--fps", FPS)
    m, _ = checks_of(out / "motion")
    kicks = m["VID-PAN-KICK"]["value"]
    expect("motion: speed kick near frame 72 found", any(abs(k - 72) <= 3 for k in kicks), kicks)
    expect("motion: pan speed measured (14.1 %W/s after the kick)",
           12.0 <= m["VID-PAN-SPEED"]["value"] <= 16.5, m["VID-PAN-SPEED"]["value"])

    rc, txt = run("review_pack.py", clip, "--out", out / "review", "--fps", FPS, "--title", "QC self-test",
                  "--intent", "slow, steady pan", "--qc", str(out / "media.json"), str(out / "motion.json"))
    expect("review pack built", rc == 0 and (out / "review" / "review.mp4").exists(), txt[-300:])

    lines = ["# QC self-test: injected defects", ""]
    lines += [f"- {'PASS' if ok else 'FAIL'}  {n}" + (f"  ({d})" if not ok else "") for n, ok, d in exp]
    (out / "SELFTEST.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    sys.exit(0 if all(ok for _, ok, _ in exp) else 1)


if __name__ == "__main__":
    main()
