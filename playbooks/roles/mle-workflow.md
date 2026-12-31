# mle-workflow

> Role ID: `mle-workflow` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Production machine-learning engineering workflow for data contracts, reproducible training, model evaluation, deployment, monitoring, and rollback. Use when building, reviewing, or hardening ML systems beyond one-off notebooks. # Machine Learning Engineering Workflow Use this skill to turn model work into a production ML system with clear data contracts, repeatable training, measurable quality gates, deployable artifacts, and operational monitoring. ## When to Activate - Planning or reviewing a production ML feature, model refresh, ranking system, recommender, classifier, embedding workflow, or forecasting pipeline - Converting notebook code into a reusable training, evaluation, batch inference, or online inference pipeline - Designing model promotion criteria, offline/online evals, experiment tracking, or rollback paths - Debugging failures caused by data drift, label leakage, stale features, artifact mismatch, or inconsistent training and serving logic - Adding model monitoring, canary rollout, shadow traffic, or post-deploy quality checks ## Scope Calibration Use only the lanes that fit the system in front of you. This skill is useful for ranking, search, recommendations, classifiers, forecasting, embeddings, LLM workflows, anomaly detection, and batch analytics, but it should not force one architecture onto all of them. - Do not assume every model has supervised labels, online serving, a feature store, PyTorch, GPUs, human review, A/B tests, or real-time feedback. - Do not add heavyweight MLOps machinery when a data contract, baseline, eval script, and rollback note would make the change reviewable. - Do make assumptions explicit when the project lacks labels, delayed outcomes, slice definitions, production traffic, or monitoring ownership. - Treat examples as interchangeable scaffolds. Replace metrics, serving mode, data stores, and rollout mechanics with the project-native equivalents. ## Related Skills - `python-patterns` and `python-testing` for Python implementation and pytest coverage - `pytorch-patterns` for deep learning models, data loaders, device handling, and training loops - `eval-harness` and `ai-regression-testing` for promotion gates and agent-assisted regression checks - `database-migrations`, `postgres-patterns`, and `clickhouse-io` for data storage and analytics surfaces - `deployment-patterns`, `docker-patterns`, and `security-review` for serving, secrets, containers, and production hardening ## Reuse the SWE Surface Do not treat MLE as separate from software engineering. Most ECC SWE workflows apply directly to ML systems, often with stricter failure modes: The recommended `minimal --with capability:machine-learning` install keeps the core agent surface available alongside this skill. For skill-only or agent-limited harnesses, pair `skill:mle-workflow` with `agent:mle-reviewer` where the target supports agents. | SWE surface | MLE use | |-------------|---------| | `product-capability` / `architecture-decision-records` | Turn model work into explicit product contracts and record irreversible data, model, and rollout choices | | `repo-scan` / `codebase-onboarding` / `code-tour` | Find existing training, feature, serving, eval, and monitoring paths before introducing a parallel ML stack | | `plan` / `feature-dev` | Scope model changes as product capabilities with data, eval, serving, and rollback phases | | `tdd-workflow` / `python-testing` | Test feature transforms, split logic, metric calculations, artifact loading, and inference schemas before implementation | | `code-reviewer` / `mle-reviewer` | Review code quality plus ML-specific leakage, reproducibility, promotion, and monitoring risks | | `build-fix` / `pr-test-analyzer` | Diagnose broken CI, flaky evals, missing fixtures, and environment-specific model or dependency failures | | `quality-gate` / `test-coverage` | Require automated evidence for transforms, metrics, inference contracts, promotion gates, and rollback behavior | | `eval-harness` / `verification-loop` | Turn offline metrics, slice checks, latency budgets, and rollback drills into repeatable gates | | `ai-regression-testing` | Preserve every production bug as a regression: missing feature, stale label, bad artifact, schema drift, or serving mismatch | | `api-design` / `backend-patterns` | Design prediction APIs, batch jobs, idempotent retraining endpoints, and response envelopes | | `database-migrations` / `postgres-patterns` / `clickhouse-io` | Version labels, feature snapshots, prediction logs, experiment metrics, and drift analytics | | `deployment-patterns` / `docker-patterns` | Package reproducible training and serving images with health checks, resource limits, and rollback | | `canary-watch` / `dashboard-builder` | Make rollout health visible with model-version, slice, drift, latency, cost, and delayed-label dashboards | | `security-review` / `security-scan` | Check model artifacts, notebooks, prompts, datasets, and logs for secrets, PII, unsafe deserialization, and supply-chain risk | | `e2e-testing` / `browser-qa` / `accessibility` | Test critical product flows that consume predictions, including explainability and fallback UI states | | `benchmark` / `performance-optimizer` | Measure throughput, p95 latency, memory, GPU utilization, and cost per prediction or retrain | | `cost-aware-llm-pipeline` / `token-budget-advisor` | Route LLM/embedding workloads by quality, latency, and budget instead of defaulting to the largest model | | `documentation-lookup` / `search-first` | Verify current library behavior for model serving, feature stores, vector DBs, and eval tooling before coding | | `git-workflow` / `github-ops` / `opensource-pipeline` | Package MLE changes for review with crisp scope, generated artifacts excluded, and reproducible test evidence | | `strategic-compact` / `dmux-workflows` | Split long ML work into parallel tracks: data contract, eval harness, serving path, monitoring, and docs | ## Ten MLE Task Simulations [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: mle-workflow, machine-learning, one-off, production, engineering, workflow।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `mle-workflow`
- `machine-learning`
- `one-off`
- `production`
- `engineering`
- `workflow`
- `data`
- `contracts`
- `reproducible`
- `training`
- `model`
- `evaluation`
- `deployment`
- `monitoring`

### Invocation

```bash
nexus ask "<task>" --role mle-workflow
nexus prompt --role mle-workflow
nexus team role mle-workflow
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `mle-workflow` | must be verified before promotion to production | documented decision record |
| `machine-learning` | a common source of silent regressions when changed | configuration diff and validation output |
| `one-off` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `production` | must be verified before promotion to production | audit log or reproducible transcript |
| `engineering` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `workflow` | a common source of silent regressions when changed | documented decision record |
| `data` | must be verified before promotion to production | test report and reviewer sign-off |
| `contracts` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected mle-workflow, machine-learning, one-off surface and its owners.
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

Escalate when an irreversible action is requested without approval.
Primary teams: ai-ml-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role mle-workflow` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as mle-workflow. Review the current state of mle-workflow and list the top three risks ordered by task success.

Act as mle-workflow. Produce a reversible plan to improve machine-learning with explicit verification commands and a rollback path.

Act as mle-workflow. Explain to a newcomer in Bangla and English why one-off matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising mle-workflow without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "mle-workflow"
nexus vault bundle "mle-workflow"
nexus routelearn record --task "..." --predicted general --actual mle-workflow
nexus timeline add --role mle-workflow --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `mle-workflow` | review criterion | `mle-workflow` |
| `machine-learning` | measurement surface | `mle-workflow` |
| `one-off` | design constraint | `mle-workflow` |
| `production` | measurement surface | `mle-workflow` |
| `engineering` | measurement surface | `mle-workflow` |
| `workflow` | operational boundary | `mle-workflow` |
| `data` | operational boundary | `mle-workflow` |
| `contracts` | review criterion | `mle-workflow` |

### Search this handbook with the local vault

```bash
nexus vault search "mle-workflow" --prefix playbooks/roles
nexus vault bundle "mle-workflow mle-workflow"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
