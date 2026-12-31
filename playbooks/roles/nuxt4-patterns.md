# nuxt4-patterns

> Role ID: `nuxt4-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Nuxt 4 app patterns for hydration safety, performance, route rules, lazy loading, and SSR-safe data fetching with useFetch and useAsyncData. Use when building or reviewing a Nuxt 4 app, or debugging hydration mismatches and SSR-safe data fetching. # Nuxt 4 Patterns Use when building or debugging Nuxt 4 apps with SSR, hybrid rendering, route rules, or page-level data fetching. ## When to Activate - Hydration mismatches between server HTML and client state - Route-level rendering decisions such as prerender, SWR, ISR, or client-only sections - Performance work around lazy loading, lazy hydration, or payload size - Page or component data fetching with `useFetch`, `useAsyncData`, or `$fetch` - Nuxt routing issues tied to route params, middleware, or SSR/client differences ## Hydration Safety - Keep the first render deterministic. Do not put `Date.now()`, `Math.random()`, browser-only APIs, or storage reads directly into SSR-rendered template state. - Move browser-only logic behind `onMounted()`, `import.meta.client`, `ClientOnly`, or a `.client.vue` component when the server cannot produce the same markup. - Use Nuxt's `useRoute()` composable, not the one from `vue-router`. - Do not use `route.fullPath` to drive SSR-rendered markup. URL fragments are client-only, which can create hydration mismatches. - Treat `ssr: false` as an escape hatch for truly browser-only areas, not a default fix for mismatches. ## Data Fetching - Prefer `await useFetch()` for SSR-safe API reads in pages and components. It forwards server-fetched data into the Nuxt payload and avoids a second fetch on hydration. - Use `useAsyncData()` when the fetcher is not a simple `$fetch()` call, when you need a custom key, or when you are composing multiple async sources. - Give `useAsyncData()` a stable key for cache reuse and predictable refresh behavior. - Keep `useAsyncData()` handlers side-effect free. They can run during SSR and hydration. - Use `$fetch()` for user-triggered writes or client-only actions, not top-level page data that should be hydrated from SSR. - Use `lazy: true`, `useLazyFetch()`, or `useLazyAsyncData()` for non-critical data that should not block navigation. Handle `status === 'pending'` in the UI. - Use `server: false` only for data that is not needed for SEO or the first paint. - Trim payload size with `pick` and prefer shallower payloads when deep reactivity is unnecessary. ```ts const route = useRoute() const { data: article, status, error, refresh } = await useAsyncData( () => `article:${route.params.slug}`, () => $fetch(`/api/articles/${route.params.slug}`), ) const { data: comments } = await useFetch(`/api/articles/${route.params.slug}/comments`, { lazy: true, server: false, }) ``` ## Route Rules Prefer `routeRules` in `nuxt.config.ts` for rendering and caching strategy: ```ts export default defineNuxtConfig({ routeRules: { '/': { prerender: true }, '/products/**': { swr: 3600 }, '/blog/**': { isr: true }, '/admin/**': { ssr: false }, '/api/**': { cache: { maxAge: 60 * 60 } }, }, }) ``` - `prerender`: static HTML at build time - `swr`: serve cached content and revalidate in the background - `isr`: incremental static regeneration on supported platforms - `ssr: false`: client-rendered route - `cache` or `redirect`: Nitro-level response behavior Pick route rules per route group, not globally. Marketing pages, catalogs, dashboards, and APIs usually need different strategies. ## Lazy Loading and Performance - Nuxt already code-splits pages by route. Keep route boundaries meaningful before micro-optimizing component splits. - Use the `Lazy` prefix to dynamically import non-critical components. - Conditionally render lazy components with `v-if` so the chunk is not loaded until the UI actually needs it. - Use lazy hydration for below-the-fold or non-critical interactive UI. ```vue <template> <LazyRecommendations v-if="showRecommendations" /> <LazyProductGallery hydrate-on-visible /> </template> ``` - For custom strategies, use `defineLazyHydrationComponent()` with a visibility or idle strategy. - Nuxt lazy hydration works on single-file components. Passing new props to a lazily hydrated component will trigger hydration immediately. - Use `NuxtLink` for internal navigation so Nuxt can prefetch route components and generated payloads. ## Review Checklist - First SSR render and hydrated client render produce the same markup - Page data uses `useFetch` or `useAsyncData`, not top-level `$fetch` - Non-critical data is lazy and has explicit loading UI - Route rules match the page's SEO and freshness requirements - Heavy interactive islands are lazy-loaded or lazily hydrated

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: nuxt4-patterns, ssr-safe, nuxt, patterns, hydration, safety।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `nuxt4-patterns`
- `ssr-safe`
- `nuxt`
- `patterns`
- `hydration`
- `safety`
- `performance`
- `route`
- `rules`
- `lazy`
- `loading`
- `data`
- `fetching`
- `usefetch`

### Invocation

```bash
nexus ask "<task>" --role nuxt4-patterns
nexus prompt --role nuxt4-patterns
nexus team role nuxt4-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `nuxt4-patterns` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `ssr-safe` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `nuxt` | a common source of silent regressions when changed | documented decision record |
| `patterns` | must be verified before promotion to production | audit log or reproducible transcript |
| `hydration` | a common source of silent regressions when changed | configuration diff and validation output |
| `safety` | must be verified before promotion to production | documented decision record |
| `performance` | must be verified before promotion to production | documented decision record |
| `route` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected nuxt4-patterns, ssr-safe, nuxt surface and its owners.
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
| G2 | safety | measured on a reproducible workload |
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
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role nuxt4-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as nuxt4-patterns. Review the current state of nuxt4-patterns and list the top three risks ordered by task success.

Act as nuxt4-patterns. Produce a reversible plan to improve ssr-safe with explicit verification commands and a rollback path.

Act as nuxt4-patterns. Explain to a newcomer in Bangla and English why nuxt matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising nuxt4-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "nuxt4-patterns"
nexus vault bundle "nuxt4-patterns"
nexus routelearn record --task "..." --predicted general --actual nuxt4-patterns
nexus timeline add --role nuxt4-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `nuxt4-patterns` | measurement surface | `nuxt4-patterns` |
| `ssr-safe` | core concept to verify | `nuxt4-patterns` |
| `nuxt` | design constraint | `nuxt4-patterns` |
| `patterns` | core concept to verify | `nuxt4-patterns` |
| `hydration` | review criterion | `nuxt4-patterns` |
| `safety` | design constraint | `nuxt4-patterns` |
| `performance` | operational boundary | `nuxt4-patterns` |
| `route` | review criterion | `nuxt4-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "nuxt4-patterns" --prefix playbooks/roles
nexus vault bundle "nuxt4-patterns nuxt4-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
