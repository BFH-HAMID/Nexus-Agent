# project-flow-ops

> Role ID: `project-flow-ops` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Operate execution flow across GitHub and Linear by triaging issues and pull requests, linking active work, and keeping GitHub public-facing while Linear remains the internal execution layer. Use when the user wants backlog control, PR triage, or GitHub-to-Linear coordination. # Project Flow Ops This skill turns disconnected GitHub issues, PRs, and Linear tasks into one execution flow. Use it when the problem is coordination, not coding. ## When to Use - Triage open PR or issue backlogs - Decide what belongs in Linear vs what should remain GitHub-only - Link active GitHub work to internal execution lanes - Classify PRs into merge, port/rebuild, close, or park - Audit whether review comments, CI failures, or stale issues are blocking execution ## Operating Model - **GitHub** is the public and community truth - **Linear** is the internal execution truth for active scheduled work - Not every GitHub issue needs a Linear issue - Create or update Linear only when the work is: - active - delegated - scheduled - cross-functional - important enough to track internally ## Core Workflow ### 1. Read the public surface first Gather: - GitHub issue or PR state - author and branch status - review comments - CI status - linked issues ### 2. Classify the work Every item should end up in one of these states: | State | Meaning | |-------|---------| | Merge | self-contained, policy-compliant, ready | | Port/Rebuild | useful idea, but should be manually re-landed inside ECC | | Close | wrong direction, stale, unsafe, or duplicated | | Park | potentially useful, but not scheduled now | ### 3. Decide whether Linear is warranted Create or update Linear only if: - execution is actively planned - multiple repos or workstreams are involved - the work needs internal ownership or sequencing - the issue is part of a larger program lane Do not mirror everything mechanically. ### 4. Keep the two systems consistent When work is active: - GitHub issue/PR should say what is happening publicly - Linear should track owner, priority, and execution lane internally When work ships or is rejected: - post the public resolution back to GitHub - mark the Linear task accordingly ## Review Rules - Never merge from title, summary, or trust alone; use the full diff - External-source features should be rebuilt inside ECC when they are valuable but not self-contained - CI red means classify and fix or block; do not pretend it is merge-ready - If the real blocker is product direction, say so instead of hiding behind tooling ## Output Format Return: ```text PUBLIC STATUS - issue / PR state - CI / review state CLASSIFICATION - merge / port-rebuild / close / park - one-paragraph rationale LINEAR ACTION - create / update / no Linear item needed - project / lane if applicable NEXT OPERATOR ACTION - exact next move ``` ## Good Use Cases - "Audit the open PR backlog and tell me what to merge vs rebuild" - "Map GitHub issues into our ECC 1.x and ECC 2.0 program lanes" - "Check whether this needs a Linear issue or should stay GitHub-only"

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: project-flow-ops, public-facing, github-to-linear, operate, execution, flow।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: project-management-ops-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `project-flow-ops`
- `public-facing`
- `github-to-linear`
- `operate`
- `execution`
- `flow`
- `across`
- `github`
- `linear`
- `triaging`
- `issues`
- `pull`
- `requests`
- `linking`

### Invocation

```bash
nexus ask "<task>" --role project-flow-ops
nexus prompt --role project-flow-ops
nexus team role project-flow-ops
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `project-flow-ops` | must be verified before promotion to production | documented decision record |
| `public-facing` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `github-to-linear` | must be verified before promotion to production | audit log or reproducible transcript |
| `operate` | directly affects reliability and user-visible behaviour | documented decision record |
| `execution` | provides a measurable signal for acceptance criteria | documented decision record |
| `flow` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `across` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `github` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected project-flow-ops, public-facing, github-to-linear surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: project-management-ops-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role project-flow-ops` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as project-flow-ops. Review the current state of project-flow-ops and list the top three risks ordered by task success.

Act as project-flow-ops. Produce a reversible plan to improve public-facing with explicit verification commands and a rollback path.

Act as project-flow-ops. Explain to a newcomer in Bangla and English why github-to-linear matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising project-flow-ops without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "project-flow-ops"
nexus vault bundle "project-flow-ops"
nexus routelearn record --task "..." --predicted general --actual project-flow-ops
nexus timeline add --role project-flow-ops --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `project-flow-ops` | measurement surface | `project-flow-ops` |
| `public-facing` | operational boundary | `project-flow-ops` |
| `github-to-linear` | core concept to verify | `project-flow-ops` |
| `operate` | review criterion | `project-flow-ops` |
| `execution` | design constraint | `project-flow-ops` |
| `flow` | core concept to verify | `project-flow-ops` |
| `across` | core concept to verify | `project-flow-ops` |
| `github` | design constraint | `project-flow-ops` |

### Search this handbook with the local vault

```bash
nexus vault search "project-flow-ops" --prefix playbooks/roles
nexus vault bundle "project-flow-ops project-flow-ops"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
