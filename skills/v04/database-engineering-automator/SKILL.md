---
name: v04-database-engineering-automator
description: Automation procedure for database engineering (5 specialists
---

# Automation — Database Engineering

Applies to the 5 `database-engineering-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable automation workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: enforce a guardrail
- `explain`: inspect state
- `pgbouncer`: produce evidence
- `flyway`: enforce a guardrail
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

- `database-engineering-automator-lead`
- `database-engineering-automator-senior`
- `database-engineering-automator-principal`
- `database-engineering-automator-forensic`
- `database-engineering-automator-pragmatic`
