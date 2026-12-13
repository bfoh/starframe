"""MICAF ident 01, blocking v14: the drum-and-trumpet sound mixes (round 2, 3 Dec 2026).

The picture is fixed (468 frames, 24 fps, 19.5 s), so the music is edited to the picture:
  1. delay the take so its bar downbeats sit on the picture's 120 BPM grid (downbeats at 0.792 + 2k s:
     burst 8.792, cut 12.792 (the cut frame is 12.750), resolve 14.792);
  2. remove whole bars (equal-power 20 ms crossfade ending on the downbeat) so the take's biggest late hit lands
     on the resolve;
  3. add D1 (one deep drum hit) on the burst, the cut's downbeat and the resolve, and the light effects S1-S6,
     quietly ("Keep them, quietly", the Director, 3 Dec 2026);
  4. normalise the whole mix to EBU R128 -23 LUFS integrated (BRIEF default; D-11 still open), true peak <= -1 dBTP;
  5. mux with the picture stream copied (not re-encoded).

Usage (from the sound/ folder):  python3 mix_v14.py A   |   python3 mix_v14.py B
"""
import json
import pathlib
import re
import subprocess
import sys

import numpy as np
from scipy import signal
from scipy.io import wavfile

HERE = pathlib.Path(__file__).resolve().parent
FFMPEG = str(pathlib.Path.home() / ".local/bin/ffmpeg")
SR = 48000
FILM = 19.5
GRID = 14.7917 % 2.0          # the picture's bar phase: resolve f356 = 355/24 s, bars of 2 s at 120 BPM
XF = 0.020                    # crossfade at a bar edit, ending on the downbeat

TAKES = {
    # take: (music file, bars removed as [raw downbeat start, raw downbeat end), why)
    "A": ("M2a_drums_trumpet", [(4.52, 6.52)], "one bar out: raw 16.52 (its last phrase hit) lands on the resolve"),
    "B": ("M2b_drums_trumpet", [(4.52, 8.52)], "two bars out: raw 18.52 (its final hit) lands on the resolve"),
}
# effect: (file, segment [s0, s1] in the file, film time where s0 goes, target peak RMS dB before normalising,
#          fade-out (film t0, t1) or None)
EFFECTS = [
    ("S1_spark", (0.0, 1.0), 0.542 - 0.04, -34, None),        # f14 first spark (file: -10 dB point at 0.04 s)
    ("S2_tear", (1.20, 1.70), 1.042 - 0.13, -29, None),       # f26 tear; only the first of the file's two hits.
    # round 2 sync check: the file rises 1.26 -> 1.40 s, so its onset read 148 ms late in take B; file 1.33 -> f26
    ("S3_bloom", (0.0, 4.0), 8.792 - 0.11, -30, (9.6, 11.0)),  # burst peak f212 (file peak at 0.11 s)
    ("S4_line", (0.0, 3.0), 12.750, -34, (14.2, 14.7)),       # hard cut f307, the line ignites
    ("S5_resolve", (0.0, 3.0), 14.792 - 0.02, -32, None),     # f356 the cut lights white
    ("S6_glint", (0.40, 2.0), 16.333 - 0.05, -32, None),      # f393 glint down the upper cut
    ("S6_glint", (0.40, 2.0), 17.292 - 0.05, -38, None),      # f415 ... then the lower cut, quieter
    ("S1_spark", (0.0, 1.0), 19.0 - 0.04, -38, None),         # f457-459 the last spark
]
D1_EVENTS = [(8.792, -2.0, "burst f212"), (12.792, -2.0, "cut f307 (music downbeat, +42 ms)"),
             (14.792, 0.0, "resolve f356")]   # D1 peak RMS relative to the music's local peak RMS
# per-take overrides. Take A's bar before the resolve is quiet (RMS -22..-30 dB), so the first mix jumped +8.9 dB
# into the resolve (sync check STARTLE > +6 dB); its resolve hit is set lower.
D1_REL = {("A", "resolve f356"): -8.0}


def load(name):
    sr, x = wavfile.read(HERE / "wav" / f"{name}.wav")
    assert sr == SR
    x = x.astype(np.float64)
    return x if x.ndim == 2 else np.stack([x, x], 1)


def rms_db(x, win=0.05):
    m = x.mean(1) if x.ndim == 2 else x
    n = int(win * SR)
    if len(m) < n:
        return -120.0
    fr = np.lib.stride_tricks.sliding_window_view(m, n)[:: int(0.01 * SR)]
    return float(20 * np.log10(np.sqrt((fr ** 2).mean(1)).max() + 1e-12))


def downbeat_phase(x):
    """the take's bar phase at 120 BPM, fitted to 1 ms on spectral-flux onsets"""
    m = x.mean(1)
    hop = int(0.005 * SR)
    _, tt, Z = signal.stft(m, SR, nperseg=2048, noverlap=2048 - hop)
    S = np.log1p(np.abs(Z) * 100)
    fl = np.concatenate([[0], np.maximum(np.diff(S, axis=1), 0).sum(0)])
    fl = np.maximum(fl - signal.medfilt(fl, 101), 0)
    best = None
    for p in np.arange(0.0, 2.0, 0.001):
        idx = np.round((p + 2.0 * np.arange(11)) / 0.005).astype(int)
        idx = idx[idx < len(fl) - 2]
        s = sum(fl[max(i - 1, 0):i + 2].max() for i in idx)
        if best is None or s > best[0]:
            best = (s, p)
    return best[1]


def edit_music(x, cuts):
    n = int(XF * SR)
    w = np.sin(np.linspace(0, np.pi / 2, n))[:, None]
    bounds = [0.0] + [v for c in cuts for v in c] + [len(x) / SR]
    segs = [(bounds[i], bounds[i + 1]) for i in range(0, len(bounds), 2)]
    out = x[: int(round(segs[0][1] * SR))].copy()
    for a, b in segs[1:]:
        nxt = x[int(round(a * SR)) - n: int(round(b * SR))]
        out[-n:] = out[-n:] * w[::-1] + nxt[:n] * w
        out = np.concatenate([out, nxt[n:]])
    return out


def place(buf, clip, t0, gain_db, fade=None):
    g = 10 ** (gain_db / 20)
    i0 = int(round(t0 * SR))
    c = clip * g
    if i0 < 0:
        c, i0 = c[-i0:], 0
    c = c[: max(0, len(buf) - i0)].copy()
    if fade:
        t = (np.arange(len(c)) + i0) / SR
        k = np.clip((fade[1] - t) / (fade[1] - fade[0]), 0, 1)[:, None]
        c *= k ** 2
    buf[i0:i0 + len(c)] += c


def ebur128(path):
    r = subprocess.run([FFMPEG, "-nostdin", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    summ = r[r.rfind("Summary:"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ).group(1))
    lra = float(re.search(r"LRA:\s+(-?[\d.]+) LU", summ).group(1))
    return I, tp, lra


def main(take):
    name, cuts, why = TAKES[take]
    music = load(name)
    ph = downbeat_phase(music)
    delay = (GRID - ph) % 2.0
    ed = edit_music(music, cuts)
    N = int(FILM * SR)
    mus = np.zeros((N, 2))
    place(mus, ed, delay, 0.0)
    removed = sum(b - a for a, b in cuts)

    def film_of(raw):
        return raw + delay - sum(b - a for a, b in cuts if raw >= b)

    log = {"take": take, "music": name, "why": why, "downbeat_phase_raw_s": round(ph, 3), "delay_s": round(delay, 4),
           "bars_removed_raw_s": cuts, "removed_s": removed, "effects": [], "d1": []}
    # the music's end: the picture is black from f461 (19.167 s); fade whatever is left over 19.10-19.45
    t = np.arange(N) / SR
    mus *= (np.clip((19.45 - t) / 0.35, 0, 1) ** 2)[:, None]
    # the opening: the takes' first hit falls at 0.79 s, 0.25 s before the tear (f26, 1.04 s). Two hits 0.25 s apart
    # would read as a two-note sting (PLAN R-14) and masked the tear in the sync check, so the music enters with
    # the tear instead: silent to 0.98 s, rising to full by 1.35 s (the first hit's resonance blooms out of it).
    # (sync check round 2: a 0.37 s rise read +10.7/+16.9 dB against the black first second; now ~1.2 s, smoothstep)
    u = np.clip((t - 0.98) / 1.2, 0, 1)
    mus *= (u * u * (3 - 2 * u))[:, None]
    # stems (kept for reuse, the Director 3 Dec 2026: "keep the sound track. we may reuse it in the future"):
    # music (edited), drums (D1 hits), light effects; they sum exactly to the mix
    drums, fx = np.zeros_like(mus), np.zeros_like(mus)
    for ev, rel, what in D1_EVENTS:
        rel = D1_REL.get((take, what), rel)
        i = int(ev * SR)
        local = rms_db(mus[i - int(0.1 * SR): i + int(0.15 * SR)])
        d1 = load("D1_drum_hit")
        g = local + rel - rms_db(d1)
        place(drums, d1, ev - 0.04, g)
        log["d1"].append({"t": ev, "what": what, "music_local_peak_rms_db": round(local, 1), "gain_db": round(g, 1)})
    for fname, (s0, s1), t0, target, fade in EFFECTS:
        clip = load(fname)[int(s0 * SR): int(s1 * SR)].copy()
        k = int(0.03 * SR)
        clip[-k:] *= np.linspace(1, 0, k)[:, None]      # no click at a trimmed end
        g = target - rms_db(clip)
        place(fx, clip, t0, g, fade)
        log["effects"].append({"file": fname, "segment": [s0, s1], "film_t0": round(t0, 3), "target_peak_rms_db": target,
                               "gain_db": round(g, 1), "fade": fade})
    mix = mus + drums + fx
    out = HERE / "mix"
    out.mkdir(exist_ok=True)
    raw_wav = out / f"mix_{take}_prenorm.wav"
    wavfile.write(raw_wav, SR, mix.astype(np.float32))
    I0, tp0, _ = ebur128(raw_wav)
    gain = -23.0 - I0
    mix_n = mix * 10 ** (gain / 20)
    peak_lim = 10 ** (-1.5 / 20)                          # safety: sample peak under -1.5 dBFS before true-peak check
    if np.abs(mix_n).max() > peak_lim:
        log["note_peak"] = f"sample peak {20 * np.log10(np.abs(mix_n).max()):.2f} dBFS before limiting"
    final = out / f"mix_{take}.wav"
    wavfile.write(final, SR, mix_n.astype(np.float32))
    I, tp, lra = ebur128(final)
    sd = out / f"stems_{take}"
    sd.mkdir(exist_ok=True)
    for nm, st in (("music", mus), ("drum_hits_D1", drums), ("light_effects", fx)):
        wavfile.write(sd / f"{nm}.wav", SR, (st * 10 ** (gain / 20)).astype(np.float32))
    log["stems"] = {"dir": f"mix/stems_{take}", "note": "same gain as the mix; music + drum_hits_D1 + light_effects = mix"}
    log.update({"prenorm_I_LUFS": I0, "norm_gain_db": round(gain, 2), "I_LUFS": I, "true_peak_dBTP": tp, "LRA_LU": lra})
    # where the take's landmarks fall on the picture
    log["landmarks"] = {f"raw {r}": round(film_of(r), 3) for r in (0.52, 8.52, 10.52, 12.52, 14.52, 16.52, 18.52)
                        if all(not (a <= r < b) for a, b in cuts)}
    mp4 = HERE / f"blocking_v14_sound_{take}.mp4"
    subprocess.run([FFMPEG, "-nostdin", "-v", "error", "-y", "-i", str(HERE.parent / "blocking_v14.mp4"), "-i", str(final),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                    "-t", f"{FILM}", str(mp4)], check=True)
    json.dump(log, open(out / f"mix_{take}.json", "w"), indent=1)
    print(json.dumps(log, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
