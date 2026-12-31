# rea-analysis-optimization

> Role ID: `rea-analysis-optimization` · Category: `skills` · Agent: `default` · Source: `rea.yaml`

## 1. Mission

Optimize REA providers and shared analysis workflows for agent context, latency, CPU, and memory while preserving correctness and Evidence. Use for analysis bottlenecks and cache or query design; CI/test-suite optimization belongs to rea-ci-tests-audit. # REA analysis optimization Find a concrete source of unnecessary work, change it at its owner, and verify equivalent completed investigations. A useful outcome can also be a measured decision to leave an implementation alone. Follow the checkout's [performance priorities](../../../AGENTS.md#performance), [tool design](../../../docs/tool-design.md), and [testing guide](../../../docs/testing.md). This skill supplies an optimization workflow, not additional permission to execute targets, publish, or merge. Use the current contracts, provider prerequisites, and user authorization. Read [the Kuna case study](references/kuna-case-study.md) when selecting a reuse strategy or interpreting a benchmark. Its pinned observations illustrate tradeoffs; they are not current-provider guarantees or universal speedups. ## Pin the question and the correctness oracle Describe the analyst's completed task, including the facts and relationships needed to answer it, requested detail, source access, and meaningful unknowns. Choose a representative real artifact and a small or empty case. Record the baseline revision, target digest, engine identity, options, host, and entrypoint. Use a separate checkout for changes without disturbing other work. Establish an oracle independent of the changed implementation: source-built fixture expectations, independently mapped file bytes, or a native producer paired with checks of its interpretation. Comparing two wrappers around the same faulty decoder does not establish correctness. Preserve address widths, same-address alternatives, unresolved endpoints, coverage, and source linkage. An empty result proves absence only within the actually examined scope. ## Locate the earliest unnecessary work Trace one public CLI or MCP task through shared application code to its producer. Measure relevant phases: admission and identity checks, native analysis, decoding, lookup, projection, serialization, Evidence retention, and cleanup. Include catalog discovery and extra calls when they affect the completed task. Use the evidence to choose the smallest structural correction: | Observed cost | Candidate correction | Condition to establish | | --------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------ | | Repeated scans of validated facts | Reuse existing order or lookup structure | The owner establishes ordering and identity; every matching alternative survives | | Repeated equivalent engine work | Share a validated result or in-flight producer | Inputs, freshness, lifetime, and per-caller outcomes remain explicit | | Full reports for selected facts | Push selection or projection to the earliest capable owner | Required facts and evidence remain reachable; examined coverage is reported | | Large temporary transport buffers | Decode incrementally or use bounded source reads | Validate the whole admitted document; retained facts and copies still consume memory | | Many repeated homogeneous reads | Share admission, decoding, or batch work | Preserve item identity, order where required, and individual failures | Do not introduce an index, generic cache, batch endpoint, or orchestration layer without identifying the work it removes and its maintenance/resource cost. Projection after materializing a full report may reduce output while leaving analysis time and peak memory unchanged. Fix missing or incorrect facts before benchmarking an alternative composition against a better-covered workflow. ## Keep one interpretation and a defined reuse lifetime Let the producer boundary validate and normalize facts once. Consumers query that representation through the shared CLI/MCP implementation; adapters should not rebuild relationships or independently reinterpret raw reports. Keep lookup identity separate from display formatting. Reuse contracts when their intent matches, honoring requested detail and complete Evidence access. For every cache or shared producer, state its key, owner, invalidation, retained size, and lifetime. Account for result-affecting target bytes, engine contents, analysis options, architecture/load mapping, and parser/schema versions where they affect reuse. Validate live state before calling a cached observation current. Cache a refusal only when it is deterministic for that validated key; malformed, partial, transient, or cancelled attempts need explicit retry policy. One cancelled waiter must not invalidate a successful peer. Preserve producer failure context and each caller's cancellation reason. Retain ownership and capacity charges until shared work and cleanup settle; preserve completed observations when cleanup fails. Exercise invalidation, concurrent consumers, last-waiter cancellation, close, and cleanup retry when those paths change. Bound the process family and retained state, not just a parent heap or worker count. Account for decoding and serialization expansion before allocation. Choose CPU, memory, concurrency, and disk limits from the host and workload; stop before OOM and verify owned cleanup. A guard-stopped task is incomplete. Do not replace a transport buffer cap with an unbounded retained inventory or hide partial results behind a success status. ## Compare completed tasks and limit the claim Run the affected real public workflow before and after with equivalent inputs, [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: deliberate; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: rea-analysis-optimization, test-suite, rea-ci-tests-audit, optimize, rea, providers।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: reverse-engineering-legacy-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `rea-analysis-optimization`
- `test-suite`
- `rea-ci-tests-audit`
- `optimize`
- `rea`
- `providers`
- `shared`
- `analysis`
- `workflows`
- `context`
- `latency`
- `cpu`
- `memory`
- `while`

### Invocation

```bash
nexus ask "<task>" --role rea-analysis-optimization
nexus prompt --role rea-analysis-optimization
nexus team role rea-analysis-optimization
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `rea-analysis-optimization` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `test-suite` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `rea-ci-tests-audit` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `optimize` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `rea` | must be verified before promotion to production | audit log or reproducible transcript |
| `providers` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `shared` | must be verified before promotion to production | test report and reviewer sign-off |
| `analysis` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected rea-analysis-optimization, test-suite, rea-ci-tests-audit surface and its owners.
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
Primary teams: reverse-engineering-legacy-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role rea-analysis-optimization` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as rea-analysis-optimization. Review the current state of rea-analysis-optimization and list the top three risks ordered by task success.

Act as rea-analysis-optimization. Produce a reversible plan to improve test-suite with explicit verification commands and a rollback path.

Act as rea-analysis-optimization. Explain to a newcomer in Bangla and English why rea-ci-tests-audit matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising rea-analysis-optimization without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "rea-analysis-optimization"
nexus vault bundle "rea-analysis-optimization"
nexus routelearn record --task "..." --predicted general --actual rea-analysis-optimization
nexus timeline add --role rea-analysis-optimization --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `rea-analysis-optimization` | operational boundary | `rea-analysis-optimization` |
| `test-suite` | core concept to verify | `rea-analysis-optimization` |
| `rea-ci-tests-audit` | review criterion | `rea-analysis-optimization` |
| `optimize` | design constraint | `rea-analysis-optimization` |
| `rea` | operational boundary | `rea-analysis-optimization` |
| `providers` | core concept to verify | `rea-analysis-optimization` |
| `shared` | core concept to verify | `rea-analysis-optimization` |
| `analysis` | design constraint | `rea-analysis-optimization` |

### Search this handbook with the local vault

```bash
nexus vault search "rea-analysis-optimization" --prefix playbooks/roles
nexus vault bundle "rea-analysis-optimization rea-analysis-optimization"
```

---

*Generated from the installed role definition (`rea.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
