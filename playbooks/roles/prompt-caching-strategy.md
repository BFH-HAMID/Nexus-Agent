# prompt-caching-strategy

> Role ID: `prompt-caching-strategy` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Optimize LLM prompt caching hit rate to reduce API costs and improve latency. Analyzes prompt structure, identifies cacheable vs non-cacheable content, and recommends restructuring to maximize cache reuse. TRIGGER when: user says "prompt cache", "cache hit rate", "reduce LLM cost", "optimize token usage", "cheaper LLM calls", or asks about prompt caching strategies for OpenAI/Anthropic/other provi [... truncated on import] # Prompt Caching Strategy Arrange reusable prompt content to improve cache reuse, then measure input cost and latency. Savings depend on model, platform, cache eligibility, writes, retention, reuse and output volume. Runtime cache hits and savings for this skill are **unmeasured**; the examples below validate arithmetic without provider calls. ## When to Activate Use for repeated API requests that share authorized instructions, tools or reference material. First identify the exact provider endpoint, model, service tier and caching mode. Consult its current documentation before selecting rates, minimum prefix length or retention. Caching does not reduce context-window use. ## How It Works ### Preserve a stable prefix Keep reusable instructions, tool schemas and examples stable; place changing questions, timestamps and retrieved results after that content where the API allows. Respect the provider's serialization order: Claude uses tools, system, then messages. Matching prefixes need identical content, including tool schemas and relevant request settings. A changed prefix can prevent reuse from that point. A dynamic suffix may itself be cached later if reused unchanged. ```text Reusable prefix: approved tools, instructions, stable examples/reference Changing suffix: current question, fresh retrieval results, request metadata ``` Choose only relevant context. Padding prompts or broadening access just to meet an eligibility threshold needs its own cost and quality justification. ### Preserve user and workspace boundaries Authorize content access before cache lookup or reuse. Scope application-managed cache handles and accounting keys to the approved user, workspace, provider account, model and content revision. Share only material explicitly approved for that scope. A cache key is a routing/accounting hint, not an authorization gate or a sandbox. Provider cache isolation does not replace application access checks. Invalidate application references when permissions or content change; follow provider retention/deletion controls. Avoid logging private prompt contents. Context selection, capabilities, sandbox enforcement and evidence remain independent of cache optimization. ## Provider Requirements and Usage Evidence The linked documentation is authoritative; endpoint and SDK versions can expose different usage field names. Record that version alongside counters. | Provider | Requirements to verify | Counters to record | | --- | --- | --- | | OpenAI | Model-specific automatic/explicit modes, minimum length, retention and write/read prices; earlier and newer models differ | Responses `usage.input_tokens_details.cached_tokens` and, when present, `cache_write_tokens`; input and output totals. Chat Completions uses `prompt_tokens_details.cached_tokens` | | Claude | Supported platform, model minimum, `cache_control` support and TTL; cache writes may cost more than ordinary input | `input_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, `output_tokens`; split writes by TTL when rates differ | | Gemini | Model minimum and API: Interactions supports implicit caching; explicit cache objects require GenerateContent | Interactions `usage.total_cached_tokens`; GenerateContent `usage_metadata` cache/input/output counters plus explicit-cache token count and retained duration | Use [OpenAI's prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) and [pricing](https://developers.openai.com/api/docs/pricing/) for the selected model. For Chat Completions, check the [usage schema](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create). Derive ordinary input from the total minus cached reads and any separately reported writes; do not count the same tokens twice. Use [Claude's prompt caching guide](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) for current model/platform limits and TTL rates. Its `input_tokens` counts ordinary input separately from cache reads and writes. A short prefix can produce zero cache counters even when marked for caching. Do not assume every Claude model or hosted platform uses the same minimum or read price. Use [Gemini's caching guide](https://ai.google.dev/gemini-api/docs/caching), [GenerateContent caching guide](https://ai.google.dev/gemini-api/docs/generate-content/caching) and [pricing](https://ai.google.dev/gemini-api/docs/pricing). Explicit-cache storage is charged by token count and retained duration, separately from reads, ordinary input and output. Implicit hits are not guaranteed. Verify billing categories for the chosen endpoint rather than copying another provider's rates. ## Cost Comparison Calculator Normalize actual usage into nonoverlapping categories and use prices in the same currency per million tokens. Split write categories when TTL, modality, tier or model prices differ. Storage uses million-token-hours; other applicable charges such as tools and grounding need their own lines. Include all warmup, miss, expiration, refresh and retry requests in the measured period. ```text baseline = (ordinary + written + read) * ordinary_input_rate / 1e6 + output * output_rate / 1e6 actual = ordinary * ordinary_input_rate / 1e6 + written * cache_write_rate / 1e6 + read * cache_read_rate / 1e6 + output * output_rate / 1e6 + storage_token_hours * storage_rate / 1e6 savings = baseline - actual ``` This counterfactual holds prompt and output volumes fixed. For explicit-cache [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: prompt-caching-strategy, non-cacheable, optimize, prompt, caching, hit।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `prompt-caching-strategy`
- `non-cacheable`
- `optimize`
- `prompt`
- `caching`
- `hit`
- `rate`
- `reduce`
- `api`
- `costs`
- `improve`
- `latency`
- `analyzes`
- `structure`

### Invocation

```bash
nexus ask "<task>" --role prompt-caching-strategy
nexus prompt --role prompt-caching-strategy
nexus team role prompt-caching-strategy
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `prompt-caching-strategy` | a common source of silent regressions when changed | documented decision record |
| `non-cacheable` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `optimize` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `prompt` | shapes design decisions in skills | test report and reviewer sign-off |
| `caching` | shapes design decisions in skills | audit log or reproducible transcript |
| `hit` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `rate` | must be verified before promotion to production | test report and reviewer sign-off |
| `reduce` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected prompt-caching-strategy, non-cacheable, optimize surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | within the team's error budget and SLO |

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
| Root cause crosses domain boundaries | `nexus teams role prompt-caching-strategy` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as prompt-caching-strategy. Review the current state of prompt-caching-strategy and list the top three risks ordered by task success.

Act as prompt-caching-strategy. Produce a reversible plan to improve non-cacheable with explicit verification commands and a rollback path.

Act as prompt-caching-strategy. Explain to a newcomer in Bangla and English why optimize matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising prompt-caching-strategy without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "prompt-caching-strategy"
nexus vault bundle "prompt-caching-strategy"
nexus routelearn record --task "..." --predicted general --actual prompt-caching-strategy
nexus timeline add --role prompt-caching-strategy --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `prompt-caching-strategy` | review criterion | `prompt-caching-strategy` |
| `non-cacheable` | measurement surface | `prompt-caching-strategy` |
| `optimize` | measurement surface | `prompt-caching-strategy` |
| `prompt` | core concept to verify | `prompt-caching-strategy` |
| `caching` | core concept to verify | `prompt-caching-strategy` |
| `hit` | review criterion | `prompt-caching-strategy` |
| `rate` | operational boundary | `prompt-caching-strategy` |
| `reduce` | core concept to verify | `prompt-caching-strategy` |

### Search this handbook with the local vault

```bash
nexus vault search "prompt-caching-strategy" --prefix playbooks/roles
nexus vault bundle "prompt-caching-strategy prompt-caching-strategy"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
