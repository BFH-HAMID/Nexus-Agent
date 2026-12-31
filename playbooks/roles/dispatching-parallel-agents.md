# dispatching-parallel-agents

> Role ID: `dispatching-parallel-agents` · Category: `skills` · Agent: `default` · Source: `superpowers.yaml`

## 1. Mission

Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies # Dispatching Parallel Agents ## Overview You delegate tasks to specialized agents with isolated context. By precisely crafting their instructions and context, you ensure they stay focused and succeed at their task. They should never inherit your session's context or history — you construct exactly what they need. This also preserves your own context for coordination work. When you have multiple unrelated failures (different test files, different subsystems, different bugs), investigating them sequentially wastes time. Each investigation is independent and can happen in parallel. **Core principle:** Dispatch one agent per independent problem domain. Let them work concurrently. ## When to Use ```dot digraph when_to_use { "Multiple failures?" [shape=diamond]; "Are they independent?" [shape=diamond]; "Single agent investigates all" [shape=box]; "One agent per problem domain" [shape=box]; "Can they work in parallel?" [shape=diamond]; "Sequential agents" [shape=box]; "Parallel dispatch" [shape=box]; "Multiple failures?" -> "Are they independent?" [label="yes"]; "Are they independent?" -> "Single agent investigates all" [label="no - related"]; "Are they independent?" -> "Can they work in parallel?" [label="yes"]; "Can they work in parallel?" -> "Parallel dispatch" [label="yes"]; "Can they work in parallel?" -> "Sequential agents" [label="no - shared state"]; } ``` **Use when:** - 3+ test files failing with different root causes - Multiple subsystems broken independently - Each problem can be understood without context from others - No shared state between investigations **Don't use when:** - Failures are related (fix one might fix others) - Need to understand full system state - Agents would interfere with each other ## The Pattern ### 1. Identify Independent Domains Group failures by what's broken: - File A tests: Tool approval flow - File B tests: Batch completion behavior - File C tests: Abort functionality Each domain is independent - fixing tool approval doesn't affect abort tests. ### 2. Create Focused Agent Tasks Each agent gets: - **Specific scope:** One test file or subsystem - **Clear goal:** Make these tests pass - **Constraints:** Don't change other code - **Expected output:** Summary of what you found and fixed ### 3. Dispatch in Parallel Issue all three subagent dispatches in the same response — they run in parallel: ```text Subagent (general-purpose): "Fix agent-tool-abort.test.ts failures" Subagent (general-purpose): "Fix batch-completion-behavior.test.ts failures" Subagent (general-purpose): "Fix tool-approval-race-conditions.test.ts failures" # All three run concurrently. ``` Multiple dispatch calls in one response = parallel execution. One per response = sequential. ### 4. Review and Integrate When agents return: - Read each summary - Verify fixes don't conflict - Run full test suite - Integrate all changes ## Agent Prompt Structure Good agent prompts are: 1. **Focused** - One clear problem domain 2. **Self-contained** - All context needed to understand the problem 3. **Specific about output** - What should the agent return? ```markdown Fix the 3 failing tests in src/agents/agent-tool-abort.test.ts: 1. "should abort tool with partial output capture" - expects 'interrupted at' in message 2. "should handle mixed completed and aborted tools" - fast tool aborted instead of completed 3. "should properly track pendingToolCount" - expects 3 results but gets 0 These are timing/race condition issues. Your task: 1. Read the test file and understand what each test verifies 2. Identify root cause - timing issues or actual bugs? 3. Fix by: - Replacing arbitrary timeouts with event-based waiting - Fixing bugs in abort implementation if found - Adjusting test expectations if testing changed behavior Do NOT just increase timeouts - find the real issue. Return: Summary of what you found and what you fixed. ``` ## Common Mistakes **❌ Too broad:** "Fix all the tests" - agent gets lost **✅ Specific:** "Fix agent-tool-abort.test.ts" - focused scope **❌ No context:** "Fix the race condition" - agent doesn't know where **✅ Context:** Paste the error messages and test names **❌ No constraints:** Agent might refactor everything **✅ Constraints:** "Do NOT change production code" or "Fix tests only" **❌ Vague output:** "Fix it" - you don't know what changed **✅ Specific:** "Return summary of root cause and changes" ## When NOT to Use **Related failures:** Fixing one might fix others - investigate together first **Need full context:** Understanding requires seeing entire system **Exploratory debugging:** You don't know what's broken yet **Shared state:** Agents would interfere (editing same files, using same resources) ## Real Example from Session **Scenario:** 6 test failures across 3 files after major refactoring **Failures:** - agent-tool-abort.test.ts: 3 failures (timing issues) - batch-completion-behavior.test.ts: 2 failures (tools not executing) - tool-approval-race-conditions.test.ts: 1 failure (execution count = 0) **Decision:** Independent domains - abort logic separate from batch completion separate from race conditions **Dispatch:** ``` Agent 1 → Fix agent-tool-abort.test.ts Agent 2 → Fix batch-completion-behavior.test.ts Agent 3 → Fix tool-approval-race-conditions.test.ts ``` **Results:** - Agent 1: Replaced timeouts with event-based waiting - Agent 2: Fixed event structure bug (threadId in wrong place) - Agent 3: Added wait for async tool execution to complete **Integration:** All fixes independent, no conflicts, full suite green ## Verification After agents return: 1. **Review each summary** - Understand what changed 2. **Check for conflicts** - Did agents edit same code? 3. **Run full suite** - Verify all fixes work together 4. **Spot check** - Agents can make systematic errors

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: dispatching-parallel-agents, facing, independent, tasks, worked, without।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team, dev-workflow-superpowers-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `dispatching-parallel-agents`
- `facing`
- `independent`
- `tasks`
- `worked`
- `without`
- `shared`
- `state`
- `sequential`
- `dependencies`
- `facing independent`
- `independent tasks`
- `tasks worked`
- `worked without`

### Invocation

```bash
nexus ask "<task>" --role dispatching-parallel-agents
nexus prompt --role dispatching-parallel-agents
nexus team role dispatching-parallel-agents
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `dispatching-parallel-agents` | must be verified before promotion to production | configuration diff and validation output |
| `facing` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `independent` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `tasks` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `worked` | must be verified before promotion to production | configuration diff and validation output |
| `without` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `shared` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `state` | a common source of silent regressions when changed | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected dispatching-parallel-agents, facing, independent surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: agent-orchestration-meta-ai-team, dev-workflow-superpowers-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role dispatching-parallel-agents` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as dispatching-parallel-agents. Review the current state of dispatching-parallel-agents and list the top three risks ordered by task success.

Act as dispatching-parallel-agents. Produce a reversible plan to improve facing with explicit verification commands and a rollback path.

Act as dispatching-parallel-agents. Explain to a newcomer in Bangla and English why independent matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising dispatching-parallel-agents without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "dispatching-parallel-agents"
nexus vault bundle "dispatching-parallel-agents"
nexus routelearn record --task "..." --predicted general --actual dispatching-parallel-agents
nexus timeline add --role dispatching-parallel-agents --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `dispatching-parallel-agents` | design constraint | `dispatching-parallel-agents` |
| `facing` | review criterion | `dispatching-parallel-agents` |
| `independent` | review criterion | `dispatching-parallel-agents` |
| `tasks` | measurement surface | `dispatching-parallel-agents` |
| `worked` | core concept to verify | `dispatching-parallel-agents` |
| `without` | design constraint | `dispatching-parallel-agents` |
| `shared` | design constraint | `dispatching-parallel-agents` |
| `state` | review criterion | `dispatching-parallel-agents` |

### Search this handbook with the local vault

```bash
nexus vault search "dispatching-parallel-agents" --prefix playbooks/roles
nexus vault bundle "dispatching-parallel-agents dispatching-parallel-agents"
```

---

*Generated from the installed role definition (`superpowers.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
