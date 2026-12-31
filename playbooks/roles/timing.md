# timing

> Role ID: `timing` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Interpolation curves in Remotion - linear, easing, spring animations A simple linear interpolation is done using the `interpolate` function. ```ts title="Going from 0 to 1 over 100 frames" import {interpolate} from 'remotion'; const opacity = interpolate(frame, [0, 100], [0, 1]); ``` By default, the values are not clamped, so the value can go outside the range [0, 1]. Here is how they can be clamped: ```ts title="Going from 0 to 1 over 100 frames with extrapolation" const opacity = interpolate(frame, [0, 100], [0, 1], { extrapolateRight: 'clamp', extrapolateLeft: 'clamp', }); ``` ## Spring animations Spring animations have a more natural motion. They go from 0 to 1 over time. ```ts title="Spring animation from 0 to 1 over 100 frames" import {spring, useCurrentFrame, useVideoConfig} from 'remotion'; const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const scale = spring({ frame, fps, }); ``` ### Physical properties The default configuration is: `mass: 1, damping: 10, stiffness: 100`. This leads to the animation having a bit of bounce before it settles. The config can be overwritten like this: ```ts const scale = spring({ frame, fps, config: {damping: 200}, }); ``` The recommended configuration for a natural motion without a bounce is: `{ damping: 200 }`. Here are some common configurations: ```tsx const smooth = {damping: 200}; // Smooth, no bounce (subtle reveals) const snappy = {damping: 20, stiffness: 200}; // Snappy, minimal bounce (UI elements) const bouncy = {damping: 8}; // Bouncy entrance (playful animations) const heavy = {damping: 15, stiffness: 80, mass: 2}; // Heavy, slow, small bounce ``` ### Delay The animation starts immediately by default. Use the `delay` parameter to delay the animation by a number of frames. ```tsx const entrance = spring({ frame: frame - ENTRANCE_DELAY, fps, delay: 20, }); ``` ### Duration A `spring()` has a natural duration based on the physical properties. To stretch the animation to a specific duration, use the `durationInFrames` parameter. ```tsx const spring = spring({ frame, fps, durationInFrames: 40, }); ``` ### Combining spring() with interpolate() Map spring output (0-1) to custom ranges: ```tsx const springProgress = spring({ frame, fps, }); // Map to rotation const rotation = interpolate(springProgress, [0, 1], [0, 360]); <div style={{rotate: rotation + 'deg'}} />; ``` ### Adding springs Springs return just numbers, so math can be performed: ```tsx const frame = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const inAnimation = spring({ frame, fps, }); const outAnimation = spring({ frame, fps, durationInFrames: 1 * fps, delay: durationInFrames - 1 * fps, }); const scale = inAnimation - outAnimation; ``` ## Easing Easing can be added to the `interpolate` function: ```ts import {interpolate, Easing} from 'remotion'; const value1 = interpolate(frame, [0, 100], [0, 1], { easing: Easing.inOut(Easing.quad), extrapolateLeft: 'clamp', extrapolateRight: 'clamp', }); ``` The default easing is `Easing.linear`. There are various other convexities: - `Easing.in` for starting slow and accelerating - `Easing.out` for starting fast and slowing down - `Easing.inOut` and curves (sorted from most linear to most curved): - `Easing.quad` - `Easing.sin` - `Easing.exp` - `Easing.circle` Convexities and curves need be combined for an easing function: ```ts const value1 = interpolate(frame, [0, 100], [0, 1], { easing: Easing.inOut(Easing.quad), extrapolateLeft: 'clamp', extrapolateRight: 'clamp', }); ``` Cubic bezier curves are also supported: ```ts const value1 = interpolate(frame, [0, 100], [0, 1], { easing: Easing.bezier(0.8, 0.22, 0.96, 0.65), extrapolateLeft: 'clamp', extrapolateRight: 'clamp', }); ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: timing, interpolation, curves, remotion, linear, easing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `timing`
- `interpolation`
- `curves`
- `remotion`
- `linear`
- `easing`
- `spring`
- `animations`
- `timing interpolation`
- `interpolation curves`
- `curves remotion`
- `remotion linear`
- `linear easing`
- `easing spring`

### Invocation

```bash
nexus ask "<task>" --role timing
nexus prompt --role timing
nexus team role timing
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `timing` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `interpolation` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `curves` | must be verified before promotion to production | audit log or reproducible transcript |
| `remotion` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `linear` | directly affects reliability and user-visible behaviour | documented decision record |
| `easing` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `spring` | provides a measurable signal for acceptance criteria | documented decision record |
| `animations` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected timing, interpolation, curves surface and its owners.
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role timing` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as timing. Review the current state of timing and list the top three risks ordered by task success.

Act as timing. Produce a reversible plan to improve interpolation with explicit verification commands and a rollback path.

Act as timing. Explain to a newcomer in Bangla and English why curves matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising timing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "timing"
nexus vault bundle "timing"
nexus routelearn record --task "..." --predicted general --actual timing
nexus timeline add --role timing --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `timing` | measurement surface | `timing` |
| `interpolation` | core concept to verify | `timing` |
| `curves` | core concept to verify | `timing` |
| `remotion` | operational boundary | `timing` |
| `linear` | core concept to verify | `timing` |
| `easing` | review criterion | `timing` |
| `spring` | core concept to verify | `timing` |
| `animations` | core concept to verify | `timing` |

### Search this handbook with the local vault

```bash
nexus vault search "timing" --prefix playbooks/roles
nexus vault bundle "timing timing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
