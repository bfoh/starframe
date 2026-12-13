#!/bin/sh
# v2 follow-up: MC-C hero look-dev (mark changed in v2), ID masks at look-dev size for light_qc, plain mp4s for REA-Video.
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"; S="$D/scripts/academy_mc.py"; BL="$HOME/.local/bin/blender36"; FF="$HOME/.local/bin/ffmpeg"
run() { nice -n 19 "$BL" -b --factory-startup --python-exit-code 1 --python "$S" -- "$@" 2>&1 | grep -E "SF_DONE|Error|Traceback" ; }
run --mc C --look cycles --out "$D/MC_C_recognition_moment/renders/lookdev_v2" --frames 168
export SF_ALLOW_GPU_PREVIEW=1
run --mc A --look id --res 960x540 --out "$D/MC_A_sculptural_discovery/renders/lookdev_v2_id" --frames 36,72,144
run --mc B --look id --res 960x540 --out "$D/MC_B_monumental_camera/renders/lookdev_v1_id" --frames 1,192
run --mc C --look id --res 960x540 --out "$D/MC_C_recognition_moment/renders/lookdev_v2_id" --frames 40,168
unset SF_ALLOW_GPU_PREVIEW
for d in MC_A_sculptural_discovery MC_B_monumental_camera MC_C_recognition_moment; do
  nice -n 19 "$FF" -nostdin -y -loglevel error -framerate 24 -i "$D/$d/renders/motion_eevee_v2/f%04d.png" -c:v libx264 -crf 16 -pix_fmt yuv420p "$D/$d/renders/motion_eevee_v2.mp4"
done
echo ALL_DONE
