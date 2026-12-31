# orch-pipeline

> Role ID: `orch-pipeline` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Shared orchestration engine behind the orch-* skill family — the gated Research-Plan-TDD-Review-Commit pipeline, size classifier, agent and command map, and two human gates (plan approval, commit confirmation) that orch-* operation skills delegate to. Use indirectly via orch-add-feature, orch-fix-defect, orch-change-feature, orch-refine-code, or orch-build-mvp; read directly only when adding an or [... truncated on import] # Orchestrator Pipeline (shared engine) The `orch-*` skills are thin wrappers. They do not re-implement any work — they classify the request, choose which phases of *this* pipeline run, and delegate each phase to an existing ECC agent or command. This file is that pipeline. > Invoke an operation skill (`orch-add-feature`, `orch-fix-defect`, …) rather > than this engine directly. This file is the reference they point at. ## When to Use - Loaded indirectly whenever an `orch-*` operation skill runs. - Read directly only when adding a new operation to the family or tuning the shared phases, gates, or agent map. ## The operation family | Skill | Operation | Trigger | First move | |-------|-----------|---------|------------| | `orch-add-feature` | feature | capability does not exist yet | research + plan a new slice | | `orch-change-feature` | tweak | works, but desired behavior differs | amend existing behavior *and its tests* | | `orch-fix-defect` | fix | broken; behavior is wrong | reproduce as a failing test, then fix | | `orch-refine-code` | refactor | behavior stays, structure improves | restructure while keeping tests green | | `orch-build-mvp` | mvp | bootstrap from a design/spec doc | ingest doc → vertical slices | > These wrappers **compose** existing ECC commands rather than replace them: > `/feature-dev`, `/plan`, `/code-review`, `/build-fix`, `/refactor-clean`, and > `/gan-build`, plus the `tdd-workflow` skill. The orch-* family adds the shared > size classifier and the two gates > on top of them, so one umbrella covers all five operations consistently. ## Step 0 — Classify size (right-sizing) Ceremony scales to blast radius. Score the request on three signals, take the **highest** tier any signal reaches, and state the result in one line so the user can override: | Tier | Files touched | New dependency / contract | Design ambiguity | Phases that run | |------|---------------|---------------------------|------------------|-----------------| | trivial | 1, a few lines | none | none — the change is obvious | 4 → 5 → 6 | | small | 1 file / 1 function | none | clear once you read the code | (1 light) → 4 → 5 → 6 | | standard | 2–5 files | maybe a new internal module | one real choice to make | 1 → 2 → 4 → 5 → 6 | | large | many / cross-cutting | new external dep, public API, or a spec doc | multiple open questions | 1 → 2 → (3) → 4 → 5 → 6 | Phase 0 (Intake) always runs and is omitted from the mask column above. The tie-breaker: anything touching a security trigger (below) or a public API / contract is **at least** standard, regardless of file count. ## The phases Each phase delegates — it does not do the work inline. - **0. Intake** — restate the request. For `orch-build-mvp`, read the spec/design doc and extract scope, locked decisions, and a feature list. - **1. Research & Reuse** — per `rules/common/development-workflow.md`: `gh search repos` / `gh search code`, then Context7 / vendor docs, then package registries, then Exa. Prefer adopting a proven implementation over net-new code. - **2. Plan** — delegate to the `planner` agent (or `architect` / `code-architect` for structural decisions). Output a `task_list` ordered as thin vertical slices. → **GATE 1.** - **3. Scaffold** — `orch-build-mvp` only: stand up the first end-to-end slice. - **4. Implement (TDD)** — drive each task through the `tdd-guide` agent (or the `tdd-workflow` skill): red → green → refactor. Honor the operation's first-move rule. - **5. Review** — `code-reviewer` agent / `/code-review`. Add `security-reviewer` whenever the diff touches a security trigger (below). - **6. Commit** — conventional commits (`feat:` / `fix:` / `refactor:` / …), one per logical chunk. → **GATE 2.** ## The two gates This family is **gated, not autonomous**: 1. **GATE 1 — after Plan.** Present the `task_list`; do not write implementation code until the user approves. 2. **GATE 2 — before Commit.** Present the diff summary and proposed messages; do not commit until the user confirms. Everything between the gates flows without stopping. ## Agent / command map | Phase | Primary | Fallback / escalation | |-------|---------|----------------------| | Intake / understand | `code-explorer` | trace existing paths before a tweak, fix, or refactor | | Plan | `planner` | `architect`, `code-architect` for structural calls | | Implement | `tdd-guide` (or `tdd-workflow` skill) | `build-error-resolver` / `/build-fix` on build breaks | | Review | `code-reviewer` / `/code-review` | language reviewer (`python-reviewer`, `typescript-reviewer`, …) | | Security | `security-reviewer` | — | | MVP inner loop | `/gan-build "<brief>" --skip-planner` | drives `gan-generator` → `gan-evaluator`; tune `--max-iterations` / `--pass-threshold` | Match the language reviewer to the repo (see the repo's own `CLAUDE.md`). ## Security-review trigger Pull in `security-reviewer` when the diff touches any of: authentication or authorization, user-input handling, database queries, file-system paths, external API calls, cryptography, or secrets / credentials. (Per `rules/common/security.md`.) ## Handoff artifacts The pipeline carries no hidden state — the planning docs *are* the handoff: - `task_list` (from Plan) drives the Implement loop. - Larger work may also emit PRD / architecture / system_design under the repo's `docs/` per `rules/common/development-workflow.md`. - Review findings (CRITICAL / HIGH) must be resolved before Gate 2. ## Verification - size tier was stated and matched the work [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: orch-pipeline, research-plan-tdd-review-commit, orch-add-feature, orch-fix-defect, orch-change-feature, orch-refine-code।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team, agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `orch-pipeline`
- `research-plan-tdd-review-commit`
- `orch-add-feature`
- `orch-fix-defect`
- `orch-change-feature`
- `orch-refine-code`
- `orch-build-mvp`
- `shared`
- `orchestration`
- `engine`
- `behind`
- `orch`
- `family`
- `gated`

### Invocation

```bash
nexus ask "<task>" --role orch-pipeline
nexus prompt --role orch-pipeline
nexus team role orch-pipeline
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `orch-pipeline` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `research-plan-tdd-review-commit` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `orch-add-feature` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `orch-fix-defect` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `orch-change-feature` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `orch-refine-code` | must be verified before promotion to production | test report and reviewer sign-off |
| `orch-build-mvp` | shapes design decisions in skills | documented decision record |
| `shared` | must be verified before promotion to production | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected orch-pipeline, research-plan-tdd-review-commit, orch-add-feature surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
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

Escalate when an assumption fails verification twice.
Primary teams: platform-infrastructure-team, agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role orch-pipeline` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as orch-pipeline. Review the current state of orch-pipeline and list the top three risks ordered by task success.

Act as orch-pipeline. Produce a reversible plan to improve research-plan-tdd-review-commit with explicit verification commands and a rollback path.

Act as orch-pipeline. Explain to a newcomer in Bangla and English why orch-add-feature matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising orch-pipeline without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "orch-pipeline"
nexus vault bundle "orch-pipeline"
nexus routelearn record --task "..." --predicted general --actual orch-pipeline
nexus timeline add --role orch-pipeline --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `orch-pipeline` | core concept to verify | `orch-pipeline` |
| `research-plan-tdd-review-commit` | core concept to verify | `orch-pipeline` |
| `orch-add-feature` | design constraint | `orch-pipeline` |
| `orch-fix-defect` | core concept to verify | `orch-pipeline` |
| `orch-change-feature` | core concept to verify | `orch-pipeline` |
| `orch-refine-code` | review criterion | `orch-pipeline` |
| `orch-build-mvp` | design constraint | `orch-pipeline` |
| `shared` | measurement surface | `orch-pipeline` |

### Search this handbook with the local vault

```bash
nexus vault search "orch-pipeline" --prefix playbooks/roles
nexus vault bundle "orch-pipeline orch-pipeline"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
