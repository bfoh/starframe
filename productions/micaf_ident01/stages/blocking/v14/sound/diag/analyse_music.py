"""Measure the generated music: loudness over time, onsets, tempo and beat phase.
python3 diag/analyse_music.py wav/M1_music.wav > diag/music_analysis.txt"""
import sys
import numpy as np
from scipy.io import wavfile
from scipy import signal
sr, x = wavfile.read(sys.argv[1])
x = x.astype(np.float64)
m = x.mean(1) if x.ndim > 1 else x
print(f"sr {sr}, {len(m) / sr:.3f} s, peak {20 * np.log10(np.abs(x).max()):.1f} dBFS")
hop = int(0.010 * sr); win = int(0.046 * sr)
# loudness envelope (RMS dB, 50 ms)
fr = np.lib.stride_tricks.sliding_window_view(m, win)[::hop]
rms = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
t = np.arange(len(rms)) * hop / sr
print("\n== RMS dBFS every 0.25 s")
line = []
for k in np.arange(0, t[-1], 0.25):
    i = int(k / 0.010)
    line.append(f"{k:5.2f}:{rms[i:i + 25].mean():6.1f}")
for j in range(0, len(line), 8):
    print("  " + "  ".join(line[j:j + 8]))
# spectral flux onset strength
f, tt, Z = signal.stft(m, sr, nperseg=2048, noverlap=2048 - hop)
S = np.log1p(np.abs(Z) * 100)
flux = np.maximum(np.diff(S, axis=1), 0).sum(0)
flux = np.concatenate([[0], flux]); tt = tt[:len(flux)]
flux = flux - signal.medfilt(flux, 51)
flux = np.maximum(flux, 0)
# tempo by autocorrelation, 90-150 BPM
ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
lags = np.arange(len(ac)) * hop / sr
best = []
for bpm in np.arange(90, 150.01, 0.25):
    L = 60 / bpm
    i = int(round(L / (hop / sr)))
    best.append((ac[i - 1:i + 2].max() + 0.5 * ac[2 * i - 1:2 * i + 2].max(), bpm))
best.sort(reverse=True)
print("\n== tempo candidates (autocorrelation of onset strength):", ", ".join(f"{b:.2f}" for _, b in best[:6]))
# comb phase fit at 120 and at the best tempo
dt = hop / sr
for bpm in sorted({120.0, best[0][1]}):
    L = 60 / bpm
    phs = np.arange(0, L, 0.005)
    sc = [flux[np.clip(np.round((np.arange(p, tt[-1], L)) / dt).astype(int), 0, len(flux) - 1)].sum() for p in phs]
    p = phs[int(np.argmax(sc))]
    print(f"   {bpm:.2f} BPM: best beat phase {p:.3f} s (beats at {p:.3f} + k*{L:.4f}); comb score {max(sc):.1f} vs mean {np.mean(sc):.1f}")
# strongest onsets
pk, pr = signal.find_peaks(flux, distance=int(0.15 / dt), prominence=np.percentile(flux, 90))
order = np.argsort(pr["prominences"])[::-1][:30]
print("\n== 30 strongest onsets (time s, strength)")
print("  " + "  ".join(f"{tt[pk[i]]:.3f}({pr['prominences'][i]:.0f})" for i in sorted(order, key=lambda i: pk[i])))
# spectral centroid & low-band energy every 0.5 s (to find the bloom, break, resolve)
cent = (f[:, None] * np.abs(Z)).sum(0) / (np.abs(Z).sum(0) + 1e-9)
low = 20 * np.log10(np.abs(Z[f < 150]).sum(0) + 1e-9)
print("\n== every 0.5 s: centroid Hz / low band (<150 Hz) dB")
row = []
for k in np.arange(0, tt[-1], 0.5):
    i = np.searchsorted(tt, k); j = np.searchsorted(tt, k + 0.5)
    row.append(f"{k:4.1f}:{cent[i:j].mean():5.0f}/{low[i:j].mean():4.0f}")
for j in range(0, len(row), 8):
    print("  " + "  ".join(row[j:j + 8]))
