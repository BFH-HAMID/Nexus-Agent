"""Adaptive Budget Governor — cost accounting, caps and cheapest-capable routing.

Everything is local, deterministic and offline by default: a price table maps
``(provider, model)`` to USD per million input/output tokens, a JSONL ledger
records every metered call, and the governor answers whether a planned call is
allowed and which configured agent is the cheapest capable lane.

    from nexus.budget import BudgetGovernor
    gov = BudgetGovernor(workspace)
    decision = gov.authorize(agent="gemini", estimated_tokens=4000)
    print(decision.allowed, decision.reason)
"""

from .core import (  # noqa: F401
    BudgetConfig,
    BudgetDecision,
    BudgetGovernor,
    BudgetState,
    DEFAULT_PRICES,
    Price,
    UsageRecord,
    estimate_cost,
    human_tokens,
    human_usd,
    match_price,
)

__all__ = [
    "BudgetConfig",
    "BudgetDecision",
    "BudgetGovernor",
    "BudgetState",
    "DEFAULT_PRICES",
    "Price",
    "UsageRecord",
    "estimate_cost",
    "human_tokens",
    "human_usd",
    "match_price",
]
