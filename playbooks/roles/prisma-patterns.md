# prisma-patterns

> Role ID: `prisma-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not records, $transaction timeouts, migrate dev resetting the DB, @updatedAt skipped on bulk writes, and serverless connection exhaustion. Use when writing a Prisma schema or query, or debugging transactions, migrations, or serverless connect [... truncated on import] # Prisma Patterns Production patterns and non-obvious traps for Prisma ORM in TypeScript backends. > **Check your version before applying patterns.** The Prisma API surface has evolved across major releases: > > ```bash > npx prisma --version > ``` > > Notable API differences across versions: > - `relationJoins` can load relations via JOIN rather than separate queries, but may cause row explosion on large 1:N relations or deep `include` — benchmark both approaches > - `omit` field modifier and `prisma.$extends` Client Extensions API were added > - **Newer installs**: the package may be named `prisma` instead of `@prisma/client`; `PrismaClient` may require a driver adapter (e.g. `@prisma/adapter-pg`); `datasource.url` may live in `prisma.config.ts` instead of `schema.prisma` > - CLI commands (`migrate dev`, `migrate deploy`, `generate`) are unchanged across versions ## When to Activate - Designing or modifying Prisma schema models and relations - Writing queries, transactions, or pagination logic - Using `updateMany`, `deleteMany`, or any bulk operation - Running or planning database migrations - Deploying to serverless environments (Vercel, Lambda, Cloudflare Workers) - Implementing soft delete or multi-tenant row filtering ## Core Concepts ### ID Strategy | Strategy | Use When | Avoid When | |---|---|---| | `@default(cuid())` | Default choice — URL-safe, sortable, no collisions | Sequential IDs needed for external systems | | `@default(uuid())` | Interoperability with non-Prisma systems required | High-write tables (random UUIDs fragment B-tree indexes) | | `@default(autoincrement())` | Internal join tables, audit logs | Public-facing IDs (exposes record count) | ### Schema Defaults ```prisma model User { id String @id @default(cuid()) email String @unique // @unique already creates an index — no @@index needed name String role Role @default(USER) posts Post[] createdAt DateTime @default(now()) updatedAt DateTime @updatedAt deletedAt DateTime? @@index([createdAt]) @@index([deletedAt, createdAt]) // composite for soft-delete + sort queries } ``` - Add `@@index` on every foreign key and column used in `WHERE` or `ORDER BY`. - Declare `deletedAt DateTime?` upfront when soft delete is a foreseeable requirement — adding it later requires a migration on a live table. - `updatedAt @updatedAt` is set automatically by Prisma on `update` and `upsert` only (see Anti-Patterns for bulk update trap). ### `include` vs `select` | | `include` | `select` | |---|---|---| | Returns | All scalar fields + specified relations | Only specified fields | | Use when | You need most fields plus a relation | Hot paths, large tables, avoiding over-fetch | | Performance | May over-fetch on wide tables | Minimal payload, faster on large datasets | | Prisma 5 note | Uses JOIN by default (`relationJoins`) | Same | ```ts // include — all columns + relation const user = await prisma.user.findUnique({ where: { id }, include: { posts: { select: { id: true, title: true } } }, }); // select — explicit allowlist const user = await prisma.user.findUnique({ where: { id }, select: { id: true, email: true, name: true }, }); ``` Never return raw Prisma entities from API responses — map to response DTOs to control exposed fields: ```ts // BAD: leaks passwordHash, deletedAt, internal fields return await prisma.user.findUniqueOrThrow({ where: { id } }); // GOOD: explicit DTO mapping const user = await prisma.user.findUniqueOrThrow({ where: { id } }); return { id: user.id, name: user.name, email: user.email }; ``` ### Transaction Form Selection | Situation | Use | |---|---| | Independent operations, no inter-dependency | Array form | | Later step depends on earlier result | Interactive form | | External calls (email, HTTP) involved | Outside transaction entirely | ```ts // Array form — batched in one round trip const [user, post] = await prisma.$transaction([ prisma.user.update({ where: { id }, data: { name } }), prisma.post.create({ data: { title, authorId: id } }), ]); // Interactive form — use tx client only, never the outer prisma client const post = await prisma.$transaction(async (tx) => { const user = await tx.user.findUniqueOrThrow({ where: { id } }); if (user.role !== 'ADMIN') throw new Error('Forbidden'); return tx.post.create({ data: { title, authorId: user.id } }); }); ``` ### PrismaClient Singleton Each `PrismaClient` instance opens its own connection pool. Instantiate once. ```ts // lib/prisma.ts // Option A — adapter-based initialization (required by newer Prisma installs) import { PrismaClient } from '@prisma/client'; // or the generated client path for your setup import { PrismaPg } from '@prisma/adapter-pg'; function createPrismaClient() { const adapter = new PrismaPg({ connectionString: process.env.DATABASE_URL!, }); return new PrismaClient({ adapter, log: process.env.NODE_ENV === 'development' ? ['query', 'error'] : ['error'], }); } const globalForPrisma = globalThis as unknown as { prisma?: PrismaClient }; export const prisma = globalForPrisma.prisma ?? createPrismaClient(); if (process.env.NODE_ENV !== 'production') globalForPrisma.prisma = prisma; // Option B — direct initialization (older installs, no adapter needed) // import { PrismaClient } from '@prisma/client'; // export const prisma = globalForPrisma.prisma ?? new PrismaClient({ ... }); ``` Use Option A if your Prisma install requires an `adapter` argument in the `PrismaClient` constructor. [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: prisma-patterns, prisma, orm, patterns, typescript, backends।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `prisma-patterns`
- `prisma`
- `orm`
- `patterns`
- `typescript`
- `backends`
- `schema`
- `design`
- `query`
- `optimization`
- `transactions`
- `pagination`
- `critical`
- `traps`

### Invocation

```bash
nexus ask "<task>" --role prisma-patterns
nexus prompt --role prisma-patterns
nexus team role prisma-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `prisma-patterns` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `prisma` | provides a measurable signal for acceptance criteria | documented decision record |
| `orm` | shapes design decisions in skills | audit log or reproducible transcript |
| `patterns` | shapes design decisions in skills | configuration diff and validation output |
| `typescript` | provides a measurable signal for acceptance criteria | documented decision record |
| `backends` | shapes design decisions in skills | configuration diff and validation output |
| `schema` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `design` | a common source of silent regressions when changed | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected prisma-patterns, prisma, orm surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | no regression versus the established baseline |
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

Escalate when an assumption fails verification twice.
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role prisma-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as prisma-patterns. Review the current state of prisma-patterns and list the top three risks ordered by task success.

Act as prisma-patterns. Produce a reversible plan to improve prisma with explicit verification commands and a rollback path.

Act as prisma-patterns. Explain to a newcomer in Bangla and English why orm matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising prisma-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "prisma-patterns"
nexus vault bundle "prisma-patterns"
nexus routelearn record --task "..." --predicted general --actual prisma-patterns
nexus timeline add --role prisma-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `prisma-patterns` | design constraint | `prisma-patterns` |
| `prisma` | operational boundary | `prisma-patterns` |
| `orm` | review criterion | `prisma-patterns` |
| `patterns` | review criterion | `prisma-patterns` |
| `typescript` | core concept to verify | `prisma-patterns` |
| `backends` | core concept to verify | `prisma-patterns` |
| `schema` | design constraint | `prisma-patterns` |
| `design` | core concept to verify | `prisma-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "prisma-patterns" --prefix playbooks/roles
nexus vault bundle "prisma-patterns prisma-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
