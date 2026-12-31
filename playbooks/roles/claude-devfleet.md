# claude-devfleet

> Role ID: `claude-devfleet` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Orchestrate multi-agent coding tasks via Claude DevFleet — plan projects, dispatch parallel agents in isolated worktrees, monitor progress, and read structured reports. Use when dispatching parallel coding agents across isolated worktrees and tracking their reports. # Claude DevFleet Multi-Agent Orchestration ## When to Use Use this skill when you need to dispatch multiple Claude Code agents to work on coding tasks in parallel. Each agent runs in an isolated git worktree with full tooling. ## Setup The DevFleet server is a separate project, not bundled with ECC. Install and run it from its repository first: <https://github.com/LEC-AI/claude-devfleet> Then connect the running instance via MCP: ```bash claude mcp add devfleet --transport http http://localhost:18801/mcp ``` Before first use, verify the process listening on port 18801 is the DevFleet binary you installed (see SECURITY.md on localhost MCP servers). ## How It Works ``` User → "Build a REST API with auth and tests" ↓ plan_project(prompt) → project_id + mission DAG ↓ Show plan to user → get approval ↓ dispatch_mission(M1) → Agent 1 spawns in worktree ↓ M1 completes → auto-merge → auto-dispatch M2 (depends_on M1) ↓ M2 completes → auto-merge ↓ get_report(M2) → files_changed, what_done, errors, next_steps ↓ Report back to user ``` ### Tools | Tool | Purpose | |------|---------| | `plan_project(prompt)` | AI breaks a description into a project with chained missions | | `create_project(name, path?, description?)` | Create a project manually, returns `project_id` | | `create_mission(project_id, title, prompt, depends_on?, auto_dispatch?)` | Add a mission. `depends_on` is a list of mission ID strings (e.g., `["abc-123"]`). Set `auto_dispatch=true` to auto-start when deps are met. | | `dispatch_mission(mission_id, model?, max_turns?)` | Start an agent on a mission | | `cancel_mission(mission_id)` | Stop a running agent | | `wait_for_mission(mission_id, timeout_seconds?)` | Block until a mission completes (see note below) | | `get_mission_status(mission_id)` | Check mission progress without blocking | | `get_report(mission_id)` | Read structured report (files changed, tested, errors, next steps) | | `get_dashboard()` | System overview: running agents, stats, recent activity | | `list_projects()` | Browse all projects | | `list_missions(project_id, status?)` | List missions in a project | > **Note on `wait_for_mission`:** This blocks the conversation for up to `timeout_seconds` (default 600). For long-running missions, prefer polling with `get_mission_status` every 30–60 seconds instead, so the user sees progress updates. ### Workflow: Plan → Dispatch → Monitor → Report 1. **Plan**: Call `plan_project(prompt="...")` → returns `project_id` + list of missions with `depends_on` chains and `auto_dispatch=true`. 2. **Show plan**: Present mission titles, types, and dependency chain to the user. 3. **Dispatch**: Call `dispatch_mission(mission_id=<first_mission_id>)` on the root mission (empty `depends_on`). Remaining missions auto-dispatch as their dependencies complete (because `plan_project` sets `auto_dispatch=true` on them). 4. **Monitor**: Call `get_mission_status(mission_id=...)` or `get_dashboard()` to check progress. 5. **Report**: Call `get_report(mission_id=...)` when missions complete. Share highlights with the user. ### Concurrency DevFleet runs up to 3 concurrent agents by default (configurable via `DEVFLEET_MAX_AGENTS`). When all slots are full, missions with `auto_dispatch=true` queue in the mission watcher and dispatch automatically as slots free up. Check `get_dashboard()` for current slot usage. ## Examples ### Full auto: plan and launch 1. `plan_project(prompt="...")` → shows plan with missions and dependencies. 2. Dispatch the first mission (the one with empty `depends_on`). 3. Remaining missions auto-dispatch as dependencies resolve (they have `auto_dispatch=true`). 4. Report back with project ID and mission count so the user knows what was launched. 5. Poll with `get_mission_status` or `get_dashboard()` periodically until all missions reach a terminal state (`completed`, `failed`, or `cancelled`). 6. `get_report(mission_id=...)` for each terminal mission — summarize successes and call out failures with errors and next steps. ### Manual: step-by-step control 1. `create_project(name="My Project")` → returns `project_id`. 2. `create_mission(project_id=project_id, title="...", prompt="...", auto_dispatch=true)` for the first (root) mission → capture `root_mission_id`. `create_mission(project_id=project_id, title="...", prompt="...", auto_dispatch=true, depends_on=["<root_mission_id>"])` for each subsequent task. 3. `dispatch_mission(mission_id=...)` on the first mission to start the chain. 4. `get_report(mission_id=...)` when done. ### Sequential with review 1. `create_project(name="...")` → get `project_id`. 2. `create_mission(project_id=project_id, title="Implement feature", prompt="...")` → get `impl_mission_id`. 3. `dispatch_mission(mission_id=impl_mission_id)`, then poll with `get_mission_status` until complete. 4. `get_report(mission_id=impl_mission_id)` to review results. 5. `create_mission(project_id=project_id, title="Review", prompt="...", depends_on=[impl_mission_id], auto_dispatch=true)` — auto-starts since the dependency is already met. ## Guidelines - Always confirm the plan with the user before dispatching, unless they said to go ahead. - Include mission titles and IDs when reporting status. - If a mission fails, read its report before retrying. - Check `get_dashboard()` for agent slot availability before bulk dispatching. - Mission dependencies form a DAG — do not create circular dependencies. - Each agent runs in an isolated git worktree and auto-merges on completion. If a merge conflict occurs, the changes remain on the agent's worktree branch for manual resolution. [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: claude-devfleet, multi-agent, orchestrate, coding, tasks, claude।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `claude-devfleet`
- `multi-agent`
- `orchestrate`
- `coding`
- `tasks`
- `claude`
- `devfleet`
- `plan`
- `projects`
- `dispatch`
- `parallel`
- `isolated`
- `worktrees`
- `monitor`

### Invocation

```bash
nexus ask "<task>" --role claude-devfleet
nexus prompt --role claude-devfleet
nexus team role claude-devfleet
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `claude-devfleet` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `multi-agent` | a common source of silent regressions when changed | configuration diff and validation output |
| `orchestrate` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `coding` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `tasks` | shapes design decisions in skills | test report and reviewer sign-off |
| `claude` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `devfleet` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `plan` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected claude-devfleet, multi-agent, orchestrate surface and its owners.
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
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | verified both in CI and on a realistic sample |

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
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role claude-devfleet` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as claude-devfleet. Review the current state of claude-devfleet and list the top three risks ordered by task success.

Act as claude-devfleet. Produce a reversible plan to improve multi-agent with explicit verification commands and a rollback path.

Act as claude-devfleet. Explain to a newcomer in Bangla and English why orchestrate matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising claude-devfleet without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "claude-devfleet"
nexus vault bundle "claude-devfleet"
nexus routelearn record --task "..." --predicted general --actual claude-devfleet
nexus timeline add --role claude-devfleet --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `claude-devfleet` | core concept to verify | `claude-devfleet` |
| `multi-agent` | review criterion | `claude-devfleet` |
| `orchestrate` | operational boundary | `claude-devfleet` |
| `coding` | design constraint | `claude-devfleet` |
| `tasks` | measurement surface | `claude-devfleet` |
| `claude` | review criterion | `claude-devfleet` |
| `devfleet` | measurement surface | `claude-devfleet` |
| `plan` | core concept to verify | `claude-devfleet` |

### Search this handbook with the local vault

```bash
nexus vault search "claude-devfleet" --prefix playbooks/roles
nexus vault bundle "claude-devfleet claude-devfleet"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
