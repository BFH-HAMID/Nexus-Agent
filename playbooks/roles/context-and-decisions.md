# context-and-decisions

> Role ID: `context-and-decisions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Govern stable domain context with a narrowly scoped CONTEXT.md when needed, and route hard-to-reverse decisions to ECC's existing architecture-decision-records skill. Use when domain terms require repeated explanation, one term has multiple meanings, unclear language causes module-boundary mistakes, or domain semantics must remain separate from architecture decisions. # Domain Context and Decision Handoff Govern “what these business terms mean” separately from “why this option was chosen.” Do not create an empty shell when no stable content exists. ## Domain Context Artifact: Domain Language Only When terms require repeated explanation, one term has multiple meanings, or unclear language causes module-boundary errors, first reuse the repository's existing glossary/domain-model document or the `context` role in `.governance/docs-map.json`. Only when no equivalent exists should you lazily create the default `CONTEXT.md` from `templates/context.example.md`. Record only: - domain terms and precise definitions; - relationships among core concepts; - confirmed ambiguities and the chosen interpretation; - ambiguities still awaiting confirmation from a domain owner. Do not include implementation details, current state, task schedules, full requirements, decision rationale, or history. Keep those in code/MAP, STATUS/Issue Tracker, Spec, ADR, and LOG respectively. Terms must be traceable to code, contracts, or business evidence. Mark unconfirmed items as `needs confirmation`; do not guess. ## ADR Handoff: Reuse the Existing Capability This skill does not define a second ADR directory, numbering scheme, lifecycle, or template. When a decision is hard to reverse, would confuse a future reader without context, and involves a real tradeoff: 1. Read and execute `architecture-decision-records`, preserving the repository's existing ADR location and format. 2. If no convention exists, let that skill choose the minimum viable location; do not create a separate system here. 3. Link to the ADR from `CONTEXT.md`, the project map, or the relevant Spec/Issue instead of copying the decision body. 4. When a decision is accepted, superseded, or deprecated, append an event to project history according to the living-document rules. Routine implementation details, easily reversible changes, and short-lived experiments do not need ADRs. ## When to Activate - Domain terms are repeatedly re-explained or ambiguous language causes implementation drift. - The project needs a stable domain-language entry point but has no equivalent document. - Context work uncovers a durable decision that should be handed to `architecture-decision-records`. ## When to Use Use this skill when stable domain language needs one evidence-backed home, or when context work reveals a hard-to-reverse decision that belongs in the repository's existing ADR system. ## How It Works 1. Reuse the mapped context or glossary artifact when one exists; create `CONTEXT.md` only when no equivalent source of truth is available. 2. Record precise domain definitions, relationships, confirmed interpretations, and explicitly unconfirmed ambiguities without mixing in implementation or task state. 3. Route durable tradeoffs to `architecture-decision-records` and link the resulting ADR instead of copying its rationale into context documents. 4. Keep schedules, blockers, and execution status in the existing issue tracker. ## Examples - Define an overloaded business term once and link it to the code or contract that proves its meaning. - Mark a domain interpretation as `needs confirmation` until a domain owner resolves it. - Hand off a durable storage or boundary decision to the existing ADR workflow and link it from the context artifact. ## Anti-Patterns - Copying current tasks, schedules, full requirements, or implementation details into `CONTEXT.md`. - Creating empty context files or a second ADR system for completeness. - Treating unconfirmed domain interpretations as facts, or copying ADR bodies into maps and logs. ## Related Skills - `architecture-decision-records`: the sole ADR methodology for hard-to-reverse decisions. - `living-docs-governance`: lifecycle maintenance for the project map, status, and history. - `docs-governance`: cross-capability routing and closeout order. ## Scheduling and Task Boundary Keep tasks, status, blockers, and schedules in the project's existing tracker, such as GitHub Issues or Linear, as the single source of truth. Use local `.scratch/` only when no external tracker exists and the project explicitly adopts it. Do not put schedules in `CONTEXT.md`, ADRs, PROJECT_STATUS, or the history index database.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: context-and-decisions, context.md, hard-to-reverse, architecture-decision-records, module-boundary, govern।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `context-and-decisions`
- `context.md`
- `hard-to-reverse`
- `architecture-decision-records`
- `module-boundary`
- `govern`
- `stable`
- `domain`
- `context`
- `narrowly`
- `scoped`
- `needed`
- `route`
- `decisions`

### Invocation

```bash
nexus ask "<task>" --role context-and-decisions
nexus prompt --role context-and-decisions
nexus team role context-and-decisions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `context-and-decisions` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `context.md` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `hard-to-reverse` | must be verified before promotion to production | configuration diff and validation output |
| `architecture-decision-records` | directly affects reliability and user-visible behaviour | documented decision record |
| `module-boundary` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `govern` | directly affects reliability and user-visible behaviour | documented decision record |
| `stable` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `domain` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected context-and-decisions, context.md, hard-to-reverse surface and its owners.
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role context-and-decisions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as context-and-decisions. Review the current state of context-and-decisions and list the top three risks ordered by task success.

Act as context-and-decisions. Produce a reversible plan to improve context.md with explicit verification commands and a rollback path.

Act as context-and-decisions. Explain to a newcomer in Bangla and English why hard-to-reverse matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising context-and-decisions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "context-and-decisions"
nexus vault bundle "context-and-decisions"
nexus routelearn record --task "..." --predicted general --actual context-and-decisions
nexus timeline add --role context-and-decisions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `context-and-decisions` | core concept to verify | `context-and-decisions` |
| `context.md` | operational boundary | `context-and-decisions` |
| `hard-to-reverse` | measurement surface | `context-and-decisions` |
| `architecture-decision-records` | design constraint | `context-and-decisions` |
| `module-boundary` | measurement surface | `context-and-decisions` |
| `govern` | operational boundary | `context-and-decisions` |
| `stable` | core concept to verify | `context-and-decisions` |
| `domain` | operational boundary | `context-and-decisions` |

### Search this handbook with the local vault

```bash
nexus vault search "context-and-decisions" --prefix playbooks/roles
nexus vault bundle "context-and-decisions context-and-decisions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
