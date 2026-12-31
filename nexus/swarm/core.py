"""Deterministic parallel task DAG with independent specialist fan-out.

A swarm is a small YAML/JSON document:

    goal: "Audit the auth module"
    tasks:
      - id: threat
        role: threat-modeler
        prompt: "List threats in auth/"
      - id: code
        role: security-audit
        prompt: "Review auth/ for vulnerabilities"
      - id: verdict
        depends_on: [threat, code]
        role: security-architect
        prompt: "Merge findings and rank by severity"
        quorum: 2

Tasks whose dependencies are satisfied run concurrently in a thread pool.
``runner(task, context)`` is injected by the caller (an offline scripted
runner in tests, a real provider-backed agent in production), so this module
has no network dependency. ``quorum > 1`` fans the task out to ``quorum``
independent calls and keeps the majority/consensus result; disagreements are
reported explicitly rather than silently dropped.
"""

from __future__ import annotations

import json
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]


@dataclass
class SwarmTask:
    id: str
    prompt: str
    role: str = "general"
    depends_on: list[str] = field(default_factory=list)
    quorum: int = 1
    timeout: float = 60.0

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SwarmTask":
        return cls(
            id=str(data.get("id", "")),
            prompt=str(data.get("prompt", "")),
            role=str(data.get("role", "general")),
            depends_on=[str(x) for x in (data.get("depends_on") or [])],
            quorum=max(1, int(data.get("quorum") or 1)),
            timeout=float(data.get("timeout") or 60.0),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SwarmNode:
    task: SwarmTask
    outputs: list[str] = field(default_factory=list)
    consensus: str = ""
    agreement: float = 1.0
    started: float = 0.0
    elapsed: float = 0.0
    error: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {"task": self.task.to_dict(), "outputs": self.outputs,
                "consensus": self.consensus, "agreement": self.agreement,
                "started": self.started, "elapsed": round(self.elapsed, 4),
                "error": self.error}


@dataclass
class SwarmResult:
    goal: str
    nodes: list[SwarmNode] = field(default_factory=list)
    ok: bool = True
    errors: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {"goal": self.goal, "ok": self.ok,
                "errors": self.errors, "nodes": [n.to_dict() for n in self.nodes]}

    def render(self) -> str:
        lines = [f"Swarm: {self.goal}  ({'ok' if self.ok else 'FAILED'})"]
        for node in self.nodes:
            head = f"  [{node.task.id}] {node.task.role}  quorum={node.task.quorum}  " \
                   f"agreement={node.agreement:.0%}  {node.elapsed:.3f}s"
            lines.append(head)
            if node.error:
                lines.append(f"    error: {node.error}")
            else:
                lines.append(f"    → {node.consensus[:220]}")
        if self.errors:
            lines.append("Errors: " + "; ".join(self.errors))
        return "\n".join(lines)


def parse_swarm_yaml(text: str) -> tuple[str, list[SwarmTask]]:
    data = yaml.safe_load(text) if yaml is not None else json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("swarm definition must be a mapping")
    tasks = [SwarmTask.from_dict(t) for t in (data.get("tasks") or []) if isinstance(t, dict)]
    return str(data.get("goal") or ""), tasks


class Swarm:
    """Execute a validated DAG of tasks with bounded parallelism."""

    def __init__(self, *, max_workers: int = 4, clock: Callable[[], float] = time.time):
        self.max_workers = max(1, max_workers)
        self.clock = clock

    @staticmethod
    def validate(tasks: list[SwarmTask]) -> list[str]:
        errors: list[str] = []
        ids = [t.id for t in tasks]
        counts = Counter(ids)
        for ident, n in counts.items():
            if n > 1:
                errors.append(f"duplicate task id: {ident}")
        known = set(ids)
        for task in tasks:
            if not task.id:
                errors.append("task with empty id")
            for dep in task.depends_on:
                if dep not in known:
                    errors.append(f"{task.id}: unknown dependency {dep}")
                if dep == task.id:
                    errors.append(f"{task.id}: self-dependency")
        # cycle detection (DFS)
        graph = {t.id: t.depends_on for t in tasks}
        state: dict[str, int] = {}

        def walk(node: str, stack: list[str]) -> None:
            state[node] = 1
            for dep in graph.get(node, []):
                if state.get(dep) == 1:
                    errors.append("cycle: " + " -> ".join([*stack, node, dep]))
                elif state.get(dep, 0) == 0 and dep in graph:
                    walk(dep, [*stack, node])
            state[node] = 2

        for ident in graph:
            if state.get(ident, 0) == 0:
                walk(ident, [])
        return errors

    def run(self, goal: str, tasks: list[SwarmTask],
            runner: Callable[[SwarmTask, dict[str, str], int], str],
            *, context: dict[str, str] | None = None) -> SwarmResult:
        """Run the DAG; ``runner(task, upstream_outputs, vote_index) -> str``."""
        problems = self.validate(tasks)
        if problems:
            return SwarmResult(goal=goal, ok=False, errors=problems)
        result = SwarmResult(goal=goal)
        done: dict[str, SwarmNode] = {}
        lock = threading.Lock()
        pending = {t.id: t for t in tasks}

        while pending:
            ready = [t for t in pending.values() if all(d in done and not done[d].error
                                                         for d in t.depends_on)]
            blocked = [t for t in pending.values() if any(d in done and done[d].error
                                                          for d in t.depends_on)]
            for task in blocked:
                node = SwarmNode(task=task, error="upstream failure")
                with lock:
                    done[task.id] = node
                    result.nodes.append(node)
                    result.errors.append(f"{task.id}: skipped (upstream failure)")
                del pending[task.id]
            if not ready:
                for task in list(pending.values()):
                    node = SwarmNode(task=task, error="unresolved dependencies / cycle")
                    done[task.id] = node
                    result.nodes.append(node)
                    result.errors.append(f"{task.id}: unresolved dependencies")
                break

            with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
                futures: dict[Any, SwarmTask] = {}
                for task in ready:
                    upstream = {d: done[d].consensus for d in task.depends_on}
                    for vote in range(task.quorum):
                        fut = pool.submit(self._invoke, runner, task, upstream, vote)
                        futures[fut] = task
                    del pending[task.id]
                buckets: dict[str, list[tuple[int, float, str, str]]] = {}
                for fut in as_completed(futures):
                    task = futures[fut]
                    vote, start, output, error = fut.result()
                    buckets.setdefault(task.id, []).append((vote, start, output, error))
                for task in ready:
                    entries = sorted(buckets.get(task.id, []), key=lambda e: e[0])
                    outputs = [e[2] for e in entries if not e[3]]
                    errors = [e[3] for e in entries if e[3]]
                    if not outputs:
                        node = SwarmNode(task=task, error="; ".join(errors) or "no outputs")
                    else:
                        tally = Counter(outputs)
                        best, count = tally.most_common(1)[0]
                        node = SwarmNode(
                            task=task, outputs=outputs, consensus=best,
                            agreement=round(count / len(entries), 4),
                            started=min(e[1] for e in entries),
                            elapsed=max(self.clock() - e[1] for e in entries),
                            error="; ".join(errors) if errors else "",
                        )
                    done[task.id] = node
                    result.nodes.append(node)
                    if node.error and not node.consensus:
                        result.errors.append(f"{task.id}: {node.error}")
        result.ok = not result.errors
        return result

    def _invoke(self, runner, task, upstream, vote):
        start = self.clock()
        try:
            out = str(runner(task, dict(upstream), vote) or "")
            return vote, start, out, ""
        except Exception as exc:  # noqa: BLE001 - worker failure must not kill the DAG
            return vote, start, "", str(exc)
