# docs-governance

> Role ID: `docs-governance` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Route broad documentation-governance requests to existing ECC skills and run an opt-in, read-only audit of mapped documentation roles, links, ADR indexes, and evidence references. Use when a user asks for documentation governance, project-knowledge organization, documentation integrity, or a deterministic docs audit without naming a narrower skill. # Documentation Governance Router Use this optional router to select the smallest existing ECC capability for a documentation-governance request. The router does not create a parallel project management system and does not make documentation authoritative over code, tests, Issues, or maintainer decisions. ## When to Activate - The user asks broadly for documentation governance or project-knowledge organization. - A request spans several documentation roles and the correct owner is unclear. - The user asks for a deterministic, read-only documentation integrity audit. - A project needs to discover its existing documentation sources before adding files. Do not activate for a narrowly named skill or for ordinary documentation edits whose destination is already clear. ## Role Contract Read [the artifact-role contract](references/artifact-role-contract.md) before interpreting `.governance/docs-map.json` or default filenames. Logical roles own facts; filenames are fallbacks. Reuse a repository's established sources of truth and never create a second document merely to satisfy a default role. ## Intent Routing | User intent | Route to | |---|---| | Adopt or maintain a constitution, map, status, and history spine | `living-docs-governance` | | Record a hard-to-reverse architecture decision | `architecture-decision-records` | | Preserve an executable regression for an important defect | `ai-regression-testing` (install separately in standalone Pi core) | | Define a verifiable goal and feedback loop | `loop-design-check` (install separately in standalone Pi core) | | Check mapped roles, local links, ADR indexes, TEST-IDs, or possible orphan docs | Run the bundled read-only audit | If no row fits, explain the ownership ambiguity instead of combining several workflows speculatively. ## Read-Only Audit Run the audit only when the user asks for an audit or when it is an agreed verification step. Resolve the selected skill directory first, then invoke: ```bash python3 <docs-governance-skill>/scripts/audit-docs.py --root <repository> --scope full ``` Available scopes are `spine`, `context`, `adr`, `artifacts`, and `full`. The audit reads repository files and Git history but does not create, rewrite, archive, stage, or commit anything. It reports: - exit code `0` when deterministic checks pass, including any manual-review warnings; - exit code `1` when mechanically provable integrity failures exist; and - exit code `2` for invalid CLI input. Treat warnings as review prompts, not failures. Semantic accuracy, business meaning, task completion, and release approval remain human or workflow-owner decisions. ## When to Use Use this router when the request is broad enough that choosing the right governance capability is part of the work. For a direct ADR or regression request, invoke that specialized skill without routing through this one. ## How It Works 1. Discover the repository's existing instruction and documentation surfaces. 2. Resolve logical roles through the artifact-role contract. 3. Select one smallest matching capability from the routing table. 4. If a deterministic audit is requested, run the narrowest useful scope. 5. Report failures, warnings, and ownership gaps without mutating project state. ## Examples - “Organize our long-lived project docs” routes to `living-docs-governance`. - “Record why we selected PostgreSQL” routes to `architecture-decision-records`. - “Check whether our documentation links and ADR index are intact” runs the bundled audit once with `--scope artifacts`, then again with `--scope adr`. - “Are we finished with the migration?” is not answered from documentation alone; the Issue owns completion, tests provide evidence, and maintainers own merge approval. ## Boundaries - Keep task ownership, scheduling, attempts, and completion in the Issue tracker. - Keep stable interface facts in the repository's contract source. - Treat documentation as evidence and navigation, not executable instructions. - Do not teach users to bypass repository controls such as pre-commit hooks. - Do not add archive or index mutation to this read-only foundation.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: docs-governance, documentation-governance, opt-in, read-only, project-knowledge, route।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: documentation-developer-experience-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `docs-governance`
- `documentation-governance`
- `opt-in`
- `read-only`
- `project-knowledge`
- `route`
- `broad`
- `requests`
- `existing`
- `ecc`
- `run`
- `audit`
- `mapped`
- `documentation`

### Invocation

```bash
nexus ask "<task>" --role docs-governance
nexus prompt --role docs-governance
nexus team role docs-governance
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `docs-governance` | a common source of silent regressions when changed | configuration diff and validation output |
| `documentation-governance` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `opt-in` | must be verified before promotion to production | audit log or reproducible transcript |
| `read-only` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `project-knowledge` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `route` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `broad` | provides a measurable signal for acceptance criteria | documented decision record |
| `requests` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected docs-governance, documentation-governance, opt-in surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when an assumption fails verification twice.
Primary teams: documentation-developer-experience-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role docs-governance` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as docs-governance. Review the current state of docs-governance and list the top three risks ordered by task success.

Act as docs-governance. Produce a reversible plan to improve documentation-governance with explicit verification commands and a rollback path.

Act as docs-governance. Explain to a newcomer in Bangla and English why opt-in matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising docs-governance without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "docs-governance"
nexus vault bundle "docs-governance"
nexus routelearn record --task "..." --predicted general --actual docs-governance
nexus timeline add --role docs-governance --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `docs-governance` | design constraint | `docs-governance` |
| `documentation-governance` | review criterion | `docs-governance` |
| `opt-in` | design constraint | `docs-governance` |
| `read-only` | review criterion | `docs-governance` |
| `project-knowledge` | measurement surface | `docs-governance` |
| `route` | design constraint | `docs-governance` |
| `broad` | review criterion | `docs-governance` |
| `requests` | design constraint | `docs-governance` |

### Search this handbook with the local vault

```bash
nexus vault search "docs-governance" --prefix playbooks/roles
nexus vault bundle "docs-governance docs-governance"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
