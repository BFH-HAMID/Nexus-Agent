# charts

> Role ID: `charts` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Chart and data visualization patterns for Remotion. Use when creating bar charts, pie charts, histograms, progress bars, or any data-driven animations. # Charts in Remotion You can create bar charts in Remotion by using regular React code - HTML and SVG is allowed, as well as D3.js. ## No animations not powered by `useCurrentFrame()` Disable all animations by third party libraries. They will cause flickering during rendering. Instead, drive all animations from `useCurrentFrame()`. ## Bar Chart Animations See [Bar Chart Example](assets/charts-bar-chart.tsx) for a basic example implementation. ### Staggered Bars You can animate the height of the bars and stagger them like this: ```tsx const STAGGER_DELAY = 5; const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const bars = data.map((item, i) => { const delay = i * STAGGER_DELAY; const height = spring({ frame, fps, delay, config: {damping: 200}, }); return <div style={{height: height * item.value}} />; }); ``` ## Pie Chart Animation Animate segments using stroke-dashoffset, starting from 12 o'clock. ```tsx const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const progress = interpolate(frame, [0, 100], [0, 1]); const circumference = 2 * Math.PI * radius; const segmentLength = (value / total) * circumference; const offset = interpolate(progress, [0, 1], [segmentLength, 0]); <circle r={radius} cx={center} cy={center} fill="none" stroke={color} strokeWidth={strokeWidth} strokeDasharray={`${segmentLength} ${circumference}`} strokeDashoffset={offset} transform={`rotate(-90 ${center} ${center})`} />; ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: data-driven, charts, chart, data, visualization, patterns।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: data-engineering-analytics-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `data-driven`
- `charts`
- `chart`
- `data`
- `visualization`
- `patterns`
- `remotion`
- `bar`
- `pie`
- `histograms`
- `progress`
- `bars`
- `animations`
- `charts chart`

### Invocation

```bash
nexus ask "<task>" --role charts
nexus prompt --role charts
nexus team role charts
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `data-driven` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `charts` | shapes design decisions in skills | configuration diff and validation output |
| `chart` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `data` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `visualization` | a common source of silent regressions when changed | documented decision record |
| `patterns` | must be verified before promotion to production | test report and reviewer sign-off |
| `remotion` | shapes design decisions in skills | configuration diff and validation output |
| `bar` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected data-driven, charts, chart surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when an assumption fails verification twice.
Primary teams: data-engineering-analytics-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role charts` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as charts. Review the current state of data-driven and list the top three risks ordered by task success.

Act as charts. Produce a reversible plan to improve charts with explicit verification commands and a rollback path.

Act as charts. Explain to a newcomer in Bangla and English why chart matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising data-driven without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "charts"
nexus vault bundle "charts"
nexus routelearn record --task "..." --predicted general --actual charts
nexus timeline add --role charts --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `data-driven` | operational boundary | `charts` |
| `charts` | review criterion | `charts` |
| `chart` | core concept to verify | `charts` |
| `data` | operational boundary | `charts` |
| `visualization` | operational boundary | `charts` |
| `patterns` | review criterion | `charts` |
| `remotion` | core concept to verify | `charts` |
| `bar` | core concept to verify | `charts` |

### Search this handbook with the local vault

```bash
nexus vault search "charts" --prefix playbooks/roles
nexus vault bundle "data-driven data-driven"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
