"""Parse a model's markdown plan into an operator-tickable checklist.

The workflow is deliberately simple and offline:
1. ``nexus plan draft --task "..."`` produces a structured plan document with
   numbered steps, risk tags and estimated effort.
2. The operator ticks off steps (``nexus plan tick <index>``) or edits the
   YAML file ``.nexus/plan.yaml`` directly.
3. ``nexus plan approve`` validates that every required step is acknowledged
   and emits a compact apply-brief for the next agent run.

No step is ever executed by this module; it is an approval surface only.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

STEP = re.compile(r"^\s*(?:[-*]\s*(?:\[([ xX])\]\s*)?|(\d+)[.)]\s*)(.+?)\s*$")
RISK = re.compile(r"\[(read|write|danger|safe)\]", re.IGNORECASE)


@dataclass
class CheckItem:
    index: int
    text: str
    checked: bool = False
    risk: str = "write"
    note: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Plan:
    task: str = ""
    role: str = ""
    items: list[CheckItem] = field(default_factory=list)
    approved: bool = False
    approval_note: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {"task": self.task, "role": self.role, "approved": self.approved,
                "approval_note": self.approval_note,
                "items": [i.to_dict() for i in self.items]}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Plan":
        return cls(
            task=str(data.get("task") or ""),
            role=str(data.get("role") or ""),
            approved=bool(data.get("approved", False)),
            approval_note=str(data.get("approval_note") or ""),
            items=[CheckItem(index=int(i.get("index", n + 1)),
                             text=str(i.get("text", "")),
                             checked=bool(i.get("checked", False)),
                             risk=str(i.get("risk", "write")),
                             note=str(i.get("note", "")))
                   for n, i in enumerate(data.get("items") or []) if isinstance(i, dict)],
        )

    @property
    def total(self) -> int:
        return len(self.items)

    @property
    def completed(self) -> int:
        return sum(1 for i in self.items if i.checked)

    @property
    def progress(self) -> float:
        return (self.completed / self.total) if self.total else 0.0

    def tick(self, index: int, value: bool = True) -> CheckItem:
        for item in self.items:
            if item.index == index:
                item.checked = value
                return item
        raise KeyError(f"no step #{index}")

    def save(self, workspace: Path) -> Path:
        path = Path(workspace) / ".nexus" / "plan.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        if yaml is not None:
            path.write_text(yaml.safe_dump(self.to_dict(), sort_keys=False,
                                           allow_unicode=True), encoding="utf-8")
        else:
            path.write_text(json.dumps(self.to_dict(), indent=2, ensure_ascii=False), encoding="utf-8")
        return path

    @classmethod
    def load(cls, workspace: Path) -> "Plan":
        path = Path(workspace) / ".nexus" / "plan.yaml"
        if not path.is_file():
            return cls()
        raw = path.read_text(encoding="utf-8")
        data = (yaml.safe_load(raw) if yaml is not None else None) or {}
        if not isinstance(data, dict):
            return cls()
        return cls.from_dict(data)

    def apply_brief(self) -> str:
        lines = [f"# Approved apply brief — {self.task or '(untitled)'}"]
        if self.role:
            lines.append(f"role: {self.role}")
        lines.append("")
        for item in self.items:
            lines.append(f"{item.index}. [{'x' if item.checked else ' '}] ({item.risk}) {item.text}"
                         + (f" — {item.note}" if item.note else ""))
        lines.append("")
        lines.append(f"Approved: {'yes' if self.approved else 'no'}  "
                     f"Steps acknowledged: {self.completed}/{self.total}")
        return "\n".join(lines)


def parse_plan(text: str, *, task: str = "", role: str = "") -> Plan:
    """Extract a checklist from markdown bullets or numbered lines."""
    plan = Plan(task=task, role=role)
    for line in text.splitlines():
        match = STEP.match(line)
        if not match:
            continue
        checked = match.group(1) is not None and match.group(1).lower() == "x"
        body = match.group(3).strip()
        risk_match = RISK.search(body)
        risk = risk_match.group(1).lower() if risk_match else "write"
        body = RISK.sub("", body).strip(" -:·")
        if not body:
            continue
        plan.items.append(CheckItem(index=plan.total + 1, text=body,
                                    checked=checked, risk=risk))
    return plan


def draft_plan(task: str, *, role: str = "general") -> Plan:
    """Build a safe default checklist for a task before any model has run."""
    steps = [
        ("Clarify acceptance criteria and constraints", "read"),
        ("Inspect existing files and relevant tests", "read"),
        ("Implement the smallest correct change", "write"),
        ("Run tests and verify the behaviour", "write"),
        ("Review diff for secrets, scope and regressions", "read"),
        ("Summarise changes and remaining risks", "read"),
    ]
    return Plan(
        task=task, role=role,
        items=[CheckItem(index=i + 1, text=t, risk=r, checked=False)
               for i, (t, r) in enumerate(steps)],
    )


def render_checklist(plan: Plan) -> str:
    lines = [f"Plan: {plan.task or '(untitled)'}  "
             f"({plan.completed}/{plan.total} acknowledged, {plan.progress:.0%})"]
    for item in plan.items:
        mark = "x" if item.checked else " "
        lines.append(f"  {item.index:>2}. [{mark}] ({item.risk:<6}) {item.text}")
    if plan.approved:
        lines.append("Status: APPROVED")
    return "\n".join(lines)


def render_prompt(plan: Plan) -> str:
    """Compact instruction block to prepend to an apply run."""
    unchecked = [i for i in plan.items if not i.checked]
    lines = ["Follow this approved plan strictly. Do not add unapproved scope."]
    for item in plan.items:
        lines.append(f"{item.index}. [{'done' if item.checked else 'TODO'}] {item.text}")
    if unchecked:
        lines.append(f"Note: {len(unchecked)} step(s) were left unchecked by the operator; "
                     "confirm before performing them.")
    return "\n".join(lines)
