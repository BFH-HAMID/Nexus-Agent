# trimming

> Role ID: `trimming` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Trimming patterns for Remotion - cut the beginning or end of animations Use `<Sequence>` with a negative `from` value to trim the start of an animation. ## Trim the Beginning A negative `from` value shifts time backwards, making the animation start partway through: ```tsx import { Sequence, useVideoConfig } from "remotion"; const fps = useVideoConfig(); <Sequence from={-0.5 * fps}> <MyAnimation /> </Sequence> ``` The animation appears 15 frames into its progress - the first 15 frames are trimmed off. Inside `<MyAnimation>`, `useCurrentFrame()` starts at 15 instead of 0. ## Trim the End Use `durationInFrames` to unmount content after a specified duration: ```tsx <Sequence durationInFrames={1.5 * fps}> <MyAnimation /> </Sequence> ``` The animation plays for 45 frames, then the component unmounts. ## Trim and Delay Nest sequences to both trim the beginning and delay when it appears: ```tsx <Sequence from={30}> <Sequence from={-15}> <MyAnimation /> </Sequence> </Sequence> ``` The inner sequence trims 15 frames from the start, and the outer sequence delays the result by 30 frames.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: deliberate; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: trimming, patterns, remotion, cut, beginning, end।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `trimming`
- `patterns`
- `remotion`
- `cut`
- `beginning`
- `end`
- `animations`
- `trimming patterns`
- `patterns remotion`
- `remotion cut`
- `cut beginning`
- `beginning end`
- `end animations`

### Invocation

```bash
nexus ask "<task>" --role trimming
nexus prompt --role trimming
nexus team role trimming
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `trimming` | a common source of silent regressions when changed | documented decision record |
| `patterns` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `remotion` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `cut` | must be verified before promotion to production | configuration diff and validation output |
| `beginning` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `end` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `animations` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `trimming patterns` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected trimming, patterns, remotion surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role trimming` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as trimming. Review the current state of trimming and list the top three risks ordered by task success.

Act as trimming. Produce a reversible plan to improve patterns with explicit verification commands and a rollback path.

Act as trimming. Explain to a newcomer in Bangla and English why remotion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising trimming without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "trimming"
nexus vault bundle "trimming"
nexus routelearn record --task "..." --predicted general --actual trimming
nexus timeline add --role trimming --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `trimming` | design constraint | `trimming` |
| `patterns` | measurement surface | `trimming` |
| `remotion` | measurement surface | `trimming` |
| `cut` | operational boundary | `trimming` |
| `beginning` | measurement surface | `trimming` |
| `end` | operational boundary | `trimming` |
| `animations` | core concept to verify | `trimming` |
| `trimming patterns` | measurement surface | `trimming` |

### Search this handbook with the local vault

```bash
nexus vault search "trimming" --prefix playbooks/roles
nexus vault bundle "trimming trimming"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
