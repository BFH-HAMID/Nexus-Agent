"""``nexus timeline`` — list, add, branch and diff run checkpoints."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import Timeline


def add_parser(sub) -> None:
    p = sub.add_parser("timeline", help="durable run checkpoints, branches and diffs")
    s = p.add_subparsers(dest="action")
    s.add_parser("sessions", help="list saved sessions")
    s.add_parser("list", help="list checkpoints of a session")
    a = s.add_parser("add", help="append a checkpoint")
    a.add_argument("--label", default="")
    a.add_argument("--task", default="")
    a.add_argument("--role", default="")
    a.add_argument("--status", default="running")
    a.add_argument("--parent", default=None)
    a.add_argument("--message", action="append", default=[])
    a.add_argument("--file", action="append", default=[], help="path=sha256 or path=content")
    b = s.add_parser("branch", help="branch from an existing checkpoint")
    b.add_argument("checkpoint")
    b.add_argument("--label", default="branch")
    d = s.add_parser("diff", help="compare two checkpoints")
    d.add_argument("left")
    d.add_argument("right")
    p.add_argument("--session", default="default")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="list")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "list")
    if action == "sessions":
        rows = Timeline.sessions(ws)
        print(json.dumps(rows, indent=2) if as_json else
              "\n".join(f"{r['session']:<24} {r['checkpoints']:>3} checkpoints  {r['last_task'][:60]}"
                        for r in rows) or "no sessions")
        return 0
    tl = Timeline(ws, args.session)
    try:
        if action == "add":
            files: dict[str, str] = {}
            for item in args.file:
                if "=" in item:
                    k, v = item.split("=", 1)
                    files[k] = v
            msgs = [{"role": "user", "content": m} for m in args.message]
            cp = tl.add(label=args.label, task=args.task, role=args.role,
                        status=args.status, parent=args.parent,
                        messages=msgs, files=files)
            print(json.dumps(cp.to_dict(), indent=2) if as_json else f"checkpoint {cp.id}")
            return 0
        if action == "branch":
            cp = tl.branch(args.checkpoint, args.label)
            print(json.dumps(cp.to_dict(), indent=2) if as_json else f"branched to {cp.id}")
            return 0
        if action == "diff":
            rep = tl.diff(args.left, args.right)
            print(json.dumps(rep, indent=2, ensure_ascii=False) if as_json else
                  f"+{len(rep['messages_added'])}/-{len(rep['messages_removed'])} messages, "
                  f"+{len(rep['files_added'])}/~{len(rep['files_changed'])}/-{len(rep['files_removed'])} files")
            return 0
        rows = [c.to_dict() for c in tl.checkpoints()]
        print(json.dumps(rows, indent=2, ensure_ascii=False) if as_json else
              "\n".join(f"{c['id']}  {c['parent'] or '-':<10} {c['status']:<10} {c['label'] or c['task'][:50]}"
                        for c in rows) or "no checkpoints")
        return 0
    except KeyError as exc:
        print(f"nexus timeline: {exc}", file=str(__import__("sys").stderr))
        return 1
