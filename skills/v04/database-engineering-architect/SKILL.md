---
name: v04-database-engineering-architect
description: Architecture procedure for database engineering (5 specialis
---

# Architecture — Database Engineering

Applies to the 5 `database-engineering-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable architecture workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: validate a change
- `explain`: validate a change
- `pgbouncer`: validate a change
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

- `database-engineering-architect-lead`
- `database-engineering-architect-senior`
- `database-engineering-architect-principal`
- `database-engineering-architect-forensic`
- `database-engineering-architect-pragmatic`
