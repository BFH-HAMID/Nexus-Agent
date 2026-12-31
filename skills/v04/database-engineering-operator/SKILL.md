---
name: v04-database-engineering-operator
description: Operations procedure for database engineering (5 specialists
---

# Operations — Database Engineering

Applies to the 5 `database-engineering-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable operations workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: enforce a guardrail
- `explain`: enforce a guardrail
- `pgbouncer`: produce evidence
- `flyway`: enforce a guardrail
- `sqlite`: enforce a guardrail

## Verification checklist

- [ ] `slow queries` checked against baseline
- [ ] `cache hit ratio` checked against baseline
- [ ] `bloat` checked against baseline
- [ ] `lock wait` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `database-engineering-operator-lead`
- `database-engineering-operator-senior`
- `database-engineering-operator-principal`
- `database-engineering-operator-forensic`
- `database-engineering-operator-pragmatic`
