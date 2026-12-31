# hipaa-compliance

> Role ID: `hipaa-compliance` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

HIPAA-specific entrypoint for healthcare privacy and security work. Use when a task is explicitly framed around HIPAA, PHI handling, covered entities, BAAs, breach posture, or US healthcare compliance requirements. # HIPAA Compliance Use this as the HIPAA-specific entrypoint when a task is clearly about US healthcare compliance. This skill intentionally stays thin and canonical: - `healthcare-phi-compliance` remains the primary implementation skill for PHI/PII handling, data classification, audit logging, encryption, and leak prevention. - `healthcare-reviewer` remains the specialized reviewer when code, architecture, or product behavior needs a healthcare-aware second pass. - `security-review` still applies for general auth, input-handling, secrets, API, and deployment hardening. ## When to Use - The request explicitly mentions HIPAA, PHI, covered entities, business associates, or BAAs - Building or reviewing US healthcare software that stores, processes, exports, or transmits PHI - Assessing whether logging, analytics, LLM prompts, storage, or support workflows create HIPAA exposure - Designing patient-facing or clinician-facing systems where minimum necessary access and auditability matter ## How It Works Treat HIPAA as an overlay on top of the broader healthcare privacy skill: 1. Start with `healthcare-phi-compliance` for the concrete implementation rules. 2. Apply HIPAA-specific decision gates: - Is this data PHI? - Is this actor a covered entity or business associate? - Does a vendor or model provider require a BAA before touching the data? - Is access limited to the minimum necessary scope? - Are read/write/export events auditable? 3. Escalate to `healthcare-reviewer` if the task affects patient safety, clinical workflows, or regulated production architecture. ## HIPAA-Specific Guardrails - Never place PHI in logs, analytics events, crash reports, prompts, or client-visible error strings. - Never expose PHI in URLs, browser storage, screenshots, or copied example payloads. - Require authenticated access, scoped authorization, and audit trails for PHI reads and writes. - Treat third-party SaaS, observability, support tooling, and LLM providers as blocked-by-default until BAA status and data boundaries are clear. - Follow minimum necessary access: the right user should only see the smallest PHI slice needed for the task. - Prefer opaque internal IDs over names, MRNs, phone numbers, addresses, or other identifiers. ## Examples ### Example 1: Product request framed as HIPAA User request: > Add AI-generated visit summaries to our clinician dashboard. We serve US clinics and need to stay HIPAA compliant. Response pattern: - Activate `hipaa-compliance` - Use `healthcare-phi-compliance` to review PHI movement, logging, storage, and prompt boundaries - Verify whether the summarization provider is covered by a BAA before any PHI is sent - Escalate to `healthcare-reviewer` if the summaries influence clinical decisions ### Example 2: Vendor/tooling decision User request: > Can we send support transcripts and patient messages into our analytics stack? Response pattern: - Assume those messages may contain PHI - Block the design unless the analytics vendor is approved for HIPAA-bound workloads and the data path is minimized - Require redaction or a non-PHI event model when possible ## Related Skills - `healthcare-phi-compliance` - `healthcare-reviewer` - `healthcare-emr-patterns` - `healthcare-eval-harness` - `security-review`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: hipaa-compliance, hipaa-specific, entrypoint, healthcare, privacy, security।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: legal-compliance-team, healthcare-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `hipaa-compliance`
- `hipaa-specific`
- `entrypoint`
- `healthcare`
- `privacy`
- `security`
- `work`
- `task`
- `explicitly`
- `framed`
- `around`
- `hipaa`
- `phi`
- `handling`

### Invocation

```bash
nexus ask "<task>" --role hipaa-compliance
nexus prompt --role hipaa-compliance
nexus team role hipaa-compliance
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `hipaa-compliance` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `hipaa-specific` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `entrypoint` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `healthcare` | a common source of silent regressions when changed | configuration diff and validation output |
| `privacy` | must be verified before promotion to production | audit log or reproducible transcript |
| `security` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `work` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `task` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected hipaa-compliance, hipaa-specific, entrypoint surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | verified both in CI and on a realistic sample |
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
Primary teams: legal-compliance-team, healthcare-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role hipaa-compliance` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as hipaa-compliance. Review the current state of hipaa-compliance and list the top three risks ordered by task success.

Act as hipaa-compliance. Produce a reversible plan to improve hipaa-specific with explicit verification commands and a rollback path.

Act as hipaa-compliance. Explain to a newcomer in Bangla and English why entrypoint matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising hipaa-compliance without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "hipaa-compliance"
nexus vault bundle "hipaa-compliance"
nexus routelearn record --task "..." --predicted general --actual hipaa-compliance
nexus timeline add --role hipaa-compliance --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `hipaa-compliance` | operational boundary | `hipaa-compliance` |
| `hipaa-specific` | measurement surface | `hipaa-compliance` |
| `entrypoint` | review criterion | `hipaa-compliance` |
| `healthcare` | design constraint | `hipaa-compliance` |
| `privacy` | operational boundary | `hipaa-compliance` |
| `security` | core concept to verify | `hipaa-compliance` |
| `work` | review criterion | `hipaa-compliance` |
| `task` | operational boundary | `hipaa-compliance` |

### Search this handbook with the local vault

```bash
nexus vault search "hipaa-compliance" --prefix playbooks/roles
nexus vault bundle "hipaa-compliance hipaa-compliance"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
