# motion-patterns

> Role ID: `motion-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on motion-foundations tokens and springs. Use when animating a specific UI element in React or Next.js — button, modal, toast, stagger, page transition, or scroll. # Motion Patterns Copy-paste patterns for the most common UI animation needs. Every pattern here is built on `motion-foundations` tokens and springs. Do not define new duration or easing values here — import them. ## When to Activate - Animating a button, card, modal, or toast notification - Building list entrances with stagger - Setting up page transitions in Next.js App Router - Adding entrance or exit animations to conditional content - Implementing scroll-reveal, scroll-linked progress, or sticky story sections - Building expanding cards, accordions, or shared-element transitions ## Outputs This skill produces: - Accessible, SSR-safe animation for all standard UI components - `AnimatePresence`-wrapped conditional renders with correct exit behavior - Page transition wrapper component for Next.js App Router - Scroll-reveal and scroll-linked patterns using `useScroll` + `useTransform` - Layout animation patterns (`layout`, `layoutId`) for expanding and crossfading elements ## Principles - Every pattern imports from `motion-foundations`. No raw numbers. - Every conditional render is wrapped in `AnimatePresence` with a `key`. - Exit animations are always defined alongside enter animations — never as an afterthought. - `layout` is used only for small, isolated shifts. Large subtrees get explicit transforms. ## Rules 1. **Always wrap conditional renders in `AnimatePresence` with a `key`** on the direct child. Without a key, exit animations never fire. 2. **Always define `exit` when defining `initial` + `animate`.** An animation without an exit is incomplete. 3. **Use `mode="wait"` on page transitions.** Enter must not start until exit completes. 4. **Never use `layout` on subtrees with more than ~5 children or deeply nested DOM.** Use explicit `x`/`y` transforms instead. 5. **Stagger interval must stay between `0.05s` and `0.10s`.** Below feels mechanical; above feels sluggish. 6. **Modals must always include:** focus trap, Escape-key close, scroll lock, `role="dialog"`, `aria-modal="true"`. 7. **Scroll reveals use `viewport={{ once: true }}`.** Repeating on scroll-out is distracting, not informative. 8. **All token values are imported from `motion-foundations`.** No inline numbers. ## Decision Guidance ### Choosing the right pattern | Situation | Pattern | | ---------------------------------------- | ---------------------- | | Element appears / disappears | `AnimatePresence` | | List of items loading in sequence | Stagger variants | | Navigating between routes | Page transition wrapper| | Element changes size in place | `layout` prop | | Same element moves across page contexts | `layoutId` | | Element enters when scrolled into view | `whileInView` | | Value tied to scroll position | `useScroll` + `useTransform` | ### When to use `mode="wait"` vs `mode="sync"` | Mode | Use when | | ------- | --------------------------------------- | | `wait` | Page transitions, content swaps (one at a time) | | `sync` | Stacked notifications, list items (overlap is fine) | | `popLayout` | Items removed from a reflow list | ## Core Concepts ### AnimatePresence contract Three things must always be true: 1. `AnimatePresence` wraps the conditional 2. The direct child has a `key` 3. The child has an `exit` prop Miss any one of these and the exit animation silently fails. ### layout vs layoutId - `layout` — animates the element's own size/position change in place - `layoutId` — links two separate elements, crossfading between them across renders Use `layout="position"` on text inside an expanding container to prevent text reflow from animating. ## Code Examples ### Button feedback ```tsx "use client" import { motion } from "motion/react" import { springs, motionTokens } from "@/lib/motion-tokens" <motion.button whileHover={{ scale: motionTokens.scale.pop }} whileTap={{ scale: motionTokens.scale.press }} transition={springs.snappy} /> ``` ### Stagger list ```tsx "use client" import { motion } from "motion/react" import { motionTokens, springs } from "@/lib/motion-tokens" const container = { hidden: {}, visible: { transition: { staggerChildren: 0.08, // within the 0.05–0.10 rule delayChildren: 0.1, }, }, } const item = { hidden: { opacity: 0, y: motionTokens.distance.md }, visible: { opacity: 1, y: 0, transition: springs.gentle }, } <motion.ul variants={container} initial="hidden" animate="visible"> {items.map((i) => ( <motion.li key={i.id} variants={item} /> ))} </motion.ul> ``` ### Modal ```tsx "use client" import { motion, AnimatePresence } from "motion/react" import { motionTokens, springs } from "@/lib/motion-tokens" // Wrap at the call site: // <AnimatePresence>{isOpen && <Modal key="modal" />}</AnimatePresence> export function Modal({ onClose }: { onClose: () => void }) { return ( <> {/* Overlay */} <motion.div className="fixed inset-0 bg-black/50" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={onClose} /> {/* Panel — accessibility requirements: focus trap, Escape close, scroll lock, role="dialog", aria-modal="true" */} <motion.div role="dialog" aria-modal="true" className="fixed inset-x-4 top-1/2 -translate-y-1/2 rounded-xl bg-white p-6" initial={{ opacity: 0, scale: motionTokens.scale.press, y: motionTokens.distance.sm, }} animate={{ opacity: 1, scale: 1, y: 0 }} exit={{ opacity: 0, [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: motion-patterns, production-ready, next.js, motion-foundations, animation, patterns।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `motion-patterns`
- `production-ready`
- `next.js`
- `motion-foundations`
- `animation`
- `patterns`
- `react`
- `button`
- `modal`
- `toast`
- `stagger`
- `page`
- `transitions`
- `exit`

### Invocation

```bash
nexus ask "<task>" --role motion-patterns
nexus prompt --role motion-patterns
nexus team role motion-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `motion-patterns` | a common source of silent regressions when changed | documented decision record |
| `production-ready` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `next.js` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `motion-foundations` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `animation` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `patterns` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `react` | shapes design decisions in skills | test report and reviewer sign-off |
| `button` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected motion-patterns, production-ready, next.js surface and its owners.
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
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role motion-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as motion-patterns. Review the current state of motion-patterns and list the top three risks ordered by task success.

Act as motion-patterns. Produce a reversible plan to improve production-ready with explicit verification commands and a rollback path.

Act as motion-patterns. Explain to a newcomer in Bangla and English why next.js matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising motion-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "motion-patterns"
nexus vault bundle "motion-patterns"
nexus routelearn record --task "..." --predicted general --actual motion-patterns
nexus timeline add --role motion-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `motion-patterns` | design constraint | `motion-patterns` |
| `production-ready` | operational boundary | `motion-patterns` |
| `next.js` | operational boundary | `motion-patterns` |
| `motion-foundations` | review criterion | `motion-patterns` |
| `animation` | operational boundary | `motion-patterns` |
| `patterns` | review criterion | `motion-patterns` |
| `react` | core concept to verify | `motion-patterns` |
| `button` | core concept to verify | `motion-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "motion-patterns" --prefix playbooks/roles
nexus vault bundle "motion-patterns motion-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
