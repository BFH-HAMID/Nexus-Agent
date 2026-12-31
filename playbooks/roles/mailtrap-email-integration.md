# mailtrap-email-integration

> Role ID: `mailtrap-email-integration` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Guides agents through integrating transactional email sending via Mailtrap's Email API, including sandbox testing, domain verification, and API authentication. Use when implementing email-sending features, debugging delivery issues, or setting up safe dev/staging email testing. # Mailtrap Email Integration Patterns for adding transactional email sending to an application using Mailtrap's Email API and Sandbox, covering authentication, environment separation, and common delivery pitfalls. ## When to Activate - Implementing a "send email" feature (signup confirmation, password reset, notifications, receipts) - Debugging why emails aren't arriving in dev/staging - Setting up a project's first email-sending integration - Reviewing code that calls an email API directly without sandbox separation ## Core Concepts **Sandbox vs. Production separation.** Mailtrap provides a Sandbox API that captures emails without delivering them, used for dev/staging so test emails never reach real inboxes. Production sending uses a separate, verified-domain endpoint. Never point a dev environment at the production sending endpoint. **Authentication.** Requests use a Bearer token in the `Authorization` header. Tokens are scoped per project; sandbox and production typically use different tokens. **Domain verification.** Production sending requires verifying a sending domain via DNS records (SPF, DKIM, DMARC) before Mailtrap will deliver to real recipients. Skipping this causes silent delivery failures or spam-folder placement. ## Code Examples ```typescript // Sending via Mailtrap's Email API (production) async function sendEmail(to: string, subject: string, html: string) { const response = await fetch("https://send.api.mailtrap.io/api/send", { method: "POST", headers: { "Authorization": `Bearer ${process.env.MAILTRAP_API_TOKEN}`, "Content-Type": "application/json", }, body: JSON.stringify({ from: { email: "no-reply@yourverifieddomain.com", name: "Your App" }, to: [{ email: to }], subject, html, }), }); if (!response.ok) { throw new Error(`Email send failed: ${response.status}`); } return response.json(); } ``` ```typescript // Same call, routed to Sandbox in non-production environments const MAILTRAP_ENDPOINT = process.env.NODE_ENV === "production" ? "https://send.api.mailtrap.io/api/send" : `https://sandbox.api.mailtrap.io/api/send/${process.env.MAILTRAP_INBOX_ID}`; ``` ## Anti-Patterns | Anti-Pattern | Why It's a Problem | Instead | | --- | --- | --- | | Using the production sending endpoint in dev/test | Real test emails reach real inboxes, risking spam complaints and leaked test data | Route non-production environments to the Sandbox endpoint | | Hardcoding API tokens in source | Credential leak risk if committed to version control | Load tokens from environment variables / secrets manager | | Sending before domain verification completes | Emails silently fail or land in spam | Verify SPF/DKIM/DMARC records before enabling production sending | | No retry/error handling on send failures | Silent notification failures (e.g., user never gets password reset email) | Check response status, log failures, surface actionable errors | ## Best Practices - Keep sandbox and production tokens in separate environment variables, never share one token across environments - Verify sending domain DNS records before any production launch involving email - Log delivery failures with enough context to debug (recipient, template, timestamp, response code) - Treat email sending as a fallible network call: wrap in try/catch, never assume success ## Related Skills `api-and-interface-design`, `security-and-hardening`, `ci-cd-and-automation`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: mailtrap-email-integration, email-sending, guides, through, integrating, transactional।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: communication-workspace-ops-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `mailtrap-email-integration`
- `email-sending`
- `guides`
- `through`
- `integrating`
- `transactional`
- `email`
- `sending`
- `mailtrap`
- `api`
- `including`
- `sandbox`
- `testing`
- `domain`

### Invocation

```bash
nexus ask "<task>" --role mailtrap-email-integration
nexus prompt --role mailtrap-email-integration
nexus team role mailtrap-email-integration
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `mailtrap-email-integration` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `email-sending` | must be verified before promotion to production | audit log or reproducible transcript |
| `guides` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `through` | must be verified before promotion to production | test report and reviewer sign-off |
| `integrating` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `transactional` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `email` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `sending` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected mailtrap-email-integration, email-sending, guides surface and its owners.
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: communication-workspace-ops-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role mailtrap-email-integration` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as mailtrap-email-integration. Review the current state of mailtrap-email-integration and list the top three risks ordered by task success.

Act as mailtrap-email-integration. Produce a reversible plan to improve email-sending with explicit verification commands and a rollback path.

Act as mailtrap-email-integration. Explain to a newcomer in Bangla and English why guides matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising mailtrap-email-integration without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "mailtrap-email-integration"
nexus vault bundle "mailtrap-email-integration"
nexus routelearn record --task "..." --predicted general --actual mailtrap-email-integration
nexus timeline add --role mailtrap-email-integration --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `mailtrap-email-integration` | design constraint | `mailtrap-email-integration` |
| `email-sending` | core concept to verify | `mailtrap-email-integration` |
| `guides` | design constraint | `mailtrap-email-integration` |
| `through` | review criterion | `mailtrap-email-integration` |
| `integrating` | design constraint | `mailtrap-email-integration` |
| `transactional` | operational boundary | `mailtrap-email-integration` |
| `email` | review criterion | `mailtrap-email-integration` |
| `sending` | measurement surface | `mailtrap-email-integration` |

### Search this handbook with the local vault

```bash
nexus vault search "mailtrap-email-integration" --prefix playbooks/roles
nexus vault bundle "mailtrap-email-integration mailtrap-email-integration"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
