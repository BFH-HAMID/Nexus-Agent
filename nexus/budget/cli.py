"""``nexus budget`` — inspect spend, authorize a call, or pick the cheapest lane."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import BudgetGovernor, human_tokens, human_usd


def add_parser(sub) -> None:
    p = sub.add_parser("budget", help="cost accounting, spending caps and cheapest-capable lane")
    s = p.add_subparsers(dest="action")
    s.add_parser("status", help="show today's spend and configured caps")
    s.add_parser("report", help="show the last 7 days of usage")
    s.add_parser("prices", help="show the reference price table")
    chk = s.add_parser("check", help="pre-flight a planned model call")
    chk.add_argument("--agent", default="gemini")
    chk.add_argument("--provider", default="google")
    chk.add_argument("--model", default="gemini-2.5-flash")
    chk.add_argument("--input-tokens", type=int, default=1000)
    chk.add_argument("--output-tokens", type=int, default=500)
    chk.add_argument("--role", default="")
    chk.add_argument("--approve-override", action="store_true")
    lane = s.add_parser("lane", help="cheapest configured agent with the required capabilities")
    lane.add_argument("--capability", action="append", default=[])
    rec = s.add_parser("record", help="append a metered usage entry")
    rec.add_argument("--agent", required=True)
    rec.add_argument("--provider", required=True)
    rec.add_argument("--model", required=True)
    rec.add_argument("--input-tokens", type=int, default=0)
    rec.add_argument("--output-tokens", type=int, default=0)
    rec.add_argument("--role", default="")
    p.add_argument("-C", "--workspace", default=".")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=command, action="status")


def command(args: argparse.Namespace) -> int:
    ws = Path(getattr(args, "workspace", ".")).resolve()
    gov = BudgetGovernor(ws)
    as_json = bool(getattr(args, "json", False))
    action = getattr(args, "action", "status")

    if action == "prices":
        rows = [p.to_dict() for p in gov.config.prices]
        if as_json:
            print(json.dumps(rows, indent=2))
        else:
            for r in rows:
                print(f"{r['provider']}/{r['model']:<28} in ${r['input_per_million']:<7.2f} "
                      f"out ${r['output_per_million']:<7.2f}  {r['note']}")
        return 0

    if action == "check":
        d = gov.authorize(
            agent=args.agent, provider=args.provider, model=args.model,
            estimated_input_tokens=args.input_tokens,
            estimated_output_tokens=args.output_tokens,
            role=args.role, approval_granted=getattr(args, "approve_override", False),
        )
        if as_json:
            print(json.dumps(d.to_dict(), indent=2))
        else:
            print(f"{'ALLOW' if d.allowed else 'DENY'}  est {human_usd(d.estimated_usd)}  {d.reason}")
            if d.warning:
                print(d.warning)
        return 0 if d.allowed else 1

    if action == "record":
        rec = gov.record(
            agent=args.agent, provider=args.provider, model=args.model,
            input_tokens=args.input_tokens, output_tokens=args.output_tokens,
            role=args.role,
        )
        print(json.dumps(rec.to_dict(), indent=2) if as_json
              else f"recorded {args.agent}: {human_usd(rec.cost_usd)}")
        return 0

    if action == "lane":
        from ..config import load_config
        cfg = load_config(ws)
        result = gov.cheapest_lane(cfg.agents, required=args.capability)
        if result is None:
            print("no eligible agent found", file=sys.stderr)
            return 1
        name, cost = result
        print(json.dumps({"agent": name, "estimated_usd": cost}, indent=2) if as_json
              else f"cheapest lane: {name} (~{human_usd(cost)} / 2k tokens)")
        return 0

    if action == "report":
        rep = gov.report()
        print(json.dumps(rep, indent=2, ensure_ascii=False) if as_json else
              "\n".join(
                  [f"{r['day']}  {human_usd(r['usd']):>10}  {human_tokens(r['tokens']):>8} tok  "
                   f"{r['calls']:>4} calls" for r in rep["days"]]
                  + [f"total: {human_usd(rep['total_usd'])} across {rep['total_calls']} calls"]
              ))
        return 0

    st = gov.state()
    cfg = gov.config
    if as_json:
        print(json.dumps({"state": st.to_dict(), "caps": {
            "run_usd_cap": cfg.run_usd_cap,
            "day_usd_cap": cfg.day_usd_cap,
            "day_tokens_cap": cfg.day_tokens_cap,
        }}, indent=2))
    else:
        print(f"today   {human_usd(st.day_usd)} / "
              f"{human_usd(cfg.day_usd_cap) if cfg.day_usd_cap else 'unlimited'}  "
              f"({human_tokens(st.day_tokens)} tokens, {st.calls} calls)")
        print(f"run     {human_usd(st.run_usd)} / "
              f"{human_usd(cfg.run_usd_cap) if cfg.run_usd_cap else 'unlimited'}")
        print("top agents: " + (", ".join(f"{k} {human_usd(v)}" for k, v in
                                         sorted(st.by_agent.items(), key=lambda x: -x[1])[:5]) or "none"))
    return 0
