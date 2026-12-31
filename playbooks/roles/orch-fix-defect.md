# orch-fix-defect

> Role ID: `orch-fix-defect` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, and gated commit — by delegating each phase to the matching ECC agent. Use when existing behavior is broken or wrong. # orch-fix-defect Actor · action · target: **orch · fix · defect**. Thin wrapper over the shared engine in [`orch-pipeline`](../orch-pipeline/SKILL.md). ## When to Use - Something is **broken**: wrong output, an error, a crash, a regression. - Distinguish from siblings: - behavior is correct but you want it different → `orch-change-feature`. - the capability does not exist yet → `orch-add-feature`. ## Operation settings - **Default size floor:** small (often trivial). - **Phase mask:** 0 → (light 2 only if root cause is non-obvious or standard+) → 4 → 5 → 6. Research (1) is usually skipped. - **First move (phase 4):** reproduce the bug as a **new failing** test (regression test), then fix until it goes green. Proving the bug exists first is what separates a fix from a tweak. ## How It Works 1. Run the `orch-pipeline` engine with the settings above. 2. If the root cause is unclear, scope it with `code-explorer` before the red test; escalate build breaks to `build-error-resolver` / `/build-fix`. 3. Stop at **Gate 1** (only if a plan was produced) and **Gate 2** (pre-commit). 4. Add `security-reviewer` if the defect sits in a security-sensitive path. ## Example ``` orch-fix-defect: poller crashes on empty NWS response → write failing test reproducing the crash → fix to green → code-review → commit [GATE 2: confirm] (commit: fix:) ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: orch-fix-defect, orchestrate, fixing, bug, reproduce, failing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `orch-fix-defect`
- `orchestrate`
- `fixing`
- `bug`
- `reproduce`
- `failing`
- `regression`
- `test`
- `fix`
- `green`
- `review`
- `gated`
- `commit`
- `delegating`

### Invocation

```bash
nexus ask "<task>" --role orch-fix-defect
nexus prompt --role orch-fix-defect
nexus team role orch-fix-defect
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `orch-fix-defect` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `orchestrate` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `fixing` | must be verified before promotion to production | documented decision record |
| `bug` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `reproduce` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `failing` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `regression` | must be verified before promotion to production | test report and reviewer sign-off |
| `test` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected orch-fix-defect, orchestrate, fixing surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | measured on a reproducible workload |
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role orch-fix-defect` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as orch-fix-defect. Review the current state of orch-fix-defect and list the top three risks ordered by task success.

Act as orch-fix-defect. Produce a reversible plan to improve orchestrate with explicit verification commands and a rollback path.

Act as orch-fix-defect. Explain to a newcomer in Bangla and English why fixing matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising orch-fix-defect without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "orch-fix-defect"
nexus vault bundle "orch-fix-defect"
nexus routelearn record --task "..." --predicted general --actual orch-fix-defect
nexus timeline add --role orch-fix-defect --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `orch-fix-defect` | operational boundary | `orch-fix-defect` |
| `orchestrate` | measurement surface | `orch-fix-defect` |
| `fixing` | design constraint | `orch-fix-defect` |
| `bug` | measurement surface | `orch-fix-defect` |
| `reproduce` | review criterion | `orch-fix-defect` |
| `failing` | design constraint | `orch-fix-defect` |
| `regression` | review criterion | `orch-fix-defect` |
| `test` | design constraint | `orch-fix-defect` |

### Search this handbook with the local vault

```bash
nexus vault search "orch-fix-defect" --prefix playbooks/roles
nexus vault bundle "orch-fix-defect orch-fix-defect"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
