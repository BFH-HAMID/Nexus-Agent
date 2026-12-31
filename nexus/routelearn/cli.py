"""``nexus routelearn`` — review and promote manual role corrections."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import RouteLearner


def add_parser(sub) -> None:
    p = sub.add_parser("routelearn", help="learn router keywords from /role overrides")
    s = p.add_subparsers(dest="action")
    s.add_parser("stats", help="correction rate and top confusions")
    s.add_parser("proposals", help="show candidate keyword additions")
    s.add_parser("conflicts", help="keywords claimed by more than one role")
    pr = s.add_parser("promote", help="write unambiguous keywords to .nexus/roles.yaml")
    pr.add_argument("--dry-run", action="store_true")
    r = s.add_parser("record", help="record one manual override")
    r.add_argument("--task", required=True)
    r.add_argument("--predicted", required=True)
    r.add_argument("--actual", required=True)
    p.add_argument("--min-votes", type=int, default=2)
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="stats")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    learner = RouteLearner(ws, min_votes=args.min_votes)
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "stats")

    if action == "record":
        entry = learner.record(args.task, args.predicted, args.actual)
        print(json.dumps(entry.to_dict(), indent=2, ensure_ascii=False) if as_json
              else f"recorded {args.predicted} -> {args.actual}")
        return 0
    if action == "proposals":
        props = learner.proposed_keywords()
        print(json.dumps(props, indent=2) if as_json else
              "\n".join(f"{kw:<24} -> {', '.join(roles)}" for kw, roles in sorted(props.items()))
              or "no proposals yet")
        return 0
    if action == "conflicts":
        conflicts = learner.conflicts()
        print(json.dumps(conflicts, indent=2) if as_json else
              "\n".join(f"{c['keyword']}: {', '.join(c['roles'])}" for c in conflicts)
              or "no conflicts")
        return 0
    if action == "promote":
        rep = learner.promote(dry_run=args.dry_run)
        print(json.dumps(rep, indent=2) if as_json else
              f"{'would add' if args.dry_run else 'added'} "
              f"{sum(len(v) for v in rep['additions'].values())} keywords across "
              f"{len(rep['additions'])} roles, {len(rep['conflicts'])} conflicts skipped")
        return 0
    st = learner.stats().to_dict()
    print(json.dumps(st, indent=2) if as_json else
          f"overrides: {st['overrides']}  corrections: {st['corrections']}  "
          f"accuracy: {st['accuracy']:.0%}\n"
          + "\n".join(f"  {c['predicted']} -> {c['actual']} ({c['count']}x)"
                      for c in st["top_confusions"]))
    return 0
