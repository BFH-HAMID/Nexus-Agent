# terminal-opener

> Role ID: `terminal-opener` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Open an executable and its argument array in a visible terminal window through a reusable, shell-free launch plan with dry-run, JSON, capability detection, detached fallback, and standalone recovery modes. Use when Codex needs to open an interactive CLI, SSH session, local development process, sandbox, or other argv-based command in a new host terminal; diagnose whether a supported terminal is ava [... truncated on import] # Terminal Opener Use `scripts/open-terminal.js` to preserve an executable and every argument as separate process entries. Never interpolate a shell command string. Keep every spawn on `shell: false`. Default to a non-launching plan. Use `--launch` only after the user explicitly requests a real window and the argv has been reviewed. The launched process inherits the full environment of the calling process, including secret-bearing variables. The launcher does not filter the environment. Run it from a shell whose environment is safe to expose to the target command. ## Launch a command Pass launcher options before `--`, then pass exactly one executable followed by its argument array: ```bash node skills/terminal-opener/scripts/open-terminal.js \ --launch \ --cwd /absolute/host/path \ -- ssh -t example.test command-with-arguments ``` Run normal mode first. Let WezTerm try its mux with a new window, then let the launcher fall back to a detached `wezterm start` process if the mux is not available. When fallback is used, read `muxFailure` from JSON output (or the human-readable failure line) to diagnose why the mux path failed. ## Recover from terminal configuration Add `--recover` or `--standalone` when user configuration or mux state may interfere with the requested command. Start a detached WezTerm process with: ```text --skip-config start --always-new-process ``` Expect recovery mode to skip all user terminal configuration intentionally. ## Inspect before launch Omit `--launch` (or add `--dry-run`) and add `--json` to inspect the exact executable, argv, working directory, terminal adapter, primary launch, and fallback without opening a window. Treat the JSON plan as the composition boundary for callers. Run `--detect --json` without a command to probe terminal availability. Follow the returned `action` when the adapter is missing or unsupported. Use WezTerm for the current adapter; treat other requested terminals as unsupported plans, not as commands to execute.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: terminal-opener, shell-free, dry-run, argv-based, executable, argument।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: desktop-embedded-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `terminal-opener`
- `shell-free`
- `dry-run`
- `argv-based`
- `executable`
- `argument`
- `array`
- `visible`
- `terminal`
- `window`
- `through`
- `reusable`
- `launch`
- `plan`

### Invocation

```bash
nexus ask "<task>" --role terminal-opener
nexus prompt --role terminal-opener
nexus team role terminal-opener
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `terminal-opener` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `shell-free` | provides a measurable signal for acceptance criteria | documented decision record |
| `dry-run` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `argv-based` | must be verified before promotion to production | test report and reviewer sign-off |
| `executable` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `argument` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `array` | directly affects reliability and user-visible behaviour | documented decision record |
| `visible` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected terminal-opener, shell-free, dry-run surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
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
Primary teams: desktop-embedded-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role terminal-opener` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as terminal-opener. Review the current state of terminal-opener and list the top three risks ordered by task success.

Act as terminal-opener. Produce a reversible plan to improve shell-free with explicit verification commands and a rollback path.

Act as terminal-opener. Explain to a newcomer in Bangla and English why dry-run matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising terminal-opener without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "terminal-opener"
nexus vault bundle "terminal-opener"
nexus routelearn record --task "..." --predicted general --actual terminal-opener
nexus timeline add --role terminal-opener --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `terminal-opener` | core concept to verify | `terminal-opener` |
| `shell-free` | review criterion | `terminal-opener` |
| `dry-run` | operational boundary | `terminal-opener` |
| `argv-based` | operational boundary | `terminal-opener` |
| `executable` | operational boundary | `terminal-opener` |
| `argument` | review criterion | `terminal-opener` |
| `array` | review criterion | `terminal-opener` |
| `visible` | measurement surface | `terminal-opener` |

### Search this handbook with the local vault

```bash
nexus vault search "terminal-opener" --prefix playbooks/roles
nexus vault bundle "terminal-opener terminal-opener"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
