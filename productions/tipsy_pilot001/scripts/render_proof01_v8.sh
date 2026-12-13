#!/bin/zsh
# Reproduce PROOF_01_V2 (path v8): ID pass (legibility), clay and lit 960x540, MP4s, QC and sheets.
# Cycles CPU, headless, nice 19 (tools/tipsy_pass.sh). About 30 min per 960x540 pass on this Mac.
set -e
cd /Users/ebenezerbarning/Desktop/STARFRAME
P=productions/tipsy_pilot001; S=$P/stages; DL=$P/delivery/PROOF_01_V2
FQ=.claude/skills/film-quality-production/scripts; CI=.claude/skills/cinematography/scripts
O=$S/blocking/v8_id_all
tools/tipsy_pass.sh v8 id    blocking v8_id_all   every1 320x180
tools/tipsy_pass.sh v8 clay  motion   v8_clay_960 every1 960x540 --opt sun_z=-15 --opt sun_x=40 --opt sun=2.0
tools/tipsy_pass.sh v8 lit2  motion   v8_lit_960  every1 960x540
python3 $CI/word_legibility.py $O/frames $O/track.json $O/letters_world.json --out $O/qc_legibility
python3 $CI/camera_qc.py $O/track.json --out $O/qc_camera --ease-ends --horizon up
for V in clay lit; do U=${(U)V}
  nice -n 19 ~/.local/bin/ffmpeg -nostdin -y -loglevel error -framerate 24 -start_number 144 -i $S/motion/v8_${V}_960/frames/f%04d.png \
    -frames:v 168 -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -movflags +faststart $DL/PROOF_01_V2_7S_${U}_24FPS.mp4
  python3 $FQ/media_inspect.py $DL/PROOF_01_V2_7S_${U}_24FPS.mp4 --out $S/motion/v8_${V}_960/qc_media --fps 24 --frames 168 --width 960 --height 540 --audio none
done
python3 $P/scripts/camera_path_sheet.py $O/camera_log.json $O/letters_world.json --legibility $O/qc_legibility_frames.json --first 268 --out $DL/PROOF_01_V2_CAMERA_PATH.png
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 --python $P/scripts/geometry_inspection.py -- $S/lookdev/geometry_inspection --res 960x540
python3 $P/scripts/geometry_sheet.py $S/lookdev/geometry_inspection --out $DL/PROOF_01_V2_LETTER_GEOMETRY_INSPECTION.png
python3 $P/scripts/legibility_sheet.py --clay $S/motion/v8_clay_960 --lit $S/motion/v8_lit_960 --legibility $O/qc_legibility_frames.json --first 268 \
  --out $DL/PROOF_01_V2_LEGIBILITY_CONTACT_SHEET.png --table $DL/PROOF_01_V2_legibility_frames.md
python3 $P/scripts/logo_comparison_sheet.py --out $DL/PROOF_01_V2_LOGO_COMPARISON.png --end-clay $S/motion/v8_clay_960/frames/f0311.png --end-lit $S/motion/v8_lit_960/frames/f0311.png
python3 $FQ/review_pack.py $DL/PROOF_01_V2_7S_CLAY_24FPS.mp4 --out $P/review/proof01_v8_clay --fps 24
python3 $FQ/review_pack.py $DL/PROOF_01_V2_7S_LIT_24FPS.mp4 --out $P/review/proof01_v8_lit --fps 24 --compare $DL/PROOF_01_V2_7S_CLAY_24FPS.mp4
