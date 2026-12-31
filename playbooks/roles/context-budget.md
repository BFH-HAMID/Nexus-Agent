# context-budget

> Role ID: `context-budget` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Routes live context checks to the native Codex or Claude Code meter without scanning files, and performs a bounded static component audit only when explicitly requested. Use for context-budget requests about remaining capacity or installed context overhead. # Context Budget Use the provider's native meter for live session usage. Keep the separate, estimated installation audit behind an explicit opt-in. ## Default: Live Context Treat an invocation with no audit request as a live-context request. This includes requests for the current window, remaining capacity, headroom, token usage, or a context breakdown. For this default path: - Do not call or use tools. - Do not scan or read files. - Do not run shell commands, provider CLIs, debug logging, or MCP discovery. - Reply with only the native command and one short explanation. Route by the active harness: | Harness | Native command | Guidance | | --- | --- | --- | | Codex CLI | `/status` | Shows current token usage and remaining context capacity. Use `/statusline` and enable **Context stats** plus **Token counters** for a persistent footer meter. | | Codex app | `/status` | Shows current thread context usage and rate limits. | | Claude Code | `/context` | Shows the live context breakdown. Use `/context all` for expanded items. | | Other or unknown | None verified | State that ECC cannot read live provider state and ask which harness is active. | These commands are documented in the [Codex command reference](https://developers.openai.com/codex/cli/slash-commands) and [Claude Code command reference](https://code.claude.com/docs/en/commands). A skill cannot invoke a TUI slash command on the user's behalf. Never replace the native command with an estimated scan and never infer an audit request from phrases such as “context is heavy” or “how much is left.” ## Explicit Static Audit Run an installation/configuration audit only when the user explicitly says `--audit`, “audit installed components,” or equivalent unambiguous wording. `--verbose` changes report detail; it does not opt into an audit by itself. If the audit scope is ambiguous, ask for the harness and installation root before reading anything. Keep every audit bounded and read-only: 1. Inspect only the named plugin/install root and the named harness's known configuration files. 2. Never recursively enumerate the workspace root, home directory, provider cache, transcripts, debug logs, or unrelated worktrees. 3. Never launch a provider CLI, MCP server, or debug session to count tools. 4. Cap inventory output at 50 entries per component class. Summarize the rest. 5. Do not write temporary logs or copy configuration content into the report. Audit only the component metadata relevant to eager discovery: - agent and skill descriptions; - command descriptions when the harness discovers them eagerly; - always-loaded instruction files in the explicitly named scope; - configured MCP tool schemas when an existing bounded manifest exposes them. Full skill, agent, command, and rule bodies are generally on-demand content. Report their disk size separately from estimated eager overhead instead of adding every body to the session baseline. ## Audit Output Return a compact report containing: - harness and exact paths inspected; - estimated eager/discovery overhead by component class; - installed counts and the heaviest metadata entries; - assumptions, unavailable measurements, and up to three optimizations. Every calculated token number is an estimate of static configuration overhead, not live session context. Do not claim that an estimate is provider-reported, current, exact, or evidence of realized savings. Direct the user back to the native live-context command for current usage. ## Optional Selected-Record Diagnostic Inspect a persisted record only when the user explicitly selects that file for this diagnostic. This is separate from the default live-context request and the installation audit. For a local file diagnostic, explicitly select a stable, regular JSONL file or a snapshot you intend to inspect. Replace the example path below; this does not find or reconnect a session. The snippet prints aggregate byte counts only. It reads one line at a time, so memory use depends on the largest record; avoid very large records and actively growing files. ```sh python3 - "/path/to/selected-session.jsonl" <<'EOF' import json import sys total = attachment = other = unclassified = 0 try: with open(sys.argv[1], "rb") as source: for raw in source: size = len(raw) total += size try: record = json.loads(raw.decode("utf-8")) except (UnicodeDecodeError, json.JSONDecodeError): unclassified += size continue record_type = record.get("type") if isinstance(record, dict) else None if not isinstance(record_type, str): unclassified += size elif record_type == "attachment": attachment += size else: other += size except OSError: print("Cannot read selected JSONL file.", file=sys.stderr) raise SystemExit(1) pct = attachment * 100.0 / total if total else 0.0 print(f"persisted {total}B | attachment records {attachment}B ({pct:.1f}%) | " f"other records {other}B | unclassified {unclassified}B") EOF ``` The three categories add up to the original file bytes, including line endings and blank lines. `attachment` is an exact record-type filter, not a guarantee about a harness's current internal schema. Other records have a different string `type`; malformed JSON, invalid UTF-8, nonobject values, missing or non-string types, and blank lines are unclassified. Neither category means "conversation," and the percentage is only a share of persisted bytes. These counts do not establish active context, remaining room, token usage, billing, or what a [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: context-budget, routes, live, context, checks, native।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `context-budget`
- `routes`
- `live`
- `context`
- `checks`
- `native`
- `codex`
- `claude`
- `code`
- `meter`
- `without`
- `scanning`
- `files`
- `performs`

### Invocation

```bash
nexus ask "<task>" --role context-budget
nexus prompt --role context-budget
nexus team role context-budget
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `context-budget` | shapes design decisions in skills | test report and reviewer sign-off |
| `routes` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `live` | must be verified before promotion to production | audit log or reproducible transcript |
| `context` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `checks` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `native` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `codex` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `claude` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected context-budget, routes, live surface and its owners.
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
| G2 | safety | measured on a reproducible workload |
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

Escalate when an assumption fails verification twice.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role context-budget` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as context-budget. Review the current state of context-budget and list the top three risks ordered by task success.

Act as context-budget. Produce a reversible plan to improve routes with explicit verification commands and a rollback path.

Act as context-budget. Explain to a newcomer in Bangla and English why live matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising context-budget without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "context-budget"
nexus vault bundle "context-budget"
nexus routelearn record --task "..." --predicted general --actual context-budget
nexus timeline add --role context-budget --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `context-budget` | operational boundary | `context-budget` |
| `routes` | design constraint | `context-budget` |
| `live` | measurement surface | `context-budget` |
| `context` | core concept to verify | `context-budget` |
| `checks` | core concept to verify | `context-budget` |
| `native` | review criterion | `context-budget` |
| `codex` | core concept to verify | `context-budget` |
| `claude` | operational boundary | `context-budget` |

### Search this handbook with the local vault

```bash
nexus vault search "context-budget" --prefix playbooks/roles
nexus vault bundle "context-budget context-budget"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
