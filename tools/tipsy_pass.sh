#!/bin/zsh
# Render one Proof 01 pass (clay/lit/id) for a path version. Usage:
#   tools/tipsy_pass.sh PATHVER LOOK STAGE OUTNAME [FRAMES] [RES] [extra --opt ...]
set -e
cd /Users/ebenezerbarning/Desktop/STARFRAME
export SF_GATES=$PWD/productions/tipsy_pilot001/gates.json
export SF_MIN_FREE_GB=${SF_MIN_FREE_GB:-1.2}
PV=$1; LOOK=$2; ST=$3; NAME=$4; FR=${5:-every12}; RES=${6:-480x270}; shift 6 2>/dev/null || shift $#
O=productions/tipsy_pilot001/stages/$ST/$NAME
SP=${SF_LOG_DIR:-${TMPDIR:-/tmp}}   # pass logs (was a session scratchpad path)
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python productions/tipsy_pilot001/scripts/proof01_scene.py -- \
  --out $O --stage $ST --render 1 --res $RES --opt path=$PV --opt look=$LOOK --opt frames=$FR "$@" < /dev/null > $SP/pass_$NAME.log 2>&1
grep -E "SF_STOP|SF_DEMO|Error|Traceback" $SP/pass_$NAME.log | head -5
