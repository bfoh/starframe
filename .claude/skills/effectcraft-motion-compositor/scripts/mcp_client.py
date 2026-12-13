#!/usr/bin/env python3
"""Minimal MCP stdio client for the installed EffectCraft CLI (STARFRAME).

Starts `effectcraft-cli mcp` (headless by default, confined to STARFRAME directories),
performs the MCP handshake and calls tools. Used when the `effectcraft-live` server is
not attached to the current Claude Code session, and for reproducible scripted tests.

    python3 mcp_client.py list --out tools.json
    python3 mcp_client.py call TOOL '{"arg": 1}' [TOOL2 JSON2 ...] [--project F.ecproj]
    python3 mcp_client.py steps STEPS.json            # [{"tool":..., "args":{...}}, ...] in one session

Confinement (EffectCraft's own flags): reads under --read-root/--write-root, writes under
--write-root. Defaults: read STARFRAME, write STARFRAME/sandbox + productions. Bridge mode
(--bridge 9877) talks to the running app and can drive its UI; STARFRAME uses headless.
"""
import argparse, json, os, pathlib, subprocess, sys, time

ROOT = next(q for q in pathlib.Path(__file__).resolve().parents if (q / "lib" / "starframe").is_dir())
CLI = os.environ.get("EFFECTCRAFT_CLI", str(pathlib.Path.home() / "EffectCraftCLI/effectcraft-cli"))


class Mcp:
    def __init__(self, bridge=None, read_roots=None, write_roots=None, extra=None, log=None):
        cmd = [CLI, "mcp"]
        if bridge:
            cmd += ["--bridge", str(bridge)]
        for r in (read_roots if read_roots is not None else [str(ROOT)]):
            cmd += ["--automation-read-root", r]
        for w in (write_roots if write_roots is not None else [str(ROOT / "sandbox"), str(ROOT / "productions")]):
            cmd += ["--automation-write-root", w]
        cmd += list(extra or [])
        self.cmd = cmd
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, bufsize=1, cwd=str(ROOT))
        self.n = 0
        self.log = log
        self.init = self.request("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                               "clientInfo": {"name": "starframe-mcp-client", "version": "1"}})
        self.notify("notifications/initialized", {})

    def _send(self, msg):
        line = json.dumps(msg)
        if self.log:
            self.log.write(">> " + line[:4000] + "\n")
        self.p.stdin.write(line + "\n")
        self.p.stdin.flush()

    def notify(self, method, params):
        self._send({"jsonrpc": "2.0", "method": method, "params": params})

    def request(self, method, params, timeout=600):
        self.n += 1
        rid = self.n
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
        t0 = time.time()
        while True:
            line = self.p.stdout.readline()
            if not line:
                err = self.p.stderr.read()
                raise RuntimeError(f"server closed: {err[-2000:]}")
            if self.log:
                self.log.write("<< " + line[:4000] + ("" if line.endswith("\n") else "\n"))
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            if msg.get("id") == rid:
                if "error" in msg:
                    return {"error": msg["error"]}
                return msg.get("result")
            if time.time() - t0 > timeout:
                raise TimeoutError(method)

    def call(self, name, args):
        return self.request("tools/call", {"name": name, "arguments": args})

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=10)
        except Exception:
            self.p.kill()


def text_of(res):
    """Concatenate the text content of a tools/call result."""
    if not isinstance(res, dict):
        return str(res)
    if "error" in res:
        return "ERROR " + json.dumps(res["error"])
    out = []
    for c in res.get("content", []):
        if c.get("type") == "text":
            out.append(c["text"])
        else:
            out.append(f"<{c.get('type')} {len(json.dumps(c))} bytes>")
    return ("ISERROR " if res.get("isError") else "") + "\n".join(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["list", "call", "steps"])
    ap.add_argument("rest", nargs="*")
    ap.add_argument("--out")
    ap.add_argument("--bridge")
    ap.add_argument("--log")
    ap.add_argument("--extra", default="", help="extra server args, space separated (e.g. '--project F.ecproj')")
    a = ap.parse_args()
    log = open(a.log, "w") if a.log else None
    m = Mcp(bridge=a.bridge, extra=a.extra.split() if a.extra else None, log=log)
    try:
        if a.mode == "list":
            res = m.request("tools/list", {})
            out = {"server": m.init, "cmd": m.cmd, "tools": res.get("tools", [])}
            try:
                out["resources"] = m.request("resources/list", {})
            except Exception as e:
                out["resources"] = str(e)
            try:
                out["prompts"] = m.request("prompts/list", {})
            except Exception as e:
                out["prompts"] = str(e)
            s = json.dumps(out, indent=1)
            if a.out:
                pathlib.Path(a.out).write_text(s)
            print(json.dumps(m.init)[:600])
            print(len(out["tools"]), "tools:", ", ".join(t["name"] for t in out["tools"]))
        elif a.mode == "call":
            r = a.rest
            for i in range(0, len(r), 2):
                res = m.call(r[i], json.loads(r[i + 1]) if i + 1 < len(r) else {})
                print(f"== {r[i]}\n{text_of(res)[:20000]}")
        else:
            steps = json.load(open(a.rest[0]))
            results = []
            for s in steps:
                t0 = time.time()
                res = m.call(s["tool"], s.get("args", {}))
                txt = text_of(res)
                results.append({"tool": s["tool"], "args": s.get("args", {}), "seconds": round(time.time() - t0, 3),
                                "ok": not (txt.startswith("ERROR") or txt.startswith("ISERROR")), "result": txt})
                print(f"== {s['tool']} ({results[-1]['seconds']} s) {'OK' if results[-1]['ok'] else 'FAIL'}\n{txt[:3000]}")
            if a.out:
                pathlib.Path(a.out).write_text(json.dumps(results, indent=1))
    finally:
        m.close()
        if log:
            log.close()
