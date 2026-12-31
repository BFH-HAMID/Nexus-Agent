# skill-stocktake

> Role ID: `skill-stocktake` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Use when auditing Claude skills and commands for quality. Supports Quick Scan (changed skills only) and Full Stocktake modes with sequential subagent batch evaluation. # skill-stocktake Slash command (`/skill-stocktake`) that audits all Claude skills and commands using a quality checklist + AI holistic judgment. Supports two modes: Quick Scan for recently changed skills, and Full Stocktake for a complete review. ## Scope The command targets the following paths **relative to the directory where it is invoked**: | Path | Description | |------|-------------| | `~/.claude/skills/` | Global skills (all projects) | | `{cwd}/.claude/skills/` | Project-level skills (if the directory exists) | **At the start of Phase 1, the command explicitly lists which paths were found and scanned.** Directories named `.trash` are excluded from both scan modes: archived skills are not part of the live inventory. If an older `results.json` contains `.trash` entries, start a new Full Stocktake using the cache initialization below before resuming Quick Scan. An ordinary save merges entries and does not remove archived records. ### Targeting a specific project To include project-level skills, run from that project's root directory: ```bash cd ~/path/to/my-project /skill-stocktake ``` If the project has no `.claude/skills/` directory, only global skills and commands are evaluated. ## Modes | Mode | Trigger | Duration | |------|---------|---------| | Quick Scan | `results.json` exists (default) | 5–10 min | | Full Stocktake | `results.json` absent, or `/skill-stocktake full` | 20–30 min | The shell scripts require Bash, Node.js, and `jq` on `PATH`. **Results cache:** `~/.claude/skills/skill-stocktake/results.json` ## Quick Scan Flow Re-evaluate only skills that have changed since the last run (5–10 min). 1. Read `~/.claude/skills/skill-stocktake/results.json` 2. Run: `bash ~/.claude/skills/skill-stocktake/scripts/quick-diff.sh \ ~/.claude/skills/skill-stocktake/results.json` (Project dir is auto-detected from `$PWD/.claude/skills`; pass it explicitly only if needed) 3. If output is `[]`: report "No changes since last run." and stop 4. Re-evaluate only those changed files using the same Phase 2 criteria 5. Carry forward unchanged skills from previous results 6. Output only the diff 7. Run: `bash ~/.claude/skills/skill-stocktake/scripts/save-results.sh \ ~/.claude/skills/skill-stocktake/results.json <<< "$EVAL_RESULTS"` ## Full Stocktake Flow ### Phase 1 — Inventory Run this entire block in **one Bash invocation**. It prints the inventory for the agent and initializes a new full run only when there is no unfinished run to resume: ```bash ( set -euo pipefail SCAN_JSON=$(bash ~/.claude/skills/skill-stocktake/scripts/scan.sh) printf '%s\n' "$SCAN_JSON" RESULTS_JSON=~/.claude/skills/skill-stocktake/results.json CACHE_STATUS="" if [[ -f "$RESULTS_JSON" ]]; then CACHE_STATUS=$(jq -r '.batch_progress.status // ""' "$RESULTS_JSON") fi if [[ "$CACHE_STATUS" == "in_progress" ]]; then RESUMED_RESULTS=$(jq --slurpfile saved "$RESULTS_JSON" ' . as $inventory | $saved[0] | .skills = (.skills | to_entries | map(.key = (.value.path // .key)) | map(select(. as $entry | $entry.value.mtime != null and any($inventory.skills[]; .path == $entry.key and .mtime == $entry.value.mtime))) | from_entries) | .mode = "full" | .batch_progress = { total: ($inventory.skills | length), evaluated: (.skills | length), status: "in_progress" } ' <<< "$SCAN_JSON") bash ~/.claude/skills/skill-stocktake/scripts/save-results.sh \ "$RESULTS_JSON" --replace <<< "$RESUMED_RESULTS" else INITIAL_RESULTS=$(printf '%s\n' "$SCAN_JSON" | jq '{ mode: "full", skills: {}, batch_progress: {total: (.skills | length), evaluated: 0, status: "in_progress"} }') bash ~/.claude/skills/skill-stocktake/scripts/save-results.sh \ "$RESULTS_JSON" --replace <<< "$INITIAL_RESULTS" fi ) ``` The script enumerates skill files, extracts frontmatter, and collects UTC mtimes. Project dir is auto-detected from `$PWD/.claude/skills`; pass it explicitly only if needed. Present the scan summary and inventory table from the script output: ``` Scanning: ✓ ~/.claude/skills/ (17 files) ✗ {cwd}/.claude/skills/ (not found — global skills only) ``` | Skill | 7d use | 30d use | Description | |-------|--------|---------|-------------| Usage counts come from the optional `~/.claude/observations.jsonl` file (overridable with `SKILL_STOCKTAKE_OBSERVATIONS`), which Claude Code does not create by default. When the file is absent, `use_7d` and `use_30d` are JSON `null`; display them as **unmeasured** in inventory and summary tables. A numeric `0` means the file exists but contains no matching Read observations in that window. Missing usage data is never evidence for retiring a skill. `--replace` writes a complete cache snapshot. A new run starts with an empty evaluation; a resumed run instead keeps a saved evaluation only when its path is still live and its saved, non-null mtime matches the fresh inventory. Changed skills and entries without an mtime require re-evaluation. It removes archived/deleted entries and refreshes the progress counts even when no new batch remains. Existing name-keyed entries are normalized using their saved `path`. Never use the empty initialization payload for a resume. Later chunks, completion updates, and Quick Scans must omit `--replace` so they merge into the current run instead of losing earlier results. ### Phase 2 — Quality Evaluation [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: skill-stocktake, auditing, claude, commands, quality, supports।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `skill-stocktake`
- `auditing`
- `claude`
- `commands`
- `quality`
- `supports`
- `quick`
- `scan`
- `changed`
- `only`
- `full`
- `stocktake`
- `modes`
- `sequential`

### Invocation

```bash
nexus ask "<task>" --role skill-stocktake
nexus prompt --role skill-stocktake
nexus team role skill-stocktake
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `skill-stocktake` | shapes design decisions in skills | test report and reviewer sign-off |
| `auditing` | shapes design decisions in skills | test report and reviewer sign-off |
| `claude` | shapes design decisions in skills | configuration diff and validation output |
| `commands` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `quality` | shapes design decisions in skills | documented decision record |
| `supports` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `quick` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `scan` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected skill-stocktake, auditing, claude surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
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

Escalate when an irreversible action is requested without approval.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role skill-stocktake` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as skill-stocktake. Review the current state of skill-stocktake and list the top three risks ordered by task success.

Act as skill-stocktake. Produce a reversible plan to improve auditing with explicit verification commands and a rollback path.

Act as skill-stocktake. Explain to a newcomer in Bangla and English why claude matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising skill-stocktake without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "skill-stocktake"
nexus vault bundle "skill-stocktake"
nexus routelearn record --task "..." --predicted general --actual skill-stocktake
nexus timeline add --role skill-stocktake --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `skill-stocktake` | core concept to verify | `skill-stocktake` |
| `auditing` | measurement surface | `skill-stocktake` |
| `claude` | core concept to verify | `skill-stocktake` |
| `commands` | operational boundary | `skill-stocktake` |
| `quality` | measurement surface | `skill-stocktake` |
| `supports` | design constraint | `skill-stocktake` |
| `quick` | design constraint | `skill-stocktake` |
| `scan` | operational boundary | `skill-stocktake` |

### Search this handbook with the local vault

```bash
nexus vault search "skill-stocktake" --prefix playbooks/roles
nexus vault bundle "skill-stocktake skill-stocktake"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
