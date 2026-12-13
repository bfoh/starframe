#!/bin/zsh
# H04 lighting studies (Director's H04 order, Part 2): L1 and L2 at the unchanged H03 B and C cameras, same settings as
# the H03 v3 renders (1280x720, 128 spp) so they compare directly. ONE Blender job at a time, disk-wait before each.
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
source scripts/world_h04_opts.sh
run(){
  for i in {1..720}; do [ $(df -k ~ | tail -1 | awk '{print $4}') -gt 3500000 ] && break; sleep 10; done
  echo "start $(date +%H:%M) $1 $2"
  nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/world_v3.py -- "${@:3}" 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3
}
for lv in L2 L1; do
  [ $lv = L1 ] && LV=("${L1[@]}") || LV=("${L2[@]}")
  run $lv C --comp C --out renders/H04_${lv}_C --samples 128 --blend scenes/H04_${lv}_C.blend "${W[@]}" "${H04[@]}" "${LV[@]}" "${C_CAM[@]}"
  run $lv B --comp B --out renders/H04_${lv}_B --samples 128 --blend scenes/H04_${lv}_B.blend "${W[@]}" "${H04[@]}" "${LV[@]}" "${B_CAM[@]}"
done
echo H04_LIGHT_DONE $(date +%H:%M)
