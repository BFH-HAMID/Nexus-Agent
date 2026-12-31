---
name: v04-appsec-operator
description: Operations procedure for application security (5 specialists
---

# Operations — Application Security

Applies to the 5 `appsec-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable operations workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: produce evidence
- `bandit`: validate a change
- `zap`: enforce a guardrail
- `burp`: validate a change
- `codeql`: enforce a guardrail

## Verification checklist

- [ ] `finding precision` checked against baseline
- [ ] `critical vulns` checked against baseline
- [ ] `patch SLA` checked against baseline
- [ ] `false positive rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `appsec-operator-lead`
- `appsec-operator-senior`
- `appsec-operator-principal`
- `appsec-operator-forensic`
- `appsec-operator-pragmatic`
