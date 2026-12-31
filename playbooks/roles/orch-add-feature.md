# orch-add-feature

> Role ID: `orch-add-feature` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Orchestrate building a brand-new feature end to end — research, plan, TDD implementation, review, and gated commit — by delegating each phase to the matching ECC agent. Use when adding a capability that does not exist yet. # orch-add-feature Actor · action · target: **orch · add · feature**. Thin wrapper over the shared engine in [`orch-pipeline`](../orch-pipeline/SKILL.md). ## When to Use - The user wants a capability that does **not exist yet** ("add", "build", "implement", "support …"). - It is net-new behavior — not a correction (`orch-fix-defect`) and not an alteration of existing behavior (`orch-change-feature`). ## Operation settings - **Default size floor:** standard — run Research + Plan unless clearly small. - **Phase mask:** 0 → 1 → 2 → 4 → 5 → 6 (skip 3 Scaffold; that is MVP-only). - **First move (phase 4):** write *new* failing tests for the new behavior, then implement to green. ## How It Works 1. Run the `orch-pipeline` engine with the settings above. 2. Classify size first; small / trivial features collapse toward 4 → 5 → 6. 3. Stop at **Gate 1** (plan approval) and **Gate 2** (pre-commit). 4. Add `security-reviewer` if the feature touches a security trigger. > Related: `/feature-dev` is a standalone version of this flow. `orch-add-feature` > differs by sharing the `orch-pipeline` engine — the size classifier and the two > gates — with the rest of the family, so it right-sizes trivial features to 4 → 5 → 6. ## Example ``` orch-add-feature: add OAuth2 login to nws-poller → research existing auth libs → plan task_list [GATE 1: approve] → TDD each task → code-review (+ security-reviewer: auth path) → commit [GATE 2: confirm] ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: orch-add-feature, brand-new, orchestrate, feature, end, research।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `orch-add-feature`
- `brand-new`
- `orchestrate`
- `feature`
- `end`
- `research`
- `plan`
- `tdd`
- `implementation`
- `review`
- `gated`
- `commit`
- `delegating`
- `phase`

### Invocation

```bash
nexus ask "<task>" --role orch-add-feature
nexus prompt --role orch-add-feature
nexus team role orch-add-feature
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `orch-add-feature` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `brand-new` | shapes design decisions in skills | audit log or reproducible transcript |
| `orchestrate` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `feature` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `end` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `research` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `plan` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `tdd` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected orch-add-feature, brand-new, orchestrate surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | measured on a reproducible workload |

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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role orch-add-feature` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as orch-add-feature. Review the current state of orch-add-feature and list the top three risks ordered by task success.

Act as orch-add-feature. Produce a reversible plan to improve brand-new with explicit verification commands and a rollback path.

Act as orch-add-feature. Explain to a newcomer in Bangla and English why orchestrate matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising orch-add-feature without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "orch-add-feature"
nexus vault bundle "orch-add-feature"
nexus routelearn record --task "..." --predicted general --actual orch-add-feature
nexus timeline add --role orch-add-feature --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `orch-add-feature` | measurement surface | `orch-add-feature` |
| `brand-new` | design constraint | `orch-add-feature` |
| `orchestrate` | core concept to verify | `orch-add-feature` |
| `feature` | operational boundary | `orch-add-feature` |
| `end` | review criterion | `orch-add-feature` |
| `research` | design constraint | `orch-add-feature` |
| `plan` | core concept to verify | `orch-add-feature` |
| `tdd` | core concept to verify | `orch-add-feature` |

### Search this handbook with the local vault

```bash
nexus vault search "orch-add-feature" --prefix playbooks/roles
nexus vault bundle "orch-add-feature orch-add-feature"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
