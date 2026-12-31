# knowledge-ops

> Role ID: `knowledge-ops` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Knowledge base management, ingestion, sync, and retrieval across multiple storage layers (local files, MCP memory, vector stores, Git repos). Use when the user wants to save, organize, sync, deduplicate, or search across their knowledge systems. # Knowledge Operations Manage a multi-layered knowledge system for ingesting, organizing, syncing, and retrieving knowledge across multiple stores. Prefer the live workspace model: - code work lives in the real cloned repos - active execution context lives in GitHub, Linear, and repo-local working-context files - broader human-facing notes can live in a non-repo context/archive folder - durable cross-machine memory belongs in the knowledge base, not in a shadow repo workspace ## When to Activate - User wants to save information to their knowledge base - Ingesting documents, conversations, or data into structured storage - Syncing knowledge across systems (local files, MCP memory, Supabase, Git repos) - Deduplicating or organizing existing knowledge - User says "save this to KB", "sync knowledge", "what do I know about X", "ingest this", "update the knowledge base" - Any knowledge management task beyond simple memory recall ## Knowledge Architecture ### Layer 1: Active execution truth - **Sources:** GitHub issues, PRs, discussions, release notes, Linear issues/projects/docs - **Use for:** the current operational state of the work - **Rule:** if something affects an active engineering plan, roadmap, rollout, or release, prefer putting it here first ### Layer 2: Claude Code Memory (Quick Access) - **Path:** `~/.claude/projects/*/memory/` - **Format:** Markdown files with frontmatter - **Types:** user preferences, feedback, project context, reference - **Use for:** quick-access context that persists across conversations - **Automatically loaded at session start** ### Layer 3: MCP Memory Server (Structured Knowledge Graph) - **Access:** MCP memory tools (create_entities, create_relations, add_observations, search_nodes) - **Use for:** Semantic search across all stored memories, relationship mapping - **Cross-session persistence with queryable graph structure** ### Layer 4: Knowledge base repo / durable document store - **Use for:** curated durable notes, session exports, synthesized research, operator memory, long-form docs - **Rule:** this is the preferred durable store for cross-machine context when the content is not repo-owned code ### Layer 5: External Data Store (Supabase, PostgreSQL, etc.) - **Use for:** Structured data, large document storage, full-text search - **Good for:** Documents too large for memory files, data needing SQL queries ### Layer 6: Local context/archive folder - **Use for:** human-facing notes, archived gameplans, local media organization, temporary non-code docs - **Rule:** writable for information storage, but not a shadow code workspace - **Do not use for:** active code changes or repo truth that should live upstream ## Ingestion Workflow When new knowledge needs to be captured: ### 1. Classify What type of knowledge is it? - Business decision -> memory file (project type) + MCP memory - Active roadmap / release / implementation state -> GitHub + Linear first - Personal preference -> memory file (user/feedback type) - Reference info -> memory file (reference type) + MCP memory - Large document -> external data store + summary in memory - Conversation/session -> knowledge base repo + short summary in memory ### 2. Deduplicate Check if this knowledge already exists: - Search memory files for existing entries - Query MCP memory with relevant terms - Check whether the information already exists in GitHub or Linear before creating another local note - Do not create duplicates. Update existing entries instead. ### 3. Store Write to appropriate layer(s): - Always update Claude Code memory for quick access - Use MCP memory for semantic searchability and relationship mapping - Update GitHub / Linear first when the information changes live project truth - Commit to the knowledge base repo for durable long-form additions ### 4. Index Update any relevant indexes or summary files. ## Sync Operations ### Conversation Sync Periodically sync conversation history into the knowledge base: - Sources: Claude session files, Codex sessions, other agent sessions - Destination: knowledge base repo - Generate a session index for quick browsing - Commit and push ### Workspace State Sync Mirror important workspace configuration and scripts to the knowledge base: - Generate directory maps - Redact sensitive config before committing - Track changes over time - Do not treat the knowledge base or archive folder as the live code workspace ### GitHub / Linear Sync When the information affects active execution: - update the relevant GitHub issue, PR, discussion, release notes, or roadmap thread - attach supporting docs to Linear when the work needs durable planning context - only mirror a local note afterwards if it still adds value ### Cross-Source Knowledge Sync Pull knowledge from multiple sources into one place: - Claude/ChatGPT/Grok conversation exports - Browser bookmarks - GitHub activity events - Write status summary, commit and push ## Memory Patterns ``` # Short-term: current session context Use TodoWrite for in-session task tracking # Medium-term: project memory files Write to ~/.claude/projects/*/memory/ for cross-session recall # Long-term: GitHub / Linear / KB Put active execution truth in GitHub + Linear Put durable synthesized context in the knowledge base repo # Semantic layer: MCP knowledge graph Use mcp__memory__create_entities for permanent structured data Use mcp__memory__create_relations for relationship mapping Use mcp__memory__add_observations for new facts about known entities Use mcp__memory__search_nodes to find existing knowledge ``` ## Best Practices - Keep memory files concise. Archive old data rather than letting files grow unbounded. [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: knowledge-ops, knowledge, base, management, ingestion, sync।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: communication-workspace-ops-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `knowledge-ops`
- `knowledge`
- `base`
- `management`
- `ingestion`
- `sync`
- `retrieval`
- `across`
- `multiple`
- `storage`
- `layers`
- `local`
- `files`
- `mcp`

### Invocation

```bash
nexus ask "<task>" --role knowledge-ops
nexus prompt --role knowledge-ops
nexus team role knowledge-ops
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `knowledge-ops` | must be verified before promotion to production | documented decision record |
| `knowledge` | a common source of silent regressions when changed | documented decision record |
| `base` | shapes design decisions in skills | configuration diff and validation output |
| `management` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `ingestion` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `sync` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `retrieval` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `across` | provides a measurable signal for acceptance criteria | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected knowledge-ops, knowledge, base surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: communication-workspace-ops-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role knowledge-ops` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as knowledge-ops. Review the current state of knowledge-ops and list the top three risks ordered by task success.

Act as knowledge-ops. Produce a reversible plan to improve knowledge with explicit verification commands and a rollback path.

Act as knowledge-ops. Explain to a newcomer in Bangla and English why base matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising knowledge-ops without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "knowledge-ops"
nexus vault bundle "knowledge-ops"
nexus routelearn record --task "..." --predicted general --actual knowledge-ops
nexus timeline add --role knowledge-ops --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `knowledge-ops` | design constraint | `knowledge-ops` |
| `knowledge` | operational boundary | `knowledge-ops` |
| `base` | core concept to verify | `knowledge-ops` |
| `management` | measurement surface | `knowledge-ops` |
| `ingestion` | core concept to verify | `knowledge-ops` |
| `sync` | operational boundary | `knowledge-ops` |
| `retrieval` | core concept to verify | `knowledge-ops` |
| `across` | core concept to verify | `knowledge-ops` |

### Search this handbook with the local vault

```bash
nexus vault search "knowledge-ops" --prefix playbooks/roles
nexus vault bundle "knowledge-ops knowledge-ops"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
