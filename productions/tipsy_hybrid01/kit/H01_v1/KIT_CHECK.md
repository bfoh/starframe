# Reference kit check: H01 sculptural lock-up

Result: **PASS** (measured checks only; not approval)

| Check | Result | Value | Rule | Why |
|---|---|---|---|---|
| KIT-SIZE-CONSISTENT | PASS | ["(1280, 720)"] | every image, video and mask 1280x720 | compositing needs pixel-for-pixel registration |
| KIT-ASPECT | PASS | 1.7778 | 16:9 (= Seedance ratio 16:9) | one aspect ratio end to end |
| KIT-FPS | PASS | 24.0 | = plan 24 | frame-accurate comparison and compositing |
| KIT-FRAMES | PASS | {"04_camera_guide.mp4": 120, "05_beauty_pass.mp4": 120, "06_masks/identity": 120, "06_masks/letters": 120, "06_masks/set": 120} | = 120 | every pass covers the same frames |
| KIT-COLOR | PASS | {"view_transform": "Filmic", "bt709_tagged": true} | view transform recorded; videos tagged BT.709 yuv420p | consistent colour management across passes |
| KIT-SEEDANCE-VIDEO | PASS | {"pixels": 921600, "fps": 24.0, "seconds": 5.0, "mb": 1.363} | >= 407696 px, fps 24-60, 4-30 s (edit-compatible), <= 200 MB | the guide must be usable as a Seedance reference or edit video |
| KIT-SEEDANCE-IMAGE | PASS | {"01_opening.png": [1280, 720], "02_ending.png": [1280, 720], "03_hero.png": [1280, 720], "07_identity_reference.png": [1280, 720]} | 300-6000 px per side, <= 30 MB | usable as first/last frame or image reference |
| KIT-IDENTITY-MASK | PASS | 64463 | > 0 identity pixels on the ending frame | the lock-up must carry the authoritative geometry |
| KIT-IDENTITY-SOURCE | PASS | "/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json" | authoritative geometry recorded by path + sha256 | provenance of the brand geometry |
| KIT-RIGHTS | PASS | ["creative", "environmental", "identity-critical"] | owner/source/usage for each asset class | the Director's Phase 3: record source ownership and usage rights |
| KIT-STATUS | PASS | "DRAFT: not approved by the Director; not for submission" | DRAFT until gate.py records the Director's approval | a draft kit is never submitted |
