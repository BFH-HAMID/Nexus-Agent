---
name: v04-agent-safety-debugger
description: Diagnostics procedure for agent safety (5 specialists)
---

# Diagnostics — Agent Safety

Applies to the 5 `agent-safety-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable diagnostics workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: validate a change
- `firejail`: enforce a guardrail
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

- `agent-safety-debugger-lead`
- `agent-safety-debugger-senior`
- `agent-safety-debugger-principal`
- `agent-safety-debugger-forensic`
- `agent-safety-debugger-pragmatic`
