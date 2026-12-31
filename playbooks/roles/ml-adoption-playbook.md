# ml-adoption-playbook

> Role ID: `ml-adoption-playbook` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

End-to-end methodology for AI agents and software engineers to add machine learning algorithms to existing non-ML codebases. Covers problem framing, data readiness, architectural decoupling, and baseline model integration. Use when adding a machine learning capability to a codebase that has none, from problem framing through a baseline model. # ML Adoption Playbook This skill provides an adaptive methodology for implementing machine learning models into existing software engineering projects. It bridges the gap between traditional SWE and MLOps by structuring how ML should be researched, decoupled, trained, and integrated. ## When to Activate - A user asks to "add ML" or "add an algorithm" to their existing codebase. - Planning the integration of a new model (e.g., recommendation, classification, forecasting) into a non-ML application. - Structuring a workflow for an agent to build, train, and deploy an ML component adaptively. ## Phase 1: Problem Framing & Feasibility Before writing model code, establish the "why" and "how". - **Heuristic Check:** Ask the user if a simple heuristic (e.g., regex, rule-based sorting) could solve the problem faster. If yes, start there. - **Metric Definition:** Define what business metric the ML model is trying to improve (e.g., click-through rate, reduced latency). - **Mistake Budget:** Define what a "bad" prediction looks like and how the system should handle it. ## Phase 2: Data Readiness ML is useless without clean, accessible data. - **Audit Data Sources:** Identify where the training data lives. Is it a live database, a static CSV, or an API? - **Data Contract:** Establish a schema for the input data. What features are required? What happens if a feature is missing? - **Leakage Prevention:** Ensure the user's proposed data split does not accidentally leak future information into the training set (e.g., chronological splitting for time-series data). ## Phase 3: Architectural Integration & Decoupling Do not tightly couple model inference to core business logic. - **API Boundary:** Suggest placing the model behind an API endpoint (e.g., using `fastapi-patterns` or `django-patterns`) or a dedicated service class. - **Fallback Mechanisms:** Design a default state. If the model takes too long to respond or throws an error, the system must gracefully fall back to a hardcoded rule. - **Feature Flags:** Wrap the new ML inference call in a feature flag so it can be rolled out (or rolled back) safely. ## Phase 4: Model Implementation & Training Structure the code for reproducibility and iteration. - **Start Simple:** Build a baseline model first (e.g., a simple scikit-learn Logistic Regression or a barebones PyTorch linear layer). - **Reproducibility:** Apply `pytorch-patterns` or similar best practices: fix random seeds, make code device-agnostic, and explicitly document tensor/array shapes. - **Automated Evidence:** Require tests for the data transforms and inference schema. Do not accept a model without an evaluation script comparing it against the baseline. ## Phase 5: Handoff to MLOps Once the baseline model is integrated, shift focus to continuous operations. - **Refer to `mle-workflow`:** Guide the user toward setting up experiment tracking, model registries, and drift detection. - **CI/CD:** Add the model evaluation step to the existing CI pipeline to ensure future commits do not degrade model performance. ## Iterative Agent Workflow When assisting a user via this playbook, agents should: 1. **Ask clarifying questions** to complete Phase 1 before proposing architectures. 2. **Draft a data contract** in Phase 2 for user approval. 3. **Write the decoupling interface** (API/Service) in Phase 3 *before* writing the training loop. 4. **Deliver a reproducible script** in Phase 4 that trains the model and saves the artifact.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: ml-adoption-playbook, end-to-end, non-ml, methodology, software, engineers।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ml-adoption-playbook`
- `end-to-end`
- `non-ml`
- `methodology`
- `software`
- `engineers`
- `add`
- `machine`
- `learning`
- `algorithms`
- `existing`
- `codebases`
- `covers`
- `problem`

### Invocation

```bash
nexus ask "<task>" --role ml-adoption-playbook
nexus prompt --role ml-adoption-playbook
nexus team role ml-adoption-playbook
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ml-adoption-playbook` | provides a measurable signal for acceptance criteria | documented decision record |
| `end-to-end` | provides a measurable signal for acceptance criteria | documented decision record |
| `non-ml` | shapes design decisions in skills | configuration diff and validation output |
| `methodology` | a common source of silent regressions when changed | documented decision record |
| `software` | shapes design decisions in skills | documented decision record |
| `engineers` | a common source of silent regressions when changed | configuration diff and validation output |
| `add` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `machine` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ml-adoption-playbook, end-to-end, non-ml surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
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
Primary teams: ai-ml-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ml-adoption-playbook` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ml-adoption-playbook. Review the current state of ml-adoption-playbook and list the top three risks ordered by task success.

Act as ml-adoption-playbook. Produce a reversible plan to improve end-to-end with explicit verification commands and a rollback path.

Act as ml-adoption-playbook. Explain to a newcomer in Bangla and English why non-ml matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ml-adoption-playbook without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ml-adoption-playbook"
nexus vault bundle "ml-adoption-playbook"
nexus routelearn record --task "..." --predicted general --actual ml-adoption-playbook
nexus timeline add --role ml-adoption-playbook --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ml-adoption-playbook` | review criterion | `ml-adoption-playbook` |
| `end-to-end` | design constraint | `ml-adoption-playbook` |
| `non-ml` | core concept to verify | `ml-adoption-playbook` |
| `methodology` | operational boundary | `ml-adoption-playbook` |
| `software` | operational boundary | `ml-adoption-playbook` |
| `engineers` | review criterion | `ml-adoption-playbook` |
| `add` | core concept to verify | `ml-adoption-playbook` |
| `machine` | core concept to verify | `ml-adoption-playbook` |

### Search this handbook with the local vault

```bash
nexus vault search "ml-adoption-playbook" --prefix playbooks/roles
nexus vault bundle "ml-adoption-playbook ml-adoption-playbook"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
