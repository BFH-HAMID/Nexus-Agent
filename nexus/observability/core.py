"""Lightweight OpenTelemetry-shaped tracing for agent runs.

Spans are appended to ``.nexus/traces/<trace_id>.json`` with stable ids,
parent links, start/end timestamps, status, attributes and events. The viewer
renders a text waterfall and flags slow spans, error cascades and retry loops.
No external collector is required; export to OTLP is a plain JSON mapping.
"""

from __future__ import annotations

import json
import time
import uuid
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterator

SLOW_SPAN_MS = 2000.0


@dataclass
class Span:
    span_id: str
    trace_id: str
    name: str
    parent_id: str = ""
    start: float = field(default_factory=time.time)
    end: float = 0.0
    status: str = "ok"            # ok | error | unset
    attributes: dict[str, Any] = field(default_factory=dict)
    events: list[dict[str, Any]] = field(default_factory=list)

    @property
    def duration_ms(self) -> float:
        return round(max(0.0, self.end - self.start) * 1000, 3)

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "duration_ms": self.duration_ms}

    def to_otlp(self) -> dict[str, Any]:
        """Minimal OTLP-compatible span shape for downstream collectors."""
        return {
            "traceId": self.trace_id, "spanId": self.span_id,
            "parentSpanId": self.parent_id or None,
            "name": self.name,
            "startTimeUnixNano": str(int(self.start * 1e9)),
            "endTimeUnixNano": str(int(self.end * 1e9)),
            "status": {"code": "STATUS_CODE_ERROR" if self.status == "error" else "STATUS_CODE_OK"},
            "attributes": [{"key": k, "value": {"stringValue": str(v)}}
                           for k, v in self.attributes.items()],
        }


class Tracer:
    def __init__(self, workspace: Path, trace_id: str | None = None, *, clock=time.time):
        self.dir = Path(workspace).resolve() / ".nexus" / "traces"
        self.trace_id = trace_id or uuid.uuid4().hex[:16]
        self.path = self.dir / f"{self.trace_id}.json"
        self.clock = clock
        self.spans: list[Span] = []

    @contextmanager
    def span(self, name: str, *, parent_id: str = "", **attributes: Any) -> Iterator[Span]:
        sp = Span(span_id=uuid.uuid4().hex[:12], trace_id=self.trace_id,
                  name=name, parent_id=parent_id, start=self.clock(),
                  attributes=dict(attributes))
        self.spans.append(sp)
        try:
            yield sp
        except Exception as exc:  # noqa: BLE001
            sp.status = "error"
            sp.attributes["error"] = str(exc)
            raise
        finally:
            sp.end = self.clock()

    def event(self, name: str, *, attributes: dict[str, Any] | None = None) -> None:
        if self.spans:
            self.spans[-1].events.append({"name": name, "ts": self.clock(),
                                          "attributes": dict(attributes or {})})

    def save(self) -> Path:
        self.dir.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({
            "trace_id": self.trace_id,
            "spans": [s.to_dict() for s in self.spans],
            "anomalies": self.anomalies(),
        }, indent=2, ensure_ascii=False), encoding="utf-8")
        return self.path

    @classmethod
    def load(cls, path: Path) -> "tuple[str, list[Span]]":
        data = json.loads(path.read_text(encoding="utf-8"))
        spans = [Span(**{k: v for k, v in item.items()
                         if k in Span.__dataclass_fields__ and k != "duration_ms"})
                 for item in data.get("spans") or []]
        return str(data.get("trace_id", path.stem)), spans

    def anomalies(self) -> list[dict[str, Any]]:
        return find_anomalies(self.spans)

    @staticmethod
    def traces(workspace: Path) -> list[dict[str, Any]]:
        directory = Path(workspace).resolve() / ".nexus" / "traces"
        if not directory.is_dir():
            return []
        out = []
        for path in sorted(directory.glob("*.json"), key=lambda p: -p.stat().st_mtime):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                spans = data.get("spans") or []
                out.append({"trace_id": path.stem, "spans": len(spans),
                            "duration_ms": round(sum(s.get("duration_ms", 0) for s in spans), 2),
                            "errors": sum(1 for s in spans if s.get("status") == "error"),
                            "anomalies": len(data.get("anomalies") or [])})
            except (OSError, ValueError):
                continue
        return out


def find_anomalies(spans: list[Span]) -> list[dict[str, Any]]:
    """Deterministic hints: slow spans, error cascades, retry storms."""
    out: list[dict[str, Any]] = []
    for sp in spans:
        if sp.duration_ms >= SLOW_SPAN_MS:
            out.append({"kind": "slow_span", "span_id": sp.span_id, "name": sp.name,
                        "duration_ms": sp.duration_ms})
        if sp.status == "error":
            out.append({"kind": "error_span", "span_id": sp.span_id, "name": sp.name,
                        "message": sp.attributes.get("error", "")})
    by_name: dict[str, int] = {}
    for sp in spans:
        by_name[sp.name] = by_name.get(sp.name, 0) + 1
        if by_name[sp.name] == 3:
            out.append({"kind": "retry_loop", "name": sp.name, "count": 3})
    return out


def render_waterfall(spans: list[Span], *, width: int = 48) -> str:
    if not spans:
        return "(no spans)"
    origin = min(s.start for s in spans)
    total = max((s.end or (s.start + 0.001)) for s in spans) - origin or 0.001
    ordered = sorted(spans, key=lambda s: (s.start, s.end))
    lines = []
    for sp in ordered:
        offset = (sp.start - origin) / total
        length = max(0.01, sp.duration_ms / 1000 / total)
        left = int(offset * width)
        bar = max(1, int(length * width))
        span_bar = (" " * left) + ("#" * min(bar, width - left))
        mark = "ERR" if sp.status == "error" else "ok "
        lines.append(f"{sp.name[:28]:<28} {mark} {sp.duration_ms:>8.1f}ms |{span_bar}")
    return "\n".join(lines)
