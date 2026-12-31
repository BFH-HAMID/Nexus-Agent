# make-interfaces-feel-better

> Role ID: `make-interfaces-feel-better` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Apply concrete design-engineering details that make interfaces feel polished. Use when reviewing or improving UI spacing, typography, borders, shadows, motion, hit areas, icons, text wrapping, and interaction states. # Make Interfaces Feel Better Use this skill for the small design-engineering details that compound into a more polished interface. Source: salvaged from stale community PR #1659 by `linus707`. ## When to Use - The user says the UI feels off, flat, generic, cramped, jumpy, or unfinished. - You are building controls, cards, lists, dashboards, navigation, forms, or toolbars. - A component needs hover, active, focus, enter, exit, loading, or empty states. - A frontend review needs specific before/after recommendations. ## Core Principles ### Concentric Radius For nearby nested rounded surfaces: ```text outer radius = inner radius + padding ``` If padding is large, treat layers as separate surfaces instead of forcing the math. The point is optical coherence, not formula worship. ### Optical Alignment Geometric centering is not always visual centering. Icon buttons, play triangles, arrows, stars, and asymmetric icons often need a small offset. Fix the SVG when possible; otherwise adjust with a pixel-level margin or padding change. ### Shadows And Borders Use borders for separation and focus rings. Use layered shadows when a card, button, dropdown, or popover needs depth. Shadows should be transparent and subtle enough to work across backgrounds. ### Text Wrapping - Use `text-wrap: balance` on headings and short titles. - Use `text-wrap: pretty` on short-to-medium body text, captions, descriptions, and list items. - Avoid both on long prose, code, and preformatted content. - Use `font-variant-numeric: tabular-nums` for counters, timers, prices, tables, and other updating numbers. ### Font Smoothing On macOS, apply antialiased font smoothing at the root layout when the project does not already do so: ```css html { -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; } ``` ### Image Outlines Images often need a subtle inset outline so their edges do not blur into the surface. ```css img { outline: 1px solid rgba(0, 0, 0, 0.1); outline-offset: -1px; } @media (prefers-color-scheme: dark) { img { outline-color: rgba(255, 255, 255, 0.1); } } ``` Use neutral black or white alpha outlines. Do not tint image outlines with the brand palette. ### Motion Use CSS transitions for interactive state changes because they can retarget when the user changes intent mid-motion. Reserve keyframes for staged one-shot entrances or loading sequences. Good motion defaults: - Enter: combine opacity, small `translateY`, and optionally blur. - Exit: shorter and quieter than enter, usually 150ms. - Press: `scale(0.96)` for tactile buttons, with a way to disable it when the movement distracts. - Icon swaps: cross-fade with opacity, scale, and blur instead of instant visibility toggles. ### Transition Scope Never use `transition: all`. Specify the changed properties: ```css .button { transition-property: transform, background-color, box-shadow; transition-duration: 150ms; transition-timing-function: ease-out; } ``` Use `will-change` only for first-frame stutter on compositor-friendly properties such as `transform`, `opacity`, and `filter`. Never use `will-change: all`. ### Hit Areas Interactive controls should have at least a 40x40px hit area, ideally 44x44px where the layout allows it. Expand with a pseudo-element when the visible icon is smaller, but do not let expanded hit areas overlap. ## Review Output When reviewing a UI polish pass, report concrete changes in before/after rows: | Principle | Before | After | | --- | --- | --- | | Concentric radius | Same radius on parent and child | Parent radius accounts for padding | | Tabular numbers | Counter shifts as digits change | Counter uses `tabular-nums` | | Transition scope | `transition: all` | Explicit transition properties | Include file paths and properties when they are not obvious from the snippets. Omit principles that you checked but did not change. ## Checklist - Nested rounded elements are optically coherent. - Icons are visually centered. - Buttons, cards, and popovers use borders or shadows for the right reason. - Headings and short text avoid awkward wrapping. - Dynamic numbers use tabular numerals. - Images have neutral outlines where needed. - Enter and exit animations are split, subtle, and interruptible where appropriate. - Buttons have tactile active states without exaggerated motion. - `transition: all` and `will-change: all` are absent. - Small controls still have usable hit areas.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: make-interfaces-feel-better, design-engineering, apply, concrete, details, interfaces।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `make-interfaces-feel-better`
- `design-engineering`
- `apply`
- `concrete`
- `details`
- `interfaces`
- `feel`
- `polished`
- `reviewing`
- `improving`
- `spacing`
- `typography`
- `borders`
- `shadows`

### Invocation

```bash
nexus ask "<task>" --role make-interfaces-feel-better
nexus prompt --role make-interfaces-feel-better
nexus team role make-interfaces-feel-better
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `make-interfaces-feel-better` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `design-engineering` | shapes design decisions in skills | audit log or reproducible transcript |
| `apply` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `concrete` | must be verified before promotion to production | audit log or reproducible transcript |
| `details` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `interfaces` | shapes design decisions in skills | documented decision record |
| `feel` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `polished` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected make-interfaces-feel-better, design-engineering, apply surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when an assumption fails verification twice.
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role make-interfaces-feel-better` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as make-interfaces-feel-better. Review the current state of make-interfaces-feel-better and list the top three risks ordered by task success.

Act as make-interfaces-feel-better. Produce a reversible plan to improve design-engineering with explicit verification commands and a rollback path.

Act as make-interfaces-feel-better. Explain to a newcomer in Bangla and English why apply matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising make-interfaces-feel-better without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "make-interfaces-feel-better"
nexus vault bundle "make-interfaces-feel-better"
nexus routelearn record --task "..." --predicted general --actual make-interfaces-feel-better
nexus timeline add --role make-interfaces-feel-better --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `make-interfaces-feel-better` | measurement surface | `make-interfaces-feel-better` |
| `design-engineering` | operational boundary | `make-interfaces-feel-better` |
| `apply` | core concept to verify | `make-interfaces-feel-better` |
| `concrete` | design constraint | `make-interfaces-feel-better` |
| `details` | review criterion | `make-interfaces-feel-better` |
| `interfaces` | design constraint | `make-interfaces-feel-better` |
| `feel` | design constraint | `make-interfaces-feel-better` |
| `polished` | review criterion | `make-interfaces-feel-better` |

### Search this handbook with the local vault

```bash
nexus vault search "make-interfaces-feel-better" --prefix playbooks/roles
nexus vault bundle "make-interfaces-feel-better make-interfaces-feel-better"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
