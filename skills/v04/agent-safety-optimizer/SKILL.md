---
name: v04-agent-safety-optimizer
description: Performance procedure for agent safety (5 specialists)
---

# Performance — Agent Safety

Applies to the 5 `agent-safety-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable performance workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: inspect state
- `firejail`: produce evidence
- `docker`: validate a change
- `policy engine`: inspect state
- `audit log`: inspect state

## Verification checklist

- [ ] `escape rate` checked against baseline
- [ ] `approval fatigue` checked against baseline
- [ ] `blast radius` checked against baseline
- [ ] `audit completeness` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `agent-safety-optimizer-lead`
- `agent-safety-optimizer-senior`
- `agent-safety-optimizer-principal`
- `agent-safety-optimizer-forensic`
- `agent-safety-optimizer-pragmatic`
