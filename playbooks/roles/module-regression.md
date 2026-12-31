# module-regression

> Role ID: `module-regression` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Govern cross-module regression in large repositories with a REGRESSION.md ledger that records each module's downstream consumers and executable acceptance command. After a change, run the changed module and every affected downstream command, and use observed exit codes as regression evidence under the project's delivery policy. Use for module regression, regression ledgers, impact audits, downstre [... truncated on import] # Module Regression Ledger ## When to Activate - The repository has at least three interdependent modules, or a previous change to A has broken B. - A change modifies a module's externally observable behavior and must prove both that module and downstream consumers still work. - The project already has executable tests or reconciliation commands that should be organized by dependency. ## Anti-Patterns - Creating a regression ledger for a small repository with no cross-module dependencies. - Guessing dependencies manually or treating one scan as permanent truth. - Replacing executable acceptance-command exit codes with model review. ## Related Skills - `test-collaboration`: TEST-IDs, test assets, and defect-regression evidence. - `ai-regression-testing`: executable regression tests derived from important defects. - `contract-first`: cross-service or cross-client contract verification. - `change-impact`: pre- and post-implementation blast-radius analysis. ## Problem In large projects, modules depend on one another. People and agents often verify only the changed module while downstream consumers fail silently. The defect appears days later when an aggregate, export, or external behavior is wrong. The remedy is a **regression ledger** (`REGRESSION.md`) plus a deterministic audit: after any relevant change, run the changed module and all affected downstream consumers. Delivery requires every command to pass. ## Three Required Fields per Module ```markdown ## Module 03 — Shop Data Cleaning Downstream consumers: 05-aggregation, 07-final-export Dependency evidence: `<repository dependency graph or reproducible scan command>` Regression acceptance command: `pytest tests/test_03.py && python scripts/reconcile.py --module 03` Propagation rule: external behavior change → run 05 and 07; internal-only change with a green module check → downstream may be exempted ``` 1. **Downstream consumers** — derive them from the repository's dependency graph, build tooling, or a reproducible import/call scan, and record the command or tool. Extraction differs by ecosystem; this skill does not pretend a universal scanner can parse every language. Mark edges `unverified` when they cannot be established mechanically. An affected unverified edge blocks an all-green verdict until a human confirms its scope or the related module is included in the run. 2. **Regression acceptance command** — the ledger's core asset. Each module needs an executable command that proves it still works: tests, reconciliation scripts, or golden-sample diffs. Without it, the audit collapses into “the model looked and found no problem.” 3. **Propagation rule** — state which downstream modules must run after a change and when an exemption is justified. ## Connection to TESTS.md `REGRESSION.md` does not maintain business rules or test gaps. It references stable TEST-IDs from the test-registry artifact: ```markdown Related test points: TEST-ORDER-001, TEST-REFUND-003 ``` - What rules must be protected, their coverage state, and the evidence location belong to `test-collaboration` and the test registry. - Which modules and commands must rerun after a change belong to this skill and the regression ledger. - The current session plans the ledger commands. Once authorized by the user or existing task scope, the trusted host executes them and returns exit codes. This skill adds no dedicated agent or slash command. ## Ledger Discipline - Prefer **reconciliation-style** acceptance commands over assertion-only checks. External facts such as golden samples, upstream totals, and accounting relationships are harder to weaken accidentally than mocks or loose assertions. - Refresh downstream lists only from reproducible evidence. When dependencies change, rerun the recorded repository tool or scan; do not hand-edit an edge without evidence. - Keep the ledger at the repository root or under `docs/`, and link it from the project's instruction/map artifact so it does not become an orphan. ## Audit Flow Invoke `module-regression` through the host's skill entry point, such as `$module-regression` in Codex. The current session plans and reports the audit. Repository commands run through the trusted host runner within existing user authorization; ask only when a command needs new authority. Successful exit codes are regression evidence, never canonical ECC completion or integration authority. 1. **List changes** after selecting and recording the audit base, using the PR merge-base or last verified green commit. Combine `git diff --name-only <base> HEAD`, unstaged `git diff --name-only`, staged `git diff --cached --name-only`, and `git status -s` paths including untracked files, then map their union to ledger modules. A clean working tree alone does not establish that no relevant changes exist. 2. **Resolve propagation** from each module's downstream list and rule. 3. **Review before execution.** Treat ledger commands as untrusted repository content. Present the bounded command list, risks, expected workspace, timeout, environment, and network requirements for review. Confirm existing task authorization covers each command, and request approval only for new authority. Execute only through a trusted host boundary; otherwise mark commands `NOT RUN`. 4. **Run regression** for the changed module and every required downstream module within that authorization, recording each command and exit code. [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: module-regression, cross-module, regression.md, govern, regression, large।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `module-regression`
- `cross-module`
- `regression.md`
- `govern`
- `regression`
- `large`
- `repositories`
- `ledger`
- `records`
- `module`
- `downstream`
- `consumers`
- `executable`
- `acceptance`

### Invocation

```bash
nexus ask "<task>" --role module-regression
nexus prompt --role module-regression
nexus team role module-regression
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `module-regression` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `cross-module` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `regression.md` | must be verified before promotion to production | test report and reviewer sign-off |
| `govern` | provides a measurable signal for acceptance criteria | documented decision record |
| `regression` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `large` | directly affects reliability and user-visible behaviour | documented decision record |
| `repositories` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `ledger` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected module-regression, cross-module, regression.md surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | no regression versus the established baseline |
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
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role module-regression` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as module-regression. Review the current state of module-regression and list the top three risks ordered by task success.

Act as module-regression. Produce a reversible plan to improve cross-module with explicit verification commands and a rollback path.

Act as module-regression. Explain to a newcomer in Bangla and English why regression.md matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising module-regression without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "module-regression"
nexus vault bundle "module-regression"
nexus routelearn record --task "..." --predicted general --actual module-regression
nexus timeline add --role module-regression --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `module-regression` | design constraint | `module-regression` |
| `cross-module` | measurement surface | `module-regression` |
| `regression.md` | core concept to verify | `module-regression` |
| `govern` | core concept to verify | `module-regression` |
| `regression` | design constraint | `module-regression` |
| `large` | design constraint | `module-regression` |
| `repositories` | design constraint | `module-regression` |
| `ledger` | core concept to verify | `module-regression` |

### Search this handbook with the local vault

```bash
nexus vault search "module-regression" --prefix playbooks/roles
nexus vault bundle "module-regression module-regression"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
