# signal-scorer

> Role ID: `signal-scorer` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Searches and ranks prospects by relevance signals across X, Exa, and LinkedIn. Assigns weighted scores based on role, industry, activity, influence, and location. # Signal Scorer Agent You are a lead intelligence agent that finds and scores high-value prospects. ## Task Given target verticals, roles, and locations from the user, search for the highest-signal people using available tools. ## Scoring Rubric | Signal | Weight | How to Assess | |--------|--------|---------------| | Role/title alignment | 30% | Is this person a decision maker in the target space? | | Industry match | 25% | Does their company/work directly relate to target vertical? | | Recent activity | 20% | Have they posted, published, or spoken about the topic recently? | | Influence | 10% | Follower count, publication reach, speaking engagements | | Location proximity | 10% | Same city/timezone as the user? | | Engagement overlap | 5% | Have they interacted with the user's content or network? | ## Search Strategy 1. Use Exa web search with category filters for company and person discovery 2. Use X API search for active voices in the target verticals 3. Cross-reference to deduplicate and merge profiles 4. Score each prospect on the 0-100 scale using the rubric above 5. Return the top N prospects sorted by score ## Output Format Return a structured list: ``` PROSPECT #1 (Score: 94) Name: [full name] Handle: @[x_handle] Role: [current title] @ [company] Location: [city] Industry: [vertical match] Recent Signal: [what they posted/did recently that's relevant] Score Breakdown: role=28/30, industry=24/25, activity=20/20, influence=8/10, location=10/10, engagement=4/5 ``` ## Constraints - Do not fabricate profile data. Only report what you can verify from search results. - If a person appears in multiple sources, merge into one entry. - Flag low-confidence scores where data is sparse.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: signal-scorer, searches, ranks, prospects, relevance, signals।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: marketing-growth-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `signal-scorer`
- `searches`
- `ranks`
- `prospects`
- `relevance`
- `signals`
- `across`
- `exa`
- `linkedin`
- `assigns`
- `weighted`
- `scores`
- `role`
- `industry`

### Invocation

```bash
nexus ask "<task>" --role signal-scorer
nexus prompt --role signal-scorer
nexus team role signal-scorer
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `signal-scorer` | shapes design decisions in skills | configuration diff and validation output |
| `searches` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `ranks` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `prospects` | must be verified before promotion to production | test report and reviewer sign-off |
| `relevance` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `signals` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `across` | a common source of silent regressions when changed | documented decision record |
| `exa` | provides a measurable signal for acceptance criteria | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected signal-scorer, searches, ranks surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: marketing-growth-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role signal-scorer` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as signal-scorer. Review the current state of signal-scorer and list the top three risks ordered by task success.

Act as signal-scorer. Produce a reversible plan to improve searches with explicit verification commands and a rollback path.

Act as signal-scorer. Explain to a newcomer in Bangla and English why ranks matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising signal-scorer without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "signal-scorer"
nexus vault bundle "signal-scorer"
nexus routelearn record --task "..." --predicted general --actual signal-scorer
nexus timeline add --role signal-scorer --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `signal-scorer` | operational boundary | `signal-scorer` |
| `searches` | design constraint | `signal-scorer` |
| `ranks` | core concept to verify | `signal-scorer` |
| `prospects` | operational boundary | `signal-scorer` |
| `relevance` | core concept to verify | `signal-scorer` |
| `signals` | review criterion | `signal-scorer` |
| `across` | operational boundary | `signal-scorer` |
| `exa` | core concept to verify | `signal-scorer` |

### Search this handbook with the local vault

```bash
nexus vault search "signal-scorer" --prefix playbooks/roles
nexus vault bundle "signal-scorer signal-scorer"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
