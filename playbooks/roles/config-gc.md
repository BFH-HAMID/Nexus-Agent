# config-gc

> Role ID: `config-gc` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Garbage collection for your Claude Code configuration. Periodically scans ~/.claude (skills, memory, hooks, permissions, MCP servers, caches) for redundant, stale, orphaned, or low-value items, then walks the user through a confirm-each-deletion cleanup. Use when the user says "clean up my config", "config GC", "too many skills", "audit my setup", "my .claude is bloated", or asks for a periodic co [... truncated on import] # Config GC — Garbage Collection for Claude Code Setups Borrowed from runtime garbage collection: periodically scan for objects that are no longer referenced, redundant, expired, or low-value, and reclaim the space. The critical difference: **here, collection requires a human in the loop. Never delete autonomously.** ## When to Activate - The user asks to clean up, audit, or slim down their Claude Code configuration - The user complains about too many skills, noisy hooks, or slow session startup - A monthly/periodic config review is due - After installing a large skill pack (e.g. this repo), to reconcile overlaps with existing setup Do NOT activate for: cleaning project source code (that's refactoring), clearing chat history, or uninstalling Claude Code itself. ## Design Philosophy 1. **Append-only configs leak.** Skills, memory files, hooks, and permission entries only ever get added. Without periodic review they rot silently. 2. **Regular audits beat one-time purges.** Scan every ~30 days, propose a small batch of candidates each time. 3. **Per-channel strategies.** Each accumulation type (skills, hooks, permissions, ...) has its own staleness signals — don't apply one rule everywhere. 4. **Soft-delete first.** Rename to `.disabled` > move to `~/.claude/_gc_trash/` > real deletion. Always keep an undo path. 5. **Forced human-in-the-loop.** Every candidate gets its own `[y/n/skip]` confirmation. No "yes to all" shortcut. 6. **Keep a log.** Every GC run appends to `~/.claude/gc_log.md`: what was touched, why, and how to undo it. ## Scan Channels | # | Channel | Path | Staleness / redundancy signals | |---|---------|------|--------------------------------| | 1 | Skills | `~/.claude/skills/*/` | Heavily overlapping names; never triggered in recent transcripts; domain mismatch with the user's actual work; broken or empty SKILL.md | | 2 | Memory | `~/.claude/**/memory/*.md` + its index | Multiple index entries for one topic; contents contradicting newer entries; dates that have passed; orphan files missing from the index; sub-100-word fragments that should merge | | 3 | Hooks | `~/.claude/hooks/` + settings | Scripts present on disk but referenced by no hook config; old versions superseded by rewrites | | 4 | Permissions | `permissions.allow` in `settings.json` / `settings.local.json` | Duplicate entries; specific entries already covered by a wildcard (e.g. `Bash(git push)` when `Bash(*)` is allowed); one-off grants from past experiments | | 5 | MCP servers | `~/.claude.json` or project `.mcp.json` | Servers that fail to connect; functional duplicates; long-unused | | 6 | Scheduled reminders / jobs | wherever the user keeps them | Fired one-shots older than 30 days; jobs whose target scripts no longer exist | | 7 | Project history | `~/.claude/projects/*/` | Stale handoff snapshots; session records superseded by newer state | | 8 | Runtime caches | `cache/`, `file-history/`, `logs/`, `shell-snapshots/` | Sort by size and mtime; propose items >30 days old and large | ## Workflow 1. **Scan** all channels (or the subset the user names). Collect candidates with: path, channel, signal that flagged it, size, last-modified. 2. **Rank** by confidence (broken/orphaned = high; merely old = low) and present as a numbered table. Cap each run at ~20 candidates — GC is periodic, not exhaustive. 3. **Confirm one by one.** For each candidate show the evidence, then ask `[y/n/skip]`. The user can stop at any point. 4. **Soft-delete confirmed items**: prefer `.disabled` rename for skills/hooks and `_gc_trash/<date>/` move for files. Permission entries live in JSON (no comments possible): back up the settings file, record each removed entry verbatim in `gc_log.md`, then remove it from the `allow` array with `jq`. Only hard-delete when the user explicitly asks. 5. **Log** the run to `~/.claude/gc_log.md`: timestamp, items actioned, undo instructions. 6. **Report**: reclaimed size, channels still healthy, suggested next review date. ## Example Scan Commands Orphaned hook scripts (channel 3) — scripts on disk that no hook config references: ```bash for f in ~/.claude/hooks/*; do name=$(basename "$f") grep -rq "$name" ~/.claude/settings.json ~/.claude/settings.local.json 2>/dev/null \ || echo "ORPHAN: $f" done ``` Redundant permission entries (channel 4) — duplicates, and specific grants shadowed by a wildcard: ```bash jq -r '.permissions.allow[]' ~/.claude/settings.local.json | sort | uniq -d if jq -e '.permissions.allow | index("Bash(*)")' ~/.claude/settings.local.json >/dev/null; then jq -r '.permissions.allow[]' ~/.claude/settings.local.json \ | grep '^Bash(' | grep -vF 'Bash(*)' fi ``` Largest stale caches (channel 8) — `du -k` instead of GNU-only `find -printf`, so it works on macOS/BSD too: ```bash find ~/.claude/file-history ~/.claude/shell-snapshots -type f -mtime +30 \ -exec du -k {} + 2>/dev/null | sort -rn | head -20 ``` Soft-delete with undo path (capture the date once so the log can't disagree with the directory): ```bash gc_date=$(date +%Y-%m-%d) mkdir -p ~/.claude/_gc_trash/$gc_date mv ~/.claude/skills/dead-skill ~/.claude/_gc_trash/$gc_date/ echo "$(date -Iseconds) moved skills/dead-skill -> _gc_trash/$gc_date/ (undo: mv back)" >> ~/.claude/gc_log.md ``` Removing a confirmed-redundant permission entry (JSON has no comments — back up, log, then edit): ```bash cp ~/.claude/settings.local.json ~/.claude/settings.local.json.bak [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: config-gc, low-value, confirm-each-deletion, garbage, collection, claude।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `config-gc`
- `low-value`
- `confirm-each-deletion`
- `garbage`
- `collection`
- `claude`
- `code`
- `configuration`
- `periodically`
- `scans`
- `memory`
- `hooks`
- `permissions`
- `mcp`

### Invocation

```bash
nexus ask "<task>" --role config-gc
nexus prompt --role config-gc
nexus team role config-gc
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `config-gc` | a common source of silent regressions when changed | configuration diff and validation output |
| `low-value` | must be verified before promotion to production | configuration diff and validation output |
| `confirm-each-deletion` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `garbage` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `collection` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `claude` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `code` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `configuration` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected config-gc, low-value, confirm-each-deletion surface and its owners.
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
| G2 | safety | no regression versus the established baseline |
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

Escalate when an assumption fails verification twice.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role config-gc` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as config-gc. Review the current state of config-gc and list the top three risks ordered by task success.

Act as config-gc. Produce a reversible plan to improve low-value with explicit verification commands and a rollback path.

Act as config-gc. Explain to a newcomer in Bangla and English why confirm-each-deletion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising config-gc without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "config-gc"
nexus vault bundle "config-gc"
nexus routelearn record --task "..." --predicted general --actual config-gc
nexus timeline add --role config-gc --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `config-gc` | operational boundary | `config-gc` |
| `low-value` | operational boundary | `config-gc` |
| `confirm-each-deletion` | core concept to verify | `config-gc` |
| `garbage` | review criterion | `config-gc` |
| `collection` | design constraint | `config-gc` |
| `claude` | core concept to verify | `config-gc` |
| `code` | design constraint | `config-gc` |
| `configuration` | design constraint | `config-gc` |

### Search this handbook with the local vault

```bash
nexus vault search "config-gc" --prefix playbooks/roles
nexus vault bundle "config-gc config-gc"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
