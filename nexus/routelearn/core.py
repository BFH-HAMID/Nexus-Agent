"""Teach the router from operator corrections, locally and reversibly.

Each time the user overrides an auto-selected role with ``/role <name>``, the
learner records the original task, the predicted role and the correct role.
After enough evidence it proposes (or writes, when auto-promote is enabled) a
keyword into ``.nexus/roles.yaml`` under the correct role — the same project
layer that ``nexus/config.py`` already merges over the bundled roster.
Conflicts (two roles claiming the same keyword) are detected and never
silently overwritten.
"""

from __future__ import annotations

import json
import re
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

STOP = frozenset({
    "the", "and", "for", "with", "that", "this", "from", "have", "into", "your",
    "about", "please", "make", "need", "want", "help", "task", "project", "file",
    "fix", "add", "get", "set", "run", "check", "into", "with", "from",
})
WORD = re.compile(r"[a-z][a-z0-9+#.-]{2,}")


def keywords_from_task(text: str, *, limit: int = 6) -> list[str]:
    """Extract candidate routing keywords from natural-language task text."""
    counts = Counter(w for w in WORD.findall(text.lower()) if w not in STOP)
    return [w for w, _ in counts.most_common(limit)]


@dataclass
class Override:
    ts: float
    task: str
    predicted: str
    actual: str
    keywords: list[str] = field(default_factory=list)
    applied: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Override":
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


@dataclass
class RoutingStats:
    overrides: int
    corrections: int
    accuracy: float
    top_confusions: list[dict[str, Any]]
    promoted_keywords: int

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class RouteLearner:
    def __init__(self, workspace: Path, *, min_votes: int = 2):
        self.workspace = Path(workspace).resolve()
        self.path = self.workspace / ".nexus" / "route-overrides.jsonl"
        self.local_roles = self.workspace / ".nexus" / "roles.yaml"
        self.min_votes = min_votes

    def record(self, task: str, predicted: str, actual: str, *,
               ts: float | None = None) -> Override:
        entry = Override(
            ts=ts if ts is not None else time.time(),
            task=task[:1000], predicted=predicted, actual=actual,
            keywords=keywords_from_task(task),
        )
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry.to_dict(), ensure_ascii=False) + "\n")
        return entry

    def entries(self) -> list[Override]:
        if not self.path.is_file():
            return []
        out = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            try:
                out.append(Override.from_dict(json.loads(line)))
            except (ValueError, TypeError):
                continue
        return out

    def proposed_keywords(self) -> dict[str, list[str]]:
        """Keyword -> roles that want it, with vote counts."""
        votes: dict[str, Counter[str]] = defaultdict(Counter)
        for entry in self.entries():
            if entry.predicted == entry.actual:
                continue
            for kw in entry.keywords:
                votes[kw][entry.actual] += 1
        return {
            kw: [role for role, count in counter.most_common()
                 if count >= self.min_votes]
            for kw, counter in votes.items()
        }

    def conflicts(self) -> list[dict[str, Any]]:
        return [{"keyword": kw, "roles": roles}
                for kw, roles in self.proposed_keywords().items() if len(roles) > 1]

    def existing_keywords(self) -> dict[str, set[str]]:
        """role -> lowercased keywords currently in ``.nexus/roles.yaml``."""
        if not self.local_roles.is_file() or yaml is None:
            return {}
        data = yaml.safe_load(self.local_roles.read_text(encoding="utf-8")) or {}
        out: dict[str, set[str]] = {}
        for role, cfg in (data.get("roles") or {}).items():
            if isinstance(cfg, dict):
                out[str(role)] = {
                    str(k).split(":")[0].strip().lower()
                    for k in (cfg.get("keywords") or [])
                }
        return out

    def promote(self, *, dry_run: bool = False) -> dict[str, Any]:
        """Write unambiguous, novel keywords into ``.nexus/roles.yaml``."""
        existing = self.existing_keywords()
        claimed: dict[str, str] = {kw: role for role, kws in existing.items() for kw in kws}
        additions: dict[str, list[str]] = {}
        for kw, roles in sorted(self.proposed_keywords().items()):
            if len(roles) != 1:
                continue
            role = roles[0]
            if kw in claimed:
                continue
            additions.setdefault(role, []).append(kw)
            claimed[kw] = role
        if not dry_run and additions and yaml is not None:
            data = yaml.safe_load(self.local_roles.read_text(encoding="utf-8")) if self.local_roles.is_file() else {}
            data = data if isinstance(data, dict) else {}
            roles = data.setdefault("roles", {})
            for role, kws in additions.items():
                block = roles.setdefault(role, {})
                block["keywords"] = list(block.get("keywords") or []) + kws
            self.local_roles.parent.mkdir(parents=True, exist_ok=True)
            self.local_roles.write_text(
                yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
        return {"dry_run": dry_run, "additions": additions, "conflicts": self.conflicts()}

    def stats(self) -> RoutingStats:
        rows = self.entries()
        corrected = [r for r in rows if r.predicted != r.actual]
        confusions = Counter((r.predicted, r.actual) for r in corrected)
        return RoutingStats(
            overrides=len(rows),
            corrections=len(corrected),
            accuracy=round((len(rows) - len(corrected)) / len(rows), 4) if rows else 1.0,
            top_confusions=[{"predicted": p, "actual": a, "count": c}
                            for (p, a), c in confusions.most_common(10)],
            promoted_keywords=sum(len(v) for v in self.existing_keywords().values()),
        )
