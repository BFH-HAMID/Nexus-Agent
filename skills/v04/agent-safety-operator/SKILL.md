---
name: v04-agent-safety-operator
description: Operations procedure for agent safety (5 specialists)
---

# Operations — Agent Safety

Applies to the 5 `agent-safety-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt injection, sandboxing, capability tokens, approval gates.
- You need a repeatable operations workflow grounded in seccomp, firejail, docker.
- The outcome must be judged by escape rate, approval fatigue, blast radius.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for escape rate and approval fatigue.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `seccomp`: validate a change
- `firejail`: produce evidence
- `docker`: enforce a guardrail
- `policy engine`: enforce a guardrail
- `audit log`: produce evidence

## Verification checklist

- [ ] `escape rate` checked against baseline
- [ ] `approval fatigue` checked against baseline
- [ ] `blast radius` checked against baseline
- [ ] `audit completeness` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `agent-safety-operator-lead`
- `agent-safety-operator-senior`
- `agent-safety-operator-principal`
- `agent-safety-operator-forensic`
- `agent-safety-operator-pragmatic`
