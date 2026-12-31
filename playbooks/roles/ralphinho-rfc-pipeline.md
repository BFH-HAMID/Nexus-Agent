# ralphinho-rfc-pipeline

> Role ID: `ralphinho-rfc-pipeline` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Split an RFC into a multi-agent execution DAG — decompose into work units with dependencies and acceptance tests, run research, plan, implement, test, and review per unit, then merge through a queue with re-based branches and final system verification. Use when a feature is too large for a single agent pass, orchestrating RFC-driven multi-agent execution, or managing merge queues across agent-buil [... truncated on import] # Ralphinho RFC Pipeline Inspired by [humanplane](https://github.com/humanplane) style RFC decomposition patterns and multi-unit orchestration workflows. Use this skill when a feature is too large for a single agent pass and must be split into independently verifiable work units. ## Pipeline Stages 1. RFC intake 2. DAG decomposition 3. Unit assignment 4. Unit implementation 5. Unit validation 6. Merge queue and integration 7. Final system verification ## Unit Spec Template Each work unit should include: - `id` - `depends_on` - `scope` - `acceptance_tests` - `risk_level` - `rollback_plan` ## Complexity Tiers - Tier 1: isolated file edits, deterministic tests - Tier 2: multi-file behavior changes, moderate integration risk - Tier 3: schema/auth/perf/security changes ## Quality Pipeline per Unit 1. research 2. implementation plan 3. implementation 4. tests 5. review 6. merge-ready report ## Merge Queue Rules - Never merge a unit with unresolved dependency failures. - Always rebase unit branches on latest integration branch. - Re-run integration tests after each queued merge. ## Recovery If a unit stalls: - evict from active queue - snapshot findings - regenerate narrowed unit scope - retry with updated constraints ## Outputs - RFC execution log - unit scorecards - dependency graph snapshot - integration risk summary

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: deliberate; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: ralphinho-rfc-pipeline, multi-agent, re-based, rfc-driven, agent-buil, split।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ralphinho-rfc-pipeline`
- `multi-agent`
- `re-based`
- `rfc-driven`
- `agent-buil`
- `split`
- `rfc`
- `execution`
- `dag`
- `decompose`
- `work`
- `units`
- `dependencies`
- `acceptance`

### Invocation

```bash
nexus ask "<task>" --role ralphinho-rfc-pipeline
nexus prompt --role ralphinho-rfc-pipeline
nexus team role ralphinho-rfc-pipeline
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ralphinho-rfc-pipeline` | must be verified before promotion to production | test report and reviewer sign-off |
| `multi-agent` | must be verified before promotion to production | audit log or reproducible transcript |
| `re-based` | a common source of silent regressions when changed | documented decision record |
| `rfc-driven` | shapes design decisions in skills | audit log or reproducible transcript |
| `agent-buil` | must be verified before promotion to production | audit log or reproducible transcript |
| `split` | must be verified before promotion to production | documented decision record |
| `rfc` | directly affects reliability and user-visible behaviour | documented decision record |
| `execution` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ralphinho-rfc-pipeline, multi-agent, re-based surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | documented with a pass/fail artefact |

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
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ralphinho-rfc-pipeline` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ralphinho-rfc-pipeline. Review the current state of ralphinho-rfc-pipeline and list the top three risks ordered by task success.

Act as ralphinho-rfc-pipeline. Produce a reversible plan to improve multi-agent with explicit verification commands and a rollback path.

Act as ralphinho-rfc-pipeline. Explain to a newcomer in Bangla and English why re-based matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ralphinho-rfc-pipeline without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ralphinho-rfc-pipeline"
nexus vault bundle "ralphinho-rfc-pipeline"
nexus routelearn record --task "..." --predicted general --actual ralphinho-rfc-pipeline
nexus timeline add --role ralphinho-rfc-pipeline --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ralphinho-rfc-pipeline` | measurement surface | `ralphinho-rfc-pipeline` |
| `multi-agent` | review criterion | `ralphinho-rfc-pipeline` |
| `re-based` | review criterion | `ralphinho-rfc-pipeline` |
| `rfc-driven` | operational boundary | `ralphinho-rfc-pipeline` |
| `agent-buil` | design constraint | `ralphinho-rfc-pipeline` |
| `split` | operational boundary | `ralphinho-rfc-pipeline` |
| `rfc` | design constraint | `ralphinho-rfc-pipeline` |
| `execution` | core concept to verify | `ralphinho-rfc-pipeline` |

### Search this handbook with the local vault

```bash
nexus vault search "ralphinho-rfc-pipeline" --prefix playbooks/roles
nexus vault bundle "ralphinho-rfc-pipeline ralphinho-rfc-pipeline"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
