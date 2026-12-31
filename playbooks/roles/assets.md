# assets

> Role ID: `assets` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Importing images, videos, audio, and fonts into Remotion # Importing assets in Remotion ## The public folder Place assets in the `public/` folder at your project root. ## Using staticFile() You MUST use `staticFile()` to reference files from the `public/` folder: ```tsx import {Img, staticFile} from 'remotion'; export const MyComposition = () => { return <Img src={staticFile('logo.png')} />; }; ``` The function returns an encoded URL that works correctly when deploying to subdirectories. ## Using with components **Images:** ```tsx import {Img, staticFile} from 'remotion'; <Img src={staticFile('photo.png')} />; ``` **Videos:** ```tsx import {Video} from '@remotion/media'; import {staticFile} from 'remotion'; <Video src={staticFile('clip.mp4')} />; ``` **Audio:** ```tsx import {Audio} from '@remotion/media'; import {staticFile} from 'remotion'; <Audio src={staticFile('music.mp3')} />; ``` **Fonts:** ```tsx import {staticFile} from 'remotion'; const fontFamily = new FontFace('MyFont', `url(${staticFile('font.woff2')})`); await fontFamily.load(); document.fonts.add(fontFamily); ``` ## Remote URLs Remote URLs can be used directly without `staticFile()`: ```tsx <Img src="https://example.com/image.png" /> <Video src="https://remotion.media/video.mp4" /> ``` ## Important notes - Remotion components (`<Img>`, `<Video>`, `<Audio>`) ensure assets are fully loaded before rendering - Special characters in filenames (`#`, `?`, `&`) are automatically encoded

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: deliberate; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: assets, importing, images, videos, audio, fonts।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `assets`
- `importing`
- `images`
- `videos`
- `audio`
- `fonts`
- `remotion`
- `assets importing`
- `importing images`
- `images videos`
- `videos audio`
- `audio fonts`
- `fonts remotion`

### Invocation

```bash
nexus ask "<task>" --role assets
nexus prompt --role assets
nexus team role assets
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `assets` | provides a measurable signal for acceptance criteria | documented decision record |
| `importing` | shapes design decisions in skills | configuration diff and validation output |
| `images` | shapes design decisions in skills | documented decision record |
| `videos` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `audio` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `fonts` | must be verified before promotion to production | audit log or reproducible transcript |
| `remotion` | must be verified before promotion to production | audit log or reproducible transcript |
| `assets importing` | must be verified before promotion to production | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected assets, importing, images surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | measured on a reproducible workload |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role assets` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as assets. Review the current state of assets and list the top three risks ordered by task success.

Act as assets. Produce a reversible plan to improve importing with explicit verification commands and a rollback path.

Act as assets. Explain to a newcomer in Bangla and English why images matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising assets without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "assets"
nexus vault bundle "assets"
nexus routelearn record --task "..." --predicted general --actual assets
nexus timeline add --role assets --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `assets` | operational boundary | `assets` |
| `importing` | design constraint | `assets` |
| `images` | operational boundary | `assets` |
| `videos` | design constraint | `assets` |
| `audio` | design constraint | `assets` |
| `fonts` | core concept to verify | `assets` |
| `remotion` | review criterion | `assets` |
| `assets importing` | operational boundary | `assets` |

### Search this handbook with the local vault

```bash
nexus vault search "assets" --prefix playbooks/roles
nexus vault bundle "assets assets"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
