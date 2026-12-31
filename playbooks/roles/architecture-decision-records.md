# architecture-decision-records

> Role ID: `architecture-decision-records` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Capture architectural decisions as numbered ADR markdown files in docs/adr/ with context, alternatives considered, consequences, and an index README. Use when the user says 'record this decision' or 'ADR this', chooses between frameworks or databases, discusses trade-offs, or asks why the codebase is shaped this way. # Architecture Decision Records Capture architectural decisions as they happen during coding sessions. Instead of decisions living only in Slack threads, PR comments, or someone's memory, this skill produces structured ADR documents that live alongside the code. ## When to Activate - User explicitly says "let's record this decision" or "ADR this" - User chooses between significant alternatives (framework, library, pattern, database, API design) - User says "we decided to..." or "the reason we're doing X instead of Y is..." - User asks "why did we choose X?" (read existing ADRs) - During planning phases when architectural trade-offs are discussed ## ADR Format Use the lightweight ADR format proposed by Michael Nygard, adapted for AI-assisted development: ```markdown # ADR-NNNN: [Decision Title] **Date**: YYYY-MM-DD **Status**: proposed | accepted | deprecated | superseded by ADR-NNNN **Deciders**: [who was involved] ## Context What is the issue that we're seeing that is motivating this decision or change? [2-5 sentences describing the situation, constraints, and forces at play] ## Decision What is the change that we're proposing and/or doing? [1-3 sentences stating the decision clearly] ## Alternatives Considered ### Alternative 1: [Name] - **Pros**: [benefits] - **Cons**: [drawbacks] - **Why not**: [specific reason this was rejected] ### Alternative 2: [Name] - **Pros**: [benefits] - **Cons**: [drawbacks] - **Why not**: [specific reason this was rejected] ## Consequences What becomes easier or more difficult to do because of this change? ### Positive - [benefit 1] - [benefit 2] ### Negative - [trade-off 1] - [trade-off 2] ### Risks - [risk and mitigation] ``` ## Workflow ### Capturing a New ADR When a decision moment is detected: 1. **Initialize (first time only)** — if `docs/adr/` does not exist, ask the user for confirmation before creating the directory, a `README.md` seeded with the index table header (see ADR Index Format below), and a blank `template.md` for manual use. Do not create files without explicit consent. 2. **Identify the decision** — extract the core architectural choice being made 3. **Gather context** — what problem prompted this? What constraints exist? 4. **Document alternatives** — what other options were considered? Why were they rejected? 5. **State consequences** — what are the trade-offs? What becomes easier/harder? 6. **Assign a number** — scan existing ADRs in `docs/adr/` and increment 7. **Confirm and write** — present the draft ADR to the user for review. Only write to `docs/adr/NNNN-decision-title.md` after explicit approval. If the user declines, discard the draft without writing any files. 8. **Update the index** — append to `docs/adr/README.md` ### Reading Existing ADRs When a user asks "why did we choose X?": 1. Check if `docs/adr/` exists — if not, respond: "No ADRs found in this project. Would you like to start recording architectural decisions?" 2. If it exists, scan `docs/adr/README.md` index for relevant entries 3. Read matching ADR files and present the Context and Decision sections 4. If no match is found, respond: "No ADR found for that decision. Would you like to record one now?" ### ADR Directory Structure ``` docs/ └── adr/ ├── README.md ← index of all ADRs ├── 0001-use-nextjs.md ├── 0002-postgres-over-mongo.md ├── 0003-rest-over-graphql.md └── template.md ← blank template for manual use ``` ### ADR Index Format ```markdown # Architecture Decision Records | ADR | Title | Status | Date | |-----|-------|--------|------| | [0001](0001-use-nextjs.md) | Use Next.js as frontend framework | accepted | 2026-01-15 | | [0002](0002-postgres-over-mongo.md) | PostgreSQL over MongoDB for primary datastore | accepted | 2026-01-20 | | [0003](0003-rest-over-graphql.md) | REST API over GraphQL | accepted | 2026-02-01 | ``` ## Decision Detection Signals Watch for these patterns in conversation that indicate an architectural decision: **Explicit signals** - "Let's go with X" - "We should use X instead of Y" - "The trade-off is worth it because..." - "Record this as an ADR" **Implicit signals** (suggest recording an ADR — do not auto-create without user confirmation) - Comparing two frameworks or libraries and reaching a conclusion - Making a database schema design choice with stated rationale - Choosing between architectural patterns (monolith vs microservices, REST vs GraphQL) - Deciding on authentication/authorization strategy - Selecting deployment infrastructure after evaluating alternatives ## What Makes a Good ADR ### Do - **Be specific** — "Use Prisma ORM" not "use an ORM" - **Record the why** — the rationale matters more than the what - **Include rejected alternatives** — future developers need to know what was considered - **State consequences honestly** — every decision has trade-offs - **Keep it short** — an ADR should be readable in 2 minutes - **Use present tense** — "We use X" not "We will use X" ### Don't - Record trivial decisions — variable naming or formatting choices don't need ADRs - Write essays — if the context section exceeds 10 lines, it's too long - Omit alternatives — "we just picked it" is not a valid rationale - Backfill without marking it — if recording a past decision, note the original date - Let ADRs go stale — superseded decisions should reference their replacement ## ADR Lifecycle ``` proposed → accepted → [deprecated | superseded by ADR-NNNN] ``` - **proposed**: decision is under discussion, not yet committed - **accepted**: decision is in effect and being followed [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: architecture-decision-records, trade-offs, capture, architectural, decisions, numbered।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `architecture-decision-records`
- `trade-offs`
- `capture`
- `architectural`
- `decisions`
- `numbered`
- `adr`
- `markdown`
- `files`
- `docs`
- `context`
- `alternatives`
- `considered`
- `consequences`

### Invocation

```bash
nexus ask "<task>" --role architecture-decision-records
nexus prompt --role architecture-decision-records
nexus team role architecture-decision-records
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `architecture-decision-records` | must be verified before promotion to production | test report and reviewer sign-off |
| `trade-offs` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `capture` | must be verified before promotion to production | documented decision record |
| `architectural` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `decisions` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `numbered` | directly affects reliability and user-visible behaviour | documented decision record |
| `adr` | shapes design decisions in skills | configuration diff and validation output |
| `markdown` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected architecture-decision-records, trade-offs, capture surface and its owners.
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
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role architecture-decision-records` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as architecture-decision-records. Review the current state of architecture-decision-records and list the top three risks ordered by task success.

Act as architecture-decision-records. Produce a reversible plan to improve trade-offs with explicit verification commands and a rollback path.

Act as architecture-decision-records. Explain to a newcomer in Bangla and English why capture matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising architecture-decision-records without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "architecture-decision-records"
nexus vault bundle "architecture-decision-records"
nexus routelearn record --task "..." --predicted general --actual architecture-decision-records
nexus timeline add --role architecture-decision-records --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `architecture-decision-records` | design constraint | `architecture-decision-records` |
| `trade-offs` | design constraint | `architecture-decision-records` |
| `capture` | design constraint | `architecture-decision-records` |
| `architectural` | core concept to verify | `architecture-decision-records` |
| `decisions` | measurement surface | `architecture-decision-records` |
| `numbered` | measurement surface | `architecture-decision-records` |
| `adr` | design constraint | `architecture-decision-records` |
| `markdown` | review criterion | `architecture-decision-records` |

### Search this handbook with the local vault

```bash
nexus vault search "architecture-decision-records" --prefix playbooks/roles
nexus vault bundle "architecture-decision-records architecture-decision-records"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
