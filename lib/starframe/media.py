"""FFmpeg-based media inspection and pixel measurement (system python + numpy).

ffprobe is not installed on the studio Mac; `probe()` uses it when present and
otherwise parses `ffmpeg -i` and decodes the stream to count frames exactly.
FFmpeg filter references: https://ffmpeg.org/ffmpeg-filters.html
"""
import json
import re
import subprocess

import numpy as np

from . import paths


def _run(args, capture="stderr", check=False):
    p = subprocess.run(stdin=subprocess.DEVNULL, args=args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and p.returncode != 0:
        raise RuntimeError(p.stderr.decode(errors="replace")[-2000:])
    return p


def probe(path):
    """Container/stream facts + exact decoded frame count + decode errors."""
    fp = paths.ffprobe()
    info = {"path": str(path), "via": "ffprobe" if fp else "ffmpeg -i (ffprobe missing)"}
    if fp:
        p = _run([fp, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)])
        j = json.loads(p.stdout or b"{}")
        info["format"] = j.get("format", {})
        info["streams"] = j.get("streams", [])
    ff = paths.ffmpeg()
    p = _run([ff, "-nostdin", "-hide_banner", "-i", str(path)])
    txt = p.stderr.decode(errors="replace")
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", txt)
    if m:
        info["duration_s"] = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    v = re.search(r"Stream #\S+.*?Video: (\w+)[^,]*,\s*(\w+)[^,]*,.*?(\d{2,5})x(\d{2,5})", txt)
    if v:
        info["video_codec"], info["pix_fmt"] = v[1], v[2]
        info["width"], info["height"] = int(v[3]), int(v[4])
    r = re.search(r"([\d.]+) fps", txt)
    if r:
        info["fps"] = float(r[1])
    a = re.search(r"Audio: (\w+).*?(\d+) Hz, ([\w.]+)", txt)
    info["has_audio"] = bool(a)
    if a:
        info["audio_codec"], info["sample_rate"], info["channels"] = a[1], int(a[2]), a[3]
    # exact frame count + decode errors (full decode, cheap at review sizes)
    p = _run([ff, "-nostdin", "-hide_banner", "-v", "error", "-stats", "-i", str(path), "-map", "0:v:0", "-f", "null", "-"])
    err = p.stderr.decode(errors="replace")
    frames = re.findall(r"frame=\s*(\d+)", err)
    info["decoded_frames"] = int(frames[-1]) if frames else None
    info["decode_errors"] = [l for l in err.splitlines() if l and not l.startswith("frame=") and "frame=" not in l][:20]
    return info


def detect(path, black=True, freeze=True, silence=True, loudness=True,
           black_min=0.1, freeze_noise=0.001, freeze_min=0.5, silence_db=-50, silence_min=0.5):
    """Run FFmpeg detector filters and parse their events.

    blackdetect (d = min black duration s), freezedetect (n = noise tolerance,
    d = min duration s), silencedetect (noise dB, d), ebur128 (EBU R128
    integrated loudness, LRA, true peak).
    """
    ff = paths.ffmpeg()
    out = {}
    vf = []
    if black:
        vf.append(f"blackdetect=d={black_min}:pix_th=0.10")
    if freeze:
        vf.append(f"freezedetect=n={freeze_noise}:d={freeze_min}")
    if vf:
        p = _run([ff, "-nostdin", "-hide_banner", "-i", str(path), "-map", "0:v:0", "-vf", ",".join(vf), "-f", "null", "-"])
        t = p.stderr.decode(errors="replace")
        out["black"] = [{"start": float(a), "end": float(b), "dur": float(c)}
                        for a, b, c in re.findall(r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", t)]
        starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", t)]
        ends = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", t)]
        out["freeze"] = [{"start": s, "end": (ends[i] if i < len(ends) else None)} for i, s in enumerate(starts)]
    info = probe_quick(path)
    if info.get("has_audio") and (silence or loudness):
        af = []
        if silence:
            af.append(f"silencedetect=noise={silence_db}dB:d={silence_min}")
        if loudness:
            af.append("ebur128=peak=true")
        p = _run([ff, "-nostdin", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0", "-af", ",".join(af), "-f", "null", "-"])
        t = p.stderr.decode(errors="replace")
        s_st = [float(x) for x in re.findall(r"silence_start: ([-\d.]+)", t)]
        s_en = [float(x) for x in re.findall(r"silence_end: ([-\d.]+)", t)]
        out["silence"] = [{"start": s, "end": (s_en[i] if i < len(s_en) else None)} for i, s in enumerate(s_st)]
        summ = t[t.rfind("Summary:"):] if "Summary:" in t else ""
        I = re.search(r"I:\s+([-\d.]+) LUFS", summ)
        LRA = re.search(r"LRA:\s+([-\d.]+) LU", summ)
        TP = re.search(r"Peak:\s+([-\d.]+) dBFS", summ)
        out["loudness"] = {"integrated_lufs": float(I[1]) if I else None,
                           "lra_lu": float(LRA[1]) if LRA else None,
                           "true_peak_dbfs": float(TP[1]) if TP else None}
    return out


def probe_quick(path):
    p = _run([paths.ffmpeg(), "-nostdin", "-hide_banner", "-i", str(path)])
    t = p.stderr.decode(errors="replace")
    return {"has_audio": "Audio:" in t}


def read_gray(path, width=160, start=None, frames=None, fps=None):
    """Decode a video (or image pattern) to an (N, H, W) float32 luma array in
    0..1 at `width` px. Small widths keep this cheap on the shared CPU."""
    ff = paths.ffmpeg()
    args = [ff, "-nostdin", "-hide_banner", "-v", "error"]
    if start is not None:
        args += ["-ss", str(start)]
    if fps:
        args += ["-framerate", str(fps)]
    args += ["-i", str(path)]
    if frames:
        args += ["-frames:v", str(frames)]
    args += ["-vf", f"scale={width}:-2:flags=area,format=gray", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    p = _run(args)
    raw = np.frombuffer(p.stdout, dtype=np.uint8)
    # height from a single-frame probe
    q = _run([ff, "-nostdin", "-hide_banner", "-v", "error"] + (["-framerate", str(fps)] if fps else []) + ["-i", str(path), "-frames:v", "1",
             "-vf", f"scale={width}:-2:flags=area,format=gray", "-f", "rawvideo", "-pix_fmt", "gray", "-"])
    h = len(q.stdout) // width
    if h == 0:
        raise RuntimeError(f"could not decode {path}: {p.stderr[-400:]!r}")
    n = len(raw) // (width * h)
    return raw[: n * width * h].reshape(n, h, width).astype(np.float32) / 255.0


def phase_shift(a, b):
    """Translation (dx, dy) in px that maps frame a onto frame b, by phase
    correlation, plus the correlation peak (confidence, ~1 = clean shift)."""
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    A = np.fft.fft2(a * win)
    B = np.fft.fft2(b * win)
    R = A.conj() * B
    R /= np.abs(R) + 1e-9
    r = np.real(np.fft.ifft2(R))
    iy, ix = np.unravel_index(np.argmax(r), r.shape)
    peak = float(r[iy, ix])
    h, w = a.shape
    # sub-pixel refinement (parabolic) on each axis
    def refine(c, m1, p1):
        d = (m1 - p1) / (2 * (m1 - 2 * c + p1)) if (m1 - 2 * c + p1) != 0 else 0.0
        return float(np.clip(d, -0.5, 0.5))
    dx = ix + refine(r[iy, ix], r[iy, ix - 1], r[iy, (ix + 1) % w])
    dy = iy + refine(r[iy, ix], r[iy - 1, ix], r[(iy + 1) % h, ix])
    if dx > w / 2:
        dx -= w
    if dy > h / 2:
        dy -= h
    return float(dx), float(dy), peak


def global_motion(frames):
    """Per-frame global image translation (px at analysis width) between
    consecutive frames. Large values = pans / tilts; zig-zag = jitter.
    Peak < ~0.05 means no single translation explains the change (cut,
    dissolve, zoom, or mostly-local motion)."""
    out = [(0.0, 0.0, 1.0)]
    for a, b in zip(frames[:-1], frames[1:]):
        out.append(phase_shift(a, b))
    return np.array(out)


def luma_stats(frames):
    """Mean luma and frame-to-frame mean absolute difference per frame."""
    mean = frames.reshape(len(frames), -1).mean(1)
    diff = np.concatenate([[0.0], np.abs(np.diff(frames, axis=0)).reshape(len(frames) - 1, -1).mean(1)])
    return mean, diff


def cut_candidates(diff, peak=None, k=8.0, min_abs=0.06, local_k=3.0, local_min=0.03, w=6,
                   peak_abs=0.15, peak_rel=0.35, peak_k=1.3):
    """Frames whose change from the previous frame looks like a cut, flash or pop.

    Three cues, any of which marks frame i (index into the frame list):
      global: diff > median + k*MAD of the whole clip (big jumps)
      local:  diff >= local_k x the median diff of the +-w neighbours and >= local_min
              (a cut inside a busy shot is small globally but large locally)
      match:  the phase-correlation peak collapses (< peak_abs and < peak_rel x
              neighbours) while diff rises >= peak_k x neighbours (the image no
              longer matches a shifted copy of the previous one)
    Measured on STARBOY r12d (640x360): the global cue alone found 0 of the 4
    sea/ascent cuts (diff 15-31 levels vs threshold 43); all three cues find
    them. Cuts whose background continues (a subject swap over the same sky)
    can still be missed: pass the edit list when it is known.
    Returns (indices, global threshold)."""
    diff = np.asarray(diff, dtype=float)
    n = len(diff)
    med = np.median(diff[1:]) if n > 1 else 0
    mad = np.median(np.abs(diff[1:] - med)) * 1.4826 if n > 1 else 0
    thr = max(min_abs, med + k * max(mad, 1e-4))
    pk = None if peak is None else np.asarray(peak, dtype=float)
    out = []
    for i in range(1, n):
        if diff[i] > thr:
            out.append(i)
            continue
        nb = np.r_[diff[max(1, i - w):i], diff[i + 1:i + 1 + w]]
        m = max(float(np.median(nb)) if len(nb) else 0.0, 0.004)
        if diff[i] >= local_min and diff[i] >= local_k * m:
            out.append(i)
            continue
        if pk is not None:
            nbp = np.r_[pk[max(1, i - w):i], pk[i + 1:i + 1 + w]]
            mp = float(np.median(nbp)) if len(nbp) else 1.0
            if pk[i] < peak_abs and pk[i] < peak_rel * mp and diff[i] >= peak_k * m:
                out.append(i)
    return [int(i) for i in out], float(thr)


def audio_pcm(path, sr=16000):
    p = _run([paths.ffmpeg(), "-nostdin", "-hide_banner", "-v", "error", "-i", str(path), "-map", "0:a:0", "-ac", "1", "-ar", str(sr),
              "-f", "s16le", "-"])
    return np.frombuffer(p.stdout, dtype=np.int16).astype(np.float32) / 32768.0


def onsets(pcm, sr=16000, hop=0.01, k=4.0, min_gap=0.15):
    """Audio onset times (s) from positive energy flux. Good enough for hits,
    swells and stings; not a beat tracker."""
    n = int(sr * hop)
    if len(pcm) < n * 4:
        return []
    frames = pcm[: len(pcm) // n * n].reshape(-1, n)
    e = np.log10(np.mean(frames ** 2, axis=1) + 1e-10)
    flux = np.maximum(0, np.diff(e, prepend=e[0]))
    med = np.median(flux)
    mad = np.median(np.abs(flux - med)) * 1.4826 + 1e-6
    idx = np.where(flux > med + k * mad)[0]
    out, last = [], -1e9
    for i in idx:
        t = i * hop
        if t - last >= min_gap:
            out.append(round(float(t), 3))
            last = t
    return out


def encode(pattern, out, fps=24, crf=18, extra_vf=None, start_number=None, audio=None):
    """Frames -> H.264 yuv420p MP4 (even dimensions enforced)."""
    ff = paths.ffmpeg()
    args = [ff, "-nostdin", "-hide_banner", "-v", "error", "-y", "-framerate", str(fps)]
    if start_number is not None:
        args += ["-start_number", str(start_number)]
    args += ["-i", str(pattern)]
    if audio:
        args += ["-i", str(audio)]
    vf = "pad=ceil(iw/2)*2:ceil(ih/2)*2"
    if extra_vf:
        vf = extra_vf + "," + vf
    args += ["-vf", vf, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(crf), "-movflags", "+faststart"]
    if audio:
        args += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    args += [str(out)]
    _run(args, check=True)
    return out
