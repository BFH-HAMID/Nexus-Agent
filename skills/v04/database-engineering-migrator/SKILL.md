---
name: v04-database-engineering-migrator
description: Migration procedure for database engineering (5 specialists)
---

# Migration — Database Engineering

Applies to the 5 `database-engineering-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable migration workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: produce evidence
- `explain`: inspect state
- `pgbouncer`: inspect state
- `flyway`: produce evidence
- `sqlite`: produce evidence

## Verification checklist

- [ ] `slow queries` checked against baseline
- [ ] `cache hit ratio` checked against baseline
- [ ] `bloat` checked against baseline
- [ ] `lock wait` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `database-engineering-migrator-lead`
- `database-engineering-migrator-senior`
- `database-engineering-migrator-principal`
- `database-engineering-migrator-forensic`
- `database-engineering-migrator-pragmatic`
