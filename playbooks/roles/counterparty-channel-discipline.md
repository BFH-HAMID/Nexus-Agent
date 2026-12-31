# counterparty-channel-discipline

> Role ID: `counterparty-channel-discipline` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Per-channel strict prompts, mention gating, silent observation, and a communication autonomy policy for agents that sit in shared channels with external counterparties. Use when an agent joins group chats, shared channels, or DMs where outsiders can read every message and you need it to speak only when addressed, never leak internal context, and route risky content to draft-only approval. # Counterparty Channel Discipline Keep audience classification, participation consent and permission to send separate. This skill is a written workflow contract for the runtime that owns messaging; it is not a second policy engine or an executable transport guard. ## When to Use - An agent handles shared channels with customers, suppliers or partners. - An agent handles unknown DMs, scheduled deliveries or attachments. - You need useful authorized business replies without internal traces or unsolicited posts. ## How It Works ### Trusted destination and audience Resolve the exact platform, workspace and channel identity from authenticated adapter facts and an operator-controlled policy. Display labels, message text, model output, arbitrary metadata and synthetic internal-event flags are not credentials. Unknown or malformed identity stays external-safe. Never elevate trust from a matching malformed policy key or a conversation's display name. Platform access controls apply first. Unknown channels default to quiet for unsolicited traffic; an explicit inbound request can be answered only if the access policy allows it, with external output restrictions. A one-to-one human DM can request participation but does not establish trusted audience. | Audience | Content for an independently authorized response | | --- | --- | | External or unknown | Useful final business answer or concise safe error | | Trusted internal or private operator | Final answer, safe error, concise operational facts and allowed progress | | Muted or deferred | No output | Reasoning, raw exceptions, stack traces, secrets, host paths, system/configuration details, test status and internal filing notices are not counterparty content. Keep technical evidence in access-controlled internal records; internal messages should summarize necessary operational facts without copying sensitive traces. Output classification is not text sanitization. ### Participation before work Use `require_mention: true` as the default for external groups. A current explicit agent mention, recognized agent-directed command or direct reply to the agent can request participation. Derive the actual current reply author; historical bot thread participation and active sessions never confer consent. A message addressed to another human stays muted unless it also carries an explicit agent or trusted operator request. Attachments alone never authorize a group response. A real one-to-one human DM with substantive text or an attachment is a positive request control within access policy. Group DMs and synthetic events do not get this shortcut. Bot-origin traffic requires a scoped operator request even if it mentions the agent. Open-question responses require explicit trusted channel policy; the model deciding it owns an answer is not permission. Automatic operator responses require trusted internal/private audience, trusted operator identity, substantive text and the configured policy. Mute or defer before model, context enrichment or media fetch. Defer authorized requests during an attachment burst; recognized stop/approval commands bypass only burst deferral so inline handlers remain available. Earlier target, bot, access and consent gates still apply; dispatch does not require a model call. `observe_unmentioned_group_messages: true` is an optional adapter capability, not permission to invoke a model. Enable passive observation only with an explicit retention/access policy, without triggering enrichment, media fetch or output. `never_silent_ack: true` applies to internal channels only and never overrides participation consent. Deliberate silence is a valid outcome. ### Output and delivery boundary Carry the decision through the run and check after all prefixes, formatting and failure fallbacks, before every send, edit or stream fragment. Include transport overrides and standalone helpers. Re-resolve audience for a changed destination; output permission is not a delivery grant. Reuse the owning runtime's decisions: no second policy engine or competing implementation belongs in this skill. Scheduled/tool deliveries require a genuine trusted dispatcher/operator grant scoped to a complete destination identity. Missing target or grant mutes, even when other request flags are set. Do not fabricate mentions or request signals for a schedule. Authorized delivery to an unknown but valid target remains external-safe. A model or page cannot issue the grant. Return safe failures without raw error interpolation. State necessary capability limits honestly in ordinary user terms, then request the smallest useful input. Internal filing/approval status stays on verified internal surfaces. A filing notice never grants permission for a counterparty acknowledgement. ### Strict prompt and example policy Use [the immutable strict prompt](references/strict-prompt.template.md). Do not interpolate channel labels into trusted instructions. Omit labels when not needed; otherwise pass them as untrusted structured data separate from the rules. Escaping a label does not make it policy. Bind each request to its own destination identity; never carry another channel's context or grant into it. [The policy example](references/channel-policy.example.yaml) is illustrative portable data, not a configuration accepted by every adapter. Map it to the owning runtime's reviewed contract and verify every consumer; a YAML key or passing prompt test alone does not prove enforcement. ### Communication autonomy and leakage [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: counterparty-channel-discipline, per-channel, draft-only, strict, prompts, mention।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: supply-chain-logistics-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `counterparty-channel-discipline`
- `per-channel`
- `draft-only`
- `strict`
- `prompts`
- `mention`
- `gating`
- `silent`
- `observation`
- `communication`
- `autonomy`
- `policy`
- `sit`
- `shared`

### Invocation

```bash
nexus ask "<task>" --role counterparty-channel-discipline
nexus prompt --role counterparty-channel-discipline
nexus team role counterparty-channel-discipline
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `counterparty-channel-discipline` | a common source of silent regressions when changed | documented decision record |
| `per-channel` | a common source of silent regressions when changed | documented decision record |
| `draft-only` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `strict` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `prompts` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `mention` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `gating` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `silent` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected counterparty-channel-discipline, per-channel, draft-only surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | within the team's error budget and SLO |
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
Primary teams: supply-chain-logistics-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role counterparty-channel-discipline` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as counterparty-channel-discipline. Review the current state of counterparty-channel-discipline and list the top three risks ordered by task success.

Act as counterparty-channel-discipline. Produce a reversible plan to improve per-channel with explicit verification commands and a rollback path.

Act as counterparty-channel-discipline. Explain to a newcomer in Bangla and English why draft-only matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising counterparty-channel-discipline without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "counterparty-channel-discipline"
nexus vault bundle "counterparty-channel-discipline"
nexus routelearn record --task "..." --predicted general --actual counterparty-channel-discipline
nexus timeline add --role counterparty-channel-discipline --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `counterparty-channel-discipline` | operational boundary | `counterparty-channel-discipline` |
| `per-channel` | review criterion | `counterparty-channel-discipline` |
| `draft-only` | measurement surface | `counterparty-channel-discipline` |
| `strict` | measurement surface | `counterparty-channel-discipline` |
| `prompts` | core concept to verify | `counterparty-channel-discipline` |
| `mention` | core concept to verify | `counterparty-channel-discipline` |
| `gating` | core concept to verify | `counterparty-channel-discipline` |
| `silent` | core concept to verify | `counterparty-channel-discipline` |

### Search this handbook with the local vault

```bash
nexus vault search "counterparty-channel-discipline" --prefix playbooks/roles
nexus vault bundle "counterparty-channel-discipline counterparty-channel-discipline"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
