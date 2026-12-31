# ecc-tools-cost-audit

> Role ID: `ecc-tools-cost-audit` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Evidence-first ECC Tools burn and billing audit workflow. Use when investigating runaway PR creation, quota bypass, premium-model leakage, duplicate jobs, or GitHub App cost spikes in the ECC Tools repo. # ECC Tools Cost Audit Use this skill when the user suspects the ECC Tools GitHub App is burning cost, over-creating PRs, bypassing usage limits, or routing free users into premium analysis paths. This is a focused operator workflow for the sibling [ECC-Tools](../../ECC-Tools) repo. It is not a generic billing skill and it is not a repo-wide code review pass. ## Skill Stack Pull these ECC-native skills into the workflow when relevant: - `autonomous-loops` for bounded multi-step audits that cross webhooks, queues, billing, and retries - `agentic-engineering` for tracing the request path into discrete, provable units - `customer-billing-ops` when repo behavior and customer-impact math must be separated cleanly - `search-first` before inventing helpers or re-implementing repo-local utilities - `security-review` when auth, usage gates, entitlements, or secrets are touched - `verification-loop` for proving rerun safety and exact post-fix state - `tdd-workflow` when the fix needs regression coverage in the worker, router, or billing paths ## When To Use - user says ECC Tools burn rate, PR recursion, over-created PRs, usage-limit bypass, or premium-model leakage - the task is in the sibling `ECC-Tools` repo and depends on webhook handlers, queue workers, usage reservation, PR creation logic, or paid-gate enforcement - a customer report says the app created too many PRs, billed incorrectly, or analyzed code without producing a usable result ## Scope Guardrails - work in the sibling `ECC-Tools` repo, not in `ECC` - start read-only unless the user clearly asked for a fix - do not mutate unrelated billing, checkout, or UI flows while tracing analysis burn - treat app-generated branches and app-generated PRs as red-flag recursion paths until proved otherwise - separate three things explicitly: - repo-side burn root cause - customer-facing billing impact - product or entitlement gaps that need backlog follow-up ## Workflow ### 1. Freeze repo scope - switch into the sibling `ECC-Tools` repo - check branch and local diff first - identify the exact surface under audit: - webhook router - queue producer - queue consumer - PR creation path - usage reservation / billing path - model routing path ### 2. Trace ingress before theorizing - inspect `src/index.*` or the main entrypoint first - map every enqueue path before suggesting a fix - confirm which GitHub events share a queue type - confirm whether push, pull_request, synchronize, comment, or manual re-run events can converge on the same expensive path ### 3. Trace the worker and side effects - inspect the queue consumer or scheduled worker that handles analysis - confirm whether a queued analysis always ends in: - PR creation - branch creation - file updates - premium model calls - usage increments - if analysis can spend tokens and then fail before output is persisted, classify it as burn-with-broken-output ### 4. Audit the high-signal burn paths #### PR multiplication - inspect PR helpers and branch naming - check dedupe, synchronize-event handling, and existing-PR reuse - if app-generated branches can re-enter analysis, treat that as a priority-0 recursion risk #### Quota bypass - inspect where quota is checked versus where usage is reserved or incremented - if quota is checked before enqueue but usage is charged only inside the worker, treat concurrent front-door passes as a real race #### Premium-model leakage - inspect model selection, tier branching, and provider routing - verify whether free or capped users can still hit premium analyzers when premium keys are present #### Retry burn - inspect retry loops, duplicate queue jobs, and deterministic failure reruns - if the same non-transient error can spend analysis repeatedly, fix that before quality improvements ### 5. Fix in burn order If the user asked for code changes, prioritize fixes in this order: 1. stop automatic PR multiplication 2. stop quota bypass 3. stop premium leakage 4. stop duplicate-job fanout and pointless retries 5. close rerun/update safety gaps Keep the pass bounded to one to three direct fixes unless the same root cause clearly spans multiple files. ### 6. Verify with the smallest proving steps - rerun only the targeted tests or integration slices that cover the changed path - verify whether the burn path is now: - blocked - deduped - downgraded to cheaper analysis - or rejected early - state the final status exactly: - changed locally - verified locally - pushed - deployed - still blocked ## High-Signal Failure Patterns ### 1. One queue type for all triggers If pushes, PR syncs, and manual audits all enqueue the same job and the worker always creates a PR, analysis equals PR spam. ### 2. Post-enqueue usage reservation If usage is checked at the front door but only incremented in the worker, concurrent requests can all pass the gate and exceed quota. ### 3. Free tier on premium path If free queued jobs can still route into Anthropic or another premium provider when keys exist, that is real spend leakage even if the user never sees the premium result. ### 4. App-generated branches re-enter the webhook If `pull_request.synchronize`, branch pushes, or comment-triggered runs fire on app-owned branches, the app can recursively analyze its own output. ### 5. Expensive work before persistence safety If the system can spend tokens and then fail on PR creation, file update, or branch collision, it is burning cost without shipping value. ## Pitfalls - do not begin with broad repo wandering; settle webhook -> queue -> worker first - do not mix customer billing inference with code-backed product truth - do not fix lower-value quality issues before the highest-burn path is contained [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: ecc-tools-cost-audit, evidence-first, premium-model, ecc, burn, billing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ecc-tools-cost-audit`
- `evidence-first`
- `premium-model`
- `ecc`
- `burn`
- `billing`
- `audit`
- `workflow`
- `investigating`
- `runaway`
- `creation`
- `quota`
- `bypass`
- `leakage`

### Invocation

```bash
nexus ask "<task>" --role ecc-tools-cost-audit
nexus prompt --role ecc-tools-cost-audit
nexus team role ecc-tools-cost-audit
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ecc-tools-cost-audit` | directly affects reliability and user-visible behaviour | documented decision record |
| `evidence-first` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `premium-model` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `ecc` | must be verified before promotion to production | documented decision record |
| `burn` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `billing` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `audit` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `workflow` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ecc-tools-cost-audit, evidence-first, premium-model surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: platform-infrastructure-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ecc-tools-cost-audit` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ecc-tools-cost-audit. Review the current state of ecc-tools-cost-audit and list the top three risks ordered by task success.

Act as ecc-tools-cost-audit. Produce a reversible plan to improve evidence-first with explicit verification commands and a rollback path.

Act as ecc-tools-cost-audit. Explain to a newcomer in Bangla and English why premium-model matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ecc-tools-cost-audit without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ecc-tools-cost-audit"
nexus vault bundle "ecc-tools-cost-audit"
nexus routelearn record --task "..." --predicted general --actual ecc-tools-cost-audit
nexus timeline add --role ecc-tools-cost-audit --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ecc-tools-cost-audit` | measurement surface | `ecc-tools-cost-audit` |
| `evidence-first` | review criterion | `ecc-tools-cost-audit` |
| `premium-model` | design constraint | `ecc-tools-cost-audit` |
| `ecc` | review criterion | `ecc-tools-cost-audit` |
| `burn` | design constraint | `ecc-tools-cost-audit` |
| `billing` | operational boundary | `ecc-tools-cost-audit` |
| `audit` | operational boundary | `ecc-tools-cost-audit` |
| `workflow` | operational boundary | `ecc-tools-cost-audit` |

### Search this handbook with the local vault

```bash
nexus vault search "ecc-tools-cost-audit" --prefix playbooks/roles
nexus vault bundle "ecc-tools-cost-audit ecc-tools-cost-audit"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
