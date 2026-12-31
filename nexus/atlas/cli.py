"""``nexus atlas`` — explore the codebase graph."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import build_atlas


def add_parser(sub) -> None:
    p = sub.add_parser("atlas", help="AST symbol graph, imports and impact analysis")
    s = p.add_subparsers(dest="action")
    s.add_parser("stats", help="graph summary and complexity hotspots")
    f = s.add_parser("find", help="find symbols by name")
    f.add_argument("query")
    f.add_argument("--limit", type=int, default=30)
    imp = s.add_parser("impact", help="who depends on a file or symbol")
    imp.add_argument("target")
    imp.add_argument("--depth", type=int, default=4)
    s.add_parser("dead", help="candidate unused private functions")
    s.add_parser("deps", help="external packages imported by the code")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="stats")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    atlas = build_atlas(ws)
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "stats")

    if action == "find":
        rows = atlas.find(args.query, limit=args.limit)
        print(json.dumps(rows, indent=2) if as_json else
              "\n".join(f"{r['file']}:{r['line']}  {r['kind']:<10} {r['qualname']}"
                        for r in rows) or "no symbols found")
    elif action == "impact":
        rep = atlas.impact(args.target, max_depth=args.depth)
        print(json.dumps(rep, indent=2) if as_json else
              f"{rep['target']}  risk={rep['risk']}  direct={len(rep['direct'])}  "
              f"transitive={len(rep['transitive'])}\n"
              + "\n".join(f"  {d['from']} -> {d['to']} (depth {d['depth']})" for d in rep["chain"][:40]))
    elif action == "dead":
        rows = atlas.dead_code()
        print(json.dumps(rows, indent=2) if as_json else
              "\n".join(f"{r['file']}:{r['line']}  {r['qualname']}" for r in rows)
              or "no unused private functions found")
    elif action == "deps":
        deps = atlas.metrics()["external_imports"]
        print(json.dumps(deps, indent=2) if as_json else "\n".join(deps))
    else:
        m = atlas.metrics()
        if as_json:
            print(json.dumps({**m, "hotspots": atlas.hotspots()}, indent=2))
        else:
            print(f"{m['files']} files, {m['lines']} lines, {m['symbols']} symbols, {m['edges']} edges")
            for kind, count in sorted(m["by_kind"].items()):
                print(f"  {kind:<12} {count}")
            print("hotspots:")
            for h in atlas.hotspots(limit=10):
                print(f"  complexity {h['complexity']:>3}  {h['file']}:{h['line']}  {h['qualname']}")
    return 0
