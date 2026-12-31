"""``nexus mcp`` — inspect configured MCP servers and discover their tools."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import MCPClient, load_config


def add_parser(sub) -> None:
    p = sub.add_parser("mcp", help="Model Context Protocol tool bridge (opt-in)")
    s = p.add_subparsers(dest="action")
    s.add_parser("list", help="list servers from .nexus/mcp.yaml")
    d = s.add_parser("tools", help="discover tools from a configured server")
    d.add_argument("server", nargs="?")
    s.add_parser("init", help="print a starter .nexus/mcp.yaml")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="list")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "list")
    cfg = load_config(ws)
    if action == "init":
        starter = """# .nexus/mcp.yaml — opt-in MCP stdio servers
# Each entry runs a local command speaking JSON-RPC 2.0 on stdin/stdout.
servers:
  filesystem:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-filesystem", "."]
    risk: read
    enabled: false
"""
        target = ws / ".nexus" / "mcp.yaml"
        if target.exists():
            print(f"{target} already exists")
            return 1
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(starter, encoding="utf-8")
        print(f"wrote {target}")
        return 0
    if action == "tools":
        rows = []
        errors = []
        for spec in cfg.servers:
            if args.server and spec.name != args.server:
                continue
            if not spec.enabled:
                continue
            client = MCPClient(spec)
            try:
                rows.extend([t.to_dict() for t in client.tools()])
            except (OSError, RuntimeError, TimeoutError) as exc:
                errors.append(f"{spec.name}: {exc}")
            finally:
                client.close()
        if as_json:
            print(json.dumps({"tools": rows, "errors": errors}, indent=2))
        else:
            for t in rows:
                print(f"{t['risk']:<6} {t['name']:<40} {t['description'][:70]}")
            for e in errors:
                print(f"warning: {e}")
        return 0 if rows else 1
    print(json.dumps(cfg.to_dict(), indent=2) if as_json else
          "\n".join(f"{s.name:<24} {s.command or '(no command)':<20} "
                    f"risk={s.risk_override or 'auto':<6} enabled={s.enabled}"
                    for s in cfg.servers) or "no MCP servers configured")
    return 0
