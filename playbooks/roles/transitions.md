# transitions

> Role ID: `transitions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Fullscreen scene transitions for Remotion. ## Fullscreen transitions Using `<TransitionSeries>` to animate between multiple scenes or clips. This will absolutely position the children. ## Prerequisites First, the @remotion/transitions package needs to be installed. If it is not, use the following command: ```bash npx remotion add @remotion/transitions # If project uses npm bunx remotion add @remotion/transitions # If project uses bun yarn remotion add @remotion/transitions # If project uses yarn pnpm exec remotion add @remotion/transitions # If project uses pnpm ``` ## Example usage ```tsx import {TransitionSeries, linearTiming} from '@remotion/transitions'; import {fade} from '@remotion/transitions/fade'; <TransitionSeries> <TransitionSeries.Sequence durationInFrames={60}> <SceneA /> </TransitionSeries.Sequence> <TransitionSeries.Transition presentation={fade()} timing={linearTiming({durationInFrames: 15})} /> <TransitionSeries.Sequence durationInFrames={60}> <SceneB /> </TransitionSeries.Sequence> </TransitionSeries>; ``` ## Available Transition Types Import transitions from their respective modules: ```tsx import {fade} from '@remotion/transitions/fade'; import {slide} from '@remotion/transitions/slide'; import {wipe} from '@remotion/transitions/wipe'; import {flip} from '@remotion/transitions/flip'; import {clockWipe} from '@remotion/transitions/clock-wipe'; ``` ## Slide Transition with Direction Specify slide direction for enter/exit animations. ```tsx import {slide} from '@remotion/transitions/slide'; <TransitionSeries.Transition presentation={slide({direction: 'from-left'})} timing={linearTiming({durationInFrames: 20})} />; ``` Directions: `"from-left"`, `"from-right"`, `"from-top"`, `"from-bottom"` ## Timing Options ```tsx import {linearTiming, springTiming} from '@remotion/transitions'; // Linear timing - constant speed linearTiming({durationInFrames: 20}); // Spring timing - organic motion springTiming({config: {damping: 200}, durationInFrames: 25}); ``` ## Duration calculation Transitions overlap adjacent scenes, so the total composition length is **shorter** than the sum of all sequence durations. For example, with two 60-frame sequences and a 15-frame transition: - Without transitions: `60 + 60 = 120` frames - With transition: `60 + 60 - 15 = 105` frames The transition duration is subtracted because both scenes play simultaneously during the transition. ### Getting the duration of a transition Use the `getDurationInFrames()` method on the timing object: ```tsx import {linearTiming, springTiming} from '@remotion/transitions'; const linearDuration = linearTiming({durationInFrames: 20}).getDurationInFrames({fps: 30}); // Returns 20 const springDuration = springTiming({config: {damping: 200}}).getDurationInFrames({fps: 30}); // Returns calculated duration based on spring physics ``` For `springTiming` without an explicit `durationInFrames`, the duration depends on `fps` because it calculates when the spring animation settles. ### Calculating total composition duration ```tsx import {linearTiming} from '@remotion/transitions'; const scene1Duration = 60; const scene2Duration = 60; const scene3Duration = 60; const timing1 = linearTiming({durationInFrames: 15}); const timing2 = linearTiming({durationInFrames: 20}); const transition1Duration = timing1.getDurationInFrames({fps: 30}); const transition2Duration = timing2.getDurationInFrames({fps: 30}); const totalDuration = scene1Duration + scene2Duration + scene3Duration - transition1Duration - transition2Duration; // 60 + 60 + 60 - 15 - 20 = 145 frames ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: transitions, fullscreen, scene, remotion, transitions fullscreen, fullscreen scene।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team, video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `transitions`
- `fullscreen`
- `scene`
- `remotion`
- `transitions fullscreen`
- `fullscreen scene`
- `scene transitions`

### Invocation

```bash
nexus ask "<task>" --role transitions
nexus prompt --role transitions
nexus team role transitions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `transitions` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `fullscreen` | must be verified before promotion to production | configuration diff and validation output |
| `scene` | must be verified before promotion to production | documented decision record |
| `remotion` | must be verified before promotion to production | audit log or reproducible transcript |
| `transitions fullscreen` | shapes design decisions in skills | documented decision record |
| `fullscreen scene` | shapes design decisions in skills | audit log or reproducible transcript |
| `scene transitions` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected transitions, fullscreen, scene surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | verified both in CI and on a realistic sample |
| G3 | clarity | measured on a reproducible workload |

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
Primary teams: design-creative-team, video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role transitions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as transitions. Review the current state of transitions and list the top three risks ordered by task success.

Act as transitions. Produce a reversible plan to improve fullscreen with explicit verification commands and a rollback path.

Act as transitions. Explain to a newcomer in Bangla and English why scene matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising transitions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "transitions"
nexus vault bundle "transitions"
nexus routelearn record --task "..." --predicted general --actual transitions
nexus timeline add --role transitions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `transitions` | review criterion | `transitions` |
| `fullscreen` | design constraint | `transitions` |
| `scene` | operational boundary | `transitions` |
| `remotion` | review criterion | `transitions` |
| `transitions fullscreen` | review criterion | `transitions` |
| `fullscreen scene` | core concept to verify | `transitions` |
| `scene transitions` | design constraint | `transitions` |

### Search this handbook with the local vault

```bash
nexus vault search "transitions" --prefix playbooks/roles
nexus vault bundle "transitions transitions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
