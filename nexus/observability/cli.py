"""``nexus spans`` — inspect recorded spans and anomaly hints."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import Tracer, find_anomalies, render_waterfall


def add_parser(sub) -> None:
    p = sub.add_parser("spans", help="span waterfall and run anomaly explorer")
    s = p.add_subparsers(dest="action")
    s.add_parser("list", help="list recorded traces")
    sh = s.add_parser("show", help="render a trace waterfall")
    sh.add_argument("trace_id")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="list")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "list")
    if action == "show":
        path = ws / ".nexus" / "traces" / f"{args.trace_id}.json"
        if not path.is_file():
            print(f"nexus trace: unknown trace {args.trace_id}")
            return 1
        trace_id, spans = Tracer.load(path)
        anomalies = find_anomalies(spans)
        if as_json:
            print(json.dumps({"trace_id": trace_id, "spans": [s.to_dict() for s in spans],
                              "anomalies": anomalies}, indent=2))
        else:
            print(render_waterfall(spans))
            for a in anomalies:
                print(f"  ! {a['kind']}: {a.get('name', a.get('span_id', ''))}")
        return 0
    rows = Tracer.traces(ws)
    print(json.dumps(rows, indent=2) if as_json else
          "\n".join(f"{r['trace_id']}  {r['spans']:>3} spans  {r['duration_ms']:>9.1f}ms  "
                    f"errors={r['errors']}" for r in rows) or "no traces recorded")
    return 0
