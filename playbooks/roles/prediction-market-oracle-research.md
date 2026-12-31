# prediction-market-oracle-research

> Role ID: `prediction-market-oracle-research` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Research prediction markets as data sources or oracle signals for products, agents, dashboards, and corporate decision intelligence. Use for source-grounded analysis of market-implied probabilities, caveats, and integration patterns without investment advice. Use when evaluating prediction markets as a data source or oracle signal for a product, agent, or dashboard. # Prediction Market Oracle Research Use this skill when prediction markets are being considered as a data source, forecasting input, oracle-like signal, or decision-intelligence layer. ## Guardrails - Do not treat market prices as objective truth. - Do not provide investment advice or trading recommendations. - Separate venue mechanics, liquidity, incentives, and resolution rules from the implied signal. - Call out manipulation, thin liquidity, stale markets, and ambiguous outcomes. - For on-chain or execution-linked systems, run `llm-trading-agent-security` before granting any write authority. ## Research Workflow 1. Define the decision the signal is meant to inform. 2. Find relevant markets, events, tags, and venues. 3. Record market-implied probabilities with timestamps and source links. 4. Evaluate signal quality: - liquidity - spread - market age - trader/incentive concentration if known - resolution authority - geography or account restrictions 5. Compare against non-market sources such as filings, news, polls, research, customer data, or internal KPIs. 6. Recommend whether the signal is usable, weak, or unsuitable for the stated decision. ## Integration Patterns - Research assistant: source-grounded context for a human analyst. - Dashboard signal: market-implied probability alongside internal metrics. - Agent memory input: a time-stamped signal that can be retrieved later. - Alerting input: notify when probabilities, spreads, or liquidity cross a threshold. - Scenario planning: compare multiple event outcomes without automating trades. ## Output Contract Use: 1. decision context 2. market sources 3. signal quality 4. comparison sources 5. integration recommendation 6. caveats End with: ```text Prediction-market signals are informational inputs, not investment advice. ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: prediction-market-oracle-research, source-grounded, market-implied, research, prediction, markets।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: blockchain-defi-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `prediction-market-oracle-research`
- `source-grounded`
- `market-implied`
- `research`
- `prediction`
- `markets`
- `data`
- `sources`
- `oracle`
- `signals`
- `products`
- `dashboards`
- `corporate`
- `decision`

### Invocation

```bash
nexus ask "<task>" --role prediction-market-oracle-research
nexus prompt --role prediction-market-oracle-research
nexus team role prediction-market-oracle-research
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `prediction-market-oracle-research` | shapes design decisions in skills | configuration diff and validation output |
| `source-grounded` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `market-implied` | must be verified before promotion to production | test report and reviewer sign-off |
| `research` | provides a measurable signal for acceptance criteria | documented decision record |
| `prediction` | a common source of silent regressions when changed | configuration diff and validation output |
| `markets` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `data` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `sources` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected prediction-market-oracle-research, source-grounded, market-implied surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when an assumption fails verification twice.
Primary teams: blockchain-defi-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role prediction-market-oracle-research` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as prediction-market-oracle-research. Review the current state of prediction-market-oracle-research and list the top three risks ordered by task success.

Act as prediction-market-oracle-research. Produce a reversible plan to improve source-grounded with explicit verification commands and a rollback path.

Act as prediction-market-oracle-research. Explain to a newcomer in Bangla and English why market-implied matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising prediction-market-oracle-research without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "prediction-market-oracle-research"
nexus vault bundle "prediction-market-oracle-research"
nexus routelearn record --task "..." --predicted general --actual prediction-market-oracle-research
nexus timeline add --role prediction-market-oracle-research --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `prediction-market-oracle-research` | measurement surface | `prediction-market-oracle-research` |
| `source-grounded` | measurement surface | `prediction-market-oracle-research` |
| `market-implied` | operational boundary | `prediction-market-oracle-research` |
| `research` | operational boundary | `prediction-market-oracle-research` |
| `prediction` | operational boundary | `prediction-market-oracle-research` |
| `markets` | operational boundary | `prediction-market-oracle-research` |
| `data` | review criterion | `prediction-market-oracle-research` |
| `sources` | core concept to verify | `prediction-market-oracle-research` |

### Search this handbook with the local vault

```bash
nexus vault search "prediction-market-oracle-research" --prefix playbooks/roles
nexus vault bundle "prediction-market-oracle-research prediction-market-oracle-research"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
