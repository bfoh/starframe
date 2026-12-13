---
title: Concurrent Blender jobs grow macOS swap, which eats the same disk and trips the render guard
date: 2026-11-22
discipline: process
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** free disk fell from 5.3 GB to 2.3 GB in 30 min with no large files written; probes stopped with SF_STOP free disk < 3 GB

**Cause (verified):** macOS swap lives on the VM volume of the same APFS container; 4 probes run alongside a 1280x720 volumetric render added swapfiles 9-13 (1 GB each, 14:21-14:57); VM volume 15.0 GB

**Fix:** run one Blender job at a time on this machine; check sysctl vm.swapusage and diskutil apfs list before a batch; never lower the 3 GB guard

**Check that now catches it:** swapfile timestamps in /System/Volumes/VM match the concurrent probe runs; diskutil shows VM 15.0 GB

**Evidence:** H03 session 22 Nov 2026
