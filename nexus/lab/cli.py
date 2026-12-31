"""``nexus lab`` — property checks and mutation inspection."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import Lab


def add_parser(sub) -> None:
    p = sub.add_parser("lab", help="property/fuzz checks and mutation analysis")
    s = p.add_subparsers(dest="action")
    pr = s.add_parser("property", help="run edge-case property checks on a callable")
    pr.add_argument("target", help="module:function, e.g. nexus.budget:human_usd")
    pr.add_argument("--profile", choices=["text", "int", "list", "dict", "mixed"], default="mixed")
    pr.add_argument("--cases", type=int, default=24)
    mu = s.add_parser("mutations", help="list candidate source mutations")
    mu.add_argument("file")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="property")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "property")
    lab = Lab(ws)
    try:
        if action == "mutations":
            path = Path(args.file)
            muts = [m.to_dict() for m in Lab.mutations(path.read_text(encoding="utf-8"), str(path))]
            print(json.dumps(muts, indent=2) if as_json else
                  "\n".join(f"{m['id']:<20} {m['description']}" for m in muts) or "no mutations found")
            return 0
        res = lab.properties(args.target, profile=args.profile, cases=args.cases)
        print(json.dumps(res.to_dict(), indent=2, ensure_ascii=False) if as_json else
              f"{res.target} [{res.profile}]  {res.passed}/{res.cases} passed  "
              f"{res.duration:.3f}s\n"
              + "\n".join(f"  FAIL {f['check']} on {f['args']}: {f['error']}" for f in res.failures))
        return 0 if res.ok else 1
    except (OSError, ValueError, ImportError, AttributeError) as exc:
        print(f"nexus lab: {exc}", file=sys.stderr)
        return 2
