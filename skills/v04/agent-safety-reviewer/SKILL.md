---
name: v04-agent-safety-reviewer
description: Review procedure for agent safety (5 specialists)
---

# Review — Agent Safety

Applies to the 5 `agent-safety-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable review workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: enforce a guardrail
- `firejail`: inspect state
- `docker`: validate a change
- `policy engine`: produce evidence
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

- `agent-safety-reviewer-lead`
- `agent-safety-reviewer-senior`
- `agent-safety-reviewer-principal`
- `agent-safety-reviewer-forensic`
- `agent-safety-reviewer-pragmatic`
