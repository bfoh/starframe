---
title: AI 'blind' reviewers in this project are not blind: they inherit context naming the word
date: 2026-11-22
discipline: process
cause_status: verified
production: tipsy_proof02
---
**Symptom:** A zero-context-critic shown neutral chunked frames (no word in paths or prompt) reported that it had already seen project context naming the pilot title, so its whole-word timing could not be used.

**Cause (verified):** Subagents load the project's CLAUDE.md and memory index, which name OFFICIAL TIPSY TV; the agent said so itself.

**Fix:** Use AI chunked viewers only for letter-level evidence (misreads such as TIF, I as 1); Gate D timing needs human viewers with a neutral video (review/blind_kit/PROTOCOL.md).

**Check that now catches it:** Ask every 'blind' AI reviewer to declare any prior knowledge first; treat any yes as contamination.

**Evidence:** productions/tipsy_proof02/review/critics/v5_clay_blind_viewer.md
