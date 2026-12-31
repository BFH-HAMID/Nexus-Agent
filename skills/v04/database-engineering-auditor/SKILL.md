---
name: v04-database-engineering-auditor
description: Compliance procedure for database engineering (5 specialists
---

# Compliance — Database Engineering

Applies to the 5 `database-engineering-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable compliance workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: validate a change
- `explain`: enforce a guardrail
- `pgbouncer`: enforce a guardrail
- `flyway`: validate a change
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

- `database-engineering-auditor-lead`
- `database-engineering-auditor-senior`
- `database-engineering-auditor-principal`
- `database-engineering-auditor-forensic`
- `database-engineering-auditor-pragmatic`
