---
name: v04-agent-safety-tester
description: Test procedure for agent safety (5 specialists)
---

# Test — Agent Safety

Applies to the 5 `agent-safety-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable test workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: validate a change
- `firejail`: enforce a guardrail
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

- `agent-safety-tester-lead`
- `agent-safety-tester-senior`
- `agent-safety-tester-principal`
- `agent-safety-tester-forensic`
- `agent-safety-tester-pragmatic`
