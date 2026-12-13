#!/bin/zsh
# scout.sh LAYOUT_DIR NAME LENS 'views' [LOOK] [RES]   static scout frames (H units), Workbench, nice 19
set -e
cd "$(dirname $0)/.."
mkdir -p camera/scout_$2
python3 scripts/scout_plan.py $1/layout.json camera/scout_$2/camera_plan.json --lens $3 --views="$4" >/dev/null
export SF_GATES=$PWD/gates.json SF_ALLOW_GPU_PREVIEW=1
nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/p04_scene.py -- \
  --out stages/wb/scout_$2 --stage blocking_wb --res ${6:-640x360} --render 1 --save-blend 0 \
  --opt layout=$1/layout.json --opt cam=camera/scout_$2/camera_plan.json --opt look=${5:-wb_clay} 2>&1 | grep -E "SF_DEMO_OK|Error|Traceback" || true
