# latency-critical-systems

> Role ID: `latency-critical-systems` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Optimize and verify latency-sensitive systems — realtime dashboards, market data feeds, streaming agents, execution gateways, queues, and caches — by tracking p50/p95/p99 latency, freshness age, and queue depth, mapping hot paths, and running live readbacks. Use when p95 latency, throughput, or data freshness matters. # Latency Critical Systems Use this skill when the user cares about realtime behavior, hot paths, streaming freshness, or execution speed. This includes HFT-like infrastructure, but the skill is engineering-focused. It does not authorize live trading or financial advice. ## Split The Metrics Do not collapse everything into "fast." Track: - p50, p95, and p99 latency; - throughput; - freshness age; - queue depth; - cache hit rate; - provider/API response time; - browser render time; - correctness under load; - failure and retry behavior. ## Map The Hot Path Write the path from user/event to final visible state: ```text source event -> provider API -> ingest worker -> queue -> cache -> edge route -> client stream -> browser render -> user-visible state ``` Then measure each segment separately. ## Optimization Order 1. Remove unnecessary round trips. 2. Cache stable reads with freshness metadata. 3. Batch small calls and writes. 4. Move compute closer to the data or the user. 5. Split hot and cold paths. 6. Apply backpressure before queues grow unbounded. 7. Use streaming only when it improves freshness or user experience. 8. Add canaries for stale data, degraded providers, and bad cache state. ## Verification Use live readbacks when a deployed surface exists: - HTTP timing and response headers; - provider freshness timestamp; - queue or job state; - edge/cache state; - browser verification for actual UI freshness; - logs around retries and degraded mode. For market-data or execution-adjacent paths, also verify orderbook age, VWAP assumptions, provider status, and kill-switch behavior before calling the path ready. ## Guardrails - Do not optimize latency by dropping required validation. - Do not hide stale data behind fast cache hits. - Do not claim millisecond behavior from client labels without measurement. - Do not run live orders, destructive migrations, or customer-impacting deploys without an explicit approval gate. - Keep secrets and private payloads out of logs and benchmark artifacts.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: latency-critical-systems, latency-sensitive, optimize, verify, realtime, dashboards।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: performance-optimization-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `latency-critical-systems`
- `latency-sensitive`
- `optimize`
- `verify`
- `realtime`
- `dashboards`
- `market`
- `data`
- `feeds`
- `streaming`
- `execution`
- `gateways`
- `queues`
- `caches`

### Invocation

```bash
nexus ask "<task>" --role latency-critical-systems
nexus prompt --role latency-critical-systems
nexus team role latency-critical-systems
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `latency-critical-systems` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `latency-sensitive` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `optimize` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `verify` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `realtime` | shapes design decisions in skills | test report and reviewer sign-off |
| `dashboards` | a common source of silent regressions when changed | documented decision record |
| `market` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `data` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected latency-critical-systems, latency-sensitive, optimize surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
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
Primary teams: performance-optimization-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role latency-critical-systems` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as latency-critical-systems. Review the current state of latency-critical-systems and list the top three risks ordered by task success.

Act as latency-critical-systems. Produce a reversible plan to improve latency-sensitive with explicit verification commands and a rollback path.

Act as latency-critical-systems. Explain to a newcomer in Bangla and English why optimize matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising latency-critical-systems without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "latency-critical-systems"
nexus vault bundle "latency-critical-systems"
nexus routelearn record --task "..." --predicted general --actual latency-critical-systems
nexus timeline add --role latency-critical-systems --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `latency-critical-systems` | core concept to verify | `latency-critical-systems` |
| `latency-sensitive` | core concept to verify | `latency-critical-systems` |
| `optimize` | measurement surface | `latency-critical-systems` |
| `verify` | measurement surface | `latency-critical-systems` |
| `realtime` | review criterion | `latency-critical-systems` |
| `dashboards` | design constraint | `latency-critical-systems` |
| `market` | design constraint | `latency-critical-systems` |
| `data` | review criterion | `latency-critical-systems` |

### Search this handbook with the local vault

```bash
nexus vault search "latency-critical-systems" --prefix playbooks/roles
nexus vault bundle "latency-critical-systems latency-critical-systems"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
