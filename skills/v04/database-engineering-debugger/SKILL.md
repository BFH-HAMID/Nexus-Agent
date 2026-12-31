---
name: v04-database-engineering-debugger
description: Diagnostics procedure for database engineering (5 specialist
---

# Diagnostics — Database Engineering

Applies to the 5 `database-engineering-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable diagnostics workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: validate a change
- `explain`: inspect state
- `pgbouncer`: inspect state
- `flyway`: enforce a guardrail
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

- `database-engineering-debugger-lead`
- `database-engineering-debugger-senior`
- `database-engineering-debugger-principal`
- `database-engineering-debugger-forensic`
- `database-engineering-debugger-pragmatic`
