#!/bin/zsh
# Waits for the H04 lighting batch to finish (one Blender job at a time), then renders the M2b Workbench + ID passes.
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
LOG=$1
until grep -q H04_LIGHT_DONE "$LOG"; do sleep 20; done
for i in {1..720}; do [ $(df -k ~ | tail -1 | awk '{print $4}') -gt 3500000 ] && break; sleep 10; done
SF_ALLOW_GPU_PREVIEW=1 nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/motion_h04.py -- --plan motion/H04_M2b/cam_plan.json --out motion/H04_M2b/wb --look wb --res 640x360 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3
nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/motion_h04.py -- --plan motion/H04_M2b/cam_plan.json --out motion/H04_M2b/id --look id --res 480x270 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3
echo M2B_DONE $(ls motion/H04_M2b/wb/*.png | wc -l) $(ls motion/H04_M2b/id/*.png | wc -l) $(date +%H:%M)
