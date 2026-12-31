"""``nexus guard`` and ``nexus sentinel`` — defensive checks (read-only)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .native import guard_status, run_guard, run_sentinel

GUARD_ACTIONS = ("status", "sha256", "manifest", "verify", "scan", "confine")


def add_parser(sub) -> None:
    p = sub.add_parser(
        "guard",
        help="defensive checks: sha256, integrity manifests, secret scan, path confinement",
    )
    p.add_argument("action", nargs="?", default="status", choices=GUARD_ACTIONS)
    p.add_argument("args", nargs="*", help="arguments for the chosen action (see --help of each)")
    p.add_argument("--engine", choices=["auto", "native", "python"], default="auto",
                   help="native = Nim binary, python = reference, auto = native if built")
    p.add_argument("--out", help="manifest: write the manifest to this file instead of stdout")
    p.add_argument("--json", action="store_true", help="status: print JSON")
    p.set_defaults(func=command_guard)

    s = sub.add_parser(
        "sentinel",
        help="read-only ransomware-style mass-change detector (native Rust binary)",
    )
    s_sub = s.add_subparsers(dest="action", required=True)
    snap = s_sub.add_parser("snapshot", help="record metadata + entropy of every file under DIR")
    snap.add_argument("dir")
    snap.add_argument("out", help="snapshot file to write (TSV)")
    diff = s_sub.add_parser("diff", help="compare two snapshots and print a verdict")
    diff.add_argument("old")
    diff.add_argument("new")
    diff.add_argument("--threshold", type=int, default=25,
                      help="count at which deletes / renames / encrypted writes raise an alarm")
    s_sub.add_parser("version", help="print the native sentinel version")
    s.set_defaults(func=command_sentinel)


def command_guard(args: argparse.Namespace) -> int:
    action = getattr(args, "action", "status")
    engine = getattr(args, "engine", "auto")
    if action == "status":
        status = guard_status()
        status["engine_default"] = status["guard_engine_default"]
        if getattr(args, "json", False):
            print(json.dumps(status, indent=2))
        else:
            print(f"guard engine (default): {status['engine_default']}")
            print(f"  nexus-guard native : {status['guard_native'] or 'not built (python reference in use)'}")
            print(f"  nexus-sentinel     : {status['sentinel_native'] or 'not built'}")
        return 0

    rest = list(getattr(args, "args", []) or [])
    if action == "manifest":
        if len(rest) != 1:
            print("usage: nexus guard manifest ROOT [--out FILE]", file=sys.stderr)
            return 2
        result, _used = run_guard("manifest", rest, engine)
    elif action == "verify":
        if len(rest) != 2:
            print("usage: nexus guard verify ROOT MANIFEST", file=sys.stderr)
            return 2
        result, _used = run_guard("verify", rest, engine)
    elif action == "scan":
        if len(rest) > 1:
            print("usage: nexus guard scan [ROOT]", file=sys.stderr)
            return 2
        result, _used = run_guard("scan", rest or ["."], engine)
    elif action == "confine":
        if len(rest) != 2:
            print("usage: nexus guard confine ROOT CANDIDATE", file=sys.stderr)
            return 2
        result, _used = run_guard("confine", rest, engine)
    else:  # sha256
        result, _used = run_guard("sha256", rest, engine)

    for line in result.errors:
        print(line, file=sys.stderr)
    out_path = getattr(args, "out", None)
    if out_path and action == "manifest" and result.rc == 0:
        Path(out_path).write_text(result.stdout, encoding="utf-8")
        print(f"wrote {len(result.lines)} entries to {out_path}")
    else:
        if result.lines:
            print("\n".join(result.lines))
    return result.rc


def command_sentinel(args: argparse.Namespace) -> int:
    if args.action == "snapshot":
        argv = ["snapshot", args.dir, args.out]
    elif args.action == "diff":
        argv = ["diff", args.old, args.new, "--threshold", str(args.threshold)]
    else:
        argv = ["version"]
    result = run_sentinel(argv)
    for line in result.errors:
        print(line, file=sys.stderr)
    if result.lines:
        print("\n".join(result.lines))
    return result.rc
