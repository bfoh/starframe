# Shared H03 world options v3: identical for A, B and C (only the camera and exposure differ per frame).
# v2 + one soft-density outer atmosphere (haze_soft: no box-edge creases, probe w25), the Glow at 0.03 (navy-black,
# was 0.08; probes w26-w27), a warm champagne top card and a warmer champagne bevel base (gold read as pewter: GOLD-SAT
# 0.21-0.29 < 0.30 in v2; probes w28-w29).
W=(--opt glow=0.03 --opt haze_back=0.006 --opt key_loc=0,-16,34 --opt key_tgt=0,0,6 --opt key_size=110 --opt key_size_y=6
   --opt key=0.2 --opt fill=0.1 --opt top=0.6 --opt top_w=10 --opt refl=0.025 --opt floor_gloss_r=0.22
   --opt floor_col=0.14,0.15,0.19 --opt rim_red=0 --opt rim_champ=0 --opt glow_side=1.0 --opt glow_glossy=0
   --opt front_col=0.965,0.945,0.905 --opt card_top=8 --opt card_red=10 --opt card_champ=6
   --opt card_red_loc=-72,15,10 --opt card_red_tgt=-42,0,10 --opt card_champ_loc=72,15,10 --opt card_champ_tgt=42,0,10
   --opt card_red_w=4 --opt card_red_h=60)
W+=(--opt haze_soft=1 --opt card_top_col=1.0,0.84,0.62 --opt champ=0.925,0.73,0.38)
