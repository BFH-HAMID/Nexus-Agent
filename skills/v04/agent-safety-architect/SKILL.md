---
name: v04-agent-safety-architect
description: Architecture procedure for agent safety (5 specialists)
---

# Architecture — Agent Safety

Applies to the 5 `agent-safety-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable architecture workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: validate a change
- `firejail`: enforce a guardrail
- `docker`: validate a change
- `policy engine`: inspect state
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

- `agent-safety-architect-lead`
- `agent-safety-architect-senior`
- `agent-safety-architect-principal`
- `agent-safety-architect-forensic`
- `agent-safety-architect-pragmatic`
