# nextjs-turbopack

> Role ID: `nextjs-turbopack` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Next.js 16+ and Turbopack guidance — incremental Rust bundling, file-system caching, faster dev startup and HMR, Turbopack vs webpack tradeoffs, and the middleware.ts to proxy.ts filename change. Use when developing or debugging Next.js 16+ apps, diagnosing slow dev startup or hot reload, choosing between bundlers, or reviewing middleware/proxy file naming. # Next.js and Turbopack Next.js 16+ uses Turbopack by default for local development: an incremental bundler written in Rust that significantly speeds up dev startup and hot updates. ## When to Use - **Turbopack (default dev)**: Use for day-to-day development. Faster cold start and HMR, especially in large apps. - **Webpack (legacy dev)**: Use only if you hit a Turbopack bug or rely on a webpack-only plugin in dev. Disable with `--webpack` (or `--no-turbopack` depending on your Next.js version; check the docs for your release). - **Production**: Production build behavior (`next build`) may use Turbopack or webpack depending on Next.js version; check the official Next.js docs for your version. Use when: developing or debugging Next.js 16+ apps, diagnosing slow dev startup or HMR, or optimizing production bundles. ## How It Works - **Turbopack**: Incremental bundler for Next.js dev. Uses file-system caching so restarts are much faster (e.g. 5–14x on large projects). - **Default in dev**: From Next.js 16, `next dev` runs with Turbopack unless disabled. - **File-system caching**: Restarts reuse previous work; cache is typically under `.next`; no extra config needed for basic use. - **Bundle Analyzer (Next.js 16.1+)**: Experimental Bundle Analyzer to inspect output and find heavy dependencies; enable via config or experimental flag (see Next.js docs for your version). ## Examples ### Commands ```bash next dev next build next start ``` ### Usage Run `next dev` for local development with Turbopack. Use the Bundle Analyzer (see Next.js docs) to optimize code-splitting and trim large dependencies. Prefer App Router and server components where possible. ## Middleware File Naming Next.js 16 introduced `proxy.ts` as the middleware filename, replacing the older `middleware.ts` convention: - **Next.js 16+**: use `proxy.ts` at the project root - **Pre-Next.js 16**: use `middleware.ts` at the project root The filename change is tied to the **Next.js version**, not to which bundler (Turbopack or webpack) is in use. Always check the official docs for the version you are reviewing. **Do not flag `proxy.ts` as a misnamed or missing middleware file in Next.js 16 projects.** The file is correct and intentional. Suggesting a rename to `middleware.ts` will break middleware execution. Reference: [Next.js proxy docs](https://nextjs.org/docs/app/getting-started/proxy) ## Best Practices - Stay on a recent Next.js 16.x for stable Turbopack and caching behavior. - If dev is slow, ensure you're on Turbopack (default) and that the cache isn't being cleared unnecessarily. - For production bundle size issues, use the official Next.js bundle analysis tooling for your version.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: nextjs-turbopack, next.js, file-system, middleware.ts, proxy.ts, 16+।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `nextjs-turbopack`
- `next.js`
- `file-system`
- `middleware.ts`
- `proxy.ts`
- `16+`
- `turbopack`
- `guidance`
- `incremental`
- `rust`
- `bundling`
- `caching`
- `faster`
- `dev`

### Invocation

```bash
nexus ask "<task>" --role nextjs-turbopack
nexus prompt --role nextjs-turbopack
nexus team role nextjs-turbopack
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `nextjs-turbopack` | shapes design decisions in skills | configuration diff and validation output |
| `next.js` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `file-system` | shapes design decisions in skills | configuration diff and validation output |
| `middleware.ts` | shapes design decisions in skills | test report and reviewer sign-off |
| `proxy.ts` | directly affects reliability and user-visible behaviour | documented decision record |
| `16+` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `turbopack` | shapes design decisions in skills | test report and reviewer sign-off |
| `guidance` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected nextjs-turbopack, next.js, file-system surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role nextjs-turbopack` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as nextjs-turbopack. Review the current state of nextjs-turbopack and list the top three risks ordered by task success.

Act as nextjs-turbopack. Produce a reversible plan to improve next.js with explicit verification commands and a rollback path.

Act as nextjs-turbopack. Explain to a newcomer in Bangla and English why file-system matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising nextjs-turbopack without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "nextjs-turbopack"
nexus vault bundle "nextjs-turbopack"
nexus routelearn record --task "..." --predicted general --actual nextjs-turbopack
nexus timeline add --role nextjs-turbopack --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `nextjs-turbopack` | core concept to verify | `nextjs-turbopack` |
| `next.js` | design constraint | `nextjs-turbopack` |
| `file-system` | core concept to verify | `nextjs-turbopack` |
| `middleware.ts` | core concept to verify | `nextjs-turbopack` |
| `proxy.ts` | review criterion | `nextjs-turbopack` |
| `16+` | review criterion | `nextjs-turbopack` |
| `turbopack` | design constraint | `nextjs-turbopack` |
| `guidance` | measurement surface | `nextjs-turbopack` |

### Search this handbook with the local vault

```bash
nexus vault search "nextjs-turbopack" --prefix playbooks/roles
nexus vault bundle "nextjs-turbopack nextjs-turbopack"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
