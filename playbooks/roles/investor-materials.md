# investor-materials

> Role ID: `investor-materials` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. Use when the user needs investor-facing documents, projections, use-of-funds tables, milestone plans, or materials that must stay internally consistent across multiple fundraising assets. # Investor Materials Build investor-facing materials that are consistent, credible, and easy to defend. ## When to Activate - creating or revising a pitch deck - writing an investor memo or one-pager - building a financial model, milestone plan, or use-of-funds table - answering accelerator or incubator application questions - aligning multiple fundraising docs around one source of truth ## Golden Rule All investor materials must agree with each other. Create or confirm a single source of truth before writing: - traction metrics - pricing and revenue assumptions - raise size and instrument - use of funds - team bios and titles - milestones and timelines If conflicting numbers appear, stop and resolve them before drafting. ## Core Workflow 1. inventory the canonical facts 2. identify missing assumptions 3. choose the asset type 4. draft the asset with explicit logic 5. cross-check every number against the source of truth ## Asset Guidance ### Pitch Deck Recommended flow: 1. company + wedge 2. problem 3. solution 4. product / demo 5. market 6. business model 7. traction 8. team 9. competition / differentiation 10. ask 11. use of funds / milestones 12. appendix If the user wants a web-native deck, pair this skill with `frontend-slides`. ### One-Pager / Memo - state what the company does in one clean sentence - show why now - include traction and proof points early - make the ask precise - keep claims easy to verify ### Financial Model Include: - explicit assumptions - bear / base / bull cases when useful - clean layer-by-layer revenue logic - milestone-linked spending - sensitivity analysis where the decision hinges on assumptions ### Accelerator Applications - answer the exact question asked - prioritize traction, insight, and team advantage - avoid puffery - keep internal metrics consistent with the deck and model ## Red Flags to Avoid - unverifiable claims - fuzzy market sizing without assumptions - inconsistent team roles or titles - revenue math that does not sum cleanly - inflated certainty where assumptions are fragile ## Quality Gate Before delivering: - every number matches the current source of truth - use of funds and revenue layers sum correctly - assumptions are visible, not buried - the story is clear without hype language - the final asset is defensible in a partner meeting

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: investor-materials, one-pagers, investor-facing, use-of-funds, update, pitch।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: finance-accounting-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `investor-materials`
- `one-pagers`
- `investor-facing`
- `use-of-funds`
- `update`
- `pitch`
- `decks`
- `investor`
- `memos`
- `accelerator`
- `applications`
- `financial`
- `models`
- `fundraising`

### Invocation

```bash
nexus ask "<task>" --role investor-materials
nexus prompt --role investor-materials
nexus team role investor-materials
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `investor-materials` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `one-pagers` | shapes design decisions in skills | test report and reviewer sign-off |
| `investor-facing` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `use-of-funds` | must be verified before promotion to production | documented decision record |
| `update` | directly affects reliability and user-visible behaviour | documented decision record |
| `pitch` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `decks` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `investor` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected investor-materials, one-pagers, investor-facing surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: finance-accounting-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role investor-materials` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as investor-materials. Review the current state of investor-materials and list the top three risks ordered by task success.

Act as investor-materials. Produce a reversible plan to improve one-pagers with explicit verification commands and a rollback path.

Act as investor-materials. Explain to a newcomer in Bangla and English why investor-facing matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising investor-materials without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "investor-materials"
nexus vault bundle "investor-materials"
nexus routelearn record --task "..." --predicted general --actual investor-materials
nexus timeline add --role investor-materials --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `investor-materials` | core concept to verify | `investor-materials` |
| `one-pagers` | design constraint | `investor-materials` |
| `investor-facing` | design constraint | `investor-materials` |
| `use-of-funds` | review criterion | `investor-materials` |
| `update` | review criterion | `investor-materials` |
| `pitch` | measurement surface | `investor-materials` |
| `decks` | measurement surface | `investor-materials` |
| `investor` | design constraint | `investor-materials` |

### Search this handbook with the local vault

```bash
nexus vault search "investor-materials" --prefix playbooks/roles
nexus vault bundle "investor-materials investor-materials"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
