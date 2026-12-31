# extract-frames

> Role ID: `extract-frames` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Extract frames from videos at specific timestamps using Mediabunny # Extracting frames from videos Use Mediabunny to extract frames from videos at specific timestamps. This is useful for generating thumbnails, filmstrips, or processing individual frames. ## The `extractFrames()` function This function can be copy-pasted into any project. ```tsx import { ALL_FORMATS, Input, UrlSource, VideoSample, VideoSampleSink, } from "mediabunny"; type Options = { track: { width: number; height: number }; container: string; durationInSeconds: number | null; }; export type ExtractFramesTimestampsInSecondsFn = ( options: Options ) => Promise<number[]> | number[]; export type ExtractFramesProps = { src: string; timestampsInSeconds: number[] | ExtractFramesTimestampsInSecondsFn; onVideoSample: (sample: VideoSample) => void; signal?: AbortSignal; }; export async function extractFrames({ src, timestampsInSeconds, onVideoSample, signal, }: ExtractFramesProps): Promise<void> { using input = new Input({ formats: ALL_FORMATS, source: new UrlSource(src), }); const [durationInSeconds, format, videoTrack] = await Promise.all([ input.computeDuration(), input.getFormat(), input.getPrimaryVideoTrack(), ]); if (!videoTrack) { throw new Error("No video track found in the input"); } if (signal?.aborted) { throw new Error("Aborted"); } const timestamps = typeof timestampsInSeconds === "function" ? await timestampsInSeconds({ track: { width: videoTrack.displayWidth, height: videoTrack.displayHeight, }, container: format.name, durationInSeconds, }) : timestampsInSeconds; if (timestamps.length === 0) { return; } if (signal?.aborted) { throw new Error("Aborted"); } const sink = new VideoSampleSink(videoTrack); for await (using videoSample of sink.samplesAtTimestamps(timestamps)) { if (signal?.aborted) { break; } if (!videoSample) { continue; } onVideoSample(videoSample); } } ``` ## Basic usage Extract frames at specific timestamps: ```tsx await extractFrames({ src: "https://remotion.media/video.mp4", timestampsInSeconds: [0, 1, 2, 3, 4], onVideoSample: (sample) => { const canvas = document.createElement("canvas"); canvas.width = sample.displayWidth; canvas.height = sample.displayHeight; const ctx = canvas.getContext("2d"); sample.draw(ctx!, 0, 0); }, }); ``` ## Creating a filmstrip Use a callback function to dynamically calculate timestamps based on video metadata: ```tsx const canvasWidth = 500; const canvasHeight = 80; const fromSeconds = 0; const toSeconds = 10; await extractFrames({ src: "https://remotion.media/video.mp4", timestampsInSeconds: async ({ track, durationInSeconds }) => { const aspectRatio = track.width / track.height; const amountOfFramesFit = Math.ceil( canvasWidth / (canvasHeight * aspectRatio) ); const segmentDuration = toSeconds - fromSeconds; const timestamps: number[] = []; for (let i = 0; i < amountOfFramesFit; i++) { timestamps.push( fromSeconds + (segmentDuration / amountOfFramesFit) * (i + 0.5) ); } return timestamps; }, onVideoSample: (sample) => { console.log(`Frame at ${sample.timestamp}s`); const canvas = document.createElement("canvas"); canvas.width = sample.displayWidth; canvas.height = sample.displayHeight; const ctx = canvas.getContext("2d"); sample.draw(ctx!, 0, 0); }, }); ``` ## Cancellation with AbortSignal Cancel frame extraction after a timeout: ```tsx const controller = new AbortController(); setTimeout(() => controller.abort(), 5000); try { await extractFrames({ src: "https://remotion.media/video.mp4", timestampsInSeconds: [0, 1, 2, 3, 4], onVideoSample: (sample) => { using frame = sample; const canvas = document.createElement("canvas"); canvas.width = frame.displayWidth; canvas.height = frame.displayHeight; const ctx = canvas.getContext("2d"); frame.draw(ctx!, 0, 0); }, signal: controller.signal, }); console.log("Frame extraction complete!"); } catch (error) { console.error("Frame extraction was aborted or failed:", error); } ``` ## Timeout with Promise.race ```tsx const controller = new AbortController(); const timeoutPromise = new Promise<never>((_, reject) => { const timeoutId = setTimeout(() => { controller.abort(); reject(new Error("Frame extraction timed out after 10 seconds")); }, 10000); controller.signal.addEventListener("abort", () => clearTimeout(timeoutId), { once: true, }); }); try { await Promise.race([ extractFrames({ src: "https://remotion.media/video.mp4", timestampsInSeconds: [0, 1, 2, 3, 4], onVideoSample: (sample) => { using frame = sample; const canvas = document.createElement("canvas"); canvas.width = frame.displayWidth; canvas.height = frame.displayHeight; const ctx = canvas.getContext("2d"); frame.draw(ctx!, 0, 0); }, signal: controller.signal, }), timeoutPromise, ]); console.log("Frame extraction complete!"); } catch (error) { console.error("Frame extraction was aborted or failed:", error); } ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: extract-frames, extract, frames, videos, specific, timestamps।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `extract-frames`
- `extract`
- `frames`
- `videos`
- `specific`
- `timestamps`
- `mediabunny`
- `extract frames`
- `frames videos`
- `videos specific`
- `specific timestamps`
- `timestamps mediabunny`

### Invocation

```bash
nexus ask "<task>" --role extract-frames
nexus prompt --role extract-frames
nexus team role extract-frames
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `extract-frames` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `extract` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `frames` | directly affects reliability and user-visible behaviour | documented decision record |
| `videos` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `specific` | must be verified before promotion to production | documented decision record |
| `timestamps` | must be verified before promotion to production | test report and reviewer sign-off |
| `mediabunny` | shapes design decisions in skills | test report and reviewer sign-off |
| `extract frames` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected extract-frames, extract, frames surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role extract-frames` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as extract-frames. Review the current state of extract-frames and list the top three risks ordered by task success.

Act as extract-frames. Produce a reversible plan to improve extract with explicit verification commands and a rollback path.

Act as extract-frames. Explain to a newcomer in Bangla and English why frames matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising extract-frames without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "extract-frames"
nexus vault bundle "extract-frames"
nexus routelearn record --task "..." --predicted general --actual extract-frames
nexus timeline add --role extract-frames --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `extract-frames` | core concept to verify | `extract-frames` |
| `extract` | operational boundary | `extract-frames` |
| `frames` | design constraint | `extract-frames` |
| `videos` | design constraint | `extract-frames` |
| `specific` | core concept to verify | `extract-frames` |
| `timestamps` | review criterion | `extract-frames` |
| `mediabunny` | review criterion | `extract-frames` |
| `extract frames` | core concept to verify | `extract-frames` |

### Search this handbook with the local vault

```bash
nexus vault search "extract-frames" --prefix playbooks/roles
nexus vault bundle "extract-frames extract-frames"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
