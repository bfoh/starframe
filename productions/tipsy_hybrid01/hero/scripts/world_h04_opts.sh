# H04 lighting study options (Director's H04 order, Part 2). Sourced after world_v3_opts_v3.sh (the H03 v3 world).
# SHARED (both studies): deeper navy backdrop (Director: "avoid an overly bright, generic blue backdrop") and the B
# horizon (Director: "Reduce the hard floor/background horizon"): the floor reflects more only at grazing incidence.
source scripts/world_v3_opts_v3.sh
H04=(--opt glow=0.015 --opt sky=0.6 --opt floor_size=1700)
# L1 SCULPTURAL RAKING KEY: the front softbox bar becomes one large directional key from the right, 70 deg off the
# front normal and 25 deg up, raking across the fronts and lighting the right-facing walls (thickness); the walls are
# a less mirror-like graphite (some diffuse) so the key can model them.
L1=(--opt key=0.15 --opt rake=7 --opt rake_loc=138,-50,41 --opt rake_tgt=0,0,8 --opt rake_size=40 --opt rake_size_y=20
    --opt side_metal=0.7 --opt side_base=0.11,0.115,0.13 --opt side_r0=0.35 --opt side_r1=0.5)
# L2 PREMIUM REFLECTED ENVIRONMENT: the H03 key unchanged; two broad gradient reflection sources (glossy rays only,
# never in frame) placed in the MEASURED mirror directions of the visible walls (probes/h04_refl): rc1 right-behind
# the word (B's Y wall, az 30-60 deg), rc2 straight behind (C's walls, az 60-120 deg); walls = graphite metal.
L2=(--opt rc1=7 --opt rc1_loc=146,116,43 --opt rc1_tgt=35,5,10 --opt rc1_w=200 --opt rc1_h=90 --opt rc1_g=0.1,1.0
    --opt rc2=3 --opt rc2_loc=0,220,35 --opt rc2_tgt=0,0,10 --opt rc2_w=320 --opt rc2_h=90 --opt rc2_g=0.1,1.0
    --opt side_metal=1.0 --opt side_base=0.16,0.165,0.18 --opt side_r0=0.22 --opt side_r1=0.30)
B_CAM=(--opt cam=44,-4.5,0.5 --opt tgt=-40,16,13 --opt exposure=-1.3)
C_CAM=(--opt cam_z=5 --opt exposure=-0.6)
# L2R = recommended (H04 lighting report): L2 with rc1 narrowed to 120 m and moved right, so its floor reflection
# leaves frame C (probe p4: C floor bottom-right corner 0.195 -> 0.074; B sidewall median 0.084 -> 0.078). Not yet
# rendered at 1280x720 / 128 spp.
L2R=("${L2[@]}" --opt rc1_loc=174,88,43 --opt rc1_w=120)
