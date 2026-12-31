---
name: v04-database-engineering-documenter
description: Documentation procedure for database engineering (5 speciali
---

# Documentation — Database Engineering

Applies to the 5 `database-engineering-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable documentation workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: produce evidence
- `explain`: produce evidence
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

- `database-engineering-documenter-lead`
- `database-engineering-documenter-senior`
- `database-engineering-documenter-principal`
- `database-engineering-documenter-forensic`
- `database-engineering-documenter-pragmatic`
