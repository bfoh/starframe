#!/bin/zsh
# v12 render 2: keep render 1 whole in render1/, then frames = render 1 with f189-254 from diag/r2 (colour by ray below V)
# and f274-299 from diag/r2b_join (draw-in f275-283, widening f280-293). diag/r2's own f274-298 are the first join try
# (two prongs, f280-282), not used. Run from stages/blocking/v12.
set -e
mkdir -p render1
for x in frames qc review sheets blocking_v12.mp4 blocking_log.json render_log_A.json render_log_B.json track_A.json track_B.json track_beams.json cutlist.json render.log blocking_a.blend; do
  [ -e "$x" ] && mv "$x" render1/
done
cp diag/before_r2/blocking_a.py render1/blocking_a_v12r1.py
cp diag/before_r2/micaf_plan.py render1/micaf_plan_v12r1.py
mkdir frames
cp render1/frames/*.png frames/
for f in {189..254}; do cp diag/r2/frames/f$(printf %04d $f).png frames/; done
for f in {274..299}; do cp diag/r2b_join/frames/f$(printf %04d $f).png frames/; done
for x in blocking_log.json track_A.json track_B.json track_beams.json cutlist.json blocking_a.blend; do cp diag/r2b_join/$x . ; done
cp render1/render_log_A.json render1/render_log_B.json .
ls frames | wc -l
