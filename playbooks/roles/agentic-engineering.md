# agentic-engineering

> Role ID: `agentic-engineering` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Operate as an agentic engineer using eval-first execution, decomposition, and cost-aware model routing. Use when planning or executing engineering work that agents will carry out end to end. # Agentic Engineering Use this skill for engineering workflows where AI agents perform most implementation work and humans enforce quality and risk controls. ## Operating Principles 1. Define completion criteria before execution. 2. Decompose work into agent-sized units. 3. Route model tiers by task complexity. 4. Measure with evals and regression checks. ## Eval-First Loop 1. Define capability eval and regression eval. 2. Run baseline and capture failure signatures. 3. Execute implementation. 4. Re-run evals and compare deltas. ## Task Decomposition Apply the 15-minute unit rule: - each unit should be independently verifiable - each unit should have a single dominant risk - each unit should expose a clear done condition ## Model Routing - Haiku: classification, boilerplate transforms, narrow edits - Sonnet: implementation and refactors - Opus: architecture, root-cause analysis, multi-file invariants ## Session Strategy - Continue session for closely-coupled units. - Start fresh session after major phase transitions. - Compact after milestone completion, not during active debugging. ## Review Focus for AI-Generated Code Prioritize: - invariants and edge cases - error boundaries - security and auth assumptions - hidden coupling and rollout risk Do not waste review cycles on style-only disagreements when automated format/lint already enforce style. ## Cost Discipline Track per task: - model - token estimate - retries - wall-clock time - success/failure Escalate model tier only when lower tier fails with a clear reasoning gap.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: agentic-engineering, eval-first, cost-aware, operate, agentic, engineer।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team, agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `agentic-engineering`
- `eval-first`
- `cost-aware`
- `operate`
- `agentic`
- `engineer`
- `execution`
- `decomposition`
- `model`
- `routing`
- `planning`
- `executing`
- `engineering`
- `work`

### Invocation

```bash
nexus ask "<task>" --role agentic-engineering
nexus prompt --role agentic-engineering
nexus team role agentic-engineering
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `agentic-engineering` | a common source of silent regressions when changed | configuration diff and validation output |
| `eval-first` | directly affects reliability and user-visible behaviour | documented decision record |
| `cost-aware` | must be verified before promotion to production | test report and reviewer sign-off |
| `operate` | directly affects reliability and user-visible behaviour | documented decision record |
| `agentic` | a common source of silent regressions when changed | documented decision record |
| `engineer` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `execution` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `decomposition` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected agentic-engineering, eval-first, cost-aware surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | no regression versus the established baseline |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: ai-ml-engineering-team, agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role agentic-engineering` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as agentic-engineering. Review the current state of agentic-engineering and list the top three risks ordered by task success.

Act as agentic-engineering. Produce a reversible plan to improve eval-first with explicit verification commands and a rollback path.

Act as agentic-engineering. Explain to a newcomer in Bangla and English why cost-aware matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising agentic-engineering without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "agentic-engineering"
nexus vault bundle "agentic-engineering"
nexus routelearn record --task "..." --predicted general --actual agentic-engineering
nexus timeline add --role agentic-engineering --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `agentic-engineering` | design constraint | `agentic-engineering` |
| `eval-first` | operational boundary | `agentic-engineering` |
| `cost-aware` | operational boundary | `agentic-engineering` |
| `operate` | measurement surface | `agentic-engineering` |
| `agentic` | core concept to verify | `agentic-engineering` |
| `engineer` | review criterion | `agentic-engineering` |
| `execution` | review criterion | `agentic-engineering` |
| `decomposition` | operational boundary | `agentic-engineering` |

### Search this handbook with the local vault

```bash
nexus vault search "agentic-engineering" --prefix playbooks/roles
nexus vault bundle "agentic-engineering agentic-engineering"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
