# blueprint

> Role ID: `blueprint` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Turn a one-line objective into a step-by-step construction plan for multi-session, multi-agent engineering projects: one-PR-sized steps with self-contained context briefs, dependency graph with parallel-step detection, adversarial review gate, and plan mutation protocol. Use when planning a large feature, refactor, or roadmap that spans multiple PRs or sessions; not for single-PR tasks or when the [... truncated on import] # Blueprint — Construction Plan Generator Turn a one-line objective into a step-by-step construction plan that any coding agent can execute cold. ## When to Use - Breaking a large feature into multiple PRs with clear dependency order - Planning a refactor or migration that spans multiple sessions - Coordinating parallel workstreams across sub-agents - Any task where context loss between sessions would cause rework **Do not use** for tasks completable in a single PR, fewer than 3 tool calls, or when the user says "just do it." ## How It Works Blueprint runs a 5-phase pipeline: 1. **Research** — Pre-flight checks (git, gh auth, remote, default branch), then reads project structure, existing plans, and memory files to gather context. 2. **Design** — Breaks the objective into one-PR-sized steps (3–12 typical). Assigns dependency edges, parallel/serial ordering, model tier (strongest vs default), and rollback strategy per step. 3. **Draft** — Writes a self-contained Markdown plan file to `plans/`. Every step includes a context brief, task list, verification commands, and exit criteria — so a fresh agent can execute any step without reading prior steps. 4. **Review** — Delegates adversarial review to a strongest-model sub-agent (e.g., Opus) against a checklist and anti-pattern catalog. Fixes all critical findings before finalizing. 5. **Register** — Saves the plan, updates memory index, and presents the step count and parallelism summary to the user. Blueprint detects git/gh availability automatically. With git + GitHub CLI, it generates full branch/PR/CI workflow plans. Without them, it switches to direct mode (edit-in-place, no branches). ## Examples ### Basic usage ``` /blueprint myapp "migrate database to PostgreSQL" ``` Produces `plans/myapp-migrate-database-to-postgresql.md` with steps like: - Step 1: Add PostgreSQL driver and connection config - Step 2: Create migration scripts for each table - Step 3: Update repository layer to use new driver - Step 4: Add integration tests against PostgreSQL - Step 5: Remove old database code and config ### Multi-agent project ``` /blueprint chatbot "extract LLM providers into a plugin system" ``` Produces a plan with parallel steps where possible (e.g., "implement Anthropic plugin" and "implement OpenAI plugin" run in parallel after the plugin interface step is done), model tier assignments (strongest for the interface design step, default for implementation), and invariants verified after every step (e.g., "all existing tests pass", "no provider imports in core"). ## Key Features - **Cold-start execution** — Every step includes a self-contained context brief. No prior context needed. - **Adversarial review gate** — Every plan is reviewed by a strongest-model sub-agent against a checklist covering completeness, dependency correctness, and anti-pattern detection. - **Branch/PR/CI workflow** — Built into every step. Degrades gracefully to direct mode when git/gh is absent. - **Parallel step detection** — Dependency graph identifies steps with no shared files or output dependencies. - **Plan mutation protocol** — Steps can be split, inserted, skipped, reordered, or abandoned with formal protocols and audit trail. - **Zero runtime risk** — Pure Markdown skill. The entire repository contains only `.md` files — no hooks, no shell scripts, no executable code, no `package.json`, no build step. Nothing runs on install or invocation beyond Claude Code's native Markdown skill loader. ## Installation This skill ships with ECC. No separate installation is needed when ECC is installed. ### Full ECC install If you are working from the ECC repository checkout, verify the skill is present with: ```bash test -f skills/blueprint/SKILL.md ``` To update later, review the ECC diff before updating: ```bash cd /path/to/ECC git fetch origin main git log --oneline HEAD..origin/main # review new commits before updating git checkout <reviewed-full-sha> # pin to a specific reviewed commit ``` ### Vendored standalone install If you are vendoring only this skill outside the full ECC install, copy the reviewed file from the ECC repository into `~/.claude/skills/blueprint/SKILL.md`. Vendored copies do not have a git remote, so update them by re-copying the file from a reviewed ECC commit rather than running `git pull`. ## Requirements - Claude Code (for `/blueprint` slash command) - Git + GitHub CLI (optional — enables full branch/PR/CI workflow; Blueprint detects absence and auto-switches to direct mode) ## Source Inspired by antbotlab/blueprint — upstream project and reference design.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: one-line, step-by-step, multi-session, multi-agent, one-pr-sized, self-contained।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `one-line`
- `step-by-step`
- `multi-session`
- `multi-agent`
- `one-pr-sized`
- `self-contained`
- `parallel-step`
- `single-pr`
- `blueprint`
- `turn`
- `objective`
- `construction`
- `plan`
- `engineering`

### Invocation

```bash
nexus ask "<task>" --role blueprint
nexus prompt --role blueprint
nexus team role blueprint
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `one-line` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `step-by-step` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `multi-session` | a common source of silent regressions when changed | documented decision record |
| `multi-agent` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `one-pr-sized` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `self-contained` | shapes design decisions in skills | test report and reviewer sign-off |
| `parallel-step` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `single-pr` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected one-line, step-by-step, multi-session surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role blueprint` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as blueprint. Review the current state of one-line and list the top three risks ordered by task success.

Act as blueprint. Produce a reversible plan to improve step-by-step with explicit verification commands and a rollback path.

Act as blueprint. Explain to a newcomer in Bangla and English why multi-session matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising one-line without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "blueprint"
nexus vault bundle "blueprint"
nexus routelearn record --task "..." --predicted general --actual blueprint
nexus timeline add --role blueprint --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `one-line` | design constraint | `blueprint` |
| `step-by-step` | measurement surface | `blueprint` |
| `multi-session` | design constraint | `blueprint` |
| `multi-agent` | measurement surface | `blueprint` |
| `one-pr-sized` | measurement surface | `blueprint` |
| `self-contained` | design constraint | `blueprint` |
| `parallel-step` | design constraint | `blueprint` |
| `single-pr` | core concept to verify | `blueprint` |

### Search this handbook with the local vault

```bash
nexus vault search "blueprint" --prefix playbooks/roles
nexus vault bundle "one-line one-line"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
