"""Shared I/O for the Blender -> Seedance pipeline (system python 3: numpy, Pillow; ffmpeg 7.1, always -nostdin).

Frames are numpy float32 arrays in [0, 1], shape (H, W, 3) for colour, (H, W) for masks/depth.
A "sequence" is either a directory of PNGs (sorted by name, optional glob prefix) or a video file.
"""
import hashlib
import json
import os
import pathlib
import shutil
import subprocess

import numpy as np
from PIL import Image

FFMPEG = os.environ.get("SF_FFMPEG") or shutil.which("ffmpeg") or os.path.expanduser("~/.local/bin/ffmpeg")
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def png_list(d, prefix=""):
    d = pathlib.Path(d)
    return sorted(p for p in d.iterdir() if p.suffix.lower() == ".png" and p.name.startswith(prefix))


def load_png(p, mode="RGB"):
    im = Image.open(p)
    if mode == "L16":
        a = np.asarray(im).astype(np.float32)
        return a / (65535.0 if a.max() > 255 else 255.0)
    return np.asarray(im.convert(mode)).astype(np.float32) / 255.0


def save_png(p, a, mode="RGB"):
    a = np.clip(a, 0, 1)
    Image.fromarray((a * 255 + 0.5).astype(np.uint8), mode if a.ndim == 3 else "L").save(p)


def probe(path):
    """Video size, fps and frame count by decoding (no ffprobe on this machine)."""
    out = subprocess.run([FFMPEG, "-nostdin", "-hide_banner", "-i", str(path), "-map", "0:v:0", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    import re
    m = re.search(r"Stream #0:\d+.*?Video: .*?(\d{2,5})x(\d{2,5}).*?(\d+(?:\.\d+)?) fps", out)
    fr = re.findall(r"frame=\s*(\d+)", out)
    if not m:
        raise ValueError(f"cannot read video stream of {path}")
    return {"width": int(m.group(1)), "height": int(m.group(2)), "fps": float(m.group(3)),
            "frames": int(fr[-1]) if fr else None}


def read_video(path, size=None):
    """Yield RGB float frames of a video, optionally scaled to size=(W, H)."""
    info = probe(path)
    W, H = size or (info["width"], info["height"])
    cmd = [FFMPEG, "-nostdin", "-v", "error", "-i", str(path)]
    if size:
        cmd += ["-vf", f"scale={W}:{H}:flags=area"]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32) / 255.0
    p.wait()


class Frames:
    """Lazy RGB float frames: PNG frames are read on access, video frames are kept as uint8. Holding a 120-frame
    1280x720 clip as float32 took ~1.3 GB per clip; hybrid_qc's 2.8 GB resident set pushed a 99 %-full disk into swap
    (OBSERVED 22 Nov 2026: free space fell 3.3 -> 2.2 GB during one QC run)."""

    def __init__(self, paths=None, frames8=None, size=None):
        self.paths, self.frames8, self.size = paths, frames8, size
        self._cache = (None, None)

    def __len__(self):
        return len(self.paths) if self.paths is not None else len(self.frames8)

    def __getitem__(self, i):
        if i < 0:
            i += len(self)
        if not 0 <= i < len(self):
            raise IndexError(i)
        if self._cache[0] == i:
            return self._cache[1]
        if self.paths is not None:
            im = Image.open(self.paths[i]).convert("RGB")
            if self.size and im.size != tuple(self.size):
                im = im.resize(tuple(self.size), Image.LANCZOS)
            a = np.asarray(im).astype(np.float32) / 255.0
        else:
            a = self.frames8[i].astype(np.float32) / 255.0
        self._cache = (i, a)
        return a

    def __iter__(self):
        for i in range(len(self)):
            yield self[i]


def read_seq(src, size=None, prefix=""):
    """RGB float frames (lazy, indexable) from a PNG directory or a video file."""
    src = pathlib.Path(src)
    if src.is_dir():
        return Frames(paths=png_list(src, prefix), size=size)
    if src.suffix.lower() in VIDEO_EXT:
        return Frames(frames8=[(f * 255 + 0.5).astype(np.uint8) for f in read_video(src, size)])
    raise ValueError(f"not a PNG directory or video: {src}")


def encode_mp4(png_dir, out, fps=24, crf=14, prefix="f", start_number=1):
    """H.264 yuv420p, BT.709 tagged, from <png_dir>/<prefix>%04d.png (what Seedance accepts as reference video)."""
    pattern = str(pathlib.Path(png_dir) / f"{prefix}%04d.png")
    cmd = [FFMPEG, "-nostdin", "-v", "error", "-y", "-framerate", str(fps), "-start_number", str(start_number),
           "-i", pattern, "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
           "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    return out


def write_json(path, obj):
    with open(path, "w") as fh:
        json.dump(obj, fh, indent=1, default=str)


def luma(rgb):
    return rgb[..., 0] * 0.2126 + rgb[..., 1] * 0.7152 + rgb[..., 2] * 0.0722


def read_json(path):
    with open(path) as fh:
        return json.load(fh)
