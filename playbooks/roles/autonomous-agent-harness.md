# autonomous-agent-harness

> Role ID: `autonomous-agent-harness` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Transform Claude Code into a fully autonomous agent system with persistent memory, scheduled operations, computer use, and task queuing. Replaces standalone agent frameworks (Hermes, AutoGPT) by leveraging Claude Code's native crons, dispatch, MCP tools, and memory. Use when the user wants continuous autonomous operation, scheduled tasks, or a self-directing agent loop. # Autonomous Agent Harness Combine Claude Code's session tools with separately configured scheduling, memory, and computer-use integrations. This is a setup pattern, not a bundled always-on runtime. ## Consent and Safety Boundaries Autonomous operation must be explicitly requested and scoped by the user. Do not create schedules, dispatch remote agents, write persistent memory, use computer control, post externally, modify third-party resources, or act on private communications unless the user has approved that capability and the target workspace for the current setup. Prefer dry-run plans and local queue files before enabling recurring or event-driven actions. Keep credentials, private workspace exports, personal datasets, and account-specific automations out of reusable ECC artifacts. ## When to Activate - User wants an agent that runs continuously or on a schedule - Setting up automated workflows that trigger periodically - Building a personal AI assistant that remembers context across sessions - User says "run this every day", "check on this regularly", "keep monitoring" - Wants to replicate functionality from Hermes, AutoGPT, or similar autonomous agent frameworks - Needs computer use combined with scheduled execution ## Architecture ``` ┌──────────────────────────────────────────────────────────────┐ │ Claude Code Runtime │ │ │ │ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌─────────────┐ │ │ │ Crons │ │ Dispatch │ │ Memory │ │ Computer │ │ │ │ Schedule │ │ Remote │ │ Store │ │ Use │ │ │ │ Tasks │ │ Agents │ │ │ │ │ │ │ └────┬─────┘ └────┬─────┘ └────┬─────┘ └──────┬──────┘ │ │ │ │ │ │ │ │ ▼ ▼ ▼ ▼ │ │ ┌──────────────────────────────────────────────────────┐ │ │ │ ECC Skill + Agent Layer │ │ │ │ │ │ │ │ skills/ agents/ commands/ hooks/ │ │ │ └──────────────────────────────────────────────────────┘ │ │ │ │ │ │ │ │ ▼ ▼ ▼ ▼ │ │ ┌──────────────────────────────────────────────────────┐ │ │ │ MCP Server Layer │ │ │ │ │ │ │ │ memory github exa supabase browser-use │ │ │ └──────────────────────────────────────────────────────┘ │ └──────────────────────────────────────────────────────────────┘ ``` ## Core Components ### 1. Persistent Memory Use Claude Code's built-in memory system enhanced with MCP memory server for structured data. **Built-in memory** (`~/.claude/projects/*/memory/`): - User preferences, feedback, project context - Stored as markdown files with frontmatter - Automatically loaded at session start **MCP memory server** (structured knowledge graph): - Entities, relations, observations - Queryable graph structure - Cross-session persistence **Memory patterns:** ``` # Short-term: current session context Use TodoWrite for in-session task tracking # Medium-term: project memory files Write to ~/.claude/projects/*/memory/ for cross-session recall # Long-term: MCP knowledge graph Use mcp__memory__create_entities for permanent structured data Use mcp__memory__create_relations for relationship mapping Use mcp__memory__add_observations for new facts about known entities ``` ### 2. Scheduled Operations (Crons) Use Claude Code's native [scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks) for recurring prompts within an interactive session. These tasks are session-scoped; an external scheduler is required for work that must run independently of an open session. No scheduling MCP server is required for `/loop`. **Setting up a cron:** ``` # In an interactive Claude Code session /loop 30m Review open PRs in this repository and summarize CI failures. ``` For a one-shot run from a shell, set the working directory before invoking the CLI: ```bash cd "/path/to/repo" && claude -p "Review open PRs and summarize" ``` Use an OS scheduler or CI schedule to invoke that command repeatedly when no interactive session is running. Configure the runner's authentication and tool permissions separately. **Useful cron patterns:** | Pattern | Schedule | Use Case | |---------|----------|----------| | Daily standup | `0 9 * * 1-5` | Review PRs, issues, deploy status | | Weekly review | `0 10 * * 1` | Code quality metrics, test coverage | | Hourly monitor | `0 * * * *` | Production health, error rate checks | | Nightly build | `0 2 * * *` | Run full test suite, security scan | | Pre-meeting | `*/30 * * * *` | Prepare context for upcoming meetings | ### 3. Dispatch / Remote Agents Have an authenticated CI job or webhook receiver invoke Claude Code in a workspace it owns. The supported entrypoint is [programmatic CLI mode](https://code.claude.com/docs/en/headless), not a public Anthropic dispatch endpoint. **Dispatch patterns:** ```bash # Run inside the CI workspace cd "/path/to/repo" && claude -p "Build failed on main. Diagnose the failure." # Trigger from webhook # GitHub webhook -> authenticated CI runner -> claude -p -> reviewable result # Trigger from another agent claude -p "Analyze the output of the security scan and create issues for findings" ``` ### 4. Computer Use [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: deliberate; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: autonomous-agent-harness, self-directing, transform, claude, code, fully।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `autonomous-agent-harness`
- `self-directing`
- `transform`
- `claude`
- `code`
- `fully`
- `autonomous`
- `persistent`
- `memory`
- `scheduled`
- `operations`
- `computer`
- `task`
- `queuing`

### Invocation

```bash
nexus ask "<task>" --role autonomous-agent-harness
nexus prompt --role autonomous-agent-harness
nexus team role autonomous-agent-harness
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `autonomous-agent-harness` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `self-directing` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `transform` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `claude` | a common source of silent regressions when changed | configuration diff and validation output |
| `code` | must be verified before promotion to production | test report and reviewer sign-off |
| `fully` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `autonomous` | must be verified before promotion to production | documented decision record |
| `persistent` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected autonomous-agent-harness, self-directing, transform surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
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
| Root cause crosses domain boundaries | `nexus teams role autonomous-agent-harness` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as autonomous-agent-harness. Review the current state of autonomous-agent-harness and list the top three risks ordered by task success.

Act as autonomous-agent-harness. Produce a reversible plan to improve self-directing with explicit verification commands and a rollback path.

Act as autonomous-agent-harness. Explain to a newcomer in Bangla and English why transform matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising autonomous-agent-harness without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "autonomous-agent-harness"
nexus vault bundle "autonomous-agent-harness"
nexus routelearn record --task "..." --predicted general --actual autonomous-agent-harness
nexus timeline add --role autonomous-agent-harness --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `autonomous-agent-harness` | core concept to verify | `autonomous-agent-harness` |
| `self-directing` | design constraint | `autonomous-agent-harness` |
| `transform` | review criterion | `autonomous-agent-harness` |
| `claude` | operational boundary | `autonomous-agent-harness` |
| `code` | measurement surface | `autonomous-agent-harness` |
| `fully` | review criterion | `autonomous-agent-harness` |
| `autonomous` | operational boundary | `autonomous-agent-harness` |
| `persistent` | operational boundary | `autonomous-agent-harness` |

### Search this handbook with the local vault

```bash
nexus vault search "autonomous-agent-harness" --prefix playbooks/roles
nexus vault bundle "autonomous-agent-harness autonomous-agent-harness"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
