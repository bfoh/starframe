#!/bin/zsh
# MICAF ident 01, v14 at 1920x1080 with sound take A: encode, measure, compare. Run from stages/final/v14_1080 after the
# render (render.log ends with SF_DONE). The Director, 3 Dec 2026: "Yes, skip to final" (gates.json).
set -e
FF=~/.local/bin/ffmpeg
SK=/Users/ebenezerbarning/Desktop/STARFRAME/.claude/skills
SND=../../blocking/v14/sound
SP=/private/tmp/claude-501/-Users-ebenezerbarning-Desktop-STARFRAME/496e9504-fcf7-4a39-8350-4b7e854054b3/scratchpad
n=$(ls frames/f*.png | wc -l | tr -d ' '); [ "$n" = 468 ] || { echo "frames: $n of 468"; exit 1; }
mkdir -p qc review
# review / delivery H.264 (BT.709), AAC 320k; master ProRes 422 HQ with 24-bit PCM
nice -n 19 $FF -nostdin -v error -y -framerate 24 -i frames/f%04d.png -i $SND/mix/mix_A.wav -map 0:v -map 1:a \
  -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 320k -ar 48000 -t 19.5 -movflags +faststart MICAF_ident01_v14_1080p_soundA.mp4
nice -n 19 $FF -nostdin -v error -y -framerate 24 -i frames/f%04d.png -i $SND/mix/mix_A.wav -map 0:v -map 1:a \
  -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -c:a pcm_s24le -ar 48000 -t 19.5 MICAF_ident01_v14_1080p_soundA_ProRes422HQ.mov
for f in MICAF_ident01_v14_1080p_soundA.mp4 MICAF_ident01_v14_1080p_soundA_ProRes422HQ.mov; do
  python3 $SK/film-quality-production/scripts/media_inspect.py $f --out qc/media_${f%.*} --fps 24 --frames 468 \
    --width 1920 --height 1080 --audio required --lufs -23 --lufs-tol 0.5 --max-true-peak -1.0 \
    --allow-black 0-1.0,12.40-12.65,12.86-13.10,18.50-19.5 --allow-freeze 0-1.0,15.85-16.45 | tail -1 || true
done
PATH=$SP/bin:$PATH node /Users/ebenezerbarning/.claude/skills/soundtrack/scripts/sync-check.mjs MICAF_ident01_v14_1080p_soundA.mp4 \
  --cues-file $SND/cues.json > qc/sync_check.txt 2>&1 || true
cat qc/sync_check.txt | tail -9
# every frame against v14 at 320x180 (linear-light 6x6 average)
python3 - <<'PY' > qc/compare_v14_320.txt
import numpy as np
from PIL import Image
def lin(a): a=a/255.0; return np.where(a<=0.04045, a/12.92, ((a+0.055)/1.055)**2.4)
def enc(x): x=np.clip(x,0,1); return 255*np.where(x<=0.0031308, x*12.92, 1.055*x**(1/2.4)-0.055)
rows=[]
for f in range(1, 469):
    hi = lin(np.asarray(Image.open(f"frames/f{f:04d}.png").convert("RGB")).astype(float))
    dn = enc(hi.reshape(180,6,320,6,3).mean((1,3)))
    lo = np.asarray(Image.open(f"../../blocking/v14/frames/f{f:04d}.png").convert("RGB")).astype(float)
    rows.append((f, float(np.abs(dn-lo).mean()), float(np.percentile(np.abs(dn-lo), 99))))
print("frame mean|diff| p99   (1080p downscaled in linear light vs v14 320x180)")
for r in rows: print(f"{r[0]:4d} {r[1]:6.2f} {r[2]:5.0f}")
w = sorted(rows, key=lambda r: -r[1])[:10]
print("largest:", ", ".join(f"f{r[0]} {r[1]:.2f}" for r in w))
PY
tail -1 qc/compare_v14_320.txt
# contact sheet, every 12th frame
python3 - <<'PY'
from PIL import Image, ImageDraw
fr = list(range(1, 469, 12)); W, H, c = 320, 180, 6
sh = Image.new("RGB", (c*W, ((len(fr)+c-1)//c)*(H+14)), (30,30,30)); d = ImageDraw.Draw(sh)
for i, f in enumerate(fr):
    x, y = (i%c)*W, (i//c)*(H+14)
    sh.paste(Image.open(f"frames/f{f:04d}.png").convert("RGB").resize((W,H), Image.LANCZOS), (x, y+14))
    d.text((x+4, y+1), f"f{f}  {(f-1)/24:.2f}s", fill=(255,255,0))
sh.save("review/contact_every12.png")
PY
ls -la *.mp4 *.mov
