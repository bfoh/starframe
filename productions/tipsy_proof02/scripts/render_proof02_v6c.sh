#!/bin/zsh
# Proof 02, path v6c: waits for the v5 lit render to finish (never touches it), then renders the 7 s (global 144-311)
# ID pass (blocking), clay and lit at 960x540 (motion stage, blur on). Every job under nice -n 19.
set -e
cd /Users/ebenezerbarning/Desktop/STARFRAME
export SF_GATES=$PWD/productions/tipsy_proof02/gates.json
CAM=productions/tipsy_proof02/camera/v6c/camera_plan.json
B=productions/tipsy_proof02/stages/v6c
S=productions/tipsy_proof02/scripts/p02_scene.py
mkdir -p $B
until [ -f productions/tipsy_proof02/stages/v5/lit_960/frames/render_log.json ]; do sleep 60; done
echo "v5 lit finished; starting v6c $(date)"
T0=$(date +%s)
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python $S -- --out $B/id --stage blocking --render 1 \
  --opt type=C2_PRESTIGE_WIDE_REFINED --opt look=id --opt cam=$CAM > $B.id.log 2>&1
T1=$(date +%s); echo "id done $((T1-T0)) s"
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python $S -- --out $B/clay_960 --stage motion --res 960x540 --samples 24 --render 1 \
  --opt type=C2_PRESTIGE_WIDE_REFINED --opt look=clay --opt cam=$CAM > $B.clay.log 2>&1
T2=$(date +%s); echo "clay done $((T2-T1)) s"
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python $S -- --out $B/lit_960 --stage motion --res 960x540 --samples 48 --render 1 \
  --opt type=C2_PRESTIGE_WIDE_REFINED --opt look=lit --opt mist=1 --opt cam=$CAM > $B.lit.log 2>&1
T3=$(date +%s); echo "lit done $((T3-T2)) s"
