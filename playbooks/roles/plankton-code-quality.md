# plankton-code-quality

> Role ID: `plankton-code-quality` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Write-time code quality enforcement using Plankton — auto-formatting, linting, and Claude-powered fixes on every file edit via hooks. Use when setting up write-time formatting, linting, or auto-fix hooks on file edits. # Plankton Code Quality Skill Integration reference for Plankton (credit: @alxfazio), a write-time code quality enforcement system for Claude Code. Plankton runs formatters and linters on every file edit via PostToolUse hooks, then spawns Claude subprocesses to fix violations the agent didn't catch. ## When to Use - You want automatic formatting and linting on every file edit (not just at commit time) - You need defense against agents modifying linter configs to pass instead of fixing code - You want tiered model routing for fixes (Haiku for simple style, Sonnet for logic, Opus for types) - You work with multiple languages (Python, TypeScript, Shell, YAML, JSON, TOML, Markdown, Dockerfile) ## How It Works ### Three-Phase Architecture Every time Claude Code edits or writes a file, Plankton's `multi_linter.sh` PostToolUse hook runs: ``` Phase 1: Auto-Format (Silent) ├─ Runs formatters (ruff format, biome, shfmt, taplo, markdownlint) ├─ Fixes 40-50% of issues silently └─ No output to main agent Phase 2: Collect Violations (JSON) ├─ Runs linters and collects unfixable violations ├─ Returns structured JSON: {line, column, code, message, linter} └─ Still no output to main agent Phase 3: Delegate + Verify ├─ Spawns claude -p subprocess with violations JSON ├─ Routes to model tier based on violation complexity: │ ├─ Haiku: formatting, imports, style (E/W/F codes) — 120s timeout │ ├─ Sonnet: complexity, refactoring (C901, PLR codes, oxlint complexity) — 300s timeout │ └─ Opus: type system, deep reasoning (unresolved-attribute) — 600s timeout ├─ Re-runs Phase 1+2 to verify fixes └─ Exit 0 if clean, Exit 2 if violations remain (reported to main agent) ``` ### What the Main Agent Sees | Scenario | Agent sees | Hook exit | |----------|-----------|-----------| | No violations | Nothing | 0 | | All fixed by subprocess | Nothing | 0 | | Violations remain after subprocess | `[hook] N violation(s) remain` | 2 | | Advisory (duplicates, old tooling) | `[hook:advisory] ...` | 0 | The main agent only sees issues the subprocess couldn't fix. Most quality problems are resolved transparently. ### Config Protection (Defense Against Rule-Gaming) LLMs will modify `.ruff.toml` or `biome.json` to disable rules rather than fix code. Plankton blocks this with three layers: 1. **PreToolUse hook** — `protect_linter_configs.sh` blocks edits to all linter configs before they happen 2. **Stop hook** — `stop_config_guardian.sh` detects config changes via `git diff` at session end 3. **Protected files list** — `.ruff.toml`, `biome.json`, `.shellcheckrc`, `.yamllint`, `.hadolint.yaml`, and more ### Package Manager Enforcement A PreToolUse hook on Bash blocks legacy package managers: - `pip`, `pip3`, `poetry`, `pipenv` → Blocked (use `uv`) - `npm`, `yarn`, `pnpm` → Blocked (use `bun`) - Allowed exceptions: `npm audit`, `npm view`, `npm publish` ## Setup ### Quick Start > **Note:** Plankton requires manual installation from its repository. Review the code before installing. ```bash # Install core dependencies brew install jaq ruff uv # Install Python linters uv sync --all-extras # Start Claude Code — hooks activate automatically claude ``` No install command, no plugin config. The hooks in `.claude/settings.json` are picked up automatically when you run Claude Code in the Plankton directory. ### Per-Project Integration To use Plankton hooks in your own project: 1. Copy `.claude/hooks/` directory to your project 2. Copy `.claude/settings.json` hook configuration 3. Copy linter config files (`.ruff.toml`, `biome.json`, etc.) 4. Install the linters for your languages ### Language-Specific Dependencies | Language | Required | Optional | |----------|----------|----------| | Python | `ruff`, `uv` | `ty` (types), `vulture` (dead code), `bandit` (security) | | TypeScript/JS | `biome`; `oxlint` (>= 1.37.0) when using `complexity` | `semgrep`, `knip` (dead exports) | | Shell | `shellcheck`, `shfmt` | — | | YAML | `yamllint` | — | | Markdown | `markdownlint-cli2` | — | | Dockerfile | `hadolint` (>= 2.12.0) | — | | TOML | `taplo` | — | | JSON | `jaq` | — | ## Pairing with ECC ### Complementary, Not Overlapping | Concern | ECC | Plankton | |---------|-----|----------| | Code quality enforcement | PostToolUse hooks (Prettier, tsc) | PostToolUse hooks (20+ linters + subprocess fixes) | | Security scanning | AgentShield, security-reviewer agent | Bandit (Python), Semgrep (TypeScript) | | Config protection | — | PreToolUse blocks + Stop hook detection | | Package manager | Detection + setup | Enforcement (blocks legacy PMs) | | CI integration | — | Pre-commit hooks for git | | Model routing | Manual (`/model opus`) | Automatic (violation complexity → tier) | ### Recommended Combination 1. Install ECC as your plugin (agents, skills, commands, rules) 2. Add Plankton hooks for write-time quality enforcement 3. Use AgentShield for security audits 4. Use ECC's verification-loop as a final gate before PRs ### Avoiding Hook Conflicts If running both ECC and Plankton hooks: - ECC's Prettier hook and Plankton's biome formatter may conflict on JS/TS files - Resolution: disable ECC's Prettier PostToolUse hook when using Plankton (Plankton's biome is more comprehensive) - Both can coexist on different file types (ECC handles what Plankton doesn't cover) ## Configuration Reference Plankton's `.claude/hooks/config.json` controls all behavior: ```json { "languages": { "python": true, "shell": true, "yaml": true, "json": true, "toml": true, "dockerfile": true, "markdown": true, "typescript": { "enabled": true, "js_runtime": "auto", "biome_nursery": "warn", "semgrep": true } }, "phases": { "auto_format": true, [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: plankton-code-quality, write-time, auto-formatting, claude-powered, auto-fix, code।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: dev-workflow-superpowers-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `plankton-code-quality`
- `write-time`
- `auto-formatting`
- `claude-powered`
- `auto-fix`
- `code`
- `quality`
- `enforcement`
- `plankton`
- `linting`
- `fixes`
- `file`
- `edit`
- `hooks`

### Invocation

```bash
nexus ask "<task>" --role plankton-code-quality
nexus prompt --role plankton-code-quality
nexus team role plankton-code-quality
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `plankton-code-quality` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `write-time` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `auto-formatting` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `claude-powered` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `auto-fix` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `code` | directly affects reliability and user-visible behaviour | documented decision record |
| `quality` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `enforcement` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected plankton-code-quality, write-time, auto-formatting surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | documented with a pass/fail artefact |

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
Primary teams: dev-workflow-superpowers-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role plankton-code-quality` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as plankton-code-quality. Review the current state of plankton-code-quality and list the top three risks ordered by task success.

Act as plankton-code-quality. Produce a reversible plan to improve write-time with explicit verification commands and a rollback path.

Act as plankton-code-quality. Explain to a newcomer in Bangla and English why auto-formatting matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising plankton-code-quality without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "plankton-code-quality"
nexus vault bundle "plankton-code-quality"
nexus routelearn record --task "..." --predicted general --actual plankton-code-quality
nexus timeline add --role plankton-code-quality --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `plankton-code-quality` | core concept to verify | `plankton-code-quality` |
| `write-time` | operational boundary | `plankton-code-quality` |
| `auto-formatting` | measurement surface | `plankton-code-quality` |
| `claude-powered` | design constraint | `plankton-code-quality` |
| `auto-fix` | operational boundary | `plankton-code-quality` |
| `code` | review criterion | `plankton-code-quality` |
| `quality` | core concept to verify | `plankton-code-quality` |
| `enforcement` | core concept to verify | `plankton-code-quality` |

### Search this handbook with the local vault

```bash
nexus vault search "plankton-code-quality" --prefix playbooks/roles
nexus vault bundle "plankton-code-quality plankton-code-quality"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
