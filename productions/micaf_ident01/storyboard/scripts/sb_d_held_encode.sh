#!/bin/zsh
# Encode proof P1b, the held-frame motion sketch, 4 Dec 2026.
#   zsh scripts/sb_d_held_encode.sh panels_d sketch_d/held_frame_sketch.mp4
# Input: <dir>/held/f0001.png ... from sb_d_wheel.py --held 12,29,48 (12 still, 29 spin-up, 48 strobe frames).
# Plays them once in order, then the 48 strobe frames once more (an exact loop: 24 frames = one turn = one beat),
# at 24 fps, upscaled 2x (768x320), with a label per segment. 137 frames, about 5.7 s.
set -e
SRC=${1:-panels_d}
OUT=${2:-sketch_d/held_frame_sketch.mp4}
NS=${3:-12}; NU=${4:-29}; NL=${5:-48}
FF=~/.local/bin/ffmpeg
FONT=/System/Library/Fonts/Helvetica.ttc
SEQ=$(mktemp -d "${TMPDIR:-/tmp}/sbd_held.XXXX")
ABS=$(cd "$SRC/held" && pwd)
A=$((NS + NU)); B=$((NS + NU + NL))
n=0
for f in {1..$B} {$((A + 1))..$B}; do
  n=$((n + 1)); ln -s "$ABS/$(printf 'f%04d.png' $f)" "$SEQ/$(printf 's%04d.png' $n)"
done
mkdir -p "$(dirname "$OUT")"
LBL="fontfile=${FONT}:fontsize=17:fontcolor=white@0.9:box=1:boxcolor=black@0.55:boxborderw=6:x=12:y=h-th-14"
nice -n 19 $FF -nostdin -y -hide_banner -loglevel error -framerate 24 -i "$SEQ/s%04d.png" \
  -vf "scale=768:320:flags=lanczos,drawtext=${LBL}:enable='lt(n,${NS})':text='AT REST  ·  soft warm light',drawtext=${LBL}:enable='between(n,${NS},$((A - 1)))':text='SPIN-UP  ·  steady light, 180° shutter  ·  easing into one turn a second',drawtext=${LBL}:enable='gte(n,${A})':text='STROBE LOCK  ·  one short white flash per frame  ·  same speed',format=yuv420p" \
  -c:v libx264 -crf 16 -preset slow -movflags +faststart "$OUT"
rm -rf "$SEQ"
echo "wrote $OUT ($n frames)"
