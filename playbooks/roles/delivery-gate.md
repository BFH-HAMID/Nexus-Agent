# delivery-gate

> Role ID: `delivery-gate` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Stop hook that blocks Claude from finishing until quality checks pass. Detects rationalization patterns (surface text heuristics), stale learning logs (filesystem mtime), and low disk space. Complements self-audit by mechanically enforcing learning capture habits. Use when Claude should be mechanically blocked from declaring work finished before quality checks and learning capture actually pass. # Delivery Gate — Mechanical Quality Gate for Claude Code A **Stop hook** that checks three things before Claude can finish a session, using only **deterministic checks** — file modification timestamps, disk usage, and regex patterns on the transcript text. No AI inference. This is distinct from reasoning gates (like `self-audit`): delivery-gate checks machine-verifiable facts; self-audit checks output quality across four reasoning dimensions. Together they form defense in depth: - **delivery-gate**: "Was the learning library touched today? Is disk space safe?" - **self-audit**: "Is the file content correct, complete, and honest?" This is the same pattern as CI pipeline gates — automated, deterministic checks that verify machine-readable facts rather than trusting self-reported status. ## What It Checks | Check | Mechanism | On Hit | |-------|-----------|--------| | Rationalization patterns | Regex on transcript tail | **Warning only** (never blocks) | | Stale learning libraries | mtime on 5 configurable paths | Warning if some stale; **Block** if >=3 stale OR growth-log stale + complex task | | Disk space < 50GB | `shutil.disk_usage` | Warning | | Disk space < 15GB | `shutil.disk_usage` | **Block** (exit 2) | Rationalization detection warns about patterns like "skip tests for now" and "pre-existing bug" — surface signals that thinking may have been cut short. It never blocks on its own, because regex heuristics can false-positive. The blocking conditions are: disk critical, `>=3 learning libs stale`, OR `growth-log` specifically stale (all require complex task >=3 edits). ## Why Claude Code's built-in checks cover code quality (build → type → lint → test). But there's a different failure mode: the agent produces working code while the **session hygiene was neglected** — learning not captured, rationalized shortcuts, disk running out silently. Over many sessions of "ship and forget," the human hasn't grown. This hook enforces the habit: complex task → must touch learning libraries. ## Install From the ECC repository root: ```bash mkdir -p ~/.claude/scripts cp skills/delivery-gate/hooks/quality-gate.py ~/.claude/scripts/ ``` Add to `~/.claude/settings.json`: ```json { "hooks": { "Stop": [{ "hooks": [{ "type": "command", "command": "python3 ~/.claude/scripts/quality-gate.py", "timeout": 5000 }] }] } } ``` ## Learning Libraries Create these files in your project's memory directory. The hook checks if at least one was updated today: ``` memory/ ├── growth-log/ # Daily learning entries (directory) ├── decisions/log.md # Decision log ├── output-index.md # Index of session outputs ├── ratings-tracker.md # Skill ratings over time └── tooling_capabilities.md # Known tools inventory ``` Customize the `LIBS` dict to match your own file structure. ## Configuration Edit `quality-gate.py`: | Variable | Default | Purpose | |----------|---------|---------| | `RATIONALIZE` | 4 patterns | Regex patterns for rationalization detection | | `LIBS` | 5 libraries | Files/dirs to check for today's updates | | `COMPLEX_THRESHOLD` | 3 | Edit/Write calls to classify as complex | | `DISK_WARN_GB` | 50 | Warn below this | | `DISK_CRIT_GB` | 15 | Block below this | ## Examples **Simple session — allowed:** ``` edit_count=1 (< 3, not complex) → exit 0 ``` **Complex task, learning captured — allowed:** ``` edit_count=5 (complex) → checks LIBS → growth-log updated today → exit 0 ``` **Complex task, no learning — BLOCKED:** ``` edit_count=4 (complex) → checks LIBS → all 5 stale → exit 2 stderr: "Blocked: complex task completed but no learning captured today." ``` **Low disk space — BLOCKED:** ``` disk_free=12GB < 15GB critical → exit 2 stderr: "Blocked: disk space at 12GB (threshold: 15GB)." ``` ## Limitations The hook enforces the **habit** of touching learning libraries, not the **quality** of what was recorded. If `output-index.md` is updated but `growth-log` is skipped, the hook passes (1 of 5 libraries touched). This is by design: mechanical gates check machine-verifiable facts. For content quality verification, pair with `self-audit`. ## Compatibility - Python 3.8+ (uses `from __future__ import annotations`) - Cross-platform: Windows, macOS, Linux - Zero dependencies beyond stdlib ## Quality This code went through 4 rounds of automated code review (CodeRabbit + Greptile) with 9 real bugs found and fixed. ## See Also - `self-audit` — Reasoning quality gate (completeness/consistency/groundedness/honesty) - `verification-loop` — Code quality checks (build/type/lint/test) - `gateguard` — PreToolUse safety gate

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: delivery-gate, self-audit, stop, hook, blocks, claude।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: devsecops-pipeline-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `delivery-gate`
- `self-audit`
- `stop`
- `hook`
- `blocks`
- `claude`
- `finishing`
- `until`
- `quality`
- `checks`
- `pass`
- `detects`
- `rationalization`
- `patterns`

### Invocation

```bash
nexus ask "<task>" --role delivery-gate
nexus prompt --role delivery-gate
nexus team role delivery-gate
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `delivery-gate` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `self-audit` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `stop` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `hook` | shapes design decisions in skills | documented decision record |
| `blocks` | provides a measurable signal for acceptance criteria | documented decision record |
| `claude` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `finishing` | shapes design decisions in skills | documented decision record |
| `until` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected delivery-gate, self-audit, stop surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when an irreversible action is requested without approval.
Primary teams: devsecops-pipeline-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role delivery-gate` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as delivery-gate. Review the current state of delivery-gate and list the top three risks ordered by task success.

Act as delivery-gate. Produce a reversible plan to improve self-audit with explicit verification commands and a rollback path.

Act as delivery-gate. Explain to a newcomer in Bangla and English why stop matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising delivery-gate without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "delivery-gate"
nexus vault bundle "delivery-gate"
nexus routelearn record --task "..." --predicted general --actual delivery-gate
nexus timeline add --role delivery-gate --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `delivery-gate` | core concept to verify | `delivery-gate` |
| `self-audit` | operational boundary | `delivery-gate` |
| `stop` | review criterion | `delivery-gate` |
| `hook` | measurement surface | `delivery-gate` |
| `blocks` | measurement surface | `delivery-gate` |
| `claude` | design constraint | `delivery-gate` |
| `finishing` | measurement surface | `delivery-gate` |
| `until` | operational boundary | `delivery-gate` |

### Search this handbook with the local vault

```bash
nexus vault search "delivery-gate" --prefix playbooks/roles
nexus vault bundle "delivery-gate delivery-gate"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
