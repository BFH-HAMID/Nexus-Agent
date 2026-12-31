---
name: v04-agent-safety-builder
description: Implementation procedure for agent safety (5 specialists)
---

# Implementation — Agent Safety

Applies to the 5 `agent-safety-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable implementation workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: validate a change
- `firejail`: validate a change
- `docker`: inspect state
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

- `agent-safety-builder-lead`
- `agent-safety-builder-senior`
- `agent-safety-builder-principal`
- `agent-safety-builder-forensic`
- `agent-safety-builder-pragmatic`
