# operator-approval-loop

> Role ID: `operator-approval-loop` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Operator approval contract with internal filing notices for agent-drafted outbound messages, hashed drafts, epoch-keyed decisions, durable delivery claims and receipts, and a pre-draft baseline gate. Use when an agent drafts messages to external counterparties and a human operator must approve, reject, or steer each send before it leaves. # Operator Approval Loop An agent that talks to external counterparties should never send on its own judgment and should keep the operator informed internally. This skill defines the contract: every outbound draft is filed as an obligation, an operator decides on the exact text, and a delivery ledger proves what went out. ## When to Use - An agent drafts replies to customers, suppliers, investors, or partners in a shared channel, email, or chat, and a human must approve before send. - You need an audit trail that links each sent message to the exact draft text, the operator who approved it, and the decision time. - You have seen a stale approval release a rewritten draft, or two workers deliver the same approved message twice. - Drafts keep re-asking counterparties for facts the ledger already holds. ## How It Works ### Objects | Object | Meaning | | --- | --- | | Obligation | One thing we owe a counterparty. Status moves `drafted`, then `approved` or `rejected`, then `sent`. Carries `direction`, `counterparty`, `channel`, and an `updated_at` epoch. | | Draft | Sidecar row holding the exact draft text, a sha256 of that text, origin coordinates (platform, channel, thread, user), and priority (P0 to P3). One per obligation, replaced on re-file. | | Decision | An operator's approve or reject, recorded with the operator id, a nonce, and the draft epoch it was made against. | | Approval snapshot | Immutable text, hash, epoch and destination recorded by the already-authorized decision writer. Missing snapshots cannot grant dispatch. | | Claim | Durable reservation with a random token and state; at most one active claim per obligation. | | Delivery | Ledger row proving one send or notice for one (obligation, decision) pair. | The reference schema is in [references/approval-ledger.sql](references/approval-ledger.sql). ### Filing a draft 1. Clean inputs. Strip control characters, collapse whitespace in single-line fields, and enforce length caps (draft, summary, context, counterparty). Empty or oversized fields are refused, not truncated silently. 2. Run the baseline gate (below). It may refuse the filing. 3. Hash the draft text with sha256. The hash prefix goes into the summary so the approval panel shows which text it is approving. 4. Upsert. If an open drafted obligation already exists for the same (counterparty, channel), replace the draft sidecar and advance the obligation's `updated_at`. That advance is the epoch rotation: any decision keyed to the old epoch can no longer release the new text. Otherwise insert a new obligation with status `drafted`. 5. Route the filing receipt only to a configured, verified internal ops destination. If the origin is that internal destination, acknowledge there. Never-silent means internal reporting, not an automatic external reply. Keep draft hashes, approval status, operator identity and workflow metadata out of counterparty-visible channels. Unknown or unclassified origins stay quiet; a direct message is not automatically internal. If a verified internal destination is unavailable, retain the filing result in the internal tool result or operator surface. Never fall back to an external or unknown origin. A tool result exposed to outsiders is not an internal surface. Filing a draft does not authorize an external response. Any policy-permitted clarifying question or neutral response is a separate outbound decision, subject to the existing mention, channel, draft-only, frozen and never constraints in counterparty-channel-discipline. It must not disclose internal approval metadata. ### Baseline gate Before any draft is filed, query the current baseline for the counterparty (a temporal ledger, contract store, or CRM): - Signed or delivered contract on record: refuse the filing with the evidence and a recommendation. Asking a counterparty about specs after signing is the exact failure this gate exists to stop. - Operator override: `force_despite_signed_contract` lets the filing through and stamps `[BASELINE_OVERRIDE_SIGNED_CONTRACT]` into the draft context. - Gate service unreachable: the filing proceeds and the context is stamped `[BASELINE_CHECK_UNAVAILABLE]`. The panel sees that the guard was off. Failures never silently disable the gate. - When facts are available, attach the freshest few to the context as a `[BASELINE FACTS: ...]` digest so the draft lands with current truth. ### Deciding The approval panel lists obligations with status `drafted` and direction `we_owe_them`. Approve or reject writes a decision row carrying the draft epoch (`draft_updated_ts`) and flips the obligation status in the same transaction. A decision whose epoch does not match the current `updated_at` is stale and must not release anything. For an already-authorized approve decision, the same transaction inserts an immutable `obligation_approval_snapshots` row: decision and obligation IDs, current draft epoch, exact text and SHA-256, platform/channel/thread, and kind `draft_sent`. The decision writer must establish authorization before writing; the reference never authenticates an operator or manufactures a decision. Automatic approval policy is not enabled or expanded by the reference. Legacy decisions without snapshots require explicit reconciliation or a new approval; never backfill permission from the current mutable draft. ### Delivering The SQLite reference is [references/approval_claims.py](references/approval_claims.py). It grants dispatch permission but never calls transport. Use an existing local [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: operator-approval-loop, agent-drafted, epoch-keyed, pre-draft, operator, approval।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `operator-approval-loop`
- `agent-drafted`
- `epoch-keyed`
- `pre-draft`
- `operator`
- `approval`
- `contract`
- `internal`
- `filing`
- `notices`
- `outbound`
- `messages`
- `hashed`
- `drafts`

### Invocation

```bash
nexus ask "<task>" --role operator-approval-loop
nexus prompt --role operator-approval-loop
nexus team role operator-approval-loop
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `operator-approval-loop` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `agent-drafted` | shapes design decisions in skills | configuration diff and validation output |
| `epoch-keyed` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `pre-draft` | a common source of silent regressions when changed | configuration diff and validation output |
| `operator` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `approval` | must be verified before promotion to production | audit log or reproducible transcript |
| `contract` | a common source of silent regressions when changed | documented decision record |
| `internal` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected operator-approval-loop, agent-drafted, epoch-keyed surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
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

Escalate when an assumption fails verification twice.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role operator-approval-loop` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as operator-approval-loop. Review the current state of operator-approval-loop and list the top three risks ordered by task success.

Act as operator-approval-loop. Produce a reversible plan to improve agent-drafted with explicit verification commands and a rollback path.

Act as operator-approval-loop. Explain to a newcomer in Bangla and English why epoch-keyed matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising operator-approval-loop without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "operator-approval-loop"
nexus vault bundle "operator-approval-loop"
nexus routelearn record --task "..." --predicted general --actual operator-approval-loop
nexus timeline add --role operator-approval-loop --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `operator-approval-loop` | design constraint | `operator-approval-loop` |
| `agent-drafted` | design constraint | `operator-approval-loop` |
| `epoch-keyed` | review criterion | `operator-approval-loop` |
| `pre-draft` | design constraint | `operator-approval-loop` |
| `operator` | design constraint | `operator-approval-loop` |
| `approval` | operational boundary | `operator-approval-loop` |
| `contract` | operational boundary | `operator-approval-loop` |
| `internal` | measurement surface | `operator-approval-loop` |

### Search this handbook with the local vault

```bash
nexus vault search "operator-approval-loop" --prefix playbooks/roles
nexus vault bundle "operator-approval-loop operator-approval-loop"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
