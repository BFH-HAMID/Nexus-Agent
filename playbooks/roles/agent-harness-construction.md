# agent-harness-construction

> Role ID: `agent-harness-construction` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Design and optimize AI agent action spaces, tool definitions, and observation formatting for higher completion rates. Use when defining or revising an agent's tool set, action space, or observation format. # Agent Harness Construction Use this skill when you are improving how an agent plans, calls tools, recovers from errors, and converges on completion. ## Core Model Agent output quality is constrained by: 1. Action space quality 2. Observation quality 3. Recovery quality 4. Context budget quality ## Action Space Design 1. Use stable, explicit tool names. 2. Keep inputs schema-first and narrow. 3. Return deterministic output shapes. 4. Avoid catch-all tools unless isolation is impossible. ## Granularity Rules - Use micro-tools for high-risk operations (deploy, migration, permissions). - Use medium tools for common edit/read/search loops. - Use macro-tools only when round-trip overhead is the dominant cost. ## Observation Design Every tool response should include: - `status`: success|warning|error - `summary`: one-line result - `next_actions`: actionable follow-ups - `artifacts`: file paths / IDs ## Error Recovery Contract For every error path, include: - root cause hint - safe retry instruction - explicit stop condition ## Context Budgeting 1. Keep system prompt minimal and invariant. 2. Move large guidance into skills loaded on demand. 3. Prefer references to files over inlining long documents. 4. Compact at phase boundaries, not arbitrary token thresholds. ## Architecture Pattern Guidance - ReAct: best for exploratory tasks with uncertain path. - Function-calling: best for structured deterministic flows. - Hybrid (recommended): ReAct planning + typed tool execution. ## Benchmarking Track: - completion rate - retries per task - pass@1 and pass@3 - cost per successful task ## Anti-Patterns - Too many tools with overlapping semantics. - Opaque tool output with no recovery hints. - Error-only output without next steps. - Context overloading with irrelevant references.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: agent-harness-construction, design, optimize, action, spaces, definitions।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `agent-harness-construction`
- `design`
- `optimize`
- `action`
- `spaces`
- `definitions`
- `observation`
- `formatting`
- `higher`
- `completion`
- `rates`
- `defining`
- `revising`
- `set`

### Invocation

```bash
nexus ask "<task>" --role agent-harness-construction
nexus prompt --role agent-harness-construction
nexus team role agent-harness-construction
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `agent-harness-construction` | shapes design decisions in skills | audit log or reproducible transcript |
| `design` | must be verified before promotion to production | documented decision record |
| `optimize` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `action` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `spaces` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `definitions` | provides a measurable signal for acceptance criteria | documented decision record |
| `observation` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `formatting` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected agent-harness-construction, design, optimize surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when an assumption fails verification twice.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role agent-harness-construction` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as agent-harness-construction. Review the current state of agent-harness-construction and list the top three risks ordered by task success.

Act as agent-harness-construction. Produce a reversible plan to improve design with explicit verification commands and a rollback path.

Act as agent-harness-construction. Explain to a newcomer in Bangla and English why optimize matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising agent-harness-construction without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "agent-harness-construction"
nexus vault bundle "agent-harness-construction"
nexus routelearn record --task "..." --predicted general --actual agent-harness-construction
nexus timeline add --role agent-harness-construction --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `agent-harness-construction` | review criterion | `agent-harness-construction` |
| `design` | measurement surface | `agent-harness-construction` |
| `optimize` | measurement surface | `agent-harness-construction` |
| `action` | measurement surface | `agent-harness-construction` |
| `spaces` | operational boundary | `agent-harness-construction` |
| `definitions` | core concept to verify | `agent-harness-construction` |
| `observation` | operational boundary | `agent-harness-construction` |
| `formatting` | review criterion | `agent-harness-construction` |

### Search this handbook with the local vault

```bash
nexus vault search "agent-harness-construction" --prefix playbooks/roles
nexus vault bundle "agent-harness-construction agent-harness-construction"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
