---
name: v04-agent-safety-migrator
description: Migration procedure for agent safety (5 specialists)
---

# Migration — Agent Safety

Applies to the 5 `agent-safety-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable migration workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: enforce a guardrail
- `firejail`: produce evidence
- `docker`: validate a change
- `policy engine`: validate a change
- `audit log`: enforce a guardrail

## Verification checklist

- [ ] `escape rate` checked against baseline
- [ ] `approval fatigue` checked against baseline
- [ ] `blast radius` checked against baseline
- [ ] `audit completeness` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `agent-safety-migrator-lead`
- `agent-safety-migrator-senior`
- `agent-safety-migrator-principal`
- `agent-safety-migrator-forensic`
- `agent-safety-migrator-pragmatic`
