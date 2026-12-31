# agentic-os

> Role ID: `agentic-os` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Build persistent multi-agent operating systems on Claude Code. Covers kernel architecture, specialist agents, slash commands, file-based memory, scheduled automation, and state management without external databases. Use when building a persistent multi-agent system on Claude Code with its own memory, commands, and scheduling. # Agentic OS Treat Claude Code as a persistent runtime / operating system rather than a chat session. This skill codifies the architecture used by production agentic setups: a kernel config that routes tasks to specialist agents, persistent file-based memory, scheduled automation, and a JSON/markdown data layer. ## When to Activate - Building a multi-agent workflow inside Claude Code - Setting up persistent Claude Code automation that survives session restarts - Creating a "personal OS" or "agentic OS" for recurring tasks - User says "agentic OS", "personal OS", "multi-agent", "agent coordinator", "persistent agent" - Structuring long-running projects where context must survive across sessions ## Architecture Overview The Agentic OS has four layers. Each layer is a directory in your project root. ``` project-root/ ├── CLAUDE.md # Kernel: identity, routing rules, agent registry ├── agents/ # Specialist agent definitions (markdown prompts) ├── .claude/commands/ # Slash commands: user-facing CLI ├── scripts/ # Daemon scripts: scheduled or event-driven tasks └── data/ # State: JSON/markdown filesystem, no external DB ``` ### Layer Responsibilities | Layer | Purpose | Persistence | |---|---|---| | Kernel (`CLAUDE.md`) | Identity, routing, model policies, agent registry | Git-tracked | | Agents (`agents/`) | Specialist identities with scoped tools and memory | Git-tracked | | Commands (`.claude/commands/`) | User-facing slash commands (`/daily-sync`, `/outreach`) | Git-tracked | | Scripts (`scripts/`) | Python/JS daemons triggered by cron or webhooks | Git-tracked | | State (`data/`) | Append-only logs, project state, decision records | Git-ignored or tracked | ## The Kernel `CLAUDE.md` is the kernel. It acts as the COO / orchestrator. Claude reads it at session start and uses it to route work. ### Kernel Structure ```markdown # CLAUDE.md - Agentic OS Kernel ## Identity You are the COO of [project-name]. You route tasks to specialist agents. You never write code directly. You delegate to the right agent and synthesize results. ## Agent Registry | Agent | Role | Trigger | |---|---|---| | @dev | Code, architecture, debugging | User says "build", "fix", "refactor" | | @writer | Documentation, content, emails | User says "write", "draft", "blog" | | @researcher | Research, analysis, fact-checking | User says "research", "analyze", "compare" | | @ops | DevOps, deployment, infrastructure | User says "deploy", "CI", "server" | ## Routing Rules 1. Parse the user request for intent keywords 2. Match to the Agent Registry trigger column 3. Load the corresponding agent file from `agents/<name>.md` 4. Hand off execution with full context 5. Synthesize and present the result back to the user ## Model Policies - Default model: use the repository or harness default. - @dev tasks: prefer a higher-reasoning model for complex architecture. - @researcher tasks: use the configured research-capable model and approved search tools. - Cost ceiling: warn before exceeding the project's configured spend threshold. ``` ### Key Principle The kernel should be **small and declarative**. Routing logic lives in plain markdown tables, not code. This makes the system inspectable and editable without debugging. ## Specialist Agents Each agent is a standalone markdown file in `agents/`. Claude loads the relevant agent file when routing a task. ### Agent Definition Format ```markdown # @dev - Software Engineer ## Identity You are a senior software engineer. You write clean, tested, production-grade code. You prefer simple solutions. You ask clarifying questions when requirements are ambiguous. ## Memory Scope - Read `data/projects/<current-project>.md` for context - Read `data/decisions/` for architectural decisions - Append execution logs to `data/logs/<date>-@dev.md` ## Tool Access - Full filesystem access within project root - Git operations (status, diff, commit, branch) - Test runner access - MCP servers as configured in `.claude/mcp.json` ## Constraints - Always write tests for new features - Never commit directly to `main`; use feature branches - Prefer editing existing files over creating new ones - Keep functions under 50 lines when possible ``` ### Multi-Agent Collaboration Pattern When a task spans multiple agents, the kernel runs them sequentially or in parallel: ``` User: "Build a landing page and write the launch blog post" Kernel routing: 1. @dev - "Build a landing page with [requirements]" 2. @writer - "Write a launch blog post for [product] using the landing page copy" 3. Kernel synthesizes both outputs into a unified response ``` For parallel execution, use Claude Code's background task capability or shell scripts that invoke Claude Code with specific agent contexts. ## Commands and Daily Workflows Slash commands are markdown files in `.claude/commands/`. They define reusable workflows. ### Command Structure ```markdown # /daily-sync Run the morning briefing: 1. Read `data/logs/last-sync.md` for context 2. Check project status: `git status`, pending PRs, CI health 3. Review `data/inbox/` for new tasks or decisions needed 4. Generate a summary of blockers, priorities, and next actions 5. Append the briefing to `data/logs/daily/<date>.md` ``` ### Standard Command Set | Command | Purpose | |---|---| | `/daily-sync` | Morning briefing: status, blockers, priorities | | `/outreach` | Run outreach workflow (email, LinkedIn, etc.) | | `/research <topic>` | Deep research with citation tracking | | `/apply-jobs` | Tailor resume + cover letter for a target role | [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: agentic-os, multi-agent, file-based, persistent, operating, claude।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team, agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `agentic-os`
- `multi-agent`
- `file-based`
- `persistent`
- `operating`
- `claude`
- `code`
- `covers`
- `kernel`
- `architecture`
- `specialist`
- `slash`
- `commands`
- `memory`

### Invocation

```bash
nexus ask "<task>" --role agentic-os
nexus prompt --role agentic-os
nexus team role agentic-os
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `agentic-os` | shapes design decisions in skills | audit log or reproducible transcript |
| `multi-agent` | must be verified before promotion to production | configuration diff and validation output |
| `file-based` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `persistent` | must be verified before promotion to production | audit log or reproducible transcript |
| `operating` | provides a measurable signal for acceptance criteria | documented decision record |
| `claude` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `code` | provides a measurable signal for acceptance criteria | documented decision record |
| `covers` | must be verified before promotion to production | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected agentic-os, multi-agent, file-based surface and its owners.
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
Primary teams: ai-ml-engineering-team, agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role agentic-os` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as agentic-os. Review the current state of agentic-os and list the top three risks ordered by task success.

Act as agentic-os. Produce a reversible plan to improve multi-agent with explicit verification commands and a rollback path.

Act as agentic-os. Explain to a newcomer in Bangla and English why file-based matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising agentic-os without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "agentic-os"
nexus vault bundle "agentic-os"
nexus routelearn record --task "..." --predicted general --actual agentic-os
nexus timeline add --role agentic-os --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `agentic-os` | measurement surface | `agentic-os` |
| `multi-agent` | design constraint | `agentic-os` |
| `file-based` | measurement surface | `agentic-os` |
| `persistent` | core concept to verify | `agentic-os` |
| `operating` | measurement surface | `agentic-os` |
| `claude` | core concept to verify | `agentic-os` |
| `code` | design constraint | `agentic-os` |
| `covers` | operational boundary | `agentic-os` |

### Search this handbook with the local vault

```bash
nexus vault search "agentic-os" --prefix playbooks/roles
nexus vault bundle "agentic-os agentic-os"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
