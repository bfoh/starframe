#!/bin/zsh
# wb_render.sh LAYOUT_DIR CAM_DIR OUT LOOK RES [FRAMES]   (Workbench, nice 19; Director 22 Nov 2026: "Use low-resolution
# Workbench or simplified EEVEE previews for the next stage.")
set -e
cd "$(dirname $0)/.."
export SF_GATES=$PWD/gates.json SF_ALLOW_GPU_PREVIEW=1
FR=${6:-}
OPTS=(--opt layout=$1/layout.json --opt cam=$2/camera_plan.json --opt look=$4)
[[ -n "$FR" ]] && OPTS+=(--opt frames=$FR)
nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/p04_scene.py -- \
  --out $3 --stage blocking_wb --res $5 --render 1 --save-blend 0 $OPTS 2>&1 | grep -E "SF_DEMO_OK|Error|Traceback" || true
python3 -c "import json;d=json.load(open('$3/frames/render_log.json'));print('$3', d['total_seconds'], d['median_s_per_frame'], len(d['frames']))"
