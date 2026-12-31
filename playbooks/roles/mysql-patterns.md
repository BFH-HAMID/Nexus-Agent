# mysql-patterns

> Role ID: `mysql-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

MySQL and MariaDB schema, query, indexing, transaction, replication, and connection-pool patterns for production backends. Use when designing MySQL or MariaDB schemas and indexes, or when a query, transaction, or replica lags. # MySQL Patterns Use this skill when working on MySQL or MariaDB schema design, migrations, slow-query investigation, queue-style transactions, connection pools, or production database configuration. Prefer exact version checks before applying a feature-specific pattern because MySQL and MariaDB have diverged in several SQL details. ## Activation - Designing MySQL or MariaDB tables, indexes, and constraints - Reviewing migrations before they run on large production tables - Debugging slow queries, lock waits, deadlocks, or connection exhaustion - Adding keyset pagination, upserts, full-text search, JSON columns, or queues - Configuring application connection pools, read replicas, TLS, or slow logs ## Version Check Start by identifying the engine and version: ```sql SELECT VERSION(); SHOW VARIABLES LIKE 'version_comment'; ``` Keep MySQL and MariaDB guidance separate when syntax differs: - MySQL documents row aliases as the replacement for `VALUES(col)` in `ON DUPLICATE KEY UPDATE`; `VALUES(col)` is deprecated there. - MariaDB documents `VALUES(col)` as the supported way to reference inserted values in `ON DUPLICATE KEY UPDATE`; use it for cross-engine compatibility. - `SKIP LOCKED` is appropriate for queue-like work only. It skips locked rows and can return an inconsistent view, so do not use it for general accounting or integrity-sensitive reads. ## Schema Defaults ```sql CREATE TABLE orders ( id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT, account_id BIGINT UNSIGNED NOT NULL, status VARCHAR(32) NOT NULL, total DECIMAL(15, 2) NOT NULL, created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP, updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP, deleted_at DATETIME NULL, PRIMARY KEY (id), KEY idx_orders_account_status_created (account_id, status, created_at), KEY idx_orders_active (account_id, deleted_at) ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci; ``` Default choices: | Use Case | Prefer | Avoid | | --- | --- | --- | | Surrogate primary keys | `BIGINT UNSIGNED AUTO_INCREMENT` | `INT` for tables that can grow beyond 2B rows | | UUID lookup keys | `BINARY(16)` with conversion helpers | `VARCHAR(36)` primary keys on hot tables | | Money and exact quantities | `DECIMAL(p, s)` | `FLOAT` or `DOUBLE` | | User-facing text | `utf8mb4` tables and indexes | MySQL `utf8` / `utf8mb3` defaults | | Application timestamps | `DATETIME` with UTC managed by the app | Assuming `DATETIME` stores time zone metadata | | Soft deletes | `deleted_at DATETIME NULL` plus scoped indexes | Filtering soft-deleted rows without an index | | Extensible status values | lookup table or constrained `VARCHAR` | `ENUM` when values change often | ## Indexing Composite index order usually follows equality predicates first, then range or sort columns: ```sql CREATE INDEX idx_orders_account_status_created ON orders (account_id, status, created_at); SELECT id, total FROM orders WHERE account_id = ? AND status = 'pending' AND created_at >= ? ORDER BY created_at DESC LIMIT 50; ``` Use `EXPLAIN` before adding or changing an index: ```sql EXPLAIN SELECT id, total FROM orders WHERE account_id = 123 AND status = 'pending' ORDER BY created_at DESC LIMIT 50; ``` Signals to investigate: | Field | Risk Signal | | --- | --- | | `type` | `ALL` on a large table | | `key` | `NULL` when a selective predicate exists | | `rows` | Very high row estimate for an interactive path | | `Extra` | `Using temporary`, `Using filesort`, or broad `Using where` | Avoid adding indexes blindly. Each index increases write cost, migration time, backup size, and buffer-pool pressure. ## Query Patterns ### Upsert Cross-engine-compatible form: ```sql INSERT INTO user_settings (user_id, setting_key, setting_value) VALUES (?, ?, ?) ON DUPLICATE KEY UPDATE setting_value = VALUES(setting_value), updated_at = CURRENT_TIMESTAMP; ``` MySQL row-alias form: ```sql INSERT INTO user_settings (user_id, setting_key, setting_value) VALUES (?, ?, ?) AS new ON DUPLICATE KEY UPDATE setting_value = new.setting_value, updated_at = CURRENT_TIMESTAMP; ``` Use the row-alias form only after confirming the target is MySQL. Use `VALUES(col)` for MariaDB or mixed MySQL/MariaDB fleets. ### Keyset Pagination ```sql SELECT id, name, created_at FROM products WHERE (created_at, id) < (?, ?) ORDER BY created_at DESC, id DESC LIMIT 50; ``` Back it with an index that matches the cursor: ```sql CREATE INDEX idx_products_created_id ON products (created_at, id); ``` Do not use deep `OFFSET` pagination on large tables; it makes the server scan and discard rows before returning the page. ### JSON Fields Use JSON columns for extension data, not for fields that need heavy relational filtering or constraints. ```sql CREATE TABLE events ( id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, payload JSON NOT NULL, event_type VARCHAR(64) GENERATED ALWAYS AS (JSON_UNQUOTE(JSON_EXTRACT(payload, '$.type'))) STORED, KEY idx_events_type (event_type) ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4; ``` For frequently queried JSON paths, expose a generated column and index that column. Keep foreign keys, ownership, tenancy, and lifecycle fields relational. ### Full-Text Search ```sql ALTER TABLE articles ADD FULLTEXT KEY ft_articles_title_body (title, body); SELECT id, title, MATCH(title, body) AGAINST (? IN NATURAL LANGUAGE MODE) AS score FROM articles WHERE MATCH(title, body) AGAINST (? IN NATURAL LANGUAGE MODE) ORDER BY score DESC LIMIT 20; ``` Use external search when you need typo tolerance, complex ranking, cross-table facets, or language-specific analysis beyond built-in full-text behavior. ## Transactions [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: mysql-patterns, connection-pool, mysql, mariadb, schema, query।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team, data-engineering-analytics-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `mysql-patterns`
- `connection-pool`
- `mysql`
- `mariadb`
- `schema`
- `query`
- `indexing`
- `transaction`
- `replication`
- `patterns`
- `production`
- `backends`
- `designing`
- `schemas`

### Invocation

```bash
nexus ask "<task>" --role mysql-patterns
nexus prompt --role mysql-patterns
nexus team role mysql-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `mysql-patterns` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `connection-pool` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `mysql` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `mariadb` | shapes design decisions in skills | audit log or reproducible transcript |
| `schema` | shapes design decisions in skills | documented decision record |
| `query` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `indexing` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `transaction` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected mysql-patterns, connection-pool, mysql surface and its owners.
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
Primary teams: full-stack-product-engineering-team, data-engineering-analytics-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role mysql-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as mysql-patterns. Review the current state of mysql-patterns and list the top three risks ordered by task success.

Act as mysql-patterns. Produce a reversible plan to improve connection-pool with explicit verification commands and a rollback path.

Act as mysql-patterns. Explain to a newcomer in Bangla and English why mysql matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising mysql-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "mysql-patterns"
nexus vault bundle "mysql-patterns"
nexus routelearn record --task "..." --predicted general --actual mysql-patterns
nexus timeline add --role mysql-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `mysql-patterns` | measurement surface | `mysql-patterns` |
| `connection-pool` | review criterion | `mysql-patterns` |
| `mysql` | operational boundary | `mysql-patterns` |
| `mariadb` | core concept to verify | `mysql-patterns` |
| `schema` | measurement surface | `mysql-patterns` |
| `query` | operational boundary | `mysql-patterns` |
| `indexing` | review criterion | `mysql-patterns` |
| `transaction` | measurement surface | `mysql-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "mysql-patterns" --prefix playbooks/roles
nexus vault bundle "mysql-patterns mysql-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
