# react-performance

> Role ID: `react-performance` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). Organizes 70+ rules across 8 priority categories — waterfalls, bundle size, server-side, client fetching, re-render, rendering, JS micro-perf, advanced. Use when writing, reviewing, or refactoring React/Next.js code for performance. # React Performance Performance optimization patterns for React 18/19 and Next.js, adapted from [Vercel Labs `react-best-practices`](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) (MIT, v1.0.0). This skill organizes rules by priority and provides decision-tree guidance for active code review and refactoring. ## When to Activate - Writing or reviewing React/Next.js code for performance - Diagnosing slow page loads, slow interactions, or high CPU on the client - Auditing bundle size or Lighthouse Core Web Vitals regressions - Removing waterfalls in Server Components / API routes - Reducing client-side re-renders - Optimizing long lists, animations, or hydration - Auditing optimization choices in PRs touching `app/`, `pages/`, `components/`, or data layers ## Priority Index | Priority | Category | Prefix | When it matters | |---|---|---|---| | 1 — CRITICAL | Eliminating Waterfalls | `async-` | Anytime `await` is followed by independent `await` | | 2 — CRITICAL | Bundle Size Optimization | `bundle-` | First-load JS, route-level imports, third-party libs | | 3 — HIGH | Server-Side Performance | `server-` | RSC, Server Actions, API routes, SSR | | 4 — MEDIUM-HIGH | Client-Side Data Fetching | `client-` | SWR / TanStack Query / raw `fetch` in hooks | | 5 — MEDIUM | Re-render Optimization | `rerender-` | High-frequency state updates, parent-child fan-out | | 6 — MEDIUM | Rendering Performance | `rendering-` | Long lists, animations, hydration | | 7 — LOW-MEDIUM | JavaScript Performance | `js-` | Hot loops, frequent allocations | | 8 — LOW | Advanced Patterns | `advanced-` | Effect-event integration, stable refs | ## 1. Eliminating Waterfalls (CRITICAL) > "Waterfalls are the #1 performance killer" — every sequential `await` adds full network latency. ### Cheap conditions before await Check sync conditions (props, env, hardcoded flags) before awaiting remote data. ```ts // INCORRECT async function Page({ id }: { id: string }) { const flag = await getFlag("show-page"); if (!flag || !id) return null; const data = await getData(id); // ... } // CORRECT — short-circuit on cheap sync condition first async function Page({ id }: { id: string }) { if (!id) return null; const flag = await getFlag("show-page"); if (!flag) return null; const data = await getData(id); } ``` ### Defer awaits until used Move `await` into the branch that uses it. ```ts // INCORRECT — awaits before deciding it needs the data const user = await getUser(id); if (mode === "guest") return renderGuest(); return renderUser(user); // CORRECT if (mode === "guest") return renderGuest(); const user = await getUser(id); return renderUser(user); ``` ### Promise.all for independent work ```ts // INCORRECT — sequential const user = await getUser(id); const posts = await getPosts(id); const followers = await getFollowers(id); // CORRECT — parallel const [user, posts, followers] = await Promise.all([ getUser(id), getPosts(id), getFollowers(id), ]); ``` ### Partial dependencies — start early, await late ```ts // CORRECT — kick off all promises, await only when each result is needed const userP = getUser(id); const postsP = getPosts(id); const profile = await getProfile(id); if (profile.private) return null; const [user, posts] = await Promise.all([userP, postsP]); ``` ### Suspense for streaming Push `<Suspense>` boundaries close to the data so the page paints what it can while slower sub-trees stream in. The trade-off: layout shift when content arrives — reserve space (skeleton or `min-height`). ### Server Components: parallel through composition ```tsx // INCORRECT — sibling awaits run sequentially inside one component export default async function Page() { const user = await getUser(); const cart = await getCart(); return <View user={user} cart={cart} />; } // CORRECT — split into children, React runs them in parallel export default async function Page() { return ( <View> <UserSection /> <CartSection /> </View> ); } ``` ## 2. Bundle Size Optimization (CRITICAL) ### Direct imports, not barrels Barrel `index.ts` files force the bundler to walk the entire module graph even when tree-shaking removes most of it. Direct imports save 200-800ms of first-load JS in many real-world apps. ```ts // INCORRECT import { Button, Card, Modal } from "@/components"; // CORRECT import { Button } from "@/components/Button"; import { Card } from "@/components/Card"; import { Modal } from "@/components/Modal"; ``` Next.js 13.5+ has [Optimize Package Imports](https://nextjs.org/docs/app/api-reference/next-config-js/optimizePackageImports) that automates this for listed packages — use it; manual direct imports still required for non-listed libs. ### Statically analyzable paths ```ts // INCORRECT — defeats bundler/trace analysis const mod = await import(`./pages/${name}`); // CORRECT — explicit per branch const mod = name === "home" ? await import("./pages/home") : await import("./pages/about"); ``` ### Dynamic imports for heavy components ```tsx import dynamic from "next/dynamic"; const HeavyChart = dynamic(() => import("./HeavyChart"), { loading: () => <Skeleton />, ssr: false, // when client-only }); ``` ### Defer third-party scripts Load analytics, logging, support widgets AFTER hydration. Use `next/script` with `strategy="afterInteractive"` (default) or `"lazyOnload"`. ### Conditional module loading ```tsx if (user.role === "admin") { const { AdminPanel } = await import("./admin/AdminPanel"); // ... } ``` ### Preload on hover/focus [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: react-performance, next.js, github.com, vercel-labs, agent-skills, server-side।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team, performance-optimization-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `react-performance`
- `next.js`
- `github.com`
- `vercel-labs`
- `agent-skills`
- `server-side`
- `re-render`
- `micro-perf`
- `react`
- `performance`
- `optimization`
- `patterns`
- `adapted`
- `vercel`

### Invocation

```bash
nexus ask "<task>" --role react-performance
nexus prompt --role react-performance
nexus team role react-performance
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `react-performance` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `next.js` | a common source of silent regressions when changed | documented decision record |
| `github.com` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `vercel-labs` | shapes design decisions in skills | test report and reviewer sign-off |
| `agent-skills` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `server-side` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `re-render` | must be verified before promotion to production | audit log or reproducible transcript |
| `micro-perf` | directly affects reliability and user-visible behaviour | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected react-performance, next.js, github.com surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | measured on a reproducible workload |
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

Escalate when an irreversible action is requested without approval.
Primary teams: full-stack-product-engineering-team, performance-optimization-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role react-performance` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as react-performance. Review the current state of react-performance and list the top three risks ordered by task success.

Act as react-performance. Produce a reversible plan to improve next.js with explicit verification commands and a rollback path.

Act as react-performance. Explain to a newcomer in Bangla and English why github.com matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising react-performance without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "react-performance"
nexus vault bundle "react-performance"
nexus routelearn record --task "..." --predicted general --actual react-performance
nexus timeline add --role react-performance --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `react-performance` | review criterion | `react-performance` |
| `next.js` | design constraint | `react-performance` |
| `github.com` | operational boundary | `react-performance` |
| `vercel-labs` | operational boundary | `react-performance` |
| `agent-skills` | operational boundary | `react-performance` |
| `server-side` | operational boundary | `react-performance` |
| `re-render` | core concept to verify | `react-performance` |
| `micro-perf` | measurement surface | `react-performance` |

### Search this handbook with the local vault

```bash
nexus vault search "react-performance" --prefix playbooks/roles
nexus vault bundle "react-performance react-performance"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
