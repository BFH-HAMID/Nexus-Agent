# get-video-duration

> Role ID: `get-video-duration` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Getting the duration of a video file in seconds with Mediabunny # Getting video duration with Mediabunny Mediabunny can extract the duration of a video file. It works in browser, Node.js, and Bun environments. ## Getting video duration ```tsx import { Input, ALL_FORMATS, UrlSource } from "mediabunny"; export const getVideoDuration = async (src: string) => { const input = new Input({ formats: ALL_FORMATS, source: new UrlSource(src, { getRetryDelay: () => null, }), }); const durationInSeconds = await input.computeDuration(); return durationInSeconds; }; ``` ## Usage ```tsx const duration = await getVideoDuration("https://remotion.media/video.mp4"); console.log(duration); // e.g. 10.5 (seconds) ``` ## Using with local files For local files, use `FileSource` instead of `UrlSource`: ```tsx import { Input, ALL_FORMATS, FileSource } from "mediabunny"; const input = new Input({ formats: ALL_FORMATS, source: new FileSource(file), // File object from input or drag-drop }); const durationInSeconds = await input.computeDuration(); ``` ## Using with staticFile in Remotion ```tsx import { staticFile } from "remotion"; const duration = await getVideoDuration(staticFile("video.mp4")); ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: get-video-duration, duration, video, file, seconds, mediabunny।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `get-video-duration`
- `duration`
- `video`
- `file`
- `seconds`
- `mediabunny`
- `duration video`
- `video file`
- `file seconds`
- `seconds mediabunny`

### Invocation

```bash
nexus ask "<task>" --role get-video-duration
nexus prompt --role get-video-duration
nexus team role get-video-duration
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `get-video-duration` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `duration` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `video` | provides a measurable signal for acceptance criteria | documented decision record |
| `file` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `seconds` | directly affects reliability and user-visible behaviour | documented decision record |
| `mediabunny` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `duration video` | shapes design decisions in skills | test report and reviewer sign-off |
| `video file` | directly affects reliability and user-visible behaviour | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected get-video-duration, duration, video surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when an irreversible action is requested without approval.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role get-video-duration` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as get-video-duration. Review the current state of get-video-duration and list the top three risks ordered by task success.

Act as get-video-duration. Produce a reversible plan to improve duration with explicit verification commands and a rollback path.

Act as get-video-duration. Explain to a newcomer in Bangla and English why video matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising get-video-duration without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "get-video-duration"
nexus vault bundle "get-video-duration"
nexus routelearn record --task "..." --predicted general --actual get-video-duration
nexus timeline add --role get-video-duration --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `get-video-duration` | core concept to verify | `get-video-duration` |
| `duration` | operational boundary | `get-video-duration` |
| `video` | core concept to verify | `get-video-duration` |
| `file` | measurement surface | `get-video-duration` |
| `seconds` | design constraint | `get-video-duration` |
| `mediabunny` | core concept to verify | `get-video-duration` |
| `duration video` | design constraint | `get-video-duration` |
| `video file` | review criterion | `get-video-duration` |

### Search this handbook with the local vault

```bash
nexus vault search "get-video-duration" --prefix playbooks/roles
nexus vault bundle "get-video-duration get-video-duration"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
