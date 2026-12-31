# dashboard-builder

> Role ID: `dashboard-builder` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Build monitoring dashboards that answer real operator questions for Grafana, SigNoz, and similar platforms. Use when turning metrics into a working dashboard instead of a vanity board. # Dashboard Builder Use this when the task is to build a dashboard people can operate from. The goal is not "show every metric." The goal is to answer: - is it healthy? - where is the bottleneck? - what changed? - what action should someone take? ## When to Use - "Build a Kafka monitoring dashboard" - "Create a Grafana dashboard for Elasticsearch" - "Make a SigNoz dashboard for this service" - "Turn this metrics list into a real operational dashboard" ## Guardrails - do not start from visual layout; start from operator questions - do not include every available metric just because it exists - do not mix health, throughput, and resource panels without structure - do not ship panels without titles, units, and sane thresholds ## Workflow ### 1. Define the operating questions Organize around: - health / availability - latency / performance - throughput / volume - saturation / resources - service-specific risk ### 2. Study the target platform schema Inspect existing dashboards first: - JSON structure - query language - variables - threshold styling - section layout ### 3. Build the minimum useful board Recommended structure: 1. overview 2. performance 3. resources 4. service-specific section ### 4. Cut vanity panels Every panel should answer a real question. If it does not, remove it. ## Example Panel Sets ### Elasticsearch - cluster health - shard allocation - search latency - indexing rate - JVM heap / GC ### Kafka - broker count - under-replicated partitions - messages in / out - consumer lag - disk and network pressure ### API gateway / ingress - request rate - p50 / p95 / p99 latency - error rate - upstream health - active connections ## Quality Checklist - [ ] valid dashboard JSON - [ ] clear section grouping - [ ] titles and units are present - [ ] thresholds/status colors are meaningful - [ ] variables exist for common filters - [ ] default time range and refresh are sensible - [ ] no vanity panels with no operator value ## Related Skills - `research-ops` - `backend-patterns` - `terminal-ops`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: dashboard-builder, monitoring, dashboards, answer, real, operator।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: data-engineering-analytics-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `dashboard-builder`
- `monitoring`
- `dashboards`
- `answer`
- `real`
- `operator`
- `questions`
- `grafana`
- `signoz`
- `similar`
- `platforms`
- `turning`
- `metrics`
- `working`

### Invocation

```bash
nexus ask "<task>" --role dashboard-builder
nexus prompt --role dashboard-builder
nexus team role dashboard-builder
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `dashboard-builder` | directly affects reliability and user-visible behaviour | documented decision record |
| `monitoring` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `dashboards` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `answer` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `real` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `operator` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `questions` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `grafana` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected dashboard-builder, monitoring, dashboards surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: data-engineering-analytics-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role dashboard-builder` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as dashboard-builder. Review the current state of dashboard-builder and list the top three risks ordered by task success.

Act as dashboard-builder. Produce a reversible plan to improve monitoring with explicit verification commands and a rollback path.

Act as dashboard-builder. Explain to a newcomer in Bangla and English why dashboards matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising dashboard-builder without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "dashboard-builder"
nexus vault bundle "dashboard-builder"
nexus routelearn record --task "..." --predicted general --actual dashboard-builder
nexus timeline add --role dashboard-builder --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `dashboard-builder` | review criterion | `dashboard-builder` |
| `monitoring` | operational boundary | `dashboard-builder` |
| `dashboards` | measurement surface | `dashboard-builder` |
| `answer` | measurement surface | `dashboard-builder` |
| `real` | review criterion | `dashboard-builder` |
| `operator` | design constraint | `dashboard-builder` |
| `questions` | operational boundary | `dashboard-builder` |
| `grafana` | operational boundary | `dashboard-builder` |

### Search this handbook with the local vault

```bash
nexus vault search "dashboard-builder" --prefix playbooks/roles
nexus vault bundle "dashboard-builder dashboard-builder"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
