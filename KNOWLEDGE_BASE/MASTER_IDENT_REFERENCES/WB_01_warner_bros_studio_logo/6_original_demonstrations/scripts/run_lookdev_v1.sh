#!/bin/sh
# Look-dev stills v1: Cycles CPU 960x540, 96 spp (studio 'lookdev' preset), a few selected frames only (academy brief:
# "a few selected look-development frames. Avoid expensive full-length rendering").
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"; S="$D/scripts/academy_mc.py"; BL="$HOME/.local/bin/blender36"
run() { nice -n 19 "$BL" -b --factory-startup --python-exit-code 1 --python "$S" -- "$@" 2>&1 | grep -E "SF_FRAME|SF_DONE|Error|Traceback" ; }
run --mc A --look cycles --out "$D/MC_A_sculptural_discovery/renders/lookdev_v1" --frames 36,72,144
run --mc B --look cycles --out "$D/MC_B_monumental_camera/renders/lookdev_v1" --frames 1,192
run --mc C --look cycles --out "$D/MC_C_recognition_moment/renders/lookdev_v1" --frames 40,168
echo ALL_DONE
