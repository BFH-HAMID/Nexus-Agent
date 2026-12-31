# promote

> Role ID: `promote` · Category: `commands` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Promote project-scoped instincts to global scope # Promote Command Promote instincts from project scope to global scope in continuous-learning-v2. ## Implementation Run the instinct CLI using the plugin root path: ```bash python3 "${CLAUDE_PLUGIN_ROOT}/skills/continuous-learning-v2/scripts/instinct-cli.py" promote [instinct-id] [--force] [--dry-run] ``` Or if `CLAUDE_PLUGIN_ROOT` is not set (manual installation): ```bash python3 ~/.claude/skills/continuous-learning-v2/scripts/instinct-cli.py promote [instinct-id] [--force] [--dry-run] ``` ## Usage ```bash /promote # Auto-detect promotion candidates /promote --dry-run # Preview auto-promotion candidates /promote --force # Promote all qualified candidates without prompt /promote grep-before-edit # Promote one specific instinct from current project ``` ## What to Do 1. Detect current project 2. If `instinct-id` is provided, promote only that instinct (if present in current project) 3. Otherwise, find cross-project candidates that: - Appear in at least 2 projects - Meet confidence threshold 4. Write promoted instincts to `~/.claude/homunculus/instincts/personal/` with `scope: global`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: project-scoped, promote, instincts, global, scope, promote instincts।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `project-scoped`
- `promote`
- `instincts`
- `global`
- `scope`
- `promote instincts`
- `instincts global`
- `global scope`

### Invocation

```bash
nexus ask "<task>" --role promote
nexus prompt --role promote
nexus team role promote
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `project-scoped` | a common source of silent regressions when changed | documented decision record |
| `promote` | shapes design decisions in commands | test report and reviewer sign-off |
| `instincts` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `global` | must be verified before promotion to production | test report and reviewer sign-off |
| `scope` | must be verified before promotion to production | configuration diff and validation output |
| `promote instincts` | shapes design decisions in commands | test report and reviewer sign-off |
| `instincts global` | a common source of silent regressions when changed | configuration diff and validation output |
| `global scope` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected project-scoped, promote, instincts surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role promote` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as promote. Review the current state of project-scoped and list the top three risks ordered by task success.

Act as promote. Produce a reversible plan to improve promote with explicit verification commands and a rollback path.

Act as promote. Explain to a newcomer in Bangla and English why instincts matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising project-scoped without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "promote"
nexus vault bundle "promote"
nexus routelearn record --task "..." --predicted general --actual promote
nexus timeline add --role promote --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `project-scoped` | review criterion | `promote` |
| `promote` | design constraint | `promote` |
| `instincts` | core concept to verify | `promote` |
| `global` | review criterion | `promote` |
| `scope` | measurement surface | `promote` |
| `promote instincts` | measurement surface | `promote` |
| `instincts global` | design constraint | `promote` |
| `global scope` | core concept to verify | `promote` |

### Search this handbook with the local vault

```bash
nexus vault search "promote" --prefix playbooks/roles
nexus vault bundle "project-scoped project-scoped"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
