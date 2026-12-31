# frontend-design-direction

> Role ID: `frontend-design-direction` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Set an ECC-specific frontend design direction for production UI work. Use when building or improving websites, dashboards, applications, components, landing pages, visual tools, or any web UI that needs stronger product-specific design judgment. # Frontend Design Direction Use this skill when the work is not just making UI function, but making it feel purposeful, polished, and appropriate to the product domain. Source: salvaged from stale community PR #1659 by `linus707`. Note: ECC intentionally does not rebundle the canonical Anthropic `frontend-design` skill. Install that from `anthropics/skills` when you want the official upstream skill. This skill is the ECC-specific design-direction salvage of the useful local guidance from #1659. ## When to Use - The user asks to build a web page, app, dashboard, artifact, component, or UI. - The user asks to make an interface more polished, distinctive, beautiful, or less generic. - The implementation needs visual hierarchy, typography, color, motion, layout, and interaction choices. - The current UI works but reads as flat, generic, templated, or mismatched to the audience. ## Design Direction Before coding, choose a specific direction: 1. Purpose: what job does the interface do? 2. Audience: who repeats this workflow, and what do they need to scan first? 3. Tone: utilitarian, editorial, playful, industrial, refined, technical, maximal, minimal, dense, calm, or another explicit direction. 4. Memorable detail: one design idea that makes the result feel intentional. 5. Constraints: framework, accessibility, performance, responsiveness, and existing design system. Match the direction to the domain. A SaaS operations tool should usually be dense, quiet, and scannable. A portfolio, launch page, game, or editorial piece can be more expressive. Do not force a landing-page composition onto a tool that needs repeated daily use. ## Implementation Guidance ### Evidence contract and content states Before implementation, record the product surface, user's job, primary action, hierarchy, target viewports and the reference observation behind each important choice. Make these constraints checkable; a palette alone is not evidence. Use local product references when external research is unnecessary or unavailable. For each relevant state, record its trigger, visible feedback and safe next action: | State | Check | | --- | --- | | Loading | Stable structure and progress; cancellation where supported | | Empty | Explain missing data and offer a useful next action | | Error | Specific failure and a recovery path | | Partial | Show available data and clearly mark unavailable portions | | Success | Confirm completion and show the next action or supported undo | | Permission | Explain the access boundary and a safe request/return path | Record a reason when a state does not apply. Unavailable test access is an untested state, not a reason to mark it not applicable. ### Build from the contract - Build the actual usable experience as the first screen unless the user explicitly asks for marketing copy. - Use existing project components, tokens, icon libraries, and routing patterns before introducing a new visual system. - Use real or generated visual assets when the interface depends on images, products, places, people, gameplay, charts, or inspectable media. - Prefer contextual typography and spacing over generic oversized hero text. - Keep palettes multi-dimensional: avoid a UI dominated by one hue family. - Use CSS variables or existing design tokens so the direction remains coherent across states. - Design responsive constraints explicitly: grids, aspect ratios, min/max sizes, stable toolbars, and fixed-format controls should not shift when labels or hover states appear. - Use motion sparingly but deliberately. Prefer high-signal transitions that clarify state over decorative animation. - Verify text fit on mobile and desktop. Long labels must wrap or resize cleanly rather than overflowing. ## Anti-Patterns - Do not default to common generated patterns: purple gradients, decorative blobs, oversized cards, vague hero copy, or stock-like atmospheric media. - Do not add UI cards inside other cards. - Do not use a single decorative style everywhere when the domain calls for restraint. - Do not hide the primary product, tool, object, or workflow behind generic marketing sections. - Do not add a new dependency for a design flourish unless it clearly pays for itself. - Do not describe the UI's features inside the UI when the controls can speak for themselves. ## Review Checklist - The first viewport immediately communicates the product, workflow, or object. - The visual hierarchy supports scanning and repeated use. - Typography fits the container and does not overlap adjacent content. - Color choices have contrast and do not collapse into a one-note palette. - Icons are used for familiar tool actions where available. - Responsive layout has stable dimensions for boards, grids, toolbars, controls, tiles, and counters. - Assets render and carry the subject matter instead of acting as filler. - Motion improves orientation and does not mask sluggishness. - The result matches the repo's existing frontend conventions unless there is a clear reason to depart. ### Rendered finish gate Inspect the rendered interface at the contract's target viewports. Check keyboard navigation, visible focus, labels, contrast, reduced motion and touch targets; check narrow/wide layouts with long content; exercise each applicable content state, including partial data. Source inspection alone cannot pass this gate. Keep screenshots or browser-test artifacts in the workspace and record what each shows. Fix failures, then repeat affected checks after structural changes. Write a local JSON evidence record and run the bundled checker: ```bash node <installed-skill>/scripts/check-evidence.js <local-report.json> ``` The record contains: [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: frontend-design-direction, ecc-specific, product-specific, set, frontend, design।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `frontend-design-direction`
- `ecc-specific`
- `product-specific`
- `set`
- `frontend`
- `design`
- `direction`
- `production`
- `work`
- `improving`
- `websites`
- `dashboards`
- `applications`
- `components`

### Invocation

```bash
nexus ask "<task>" --role frontend-design-direction
nexus prompt --role frontend-design-direction
nexus team role frontend-design-direction
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `frontend-design-direction` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `ecc-specific` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `product-specific` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `set` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `frontend` | must be verified before promotion to production | test report and reviewer sign-off |
| `design` | shapes design decisions in skills | documented decision record |
| `direction` | must be verified before promotion to production | audit log or reproducible transcript |
| `production` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected frontend-design-direction, ecc-specific, product-specific surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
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
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role frontend-design-direction` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as frontend-design-direction. Review the current state of frontend-design-direction and list the top three risks ordered by task success.

Act as frontend-design-direction. Produce a reversible plan to improve ecc-specific with explicit verification commands and a rollback path.

Act as frontend-design-direction. Explain to a newcomer in Bangla and English why product-specific matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising frontend-design-direction without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "frontend-design-direction"
nexus vault bundle "frontend-design-direction"
nexus routelearn record --task "..." --predicted general --actual frontend-design-direction
nexus timeline add --role frontend-design-direction --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `frontend-design-direction` | design constraint | `frontend-design-direction` |
| `ecc-specific` | design constraint | `frontend-design-direction` |
| `product-specific` | design constraint | `frontend-design-direction` |
| `set` | operational boundary | `frontend-design-direction` |
| `frontend` | review criterion | `frontend-design-direction` |
| `design` | design constraint | `frontend-design-direction` |
| `direction` | review criterion | `frontend-design-direction` |
| `production` | measurement surface | `frontend-design-direction` |

### Search this handbook with the local vault

```bash
nexus vault search "frontend-design-direction" --prefix playbooks/roles
nexus vault bundle "frontend-design-direction frontend-design-direction"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
