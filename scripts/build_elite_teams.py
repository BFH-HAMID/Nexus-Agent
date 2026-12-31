#!/usr/bin/env python3
"""Append 60 v0.4.0 advanced teams to ``docs/teams.md``.

The 1500 roles of ``roles.d/nexus-elite.yaml`` are grouped into:
* 25 domain teams (one per advanced domain, 60 roles each);
* 12 discipline guilds (one per engineering discipline);
* 5 posture councils (one per operating posture, 300 roles each);
* 18 cross-domain mission squads.

Run ``python3 scripts/build_teams.py --write --yaml`` afterwards to refresh the
member counts and ``teams.yaml``, and ``--check`` to validate everything.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import build_elite_roles as er
import build_teams as bt

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "teams.md"
BEGIN = "<!-- v0.4.0 ADVANCED TEAMS BEGIN -->"
END = "<!-- v0.4.0 ADVANCED TEAMS END -->"

EMOJI = ["☁️", "🧩", "🛠️", "📈", "🛡️", "🔥", "🔐", "🪪", "🏗️", "📊",
         "🤖", "🧠", "🛡️", "🎨", "⚙️", "🗄️", "🔌", "🧪", "⚡", "🧭",
         "🚀", "📡", "💰", "🇧🇩", "🌐"]

MISSION_SQUADS: list[tuple[str, str, list[str], list[str]]] = [
    ("Zero-Trust Transformation", "🛡️", ["identity", "security-engineering", "cryptography", "appsec"],
     ["Design → Harden → Verify"]),
    ("Cloud Cost Optimisation", "💸", ["cloud-native", "platform-engineering", "observability", "finance-ops"],
     ["Measure → Optimise → Govern"]),
    ("Resilience & Chaos", "🌪️", ["reliability", "distributed-systems", "observability", "release-engineering"],
     ["Hypothesise → Inject → Learn"]),
    ("AI Safety & Red Team", "🤖", ["agent-safety", "llm-engineering", "appsec", "security-engineering"],
     ["Threat Model → Probe → Harden"]),
    ("Bangla Product Launch", "🇧🇩", ["bengali-ai", "frontend-architecture", "developer-experience", "finance-ops"],
     ["Localise → Build → Validate"]),
    ("Data Platform Modernisation", "🏛️", ["data-engineering", "analytics", "database-engineering", "cloud-native"],
     ["Audit → Migrate → Verify"]),
    ("High-Scale API Guild", "🔌", ["api-design", "backend-architecture", "performance", "reliability"],
     ["Contract → Scale → Observe"]),
    ("MLOps Factory", "⚙️", ["ml-systems", "llm-engineering", "platform-engineering", "observability"],
     ["Train → Serve → Monitor"]),
    ("Compliance Evidence Squad", "📋", ["auditor", "security-engineering", "identity", "release-engineering"],
     ["Map → Collect → Attest"]),
    ("Edge Fleet Operations", "📡", ["edge-iot", "reliability", "cryptography", "observability"],
     ["Provision → Rotate → Recover"]),
    ("Frontend Performance Squad", "🎨", ["frontend-architecture", "performance", "testing-architecture", "developer-experience"],
     ["Profile → Fix → Guard"]),
    ("Database Rescue Team", "🗄️", ["database-engineering", "performance", "reliability", "distributed-systems"],
     ["Diagnose → Stabilise → Refactor"]),
    ("Supply-Chain Security", "🔗", ["security-engineering", "release-engineering", "cryptography", "cloud-native"],
     ["Inventory → Sign → Enforce"]),
    ("Security Incident Response", "🚨", ["appsec", "reliability", "identity", "observability"],
     ["Triage → Contain → Postmortem"]),
    ("Developer Velocity Squad", "🚀", ["platform-engineering", "developer-experience", "testing-architecture", "automator"],
     ["Measure → Remove Toil → Accelerate"]),
    ("FinTech Ledger Assurance", "💰", ["finance-ops", "database-engineering", "auditor", "cryptography"],
     ["Reconcile → Sign → Audit"]),
    ("Bangla Speech & NLP Lab", "🗣️", ["bengali-ai", "llm-engineering", "ml-systems", "testing-architecture"],
     ["Corpus → Train → Evaluate"]),
    ("Next-Gen Release Train", "🚂", ["release-engineering", "cloud-native", "testing-architecture", "observability"],
     ["Canary → Observe → Promote"]),
]


def _write_team(out: list[str], number: int, title: str, emoji: str,
                stages: list[tuple[str, list[str]]], handoff: str = "") -> None:
    unique = list(dict.fromkeys(r for _s, roles in stages for r in roles))
    out.append(f"## {emoji} TEAM {number}: {title}")
    out.append("**মোট Member: ০** — যাচাইকৃত · ০ ধাপ · ০ assignment")
    out.append("")
    out.append("```")
    out.append("Workflow: " + " → ".join(s for s, _ in stages))
    if handoff:
        out.append(handoff)
    out.append("```")
    out.append("")
    out.append("| ধাপ | Role(s) | ফাইল |")
    out.append("|---|---|---|")
    for stage, roles in stages:
        out.append(f"| **{stage}** | {', '.join(roles)} | nexus-elite |")
    out.append("")
    out.append("---")
    out.append("")
    assert unique  # keeps the renderer honest


def render_block(start_number: int = 49) -> str:
    out: list[str] = [BEGIN, ""]
    n = start_number

    # 25 domain teams: 5 posture stages x 12 aspect roles
    for dkey, dtitle, _cat, _agent, _concepts, _tools, _metrics in er.DOMAINS:
        stages: list[tuple[str, list[str]]] = []
        for pkey, ptitle, _posture in er.POSTURES:
            roles = [f"{dkey}-{akey}-{pkey}" for akey, _atitle, _practices in er.ASPECTS]
            stages.append((ptitle, roles))
        _write_team(out, n, f"{dtitle} Advanced Team", EMOJI[n - 49], stages,
                    "🔁 Handoff → Team 30 (Agent Orchestration)")
        n += 1

    # 12 discipline guilds: 3 posture stages x 25 domain roles
    for akey, atitle, _practices in er.ASPECTS:
        stages = []
        for pkey, ptitle in (("lead", "Lead Design"), ("principal", "Principal Review"),
                             ("pragmatic", "Pragmatic Delivery")):
            roles = [f"{d}-{akey}-{pkey}" for d, *_ in er.DOMAINS]
            stages.append((ptitle, roles))
        _write_team(out, n, f"{atitle} Discipline Guild", "🧬", stages)
        n += 1

    # 5 posture councils: 12 aspect stages x 25 domain roles
    for pkey, ptitle, _posture in er.POSTURES:
        stages = []
        for akey, atitle, _practices in er.ASPECTS:
            roles = [f"{d}-{akey}-{pkey}" for d, *_ in er.DOMAINS]
            stages.append((atitle, roles))
        _write_team(out, n, f"{ptitle} Council", "🏛️", stages)
        n += 1

    # 18 cross-domain mission squads
    for title, emoji, domains, flow in MISSION_SQUADS:
        steps = [s.strip() for s in flow]
        stages = [([], step) for step in steps]
        for i, (dkey, _dtitle, *_rest) in enumerate((d for d in er.DOMAINS if d[0] in domains)):
            targets = stages[i % len(stages)]
            targets[0].append(f"{dkey}-architect-lead")
            targets[0].append(f"{dkey}-builder-pragmatic")
            targets[0].append(f"{dkey}-reviewer-principal")
            targets[0].append(f"{dkey}-hardener-forensic")
        _write_team(out, n, f"{title} Squad", emoji,
                    [(step, roles) for roles, step in stages])
        n += 1

    out.append(END)
    out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate injected teams without writing")
    args = parser.parse_args(argv)
    doc = DOC.read_text(encoding="utf-8")
    block = render_block()
    if BEGIN in doc:
        before = doc.split(BEGIN)[0]
        after = doc.split(END, 1)[1].lstrip("\n")
        new_doc = before + block + after
    else:
        marker = "# 🗺️ সম্পূর্ণ Team-to-Team Handoff Diagram"
        if marker not in doc:
            raise SystemExit("cannot locate insertion point in docs/teams.md")
        new_doc = doc.replace(marker, block + marker, 1)
    if args.check:
        roster = bt.parse(new_doc)
        errors, warnings, notes = bt.check(roster, bt.load_packs())
        print("\n".join(notes))
        if errors:
            print("\n".join(errors[:30]))
            return 1
        print(f"{len(warnings)} warnings")
        return 0
    DOC.write_text(new_doc, encoding="utf-8")
    print(f"injected 60 advanced teams into {DOC}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
