# compositions

> Role ID: `compositions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Defining compositions, stills, folders, default props and dynamic metadata A `<Composition>` defines the component, width, height, fps and duration of a renderable video. It normally is placed in the `src/Root.tsx` file. ```tsx import { Composition } from "remotion"; import { MyComposition } from "./MyComposition"; export const RemotionRoot = () => { return ( <Composition id="MyComposition" component={MyComposition} durationInFrames={100} fps={30} width={1080} height={1080} /> ); }; ``` ## Default Props Pass `defaultProps` to provide initial values for your component. Values must be JSON-serializable (`Date`, `Map`, `Set`, and `staticFile()` are supported). ```tsx import { Composition } from "remotion"; import { MyComposition, MyCompositionProps } from "./MyComposition"; export const RemotionRoot = () => { return ( <Composition id="MyComposition" component={MyComposition} durationInFrames={100} fps={30} width={1080} height={1080} defaultProps={{ title: "Hello World", color: "#ff0000", } satisfies MyCompositionProps} /> ); }; ``` Use `type` declarations for props rather than `interface` to ensure `defaultProps` type safety. ## Folders Use `<Folder>` to organize compositions in the sidebar. Folder names can only contain letters, numbers, and hyphens. ```tsx import { Composition, Folder } from "remotion"; export const RemotionRoot = () => { return ( <> <Folder name="Marketing"> <Composition id="Promo" /* ... */ /> <Composition id="Ad" /* ... */ /> </Folder> <Folder name="Social"> <Folder name="Instagram"> <Composition id="Story" /* ... */ /> <Composition id="Reel" /* ... */ /> </Folder> </Folder> </> ); }; ``` ## Stills Use `<Still>` for single-frame images. It does not require `durationInFrames` or `fps`. ```tsx import { Still } from "remotion"; import { Thumbnail } from "./Thumbnail"; export const RemotionRoot = () => { return ( <Still id="Thumbnail" component={Thumbnail} width={1280} height={720} /> ); }; ``` ## Calculate Metadata Use `calculateMetadata` to make dimensions, duration, or props dynamic based on data. ```tsx import { Composition, CalculateMetadataFunction } from "remotion"; import { MyComposition, MyCompositionProps } from "./MyComposition"; const calculateMetadata: CalculateMetadataFunction<MyCompositionProps> = async ({ props, abortSignal, }) => { const data = await fetch(`https://api.example.com/video/${props.videoId}`, { signal: abortSignal, }).then((res) => res.json()); return { durationInFrames: Math.ceil(data.duration * 30), props: { ...props, videoUrl: data.url, }, }; }; export const RemotionRoot = () => { return ( <Composition id="MyComposition" component={MyComposition} durationInFrames={100} // Placeholder, will be overridden fps={30} width={1080} height={1080} defaultProps={{ videoId: "abc123" }} calculateMetadata={calculateMetadata} /> ); }; ``` The function can return `props`, `durationInFrames`, `width`, `height`, `fps`, and codec-related defaults. It runs once before rendering begins.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: compositions, defining, stills, folders, default, props।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `compositions`
- `defining`
- `stills`
- `folders`
- `default`
- `props`
- `dynamic`
- `metadata`
- `compositions defining`
- `defining compositions`
- `compositions stills`
- `stills folders`
- `folders default`
- `default props`

### Invocation

```bash
nexus ask "<task>" --role compositions
nexus prompt --role compositions
nexus team role compositions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `compositions` | a common source of silent regressions when changed | documented decision record |
| `defining` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `stills` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `folders` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `default` | must be verified before promotion to production | audit log or reproducible transcript |
| `props` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `dynamic` | must be verified before promotion to production | audit log or reproducible transcript |
| `metadata` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected compositions, defining, stills surface and its owners.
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

Escalate when an irreversible action is requested without approval.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role compositions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as compositions. Review the current state of compositions and list the top three risks ordered by task success.

Act as compositions. Produce a reversible plan to improve defining with explicit verification commands and a rollback path.

Act as compositions. Explain to a newcomer in Bangla and English why stills matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising compositions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "compositions"
nexus vault bundle "compositions"
nexus routelearn record --task "..." --predicted general --actual compositions
nexus timeline add --role compositions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `compositions` | core concept to verify | `compositions` |
| `defining` | operational boundary | `compositions` |
| `stills` | measurement surface | `compositions` |
| `folders` | review criterion | `compositions` |
| `default` | core concept to verify | `compositions` |
| `props` | review criterion | `compositions` |
| `dynamic` | measurement surface | `compositions` |
| `metadata` | measurement surface | `compositions` |

### Search this handbook with the local vault

```bash
nexus vault search "compositions" --prefix playbooks/roles
nexus vault bundle "compositions compositions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
