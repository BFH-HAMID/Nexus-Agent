# orch-build-mvp

> Role ID: `orch-build-mvp` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Orchestrate bootstrapping a working MVP from a design or spec document — ingest the SDD/PRD, plan thin vertical slices, scaffold the first end-to-end slice, then drive a generator-evaluator build loop with review and gated feat commits. Use when a design or spec document must become a running MVP through planned vertical slices. # orch-build-mvp Actor · action · target: **orch · build · mvp**. Thin wrapper over the shared engine in [`orch-pipeline`](../orch-pipeline/SKILL.md). ## When to Use - The user has a **design / spec document** (SDD, PRD, system_design) and wants a working vertical slice bootstrapped from it. - Takes a doc path as its argument, e.g. `civicpulse/docs/SDD-v0.6.md`. ## Operation settings - **Default size floor:** large — this is the full pipeline including Scaffold. - **Phase mask:** 0 (read the spec) → 1 → 2 (heavy) → 3 (scaffold) → 4 → 5 → 6. - **First move (phase 0 → 2):** read the doc; extract scope, locked decisions, and the feature list; order it into **thin vertical slices** (one end-to-end path first, not all-models-then-all-views). Phase 3 stands up that first slice. ## How It Works 1. Run the `orch-pipeline` engine with the settings above. 2. **Reuse the existing GAN harness** instead of hand-rolling an iterate loop: - Translate the SDD into `gan-harness/spec.md` + `gan-harness/eval-rubric.md` (this stands in for what `gan-planner` would generate — you already have the spec). - Drive the build with `/gan-build "<one-line brief>" --skip-planner` (defaults: `--max-iterations 15`, `--pass-threshold 7.0`, `--eval-mode playwright`; use `--eval-mode code-only` for non-UI slices). - That command runs the `gan-generator` → `gan-evaluator` loop and writes `gan-harness/feedback/feedback-NNN.md` until the score passes or plateaus. 3. Stop at **Gate 1** (slice plan) and **Gate 2** (pre-commit). Commit the scaffold and each slice as separate `feat:` commits. 4. Add `security-reviewer` for any slice touching a security trigger. ## Example ``` orch-build-mvp: civicpulse/docs/SDD-v0.6.md → read SDD → slice list (vertical) → scaffold slice 1 [GATE 1: approve] → /gan-build --skip-planner (generator → evaluator loop) scores vs spec → review → commit feat: [GATE 2: confirm] → next slice ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: orch-build-mvp, end-to-end, generator-evaluator, orchestrate, bootstrapping, working।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `orch-build-mvp`
- `end-to-end`
- `generator-evaluator`
- `orchestrate`
- `bootstrapping`
- `working`
- `mvp`
- `design`
- `spec`
- `document`
- `ingest`
- `sdd`
- `prd`
- `plan`

### Invocation

```bash
nexus ask "<task>" --role orch-build-mvp
nexus prompt --role orch-build-mvp
nexus team role orch-build-mvp
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `orch-build-mvp` | shapes design decisions in skills | configuration diff and validation output |
| `end-to-end` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `generator-evaluator` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `orchestrate` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `bootstrapping` | must be verified before promotion to production | configuration diff and validation output |
| `working` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `mvp` | must be verified before promotion to production | configuration diff and validation output |
| `design` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected orch-build-mvp, end-to-end, generator-evaluator surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role orch-build-mvp` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as orch-build-mvp. Review the current state of orch-build-mvp and list the top three risks ordered by task success.

Act as orch-build-mvp. Produce a reversible plan to improve end-to-end with explicit verification commands and a rollback path.

Act as orch-build-mvp. Explain to a newcomer in Bangla and English why generator-evaluator matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising orch-build-mvp without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "orch-build-mvp"
nexus vault bundle "orch-build-mvp"
nexus routelearn record --task "..." --predicted general --actual orch-build-mvp
nexus timeline add --role orch-build-mvp --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `orch-build-mvp` | core concept to verify | `orch-build-mvp` |
| `end-to-end` | design constraint | `orch-build-mvp` |
| `generator-evaluator` | core concept to verify | `orch-build-mvp` |
| `orchestrate` | design constraint | `orch-build-mvp` |
| `bootstrapping` | measurement surface | `orch-build-mvp` |
| `working` | measurement surface | `orch-build-mvp` |
| `mvp` | measurement surface | `orch-build-mvp` |
| `design` | core concept to verify | `orch-build-mvp` |

### Search this handbook with the local vault

```bash
nexus vault search "orch-build-mvp" --prefix playbooks/roles
nexus vault bundle "orch-build-mvp orch-build-mvp"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
