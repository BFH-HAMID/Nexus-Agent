"""``nexus policy`` — validate, inspect and dry-run policy bundles."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import Decision, PolicyBundle, load_bundle, load_engine


def add_parser(sub) -> None:
    p = sub.add_parser("policy", help="policy-as-code for tool calls, egress and prompt safety")
    s = p.add_subparsers(dest="action")
    s.add_parser("list", help="list loaded rules and bundles")
    s.add_parser("validate", help="check all bundles for syntax errors")
    chk = s.add_parser("check", help="evaluate one request against the loaded bundles")
    chk.add_argument("--tool", default="shell")
    chk.add_argument("--args", default="{}", help="JSON object of tool arguments")
    chk.add_argument("--role", default="")
    chk.add_argument("--risk", default="")
    chk.add_argument("--host", default="")
    chk.add_argument("--path", default="")
    chk.add_argument("--text", default="")
    sim = s.add_parser("simulate", help="evaluate a JSON list of requests from a file")
    sim.add_argument("file")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="list")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "list")
    try:
        engine = load_engine(ws)
        if action == "validate":
            problems: list[str] = []
            for bundle in engine.bundles:
                for rule in bundle.rules:
                    if rule.effect not in {"allow", "ask", "deny", "log"}:
                        problems.append(f"{bundle.name}/{rule.id}: unknown effect {rule.effect}")
                    if not rule.when:
                        problems.append(f"{bundle.name}/{rule.id}: empty when clause")
            if as_json:
                print(json.dumps({"ok": not problems, "problems": problems, **engine.stats()}, indent=2))
            else:
                print("ok" if not problems else "\n".join(problems))
            return 0 if not problems else 1
        if action == "check":
            try:
                parsed = json.loads(args.args or "{}")
                if not isinstance(parsed, dict):
                    raise ValueError("args must be a JSON object")
            except ValueError as exc:
                print(f"nexus policy: {exc}", file=sys.stderr)
                return 2
            req = {"tool": args.tool, "args": parsed, "role": args.role, "risk": args.risk,
                   "host": args.host, "path": args.path, "text": args.text}
            d = engine.evaluate(req)
            print(json.dumps(d.to_dict(), indent=2) if as_json else
                  f"{d.effect.upper():<5} [{d.rule_id}] {d.reason}")
            return 0 if d.allowed else 1
        if action == "simulate":
            data = json.loads(Path(args.file).read_text(encoding="utf-8"))
            if not isinstance(data, list):
                print("nexus policy: simulate expects a JSON array of requests", file=sys.stderr)
                return 2
            out = engine.simulate(data)
            print(json.dumps(out, indent=2, ensure_ascii=False) if as_json else
                  "\n".join(f"{i:>3}  {r['decision']['effect']:<5} [{r['decision']['rule_id']}]  "
                            f"{r['request'].get('tool', '?')}" for i, r in enumerate(out)))
            return 0
        if as_json:
            print(json.dumps({**engine.stats(), "rules": [r.to_dict() for r in engine.rules]}, indent=2))
        else:
            print(f"{engine.stats()['bundles']} bundles, {engine.stats()['rules']} active rules")
            for rule in engine.rules:
                print(f"  {rule.effect:<5} {rule.id:<38} {rule.reason}")
        return 0
    except (OSError, ValueError) as exc:
        print(f"nexus policy: {exc}", file=sys.stderr)
        return 2
