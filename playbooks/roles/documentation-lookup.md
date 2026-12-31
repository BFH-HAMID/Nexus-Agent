# documentation-lookup

> Role ID: `documentation-lookup` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Use up-to-date library and framework docs via Context7 MCP instead of training data. Activates for setup questions, API references, code examples, or when the user names a framework (e.g. React, Next.js, Prisma). # Documentation Lookup (Context7) When the user asks about libraries, frameworks, or APIs, fetch current documentation via the Context7 MCP (tools `resolve-library-id` and `query-docs`) instead of relying on training data. ## Core Concepts - **Context7**: MCP server that exposes live documentation; use it instead of training data for libraries and APIs. - **resolve-library-id**: Returns Context7-compatible library IDs (e.g. `/vercel/next.js`) from a library name and query. - **query-docs**: Fetches documentation and code snippets for a given library ID and question. Always call resolve-library-id first to get a valid library ID. ## When to use Activate when the user: - Asks setup or configuration questions (e.g. "How do I configure Next.js middleware?") - Requests code that depends on a library ("Write a Prisma query for...") - Needs API or reference information ("What are the Supabase auth methods?") - Mentions specific frameworks or libraries (React, Vue, Svelte, Express, Tailwind, Prisma, Supabase, etc.) Use this skill whenever the request depends on accurate, up-to-date behavior of a library, framework, or API. Applies across harnesses that have the Context7 MCP configured (e.g. Claude Code, Cursor, Codex). ## How it works ### Step 1: Resolve the Library ID Call the **resolve-library-id** MCP tool with: - **libraryName**: The library or product name taken from the user's question (e.g. `Next.js`, `Prisma`, `Supabase`). - **query**: The user's full question. This improves relevance ranking of results. You must obtain a Context7-compatible library ID (format `/org/project` or `/org/project/version`) before querying docs. Do not call query-docs without a valid library ID from this step. ### Step 2: Select the Best Match From the resolution results, choose one result using: - **Name match**: Prefer exact or closest match to what the user asked for. - **Benchmark score**: Higher scores indicate better documentation quality (100 is highest). - **Source reputation**: Prefer High or Medium reputation when available. - **Version**: If the user specified a version (e.g. "React 19", "Next.js 15"), prefer a version-specific library ID if listed (e.g. `/org/project/v1.2.0`). ### Step 3: Fetch the Documentation Call the **query-docs** MCP tool with: - **libraryId**: The selected Context7 library ID from Step 2 (e.g. `/vercel/next.js`). - **query**: The user's specific question or task. Be specific to get relevant snippets. Limit: do not call query-docs (or resolve-library-id) more than 3 times per question. If the answer is unclear after 3 calls, state the uncertainty and use the best information you have rather than guessing. ### Step 4: Use the Documentation - Answer the user's question using the fetched, current information. - Include relevant code examples from the docs when helpful. - Cite the library or version when it matters (e.g. "In Next.js 15..."). ## Examples ### Example: Next.js middleware 1. Call **resolve-library-id** with `libraryName: "Next.js"`, `query: "How do I set up Next.js middleware?"`. 2. From results, pick the best match (e.g. `/vercel/next.js`) by name and benchmark score. 3. Call **query-docs** with `libraryId: "/vercel/next.js"`, `query: "How do I set up Next.js middleware?"`. 4. Use the returned snippets and text to answer; include a minimal `middleware.ts` example from the docs if relevant. ### Example: Prisma query 1. Call **resolve-library-id** with `libraryName: "Prisma"`, `query: "How do I query with relations?"`. 2. Select the official Prisma library ID (e.g. `/prisma/prisma`). 3. Call **query-docs** with that `libraryId` and the query. 4. Return the Prisma Client pattern (e.g. `include` or `select`) with a short code snippet from the docs. ### Example: Supabase auth methods 1. Call **resolve-library-id** with `libraryName: "Supabase"`, `query: "What are the auth methods?"`. 2. Pick the Supabase docs library ID. 3. Call **query-docs**; summarize the auth methods and show minimal examples from the fetched docs. ## Best Practices - **Be specific**: Use the user's full question as the query where possible for better relevance. - **Version awareness**: When users mention versions, use version-specific library IDs from the resolve step when available. - **Prefer official sources**: When multiple matches exist, prefer official or primary packages over community forks. - **No sensitive data**: Redact API keys, passwords, tokens, and other secrets from any query sent to Context7. Treat the user's question as potentially containing secrets before passing it to resolve-library-id or query-docs.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: documentation-lookup, up-to-date, e.g, next.js, library, framework।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: documentation-developer-experience-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `documentation-lookup`
- `up-to-date`
- `e.g`
- `next.js`
- `library`
- `framework`
- `docs`
- `context7`
- `mcp`
- `instead`
- `training`
- `data`
- `activates`
- `setup`

### Invocation

```bash
nexus ask "<task>" --role documentation-lookup
nexus prompt --role documentation-lookup
nexus team role documentation-lookup
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `documentation-lookup` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `up-to-date` | must be verified before promotion to production | test report and reviewer sign-off |
| `e.g` | must be verified before promotion to production | configuration diff and validation output |
| `next.js` | must be verified before promotion to production | test report and reviewer sign-off |
| `library` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `framework` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `docs` | provides a measurable signal for acceptance criteria | documented decision record |
| `context7` | directly affects reliability and user-visible behaviour | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected documentation-lookup, up-to-date, e.g surface and its owners.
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
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | no regression versus the established baseline |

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
Primary teams: documentation-developer-experience-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role documentation-lookup` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as documentation-lookup. Review the current state of documentation-lookup and list the top three risks ordered by task success.

Act as documentation-lookup. Produce a reversible plan to improve up-to-date with explicit verification commands and a rollback path.

Act as documentation-lookup. Explain to a newcomer in Bangla and English why e.g matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising documentation-lookup without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "documentation-lookup"
nexus vault bundle "documentation-lookup"
nexus routelearn record --task "..." --predicted general --actual documentation-lookup
nexus timeline add --role documentation-lookup --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `documentation-lookup` | review criterion | `documentation-lookup` |
| `up-to-date` | measurement surface | `documentation-lookup` |
| `e.g` | operational boundary | `documentation-lookup` |
| `next.js` | core concept to verify | `documentation-lookup` |
| `library` | design constraint | `documentation-lookup` |
| `framework` | design constraint | `documentation-lookup` |
| `docs` | measurement surface | `documentation-lookup` |
| `context7` | operational boundary | `documentation-lookup` |

### Search this handbook with the local vault

```bash
nexus vault search "documentation-lookup" --prefix playbooks/roles
nexus vault bundle "documentation-lookup documentation-lookup"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
