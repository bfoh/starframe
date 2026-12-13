#!/bin/sh
# Masterclass motion proofs v1: EEVEE 480x270 every frame + ID masks (Workbench flat) + .blend + camera track.
# GPU preview enabled under the academy brief (22 Nov 2026): "Use Workbench or EEVEE blocking".
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"; S="$D/scripts/academy_mc.py"; BL="$HOME/.local/bin/blender36"
export SF_ALLOW_GPU_PREVIEW=1
run() { nice -n 19 "$BL" -b --factory-startup --python-exit-code 1 --python "$S" -- "$@" 2>&1 | grep -E "SF_DONE|SF_BLEND|SF_TRACK|Error|Traceback" ; }
for pair in A:MC_A_sculptural_discovery B:MC_B_monumental_camera C:MC_C_recognition_moment; do
  m=${pair%%:*}; dir="$D/${pair#*:}"; mkdir -p "$dir/scene"
  echo "== MC-$m eevee"; run --mc $m --look eevee --out "$dir/renders/motion_eevee_v1" --blend "$dir/scene/MC_$m.blend" --track "$dir/scene/track.json"
  echo "== MC-$m id";    run --mc $m --look id --out "$dir/renders/id_v1"
done
echo "== MC-B linear comparison"; run --mc B --look eevee --timing linear --out "$D/MC_B_monumental_camera/renders/motion_eevee_v1_linear" --track "$D/MC_B_monumental_camera/scene/track_linear.json"
echo ALL_DONE
