# videos

> Role ID: `videos` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Embedding videos in Remotion - trimming, volume, speed, looping, pitch # Using videos in Remotion ## Prerequisites First, the @remotion/media package needs to be installed. If it is not, use the following command: ```bash npx remotion add @remotion/media # If project uses npm bunx remotion add @remotion/media # If project uses bun yarn remotion add @remotion/media # If project uses yarn pnpm exec remotion add @remotion/media # If project uses pnpm ``` Use `<Video>` from `@remotion/media` to embed videos into your composition. ```tsx import { Video } from "@remotion/media"; import { staticFile } from "remotion"; export const MyComposition = () => { return <Video src={staticFile("video.mp4")} />; }; ``` Remote URLs are also supported: ```tsx <Video src="https://remotion.media/video.mp4" /> ``` ## Trimming Use `trimBefore` and `trimAfter` to remove portions of the video. Values are in seconds. ```tsx const { fps } = useVideoConfig(); return ( <Video src={staticFile("video.mp4")} trimBefore={2 * fps} // Skip the first 2 seconds trimAfter={10 * fps} // End at the 10 second mark /> ); ``` ## Delaying Wrap the video in a `<Sequence>` to delay when it appears: ```tsx import { Sequence, staticFile } from "remotion"; import { Video } from "@remotion/media"; const { fps } = useVideoConfig(); return ( <Sequence from={1 * fps}> <Video src={staticFile("video.mp4")} /> </Sequence> ); ``` The video will appear after 1 second. ## Sizing and Position Use the `style` prop to control size and position: ```tsx <Video src={staticFile("video.mp4")} style={{ width: 500, height: 300, position: "absolute", top: 100, left: 50, objectFit: "cover", }} /> ``` ## Volume Set a static volume (0 to 1): ```tsx <Video src={staticFile("video.mp4")} volume={0.5} /> ``` Or use a callback for dynamic volume based on the current frame: ```tsx import { interpolate } from "remotion"; const { fps } = useVideoConfig(); return ( <Video src={staticFile("video.mp4")} volume={(f) => interpolate(f, [0, 1 * fps], [0, 1], { extrapolateRight: "clamp" }) } /> ); ``` Use `muted` to silence the video entirely: ```tsx <Video src={staticFile("video.mp4")} muted /> ``` ## Speed Use `playbackRate` to change the playback speed: ```tsx <Video src={staticFile("video.mp4")} playbackRate={2} /> {/* 2x speed */} <Video src={staticFile("video.mp4")} playbackRate={0.5} /> {/* Half speed */} ``` Reverse playback is not supported. ## Looping Use `loop` to loop the video indefinitely: ```tsx <Video src={staticFile("video.mp4")} loop /> ``` Use `loopVolumeCurveBehavior` to control how the frame count behaves when looping: - `"repeat"`: Frame count resets to 0 each loop (for `volume` callback) - `"extend"`: Frame count continues incrementing ```tsx <Video src={staticFile("video.mp4")} loop loopVolumeCurveBehavior="extend" volume={(f) => interpolate(f, [0, 300], [1, 0])} // Fade out over multiple loops /> ``` ## Pitch Use `toneFrequency` to adjust the pitch without affecting speed. Values range from 0.01 to 2: ```tsx <Video src={staticFile("video.mp4")} toneFrequency={1.5} // Higher pitch /> <Video src={staticFile("video.mp4")} toneFrequency={0.8} // Lower pitch /> ``` Pitch shifting only works during server-side rendering, not in the Remotion Studio preview or in the `<Player />`.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: videos, embedding, remotion, trimming, volume, speed।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `videos`
- `embedding`
- `remotion`
- `trimming`
- `volume`
- `speed`
- `looping`
- `pitch`
- `videos embedding`
- `embedding videos`
- `videos remotion`
- `remotion trimming`
- `trimming volume`
- `volume speed`

### Invocation

```bash
nexus ask "<task>" --role videos
nexus prompt --role videos
nexus team role videos
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `videos` | must be verified before promotion to production | test report and reviewer sign-off |
| `embedding` | shapes design decisions in skills | test report and reviewer sign-off |
| `remotion` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `trimming` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `volume` | provides a measurable signal for acceptance criteria | documented decision record |
| `speed` | shapes design decisions in skills | audit log or reproducible transcript |
| `looping` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `pitch` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected videos, embedding, remotion surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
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
| Root cause crosses domain boundaries | `nexus teams role videos` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as videos. Review the current state of videos and list the top three risks ordered by task success.

Act as videos. Produce a reversible plan to improve embedding with explicit verification commands and a rollback path.

Act as videos. Explain to a newcomer in Bangla and English why remotion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising videos without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "videos"
nexus vault bundle "videos"
nexus routelearn record --task "..." --predicted general --actual videos
nexus timeline add --role videos --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `videos` | core concept to verify | `videos` |
| `embedding` | measurement surface | `videos` |
| `remotion` | core concept to verify | `videos` |
| `trimming` | operational boundary | `videos` |
| `volume` | design constraint | `videos` |
| `speed` | design constraint | `videos` |
| `looping` | core concept to verify | `videos` |
| `pitch` | core concept to verify | `videos` |

### Search this handbook with the local vault

```bash
nexus vault search "videos" --prefix playbooks/roles
nexus vault bundle "videos videos"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
