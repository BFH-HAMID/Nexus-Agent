# laravel-plugin-discovery

> Role ID: `laravel-plugin-discovery` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Discover and evaluate Laravel packages via LaraPlugins.io MCP. Use when the user wants to find plugins, check package health, or assess Laravel/PHP compatibility. # Laravel Plugin Discovery Find, evaluate, and choose healthy Laravel packages using the LaraPlugins.io MCP server. ## When to Use - User wants to find Laravel packages for a specific feature (e.g. "auth", "permissions", "admin panel") - User asks "what package should I use for..." or "is there a Laravel package for..." - User wants to check if a package is actively maintained - User needs to verify Laravel version compatibility - User wants to assess package health before adding to a project ## MCP Requirement LaraPlugins MCP server must be configured. Add to your `~/.claude.json` mcpServers: ```json "laraplugins": { "type": "http", "url": "https://laraplugins.io/mcp/plugins" } ``` No API key required — the server is free for the Laravel community. ## MCP Tools The LaraPlugins MCP provides two primary tools: ### SearchPluginTool Search packages by keyword, health score, vendor, and version compatibility. **Parameters:** - `text_search` (string, optional): Keyword to search (e.g. "permission", "admin", "api") - `health_score` (string, optional): Filter by health band — `Healthy`, `Medium`, `Unhealthy`, or `Unrated` - `laravel_compatibility` (string, optional): Filter by Laravel version — `"5"`, `"6"`, `"7"`, `"8"`, `"9"`, `"10"`, `"11"`, `"12"`, `"13"` - `php_compatibility` (string, optional): Filter by PHP version — `"7.4"`, `"8.0"`, `"8.1"`, `"8.2"`, `"8.3"`, `"8.4"`, `"8.5"` - `vendor_filter` (string, optional): Filter by vendor name (e.g. "spatie", "laravel") - `page` (number, optional): Page number for pagination ### GetPluginDetailsTool Fetch detailed metrics, readme content, and version history for a specific package. **Parameters:** - `package` (string, required): Full Composer package name (e.g. "spatie/laravel-permission") - `include_versions` (boolean, optional): Include version history in response --- ## How It Works ### Finding Packages When the user wants to discover packages for a feature: 1. Use `SearchPluginTool` with relevant keywords 2. Apply filters for health score, Laravel version, or PHP version 3. Review the results with package names, descriptions, and health indicators ### Evaluating Packages When the user wants to assess a specific package: 1. Use `GetPluginDetailsTool` with the package name 2. Review health score, last updated date, Laravel version support 3. Check vendor reputation and risk indicators ### Checking Compatibility When the user needs Laravel or PHP version compatibility: 1. Search with `laravel_compatibility` filter set to their version 2. Or get details on a specific package to see its supported versions --- ## Examples ### Example: Find Authentication Packages ``` SearchPluginTool({ text_search: "authentication", health_score: "Healthy" }) ``` Returns packages matching "authentication" with healthy status: - spatie/laravel-permission - laravel/breeze - laravel/passport - etc. ### Example: Find Laravel 12 Compatible Packages ``` SearchPluginTool({ text_search: "admin panel", laravel_compatibility: "12" }) ``` Returns packages compatible with Laravel 12. ### Example: Get Package Details ``` GetPluginDetailsTool({ package: "spatie/laravel-permission", include_versions: true }) ``` Returns: - Health score and last activity - Laravel/PHP version support - Vendor reputation (risk score) - Version history - Brief description ### Example: Find Packages by Vendor ``` SearchPluginTool({ vendor_filter: "spatie", health_score: "Healthy" }) ``` Returns all healthy packages from vendor "spatie". --- ## Filtering Best Practices ### By Health Score | Health Band | Meaning | |-------------|---------| | `Healthy` | Active maintenance, recent updates | | `Medium` | Occasional updates, may need attention | | `Unhealthy` | Abandoned or infrequently maintained | | `Unrated` | Not yet assessed | **Recommendation**: Prefer `Healthy` packages for production applications. ### By Laravel Version | Version | Notes | |---------|-------| | `13` | Latest Laravel | | `12` | Current stable | | `11` | Still widely used | | `10` | Legacy but common | | `5`-`9` | Deprecated | **Recommendation**: Match the target project's Laravel version. ### Combining Filters ```typescript // Find healthy, Laravel 12 compatible packages for permissions SearchPluginTool({ text_search: "permission", health_score: "Healthy", laravel_compatibility: "12" }) ``` --- ## Response Interpretation ### Search Results Each result includes: - Package name (e.g. `spatie/laravel-permission`) - Brief description - Health status indicator - Laravel version support badges ### Package Details The detailed response includes: - **Health Score**: Numeric or band indicator - **Last Activity**: When the package was last updated - **Laravel Support**: Version compatibility matrix - **PHP Support**: PHP version compatibility - **Risk Score**: Vendor trust indicators - **Version History**: Recent release timeline --- ## Common Use Cases | Scenario | Recommended Approach | |----------|---------------------| | "What package for auth?" | Search "auth" with healthy filter | | "Is spatie/package still maintained?" | Get details, check health score | | "Need Laravel 12 packages" | Search with laravel_compatibility: "12" | | "Find admin panel packages" | Search "admin panel", review results | | "Check vendor reputation" | Search by vendor, check details | --- ## Best Practices 1. **Always filter by health** — Use `health_score: "Healthy"` for production projects 2. **Match Laravel version** — Always check `laravel_compatibility` matches the target project 3. **Check vendor reputation** — Prefer packages from known vendors (spatie, laravel, etc.) 4. **Review before recommending** — Use GetPluginDetailsTool for a comprehensive assessment [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: laravel-plugin-discovery, laraplugins.io, discover, evaluate, laravel, packages।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: cms-web-platform-team, php-laravel-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `laravel-plugin-discovery`
- `laraplugins.io`
- `discover`
- `evaluate`
- `laravel`
- `packages`
- `mcp`
- `user`
- `wants`
- `find`
- `plugins`
- `check`
- `package`
- `health`

### Invocation

```bash
nexus ask "<task>" --role laravel-plugin-discovery
nexus prompt --role laravel-plugin-discovery
nexus team role laravel-plugin-discovery
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `laravel-plugin-discovery` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `laraplugins.io` | provides a measurable signal for acceptance criteria | documented decision record |
| `discover` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `evaluate` | must be verified before promotion to production | configuration diff and validation output |
| `laravel` | shapes design decisions in skills | audit log or reproducible transcript |
| `packages` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `mcp` | a common source of silent regressions when changed | documented decision record |
| `user` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected laravel-plugin-discovery, laraplugins.io, discover surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | documented with a pass/fail artefact |
| G3 | clarity | no regression versus the established baseline |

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
Primary teams: cms-web-platform-team, php-laravel-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role laravel-plugin-discovery` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as laravel-plugin-discovery. Review the current state of laravel-plugin-discovery and list the top three risks ordered by task success.

Act as laravel-plugin-discovery. Produce a reversible plan to improve laraplugins.io with explicit verification commands and a rollback path.

Act as laravel-plugin-discovery. Explain to a newcomer in Bangla and English why discover matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising laravel-plugin-discovery without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "laravel-plugin-discovery"
nexus vault bundle "laravel-plugin-discovery"
nexus routelearn record --task "..." --predicted general --actual laravel-plugin-discovery
nexus timeline add --role laravel-plugin-discovery --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `laravel-plugin-discovery` | review criterion | `laravel-plugin-discovery` |
| `laraplugins.io` | measurement surface | `laravel-plugin-discovery` |
| `discover` | review criterion | `laravel-plugin-discovery` |
| `evaluate` | design constraint | `laravel-plugin-discovery` |
| `laravel` | review criterion | `laravel-plugin-discovery` |
| `packages` | measurement surface | `laravel-plugin-discovery` |
| `mcp` | core concept to verify | `laravel-plugin-discovery` |
| `user` | core concept to verify | `laravel-plugin-discovery` |

### Search this handbook with the local vault

```bash
nexus vault search "laravel-plugin-discovery" --prefix playbooks/roles
nexus vault bundle "laravel-plugin-discovery laravel-plugin-discovery"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
