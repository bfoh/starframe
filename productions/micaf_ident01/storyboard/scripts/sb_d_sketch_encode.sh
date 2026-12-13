#!/bin/zsh
# Encode the Direction D strobe-lock motion sketch (proof P1), 4 Dec 2026.
#   zsh scripts/sb_d_sketch_encode.sh panels_d sketch_d/strobe_lock_sketch.mp4
# Input: <dir>/sketch/f0001.png ... f0072.png from sb_d_wheel.py --sketch 24,48
#   f0001-f0024: steady light, 180-degree shutter (the wheel smears)
#   f0025-f0072: strobe, one short flash per frame (the wheel should seem to stop)
# Both parts are exact loops (24 frames = one revolution = one heartbeat at 60 bpm; MEASURED LOOP_MAD_24 = 0),
# so the film plays steady x2 (2 s) then strobe x2 (4 s): 144 frames, 6 s at 24 fps, upscaled 2x (768x320).
# The order is built as a numbered symlink sequence (ffmpeg's loop filter did not repeat after trim).
set -e
SRC=${1:-panels_d}
OUT=${2:-sketch_d/strobe_lock_sketch.mp4}
FF=~/.local/bin/ffmpeg
FONT=/System/Library/Fonts/Helvetica.ttc
SEQ=$(mktemp -d "${TMPDIR:-/tmp}/sbd_seq.XXXX")
ABS=$(cd "$SRC/sketch" && pwd)
n=0
for f in {1..24} {1..24} {25..72} {25..72}; do
  n=$((n + 1)); ln -s "$ABS/$(printf 'f%04d.png' $f)" "$SEQ/$(printf 's%04d.png' $n)"
done
mkdir -p "$(dirname "$OUT")"
LBL="fontfile=${FONT}:fontsize=17:fontcolor=white@0.9:box=1:boxcolor=black@0.55:boxborderw=6:x=12:y=h-th-14"
nice -n 19 $FF -nostdin -y -hide_banner -loglevel error -framerate 24 -i "$SEQ/s%04d.png" \
  -vf "scale=768:320:flags=lanczos,drawtext=${LBL}:enable='lt(n,48)':text='STEADY LIGHT  ·  180° shutter  ·  full speed, one turn a second',drawtext=${LBL}:enable='gte(n,48)':text='STROBE  ·  one short flash per frame  ·  same speed',format=yuv420p" \
  -c:v libx264 -crf 16 -preset slow -movflags +faststart "$OUT"
rm -rf "$SEQ"
echo "wrote $OUT ($n frames)"
