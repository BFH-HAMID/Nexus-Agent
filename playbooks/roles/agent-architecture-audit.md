# agent-architecture-audit

> Role ID: `agent-architecture-audit` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Full-stack diagnostic for agent and LLM applications. Audits the 12-layer agent stack for wrapper regression, memory pollution, tool discipline failures, hidden repair loops, and rendering corruption. Produces severity-ranked findings with code-first fixes. Essential for developers building agent applications, autonomous loops, or any LLM-powered feature. Use when an agent or LLM feature misbehave [... truncated on import] # Agent Architecture Audit A diagnostic workflow for agent systems that hide failures behind wrapper layers, stale memory, retry loops, or transport/rendering mutations. ## When to Activate **MANDATORY for:** - Releasing any agent or LLM-powered application to production - Shipping features with tool calling, memory, or multi-step workflows - Agent behavior degrades after adding wrapper layers - User reports "the agent is getting worse" or "tools are flaky" - Same model works in playground but breaks inside your wrapper - Debugging agent behavior for more than 15 minutes without finding root cause **Especially critical when:** - You've added new prompt layers, tool definitions, or memory systems - Different agents in your system behave inconsistently - The model was fine yesterday but is hallucinating today - You suspect hidden repair/retry loops silently mutating responses **Do not use for:** - General code debugging — use `agent-introspection-debugging` - Code review — use language-specific reviewer agents - Security scanning — use `security-review` or `security-review/scan` - Agent performance benchmarking — use `agent-eval` - Writing new features — use the appropriate workflow skill ## The 12-Layer Stack Every agent system has these layers. Any of them can corrupt the answer: | # | Layer | What Goes Wrong | |---|-------|----------------| | 1 | System prompt | Conflicting instructions, instruction bloat | | 2 | Session history | Stale context injection from previous turns | | 3 | Long-term memory | Pollution across sessions, old topics in new conversations | | 4 | Distillation | Compressed artifacts re-entering as pseudo-facts | | 5 | Active recall | Redundant re-summary layers wasting context | | 6 | Tool selection | Wrong tool routing, model skips required tools | | 7 | Tool execution | Hallucinated execution — claims to call but doesn't | | 8 | Tool interpretation | Misread or ignored tool output | | 9 | Answer shaping | Format corruption in final response | | 10 | Platform rendering | Transport-layer mutation (UI, API, CLI mutates valid answers) | | 11 | Hidden repair loops | Silent fallback/retry agents running second LLM pass | | 12 | Persistence | Expired state or cached artifacts reused as live evidence | ## Common Failure Patterns ### 1. Wrapper Regression The base model produces correct answers, but the wrapper layers make it worse. **Symptoms:** - Model works fine in playground or direct API call, breaks in your agent - Added a new prompt layer, existing behavior degraded - Agent sounds confident but is confidently wrong - "It was working before the last update" ### 2. Memory Contamination Old topics leak into new conversations through history, memory retrieval, or distillation. **Symptoms:** - Agent brings up unrelated past topics - User corrections don't stick (old memory overwrites new) - Same-session artifacts re-enter as pseudo-facts - Memory grows without bound, degrading response quality over time ### 3. Tool Discipline Failure Tools are declared in the prompt but not enforced in code. The model skips them or hallucinates execution. **Symptoms:** - "Must use tool X" in prompt, but model answers without calling it - Tool results look correct but were never actually executed - Different tools fight over the same responsibility - Model uses tool when it shouldn't, or skips it when it must ### 4. Rendering/Transport Corruption The agent's internal answer is correct, but the platform layer mutates it during delivery. **Symptoms:** - Logs show correct answer, user sees broken output - Markdown rendering, JSON parsing, or streaming fragments corrupt valid responses - Hidden fallback agent quietly replaces the answer before delivery - Output differs between terminal and UI ### 5. Hidden Agent Layers Silent repair, retry, summarization, or recall agents run without explicit contracts. **Symptoms:** - Output changes between internal generation and user delivery - "Auto-fix" loops run a second LLM pass the user doesn't know about - Multiple agents modify the same output without coordination - Answers get "smoothed" or "corrected" by invisible layers ## Audit Workflow ### Phase 1: Scope Define what you're auditing: - **Target system** — what agent application? - **Entrypoints** — how do users interact with it? - **Model stack** — which LLM(s) and providers? - **Symptoms** — what does the user report? - **Time window** — when did it start? - **Layers to audit** — which of the 12 layers apply? ### Phase 2: Evidence Collection Gather evidence from the codebase: - **Source code** — agent loop, tool router, memory admission, prompt assembly - **Logs** — historical session traces, tool call records - **Config** — prompt templates, tool schemas, provider settings - **Memory files** — SOPs, knowledge bases, session archives Use `rg` to search for anti-patterns: ```bash # Tool requirements expressed only in prompt text (not code) rg "must.*tool|必须.*工具|required.*call" --type md # Tool execution without validation rg "tool_call|toolCall|tool_use" --type py --type ts # Hidden LLM calls outside main agent loop rg "completion|chat\.create|messages\.create|llm\.invoke" # Memory admission without user-correction priority rg "memory.*admit|long.*term.*update|persist.*memory" --type py --type ts # Fallback loops that run additional LLM calls rg "fallback|retry.*llm|repair.*prompt|re-?prompt" --type py --type ts # Silent output mutation rg "mutate|rewrite.*response|transform.*output|shap" --type py --type ts ``` [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: agent-architecture-audit, full-stack, 12-layer, severity-ranked, code-first, llm-powered।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team, agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `agent-architecture-audit`
- `full-stack`
- `12-layer`
- `severity-ranked`
- `code-first`
- `llm-powered`
- `diagnostic`
- `applications`
- `audits`
- `stack`
- `wrapper`
- `regression`
- `memory`
- `pollution`

### Invocation

```bash
nexus ask "<task>" --role agent-architecture-audit
nexus prompt --role agent-architecture-audit
nexus team role agent-architecture-audit
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `agent-architecture-audit` | a common source of silent regressions when changed | documented decision record |
| `full-stack` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `12-layer` | shapes design decisions in skills | configuration diff and validation output |
| `severity-ranked` | shapes design decisions in skills | test report and reviewer sign-off |
| `code-first` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `llm-powered` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `diagnostic` | shapes design decisions in skills | configuration diff and validation output |
| `applications` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected agent-architecture-audit, full-stack, 12-layer surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when an irreversible action is requested without approval.
Primary teams: ai-ml-engineering-team, agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role agent-architecture-audit` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as agent-architecture-audit. Review the current state of agent-architecture-audit and list the top three risks ordered by task success.

Act as agent-architecture-audit. Produce a reversible plan to improve full-stack with explicit verification commands and a rollback path.

Act as agent-architecture-audit. Explain to a newcomer in Bangla and English why 12-layer matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising agent-architecture-audit without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "agent-architecture-audit"
nexus vault bundle "agent-architecture-audit"
nexus routelearn record --task "..." --predicted general --actual agent-architecture-audit
nexus timeline add --role agent-architecture-audit --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `agent-architecture-audit` | review criterion | `agent-architecture-audit` |
| `full-stack` | operational boundary | `agent-architecture-audit` |
| `12-layer` | operational boundary | `agent-architecture-audit` |
| `severity-ranked` | design constraint | `agent-architecture-audit` |
| `code-first` | operational boundary | `agent-architecture-audit` |
| `llm-powered` | design constraint | `agent-architecture-audit` |
| `diagnostic` | review criterion | `agent-architecture-audit` |
| `applications` | design constraint | `agent-architecture-audit` |

### Search this handbook with the local vault

```bash
nexus vault search "agent-architecture-audit" --prefix playbooks/roles
nexus vault bundle "agent-architecture-audit agent-architecture-audit"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
