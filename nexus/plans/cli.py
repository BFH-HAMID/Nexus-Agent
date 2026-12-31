"""``nexus plan`` — draft, tick and approve structured plans."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import Plan, draft_plan, parse_plan, render_checklist, render_prompt


def add_parser(sub) -> None:
    p = sub.add_parser("plan", help="structured plan approval checklist")
    s = p.add_subparsers(dest="action")
    d = s.add_parser("draft", help="create a default checklist for a task")
    d.add_argument("task", nargs="+")
    d.add_argument("--role", default="general")
    im = s.add_parser("import", help="parse a markdown plan from a file")
    im.add_argument("file")
    im.add_argument("--task", default="")
    a = s.add_parser("tick", help="mark a step done (or undo with --undo)")
    a.add_argument("index", type=int)
    a.add_argument("--undo", action="store_true")
    s.add_parser("show", help="render the current checklist")
    ap = s.add_parser("approve", help="validate and approve the checklist")
    ap.add_argument("--note", default="")
    s.add_parser("brief", help="print the apply brief for the next run")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="show")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "show")
    plan = Plan.load(ws)
    try:
        if action == "draft":
            plan = draft_plan(" ".join(args.task), role=args.role)
            plan.save(ws)
        elif action == "import":
            text = Path(args.file).read_text(encoding="utf-8")
            plan = parse_plan(text, task=args.task)
            if not plan.items:
                print("no checklist steps found", file=__import__("sys").stderr)
                return 1
            plan.save(ws)
        elif action == "tick":
            plan.tick(args.index, not args.undo)
            plan.save(ws)
        elif action == "approve":
            if plan.approved:
                print("already approved")
                return 0
            plan.approved = True
            plan.approval_note = args.note
            plan.save(ws)
        if as_json:
            print(json.dumps(plan.to_dict(), indent=2, ensure_ascii=False))
        elif action == "brief":
            print(plan.apply_brief())
        else:
            print(render_checklist(plan))
            if action == "approve":
                print(render_prompt(plan))
        return 0
    except KeyError as exc:
        print(f"nexus plan: {exc}", file=__import__("sys").stderr)
        return 1
