# safety-guard

> Role ID: `safety-guard` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Guard against destructive operations with three modes: Careful intercepts dangerous commands (rm -rf, git push --force, DROP TABLE) for confirmation, Freeze locks writes to one directory, and Guard combines both via PreToolUse hooks. Use when working on production systems, running agents autonomously, restricting edits to a directory, or during migrations, deploys, and data changes. # Safety Guard — Prevent Destructive Operations ## When to Use - When working on production systems - When agents are running autonomously (full-auto mode) - When you want to restrict edits to a specific directory - During sensitive operations (migrations, deploys, data changes) ## How It Works Three modes of protection: ### Mode 1: Careful Mode Intercepts destructive commands before execution and warns: ``` Watched patterns: - rm -rf (especially /, ~, or project root) - git push --force - git reset --hard - git checkout . (discard all changes) - DROP TABLE / DROP DATABASE - docker system prune - kubectl delete - chmod 777 - sudo rm - npm publish (accidental publishes) - Any command with --no-verify ``` When detected: shows what the command does, asks for confirmation, suggests safer alternative. ### Mode 2: Freeze Mode Locks file edits to a specific directory tree: ``` /safety-guard freeze src/components/ ``` Any Write/Edit outside `src/components/` is blocked with an explanation. Useful when you want an agent to focus on one area without touching unrelated code. ### Mode 3: Guard Mode (Careful + Freeze combined) Both protections active. Maximum safety for autonomous agents. ``` /safety-guard guard --dir src/api/ --allow-read-all ``` Agents can read anything but only write to `src/api/`. Destructive commands are blocked everywhere. ### Unlock ``` /safety-guard off ``` ## Implementation Uses PreToolUse hooks to intercept Bash, Write, Edit, and MultiEdit tool calls. Checks the command/path against the active rules before allowing execution. ## Integration - Enable by default for `codex -a never` sessions - Pair with observability risk scoring in ECC 2.0 - Logs all blocked actions to `~/.claude/safety-guard.log`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: safety-guard, guard, against, destructive, operations, three।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: blue-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `safety-guard`
- `guard`
- `against`
- `destructive`
- `operations`
- `three`
- `modes`
- `careful`
- `intercepts`
- `dangerous`
- `commands`
- `git`
- `push`
- `force`

### Invocation

```bash
nexus ask "<task>" --role safety-guard
nexus prompt --role safety-guard
nexus team role safety-guard
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `safety-guard` | directly affects reliability and user-visible behaviour | documented decision record |
| `guard` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `against` | must be verified before promotion to production | test report and reviewer sign-off |
| `destructive` | shapes design decisions in skills | documented decision record |
| `operations` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `three` | shapes design decisions in skills | test report and reviewer sign-off |
| `modes` | a common source of silent regressions when changed | documented decision record |
| `careful` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected safety-guard, guard, against surface and its owners.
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

Escalate when an assumption fails verification twice.
Primary teams: blue-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role safety-guard` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as safety-guard. Review the current state of safety-guard and list the top three risks ordered by task success.

Act as safety-guard. Produce a reversible plan to improve guard with explicit verification commands and a rollback path.

Act as safety-guard. Explain to a newcomer in Bangla and English why against matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising safety-guard without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "safety-guard"
nexus vault bundle "safety-guard"
nexus routelearn record --task "..." --predicted general --actual safety-guard
nexus timeline add --role safety-guard --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `safety-guard` | core concept to verify | `safety-guard` |
| `guard` | review criterion | `safety-guard` |
| `against` | design constraint | `safety-guard` |
| `destructive` | measurement surface | `safety-guard` |
| `operations` | core concept to verify | `safety-guard` |
| `three` | review criterion | `safety-guard` |
| `modes` | core concept to verify | `safety-guard` |
| `careful` | review criterion | `safety-guard` |

### Search this handbook with the local vault

```bash
nexus vault search "safety-guard" --prefix playbooks/roles
nexus vault bundle "safety-guard safety-guard"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
