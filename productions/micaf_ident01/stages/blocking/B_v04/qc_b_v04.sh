set -u
# Direction B blocking motion test v04: encode, measure, review pack (system python + ffmpeg; Blender only for the masks).
cd /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/B_v04
SK=../../../../../.claude/skills
FF=~/.local/bin/ffmpeg
mkdir -p qc review
$FF -nostdin -y -loglevel error -framerate 24 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart blocking_B_v04.mp4 && echo mp4 ok
# plan checks: the camera never rotates (always looks +Y). Push: subject = the opening M's Bridge; tunnel: no subject
# (the far M is the target; v04 render 2 tunnel = f124-167: the push holds 0.7 m/s to 4.0 s, so it crosses 11 frames later than v03's f113); landing (f168 on): subject = the
# landing M's Bridge
python3 $SK/cinematography/scripts/camera_qc.py "tracks/cam_readable+push.json" --out qc/camera_push --subject Open_Bridge | tail -1
python3 $SK/cinematography/scripts/camera_qc.py tracks/cam_tunnel.json --out qc/camera_tunnel | tail -1
python3 $SK/cinematography/scripts/camera_qc.py "tracks/cam_landing+lockup.json" --out qc/camera_landing --subject Bridge | tail -1
# picture checks: v04 has no cut (no hidden join), so none is declared
python3 $SK/film-quality-production/scripts/video_motion.py blocking_B_v04.mp4 --out qc/video_motion --fps 24 | tail -1 || true
# declared beats (from scripts/blocking_b4.py, not fitted to the result): black head until the red pillar
# lights (0.06 s); black tail after the faces leave (14.75 s); still while the flat M is readable: the last piece is
# home at 1.02 s and the push stays under 0.3 px per frame on the mark edge until 1.90 s (computed from the v03/v04 speed profile: first > 0.3 px at f46, 1.917 s);
# the hold (type full at 11.20 s, exit from 14.20 s)
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_B_v04.mp4 --out qc/media --fps 24 --frames 360 --width 432 --height 180 --audio none --allow-black 0-0.10,14.70-15.0 --allow-freeze 1.02-1.90,11.20-14.20 | tail -1 || true
# review pack (normal speed, every frame, critic brief)
python3 $SK/film-quality-production/scripts/review_pack.py blocking_B_v04.mp4 --out review --fps 24 \
  --compare ../B_v03/blocking_B_v03.mp4 \
  --title "MICAF ident 01 - Direction B 'The gradient opens' - blocking motion test v04" \
  --intent "A flat, graphic M on black is built piece by piece: the red pillar slides in from the left, the diagonal bridge up into place, the orange pillar from the right, each already lit as it travels. It holds readable for a moment, then one continuous frontal push starts slowly. While the M's edges are still visible, its face dissolves and the M becomes a dark doorway, outlined. Then a wave of light runs away from the camera down a corridor behind it: small translucent glass blades at the M's own 45 degrees, in rings around a clear central path, each blade's outline drawn as the light passes, then its face filling. When the light reaches the far end, a second M there answers: its outline lights first, then its face fills. The camera accelerates straight through the doorway and on down the corridor, ring after ring of blades streaming past and fading before they reach the lens, their colour going from red near the doorway to orange at the far end, the far M growing in the clear path. It leaves the blades and lands softly on that M, flat and frontal on black; the cuts in the mark stay dark. MICAF STUDIOS fades in under it and holds, then everything leaves to black. It should feel like one unbroken forward dive through the brand's colour to the brand: elegant, captivating, graphic and confident, with a moment of wonder when the corridor lights up: no stops, no reversal, no pops, never a slideshow or a wash of colour." \
  --qc qc/media.json qc/video_motion.json | tail -2
