---
name: v04-database-engineering-reviewer
description: Review procedure for database engineering (5 specialists)
---

# Review — Database Engineering

Applies to the 5 `database-engineering-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable review workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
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

- `database-engineering-reviewer-lead`
- `database-engineering-reviewer-senior`
- `database-engineering-reviewer-principal`
- `database-engineering-reviewer-forensic`
- `database-engineering-reviewer-pragmatic`
