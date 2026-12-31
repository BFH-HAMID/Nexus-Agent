# deepseek-harness-setup

> Role ID: `deepseek-harness-setup` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Install and operate Everything Claude Code (ECC) on the DeepSeek Harness (DSH): native skill roots (~/.dsh/skills, .agents/skills), the @deepseek-ai/dsh-hooks-claude-code bridge for command hooks, bare-insert patch mounting, generator usage, event-support limits, and update workflow. Use when setting up ECC on DeepSeek Harness, wiring ECC hooks into a DSH profile, or debugging why ECC skills or ho [... truncated on import] # DeepSeek Harness Setup Run ECC on the DeepSeek Harness. Full guide: `docs/DEEPSEEK-HARNESS-GUIDE.md`. ## When to Use - Installing ECC skills or hooks on a DeepSeek Harness install. - Deciding which ECC surfaces work on DSH and which do not. - Debugging a DSH session that does not show ECC skills or does not fire ECC hooks. ## How It Works 1. **Skills need no conversion.** DSH reads `SKILL.md` frontmatter (name/description) from native skill roots. Link the ECC catalog once: ```bash ln -s /path/to/ECC/skills/<skill-name> ~/.dsh/skills/<skill-name> ``` Root priority (project `.dsh` and `.agents` roots beat `~/.dsh`): skip linking skills whose names already exist in a higher-priority root. Substitute real skill names for the placeholders; the angle brackets are not shell syntax. 2. **Hooks go through the first-party bridge.** Generate a DSH-format config from the canonical ECC hooks file: ```bash node scripts/dsh/generate-hooks-config.js --ecc-root /path/to/ECC --out ~/.dsh/ecc/hooks-dsh.json ``` The generator lower-cases tool-name matchers, prefixes `CLAUDE_PLUGIN_ROOT`/`ECC_PLUGIN_ROOT` inline (the bridge does not export the plugin root), preserves timeouts, and skips events DSH cannot bridge: `PreCompact`, `PostToolUseFailure`, `SessionEnd`. 3. **Mount with a bare insert** in `~/.dsh/profiles/<profile>/cordis.patch.yml`: ```yaml - insert: - id: ecc-hooks-claude-code name: "@deepseek-ai/dsh-hooks-claude-code" config: configPath: /absolute/path/to/hooks-dsh.json ``` Loader rules that cost debugging time when learned the hard way: a plain `- id:` top-level entry is silently dropped; `insert` under an existing non-group id is rejected as "not a group"; first-party plugin packages need no profile `package.json` entry. 4. **Validate by composing, then verify live.** ```bash cd ~/.dsh && dsh --profile web --dump-config > /tmp/dump.yml grep ecc-hooks /tmp/dump.yml ``` Compose exit status stays 0 even when the loader drops or rejects an entry — those problems are only reported on stderr. Confirm the entry id appears in the dump and stderr is empty. A live GateGuard denial on the session's first edit/write/bash is the visible signal the bridge is active. ## Updating `git pull` reflects into linked skills immediately; regenerate the hooks config with the same generator command. If the ECC checkout moves, regenerate (the path is embedded in every hook command) and relink skills. ## Limits | Surface | Status on DSH | |---------|---------------| | Skills | Native discovery; workflows may require host adaptation | | Hooks | 23 command hooks on 5 of 7 bridge events | | Slash commands | Not available (Claude Code mechanism); workflows covered by skills | | Agents | Native dispatch unverified; use canonical prompt guidance only after review | The validated setup here targets the CLI/web profile. Desktop profiles have a separate installation-owned runtime and skill discovery must be verified there independently. Generate hooks only from a reviewed ECC checkout; the linked checkout supplies their runtime.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: deepseek-harness-setup, deepseek-ai, dsh-hooks-claude-code, bare-insert, event-support, install।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `deepseek-harness-setup`
- `deepseek-ai`
- `dsh-hooks-claude-code`
- `bare-insert`
- `event-support`
- `install`
- `operate`
- `everything`
- `claude`
- `code`
- `ecc`
- `deepseek`
- `harness`
- `dsh`

### Invocation

```bash
nexus ask "<task>" --role deepseek-harness-setup
nexus prompt --role deepseek-harness-setup
nexus team role deepseek-harness-setup
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `deepseek-harness-setup` | directly affects reliability and user-visible behaviour | documented decision record |
| `deepseek-ai` | shapes design decisions in skills | documented decision record |
| `dsh-hooks-claude-code` | must be verified before promotion to production | test report and reviewer sign-off |
| `bare-insert` | provides a measurable signal for acceptance criteria | documented decision record |
| `event-support` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `install` | must be verified before promotion to production | configuration diff and validation output |
| `operate` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `everything` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected deepseek-harness-setup, deepseek-ai, dsh-hooks-claude-code surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | no regression versus the established baseline |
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role deepseek-harness-setup` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as deepseek-harness-setup. Review the current state of deepseek-harness-setup and list the top three risks ordered by task success.

Act as deepseek-harness-setup. Produce a reversible plan to improve deepseek-ai with explicit verification commands and a rollback path.

Act as deepseek-harness-setup. Explain to a newcomer in Bangla and English why dsh-hooks-claude-code matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising deepseek-harness-setup without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "deepseek-harness-setup"
nexus vault bundle "deepseek-harness-setup"
nexus routelearn record --task "..." --predicted general --actual deepseek-harness-setup
nexus timeline add --role deepseek-harness-setup --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `deepseek-harness-setup` | operational boundary | `deepseek-harness-setup` |
| `deepseek-ai` | core concept to verify | `deepseek-harness-setup` |
| `dsh-hooks-claude-code` | core concept to verify | `deepseek-harness-setup` |
| `bare-insert` | core concept to verify | `deepseek-harness-setup` |
| `event-support` | design constraint | `deepseek-harness-setup` |
| `install` | design constraint | `deepseek-harness-setup` |
| `operate` | design constraint | `deepseek-harness-setup` |
| `everything` | measurement surface | `deepseek-harness-setup` |

### Search this handbook with the local vault

```bash
nexus vault search "deepseek-harness-setup" --prefix playbooks/roles
nexus vault bundle "deepseek-harness-setup deepseek-harness-setup"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
