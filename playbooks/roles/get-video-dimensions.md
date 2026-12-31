# get-video-dimensions

> Role ID: `get-video-dimensions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Getting the width and height of a video file with Mediabunny # Getting video dimensions with Mediabunny Mediabunny can extract the width and height of a video file. It works in browser, Node.js, and Bun environments. ## Getting video dimensions ```tsx import { Input, ALL_FORMATS, UrlSource } from "mediabunny"; export const getVideoDimensions = async (src: string) => { const input = new Input({ formats: ALL_FORMATS, source: new UrlSource(src, { getRetryDelay: () => null, }), }); const videoTrack = await input.getPrimaryVideoTrack(); if (!videoTrack) { throw new Error("No video track found"); } return { width: videoTrack.displayWidth, height: videoTrack.displayHeight, }; }; ``` ## Usage ```tsx const dimensions = await getVideoDimensions("https://remotion.media/video.mp4"); console.log(dimensions.width); // e.g. 1920 console.log(dimensions.height); // e.g. 1080 ``` ## Using with local files For local files, use `FileSource` instead of `UrlSource`: ```tsx import { Input, ALL_FORMATS, FileSource } from "mediabunny"; const input = new Input({ formats: ALL_FORMATS, source: new FileSource(file), // File object from input or drag-drop }); const videoTrack = await input.getPrimaryVideoTrack(); const width = videoTrack.displayWidth; const height = videoTrack.displayHeight; ``` ## Using with staticFile in Remotion ```tsx import { staticFile } from "remotion"; const dimensions = await getVideoDimensions(staticFile("video.mp4")); ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: get-video-dimensions, width, height, video, file, mediabunny।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `get-video-dimensions`
- `width`
- `height`
- `video`
- `file`
- `mediabunny`
- `width height`
- `height video`
- `video file`
- `file mediabunny`

### Invocation

```bash
nexus ask "<task>" --role get-video-dimensions
nexus prompt --role get-video-dimensions
nexus team role get-video-dimensions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `get-video-dimensions` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `width` | must be verified before promotion to production | audit log or reproducible transcript |
| `height` | directly affects reliability and user-visible behaviour | documented decision record |
| `video` | shapes design decisions in skills | documented decision record |
| `file` | a common source of silent regressions when changed | configuration diff and validation output |
| `mediabunny` | must be verified before promotion to production | documented decision record |
| `width height` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `height video` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected get-video-dimensions, width, height surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role get-video-dimensions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as get-video-dimensions. Review the current state of get-video-dimensions and list the top three risks ordered by task success.

Act as get-video-dimensions. Produce a reversible plan to improve width with explicit verification commands and a rollback path.

Act as get-video-dimensions. Explain to a newcomer in Bangla and English why height matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising get-video-dimensions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "get-video-dimensions"
nexus vault bundle "get-video-dimensions"
nexus routelearn record --task "..." --predicted general --actual get-video-dimensions
nexus timeline add --role get-video-dimensions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `get-video-dimensions` | operational boundary | `get-video-dimensions` |
| `width` | review criterion | `get-video-dimensions` |
| `height` | core concept to verify | `get-video-dimensions` |
| `video` | operational boundary | `get-video-dimensions` |
| `file` | measurement surface | `get-video-dimensions` |
| `mediabunny` | measurement surface | `get-video-dimensions` |
| `width height` | review criterion | `get-video-dimensions` |
| `height video` | measurement surface | `get-video-dimensions` |

### Search this handbook with the local vault

```bash
nexus vault search "get-video-dimensions" --prefix playbooks/roles
nexus vault bundle "get-video-dimensions get-video-dimensions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
