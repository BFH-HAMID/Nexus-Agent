# motion-foundations

> Role ID: `motion-foundations` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. Foundation layer — all other motion skills depend on this. Use when setting up motion tokens, spring presets, reduced-motion handling, or SSR-safe animation in React or Next.js. # Motion Foundations The base layer of the motion system. Defines every value, constraint, and rule that downstream skills (`motion-patterns`, `motion-advanced`) inherit. Load this skill before any animation work begins. ## When to Activate - Starting any animated component from scratch - Setting up tokens, spring presets, or easing values - Implementing `prefers-reduced-motion` support - Debugging hydration mismatches from animation initial states - Evaluating whether an animation should exist at all ## Outputs This skill produces: - A shared `motionTokens` object (duration, easing, distance, scale) - A shared `springs` preset map (5 named configs) - A `shouldAnimate()` gate used by all components - Accessibility-compliant animation defaults via `useReducedMotion` - SSR-safe initial states with zero hydration warnings ## Principles Motion must do at least one of the following or it must be removed: - Guide attention - Communicate state - Preserve spatial continuity Responsiveness always outranks smoothness. A 60 fps animation that causes input delay is worse than no animation. ## Rules These are non-negotiable. They apply to every component in the system. 1. **Use `motion/react` only.** Never import from `framer-motion`. Never mix the two in the same tree. 2. **`initial` must match server output.** If the server renders `opacity: 1`, the `initial` prop must also be `opacity: 1`. No exceptions. 3. **Reduced motion overrides everything.** When `useReducedMotion()` returns `true` or `prefersReduced` is `true`, all transforms are disabled. Opacity-only fades at ≤ 0.2s are the only permitted fallback. 4. **Never animate layout properties.** `width`, `height`, `top`, `left`, `margin`, `padding` are banned from `animate`. Use `transform` and `opacity` only. 5. **All token values come from `motionTokens`.** Hardcoded durations and easings in component files are forbidden. 6. **All spring configs come from the `springs` map.** Inline `stiffness`/`damping` values are forbidden. 7. **`"use client"` is required** on every file that imports from `motion/react`. 8. **Never read `window` or `navigator` at module level.** Always guard with `typeof window !== "undefined"`. ## Decision Guidance ### Choosing a duration | Token | Use when | | --------- | -------------------------------------------- | | `instant` | Tooltip show/hide, focus ring, badge update | | `fast` | Button feedback, icon swap, chip toggle | | `normal` | Modal open, card expand, page element enter | | `slow` | Hero entrance, full-page transition | | `crawl` | Deliberate storytelling; use sparingly | ### Choosing a spring | Preset | Use when | | --------- | ------------------------------------------ | | `snappy` | Default UI — buttons, chips, nav items | | `gentle` | Cards, modals, panels landing softly | | `bouncy` | Playful moments — empty states, onboarding | | `instant` | Tooltips, popovers, dropdowns | | `release` | Drag release — natural physics feel | ### When to disable animation entirely Disable (make `shouldAnimate()` return `false`) when: - `prefersReduced` is `true` - `isLowEnd` is `true` and the animation is non-essential - The element is off-screen and will never enter the viewport - The animation is purely decorative with no UX purpose ## Core Concepts ### Token system ```ts // lib/motion-tokens.ts export const motionTokens = { duration: { instant: 0.08, fast: 0.18, normal: 0.35, slow: 0.6, crawl: 1.0, }, easing: { smooth: [0.22, 1, 0.36, 1], sharp: [0.4, 0, 0.2, 1], bounce: [0.34, 1.56, 0.64, 1], linear: [0, 0, 1, 1], }, distance: { xs: 4, sm: 8, md: 16, lg: 24, xl: 48, }, scale: { subtle: 0.98, press: 0.95, pop: 1.04, }, } export const springs = { snappy: { type: "spring", stiffness: 300, damping: 30 }, gentle: { type: "spring", stiffness: 120, damping: 14 }, bouncy: { type: "spring", stiffness: 400, damping: 10 }, instant: { type: "spring", stiffness: 600, damping: 35 }, release: { type: "spring", stiffness: 200, damping: 20, restDelta: 0.001 }, } ``` ### Runtime flags ```ts // lib/motion-config.ts export const motionConfig = { isLowEnd() { return ( typeof navigator !== "undefined" && navigator.hardwareConcurrency <= 4 ) }, prefersReduced() { return ( typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches ) }, shouldAnimate({ essential = false } = {}) { if (this.prefersReduced()) return false if (!essential && this.isLowEnd()) return false return true }, duration() { return this.isLowEnd() || this.prefersReduced() ? motionTokens.duration.instant : motionTokens.duration.normal }, } ``` ### Accessibility **Priority order (highest to lowest):** 1. `prefers-reduced-motion: reduce` — disables all transforms, limits opacity transitions to ≤ 0.2s 2. Low-end device detection — reduces duration, removes non-essential animations 3. Design preference — everything else Motion must degrade gracefully. It must never disappear abruptly in a way that causes layout shift or confuses orientation. ```tsx // hooks/use-reduced-motion.tsx "use client" import { useReducedMotion } from "motion/react" export function useSafeMotion(fullY: number = 16) { const reduce = useReducedMotion() return { initial: { opacity: 0, y: reduce ? 0 : fullY }, animate: { opacity: 1, y: 0 }, exit: { opacity: 0, y: reduce ? 0 : -fullY }, } } ``` ```css /* globals.css */ @media (prefers-reduced-motion: reduce) { [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: motion-foundations, next.js, reduced-motion, ssr-safe, motion, tokens।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `motion-foundations`
- `next.js`
- `reduced-motion`
- `ssr-safe`
- `motion`
- `tokens`
- `spring`
- `presets`
- `performance`
- `rules`
- `device`
- `adaptation`
- `accessibility`
- `enforcement`

### Invocation

```bash
nexus ask "<task>" --role motion-foundations
nexus prompt --role motion-foundations
nexus team role motion-foundations
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `motion-foundations` | must be verified before promotion to production | configuration diff and validation output |
| `next.js` | shapes design decisions in skills | audit log or reproducible transcript |
| `reduced-motion` | shapes design decisions in skills | configuration diff and validation output |
| `ssr-safe` | directly affects reliability and user-visible behaviour | documented decision record |
| `motion` | must be verified before promotion to production | configuration diff and validation output |
| `tokens` | shapes design decisions in skills | test report and reviewer sign-off |
| `spring` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `presets` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected motion-foundations, next.js, reduced-motion surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role motion-foundations` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as motion-foundations. Review the current state of motion-foundations and list the top three risks ordered by task success.

Act as motion-foundations. Produce a reversible plan to improve next.js with explicit verification commands and a rollback path.

Act as motion-foundations. Explain to a newcomer in Bangla and English why reduced-motion matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising motion-foundations without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "motion-foundations"
nexus vault bundle "motion-foundations"
nexus routelearn record --task "..." --predicted general --actual motion-foundations
nexus timeline add --role motion-foundations --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `motion-foundations` | design constraint | `motion-foundations` |
| `next.js` | measurement surface | `motion-foundations` |
| `reduced-motion` | design constraint | `motion-foundations` |
| `ssr-safe` | operational boundary | `motion-foundations` |
| `motion` | design constraint | `motion-foundations` |
| `tokens` | core concept to verify | `motion-foundations` |
| `spring` | measurement surface | `motion-foundations` |
| `presets` | core concept to verify | `motion-foundations` |

### Search this handbook with the local vault

```bash
nexus vault search "motion-foundations" --prefix playbooks/roles
nexus vault bundle "motion-foundations motion-foundations"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
