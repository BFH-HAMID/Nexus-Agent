# enterprise-agent-ops

> Role ID: `enterprise-agent-ops` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Operational controls for long-lived or cloud-hosted agent systems — runtime lifecycle (start, pause, stop, restart), observability (logs, metrics, traces), least-privilege safety scopes and kill switches, and rollout/rollback change management with audit logs and success/cost metrics. Use when running production agent fleets on PM2, systemd, or containers that need monitoring, incident response, o [... truncated on import] # Enterprise Agent Ops Use this skill for cloud-hosted or continuously running agent systems that need operational controls beyond single CLI sessions. ## Operational Domains 1. runtime lifecycle (start, pause, stop, restart) 2. observability (logs, metrics, traces) 3. safety controls (scopes, permissions, kill switches) 4. change management (rollout, rollback, audit) ## Baseline Controls - immutable deployment artifacts - least-privilege credentials - environment-level secret injection - hard timeout and retry budgets - audit log for high-risk actions ## Metrics to Track - success rate - mean retries per task - time to recovery - cost per successful task - failure class distribution ## Incident Pattern When failure spikes: 1. freeze new rollout 2. capture representative traces 3. isolate failing route 4. patch with smallest safe change 5. run regression + security checks 6. resume gradually ## Deployment Integrations This skill pairs with: - PM2 workflows - systemd services - container orchestrators - CI/CD gates

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: enterprise-agent-ops, long-lived, cloud-hosted, least-privilege, operational, controls।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `enterprise-agent-ops`
- `long-lived`
- `cloud-hosted`
- `least-privilege`
- `operational`
- `controls`
- `runtime`
- `lifecycle`
- `start`
- `pause`
- `stop`
- `restart`
- `observability`
- `logs`

### Invocation

```bash
nexus ask "<task>" --role enterprise-agent-ops
nexus prompt --role enterprise-agent-ops
nexus team role enterprise-agent-ops
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `enterprise-agent-ops` | must be verified before promotion to production | configuration diff and validation output |
| `long-lived` | must be verified before promotion to production | test report and reviewer sign-off |
| `cloud-hosted` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `least-privilege` | must be verified before promotion to production | audit log or reproducible transcript |
| `operational` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `controls` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `runtime` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `lifecycle` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected enterprise-agent-ops, long-lived, cloud-hosted surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | measured on a reproducible workload |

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
| Root cause crosses domain boundaries | `nexus teams role enterprise-agent-ops` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as enterprise-agent-ops. Review the current state of enterprise-agent-ops and list the top three risks ordered by task success.

Act as enterprise-agent-ops. Produce a reversible plan to improve long-lived with explicit verification commands and a rollback path.

Act as enterprise-agent-ops. Explain to a newcomer in Bangla and English why cloud-hosted matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising enterprise-agent-ops without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "enterprise-agent-ops"
nexus vault bundle "enterprise-agent-ops"
nexus routelearn record --task "..." --predicted general --actual enterprise-agent-ops
nexus timeline add --role enterprise-agent-ops --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `enterprise-agent-ops` | measurement surface | `enterprise-agent-ops` |
| `long-lived` | core concept to verify | `enterprise-agent-ops` |
| `cloud-hosted` | review criterion | `enterprise-agent-ops` |
| `least-privilege` | review criterion | `enterprise-agent-ops` |
| `operational` | measurement surface | `enterprise-agent-ops` |
| `controls` | review criterion | `enterprise-agent-ops` |
| `runtime` | operational boundary | `enterprise-agent-ops` |
| `lifecycle` | design constraint | `enterprise-agent-ops` |

### Search this handbook with the local vault

```bash
nexus vault search "enterprise-agent-ops" --prefix playbooks/roles
nexus vault bundle "enterprise-agent-ops enterprise-agent-ops"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
