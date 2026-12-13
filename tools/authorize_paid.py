#!/usr/bin/env python3
"""Record the Director's authorization for a paid-generation job.

    python3 tools/authorize_paid.py add --tool mcp__kling__image_to_video --quote "<exact words>" \
        --source "chat, 21 Nov 2026 10:02" [--hours 24] [--purpose "..."]
    python3 tools/authorize_paid.py list
    python3 tools/authorize_paid.py revoke ID

Run `add` ONLY with the Director's own words from their own message. Never
paraphrase, never infer approval. Even with an entry, the project hook still
asks the person to confirm every paid call (.claude/hooks/starframe_guard.py).
"""
import argparse
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
AUTH = ROOT / "authorizations" / "paid_generation.json"


def load():
    try:
        return json.loads(AUTH.read_text())
    except (OSError, ValueError):
        return {"authorizations": [], "history": []}


def save(d):
    AUTH.parent.mkdir(parents=True, exist_ok=True)
    AUTH.write_text(json.dumps(d, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("--tool", action="append", required=True, help="full MCP tool name (repeatable)")
    a.add_argument("--quote", required=True)
    a.add_argument("--source", required=True)
    a.add_argument("--hours", type=float, default=24.0)
    a.add_argument("--purpose", default="")
    sub.add_parser("list")
    r = sub.add_parser("revoke")
    r.add_argument("id")
    args = ap.parse_args()
    d = load()
    now = datetime.datetime.now()
    if args.cmd == "add":
        if not args.quote.strip():
            sys.exit("refused: the Director's exact words are required")
        e = {"id": now.strftime("%Y%m%d-%H%M%S"), "tools": args.tool, "quote": args.quote.strip(),
             "source": args.source, "purpose": args.purpose, "recorded": now.isoformat(timespec="seconds"),
             "expires": (now + datetime.timedelta(hours=args.hours)).isoformat(timespec="seconds")}
        d["authorizations"].append(e)
        d.setdefault("history", []).append({"added": e})
        save(d)
        print(json.dumps(e, indent=1))
    elif args.cmd == "list":
        for e in d["authorizations"]:
            live = datetime.datetime.fromisoformat(e["expires"]) > now
            print(f"{e['id']}  {'LIVE' if live else 'expired'}  {','.join(e['tools'])}  \"{e['quote']}\"")
    else:
        keep = [e for e in d["authorizations"] if e["id"] != args.id]
        if len(keep) == len(d["authorizations"]):
            sys.exit(f"no authorization {args.id}")
        d.setdefault("history", []).append({"revoked": args.id, "at": now.isoformat(timespec="seconds")})
        d["authorizations"] = keep
        save(d)
        print("revoked", args.id)


if __name__ == "__main__":
    main()
