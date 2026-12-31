---
name: v04-agent-safety-automator
description: Automation procedure for agent safety (5 specialists)
---

# Automation — Agent Safety

Applies to the 5 `agent-safety-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable automation workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: produce evidence
- `firejail`: inspect state
- `docker`: produce evidence
- `policy engine`: validate a change
- `audit log`: validate a change

## Verification checklist

- [ ] `escape rate` checked against baseline
- [ ] `approval fatigue` checked against baseline
- [ ] `blast radius` checked against baseline
- [ ] `audit completeness` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `agent-safety-automator-lead`
- `agent-safety-automator-senior`
- `agent-safety-automator-principal`
- `agent-safety-automator-forensic`
- `agent-safety-automator-pragmatic`
