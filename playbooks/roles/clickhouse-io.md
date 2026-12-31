# clickhouse-io

> Role ID: `clickhouse-io` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

ClickHouse database patterns, query optimization, analytics, and data engineering best practices for high-performance analytical workloads. Use when writing ClickHouse schemas or queries, or when an analytical query is too slow. # ClickHouse Analytics Patterns ClickHouse-specific patterns for high-performance analytics and data engineering. ## When to Activate - Designing ClickHouse table schemas (MergeTree engine selection) - Writing analytical queries (aggregations, window functions, joins) - Optimizing query performance (partition pruning, projections, materialized views) - Ingesting large volumes of data (batch inserts, Kafka integration) - Migrating from PostgreSQL/MySQL to ClickHouse for analytics - Implementing real-time dashboards or time-series analytics ## Overview ClickHouse is a column-oriented database management system (DBMS) for online analytical processing (OLAP). It's optimized for fast analytical queries on large datasets. **Key Features:** - Column-oriented storage - Data compression - Parallel query execution - Distributed queries - Real-time analytics ## Table Design Patterns ### MergeTree Engine (Most Common) ```sql CREATE TABLE markets_analytics ( date Date, market_id String, market_name String, volume UInt64, trades UInt32, unique_traders UInt32, avg_trade_size Float64, created_at DateTime ) ENGINE = MergeTree() PARTITION BY toYYYYMM(date) ORDER BY (date, market_id) SETTINGS index_granularity = 8192; ``` ### ReplacingMergeTree (Deduplication) ```sql -- For data that may have duplicates (e.g., from multiple sources) CREATE TABLE user_events ( event_id String, user_id String, event_type String, timestamp DateTime, properties String ) ENGINE = ReplacingMergeTree() PARTITION BY toYYYYMM(timestamp) ORDER BY (user_id, event_id, timestamp) PRIMARY KEY (user_id, event_id); ``` ### AggregatingMergeTree (Pre-aggregation) ```sql -- For maintaining aggregated metrics CREATE TABLE market_stats_hourly ( hour DateTime, market_id String, total_volume AggregateFunction(sum, UInt64), total_trades AggregateFunction(count, UInt32), unique_users AggregateFunction(uniq, String) ) ENGINE = AggregatingMergeTree() PARTITION BY toYYYYMM(hour) ORDER BY (hour, market_id); -- Query aggregated data SELECT hour, market_id, sumMerge(total_volume) AS volume, countMerge(total_trades) AS trades, uniqMerge(unique_users) AS users FROM market_stats_hourly WHERE hour >= toStartOfHour(now() - INTERVAL 24 HOUR) GROUP BY hour, market_id ORDER BY hour DESC; ``` ## Query Optimization Patterns ### Efficient Filtering ```sql -- PASS: GOOD: Use indexed columns first SELECT * FROM markets_analytics WHERE date >= '2025-01-01' AND market_id = 'market-123' AND volume > 1000 ORDER BY date DESC LIMIT 100; -- FAIL: BAD: Filter on non-indexed columns first SELECT * FROM markets_analytics WHERE volume > 1000 AND market_name LIKE '%election%' AND date >= '2025-01-01'; ``` ### Aggregations ```sql -- PASS: GOOD: Use ClickHouse-specific aggregation functions SELECT toStartOfDay(created_at) AS day, market_id, sum(volume) AS total_volume, count() AS total_trades, uniq(trader_id) AS unique_traders, avg(trade_size) AS avg_size FROM trades WHERE created_at >= today() - INTERVAL 7 DAY GROUP BY day, market_id ORDER BY day DESC, total_volume DESC; -- PASS: Use quantile for percentiles (more efficient than percentile) SELECT quantile(0.50)(trade_size) AS median, quantile(0.95)(trade_size) AS p95, quantile(0.99)(trade_size) AS p99 FROM trades WHERE created_at >= now() - INTERVAL 1 HOUR; ``` ### Window Functions ```sql -- Calculate running totals SELECT date, market_id, volume, sum(volume) OVER ( PARTITION BY market_id ORDER BY date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW ) AS cumulative_volume FROM markets_analytics WHERE date >= today() - INTERVAL 30 DAY ORDER BY market_id, date; ``` ## Data Insertion Patterns ### Bulk Insert (Recommended) ```typescript import { createClient } from '@clickhouse/client' const clickhouse = createClient({ url: process.env.CLICKHOUSE_URL ?? 'http://localhost:8123', username: process.env.CLICKHOUSE_USER, password: process.env.CLICKHOUSE_PASSWORD }) // PASS: Batch insert (efficient) async function bulkInsertTrades(trades: Trade[]) { await clickhouse.insert({ table: 'trades', values: trades.map(trade => ({ id: trade.id, market_id: trade.market_id, user_id: trade.user_id, amount: trade.amount, timestamp: trade.timestamp.toISOString() })), format: 'JSONEachRow' }) } // FAIL: Individual inserts (slow) async function insertTrade(trade: Trade) { // Don't do this in a loop! await clickhouse.insert({ table: 'trades', values: [{ id: trade.id, market_id: trade.market_id, user_id: trade.user_id, amount: trade.amount, timestamp: trade.timestamp.toISOString() }], format: 'JSONEachRow' }) } ``` ### Streaming Insert ```typescript // For continuous data ingestion import { Readable } from 'node:stream' async function streamInserts(dataSource: AsyncIterable<Record<string, unknown>>) { await clickhouse.insert({ table: 'trades', values: Readable.from(dataSource, { objectMode: true }), format: 'JSONEachRow' }) } ``` ## Materialized Views ### Real-time Aggregations ```sql -- Create materialized view for hourly stats CREATE MATERIALIZED VIEW market_stats_hourly_mv TO market_stats_hourly AS SELECT toStartOfHour(timestamp) AS hour, market_id, sumState(amount) AS total_volume, countState() AS total_trades, uniqState(user_id) AS unique_users FROM trades GROUP BY hour, market_id; -- Query the materialized view SELECT hour, market_id, sumMerge(total_volume) AS volume, countMerge(total_trades) AS trades, uniqMerge(unique_users) AS users [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: clickhouse-io, high-performance, clickhouse, database, patterns, query।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team, data-engineering-analytics-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `clickhouse-io`
- `high-performance`
- `clickhouse`
- `database`
- `patterns`
- `query`
- `optimization`
- `analytics`
- `data`
- `engineering`
- `practices`
- `analytical`
- `workloads`
- `writing`

### Invocation

```bash
nexus ask "<task>" --role clickhouse-io
nexus prompt --role clickhouse-io
nexus team role clickhouse-io
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `clickhouse-io` | provides a measurable signal for acceptance criteria | documented decision record |
| `high-performance` | a common source of silent regressions when changed | configuration diff and validation output |
| `clickhouse` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `database` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `patterns` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `query` | shapes design decisions in skills | test report and reviewer sign-off |
| `optimization` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `analytics` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected clickhouse-io, high-performance, clickhouse surface and its owners.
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
| G2 | safety | measured on a reproducible workload |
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

Escalate when an irreversible action is requested without approval.
Primary teams: full-stack-product-engineering-team, data-engineering-analytics-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role clickhouse-io` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as clickhouse-io. Review the current state of clickhouse-io and list the top three risks ordered by task success.

Act as clickhouse-io. Produce a reversible plan to improve high-performance with explicit verification commands and a rollback path.

Act as clickhouse-io. Explain to a newcomer in Bangla and English why clickhouse matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising clickhouse-io without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "clickhouse-io"
nexus vault bundle "clickhouse-io"
nexus routelearn record --task "..." --predicted general --actual clickhouse-io
nexus timeline add --role clickhouse-io --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `clickhouse-io` | design constraint | `clickhouse-io` |
| `high-performance` | measurement surface | `clickhouse-io` |
| `clickhouse` | measurement surface | `clickhouse-io` |
| `database` | design constraint | `clickhouse-io` |
| `patterns` | core concept to verify | `clickhouse-io` |
| `query` | design constraint | `clickhouse-io` |
| `optimization` | review criterion | `clickhouse-io` |
| `analytics` | review criterion | `clickhouse-io` |

### Search this handbook with the local vault

```bash
nexus vault search "clickhouse-io" --prefix playbooks/roles
nexus vault bundle "clickhouse-io clickhouse-io"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
