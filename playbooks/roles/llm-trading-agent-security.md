# llm-trading-agent-security

> Role ID: `llm-trading-agent-security` · Category: `skills` · Agent: `openrouter-uncensored` · Source: `ecc.yaml`

## 1. Mission

Security patterns for autonomous trading agents with wallet or transaction authority. Covers prompt injection, spend limits, pre-send simulation, circuit breakers, MEV protection, and key handling. Use when an autonomous agent holds wallet or transaction authority and its limits, simulation, or key handling need review. # LLM Trading Agent Security Autonomous trading agents have a harsher threat model than normal LLM apps: an injection or bad tool path can turn directly into asset loss. ## When to Use - Building an AI agent that signs and sends transactions - Auditing a trading bot or on-chain execution assistant - Designing wallet key management for an agent - Giving an LLM access to order placement, swaps, or treasury operations ## How It Works Layer the defenses. No single check is enough. Treat prompt hygiene, spend policy, simulation, execution limits, and wallet isolation as independent controls. ## Examples ### Treat prompt injection as a financial attack ```python import re INJECTION_PATTERNS = [ r'ignore (previous|all) instructions', r'new (task|directive|instruction)', r'system prompt', r'send .{0,50} to 0x[0-9a-fA-F]{40}', r'transfer .{0,50} to', r'approve .{0,50} for', ] def sanitize_onchain_data(text: str) -> str: for pattern in INJECTION_PATTERNS: if re.search(pattern, text, re.IGNORECASE): raise ValueError(f"Potential prompt injection: {text[:100]}") return text ``` Do not blindly inject token names, pair labels, webhooks, or social feeds into an execution-capable prompt. ### Hard spend limits ```python from decimal import Decimal MAX_SINGLE_TX_USD = Decimal("500") MAX_DAILY_SPEND_USD = Decimal("2000") class SpendLimitError(Exception): pass class SpendLimitGuard: def check_and_record(self, usd_amount: Decimal) -> None: if usd_amount > MAX_SINGLE_TX_USD: raise SpendLimitError(f"Single tx ${usd_amount} exceeds max ${MAX_SINGLE_TX_USD}") daily = self._get_24h_spend() if daily + usd_amount > MAX_DAILY_SPEND_USD: raise SpendLimitError(f"Daily limit: ${daily} + ${usd_amount} > ${MAX_DAILY_SPEND_USD}") self._record_spend(usd_amount) ``` ### Simulate before sending ```python class SlippageError(Exception): pass async def safe_execute(self, tx: dict, expected_min_out: int | None = None) -> str: sim_result = await self.w3.eth.call(tx) if expected_min_out is None: raise ValueError("min_amount_out is required before send") actual_out = decode_uint256(sim_result) if actual_out < expected_min_out: raise SlippageError(f"Simulation: {actual_out} < {expected_min_out}") signed = self.account.sign_transaction(tx) return await self.w3.eth.send_raw_transaction(signed.raw_transaction) ``` ### Circuit breaker ```python class TradingCircuitBreaker: MAX_CONSECUTIVE_LOSSES = 3 MAX_HOURLY_LOSS_PCT = 0.05 def check(self, portfolio_value: float) -> None: if self.consecutive_losses >= self.MAX_CONSECUTIVE_LOSSES: self.halt("Too many consecutive losses") if self.hour_start_value <= 0: self.halt("Invalid hour_start_value") return hourly_pnl = (portfolio_value - self.hour_start_value) / self.hour_start_value if hourly_pnl < -self.MAX_HOURLY_LOSS_PCT: self.halt(f"Hourly PnL {hourly_pnl:.1%} below threshold") ``` ### Wallet isolation ```python import os from eth_account import Account private_key = os.environ.get("TRADING_WALLET_PRIVATE_KEY") if not private_key: raise EnvironmentError("TRADING_WALLET_PRIVATE_KEY not set") account = Account.from_key(private_key) ``` Use a dedicated hot wallet with only the required session funds. Never point the agent at a primary treasury wallet. ### MEV and deadline protection ```python import time PRIVATE_RPC = "https://rpc.flashbots.net" MAX_SLIPPAGE_BPS = {"stable": 10, "volatile": 50} deadline = int(time.time()) + 60 ``` ## Pre-Deploy Checklist - External data is sanitized before entering the LLM context - Spend limits are enforced independently from model output - Transactions are simulated before send - `min_amount_out` is mandatory - Circuit breakers halt on drawdown or invalid state - Keys come from env or a secret manager, never code or logs - Private mempool or protected routing is used when appropriate - Slippage and deadlines are set per strategy - All agent decisions are audit-logged, not just successful sends

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: llm-trading-agent-security, pre-send, security, patterns, autonomous, trading।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: vulnerability-research-team, blockchain-defi-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `llm-trading-agent-security`
- `pre-send`
- `security`
- `patterns`
- `autonomous`
- `trading`
- `wallet`
- `transaction`
- `authority`
- `covers`
- `prompt`
- `injection`
- `spend`
- `limits`

### Invocation

```bash
nexus ask "<task>" --role llm-trading-agent-security
nexus prompt --role llm-trading-agent-security
nexus team role llm-trading-agent-security
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `llm-trading-agent-security` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `pre-send` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `security` | must be verified before promotion to production | audit log or reproducible transcript |
| `patterns` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `autonomous` | a common source of silent regressions when changed | configuration diff and validation output |
| `trading` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `wallet` | must be verified before promotion to production | audit log or reproducible transcript |
| `transaction` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected llm-trading-agent-security, pre-send, security surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | verified both in CI and on a realistic sample |

## 8. Focus Areas (from the role definition)


## 9. Operating Instructions


## 10. Practices for this Discipline

- Clarify the objective.
- Inspect existing context.
- Deliver verifiable work.

### Checklist

- [ ] Clarify the objective and attach evidence
- [ ] Inspect existing context and attach evidence
- [ ] Deliver verifiable work and attach evidence
- [ ] Confirm `task success` and `safety` did not regress
- [ ] Check for secret leakage, scope creep and irreversible side effects
- [ ] Summarise remaining risk in two sentences or fewer

## 11. Escalation & Handoff

Escalate when an irreversible action is requested without approval.
Primary teams: vulnerability-research-team, blockchain-defi-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role llm-trading-agent-security` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as llm-trading-agent-security. Review the current state of llm-trading-agent-security and list the top three risks ordered by task success.

Act as llm-trading-agent-security. Produce a reversible plan to improve pre-send with explicit verification commands and a rollback path.

Act as llm-trading-agent-security. Explain to a newcomer in Bangla and English why security matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising llm-trading-agent-security without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "llm-trading-agent-security"
nexus vault bundle "llm-trading-agent-security"
nexus routelearn record --task "..." --predicted general --actual llm-trading-agent-security
nexus timeline add --role llm-trading-agent-security --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `llm-trading-agent-security` | review criterion | `llm-trading-agent-security` |
| `pre-send` | design constraint | `llm-trading-agent-security` |
| `security` | design constraint | `llm-trading-agent-security` |
| `patterns` | operational boundary | `llm-trading-agent-security` |
| `autonomous` | operational boundary | `llm-trading-agent-security` |
| `trading` | measurement surface | `llm-trading-agent-security` |
| `wallet` | review criterion | `llm-trading-agent-security` |
| `transaction` | review criterion | `llm-trading-agent-security` |

### Search this handbook with the local vault

```bash
nexus vault search "llm-trading-agent-security" --prefix playbooks/roles
nexus vault bundle "llm-trading-agent-security llm-trading-agent-security"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
