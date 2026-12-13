"""Shape of each generated effect: attack (first 10 ms window within 20 dB of the peak), peak, and 20 ms RMS profile.
python3 diag/analyse_sfx.py wav/S*.wav > diag/sfx_analysis.txt"""
import sys
import numpy as np
from scipy.io import wavfile
for p in sys.argv[1:]:
    sr, x = wavfile.read(p); x = x.astype(np.float64)
    m = x.mean(1) if x.ndim > 1 else x
    hop = int(0.010 * sr)
    fr = np.lib.stride_tricks.sliding_window_view(m, int(0.02 * sr))[::hop]
    r = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    pk = int(np.argmax(r)); att = int(np.argmax(r > r[pk] - 20))
    t10 = int(np.argmax(r > r[pk] - 10))
    tail = pk + int(np.argmax(r[pk:] < r[pk] - 20)) if (r[pk:] < r[pk] - 20).any() else len(r)
    print(f"{p.split('/')[-1]:16s} {len(m)/sr:.2f} s  peak sample {20*np.log10(np.abs(m).max()):6.1f} dBFS  RMS peak {r[pk]:6.1f} dB at {pk/100:.2f} s; "
          f"-20 dB attack {att/100:.2f} s, -10 dB {t10/100:.2f} s; falls 20 dB by {tail/100:.2f} s")
    print("   " + " ".join(f"{v:5.0f}" for v in r[::10]))
