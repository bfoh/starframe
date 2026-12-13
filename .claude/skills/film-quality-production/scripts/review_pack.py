#!/usr/bin/env python3
"""Build a normal-speed review pack for a proof or cut (system python + ffmpeg).

    python3 review_pack.py SRC --out DIR [--fps 24] [--title "B03 water contact v4"]
        [--compare OLD.mp4] [--intent "what the shot must make the audience feel"]
        [--qc report.json ...]

SRC is a video or an image pattern ('frames/f%04d.png').
Writes:
  review.mp4         the shot at its TRUE frame rate, with a caption band ABOVE
                     the picture (title, frame, timecode); nothing covers the image
  compare.mp4        old | new side by side at normal speed (with --compare)
  strips/strip_NN.png every frame, 12 per row (= half a second), numbered:
                     the only honest way to show motion to a reader of stills
  onion.png          motion trail: moving pixels from every k-th frame over the
                     median background, older = fainter (spacing + arcs at a glance)
  motion.png         per-frame change, global pan speed (%W/s) and luma curves
  contact.png        12 evenly spaced frames with timecodes
  CRITIC_BRIEF.md    instructions for a zero-context critic (what to watch, what
                     to report, what NOT to score)
  DIRECTOR_REVIEW.md the review sheet for the Director; approval is recorded only
                     from the Director's own words (gate.py approve --quote)
  review_manifest.json
Why: the STARBOY and HOME MADE audits found work approved from stills and
3-still critic sheets that "had not been watched at normal speed by anyone".
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent))

from starframe import media, paths, plot  # noqa: E402

FONTS = ["/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def _font():
    for f in FONTS:
        if os.path.exists(f):
            return f
    return None


def _safe(t):
    return re.sub(r"[^A-Za-z0-9 _.\-+/()#]", " ", t or "")[:80]


def _ff(args):
    r = subprocess.run(stdin=subprocess.DEVNULL, args=[paths.ffmpeg(), "-nostdin", "-hide_banner", "-v", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-800:])


def _in(src, fps):
    return (["-framerate", str(fps)] if "%" in str(src) else []) + ["-i", str(src)]


def read_rgb(src, width, fps):
    ff = paths.ffmpeg()
    vf = f"scale={width}:-2:flags=area"
    base = [ff, "-nostdin", "-hide_banner", "-v", "error"] + _in(src, fps)
    q = subprocess.run(stdin=subprocess.DEVNULL, args=base + ["-frames:v", "1", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    h = len(q.stdout) // (width * 3)
    p = subprocess.run(stdin=subprocess.DEVNULL, args=base + ["-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    raw = np.frombuffer(p.stdout, dtype=np.uint8)
    n = len(raw) // (width * h * 3)
    return raw[: n * width * h * 3].reshape(n, h, width, 3)


def review_video(src, out, fps, title):
    font = _font()
    band = "pad=iw:ih+48:0:48:black"
    if font:
        t = _safe(title)
        band += (f",drawtext=fontfile={font}:text='{t}':x=12:y=14:fontsize=20:fontcolor=white"
                 f",drawtext=fontfile={font}:text='frame %{{eif\\:n+1\\:d}}   %{{pts\\:hms}}':"
                 f"x=w-tw-12:y=14:fontsize=20:fontcolor=0xBBBBBB")
    media.encode(src, out, fps=fps, crf=18, extra_vf=band) if "%" in str(src) else \
        _ff(["-i", str(src), "-vf", band + ",pad=ceil(iw/2)*2:ceil(ih/2)*2", "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", str(out)])
    return out


def compare_video(old, new, out, fps, h=360):
    font = _font()
    lab = (lambda t: f",drawtext=fontfile={font}:text='{t}':x=10:y=10:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6"
           ) if font else (lambda t: "")
    fc = (f"[0:v]scale=-2:{h},setsar=1,fps={fps}{lab('BEFORE')}[a];[1:v]scale=-2:{h},setsar=1,fps={fps}{lab('AFTER')}[b];"
          f"[a][b]hstack=inputs=2:shortest=0,pad=ceil(iw/2)*2:ceil(ih/2)*2[v]")
    _ff(_in(old, fps) + _in(new, fps) + ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                                         "-crf", "20", str(out)])
    return out


def strips(frames, out_dir, fps, per_row=12, rows_per_img=8):
    os.makedirs(out_dir, exist_ok=True)
    n, h, w, _ = frames.shape
    lab = 14
    paths_out = []
    per_img = per_row * rows_per_img
    for k in range(0, n, per_img):
        chunk = frames[k:k + per_img]
        rows = (len(chunk) + per_row - 1) // per_row
        sheet = Image.new("RGB", (per_row * (w + 2), rows * (h + lab + 2)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for i, fr in enumerate(chunk):
            r, c = divmod(i, per_row)
            x, y = c * (w + 2), r * (h + lab + 2)
            sheet.paste(Image.fromarray(fr), (x, y + lab))
            f = k + i + 1
            d.text((x + 2, y + 1), f"{f}  {(f - 1) / fps:.2f}s", fill=(230, 230, 230) if (f - 1) % fps else (255, 200, 60))
        p = os.path.join(out_dir, f"strip_{k // per_img + 1:02d}.png")
        sheet.save(p)
        paths_out.append(p)
    return paths_out


def onion(frames, out, samples=10):
    n = len(frames)
    f = frames.astype(np.float32) / 255.0
    bg = np.median(f[:: max(1, n // 48)], axis=0)
    idx = np.linspace(0, n - 1, min(samples, n)).round().astype(int)
    img = bg * 0.45
    for j, i in enumerate(idx):
        m = (np.abs(f[i] - bg).sum(axis=2) > 0.10)[..., None]
        a = 0.30 + 0.70 * (j / max(1, len(idx) - 1))
        img = np.where(m, img * (1 - a) + f[i] * a, img)
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(out)
    return [int(i) + 1 for i in idx]


def contact(frames, out, fps, k=12):
    n, h, w, _ = frames.shape
    idx = np.linspace(0, n - 1, min(k, n)).round().astype(int)
    cols = 4
    rows = (len(idx) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 4), rows * (h + 18)), (15, 15, 15))
    d = ImageDraw.Draw(sheet)
    for j, i in enumerate(idx):
        r, c = divmod(j, cols)
        sheet.paste(Image.fromarray(frames[i]), (c * (w + 4), r * (h + 18) + 16))
        d.text((c * (w + 4) + 3, r * (h + 18) + 2), f"f{i + 1}  {(i) / fps:.2f}s", fill=(230, 230, 230))
    sheet.save(out)


CRITIC = """# Critic brief: {title}

You are a zero-context critic. You have not seen the brief discussions, the
earlier versions or anyone's opinion of this work. Your job is to describe
what the motion DOES on screen, frame-accurately, and where it fails.

## What you must look at, in this order
1. `strips/` - EVERY frame, 12 per row (one row = 0.5 s at {fps} fps). Read
   the motion from the spacing between frames, not from single stills.
2. `onion.png` - the motion trail (older frames fainter): arcs, spacing, overshoot.
3. `motion.png` - per-frame change and global pan speed; spikes = pops or bumps.
4. `contact.png` - composition at 12 moments.
The Director judges `review.mp4` at normal speed. You cannot play video, so
say plainly which judgements need real-time viewing and do not guess them.

## Intent (what the shot must achieve)
{intent}

## Report format
- Per issue: frame range, what happens on screen, why it reads wrong
  (physics, timing, continuity, composition, light, legibility), severity
  (blocks / weakens / polish), and the smallest test that would confirm it.
- Separate OBSERVED (visible in the frames) from INFERRED (your explanation).
- Do NOT score the work out of 10. Do NOT approve or reject it. Scores from
  critics are not Director approval and are not used as gates.
- Do NOT suggest adding particles, flares, glow or extra elements unless the
  intent above asks for them; fix the motion first.

## Measured QC (scripts, not opinions)
{qc}
"""

DIRECTOR = """# Director review: {title}

Watch `review.mp4` at normal speed, full screen, at least twice, before
looking at anything else. {compare_line}

| Question | Your answer |
|---|---|
| Does the movement do what you intended? Where does it not? | |
| Does anything look like flat motion graphics rather than objects in a world? | |
| Do camera and transitions feel continuous? | |
| Do materials, light and contacts (water, air, surfaces) convince? | |
| Anything to change before the next stage? | |

## Decision (your words are recorded verbatim)
- [ ] Approved for the next stage: ______________________
- [ ] Revise (notes above)
- [ ] Reject this direction

Approval is recorded only from your own words:
`python3 .claude/skills/film-quality-production/scripts/gate.py approve PRODUCTION STAGE --quote "<your exact words>"`
Automated QC results and critic notes are evidence for you, never a substitute
for this decision.

## Evidence in this pack
- review.mp4 (normal speed{fps_note}), strips/ (every frame), onion.png, motion.png, contact.png
{qc}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=float, default=24.0)
    ap.add_argument("--title", default="")
    ap.add_argument("--compare")
    ap.add_argument("--intent", default="(not stated: ask the Director before critiquing)")
    ap.add_argument("--qc", nargs="*", default=[])
    ap.add_argument("--thumb", type=int, default=160)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    title = a.title or pathlib.Path(a.src).stem
    review_video(a.src, out / "review.mp4", a.fps, title)
    if a.compare:
        compare_video(a.compare, a.src, out / "compare.mp4", a.fps)
    fr = read_rgb(a.src, a.thumb, a.fps)
    st = strips(fr, out / "strips", a.fps)
    on = onion(read_rgb(a.src, 480, a.fps), out / "onion.png")
    contact(read_rgb(a.src, 320, a.fps), out / "contact.png", a.fps)
    import video_motion as VM
    A = VM.analyse(a.src, a.fps, 192, a.fps if "%" in a.src else None)
    xs = list(range(1, A["n"] + 1))
    plot.chart(str(out / "motion.png"), [("frame-to-frame change", xs, A["diff"]),
                                         ("global pan speed (%W/s)", xs, A["pan_pctw_s"]),
                                         ("mean luma", xs, A["luma"])],
               title=f"Motion energy  {title}", marks=[c + 1 for c in A["cuts"]])
    qc_lines = []
    for q in a.qc:
        try:
            j = json.load(open(q))
            fails = [c["id"] for c in j.get("checks", []) if not c["passed"] and c.get("severity") == "fail"]
            warns = [c["id"] for c in j.get("checks", []) if not c["passed"] and c.get("severity") == "warn"]
            qc_lines.append(f"- {j.get('title', q)}: {'PASS' if j.get('passed') else 'FAIL'}"
                            + (f"; fails {fails}" if fails else "") + (f"; warns {warns}" if warns else "")
                            + f" (`{q}`)")
        except Exception as e:  # noqa: BLE001
            qc_lines.append(f"- {q}: unreadable ({e})")
    qc = "\n".join(qc_lines) or "- none attached"
    (out / "CRITIC_BRIEF.md").write_text(CRITIC.format(title=title, fps=int(a.fps), intent=a.intent, qc=qc))
    (out / "DIRECTOR_REVIEW.md").write_text(DIRECTOR.format(
        title=title, qc=qc, fps_note=f", {a.fps:g} fps",
        compare_line="Then watch `compare.mp4` (before | after)." if a.compare else ""))
    man = {"src": str(a.src), "fps": a.fps, "frames": int(len(fr)), "title": title, "strips": st,
           "onion_frames": on, "cuts": [c + 1 for c in A["cuts"]], "qc": a.qc, "compare": a.compare}
    (out / "review_manifest.json").write_text(json.dumps(man, indent=1))
    print("SF_REVIEW_OK", out)


if __name__ == "__main__":
    main()
