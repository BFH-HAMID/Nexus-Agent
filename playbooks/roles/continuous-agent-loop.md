# continuous-agent-loop

> Role ID: `continuous-agent-loop` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Patterns for continuous autonomous agent loops with quality gates, evals, and recovery controls. Use when running an agent loop that must self-check, gate on evals, and recover from failures. # Continuous Agent Loop This is the v1.8+ canonical loop skill name. It supersedes `autonomous-loops` while keeping compatibility for one release. ## Loop Selection Flow ```text Start | +-- Need strict CI/PR control? -- yes --> continuous-pr | +-- Need RFC decomposition? -- yes --> rfc-dag | +-- Need exploratory parallel generation? -- yes --> infinite | +-- default --> sequential ``` ## Combined Pattern Recommended production stack: 1. RFC decomposition (`ralphinho-rfc-pipeline`) 2. quality gates (`plankton-code-quality` + `/quality-gate`) 3. eval loop (`eval-harness`) 4. session persistence (`nanoclaw-repl`) ## Failure Modes - loop churn without measurable progress - repeated retries with same root cause - merge queue stalls - cost drift from unbounded escalation ## Recovery - freeze loop - run `/harness-audit` - reduce scope to failing unit - replay with explicit acceptance criteria

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: continuous-agent-loop, self-check, patterns, continuous, autonomous, loops।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `continuous-agent-loop`
- `self-check`
- `patterns`
- `continuous`
- `autonomous`
- `loops`
- `quality`
- `gates`
- `evals`
- `recovery`
- `controls`
- `running`
- `loop`
- `gate`

### Invocation

```bash
nexus ask "<task>" --role continuous-agent-loop
nexus prompt --role continuous-agent-loop
nexus team role continuous-agent-loop
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `continuous-agent-loop` | a common source of silent regressions when changed | configuration diff and validation output |
| `self-check` | shapes design decisions in skills | test report and reviewer sign-off |
| `patterns` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `continuous` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `autonomous` | a common source of silent regressions when changed | configuration diff and validation output |
| `loops` | shapes design decisions in skills | test report and reviewer sign-off |
| `quality` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `gates` | must be verified before promotion to production | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected continuous-agent-loop, self-check, patterns surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role continuous-agent-loop` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as continuous-agent-loop. Review the current state of continuous-agent-loop and list the top three risks ordered by task success.

Act as continuous-agent-loop. Produce a reversible plan to improve self-check with explicit verification commands and a rollback path.

Act as continuous-agent-loop. Explain to a newcomer in Bangla and English why patterns matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising continuous-agent-loop without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "continuous-agent-loop"
nexus vault bundle "continuous-agent-loop"
nexus routelearn record --task "..." --predicted general --actual continuous-agent-loop
nexus timeline add --role continuous-agent-loop --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `continuous-agent-loop` | core concept to verify | `continuous-agent-loop` |
| `self-check` | operational boundary | `continuous-agent-loop` |
| `patterns` | core concept to verify | `continuous-agent-loop` |
| `continuous` | review criterion | `continuous-agent-loop` |
| `autonomous` | measurement surface | `continuous-agent-loop` |
| `loops` | review criterion | `continuous-agent-loop` |
| `quality` | measurement surface | `continuous-agent-loop` |
| `gates` | operational boundary | `continuous-agent-loop` |

### Search this handbook with the local vault

```bash
nexus vault search "continuous-agent-loop" --prefix playbooks/roles
nexus vault bundle "continuous-agent-loop continuous-agent-loop"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
