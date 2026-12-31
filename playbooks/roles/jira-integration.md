# jira-integration

> Role ID: `jira-integration` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Use this skill when retrieving Jira tickets, analyzing requirements, updating ticket status, adding comments, or transitioning issues. Provides Jira API patterns via MCP or direct REST calls. # Jira Integration Skill Retrieve, analyze, and update Jira tickets directly from your AI coding workflow. Supports both **MCP-based** (recommended) and **direct REST API** approaches. ## When to Activate - Fetching a Jira ticket to understand requirements - Extracting testable acceptance criteria from a ticket - Adding progress comments to a Jira issue - Transitioning a ticket status (To Do → In Progress → Done) - Linking merge requests or branches to a Jira issue - Searching for issues by JQL query ## Prerequisites ### Option A: MCP Server (Recommended) Install the `mcp-atlassian` MCP server. This exposes Jira tools directly to your AI agent. **Requirements:** - Python 3.10+ - `uvx` (from `uv`), installed via your package manager or the official `uv` installation documentation **Add to your MCP config** (e.g., `~/.claude.json` → `mcpServers`): ```json { "jira": { "command": "uvx", "args": ["mcp-atlassian==0.21.0"], "env": { "JIRA_URL": "https://YOUR_ORG.atlassian.net", "JIRA_EMAIL": "your.email@example.com", "JIRA_API_TOKEN": "your-api-token" }, "description": "Jira issue tracking — search, create, update, comment, transition" } } ``` > **Security:** Never hardcode secrets. Prefer setting `JIRA_URL`, `JIRA_EMAIL`, and `JIRA_API_TOKEN` in your system environment (or a secrets manager). Only use the MCP `env` block for local, uncommitted config files. **To get a Jira API token:** 1. Go to <https://id.atlassian.com/manage-profile/security/api-tokens> 2. Click **Create API token** 3. Copy the token — store it in your environment, never in source code ### Option B: Direct REST API If MCP is not available, use the Jira REST API v3 directly via `curl` or a helper script. **Required environment variables:** | Variable | Description | |----------|-------------| | `JIRA_URL` | Your Jira instance URL (e.g., `https://yourorg.atlassian.net`) | | `JIRA_EMAIL` | Your Atlassian account email | | `JIRA_API_TOKEN` | API token from id.atlassian.com | Store these in your shell environment, secrets manager, or an untracked local env file. Do not commit them to the repo. For direct `curl` examples, keep credentials out of command-line arguments by passing the Jira user config on stdin: ```bash jira_curl() { printf 'user = "%s:%s"\n' "$JIRA_EMAIL" "$JIRA_API_TOKEN" | curl -s -K - "$@" } ``` ## MCP Tools Reference When the `mcp-atlassian` MCP server is configured, these tools are available: | Tool | Purpose | Example | |------|---------|---------| | `jira_search` | JQL queries | `project = PROJ AND status = "In Progress"` | | `jira_get_issue` | Fetch full issue details by key | `PROJ-1234` | | `jira_create_issue` | Create issues (Task, Bug, Story, Epic) | New bug report | | `jira_update_issue` | Update fields (summary, description, assignee) | Change assignee | | `jira_transition_issue` | Change status | Move to "In Review" | | `jira_add_comment` | Add comments | Progress update | | `jira_get_sprint_issues` | List issues in a sprint | Active sprint review | | `jira_create_issue_link` | Link issues (Blocks, Relates to) | Dependency tracking | | `jira_get_issue_development_info` | See linked PRs, branches, commits | Dev context | > **Tip:** Always call `jira_get_transitions` before transitioning — transition IDs vary per project workflow. ## Direct REST API Reference ### Fetch a Ticket ```bash jira_curl \ -H "Content-Type: application/json" \ "$JIRA_URL/rest/api/3/issue/PROJ-1234" | jq '{ key: .key, summary: .fields.summary, status: .fields.status.name, priority: .fields.priority.name, type: .fields.issuetype.name, assignee: .fields.assignee.displayName, labels: .fields.labels, description: .fields.description }' ``` ### Fetch Comments ```bash jira_curl \ -H "Content-Type: application/json" \ "$JIRA_URL/rest/api/3/issue/PROJ-1234?fields=comment" | jq '.fields.comment.comments[] | { author: .author.displayName, created: .created[:10], body: .body }' ``` ### Add a Comment ```bash jira_curl -X POST \ -H "Content-Type: application/json" \ -d '{ "body": { "version": 1, "type": "doc", "content": [{ "type": "paragraph", "content": [{"type": "text", "text": "Your comment here"}] }] } }' \ "$JIRA_URL/rest/api/3/issue/PROJ-1234/comment" ``` ### Transition a Ticket ```bash # 1. Get available transitions jira_curl \ "$JIRA_URL/rest/api/3/issue/PROJ-1234/transitions" | jq '.transitions[] | {id, name: .name}' # 2. Execute transition (replace TRANSITION_ID) jira_curl -X POST \ -H "Content-Type: application/json" \ -d '{"transition": {"id": "TRANSITION_ID"}}' \ "$JIRA_URL/rest/api/3/issue/PROJ-1234/transitions" ``` ### Search with JQL ```bash jira_curl -G \ --data-urlencode "jql=project = PROJ AND status = 'In Progress'" \ "$JIRA_URL/rest/api/3/search" ``` ## Analyzing a Ticket When retrieving a ticket for development or test automation, extract: ### 1. Testable Requirements - **Functional requirements** — What the feature does - **Acceptance criteria** — Conditions that must be met - **Testable behaviors** — Specific actions and expected outcomes - **User roles** — Who uses this feature and their permissions - **Data requirements** — What data is needed - **Integration points** — APIs, services, or systems involved ### 2. Test Types Needed - **Unit tests** — Individual functions and utilities - **Integration tests** — API endpoints and service interactions - **E2E tests** — User-facing UI flows - **API tests** — Endpoint contracts and error handling ### 3. Edge Cases & Error Scenarios - Invalid inputs (empty, too long, special characters) - Unauthorized access - Network failures or timeouts - Concurrent users or race conditions [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: jira-integration, retrieving, jira, tickets, analyzing, requirements।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: project-management-ops-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `jira-integration`
- `retrieving`
- `jira`
- `tickets`
- `analyzing`
- `requirements`
- `updating`
- `ticket`
- `status`
- `adding`
- `comments`
- `transitioning`
- `issues`
- `provides`

### Invocation

```bash
nexus ask "<task>" --role jira-integration
nexus prompt --role jira-integration
nexus team role jira-integration
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `jira-integration` | directly affects reliability and user-visible behaviour | documented decision record |
| `retrieving` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `jira` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `tickets` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `analyzing` | must be verified before promotion to production | test report and reviewer sign-off |
| `requirements` | must be verified before promotion to production | configuration diff and validation output |
| `updating` | shapes design decisions in skills | documented decision record |
| `ticket` | directly affects reliability and user-visible behaviour | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected jira-integration, retrieving, jira surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | verified both in CI and on a realistic sample |
| G3 | clarity | measured on a reproducible workload |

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
Primary teams: project-management-ops-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role jira-integration` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as jira-integration. Review the current state of jira-integration and list the top three risks ordered by task success.

Act as jira-integration. Produce a reversible plan to improve retrieving with explicit verification commands and a rollback path.

Act as jira-integration. Explain to a newcomer in Bangla and English why jira matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising jira-integration without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "jira-integration"
nexus vault bundle "jira-integration"
nexus routelearn record --task "..." --predicted general --actual jira-integration
nexus timeline add --role jira-integration --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `jira-integration` | measurement surface | `jira-integration` |
| `retrieving` | core concept to verify | `jira-integration` |
| `jira` | design constraint | `jira-integration` |
| `tickets` | operational boundary | `jira-integration` |
| `analyzing` | measurement surface | `jira-integration` |
| `requirements` | review criterion | `jira-integration` |
| `updating` | measurement surface | `jira-integration` |
| `ticket` | design constraint | `jira-integration` |

### Search this handbook with the local vault

```bash
nexus vault search "jira-integration" --prefix playbooks/roles
nexus vault bundle "jira-integration jira-integration"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
