"""Append-only session timeline with branching checkpoints.

A timeline stores snapshots of a run under ``.nexus/timeline/<session>.json``:
each checkpoint has an id, an optional parent (so branches are explicit), a
label, a timestamp, the task, role, status, messages and a set of changed
files. ``diff_checkpoints`` compares two checkpoints of the same session and
reports added/removed/changed messages and files — useful for "what did that
run actually do?" and for resuming from an earlier point.
"""

from __future__ import annotations

import json
import re
import time
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

SLUG = re.compile(r"[^a-z0-9_-]+")


@dataclass
class Checkpoint:
    id: str
    parent: str = ""
    label: str = ""
    task: str = ""
    role: str = ""
    status: str = "running"
    ts: float = field(default_factory=time.time)
    messages: list[dict[str, Any]] = field(default_factory=list)
    files: dict[str, str] = field(default_factory=dict)
    meta: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Checkpoint":
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


class Timeline:
    """One named session's ordered checkpoints."""

    def __init__(self, workspace: Path, session: str = ""):
        self.dir = Path(workspace).resolve() / ".nexus" / "timeline"
        self.session = SLUG.sub("-", (session or "").strip().lower()).strip("-") or "default"
        self.path = self.dir / f"{self.session}.json"
        self._data: dict[str, Any] | None = None

    def _load(self) -> dict[str, Any]:
        if self._data is None:
            if self.path.is_file():
                try:
                    self._data = json.loads(self.path.read_text(encoding="utf-8"))
                except ValueError:
                    self._data = {"version": 1, "session": self.session, "checkpoints": []}
            else:
                self._data = {"version": 1, "session": self.session, "checkpoints": []}
        return self._data

    def _save(self) -> None:
        self.dir.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self._load(), indent=2, ensure_ascii=False), encoding="utf-8")
        tmp.replace(self.path)

    def checkpoints(self) -> list[Checkpoint]:
        return [Checkpoint.from_dict(c) for c in self._load().get("checkpoints") or []]

    def get(self, checkpoint_id: str) -> Checkpoint | None:
        for cp in self.checkpoints():
            if cp.id == checkpoint_id:
                return cp
        return None

    def latest(self, *, label: str = "") -> Checkpoint | None:
        rows = [c for c in self.checkpoints() if not label or c.label == label]
        return rows[-1] if rows else None

    def add(self, *, label: str = "", task: str = "", role: str = "",
            status: str = "running", parent: str | None = None,
            messages: list[dict[str, Any]] | None = None,
            files: dict[str, str] | None = None,
            meta: dict[str, Any] | None = None) -> Checkpoint:
        rows = self.checkpoints()
        cp = Checkpoint(
            id=uuid.uuid4().hex[:10],
            parent=parent if parent is not None else (rows[-1].id if rows else ""),
            label=label, task=task, role=role, status=status,
            messages=list(messages or []), files=dict(files or {}), meta=dict(meta or {}),
        )
        self._load()["checkpoints"].append(cp.to_dict())
        self._save()
        return cp

    def branch(self, from_id: str, label: str = "branch") -> Checkpoint:
        origin = self.get(from_id)
        if origin is None:
            raise KeyError(f"unknown checkpoint: {from_id}")
        return self.add(label=label, task=origin.task, role=origin.role,
                        status="branched", parent=origin.id,
                        messages=list(origin.messages), files=dict(origin.files),
                        meta=dict(origin.meta))

    def lineage(self, checkpoint_id: str) -> list[Checkpoint]:
        by_id = {c.id: c for c in self.checkpoints()}
        out: list[Checkpoint] = []
        seen: set[str] = set()
        cur = by_id.get(checkpoint_id)
        while cur and cur.id not in seen:
            seen.add(cur.id)
            out.append(cur)
            cur = by_id.get(cur.parent)
        return list(reversed(out))

    def diff(self, left_id: str, right_id: str) -> dict[str, Any]:
        left, right = self.get(left_id), self.get(right_id)
        if left is None or right is None:
            raise KeyError("unknown checkpoint id")
        return diff_checkpoints(left, right)

    @staticmethod
    def sessions(workspace: Path) -> list[dict[str, Any]]:
        directory = Path(workspace).resolve() / ".nexus" / "timeline"
        if not directory.is_dir():
            return []
        out = []
        for path in sorted(directory.glob("*.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                cps = data.get("checkpoints") or []
                out.append({"session": path.stem, "checkpoints": len(cps),
                            "last_ts": cps[-1].get("ts", 0) if cps else 0,
                            "last_task": cps[-1].get("task", "") if cps else ""})
            except (OSError, ValueError):
                continue
        return sorted(out, key=lambda r: -r["last_ts"])


def diff_checkpoints(left: Checkpoint, right: Checkpoint) -> dict[str, Any]:
    """Compare two checkpoints, returning structural changes."""
    def msg_key(m: dict[str, Any]) -> str:
        return json.dumps({"role": m.get("role", ""), "content": m.get("content", "")},
                          sort_keys=True, ensure_ascii=False)

    lmsgs = {msg_key(m): m for m in left.messages}
    rmsgs = {msg_key(m): m for m in right.messages}
    lfiles, rfiles = left.files, right.files
    return {
        "left": left.id, "right": right.id,
        "status": [left.status, right.status],
        "messages_added": [rmsgs[k] for k in rmsgs if k not in lmsgs],
        "messages_removed": [lmsgs[k] for k in lmsgs if k not in rmsgs],
        "files_added": sorted(set(rfiles) - set(lfiles)),
        "files_removed": sorted(set(lfiles) - set(rfiles)),
        "files_changed": sorted(k for k in set(lfiles) & set(rfiles) if lfiles[k] != rfiles[k]),
    }
