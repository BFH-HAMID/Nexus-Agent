# agent-security-hardening

> Role ID: `agent-security-hardening` · Category: `skills` · Agent: `openrouter-uncensored` · Source: `ecc.yaml`

## 1. Mission

Security hardening guidance for AI agent frameworks that process untrusted content, invoke tools, write workspace files, manage runtime identifiers, or handle credentials. Use when building or reviewing an agent runtime, autonomous worker, tool gateway, memory service, or multi-tenant agent deployment. Do not use for general web application security or offensive testing. # Agent Security Hardening Harden the boundaries where an agent turns untrusted data into filesystem, network, memory, or tool actions. Produce concrete controls and tests for the framework being reviewed; a checklist without enforcement evidence is incomplete. ## Important - Treat model output, retrieved content, tool output, memory, and cross-agent messages as untrusted input. - Default external integrations to read-only and grant each write capability separately. - Validate at the action boundary even when an upstream prompt or schema already validated the value. - Fail closed before a side effect when identity, destination, ownership, or containment cannot be proven. - Before a delete, publish, credential rotation, or other irreversible action, the real tool entry point must authorize the authenticated principal for that exact operation and resource scope, then require explicit confirmation or a valid scoped pre-approval. Missing or invalid evidence blocks the action. - Use hard bounds defined by the governing requirement and stricter values verified from deployment configuration. When neither defines a value, mark it as a required decision and test that the implementation rejects an unbounded configuration; do not invent a plausible value. ## When to Activate - Building an autonomous agent, tool gateway, memory service, or agent-to-agent protocol - Reviewing code that maps model output into commands, paths, URLs, credentials, or API mutations - Isolating tenants, projects, sessions, or workspaces in a long-running agent process - Hardening temporary files, logs, tool responses, or external-content ingestion ## Hardening Workflow ### 1. Map Trust Boundaries List every boundary as `source -> parser -> validator -> side effect`. Include direct user input, model output, retrieved documents, memory, environment variables, tool results, and messages from other agents. For each side effect, record: - the identity and scope authorizing it; - the exact validator that runs immediately before it; - the maximum input and output size; - the audit evidence produced; - the recovery path if the operation is interrupted. This step is complete when every write, command, network mutation, and credential use has one named authorization boundary. ### 2. Validate Identifiers, Environment Values, and URLs Use an allowlist for identifiers that become filenames, keys, selectors, or command arguments. Agent IDs have the issue-defined hard maximum of 64 characters; deployment configuration may choose a stricter positive limit but cannot raise that boundary: ```python import re SAFE_AGENT_ID_CHARS = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_-]*$") HARD_MAX_AGENT_ID_LENGTH = 64 def require_agent_id(value: object, *, max_length: int) -> str: if ( isinstance(max_length, bool) or not isinstance(max_length, int) or not 1 <= max_length <= HARD_MAX_AGENT_ID_LENGTH ): raise RuntimeError("configured agent ID limit must be between 1 and 64") if ( not isinstance(value, str) or len(value) > max_length or not SAFE_AGENT_ID_CHARS.fullmatch(value) ): raise ValueError("invalid agent identifier") return value ``` When an identifier becomes a CLI argument, pass it through an argv API and place it after the command's end-of-options marker where supported. Character validation is not a substitute for argument separation. Reject missing and whitespace-only environment values before constructing a client: ```python def require_env(name: str, environ: dict[str, str]) -> str: value = environ.get(name) if value is None or not value.strip(): raise RuntimeError(f"{name} is required") return value ``` Parse URLs, allow only schemes required by the deployment, require a host, reject embedded credentials, and block private-network destinations when the URL is attacker-controlled. For every outbound connection and redirect hop, pin the connection to a validated public address or verify the connected peer address at connection time so DNS rebinding cannot cross the boundary. A credential-bearing request must use HTTPS with certificate verification before credentials are attached. Disable automatic cross-origin credential forwarding; when the scheme or origin changes, strip the credentials and reauthorize the new destination or reject the redirect. Re-run destination, connected-address, and transport validation on every hop. This step is complete when tests reject empty, oversized, malformed, traversal-shaped, credential-bearing, and unauthorized-destination values before any side effect, and prove that DNS rebinding and cross-origin redirects cannot carry credentials to an unapproved peer. ### 3. Contain Filesystem Access Reject absolute user-controlled paths and traversal components before joining. Reject Windows-unsafe components on every platform so behavior stays portable: reserved device names (`CON`, `NUL`, `COM1`, `LPT1`, including with an extension such as `nul.txt`), names ending in a dot or space (Win32 strips them), and `:` (drive-relative or NTFS alternate data stream syntax such as `report.txt:ads`). Resolve both the workspace and candidate path, then prove containment: ```python import re from pathlib import Path WINDOWS_RESERVED_NAME = re.compile( r"(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(\..*)?", re.IGNORECASE, ) def workspace_path(workspace: Path, requested: str) -> Path: # Treat both platform separators consistently before checking components. relative = Path(requested.replace("\\", "/")) [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: agent-security-hardening, multi-tenant, security, hardening, guidance, frameworks।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `agent-security-hardening`
- `multi-tenant`
- `security`
- `hardening`
- `guidance`
- `frameworks`
- `process`
- `untrusted`
- `content`
- `invoke`
- `write`
- `workspace`
- `files`
- `manage`

### Invocation

```bash
nexus ask "<task>" --role agent-security-hardening
nexus prompt --role agent-security-hardening
nexus team role agent-security-hardening
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `agent-security-hardening` | a common source of silent regressions when changed | configuration diff and validation output |
| `multi-tenant` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `security` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `hardening` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `guidance` | must be verified before promotion to production | configuration diff and validation output |
| `frameworks` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `process` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `untrusted` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected agent-security-hardening, multi-tenant, security surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | verified both in CI and on a realistic sample |

## 8. Focus Areas (from the role definition)


## 9. Operating Instructions


## 10. Practices for this Discipline

- Clarify the objective.
- Inspect existing context.
- Deliver verifiable work.

### Checklist

- [ ] Clarify the objective and attach evidence
- [ ] Inspect existing context and attach evidence
- [ ] Deliver verifiable work and attach evidence
- [ ] Confirm `task success` and `safety` did not regress
- [ ] Check for secret leakage, scope creep and irreversible side effects
- [ ] Summarise remaining risk in two sentences or fewer

## 11. Escalation & Handoff

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role agent-security-hardening` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as agent-security-hardening. Review the current state of agent-security-hardening and list the top three risks ordered by task success.

Act as agent-security-hardening. Produce a reversible plan to improve multi-tenant with explicit verification commands and a rollback path.

Act as agent-security-hardening. Explain to a newcomer in Bangla and English why security matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising agent-security-hardening without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "agent-security-hardening"
nexus vault bundle "agent-security-hardening"
nexus routelearn record --task "..." --predicted general --actual agent-security-hardening
nexus timeline add --role agent-security-hardening --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `agent-security-hardening` | review criterion | `agent-security-hardening` |
| `multi-tenant` | core concept to verify | `agent-security-hardening` |
| `security` | review criterion | `agent-security-hardening` |
| `hardening` | measurement surface | `agent-security-hardening` |
| `guidance` | operational boundary | `agent-security-hardening` |
| `frameworks` | measurement surface | `agent-security-hardening` |
| `process` | operational boundary | `agent-security-hardening` |
| `untrusted` | measurement surface | `agent-security-hardening` |

### Search this handbook with the local vault

```bash
nexus vault search "agent-security-hardening" --prefix playbooks/roles
nexus vault bundle "agent-security-hardening agent-security-hardening"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
