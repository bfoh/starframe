#!/bin/zsh
# Test A (Blender-only camera and lighting proof) + reference-kit source passes, 22 Nov 2026.
# All renders 1280x720 (= Seedance 720p 16:9 exactly; below the 1920/1080 approval limit), Cycles CPU, nice 19.
set -e
cd "${0:A:h}/.."
export SF_GATES=$PWD/gates.json
B=~/.local/bin/blender36
S=scripts/h01_scene.py
echo "== beauty (motion stage, 12 spp, blur)"
nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- --out stages/testA_beauty_v1 --look lit --stage motion \
  --res 1280x720 --samples 12 --frames all --blend stages/H01_testA_v1.blend --track stages/track_v1.json 2>&1 | grep -E "SF_DONE|Error|Traceback"
echo "== id + depth"
nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- --out stages/testA_id_v1 --look id --stage motion \
  --res 1280x720 --samples 16 --frames all 2>&1 | grep -E "SF_DONE|Error|Traceback"
echo "== keyframes (lookdev, 96 spp): opening 1, hero 40, ending 120"
nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- --out stages/keyframes_v1 --look lit --stage lookdev \
  --res 1280x720 --frames 1,40,120 2>&1 | grep -E "SF_DONE|Error|Traceback"
echo ALL_DONE
