# team-agent-orchestration

> Role ID: `team-agent-orchestration` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Run team-based orchestration for agent squads: work items with owners and scope, agent Kanban state, branch isolation, control pane visibility, and merge gates. Use when coordinating multiple agents in parallel across branches or worktrees — multi-agent fan-out, agent Kanban, squad coordination, or merging agent output into one product. # Team Agent Orchestration Use this skill when agents are being managed like a team rather than a single assistant. The purpose is to make team-based orchestration reliable: clear work items, explicit ownership, agent Kanban state, branch isolation, control pane visibility, and merge gates. ## When To Activate - The task spans multiple agents, tools, harnesses, branches, or worktrees. - The user mentions team orchestration, agent Kanban, squad, conductor, control pane, manager, desktop app, Zellij, tmux, Hermes, Devin, Codex, Claude Code, or multi-agent work. - A project needs shared workflow state across people and agents. - Existing agent fan-out is producing output but not mergeable product. ## Operating Model Treat every agent as a teammate with a narrow contract: - **Owner**: the person or agent accountable for the work item. - **Scope**: files, branch, tool surface, and forbidden areas. - **State**: backlog, ready, running, review, blocked, merged, or archived. - **Evidence**: tests, screenshots, logs, review notes, or eval reports. - **Merge gate**: the exact condition that allows integration. ## Agent Kanban Use agent Kanban when work must be visible across sessions. | Column | Meaning | Exit Criteria | | --- | --- | --- | | Backlog | Candidate work item, not yet shaped | Acceptance criteria written | | Ready | Shaped and assignable | Owner and branch/worktree assigned | | Running | Agent is actively working | Handoff artifact and changed files exist | | Review | Work is complete but not merged | Tests, diff review, and risk check pass | | Blocked | Needs external input or failed gate | Blocker has owner and next action | | Merged | Integrated into mainline | PR merged or local main updated | | Archived | No longer relevant | Reason recorded | Each card should fit this schema: ```json { "id": "agent-card-001", "title": "Build dynamic workflow skill", "owner": "codex", "state": "running", "branch": "product/dynamic-workflow-team-orchestration", "worktree": ".", "acceptance": [ "Skill exists", "Tests cover required concepts", "Content artifact contains video and article angles" ], "merge_gate": "lint, focused tests, and catalog check pass", "handoff": "path/to/handoff.md" } ``` ## Team-Based Orchestration Flow 1. **Shape the board**: convert fuzzy ambition into work items with owners and merge gates. 2. **Pick execution mode**: single-agent, dynamic workflow mode, dmux/tmux, worktree fan-out, or external desktop orchestrator. 3. **Assign boundaries**: one owner per card, clear file scope, and no overlapping writes without an integrator. 4. **Run agents**: each agent writes evidence and handoff notes, not just code. 5. **Review in sequence**: tests first, then diff review, then security/risk checks, then content/product polish. 6. **Merge deliberately**: one integrator resolves conflicts and updates the control pane or status artifact. 7. **Extract reusable skill**: if the card pattern repeats, promote it into `skills/`. ## Control Pane Requirements A useful control pane for team orchestration should show: - Active work items and their agent Kanban state. - Owner, harness, branch, worktree, and last heartbeat. - Links to handoff artifacts, tests, screenshots, and PRs. - Blockers grouped by owner and unblock action. - Merge readiness by gate, not vibes. - Reusable workflow candidates that should become shared skills. Do not add more automation until the operator can answer: who owns this, what changed, what gate failed, and what can safely merge? ## Dynamic Workflow Compatibility When a card needs dynamic workflow mode: - Put the task-local harness under the card owner. - Store inputs and outputs on the card. - Require an eval before moving from Running to Review. - Promote the harness to a shared skill only after repeat use. ## Failure Modes To Watch - **Agent soup**: many agents running, no owner or merge gate. - **Invisible work**: useful output exists only in a chat transcript. - **Board theater**: a Kanban board exists but cards have no acceptance criteria. - **Overlapping writes**: parallel agents edit the same files without worktrees. - **No product artifact**: the process produces docs but no runnable or publishable surface. ## Output Standard Finish each orchestration pass with: - Board/card changes. - Merged or pending branches. - Tests and eval evidence. - Blockers with owner and next action. - New shared skill candidates.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: team-agent-orchestration, team-based, multi-agent, fan-out, run, orchestration।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `team-agent-orchestration`
- `team-based`
- `multi-agent`
- `fan-out`
- `run`
- `orchestration`
- `squads`
- `work`
- `items`
- `owners`
- `scope`
- `kanban`
- `state`
- `branch`

### Invocation

```bash
nexus ask "<task>" --role team-agent-orchestration
nexus prompt --role team-agent-orchestration
nexus team role team-agent-orchestration
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `team-agent-orchestration` | shapes design decisions in skills | audit log or reproducible transcript |
| `team-based` | a common source of silent regressions when changed | documented decision record |
| `multi-agent` | must be verified before promotion to production | test report and reviewer sign-off |
| `fan-out` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `run` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `orchestration` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `squads` | shapes design decisions in skills | audit log or reproducible transcript |
| `work` | must be verified before promotion to production | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected team-agent-orchestration, team-based, multi-agent surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | within the team's error budget and SLO |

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
| Root cause crosses domain boundaries | `nexus teams role team-agent-orchestration` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as team-agent-orchestration. Review the current state of team-agent-orchestration and list the top three risks ordered by task success.

Act as team-agent-orchestration. Produce a reversible plan to improve team-based with explicit verification commands and a rollback path.

Act as team-agent-orchestration. Explain to a newcomer in Bangla and English why multi-agent matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising team-agent-orchestration without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "team-agent-orchestration"
nexus vault bundle "team-agent-orchestration"
nexus routelearn record --task "..." --predicted general --actual team-agent-orchestration
nexus timeline add --role team-agent-orchestration --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `team-agent-orchestration` | review criterion | `team-agent-orchestration` |
| `team-based` | design constraint | `team-agent-orchestration` |
| `multi-agent` | core concept to verify | `team-agent-orchestration` |
| `fan-out` | core concept to verify | `team-agent-orchestration` |
| `run` | operational boundary | `team-agent-orchestration` |
| `orchestration` | measurement surface | `team-agent-orchestration` |
| `squads` | measurement surface | `team-agent-orchestration` |
| `work` | review criterion | `team-agent-orchestration` |

### Search this handbook with the local vault

```bash
nexus vault search "team-agent-orchestration" --prefix playbooks/roles
nexus vault bundle "team-agent-orchestration team-agent-orchestration"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
