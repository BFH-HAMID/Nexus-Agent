# evm-token-decimals

> Role ID: `evm-token-decimals` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Prevent silent decimal mismatch bugs across EVM chains. Covers runtime decimal lookup, chain-aware caching, bridged-token precision drift, and safe normalization for bots, dashboards, and DeFi tools. Use when handling token amounts across EVM chains, or when a balance, price, or transfer amount is off by orders of magnitude. # EVM Token Decimals Silent decimal mismatches are one of the easiest ways to ship balances or USD values that are off by orders of magnitude without throwing an error. ## When to Use - Reading ERC-20 balances in Python, TypeScript, or Solidity - Calculating fiat values from on-chain balances - Comparing token amounts across multiple EVM chains - Handling bridged assets - Building portfolio trackers, bots, or aggregators ## How It Works Never assume stablecoins use the same decimals everywhere. Query `decimals()` at runtime, cache by `(chain_id, token_address)`, and use decimal-safe math for value calculations. ## Examples ### Query decimals at runtime ```python from decimal import Decimal from web3 import Web3 ERC20_ABI = [ {"name": "decimals", "type": "function", "inputs": [], "outputs": [{"type": "uint8"}], "stateMutability": "view"}, {"name": "balanceOf", "type": "function", "inputs": [{"name": "account", "type": "address"}], "outputs": [{"type": "uint256"}], "stateMutability": "view"}, ] def get_token_balance(w3: Web3, token_address: str, wallet: str) -> Decimal: contract = w3.eth.contract( address=Web3.to_checksum_address(token_address), abi=ERC20_ABI, ) decimals = contract.functions.decimals().call() raw = contract.functions.balanceOf(Web3.to_checksum_address(wallet)).call() return Decimal(raw) / Decimal(10 ** decimals) ``` Do not hardcode `1_000_000` because a symbol usually has 6 decimals somewhere else. ### Cache by chain and token ```python from functools import lru_cache @lru_cache(maxsize=512) def get_decimals(chain_id: int, token_address: str) -> int: w3 = get_web3_for_chain(chain_id) contract = w3.eth.contract( address=Web3.to_checksum_address(token_address), abi=ERC20_ABI, ) return contract.functions.decimals().call() ``` ### Handle odd tokens defensively ```python try: decimals = contract.functions.decimals().call() except Exception: logging.warning( "decimals() reverted on %s (chain %s), defaulting to 18", token_address, chain_id, ) decimals = 18 ``` Log the fallback and keep it visible. Old or non-standard tokens still exist. ### Normalize to 18-decimal WAD in Solidity ```solidity interface IERC20Metadata { function decimals() external view returns (uint8); } function normalizeToWad(address token, uint256 amount) internal view returns (uint256) { uint8 d = IERC20Metadata(token).decimals(); if (d == 18) return amount; if (d < 18) return amount * 10 ** (18 - d); return amount / 10 ** (d - 18); } ``` ### TypeScript with ethers ```typescript import { Contract, formatUnits } from 'ethers'; const ERC20_ABI = [ 'function decimals() view returns (uint8)', 'function balanceOf(address) view returns (uint256)', ]; async function getBalance(provider: any, tokenAddress: string, wallet: string): Promise<string> { const token = new Contract(tokenAddress, ERC20_ABI, provider); const [decimals, raw] = await Promise.all([ token.decimals(), token.balanceOf(wallet), ]); return formatUnits(raw, decimals); } ``` ### Quick on-chain check ```bash cast call <token_address> "decimals()(uint8)" --rpc-url <rpc> ``` ## Rules - Always query `decimals()` at runtime - Cache by chain plus token address, not symbol - Use `Decimal`, `BigInt`, or equivalent exact math, not float - Re-query decimals after bridging or wrapper changes - Normalize internal accounting consistently before comparison or pricing

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: evm-token-decimals, chain-aware, bridged-token, prevent, silent, decimal।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: vulnerability-research-team, blockchain-defi-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `evm-token-decimals`
- `chain-aware`
- `bridged-token`
- `prevent`
- `silent`
- `decimal`
- `mismatch`
- `bugs`
- `across`
- `evm`
- `chains`
- `covers`
- `runtime`
- `lookup`

### Invocation

```bash
nexus ask "<task>" --role evm-token-decimals
nexus prompt --role evm-token-decimals
nexus team role evm-token-decimals
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `evm-token-decimals` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `chain-aware` | a common source of silent regressions when changed | documented decision record |
| `bridged-token` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `prevent` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `silent` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `decimal` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `mismatch` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `bugs` | a common source of silent regressions when changed | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected evm-token-decimals, chain-aware, bridged-token surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | within the team's error budget and SLO |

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

Escalate when an assumption fails verification twice.
Primary teams: vulnerability-research-team, blockchain-defi-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role evm-token-decimals` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as evm-token-decimals. Review the current state of evm-token-decimals and list the top three risks ordered by task success.

Act as evm-token-decimals. Produce a reversible plan to improve chain-aware with explicit verification commands and a rollback path.

Act as evm-token-decimals. Explain to a newcomer in Bangla and English why bridged-token matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising evm-token-decimals without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "evm-token-decimals"
nexus vault bundle "evm-token-decimals"
nexus routelearn record --task "..." --predicted general --actual evm-token-decimals
nexus timeline add --role evm-token-decimals --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `evm-token-decimals` | core concept to verify | `evm-token-decimals` |
| `chain-aware` | design constraint | `evm-token-decimals` |
| `bridged-token` | core concept to verify | `evm-token-decimals` |
| `prevent` | operational boundary | `evm-token-decimals` |
| `silent` | review criterion | `evm-token-decimals` |
| `decimal` | review criterion | `evm-token-decimals` |
| `mismatch` | operational boundary | `evm-token-decimals` |
| `bugs` | core concept to verify | `evm-token-decimals` |

### Search this handbook with the local vault

```bash
nexus vault search "evm-token-decimals" --prefix playbooks/roles
nexus vault bundle "evm-token-decimals evm-token-decimals"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
