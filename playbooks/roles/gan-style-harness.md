# gan-style-harness

> Role ID: `gan-style-harness` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

GAN-inspired Generator-Evaluator agent harness for building high-quality applications autonomously. Based on Anthropic's March 2026 harness design paper. Use when a feature should be built autonomously through generator and evaluator iteration until it clears a quality bar. # GAN-Style Harness Skill > Inspired by [Anthropic's Harness Design for Long-Running Application Development](https://www.anthropic.com/engineering/harness-design-long-running-apps) (March 24, 2026) A multi-agent harness that separates **generation** from **evaluation**, creating an adversarial feedback loop that drives quality far beyond what a single agent can achieve. ## Core Insight > When asked to evaluate their own work, agents are pathological optimists — they praise mediocre output and talk themselves out of legitimate issues. But engineering a **separate evaluator** to be ruthlessly strict is far more tractable than teaching a generator to self-critique. This is the same dynamic as GANs (Generative Adversarial Networks): the Generator produces, the Evaluator critiques, and that feedback drives the next iteration. ## When to Use - Building complete applications from a one-line prompt - Frontend design tasks requiring high visual quality - Full-stack projects that need working features, not just code - Any task where "AI slop" aesthetics are unacceptable - Projects where you want to invest $50-200 for production-quality output ## When NOT to Use - Quick single-file fixes (use standard `claude -p`) - Tasks with tight budget constraints (<$10) - Simple refactoring (use de-sloppify pattern instead) - Tasks that are already well-specified with tests (use TDD workflow) ## Architecture ``` ┌─────────────┐ │ PLANNER │ │ (Sonnet) │ └──────┬──────┘ │ Product Spec │ (features, sprints, design direction) ▼ ┌────────────────────────┐ │ │ │ GENERATOR-EVALUATOR │ │ FEEDBACK LOOP │ │ │ │ ┌──────────┐ │ │ │GENERATOR │--build-->│──┐ │ │ (Sonnet) │ │ │ │ └────▲─────┘ │ │ │ │ │ │ live app │ feedback │ │ │ │ │ │ │ ┌────┴─────┐ │ │ │ │EVALUATOR │<-test----│──┘ │ │ (Sonnet) │ │ │ │+Playwright│ │ │ └──────────┘ │ │ │ │ 5-15 iterations │ └────────────────────────┘ ``` ## The Three Agents ### 1. Planner Agent **Role:** Product manager — expands a brief prompt into a full product specification. **Key behaviors:** - Takes a one-line prompt and produces a 16-feature, multi-sprint specification - Defines user stories, technical requirements, and visual design direction - Is deliberately **ambitious** — conservative planning leads to underwhelming results - Produces evaluation criteria that the Evaluator will use later **Model:** Sonnet by default; raise via `GAN_PLANNER_MODEL=opus` for deeper spec expansion ### 2. Generator Agent **Role:** Developer — implements features according to the spec. **Key behaviors:** - Works in structured sprints (or continuous mode with newer models) - Negotiates a "sprint contract" with the Evaluator before writing code - Uses full-stack tooling: React, FastAPI/Express, databases, CSS - Manages git for version control between iterations - Reads Evaluator feedback and incorporates it in next iteration **Model:** Sonnet by default; raise via `GAN_GENERATOR_MODEL=opus` for maximum coding capability ### 3. Evaluator Agent **Role:** QA engineer — tests the live running application, not just code. **Key behaviors:** - Uses **Playwright MCP** to interact with the live application - Clicks through features, fills forms, tests API endpoints - Scores against four criteria (configurable): 1. **Design Quality** — Does it feel like a coherent whole? 2. **Originality** — Custom decisions vs. template/AI patterns? 3. **Craft** — Typography, spacing, animations, micro-interactions? 4. **Functionality** — Do all features actually work? - Returns structured feedback with scores and specific issues - Is engineered to be **ruthlessly strict** — never praises mediocre work **Model:** Sonnet by default; raise via `GAN_EVALUATOR_MODEL=opus` for stronger judgment + tool use ## Evaluation Criteria The default four criteria, each scored 1-10: ```markdown ## Evaluation Rubric ### Design Quality (weight: 0.3) - 1-3: Generic, template-like, "AI slop" aesthetics - 4-6: Competent but unremarkable, follows conventions - 7-8: Distinctive, cohesive visual identity - 9-10: Could pass for a professional designer's work ### Originality (weight: 0.2) - 1-3: Default colors, stock layouts, no personality - 4-6: Some custom choices, mostly standard patterns - 7-8: Clear creative vision, unique approach - 9-10: Surprising, delightful, genuinely novel ### Craft (weight: 0.3) - 1-3: Broken layouts, missing states, no animations - 4-6: Works but feels rough, inconsistent spacing - 7-8: Polished, smooth transitions, responsive - 9-10: Pixel-perfect, delightful micro-interactions ### Functionality (weight: 0.2) - 1-3: Core features broken or missing - 4-6: Happy path works, edge cases fail - 7-8: All features work, good error handling - 9-10: Bulletproof, handles every edge case ``` ### Scoring - **Weighted score** = sum of (criterion_score * weight) - **Pass threshold** = 7.0 (configurable) - **Max iterations** = 15 (configurable, typically 5-15 sufficient) ## Usage ### Via Command ```bash # Full three-agent harness [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: gan-style-harness, gan-inspired, generator-evaluator, high-quality, harness, applications।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team, gan-generative-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `gan-style-harness`
- `gan-inspired`
- `generator-evaluator`
- `high-quality`
- `harness`
- `applications`
- `autonomously`
- `anthropic`
- `march`
- `2026`
- `design`
- `paper`
- `feature`
- `built`

### Invocation

```bash
nexus ask "<task>" --role gan-style-harness
nexus prompt --role gan-style-harness
nexus team role gan-style-harness
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `gan-style-harness` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `gan-inspired` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `generator-evaluator` | must be verified before promotion to production | audit log or reproducible transcript |
| `high-quality` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `harness` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `applications` | shapes design decisions in skills | audit log or reproducible transcript |
| `autonomously` | shapes design decisions in skills | test report and reviewer sign-off |
| `anthropic` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected gan-style-harness, gan-inspired, generator-evaluator surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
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

Escalate when an irreversible action is requested without approval.
Primary teams: agent-orchestration-meta-ai-team, gan-generative-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role gan-style-harness` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as gan-style-harness. Review the current state of gan-style-harness and list the top three risks ordered by task success.

Act as gan-style-harness. Produce a reversible plan to improve gan-inspired with explicit verification commands and a rollback path.

Act as gan-style-harness. Explain to a newcomer in Bangla and English why generator-evaluator matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising gan-style-harness without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "gan-style-harness"
nexus vault bundle "gan-style-harness"
nexus routelearn record --task "..." --predicted general --actual gan-style-harness
nexus timeline add --role gan-style-harness --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `gan-style-harness` | design constraint | `gan-style-harness` |
| `gan-inspired` | design constraint | `gan-style-harness` |
| `generator-evaluator` | core concept to verify | `gan-style-harness` |
| `high-quality` | review criterion | `gan-style-harness` |
| `harness` | operational boundary | `gan-style-harness` |
| `applications` | design constraint | `gan-style-harness` |
| `autonomously` | operational boundary | `gan-style-harness` |
| `anthropic` | operational boundary | `gan-style-harness` |

### Search this handbook with the local vault

```bash
nexus vault search "gan-style-harness" --prefix playbooks/roles
nexus vault bundle "gan-style-harness gan-style-harness"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
