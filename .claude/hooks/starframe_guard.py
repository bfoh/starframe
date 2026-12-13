#!/usr/bin/env python3
"""STARFRAME PreToolUse guard (project hook; reads the hook JSON on stdin).

Rules (each one is a Director constraint, not a preference):
1. Paid generation (Kling generation/upload tools, Seedance create, Higgsfield generate/upscale/...): DENIED
   unless authorizations/paid_generation.json holds an unexpired entry for
   that tool with the Director's verbatim quote; even then the call is ASKED
   so the person confirms each job live. Read-only tools (who_am_i,
   credits, task queries, listings) pass.
2. Blender command-line renders (-a / -f / --render-anim / --render-frame)
   bypass lib/starframe/bl.py's resolution gate: ASK.
3. Killing / stopping Blender (pkill/killall blender): DENY (a client render
   may be running). Any `kill` of a PID: ASK.
4. Writes into the client projects (~/Desktop/starboy, ~/Desktop/homemade):
   Write/Edit DENIED; Bash commands that look like they modify files there: ASK.
Anything else: no output (normal permission flow).

Test:  echo '{"tool_name":"mcp__kling__text_to_video","tool_input":{}}' | python3 .claude/hooks/starframe_guard.py
"""
import datetime
import json
import os
import pathlib
import re
import shlex
import sys

ROOT = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR") or pathlib.Path(__file__).resolve().parents[2])
AUTH = ROOT / "authorizations" / "paid_generation.json"
HOME = os.path.expanduser("~")
CLIENT_DIRS = [os.path.join(HOME, "Desktop", "starboy"), os.path.join(HOME, "Desktop", "homemade")]

KLING_READONLY = {"who_am_i", "query_membership_and_credits", "query_tasks", "element_list", "element_get",
                  "motion_library_list", "feedback", "logout"}
SEEDANCE_PAID = {"seedance_create_video"}
# Higgsfield MCP (connector id below; Director, 3 Dec 2026: "Yes, guard Higgsfield"). Every tool that can spend
# credits or a paid allowance. Read-only calls (balance, models_explore, estimate_*_cost, search_sound_effects,
# get_*/list_*/show_*, jobs_wait) pass. If the connector is re-added under a new id, update HIGGSFIELD.
HIGGSFIELD = "mcp__39538e5f-0ad9-4218-9a30-44b402718cb2__"
HIGGSFIELD_PAID = re.compile(r"^(generate_|upscale_|outpaint_|reframe$|remove_background$|voice_change$|separate_stems$|"
                             r"execute_preset$|motion_control$|build_ai_influencer$|ai_influencer_generate$|"
                             r"ads_studio_generate$|scene_builder_3d_generate_|gpu_generate$|gpu_rent$|gpu_job_start$|"
                             r"gpu_rental_generate$|editing_room_render_timeline$|export_editing_room$|"
                             r"download_sound_effect$|create_voice|video_analysis_create$|soul_train_wizard$)")


def decide(decision, reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                             "permissionDecisionReason": reason}}))
    sys.exit(0)


def paid_tool(name):
    if name.startswith("mcp__kling__"):
        return name.split("__", 2)[2] not in KLING_READONLY
    if name.startswith("mcp__byteplus-seedance__"):
        return name.split("__", 2)[2] in SEEDANCE_PAID
    if name.startswith(HIGGSFIELD):
        return bool(HIGGSFIELD_PAID.match(name[len(HIGGSFIELD):]))
    return False


def authorization_for(name):
    try:
        entries = json.loads(AUTH.read_text()).get("authorizations", [])
    except (OSError, ValueError):
        return None
    now = datetime.datetime.now()
    for e in entries:
        try:
            exp = datetime.datetime.fromisoformat(e["expires"])
        except (KeyError, ValueError):
            continue
        tools = e.get("tools", [])
        if exp > now and str(e.get("quote", "")).strip() and (name in tools or "*" in tools):
            return e
    return None


def segments(cmd):
    for seg in re.split(r"&&|\|\||;|\||\n", cmd):
        try:
            toks = shlex.split(seg)
        except ValueError:
            toks = seg.split()
        while toks and (toks[0] in ("nice", "nohup", "time", "env", "exec", "caffeinate") or "=" in toks[0]
                        or re.fullmatch(r"-n|-?\d+|-[a-z]", toks[0])):
            toks = toks[1:]
        if toks:
            yield toks


def is_blender(tok):
    b = os.path.basename(tok).lower()
    return b.startswith("blender")


def check_bash(cmd):
    for toks in segments(cmd):
        head = os.path.basename(toks[0])
        if is_blender(toks[0]):
            pre = toks[:toks.index("--")] if "--" in toks else toks
            if any(t in ("-a", "--render-anim", "-f", "--render-frame") for t in pre):
                decide("ask", "Blender command-line render (-a/-f) bypasses STARFRAME's resolution gate "
                              "(bl.guard_resolution). Render through lib/starframe/bl.render_frames instead, or "
                              "confirm this render's resolution and length are approved.")
        if head in ("pkill", "killall") and any("blender" in t.lower() for t in toks[1:]):
            decide("deny", "Killing Blender by name is blocked in STARFRAME: a client render (HOME MADE / STARBOY) "
                           "may be running. Stop your own job by its task id or exact PID instead.")
        if head == "kill":
            decide("ask", "kill/stop of a process: confirm the PID is a STARFRAME job, not the client's Blender "
                          "render.")
    lowered = cmd.replace("~", HOME)
    if any(d in lowered for d in CLIENT_DIRS):
        if re.search(r"(^|[\s;&|(])(rm|mv|touch|mkdir|rmdir|chmod|chown|ln|truncate|tee|install)\s|sed\s+-i|"
                     r"perl\s+-[a-z]*i|>\s*['\"]?(~|/Users)\S*Desktop/(starboy|homemade)|"
                     r"\bcp\s.*Desktop/(starboy|homemade)\S*\s*$|rsync\s", lowered):
            decide("ask", "This command appears to modify a client project (~/Desktop/starboy or "
                          "~/Desktop/homemade). STARFRAME reads client projects in place and never changes them.")


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return
    name = data.get("tool_name", "")
    ti = data.get("tool_input", {}) or {}
    if paid_tool(name):
        auth = authorization_for(name)
        if not auth:
            decide("deny", f"{name} costs money (paid generation). The Director has not authorized it: no unexpired "
                           f"entry in {AUTH.relative_to(ROOT)}. Ask the Director; record their exact words with "
                           f"`python3 tools/authorize_paid.py add --tool {name} --quote \"...\" --source \"...\"`.")
        decide("ask", f"Paid generation authorized by the Director: \"{auth['quote']}\" ({auth.get('source', '')}, "
                      f"expires {auth['expires']}). Confirm this specific job.")
    if name == "Bash":
        check_bash(ti.get("command", ""))
    if name in ("Write", "Edit", "NotebookEdit", "MultiEdit"):
        p = os.path.realpath(os.path.expanduser(ti.get("file_path") or ti.get("notebook_path") or ""))
        if any(p == d or p.startswith(d + os.sep) for d in CLIENT_DIRS):
            decide("deny", f"{p} is inside a client project. STARFRAME never modifies client projects; write "
                           f"to the STARFRAME production folder instead.")


if __name__ == "__main__":
    main()
