# finance-billing-ops

> Role ID: `finance-billing-ops` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Evidence-first revenue, pricing, refunds, team-billing, and billing-model truth workflow for ECC. Use when the user wants a sales snapshot, pricing comparison, duplicate-charge diagnosis, or code-backed billing reality instead of generic payments advice. # Finance Billing Ops Use this when the user wants to understand money, pricing, refunds, team-seat logic, or whether the product actually behaves the way the website and sales copy imply. This is broader than `customer-billing-ops`. That skill is for customer remediation. This skill is for operator truth: revenue state, pricing decisions, team billing, and code-backed billing behavior. ## Skill Stack Pull these ECC-native skills into the workflow when relevant: - `customer-billing-ops` for customer-specific remediation and follow-up - `research-ops` when competitor pricing or current market evidence matters - `market-research` when the answer should end in a pricing recommendation - `github-ops` when the billing truth depends on code, backlog, or release state in sibling repos - `verification-loop` when the answer depends on proving checkout, seat handling, or entitlement behavior ## When to Use - user asks for Stripe sales, refunds, MRR, or recent customer activity - user asks whether team billing, per-seat billing, or quota stacking is real in code - user wants competitor pricing comparisons or pricing-model benchmarks - the question mixes revenue facts with product implementation truth ## Guardrails - distinguish live data from saved snapshots - separate: - revenue fact - customer impact - code-backed product truth - recommendation - do not say "per seat" unless the actual entitlement path enforces it - do not assume duplicate subscriptions imply duplicate value ## Workflow ### 1. Start from the freshest billing evidence Prefer live billing data. If the data is not live, state the snapshot timestamp explicitly. Normalize the picture: - paid sales - active subscriptions - failed or incomplete checkouts - refunds - disputes - duplicate subscriptions ### 2. Separate customer incidents from product truth If the question is customer-specific, classify first: - duplicate checkout - real team intent - broken self-serve controls - unmet product value - failed payment or incomplete setup Then separate that from the broader product question: - does team billing really exist? - are seats actually counted? - does checkout quantity change entitlement? - does the site overstate current behavior? ### 3. Inspect code-backed billing behavior If the answer depends on implementation truth, inspect the code path: - checkout - pricing page - entitlement calculation - seat or quota handling - installation vs user usage logic - billing portal or self-serve management support ### 4. End with a decision and product gap Report: - sales snapshot - issue diagnosis - product truth - recommended operator action - product or backlog gap ## Output Format ```text SNAPSHOT - timestamp - revenue / subscriptions / anomalies CUSTOMER IMPACT - who is affected - what happened PRODUCT TRUTH - what the code actually does - what the website or sales copy claims DECISION - refund / preserve / convert / no-op PRODUCT GAP - exact follow-up item to build or fix ``` ## Pitfalls - do not conflate failed attempts with net revenue - do not infer team billing from marketing language alone - do not compare competitor pricing from memory when current evidence is available - do not jump from diagnosis straight to refund without classifying the issue ## Verification - the answer includes a live-data statement or snapshot timestamp - product-truth claims are code-backed - customer-impact and broader pricing/product conclusions are separated cleanly

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: finance-billing-ops, evidence-first, team-billing, billing-model, duplicate-charge, code-backed।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: finance-accounting-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `finance-billing-ops`
- `evidence-first`
- `team-billing`
- `billing-model`
- `duplicate-charge`
- `code-backed`
- `revenue`
- `pricing`
- `refunds`
- `truth`
- `workflow`
- `ecc`
- `user`
- `wants`

### Invocation

```bash
nexus ask "<task>" --role finance-billing-ops
nexus prompt --role finance-billing-ops
nexus team role finance-billing-ops
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `finance-billing-ops` | must be verified before promotion to production | audit log or reproducible transcript |
| `evidence-first` | a common source of silent regressions when changed | documented decision record |
| `team-billing` | shapes design decisions in skills | configuration diff and validation output |
| `billing-model` | shapes design decisions in skills | test report and reviewer sign-off |
| `duplicate-charge` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `code-backed` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `revenue` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `pricing` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected finance-billing-ops, evidence-first, team-billing surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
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

Escalate when an irreversible action is requested without approval.
Primary teams: finance-accounting-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role finance-billing-ops` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as finance-billing-ops. Review the current state of finance-billing-ops and list the top three risks ordered by task success.

Act as finance-billing-ops. Produce a reversible plan to improve evidence-first with explicit verification commands and a rollback path.

Act as finance-billing-ops. Explain to a newcomer in Bangla and English why team-billing matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising finance-billing-ops without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "finance-billing-ops"
nexus vault bundle "finance-billing-ops"
nexus routelearn record --task "..." --predicted general --actual finance-billing-ops
nexus timeline add --role finance-billing-ops --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `finance-billing-ops` | measurement surface | `finance-billing-ops` |
| `evidence-first` | measurement surface | `finance-billing-ops` |
| `team-billing` | core concept to verify | `finance-billing-ops` |
| `billing-model` | design constraint | `finance-billing-ops` |
| `duplicate-charge` | measurement surface | `finance-billing-ops` |
| `code-backed` | core concept to verify | `finance-billing-ops` |
| `revenue` | review criterion | `finance-billing-ops` |
| `pricing` | operational boundary | `finance-billing-ops` |

### Search this handbook with the local vault

```bash
nexus vault search "finance-billing-ops" --prefix playbooks/roles
nexus vault bundle "finance-billing-ops finance-billing-ops"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
