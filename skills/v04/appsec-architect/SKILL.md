---
name: v04-appsec-architect
description: Architecture procedure for application security (5 specialis
---

# Architecture — Application Security

Applies to the 5 `appsec-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable architecture workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: inspect state
- `bandit`: inspect state
- `zap`: validate a change
- `burp`: validate a change
- `codeql`: validate a change

## Verification checklist

- [ ] `finding precision` checked against baseline
- [ ] `critical vulns` checked against baseline
- [ ] `patch SLA` checked against baseline
- [ ] `false positive rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `appsec-architect-lead`
- `appsec-architect-senior`
- `appsec-architect-principal`
- `appsec-architect-forensic`
- `appsec-architect-pragmatic`
