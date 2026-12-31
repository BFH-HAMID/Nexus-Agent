---
name: v04-database-engineering-builder
description: Implementation procedure for database engineering (5 special
---

# Implementation — Database Engineering

Applies to the 5 `database-engineering-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable implementation workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: enforce a guardrail
- `explain`: inspect state
- `pgbouncer`: inspect state
- `flyway`: inspect state
- `sqlite`: validate a change

## Verification checklist

- [ ] `slow queries` checked against baseline
- [ ] `cache hit ratio` checked against baseline
- [ ] `bloat` checked against baseline
- [ ] `lock wait` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `database-engineering-builder-lead`
- `database-engineering-builder-senior`
- `database-engineering-builder-principal`
- `database-engineering-builder-forensic`
- `database-engineering-builder-pragmatic`
