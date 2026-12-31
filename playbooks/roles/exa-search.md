# exa-search

> Role ID: `exa-search` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Neural search via Exa MCP for web, code, and company research. Use when the user needs web search, code examples, company intel, people lookup, or AI-powered deep research with Exa's neural search engine. # Exa Search Neural search for web content, code, companies, and people via the Exa MCP server. ## When to Activate - User needs current web information or news - Searching for code examples, API docs, or technical references - Researching companies, competitors, or market players - Finding professional profiles or people in a domain - Running background research for any development task - User says "search for", "look up", "find", or "what's the latest on" ## MCP Requirement Exa MCP server must be configured. Add to `~/.claude.json`: ```json "exa-web-search": { "command": "npx", "args": ["-y", "exa-mcp-server"], "env": { "EXA_API_KEY": "YOUR_EXA_API_KEY_HERE" } } ``` Get an API key at [exa.ai](https://exa.ai). ## Core Tools ### web_search_exa General web search for current information, news, or facts. ``` web_search_exa(query: "latest AI developments 2026", numResults: 5) ``` **Parameters:** | Param | Type | Default | Notes | |-------|------|---------|-------| | `query` | string | required | Search query | | `numResults` | number | 8 | Number of results | ### web_search_advanced_exa Filtered search with domain and date constraints. ``` web_search_advanced_exa( query: "React Server Components best practices", numResults: 5, includeDomains: ["github.com", "react.dev"], startPublishedDate: "2025-01-01" ) ``` **Parameters:** | Param | Type | Default | Notes | |-------|------|---------|-------| | `query` | string | required | Search query | | `numResults` | number | 8 | Number of results | | `includeDomains` | string[] | none | Limit to specific domains | | `excludeDomains` | string[] | none | Exclude specific domains | | `startPublishedDate` | string | none | ISO date filter (start) | | `endPublishedDate` | string | none | ISO date filter (end) | ### get_code_context_exa Find code examples and documentation from GitHub, Stack Overflow, and docs sites. ``` get_code_context_exa(query: "Python asyncio patterns", tokensNum: 3000) ``` **Parameters:** | Param | Type | Default | Notes | |-------|------|---------|-------| | `query` | string | required | Code or API search query | | `tokensNum` | number | 5000 | Content tokens (1000-50000) | ### company_research_exa Research companies for business intelligence and news. ``` company_research_exa(companyName: "Anthropic", numResults: 5) ``` **Parameters:** | Param | Type | Default | Notes | |-------|------|---------|-------| | `companyName` | string | required | Company name | | `numResults` | number | 5 | Number of results | ### people_search_exa Find professional profiles and bios. ``` people_search_exa(query: "AI safety researchers at Anthropic", numResults: 5) ``` ### crawling_exa Extract full page content from a URL. ``` crawling_exa(url: "https://example.com/article", tokensNum: 5000) ``` **Parameters:** | Param | Type | Default | Notes | |-------|------|---------|-------| | `url` | string | required | URL to extract | | `tokensNum` | number | 5000 | Content tokens | ### deep_researcher_start / deep_researcher_check Start an AI research agent that runs asynchronously. ``` # Start research deep_researcher_start(query: "comprehensive analysis of AI code editors in 2026") # Check status (returns results when complete) deep_researcher_check(researchId: "<id from start>") ``` ## Usage Patterns ### Quick Lookup ``` web_search_exa(query: "Node.js 22 new features", numResults: 3) ``` ### Code Research ``` get_code_context_exa(query: "Rust error handling patterns Result type", tokensNum: 3000) ``` ### Company Due Diligence ``` company_research_exa(companyName: "Vercel", numResults: 5) web_search_advanced_exa(query: "Vercel funding valuation 2026", numResults: 3) ``` ### Technical Deep Dive ``` # Start async research deep_researcher_start(query: "WebAssembly component model status and adoption") # ... do other work ... deep_researcher_check(researchId: "<id>") ``` ## Tips - Use `web_search_exa` for broad queries, `web_search_advanced_exa` for filtered results - Lower `tokensNum` (1000-2000) for focused code snippets, higher (5000+) for comprehensive context - Combine `company_research_exa` with `web_search_advanced_exa` for thorough company analysis - Use `crawling_exa` to get full content from specific URLs found in search results - `deep_researcher_start` is best for comprehensive topics that benefit from AI synthesis ## Related Skills - `deep-research` — Full research workflow using firecrawl + exa together - `market-research` — Business-oriented research with decision frameworks

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: exa-search, ai-powered, neural, search, exa, mcp।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team, research-academic-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `exa-search`
- `ai-powered`
- `neural`
- `search`
- `exa`
- `mcp`
- `web`
- `code`
- `company`
- `research`
- `user`
- `needs`
- `examples`
- `intel`

### Invocation

```bash
nexus ask "<task>" --role exa-search
nexus prompt --role exa-search
nexus team role exa-search
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `exa-search` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `ai-powered` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `neural` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `search` | shapes design decisions in skills | audit log or reproducible transcript |
| `exa` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `mcp` | must be verified before promotion to production | configuration diff and validation output |
| `web` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `code` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected exa-search, ai-powered, neural surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: ai-ml-engineering-team, research-academic-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role exa-search` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as exa-search. Review the current state of exa-search and list the top three risks ordered by task success.

Act as exa-search. Produce a reversible plan to improve ai-powered with explicit verification commands and a rollback path.

Act as exa-search. Explain to a newcomer in Bangla and English why neural matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising exa-search without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "exa-search"
nexus vault bundle "exa-search"
nexus routelearn record --task "..." --predicted general --actual exa-search
nexus timeline add --role exa-search --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `exa-search` | operational boundary | `exa-search` |
| `ai-powered` | design constraint | `exa-search` |
| `neural` | review criterion | `exa-search` |
| `search` | measurement surface | `exa-search` |
| `exa` | operational boundary | `exa-search` |
| `mcp` | operational boundary | `exa-search` |
| `web` | measurement surface | `exa-search` |
| `code` | review criterion | `exa-search` |

### Search this handbook with the local vault

```bash
nexus vault search "exa-search" --prefix playbooks/roles
nexus vault bundle "exa-search exa-search"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
