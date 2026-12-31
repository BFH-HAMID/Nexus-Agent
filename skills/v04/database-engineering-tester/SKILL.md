---
name: v04-database-engineering-tester
description: Test procedure for database engineering (5 specialists)
---

# Test — Database Engineering

Applies to the 5 `database-engineering-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable test workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: enforce a guardrail
- `explain`: produce evidence
- `pgbouncer`: inspect state
- `flyway`: produce evidence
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

- `database-engineering-tester-lead`
- `database-engineering-tester-senior`
- `database-engineering-tester-principal`
- `database-engineering-tester-forensic`
- `database-engineering-tester-pragmatic`
