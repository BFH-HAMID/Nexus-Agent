# motion-advanced

> Role ID: `motion-advanced` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and the full API decision tree. Requires motion-foundations. Use when building drag and drop, gestures, text or SVG animation, or imperative animation sequences in React or Next.js. # Motion Advanced Complex, interactive, and physics-based animation patterns. Requires `motion-foundations` to be set up first. Use these when `motion-patterns` is not enough. ## When to Activate - Building drag-to-dismiss sheets, swipe gestures, or reorderable lists - Animating text word-by-word, character-by-character, or as a live counter - Drawing SVG paths, morphing icons, or animating circular progress - Writing a custom animation hook (`useScrollReveal`, magnetic button, cursor follower) - Sequencing multi-step animations imperatively with `useAnimate` - Building spinners, shimmer skeletons, pulse indicators, or loading button states ## Outputs This skill produces: - Drag interactions: draggable cards, drag-to-dismiss sheets, `Reorder.Group` lists - Gesture hooks: swipe detection, long press, pinch outline - Text animation components: word reveal, character typewriter, number counter - SVG animation: path draw-on, icon morph, stroke progress ring - Custom hooks: `useScrollReveal`, `useHoverScale`, `useNavigationDirection`, `useInViewOnce` - Imperative sequences via `useAnimate` with interrupt-safe `async/await` - Loader components: spinner, shimmer, pulse dot, progress bar, button loading state ## Principles - Physics-based motion (`useSpring`, `springs.*`) always feels more natural than duration-based for direct manipulation. - `useMotionValue` + `useTransform` computes derived values without triggering re-renders. - `useAnimate` sequences are imperative and interrupt-safe — calling `animate()` mid-flight cancels the previous animation automatically. - Motion values (`useMotionValue`, `useSpring`) are SSR-safe and do not cause hydration errors. ## Rules 1. **Drag interactions must be tested on touch devices**, not just mouse. `drag` prop works on both but feel and threshold differ. 2. **Infinite animations must pause when `document.visibilityState === "hidden"`.** Background tabs must not consume GPU/CPU. 3. **Swipe threshold must be explicit.** Never infer intent from velocity alone; combine `offset` + `velocity` checks. 4. **`useAnimate` scope ref must be attached to a mounted DOM element.** Calling `animate()` before mount throws silently. 5. **Motion values must not be recreated on render.** `useMotionValue(0)` inside a component body is correct; `new MotionValue(0)` in a render is not. 6. **All token values are imported from `motion-foundations`.** No inline numbers. 7. **Custom hooks must handle cleanup.** Every `window.addEventListener` needs a matching `removeEventListener` in the `useEffect` return. 8. **SVG morphing requires equal path command counts.** Paths with different command structures snap instead of interpolating. ## Decision Guidance ### Choosing the right advanced API | Scenario | API | | ------------------------------ | -------------------------------- | | Drag with physics on release | `drag` + `dragTransition: springs.release` | | Ordered drag-to-reorder list | `Reorder.Group` + `Reorder.Item` | | Dismiss on drag offset | `drag="y"` + `onDragEnd` offset check | | Swipe left/right | `drag="x"` + `onDragEnd` offset check | | Long press | `useLongPress` hook | | Value smoothed over time | `useSpring` | | Value derived from another | `useTransform` | | Multi-step sequence | `useAnimate` with `async/await` | | One-shot imperative animation | `animate()` from `motion` | | Text entering word by word | Stagger on `inline-block` spans | | SVG drawing on | `pathLength` 0 → 1 | | SVG morph | `d` attribute tween (equal commands) | | Circular progress | `strokeDashoffset` tween | ### When to use `useSpring` vs a spring transition | | `useSpring` | `transition: springs.*` | | -------------- | ---------------------------------------- | ----------------------- | | Use for | Cursor follower, pointer-tracked values | Discrete state changes | | Updates | Continuous, on every frame | Triggered by state change | | Interrupt | Smooth — physics picks up from velocity | Restarts from current value | ## Core Concepts ### useMotionValue + useTransform Reactive computation without re-renders: ```tsx const x = useMotionValue(0) const opacity = useTransform(x, [-200, 0, 200], [0, 1, 0]) // opacity updates every frame as x changes — no setState, no re-render ``` ### useAnimate Returns `[scope, animate]`. The scope ref must be attached to a DOM element. `animate()` calls are interrupt-safe — calling mid-flight cancels the previous run. ```tsx const [scope, animate] = useAnimate() async function play() { await animate(".step-1", { opacity: 1 }, { duration: 0.3 }) await animate(".step-2", { x: 0 }, { duration: 0.4 }) animate(".step-3", { scale: 1 }, { duration: 0.25 }) // fire and forget } return <div ref={scope}>...</div> ``` ## Code Examples ### Draggable card ```tsx "use client" import { motion } from "motion/react" import { springs, motionTokens } from "@/lib/motion-tokens" <motion.div drag dragConstraints={{ left: -100, right: 100, top: -100, bottom: 100 }} dragElastic={0.1} whileDrag={{ scale: motionTokens.scale.pop, boxShadow: "0 16px 40px rgba(0,0,0,0.2)", }} dragTransition={springs.release} /> ``` ### Drag-to-dismiss sheet ```tsx "use client" import { motion, useMotionValue, useTransform } from "motion/react" export function BottomSheet({ onClose }: { onClose: () => void }) { const y = useMotionValue(0) const opacity = useTransform(y, [0, 200], [1, 0]) return ( <motion.div drag="y" dragConstraints={{ top: 0 }} style={{ y, opacity }} onDragEnd={(_, info) => { // Rule 3: combine offset + velocity [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: motion-advanced, next.js, motion-foundations, advanced, motion, patterns।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `motion-advanced`
- `next.js`
- `motion-foundations`
- `advanced`
- `motion`
- `patterns`
- `react`
- `drag`
- `drop`
- `gestures`
- `text`
- `animations`
- `svg`
- `path`

### Invocation

```bash
nexus ask "<task>" --role motion-advanced
nexus prompt --role motion-advanced
nexus team role motion-advanced
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `motion-advanced` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `next.js` | must be verified before promotion to production | test report and reviewer sign-off |
| `motion-foundations` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `advanced` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `motion` | provides a measurable signal for acceptance criteria | documented decision record |
| `patterns` | a common source of silent regressions when changed | documented decision record |
| `react` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `drag` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected motion-advanced, next.js, motion-foundations surface and its owners.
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
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role motion-advanced` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as motion-advanced. Review the current state of motion-advanced and list the top three risks ordered by task success.

Act as motion-advanced. Produce a reversible plan to improve next.js with explicit verification commands and a rollback path.

Act as motion-advanced. Explain to a newcomer in Bangla and English why motion-foundations matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising motion-advanced without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "motion-advanced"
nexus vault bundle "motion-advanced"
nexus routelearn record --task "..." --predicted general --actual motion-advanced
nexus timeline add --role motion-advanced --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `motion-advanced` | measurement surface | `motion-advanced` |
| `next.js` | measurement surface | `motion-advanced` |
| `motion-foundations` | measurement surface | `motion-advanced` |
| `advanced` | core concept to verify | `motion-advanced` |
| `motion` | core concept to verify | `motion-advanced` |
| `patterns` | review criterion | `motion-advanced` |
| `react` | operational boundary | `motion-advanced` |
| `drag` | core concept to verify | `motion-advanced` |

### Search this handbook with the local vault

```bash
nexus vault search "motion-advanced" --prefix playbooks/roles
nexus vault bundle "motion-advanced motion-advanced"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
