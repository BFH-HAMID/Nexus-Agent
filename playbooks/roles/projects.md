# projects

> Role ID: `projects` · Category: `commands` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

List known projects and their instinct statistics # Projects Command List project registry entries and per-project instinct/observation counts for continuous-learning-v2. ## Implementation Run the instinct CLI using the plugin root path: ```bash python3 "${CLAUDE_PLUGIN_ROOT}/skills/continuous-learning-v2/scripts/instinct-cli.py" projects ``` Or if `CLAUDE_PLUGIN_ROOT` is not set (manual installation): ```bash python3 ~/.claude/skills/continuous-learning-v2/scripts/instinct-cli.py projects ``` ## Usage ```bash /projects ``` ## What to Do 1. Read `~/.claude/homunculus/projects.json` 2. For each project, display: - Project name, id, root, remote - Personal and inherited instinct counts - Observation event count - Last seen timestamp 3. Also display global instinct totals

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: projects, list, known, instinct, statistics, projects list।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `projects`
- `list`
- `known`
- `instinct`
- `statistics`
- `projects list`
- `list known`
- `known projects`
- `projects instinct`
- `instinct statistics`

### Invocation

```bash
nexus ask "<task>" --role projects
nexus prompt --role projects
nexus team role projects
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `projects` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `list` | must be verified before promotion to production | test report and reviewer sign-off |
| `known` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `instinct` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `statistics` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `projects list` | directly affects reliability and user-visible behaviour | documented decision record |
| `list known` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `known projects` | a common source of silent regressions when changed | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected projects, list, known surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role projects` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as projects. Review the current state of projects and list the top three risks ordered by task success.

Act as projects. Produce a reversible plan to improve list with explicit verification commands and a rollback path.

Act as projects. Explain to a newcomer in Bangla and English why known matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising projects without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "projects"
nexus vault bundle "projects"
nexus routelearn record --task "..." --predicted general --actual projects
nexus timeline add --role projects --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `projects` | design constraint | `projects` |
| `list` | design constraint | `projects` |
| `known` | design constraint | `projects` |
| `instinct` | measurement surface | `projects` |
| `statistics` | measurement surface | `projects` |
| `projects list` | measurement surface | `projects` |
| `list known` | operational boundary | `projects` |
| `known projects` | design constraint | `projects` |

### Search this handbook with the local vault

```bash
nexus vault search "projects" --prefix playbooks/roles
nexus vault bundle "projects projects"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
