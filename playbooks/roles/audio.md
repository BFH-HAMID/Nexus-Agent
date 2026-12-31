# audio

> Role ID: `audio` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Using audio and sound in Remotion - importing, trimming, volume, speed, pitch # Using audio in Remotion ## Prerequisites First, the @remotion/media package needs to be installed. If it is not installed, use the following command: ```bash npx remotion add @remotion/media # If project uses npm bunx remotion add @remotion/media # If project uses bun yarn remotion add @remotion/media # If project uses yarn pnpm exec remotion add @remotion/media # If project uses pnpm ``` ## Importing Audio Use `<Audio>` from `@remotion/media` to add audio to your composition. ```tsx import { Audio } from "@remotion/media"; import { staticFile } from "remotion"; export const MyComposition = () => { return <Audio src={staticFile("audio.mp3")} />; }; ``` Remote URLs are also supported: ```tsx <Audio src="https://remotion.media/audio.mp3" /> ``` By default, audio plays from the start, at full volume and full length. Multiple audio tracks can be layered by adding multiple `<Audio>` components. ## Trimming Use `trimBefore` and `trimAfter` to remove portions of the audio. Values are in frames. ```tsx const { fps } = useVideoConfig(); return ( <Audio src={staticFile("audio.mp3")} trimBefore={2 * fps} // Skip the first 2 seconds trimAfter={10 * fps} // End at the 10 second mark /> ); ``` The audio still starts playing at the beginning of the composition - only the specified portion is played. ## Delaying Wrap the audio in a `<Sequence>` to delay when it starts: ```tsx import { Sequence, staticFile } from "remotion"; import { Audio } from "@remotion/media"; const { fps } = useVideoConfig(); return ( <Sequence from={1 * fps}> <Audio src={staticFile("audio.mp3")} /> </Sequence> ); ``` The audio will start playing after 1 second. ## Volume Set a static volume (0 to 1): ```tsx <Audio src={staticFile("audio.mp3")} volume={0.5} /> ``` Or use a callback for dynamic volume based on the current frame: ```tsx import { interpolate } from "remotion"; const { fps } = useVideoConfig(); return ( <Audio src={staticFile("audio.mp3")} volume={(f) => interpolate(f, [0, 1 * fps], [0, 1], { extrapolateRight: "clamp" }) } /> ); ``` The value of `f` starts at 0 when the audio begins to play, not the composition frame. ## Muting Use `muted` to silence the audio. It can be set dynamically: ```tsx const frame = useCurrentFrame(); const { fps } = useVideoConfig(); return ( <Audio src={staticFile("audio.mp3")} muted={frame >= 2 * fps && frame <= 4 * fps} // Mute between 2s and 4s /> ); ``` ## Speed Use `playbackRate` to change the playback speed: ```tsx <Audio src={staticFile("audio.mp3")} playbackRate={2} /> {/* 2x speed */} <Audio src={staticFile("audio.mp3")} playbackRate={0.5} /> {/* Half speed */} ``` Reverse playback is not supported. ## Looping Use `loop` to loop the audio indefinitely: ```tsx <Audio src={staticFile("audio.mp3")} loop /> ``` Use `loopVolumeCurveBehavior` to control how the frame count behaves when looping: - `"repeat"`: Frame count resets to 0 each loop (default) - `"extend"`: Frame count continues incrementing ```tsx <Audio src={staticFile("audio.mp3")} loop loopVolumeCurveBehavior="extend" volume={(f) => interpolate(f, [0, 300], [1, 0])} // Fade out over multiple loops /> ``` ## Pitch Use `toneFrequency` to adjust the pitch without affecting speed. Values range from 0.01 to 2: ```tsx <Audio src={staticFile("audio.mp3")} toneFrequency={1.5} // Higher pitch /> <Audio src={staticFile("audio.mp3")} toneFrequency={0.8} // Lower pitch /> ``` Pitch shifting only works during server-side rendering, not in the Remotion Studio preview or in the `<Player />`.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: audio, sound, remotion, importing, trimming, volume।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `audio`
- `sound`
- `remotion`
- `importing`
- `trimming`
- `volume`
- `speed`
- `pitch`
- `audio sound`
- `sound remotion`
- `remotion importing`
- `importing trimming`
- `trimming volume`
- `volume speed`

### Invocation

```bash
nexus ask "<task>" --role audio
nexus prompt --role audio
nexus team role audio
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `audio` | directly affects reliability and user-visible behaviour | documented decision record |
| `sound` | must be verified before promotion to production | test report and reviewer sign-off |
| `remotion` | must be verified before promotion to production | test report and reviewer sign-off |
| `importing` | must be verified before promotion to production | configuration diff and validation output |
| `trimming` | provides a measurable signal for acceptance criteria | documented decision record |
| `volume` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `speed` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `pitch` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected audio, sound, remotion surface and its owners.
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role audio` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as audio. Review the current state of audio and list the top three risks ordered by task success.

Act as audio. Produce a reversible plan to improve sound with explicit verification commands and a rollback path.

Act as audio. Explain to a newcomer in Bangla and English why remotion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising audio without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "audio"
nexus vault bundle "audio"
nexus routelearn record --task "..." --predicted general --actual audio
nexus timeline add --role audio --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `audio` | core concept to verify | `audio` |
| `sound` | design constraint | `audio` |
| `remotion` | design constraint | `audio` |
| `importing` | review criterion | `audio` |
| `trimming` | review criterion | `audio` |
| `volume` | design constraint | `audio` |
| `speed` | operational boundary | `audio` |
| `pitch` | measurement surface | `audio` |

### Search this handbook with the local vault

```bash
nexus vault search "audio" --prefix playbooks/roles
nexus vault bundle "audio audio"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
