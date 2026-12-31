# gif

> Role ID: `gifs` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Displaying GIFs, APNG, AVIF and WebP in Remotion # Using Animated images in Remotion ## Basic usage Use `<AnimatedImage>` to display a GIF, APNG, AVIF or WebP image synchronized with Remotion's timeline: ```tsx import {AnimatedImage, staticFile} from 'remotion'; export const MyComposition = () => { return <AnimatedImage src={staticFile('animation.gif')} width={500} height={500} />; }; ``` Remote URLs are also supported (must have CORS enabled): ```tsx <AnimatedImage src="https://example.com/animation.gif" width={500} height={500} /> ``` ## Sizing and fit Control how the image fills its container with the `fit` prop: ```tsx // Stretch to fill (default) <AnimatedImage src={staticFile("animation.gif")} width={500} height={300} fit="fill" /> // Maintain aspect ratio, fit inside container <AnimatedImage src={staticFile("animation.gif")} width={500} height={300} fit="contain" /> // Fill container, crop if needed <AnimatedImage src={staticFile("animation.gif")} width={500} height={300} fit="cover" /> ``` ## Playback speed Use `playbackRate` to control the animation speed: ```tsx <AnimatedImage src={staticFile("animation.gif")} width={500} height={500} playbackRate={2} /> {/* 2x speed */} <AnimatedImage src={staticFile("animation.gif")} width={500} height={500} playbackRate={0.5} /> {/* Half speed */} ``` ## Looping behavior Control what happens when the animation finishes: ```tsx // Loop indefinitely (default) <AnimatedImage src={staticFile("animation.gif")} width={500} height={500} loopBehavior="loop" /> // Play once, show final frame <AnimatedImage src={staticFile("animation.gif")} width={500} height={500} loopBehavior="pause-after-finish" /> // Play once, then clear canvas <AnimatedImage src={staticFile("animation.gif")} width={500} height={500} loopBehavior="clear-after-finish" /> ``` ## Styling Use the `style` prop for additional CSS (use `width` and `height` props for sizing): ```tsx <AnimatedImage src={staticFile('animation.gif')} width={500} height={500} style={{ borderRadius: 20, position: 'absolute', top: 100, left: 50, }} /> ``` ## Getting GIF duration Use `getGifDurationInSeconds()` from `@remotion/gif` to get the duration of a GIF. ```bash npx remotion add @remotion/gif # If project uses npm bunx remotion add @remotion/gif # If project uses bun yarn remotion add @remotion/gif # If project uses yarn pnpm exec remotion add @remotion/gif # If project uses pnpm ``` ```tsx import {getGifDurationInSeconds} from '@remotion/gif'; import {staticFile} from 'remotion'; const duration = await getGifDurationInSeconds(staticFile('animation.gif')); console.log(duration); // e.g. 2.5 ``` This is useful for setting the composition duration to match the GIF: ```tsx import {getGifDurationInSeconds} from '@remotion/gif'; import {staticFile, CalculateMetadataFunction} from 'remotion'; const calculateMetadata: CalculateMetadataFunction = async () => { const duration = await getGifDurationInSeconds(staticFile('animation.gif')); return { durationInFrames: Math.ceil(duration * 30), }; }; ``` ## Alternative If `<AnimatedImage>` does not work (only supported in Chrome and Firefox), you can use `<Gif>` from `@remotion/gif` instead. ```bash npx remotion add @remotion/gif # If project uses npm bunx remotion add @remotion/gif # If project uses bun yarn remotion add @remotion/gif # If project uses yarn pnpm exec remotion add @remotion/gif # If project uses pnpm ``` ```tsx import {Gif} from '@remotion/gif'; import {staticFile} from 'remotion'; export const MyComposition = () => { return <Gif src={staticFile('animation.gif')} width={500} height={500} />; }; ``` The `<Gif>` component has the same props as `<AnimatedImage>` but only supports GIF files.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: gifs, gif, displaying, apng, avif, webp।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `gifs`
- `gif`
- `displaying`
- `apng`
- `avif`
- `webp`
- `remotion`
- `gifs gif`
- `gif displaying`
- `displaying gifs`
- `gifs apng`
- `apng avif`
- `avif webp`
- `webp remotion`

Accepted aliases:

- `gif`

### Invocation

```bash
nexus ask "<task>" --role gifs
nexus prompt --role gifs
nexus team role gifs
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `gifs` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `gif` | shapes design decisions in skills | documented decision record |
| `displaying` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `apng` | a common source of silent regressions when changed | configuration diff and validation output |
| `avif` | must be verified before promotion to production | test report and reviewer sign-off |
| `webp` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `remotion` | must be verified before promotion to production | audit log or reproducible transcript |
| `gifs gif` | directly affects reliability and user-visible behaviour | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected gifs, gif, displaying surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when an assumption fails verification twice.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role gifs` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as gifs. Review the current state of gifs and list the top three risks ordered by task success.

Act as gifs. Produce a reversible plan to improve gif with explicit verification commands and a rollback path.

Act as gifs. Explain to a newcomer in Bangla and English why displaying matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising gifs without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "gifs"
nexus vault bundle "gif"
nexus routelearn record --task "..." --predicted general --actual gifs
nexus timeline add --role gifs --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `gifs` | core concept to verify | `gifs` |
| `gif` | measurement surface | `gifs` |
| `displaying` | review criterion | `gifs` |
| `apng` | design constraint | `gifs` |
| `avif` | design constraint | `gifs` |
| `webp` | operational boundary | `gifs` |
| `remotion` | review criterion | `gifs` |
| `gifs gif` | operational boundary | `gifs` |

### Search this handbook with the local vault

```bash
nexus vault search "gif" --prefix playbooks/roles
nexus vault bundle "gifs gifs"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
