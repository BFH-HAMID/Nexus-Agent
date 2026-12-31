"""Core pricing, ledger and budget enforcement.

Design notes
------------
* Prices are **estimates** in USD per million tokens. They are operator-editable
  in ``<workspace>/.nexus/budget.yaml`` and never fetched from the network.
* The ledger is append-only JSONL (``.nexus/budget/ledger.jsonl``) with a
  file lock so concurrent CLI/server processes cannot interleave records.
* Three independent caps are enforced: per-run USD, per-day USD, and per-day
  token ceiling. Any cap of ``0`` means "unlimited".
* ``cheapest_lane`` filters configured agents by capability tags (tools,
  vision, uncensored, local) and price, then returns the least expensive one
  that still fits the remaining budget.
"""

from __future__ import annotations

import datetime as _dt
import json
import math
import re
import threading
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable

try:
    import yaml
except ImportError:  # pragma: no cover - yaml is a runtime dependency
    yaml = None  # type: ignore[assignment]

PRICE_PATTERN = re.compile(r"^(?:\*|[a-z0-9._*-]+)/(?:\*|[a-z0-9._*-]+)$")


@dataclass(frozen=True)
class Price:
    """USD per 1M tokens for one provider/model pair."""

    provider: str
    model: str
    input_per_million: float
    output_per_million: float
    note: str = ""

    def cost(self, input_tokens: int, output_tokens: int) -> float:
        return round(
            max(0, input_tokens) * self.input_per_million / 1_000_000
            + max(0, output_tokens) * self.output_per_million / 1_000_000,
            8,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# Conservative reference prices (USD / 1M tokens); override locally.
DEFAULT_PRICES: tuple[Price, ...] = (
    Price("anthropic", "claude-sonnet-4-5", 3.00, 15.00, "balanced"),
    Price("anthropic", "claude-opus-4-1", 15.00, 75.00, "frontier"),
    Price("anthropic", "claude-haiku-4-5", 0.80, 4.00, "fast"),
    Price("openai", "gpt-4o", 2.50, 10.00, "multimodal"),
    Price("openai", "gpt-4o-mini", 0.15, 0.60, "cheap"),
    Price("openai", "o3-mini", 1.10, 4.40, "reasoning"),
    Price("google", "gemini-2.5-pro", 1.25, 10.00, "reasoning"),
    Price("google", "gemini-2.5-flash", 0.30, 2.50, "fast default"),
    Price("deepseek", "deepseek-chat", 0.27, 1.10, "budget"),
    Price("deepseek", "deepseek-reasoner", 0.55, 2.19, "reasoning"),
    Price("openrouter", "*", 0.50, 1.50, "fallback estimate"),
    Price("ollama", "*", 0.0, 0.0, "local / free"),
    Price("hermes", "*", 0.0, 0.0, "local / free"),
    Price("*", "*", 1.00, 3.00, "generic estimate"),
)


def match_price(provider: str, model: str, prices: Iterable[Price] = DEFAULT_PRICES) -> Price:
    """Most-specific ``provider/model`` match; globs and ``*`` allowed."""
    items = list(prices)

    def score(p: Price) -> int:
        s = 0
        if p.provider != "*":
            s += 10 if p.provider.lower() == provider.lower() else -1000
        if p.model != "*":
            s += 5 if p.model.lower() == model.lower() else -1000
        return s

    valid = [p for p in items if score(p) > -1000]
    if not valid:
        return Price("*", "*", 1.0, 3.0, "generic estimate")
    return max(valid, key=lambda p: (score(p), -p.input_per_million - p.output_per_million))


def estimate_cost(provider: str, model: str, input_tokens: int, output_tokens: int,
                  prices: Iterable[Price] = DEFAULT_PRICES) -> float:
    """Return the estimated USD cost of one completion."""
    return match_price(provider, model, prices).cost(input_tokens, output_tokens)


@dataclass
class BudgetConfig:
    """Operator policy for spending."""

    run_usd_cap: float = 0.0
    day_usd_cap: float = 0.0
    day_tokens_cap: int = 0
    warn_ratio: float = 0.8
    allow_over_cap_with_approval: bool = False
    prefer_local: bool = False
    prices: list[Price] = field(default_factory=lambda: list(DEFAULT_PRICES))

    @classmethod
    def from_yaml(cls, path: Path) -> "BudgetConfig":
        if not path.is_file() or yaml is None:
            return cls()
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if not isinstance(data, dict):
            return cls()
        cfg = cls(
            run_usd_cap=float(data.get("run_usd_cap") or 0),
            day_usd_cap=float(data.get("day_usd_cap") or 0),
            day_tokens_cap=int(data.get("day_tokens_cap") or 0),
            warn_ratio=float(data.get("warn_ratio") or 0.8),
            allow_over_cap_with_approval=bool(data.get("allow_over_cap_with_approval", False)),
            prefer_local=bool(data.get("prefer_local", False)),
        )
        custom = []
        for entry in data.get("prices") or []:
            if isinstance(entry, dict) and entry.get("provider") and entry.get("model"):
                custom.append(Price(
                    provider=str(entry["provider"]),
                    model=str(entry["model"]),
                    input_per_million=float(entry.get("input_per_million", 1.0)),
                    output_per_million=float(entry.get("output_per_million", 3.0)),
                    note=str(entry.get("note", "")),
                ))
        if custom:
            cfg.prices = list(reversed(custom)) + list(DEFAULT_PRICES)
        return cfg

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_usd_cap": self.run_usd_cap,
            "day_usd_cap": self.day_usd_cap,
            "day_tokens_cap": self.day_tokens_cap,
            "warn_ratio": self.warn_ratio,
            "allow_over_cap_with_approval": self.allow_over_cap_with_approval,
            "prefer_local": self.prefer_local,
            "prices": [p.to_dict() for p in self.prices],
        }


@dataclass(frozen=True)
class UsageRecord:
    """One metered model call."""

    ts: float
    run_id: str
    agent: str
    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: float
    role: str = ""

    def to_json(self) -> str:
        return json.dumps(asdict(self), sort_keys=True, ensure_ascii=False)

    @classmethod
    def from_json(cls, raw: str) -> "UsageRecord | None":
        try:
            data = json.loads(raw)
            return cls(**{k: data[k] for k in cls.__dataclass_fields__ if k in data})
        except (ValueError, TypeError, KeyError):
            return None


@dataclass(frozen=True)
class BudgetDecision:
    """Result of a pre-flight authorization check."""

    allowed: bool
    reason: str
    estimated_usd: float
    remaining_run_usd: float
    remaining_day_usd: float
    remaining_day_tokens: int
    warning: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class BudgetState:
    run_usd: float = 0.0
    day_usd: float = 0.0
    day_tokens: int = 0
    calls: int = 0
    by_agent: dict[str, float] = field(default_factory=dict)
    by_role: dict[str, float] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class BudgetGovernor:
    """Metered budget enforcement with a local JSONL ledger."""

    def __init__(self, workspace: Path, config: BudgetConfig | None = None,
                 *, now: Any = None):
        self.workspace = Path(workspace).resolve()
        self.dir = self.workspace / ".nexus" / "budget"
        self.ledger = self.dir / "ledger.jsonl"
        self.config_path = self.workspace / ".nexus" / "budget.yaml"
        self.config = config or BudgetConfig.from_yaml(self.config_path)
        self._now = now or _dt.datetime.now
        self._lock = threading.RLock()
        self._run_id = ""

    def start_run(self, run_id: str) -> str:
        self._run_id = run_id
        return run_id

    def _today(self) -> str:
        return self._now().date().isoformat()

    def _read(self) -> list[UsageRecord]:
        if not self.ledger.is_file():
            return []
        out: list[UsageRecord] = []
        for line in self.ledger.read_text(encoding="utf-8").splitlines():
            rec = UsageRecord.from_json(line)
            if rec is not None:
                out.append(rec)
        return out

    def records(self, *, day: str | None = None, run_id: str | None = None) -> list[UsageRecord]:
        today = day or self._today()
        return [
            r for r in self._read()
            if (day or _dt.datetime.fromtimestamp(r.ts).date().isoformat() == today)
            and (run_id is None or r.run_id == run_id)
        ]

    def state(self, *, run_id: str | None = None) -> BudgetState:
        rid = run_id if run_id is not None else self._run_id
        today = self._today()
        st = BudgetState()
        for r in self._read():
            same_day = _dt.datetime.fromtimestamp(r.ts).date().isoformat() == today
            if same_day:
                st.day_usd += r.cost_usd
                st.day_tokens += r.input_tokens + r.output_tokens
                st.calls += 1
                st.by_agent[r.agent] = round(st.by_agent.get(r.agent, 0.0) + r.cost_usd, 8)
                if r.role:
                    st.by_role[r.role] = round(st.by_role.get(r.role, 0.0) + r.cost_usd, 8)
            if rid and r.run_id == rid:
                st.run_usd += r.cost_usd
        st.day_usd = round(st.day_usd, 8)
        st.run_usd = round(st.run_usd, 8)
        return st

    def authorize(self, agent: str, provider: str, model: str,
                  estimated_input_tokens: int = 1000,
                  estimated_output_tokens: int = 500,
                  *, run_id: str | None = None, role: str = "",
                  approval_granted: bool = False) -> BudgetDecision:
        """Pre-flight check: may this call run under the configured caps?"""
        est = estimate_cost(provider, model, estimated_input_tokens, estimated_output_tokens,
                            self.config.prices)
        st = self.state(run_id=run_id)
        cap_run = self.config.run_usd_cap
        cap_day = self.config.day_usd_cap
        cap_tok = self.config.day_tokens_cap
        rem_run = max(0.0, round(cap_run - st.run_usd, 8)) if cap_run else float("inf")
        rem_day = max(0.0, round(cap_day - st.day_usd, 8)) if cap_day else float("inf")
        rem_tok = max(0, cap_tok - st.day_tokens) if cap_tok else 2**62

        reasons: list[str] = []
        if est > 0:
            if cap_run and st.run_usd + est > cap_run:
                reasons.append(f"run cap ${cap_run:.4f} would be exceeded")
            if cap_day and st.day_usd + est > cap_day:
                reasons.append(f"daily cap ${cap_day:.4f} would be exceeded")
        if cap_tok and st.day_tokens + estimated_input_tokens + estimated_output_tokens > cap_tok:
            reasons.append(f"daily token cap {cap_tok} would be exceeded")
        allowed = not reasons or (self.config.allow_over_cap_with_approval and approval_granted)
        warning = ""
        nearest = min(v for v in (rem_run, rem_day) if v != float("inf")) if (cap_run or cap_day) else None
        if allowed and nearest is not None and est and est >= nearest * self.config.warn_ratio:
            warning = f"budget warning: this call uses >= {self.config.warn_ratio:.0%} of remaining budget"
        return BudgetDecision(
            allowed=allowed,
            reason="; ".join(reasons) if reasons else "within budget",
            estimated_usd=est,
            remaining_run_usd=rem_run,
            remaining_day_usd=rem_day,
            remaining_day_tokens=rem_tok,
            warning=warning,
        )

    def record(self, agent: str, provider: str, model: str,
               input_tokens: int, output_tokens: int, *,
               run_id: str | None = None, role: str = "",
               ts: float | None = None) -> UsageRecord:
        """Append one usage record without raising on I/O errors."""
        cost = estimate_cost(provider, model, input_tokens, output_tokens, self.config.prices)
        rec = UsageRecord(
            ts=ts if ts is not None else self._now().timestamp(),
            run_id=run_id if run_id is not None else self._run_id,
            agent=agent, provider=provider, model=model,
            input_tokens=int(input_tokens), output_tokens=int(output_tokens),
            cost_usd=cost, role=role,
        )
        with self._lock:
            try:
                self.dir.mkdir(parents=True, exist_ok=True)
                with self.ledger.open("a", encoding="utf-8") as fh:
                    fh.write(rec.to_json() + "\n")
            except OSError:
                pass
        return rec

    def cheapest_lane(self, agents: dict[str, Any], *,
                      required: Iterable[str] = (),
                      run_id: str | None = None,
                      estimated_tokens: int = 1500) -> tuple[str, float] | None:
        """Pick the cheapest configured agent satisfying capability requirements.

        ``agents`` maps agent name to an object/dict with ``provider`` and
        ``model`` attributes, and optionally ``capabilities`` (list of strings).
        """
        need = set(required)
        candidates: list[tuple[float, str]] = []
        st = self.state(run_id=run_id)
        remaining = (
            self.config.day_usd_cap - st.day_usd
            if self.config.day_usd_cap else float("inf")
        )
        if self.config.run_usd_cap:
            remaining = min(remaining, self.config.run_usd_cap - st.run_usd)
        for name, cfg in agents.items():
            provider = getattr(cfg, "provider", None) or (cfg.get("provider") if isinstance(cfg, dict) else None)
            model = getattr(cfg, "model", None) or (cfg.get("model") if isinstance(cfg, dict) else None)
            caps = set(getattr(cfg, "capabilities", None) or (cfg.get("capabilities") if isinstance(cfg, dict) else None) or [])
            if not provider or not model or not need <= caps:
                continue
            price = match_price(str(provider), str(model), self.config.prices)
            cost = price.cost(estimated_tokens, estimated_tokens // 2)
            if self.config.prefer_local and price.input_per_million + price.output_per_million > 0:
                cost += 1000.0
            if cost <= remaining:
                candidates.append((cost, name))
        if not candidates:
            return None
        candidates.sort(key=lambda item: (item[0], item[1]))
        return candidates[0][1], candidates[0][0]

    def report(self, *, days: int = 7) -> dict[str, Any]:
        """Aggregate spend over the last ``days`` calendar days."""
        today = self._now().date()
        buckets: dict[str, dict[str, Any]] = {}
        for offset in range(days):
            day = (today - _dt.timedelta(days=offset)).isoformat()
            buckets[day] = {"usd": 0.0, "tokens": 0, "calls": 0}
        for rec in self._read():
            day = _dt.datetime.fromtimestamp(rec.ts).date().isoformat()
            if day in buckets:
                buckets[day]["usd"] = round(buckets[day]["usd"] + rec.cost_usd, 8)
                buckets[day]["tokens"] += rec.input_tokens + rec.output_tokens
                buckets[day]["calls"] += 1
        st = self.state()
        total = round(sum(b["usd"] for b in buckets.values()), 8)
        return {
            "config": self.config.to_dict(),
            "today": st.to_dict(),
            "days": [{"day": d, **b} for d, b in sorted(buckets.items())],
            "total_usd": total,
            "total_calls": sum(b["calls"] for b in buckets.values()),
            "budget_utilization": (
                round(st.day_usd / self.config.day_usd_cap, 4)
                if self.config.day_usd_cap else None
            ),
        }


def human_usd(amount: Any) -> str:
    """Friendly USD string that never shows noisy floating-point tails."""
    try:
        value = float(amount)
    except (TypeError, ValueError):
        return "$0.00"
    if not math.isfinite(value) or value == 0:
        return "$0.00"
    value = abs(value)
    if value < 0.01:
        return f"${value:.5f}"
    return f"${value:.4f}" if value < 1 else f"${value:.2f}"


def human_tokens(count: int) -> str:
    if count >= 1_000_000:
        return f"{count / 1_000_000:.2f}M"
    if count >= 1_000:
        return f"{count / 1_000:.1f}k"
    return str(count)


def clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def safe_ratio(numerator: float, denominator: float) -> float:
    """Return ``numerator / denominator`` or ``0.0`` when the divisor is zero."""
    return 0.0 if not denominator or math.isclose(denominator, 0.0) else numerator / denominator
