---
title: Projecting points right after moving the camera in a script uses the previous camera unless the view layer is updated
date: 2026-12-04
discipline: camera
cause_status: verified
production: micaf_ident01
---
**Symptom:** Direction C fuller board (4 Dec 2026): the motion arrows in panels.json, projected with world_to_camera_view right after sb_build.apply() set each panel's camera and piece offsets, came out off-frame or wrong (C05 pillars at x = -1340 and -590 in a 960 px frame; C06 at x > 1300) although the rendered images were correct.

**Cause (verified):** matrix_world of the camera and the moved pieces is not recomputed when location/rotation/lens are set from Python; it is refreshed only when the depsgraph is evaluated (a render does that, so the PNGs were right). Each panel's arrows were projected through the previous panel's camera. Verified: the same states re-projected with bpy.context.view_layer.update() before the projection put every visible piece's centre on the piece in the image (C05 pillars at x = 387 and 616).

**Fix:** Call bpy.context.view_layer.update() after changing a camera or object transform and before reading matrix_world, bound_box in world space, or world_to_camera_view.

**Check that now catches it:** storyboard/scripts/sb_c_full.py --arrows-only re-projects without rendering; on the sheet, every drawn arrow must start on its piece (checked by eye on STORYBOARD_C_FULL_1.png).

**Evidence:** productions/micaf_ident01/storyboard/scripts/sb_c_full.py (view_layer.update in main)
