# defi-amm-security

> Role ID: `defi-amm-security` · Category: `skills` · Agent: `openrouter-uncensored` · Source: `ecc.yaml`

## 1. Mission

Security checklist for Solidity AMM contracts, liquidity pools, and swap flows. Covers reentrancy, CEI ordering, donation or inflation attacks, oracle manipulation, slippage, admin controls, and integer math. Use when auditing or writing Solidity AMM, liquidity pool, or swap code. # DeFi AMM Security Critical vulnerability patterns and hardened implementations for Solidity AMM contracts, LP vaults, and swap functions. ## When to Use - Writing or auditing a Solidity AMM or liquidity-pool contract - Implementing swap, deposit, withdraw, mint, or burn flows that hold token balances - Reviewing any contract that uses `token.balanceOf(address(this))` in share or reserve math - Adding fee setters, pausers, oracle updates, or other admin functions to a DeFi protocol ## How It Works Use this as a checklist-plus-pattern library. Review every user entrypoint against the categories below and prefer the hardened examples over hand-rolled variants. ## Execution Safety The shell commands in this skill are local audit examples. Run them only in a trusted checkout or disposable sandbox, and do not splice untrusted contract names, paths, RPC URLs, private keys, or user-supplied flags into shell commands. Ask before installing tools or running long fuzzing/static-analysis jobs that may consume significant local or paid resources. Never include secrets, private keys, seed phrases, API tokens, or mainnet signing credentials in command examples, logs, or reports. ## Examples ### Reentrancy: enforce CEI order Vulnerable: ```solidity function withdraw(uint256 amount) external { require(balances[msg.sender] >= amount); token.transfer(msg.sender, amount); balances[msg.sender] -= amount; } ``` Safe: ```solidity import {ReentrancyGuard} from "@openzeppelin/contracts/utils/ReentrancyGuard.sol"; import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol"; using SafeERC20 for IERC20; function withdraw(uint256 amount) external nonReentrant { require(balances[msg.sender] >= amount, "Insufficient"); balances[msg.sender] -= amount; token.safeTransfer(msg.sender, amount); } ``` Do not write your own guard when a hardened library exists. ### Donation or inflation attacks Using `token.balanceOf(address(this))` directly for share math lets attackers manipulate the denominator by sending tokens to the contract outside the intended path. ```solidity // Vulnerable function deposit(uint256 assets) external returns (uint256 shares) { shares = (assets * totalShares) / token.balanceOf(address(this)); } ``` ```solidity // Safe uint256 private _totalAssets; function deposit(uint256 assets) external nonReentrant returns (uint256 shares) { uint256 balBefore = token.balanceOf(address(this)); token.safeTransferFrom(msg.sender, address(this), assets); uint256 received = token.balanceOf(address(this)) - balBefore; shares = totalShares == 0 ? received : (received * totalShares) / _totalAssets; _totalAssets += received; totalShares += shares; } ``` Track internal accounting and measure actual tokens received. ### Oracle manipulation Spot prices are flash-loan manipulable. Prefer TWAP. ```solidity uint32[] memory secondsAgos = new uint32[](2); secondsAgos[0] = 1800; secondsAgos[1] = 0; (int56[] memory tickCumulatives,) = IUniswapV3Pool(pool).observe(secondsAgos); int24 twapTick = int24( (tickCumulatives[1] - tickCumulatives[0]) / int56(uint56(30 minutes)) ); uint160 sqrtPriceX96 = TickMath.getSqrtRatioAtTick(twapTick); ``` ### Slippage protection Every swap path needs caller-provided slippage and a deadline. ```solidity function swap( uint256 amountIn, uint256 amountOutMin, uint256 deadline ) external returns (uint256 amountOut) { require(block.timestamp <= deadline, "Expired"); amountOut = _calculateOut(amountIn); require(amountOut >= amountOutMin, "Slippage exceeded"); _executeSwap(amountIn, amountOut); } ``` ### Safe reserve math ```solidity import {FullMath} from "@uniswap/v3-core/contracts/libraries/FullMath.sol"; uint256 result = FullMath.mulDiv(a, b, c); ``` For large reserve math, avoid naive `a * b / c` when overflow risk exists. ### Admin controls ```solidity import {Ownable2Step} from "@openzeppelin/contracts/access/Ownable2Step.sol"; contract MyAMM is Ownable2Step { function setFee(uint256 fee) external onlyOwner { ... } function pause() external onlyOwner { ... } } ``` Prefer explicit acceptance for ownership transfer and gate every privileged path. ## Security Checklist - Reentrancy-exposed entrypoints use `nonReentrant` - CEI ordering is respected - Share math does not depend on raw `balanceOf(address(this))` - ERC-20 transfers use `SafeERC20` - Deposits measure actual tokens received - Oracle reads use TWAP or another manipulation-resistant source - Swaps require `amountOutMin` and `deadline` - Overflow-sensitive reserve math uses safe primitives like `mulDiv` - Admin functions are access-controlled - Emergency pause exists and is tested - Static analysis and fuzzing are run before production ## Audit Tools ```bash pip install slither-analyzer slither . --exclude-dependencies echidna-test . --contract YourAMM --config echidna.yaml forge test --fuzz-runs 10000 ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: defi-amm-security, security, checklist, solidity, amm, contracts।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: vulnerability-research-team, blockchain-defi-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `defi-amm-security`
- `security`
- `checklist`
- `solidity`
- `amm`
- `contracts`
- `liquidity`
- `pools`
- `swap`
- `flows`
- `covers`
- `reentrancy`
- `cei`
- `ordering`

### Invocation

```bash
nexus ask "<task>" --role defi-amm-security
nexus prompt --role defi-amm-security
nexus team role defi-amm-security
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `defi-amm-security` | must be verified before promotion to production | audit log or reproducible transcript |
| `security` | must be verified before promotion to production | test report and reviewer sign-off |
| `checklist` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `solidity` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `amm` | must be verified before promotion to production | configuration diff and validation output |
| `contracts` | shapes design decisions in skills | audit log or reproducible transcript |
| `liquidity` | shapes design decisions in skills | test report and reviewer sign-off |
| `pools` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected defi-amm-security, security, checklist surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | no regression versus the established baseline |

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
| Root cause crosses domain boundaries | `nexus teams role defi-amm-security` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as defi-amm-security. Review the current state of defi-amm-security and list the top three risks ordered by task success.

Act as defi-amm-security. Produce a reversible plan to improve security with explicit verification commands and a rollback path.

Act as defi-amm-security. Explain to a newcomer in Bangla and English why checklist matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising defi-amm-security without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "defi-amm-security"
nexus vault bundle "defi-amm-security"
nexus routelearn record --task "..." --predicted general --actual defi-amm-security
nexus timeline add --role defi-amm-security --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `defi-amm-security` | measurement surface | `defi-amm-security` |
| `security` | operational boundary | `defi-amm-security` |
| `checklist` | operational boundary | `defi-amm-security` |
| `solidity` | measurement surface | `defi-amm-security` |
| `amm` | review criterion | `defi-amm-security` |
| `contracts` | operational boundary | `defi-amm-security` |
| `liquidity` | operational boundary | `defi-amm-security` |
| `pools` | measurement surface | `defi-amm-security` |

### Search this handbook with the local vault

```bash
nexus vault search "defi-amm-security" --prefix playbooks/roles
nexus vault bundle "defi-amm-security defi-amm-security"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
