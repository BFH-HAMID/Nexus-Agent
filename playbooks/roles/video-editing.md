# video-editing

> Role ID: `video-editing` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from raw capture through FFmpeg, Remotion, ElevenLabs, fal.ai, and final polish in Descript or CapCut. Use when the user wants to edit video, cut footage, create vlogs, or build video content. # Video Editing AI-assisted editing for real footage. Not generation from prompts. Editing existing video fast. ## When to Activate - User wants to edit, cut, or structure video footage - Turning long recordings into short-form content - Building vlogs, tutorials, or demo videos from raw capture - Adding overlays, subtitles, music, or voiceover to existing video - Reframing video for different platforms (YouTube, TikTok, Instagram) - User says "edit video", "cut this footage", "make a vlog", or "video workflow" ## Core Thesis AI video editing is useful when you stop asking it to create the whole video and start using it to compress, structure, and augment real footage. The value is not generation. The value is compression. ## The Pipeline For measured reference-driven work, chain `taste-distillation` into `taste-application`, then return here for the editor and final-output review. The standalone taste skills can use existing footage; generation is optional. Before live editor or DAW changes, save a versioned project checkpoint and verify the file exists. Save and verify another checkpoint after the changes. An API readback proves the current in-memory state, not that it was saved. Keep rendered media, editable projects, and creative approval as separate states in the handoff. For MIDI-driven audio, check pitches against the receiving rack's note mapping and audition the result; successful clip creation can still produce silence. For reconstructed projects, validate through native load and save, sort events in timeline order, verify sample links and mute states, then check and audition the exact exported audio for unintended silence. XML parsing alone does not prove that the DAW accepted every clip or produced audible output. Check a bridge's capability handshake before invoking newer commands. Do not enable upload or training-data telemetry as a side effect of a creative task; use a supported local control path when consent or capability is absent. ``` Screen Studio / raw footage → Claude / Codex → FFmpeg → Remotion → ElevenLabs / fal.ai → Descript or CapCut ``` Each layer has a specific job. Do not skip layers. Do not try to make one tool do everything. ## Layer 1: Capture (Screen Studio / Raw Footage) Collect the source material: - **Screen Studio**: polished screen recordings for app demos, coding sessions, browser workflows - **Raw camera footage**: vlog footage, interviews, event recordings - **Desktop capture via VideoDB**: session recording with real-time context (see `videodb` skill) Output: raw files ready for organization. ## Layer 2: Organization (Claude / Codex) Use Claude Code or Codex to: - **Transcribe and label**: generate transcript, identify topics and themes - **Plan structure**: decide what stays, what gets cut, what order works - **Identify dead sections**: find pauses, tangents, repeated takes - **Generate edit decision list**: timestamps for cuts, segments to keep - **Scaffold FFmpeg and Remotion code**: generate the commands and compositions ``` Example prompt: "Here's the transcript of a 4-hour recording. Identify the 8 strongest segments for a 24-minute vlog. Give me FFmpeg cut commands for each segment." ``` This layer is about structure, not final creative taste. ## Layer 3: Deterministic Cuts (FFmpeg) FFmpeg handles the boring but critical work: splitting, trimming, concatenating, and preprocessing. ### Extract segment by timestamp ```bash ffmpeg -i raw.mp4 -ss 00:12:30 -to 00:15:45 -c copy segment_01.mp4 ``` ### Batch cut from edit decision list ```bash #!/bin/bash # cuts.txt: start,end,label while IFS=, read -r start end label; do ffmpeg -i raw.mp4 -ss "$start" -to "$end" -c copy "segments/${label}.mp4" done < cuts.txt ``` ### Concatenate segments ```bash # Create file list for f in segments/*.mp4; do echo "file '$f'"; done > concat.txt ffmpeg -f concat -safe 0 -i concat.txt -c copy assembled.mp4 ``` ### Create proxy for faster editing ```bash ffmpeg -i raw.mp4 -vf "scale=960:-2" -c:v libx264 -preset ultrafast -crf 28 proxy.mp4 ``` ### Extract audio for transcription ```bash ffmpeg -i raw.mp4 -vn -acodec pcm_s16le -ar 16000 audio.wav ``` ### Normalize audio levels ```bash ffmpeg -i segment.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v copy normalized.mp4 ``` ## Layer 4: Programmable Composition (Remotion) Remotion turns editing problems into composable code. Use it for things that traditional editors make painful: ### When to use Remotion - Overlays: text, images, branding, lower thirds - Data visualizations: charts, stats, animated numbers - Motion graphics: transitions, explainer animations - Composable scenes: reusable templates across videos - Product demos: annotated screenshots, UI highlights ### Basic Remotion composition ```tsx import { AbsoluteFill, Sequence, Video, useCurrentFrame } from "remotion"; export const VlogComposition: React.FC = () => { const frame = useCurrentFrame(); return ( <AbsoluteFill> {/* Main footage */} <Sequence from={0} durationInFrames={300}> <Video src="/segments/intro.mp4" /> </Sequence> {/* Title overlay */} <Sequence from={30} durationInFrames={90}> <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", }}> <h1 style={{ fontSize: 72, color: "white", textShadow: "2px 2px 8px rgba(0,0,0,0.8)", }}> The AI Editing Stack </h1> </AbsoluteFill> </Sequence> {/* Next segment */} <Sequence from={300} durationInFrames={450}> <Video src="/segments/demo.mp4" /> [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: video-editing, ai-assisted, fal.ai, video, editing, workflows।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `video-editing`
- `ai-assisted`
- `fal.ai`
- `video`
- `editing`
- `workflows`
- `cutting`
- `structuring`
- `augmenting`
- `real`
- `footage`
- `covers`
- `full`
- `pipeline`

### Invocation

```bash
nexus ask "<task>" --role video-editing
nexus prompt --role video-editing
nexus team role video-editing
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `video-editing` | a common source of silent regressions when changed | documented decision record |
| `ai-assisted` | directly affects reliability and user-visible behaviour | documented decision record |
| `fal.ai` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `video` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `editing` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `workflows` | a common source of silent regressions when changed | documented decision record |
| `cutting` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `structuring` | a common source of silent regressions when changed | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected video-editing, ai-assisted, fal.ai surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role video-editing` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as video-editing. Review the current state of video-editing and list the top three risks ordered by task success.

Act as video-editing. Produce a reversible plan to improve ai-assisted with explicit verification commands and a rollback path.

Act as video-editing. Explain to a newcomer in Bangla and English why fal.ai matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising video-editing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "video-editing"
nexus vault bundle "video-editing"
nexus routelearn record --task "..." --predicted general --actual video-editing
nexus timeline add --role video-editing --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `video-editing` | design constraint | `video-editing` |
| `ai-assisted` | review criterion | `video-editing` |
| `fal.ai` | core concept to verify | `video-editing` |
| `video` | review criterion | `video-editing` |
| `editing` | review criterion | `video-editing` |
| `workflows` | core concept to verify | `video-editing` |
| `cutting` | measurement surface | `video-editing` |
| `structuring` | operational boundary | `video-editing` |

### Search this handbook with the local vault

```bash
nexus vault search "video-editing" --prefix playbooks/roles
nexus vault bundle "video-editing video-editing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
