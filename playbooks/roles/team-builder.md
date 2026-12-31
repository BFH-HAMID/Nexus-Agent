# team-builder

> Role ID: `team-builder` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Interactive picker that discovers available agent personas via the claude agents command and agents/ markdown globs, groups them into domains, has the user select up to five, dispatches them in parallel on one task, and synthesizes agreements and conflicts into a unified report. Use when composing a team of agents, browsing available agent personas, or running several specialist agents in parallel [... truncated on import] # Team Builder Interactive menu for browsing and composing agent teams on demand. Works with flat or domain-subdirectory agent collections. ## When to Use - You have multiple agent personas (markdown files) and want to pick which ones to use for a task - You want to compose an ad-hoc team from different domains (e.g., Security + SEO + Architecture) - You want to browse what agents are available before deciding ## Prerequisites Agent files must be markdown files containing a persona prompt (identity, rules, workflow, deliverables). The first `# Heading` is used as the agent name and the first paragraph as the description. Both flat and subdirectory layouts are supported: **Subdirectory layout** — domain is inferred from the folder name: ``` agents/ ├── engineering/ │ ├── security-engineer.md │ └── software-architect.md ├── marketing/ │ └── seo-specialist.md └── sales/ └── discovery-coach.md ``` **Flat layout** — domain inferred from shared filename prefixes. A prefix counts as a domain when 2+ files share it. Files with unique prefixes go to "General". Note: the algorithm splits at the first `-`, so multi-word domains (e.g., `product-management`) should use the subdirectory layout instead: ``` agents/ ├── engineering-security-engineer.md ├── engineering-software-architect.md ├── marketing-seo-specialist.md ├── marketing-content-strategist.md ├── sales-discovery-coach.md └── sales-outbound-strategist.md ``` ## Configuration Agents are discovered via two methods, merged and deduplicated by agent name: 1. **`claude agents` command** (primary) — run `claude agents` to get all agents known to the CLI, including user agents, plugin agents (e.g. `ecc:architect`), and built-in agents. This automatically covers ECC marketplace installs without any path configuration. 2. **File glob** (fallback, for reading agent content) — agent markdown files are read from: - `./agents/**/*.md` + `./agents/*.md` — project-local agents - `~/.claude/agents/**/*.md` + `~/.claude/agents/*.md` — global user agents Earlier sources take precedence when names collide: user agents > plugin agents > built-in agents. A custom path can be used instead if the user specifies one. ## How It Works ### Step 1: Discover Available Agents Run `claude agents` to get the full agent list. Parse each line: - **Plugin agents** are prefixed with `plugin-name:` (e.g., `ecc:security-reviewer`). Use the part after `:` as the agent name and the plugin name as the domain. - **User agents** have no prefix. Read the corresponding markdown file from `~/.claude/agents/` or `./agents/` to extract the name and description. - **Built-in agents** (e.g., `Explore`, `Plan`) are skipped unless the user explicitly asks to include them. For user agents loaded from markdown files: - **Subdirectory layout:** extract the domain from the parent folder name - **Flat layout:** collect all filename prefixes (text before the first `-`). A prefix qualifies as a domain only if it appears in 2 or more filenames (e.g., `engineering-security-engineer.md` and `engineering-software-architect.md` both start with `engineering` → Engineering domain). Files with unique prefixes (e.g., `code-reviewer.md`, `tdd-guide.md`) are grouped under "General" - Extract the agent name from the first `# Heading`. If no heading is found, derive the name from the filename (strip `.md`, replace hyphens with spaces, title-case) - Extract a one-line summary from the first paragraph after the heading If no agents are found after running `claude agents` and probing file locations, inform the user: "No agents found. Run `claude agents` to verify your setup." Then stop. ### Step 2: Present Domain Menu ``` Available agent domains: 1. Engineering — Software Architect, Security Engineer 2. Marketing — SEO Specialist 3. Sales — Discovery Coach, Outbound Strategist Pick domains or name specific agents (e.g., "1,3" or "security + seo"): ``` - Skip domains with zero agents (empty directories) - Show agent count per domain ### Step 3: Handle Selection Accept flexible input: - Numbers: "1,3" selects all agents from Engineering and Sales - Names: "security + seo" fuzzy-matches against discovered agents - "all from engineering" selects every agent in that domain If more than 5 agents are selected, list them alphabetically and ask the user to narrow down: "You selected N agents (max 5). Pick which to keep, or say 'first 5' to use the first five alphabetically." Confirm selection: ``` Selected: Security Engineer + SEO Specialist What should they work on? (describe the task): ``` ### Step 4: Spawn Agents in Parallel 1. Read each selected agent's markdown file 2. Prompt for the task description if not already provided 3. Spawn all agents in parallel using the Agent tool: - `subagent_type: "general-purpose"` - `prompt: "{agent file content}\n\nTask: {task description}"` - Each agent runs independently — no inter-agent communication needed 4. If an agent fails (error, timeout, or empty output), note the failure inline (e.g., "Security Engineer: failed — [reason]") and continue with results from agents that succeeded ### Step 5: Synthesize Results Collect all outputs and present a unified report: - Results grouped by agent - Synthesis section highlighting: - Agreements across agents - Conflicts or tensions between recommendations - Recommended next steps If only 1 agent was selected, skip synthesis and present the output directly. ## Rules [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: team-builder, interactive, picker, discovers, available, personas।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `team-builder`
- `interactive`
- `picker`
- `discovers`
- `available`
- `personas`
- `claude`
- `command`
- `markdown`
- `globs`
- `groups`
- `domains`
- `has`
- `user`

### Invocation

```bash
nexus ask "<task>" --role team-builder
nexus prompt --role team-builder
nexus team role team-builder
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `team-builder` | shapes design decisions in skills | audit log or reproducible transcript |
| `interactive` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `picker` | must be verified before promotion to production | configuration diff and validation output |
| `discovers` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `available` | a common source of silent regressions when changed | configuration diff and validation output |
| `personas` | a common source of silent regressions when changed | configuration diff and validation output |
| `claude` | a common source of silent regressions when changed | configuration diff and validation output |
| `command` | directly affects reliability and user-visible behaviour | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected team-builder, interactive, picker surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | no regression versus the established baseline |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role team-builder` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as team-builder. Review the current state of team-builder and list the top three risks ordered by task success.

Act as team-builder. Produce a reversible plan to improve interactive with explicit verification commands and a rollback path.

Act as team-builder. Explain to a newcomer in Bangla and English why picker matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising team-builder without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "team-builder"
nexus vault bundle "team-builder"
nexus routelearn record --task "..." --predicted general --actual team-builder
nexus timeline add --role team-builder --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `team-builder` | core concept to verify | `team-builder` |
| `interactive` | design constraint | `team-builder` |
| `picker` | measurement surface | `team-builder` |
| `discovers` | operational boundary | `team-builder` |
| `available` | measurement surface | `team-builder` |
| `personas` | review criterion | `team-builder` |
| `claude` | core concept to verify | `team-builder` |
| `command` | design constraint | `team-builder` |

### Search this handbook with the local vault

```bash
nexus vault search "team-builder" --prefix playbooks/roles
nexus vault bundle "team-builder team-builder"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
