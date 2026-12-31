# intent-driven-development

> Role ID: `intent-driven-development` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Turn ambiguous or high-impact product and engineering changes into scoped, verifiable acceptance criteria before or alongside implementation. Use when a user asks to clarify a feature, define acceptance criteria, de-risk a security/data/migration/integration change, prepare implementation requirements for another agent, or make a complex request testable. Do not trigger for trivial edits, straight [... truncated on import] # Intent-Driven Development Produce useful acceptance criteria without turning specification into ceremony. Inspect available context first, expose genuine ambiguity, and choose verification methods that fit the work and its risk. ## When to Activate - User asks to clarify a feature, define acceptance criteria, or de-risk a change before implementation - Request touches security, authentication, persistent data, migrations, external APIs, or compliance - User wants to prepare a handoff artifact for another agent or team - Request is ambiguous enough that the expected outcome is not yet observable or testable - User explicitly invokes this skill with `/intent-driven-development` Do not activate for trivial edits, straightforward one-line fixes, active debugging sessions, code review requests, or implementation requests whose acceptance conditions are already clear. ## How It Works 1. **Inspect context first** — reads the repository, docs, schemas, and test infrastructure for technical facts before asking any question, while treating product/business constraints as something only the user or a product artifact can supply 2. **Choose depth** — selects Quick Capture (3-7 criteria, low/moderate risk) or Full Acceptance Brief (security, data, migration, cross-system changes) based on the risk profile 3. **Ask minimally** — only asks questions whose answers cannot be inferred and that materially change scope or behavior 4. **Write observable criteria** — each AC-NNN describes a starting condition, trigger, expected outcome, prohibited side effect, verification method, and priority; no vague words like "correctly" or "securely" without evidence 5. **Proceed or hand off** — for clear requests with no blocking risks, records criteria and continues; for risky changes, presents blockers and waits for confirmation 6. **Handle revision** — if an AC fails mid-implementation due to architectural constraints, marks it `[revised]`, updates scope or verification method, increments the revision number, and re-presents only the changed criteria ## Examples **Quick Capture — "Add CSV export to the dashboard"** ``` Goal: Authenticated users can download dashboard data as a CSV file. In scope: Export of currently filtered rows; filename includes date. Out of scope: Scheduled exports, email delivery, Excel format. Assumptions: Max row count is under 10k; no PII in exported fields. AC-001: Export generates file with correct headers - Scenario: authenticated user, at least one data row visible - Action: click "Export CSV" - Expected: browser downloads file with columns [id, name, created_at] - Must not: expose internal fields or rows belonging to other users - Verification: automated integration test + manual schema spot-check - Priority: Required ``` **Full Acceptance Brief trigger — "Migrate user auth to OAuth"** Auth change + external dependency + existing session data → Full Brief with Risk Review table, blocking decisions on session invalidation strategy, and explicit rollback AC. **Existing spec review — user pastes a PRD** Skill reviews it for missing scope boundaries, unverifiable requirements ("the system shall be fast"), and silent assumptions, then returns corrected or supplemental criteria without restarting discovery. ## Operating Rules 1. Inspect the available repository, documentation, issue, design, and test context before asking for technical facts that can be discovered locally. 2. Do not infer product or business constraints from code. Business rules, compliance and regulatory obligations, contractual SLAs, pricing, data-retention policy, prioritization, and target users cannot be read from a repository. Treat them as unknown until the user supplies them or an authoritative product artifact (PRD, contract, policy document) states them. Record them as assumptions flagged for confirmation, never as discovered facts. The repository tells you how the system behaves today, not what the business requires it to do. 3. Ask only questions whose answers are required and cannot be safely inferred. Group short, related questions when that saves unnecessary turns. 4. Do not block implementation by default. When the user has asked to implement a sufficiently clear change, record key assumptions and acceptance criteria briefly, then proceed or hand them to the implementation workflow. 5. Require explicit user confirmation before proceeding only when an unresolved decision could create material security exposure, data loss, irreversible migration, contractual/API breakage, meaningful cost, or destructive external action. 6. Do not write an acceptance document into a repository, alter project files, create a branch, commit, or invoke another skill unless the user requests it or the active repository workflow explicitly requires it. 7. Treat automated tests as evidence, not truth. Prefer automation when reliable and proportionate; allow manual UX, accessibility, security, legal, or operational verification where automation cannot establish the outcome. 8. Never include real secrets, credentials, tokens, private keys, personal data, or sensitive production payloads in acceptance criteria, fixtures, examples, or saved artifacts. Use redacted or synthetic values. 9. Do not run destructive tests, migrations, security probes, load tests, paid external calls, or operations against production/live data without explicit authorization and an identified safe environment. [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: intent-driven-development, high-impact, de-risk, turn, ambiguous, product।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: dev-workflow-superpowers-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `intent-driven-development`
- `high-impact`
- `de-risk`
- `turn`
- `ambiguous`
- `product`
- `engineering`
- `changes`
- `scoped`
- `verifiable`
- `acceptance`
- `criteria`
- `before`
- `alongside`

### Invocation

```bash
nexus ask "<task>" --role intent-driven-development
nexus prompt --role intent-driven-development
nexus team role intent-driven-development
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `intent-driven-development` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `high-impact` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `de-risk` | must be verified before promotion to production | configuration diff and validation output |
| `turn` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `ambiguous` | provides a measurable signal for acceptance criteria | documented decision record |
| `product` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `engineering` | shapes design decisions in skills | test report and reviewer sign-off |
| `changes` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected intent-driven-development, high-impact, de-risk surface and its owners.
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
Primary teams: dev-workflow-superpowers-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role intent-driven-development` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as intent-driven-development. Review the current state of intent-driven-development and list the top three risks ordered by task success.

Act as intent-driven-development. Produce a reversible plan to improve high-impact with explicit verification commands and a rollback path.

Act as intent-driven-development. Explain to a newcomer in Bangla and English why de-risk matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising intent-driven-development without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "intent-driven-development"
nexus vault bundle "intent-driven-development"
nexus routelearn record --task "..." --predicted general --actual intent-driven-development
nexus timeline add --role intent-driven-development --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `intent-driven-development` | core concept to verify | `intent-driven-development` |
| `high-impact` | design constraint | `intent-driven-development` |
| `de-risk` | operational boundary | `intent-driven-development` |
| `turn` | operational boundary | `intent-driven-development` |
| `ambiguous` | core concept to verify | `intent-driven-development` |
| `product` | design constraint | `intent-driven-development` |
| `engineering` | operational boundary | `intent-driven-development` |
| `changes` | review criterion | `intent-driven-development` |

### Search this handbook with the local vault

```bash
nexus vault search "intent-driven-development" --prefix playbooks/roles
nexus vault bundle "intent-driven-development intent-driven-development"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
