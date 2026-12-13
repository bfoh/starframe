"""Splice a proof's frames into a full base set (symlinks), so the whole plan QC can run on a key-frame proof.
    python3 composite.py BASE_FRAMES PROOF_FRAMES OUT_DIR
OUT_DIR/frames holds every base frame, with the proof's frames in place of the same numbers. Frames outside the proof
are the base's, so a check that spans both reads a mix; the report says which frames came from the proof."""
import os
import pathlib
import sys

base, proof, out = (pathlib.Path(a).resolve() for a in sys.argv[1:4])
fd = out / "frames"
fd.mkdir(parents=True, exist_ok=True)
for p in fd.glob("f*.png"):
    p.unlink()
mine = {p.name for p in proof.glob("f*.png")}
for p in sorted(base.glob("f*.png")):
    os.symlink(proof / p.name if p.name in mine else p, fd / p.name)
for j in proof.parent.glob("*.json"):              # the proof scene's own logs and tracks (plan_qc reads them)
    t = out / j.name
    if t.is_symlink() or t.exists():
        t.unlink()
    os.symlink(j, t)
(out / "COMPOSITE.txt").write_text(f"base {base}\nproof {proof}\nproof frames {sorted(mine)}\n")
print(out, len(mine), "proof frames")
