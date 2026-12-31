# instinct-import

> Role ID: `instinct-import` · Category: `commands` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Import instincts from file or URL into project/global scope # Instinct Import Command ## Implementation Run the instinct CLI using the plugin root path: ```bash python3 "${CLAUDE_PLUGIN_ROOT}/skills/continuous-learning-v2/scripts/instinct-cli.py" import <file-or-url> [--dry-run] [--force] [--min-confidence 0.7] [--scope project|global] ``` Or if `CLAUDE_PLUGIN_ROOT` is not set (manual installation): ```bash python3 ~/.claude/skills/continuous-learning-v2/scripts/instinct-cli.py import <file-or-url> ``` Import instincts from local file paths or HTTP(S) URLs. ## Usage ``` /instinct-import team-instincts.yaml /instinct-import https://github.com/org/repo/instincts.yaml /instinct-import team-instincts.yaml --dry-run /instinct-import team-instincts.yaml --scope global --force ``` ## What to Do 1. Fetch the instinct file (local path or URL) 2. Parse and validate the format 3. Check for duplicates with existing instincts 4. Merge or add new instincts 5. Save to inherited instincts directory: - Project scope: `~/.claude/homunculus/projects/<project-id>/instincts/inherited/` - Global scope: `~/.claude/homunculus/instincts/inherited/` ## Import Process ``` Importing instincts from: team-instincts.yaml ================================================ Found 12 instincts to import. Analyzing conflicts... ## New Instincts (8) These will be added: ✓ use-zod-validation (confidence: 0.7) ✓ prefer-named-exports (confidence: 0.65) ✓ test-async-functions (confidence: 0.8) ... ## Duplicate Instincts (3) Already have similar instincts: WARNING: prefer-functional-style Local: 0.8 confidence, 12 observations Import: 0.7 confidence → Keep local (higher confidence) WARNING: test-first-workflow Local: 0.75 confidence Import: 0.9 confidence → Update to import (higher confidence) Import 8 new, update 1? ``` ## Merge Behavior When importing an instinct with an existing ID: - Higher-confidence import becomes an update candidate - Equal/lower-confidence import is skipped - User confirms unless `--force` is used ## Source Tracking Imported instincts are marked with: ```yaml source: inherited scope: project imported_from: "team-instincts.yaml" project_id: "a1b2c3d4e5f6" project_name: "my-project" ``` ## Flags - `--dry-run`: Preview without importing - `--force`: Skip confirmation prompt - `--min-confidence <n>`: Only import instincts above threshold - `--scope <project|global>`: Select target scope (default: `project`) ## Output After import: ``` PASS: Import complete! Added: 8 instincts Updated: 1 instinct Skipped: 3 instincts (equal/higher confidence already exists) New instincts saved to: ~/.claude/homunculus/instincts/inherited/ Run /instinct-status to see all instincts. ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: instinct-import, import, instincts, file, url, project।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `instinct-import`
- `import`
- `instincts`
- `file`
- `url`
- `project`
- `global`
- `scope`
- `import instincts`
- `instincts file`
- `file url`
- `url project`
- `project global`
- `global scope`

### Invocation

```bash
nexus ask "<task>" --role instinct-import
nexus prompt --role instinct-import
nexus team role instinct-import
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `instinct-import` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `import` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `instincts` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `file` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `url` | directly affects reliability and user-visible behaviour | documented decision record |
| `project` | must be verified before promotion to production | audit log or reproducible transcript |
| `global` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `scope` | a common source of silent regressions when changed | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected instinct-import, import, instincts surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | documented with a pass/fail artefact |
| G3 | clarity | verified both in CI and on a realistic sample |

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
| Root cause crosses domain boundaries | `nexus teams role instinct-import` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as instinct-import. Review the current state of instinct-import and list the top three risks ordered by task success.

Act as instinct-import. Produce a reversible plan to improve import with explicit verification commands and a rollback path.

Act as instinct-import. Explain to a newcomer in Bangla and English why instincts matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising instinct-import without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "instinct-import"
nexus vault bundle "instinct-import"
nexus routelearn record --task "..." --predicted general --actual instinct-import
nexus timeline add --role instinct-import --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `instinct-import` | review criterion | `instinct-import` |
| `import` | measurement surface | `instinct-import` |
| `instincts` | design constraint | `instinct-import` |
| `file` | design constraint | `instinct-import` |
| `url` | review criterion | `instinct-import` |
| `project` | operational boundary | `instinct-import` |
| `global` | operational boundary | `instinct-import` |
| `scope` | design constraint | `instinct-import` |

### Search this handbook with the local vault

```bash
nexus vault search "instinct-import" --prefix playbooks/roles
nexus vault bundle "instinct-import instinct-import"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
