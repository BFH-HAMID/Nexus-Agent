# images

> Role ID: `images` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Embedding images in Remotion using the <Img> component # Using images in Remotion ## The `<Img>` component Always use the `<Img>` component from `remotion` to display images: ```tsx import { Img, staticFile } from "remotion"; export const MyComposition = () => { return <Img src={staticFile("photo.png")} />; }; ``` ## Important restrictions **You MUST use the `<Img>` component from `remotion`.** Do not use: - Native HTML `<img>` elements - Next.js `<Image>` component - CSS `background-image` The `<Img>` component ensures images are fully loaded before rendering, preventing flickering and blank frames during video export. ## Local images with staticFile() Place images in the `public/` folder and use `staticFile()` to reference them: ``` my-video/ ├─ public/ │ ├─ logo.png │ ├─ avatar.jpg │ └─ icon.svg ├─ src/ ├─ package.json ``` ```tsx import { Img, staticFile } from "remotion"; <Img src={staticFile("logo.png")} /> ``` ## Remote images Remote URLs can be used directly without `staticFile()`: ```tsx <Img src="https://example.com/image.png" /> ``` Ensure remote images have CORS enabled. For animated GIFs, use the `<Gif>` component from `@remotion/gif` instead. ## Sizing and positioning Use the `style` prop to control size and position: ```tsx <Img src={staticFile("photo.png")} style={{ width: 500, height: 300, position: "absolute", top: 100, left: 50, objectFit: "cover", }} /> ``` ## Dynamic image paths Use template literals for dynamic file references: ```tsx import { Img, staticFile, useCurrentFrame } from "remotion"; const frame = useCurrentFrame(); // Image sequence <Img src={staticFile(`frames/frame${frame}.png`)} /> // Selecting based on props <Img src={staticFile(`avatars/${props.userId}.png`)} /> // Conditional images <Img src={staticFile(`icons/${isActive ? "active" : "inactive"}.svg`)} /> ``` This pattern is useful for: - Image sequences (frame-by-frame animations) - User-specific avatars or profile images - Theme-based icons - State-dependent graphics ## Getting image dimensions Use `getImageDimensions()` to get the dimensions of an image: ```tsx import { getImageDimensions, staticFile } from "remotion"; const { width, height } = await getImageDimensions(staticFile("photo.png")); ``` This is useful for calculating aspect ratios or sizing compositions: ```tsx import { getImageDimensions, staticFile, CalculateMetadataFunction } from "remotion"; const calculateMetadata: CalculateMetadataFunction = async () => { const { width, height } = await getImageDimensions(staticFile("photo.png")); return { width, height, }; }; ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: images, embedding, remotion, img, component, images embedding।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `images`
- `embedding`
- `remotion`
- `img`
- `component`
- `images embedding`
- `embedding images`
- `images remotion`
- `remotion img`
- `img component`

### Invocation

```bash
nexus ask "<task>" --role images
nexus prompt --role images
nexus team role images
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `images` | must be verified before promotion to production | configuration diff and validation output |
| `embedding` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `remotion` | shapes design decisions in skills | audit log or reproducible transcript |
| `img` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `component` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `images embedding` | a common source of silent regressions when changed | documented decision record |
| `embedding images` | shapes design decisions in skills | configuration diff and validation output |
| `images remotion` | provides a measurable signal for acceptance criteria | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected images, embedding, remotion surface and its owners.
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
| G2 | safety | no regression versus the established baseline |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role images` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as images. Review the current state of images and list the top three risks ordered by task success.

Act as images. Produce a reversible plan to improve embedding with explicit verification commands and a rollback path.

Act as images. Explain to a newcomer in Bangla and English why remotion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising images without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "images"
nexus vault bundle "images"
nexus routelearn record --task "..." --predicted general --actual images
nexus timeline add --role images --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `images` | operational boundary | `images` |
| `embedding` | operational boundary | `images` |
| `remotion` | design constraint | `images` |
| `img` | design constraint | `images` |
| `component` | operational boundary | `images` |
| `images embedding` | operational boundary | `images` |
| `embedding images` | operational boundary | `images` |
| `images remotion` | measurement surface | `images` |

### Search this handbook with the local vault

```bash
nexus vault search "images" --prefix playbooks/roles
nexus vault bundle "images images"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
