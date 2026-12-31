---
name: v04-agent-safety-documenter
description: Documentation procedure for agent safety (5 specialists)
---

# Documentation — Agent Safety

Applies to the 5 `agent-safety-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable documentation workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: validate a change
- `firejail`: validate a change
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

- `agent-safety-documenter-lead`
- `agent-safety-documenter-senior`
- `agent-safety-documenter-principal`
- `agent-safety-documenter-forensic`
- `agent-safety-documenter-pragmatic`
