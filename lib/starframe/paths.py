"""Locations and machine facts. No bpy imports."""
import os
import pathlib
import shutil


def root():
    """The STARFRAME workspace root (folder holding lib/starframe)."""
    for p in pathlib.Path(__file__).resolve().parents:
        if (p / "lib" / "starframe").is_dir():
            return p
    raise RuntimeError("STARFRAME root not found")


def ffmpeg():
    for c in (os.environ.get("SF_FFMPEG"), str(pathlib.Path.home() / ".local/bin/ffmpeg"), shutil.which("ffmpeg")):
        if c and os.path.exists(c):
            return c
    raise RuntimeError("ffmpeg not found (set SF_FFMPEG)")


def ffprobe():
    """ffprobe path or None. Not installed on the studio Mac (Nov 2026):
    media.py falls back to parsing `ffmpeg -i` and decoding to count frames."""
    for c in (os.environ.get("SF_FFPROBE"), shutil.which("ffprobe"), str(pathlib.Path.home() / ".local/bin/ffprobe")):
        if c and os.path.exists(c):
            return c
    return None


def blender():
    """Blender 3.6 LTS wrapper (forces --gpu-backend opengl). Override: SF_BLENDER."""
    for c in (os.environ.get("SF_BLENDER"), str(pathlib.Path.home() / ".local/bin/blender36"), shutil.which("blender36")):
        if c and os.path.exists(c):
            return c
    raise RuntimeError("blender36 not found (set SF_BLENDER)")


def free_gb(path="/"):
    s = os.statvfs(path)
    return s.f_bavail * s.f_frsize / 1e9


def load_avg():
    try:
        return os.getloadavg()
    except OSError:
        return (None, None, None)
