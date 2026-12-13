#!/bin/zsh
# Run ONE Blender job (world_v3.py) after waiting until free disk > 3.5 GB (macOS swap shares the disk; the
# render guard stops below 3 GB and is never lowered). Usage: sf_run.sh COMP NAME OUTDIR_PREFIX [--opt ...]
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
source ${SF_OPTS:-scripts/world_v3_opts.sh}   # SF_OPTS=scripts/world_v3_opts_v2.sh for the v2 world
c=$1; n=$2; pre=$3; shift 3
for i in {1..720}; do
  a=$(df -k ~ | tail -1 | awk '{print $4}')
  [ "$a" -gt 3500000 ] && break
  sleep 10
done
nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/world_v3.py -- \
  --comp $c --out ${pre}_$n "${W[@]}" "$@" 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3
