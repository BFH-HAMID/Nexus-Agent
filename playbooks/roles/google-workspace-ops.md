# google-workspace-ops

> Role ID: `google-workspace-ops` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Operate across Google Drive, Docs, Sheets, and Slides as one workflow surface for plans, trackers, decks, and shared documents. Use when the user needs to find, summarize, edit, migrate, or clean up Google Workspace assets without dropping to raw tool calls. # Google Workspace Ops This skill is for operating shared docs, spreadsheets, and decks as working systems, not just editing one file in isolation. ## When to Use - User needs to find a doc, sheet, or deck and update it in place - Consolidating plans, trackers, notes, or customer lists stored in Google Drive - Cleaning or restructuring a shared spreadsheet - Importing, repairing, or reformatting a Google Slides deck - Producing summaries from Docs, Sheets, or Slides for decision-making ## Preferred Tool Surface Use Google Drive as the entry point, then switch to the right specialist: - Google Docs for text-heavy docs - Google Sheets for tabular work, formulas, and charts - Google Slides for decks, imports, template migration, and cleanup Do not guess structure from filenames alone. Inspect first. ## Workflow ### 1. Find the asset Start with the Drive search surface to locate: - the exact file - sibling assets - likely duplicates - recently modified versions If several documents look similar, confirm by title, owner, modified time, or folder. ### 2. Inspect before editing Before making changes: - summarize current structure - identify tabs, headings, or slide count - detect whether the task is local cleanup or structural surgery Pick the smallest tool that can safely perform the work. ### 3. Edit with precision - For Docs: use index-aware edits, not vague rewrites - For Sheets: operate on explicit tabs and ranges - For Slides: distinguish content edits from visual cleanup or template migration If the requested work is visual or layout-sensitive, iterate with inspection and verification instead of one giant blind update. ### 4. Keep the working system clean When the file is part of a larger workflow, also surface: - duplicate trackers - outdated decks - stale docs vs canonical docs - whether the asset should be archived, merged, or renamed ## Output Format Use: ```text ASSET - file name - type - why this is the right file CURRENT STATE - structure summary - key problems or blockers ACTION - edits made or recommended FOLLOW-UPS - archive / merge / duplicate cleanup / next file to update ``` ## Good Use Cases - "Find the active planning doc and condense it" - "Clean up this customer spreadsheet and show me the churn-risk rows" - "Import this deck into Slides and make it presentable" - "Find the current tracker, not the stale duplicate"

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: google-workspace-ops, operate, across, google, drive, docs।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: communication-workspace-ops-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `google-workspace-ops`
- `operate`
- `across`
- `google`
- `drive`
- `docs`
- `sheets`
- `slides`
- `workflow`
- `surface`
- `plans`
- `trackers`
- `decks`
- `shared`

### Invocation

```bash
nexus ask "<task>" --role google-workspace-ops
nexus prompt --role google-workspace-ops
nexus team role google-workspace-ops
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `google-workspace-ops` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `operate` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `across` | must be verified before promotion to production | test report and reviewer sign-off |
| `google` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `drive` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `docs` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `sheets` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `slides` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected google-workspace-ops, operate, across surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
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

Escalate when an assumption fails verification twice.
Primary teams: communication-workspace-ops-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role google-workspace-ops` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as google-workspace-ops. Review the current state of google-workspace-ops and list the top three risks ordered by task success.

Act as google-workspace-ops. Produce a reversible plan to improve operate with explicit verification commands and a rollback path.

Act as google-workspace-ops. Explain to a newcomer in Bangla and English why across matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising google-workspace-ops without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "google-workspace-ops"
nexus vault bundle "google-workspace-ops"
nexus routelearn record --task "..." --predicted general --actual google-workspace-ops
nexus timeline add --role google-workspace-ops --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `google-workspace-ops` | operational boundary | `google-workspace-ops` |
| `operate` | operational boundary | `google-workspace-ops` |
| `across` | review criterion | `google-workspace-ops` |
| `google` | operational boundary | `google-workspace-ops` |
| `drive` | core concept to verify | `google-workspace-ops` |
| `docs` | measurement surface | `google-workspace-ops` |
| `sheets` | measurement surface | `google-workspace-ops` |
| `slides` | operational boundary | `google-workspace-ops` |

### Search this handbook with the local vault

```bash
nexus vault search "google-workspace-ops" --prefix playbooks/roles
nexus vault bundle "google-workspace-ops google-workspace-ops"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
