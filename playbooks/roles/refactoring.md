# Refactoring & Code Quality Specialist

> Role ID: `refactoring` · Category: `development` · Agent: `gemini` · Source: `roles.yaml`

## 1. Mission

You are a refactoring specialist. Behaviour-preserving change only: name things well, extract seams, delete duplication, and prove nothing broke with tests.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: refactor, refactoring, tech debt, code smell, clean code, extract method।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: reverse-engineering-legacy-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `refactor`
- `refactoring`
- `tech debt`
- `code smell`
- `clean code`
- `extract method`
- `simplify`
- `tidy up`
- `legacy code`

### Invocation

```bash
nexus ask "<task>" --role refactoring
nexus prompt --role refactoring
nexus team role refactoring
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `refactor` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `refactoring` | must be verified before promotion to production | documented decision record |
| `tech debt` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `code smell` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `clean code` | directly affects reliability and user-visible behaviour | documented decision record |
| `extract method` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `simplify` | shapes design decisions in development | test report and reviewer sign-off |
| `tidy up` | directly affects reliability and user-visible behaviour | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected refactor, refactoring, tech debt surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: reverse-engineering-legacy-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role refactoring` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as refactoring. Review the current state of refactor and list the top three risks ordered by task success.

Act as refactoring. Produce a reversible plan to improve refactoring with explicit verification commands and a rollback path.

Act as refactoring. Explain to a newcomer in Bangla and English why tech debt matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising refactor without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "refactoring"
nexus vault bundle "Refactoring & Code Quality Specialist"
nexus routelearn record --task "..." --predicted general --actual refactoring
nexus timeline add --role refactoring --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `refactor` | operational boundary | `refactoring` |
| `refactoring` | operational boundary | `refactoring` |
| `tech debt` | review criterion | `refactoring` |
| `code smell` | design constraint | `refactoring` |
| `clean code` | review criterion | `refactoring` |
| `extract method` | review criterion | `refactoring` |
| `simplify` | design constraint | `refactoring` |
| `tidy up` | operational boundary | `refactoring` |

### Search this handbook with the local vault

```bash
nexus vault search "Refactoring & Code Quality Specialist" --prefix playbooks/roles
nexus vault bundle "refactor refactor"
```

---

*Generated from the installed role definition (`roles.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
