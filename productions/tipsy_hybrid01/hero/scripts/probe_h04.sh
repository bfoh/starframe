#!/bin/zsh
# H04 lighting probes, ONE Blender job at a time (disk-wait as sf_run.sh). Usage: probe_h04.sh TAG RES SPP [L1|L2|none] [extra --opt ...]
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
source scripts/world_h04_opts.sh
tag=$1; res=$2; spp=$3; lv=$4; shift 4
case $lv in L1) LV=("${L1[@]}");; L2) LV=("${L2[@]}");; *) LV=();; esac
for comp in B C; do
  for i in {1..720}; do [ $(df -k ~ | tail -1 | awk '{print $4}') -gt 3500000 ] && break; sleep 10; done
  [ $comp = B ] && CAM=("${B_CAM[@]}") || CAM=("${C_CAM[@]}")
  nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/world_v3.py -- \
    --comp $comp --out probes/h04_${tag} --res $res --samples $spp "${W[@]}" "${H04[@]}" "${LV[@]}" "${CAM[@]}" "$@" 2>&1 \
    | grep -E "SF_STOP|Error|Traceback" | head -3
done
echo PROBE_DONE $tag
