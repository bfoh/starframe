# Shared H03 world options v2: identical for A, B and C (only the camera and exposure differ per frame).
# v1 + Glow sources hidden from glossy rays (dark sidewalls), ivory fronts, red/champagne edge cards beside the word.
W=(--opt glow=0.08 --opt haze_back=0.006 --opt key_loc=0,-16,34 --opt key_tgt=0,0,6 --opt key_size=110 --opt key_size_y=6
   --opt key=0.2 --opt fill=0.1 --opt top=0.6 --opt top_w=10 --opt refl=0.025 --opt floor_gloss_r=0.22
   --opt floor_col=0.14,0.15,0.19 --opt rim_red=0 --opt rim_champ=0 --opt glow_side=1.0 --opt glow_glossy=0
   --opt front_col=0.965,0.945,0.905 --opt card_top=8 --opt card_red=10 --opt card_champ=6
   --opt card_red_loc=-72,15,10 --opt card_red_tgt=-42,0,10 --opt card_champ_loc=72,15,10 --opt card_champ_tgt=42,0,10
   --opt card_red_w=4 --opt card_red_h=60)
