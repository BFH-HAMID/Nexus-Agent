#!/usr/bin/env python3
"""Generate ``roles.d/nexus-elite.yaml`` — 1500 advanced specialist roles.

The roster is assembled from 25 advanced domains x 12 engineering disciplines x
5 operating postures = 1500 distinct specialists. Every role carries a real
persona, a focus list, quality gates and routing keywords derived from its
domain vocabulary, so it behaves as a genuine routing target and not a stub.

Run from the repo root:

    python3 scripts/build_elite_roles.py            # write roles.d/nexus-elite.yaml
    python3 scripts/build_elite_roles.py --check    # validate the generated pack
    python3 scripts/build_elite_roles.py --stats    # print a domain breakdown
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "roles.d" / "nexus-elite.yaml"

# 25 domains: key, display name, category, agent, core concepts, tools, metrics
DOMAINS: list[tuple[str, str, str, str, list[str], list[str], list[str]]] = [
    ("cloud-native", "Cloud Native", "development", "gemini",
     ["kubernetes", "helm", "service mesh", "istio", "istio", "terraform", "pods", "operators", "CRDs"],
     ["kubectl", "helm", "terraform", "kustomize", "argo"],
     ["p99 latency", "pod restarts", "cost per namespace", "SLO burn rate"]),
    ("distributed-systems", "Distributed Systems", "development", "gemini-big",
     ["consensus", "sharding", "replication", "idempotency", "eventual consistency", "quorum", "partitioning"],
     ["raft", "kafka", "etcd", "grpc", "protobuf"],
     ["tail latency", "split-brain risk", "recovery point", "throughput"]),
    ("platform-engineering", "Platform Engineering", "development", "gemini",
     ["internal developer platform", "golden paths", "backstage", "CI templates", "self-service"],
     ["backstage", "github actions", "argocd", "crossplane", "vault"],
     ["lead time", "deployment frequency", "toil ratio", "developer satisfaction"]),
    ("observability", "Observability Engineering", "development", "gemini",
     ["traces", "metrics", "structured logs", "SLOs", "error budgets", "cardinality"],
     ["opentelemetry", "prometheus", "grafana", "loki", "jaeger"],
     ["MTTD", "MTTR", "cardinality", "alert precision"]),
    ("reliability", "Site Reliability", "development", "deepseek-pro",
     ["error budgets", "runbooks", "chaos engineering", "capacity planning", "incident response"],
     ["pagerduty", "chaos mesh", "prometheus", "kubectl", "terraform"],
     ["availability", "toil hours", "burn rate", "change failure rate"]),
    ("security-engineering", "Security Engineering", "security", "openrouter-uncensored",
     ["zero trust", "threat modeling", "SBOM", "supply chain", "secrets management", "least privilege"],
     ["trivy", "semgrep", "cosign", "vault", "falco"],
     ["CVE exposure", "mean time to patch", "privilege count", "audit coverage"]),
    ("appsec", "Application Security", "security", "openrouter-uncensored",
     ["OWASP", "SAST", "DAST", "SSRF", "XSS", "CSRF", "authorization", "input validation"],
     ["semgrep", "bandit", "zap", "burp", "codeql"],
     ["finding precision", "critical vulns", "patch SLA", "false positive rate"]),
    ("cryptography", "Cryptographic Engineering", "security", "deepseek-pro",
     ["key rotation", "AEAD", "TLS", "signing", "HSM", "post-quantum", "randomness"],
     ["openssl", "age", "cosign", "kms", "libsodium"],
     ["key age", "cipher agility", "entropy", "rotation coverage"]),
    ("identity", "Identity & Access", "security", "gemini",
     ["OAuth2", "OIDC", "SAML", "RBAC", "ABAC", "SSO", "MFA", "session lifecycle"],
     ["keycloak", "okta", "vault", "ldap", "jwt"],
     [" privilege creep", "token lifetime", "MFA coverage", "orphan accounts"]),
    ("data-engineering", "Data Engineering", "data-ai", "deepseek",
     ["ETL", "ELT", "lakehouse", "dbt", "partitioning", "lineage", "schema evolution"],
     ["airflow", "dbt", "spark", "duckdb", "great expectations"],
     ["freshness", "row count drift", "pipeline SLA", "storage cost"]),
    ("analytics", "Analytics Engineering", "data-ai", "deepseek",
     ["metrics layer", "semantic models", "cohorts", "funnels", "A/B tests", "dimensional modeling"],
     ["dbt", "metabase", "sql", "looker", "python"],
     ["metric parity", "query latency", "definition drift", "test coverage"]),
    ("ml-systems", "ML Systems", "data-ai", "gemini-big",
     ["feature stores", "model registry", "drift", "inference serving", "training pipelines"],
     ["mlflow", "feast", "ray", "onnx", "triton"],
     ["AUC", "latency p99", "drift score", "GPU utilization"]),
    ("llm-engineering", "LLM Engineering", "data-ai", "gemini",
     ["prompt design", "RAG", "evaluation harness", "guardrails", "tool use", "context windows"],
     ["langchain", "pytest", "ragas", "ollama", "vllm"],
     ["task success", "hallucination rate", "token cost", "eval regression"]),
    ("agent-safety", "Agent Safety", "security", "deepseek-pro",
     ["prompt injection", "sandboxing", "capability tokens", "approval gates", "untrusted data"],
     ["seccomp", "firejail", "docker", "policy engine", "audit log"],
     ["escape rate", "approval fatigue", "blast radius", "audit completeness"]),
    ("frontend-architecture", "Frontend Architecture", "development", "gemini",
     ["component boundaries", "state management", "accessibility", "bundling", "SSR", "hydration"],
     ["react", "next.js", "vite", "playwright", "axe"],
     ["LCP", "INP", "CLS", "bundle size", "a11y score"]),
    ("backend-architecture", "Backend Architecture", "development", "gemini-big",
     ["domain boundaries", "API contracts", "transactions", "caching", "rate limiting", "queues"],
     ["fastapi", "grpc", "redis", "postgres", "celery"],
     ["p99 latency", "error rate", "connection pool", "throughput"]),
    ("database-engineering", "Database Engineering", "development", "deepseek-pro",
     ["query plans", "indexes", "migrations", "MVCC", "locking", "vacuum", "sharding"],
     ["postgres", "explain", "pgbouncer", "flyway", "sqlite"],
     ["slow queries", "cache hit ratio", "bloat", "lock wait"]),
    ("api-design", "API Design", "development", "gemini",
     ["REST", "GraphQL", "idempotency keys", "pagination", "versioning", "OpenAPI"],
     ["openapi", "grpc", "stripe", "postman", "schemathesis"],
     ["contract stability", "breaking changes", "p95 latency", "error semantics"]),
    ("testing-architecture", "Testing Architecture", "qa", "deepseek",
     ["test pyramid", "property testing", "contract tests", "fixtures", "mutation testing"],
     ["pytest", "hypothesis", "playwright", "vitest", "mutmut"],
     ["mutation score", "flake rate", "coverage", "CI wall time"]),
    ("performance", "Performance Engineering", "qa", "deepseek-pro",
     ["profiling", "flame graphs", "allocation", "benchmarks", "caching", "hot paths"],
     ["py-spy", "perf", "locust", "k6", "cProfile"],
     ["p99 latency", "CPU per request", "memory peak", "GC pauses"]),
    ("developer-experience", "Developer Experience", "docs", "deepseek",
     ["CLI ergonomics", "onboarding", "templates", "docs-as-code", "feedback loops"],
     ["typer", "mkdocs", "devcontainer", "just", "pre-commit"],
     ["time to first success", "command errors", "docs freshness", "setup steps"]),
    ("release-engineering", "Release Engineering", "development", "gemini",
     ["release trains", "canary", "blue-green", "feature flags", "rollback", "changelog"],
     ["argocd", "spinnaker", "github actions", "flipt", "semver"],
     ["lead time", "rollback time", "change failure rate", "flag debt"]),
    ("edge-iot", "Edge & IoT", "development", "hermes",
     ["firmware", "OTA updates", "MQTT", "offline sync", "telemetry", "constrained devices"],
     ["mqtt", "esp32", "balena", "sqlite", "zephyr"],
     ["battery life", "OTA success", "offline tolerance", "message loss"]),
    ("finance-ops", "FinTech & Finance Ops", "business", "deepseek",
     ["ledgers", "double entry", "reconciliation", "KYC", "AML", "settlement", "BDT"],
     ["python", "sql", "stripe", "beancount", "pandas"],
     ["reconciliation delta", "settlement lag", "audit trail", "false positives"]),
    ("bengali-ai", "Bangla AI & Localization", "data-ai", "hermes-big",
     ["Bangla NLP", "tokenization", "transliteration", "i18n", "font shaping", "speech"],
     ["transformers", "gettext", "icu", "whisper", "espeak"],
     ["BLEU", "coverage", "encoding errors", "RTL/ligature fidelity"]),
]

# 12 disciplines applied to every domain
ASPECTS: list[tuple[str, str, list[str]]] = [
    ("architect", "Architecture", ["design boundaries and contracts", "document decision records", "enforce dependency direction"]),
    ("builder", "Implementation", ["write focused, readable code", "keep interfaces narrow", "prefer explicit error handling"]),
    ("reviewer", "Review", ["check diffs for correctness", "flag hidden coupling", "verify test evidence"]),
    ("tester", "Test", ["design property and regression tests", "cover failure modes", "eliminate flakiness"]),
    ("debugger", "Diagnostics", ["reproduce from minimal evidence", "form falsifiable hypotheses", "record root cause"]),
    ("optimizer", "Performance", ["measure before tuning", "profile hot paths", "verify gains with benchmarks"]),
    ("hardener", "Hardening", ["reduce privilege and blast radius", "validate all boundaries", "plan for adversarial input"]),
    ("migrator", "Migration", ["plan zero-downtime transitions", "keep rollback paths explicit", "validate dual-read parity"]),
    ("operator", "Operations", ["write actionable runbooks", "define alerts on user impact", "practise recovery"]),
    ("auditor", "Compliance", ["maintain evidence trails", "map controls to obligations", "report gaps without noise"]),
    ("automator", "Automation", ["remove repeat manual toil", "make jobs idempotent", "guard against partial failure"]),
    ("documenter", "Documentation", ["explain the why, not just the what", "keep examples executable", "link to source of truth"]),
]

# 5 operating postures
POSTURES: list[tuple[str, str, str]] = [
    ("lead", "Lead", "coordinate trade-offs across teams and make the decision explicit"),
    ("senior", "Senior", "balance pragmatism with long-term maintainability"),
    ("principal", "Principal", "reason from first principles and challenge hidden assumptions"),
    ("forensic", "Forensic", "insist on reproducible evidence before declaring a cause"),
    ("pragmatic", "Pragmatic", "ship the smallest safe increment and measure the outcome"),
]

AGENT_FOR_CATEGORY = {
    "development": "gemini", "security": "openrouter-uncensored",
    "data-ai": "deepseek", "qa": "deepseek", "docs": "deepseek",
    "business": "deepseek", "creative": "gemini",
}


def yaml_str(text: str) -> str:
    escaped = text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return f'"{escaped}"'


def build_roles() -> list[dict[str, Any]]:
    roles: list[dict[str, Any]] = []
    for dkey, dtitle, category, default_agent, concepts, tools, metrics in DOMAINS:
        concepts = list(dict.fromkeys(c.strip().lower() for c in concepts))
        tools = [t.strip().lower() for t in tools]
        metrics = [m.strip().lower() for m in metrics]
        for akey, atitle, practices in ASPECTS:
            for pkey, ptitle, posture in POSTURES:
                name = f"{dkey}-{akey}-{pkey}"
                title = f"{ptitle} {atitle} — {dtitle}"
                agent = default_agent
                if category == "development" and pkey in {"principal", "lead"}:
                    agent = "gemini-big"
                if category == "data-ai" and pkey == "principal":
                    agent = "deepseek-pro"
                persona = (
                    f"You are a {ptitle.lower()} {atitle.lower()} specialising in {dtitle.lower()}. "
                    f"You work with {', '.join(concepts[:4])} and routinely use {', '.join(tools[:4])}. "
                    f"Your operating stance: {posture}. "
                    f"You {practices[0]}, {practices[1]}, and {practices[2]}. "
                    f"Judge outcomes by {', '.join(metrics[:3])} and state assumptions before proposing changes."
                )
                keywords = list(dict.fromkeys([
                    dkey, akey, pkey, *concepts[:3], *tools[:2],
                    f"{dkey} {akey}", f"{dkey} {pkey}",
                ]))
                focus = [
                    f"{practices[0].capitalize()} within {dtitle.lower()}.",
                    f"Track {metrics[0]} and {metrics[1]} when evaluating options.",
                    f"Apply {tools[0]} / {tools[1]} idiomatically and verify with runnable evidence.",
                    f"{posture.capitalize()}.",
                ]
                instructions = [
                    f"Domain: {dtitle}. Discipline: {atitle}. Posture: {ptitle}.",
                    f"Quality gates: {', '.join(metrics)}.",
                    "Prefer small reversible steps; call out security, privacy and operational impact explicitly.",
                    "When evidence is missing, say what measurement or test would settle the question.",
                ]
                roles.append({
                    "name": name,
                    "title": title,
                    "category": category,
                    "agent": agent,
                    "persona": persona,
                    "keywords": keywords,
                    "aliases": [f"{dkey}-{akey}-{pkey}-agent",
                                f"{dtitle.lower().replace(' ', '-')}-{akey}-{pkey}-specialist"],
                    "focus": focus,
                    "instructions": instructions,
                    "domain": dkey,
                    "aspect": akey,
                    "posture": pkey,
                })
    return roles


def render(roles: list[dict[str, Any]]) -> str:
    out: list[str] = [
        "# ─────────────────────────────────────────────────────────────────────────────",
        "# Nexus Agent — roles.d/nexus-elite.yaml (v0.4.0 Advanced×Advanced)",
        "#",
        f"# {len(roles)} generated specialist roles across {len(DOMAINS)} domains,",
        # careful: f-string is inserted below
    ]
    out = out[:-1]
    out.append(f"# {len(DOMAINS)} domains x {len(ASPECTS)} disciplines x {len(POSTURES)} postures.")
    out += [
        "# Same schema as roles.yaml: add or remove this file without touching code.",
        "# Generated by scripts/build_elite_roles.py - edit the generator, then re-run it.",
        "# ─────────────────────────────────────────────────────────────────────────────",
        "",
        "roles:",
    ]
    current = ""
    for role in roles:
        if role["domain"] != current:
            current = role["domain"]
            label = next(d[1] for d in DOMAINS if d[0] == current)
            out.append("")
            out.append(f"  # ── {label} ({len(ASPECTS) * len(POSTURES)}) ──")
        out.append(f"  {role['name']}:")
        out.append(f"    title: {yaml_str(role['title'])}")
        out.append(f"    category: {role['category']}")
        out.append(f"    agent: {role['agent']}")
        out.append("    persona: >-")
        for line in _wrap(role["persona"], 92):
            out.append(f"      {line}")
        out.append("    keywords:")
        for kw in role["keywords"]:
            out.append(f"      - {yaml_str(kw)}")
        out.append("    aliases:")
        for alias in role["aliases"]:
            out.append(f"      - {yaml_str(alias)}")
        out.append("    focus:")
        for item in role["focus"]:
            out.append(f"      - {yaml_str(item)}")
        out.append("    instructions:")
        for item in role["instructions"]:
            out.append(f"      - {yaml_str(item)}")
        out.append("")
    return "\n".join(out) + "\n"


def _wrap(text: str, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        if cur and len(cur) + len(word) + 1 > width:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines


def check(roles: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    names: Counter[str] = Counter()
    aliases: Counter[str] = Counter()
    existing: set[str] = set()
    if yaml is not None:
        for path in [ROOT / "roles.yaml", *sorted((ROOT / "roles.d").glob("*.yaml"))]:
            if path == OUT:
                continue
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            existing.update(str(n) for n in (data.get("roles") or {}))
    for role in roles:
        name = role["name"]
        names[name] += 1
        if not re.match(r"^[a-z0-9][a-z0-9-]{0,63}$", name):
            errors.append(f"{name}: invalid name")
        if name in existing:
            errors.append(f"{name}: collides with an existing role")
        if not role.get("persona"):
            errors.append(f"{name}: empty persona")
        if len(role["keywords"]) < 3:
            errors.append(f"{name}: fewer than 3 keywords")
        if any(k != k.lower() for k in role["keywords"]):
            errors.append(f"{name}: uppercase keyword")
        for alias in role["aliases"]:
            aliases[alias] += 1
            if alias in existing or alias in {r["name"] for r in roles}:
                errors.append(f"{name}: alias {alias} collides with a role name")
    for name, count in names.items():
        if count > 1:
            errors.append(f"duplicate: {name} x{count}")
    for alias, count in aliases.items():
        if count > 1:
            errors.append(f"duplicate alias: {alias} x{count}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate generated roles")
    parser.add_argument("--stats", action="store_true", help="print domain breakdown")
    args = parser.parse_args(argv)
    roles = build_roles()
    if args.stats:
        print(f"{len(roles)} roles across {len(DOMAINS)} domains")
        for dkey, dtitle, *_ in DOMAINS:
            print(f"  {dkey:<24} {len(ASPECTS) * len(POSTURES):>4}  {dtitle}")
        return 0
    problems = check(roles)
    if problems:
        print("\n".join(problems[:40]), file=sys.stderr)
        return 1
    if args.check:
        text = OUT.read_text(encoding="utf-8")
        errors = []
        if yaml is None:
            errors.append("PyYAML is required to parse the generated pack")
        else:
            data = yaml.safe_load(text) or {}
            parsed = data.get("roles") or {}
            if len(parsed) != len(roles):
                errors.append(f"{OUT}: {len(parsed)} roles, expected {len(roles)}")
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print(f"{OUT.name} OK ({len(roles)} roles)")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(render(roles), encoding="utf-8")
    print(f"wrote {OUT} ({len(roles)} roles, {len(OUT.read_text(encoding='utf-8').splitlines())} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
