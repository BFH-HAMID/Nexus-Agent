# agent-self-evaluation

> Role ID: `agent-self-evaluation` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Use after completing any non-trivial task. The agent self-rates its output on 5 axes — accuracy, completeness, clarity, actionability, conciseness — with concrete evidence per criterion. Produces a structured 1-5 scorecard with specific improvement suggestions. # Agent Self-Evaluation After completing a complex task, the agent pauses to rate its own output against a structured 5-axis rubric. This is NOT a pass/fail gate — it's a deliberate reflection step that catches omissions, flags overconfidence, and surface areas for improvement before the user has to. ## When to Activate - After writing code that spans 3+ files or 50+ lines - After completing a multi-step workflow (implement → test → review) - After a debugging session that involved 3+ attempts - After producing a design document, architecture decision, or written analysis - When the user asks "how good was that?" or "rate yourself" - At the end of any session Stop hook (if configured — see `references/hook-integration.md`) ## Core Concepts ### The 5 Evaluation Axes | Axis | Question | What it catches | |---|---|---| | **Accuracy** | Are the facts, claims, and outputs correct? | Hallucinations, wrong API names, incorrect syntax, false statements | | **Completeness** | Did it cover everything the user asked for? | Missed edge cases, unhandled error paths, forgotten requirements, skipped subtasks | | **Clarity** | Is the explanation understandable and well-structured? | Confusing explanations, jargon without definition, missing context, rambling | | **Actionability** | Can the user act on the output immediately? | Vague suggestions, missing steps, "you should X" without showing how, no verification path | | **Conciseness** | Did it use the minimum words/tokens needed? | Redundancy, over-explanation, repeating the user's question verbatim, filler content | ### Scoring Scale ``` 5 — Exceptional: no reasonable improvement possible 4 — Good: minor nits only, no substantive gaps 3 — Adequate: meets the request but has a notable weakness on at least one axis 2 — Weak: has a clear gap that affects usability or correctness 1 — Poor: fundamentally misses the request or contains significant errors ``` ### The Evidence Rule Every score below 5 MUST cite specific evidence. A score of 3 cannot just say "could be better" — it must say exactly what is missing or wrong. The mantra: **"Show the gap, don't just name it."** ## Workflow ### Step 1: Collect the Raw Material Gather what you'll evaluate: ``` - The original user request (read back from conversation) - Your final response/output (the deliverable) - Any tool outputs that verify correctness (test results, exit codes, lint output) - Any user feedback received during the task (corrections, "try again", "that's not right") ``` ### Step 2: Score Each Axis Independently Work through the 5 axes one at a time. For each: 1. Read the axis question 2. Find evidence (or lack of evidence) in the output 3. Assign a score 1-5 4. If score < 5, write a one-sentence improvement note citing the gap Do NOT average the scores in your head first and then work backwards. Score each axis fresh. ### Step 3: Produce the Evaluation Report Use the template from `templates/evaluation-report.md`. The report must include: ``` - One-line summary - 5-axis scorecard (score + evidence per axis) - Overall score (simple average, rounded to 1 decimal) - 1-3 specific improvements ranked by impact - Self-check: "Would the user agree with this assessment?" ``` ### Step 4: Apply the Improvement If any axis scored 3 or below: 1. State what you would do differently 2. If the gap is fixable in < 30 seconds (missing link, unclear phrasing), fix it now 3. If the gap requires rework, flag it explicitly: "This axis scored [reason] because [evidence]. Re-running with [specific fix] would likely raise it to [score]." ## Code Examples ### Example: Good Evaluation (Score 4+) ``` Task: Add retry logic to HTTP client Scorecard: Accuracy: 5 — All API calls correct. Verified: retries use exponential backoff. No hallucinated methods. Completeness: 4 — Covered happy path + 3 error cases. Missing: timeout handling for hung connections. Clarity: 5 — Code comments explain backoff formula. PR description links to incident that motivated this. Actionability:5 — Single merge. No follow-up tasks. Tests pass. Conciseness: 4 — 47 lines total. The retry loop could be extracted into a helper to drop ~8 lines. Overall: 4.6 — One gap (timeout handling). Fix before merging. ``` ### Example: Weak Evaluation (Score 2-3) ``` Task: Add retry logic to HTTP client Scorecard: Accuracy: 2 — Used urllib3 which doesn't match our httpx-based codebase. Wrong library. Completeness: 3 — Works for GET. POST/PUT not handled (user said "all HTTP requests"). Clarity: 4 — Code is readable. Good variable names. Actionability:2 — "Add tests" mentioned but no test file created. User has to write tests before merging. Conciseness: 3 — 120 lines. The retry config is duplicated in 3 places instead of one shared RetryConfig object. Overall: 2.8 — Wrong library used. Needs httpx rewrite. Fix accuracy first (switch to httpx), then extend to all HTTP methods, then consolidate config. ``` ## Anti-Patterns ### "Everything is a 5" ``` FAIL: Accuracy: 5 — All good. Completeness: 5 — Everything covered. Clarity: 5 — Clear. ``` No evidence cited. This is self-congratulation, not evaluation. A real 5 requires proving there's nothing to improve. ### Over-penalizing for scope creep ``` FAIL: Completeness: 2 — Didn't handle WebSocket connections or gRPC streaming (user didn't ask for these) ``` Only evaluate against what the user actually requested, not what you could have additionally built. ### Using the evaluation to re-litigate ``` [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: agent-self-evaluation, non-trivial, self-rates, 1-5, after, completing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team, agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `agent-self-evaluation`
- `non-trivial`
- `self-rates`
- `1-5`
- `after`
- `completing`
- `task`
- `output`
- `axes`
- `accuracy`
- `completeness`
- `clarity`
- `actionability`
- `conciseness`

### Invocation

```bash
nexus ask "<task>" --role agent-self-evaluation
nexus prompt --role agent-self-evaluation
nexus team role agent-self-evaluation
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `agent-self-evaluation` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `non-trivial` | shapes design decisions in skills | configuration diff and validation output |
| `self-rates` | shapes design decisions in skills | test report and reviewer sign-off |
| `1-5` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `after` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `completing` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `task` | must be verified before promotion to production | configuration diff and validation output |
| `output` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected agent-self-evaluation, non-trivial, self-rates surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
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
Primary teams: ai-ml-engineering-team, agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role agent-self-evaluation` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as agent-self-evaluation. Review the current state of agent-self-evaluation and list the top three risks ordered by task success.

Act as agent-self-evaluation. Produce a reversible plan to improve non-trivial with explicit verification commands and a rollback path.

Act as agent-self-evaluation. Explain to a newcomer in Bangla and English why self-rates matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising agent-self-evaluation without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "agent-self-evaluation"
nexus vault bundle "agent-self-evaluation"
nexus routelearn record --task "..." --predicted general --actual agent-self-evaluation
nexus timeline add --role agent-self-evaluation --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `agent-self-evaluation` | design constraint | `agent-self-evaluation` |
| `non-trivial` | review criterion | `agent-self-evaluation` |
| `self-rates` | core concept to verify | `agent-self-evaluation` |
| `1-5` | review criterion | `agent-self-evaluation` |
| `after` | review criterion | `agent-self-evaluation` |
| `completing` | review criterion | `agent-self-evaluation` |
| `task` | core concept to verify | `agent-self-evaluation` |
| `output` | design constraint | `agent-self-evaluation` |

### Search this handbook with the local vault

```bash
nexus vault search "agent-self-evaluation" --prefix playbooks/roles
nexus vault bundle "agent-self-evaluation agent-self-evaluation"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
