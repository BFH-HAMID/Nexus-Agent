# configure-ecc

> Role ID: `configure-ecc` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Run the conversational ECC setup wizard inside the current harness: inventory the install, collect scope (user/project/local) and hook mode (off/minimal/standard/strict) in Claude Code, use Codex's native plugin lifecycle, or install the project surface under ./.kimi-code, then preview, apply, and verify. Use when installing, updating, reconfiguring, or repairing an ECC installation, changing hook [... truncated on import] # Configure ECC Run a conversational wizard inside the current harness. Inventory first, collect only supported choices, preview, confirm once, apply non-interactively, verify, and show the welcome only after success. Never clone ECC into a temporary directory or copy plugin components by hand. For a human-operated terminal, the canonical entry points are `ecc setup` and `npx ecc-universal setup`. Inside a harness, use the explicit non-interactive commands below instead. ## Route by the current harness - In Claude Code, use the full scope-and-hook wizard below. - In Codex, use Codex's native plugin lifecycle. Do not offer Claude scopes or map ECC's four Claude hook profiles onto Codex. - In Kimi, install the project surface under `./.kimi-code`. Kimi does not provide ECC's Claude lifecycle-hook profiles. - If the harness is uncertain, state the detected evidence and ask which harness to configure before running a mutating command. This skill is a post-install reconfiguration path. It cannot intercept or replace a provider's built-in first-install UI. ## Claude Code: run the full conversational wizard ### 1. Inventory without changing anything Run both commands and summarize the installed ECC scope, enabled state, and marketplace source: ```bash claude plugin list --json claude plugin marketplace list --json ``` Treat a single existing `ecc@ecc` installation as a reconfiguration. Do not interpret Claude's provider-owned "Open home page" control as installation evidence. Stop and report the recovery returned by setup for multiple ECC scopes, a legacy/manual install, malformed settings, or a marketplace collision; never guess which state to delete. ### 2. Collect exactly two choices Ask exactly one scope question and require one value: - `user | project | local` - `user` is global for this user. - `project` is shared through repository settings. - `local` is private to the current project. Visually mark only the selected scope as selected or installing. If the user chooses a different scope from a single existing install, describe it as a scope migration and include `--move-scope` in the commands below. Ask exactly one hook-mode question and require one value: - `off | minimal | standard | strict` - `off` keeps skills and commands but disables ECC hook automation. - `minimal` enables the lightest lifecycle and safety automation. - `standard` balances quality and safety automation. - `strict` enables the strongest checks and reminders. Hook preference is personal Claude plugin configuration; it does not follow the selected install scope. ### 3. Preview and confirm once Prefer the plugin-bundled setup script. Substitute the two selected values and include `--move-scope` only for a scope migration: ```bash node "$CLAUDE_PLUGIN_ROOT/scripts/setup.js" --mode claude-plugin \ --scope <scope> --hooks <hooks> [--move-scope] --dry-run --json ``` If `$CLAUDE_PLUGIN_ROOT` is unavailable, use the published npm package: ```bash npx --yes --package ecc-universal ecc setup --mode claude-plugin \ --scope <scope> --hooks <hooks> [--move-scope] --dry-run --json ``` Show exactly one confirmation summary containing the planned action, one scope, one hook mode, marketplace action, and any source-to-destination migration. Ask one yes/no question. Do not run a bare interactive `ecc setup` through a harness shell tool because that shell is commonly non-TTY. ### 4. Apply the explicit choices After confirmation, rerun the same route without `--dry-run`. Keep every choice explicit and request JSON so success can be checked deterministically: ```bash node "$CLAUDE_PLUGIN_ROOT/scripts/setup.js" --mode claude-plugin \ --scope <scope> --hooks <hooks> [--move-scope] --yes --json ``` Fallback: ```bash npx --yes --package ecc-universal ecc setup --mode claude-plugin \ --scope <scope> --hooks <hooks> [--move-scope] --yes --json ``` ### 5. Verify, then render the welcome Require a zero exit status and a setup result whose `scope` and `hooks` equal the selected values. Then independently run: ```bash claude plugin list --json ``` Continue only when exactly one enabled `ecc@ecc` entry exists at the selected scope. When `$CLAUDE_PLUGIN_ROOT` is available, pass the successful setup `action` (`installed`, `updated`, `migrated`, `resumed`, or `already-migrated`) to the bundled renderer: Before invoking it, require the provider-reported version to match `ECC_VERSION_PATTERN` from `scripts/lib/terminal-welcome.js`. Reject unexpected version text instead of interpolating it into a shell command. ```bash node -e 'const { renderTerminalWelcome } = require(process.env.CLAUDE_PLUGIN_ROOT + "/scripts/lib/terminal-welcome"); process.stdout.write(renderTerminalWelcome({ action: process.argv[1], version: process.argv[2], color: process.stdout.isTTY }));' "<action>" "<installed-version>" ``` Render the welcome exactly once. On failure, dry-run, cancellation, a scope or hook mismatch, or unverifiable state, do not render it; report the error and recovery instead. After verified changes, tell the user to run `/reload-plugins` or restart Claude Code. ## Codex: use the native plugin lifecycle Inventory with `codex plugin marketplace list --json` and `codex plugin list --available --json`. Codex's native plugin command has no Claude-style `user | project | local` selector. Codex native plugins do support provider-specific hooks, but Codex requires explicit trust for them. Let Codex show that trust decision; do not ask the Claude four-profile hook question or [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: configure-ecc, kimi-code, run, conversational, ecc, setup।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `configure-ecc`
- `kimi-code`
- `run`
- `conversational`
- `ecc`
- `setup`
- `wizard`
- `inside`
- `current`
- `harness`
- `inventory`
- `install`
- `collect`
- `scope`

### Invocation

```bash
nexus ask "<task>" --role configure-ecc
nexus prompt --role configure-ecc
nexus team role configure-ecc
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `configure-ecc` | a common source of silent regressions when changed | configuration diff and validation output |
| `kimi-code` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `run` | must be verified before promotion to production | test report and reviewer sign-off |
| `conversational` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `ecc` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `setup` | shapes design decisions in skills | configuration diff and validation output |
| `wizard` | shapes design decisions in skills | audit log or reproducible transcript |
| `inside` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected configure-ecc, kimi-code, run surface and its owners.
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
| Root cause crosses domain boundaries | `nexus teams role configure-ecc` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as configure-ecc. Review the current state of configure-ecc and list the top three risks ordered by task success.

Act as configure-ecc. Produce a reversible plan to improve kimi-code with explicit verification commands and a rollback path.

Act as configure-ecc. Explain to a newcomer in Bangla and English why run matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising configure-ecc without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "configure-ecc"
nexus vault bundle "configure-ecc"
nexus routelearn record --task "..." --predicted general --actual configure-ecc
nexus timeline add --role configure-ecc --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `configure-ecc` | design constraint | `configure-ecc` |
| `kimi-code` | design constraint | `configure-ecc` |
| `run` | review criterion | `configure-ecc` |
| `conversational` | design constraint | `configure-ecc` |
| `ecc` | core concept to verify | `configure-ecc` |
| `setup` | design constraint | `configure-ecc` |
| `wizard` | operational boundary | `configure-ecc` |
| `inside` | core concept to verify | `configure-ecc` |

### Search this handbook with the local vault

```bash
nexus vault search "configure-ecc" --prefix playbooks/roles
nexus vault bundle "configure-ecc configure-ecc"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
