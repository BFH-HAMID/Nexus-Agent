# competitive-report-structure

> Role ID: `competitive-report-structure` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Assemble scored competitor profile cards (from benchmark-methodology) into a decision-grade competitive report with landscape map, competitor tiers, benchmarking matrix, white-space analysis, strategic recommendations, and team alignment trigger questions. Use when presenting competitive findings to leadership or a board, writing a competitive landscape report, or as the final step of the competit [... truncated on import] # Competitive Report Structure Use this skill to assemble scored competitor cards into a decision-grade report. The report must answer three questions for the client: **who do we compete with, how do we compete, and where is our defensible white-space?** Every section earns its place by moving toward those answers — cut anything that doesn't. ## When to Activate - All competitor profile cards from benchmark-methodology are complete and ready to assemble. - Need to present competitive findings to a founder, leadership team, or board. - The report must drive decisions (who to compete with, how, where the moat is) — not just document the landscape. - Preparing a client deliverable that must be auditable and defensible. ## Client positioning brief (establish first) Before assembling the report, establish the client's positioning brief. It supplies: - **Strategic tension** — the paired axes (e.g., memorability × hireability) that define the client's target white-space. All maps and synthesis resolve back to this tension. - **Brand balance** — the intended proportional mix of the client's strategic emphases (e.g., 60% strategy/evidence, 25% distinctiveness, 15% craft). Every recommendation must be checked against this balance; flag any that would shift it. - **Differentiator** — the framing principle for the executive summary and white-space section. - **Target quadrant** — where the client intends to sit in the tension map; confirming whether that quadrant is genuinely open is the report's central empirical question. ## Framing principle The whole report is organized around the client's strategic tension and recommendations resolve back to the client's deliberate brand balance. Recommendations that would break that balance must be flagged against it explicitly — "this move shifts the balance from X/Y/Z toward A/B/C; confirm intent." ## Report sections ### 1. Executive summary 3–5 takeaways, decision-first. State the most important findings in plain language: where the client is strong, where it's exposed, who occupies its target white-space, and the top 2–3 moves. Written so a founder/PM reads only this and knows what to do. No methodology here. ### 2. Market landscape & category framing Define the category and map it. Use a **multi-axis map** — at minimum a 2×2 (e.g., *brand-led <-> capability-led* × *boutique <-> enterprise-scale*), and ideally the **client's tension plot** from `benchmark-methodology` as the headline map. Place every profiled competitor and the client. The map should make the client's intended position visually obvious and show how crowded (or empty) it is. ### 3. Competitor tiers Organize the set into **Direct / Adjacent / Aspirational** (from `competitive-platform-analysis`). One short paragraph per tier explaining who's in it and why it matters to the client. This sets reader expectations before the detail. ### 4. Benchmarking matrix The full **competitors × dimensions** table — the quantitative spine. Rows = competitors (grouped by tier), columns = the nine benchmark dimensions (note: dimension 9 — strategic tension — has two poles (e.g., Memorability and Hireability for a brand-studio client; substitute the client's own paired axes); represent them as two separate sub-columns rather than averaging them). Include the client's own honest self-assessment as a row for contrast. Use a **heatmap** (color or symbol scale) so strength/weakness patterns are scannable. Do **not** add a blended total column — report dimensions separately (per the bias controls). Call out the columns where the client leads and where it trails. ### 5. Deep dives 3–5 most instructive competitors in narrative form (from their profile cards). Choose for instruction, not ranking: the best exemplar of the target tension (high on both poles), the cautionary "one pole only" case, the "competent but forgettable" archetype the client defines against, plus any direct threat. Each deep dive: what they do, what the client should learn, what the client should avoid. ### 6. White-space & threats The strategic heart. Two parts: - **White-space:** the position the client can own that rivals don't — argued from the maps and matrix, not asserted. Confirm whether the target quadrant (from the positioning brief) is genuinely open. - **Threats:** who/what pressures the client — a rival closing the gap, substitutes (no-code/AI tools, in-house teams, generalist freelancers), or category shifts. Be honest about the client's own risks (e.g., a bold identity reading as un-serious to risk-averse buyers). ### 7. Strategic recommendations Concrete, prioritized moves: who the client competes with, how it differentiates, and where to invest (offer packaging, evidence/case studies, thought leadership, brand sharpening). **Tie every recommendation back to the brand balance from the positioning brief** and flag any that would shift it. Sequence by impact × effort. ### 8. Sources / methodology appendix The dimensions, weights, rubrics, the scoped set with tiers, source links per competitor, and verification notes (asserted vs proven). This is what makes the report auditable and defensible — carry the adversarial citation discipline through. ## How to present data - **2×2 / positioning maps** — for landscape and the tension plot. Lead with these; they carry the argument faster than prose. - **Heatmap matrix** — for the competitors × dimensions comparison (section 4). - **Profile cards** — the source unit feeding deep dives (section 5). [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: competitive-report-structure, benchmark-methodology, decision-grade, white-space, assemble, scored।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: marketing-growth-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `competitive-report-structure`
- `benchmark-methodology`
- `decision-grade`
- `white-space`
- `assemble`
- `scored`
- `competitor`
- `profile`
- `cards`
- `competitive`
- `report`
- `landscape`
- `map`
- `tiers`

### Invocation

```bash
nexus ask "<task>" --role competitive-report-structure
nexus prompt --role competitive-report-structure
nexus team role competitive-report-structure
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `competitive-report-structure` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `benchmark-methodology` | shapes design decisions in skills | audit log or reproducible transcript |
| `decision-grade` | must be verified before promotion to production | audit log or reproducible transcript |
| `white-space` | provides a measurable signal for acceptance criteria | documented decision record |
| `assemble` | must be verified before promotion to production | audit log or reproducible transcript |
| `scored` | a common source of silent regressions when changed | documented decision record |
| `competitor` | must be verified before promotion to production | test report and reviewer sign-off |
| `profile` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected competitive-report-structure, benchmark-methodology, decision-grade surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | measured on a reproducible workload |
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

Escalate when an irreversible action is requested without approval.
Primary teams: marketing-growth-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role competitive-report-structure` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as competitive-report-structure. Review the current state of competitive-report-structure and list the top three risks ordered by task success.

Act as competitive-report-structure. Produce a reversible plan to improve benchmark-methodology with explicit verification commands and a rollback path.

Act as competitive-report-structure. Explain to a newcomer in Bangla and English why decision-grade matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising competitive-report-structure without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "competitive-report-structure"
nexus vault bundle "competitive-report-structure"
nexus routelearn record --task "..." --predicted general --actual competitive-report-structure
nexus timeline add --role competitive-report-structure --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `competitive-report-structure` | core concept to verify | `competitive-report-structure` |
| `benchmark-methodology` | design constraint | `competitive-report-structure` |
| `decision-grade` | core concept to verify | `competitive-report-structure` |
| `white-space` | operational boundary | `competitive-report-structure` |
| `assemble` | review criterion | `competitive-report-structure` |
| `scored` | operational boundary | `competitive-report-structure` |
| `competitor` | review criterion | `competitive-report-structure` |
| `profile` | measurement surface | `competitive-report-structure` |

### Search this handbook with the local vault

```bash
nexus vault search "competitive-report-structure" --prefix playbooks/roles
nexus vault bundle "competitive-report-structure competitive-report-structure"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
