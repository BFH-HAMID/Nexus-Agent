# master-agreement-generator

> Role ID: `master-agreement-generator` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Generate review drafts of counterparty master agreements from one template plus a JSON spec, with role-selected clauses and a Schedule A workflow limited to the executed agreement's notice authority. Use when you need reproducible drafting and separately reviewed execution preparation. # Master Agreement Generator One master template, one small spec per counterparty, one draft build step. The generator always labels output **DRAFT**, including documents generated from a completed template. A successful conversion proves artifact generation, not legal completeness, authority to contract, or readiness to send or sign. An executed agreement may permit designated opportunities to be added by notice; that authority must be established before using the Schedule A workflow. ## When to Use - You issue a framework agreement (NDA, referral or sourcing fee, non-circumvention, master services) to many counterparties with the same terms and a few party-specific fields. - Deals are added over time and re-papering each one is the bottleneck. - Documents must be reproducible from tracked source, diffable, and free of hand edits. - Signature fields are placed by automation and need a stable page layout. ## How It Works ### Template A single markdown template with `{{PLACEHOLDER}}` fields. Every party-specific value is a placeholder; everything else is fixed text. A skeleton lives at [references/master-template.example.md](references/master-template.example.md). Replace its generic sentences with your counsel-approved clauses. Placeholders the reference script fills: | Placeholder | Source | | --- | --- | | `{{DATE}}` | `spec.date`, default today | | `{{CP_SHORT}}` | `spec.short` | | `{{CP_LEGAL}}`, `{{CP_JURIS}}`, `{{CP_ADDR}}` | spec fields, or a blank line when the counterparty completes them at signing | | `{{ROLE_CLAUSE}}`, `{{FEE_TITLE}}`, `{{FEE_CLAUSE}}` | selected by `spec.role` from the role table | | `{{SCHEDULE_ROWS}}` | `spec.schedule`, or one "no entries at signing" row | | `{{SUPPLEMENT_CLAUSE}}` | `spec.supplement`, rendered with a trailing separator or empty | | `{{CP_SIGBLOCK}}`, `{{CP_SIGNER}}`, `{{CP_TITLE}}`, `{{CP_EMAIL}}` | signature block fields, blanks when unknown | ### Spec One JSON file per counterparty: ```json { "file": "AcmeSupplier", "short": "Acme", "role": "supplier", "legal": "Acme Compute Ltd", "juris": "England and Wales company", "addr": "1 Example Street, London", "signer": "A. Person", "title": "Director", "email": "signer@example.com", "schedule": [["1", "2026-09-01", "Lot A (16 nodes)", "introducer", "12 months", "standard"]], "supplement": "the Data Processing Addendum dated 2026-09-01" } ``` Only `file`, `short`, and `role` are required for a draft. Missing signature fields render as blank lines for review and completion. See [references/spec.example.json](references/spec.example.json). `file` must be a nonempty portable filename, such as `AcmeSupplier` or `Acme Supplier`, without directory components. The builder rejects either path separator, drive/UNC syntax, control characters, Windows-reserved punctuation or device names, and trailing dots or spaces. Invalid names are rejected without sanitizing or renaming them, before creating output or invoking pandoc. Omit `schedule` or use `[]` for the “no entries at signing” placeholder. A supplied schedule must otherwise be a dense array of six-cell arrays, in this order: number, date, protected counterparty or lot, role, terms, fee. Each cell must be a valid Unicode string or finite number; empty strings are allowed for intentional blanks. Nulls, booleans, objects, nested cell arrays, missing cells and non-finite numbers are rejected with a row/cell index before any artifact write or pandoc activity. Unpaired UTF-16 surrogates are also rejected rather than replaced during UTF-8 output; valid supplementary characters, such as emoji, remain supported. Cells are plain text, not Markdown or HTML. The builder encodes syntax characters so literal pipes, backslashes, backticks and markup stay in their original fields. Each CRLF, bare CR or LF becomes a space; text around line breaks is retained. Other whitespace and literal punctuation are preserved in the rendered cells. The source spec is not modified. An ordinary valid schedule retains its six columns; malformed input is never silently replaced with an empty schedule. ### Role table `spec.role` selects three strings: the standing-arrangement clause, the fee section title, and the fee clause opener. | Role | Who pays | Shape of the clause | | --- | --- | --- | | buyer | The counterparty pays on transactions with introduced parties | Counterparty appoints us on a non-exclusive basis to source and introduce | | supplier | The counterparty pays on transactions with introduced parties; where we buy as principal we contract on the schedule terms | Counterparty offers capacity to us and to buyers we introduce | | mutual | Whoever closes with the other's introduction pays | Each party may introduce; the closing party pays | Unknown roles are rejected at build time. ### Build Use operator-reviewed templates and specs only. Ordinary template substitutions outside Schedule A are markup-capable, not a sanitizer for untrusted documents. Pandoc can read referenced local or remote resources; this generator does not sandbox the converter's filesystem or network access. Review those references and run conversion in your own appropriately restricted environment. The focused tests use a synthetic converter and do not certify real DOCX layout or isolation. ```sh node skills/master-agreement-generator/scripts/build-agreement.js \ skills/master-agreement-generator/references/master-template.example.md \ specs/AcmeSupplier.json \ out/ ``` The script fills placeholders, renders the schedule table, and writes `out/<file> MASTER.md` with a mandatory DRAFT notice. By default (or with [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: master-agreement-generator, role-selected, generate, review, drafts, counterparty।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: legal-compliance-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `master-agreement-generator`
- `role-selected`
- `generate`
- `review`
- `drafts`
- `counterparty`
- `master`
- `agreements`
- `template`
- `plus`
- `json`
- `spec`
- `clauses`
- `schedule`

### Invocation

```bash
nexus ask "<task>" --role master-agreement-generator
nexus prompt --role master-agreement-generator
nexus team role master-agreement-generator
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `master-agreement-generator` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `role-selected` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `generate` | directly affects reliability and user-visible behaviour | documented decision record |
| `review` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `drafts` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `counterparty` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `master` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `agreements` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected master-agreement-generator, role-selected, generate surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | verified both in CI and on a realistic sample |
| G3 | clarity | measured on a reproducible workload |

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
Primary teams: legal-compliance-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role master-agreement-generator` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as master-agreement-generator. Review the current state of master-agreement-generator and list the top three risks ordered by task success.

Act as master-agreement-generator. Produce a reversible plan to improve role-selected with explicit verification commands and a rollback path.

Act as master-agreement-generator. Explain to a newcomer in Bangla and English why generate matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising master-agreement-generator without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "master-agreement-generator"
nexus vault bundle "master-agreement-generator"
nexus routelearn record --task "..." --predicted general --actual master-agreement-generator
nexus timeline add --role master-agreement-generator --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `master-agreement-generator` | measurement surface | `master-agreement-generator` |
| `role-selected` | measurement surface | `master-agreement-generator` |
| `generate` | operational boundary | `master-agreement-generator` |
| `review` | design constraint | `master-agreement-generator` |
| `drafts` | measurement surface | `master-agreement-generator` |
| `counterparty` | review criterion | `master-agreement-generator` |
| `master` | core concept to verify | `master-agreement-generator` |
| `agreements` | design constraint | `master-agreement-generator` |

### Search this handbook with the local vault

```bash
nexus vault search "master-agreement-generator" --prefix playbooks/roles
nexus vault bundle "master-agreement-generator master-agreement-generator"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
