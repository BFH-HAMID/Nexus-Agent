# social-graph-ranker

> Role ID: `social-graph-ranker` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Weighted social-graph ranking for warm intro discovery, bridge scoring, and network gap analysis across X and LinkedIn. Use when the user wants the reusable graph-ranking engine itself, not the broader outreach or network-maintenance workflow layered on top of it. # Social Graph Ranker Canonical weighted graph-ranking layer for network-aware outreach. Use this when the user needs to: - rank existing mutuals or connections by intro value - map warm paths to a target list - measure bridge value across first- and second-order connections - decide which targets deserve warm intros versus direct cold outreach - understand the graph math independently from `lead-intelligence` or `connections-optimizer` ## When To Use This Standalone Choose this skill when the user primarily wants the ranking engine: - "who in my network is best positioned to introduce me?" - "rank my mutuals by who can get me to these people" - "map my graph against this ICP" - "show me the bridge math" Do not use this by itself when the user really wants: - full lead generation and outbound sequencing -> use `lead-intelligence` - pruning, rebalancing, and growing the network -> use `connections-optimizer` ## Inputs Collect or infer: - target people, companies, or ICP definition - the user's current graph on X, LinkedIn, or both - weighting priorities such as role, industry, geography, and responsiveness - traversal depth and decay tolerance ## Core Model Given: - `T` = weighted target set - `M` = your current mutuals / direct connections - `d(m, t)` = shortest hop distance from mutual `m` to target `t` - `w(t)` = target weight from signal scoring Base bridge score: ```text B(m) = Σ_{t ∈ T} w(t) · λ^(d(m,t) - 1) ``` Where: - `λ` is the decay factor, usually `0.5` - a direct path contributes full value - each extra hop halves the contribution Second-order expansion: ```text B_ext(m) = B(m) + α · Σ_{m' ∈ N(m) \\ M} Σ_{t ∈ T} w(t) · λ^(d(m',t)) ``` Where: - `N(m) \\ M` is the set of people the mutual knows that you do not - `α` discounts second-order reach, usually `0.3` Response-adjusted final ranking: ```text R(m) = B_ext(m) · (1 + β · engagement(m)) ``` Where: - `engagement(m)` is normalized responsiveness or relationship strength - `β` is the engagement bonus, usually `0.2` Interpretation: - Tier 1: high `R(m)` and direct bridge paths -> warm intro asks - Tier 2: medium `R(m)` and one-hop bridge paths -> conditional intro asks - Tier 3: low `R(m)` or no viable bridge -> direct outreach or follow-gap fill ## Scoring Signals Weight targets before graph traversal with whatever matters for the current priority set: - role or title alignment - company or industry fit - current activity and recency - geographic relevance - influence or reach - likelihood of response Weight mutuals after traversal with: - number of weighted paths into the target set - directness of those paths - responsiveness or prior interaction history - contextual fit for making the intro ## Workflow 1. Build the weighted target set. 2. Pull the user's graph from X, LinkedIn, or both. 3. Compute direct bridge scores. 4. Expand second-order candidates for the highest-value mutuals. 5. Rank by `R(m)`. 6. Return: - best warm intro asks - conditional bridge paths - graph gaps where no warm path exists ## Output Shape ```text SOCIAL GRAPH RANKING ==================== Priority Set: Platforms: Decay Model: Top Bridges - mutual / connection base_score: extended_score: best_targets: path_summary: recommended_action: Conditional Paths - mutual / connection reason: extra hop cost: No Warm Path - target recommendation: direct outreach / fill graph gap ``` ## Related Skills - `lead-intelligence` uses this ranking model inside the broader target-discovery and outreach pipeline - `connections-optimizer` uses the same bridge logic when deciding who to keep, prune, or add - `brand-voice` should run before drafting any intro request or direct outreach - `x-api` provides X graph access and optional execution paths

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: social-graph-ranker, social-graph, graph-ranking, network-maintenance, weighted, ranking।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: sales-revenue-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `social-graph-ranker`
- `social-graph`
- `graph-ranking`
- `network-maintenance`
- `weighted`
- `ranking`
- `warm`
- `intro`
- `discovery`
- `bridge`
- `scoring`
- `network`
- `gap`
- `analysis`

### Invocation

```bash
nexus ask "<task>" --role social-graph-ranker
nexus prompt --role social-graph-ranker
nexus team role social-graph-ranker
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `social-graph-ranker` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `social-graph` | must be verified before promotion to production | test report and reviewer sign-off |
| `graph-ranking` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `network-maintenance` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `weighted` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `ranking` | a common source of silent regressions when changed | documented decision record |
| `warm` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `intro` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected social-graph-ranker, social-graph, graph-ranking surface and its owners.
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: sales-revenue-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role social-graph-ranker` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as social-graph-ranker. Review the current state of social-graph-ranker and list the top three risks ordered by task success.

Act as social-graph-ranker. Produce a reversible plan to improve social-graph with explicit verification commands and a rollback path.

Act as social-graph-ranker. Explain to a newcomer in Bangla and English why graph-ranking matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising social-graph-ranker without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "social-graph-ranker"
nexus vault bundle "social-graph-ranker"
nexus routelearn record --task "..." --predicted general --actual social-graph-ranker
nexus timeline add --role social-graph-ranker --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `social-graph-ranker` | core concept to verify | `social-graph-ranker` |
| `social-graph` | design constraint | `social-graph-ranker` |
| `graph-ranking` | review criterion | `social-graph-ranker` |
| `network-maintenance` | measurement surface | `social-graph-ranker` |
| `weighted` | review criterion | `social-graph-ranker` |
| `ranking` | core concept to verify | `social-graph-ranker` |
| `warm` | core concept to verify | `social-graph-ranker` |
| `intro` | measurement surface | `social-graph-ranker` |

### Search this handbook with the local vault

```bash
nexus vault search "social-graph-ranker" --prefix playbooks/roles
nexus vault bundle "social-graph-ranker social-graph-ranker"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
