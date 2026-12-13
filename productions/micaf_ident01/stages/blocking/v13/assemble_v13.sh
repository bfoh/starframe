#!/bin/zsh
# v13: frames f136-320 rendered here (render.log); f1-135 are v12 render 2's (no pulse before f140, the same camera to
# f218) and f321-468 are v12 render 2's f289-436 (shot B, 32 frames later). Both are VERIFIED on the overlap first:
# f136-139 against v12's f136-139 and f307-320 against v12's f275-288 (diag/check_reuse.txt). Run from stages/blocking/v13.
set -e
python3 - <<'PY' > diag/check_reuse.txt
import numpy as np
from PIL import Image
def a(p): return np.asarray(Image.open(p).convert('RGB')).astype(int)
print("max |difference| (code values) between v13's own render and the v12 render 2 frame it replaces")
for f in range(136, 140):
    print(f"v13 f{f} vs v12 f{f}: {np.abs(a(f'frames/f{f:04d}.png') - a(f'../v12/frames/f{f:04d}.png')).max()}")
for f in range(307, 321):
    print(f"v13 f{f} vs v12 f{f - 32}: {np.abs(a(f'frames/f{f:04d}.png') - a(f'../v12/frames/f{f - 32:04d}.png')).max()}")
PY
cat diag/check_reuse.txt
# stop if any overlap frame differs by more than 2 code values (the v12 reuse would then not be the same picture)
python3 -c "import re,sys; v=[int(l.rsplit(':',1)[1]) for l in open('diag/check_reuse.txt') if l.startswith('v13')]; sys.exit(0 if max(v) <= 2 else 1)" || { echo 'overlap differs: not reusing v12 frames'; exit 1; }
for f in {1..135}; do cp ../v12/frames/f$(printf %04d $f).png frames/; done
for f in {321..468}; do cp ../v12/frames/f$(printf %04d $((f - 32))).png frames/f$(printf %04d $f).png; done
ls frames | wc -l
