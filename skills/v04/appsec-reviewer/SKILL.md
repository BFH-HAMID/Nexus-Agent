---
name: v04-appsec-reviewer
description: Review procedure for application security (5 specialists)
---

# Review — Application Security

Applies to the 5 `appsec-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable review workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: validate a change
- `bandit`: produce evidence
- `zap`: validate a change
- `burp`: enforce a guardrail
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

- `appsec-reviewer-lead`
- `appsec-reviewer-senior`
- `appsec-reviewer-principal`
- `appsec-reviewer-forensic`
- `appsec-reviewer-pragmatic`
