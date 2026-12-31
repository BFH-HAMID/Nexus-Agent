# scope-creep-detector

> Role ID: `scope-creep-detector` · Category: `agent-skills` · Agent: `default` · Source: `awesome-llm-apps.yaml`

## 1. Mission

Analyzes git diffs against a stated intent to detect scope creep, unrelated files, broad pull requests, changes that grew beyond a fix, dependency additions, public API renames, config or CI edits, oversized hunks, and formatting-only files. Use when the user asks whether a change grew beyond the fix, a PR is too broad, or what unrelated stuff they touched, and wants keep, split, or justify guidan [... truncated on import] # Scope Creep Detector A one-line fix should not require a reviewer to reverse-engineer fourteen files across three subsystems. This skill compares a git diff with its stated intent, surfaces scope signals, and turns them into keep, split, or justify decisions. Everything runs locally. The script makes no network calls and does not change the working tree, index, commits, or branches. ## When to use - Before opening a pull request whose diff may have grown beyond its intent - When a bug fix touches unexpected files or subsystems - When the user asks whether staged changes are too broad - When a diff includes dependency, public API, config, CI, or build changes - When the user wants a concrete split plan for a mixed change ## When not to use - Formatting code, running a linter, or writing a commit message - Reviewing correctness, security, or test quality inside an agreed scope - Measuring historical project growth across many commits - Editing or reverting files without the user's approval ## Establish the intent Use the user's one-line intent when available. Keep it concrete, such as `fix null dereference in parser` or `add retry limit to webhook delivery`. If no intent was given, the script falls back to the current branch name. If that name is generic, detached, or unrelated to the work, ask for one line of intent before treating relatedness as meaningful. ## Run the classifier Run from this skill directory and point `--repo` at the target repository. Working tree diff: ```bash python3 scripts/scope_creep.py --repo /path/to/repo \ --intent "fix null dereference in parser" --json ``` Staged diff: ```bash python3 scripts/scope_creep.py --repo /path/to/repo --staged \ --intent "fix null dereference in parser" --json ``` Branch diff against a merge base: ```bash python3 scripts/scope_creep.py --repo /path/to/repo --base main \ --intent "fix null dereference in parser" --json ``` Saved diff or stdin: ```bash python3 scripts/scope_creep.py --diff change.diff --intent "parser fix" --json git diff --staged | python3 scripts/scope_creep.py --diff - \ --intent "parser fix" --json ``` Use `--hunk-threshold` only when the repository has a documented reason to change the default churn threshold. Do not tune the threshold merely to make a warning disappear. ## Interpret the JSON Read [references/scope-signals.md](references/scope-signals.md) before making a recommendation. Treat the classifier as triage evidence, not proof of authorial intent. - `in_scope`: file paths with at least one intent/path keyword overlap - `likely_creep`: paths without overlap, with the reason and detected signals - `new_deps`: dependencies introduced in supported manifest formats - `api_renames`: nearby removed and added public function or class declarations - `config_edits`: CI, container, build, YAML, and TOML changes - `stats`: churn, subsystem counts, oversized hunks, and formatting-only files Empty arrays are evidence too. Say that no signal was detected, not that the diff is guaranteed to be in scope. ## Recommend keep, split, or justify Give every item in `likely_creep` one disposition: 1. **Keep** when the path is necessary for the stated intent and the connection is direct. Explain the connection in one sentence. 2. **Split** when it can land independently, belongs to another subsystem, or introduces a dependency, API rename, config edit, or large hunk that is not required for the intent. Name the files or hunks for the follow-up change. 3. **Justify** when a cross-cutting edit cannot be separated safely. State the invariant or build constraint that requires it and call out reviewer risk. Prefer split when evidence is ambiguous. Never claim that a zero overlap score proves a file is unrelated. Path vocabulary is a cheap, deterministic proxy. ## Write the scope report Use this compact structure: 1. Intent and diff source 2. Files and subsystems touched, with total additions and deletions 3. In-scope changes 4. Likely creep with signal evidence 5. Keep, split, or justify table 6. Proposed follow-up grouping, if any Name file paths and hunk headers. For an oversized mixed hunk, explain that the script cannot split it automatically and describe the smallest coherent edit. Ask before applying any split, revert, staging, or commit operation. ## Files - `scripts/scope_creep.py`: deterministic unified-diff parser and classifier - `references/scope-signals.md`: signal definitions, thresholds, and limits

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: scope-creep-detector, formatting-only, analyzes, git, diffs, against।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: remaining-specialists।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `scope-creep-detector`
- `formatting-only`
- `analyzes`
- `git`
- `diffs`
- `against`
- `stated`
- `intent`
- `detect`
- `scope`
- `creep`
- `unrelated`
- `files`
- `broad`

### Invocation

```bash
nexus ask "<task>" --role scope-creep-detector
nexus prompt --role scope-creep-detector
nexus team role scope-creep-detector
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `scope-creep-detector` | shapes design decisions in agent-skills | benchmark or telemetry snapshot |
| `formatting-only` | must be verified before promotion to production | audit log or reproducible transcript |
| `analyzes` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `git` | shapes design decisions in agent-skills | benchmark or telemetry snapshot |
| `diffs` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `against` | shapes design decisions in agent-skills | audit log or reproducible transcript |
| `stated` | must be verified before promotion to production | audit log or reproducible transcript |
| `intent` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected scope-creep-detector, formatting-only, analyzes surface and its owners.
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
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | measured on a reproducible workload |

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
Primary teams: remaining-specialists.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role scope-creep-detector` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as scope-creep-detector. Review the current state of scope-creep-detector and list the top three risks ordered by task success.

Act as scope-creep-detector. Produce a reversible plan to improve formatting-only with explicit verification commands and a rollback path.

Act as scope-creep-detector. Explain to a newcomer in Bangla and English why analyzes matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising scope-creep-detector without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "scope-creep-detector"
nexus vault bundle "scope-creep-detector"
nexus routelearn record --task "..." --predicted general --actual scope-creep-detector
nexus timeline add --role scope-creep-detector --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `scope-creep-detector` | design constraint | `scope-creep-detector` |
| `formatting-only` | design constraint | `scope-creep-detector` |
| `analyzes` | design constraint | `scope-creep-detector` |
| `git` | operational boundary | `scope-creep-detector` |
| `diffs` | core concept to verify | `scope-creep-detector` |
| `against` | measurement surface | `scope-creep-detector` |
| `stated` | review criterion | `scope-creep-detector` |
| `intent` | review criterion | `scope-creep-detector` |

### Search this handbook with the local vault

```bash
nexus vault search "scope-creep-detector" --prefix playbooks/roles
nexus vault bundle "scope-creep-detector scope-creep-detector"
```

---

*Generated from the installed role definition (`awesome-llm-apps.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
