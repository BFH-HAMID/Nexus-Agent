# parallel-execution-optimizer

> Role ID: `parallel-execution-optimizer` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Speed up a task by turning it into a dependency graph of parallel lanes with a lane matrix, batched reads and checks, write surfaces isolated by file, worktree, branch, or service, and a final verification table. Use when the user wants a task done much faster through parallel work, concurrent agents, batched tool calls, isolated worktrees, or many independent verification lanes without losing cor [... truncated on import] # Parallel Execution Optimizer Use this skill when speed comes from doing independent work at the same time: repo inspection, file reads, API checks, browser checks, build/test lanes, deploy readbacks, or multi-worktree implementation passes. ## Core Pattern Turn urgency into a dependency graph before acting. 1. Define the objective and done signal. 2. Split work into lanes. 3. Mark each lane as parallel, sequential, or gated. 4. Run independent reads/checks together. 5. Keep writes isolated by file, worktree, branch, service, or dataset. 6. Merge only after evidence shows the lanes are compatible. 7. End with a verification table, not a vague speed claim. ## Lane Matrix Before a large push, write a compact matrix: ```text Lane | Can run in parallel? | Write surface | Risk | Verification Repo scan | yes | none | low | rg/git status outputs Backend patch | maybe | src/api | medium | unit tests Frontend patch | maybe | app/components | medium | browser screenshot Deploy readback | after build | remote service | high | live URL + logs ``` Only run lanes in parallel when their write surfaces do not collide. ## Execution Rules - Batch file reads, searches, status checks, and metadata queries. - Use isolated worktrees for large unrelated implementation lanes. - Start long-running tests, builds, backfills, and deploys in separate sessions, then poll them deliberately. - If a lane discovers a blocker that changes the plan, pause dependent lanes and update the matrix. - Never let a background process outlive the turn unless the user explicitly asked for a continuing service. - Do not parallelize destructive commands, migrations, writes to the same table, or live customer-impacting deploys without an explicit gate. ## Output Shape Use this when reporting: ```text Parallel execution result: - Lanes run: 5 - Lanes completed: 4 - Blocked lane: deploy readback, waiting on DNS propagation - Fast path found: batched repo scan + focused tests - Verification: lint pass, unit pass, live smoke pass ``` ## Failure Modes - More concurrency that creates conflicting edits. - Benchmarking the tool instead of the task. - Treating "fast" as done before correctness is proven. - Forgetting to poll running sessions. - Hiding skipped checks behind a success summary.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: parallel-execution-optimizer, speed, task, turning, dependency, graph।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `parallel-execution-optimizer`
- `speed`
- `task`
- `turning`
- `dependency`
- `graph`
- `parallel`
- `lanes`
- `lane`
- `matrix`
- `batched`
- `reads`
- `checks`
- `write`

### Invocation

```bash
nexus ask "<task>" --role parallel-execution-optimizer
nexus prompt --role parallel-execution-optimizer
nexus team role parallel-execution-optimizer
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `parallel-execution-optimizer` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `speed` | must be verified before promotion to production | audit log or reproducible transcript |
| `task` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `turning` | shapes design decisions in skills | test report and reviewer sign-off |
| `dependency` | shapes design decisions in skills | configuration diff and validation output |
| `graph` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `parallel` | must be verified before promotion to production | audit log or reproducible transcript |
| `lanes` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected parallel-execution-optimizer, speed, task surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | no regression versus the established baseline |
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
| Root cause crosses domain boundaries | `nexus teams role parallel-execution-optimizer` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as parallel-execution-optimizer. Review the current state of parallel-execution-optimizer and list the top three risks ordered by task success.

Act as parallel-execution-optimizer. Produce a reversible plan to improve speed with explicit verification commands and a rollback path.

Act as parallel-execution-optimizer. Explain to a newcomer in Bangla and English why task matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising parallel-execution-optimizer without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "parallel-execution-optimizer"
nexus vault bundle "parallel-execution-optimizer"
nexus routelearn record --task "..." --predicted general --actual parallel-execution-optimizer
nexus timeline add --role parallel-execution-optimizer --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `parallel-execution-optimizer` | operational boundary | `parallel-execution-optimizer` |
| `speed` | design constraint | `parallel-execution-optimizer` |
| `task` | operational boundary | `parallel-execution-optimizer` |
| `turning` | measurement surface | `parallel-execution-optimizer` |
| `dependency` | core concept to verify | `parallel-execution-optimizer` |
| `graph` | design constraint | `parallel-execution-optimizer` |
| `parallel` | design constraint | `parallel-execution-optimizer` |
| `lanes` | review criterion | `parallel-execution-optimizer` |

### Search this handbook with the local vault

```bash
nexus vault search "parallel-execution-optimizer" --prefix playbooks/roles
nexus vault bundle "parallel-execution-optimizer parallel-execution-optimizer"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
