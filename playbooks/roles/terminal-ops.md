# terminal-ops

> Role ID: `terminal-ops` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Evidence-first repo execution workflow for ECC. Use when the user wants a command run, a repo checked, a CI failure debugged, or a narrow fix pushed with exact proof of what was executed and verified. # Terminal Ops Use this when the user wants real repo execution: run commands, inspect git state, debug CI or builds, make a narrow fix, and report exactly what changed and what was verified. This skill is intentionally narrower than general coding guidance. It is an operator workflow for evidence-first terminal execution. ## Skill Stack Pull these ECC-native skills into the workflow when relevant: - `verification-loop` for exact proving steps after changes - `tdd-workflow` when the right fix needs regression coverage - `security-review` when secrets, auth, or external inputs are involved - `github-ops` when the task depends on CI runs, PR state, or release status - `knowledge-ops` when the verified outcome needs to be captured into durable project context ## When to Use - user says "fix", "debug", "run this", "check the repo", or "push it" - the task depends on command output, git state, test results, or a verified local fix - the answer must distinguish changed locally, verified locally, committed, and pushed ## Guardrails - inspect before editing - stay read-only if the user asked for audit/review only - prefer repo-local scripts and helpers over improvised ad hoc wrappers - do not claim fixed until the proving command was rerun - do not claim pushed unless the branch actually moved upstream ## Workflow ### 1. Resolve the working surface Settle: - exact repo path - branch - local diff state - requested mode: - inspect - fix - verify - push ### 2. Read the failing surface first Before changing anything: - inspect the error - inspect the file or test - inspect git state - use any already-supplied logs or context before re-reading blindly ### 3. Keep the fix narrow Solve one dominant failure at a time: - use the smallest useful proving command first - only escalate to a bigger build/test pass after the local failure is addressed - if a command keeps failing with the same signature, stop broad retries and narrow scope ### 4. Report exact execution state Use exact status words: - inspected - changed locally - verified locally - committed - pushed - blocked ## Output Format ```text SURFACE - repo - branch - requested mode EVIDENCE - failing command / diff / test ACTION - what changed STATUS - inspected / changed locally / verified locally / committed / pushed / blocked ``` ## Pitfalls - do not work from stale memory when the live repo state can be read - do not widen a narrow fix into repo-wide churn - do not use destructive git commands - do not ignore unrelated local work ## Verification - the response names the proving command or test - git-related work names the repo path and branch - any push claim includes the target branch and exact result

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: terminal-ops, evidence-first, repo, execution, workflow, ecc।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: desktop-embedded-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `terminal-ops`
- `evidence-first`
- `repo`
- `execution`
- `workflow`
- `ecc`
- `user`
- `wants`
- `command`
- `run`
- `checked`
- `failure`
- `debugged`
- `narrow`

### Invocation

```bash
nexus ask "<task>" --role terminal-ops
nexus prompt --role terminal-ops
nexus team role terminal-ops
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `terminal-ops` | shapes design decisions in skills | test report and reviewer sign-off |
| `evidence-first` | shapes design decisions in skills | test report and reviewer sign-off |
| `repo` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `execution` | a common source of silent regressions when changed | documented decision record |
| `workflow` | shapes design decisions in skills | configuration diff and validation output |
| `ecc` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `user` | a common source of silent regressions when changed | documented decision record |
| `wants` | directly affects reliability and user-visible behaviour | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected terminal-ops, evidence-first, repo surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: desktop-embedded-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role terminal-ops` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as terminal-ops. Review the current state of terminal-ops and list the top three risks ordered by task success.

Act as terminal-ops. Produce a reversible plan to improve evidence-first with explicit verification commands and a rollback path.

Act as terminal-ops. Explain to a newcomer in Bangla and English why repo matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising terminal-ops without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "terminal-ops"
nexus vault bundle "terminal-ops"
nexus routelearn record --task "..." --predicted general --actual terminal-ops
nexus timeline add --role terminal-ops --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `terminal-ops` | design constraint | `terminal-ops` |
| `evidence-first` | measurement surface | `terminal-ops` |
| `repo` | design constraint | `terminal-ops` |
| `execution` | measurement surface | `terminal-ops` |
| `workflow` | design constraint | `terminal-ops` |
| `ecc` | operational boundary | `terminal-ops` |
| `user` | review criterion | `terminal-ops` |
| `wants` | design constraint | `terminal-ops` |

### Search this handbook with the local vault

```bash
nexus vault search "terminal-ops" --prefix playbooks/roles
nexus vault bundle "terminal-ops terminal-ops"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
