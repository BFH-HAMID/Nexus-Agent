# display-captions

> Role ID: `display-captions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Displaying captions in Remotion with TikTok-style pages and word highlighting # Displaying captions in Remotion This guide explains how to display captions in Remotion, assuming you already have captions in the `Caption` format. ## Prerequisites First, the @remotion/captions package needs to be installed. If it is not installed, use the following command: ```bash npx remotion add @remotion/captions # If project uses npm bunx remotion add @remotion/captions # If project uses bun yarn remotion add @remotion/captions # If project uses yarn pnpm exec remotion add @remotion/captions # If project uses pnpm ``` ## Creating pages Use `createTikTokStyleCaptions()` to group captions into pages. The `combineTokensWithinMilliseconds` option controls how many words appear at once: ```tsx import {useMemo} from 'react'; import {createTikTokStyleCaptions} from '@remotion/captions'; import type {Caption} from '@remotion/captions'; // How often captions should switch (in milliseconds) // Higher values = more words per page // Lower values = fewer words (more word-by-word) const SWITCH_CAPTIONS_EVERY_MS = 1200; const {pages} = useMemo(() => { return createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: SWITCH_CAPTIONS_EVERY_MS, }); }, [captions]); ``` ## Rendering with Sequences Map over the pages and render each one in a `<Sequence>`. Calculate the start frame and duration from the page timing: ```tsx import {Sequence, useVideoConfig, AbsoluteFill} from 'remotion'; import type {TikTokPage} from '@remotion/captions'; const CaptionedContent: React.FC = () => { const {fps} = useVideoConfig(); return ( <AbsoluteFill> {pages.map((page, index) => { const nextPage = pages[index + 1] ?? null; const startFrame = (page.startMs / 1000) * fps; const endFrame = Math.min( nextPage ? (nextPage.startMs / 1000) * fps : Infinity, startFrame + (SWITCH_CAPTIONS_EVERY_MS / 1000) * fps, ); const durationInFrames = endFrame - startFrame; if (durationInFrames <= 0) { return null; } return ( <Sequence key={index} from={startFrame} durationInFrames={durationInFrames} > <CaptionPage page={page} /> </Sequence> ); })} </AbsoluteFill> ); }; ``` ## Word highlighting A caption page contains `tokens` which you can use to highlight the currently spoken word: ```tsx import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion'; import type {TikTokPage} from '@remotion/captions'; const HIGHLIGHT_COLOR = '#39E508'; const CaptionPage: React.FC<{page: TikTokPage}> = ({page}) => { const frame = useCurrentFrame(); const {fps} = useVideoConfig(); // Current time relative to the start of the sequence const currentTimeMs = (frame / fps) * 1000; // Convert to absolute time by adding the page start const absoluteTimeMs = page.startMs + currentTimeMs; return ( <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}> <div style={{fontSize: 80, fontWeight: 'bold', whiteSpace: 'pre'}}> {page.tokens.map((token) => { const isActive = token.fromMs <= absoluteTimeMs && token.toMs > absoluteTimeMs; return ( <span key={token.fromMs} style={{color: isActive ? HIGHLIGHT_COLOR : 'white'}} > {token.text} </span> ); })} </div> </AbsoluteFill> ); }; ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: display-captions, tiktok-style, displaying, captions, remotion, pages।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `display-captions`
- `tiktok-style`
- `displaying`
- `captions`
- `remotion`
- `pages`
- `word`
- `highlighting`
- `displaying captions`
- `captions remotion`
- `remotion pages`
- `pages word`
- `word highlighting`

### Invocation

```bash
nexus ask "<task>" --role display-captions
nexus prompt --role display-captions
nexus team role display-captions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `display-captions` | provides a measurable signal for acceptance criteria | documented decision record |
| `tiktok-style` | must be verified before promotion to production | test report and reviewer sign-off |
| `displaying` | must be verified before promotion to production | documented decision record |
| `captions` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `remotion` | must be verified before promotion to production | audit log or reproducible transcript |
| `pages` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `word` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `highlighting` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected display-captions, tiktok-style, displaying surface and its owners.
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

Escalate when an irreversible action is requested without approval.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role display-captions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as display-captions. Review the current state of display-captions and list the top three risks ordered by task success.

Act as display-captions. Produce a reversible plan to improve tiktok-style with explicit verification commands and a rollback path.

Act as display-captions. Explain to a newcomer in Bangla and English why displaying matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising display-captions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "display-captions"
nexus vault bundle "display-captions"
nexus routelearn record --task "..." --predicted general --actual display-captions
nexus timeline add --role display-captions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `display-captions` | review criterion | `display-captions` |
| `tiktok-style` | measurement surface | `display-captions` |
| `displaying` | design constraint | `display-captions` |
| `captions` | core concept to verify | `display-captions` |
| `remotion` | measurement surface | `display-captions` |
| `pages` | design constraint | `display-captions` |
| `word` | measurement surface | `display-captions` |
| `highlighting` | operational boundary | `display-captions` |

### Search this handbook with the local vault

```bash
nexus vault search "display-captions" --prefix playbooks/roles
nexus vault bundle "display-captions display-captions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
