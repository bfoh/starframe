#!/bin/sh
# v2 (22 Nov 2026): arrival profile without the forced 8-frame landing; MC-A hero light + 40 deg end; MC-C 22 deg
# orbit with opening aim offset. EEVEE 480x270 every frame + ID masks + .blend + track, then Cycles look-dev stills for
# the frames v2 changed. GPU preview under the academy brief: "Use Workbench or EEVEE blocking".
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"; S="$D/scripts/academy_mc.py"; BL="$HOME/.local/bin/blender36"
run() { nice -n 19 "$BL" -b --factory-startup --python-exit-code 1 --python "$S" -- "$@" 2>&1 | grep -E "SF_DONE|Error|Traceback" ; }
export SF_ALLOW_GPU_PREVIEW=1
for pair in A:MC_A_sculptural_discovery B:MC_B_monumental_camera C:MC_C_recognition_moment; do
  m=${pair%%:*}; dir="$D/${pair#*:}"
  echo "== MC-$m eevee v2"; run --mc $m --look eevee --out "$dir/renders/motion_eevee_v2" --blend "$dir/scene/MC_$m.blend" --track "$dir/scene/track_v2.json"
  echo "== MC-$m id v2";    run --mc $m --look id --out "$dir/renders/id_v2"
done
unset SF_ALLOW_GPU_PREVIEW
echo "== lookdev v2"
run --mc A --look cycles --out "$D/MC_A_sculptural_discovery/renders/lookdev_v2" --frames 36,72,144
run --mc C --look cycles --out "$D/MC_C_recognition_moment/renders/lookdev_v2" --frames 40
echo ALL_DONE
