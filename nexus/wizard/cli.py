"""``nexus setup`` and ``nexus guide`` — friendly onboarding and discovery."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import Guide, SetupWizard


def add_setup_parser(sub) -> None:
    p = sub.add_parser("setup", help="interactive-style guided setup (Bangla / English)")
    p.add_argument("--provider", default="gemini")
    p.add_argument("--role", default="general")
    p.add_argument("--lang", choices=["en", "bn"], default=None)
    p.add_argument("--demo", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("-C", "--workspace", default=".")
    p.set_defaults(func=setup_command)


def add_guide_parser(sub) -> None:
    p = sub.add_parser("guide", help="plain-language goal -> commands and roles (Bangla / English)")
    p.add_argument("question", nargs="*")
    p.add_argument("--lang", choices=["en", "bn"], default=None)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=guide_command)


def setup_command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    wiz = SetupWizard(ws, args.lang)
    if args.json:
        print(json.dumps({"steps": wiz.steps(), "wizard": "nexus setup --provider ... --role ..."},
                         indent=2, ensure_ascii=False))
        return 0
    print(wiz.render())
    return 0


def guide_command(args: argparse.Namespace) -> int:
    guide = Guide(args.lang)
    question = " ".join(args.question)
    if args.json:
        print(json.dumps(guide.answer(question), indent=2, ensure_ascii=False))
    else:
        print(guide.render(question))
    return 0
