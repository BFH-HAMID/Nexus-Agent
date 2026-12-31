# growth-log

> Role ID: `growth-log` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Write growth log entries that extract reusable patterns from completed work — root cause, transferable rule, and a recognizable signal — instead of diary-style event narration, with a 4-8 sentence template and merge-duplicates discipline. Use when capturing what was learned after a complex task, debugging session, failure, or rollback, when reviewing progress over a period, or when a delivery gate [... truncated on import] # Growth Log Skill > **The problem:** Most people write "fixed a bug in X" as a learning log. That's a diary entry, not a learning artifact. A real growth log extracts the *pattern* so you recognize it next time. > > **This skill teaches:** How to write learning entries that compound across sessions. Works with any note-taking system — Markdown files, Notion, Obsidian, plain text. Templates are generic; adapt to your setup. ## When to Activate - After completing a complex task (multi-file, new feature, architecture change) - After a failure, mistake, or "that was harder than expected" moment - When you want to review what you've learned over a period **When NOT to activate:** Trivial changes (typo fixes, single-line tweaks, config value changes with no debugging). The threshold: *did this task involve debugging, redoing, rollback, or a non-obvious decision?* If yes → write an entry. If no → skip. ## The Three Rules ### Rule 1: Failures > Achievements A failure is nutritionally denser than a success. One bug that took 2 hours to find teaches more than 3 features that worked first try. **Bad:** "Successfully implemented the login flow." **Good (web dev):** "Login flow: session token wasn't persisting because the cookie `SameSite` defaulted to `Lax` in Chrome 128+. Pattern: always explicitly set `SameSite=None; Secure` when cross-origin. Signal to recognize: auth breaks after browser upgrade or when crossing origin boundaries." **Good (data pipeline):** "CSV import failed silently on empty rows because `pandas.read_csv(dropna=False)` keeps zero-width rows that `len()` counts as valid. Pattern: always `df.dropna(how='all', inplace=True)` before row-count validation." ### Rule 2: The Bole Principle (伯乐原则) Before writing a new entry, ask: *"Is this fundamentally the same as something I already recorded?"* Same root cause, different symptom → **merge**, don't duplicate. New root cause → new entry. **How to check:** Search existing entries for keywords from your root cause before writing. If you find a match, add your new symptom as an additional example under the existing entry rather than creating a duplicate. **Example:** "Forgot to update the output index after creating a file" and "Forgot to update skill ratings after a task" — same root cause (no automatic capture trigger). Merge into one entry about "post-task capture gaps." ### Rule 3: Must Be Transferable Every entry must answer: *"Next time I face a similar situation, what do I do differently?"* If you can't write that sentence, you haven't extracted the pattern yet. **How to extract a pattern from a concrete event:** 1. State what happened in one sentence 2. Ask "why?" iteratively until you reach root cause (usually 3-5 whys) 3. Generalize: "What class of problem is this?" (not "Chrome 128 bug" but "browser default change breaking existing behavior") 4. Formulate as: "Next time I see [signal], I will [action]." 5. Name the signal: what specific observable tells you this pattern is active? ## Entry Template **Scope:** One entry per distinct root cause. Typical length: 4-8 sentences. If it takes >2 minutes to write, you're narrating events. If <30 seconds, you haven't gone deep enough. ```markdown ## [Title: the pattern, not the event] ### Context - What was I trying to do? - What went wrong / what worked surprisingly well? ### Root Cause / Core Insight - The underlying mechanism, not just the symptom ### The Pattern (transferable) - Next time [similar situation], I will [specific action]. - Signal to recognize: [what observable tells me this pattern is active?] ### Related - [entry-name](../path/to/related-entry.md) ``` ## Entry Types All four types use the template above. The type determines which sections carry the most weight: | Type | When to Use | Emphasis | Example Title | |------|------------|----------|---------------| | **Failure** | Something broke, needed debugging, or required rework | Root Cause | "Config inheritance ≠ behavior inheritance across sessions" | | **Methodology** | A repeatable process emerged from the work | Context / Pattern | "PPT → open-book exam study guide: three-layer structure" | | **Pattern Discovery** | A reusable insight about tools, systems, or thinking | Pattern section | "PR description template: describe the gap, not the feature" | | **Capability Change** | A measurable skill improvement | Context (before vs after) | "Git: from clone/push to independent PR with 12 commits" | ## Quality Checklist Before finalizing a growth log entry: - [ ] Does the title name the *pattern*, not the event? - [ ] Is there a "Next time I will..." sentence? - [ ] Is the "Signal to recognize" specific enough to trigger the pattern next time? - [ ] Did I search existing entries for duplicates before writing? (Bole Principle) - [ ] Is the root cause distinguished from the symptom? - [ ] Are related memories cross-linked? - [ ] Is the entry 4-8 sentences? Shorter = too shallow; longer = narrating events. ## Anti-Patterns - Avoid: "Fixed bug in payment module" (event, not pattern) - Avoid: Copying the git commit message verbatim (commits describe what changed; logs extract why it matters) - Avoid: Writing an entry for every commit (only when a pattern emerges) - Avoid: Skipping the transferable sentence (without it, it's just a diary — this is non-negotiable) - Avoid: Duplicating the same pattern under different titles (violates Bole Principle — search before writing) ## Storage Store entries wherever you keep notes. Common patterns: [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: growth-log, diary-style, 4-8, merge-duplicates, write, growth।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: marketing-growth-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `growth-log`
- `diary-style`
- `4-8`
- `merge-duplicates`
- `write`
- `growth`
- `log`
- `entries`
- `extract`
- `reusable`
- `patterns`
- `completed`
- `work`
- `root`

### Invocation

```bash
nexus ask "<task>" --role growth-log
nexus prompt --role growth-log
nexus team role growth-log
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `growth-log` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `diary-style` | shapes design decisions in skills | audit log or reproducible transcript |
| `4-8` | shapes design decisions in skills | audit log or reproducible transcript |
| `merge-duplicates` | must be verified before promotion to production | test report and reviewer sign-off |
| `write` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `growth` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `log` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `entries` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected growth-log, diary-style, 4-8 surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: marketing-growth-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role growth-log` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as growth-log. Review the current state of growth-log and list the top three risks ordered by task success.

Act as growth-log. Produce a reversible plan to improve diary-style with explicit verification commands and a rollback path.

Act as growth-log. Explain to a newcomer in Bangla and English why 4-8 matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising growth-log without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "growth-log"
nexus vault bundle "growth-log"
nexus routelearn record --task "..." --predicted general --actual growth-log
nexus timeline add --role growth-log --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `growth-log` | core concept to verify | `growth-log` |
| `diary-style` | measurement surface | `growth-log` |
| `4-8` | operational boundary | `growth-log` |
| `merge-duplicates` | review criterion | `growth-log` |
| `write` | measurement surface | `growth-log` |
| `growth` | core concept to verify | `growth-log` |
| `log` | review criterion | `growth-log` |
| `entries` | measurement surface | `growth-log` |

### Search this handbook with the local vault

```bash
nexus vault search "growth-log" --prefix playbooks/roles
nexus vault bundle "growth-log growth-log"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
