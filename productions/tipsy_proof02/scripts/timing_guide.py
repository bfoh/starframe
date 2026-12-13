#!/usr/bin/env python3
"""Proposed-sound-timing guide for a proof: a restrained synthesized TIMING GUIDE (not the score) plus a review
video with a cue band under the picture.

    python3 timing_guide.py CUES.json --frames 'DIR/f%04d.png' --out DIR [--title TEXT] [--lufs -23]

Writes OUT/timing_guide.wav (48 kHz stereo; drone from the first cue, strings-like swell from the second,
a suspended tone from the third, one low hit + major-chord swell at the HIT cue, sustained to the end),
OUT/frames_cues/ (picture + cue band + timeline with cue ticks), OUT/review_with_sound_timing.mp4.
Loudness is measured with ffmpeg ebur128 and the guide scaled to the target (EBU R128 -23 LUFS default).
All sounds are generic synthesis (sines, filtered saws, noise); no recording or existing music is used.
"""
import argparse
import json
import pathlib
import re
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SR = 48000
FFMPEG = str(pathlib.Path.home() / ".local/bin/ffmpeg")


def env(t, a, b, rise, fall=None):
    """0 before a, rises over `rise` s, holds, falls over `fall` s before b (if given)."""
    e = np.clip((t - a) / max(rise, 1e-6), 0, 1)
    e = 0.5 - 0.5 * np.cos(np.pi * e)
    if fall:
        e *= np.clip((b - t) / fall, 0, 1)
    return e * (t < b)


def saw(t, f):
    # band-limited-ish saw via 12 harmonics
    return sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 13)) * (2 / np.pi)


def lowpass(x, fc):
    """One-pole low-pass."""
    from scipy.signal import lfilter
    a = np.exp(-2 * np.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x)


def synth(cues, fps, f0, f1):
    T = (f1 - f0 + 1) / fps
    t = np.arange(int(T * SR)) / SR
    tc = {c["label"][:3]: (c["f"] - f0) / fps for c in cues}
    times = [(c["f"] - f0) / fps for c in cues]
    hit = next((c["f"] - f0) / fps for c in cues if c["label"].startswith("HIT"))
    A1, A2, E3, D3, Cs3, A3 = 55.0, 110.0, 164.81, 146.83, 138.59, 220.0
    out = np.zeros_like(t)
    # 1 drone + metallic resonance
    out += 0.10 * env(t, times[0], T + 1, 0.8) * (np.sin(2 * np.pi * A1 * t) + 0.4 * np.sin(2 * np.pi * A2 * t))
    for k, (fr, dec) in enumerate([(523.0, 1.6), (1443.0, 1.1), (2824.0, 0.7)]):
        tt = np.clip(t - (times[0] + 0.25 + 0.5 * k), 0, None)
        out += 0.02 * np.exp(-tt / dec) * np.sin(2 * np.pi * fr * tt) * (t > times[0] + 0.25 + 0.5 * k)
    # 2 strings-like swell (filtered saws, slow attack)
    s2 = env(t, times[1], T + 1, 1.6)
    # grows from the second cue to the hit (crescendo), so the bed rises toward the recognition
    grow = np.clip((t - times[1]) / max(hit - times[1], 1e-6), 0, 1)
    out += (0.05 + 0.10 * grow) * s2 * lowpass(saw(t, A2) + saw(t, E3 * 1.002), 600.0)
    # 3 harmonic anticipation: suspended D over the A/E until the hit
    s3 = env(t, times[2], hit, 1.2, fall=0.15)
    out += 0.07 * s3 * lowpass(saw(t, D3), 700.0)
    # 4 build into the hit (noise swell, filtered)
    rng = np.random.default_rng(7)
    nz = lowpass(rng.standard_normal(len(t)), 900.0)
    out += 0.08 * env(t, times[3], hit, hit - times[3], fall=0.05) * nz
    # 5 hit: low drum (pitch-dropping sine) + major chord expansion, sustained to the end
    th = np.clip(t - hit, 0, None)
    drum = np.sin(2 * np.pi * (48 * th + 30 * (1 - np.exp(-th / 0.08)) * 0.08)) * np.exp(-th / 0.55) * (t >= hit)
    out += 0.75 * drum
    chord = lowpass(saw(t, A2) + saw(t, Cs3) + saw(t, E3) + 0.6 * saw(t, A3), 1400.0)
    out += 0.20 * env(t, hit, T + 1, 0.35) * chord
    out = np.tanh(out * 1.2)
    st = np.stack([out, np.roll(out, int(0.012 * SR))], 1)     # slight width
    return st, T


def write_wav(p, x):
    x16 = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x16.tobytes())


def lufs(p):
    r = subprocess.run([FFMPEG, "-nostdin", "-hide_banner", "-i", str(p), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cues")
    ap.add_argument("--frames", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--lufs", type=float, default=-23.0)
    a = ap.parse_args()
    C = json.load(open(a.cues))
    fps, f0, f1, cues = C["fps"], C["f0"], C["f1"], C["cues"]
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    x, T = synth(cues, fps, f0, f1)
    wp = out / "timing_guide.wav"
    write_wav(wp, x * 0.5)
    L0 = lufs(wp)
    if L0 is not None:
        g = 10 ** ((a.lufs - L0) / 20)
        write_wav(wp, x * 0.5 * g)
    L1 = lufs(wp)
    peak_db = 20 * np.log10(max(np.abs(x * 0.5 * (g if L0 is not None else 1)).max(), 1e-9))
    # frames with a cue band
    fd = out / "frames_cues"; fd.mkdir(exist_ok=True)
    font = ImageFont.load_default()
    for f in range(f0, f1 + 1):
        src = pathlib.Path(a.frames % f)
        im = Image.open(src).convert("RGB")
        W, Hh = im.size
        band = 64
        can = Image.new("RGB", (W, Hh + band), (14, 14, 18))
        can.paste(im, (0, 0))
        d = ImageDraw.Draw(can)
        cur = [c for c in cues if c["f"] <= f][-1] if any(c["f"] <= f for c in cues) else None
        tl_y = Hh + 44
        d.line([(10, tl_y), (W - 10, tl_y)], fill=(90, 90, 100), width=2)
        for c in cues:
            xx = 10 + (W - 20) * (c["f"] - f0) / (f1 - f0)
            hitc = c["label"].startswith("HIT")
            d.line([(xx, tl_y - (9 if hitc else 6)), (xx, tl_y + (9 if hitc else 6))],
                   fill=(235, 190, 90) if hitc else (170, 170, 190), width=3 if hitc else 1)
        px = 10 + (W - 20) * (f - f0) / (f1 - f0)
        d.ellipse([px - 4, tl_y - 4, px + 4, tl_y + 4], fill=(240, 240, 240))
        tsec = 6.0 + (f - f0) / fps
        d.text((10, Hh + 6), f"PROPOSED SOUND TIMING (guide tone, not the score)   f{f}  {tsec:05.2f} s   {a.title}",
               fill=(200, 200, 210), font=font)
        if cur:
            d.text((10, Hh + 22), f"shot {cur['shot']}  cue @f{cur['f']}: {cur['label']}",
                   fill=(235, 190, 90) if cur["label"].startswith("HIT") and f - cur["f"] < 12 else (235, 235, 235), font=font)
        can.save(fd / f"f{f:04d}.png")
    mp4 = out / "review_with_sound_timing.mp4"
    subprocess.run([FFMPEG, "-nostdin", "-y", "-loglevel", "error", "-framerate", str(fps), "-start_number", str(f0),
                    "-i", str(fd / "f%04d.png"), "-i", str(wp), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(mp4)], check=True)
    info = {"wav": str(wp), "mp4": str(mp4), "duration_s": T, "lufs_integrated": L1, "sample_peak_dbfs": round(float(peak_db), 2),
            "hit_frame": next(c["f"] for c in cues if c["label"].startswith("HIT"))}
    json.dump(info, open(out / "timing_guide.json", "w"), indent=1)
    print(json.dumps(info))


if __name__ == "__main__":
    main()
