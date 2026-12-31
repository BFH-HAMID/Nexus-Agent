"""``nexus swarm`` — validate and dry-run multi-agent task DAGs."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import Swarm, parse_swarm_yaml


def add_parser(sub) -> None:
    p = sub.add_parser("swarm", help="parallel specialist DAG with quorum consensus")
    s = p.add_subparsers(dest="action")
    v = s.add_parser("validate", help="check a swarm YAML for cycles and bad deps")
    v.add_argument("file")
    d = s.add_parser("dry-run", help="execute offline with scripted outputs")
    d.add_argument("file")
    s.add_parser("example", help="print a starter swarm definition")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="example")


EXAMPLE = """# .nexus/swarm.yaml — parallel specialist DAG
goal: "Ship a safe auth fix"
tasks:
  - id: threats
    role: threat-modeler
    prompt: "List threats in the login flow"
  - id: audit
    role: security-audit
    prompt: "Audit the login implementation"
  - id: tests
    role: qa-engineer
    prompt: "List regression tests to add"
  - id: verdict
    role: security-architect
    depends_on: [threats, audit, tests]
    prompt: "Merge findings into a ranked apply plan"
    quorum: 2
"""


def command(args: argparse.Namespace) -> int:
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "example")
    if action == "example":
        print(EXAMPLE)
        return 0
    try:
        goal, tasks = parse_swarm_yaml(Path(args.file).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"nexus swarm: {exc}", file=sys.stderr)
        return 2
    problems = Swarm.validate(tasks)
    if action == "validate":
        print(json.dumps({"ok": not problems, "goal": goal, "tasks": len(tasks),
                          "errors": problems}, indent=2) if as_json else
              "ok" if not problems else "\n".join(problems))
        return 0 if not problems else 1
    result = Swarm(max_workers=args.workers).run(
        goal, tasks,
        lambda task, upstream, vote: (
            f"[{task.role}] {task.prompt[:80]} "
            f"(deps: {', '.join(sorted(upstream)) or 'none'}, vote {vote + 1})"
        ),
    )
    print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False) if as_json else result.render())
    return 0 if result.ok else 1
