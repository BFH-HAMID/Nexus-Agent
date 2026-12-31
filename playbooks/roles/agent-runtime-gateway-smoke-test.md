# agent-runtime-gateway-smoke-test

> Role ID: `agent-runtime-gateway-smoke-test` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Verify a local agent API, temporary gateway tunnel, and remote sandbox callback with a tool-free task, then restore the original app connection. # Agent Runtime Gateway Smoke Test Use this workflow when an agent task runs in a remote sandbox that calls back to a local API through a gateway. It verifies the whole path without relying on connected tools or private production data. ## When to Activate - A local agent API needs an end-to-end runtime check. - A task stalls after dispatch and the gateway or tunnel may be unreachable. - A web app is temporarily pointed at a local API for agent testing. - A previous test left the web app pointing at a stopped API. ## Required Inputs - Repository-relative instructions for starting the API and web app. - The gateway route path and its expected anonymous response. - An isolated test agent, a tool-free prompt, and its exact expected answer. - A way to inspect task status and confirm a callback reached the local API. - Provider credentials, supplied through the project's normal secret store. Name the providers in shared documentation; never copy credential values into the skill or test report. If these inputs are unavailable, report the missing input instead of guessing an endpoint or using a real account. ## Authorization and Cleanup Confirm authorization to expose the local test API through the selected tunnel provider, dispatch the test task, and temporarily change the web app route. Use an isolated local web app or test deployment; do not switch a shared production app as part of this smoke test. Keep tunnel access scoped to the required authenticated route. Install cleanup before changing the route: on success, error, timeout, interruption, or cancellation, restore the recorded target and verify health before stopping the API and tunnel. Track only the process IDs or resources created by this test. If restoration fails, report it immediately and keep the evidence needed to recover; do not claim success. ## Smoke Test 1. **Record and check the original route.** Note the web app's current API target and verify it is healthy. Keep this value locally for restoration. Confirm the test agent and data are isolated from real users. 2. **Start the local API and tunnel.** Use a process manager that will keep both alive for the full test. Verify API health. Probe the gateway route anonymously and confirm the documented authentication response, usually `401` or `403`. Confirm the probe appears in the local API log; an edge response alone does not prove the API was reached. 3. **Switch the web app only after both checks pass.** Verify a request from the web app reaches the local API. Check the route again after any web server restart or configuration reload. 4. **Run one tool-free task.** Use a short prompt with an exact expected answer. Confirm the remote sandbox called the local gateway, the task reached a terminal state, and the returned answer matches. A queued or running task is not a pass. 5. **Restore the original route.** Set the web app back to its recorded API target, verify that target and a representative page load, then stop the test API and tunnel. If restoration fails, report the broken route immediately. Example checks, with values supplied by the project: ```sh curl --silent --show-error --output /dev/null --write-out '%{http_code}\n' "$LOCAL_API_HEALTH_URL" curl --silent --show-error --output /dev/null --write-out '%{http_code}\n' "$PUBLIC_GATEWAY_PROBE_URL" ``` The first command should return the project's healthy status. The second should return the documented anonymous authentication status **and** appear in the local API log. Do not put a credential in either URL. ## Connected Tool Follow-up Run a separate test only after the tool-free task passes. Use an explicit test connection and grants. Report connection presence and actions granted as different facts. Do not infer that an empty action search means no app is connected. Do not execute a write action against a real account as a smoke test. ## Failure Handling | Observation | Next check | | --- | --- | | Web page loads but API requests fail | Compare the configured API target with the listening process and restore the original route. | | Gateway probe gets a connection error or `404` | Check tunnel lifetime, route path, and local API health before dispatching a task. | | Gateway probe gets `401` or `403`, but no local log entry | The response may come from the tunnel edge; verify the callback path. | | Task stays queued or running | Check whether another dispatcher claimed it and whether the sandbox reached the local gateway. | | Task finishes with the wrong answer | Capture the task status and redacted error; do not call the smoke test successful. | ## Output Contract Return a short report with: - Local API healthy: yes or no - Gateway probe status and local log confirmation - Remote callback observed: yes or no - Tool-free task terminal status and whether the exact answer matched - Original web API route restored and healthy: yes or no - One unresolved blocker or next action, if any Keep account details, credential values, personal paths, public tunnel URLs, and raw private logs out of the report. Keep the source operator notes local. ## Related Skills - `hermes-imports` for sanitizing a local workflow before sharing it. - `agent-introspection-debugging` when an agent run fails repeatedly. - `verification-loop` after changing runtime code.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: agent-runtime-gateway-smoke-test, tool-free, verify, local, api, temporary।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `agent-runtime-gateway-smoke-test`
- `tool-free`
- `verify`
- `local`
- `api`
- `temporary`
- `gateway`
- `tunnel`
- `remote`
- `sandbox`
- `callback`
- `task`
- `then`
- `restore`

### Invocation

```bash
nexus ask "<task>" --role agent-runtime-gateway-smoke-test
nexus prompt --role agent-runtime-gateway-smoke-test
nexus team role agent-runtime-gateway-smoke-test
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `agent-runtime-gateway-smoke-test` | must be verified before promotion to production | configuration diff and validation output |
| `tool-free` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `verify` | must be verified before promotion to production | documented decision record |
| `local` | must be verified before promotion to production | configuration diff and validation output |
| `api` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `temporary` | shapes design decisions in skills | configuration diff and validation output |
| `gateway` | must be verified before promotion to production | audit log or reproducible transcript |
| `tunnel` | a common source of silent regressions when changed | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected agent-runtime-gateway-smoke-test, tool-free, verify surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: ai-ml-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role agent-runtime-gateway-smoke-test` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as agent-runtime-gateway-smoke-test. Review the current state of agent-runtime-gateway-smoke-test and list the top three risks ordered by task success.

Act as agent-runtime-gateway-smoke-test. Produce a reversible plan to improve tool-free with explicit verification commands and a rollback path.

Act as agent-runtime-gateway-smoke-test. Explain to a newcomer in Bangla and English why verify matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising agent-runtime-gateway-smoke-test without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "agent-runtime-gateway-smoke-test"
nexus vault bundle "agent-runtime-gateway-smoke-test"
nexus routelearn record --task "..." --predicted general --actual agent-runtime-gateway-smoke-test
nexus timeline add --role agent-runtime-gateway-smoke-test --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `agent-runtime-gateway-smoke-test` | design constraint | `agent-runtime-gateway-smoke-test` |
| `tool-free` | review criterion | `agent-runtime-gateway-smoke-test` |
| `verify` | operational boundary | `agent-runtime-gateway-smoke-test` |
| `local` | design constraint | `agent-runtime-gateway-smoke-test` |
| `api` | core concept to verify | `agent-runtime-gateway-smoke-test` |
| `temporary` | core concept to verify | `agent-runtime-gateway-smoke-test` |
| `gateway` | measurement surface | `agent-runtime-gateway-smoke-test` |
| `tunnel` | operational boundary | `agent-runtime-gateway-smoke-test` |

### Search this handbook with the local vault

```bash
nexus vault search "agent-runtime-gateway-smoke-test" --prefix playbooks/roles
nexus vault bundle "agent-runtime-gateway-smoke-test agent-runtime-gateway-smoke-test"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
