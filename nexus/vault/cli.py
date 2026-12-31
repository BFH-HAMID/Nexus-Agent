"""``nexus vault`` — search or build citation-backed context from local docs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import build_vault


def add_parser(sub) -> None:
    p = sub.add_parser("vault", help="local BM25 knowledge vault over docs, skills and memory")
    s = p.add_subparsers(dest="action")
    q = s.add_parser("search", help="search with citations")
    q.add_argument("query", nargs="+")
    q.add_argument("--limit", type=int, default=6)
    q.add_argument("--prefix", default="")
    b = s.add_parser("bundle", help="build a grounded prompt context with citations")
    b.add_argument("query", nargs="+")
    b.add_argument("--limit", type=int, default=6)
    s.add_parser("stats", help="index summary")
    e = s.add_parser("export", help="export chunks as JSON")
    e.add_argument("output")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="search")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    vault = build_vault(ws)
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "search")

    if action == "stats":
        print(json.dumps(vault.stats(), indent=2) if as_json else
              f"{vault.stats()['documents']} docs, {vault.stats()['chunks']} chunks, "
              f"{vault.stats()['vocabulary']} terms")
        return 0
    if action == "export":
        vault.save(Path(args.output))
        print(f"exported {len(vault.chunks)} chunks to {args.output}")
        return 0
    query = " ".join(args.query)
    if action == "bundle":
        bundle = vault.answer_bundle(query, limit=args.limit)
        print(json.dumps(bundle, indent=2, ensure_ascii=False) if as_json else bundle["context"])
        return 0 if bundle["grounded"] else 1
    hits = vault.search(query, limit=args.limit, path_prefix=args.prefix)
    print(json.dumps([h.to_dict() for h in hits], indent=2, ensure_ascii=False) if as_json else
          "\n".join(f"{h.score:6.2f}  {h.chunk.citation()}  "
                    f"{h.chunk.heading or h.chunk.title}\n         {h.chunk.text[:140].replace(chr(10), ' ')}"
                    for h in hits) or "no matches")
    return 0 if hits else 1
