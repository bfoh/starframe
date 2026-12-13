---
title: Translucent panes on black still make a wash when they overlap: what separates them is outlines, fewer and smaller panes, and dimming with depth
date: 2026-12-04
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF B v04: removing v03's lit wall (VERIFIED as most of its wash) was not enough. Proof 1 (172 panes, faces at alpha 0.30) and proof 2 (122, alpha 0.15) massed into two soft clouds either side of a 45 deg black channel (f112-150), and distant panes overlapped into an orange haze round the target.

**Cause (verified):** Overlap count times face alpha: most of the corridor's panes project into the frame at once (the panes' envelope fills the frame from about 2 m), so 5-10 faces stack on most pixels. Panes 0.5-1.4 m long at 45 deg survive the clear-corridor test only parallel to it, which makes the two masses. Beyond about 5 m a 1.2 cm outline is under a pixel, so far panes are only faces and fog. Verified across proofs 1-4 with one change at a time (alpha, count, size, depth dim).

**Fix:** Give each pane a lit outline (alpha 1) and a faint face (0.12); far fewer panes, in rings sized to the corridor at their depth; dim alpha with view depth (full to 5 m, 0.3 by 10 m). **Corrected 4 Dec 2026 after v04 render 1:** this fix first also kept 60 small scattered panes outside the rings; the render 1 critic still saw a dense field with no readable rings, and a split render (rings only / scattered only, f125 and f136) VERIFIED that the scattered panes made the density and hid the rings. Render 2 keeps the rings only (72 blades).

**Check that now catches it:** On the frames: the lit share and the std of the lit pixels' value in mid-tunnel (v03: 88-92 % lit, std 16-17); and a contact sheet every few frames through the tunnel looked at before the full render.

**Evidence:** productions/micaf_ident01/stages/blocking/B_v04/proof1-proof4 (sheet.png); render1/qc/critic_checks/split_sheet.png (the split test); proof5/sheet.png (rings only)
