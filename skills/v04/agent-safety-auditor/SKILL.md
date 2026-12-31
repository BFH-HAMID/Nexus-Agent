---
name: v04-agent-safety-auditor
description: Compliance procedure for agent safety (5 specialists)
---

# Compliance — Agent Safety

Applies to the 5 `agent-safety-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable compliance workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: inspect state
- `firejail`: inspect state
- `docker`: enforce a guardrail
- `policy engine`: produce evidence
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

- `agent-safety-auditor-lead`
- `agent-safety-auditor-senior`
- `agent-safety-auditor-principal`
- `agent-safety-auditor-forensic`
- `agent-safety-auditor-pragmatic`
