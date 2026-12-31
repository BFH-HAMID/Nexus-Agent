---
name: v04-agent-safety-hardener
description: Hardening procedure for agent safety (5 specialists)
---

# Hardening — Agent Safety

Applies to the 5 `agent-safety-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable hardening workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: produce evidence
- `firejail`: inspect state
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

- `agent-safety-hardener-lead`
- `agent-safety-hardener-senior`
- `agent-safety-hardener-principal`
- `agent-safety-hardener-forensic`
- `agent-safety-hardener-pragmatic`
