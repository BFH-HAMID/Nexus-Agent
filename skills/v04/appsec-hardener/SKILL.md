---
name: v04-appsec-hardener
description: Hardening procedure for application security (5 specialists)
---

# Hardening — Application Security

Applies to the 5 `appsec-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable hardening workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: inspect state
- `bandit`: enforce a guardrail
- `zap`: inspect state
- `burp`: produce evidence
- `codeql`: produce evidence

## Verification checklist

- [ ] `finding precision` checked against baseline
- [ ] `critical vulns` checked against baseline
- [ ] `patch SLA` checked against baseline
- [ ] `false positive rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `appsec-hardener-lead`
- `appsec-hardener-senior`
- `appsec-hardener-principal`
- `appsec-hardener-forensic`
- `appsec-hardener-pragmatic`
