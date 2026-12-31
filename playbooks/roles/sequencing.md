# sequencing

> Role ID: `sequencing` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Sequencing patterns for Remotion - delay, trim, limit duration of items Use `<Sequence>` to delay when an element appears in the timeline. ```tsx import { Sequence } from "remotion"; const {fps} = useVideoConfig(); <Sequence from={1 * fps} durationInFrames={2 * fps} premountFor={1 * fps}> <Title /> </Sequence> <Sequence from={2 * fps} durationInFrames={2 * fps} premountFor={1 * fps}> <Subtitle /> </Sequence> ``` This will by default wrap the component in an absolute fill element. If the items should not be wrapped, use the `layout` prop: ```tsx <Sequence layout="none"> <Title /> </Sequence> ``` ## Premounting This loads the component in the timeline before it is actually played. Always premount any `<Sequence>`! ```tsx <Sequence premountFor={1 * fps}> <Title /> </Sequence> ``` ## Series Use `<Series>` when elements should play one after another without overlap. ```tsx import {Series} from 'remotion'; <Series> <Series.Sequence durationInFrames={45}> <Intro /> </Series.Sequence> <Series.Sequence durationInFrames={60}> <MainContent /> </Series.Sequence> <Series.Sequence durationInFrames={30}> <Outro /> </Series.Sequence> </Series>; ``` Same as with `<Sequence>`, the items will be wrapped in an absolute fill element by default when using `<Series.Sequence>`, unless the `layout` prop is set to `none`. ### Series with overlaps Use negative offset for overlapping sequences: ```tsx <Series> <Series.Sequence durationInFrames={60}> <SceneA /> </Series.Sequence> <Series.Sequence offset={-15} durationInFrames={60}> {/* Starts 15 frames before SceneA ends */} <SceneB /> </Series.Sequence> </Series> ``` ## Frame References Inside Sequences Inside a Sequence, `useCurrentFrame()` returns the local frame (starting from 0): ```tsx <Sequence from={60} durationInFrames={30}> <MyComponent /> {/* Inside MyComponent, useCurrentFrame() returns 0-29, not 60-89 */} </Sequence> ``` ## Nested Sequences Sequences can be nested for complex timing: ```tsx <Sequence from={0} durationInFrames={120}> <Background /> <Sequence from={15} durationInFrames={90} layout="none"> <Title /> </Sequence> <Sequence from={45} durationInFrames={60} layout="none"> <Subtitle /> </Sequence> </Sequence> ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: sequencing, patterns, remotion, delay, trim, limit।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `sequencing`
- `patterns`
- `remotion`
- `delay`
- `trim`
- `limit`
- `duration`
- `items`
- `sequencing patterns`
- `patterns remotion`
- `remotion delay`
- `delay trim`
- `trim limit`
- `limit duration`

### Invocation

```bash
nexus ask "<task>" --role sequencing
nexus prompt --role sequencing
nexus team role sequencing
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `sequencing` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `patterns` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `remotion` | must be verified before promotion to production | configuration diff and validation output |
| `delay` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `trim` | must be verified before promotion to production | documented decision record |
| `limit` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `duration` | shapes design decisions in skills | test report and reviewer sign-off |
| `items` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected sequencing, patterns, remotion surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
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
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role sequencing` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as sequencing. Review the current state of sequencing and list the top three risks ordered by task success.

Act as sequencing. Produce a reversible plan to improve patterns with explicit verification commands and a rollback path.

Act as sequencing. Explain to a newcomer in Bangla and English why remotion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising sequencing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "sequencing"
nexus vault bundle "sequencing"
nexus routelearn record --task "..." --predicted general --actual sequencing
nexus timeline add --role sequencing --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `sequencing` | design constraint | `sequencing` |
| `patterns` | core concept to verify | `sequencing` |
| `remotion` | core concept to verify | `sequencing` |
| `delay` | core concept to verify | `sequencing` |
| `trim` | review criterion | `sequencing` |
| `limit` | design constraint | `sequencing` |
| `duration` | design constraint | `sequencing` |
| `items` | design constraint | `sequencing` |

### Search this handbook with the local vault

```bash
nexus vault search "sequencing" --prefix playbooks/roles
nexus vault bundle "sequencing sequencing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
