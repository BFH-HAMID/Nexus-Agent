"""Declarative, deterministic policy evaluation.

A policy bundle is a YAML file:

    version: 1
    rules:
      - id: block-shell-curl
        when:
          tool: shell
          arg_pattern: "curl\\s+.*\\|\\s*sh"
        effect: deny
        reason: "pipe-to-shell is forbidden"
      - id: restrict-egress
        when:
          tool: http_request
          host_not_in: ["api.github.com", "pypi.org"]
        effect: ask
        reason: "external host not on the allowlist"

Rules are evaluated top to bottom. ``deny`` wins immediately, ``ask`` wins
unless a later ``deny`` fires, and ``allow`` short-circuits only when no
``ask``/``deny`` matched (explicit allow is an override with a reason).
The engine is pure: it never executes a tool or sends traffic; ``simulate``
takes a canned request and returns the exact decision the live gate would make.
"""

from __future__ import annotations

import fnmatch
import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

EFFECTS = frozenset({"allow", "ask", "deny", "log"})
DEFAULT_BUNDLE_DIR = Path(__file__).resolve().parent / "bundles"


@dataclass(frozen=True)
class Rule:
    id: str
    effect: str
    when: dict[str, Any] = field(default_factory=dict)
    reason: str = ""
    priority: int = 0
    enabled: bool = True

    @classmethod
    def from_dict(cls, data: dict[str, Any], index: int = 0) -> "Rule":
        return cls(
            id=str(data.get("id") or f"rule-{index}"),
            effect=str(data.get("effect", "ask")).lower(),
            when=dict(data.get("when") or {}),
            reason=str(data.get("reason", "")),
            priority=int(data.get("priority", 0)),
            enabled=bool(data.get("enabled", True)),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Decision:
    effect: str
    rule_id: str
    reason: str
    matched: list[str] = field(default_factory=list)

    @property
    def allowed(self) -> bool:
        return self.effect in {"allow", "log"}

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class PolicyBundle:
    name: str
    description: str = ""
    rules: list[Rule] = field(default_factory=list)
    source: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any], *, name: str = "", source: str = "") -> "PolicyBundle":
        rules = [Rule.from_dict(r, i) for i, r in enumerate(data.get("rules") or [])
                 if isinstance(r, dict)]
        return cls(
            name=name or str(data.get("name") or "unnamed"),
            description=str(data.get("description", "")),
            rules=rules,
            source=source,
        )

    def to_dict(self) -> dict[str, Any]:
        return {"version": 1, "name": self.name, "description": self.description,
                "rules": [r.to_dict() for r in self.rules]}


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return [str(v) for v in value]


def _match_one(pattern: str, value: str) -> bool:
    if pattern.startswith("re:") or (pattern.startswith("/") and pattern.endswith("/")):
        expr = pattern[3:] if pattern.startswith("re:") else pattern[1:-1]
        try:
            return re.search(expr, value, re.IGNORECASE) is not None
        except re.error:
            return False
    if any(ch in pattern for ch in "*?["):
        return fnmatch.fnmatch(value.lower(), pattern.lower())
    return pattern.lower() in value.lower()


def rule_matches(rule: Rule, request: dict[str, Any]) -> bool:
    """True when every condition in ``rule.when`` holds for ``request``."""
    if not rule.enabled:
        return False
    conditions = rule.when
    if not conditions:
        return False
    tool = str(request.get("tool") or "")
    args = request.get("args") if isinstance(request.get("args"), dict) else {}
    arg_text = json.dumps(args, sort_keys=True, ensure_ascii=False) if args else str(request.get("preview") or "")
    role = str(request.get("role") or "")
    risk = str(request.get("risk") or "")
    host = str(request.get("host") or "")
    path = str(request.get("path") or "")
    text = str(request.get("text") or "")

    for key, expected in conditions.items():
        if key == "tool":
            if not any(_match_one(p, tool) for p in _as_list(expected)):
                return False
        elif key == "tool_not":
            if any(_match_one(p, tool) for p in _as_list(expected)):
                return False
        elif key == "role":
            if not any(_match_one(p, role) for p in _as_list(expected)):
                return False
        elif key == "risk":
            if risk.lower() not in {p.lower() for p in _as_list(expected)}:
                return False
        elif key == "arg_pattern":
            if not any(_match_one(p, arg_text) for p in _as_list(expected)):
                return False
        elif key == "arg_not_pattern":
            if any(_match_one(p, arg_text) for p in _as_list(expected)):
                return False
        elif key == "host_in":
            if host.lower() not in {p.lower() for p in _as_list(expected)}:
                return False
        elif key == "host_not_in":
            if host.lower() in {p.lower() for p in _as_list(expected)}:
                return False
        elif key == "path_pattern":
            if not any(_match_one(p, path) for p in _as_list(expected)):
                return False
        elif key == "text_pattern":
            if not any(_match_one(p, text) for p in _as_list(expected)):
                return False
        elif key == "requires_approval":
            if bool(request.get("approval", False)) != bool(expected):
                return False
        elif key == "tag":
            tags = set(request.get("tags") or [])
            if not set(_as_list(expected)) <= tags:
                return False
        else:
            # Unknown condition never matches: fail closed, not open.
            return False
    return True


class PolicyEngine:
    """Evaluate ordered rules across one or more bundles."""

    def __init__(self, bundles: Iterable[PolicyBundle] = ()):
        self.bundles = list(bundles)

    def add(self, bundle: PolicyBundle) -> None:
        self.bundles.append(bundle)

    @property
    def rules(self) -> list[Rule]:
        return sorted(
            (r for bundle in self.bundles for r in bundle.rules),
            key=lambda r: (-r.priority, r.id),
        )

    def evaluate(self, request: dict[str, Any]) -> Decision:
        """Return the effective decision for one tool/action request."""
        matched: list[str] = []
        choice: Decision | None = None
        for rule in self.rules:
            if rule.effect not in EFFECTS or not rule_matches(rule, request):
                continue
            matched.append(rule.id)
            if rule.effect == "deny":
                return Decision("deny", rule.id, rule.reason, matched)
            if rule.effect == "ask" and (choice is None or choice.effect in {"allow", "log"}):
                choice = Decision("ask", rule.id, rule.reason, matched.copy())
            elif rule.effect == "allow" and choice is None:
                choice = Decision("allow", rule.id, rule.reason, matched.copy())
            elif rule.effect == "log" and choice is None:
                choice = Decision("log", rule.id, rule.reason, matched.copy())
        return choice or Decision("ask", "default", "no matching rule; default ask", matched)

    def simulate(self, requests: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
        """Dry-run a sequence of requests, returning request + decision pairs."""
        return [{"request": req, "decision": self.evaluate(req).to_dict()} for req in requests]

    def stats(self) -> dict[str, Any]:
        rules = self.rules
        by_effect: dict[str, int] = {}
        for rule in rules:
            by_effect[rule.effect] = by_effect.get(rule.effect, 0) + 1
        return {"bundles": len(self.bundles), "rules": len(rules), "by_effect": by_effect,
                "bundle_names": [b.name for b in self.bundles]}


def load_bundle(path: Path) -> PolicyBundle:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) if yaml else {}
    return PolicyBundle.from_dict(data or {}, name=path.stem, source=str(path))


def load_engine(workspace: Path, *, builtin: bool = True) -> PolicyEngine:
    """Load shipped bundles plus ``<workspace>/policies/*.yaml``."""
    engine = PolicyEngine()
    if builtin and DEFAULT_BUNDLE_DIR.is_dir():
        for path in sorted(DEFAULT_BUNDLE_DIR.glob("*.yaml")):
            engine.add(load_bundle(path))
    local = Path(workspace) / ".nexus" / "policies"
    if local.is_dir():
        for path in sorted(local.glob("*.yaml")):
            engine.add(load_bundle(path))
    return engine
