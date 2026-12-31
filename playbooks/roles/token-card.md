# token-card

> Role ID: `token-card` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Render a token-usage stat card from local Claude Code, Codex, Gemini CLI, and OpenCode session logs and commit it into the repository as a file. Use when someone wants a current usage figure in a README, or asks for a shareable card of their coding-agent activity. # Token Card Produce an SVG card summarising this machine's AI coding agent usage — total tokens, equivalent API cost, current streak, and the split across agents — and write it into the working tree as a file the README can reference. The card is a committed artifact rather than a hosted image, so it renders from the repository itself and does not depend on a third-party endpoint staying up. ## When to Activate - Someone wants a usage figure visible in a README or docs page. - Someone asks for a shareable summary of their agent activity across tools. Use `/cost-report` instead when the question is "what did I spend this week". The two read different sources and produce different things: | | `/cost-report` | Token Card | |---|---|---| | Source | `~/.claude/metrics/costs.jsonl`, written by ECC's `stop:cost-tracker` hook | The agents' own session logs | | Agents | Claude Code | Claude Code, Codex, Gemini CLI, OpenCode | | Output | Terminal summary, optional CSV | An SVG file committed to the repo | ## The tool this runs `@tokenchit/cli`, MIT licensed: <https://github.com/iyashjayesh/tokenchit> **Pinned to an exact version, deliberately.** `@latest` resolves to whatever the registry currently serves, and this tool reads local session logs — so a compromised future release would be executed with access to them before anyone had reviewed it. Pin, and raise the pin knowingly: ```bash TOKENCHIT_VERSION=0.10.0 ``` To check the pinned artifact before running it the first time: ```bash npm view @tokenchit/cli@0.10.0 dist.integrity dist.tarball ``` ## Workflow 1. **Ask before the first download.** `npx` fetches the package from the npm registry and executes it. That is a remote download of code that will read local logs, so get explicit confirmation from the user before the first run on a machine. If they decline, stop here and say what would have run. 2. **Configure, unless this is a dry run.** If `.tokenchit.json` is absent, run: ```bash npx -y @tokenchit/cli@0.10.0 init ``` It detects which agents have logs on this machine and records them. The file is meant to be committed and never contains a credential. **Skip this entirely when the user passed `--dry-run`**, and report that `.tokenchit.json` *would* be created. A preview that writes a config file is not a preview. 3. **Render the card.** The bare command writes to the configured output — `tokenchit.svg` unless `.tokenchit.json` names another path: ```bash npx -y @tokenchit/cli@0.10.0 sync ``` Append only the flags the user actually asked for, each spelled exactly as below. Do not copy a placeholder into the command — `sync` ignores an unrecognised positional argument rather than refusing it, so a bracketed `[--dry-run]` reaches the CLI as junk and the card is written anyway, which is the opposite of what was asked. | Flag | Effect | |---|---| | `--out <path>` | Write somewhere other than the configured output | | `--theme auto` \| `light` \| `dark` | Card theme; `auto` adapts to the reader's system | | `--dry-run` | Print what would be written and touch nothing | `sync` reads local files and sends nothing: no prompts, no code, no file contents leave the machine, and it transmits nothing to any server. The npx invocation around it is a registry download — that is the network access in this workflow, and step 1 is where it is agreed. 4. **Report and offer.** Print the figures it produced — tokens, equivalent cost, streak, per-agent split — and the path written. If the repository has a README that does not yet reference the card, offer to add: ```markdown ![tokenchit](./tokenchit.svg) ``` `sync` prints the path relative to the repository root. A Markdown image resolves relative to the file it sits in, so rewrite it for the README being edited: a card at `docs/usage.svg` is `./docs/usage.svg` from the root README but `../usage.svg` from `docs/zh-CN/README.md`. Pasting the printed path into a nested README points at `docs/zh-CN/docs/usage.svg` and renders broken. Do not edit the README without being asked. Stop after step 4. Publishing to the public leaderboard is a separate `publish` command that requires explicit opt-in, and is not part of this workflow — run it only if the user asks for it by name. `unpublish` removes the row and the account again. ## Output The path of the SVG, the figures it contains, and the markdown snippet for referencing it. On a dry run: what would have been written, and nothing on disk changed. ## Notes - Requires Node.js 22 or newer (the package declares `engines: { node: ">=22" }`). Nothing is installed globally; `npx` fetches the pinned version per run. - Reads token counts and timestamps only.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: token-card, token-usage, coding-agent, render, stat, card।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `token-card`
- `token-usage`
- `coding-agent`
- `render`
- `stat`
- `card`
- `local`
- `claude`
- `code`
- `codex`
- `gemini`
- `cli`
- `opencode`
- `session`

### Invocation

```bash
nexus ask "<task>" --role token-card
nexus prompt --role token-card
nexus team role token-card
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `token-card` | shapes design decisions in skills | test report and reviewer sign-off |
| `token-usage` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `coding-agent` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `render` | must be verified before promotion to production | audit log or reproducible transcript |
| `stat` | shapes design decisions in skills | audit log or reproducible transcript |
| `card` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `local` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `claude` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected token-card, token-usage, coding-agent surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role token-card` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as token-card. Review the current state of token-card and list the top three risks ordered by task success.

Act as token-card. Produce a reversible plan to improve token-usage with explicit verification commands and a rollback path.

Act as token-card. Explain to a newcomer in Bangla and English why coding-agent matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising token-card without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "token-card"
nexus vault bundle "token-card"
nexus routelearn record --task "..." --predicted general --actual token-card
nexus timeline add --role token-card --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `token-card` | design constraint | `token-card` |
| `token-usage` | design constraint | `token-card` |
| `coding-agent` | design constraint | `token-card` |
| `render` | review criterion | `token-card` |
| `stat` | measurement surface | `token-card` |
| `card` | design constraint | `token-card` |
| `local` | review criterion | `token-card` |
| `claude` | measurement surface | `token-card` |

### Search this handbook with the local vault

```bash
nexus vault search "token-card" --prefix playbooks/roles
nexus vault bundle "token-card token-card"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
