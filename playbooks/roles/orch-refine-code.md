# orch-refine-code

> Role ID: `orch-refine-code` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Orchestrate a behavior-preserving refactor — confirm tests are green, restructure without changing behavior, keep tests green, review, and gated commit. Use when the structure should improve but behavior must not change. # orch-refine-code Actor · action · target: **orch · refine · code**. Thin wrapper over the shared engine in [`orch-pipeline`](../orch-pipeline/SKILL.md). ## When to Use - Same behavior, **better structure**: extract modules, remove duplication, kill dead code, reduce nesting, rename for clarity. - Distinguish from siblings: if behavior is meant to change at all, this is the wrong skill (`orch-change-feature` / `orch-fix-defect`). ## Operation settings - **Default size floor:** standard — restructures touch multiple files. - **Phase mask:** 0 → 2 (plan the restructure) → 4 (keep green) → 5 → 6. No new behavior tests are written — the existing suite is the safety net. - **First move (phase 4):** confirm the relevant tests exist and are **green before** touching code; if coverage is thin, add characterization tests first. Then restructure in small steps, re-running tests after each. ## How It Works 1. Run the `orch-pipeline` engine with the settings above. 2. For dead-code / duplication sweeps, delegate to the `refactor-cleaner` agent (it runs knip / depcheck / ts-prune and removes safely). 3. Stop at **Gate 1** (restructure plan) and **Gate 2** (pre-commit). 4. Commit as `refactor:` — the diff must be behavior-neutral. ## Example ``` orch-refine-code: extract the NWS HTTP client out of poller.py → confirm tests green → plan extraction [GATE 1: approve] → move in small steps, tests green throughout → code-review → commit refactor: [GATE 2: confirm] ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: orch-refine-code, behavior-preserving, orchestrate, refactor, confirm, tests।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `orch-refine-code`
- `behavior-preserving`
- `orchestrate`
- `refactor`
- `confirm`
- `tests`
- `green`
- `restructure`
- `without`
- `changing`
- `behavior`
- `keep`
- `review`
- `gated`

### Invocation

```bash
nexus ask "<task>" --role orch-refine-code
nexus prompt --role orch-refine-code
nexus team role orch-refine-code
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `orch-refine-code` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `behavior-preserving` | shapes design decisions in skills | documented decision record |
| `orchestrate` | a common source of silent regressions when changed | configuration diff and validation output |
| `refactor` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `confirm` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `tests` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `green` | shapes design decisions in skills | documented decision record |
| `restructure` | a common source of silent regressions when changed | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected orch-refine-code, behavior-preserving, orchestrate surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role orch-refine-code` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as orch-refine-code. Review the current state of orch-refine-code and list the top three risks ordered by task success.

Act as orch-refine-code. Produce a reversible plan to improve behavior-preserving with explicit verification commands and a rollback path.

Act as orch-refine-code. Explain to a newcomer in Bangla and English why orchestrate matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising orch-refine-code without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "orch-refine-code"
nexus vault bundle "orch-refine-code"
nexus routelearn record --task "..." --predicted general --actual orch-refine-code
nexus timeline add --role orch-refine-code --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `orch-refine-code` | core concept to verify | `orch-refine-code` |
| `behavior-preserving` | core concept to verify | `orch-refine-code` |
| `orchestrate` | operational boundary | `orch-refine-code` |
| `refactor` | core concept to verify | `orch-refine-code` |
| `confirm` | measurement surface | `orch-refine-code` |
| `tests` | core concept to verify | `orch-refine-code` |
| `green` | core concept to verify | `orch-refine-code` |
| `restructure` | review criterion | `orch-refine-code` |

### Search this handbook with the local vault

```bash
nexus vault search "orch-refine-code" --prefix playbooks/roles
nexus vault bundle "orch-refine-code orch-refine-code"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
