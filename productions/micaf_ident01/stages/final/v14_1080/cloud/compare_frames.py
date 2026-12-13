"""Compare frames rendered on the Higgsfield box with the Mac's CPU frames at the same size (1920x1080).
python3 compare_frames.py DIR_A DIR_B f0073 f0188 ...   -> mean |diff|, p99, mean luma of each, in 8-bit sRGB
"""
import sys
import numpy as np
from PIL import Image
a, b = sys.argv[1], sys.argv[2]
print("frame   mean|d|  p99  max   lumaA  lumaB  dLuma%")
for f in sys.argv[3:]:
    A = np.asarray(Image.open(f"{a}/{f}.png").convert("RGB")).astype(float)
    B = np.asarray(Image.open(f"{b}/{f}.png").convert("RGB")).astype(float)
    d = np.abs(A - B)
    la, lb = (A @ [0.2126, 0.7152, 0.0722]).mean(), (B @ [0.2126, 0.7152, 0.0722]).mean()
    print(f"{f}  {d.mean():6.2f}  {np.percentile(d, 99):4.0f}  {d.max():4.0f}  {la:6.2f} {lb:6.2f} {100*(lb-la)/max(la,1e-6):+6.1f}")
