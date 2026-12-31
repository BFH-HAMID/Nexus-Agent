# dynamic-workflow-mode

> Role ID: `dynamic-workflow-mode` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Design task-local harnesses, eval gates, and reusable skill extraction for Claude dynamic workflow mode and other adaptive agent harnesses. Use when building a task-local harness, adding eval gates, or extracting a reusable skill from ad-hoc work. # Dynamic Workflow Mode Use this skill when a coding agent can generate or adapt a task-local harness instead of only following a static command flow. The goal is to turn dynamic workflow mode into a disciplined system: temporary harnesses for one-off work, shared skill extraction for repeated work, and observable control pane checkpoints for teams. ## When To Activate - The user mentions dynamic workflows, custom harnesses, harness-per-task, adaptive workflows, or Claude Code dynamic workflow mode. - A task needs a custom loop, evaluator, crawler, fixture generator, watcher, or local dashboard. - Multiple agents need the same repeatable process but the process is not yet captured as a shared skill. - A workflow needs durable handoff artifacts, eval evidence, or operator approval before merge. ## Core Contract Dynamic workflow mode should produce a task-local harness only when the harness is cheaper and safer than manually driving the same steps. The harness must have: - **Objective**: the outcome it owns and the outcome it explicitly does not own. - **Inputs**: files, URLs, prompts, data sources, credentials policy, and user-provided constraints. - **Outputs**: commits, reports, screenshots, status files, or control pane snapshots. - **Eval**: at least one pass/fail check tied to the task, not only "it ran". - **Handoff**: a short artifact that tells the next operator what happened, what is blocked, and how to resume. ## Dynamic Harness Decision Tree 1. **One-shot task**: keep it inline. Do not invent a harness. 2. **Repeated task with changing inputs**: create a task-local harness and keep it under a temp or project-local working area. 3. **Repeated task across teammates or repos**: extract the pattern into a shared skill. 4. **Task with external state, queueing, or approvals**: add control pane visibility before adding more automation. 5. **Task with safety risk**: add an eval gate and a human merge gate before autonomous execution. ## Task-Local Harness Template Use this structure before writing code: ```markdown # Dynamic Workflow Harness Objective: - Ship: - Do not ship: Inputs: - Repo or workspace: - External systems: - Credentials policy: Loop: 1. Discover current state. 2. Generate or update the smallest useful artifact. 3. Run eval checks. 4. Record status and handoff. 5. Stop on failed gate, unclear ownership, or unsafe external action. Eval: - Command: - Expected pass signal: - Failure owner: Handoff: - Status: - Evidence: - Next action: ``` ## Shared Skill Extraction Promote a task-local harness into a shared skill only when at least two of these are true: - The same workflow appears in multiple sessions, repos, teams, or launches. - The workflow needs specific language, tool, or safety sequencing. - Failures repeat because operators skip a gate or lose context. - The workflow has a stable input/output contract. - The workflow benefits from a control pane, status board, or team handoff. When extracting, write the skill first in `skills/<name>/SKILL.md`. Add command shims only if a legacy slash-entry surface is still required. ## Control Pane Checkpoints Dynamic workflow mode becomes team-usable when it exposes state. Record these checkpoints whenever the task spans more than one session: - **Plan**: objective, owner, acceptance criteria, and risky external systems. - **Queue**: work items, assigned agent role, branch/worktree, and dependency edges. - **Run**: active harness, current loop step, recent eval result, and token/cost signal if available. - **Gate**: test results, browser screenshots, security review, and merge readiness. - **Handoff**: what is done, what failed, what needs a human decision. If the repo has ECC2 state enabled, prefer adding or reading checkpoints through the ECC control pane or state-store-backed scripts instead of scattering untracked notes. ## Eval Gates Every dynamic harness needs a task-specific eval. Pick the cheapest reliable gate: | Work Type | Eval Gate | | --- | --- | | Code feature | Focused test, lint, coverage, and one integration path | | UI/control pane | Browser smoke with screenshot and overflow/error checks | | Agent workflow | Fixture transcript or seeded work item with expected routing | | Research/content | Source-neutral brief, claim checklist, and publish-ready outline | | Integration | Dry-run command, config validation, and no-secret scan | Do not claim a dynamic workflow is reusable until the eval can be rerun by another teammate. ## Anti-Patterns - Generating scripts that hide the real decision logic from the operator. - Treating dynamic workflow mode as permission to skip tests. - Creating one-off docs when a shared skill or status artifact is the real product. - Running multiple agents without ownership, merge gate, or conflict policy. - Letting raw private research data leak into public docs. ## Output Standard Finish with: - The harness or skill path. - The eval commands and results. - The control pane or handoff artifact path. - The next reusable extraction candidate.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: dynamic-workflow-mode, task-local, ad-hoc, design, harnesses, eval।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `dynamic-workflow-mode`
- `task-local`
- `ad-hoc`
- `design`
- `harnesses`
- `eval`
- `gates`
- `reusable`
- `extraction`
- `claude`
- `dynamic`
- `workflow`
- `mode`
- `adaptive`

### Invocation

```bash
nexus ask "<task>" --role dynamic-workflow-mode
nexus prompt --role dynamic-workflow-mode
nexus team role dynamic-workflow-mode
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `dynamic-workflow-mode` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `task-local` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `ad-hoc` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `design` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `harnesses` | provides a measurable signal for acceptance criteria | documented decision record |
| `eval` | must be verified before promotion to production | audit log or reproducible transcript |
| `gates` | shapes design decisions in skills | test report and reviewer sign-off |
| `reusable` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected dynamic-workflow-mode, task-local, ad-hoc surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when an assumption fails verification twice.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role dynamic-workflow-mode` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as dynamic-workflow-mode. Review the current state of dynamic-workflow-mode and list the top three risks ordered by task success.

Act as dynamic-workflow-mode. Produce a reversible plan to improve task-local with explicit verification commands and a rollback path.

Act as dynamic-workflow-mode. Explain to a newcomer in Bangla and English why ad-hoc matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising dynamic-workflow-mode without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "dynamic-workflow-mode"
nexus vault bundle "dynamic-workflow-mode"
nexus routelearn record --task "..." --predicted general --actual dynamic-workflow-mode
nexus timeline add --role dynamic-workflow-mode --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `dynamic-workflow-mode` | review criterion | `dynamic-workflow-mode` |
| `task-local` | review criterion | `dynamic-workflow-mode` |
| `ad-hoc` | design constraint | `dynamic-workflow-mode` |
| `design` | review criterion | `dynamic-workflow-mode` |
| `harnesses` | operational boundary | `dynamic-workflow-mode` |
| `eval` | review criterion | `dynamic-workflow-mode` |
| `gates` | measurement surface | `dynamic-workflow-mode` |
| `reusable` | measurement surface | `dynamic-workflow-mode` |

### Search this handbook with the local vault

```bash
nexus vault search "dynamic-workflow-mode" --prefix playbooks/roles
nexus vault bundle "dynamic-workflow-mode dynamic-workflow-mode"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
