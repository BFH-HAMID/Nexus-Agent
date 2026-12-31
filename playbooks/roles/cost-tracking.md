# cost-tracking

> Role ID: `cost-tracking` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Track and report Claude Code token usage, spending, and budgets from the local ECC cost-tracker metrics log. Use when the user asks about costs, spending, usage, tokens, budgets, or cost breakdowns by model, session, or date. # Cost Tracking Use this skill to analyze Claude Code cost and usage history from the metrics log that ECC's `stop:cost-tracker` hook writes. ## Where the data lives The tracker appends one JSON object per session-stop to `~/.claude/metrics/costs.jsonl`. Each row is a **cumulative snapshot for that session**, so to total spend you take the **latest row per `session_id`** and sum across sessions — summing every row multiply-counts. ECC also maintains internal per-session files under `~/.claude/metrics/cost-snapshots/` so runtime hooks can read the current session total without rescanning all history. Treat those files as a rebuildable cache; each snapshot stores a byte cursor so only newly appended rows are scanned. Stable reads are O(1), while updates are O(new bytes). Stale entries are pruned after 30 days or when the directory exceeds 512 sessions. Cold catch-up work is limited to 16 MiB per hook invocation, and malformed unterminated rows larger than 1 MiB are discarded with a resumable cursor. Reports and exports should continue to use `costs.jsonl`. Row schema: | Field | Meaning | | --- | --- | | `timestamp` | ISO timestamp of the snapshot | | `session_id` | Claude Code session identifier | | `transcript_path` | Path to the session transcript | | `model` | Model used | | `input_tokens` / `output_tokens` | Token counts | | `cache_write_tokens` / `cache_read_tokens` | Prompt-cache token counts | | `estimated_cost_usd` | Precomputed cumulative cost in USD for the session | Prefer `estimated_cost_usd` over hand-calculating pricing — model and cache prices change, and the tracker is the source of truth. ## When to Use - The user asks "how much have I spent?", "what did this session cost?", or "what is my token usage?" - The user mentions budgets, spending limits, overruns, or cost controls. - The user wants a cost breakdown by model, session, or date, or a CSV export. ## How It Works First verify the log exists (use `node`, not `sqlite3` — the tracker writes JSONL, and `node` is cross-platform): ```bash node -e 'const fs=require("fs"),os=require("os"),p=require("path");const f=p.join(os.homedir(),".claude","metrics","costs.jsonl");console.log(fs.existsSync(f)?"cost log found":"cost log not found: "+f)' ``` If the log is missing, do not fabricate usage data. Tell the user that cost tracking populates after the first session ends with the `stop:cost-tracker` hook enabled. ## Example — summary, by model, last 7 days ```bash node -e ' const fs=require("fs"),os=require("os"),path=require("path"); const f=path.join(os.homedir(),".claude","metrics","costs.jsonl"); if(!fs.existsSync(f)){console.log("cost log not found: "+f);process.exit(0);} const rows=fs.readFileSync(f,"utf8").split(/\r?\n/).filter(Boolean).map(l=>{try{return JSON.parse(l)}catch{return null}}).filter(Boolean); const bySession=new Map(); for(const r of rows){const k=r.session_id||r.transcript_path||r.timestamp;const p=bySession.get(k);if(!p||String(r.timestamp)>String(p.timestamp))bySession.set(k,r);} const latest=[...bySession.values()]; const cost=r=>Number(r.estimated_cost_usd)||0, day=r=>String(r.timestamp||"").slice(0,10), sum=a=>a.reduce((s,r)=>s+cost(r),0), f4=n=>"$"+n.toFixed(4); const today=new Date().toISOString().slice(0,10), yest=new Date(Date.now()-864e5).toISOString().slice(0,10); console.log("today: "+f4(sum(latest.filter(r=>day(r)===today)))+" | yesterday: "+f4(sum(latest.filter(r=>day(r)===yest)))+" | total: "+f4(sum(latest))+" ("+latest.length+" sessions)"); const m=new Map();for(const r of latest){const k=r.model||"(unknown)";m.set(k,(m.get(k)||0)+cost(r));} console.log("by model:");[...m.entries()].sort((a,b)=>b[1]-a[1]).forEach(([k,v])=>console.log(" "+f4(v)+" "+k)); ' ``` For a session drilldown or CSV export, iterate the same `latest` set (or the raw rows for CSV) and print the fields you need. ## Reporting Guidance When presenting cost data, include today's spend vs yesterday, total across all sessions, a by-model breakdown, and session count. Format sub-dollar amounts with four decimals, larger amounts with two. ## Anti-Patterns - Do not sum every row — they are cumulative per session; reduce to the latest row per `session_id` first. - Do not estimate costs from raw token counts when `estimated_cost_usd` is present. - Do not assume the log exists without checking. - Do not hard-code current model pricing in user-facing answers. - Do not recommend installing unreviewed hooks or plugins that execute arbitrary code. ## Related - `/cost-report` - Command-form report over the same metrics log. - `cost-aware-llm-pipeline` - Model-routing and budget-design patterns. - `token-budget-advisor` - Context and token-budget planning. - `strategic-compact` - Context compaction to reduce repeated token spend.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: cost-tracking, cost-tracker, track, report, claude, code।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team, agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `cost-tracking`
- `cost-tracker`
- `track`
- `report`
- `claude`
- `code`
- `token`
- `usage`
- `spending`
- `budgets`
- `local`
- `ecc`
- `metrics`
- `log`

### Invocation

```bash
nexus ask "<task>" --role cost-tracking
nexus prompt --role cost-tracking
nexus team role cost-tracking
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `cost-tracking` | a common source of silent regressions when changed | documented decision record |
| `cost-tracker` | a common source of silent regressions when changed | documented decision record |
| `track` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `report` | a common source of silent regressions when changed | documented decision record |
| `claude` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `code` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `token` | must be verified before promotion to production | test report and reviewer sign-off |
| `usage` | must be verified before promotion to production | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected cost-tracking, cost-tracker, track surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when an irreversible action is requested without approval.
Primary teams: platform-infrastructure-team, agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role cost-tracking` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as cost-tracking. Review the current state of cost-tracking and list the top three risks ordered by task success.

Act as cost-tracking. Produce a reversible plan to improve cost-tracker with explicit verification commands and a rollback path.

Act as cost-tracking. Explain to a newcomer in Bangla and English why track matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising cost-tracking without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "cost-tracking"
nexus vault bundle "cost-tracking"
nexus routelearn record --task "..." --predicted general --actual cost-tracking
nexus timeline add --role cost-tracking --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `cost-tracking` | operational boundary | `cost-tracking` |
| `cost-tracker` | operational boundary | `cost-tracking` |
| `track` | design constraint | `cost-tracking` |
| `report` | core concept to verify | `cost-tracking` |
| `claude` | operational boundary | `cost-tracking` |
| `code` | operational boundary | `cost-tracking` |
| `token` | core concept to verify | `cost-tracking` |
| `usage` | operational boundary | `cost-tracking` |

### Search this handbook with the local vault

```bash
nexus vault search "cost-tracking" --prefix playbooks/roles
nexus vault bundle "cost-tracking cost-tracking"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
