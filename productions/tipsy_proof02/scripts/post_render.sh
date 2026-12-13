#!/bin/zsh
# After a 7 s 960x540 render: encode, measure and build the review pack the same way for every version.
#   scripts/post_render.sh VERSION LOOK COMPARE_MP4 CUES_JSON
#   e.g. scripts/post_render.sh v5 lit productions/tipsy_pilot001/delivery/PROOF_01_V2/PROOF_01_V2_7S_LIT_24FPS.mp4 \
#        productions/tipsy_proof02/review/sound/cues_v5.json
# Every job under nice -n 19. Writes stages/VERSION/PROOF02_VERSION_LOOK_7S_24FPS.mp4, stages/VERSION/qc/*_LOOK.*,
# review/VERSION_LOOK/ (review pack), review/VERSION_LOOK_sound/ (sound timing guide).
set -e
V=$1; LOOK=$2; CMP=$3; CUES=$4
cd /Users/ebenezerbarning/Desktop/STARFRAME
P=productions/tipsy_proof02
F=$P/stages/$V/${LOOK}_960/frames
U=$(echo $LOOK | tr a-z A-Z)
MP4=$P/stages/$V/PROOF02_${V}_${U}_7S_24FPS.mp4
Q=$P/stages/$V/qc
FQ=.claude/skills/film-quality-production/scripts
mkdir -p $Q
FFMPEG=$HOME/.local/bin/ffmpeg
nice -n 19 $FFMPEG -nostdin -y -loglevel error -framerate 24 -start_number 144 -i $F/f%04d.png -frames:v 168 \
  -c:v libx264 -crf 12 -pix_fmt yuv420p $MP4
echo "encoded $MP4"
nice -n 19 python3 $FQ/media_inspect.py $MP4 --out $Q/media_$LOOK --fps 24 --frames 168 --width 960 --height 540 --audio none | tail -1
nice -n 19 python3 $FQ/video_motion.py $MP4 --out $Q/video_motion_$LOOK --fps 24 | tail -1
INTENT="An enormous architectural environment reveals itself to be the word TIPSY: dark sculptural forms (Shot 01), a canyon of receding forms toward a glowing opening (02), a crossbar overhead and a rising turn (03), one coherent discovery of the whole word without the T arriving late (04), a gentle settle into a near-frontal monument (05)."
QC=($P/stages/$V/camera_qc.json $P/stages/$V/id/legibility.json)
[ -f ${QC[1]} ] || QC=($P/stages/$V/id/legibility.json)
nice -n 19 python3 $FQ/review_pack.py $MP4 --out $P/review/${V}_$LOOK --fps 24 \
  --title "OFFICIAL TIPSY TV Proof 02 path $V $U (local frame 0 = global 144)" --compare $CMP --intent "$INTENT" --qc $QC | tail -1
nice -n 19 python3 $P/scripts/timing_guide.py $CUES --frames "$F/f%04d.png" --out $P/review/${V}_${LOOK}_sound \
  --title "Proof 02 $V $U with proposed sound timing (guide, not a score)" | tail -1
nice -n 19 python3 $FQ/media_inspect.py $P/review/${V}_${LOOK}_sound/review_with_sound_timing.mp4 \
  --out $P/review/${V}_${LOOK}_sound/media --fps 24 --audio required --lufs -23 | tail -1
echo "post_render done $V $LOOK"
