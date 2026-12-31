---
name: v04-database-engineering-hardener
description: Hardening procedure for database engineering (5 specialists)
---

# Hardening — Database Engineering

Applies to the 5 `database-engineering-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves query plans, indexes, migrations, MVCC.
- You need a repeatable hardening workflow grounded in postgres, explain, pgbouncer.
- The outcome must be judged by slow queries, cache hit ratio, bloat.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for slow queries and cache hit ratio.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `postgres`: validate a change
- `explain`: validate a change
- `pgbouncer`: inspect state
- `flyway`: enforce a guardrail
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

- `database-engineering-hardener-lead`
- `database-engineering-hardener-senior`
- `database-engineering-hardener-principal`
- `database-engineering-hardener-forensic`
- `database-engineering-hardener-pragmatic`
