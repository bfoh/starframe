#!/usr/bin/env python3
"""Start a production folder from productions/_TEMPLATE and initialise its gates.

    python3 tools/new_production.py NAME --title "STARBOY MOVIES ident v4"

Creates productions/NAME (refuses to overwrite), fills {TITLE}, runs
`gate.py init`, and prints the SF_GATES export that bl.py's render gate reads.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name")
    ap.add_argument("--title", required=True)
    a = ap.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", a.name):
        sys.exit("name: letters, digits, '_', '-', '.' only")
    dst = ROOT / "productions" / a.name
    if dst.exists():
        sys.exit(f"{dst} exists: refusing to overwrite a production")
    shutil.copytree(ROOT / "productions" / "_TEMPLATE", dst)
    for md in dst.rglob("*.md"):
        md.write_text(md.read_text().replace("{TITLE}", a.title))
    gate = ROOT / ".claude" / "skills" / "film-quality-production" / "scripts" / "gate.py"
    r = subprocess.run([sys.executable, str(gate), "init", str(dst), "--title", a.title], stdin=subprocess.DEVNULL,
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    print(f"created {dst}")
    print(f"export SF_GATES={dst / 'gates.json'}")


if __name__ == "__main__":
    main()
