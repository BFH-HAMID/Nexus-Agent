# lottie

> Role ID: `lottie` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Embedding Lottie animations in Remotion. # Using Lottie Animations in Remotion ## Prerequisites First, the @remotion/lottie package needs to be installed. If it is not, use the following command: ```bash npx remotion add @remotion/lottie # If project uses npm bunx remotion add @remotion/lottie # If project uses bun yarn remotion add @remotion/lottie # If project uses yarn pnpm exec remotion add @remotion/lottie # If project uses pnpm ``` ## Displaying a Lottie file To import a Lottie animation: - Fetch the Lottie asset - Wrap the loading process in `delayRender()` and `continueRender()` - Save the animation data in a state - Render the Lottie animation using the `Lottie` component from the `@remotion/lottie` package ```tsx import {Lottie, LottieAnimationData} from '@remotion/lottie'; import {useEffect, useState} from 'react'; import {cancelRender, continueRender, delayRender} from 'remotion'; export const MyAnimation = () => { const [handle] = useState(() => delayRender('Loading Lottie animation')); const [animationData, setAnimationData] = useState<LottieAnimationData | null>(null); useEffect(() => { fetch('https://assets4.lottiefiles.com/packages/lf20_zyquagfl.json') .then((data) => data.json()) .then((json) => { setAnimationData(json); continueRender(handle); }) .catch((err) => { cancelRender(err); }); }, [handle]); if (!animationData) { return null; } return <Lottie animationData={animationData} />; }; ``` ## Styling and animating Lottie supports the `style` prop to allow styles and animations: ```tsx return <Lottie animationData={animationData} style={{width: 400, height: 400}} />; ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: lottie, embedding, animations, remotion, lottie embedding, embedding lottie।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `lottie`
- `embedding`
- `animations`
- `remotion`
- `lottie embedding`
- `embedding lottie`
- `lottie animations`

### Invocation

```bash
nexus ask "<task>" --role lottie
nexus prompt --role lottie
nexus team role lottie
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `lottie` | must be verified before promotion to production | audit log or reproducible transcript |
| `embedding` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `animations` | shapes design decisions in skills | test report and reviewer sign-off |
| `remotion` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `lottie embedding` | a common source of silent regressions when changed | documented decision record |
| `embedding lottie` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `lottie animations` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected lottie, embedding, animations surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | documented with a pass/fail artefact |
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
| Root cause crosses domain boundaries | `nexus teams role lottie` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as lottie. Review the current state of lottie and list the top three risks ordered by task success.

Act as lottie. Produce a reversible plan to improve embedding with explicit verification commands and a rollback path.

Act as lottie. Explain to a newcomer in Bangla and English why animations matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising lottie without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "lottie"
nexus vault bundle "lottie"
nexus routelearn record --task "..." --predicted general --actual lottie
nexus timeline add --role lottie --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `lottie` | operational boundary | `lottie` |
| `embedding` | core concept to verify | `lottie` |
| `animations` | review criterion | `lottie` |
| `remotion` | review criterion | `lottie` |
| `lottie embedding` | measurement surface | `lottie` |
| `embedding lottie` | design constraint | `lottie` |
| `lottie animations` | design constraint | `lottie` |

### Search this handbook with the local vault

```bash
nexus vault search "lottie" --prefix playbooks/roles
nexus vault bundle "lottie lottie"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
