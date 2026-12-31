# instinct-export

> Role ID: `instinct-export` · Category: `commands` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Export instincts from project/global scope to a file # Instinct Export Command Exports instincts to a shareable format. Perfect for: - Sharing with teammates - Transferring to a new machine - Contributing to project conventions ## Usage ``` /instinct-export # Export all personal instincts /instinct-export --domain testing # Export only testing instincts /instinct-export --min-confidence 0.7 # Only export high-confidence instincts /instinct-export --output team-instincts.yaml /instinct-export --scope project --output project-instincts.yaml ``` ## What to Do 1. Detect current project context 2. Load instincts by selected scope: - `project`: current project only - `global`: global only - `all`: project + global merged (default) 3. Apply filters (`--domain`, `--min-confidence`) 4. Write YAML-style export to file (or stdout if no output path provided) ## Output Format Creates a YAML file: ```yaml # Instincts Export # Generated: 2025-01-22 # Source: personal # Count: 12 instincts --- id: prefer-functional-style trigger: "when writing new functions" confidence: 0.8 domain: code-style source: session-observation scope: project project_id: a1b2c3d4e5f6 project_name: my-app --- # Prefer Functional Style ## Action Use functional patterns over classes. ``` ## Flags - `--domain <name>`: Export only specified domain - `--min-confidence <n>`: Minimum confidence threshold - `--output <file>`: Output file path (prints to stdout when omitted) - `--scope <project|global|all>`: Export scope (default: `all`)

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: instinct-export, export, instincts, project, global, scope।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `instinct-export`
- `export`
- `instincts`
- `project`
- `global`
- `scope`
- `file`
- `export instincts`
- `instincts project`
- `project global`
- `global scope`
- `scope file`

### Invocation

```bash
nexus ask "<task>" --role instinct-export
nexus prompt --role instinct-export
nexus team role instinct-export
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `instinct-export` | must be verified before promotion to production | test report and reviewer sign-off |
| `export` | must be verified before promotion to production | configuration diff and validation output |
| `instincts` | must be verified before promotion to production | configuration diff and validation output |
| `project` | provides a measurable signal for acceptance criteria | documented decision record |
| `global` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `scope` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `file` | provides a measurable signal for acceptance criteria | documented decision record |
| `export instincts` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected instinct-export, export, instincts surface and its owners.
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

Escalate when an irreversible action is requested without approval.
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role instinct-export` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as instinct-export. Review the current state of instinct-export and list the top three risks ordered by task success.

Act as instinct-export. Produce a reversible plan to improve export with explicit verification commands and a rollback path.

Act as instinct-export. Explain to a newcomer in Bangla and English why instincts matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising instinct-export without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "instinct-export"
nexus vault bundle "instinct-export"
nexus routelearn record --task "..." --predicted general --actual instinct-export
nexus timeline add --role instinct-export --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `instinct-export` | design constraint | `instinct-export` |
| `export` | design constraint | `instinct-export` |
| `instincts` | operational boundary | `instinct-export` |
| `project` | design constraint | `instinct-export` |
| `global` | operational boundary | `instinct-export` |
| `scope` | measurement surface | `instinct-export` |
| `file` | core concept to verify | `instinct-export` |
| `export instincts` | operational boundary | `instinct-export` |

### Search this handbook with the local vault

```bash
nexus vault search "instinct-export" --prefix playbooks/roles
nexus vault bundle "instinct-export instinct-export"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
