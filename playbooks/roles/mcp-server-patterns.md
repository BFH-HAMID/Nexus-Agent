# mcp-server-patterns

> Role ID: `mcp-server-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Build MCP servers with Node/TypeScript SDK — tools, resources, prompts, Zod validation, stdio vs Streamable HTTP. Use Context7 or official MCP docs for latest API. Use when building or debugging an MCP server — tools, resources, prompts, validation, or transport choice. # MCP Server Patterns The Model Context Protocol (MCP) lets AI assistants call tools, read resources, and use prompts from your server. Use this skill when building or maintaining MCP servers. The SDK API evolves; check Context7 (query-docs for "MCP") or the official MCP documentation for current method names and signatures. For the broader routing decision of when a capability should be a rule, a skill, MCP, or a plain CLI/API workflow, see [docs/capability-surface-selection.md](../../docs/capability-surface-selection.md). ## When to Use Use when: implementing a new MCP server, adding tools or resources, choosing stdio vs HTTP, upgrading the SDK, or debugging MCP registration and transport issues. ## How It Works ### Core concepts - **Tools**: Actions the model can invoke (e.g. search, run a command). Register with `registerTool()` or `tool()` depending on SDK version. - **Resources**: Read-only data the model can fetch (e.g. file contents, API responses). Register with `registerResource()` or `resource()`. Handlers typically receive a `uri` argument. - **Prompts**: Reusable, parameterised prompt templates the client can surface (e.g. in Claude Desktop). Register with `registerPrompt()` or equivalent. - **Transport**: stdio for local clients (e.g. Claude Desktop); Streamable HTTP is preferred for remote (Cursor, cloud). Legacy HTTP/SSE is for backward compatibility. The Node/TypeScript SDK may expose `tool()` / `resource()` or `registerTool()` / `registerResource()`; the official SDK has changed over time. Always verify against the current [MCP docs](https://modelcontextprotocol.io) or Context7. ### Connecting with stdio For local clients, create a stdio transport and pass it to your server’s connect method. The exact API varies by SDK version (e.g. constructor vs factory). See the official MCP documentation or query Context7 for "MCP stdio server" for the current pattern. Keep server logic (tools + resources) independent of transport so you can plug in stdio or HTTP in the entrypoint. ### Remote (Streamable HTTP) For Cursor, cloud, or other remote clients, use **Streamable HTTP** (single MCP HTTP endpoint per current spec). Support legacy HTTP/SSE only when backward compatibility is required. ## Examples ### Install and server setup ```bash npm install @modelcontextprotocol/sdk zod ``` ```typescript import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js"; import { z } from "zod"; const server = new McpServer({ name: "my-server", version: "1.0.0" }); ``` Register tools and resources using the API your SDK version provides: some versions use `server.tool(name, description, schema, handler)` (positional args), others use `server.tool({ name, description, inputSchema }, handler)` or `registerTool()`. Same for resources — include a `uri` in the handler when the API provides it. Check the official MCP docs or Context7 for the current `@modelcontextprotocol/sdk` signatures to avoid copy-paste errors. Use **Zod** (or the SDK’s preferred schema format) for input validation. ## Best Practices - **Schema first**: Define input schemas for every tool; document parameters and return shape. - **Errors**: Return structured errors or messages the model can interpret; avoid raw stack traces. - **Idempotency**: Prefer idempotent tools where possible so retries are safe. - **Rate and cost**: For tools that call external APIs, consider rate limits and cost; document in the tool description. - **Versioning**: Pin SDK version in package.json; check release notes when upgrading. ## Official SDKs and Docs - **JavaScript/TypeScript**: `@modelcontextprotocol/sdk` (npm). Use Context7 with library name "MCP" for current registration and transport patterns. - **Go**: Official Go SDK on GitHub (`modelcontextprotocol/go-sdk`). - **C#**: Official C# SDK for .NET.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: mcp-server-patterns, mcp, servers, node, typescript, sdk।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team, generative-ui-mcp-apps-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `mcp-server-patterns`
- `mcp`
- `servers`
- `node`
- `typescript`
- `sdk`
- `resources`
- `prompts`
- `zod`
- `validation`
- `stdio`
- `streamable`
- `http`
- `context7`

### Invocation

```bash
nexus ask "<task>" --role mcp-server-patterns
nexus prompt --role mcp-server-patterns
nexus team role mcp-server-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `mcp-server-patterns` | must be verified before promotion to production | configuration diff and validation output |
| `mcp` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `servers` | provides a measurable signal for acceptance criteria | documented decision record |
| `node` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `typescript` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `sdk` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `resources` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `prompts` | must be verified before promotion to production | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected mcp-server-patterns, mcp, servers surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when an irreversible action is requested without approval.
Primary teams: agent-orchestration-meta-ai-team, generative-ui-mcp-apps-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role mcp-server-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as mcp-server-patterns. Review the current state of mcp-server-patterns and list the top three risks ordered by task success.

Act as mcp-server-patterns. Produce a reversible plan to improve mcp with explicit verification commands and a rollback path.

Act as mcp-server-patterns. Explain to a newcomer in Bangla and English why servers matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising mcp-server-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "mcp-server-patterns"
nexus vault bundle "mcp-server-patterns"
nexus routelearn record --task "..." --predicted general --actual mcp-server-patterns
nexus timeline add --role mcp-server-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `mcp-server-patterns` | review criterion | `mcp-server-patterns` |
| `mcp` | review criterion | `mcp-server-patterns` |
| `servers` | design constraint | `mcp-server-patterns` |
| `node` | core concept to verify | `mcp-server-patterns` |
| `typescript` | review criterion | `mcp-server-patterns` |
| `sdk` | core concept to verify | `mcp-server-patterns` |
| `resources` | operational boundary | `mcp-server-patterns` |
| `prompts` | review criterion | `mcp-server-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "mcp-server-patterns" --prefix playbooks/roles
nexus vault bundle "mcp-server-patterns mcp-server-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
