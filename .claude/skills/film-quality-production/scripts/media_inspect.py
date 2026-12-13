#!/usr/bin/env python3
"""Automated media inspection of a rendered film / proof (system python).

    python3 media_inspect.py FILE.mp4 --out OUT_BASE [--fps 24] [--frames 1008]
        [--width 1920 --height 1080] [--audio required|optional|none]
        [--lufs -23 --lufs-tol 0.5] [--max-true-peak -1.0]
        [--allow-black 0-0.5,41.5-42] [--allow-freeze 38-42]

Checks (MEASURED):
  MEDIA-DECODE       full decode without errors
  MEDIA-FRAMES       decoded frame count == expected
  MEDIA-FPS          container frame rate == expected
  MEDIA-SIZE         resolution (and even dimensions)
  MEDIA-PIXFMT       yuv420p for delivery / review players
  MEDIA-BLACK        no black segments outside the allowed windows
  MEDIA-FREEZE       no frozen segments outside the allowed windows (a render
                     that repeated frames, a missing shot, a stalled camera)
  AUDIO-PRESENT      audio stream present when required
  AUDIO-LOUDNESS     EBU R128 integrated loudness within target +/- tol
  AUDIO-TRUEPEAK     true peak <= max (dBTP)
  AUDIO-SILENCE      no silences outside allowed windows (WARN)
ffprobe is used when installed; otherwise ffmpeg -i parsing + full decode.
"""
import argparse
import json
import pathlib
import sys

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe import media  # noqa: E402
from starframe.report import Report  # noqa: E402


def _windows(s):
    out = []
    for part in (s or "").split(","):
        if part.strip():
            a, b = part.split("-")
            out.append((float(a), float(b)))
    return out


def _outside(events, allowed, tol=0.05):
    bad = []
    for e in events:
        st, en = e["start"], e.get("end") if e.get("end") is not None else e["start"]
        if not any(st >= a - tol and en <= b + tol for a, b in allowed):
            bad.append(e)
    return bad


def run(path, out, fps=None, frames=None, width=None, height=None, audio="optional", lufs=None, lufs_tol=0.5,
        max_tp=-1.0, allow_black="", allow_freeze="", allow_silence=""):
    info = media.probe(path)
    det = media.detect(path)
    rep = Report("Media inspection", str(path))
    rep.check("MEDIA-DECODE", info["decode_errors"], "empty", None, "the file must decode cleanly end to end")
    if frames:
        rep.check("MEDIA-FRAMES", info["decoded_frames"], "==", frames, "every planned frame is in the file")
    if fps:
        rep.check("MEDIA-FPS", info.get("fps"), "==", float(fps), "timing authority frame rate")
    if width and height:
        rep.check("MEDIA-SIZE", f"{info.get('width')}x{info.get('height')}", "==", f"{width}x{height}", "delivery size")
    if info.get("width"):
        rep.check("MEDIA-EVEN", (info["width"] % 2 == 0 and info["height"] % 2 == 0), "==", True,
                  "H.264 4:2:0 needs even dimensions")
    rep.check("MEDIA-PIXFMT", info.get("pix_fmt"), "==", "yuv420p", "plays everywhere, matches review players",
              severity="warn")
    rep.check("MEDIA-BLACK", _outside(det.get("black", []), _windows(allow_black)), "empty", None,
              "black outside the planned fades = missing or failed frames")
    rep.check("MEDIA-FREEZE", _outside(det.get("freeze", []), _windows(allow_freeze)), "empty", None,
              "frozen picture outside planned holds = repeated / missing frames")
    if audio == "required":
        rep.check("AUDIO-PRESENT", info.get("has_audio"), "==", True, "the cut must carry its sound")
    if info.get("has_audio"):
        L = det.get("loudness", {})
        if lufs is not None and L.get("integrated_lufs") is not None:
            rep.check("AUDIO-LOUDNESS", L["integrated_lufs"], "in", [lufs - lufs_tol, lufs + lufs_tol],
                      f"EBU R128 integrated loudness target {lufs} LUFS")
        if L.get("true_peak_dbfs") is not None:
            rep.check("AUDIO-TRUEPEAK", L["true_peak_dbfs"], "<=", max_tp, "true-peak ceiling (dBTP)")
        rep.check("AUDIO-SILENCE", _outside(det.get("silence", []), _windows(allow_silence)), "empty", None,
                  "unplanned silence", severity="warn")
    rep.note("probe: " + json.dumps({k: v for k, v in info.items() if k not in ("streams", "format", "decode_errors")}))
    if det.get("loudness"):
        rep.note("loudness: " + json.dumps(det["loudness"]))
    rep.write(out)
    with open(out + "_raw.json", "w") as f:
        json.dump({"probe": info, "detect": det}, f, indent=1, default=str)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=float)
    ap.add_argument("--frames", type=int)
    ap.add_argument("--width", type=int)
    ap.add_argument("--height", type=int)
    ap.add_argument("--audio", default="optional", choices=["required", "optional", "none"])
    ap.add_argument("--lufs", type=float)
    ap.add_argument("--lufs-tol", type=float, default=0.5)
    ap.add_argument("--max-true-peak", type=float, default=-1.0)
    ap.add_argument("--allow-black", default="")
    ap.add_argument("--allow-freeze", default="")
    ap.add_argument("--allow-silence", default="")
    a = ap.parse_args()
    r = run(a.file, a.out, a.fps, a.frames, a.width, a.height, a.audio, a.lufs, a.lufs_tol, a.max_true_peak,
            a.allow_black, a.allow_freeze, a.allow_silence)
    print(("PASS" if r.passed else "FAIL"), a.out + ".md")
    sys.exit(0 if r.passed else 1)
