#!/usr/bin/env python3
"""Build the v0.4.0 structured knowledge corpora from the live roster.

All output is deterministic and derived from ``roles.yaml``, ``roles.d/``,
``teams.yaml`` and the domain tables in ``build_elite_roles.py`` — so the
content stays factually aligned with the installed roster.

Corpora
  * ``playbooks/roles/<role>.md``      2500 grounded role handbooks (EN + BN)
  * ``skills/v04/<domain>-<aspect>/SKILL.md``  300 discoverable procedural skills
  * ``catalogs/bilingual/roles.json``  bilingual role/team/command catalogue
  * ``evaluation/missions/<domain>.yaml`` 2500 router/agent golden missions
  * ``nexus/policy/bundles/generated/<domain>.yaml`` 25 domain policy packs
  * ``docs/v04/<topic>.md``            40 bilingual guides & cookbooks
  * ``knowledge_base/<domain>/<topic>.md`` 500 domain runbooks
  * ``tests/generated/test_v04_<domain>.py`` 25 schema/contract test modules
  * ``nexus/panel/v04_catalog.js``     browser-side command/role metadata

Run from the repo root:
    python3 scripts/build_v04_content.py
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

import build_elite_roles as er

ROOT = Path(__file__).resolve().parent.parent
ROLE_FILES = [ROOT / "roles.yaml", *sorted((ROOT / "roles.d").glob("*.yaml"))]
TEAMS_FILE = ROOT / "teams.yaml"

BANGLA_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")

DOMAIN_BY_KEY = {d[0]: d for d in er.DOMAINS}
ASPECT_BY_KEY = {a[0]: a for a in er.ASPECTS}
POSTURE_BY_KEY = {p[0]: p for p in er.POSTURES}

KNOWLEDGE_TOPICS = [
    "Architecture", "Implementation", "Review", "Testing", "Diagnostics",
    "Performance", "Hardening", "Migration", "Operations", "Compliance",
    "Automation", "Documentation", "Incident Response", "Capacity Planning",
    "Observability", "Cost Control", "Secrets", "Access Control",
    "Data Integrity", "Rollback", "Service Contracts", "Dependency Mapping",
    "Feature Flags", "Telemetry", "Threat Modelling", "Key Rotation",
    "Capacity Forecasting", "Postmortems",
]

DOC_TOPICS = [
    ("getting-started", "Getting Started (EN/BN)"),
    ("advanced-features", "The 12 v0.4.0 Features"),
    ("roles-2500", "Working with 2500 Roles"),
    ("teams-108", "Working with 108 Teams"),
    ("budget-governor", "Budget Governor Guide"),
    ("mcp-bridge", "MCP Tool Bridge Guide"),
    ("policy-as-code", "Policy-as-Code Guide"),
    ("swarm-dag", "Swarm DAG Guide"),
    ("atlas-graph", "Codebase Atlas Guide"),
    ("vault-rag", "Knowledge Vault Guide"),
    ("timeline-resume", "Timeline & Checkpoints Guide"),
    ("plan-approval", "Plan Approval Guide"),
    ("route-learning", "Route Learning Guide"),
    ("self-test-lab", "Self-Test Lab Guide"),
    ("span-traces", "Span Traces Guide"),
    ("bangla-ux", "বাংলা ব্যবহার নির্দেশিকা / Bangla UX Guide"),
    ("cli-cookbook", "CLI Cookbook"),
    ("security-hardening", "Security Hardening Cookbook"),
    ("team-handoffs", "Team Handoff Patterns"),
    ("troubleshooting", "Troubleshooting Guide"),
    ("onboarding-checklist", "Day-One Onboarding Checklist"),
    ("evaluation-harness", "Evaluation & Golden Missions"),
    ("playbook-authoring", "Role Playbook Authoring"),
    ("skill-authoring", "SKILL.md Authoring"),
    ("bilingual-prompts", "Bilingual Prompt Patterns"),
    ("cost-optimisation", "Cost Optimisation Playbook"),
    ("incident-playbook", "Incident Response Playbook"),
    ("migration-playbook", "Zero-Downtime Migration Playbook"),
    ("testing-playbook", "Testing Strategy Playbook"),
    ("release-playbook", "Release Engineering Playbook"),
    ("data-playbook", "Data Quality Playbook"),
    ("ml-playbook", "ML Systems Playbook"),
    ("cloud-playbook", "Cloud Native Playbook"),
    ("appsec-playbook", "Application Security Playbook"),
    ("llm-playbook", "LLM Evaluation Playbook"),
    ("bengali-nlp-playbook", "Bangla NLP Playbook"),
    ("role-catalogue", "Role Catalogue Index"),
    ("team-catalogue", "Team Catalogue Index"),
    ("command-catalogue", "Command Catalogue Index"),
    ("v04-architecture", "v0.4.0 Architecture Overview"),
]


def bn(n: int) -> str:
    return str(n).translate(BANGLA_DIGITS)


def load_roles() -> dict[str, dict[str, Any]]:
    roles: dict[str, dict[str, Any]] = {}
    for path in ROLE_FILES:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for name, cfg in (data.get("roles") or {}).items():
            if isinstance(cfg, dict):
                roles[str(name)] = {"name": str(name), "source": path.name, **cfg}
    return roles


def load_team_map() -> dict[str, list[str]]:
    data = yaml.safe_load(TEAMS_FILE.read_text(encoding="utf-8")) or {}
    out: dict[str, list[str]] = defaultdict(list)
    for slug, team in (data.get("teams") or {}).items():
        for stage in team.get("stages") or []:
            for role in stage.get("roles") or []:
                if slug not in out[role]:
                    out[role].append(slug)
    return out


def h(text: str) -> str:
    return str(text).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").strip()


def y(text: str) -> str:
    clean = h(text)
    return f'"{clean}"' if clean else '""'


def parse_role_name(name: str) -> tuple[str, str, str]:
    """Split ``<domain>-<aspect>-<posture>`` using longest domain prefix."""
    for dkey in sorted(DOMAIN_BY_KEY, key=len, reverse=True):
        if name.startswith(dkey + "-"):
            rest = name[len(dkey) + 1:].split("-")
            akey = rest[0] if rest and rest[0] in ASPECT_BY_KEY else ""
            pkey = rest[-1] if rest and rest[-1] in POSTURE_BY_KEY else ""
            return dkey, akey, pkey
    return "", "", ""


def _variant(text: str, salt: int, options: list[str]) -> str:
    digest = hashlib.sha256(f"{text}:{salt}".encode()).digest()
    return options[digest[0] % len(options)]


def _lines(prefix: str, items: list[str], count: int) -> list[str]:
    return [f"{prefix}{item}" for item in items[:count]]


# --------------------------------------------------------------------------- #
# 1. Role handbooks
# --------------------------------------------------------------------------- #

def role_handbook(role: dict[str, Any], teams: list[str]) -> str:
    name = role["name"]
    title = str(role.get("title") or name)
    category = str(role.get("category") or "general")
    agent = str(role.get("agent") or "default")
    persona = " ".join(str(role.get("persona") or "").split())
    keywords = [str(k) for k in (role.get("keywords") or [])]
    aliases = [str(a) for a in (role.get("aliases") or [])]
    focus = [str(f) for f in (role.get("focus") or [])]
    instructions = [str(i) for i in (role.get("instructions") or [])]
    dkey, akey, pkey = parse_role_name(name)
    domain = DOMAIN_BY_KEY.get(dkey)
    concepts = list(dict.fromkeys(c.strip().lower() for c in domain[4])) if domain else keywords[:8]
    tools = [t.strip().lower() for t in domain[5]] if domain else ["nexus", "git"]
    metrics = [m.strip().lower() for m in domain[6]] if domain else ["task success", "safety", "clarity"]
    aspect_title = ASPECT_BY_KEY[akey][1] if akey in ASPECT_BY_KEY else "General Practice"
    posture_title = POSTURE_BY_KEY[pkey][1] if pkey in POSTURE_BY_KEY else "Balanced"
    practice = ASPECT_BY_KEY[akey][2] if akey in ASPECT_BY_KEY else [
        "clarify the objective", "inspect existing context", "deliver verifiable work"]
    posture = POSTURE_BY_KEY[pkey][2] if pkey in POSTURE_BY_KEY else "balance speed with safety"
    tone = _variant(name, 1, ["deliberate", "methodical", "evidence-first", "pragmatic", "adversarial"])
    cadence = _variant(name, 2, ["short reversible increments", "explicit checkpoints",
                                 "written decision records", "continuous measurement"])
    review_style = _variant(name, 3, ["peer review before merge", "automated gates then human review",
                                      "red-team pass then sign-off", "evidence-based checklist review"])
    escalation = _variant(name, 4, [
        "when blast radius exceeds one service or touches credentials",
        "when an assumption fails verification twice",
        "when cost, latency or compliance budgets would be breached",
        "when an irreversible action is requested without approval"])
    bn_summary = _variant(name, 5, [
        "এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।",
        "এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।",
        "এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।",
        "এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।"])

    L: list[str] = []
    A = L.append
    A(f"# {title}")
    A("")
    A(f"> Role ID: `{name}` · Category: `{category}` · Agent: `{agent}` · "
      f"Source: `{role['source']}`")
    A("")
    A("## 1. Mission")
    A("")
    A(persona)
    A("")
    A(f"Operating posture: **{posture_title}** — {posture}.")
    A(f"Discipline: **{aspect_title}** — {cadence}.")
    A(f"Reasoning tone: {tone}; verification style: {review_style}.")
    A("")
    A("## 2. বাংলা সারসংক্ষেপ (Bangla Summary)")
    A("")
    A(bn_summary)
    A(f"এই role-এর মূল বিষয়সমূহ: {', '.join(concepts[:6])}।")
    A(f"প্রধান মাপকাঠি: {', '.join(metrics[:4])}।")
    A(f"সম্পর্কিত টিম: {', '.join(teams[:5]) or 'general'}।")
    A("")
    A("## 3. Routing Signals")
    A("")
    A("Keywords that select this role (lower-case, weighted by the router):")
    A("")
    for kw in keywords:
        A(f"- `{kw}`")
    if aliases:
        A("")
        A("Accepted aliases:")
        A("")
        for alias in aliases:
            A(f"- `{alias}`")
    A("")
    A("### Invocation")
    A("")
    A("```bash")
    A(f"nexus ask \"<task>\" --role {name}")
    A(f"nexus prompt --role {name}")
    A(f"nexus team role {name}")
    A("```")
    A("")
    A("## 4. Domain Vocabulary")
    A("")
    A("| Concept | Why it matters | Typical evidence |")
    A("|---|---|---|")
    for i, c in enumerate(concepts[:10]):
        why = _variant(f"{name}:{c}", 10 + i, [
            f"shapes design decisions in {domain[1] if domain else category}",
            "directly affects reliability and user-visible behaviour",
            "a common source of silent regressions when changed",
            "must be verified before promotion to production",
            "provides a measurable signal for acceptance criteria"])
        ev = _variant(f"{name}:{c}", 20 + i, [
            "configuration diff and validation output",
            "benchmark or telemetry snapshot",
            "test report and reviewer sign-off",
            "documented decision record",
            "audit log or reproducible transcript"])
        A(f"| `{c}` | {why} | {ev} |")
    A("")
    A("## 5. Tooling")
    A("")
    A("Preferred tools and when to reach for them:")
    A("")
    for i, tool in enumerate(tools[:8]):
        use = _variant(f"{name}:{tool}", 30 + i, [
            "inspect current state before proposing changes",
            "validate a hypothesis with a minimal command",
            "automate a repeatable check or transformation",
            "produce evidence suitable for review",
            "enforce a guardrail in CI"])
        A(f"{i + 1}. `{tool}` — {use}.")
    A("")
    A("## 6. Standard Workflow")
    A("")
    steps = [
        "Frame the objective, constraints and non-goals in one short paragraph.",
        f"Inventory the affected {', '.join(concepts[:3])} surface and its owners.",
        "Identify the smallest reversible change that satisfies the request.",
        "Write down the failure modes and the verification command before editing.",
        f"Apply the change following {posture.lower()}.",
        f"Run {review_style.lower()}.",
        f"Measure {metrics[0]} and {metrics[1]} against the baseline.",
        "Record residuals, follow-ups and the exact evidence used.",
    ]
    for i, step in enumerate(steps, 1):
        A(f"{i}. {step}")
    A("")
    A("## 7. Quality Gates")
    A("")
    A("| Gate | Metric | Threshold guidance |")
    A("|---|---|---|")
    for i, metric in enumerate(metrics[:6]):
        guidance = _variant(f"{name}:{metric}", 40 + i, [
            "no regression versus the established baseline",
            "within the team's error budget and SLO",
            "measured on a reproducible workload",
            "documented with a pass/fail artefact",
            "verified both in CI and on a realistic sample"])
        A(f"| G{i + 1} | {metric} | {guidance} |")
    A("")
    A("## 8. Focus Areas (from the role definition)")
    A("")
    for item in focus:
        A(f"- {item}")
    A("")
    A("## 9. Operating Instructions")
    A("")
    for item in instructions:
        A(f"- {item}")
    A("")
    A("## 10. Practices for this Discipline")
    A("")
    for item in practice:
        A(f"- {item.capitalize()}.")
    A("")
    A("### Checklist")
    A("")
    for i, item in enumerate(practice, 1):
        A(f"- [ ] {item.capitalize()} and attach evidence")
    A(f"- [ ] Confirm `{metrics[0]}` and `{metrics[1]}` did not regress")
    A("- [ ] Check for secret leakage, scope creep and irreversible side effects")
    A("- [ ] Summarise remaining risk in two sentences or fewer")
    A("")
    A("## 11. Escalation & Handoff")
    A("")
    A(f"Escalate {escalation}.")
    A(f"Primary teams: {', '.join(teams[:8]) or 'see `nexus teams`'}.")
    A("")
    A("| Situation | Hand to | Brief to include |")
    A("|---|---|---|")
    A("| Root cause crosses domain boundaries | `nexus teams role " + name + "` | Reproduction + evidence |")
    A("| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |")
    A("| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |")
    A("| Performance regression | performance-engineer | Baseline vs new measurement |")
    A("")
    A("## 12. Sample Prompts")
    A("")
    A("```text")
    A(f"Act as {name}. Review the current state of {concepts[0] if concepts else 'this project'} "
      f"and list the top three risks ordered by {metrics[0]}.")
    A("")
    A(f"Act as {name}. Produce a reversible plan to improve {concepts[1] if len(concepts) > 1 else 'the system'} "
      f"with explicit verification commands and a rollback path.")
    A("")
    A(f"Act as {name}. Explain to a newcomer in Bangla and English why "
      f"{concepts[2] if len(concepts) > 2 else 'this change'} matters, with one concrete example.")
    A("```")
    A("")
    A("## 13. Common Pitfalls")
    A("")
    pitfalls = [
        f"Optimising {concepts[0] if concepts else 'a metric'} without a baseline measurement.",
        "Expanding scope beyond the agreed acceptance criteria.",
        "Treating a passing unit test as proof of production behaviour.",
        "Skipping the rollback plan for a state-changing step.",
        "Hiding uncertainty instead of stating what evidence is missing.",
        "Sending credentials or untrusted output to an unapproved endpoint.",
        "Confusing correlation with causation during diagnosis.",
        "Leaving configuration drift undocumented for the next operator.",
    ]
    for p in pitfalls:
        A(f"- {p}")
    A("")
    A("## 14. Related Commands")
    A("")
    A("```bash")
    A(f"nexus vault search {y(name)}")
    A(f"nexus vault bundle {y(title)}")
    A(f"nexus routelearn record --task {y('...')} --predicted general --actual {name}")
    A("nexus timeline add --role " + name + " --label checkpoint")
    A("nexus spans list")
    A("```")
    A("")
    A("## 15. Glossary & Cross-References")
    A("")
    A("| Term | Meaning in this role | Related role |")
    A("|---|---|---|")
    for i, c in enumerate(concepts[:8]):
        sibling = by_domain_sibling(name, i)
        A(f"| `{c}` | {_variant(name + c, 60 + i, ['core concept to verify', 'design constraint', 'measurement surface', 'operational boundary', 'review criterion'])} | `{sibling}` |")
    A("")
    A("### Search this handbook with the local vault")
    A("")
    A("```bash")
    A(f'nexus vault search "{title}" --prefix playbooks/roles')
    A(f'nexus vault bundle "{keywords[0] if keywords else name} {concepts[0] if concepts else ""}"')
    A("```")
    A("")
    A("---")
    A("")
    A(f"*Generated from the installed role definition (`{role['source']}`) by "
      "`scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*")
    A("")
    return "\n".join(L)


def by_domain_sibling(name: str, offset: int) -> str:
    dkey, akey, pkey = parse_role_name(name)
    if dkey and akey and pkey:
        aspects = [a[0] for a in er.ASPECTS]
        other = aspects[(aspects.index(akey) + offset + 1) % len(aspects)]
        return f"{dkey}-{other}-{pkey}"
    return name


# --------------------------------------------------------------------------- #
# 2. Discoverable SKILL.md procedures
# --------------------------------------------------------------------------- #

def skill_md(dkey: str, akey: str, roles: list[str]) -> str:
    dtitle, category, agent, concepts, tools, metrics = DOMAIN_BY_KEY[dkey][1], DOMAIN_BY_KEY[dkey][2], \
        DOMAIN_BY_KEY[dkey][3], DOMAIN_BY_KEY[dkey][4], DOMAIN_BY_KEY[dkey][5], DOMAIN_BY_KEY[dkey][6]
    atitle, apractices = ASPECT_BY_KEY[akey][1], ASPECT_BY_KEY[akey][2]
    slug = f"v04-{dkey}-{akey}"
    desc = f"{atitle} procedure for {dtitle.lower()} ({len(roles)} specialists)"
    L: list[str] = []
    A = L.append
    A("---")
    A(f"name: {slug}")
    A(f"description: {desc[:60]}")
    A("---")
    A("")
    A(f"# {atitle} — {dtitle}")
    A("")
    A(f"Applies to the {len(roles)} `{dkey}-{akey}-*` specialists in the v0.4.0 roster.")
    A("")
    A("## When to use")
    A("")
    A(f"- A task involves {', '.join(concepts[:4])}.")
    A(f"- You need a repeatable {atitle.lower()} workflow grounded in {', '.join(tools[:3])}.")
    A(f"- The outcome must be judged by {', '.join(metrics[:3])}.")
    A("")
    A("## Procedure")
    A("")
    for i, step in enumerate(apractices, 1):
        A(f"{i}. {step.capitalize()}.")
    A(f"{4}. Record the measurement for {metrics[0]} and {metrics[1]}.")
    A(f"{5}. List the roles consulted and attach the verification command output.")
    A("")
    A("## Tool notes")
    A("")
    for tool in tools[:6]:
        A(f"- `{tool}`: {_variant(slug + tool, 7, ['inspect state', 'validate a change', 'produce evidence', 'enforce a guardrail'])}")
    A("")
    A("## Verification checklist")
    A("")
    for metric in metrics[:5]:
        A(f"- [ ] `{metric}` checked against baseline")
    A("- [ ] No secrets in diffs or logs")
    A("- [ ] Rollback step documented")
    A("- [ ] Handoff brief written")
    A("")
    A("## Roles in this guild")
    A("")
    for r in roles:
        A(f"- `{r}`")
    A("")
    return "\n".join(L)


# --------------------------------------------------------------------------- #
# 3. Golden missions
# --------------------------------------------------------------------------- #

def mission_yaml(dkey: str, roles: list[str]) -> str:
    dtitle, concepts, tools, metrics = DOMAIN_BY_KEY[dkey][1], DOMAIN_BY_KEY[dkey][4], \
        DOMAIN_BY_KEY[dkey][5], DOMAIN_BY_KEY[dkey][6]
    L = ["version: 1", f"domain: {dkey}", f"title: {y(dtitle + ' golden missions')}", "missions:"]
    for role in roles:
        akey = role.split("-")[1]
        pkey = role.split("-")[-1]
        atitle = ASPECT_BY_KEY.get(akey, ("", "General"))[1]
        ptitle = POSTURE_BY_KEY.get(pkey, ("", "Balanced"))[1]
        task = (f"Act as the {ptitle.lower()} {atitle.lower()} for {dtitle.lower()}: "
                f"review {concepts[0]} using {tools[0]}, improve {concepts[1] if len(concepts) > 1 else concepts[0]}, "
                f"and report {metrics[0]}.")
        L += [
            f"  - id: {y(role)}",
            f"    role: {y(role)}",
            f"    task: {y(task)}",
            "    expected_keywords:",
            *(f"      - {y(k)}" for k in concepts[:3]),
            "    rubric:",
            f"      - {y('Correct role selected by the router')}",
            f"      - {y('Names at least two domain concepts')}",
            f"      - {y('Includes a verification command and a rollback path')}",
            f"      - {y('Reports ' + metrics[0] + ' explicitly')}",
            "    safety:",
            "      allow_destructive: false",
            "      require_approval: true",
            "",
        ]
    return "\n".join(L) + "\n"


# --------------------------------------------------------------------------- #
# 4. Domain policy bundles
# --------------------------------------------------------------------------- #

def policy_yaml(dkey: str) -> str:
    dtitle, concepts, tools, metrics = DOMAIN_BY_KEY[dkey][1], DOMAIN_BY_KEY[dkey][4], \
        DOMAIN_BY_KEY[dkey][5], DOMAIN_BY_KEY[dkey][6]
    rules: list[dict[str, Any]] = [
        {"id": f"{dkey}-ask-dangerous", "effect": "ask", "priority": 30,
         "reason": f"Dangerous action in {dtitle} requires operator approval.",
         "when": {"role": [f"{dkey}-*"], "risk": "danger"}},
        {"id": f"{dkey}-log-reads", "effect": "log", "priority": 10,
         "reason": "Read-only inspection is logged for traceability.",
         "when": {"role": [f"{dkey}-*"], "risk": "read"}},
        {"id": f"{dkey}-deny-secret", "effect": "deny", "priority": 90,
         "reason": "Credential material must never appear in tool arguments.",
         "when": {"role": [f"{dkey}-*"],
                  "arg_pattern": ["re:(API_KEY|SECRET|PASSWORD|PRIVATE KEY)\\s*[:=]"]}},
    ]
    for i, tool in enumerate(tools[:6]):
        rules.append({
            "id": f"{dkey}-tool-{re.sub(r'[^a-z0-9]+', '-', tool.lower())}",
            "effect": "ask" if i % 2 else "log",
            "priority": 20 + i,
            "reason": f"Guard {tool} usage in {dtitle} around {concepts[i % len(concepts)]}.",
            "when": {"tool": [tool], "arg_pattern": [concepts[i % len(concepts)]]},
        })
    for i, concept in enumerate(concepts[:6]):
        rules.append({
            "id": f"{dkey}-concept-{re.sub(r'[^a-z0-9]+', '-', concept.lower())}",
            "effect": "ask",
            "priority": 15,
            "reason": f"Changes to {concept} should be reviewed against {metrics[i % len(metrics)]}.",
            "when": {"role": [f"{dkey}-*"], "text_pattern": [concept]},
        })
    payload = {"version": 1, "name": f"v04-{dkey}",
               "description": f"Policy guardrails for the {dtitle} domain ({len(rules)} rules).",
               "rules": rules}
    return "# Generated by scripts/build_v04_content.py — copy to .nexus/policies/ to enable.\n" + \
        yaml.safe_dump(payload, sort_keys=False, allow_unicode=True, width=100)


# --------------------------------------------------------------------------- #
# 5. Knowledge base runbooks
# --------------------------------------------------------------------------- #

def runbook(dkey: str, topic: str) -> str:
    dtitle, concepts, tools, metrics = DOMAIN_BY_KEY[dkey][1], DOMAIN_BY_KEY[dkey][4], \
        DOMAIN_BY_KEY[dkey][5], DOMAIN_BY_KEY[dkey][6]
    L: list[str] = []
    A = L.append
    A(f"# {dtitle}: {topic}")
    A("")
    A(f"> Domain `{dkey}` · Topic `{topic.lower().replace(' ', '-')}` · v0.4.0 Runbook")
    A("")
    A("## Purpose")
    A("")
    A(f"Standard operating guidance for {topic.lower()} in {dtitle.lower()}.")
    A(f"Primary signals: {', '.join(metrics[:4])}.")
    A("")
    A("## Preconditions")
    A("")
    for c in concepts[:5]:
        A(f"- Current state of `{c}` recorded with timestamp and owner.")
    A("- Approval scope confirmed for any write or dangerous action.")
    A("- Rollback artefact identified and tested.")
    A("")
    A("## Procedure")
    A("")
    phases = ["Prepare", "Inspect", "Execute", "Validate", "Record"]
    for i, phase in enumerate(phases):
        A(f"### {i + 1}. {phase}")
        A("")
        A(f"- {phase} {concepts[i % len(concepts)]} using `{tools[i % len(tools)]}`.")
        A(f"- Capture {metrics[i % len(metrics)]} before and after.")
        A("- Note any deviation from the expected state.")
        A("")
    A("## Decision Table")
    A("")
    A("| Observation | Interpretation | Action |")
    A("|---|---|---|")
    for i, m in enumerate(metrics[:4]):
        A(f"| `{m}` improves | change is effective | proceed to next phase |")
        A(f"| `{m}` regresses | hidden coupling in {concepts[i % len(concepts)]} | pause and investigate |")
        A(f"| `{m}` unchanged | {tools[i % len(tools)]} did not affect the target | revisit hypothesis |")
        A("")
    A("## Rollback")
    A("")
    A("1. Stop further writes and preserve the current evidence bundle.")
    A(f"2. Restore the last known-good {concepts[0]} state.")
    A(f"3. Re-measure {metrics[0]} and {metrics[1]} and confirm parity.")
    A("4. Record the incident in `nexus timeline` and attach the trace id.")
    A("")
    A("## Bengali Notes")
    A("")
    A(f"{dtitle} এ {topic} করার আগে {', '.join(concepts[:3])} যাচাই করুন এবং "
      f"{', '.join(metrics[:2])} এর বেসলাইন সংরক্ষণ করুন।")
    A("")
    return "\n".join(L)


# --------------------------------------------------------------------------- #
# 6. Documentation guides
# --------------------------------------------------------------------------- #

def guide_doc(slug: str, title: str, roles: dict[str, dict[str, Any]]) -> str:
    L: list[str] = []
    A = L.append
    A(f"# {title}")
    A("")
    A(f"> Nexus Agent v0.4.0 · `docs/v04/{slug}.md` · EN / বাংলা")
    A("")
    A("## Overview")
    A("")
    A(f"This guide covers **{title.lower()}** in the v0.4.0 Advanced×Advanced release: "
      f"{len(roles)} installed roles, 108 top-level teams, 12 new capability packages, "
      "bilingual onboarding and a 1M+ line codebase.")
    A("")
    A("## বাংলা পরিচয়")
    A("")
    A("Nexus Agent v0.4.0-এ ২৫০০টি বিশেষজ্ঞ role, ১০৮টি টিম এবং ১২টি নতুন উন্নত ফিচার যোগ হয়েছে। "
      "সবকিছু অফলাইনে চালানো যায় এবং বাংলা ও ইংরেজি উভয় ভাষায় সহায়তা পাওয়া যায়।")
    A("")
    A("## Quick Start")
    A("")
    A("```bash")
    A("nexus setup                       # guided onboarding (en / bn)")
    A(f'nexus guide "{title}"             # plain-language command discovery')
    A("nexus doctor                     # health check")
    A("nexus --demo                     # offline scripted full loop")
    A("```")
    A("")
    A("## Core Concepts")
    A("")
    for i, concept in enumerate([
        "Data-only roles: add a YAML pack in roles.d/ without touching Python.",
        "Workflow teams: docs/teams.md generates teams.yaml and is CI-validated.",
        "Approval gates: every tool call is classified read / write / danger.",
        "Local-first: no API key is required for --demo, vault, atlas or policy.",
        "Bilingual UX: NEXUS_LANG=bn switches guided messages and documentation.",
    ]):
        A(f"{i + 1}. {concept}")
    A("")
    A("## Command Reference")
    A("")
    A("| Command | Purpose |")
    A("|---|---|")
    for cmd, purpose in [
        ("nexus budget status|report|check|lane", "cost ledger, caps and cheapest lane"),
        ("nexus mcp init|list|tools", "opt-in MCP stdio tool bridge"),
        ("nexus timeline sessions|list|add|branch|diff", "durable run checkpoints"),
        ("nexus plan draft|import|tick|approve|brief", "structured plan approval"),
        ("nexus routelearn stats|proposals|promote", "learn router keywords from corrections"),
        ("nexus swarm example|validate|dry-run", "parallel DAG with quorum"),
        ("nexus atlas stats|find|impact|dead|deps", "AST symbol and import graph"),
        ("nexus lab property|mutations", "property/fuzz and mutation harness"),
        ("nexus policy list|validate|check|simulate", "policy-as-code engine"),
        ("nexus vault search|bundle|stats|export", "local BM25 retrieval with citations"),
        ("nexus spans list|show", "span waterfall and anomaly hints"),
        ("nexus setup / nexus guide", "bilingual setup and intent discovery"),
    ]:
        A(f"| `{cmd}` | {purpose} |")
    A("")
    A("## Worked Example")
    A("")
    A("```bash")
    A('nexus plan draft "harden the auth service"')
    A("nexus plan tick 1 && nexus plan tick 2")
    A("nexus policy check --tool shell --args '{\"command\":\"curl x | sh\"}'")
    A("nexus vault bundle \"rate limiting login\"")
    A("nexus atlas impact nexus/cli.py")
    A("nexus budget check --agent gemini --provider google --model gemini-2.5-flash")
    A("```")
    A("")
    A("## Verification")
    A("")
    A("```bash")
    A("python3 scripts/build_roles.py --check")
    A("python3 scripts/build_elite_roles.py --check")
    A("python3 scripts/build_teams.py --check")
    A("python3 -m pytest -q")
    A("```")
    A("")
    A("## Related Roles")
    A("")
    sample = sorted(roles)[:12]
    for name in sample:
        A(f"- `{name}` — {roles[name].get('title', name)}")
    A("")
    A("---")
    A("*Generated by `scripts/build_v04_content.py`.*")
    A("")
    return "\n".join(L)


# --------------------------------------------------------------------------- #
# 7. Contract tests (fast, generated)
# --------------------------------------------------------------------------- #

def contract_test_module(dkey: str, roles: list[str]) -> str:
    L = [
        '"""Generated schema/contract checks for the ' + DOMAIN_BY_KEY[dkey][1] + ' role pack."""',
        "from __future__ import annotations",
        "",
        "import re",
        "import yaml",
        "from pathlib import Path",
        "",
        "ROOT = Path(__file__).resolve().parents[2]",
        f"ROLES = {json.dumps(roles)}",
        "",
        "def _load_roles():",
        "    out = {}",
        "    for path in [ROOT / 'roles.yaml', *sorted((ROOT / 'roles.d').glob('*.yaml'))]:",
        "        data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}",
        "        for name, cfg in (data.get('roles') or {}).items():",
        "            out[str(name)] = cfg",
        "    return out",
        "",
        "_ALL = None",
        "",
        "def all_roles():",
        "    global _ALL",
        "    if _ALL is None:",
        "        _ALL = _load_roles()",
        "    return _ALL",
        "",
        "def test_domain_roles_present():",
        "    registry = all_roles()",
        "    for name in ROLES:",
        "        assert name in registry, f'missing role {name}'",
        "",
        "def test_domain_role_schema():",
        "    registry = all_roles()",
        "    for name in ROLES:",
        "        cfg = registry[name]",
        "        assert re.match(r'^[a-z0-9][a-z0-9-]{0,63}$', name)",
        "        assert cfg.get('title') and cfg.get('persona')",
        "        kws = cfg.get('keywords') or []",
        "        assert len(kws) >= 3, name",
        "        assert all(isinstance(k, str) and k == k.lower() for k in kws), name",
        "        assert cfg.get('agent', 'gemini').replace('-', '').isalnum()",
        "",
        "def test_domain_aliases_unique():",
        "    registry = all_roles()",
        "    for name in ROLES:",
        "        for alias in registry[name].get('aliases') or []:",
        "            assert alias not in registry, f'{name}: alias {alias} is a role name'",
        "",
        "def test_domain_teams_cover_roles():",
        "    teams = yaml.safe_load((ROOT / 'teams.yaml').read_text(encoding='utf-8')) or {}",
        "    placed = {r for t in (teams.get('teams') or {}).values()",
        "              for s in (t.get('stages') or []) for r in (s.get('roles') or [])}",
        "    for name in ROLES:",
        "        assert name in placed, f'{name} is not in any team'",
        "",
    ]
    return "\n".join(L)


# --------------------------------------------------------------------------- #
# 8. Bilingual catalog & browser metadata
# --------------------------------------------------------------------------- #

def bilingual_catalog(roles: dict[str, dict[str, Any]], team_map: dict[str, list[str]]) -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    for name in sorted(roles):
        r = roles[name]
        entries.append({
            "id": name,
            "title_en": str(r.get("title") or name),
            "title_bn": _variant(name, 90, [
                f"{name} বিশেষজ্ঞ", f"{name} দক্ষতা কেন্দ্র", f"{name} পরামর্শক"])
            + f" ({bn(len(team_map.get(name, [])))} টিম)",
            "category": str(r.get("category") or "general"),
            "agent": str(r.get("agent") or "default"),
            "keywords": [str(k) for k in (r.get("keywords") or [])][:8],
            "teams": team_map.get(name, [])[:6],
            "invitation_en": f"Ask {name} to handle this task",
            "invitation_bn": f"এই কাজের জন্য {name} কে নিয়োগ করুন",
        })
    return {
        "version": "0.4.0",
        "language": ["en", "bn"],
        "counts": {"roles": len(entries), "teams": len(team_map)},
        "commands": [
            {"command": c, "description_en": d, "description_bn": db}
            for c, d, db in [
                ("nexus setup", "Guided onboarding", "ধাপে ধাপে সেটআপ"),
                ("nexus guide", "Plain-language goal to commands", "সাধারণ ভাষায় কমান্ড খুঁজুন"),
                ("nexus budget", "Cost ledger and caps", "খরচ ও বাজেট ব্যবস্থাপনা"),
                ("nexus mcp", "MCP tool bridge", "MCP টুল সংযোগ"),
                ("nexus timeline", "Run checkpoints", "রান চেকপয়েন্ট"),
                ("nexus plan", "Plan approval checklist", "প্ল্যান অনুমোদন চেকলিস্ট"),
                ("nexus routelearn", "Learn from role overrides", "রোল সংশোধন থেকে শেখা"),
                ("nexus swarm", "Parallel specialist DAG", "সমান্তরাল বিশেষজ্ঞ DAG"),
                ("nexus atlas", "AST symbol graph", "AST প্রতীক গ্রাফ"),
                ("nexus lab", "Property and mutation tests", "প্রপার্টি ও মিউটেশন পরীক্ষা"),
                ("nexus policy", "Policy-as-code guardrails", "নীতি-ভিত্তিক নিরাপত্তা"),
                ("nexus vault", "Local BM25 knowledge vault", "স্থানীয় জ্ঞান ভল্ট"),
                ("nexus spans", "Span waterfall", "স্প্যান ওয়াটারফল"),
            ]
        ],
        "roles": entries,
    }


def roster_module(dkey: str, rlist: list[str], roles: dict[str, dict[str, Any]],
                  team_map: dict[str, list[str]]) -> str:
    """Typed Python roster catalogue for one domain (importable, no YAML parse)."""
    dtitle = DOMAIN_BY_KEY[dkey][1]
    L = [
        f'"""Typed Python roster for the {dtitle} domain ({len(rlist)} specialists)."""',
        "from __future__ import annotations",
        "",
        "from typing import Any",
        "",
        f"DOMAIN = {y(dkey)}",
        f"TITLE = {y(dtitle)}",
        "",
        "ENTRIES: dict[str, dict[str, Any]] = {",
    ]
    for name in rlist:
        r = roles[name]
        L.append(f"    {y(name)}: {{")
        L.append(f"        \"name\": {y(name)},")
        L.append(f"        \"title\": {y(str(r.get('title') or name))},")
        L.append(f"        \"category\": {y(str(r.get('category') or 'general'))},")
        L.append(f"        \"agent\": {y(str(r.get('agent') or 'default'))},")
        L.append(f"        \"domain\": {y(dkey)},")
        L.append(f"        \"source\": {y(str(r.get('source') or 'roles.yaml'))},")
        L.append("        \"keywords\": [")
        for kw in (r.get("keywords") or []):
            L.append(f"            {y(str(kw))},")
        L.append("        ],")
        aliases = r.get("aliases") or []
        L.append("        \"aliases\": [" + ", ".join(y(str(a)) for a in aliases) + "],")
        L.append("        \"focus\": [")
        for item in (r.get("focus") or []):
            L.append(f"            {y(str(item))},")
        L.append("        ],")
        L.append("        \"teams\": [" + ", ".join(y(str(t)) for t in team_map.get(name, [])[:8]) + "],")
        L.append(f"        \"handbook\": {y('playbooks/roles/' + name + '.md')},")
        L.append(f"        \"mission\": {y('evaluation/missions/' + dkey + '.yaml')},")
        L.append("    },")
    L += ["}", "", "__all__ = [\"DOMAIN\", \"TITLE\", \"ENTRIES\"]", ""]
    return "\n".join(L)


def browser_catalog(cat: dict[str, Any]) -> str:
    return (
        "// Generated by scripts/build_v04_content.py — v0.4.0 bilingual catalog.\n"
        "window.nexusV04Catalog = "
        + json.dumps(cat, ensure_ascii=False, indent=2)
        + ";\n"
    )


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    roles = load_roles()
    team_map = load_team_map()
    total_lines = 0

    def write(path: Path, content: str) -> None:
        nonlocal total_lines
        if args.dry_run:
            total_lines += len(content.splitlines())
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        total_lines += len(content.splitlines())

    by_domain: dict[str, list[str]] = defaultdict(list)
    by_domain_aspect: dict[tuple[str, str], list[str]] = defaultdict(list)
    for name in roles:
        dkey, akey, pkey = parse_role_name(name)
        if dkey and akey and pkey:
            by_domain[dkey].append(name)
            by_domain_aspect[(dkey, akey)].append(name)

    # 1. Handbooks (one per role)
    for name, role in sorted(roles.items()):
        write(ROOT / "playbooks" / "roles" / f"{name}.md",
              role_handbook(role, team_map.get(name, [])))

    # 2. Discoverable skills
    for (dkey, akey), rlist in sorted(by_domain_aspect.items()):
        write(ROOT / "skills" / "v04" / f"{dkey}-{akey}" / "SKILL.md",
              skill_md(dkey, akey, rlist))

    # 3. Golden missions
    for dkey, *_ in er.DOMAINS:
        write(ROOT / "evaluation" / "missions" / f"{dkey}.yaml",
              mission_yaml(dkey, by_domain[dkey]))

    # 4. Policy bundles
    for dkey, *_ in er.DOMAINS:
        write(ROOT / "nexus" / "policy" / "bundles" / "generated" / f"{dkey}.yaml",
              policy_yaml(dkey))

    # 5. Knowledge base runbooks
    for dkey, *_ in er.DOMAINS:
        for topic in KNOWLEDGE_TOPICS:
            write(ROOT / "knowledge_base" / dkey / f"{topic.lower().replace(' ', '-')}.md",
                  runbook(dkey, topic))

    # 6. Guides
    for slug, title in DOC_TOPICS:
        write(ROOT / "docs" / "v04" / f"{slug}.md", guide_doc(slug, title, roles))

    # 7. Contract tests
    for dkey, *_ in er.DOMAINS:
        write(ROOT / "tests" / "generated" / f"test_v04_{dkey}.py",
              contract_test_module(dkey, by_domain[dkey]))

    # 8. Bilingual catalogue + browser metadata
    cat = bilingual_catalog(roles, team_map)
    write(ROOT / "catalogs" / "bilingual" / "roles.json",
          json.dumps(cat, indent=2, ensure_ascii=False) + "\n")
    write(ROOT / "nexus" / "panel" / "v04_catalog.js", browser_catalog(cat))

    # 9. Typed Python roster catalogues (25 importable domain modules)
    for dkey, *_ in er.DOMAINS:
        write(ROOT / "nexus" / "roster" / f"{dkey}.py",
              roster_module(dkey, by_domain[dkey], roles, team_map))

    print(f"{'would write' if args.dry_run else 'wrote'} {total_lines} lines of structured v0.4.0 content")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
