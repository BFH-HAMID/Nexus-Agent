# codehealth-mcp

> Role ID: `codehealth-mcp` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Real-time structural Code Health via CodeScene MCP — review before edits, verify score deltas after changes, gate commits and PRs. Use when reviewing code quality, refactoring, checking if AI changes degraded a file, or before commit/PR. # Code Health MCP (CodeScene) Structural maintainability feedback for AI-assisted coding. Complements style/lint skills (`coding-standards`, `plankton-code-quality`) with **design-level** health scores and regression gates. **Upstream:** [codescene-oss/codescene-mcp-server](https://github.com/codescene-oss/codescene-mcp-server) **Package:** `@codescene/codehealth-mcp` (stdio via npx) ## Security and boundaries **Opt-in (ECC):** The `codescene` block in `mcp-configs/mcp-servers.json` is a template only. ECC plugin installs do not auto-enable bundled MCP servers. Copy the entry into your config only if you want it. You can exclude it during ECC install/sync with `ECC_DISABLED_MCPS=codescene,...`. **Credentials:** No bundled token. Set `CS_ACCESS_TOKEN` yourself (see [getting-a-personal-access-token.md](https://github.com/codescene-oss/codescene-mcp-server/blob/main/docs/getting-a-personal-access-token.md) in the upstream repo). Never commit tokens to the repo. **What the tools read:** When invoked, tools analyze files and git state **in the local repository** you point them at (paths you pass, plus branch context for `analyze_change_set`). They do not run by themselves. For standalone mode, follow upstream privacy docs: [codescene-mcp-server README](https://github.com/codescene-oss/codescene-mcp-server#frequently-asked-questions) and [CodeScene policies](https://codescene.com/policies). Do not use this skill for secrets, credentials, or paths you do not want analyzed. **If the MCP is unavailable (offline, bad token, server crash):** Do not invent Code Health scores. Tell the user the check was skipped. Continue only with explicit user approval. Prefer lint/tests/verification-loop for gating when MCP is down. Re-enable checks once the server connects. ## When to Use - User asks to **review code quality**, **refactor** a file, or check if **AI changes degraded** maintainability - Before editing a **hotspot**, legacy module, or unfamiliar file - Before **commit** or **pull request** when you need a maintainability safeguard - After a large agent-written diff — verify Code Health did not regress - Pair with `verification-loop`, `tdd-workflow`, or `/quality-gate` as a structural check (not a replacement for tests/lint) ## When to Activate Same triggers as **When to Use** above — this heading is what ECC uses for skill auto-activation. ## How It Works ### 1. Connect the MCP server Copy the `codescene` entry from `mcp-configs/mcp-servers.json` into your harness MCP config. **Claude Code** (`~/.claude.json` → `mcpServers`): ```json "codescene": { "command": "npx", "args": ["-y", "@codescene/codehealth-mcp"], "env": { "CS_ACCESS_TOKEN": "YOUR_CS_ACCESS_TOKEN_HERE" } } ``` **Project-scoped:** merge the same block into `.mcp.json` at the repo root. Token setup is documented in the upstream repo (link above). Standalone mode does not require a paid CodeScene platform account for the four tools listed below. Restart the session and confirm the `codescene` server is connected before relying on scores. ### 2. Call standalone tools only | Tool | When to use | |------|-------------| | `code_health_review` | Full structural analysis **before** modifying a file | | `code_health_score` | Quick numeric score after each change (delta check) | | `pre_commit_code_health_safeguard` | Block commits that introduce Code Health regressions | | `analyze_change_set` | Branch-level check **before** opening a PR | Do **not** call platform-only tools (e.g. repository-wide technical debt hotspot lists). Do **not** reference `delta_analysis` — not available on standalone. ### 3. Interpret scores (1–10) | Range | Meaning | Agent behavior | |-------|---------|----------------| | **9.0–10.0** | Green — healthy | Safer to extend; still prefer vertical slices | | **4.0–8.9** | Yellow — debt | Tread carefully; no drive-by refactors | | **1.0–3.9** | Red — severe debt | Narrow scope only | ### 4. Run the feedback loop **Before touching a file** 1. Run `code_health_review` on the target path. 2. Record baseline score and listed code smells. 3. Plan the smallest change that addresses the task. Scope by score: **below 5** — minimal diff only; **5–7** — no broad refactors; **above 7** — safer to refactor, still verify after each edit. **After each change** 1. Run `code_health_score` on the same file. 2. Compare to the baseline from `code_health_review`. 3. If the score **regressed**, fix before continuing. Never mark the task done while the score is lower than when you started. **Before every commit** — run `pre_commit_code_health_safeguard` on the repository path. **Before a PR** — run `analyze_change_set` against the base branch (e.g. `main`). ## Examples ### Example: Flask maintainability improvement On `pallets/flask`, an agent loop using only standalone tools: 1. `code_health_review` on a target module (baseline **4.82**) 2. Targeted refactor addressing listed smells 3. `code_health_score` after each edit 4. `pre_commit_code_health_safeguard` before commit 5. `analyze_change_set` before PR Result: Code Health **4.82 → 9.1** (free standalone token only). ### Example: AGENTS.md enforcement block Paste into the project `AGENTS.md` or `CLAUDE.md`: ```md ## Code Health (CodeScene MCP) Before modifying any file: run `code_health_review`, note score and issues. - Score below 5: problematic range — scope changes narrowly. - Score 5–7: warning range — no broad refactors. After each change: run `code_health_score` to verify delta. - If score regressed: fix before continuing; never declare done if score dropped. Before every commit: run `pre_commit_code_health_safeguard`. Before PR: run `analyze_change_set`. ``` [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: codehealth-mcp, real-time, structural, code, health, codescene।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `codehealth-mcp`
- `real-time`
- `structural`
- `code`
- `health`
- `codescene`
- `mcp`
- `review`
- `before`
- `edits`
- `verify`
- `score`
- `deltas`
- `after`

### Invocation

```bash
nexus ask "<task>" --role codehealth-mcp
nexus prompt --role codehealth-mcp
nexus team role codehealth-mcp
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `codehealth-mcp` | must be verified before promotion to production | test report and reviewer sign-off |
| `real-time` | must be verified before promotion to production | configuration diff and validation output |
| `structural` | must be verified before promotion to production | test report and reviewer sign-off |
| `code` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `health` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `codescene` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `mcp` | must be verified before promotion to production | configuration diff and validation output |
| `review` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected codehealth-mcp, real-time, structural surface and its owners.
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
| G2 | safety | no regression versus the established baseline |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role codehealth-mcp` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as codehealth-mcp. Review the current state of codehealth-mcp and list the top three risks ordered by task success.

Act as codehealth-mcp. Produce a reversible plan to improve real-time with explicit verification commands and a rollback path.

Act as codehealth-mcp. Explain to a newcomer in Bangla and English why structural matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising codehealth-mcp without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "codehealth-mcp"
nexus vault bundle "codehealth-mcp"
nexus routelearn record --task "..." --predicted general --actual codehealth-mcp
nexus timeline add --role codehealth-mcp --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `codehealth-mcp` | design constraint | `codehealth-mcp` |
| `real-time` | review criterion | `codehealth-mcp` |
| `structural` | design constraint | `codehealth-mcp` |
| `code` | core concept to verify | `codehealth-mcp` |
| `health` | review criterion | `codehealth-mcp` |
| `codescene` | design constraint | `codehealth-mcp` |
| `mcp` | design constraint | `codehealth-mcp` |
| `review` | core concept to verify | `codehealth-mcp` |

### Search this handbook with the local vault

```bash
nexus vault search "codehealth-mcp" --prefix playbooks/roles
nexus vault bundle "codehealth-mcp codehealth-mcp"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
