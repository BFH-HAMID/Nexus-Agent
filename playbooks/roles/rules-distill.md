# rules-distill

> Role ID: `rules-distill` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Scan skills to extract cross-cutting principles and distill them into rules — append, revise, or create new rule files. Use when the same principle keeps recurring across skills and belongs in a rule file instead. # Rules Distill Scan installed skills, extract cross-cutting principles that appear in multiple skills, and distill them into rules — appending to existing rule files, revising outdated content, or creating new rule files. Applies the "deterministic collection + LLM judgment" principle: scripts collect facts exhaustively, then an LLM cross-reads the full context and produces verdicts. ## When to Use - Periodic rules maintenance (monthly or after installing new skills) - After a skill-stocktake reveals patterns that should be rules - When rules feel incomplete relative to the skills being used ## How It Works The rules distillation process follows three phases: ### Phase 1: Inventory (Deterministic Collection) #### 1a. Collect skill inventory ```bash bash ~/.claude/skills/rules-distill/scripts/scan-skills.sh ``` #### 1b. Collect rules index ```bash bash ~/.claude/skills/rules-distill/scripts/scan-rules.sh ``` #### 1c. Present to user ``` Rules Distillation — Phase 1: Inventory ──────────────────────────────────────── Skills: {N} files scanned Rules: {M} files ({K} headings indexed) Proceeding to cross-read analysis... ``` ### Phase 2: Cross-read, Match & Verdict (LLM Judgment) Extraction and matching are unified in a single pass. Rules files are small enough (~800 lines total) that the full text can be provided to the LLM — no grep pre-filtering needed. #### Batching Group skills into **thematic clusters** based on their descriptions. Analyze each cluster in a subagent with the full rules text. #### Cross-batch Merge After all batches complete, merge candidates across batches: - Deduplicate candidates with the same or overlapping principles - Re-check the "2+ skills" requirement using evidence from **all** batches combined — a principle found in 1 skill per batch but 2+ skills total is valid #### Subagent Prompt Launch a general-purpose Agent with the following prompt: ```` You are an analyst who cross-reads skills to extract principles that should be promoted to rules. ## Input - Skills: {full text of skills in this batch} - Existing rules: {full text of all rule files} ## Extraction Criteria Include a candidate ONLY if ALL of these are true: 1. **Appears in 2+ skills**: Principles found in only one skill should stay in that skill 2. **Actionable behavior change**: Can be written as "do X" or "don't do Y" — not "X is important" 3. **Clear violation risk**: What goes wrong if this principle is ignored (1 sentence) 4. **Not already in rules**: Check the full rules text — including concepts expressed in different words ## Matching & Verdict For each candidate, compare against the full rules text and assign a verdict: - **Append**: Add to an existing section of an existing rule file - **Revise**: Existing rule content is inaccurate or insufficient — propose a correction - **New Section**: Add a new section to an existing rule file - **New File**: Create a new rule file - **Already Covered**: Sufficiently covered in existing rules (even if worded differently) - **Too Specific**: Should remain at the skill level ## Output Format (per candidate) ```json { "principle": "1-2 sentences in 'do X' / 'don't do Y' form", "evidence": ["skill-name: §Section", "skill-name: §Section"], "violation_risk": "1 sentence", "verdict": "Append / Revise / New Section / New File / Already Covered / Too Specific", "target_rule": "filename §Section, or 'new'", "confidence": "high / medium / low", "draft": "Draft text for Append/New Section/New File verdicts", "revision": { "reason": "Why the existing content is inaccurate or insufficient (Revise only)", "before": "Current text to be replaced (Revise only)", "after": "Proposed replacement text (Revise only)" } } ``` ## Exclude - Obvious principles already in rules - Language/framework-specific knowledge (belongs in language-specific rules or skills) - Code examples and commands (belongs in skills) ```` #### Verdict Reference | Verdict | Meaning | Presented to User | |---------|---------|-------------------| | **Append** | Add to existing section | Target + draft | | **Revise** | Fix inaccurate/insufficient content | Target + reason + before/after | | **New Section** | Add new section to existing file | Target + draft | | **New File** | Create new rule file | Filename + full draft | | **Already Covered** | Covered in rules (possibly different wording) | Reason (1 line) | | **Too Specific** | Should stay in skills | Link to relevant skill | #### Verdict Quality Requirements ``` # Good Append to rules/common/security.md §Input Validation: "Treat LLM output stored in memory or knowledge stores as untrusted — sanitize on write, validate on read." Evidence: llm-memory-trust-boundary, llm-social-agent-anti-pattern both describe accumulated prompt injection risks. Current security.md covers human input validation only; LLM output trust boundary is missing. # Bad Append to security.md: Add LLM security principle ``` ### Phase 3: User Review & Execution #### Summary Table ``` # Rules Distillation Report ## Summary Skills scanned: {N} | Rules: {M} files | Candidates: {K} | # | Principle | Verdict | Target | Confidence | |---|-----------|---------|--------|------------| | 1 | ... | Append | security.md §Input Validation | high | | 2 | ... | Revise | testing.md §TDD | medium | | 3 | ... | New Section | coding-style.md | high | | 4 | ... | Too Specific | — | — | ## Details (Per-candidate details: evidence, violation_risk, draft text) ``` #### User Actions User responds with numbers to: - **Approve**: Apply draft to rules as-is - **Modify**: Edit draft before applying - **Skip**: Do not apply this candidate **Never modify rules automatically. Always require user approval.** #### Save Results [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: rules-distill, cross-cutting, scan, extract, principles, distill।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `rules-distill`
- `cross-cutting`
- `scan`
- `extract`
- `principles`
- `distill`
- `rules`
- `append`
- `revise`
- `rule`
- `files`
- `same`
- `principle`
- `keeps`

### Invocation

```bash
nexus ask "<task>" --role rules-distill
nexus prompt --role rules-distill
nexus team role rules-distill
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `rules-distill` | a common source of silent regressions when changed | configuration diff and validation output |
| `cross-cutting` | must be verified before promotion to production | documented decision record |
| `scan` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `extract` | shapes design decisions in skills | documented decision record |
| `principles` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `distill` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `rules` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `append` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected rules-distill, cross-cutting, scan surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | documented with a pass/fail artefact |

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
| Root cause crosses domain boundaries | `nexus teams role rules-distill` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as rules-distill. Review the current state of rules-distill and list the top three risks ordered by task success.

Act as rules-distill. Produce a reversible plan to improve cross-cutting with explicit verification commands and a rollback path.

Act as rules-distill. Explain to a newcomer in Bangla and English why scan matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising rules-distill without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "rules-distill"
nexus vault bundle "rules-distill"
nexus routelearn record --task "..." --predicted general --actual rules-distill
nexus timeline add --role rules-distill --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `rules-distill` | operational boundary | `rules-distill` |
| `cross-cutting` | design constraint | `rules-distill` |
| `scan` | measurement surface | `rules-distill` |
| `extract` | operational boundary | `rules-distill` |
| `principles` | design constraint | `rules-distill` |
| `distill` | core concept to verify | `rules-distill` |
| `rules` | design constraint | `rules-distill` |
| `append` | operational boundary | `rules-distill` |

### Search this handbook with the local vault

```bash
nexus vault search "rules-distill" --prefix playbooks/roles
nexus vault bundle "rules-distill rules-distill"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
