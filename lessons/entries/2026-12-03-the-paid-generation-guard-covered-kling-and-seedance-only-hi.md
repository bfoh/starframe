---
title: The paid-generation guard covered Kling and Seedance only; Higgsfield could spend credits unasked
date: 2026-12-03
discipline: process
cause_status: verified
production: micaf_ident01
---
**Symptom:** Before the first Higgsfield audio job, starframe_guard.py's paid_tool() returned False for every Higgsfield MCP tool: a generate call would have run without a recorded authorisation or a per-call ask.

**Cause (verified):** The guard lists paid tools by MCP server name; the Higgsfield connector (added later, server id 39538e5f-...) was never added (VERIFIED: hook test returned pass for generate_audio before the fix, deny after).

**Fix:** Director, 3 Dec 2026: 'Yes, guard Higgsfield'. HIGGSFIELD_PAID regex added (generate_*, upscale_*, download_sound_effect, gpu rent/jobs, presets, ...); read-only calls pass.

**Check that now catches it:** echo '{"tool_name":"mcp__39538e5f-0ad9-4218-9a30-44b402718cb2__generate_audio","tool_input":{}}' | python3 .claude/hooks/starframe_guard.py  -> deny without an authorisation; balance/estimate_* -> no output. When any new paid connector is added, add it to the guard the same day.

**Evidence:** .claude/hooks/starframe_guard.py
