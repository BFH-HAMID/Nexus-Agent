# orch-change-feature

> Role ID: `orch-change-feature` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Orchestrate altering an existing, working feature to new desired behavior — update its tests to the new spec, change the implementation to match, review, and gated commit. Use when behavior is not broken but should be different. # orch-change-feature Actor · action · target: **orch · change · feature**. Thin wrapper over the shared engine in [`orch-pipeline`](../orch-pipeline/SKILL.md). ## When to Use - An existing feature **works**, but the desired behavior is different ("change", "adjust", "make it also …", "instead of X do Y"). - Distinguish from siblings: - **not** broken → not `orch-fix-defect` (no bug to reproduce). - **not** new → not `orch-add-feature` (the capability already exists). ## Operation settings - **Default size floor:** small — most tweaks are a function or two. - **Phase mask:** 0 → (1 only if the new behavior needs research) → light 2 → 4 → 5 → 6. - **First move (phase 4):** update the *existing* tests to express the new desired behavior, then change the implementation until they pass. Changing the tests first is what separates a tweak from a fix. ## How It Works 1. Run the `orch-pipeline` engine with the settings above. 2. Keep the plan light — only `standard`+ size warrants the full `planner` pass. 3. Stop at **Gate 1** (plan / changed-test approval) and **Gate 2** (pre-commit). 4. Add `security-reviewer` if the change touches a security trigger. ## Example ``` orch-change-feature: make nws-poller alert at 2 warnings instead of 3 → update threshold tests to new spec → change impl to green → code-review → commit [GATE 2: confirm] ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: orch-change-feature, orchestrate, altering, existing, working, feature।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `orch-change-feature`
- `orchestrate`
- `altering`
- `existing`
- `working`
- `feature`
- `desired`
- `behavior`
- `update`
- `tests`
- `spec`
- `change`
- `implementation`
- `match`

### Invocation

```bash
nexus ask "<task>" --role orch-change-feature
nexus prompt --role orch-change-feature
nexus team role orch-change-feature
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `orch-change-feature` | a common source of silent regressions when changed | documented decision record |
| `orchestrate` | must be verified before promotion to production | documented decision record |
| `altering` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `existing` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `working` | must be verified before promotion to production | configuration diff and validation output |
| `feature` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `desired` | must be verified before promotion to production | configuration diff and validation output |
| `behavior` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected orch-change-feature, orchestrate, altering surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | no regression versus the established baseline |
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

Escalate when an assumption fails verification twice.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role orch-change-feature` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as orch-change-feature. Review the current state of orch-change-feature and list the top three risks ordered by task success.

Act as orch-change-feature. Produce a reversible plan to improve orchestrate with explicit verification commands and a rollback path.

Act as orch-change-feature. Explain to a newcomer in Bangla and English why altering matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising orch-change-feature without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "orch-change-feature"
nexus vault bundle "orch-change-feature"
nexus routelearn record --task "..." --predicted general --actual orch-change-feature
nexus timeline add --role orch-change-feature --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `orch-change-feature` | design constraint | `orch-change-feature` |
| `orchestrate` | design constraint | `orch-change-feature` |
| `altering` | review criterion | `orch-change-feature` |
| `existing` | operational boundary | `orch-change-feature` |
| `working` | core concept to verify | `orch-change-feature` |
| `feature` | core concept to verify | `orch-change-feature` |
| `desired` | core concept to verify | `orch-change-feature` |
| `behavior` | measurement surface | `orch-change-feature` |

### Search this handbook with the local vault

```bash
nexus vault search "orch-change-feature" --prefix playbooks/roles
nexus vault bundle "orch-change-feature orch-change-feature"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
