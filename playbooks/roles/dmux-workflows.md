# dmux-workflows

> Role ID: `dmux-workflows` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Multi-agent orchestration using dmux (tmux pane manager for AI agents). Patterns for parallel agent workflows across Claude Code, Codex, OpenCode, and other harnesses. Use when running multiple agent sessions in parallel or coordinating multi-agent development workflows. # dmux Workflows Orchestrate parallel AI agent sessions using dmux, a tmux pane manager for agent harnesses. ## When to Activate - Running multiple agent sessions in parallel - Coordinating work across Claude Code, Codex, and other harnesses - Complex tasks that benefit from divide-and-conquer parallelism - User says "run in parallel", "split this work", "use dmux", or "multi-agent" ## What is dmux dmux is a tmux-based orchestration tool that manages AI agent panes: - Press `n` to create a new pane with a prompt - Press `m` to merge pane output back to the main session - Supports: Claude Code, Codex, OpenCode, Cline, Gemini, Qwen **Install:** Install dmux from its repository after reviewing the package. See [github.com/standardagents/dmux](https://github.com/standardagents/dmux) ## Quick Start ```bash # Start dmux session dmux # Create agent panes (press 'n' in dmux, then type prompt) # Pane 1: "Implement the auth middleware in src/auth/" # Pane 2: "Write tests for the user service" # Pane 3: "Update API documentation" # Each pane runs its own agent session # Press 'm' to merge results back ``` ## Workflow Patterns ### Pattern 1: Research + Implement Split research and implementation into parallel tracks: ``` Pane 1 (Research): "Research best practices for rate limiting in Node.js. Check current libraries, compare approaches, and write findings to /tmp/rate-limit-research.md" Pane 2 (Implement): "Implement rate limiting middleware for our Express API. Start with a basic token bucket, we'll refine after research completes." # After Pane 1 completes, merge findings into Pane 2's context ``` ### Pattern 2: Multi-File Feature Parallelize work across independent files: ``` Pane 1: "Create the database schema and migrations for the billing feature" Pane 2: "Build the billing API endpoints in src/api/billing/" Pane 3: "Create the billing dashboard UI components" # Merge all, then do integration in main pane ``` ### Pattern 3: Test + Fix Loop Run tests in one pane, fix in another: ``` Pane 1 (Watcher): "Run the test suite in watch mode. When tests fail, summarize the failures." Pane 2 (Fixer): "Fix failing tests based on the error output from pane 1" ``` ### Pattern 4: Cross-Harness Use different AI tools for different tasks: ``` Pane 1 (Claude Code): "Review the security of the auth module" Pane 2 (Codex): "Refactor the utility functions for performance" Pane 3 (Claude Code): "Write E2E tests for the checkout flow" ``` ### Pattern 5: Code Review Pipeline Parallel review perspectives: ``` Pane 1: "Review src/api/ for security vulnerabilities" Pane 2: "Review src/api/ for performance issues" Pane 3: "Review src/api/ for test coverage gaps" # Merge all reviews into a single report ``` ## Best Practices 1. **Independent tasks only.** Don't parallelize tasks that depend on each other's output. 2. **Clear boundaries.** Each pane should work on distinct files or concerns. 3. **Merge strategically.** Review pane output before merging to avoid conflicts. 4. **Use git worktrees.** For file-conflict-prone work, use separate worktrees per pane. 5. **Resource awareness.** Each pane uses API tokens — keep total panes under 5-6. ## Git Worktree Integration For tasks that touch overlapping files: ```bash # Create worktrees for isolation git worktree add -b feat/auth ../feature-auth HEAD git worktree add -b feat/billing ../feature-billing HEAD # Run agents in separate worktrees # Pane 1: cd ../feature-auth && claude # Pane 2: cd ../feature-billing && claude # Merge branches when done git merge feat/auth git merge feat/billing ``` ## Complementary Tools | Tool | What It Does | When to Use | |------|-------------|-------------| | **dmux** | tmux pane management for agents | Parallel agent sessions | | **Superset** | Terminal IDE for 10+ parallel agents | Large-scale orchestration | | **Claude Code Task tool** | In-process subagent spawning | Programmatic parallelism within a session | | **Codex multi-agent** | Built-in agent roles | Codex-specific parallel work | ## ECC Helper ECC now includes a helper for external tmux-pane orchestration with separate git worktrees: ```bash node scripts/orchestrate-worktrees.js plan.json --execute ``` Example `plan.json`: ```json { "sessionName": "skill-audit", "baseRef": "HEAD", "launcherCommand": "codex exec --cwd {worktree_path} --task-file {task_file}", "workers": [ { "name": "docs-a", "task": "Fix skills 1-4 and write handoff notes." }, { "name": "docs-b", "task": "Fix skills 5-8 and write handoff notes." } ] } ``` The helper: - Creates one branch-backed git worktree per worker - Optionally overlays selected `seedPaths` from the main checkout into each worker worktree - Writes per-worker `task.md`, `handoff.md`, and `status.md` files under `.orchestration/<session>/` - Starts a tmux session with one pane per worker - Launches each worker command in its own pane - Leaves the main pane free for the orchestrator Use `seedPaths` when workers need access to dirty or untracked local files that are not yet part of `HEAD`, such as local orchestration scripts, draft plans, or docs: ```json { "sessionName": "workflow-e2e", "seedPaths": [ "scripts/orchestrate-worktrees.js", "scripts/lib/tmux-worktree-orchestrator.js", ".claude/plan/workflow-e2e-test.json" ], "launcherCommand": "bash {repo_root}/scripts/orchestrate-codex-worker.sh {task_file} {handoff_file} {status_file}", "workers": [ { "name": "seed-check", "task": "Verify seeded files are present before starting work." } ] } ``` ## Troubleshooting [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: dmux-workflows, multi-agent, orchestration, dmux, tmux, pane।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `dmux-workflows`
- `multi-agent`
- `orchestration`
- `dmux`
- `tmux`
- `pane`
- `manager`
- `patterns`
- `parallel`
- `workflows`
- `across`
- `claude`
- `code`
- `codex`

### Invocation

```bash
nexus ask "<task>" --role dmux-workflows
nexus prompt --role dmux-workflows
nexus team role dmux-workflows
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `dmux-workflows` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `multi-agent` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `orchestration` | a common source of silent regressions when changed | documented decision record |
| `dmux` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `tmux` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `pane` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `manager` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `patterns` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected dmux-workflows, multi-agent, orchestration surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role dmux-workflows` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as dmux-workflows. Review the current state of dmux-workflows and list the top three risks ordered by task success.

Act as dmux-workflows. Produce a reversible plan to improve multi-agent with explicit verification commands and a rollback path.

Act as dmux-workflows. Explain to a newcomer in Bangla and English why orchestration matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising dmux-workflows without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "dmux-workflows"
nexus vault bundle "dmux-workflows"
nexus routelearn record --task "..." --predicted general --actual dmux-workflows
nexus timeline add --role dmux-workflows --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `dmux-workflows` | core concept to verify | `dmux-workflows` |
| `multi-agent` | review criterion | `dmux-workflows` |
| `orchestration` | review criterion | `dmux-workflows` |
| `dmux` | operational boundary | `dmux-workflows` |
| `tmux` | core concept to verify | `dmux-workflows` |
| `pane` | review criterion | `dmux-workflows` |
| `manager` | measurement surface | `dmux-workflows` |
| `patterns` | measurement surface | `dmux-workflows` |

### Search this handbook with the local vault

```bash
nexus vault search "dmux-workflows" --prefix playbooks/roles
nexus vault bundle "dmux-workflows dmux-workflows"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
