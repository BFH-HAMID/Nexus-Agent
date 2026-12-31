# rea-tool-design

> Role ID: `rea-tool-design` · Category: `skills` · Agent: `default` · Source: `rea.yaml`

## 1. Mission

Design or change REA investigation tools, CLI/MCP contracts, provider capabilities, and Evidence semantics. # REA tool design Use the [tool-design guide](../../../docs/tool-design.md) for tool boundaries, contract semantics, provider ownership, and discoverability. Inspect the current contract and nearest existing tool relevant to the analyst question; source, documentation, and live catalogs may describe different versions. For a design request, return the proposed boundary, input/result shape, Evidence semantics, nearest alternative, and verification approach. Implement when requested, preserving the user's scope and existing authorization. For implementation or verification, consult [testing](../../../docs/testing.md) for the affected consumer and provider lanes, and [contributing](../../../CONTRIBUTING.md) for generated-file ownership. Read provider/workflow guides only as the task requires.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: rea-tool-design, design, change, rea, investigation, cli।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: reverse-engineering-legacy-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `rea-tool-design`
- `design`
- `change`
- `rea`
- `investigation`
- `cli`
- `mcp`
- `contracts`
- `provider`
- `capabilities`
- `evidence`
- `semantics`
- `design change`
- `change rea`

### Invocation

```bash
nexus ask "<task>" --role rea-tool-design
nexus prompt --role rea-tool-design
nexus team role rea-tool-design
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `rea-tool-design` | a common source of silent regressions when changed | documented decision record |
| `design` | shapes design decisions in skills | documented decision record |
| `change` | must be verified before promotion to production | documented decision record |
| `rea` | a common source of silent regressions when changed | documented decision record |
| `investigation` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `cli` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `mcp` | a common source of silent regressions when changed | documented decision record |
| `contracts` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected rea-tool-design, design, change surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
| G3 | clarity | within the team's error budget and SLO |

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
Primary teams: reverse-engineering-legacy-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role rea-tool-design` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as rea-tool-design. Review the current state of rea-tool-design and list the top three risks ordered by task success.

Act as rea-tool-design. Produce a reversible plan to improve design with explicit verification commands and a rollback path.

Act as rea-tool-design. Explain to a newcomer in Bangla and English why change matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising rea-tool-design without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "rea-tool-design"
nexus vault bundle "rea-tool-design"
nexus routelearn record --task "..." --predicted general --actual rea-tool-design
nexus timeline add --role rea-tool-design --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `rea-tool-design` | measurement surface | `rea-tool-design` |
| `design` | design constraint | `rea-tool-design` |
| `change` | design constraint | `rea-tool-design` |
| `rea` | measurement surface | `rea-tool-design` |
| `investigation` | review criterion | `rea-tool-design` |
| `cli` | core concept to verify | `rea-tool-design` |
| `mcp` | design constraint | `rea-tool-design` |
| `contracts` | design constraint | `rea-tool-design` |

### Search this handbook with the local vault

```bash
nexus vault search "rea-tool-design" --prefix playbooks/roles
nexus vault bundle "rea-tool-design rea-tool-design"
```

---

*Generated from the installed role definition (`rea.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
