# calculate-metadata

> Role ID: `calculate-metadata` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Dynamically set composition duration, dimensions, and props # Using calculateMetadata Use `calculateMetadata` on a `<Composition>` to dynamically set duration, dimensions, and transform props before rendering. ```tsx <Composition id="MyComp" component={MyComponent} durationInFrames={300} fps={30} width={1920} height={1080} defaultProps={{videoSrc: 'https://remotion.media/video.mp4'}} calculateMetadata={calculateMetadata} /> ``` ## Setting duration based on a video Use the `getMediaMetadata()` function from the mediabunny/metadata skill to get the video duration: ```tsx import {CalculateMetadataFunction} from 'remotion'; import {getMediaMetadata} from '../get-media-metadata'; const calculateMetadata: CalculateMetadataFunction<Props> = async ({props}) => { const {durationInSeconds} = await getMediaMetadata(props.videoSrc); return { durationInFrames: Math.ceil(durationInSeconds * 30), }; }; ``` ## Matching dimensions of a video ```tsx const calculateMetadata: CalculateMetadataFunction<Props> = async ({props}) => { const {durationInSeconds, dimensions} = await getMediaMetadata(props.videoSrc); return { durationInFrames: Math.ceil(durationInSeconds * 30), width: dimensions?.width ?? 1920, height: dimensions?.height ?? 1080, }; }; ``` ## Setting duration based on multiple videos ```tsx const calculateMetadata: CalculateMetadataFunction<Props> = async ({props}) => { const metadataPromises = props.videos.map((video) => getMediaMetadata(video.src)); const allMetadata = await Promise.all(metadataPromises); const totalDuration = allMetadata.reduce((sum, meta) => sum + meta.durationInSeconds, 0); return { durationInFrames: Math.ceil(totalDuration * 30), }; }; ``` ## Setting a default outName Set the default output filename based on props: ```tsx const calculateMetadata: CalculateMetadataFunction<Props> = async ({props}) => { return { defaultOutName: `video-${props.id}.mp4`, }; }; ``` ## Transforming props Fetch data or transform props before rendering: ```tsx const calculateMetadata: CalculateMetadataFunction<Props> = async ({props, abortSignal}) => { const response = await fetch(props.dataUrl, {signal: abortSignal}); const data = await response.json(); return { props: { ...props, fetchedData: data, }, }; }; ``` The `abortSignal` cancels stale requests when props change in the Studio. ## Return value All fields are optional. Returned values override the `<Composition>` props: - `durationInFrames`: Number of frames - `width`: Composition width in pixels - `height`: Composition height in pixels - `fps`: Frames per second - `props`: Transformed props passed to the component - `defaultOutName`: Default output filename - `defaultCodec`: Default codec for rendering

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: calculate-metadata, dynamically, set, composition, duration, dimensions।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `calculate-metadata`
- `dynamically`
- `set`
- `composition`
- `duration`
- `dimensions`
- `props`
- `dynamically set`
- `set composition`
- `composition duration`
- `duration dimensions`
- `dimensions props`

### Invocation

```bash
nexus ask "<task>" --role calculate-metadata
nexus prompt --role calculate-metadata
nexus team role calculate-metadata
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `calculate-metadata` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `dynamically` | a common source of silent regressions when changed | configuration diff and validation output |
| `set` | shapes design decisions in skills | test report and reviewer sign-off |
| `composition` | a common source of silent regressions when changed | configuration diff and validation output |
| `duration` | shapes design decisions in skills | audit log or reproducible transcript |
| `dimensions` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `props` | shapes design decisions in skills | documented decision record |
| `dynamically set` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected calculate-metadata, dynamically, set surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | verified both in CI and on a realistic sample |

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
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role calculate-metadata` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as calculate-metadata. Review the current state of calculate-metadata and list the top three risks ordered by task success.

Act as calculate-metadata. Produce a reversible plan to improve dynamically with explicit verification commands and a rollback path.

Act as calculate-metadata. Explain to a newcomer in Bangla and English why set matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising calculate-metadata without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "calculate-metadata"
nexus vault bundle "calculate-metadata"
nexus routelearn record --task "..." --predicted general --actual calculate-metadata
nexus timeline add --role calculate-metadata --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `calculate-metadata` | measurement surface | `calculate-metadata` |
| `dynamically` | measurement surface | `calculate-metadata` |
| `set` | core concept to verify | `calculate-metadata` |
| `composition` | operational boundary | `calculate-metadata` |
| `duration` | review criterion | `calculate-metadata` |
| `dimensions` | design constraint | `calculate-metadata` |
| `props` | design constraint | `calculate-metadata` |
| `dynamically set` | measurement surface | `calculate-metadata` |

### Search this handbook with the local vault

```bash
nexus vault search "calculate-metadata" --prefix playbooks/roles
nexus vault bundle "calculate-metadata calculate-metadata"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
