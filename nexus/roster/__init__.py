"""Typed Python catalogue of the 1500 v0.4.0 elite specialists.

The authoritative role definitions remain YAML (``roles.yaml`` + ``roles.d/``),
which ``nexus/config.py`` loads. This package offers a structured, importable
view of the same roster with direct links to each role's handbook, mission and
teams — useful for offline tooling, code completion and tests without parsing
multi-megabyte YAML files.

    from nexus.roster import get, load_domain, search, domains
    entry = get("cloud-native-architect-lead")
"""

from __future__ import annotations

import importlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

DOMAINS: tuple[str, ...] = (
    "cloud-native", "distributed-systems", "platform-engineering", "observability",
    "reliability", "security-engineering", "appsec", "cryptography", "identity",
    "data-engineering", "analytics", "ml-systems", "llm-engineering", "agent-safety",
    "frontend-architecture", "backend-architecture", "database-engineering",
    "api-design", "testing-architecture", "performance", "developer-experience",
    "release-engineering", "edge-iot", "finance-ops", "bengali-ai",
)


@dataclass(frozen=True)
class RosterEntry:
    name: str
    title: str
    category: str
    agent: str
    domain: str
    source: str
    keywords: tuple[str, ...]
    aliases: tuple[str, ...]
    focus: tuple[str, ...]
    teams: tuple[str, ...]
    handbook: str
    mission: str

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "RosterEntry":
        return cls(
            name=str(data["name"]), title=str(data["title"]),
            category=str(data["category"]), agent=str(data["agent"]),
            domain=str(data["domain"]), source=str(data["source"]),
            keywords=tuple(str(k) for k in data.get("keywords") or ()),
            aliases=tuple(str(a) for a in data.get("aliases") or ()),
            focus=tuple(str(f) for f in data.get("focus") or ()),
            teams=tuple(str(t) for t in data.get("teams") or ()),
            handbook=str(data.get("handbook", "")),
            mission=str(data.get("mission", "")),
        )

    def to_dict(self) -> dict[str, Any]:
        from dataclasses import asdict
        return asdict(self)


def load_domain(domain: str) -> dict[str, RosterEntry]:
    """Return every entry for one domain, or an empty dict if unknown."""
    if domain not in DOMAINS:
        return {}
    mod = importlib.import_module(f".{domain}", __name__)
    return {name: RosterEntry.from_dict(data)
            for name, data in (mod.ENTRIES or {}).items()}


def all_entries() -> dict[str, RosterEntry]:
    out: dict[str, RosterEntry] = {}
    for domain in DOMAINS:
        out.update(load_domain(domain))
    return out


def _domain_of(name: str) -> str | None:
    # Longest matching domain key wins ("cloud-native" before "cloud").
    for domain in sorted(DOMAINS, key=len, reverse=True):
        if name.startswith(domain + "-"):
            return domain
    return None


def get(name: str) -> RosterEntry | None:
    domain = _domain_of(name)
    if domain is None:
        return None
    return load_domain(domain).get(name)


def search(query: str, *, limit: int = 50) -> list[RosterEntry]:
    needle = query.strip().lower()
    if not needle:
        return []
    hits = [e for e in all_entries().values()
            if needle in e.name or needle in e.title.lower()
            or any(needle in k for k in e.keywords)]
    hits.sort(key=lambda e: (abs(len(e.name) - len(needle)), e.name))
    return hits[:limit]


def iter_entries() -> Iterator[RosterEntry]:
    for domain in DOMAINS:
        yield from load_domain(domain).values()


def handbook_path(name: str, repo_root: Path | None = None) -> Path | None:
    entry = get(name)
    if entry is None:
        return None
    root = repo_root or Path(__file__).resolve().parent.parent.parent
    path = root / entry.handbook
    return path if path.is_file() else None


__all__ = ["DOMAINS", "RosterEntry", "all_entries", "get", "handbook_path",
           "iter_entries", "load_domain", "search"]
