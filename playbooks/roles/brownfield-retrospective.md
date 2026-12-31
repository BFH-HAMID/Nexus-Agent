# brownfield-retrospective

> Role ID: `brownfield-retrospective` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Run the ECC engineering process retroactively against an existing project slice. Audit current state, reconstruct past decisions, produce a four-axis gap register (thinking, coding practice, missing features, technology selection), then execute fixes forward through the plan-TDD-review pipeline. Use when adopting ECC mid-project, taking over an inherited codebase, or asking what was missed and wha [... truncated on import] # Brownfield Retrospective Run ECC's engineering process retroactively against a project that was built without it. Pick any slice of an existing codebase, audit what exists, reconstruct how it got there, extract a four-axis gap register, then execute the fixes forward through the standard ECC pipeline. The workflow is slice-first: no whole-repo onboarding is required before it is useful, and every phase is re-enterable from a durable artifact on disk. Start in the middle, work backwards, then move forward. ## When to Activate - Adopting ECC in a repository that already exists and is already shaped - User asks to "audit my existing project", "retro this codebase", or "what did we miss?" - Taking over, inheriting, or returning to a codebase after a long gap - User asks "why is it like this?" followed by "should it stay like this?" - A module, feature, or service needs a rethink before the next feature lands on top of it - Deciding whether a legacy area should be fixed forward, rewritten, or left documented as-is ## When Not to Use - Greenfield work with no existing code — use `planner` and `tdd-workflow` directly - Onboarding to spec-driven development without the redesign loop — the `spec-miner` agent does that on its own - A launch go/no-go production-readiness pass — use `production-audit` - Security-only sweeps — use `security-review` - Team process retrospectives (sprint ceremonies) — this audits a codebase, not people ## The Working Set All artifacts are written inside the audited project, under `docs/retro/<slice>/`: | File | Phase | Purpose | |------|-------|---------| | `gap-register.md` | 0-6 | The state machine — perimeter, `Current phase:` marker, and rows. The only file required to resume mid-stream. | | `baseline-audit.md` | 1 | Reviewer findings, test/CI snapshot, TODO inventory. | | `reconstructed-spec.md` | 2 | What the code actually does today (Requirements + Invariants). | | `target-design.md` | 4 | Target shape for the slice and the fix sequence. | Backfilled decisions go to `docs/adr/` per the `architecture-decision-records` skill. If the project uses OpenSpec, `reconstructed-spec.md` may instead be `openspec/specs/<capability>/spec.md` produced by `spec-miner`. ## How It Works ### Phase 0 — Pick the Entry Point Start from what the user cares about today. Do not map the whole repo first. Any of these is a valid slice: | User signal | Slice | |-------------|-------| | Names a directory, module, or service | That path plus its direct callers | | Names a feature or user flow | The files that implement it, traced from the entry point | | Names a bug, incident, or pain point | The code that produced it plus one level of call chain | | Names a dependency or tech choice | Everything that touches it | | Names nothing | The 2-3 hottest paths by churn — propose them and let the user pick | Record the perimeter at the top of `gap-register.md` before anything else: paths in scope, entry points, callers, blast radius. Budget the slice at roughly 15 files or 2,000 lines; if the user's pick is bigger, cut it into named sub-slices and register each as its own row of work. A slice too big to audit in one session is a slice that never finishes. Keep a `Current phase:` marker beside the perimeter and advance it each time a phase completes. ### Phase 1 — Present-State Audit Establish what exists now, with evidence. Do not fix anything yet. 1. Recon the slice: manifest and framework fingerprint, entry points, test layout, CI checks (borrow the recon steps from `codebase-onboarding`, scoped to the perimeter). 2. Run the reviewers that match the stack, in parallel where possible. Every finding must carry a `file:line` pointer: - The language reviewer for the stack (`typescript-reviewer`, `python-reviewer`, `go-reviewer`, ...) - `security-reviewer` - `silent-failure-hunter` for swallowed errors - `type-design-analyzer` where invariants are encoded in types - `performance-optimizer` only if the slice is on a hot path 3. Snapshot the current state: test count and coverage, lint/CI status, `TODO`/`FIXME`/`HACK` inventory inside the perimeter. Write everything to `baseline-audit.md`. Findings that get fixed during this phase corrupt the baseline — hold them for the register. ### Phase 2 — Backward Reconstruction Work backwards from the present state to the decisions that produced it. 1. Mine the behavioral spec: run `spec-miner` against the slice. Its Requirements (WHEN → THEN) and Invariants become `reconstructed-spec.md` — the baseline truth for Phase 5 tests. 2. Git archaeology on the perimeter: - `git log --oneline -- <slice>` for directory history; use `--follow` only with a single file path — age, authors, cadence - Largest and most reverted commits — where the design changed under pressure - Churn hotspots — files changed far more often than neighbors - Dead ends — branches or scaffolding that never shipped 3. Decision inventory: list the significant decisions frozen into the code (stack and framework choices, data model, boundaries, error strategy, state management). Check each against `docs/adr/`, README, and comments. Every decision with no written record is itself a pre-existing thinking gap — record it in Phase 3, do not silently backfill it here. 4. Where behavior is opaque, use `code-explorer` to trace execution paths before guessing at intent. ### Phase 3 — Gap Analysis (Four Axes) Convert the audit and reconstruction into register rows. One axis per class of gap: | Axis | Question | Sources | [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: brownfield-retrospective, four-axis, plan-tdd-review, mid-project, run, ecc।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: reverse-engineering-legacy-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `brownfield-retrospective`
- `four-axis`
- `plan-tdd-review`
- `mid-project`
- `run`
- `ecc`
- `engineering`
- `process`
- `retroactively`
- `against`
- `existing`
- `project`
- `slice`
- `audit`

### Invocation

```bash
nexus ask "<task>" --role brownfield-retrospective
nexus prompt --role brownfield-retrospective
nexus team role brownfield-retrospective
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `brownfield-retrospective` | must be verified before promotion to production | documented decision record |
| `four-axis` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `plan-tdd-review` | shapes design decisions in skills | documented decision record |
| `mid-project` | directly affects reliability and user-visible behaviour | documented decision record |
| `run` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `ecc` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `engineering` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `process` | a common source of silent regressions when changed | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected brownfield-retrospective, four-axis, plan-tdd-review surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: reverse-engineering-legacy-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role brownfield-retrospective` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as brownfield-retrospective. Review the current state of brownfield-retrospective and list the top three risks ordered by task success.

Act as brownfield-retrospective. Produce a reversible plan to improve four-axis with explicit verification commands and a rollback path.

Act as brownfield-retrospective. Explain to a newcomer in Bangla and English why plan-tdd-review matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising brownfield-retrospective without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "brownfield-retrospective"
nexus vault bundle "brownfield-retrospective"
nexus routelearn record --task "..." --predicted general --actual brownfield-retrospective
nexus timeline add --role brownfield-retrospective --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `brownfield-retrospective` | operational boundary | `brownfield-retrospective` |
| `four-axis` | core concept to verify | `brownfield-retrospective` |
| `plan-tdd-review` | design constraint | `brownfield-retrospective` |
| `mid-project` | design constraint | `brownfield-retrospective` |
| `run` | design constraint | `brownfield-retrospective` |
| `ecc` | design constraint | `brownfield-retrospective` |
| `engineering` | review criterion | `brownfield-retrospective` |
| `process` | design constraint | `brownfield-retrospective` |

### Search this handbook with the local vault

```bash
nexus vault search "brownfield-retrospective" --prefix playbooks/roles
nexus vault bundle "brownfield-retrospective brownfield-retrospective"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
