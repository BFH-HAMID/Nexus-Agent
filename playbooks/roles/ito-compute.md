# ito-compute

> Role ID: `ito-compute` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Query live GPU inventory, submit an authenticated Itô fixed-rate RFQ, inspect RFQ or procurement status, revoke device credentials, and run explicitly gated node qualification through the separately installed canonical CLI. Use when a user asks to find H100/H200 capacity, request a fixed compute rate, check Itô compute status, validate GPU nodes, revoke Itô access, or rent or purchase GPU compute [... truncated on import] # Itô Compute Use the canonical Itô compute CLI or MCP server. ECC does not implement a parallel client, local simulation, reservation, workload runner, or inference server. ECC itself does no browser automation. ## Install the canonical local package `ito-compute-cli` is currently unpublished. Build it from its canonical repository instead of using `npx`, `npm exec`, or an unverified package: ```sh git clone https://github.com/Ito-Markets/ito-cloud-runtime.git cd ito-cloud-runtime/cli/ito-compute-cli npm ci npm run check ``` Set `ECC_ITO_CLI_EXECUTABLE` to the explicit absolute built entry: ```text /absolute/path/to/ito-cloud-runtime/cli/ito-compute-cli/dist/bin/ito.js ``` ECC never discovers this credential-bearing client through `PATH`. `ecc ito login` performs device authorization and never inherits `ITO_API_KEY`. The validation-only `auth`, plus `find` and `status`, forward `ITO_API_KEY` directly when configured; `ITO_AUTH_MODE=legacy` is not required. Never put a key or token in arguments, tracked files, MCP results, logs, or chat. ## CLI workflow 1. Run `ecc ito login` before the first operation. ECC delegates this to the canonical CLI's device authorization, which opens the Itô verification page by default and persists a device token in macOS Keychain. Use `ecc ito login --no-browser` to suppress the page handoff. ECC itself does no browser automation. If the originating agent cannot complete the signed-in browser step, hand the exact command to the user; after approval finishes, return to the originating task and continue with `ecc ito auth`. Device tokens use macOS Keychain by default. File-token fallback is explicit and its directory and token file must remain owner-only (0700 and 0600). 2. Run `ecc ito auth` to validate existing credentials; it never starts login and rejects `--no-browser`. 3. Before `ecc ito find`, obtain explicit buyer authority to submit an RFQ. - Require `gpu`, `count`, whole `days`, `max-rate`, `nodes`, `gpus-per-node`, `storage-tb`, `start-window`, `form-factor`, `contract-type`, `fabric`, `region`, and the split-fill decision. - Require `count == nodes * gpus-per-node`; never derive topology. - Use `any` only when the buyer explicitly accepts any fabric or region. - Omitted `--allow-split` means false. 4. Run the live RFQ command: ```sh ecc ito find \ --gpu h200 \ --count 8 \ --nodes 1 \ --gpus-per-node 8 \ --days 30 \ --storage-tb 1 \ --start-window 2099-08-15 \ --max-rate 3.00 \ --form-factor bare_metal \ --contract-type reservation \ --fabric infiniband \ --region us-east-1 ``` 5. Run `ecc ito status` to inspect RFQs and procurement orders. After an ambiguous transport failure, check status before repeating `find`. 6. When a quote is ready and the buyer explicitly approves, accept it: ```sh ecc ito accept rfq_<ticket-id> ``` This routes the ticket to the desk for human review. It does not move funds or reserve capacity. Do not accept without explicit buyer authority. 7. Run `ecc ito logout` when the user explicitly asks to revoke this device. The canonical CLI keeps the local credential when remote revocation fails so the operator can retry; never delete the token manually as a substitute. Inventory prices are indicative. An RFQ is not reserved capacity. Treat a rate as fixed only when the canonical result contains a non-null firm quote. ## Live node qualification `ecc ito evals` exposes the canonical CLI's narrow live adapter to a separately installed `sixtytwo-cli==0.3.33`. It does not expose local fixture execution through ECC. Require all of the following before invoking it: - operator authorization to contact the named nodes; - `ITO_ENABLE_SIXTYTWO_LIVE=1`; - `--live-sixtytwo`; - an explicit node list; and - an existing absolute config directory containing `sixtytwo.yaml`. ```sh ecc ito evals \ --cluster clu_prod_example \ --live-sixtytwo \ --nodes gpu-01,gpu-02 \ --config-dir /absolute/path/to/qualification-config ``` The canonical adapter can run only the pinned version check and `sixtytwo test --full` against the explicit nodes. It cannot rent, launch, recover, repair, reset, purchase, or order resources. ECC does not forward `ITO_API_KEY` or model/cloud credentials into node qualification. ## MCP workflow Build the canonical package, then configure the stdio server with an absolute path: ```json { "mcpServers": { "ito-compute": { "command": "node", "args": [ "/absolute/path/to/ito-cloud-runtime/cli/ito-compute-cli/dist/bin/ito-mcp.js" ] } } } ``` The server exposes only: - `ito_auth` - `ito_find` - `ito_status` - `ito_accept` `ito_auth` validates existing credentials; it does not start device login. Use `ito_auth`, gather explicit buyer authority and every hard constraint, call `ito_find`, then poll with `ito_status` when needed. When a quote is ready and the buyer explicitly approves, call `ito_accept` with the ticket id. Desk quotes are usually indicative and nonbinding until the desk confirms; the result carries `quote_class`. ## Rent or purchase semantics `find` submits an RFQ and may return a firm quote, but it does not rent, purchase, reserve, provision, or move funds. `accept` routes a quote to the desk for human review; it does not move funds or reserve capacity. `status` is read-oriented, though the provider endpoint may reconcile an existing procurement [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: ito-compute, fixed-rate, query, live, gpu, inventory।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ai-ml-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ito-compute`
- `fixed-rate`
- `query`
- `live`
- `gpu`
- `inventory`
- `submit`
- `authenticated`
- `rfq`
- `inspect`
- `procurement`
- `status`
- `revoke`
- `device`

### Invocation

```bash
nexus ask "<task>" --role ito-compute
nexus prompt --role ito-compute
nexus team role ito-compute
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ito-compute` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `fixed-rate` | shapes design decisions in skills | documented decision record |
| `query` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `live` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `gpu` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `inventory` | must be verified before promotion to production | test report and reviewer sign-off |
| `submit` | must be verified before promotion to production | test report and reviewer sign-off |
| `authenticated` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ito-compute, fixed-rate, query surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: ai-ml-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ito-compute` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ito-compute. Review the current state of ito-compute and list the top three risks ordered by task success.

Act as ito-compute. Produce a reversible plan to improve fixed-rate with explicit verification commands and a rollback path.

Act as ito-compute. Explain to a newcomer in Bangla and English why query matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ito-compute without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ito-compute"
nexus vault bundle "ito-compute"
nexus routelearn record --task "..." --predicted general --actual ito-compute
nexus timeline add --role ito-compute --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ito-compute` | measurement surface | `ito-compute` |
| `fixed-rate` | measurement surface | `ito-compute` |
| `query` | design constraint | `ito-compute` |
| `live` | review criterion | `ito-compute` |
| `gpu` | measurement surface | `ito-compute` |
| `inventory` | design constraint | `ito-compute` |
| `submit` | measurement surface | `ito-compute` |
| `authenticated` | core concept to verify | `ito-compute` |

### Search this handbook with the local vault

```bash
nexus vault search "ito-compute" --prefix playbooks/roles
nexus vault bundle "ito-compute ito-compute"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
