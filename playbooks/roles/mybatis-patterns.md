# mybatis-patterns

> Role ID: `mybatis-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

MyBatis and MyBatis-Spring patterns for mapper design, XML and annotation SQL, result mapping, dynamic SQL safety, transactions, batching, pagination, and query performance. Use when building or reviewing Java persistence code with MyBatis, Spring Boot, MyBatis-Spring, or MyBatis-based legacy applications. # MyBatis Patterns Use MyBatis when SQL control and explicit mappings matter. Keep SQL readable, make mapper contracts small, and put business transactions in the service layer. Pair this skill with `springboot-patterns` for application structure, `database-migrations` for schema changes, `postgres-patterns` or `mysql-patterns` for engine-specific SQL, and `security-review` for untrusted input and access-control concerns. ## When to Activate - Adding or reviewing MyBatis mapper interfaces or XML files - Choosing between XML mappers, annotation mappers, and generated SQL - Designing `resultMap` mappings, joins, nested collections, or projections - Reviewing dynamic SQL, parameter binding, pagination, or batch writes - Debugging N+1 queries, slow statements, connection use, or transaction bugs - Integrating MyBatis-Spring into Spring Boot or an XML-first legacy application ## How It Works Use a thin mapper for persistence operations and keep business rules in a service. A typical flow is: ```text Controller / batch job -> Service (@Transactional) -> Mapper -> Database ``` - Register mappers once, either with `@Mapper` on each interface or with `@MapperScan` for a package. Do not mix registration approaches casually. - Keep the XML `namespace` equal to the mapper interface's fully qualified name. - Give each statement a stable, descriptive `id`; treat mapper methods as a persistence API that can be tested independently. - Return a domain DTO or projection for read paths instead of exposing a large mutable map when the shape is known. - Keep schema changes in migrations. Do not make mapper startup silently create or alter production tables. ## Examples ```java @MapperScan("com.example.user.persistence") @Configuration class MyBatisConfig { } public interface UserMapper { UserSummary findSummaryById(long userId); } ``` ```xml <mapper namespace="com.example.user.persistence.UserMapper"> <select id="findSummaryById" parameterType="long" resultType="com.example.user.persistence.UserSummary"> SELECT id, display_name AS displayName, status FROM users WHERE id = #{userId} </select> </mapper> ``` ## Parameter Binding and SQL Safety Use `#{...}` for values. MyBatis binds it as a prepared-statement parameter. Treat `${...}` as raw SQL text: it is only appropriate for a value selected from a closed, application-owned allowlist such as a sort-column map. ```java private static final Map<String, String> SORT_COLUMNS = createSortColumns(); private static Map<String, String> createSortColumns() { Map<String, String> columns = new HashMap<>(); columns.put("name", "display_name"); columns.put("created", "created_at"); return Collections.unmodifiableMap(columns); } String sortColumn = SORT_COLUMNS.getOrDefault(request.sort(), "created_at"); String sortDirection = request.descending() ? "DESC" : "ASC"; // The mapper receives only an allowlisted identifier; user input is never // passed directly to ${sortColumn} or ${sortDirection}. ``` ```xml <select id="findPage" resultType="com.example.user.persistence.UserSummary"> SELECT id AS id, display_name AS displayName, status AS status, created_at AS createdAt FROM users WHERE tenant_id = #{tenantId} ORDER BY ${sortColumn} ${sortDirection} LIMIT #{limit} </select> ``` Derive `tenantId` from the authenticated principal or a server-side tenant context, never from a request field. Authenticate the principal and verify that it is authorized for the tenant before invoking the mapper; keep the `tenant_id` predicate in SQL as defense in depth. If possible, avoid `${}` entirely by selecting among fixed statements or by using a database-specific query builder. Never interpolate user input into a table name, column name, `ORDER BY`, `WHERE` fragment, or SQL expression. For multiple parameters, use a request object or explicit `@Param` names: ```java List<UserSummary> findActive( @Param("tenantId") long tenantId, @Param("statuses") Set<UserStatus> statuses ); ``` Do not use the deprecated external `parameterMap` element. Prefer inline parameter mappings and explicit `jdbcType` for nullable values when the JDBC driver needs it. ## XML, Result Types, and Result Maps - Use `resultType` for a simple one-to-one mapping whose column labels already match the target properties. - Use `resultMap` when aliases, type handlers, nested objects, or collections need explicit mapping. - Mark the identity column with `<id>` in a complex result map. It helps MyBatis deduplicate nested results and documents the row identity. - Prefer explicit column lists and aliases over relying on global automapping. - Keep nested collections bounded. A multi-join can multiply rows and memory use; for large child collections, fetch the parent page first and load children in a bounded second query. - Treat nested `select` mappings as a possible N+1 query. Use a join, a batch query, or an intentional prefetch when the access pattern requires it. ```xml <resultMap id="orderResultMap" type="com.example.order.OrderView"> <id property="id" column="order_id" /> <result property="status" column="order_status" /> <association property="customer" javaType="com.example.customer.CustomerView"> <id property="id" column="customer_id" /> <result property="name" column="customer_name" /> </association> </resultMap> ``` Use a type handler for deliberate conversions such as enums, JSON, or vendor types. Test the handler with `NULL`, invalid values, and both read and write paths; do not hide conversion failures by returning a silent default. ## Dynamic SQL [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: mybatis-patterns, mybatis-spring, mybatis-based, mybatis, patterns, mapper।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: java-kotlin-jvm-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `mybatis-patterns`
- `mybatis-spring`
- `mybatis-based`
- `mybatis`
- `patterns`
- `mapper`
- `design`
- `xml`
- `annotation`
- `sql`
- `result`
- `mapping`
- `dynamic`
- `safety`

### Invocation

```bash
nexus ask "<task>" --role mybatis-patterns
nexus prompt --role mybatis-patterns
nexus team role mybatis-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `mybatis-patterns` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `mybatis-spring` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `mybatis-based` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `mybatis` | a common source of silent regressions when changed | configuration diff and validation output |
| `patterns` | must be verified before promotion to production | audit log or reproducible transcript |
| `mapper` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `design` | directly affects reliability and user-visible behaviour | documented decision record |
| `xml` | must be verified before promotion to production | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected mybatis-patterns, mybatis-spring, mybatis-based surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: java-kotlin-jvm-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role mybatis-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as mybatis-patterns. Review the current state of mybatis-patterns and list the top three risks ordered by task success.

Act as mybatis-patterns. Produce a reversible plan to improve mybatis-spring with explicit verification commands and a rollback path.

Act as mybatis-patterns. Explain to a newcomer in Bangla and English why mybatis-based matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising mybatis-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "mybatis-patterns"
nexus vault bundle "mybatis-patterns"
nexus routelearn record --task "..." --predicted general --actual mybatis-patterns
nexus timeline add --role mybatis-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `mybatis-patterns` | design constraint | `mybatis-patterns` |
| `mybatis-spring` | operational boundary | `mybatis-patterns` |
| `mybatis-based` | review criterion | `mybatis-patterns` |
| `mybatis` | review criterion | `mybatis-patterns` |
| `patterns` | core concept to verify | `mybatis-patterns` |
| `mapper` | operational boundary | `mybatis-patterns` |
| `design` | core concept to verify | `mybatis-patterns` |
| `xml` | measurement surface | `mybatis-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "mybatis-patterns" --prefix playbooks/roles
nexus vault bundle "mybatis-patterns mybatis-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
