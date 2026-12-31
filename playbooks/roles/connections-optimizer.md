# connections-optimizer

> Role ID: `connections-optimizer` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Reorganize the user's X and LinkedIn network with review-first pruning, add/follow recommendations, and channel-specific warm outreach drafted in the user's real voice. Use when the user wants to clean up following lists, grow toward current priorities, or rebalance a social graph around higher-signal relationships. # Connections Optimizer Reorganize the user's network instead of treating outbound as a one-way prospecting list. This skill handles: - X following cleanup and expansion - LinkedIn follow and connection analysis - review-first prune queues - add and follow recommendations - warm-path identification - Apple Mail, X DM, and LinkedIn draft generation in the user's real voice ## When to Activate - the user wants to prune their X following - the user wants to rebalance who they follow or stay connected to - the user says "clean up my network", "who should I unfollow", "who should I follow", "who should I reconnect with" - outreach quality depends on network structure, not just cold list generation ## Required Inputs Collect or infer: - current priorities and active work - target roles, industries, geos, or ecosystems - platform selection: X, LinkedIn, or both - do-not-touch list - mode: `light-pass`, `default`, or `aggressive` If the user does not specify a mode, use `default`. ## Tool Requirements ### Preferred - `x-api` for X graph inspection and recent activity - `lead-intelligence` for target discovery and warm-path ranking - `social-graph-ranker` when the user wants bridge value scored independently of the broader lead workflow - Exa / deep research for person and company enrichment - `brand-voice` before drafting outbound ### Fallbacks - browser control for LinkedIn analysis and drafting - browser control for X if API coverage is constrained - Apple Mail or Mail.app drafting via desktop automation when email is the right channel ## Safety Defaults - default is review-first, never blind auto-pruning - X: prune only accounts the user follows, never followers - LinkedIn: treat 1st-degree connection removal as manual-review-first - do not auto-send DMs, invites, or emails - emit a ranked action plan and drafts before any apply step ## Platform Rules ### X - mutuals are stickier than one-way follows - non-follow-backs can be pruned more aggressively - heavily inactive or disappeared accounts should surface quickly - engagement, signal quality, and bridge value matter more than raw follower count ### LinkedIn - API-first if the user actually has LinkedIn API access - browser workflow must work when API access is missing - distinguish outbound follows from accepted 1st-degree connections - outbound follows can be pruned more freely - accepted 1st-degree connections should default to review, not auto-remove ## Modes ### `light-pass` - prune only high-confidence low-value one-way follows - surface the rest for review - generate a small add/follow list ### `default` - balanced prune queue - balanced keep list - ranked add/follow queue - draft warm intros or direct outreach where useful ### `aggressive` - larger prune queue - lower tolerance for stale non-follow-backs - still review-gated before apply ## Scoring Model Use these positive signals: - reciprocity - recent activity - alignment to current priorities - network bridge value - role relevance - real engagement history - recent presence and responsiveness Use these negative signals: - disappeared or abandoned account - stale one-way follow - off-priority topic cluster - low-value noise - repeated non-response - no follow-back when many better replacements exist Mutuals and real warm-path bridges should be penalized less aggressively than one-way follows. ## Workflow 1. Capture priorities, do-not-touch constraints, and selected platforms. 2. Pull the current following / connection inventory. 3. Score prune candidates with explicit reasons. 4. Score keep candidates with explicit reasons. 5. Use `lead-intelligence` plus research surfaces to rank expansion candidates. 6. Match the right channel: - X DM for warm, fast social touch points - LinkedIn message for professional graph adjacency - Apple Mail draft for higher-context intros or outreach 7. Run `brand-voice` before drafting messages. 8. Return a review pack before any apply step. ## Review Pack Format ```text CONNECTIONS OPTIMIZER REPORT ============================ Mode: Platforms: Priority Set: Prune Queue - handle / profile reason: confidence: action: Review Queue - handle / profile reason: risk: Keep / Protect - handle / profile bridge value: Add / Follow Targets - person why now: warm path: preferred channel: Drafts - X DM: - LinkedIn: - Apple Mail: ``` ## Outbound Rules - Default email path is Apple Mail / Mail.app draft creation. - Do not send automatically. - Choose the channel based on warmth, relevance, and context depth. - Do not force a DM when an email or no outreach is the right move. - Drafts should sound like the user, not like automated sales copy. ## Related Skills - `brand-voice` for the reusable voice profile - `social-graph-ranker` for the standalone bridge-scoring and warm-path math - `lead-intelligence` for weighted target and warm-path discovery - `x-api` for X graph access, drafting, and optional apply flows - `content-engine` when the user also wants public launch content around network moves

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: connections-optimizer, review-first, channel-specific, higher-signal, reorganize, user।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: sales-revenue-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `connections-optimizer`
- `review-first`
- `channel-specific`
- `higher-signal`
- `reorganize`
- `user`
- `linkedin`
- `network`
- `pruning`
- `add`
- `follow`
- `recommendations`
- `warm`
- `outreach`

### Invocation

```bash
nexus ask "<task>" --role connections-optimizer
nexus prompt --role connections-optimizer
nexus team role connections-optimizer
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `connections-optimizer` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `review-first` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `channel-specific` | must be verified before promotion to production | documented decision record |
| `higher-signal` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `reorganize` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `user` | a common source of silent regressions when changed | configuration diff and validation output |
| `linkedin` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `network` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected connections-optimizer, review-first, channel-specific surface and its owners.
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
| Root cause crosses domain boundaries | `nexus teams role connections-optimizer` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as connections-optimizer. Review the current state of connections-optimizer and list the top three risks ordered by task success.

Act as connections-optimizer. Produce a reversible plan to improve review-first with explicit verification commands and a rollback path.

Act as connections-optimizer. Explain to a newcomer in Bangla and English why channel-specific matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising connections-optimizer without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "connections-optimizer"
nexus vault bundle "connections-optimizer"
nexus routelearn record --task "..." --predicted general --actual connections-optimizer
nexus timeline add --role connections-optimizer --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `connections-optimizer` | core concept to verify | `connections-optimizer` |
| `review-first` | core concept to verify | `connections-optimizer` |
| `channel-specific` | measurement surface | `connections-optimizer` |
| `higher-signal` | review criterion | `connections-optimizer` |
| `reorganize` | measurement surface | `connections-optimizer` |
| `user` | operational boundary | `connections-optimizer` |
| `linkedin` | core concept to verify | `connections-optimizer` |
| `network` | operational boundary | `connections-optimizer` |

### Search this handbook with the local vault

```bash
nexus vault search "connections-optimizer" --prefix playbooks/roles
nexus vault bundle "connections-optimizer connections-optimizer"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
