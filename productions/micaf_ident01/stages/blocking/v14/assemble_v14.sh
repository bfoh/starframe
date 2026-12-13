#!/bin/zsh
# v14: frames f138-292 rendered here (render.log). The packets are off before f140 and after f290 (COMB_PULSE_A 0), so
# f1-137 and f293-468 are v13's frames. VERIFIED on the overlap first: f138-140 and f290-292 against v13's own frames
# (diag/check_reuse.txt). Run from stages/blocking/v14.
set -e
python3 - <<'PY' > diag/check_reuse.txt
import numpy as np
from PIL import Image
def a(p): return np.asarray(Image.open(p).convert('RGB')).astype(int)
print("max |difference| (code values) between v14's own render and v13's frame (no packets at these frames)")
for f in list(range(138, 141)) + list(range(290, 293)):
    print(f"v14 f{f} vs v13 f{f}: {np.abs(a(f'frames/f{f:04d}.png') - a(f'../v13/frames/f{f:04d}.png')).max()}")
print("the act (packets on), for reference: largest difference v14 vs v13")
for f in (150, 188, 212, 247, 280):
    print(f"  f{f}: {np.abs(a(f'frames/f{f:04d}.png') - a(f'../v13/frames/f{f:04d}.png')).max()}")
PY
cat diag/check_reuse.txt
python3 -c "import sys; v=[int(l.rsplit(':',1)[1]) for l in open('diag/check_reuse.txt') if l.startswith('v14')]; sys.exit(0 if max(v) <= 2 else 1)" || { echo 'overlap differs: not reusing v13 frames'; exit 1; }
for f in {1..137} {293..468}; do cp ../v13/frames/f$(printf %04d $f).png frames/; done
ls frames | wc -l
