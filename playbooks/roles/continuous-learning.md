# continuous-learning

> Role ID: `continuous-learning` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

[DEPRECATED - use continuous-learning-v2] Legacy v1 stop-hook skill extractor. v2 is a strict superset with instinct-based, project-scoped, hook-reliable learning. Do not invoke v1: when continuous learning, session learning, or pattern extraction is requested, route to continuous-learning-v2 instead. # Continuous Learning Skill - DEPRECATED > **DEPRECATED 2026-04-28.** Use `continuous-learning-v2` instead. v2 is a strict superset: stop-hook observation becomes PreToolUse/PostToolUse observation, full skills become atomic instincts with confidence scoring, and global-only storage becomes project-scoped plus global promotion. > > This file is kept for archival reference and backward compatibility with existing installs. --- ## Original v1 Documentation (archival) Automatically evaluates Claude Code sessions on end to extract reusable patterns that can be saved as learned skills. ## When to Activate - Setting up automatic pattern extraction from Claude Code sessions - Configuring the Stop hook for session evaluation - Reviewing or curating learned skills in `~/.claude/skills/learned/` - Adjusting extraction thresholds or pattern categories - Comparing v1 (this) vs v2 (instinct-based) approaches ## Status This v1 skill is still supported, but `continuous-learning-v2` is the preferred path for new installs. Keep v1 when you explicitly want the simpler Stop-hook extraction flow or need compatibility with older learned-skill workflows. ## How It Works This skill runs as a **Stop hook** at the end of each session: 1. **Session Evaluation**: Checks if session has enough messages (default: 10+) 2. **Pattern Detection**: Identifies extractable patterns from the session 3. **Skill Extraction**: Saves useful patterns to `~/.claude/skills/learned/` ## Configuration Edit `config.json` to customize: ```json { "min_session_length": 10, "extraction_threshold": "medium", "auto_approve": false, "learned_skills_path": "~/.claude/skills/learned/", "patterns_to_detect": [ "error_resolution", "user_corrections", "workarounds", "debugging_techniques", "project_specific" ], "ignore_patterns": [ "simple_typos", "one_time_fixes", "external_api_issues" ] } ``` ## Pattern Types | Pattern | Description | |---------|-------------| | `error_resolution` | How specific errors were resolved | | `user_corrections` | Patterns from user corrections | | `workarounds` | Solutions to framework/library quirks | | `debugging_techniques` | Effective debugging approaches | | `project_specific` | Project-specific conventions | ## Hook Setup Add to your `~/.claude/settings.json`: ```json { "hooks": { "Stop": [{ "matcher": "*", "hooks": [{ "type": "command", "command": "~/.claude/skills/continuous-learning/evaluate-session.sh" }] }] } } ``` ## Why Stop Hook? - **Lightweight**: Runs once at session end - **Non-blocking**: Doesn't add latency to every message - **Complete context**: Has access to full session transcript ## Related - [The Longform Guide](https://x.com/affaanmustafa/status/2014040193557471352) - Section on continuous learning - `/learn` command - Manual pattern extraction mid-session --- ## Comparison Notes (Research: Jan 2025) ### vs Homunculus Homunculus v2 takes a more sophisticated approach: | Feature | Our Approach | Homunculus v2 | |---------|--------------|---------------| | Observation | Stop hook (end of session) | PreToolUse/PostToolUse hooks (100% reliable) | | Analysis | Main context | Background agent (Haiku) | | Granularity | Full skills | Atomic "instincts" | | Confidence | None | 0.3-0.9 weighted | | Evolution | Direct to skill | Instincts → cluster → skill/command/agent | | Sharing | None | Export/import instincts | **Key insight from homunculus:** > "v1 relied on skills to observe. Skills are probabilistic—they fire ~50-80% of the time. v2 uses hooks for observation (100% reliable) and instincts as the atomic unit of learned behavior." ### Potential v2 Enhancements 1. **Instinct-based learning** - Smaller, atomic behaviors with confidence scoring 2. **Background observer** - Haiku agent analyzing in parallel 3. **Confidence decay** - Instincts lose confidence if contradicted 4. **Domain tagging** - code-style, testing, git, debugging, etc. 5. **Evolution path** - Cluster related instincts into skills/commands See: `docs/continuous-learning-v2-spec.md` for full spec.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: evidence-first; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: continuous-learning, continuous-learning-v2, stop-hook, instinct-based, project-scoped, hook-reliable।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `continuous-learning`
- `continuous-learning-v2`
- `stop-hook`
- `instinct-based`
- `project-scoped`
- `hook-reliable`
- `deprecated`
- `legacy`
- `extractor`
- `strict`
- `superset`
- `learning`
- `not`
- `invoke`

### Invocation

```bash
nexus ask "<task>" --role continuous-learning
nexus prompt --role continuous-learning
nexus team role continuous-learning
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `continuous-learning` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `continuous-learning-v2` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `stop-hook` | a common source of silent regressions when changed | documented decision record |
| `instinct-based` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `project-scoped` | a common source of silent regressions when changed | documented decision record |
| `hook-reliable` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `deprecated` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `legacy` | directly affects reliability and user-visible behaviour | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected continuous-learning, continuous-learning-v2, stop-hook surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | verified both in CI and on a realistic sample |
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
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role continuous-learning` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as continuous-learning. Review the current state of continuous-learning and list the top three risks ordered by task success.

Act as continuous-learning. Produce a reversible plan to improve continuous-learning-v2 with explicit verification commands and a rollback path.

Act as continuous-learning. Explain to a newcomer in Bangla and English why stop-hook matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising continuous-learning without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "continuous-learning"
nexus vault bundle "continuous-learning"
nexus routelearn record --task "..." --predicted general --actual continuous-learning
nexus timeline add --role continuous-learning --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `continuous-learning` | core concept to verify | `continuous-learning` |
| `continuous-learning-v2` | core concept to verify | `continuous-learning` |
| `stop-hook` | design constraint | `continuous-learning` |
| `instinct-based` | design constraint | `continuous-learning` |
| `project-scoped` | review criterion | `continuous-learning` |
| `hook-reliable` | review criterion | `continuous-learning` |
| `deprecated` | review criterion | `continuous-learning` |
| `legacy` | core concept to verify | `continuous-learning` |

### Search this handbook with the local vault

```bash
nexus vault search "continuous-learning" --prefix playbooks/roles
nexus vault bundle "continuous-learning continuous-learning"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
