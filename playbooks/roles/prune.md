# prune

> Role ID: `prune` · Category: `commands` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Delete pending instincts older than 30 days that were never promoted. Thin CLI wrapper for continuous-learning-v2's instinct-cli.py prune command; use to clean up stale pending instincts that were never reviewed or promoted. # Prune Pending Instincts Remove expired pending instincts that were auto-generated but never reviewed or promoted. ## Implementation Run the instinct CLI using the plugin root path: ```bash python3 "${CLAUDE_PLUGIN_ROOT}/skills/continuous-learning-v2/scripts/instinct-cli.py" prune ``` Or if `CLAUDE_PLUGIN_ROOT` is not set (manual installation): ```bash python3 ~/.claude/skills/continuous-learning-v2/scripts/instinct-cli.py prune ``` ## Usage ``` /prune # Delete instincts older than 30 days /prune --max-age 60 # Custom age threshold (days) /prune --dry-run # Preview without deleting ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: continuous-learning-v2, instinct-cli.py, prune, delete, pending, instincts।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `continuous-learning-v2`
- `instinct-cli.py`
- `prune`
- `delete`
- `pending`
- `instincts`
- `older`
- `than`
- `days`
- `were`
- `never`
- `promoted`
- `thin`
- `cli`

### Invocation

```bash
nexus ask "<task>" --role prune
nexus prompt --role prune
nexus team role prune
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `continuous-learning-v2` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `instinct-cli.py` | a common source of silent regressions when changed | configuration diff and validation output |
| `prune` | must be verified before promotion to production | test report and reviewer sign-off |
| `delete` | must be verified before promotion to production | documented decision record |
| `pending` | provides a measurable signal for acceptance criteria | documented decision record |
| `instincts` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `older` | shapes design decisions in commands | benchmark or telemetry snapshot |
| `than` | directly affects reliability and user-visible behaviour | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected continuous-learning-v2, instinct-cli.py, prune surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role prune` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as prune. Review the current state of continuous-learning-v2 and list the top three risks ordered by task success.

Act as prune. Produce a reversible plan to improve instinct-cli.py with explicit verification commands and a rollback path.

Act as prune. Explain to a newcomer in Bangla and English why prune matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising continuous-learning-v2 without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "prune"
nexus vault bundle "prune"
nexus routelearn record --task "..." --predicted general --actual prune
nexus timeline add --role prune --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `continuous-learning-v2` | operational boundary | `prune` |
| `instinct-cli.py` | measurement surface | `prune` |
| `prune` | design constraint | `prune` |
| `delete` | review criterion | `prune` |
| `pending` | measurement surface | `prune` |
| `instincts` | review criterion | `prune` |
| `older` | design constraint | `prune` |
| `than` | operational boundary | `prune` |

### Search this handbook with the local vault

```bash
nexus vault search "prune" --prefix playbooks/roles
nexus vault bundle "continuous-learning-v2 continuous-learning-v2"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
