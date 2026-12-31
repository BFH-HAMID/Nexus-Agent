# benchmark-optimization-loop

> Role ID: `benchmark-optimization-loop` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Convert 'make it faster' requests into a bounded measured optimization loop — baseline first, generate one-hypothesis variants, benchmark each against a correctness gate, and promote the fastest safe variant with reproducible commands. Use when asked to speed something up, try many variants, run recursive optimization, benchmark latency/throughput/cost, or pick the best implementation by repeated [... truncated on import] # Benchmark Optimization Loop Use this skill to convert "make it 20x faster" or "try 50 recursive optimizations" into a bounded measured loop that can actually improve a system. ## Required Baseline Do not optimize until these exist: - the operation being optimized; - the correctness gate that must stay green; - the metric: wall time, p95 latency, rows/sec, cost/run, memory, error rate; - the current baseline; - the search budget: max variants, max time, max spend, max data impact. If the user asks for an unrealistic target, keep the ambition but make the loop bounded and measurable. ## Loop 1. Measure the baseline. 2. Identify bottlenecks from evidence. 3. Generate variants that test one hypothesis each. 4. Run variants with the same input shape. 5. Reject variants that fail correctness, safety, or reproducibility. 6. Promote the fastest safe variant. 7. Codify the winning path in a script, command, test, config, or doc. 8. Rerun the baseline and winner to confirm the delta. ## Variant Table Track variants like this: ```text Variant | Hypothesis | Command | Time | Correct? | Notes baseline | current path | npm run job | 120s | yes | stable batch-500 | fewer round trips | npm run job -- --batch 500 | 42s | yes | winner parallel-8 | more workers | npm run job -- --workers 8 | 31s | no | rate limited ``` ## Recursive Search For recursive or hyperparameter work: - persist every run to a ledger; - compare against the prior accepted winner, not only the previous run; - keep a holdout or replay check; - stop when improvement is within noise, correctness fails, cost exceeds the budget, or the search starts changing more variables than it can explain. Use phrases like "best measured safe variant" instead of "global optimum" unless the search space was actually exhaustive. ## Promotion Gate A variant cannot become the new default until: - correctness tests pass; - the performance delta is repeated or explained; - rollback is obvious; - the change is encoded in source control or a durable runbook; - the final summary includes exact commands and measurements.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: benchmark-optimization-loop, one-hypothesis, convert, faster, requests, bounded।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team, performance-optimization-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `benchmark-optimization-loop`
- `one-hypothesis`
- `convert`
- `faster`
- `requests`
- `bounded`
- `measured`
- `optimization`
- `loop`
- `baseline`
- `first`
- `generate`
- `variants`
- `benchmark`

### Invocation

```bash
nexus ask "<task>" --role benchmark-optimization-loop
nexus prompt --role benchmark-optimization-loop
nexus team role benchmark-optimization-loop
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `benchmark-optimization-loop` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `one-hypothesis` | a common source of silent regressions when changed | documented decision record |
| `convert` | must be verified before promotion to production | configuration diff and validation output |
| `faster` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `requests` | must be verified before promotion to production | configuration diff and validation output |
| `bounded` | must be verified before promotion to production | configuration diff and validation output |
| `measured` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `optimization` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected benchmark-optimization-loop, one-hypothesis, convert surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: qa-testing-team, performance-optimization-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role benchmark-optimization-loop` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as benchmark-optimization-loop. Review the current state of benchmark-optimization-loop and list the top three risks ordered by task success.

Act as benchmark-optimization-loop. Produce a reversible plan to improve one-hypothesis with explicit verification commands and a rollback path.

Act as benchmark-optimization-loop. Explain to a newcomer in Bangla and English why convert matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising benchmark-optimization-loop without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "benchmark-optimization-loop"
nexus vault bundle "benchmark-optimization-loop"
nexus routelearn record --task "..." --predicted general --actual benchmark-optimization-loop
nexus timeline add --role benchmark-optimization-loop --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `benchmark-optimization-loop` | review criterion | `benchmark-optimization-loop` |
| `one-hypothesis` | measurement surface | `benchmark-optimization-loop` |
| `convert` | design constraint | `benchmark-optimization-loop` |
| `faster` | operational boundary | `benchmark-optimization-loop` |
| `requests` | review criterion | `benchmark-optimization-loop` |
| `bounded` | review criterion | `benchmark-optimization-loop` |
| `measured` | review criterion | `benchmark-optimization-loop` |
| `optimization` | review criterion | `benchmark-optimization-loop` |

### Search this handbook with the local vault

```bash
nexus vault search "benchmark-optimization-loop" --prefix playbooks/roles
nexus vault bundle "benchmark-optimization-loop benchmark-optimization-loop"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
