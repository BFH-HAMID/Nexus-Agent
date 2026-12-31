# competitive-platform-analysis

> Role ID: `competitive-platform-analysis` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Use when scoping a competitive landscape — identifying, categorising, and score-filtering a competitor set before any benchmarking begins. Decides who counts as a competitor, which tier they belong to, and which sources to mine. First step in the three-skill competitive pipeline; precedes benchmark-methodology. # Competitive Platform Analysis Use this skill to decide **who to benchmark** and **where to find them** before any scoring begins. A competitive analysis is only as good as its frame: the wrong set makes the client look either unbeatable or doomed. The goal is a defensible, decision-relevant set — not an exhaustive census. ## When to Activate - About to start a competitive benchmarking project and need to define the competitor set first. - Unsure which companies belong in Direct / Adjacent / Aspirational tiers. - Need a defensible, pruned scope for a market landscape report. - Has a positioning brief and wants to identify who contests that position. - First step before running benchmark-methodology. ## Client positioning brief (establish first) Before scoping the set, establish the client's positioning brief. If you don't already have it, run a short brand-discovery interview to elicit it — do **not** invent one and do **not** scope the set blind. The brief supplies: - **Identity / aesthetic register** — what kind of studio or company this is and how it presents itself. - **Offer** — what services or products it delivers. - **Target clients** — who it sells to. - **Differentiator** — the moat or positioning argument the client believes in. - **Scoping consequence** — the implication for how to weight competitors (e.g., prioritize by distinctiveness vs. capability overlap vs. price). - **Strategic tension** — the paired axes that define the client's white-space (e.g., memorability × hireability). **Do not proceed without the positioning brief.** A competitor list scoped without the client's lens is noise, not intelligence. The scoping consequence in particular determines which competitors are *strong* rivals (those that contest the client's moat) vs. merely overlapping on service menu. ## Selection criteria For each candidate, capture these axes — they decide both inclusion and tier: - **Size / model** — solo, micro-studio (2–8), boutique (sub-30), mid-size agency. Match the client's own band; same-band studios are the realistic head-to-head set. - **Niche / specialization** — how closely the candidate's focus overlaps with the client's offer. Tighter overlap = more direct. - **Geography / market** — EU vs US vs global-remote; language; time-zone reach. Note whether they win the same clients the client targets. - **Pricing & engagement model** — productized sprints, retainer, project, day-rate; transparent vs "contact us". Signals positioning maturity. - **Portfolio style** — generic vs. opinionated/editorial vs. contrarian. Closer to the client's aesthetic register = more they contest the client's distinctiveness. - **Technical depth / craft maturity** — relevant if the client's credibility story includes public process work, open tooling, or documented systems. - **Brand strength** — does the studio have an ownable verbal/visual identity, or is it interchangeable? Weight this per the client's scoping consequence. ## Player taxonomy — axes to populate across Don't sort competitors into niche-specific buckets; sort them along a few generic axes so the landscape isn't skewed toward one archetype. These axes apply to any creative-service market (design, motion, copywriting, branding, content, film, etc.). Aim for breadth across each axis first, then prune to the most instructive. 1. **Positioning stance** — *brand-led / editorial* (competes on identity, voice, POV) vs *capability-led* (competes on craft, throughput, outcomes). Populate both poles; the client's closest mirror sits at its own end. 2. **Specialization** — *specialist* (one tight discipline or vertical) vs *generalist* (broad service menu). Tighter overlap with the client's focus = more direct. 3. **Size / model** — *solo / micro* vs *boutique* vs *mid-size* vs *enterprise-scale*. Same-band players are the realistic head-to-head; larger bands are the aspirational/commercial-maturity reference. 4. **Engagement format** — *productized* (named sprints, audits, fixed packages) vs *bespoke* (custom project / retainer). Signals positioning maturity. 5. **Distinctiveness posture** — *conventional / safe* vs *contrarian / manifesto-driven*. The opinionated end is key for distinctiveness benchmarking in any niche. 6. **Evidence / credibility model** — *outcome-led* (metrics, named clients, case depth) vs *aesthetic-led* (portfolio, awards). Tells you how each player earns trust. 7. **Brand strength of the operator** — *interchangeable* vs *cult / ownable identity* (including senior independents who prove the "memorable solo brand" model). 8. **Market / reach** — *local / regional* vs *global-remote*; note whether they win the same clients the client targets. Plot each candidate on the relevant axes; a competitor is *direct* when it sits near the client on positioning, specialization, size, and market at once. ## Competitive tiers (how the set resolves) Group the final set into three tiers — this structure carries through to the report: - **Direct** — same band, overlapping offer, same client targets. The realistic head-to-head. - **Adjacent** — partial overlap (one capability, or a different client size) that pressures at the edges. - **Aspirational** — players the client is not competing with today but whose brand or commercial maturity sets the bar to aim at. - *(Watch also for substitutes: no-code/AI tools, in-house teams, generalist freelancers — note as a threat vector, not a profiled competitor unless materially relevant.)* ## Data sources (where to look) [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: competitive-platform-analysis, score-filtering, three-skill, benchmark-methodology, scoping, competitive।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: marketing-growth-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `competitive-platform-analysis`
- `score-filtering`
- `three-skill`
- `benchmark-methodology`
- `scoping`
- `competitive`
- `landscape`
- `identifying`
- `categorising`
- `competitor`
- `set`
- `before`
- `benchmarking`
- `begins`

### Invocation

```bash
nexus ask "<task>" --role competitive-platform-analysis
nexus prompt --role competitive-platform-analysis
nexus team role competitive-platform-analysis
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `competitive-platform-analysis` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `score-filtering` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `three-skill` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `benchmark-methodology` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `scoping` | provides a measurable signal for acceptance criteria | documented decision record |
| `competitive` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `landscape` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `identifying` | a common source of silent regressions when changed | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected competitive-platform-analysis, score-filtering, three-skill surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | no regression versus the established baseline |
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
| Root cause crosses domain boundaries | `nexus teams role competitive-platform-analysis` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as competitive-platform-analysis. Review the current state of competitive-platform-analysis and list the top three risks ordered by task success.

Act as competitive-platform-analysis. Produce a reversible plan to improve score-filtering with explicit verification commands and a rollback path.

Act as competitive-platform-analysis. Explain to a newcomer in Bangla and English why three-skill matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising competitive-platform-analysis without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "competitive-platform-analysis"
nexus vault bundle "competitive-platform-analysis"
nexus routelearn record --task "..." --predicted general --actual competitive-platform-analysis
nexus timeline add --role competitive-platform-analysis --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `competitive-platform-analysis` | measurement surface | `competitive-platform-analysis` |
| `score-filtering` | core concept to verify | `competitive-platform-analysis` |
| `three-skill` | core concept to verify | `competitive-platform-analysis` |
| `benchmark-methodology` | operational boundary | `competitive-platform-analysis` |
| `scoping` | core concept to verify | `competitive-platform-analysis` |
| `competitive` | design constraint | `competitive-platform-analysis` |
| `landscape` | design constraint | `competitive-platform-analysis` |
| `identifying` | core concept to verify | `competitive-platform-analysis` |

### Search this handbook with the local vault

```bash
nexus vault search "competitive-platform-analysis" --prefix playbooks/roles
nexus vault bundle "competitive-platform-analysis competitive-platform-analysis"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
