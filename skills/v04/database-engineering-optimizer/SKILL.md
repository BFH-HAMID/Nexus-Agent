---
name: v04-database-engineering-optimizer
description: Performance procedure for database engineering (5 specialist
---

# Performance — Database Engineering

Applies to the 5 `database-engineering-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable performance workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: validate a change
- `explain`: enforce a guardrail
- `pgbouncer`: validate a change
- `flyway`: inspect state
- `sqlite`: inspect state

## Verification checklist

- [ ] `slow queries` checked against baseline
- [ ] `cache hit ratio` checked against baseline
- [ ] `bloat` checked against baseline
- [ ] `lock wait` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `database-engineering-optimizer-lead`
- `database-engineering-optimizer-senior`
- `database-engineering-optimizer-principal`
- `database-engineering-optimizer-forensic`
- `database-engineering-optimizer-pragmatic`
