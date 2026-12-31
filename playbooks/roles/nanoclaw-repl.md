# nanoclaw-repl

> Role ID: `nanoclaw-repl` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Operate and extend NanoClaw, ECC's zero-dependency session-aware REPL, with persistent markdown-backed sessions and slash commands for model switching, skill loading, session branching, cross-session search, history compaction, and export. Use when running or extending scripts/claw.js, or when resuming, branching, compacting, searching, or exporting a NanoClaw session. # NanoClaw REPL Use this skill when running or extending `scripts/claw.js`. ## Capabilities - persistent markdown-backed sessions - model switching with `/model` - dynamic skill loading with `/load` - session branching with `/branch` - cross-session search with `/search` - history compaction with `/compact` - export to md/json/txt with `/export` - session metrics with `/metrics` ## Operating Guidance 1. Keep sessions task-focused. 2. Branch before high-risk changes. 3. Compact after major milestones. 4. Export before sharing or archival. ## Extension Rules - keep zero external runtime dependencies - preserve markdown-as-database compatibility - keep command handlers deterministic and local

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: nanoclaw-repl, zero-dependency, session-aware, markdown-backed, cross-session, claw.js।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `nanoclaw-repl`
- `zero-dependency`
- `session-aware`
- `markdown-backed`
- `cross-session`
- `claw.js`
- `operate`
- `extend`
- `nanoclaw`
- `ecc`
- `repl`
- `persistent`
- `sessions`
- `slash`

### Invocation

```bash
nexus ask "<task>" --role nanoclaw-repl
nexus prompt --role nanoclaw-repl
nexus team role nanoclaw-repl
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `nanoclaw-repl` | shapes design decisions in skills | configuration diff and validation output |
| `zero-dependency` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `session-aware` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `markdown-backed` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `cross-session` | shapes design decisions in skills | audit log or reproducible transcript |
| `claw.js` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `operate` | shapes design decisions in skills | documented decision record |
| `extend` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected nanoclaw-repl, zero-dependency, session-aware surface and its owners.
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role nanoclaw-repl` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as nanoclaw-repl. Review the current state of nanoclaw-repl and list the top three risks ordered by task success.

Act as nanoclaw-repl. Produce a reversible plan to improve zero-dependency with explicit verification commands and a rollback path.

Act as nanoclaw-repl. Explain to a newcomer in Bangla and English why session-aware matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising nanoclaw-repl without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "nanoclaw-repl"
nexus vault bundle "nanoclaw-repl"
nexus routelearn record --task "..." --predicted general --actual nanoclaw-repl
nexus timeline add --role nanoclaw-repl --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `nanoclaw-repl` | measurement surface | `nanoclaw-repl` |
| `zero-dependency` | operational boundary | `nanoclaw-repl` |
| `session-aware` | core concept to verify | `nanoclaw-repl` |
| `markdown-backed` | core concept to verify | `nanoclaw-repl` |
| `cross-session` | core concept to verify | `nanoclaw-repl` |
| `claw.js` | core concept to verify | `nanoclaw-repl` |
| `operate` | design constraint | `nanoclaw-repl` |
| `extend` | operational boundary | `nanoclaw-repl` |

### Search this handbook with the local vault

```bash
nexus vault search "nanoclaw-repl" --prefix playbooks/roles
nexus vault bundle "nanoclaw-repl nanoclaw-repl"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
